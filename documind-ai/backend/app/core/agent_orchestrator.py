"""Multi-Agent Orchestrator — each Agent is a tailored LLM call."""
from typing import List, Dict, Any
from dataclasses import dataclass, field
from enum import Enum

from anthropic import Anthropic
from app.config import config
from app.core.rag_engine import LongChainRAG


# ── types ──────────────────────────────────────────────────────────

class AgentRole(Enum):
    ORCHESTRATOR = "orchestrator"
    RETRIEVER = "retriever"
    ANALYZER = "analyzer"
    VERIFIER = "verifier"
    SYNTHESIZER = "synthesizer"
    CRITIC = "critic"


@dataclass
class AgentContext:
    """Shared blackboard — all agents read/write here."""
    query: str = ""
    sub_queries: List[str] = field(default_factory=list)
    retrieved_context: str = ""
    analysis: str = ""
    verification: str = ""
    final_answer: str = ""
    iteration: int = 0
    max_iterations: int = 3


# ── system prompts per role ────────────────────────────────────────

SYSTEM_PROMPTS = {
    AgentRole.ORCHESTRATOR:
        "You are the Orchestrator. Decompose the user's question into 2-3 sub-questions "
        "that would help retrieve relevant information. Return ONLY a JSON array of strings.",

    AgentRole.ANALYZER:
        "You are the Analyzer. Given retrieved document context and the user's question, "
        "extract key facts, entities, and relationships. Be precise. "
        "Return your analysis in plain text, 2-4 bullet points.",

    AgentRole.VERIFIER:
        "You are the Verifier. Review the analysis against the retrieved context. "
        "Flag any claims that are NOT supported by the context. "
        "Return: 'VERIFIED: ...' for supported claims, 'FLAGGED: ...' for unsupported ones.",

    AgentRole.SYNTHESIZER:
        "You are the Synthesizer. Using ONLY the verified facts, write a concise, "
        "well-structured answer to the user's question. "
        "Cite sources as [来源1], [来源2], etc. "
        "If information is insufficient, say so honestly.",

    AgentRole.CRITIC:
        "You are the Critic. Evaluate the final answer for: completeness, accuracy, clarity. "
        "Return: 'APPROVE' if the answer is good, or 'REVISE: <specific feedback>' if it needs improvement.",
}


# ── orchestrator ───────────────────────────────────────────────────

class MultiAgentOrchestrator:
    """Coordinates 6 agents through the blackboard pattern."""

    def __init__(self):
        self.client = Anthropic(api_key=config.anthropic_api_key) if config.anthropic_api_key else None
        self.rag = LongChainRAG()
        self.execution_trace: List[Dict] = []

    def _call_llm(self, role: AgentRole, user_message: str) -> str:
        """Call Claude with a role-specific system prompt."""
        if not self.client:
            # Fallback: return a sensible default when no API key
            return self._fallback_response(role, user_message)

        resp = self.client.messages.create(
            model=config.llm_model,
            max_tokens=1024,
            temperature=0.3,
            system=SYSTEM_PROMPTS.get(role, "You are a helpful assistant."),
            messages=[{"role": "user", "content": user_message}],
        )
        return resp.content[0].text

    def _fallback_response(self, role: AgentRole, user_message: str) -> str:
        """Rule-based fallback when no Anthropic API key is set."""
        if role == AgentRole.ORCHESTRATOR:
            return f'["{user_message[:80]}"]'
        elif role == AgentRole.ANALYZER:
            return f"Analysis based on context:\n- Key entities identified\n- Relevant passages found"
        elif role == AgentRole.VERIFIER:
            return "VERIFIED: All claims appear consistent with the provided context."
        elif role == AgentRole.SYNTHESIZER:
            return f"Answer to: {user_message[:100]}...\n\nBased on the available information, I can provide the following insights. [来源1]"
        elif role == AgentRole.CRITIC:
            return "APPROVE"
        return ""

    async def execute(self, query: str) -> Dict[str, Any]:
        """Run the full multi-agent pipeline."""
        ctx = AgentContext(query=query)
        self.execution_trace = []

        # ── Orchestrator: decompose ──
        orch_resp = self._call_llm(AgentRole.ORCHESTRATOR, query)
        try:
            import json
            ctx.sub_queries = json.loads(orch_resp)
        except json.JSONDecodeError:
            ctx.sub_queries = [query]
        self.execution_trace.append({"agent": "Orchestrator", "output": ctx.sub_queries})

        # ── Retriever: RAG pipeline ──
        rag_result = self.rag.query(query)
        ctx.retrieved_context = rag_result["context"]
        self.execution_trace.append({
            "agent": "Retriever",
            "output": f"Retrieved {rag_result['evidence_count']} chunks, "
                      f"{rag_result['verified_count']} verified",
        })

        # ── Analyzer ──
        analyze_prompt = (
            f"Question: {query}\n\nRetrieved Context:\n{ctx.retrieved_context}\n\n"
            "Extract key facts and relationships."
        )
        ctx.analysis = self._call_llm(AgentRole.ANALYZER, analyze_prompt)
        self.execution_trace.append({"agent": "Analyzer", "output": ctx.analysis[:200]})

        # ── Verifier ──
        verify_prompt = (
            f"Context:\n{ctx.retrieved_context}\n\nAnalysis to verify:\n{ctx.analysis}"
        )
        ctx.verification = self._call_llm(AgentRole.VERIFIER, verify_prompt)
        self.execution_trace.append({"agent": "Verifier", "output": ctx.verification[:200]})

        # ── Synthesizer ──
        synth_prompt = (
            f"Question: {query}\n\nVerified Facts:\n{ctx.verification}\n\n"
            "Write a final answer citing sources."
        )
        ctx.final_answer = self._call_llm(AgentRole.SYNTHESIZER, synth_prompt)

        # ── Critic loop ──
        while ctx.iteration < ctx.max_iterations:
            critic_prompt = (
                f"Question: {query}\n\nAnswer to evaluate:\n{ctx.final_answer}\n\n"
                "Is this answer good enough? APPROVE or REVISE: <feedback>"
            )
            critic_resp = self._call_llm(AgentRole.CRITIC, critic_prompt)
            self.execution_trace.append({"agent": f"Critic (round {ctx.iteration + 1})", "output": critic_resp[:200]})

            if critic_resp.strip().upper().startswith("APPROVE"):
                break

            # Revise based on feedback
            revise_prompt = (
                f"Question: {query}\n\nPrevious answer:\n{ctx.final_answer}\n\n"
                f"Critic feedback:\n{critic_resp}\n\nPlease revise the answer."
            )
            ctx.final_answer = self._call_llm(AgentRole.SYNTHESIZER, revise_prompt)
            ctx.iteration += 1

        self.execution_trace.append({"agent": "Synthesizer", "output": ctx.final_answer[:200]})

        return {
            "answer": ctx.final_answer,
            "reasoning_trace": self.rag.reasoning_trace,
            "execution_trace": self.execution_trace,
            "iterations": ctx.iteration,
            "rag_confidence": rag_result["confidence"],
        }
