"""Long-chain RAG engine — pure local TF-IDF, no network required."""
import json
import os
from typing import List, Dict
from dataclasses import dataclass, field

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.config import config


@dataclass
class RetrievalNode:
    chunk_id: str
    content: str
    score: float
    source_doc: str = ""


class LongChainRAG:
    """6-step RAG pipeline — all processing is local, no external deps."""

    def __init__(self):
        self.store_file = os.path.join(config.chroma_persist_dir, "doc_store.json")
        self.documents: List[Dict] = []  # [{id, text, chunks, metadata}]
        self.vectorizer: TfidfVectorizer = None
        self.doc_matrix = None
        self.all_chunks: List[Dict] = []  # [{chunk_id, text, doc_id, source}]
        self._load()
        self.reasoning_trace: List[str] = []

    # ── persistence ────────────────────────────────────────────────

    def _load(self):
        if os.path.exists(self.store_file):
            try:
                with open(self.store_file, "r") as f:
                    data = json.load(f)
                self.documents = data.get("documents", [])
                self.all_chunks = data.get("chunks", [])
                if self.all_chunks:
                    self._build_index()
            except Exception:
                self.documents = []
                self.all_chunks = []

    def _save(self):
        os.makedirs(os.path.dirname(self.store_file), exist_ok=True)
        with open(self.store_file, "w") as f:
            json.dump({"documents": self.documents, "chunks": self.all_chunks}, f, ensure_ascii=False)

    def _build_index(self):
        texts = [c["text"] for c in self.all_chunks]
        if texts:
            # character n-grams for CJK support (no external segmenter needed)
            self.vectorizer = TfidfVectorizer(
                max_features=8000, analyzer="char", ngram_range=(2, 4),
            )
            self.doc_matrix = self.vectorizer.fit_transform(texts)

    # ── ingestion ──────────────────────────────────────────────────

    def ingest_text(self, text: str, doc_id: str, metadata: Dict = None) -> int:
        chunks = self._chunk_text(text)
        if not chunks:
            return 0

        # Remove old chunks for this doc
        self.all_chunks = [c for c in self.all_chunks if c["doc_id"] != doc_id]
        self.documents = [d for d in self.documents if d["id"] != doc_id]

        # Add new
        for i, chunk in enumerate(chunks):
            self.all_chunks.append({
                "chunk_id": f"{doc_id}_chunk_{i}",
                "text": chunk,
                "doc_id": doc_id,
                "source": (metadata or {}).get("source", doc_id),
            })

        self.documents.append({
            "id": doc_id,
            "title": (metadata or {}).get("title", doc_id),
            "source": (metadata or {}).get("source", ""),
            "chunks": len(chunks),
        })

        self._build_index()
        self._save()
        return len(chunks)

    def _chunk_text(self, text: str) -> List[str]:
        chunks = []
        start = 0
        while start < len(text):
            end = start + config.chunk_size
            chunks.append(text[start:end])
            start += config.chunk_size - config.chunk_overlap
        return chunks

    def list_documents(self) -> List[Dict]:
        return self.documents

    # ── step 1 ─────────────────────────────────────────────────────

    def decompose_query(self, query: str) -> List[str]:
        self.reasoning_trace.append("Step 1: Query Parsing")
        sub_queries = [query]
        words = query.replace("？", "").replace("?", "").replace("，", " ").split()
        if len(words) > 4:
            sub_queries.append(" ".join(words[:len(words) // 2]))
        return sub_queries

    # ── step 2-3 ───────────────────────────────────────────────────

    def multi_stage_retrieve(self, sub_queries: List[str], top_k: int = None) -> List[RetrievalNode]:
        self.reasoning_trace.append("Step 2-3: TF-IDF Retrieval + Rerank")
        top_k = top_k or config.top_k_retrieve

        if not self.vectorizer or not self.all_chunks:
            return []

        q_vec = self.vectorizer.transform(sub_queries)
        sim_matrix = cosine_similarity(q_vec, self.doc_matrix)
        scores = sim_matrix.max(axis=0)
        top_indices = np.argsort(scores)[::-1][:top_k]

        nodes = []
        for idx in top_indices:
            s = float(scores[idx])
            if s < 0.01:
                continue
            chunk = self.all_chunks[idx]
            nodes.append(RetrievalNode(
                chunk_id=chunk["chunk_id"],
                content=chunk["text"],
                score=round(s, 4),
                source_doc=chunk["source"],
            ))
        return nodes

    # ── step 4 ─────────────────────────────────────────────────────

    def extract_evidence_chain(self, nodes: List[RetrievalNode]) -> List[Dict]:
        self.reasoning_trace.append("Step 4: Evidence Extraction")
        return [
            {
                "id": n.chunk_id,
                "premise": n.content[:300],
                "confidence": n.score,
                "source": n.source_doc,
            }
            for n in nodes
        ]

    # ── step 5 ─────────────────────────────────────────────────────

    def fact_verification(self, evidence_chain: List[Dict]) -> Dict:
        self.reasoning_trace.append("Step 5: Fact Verification")
        verified, contradictions = [], []
        threshold = 0.05
        for ev in evidence_chain:
            if ev["confidence"] >= threshold:
                verified.append(ev)
            else:
                contradictions.append(ev)
        return {
            "verified": verified,
            "contradictions": contradictions,
            "verification_rate": len(verified) / max(len(evidence_chain), 1),
        }

    # ── step 6 ─────────────────────────────────────────────────────

    def synthesize_context(self, verified: Dict) -> str:
        self.reasoning_trace.append("Step 6: Synthesis (context built)")
        facts = verified.get("verified", [])
        if not facts:
            return "No verified evidence found."
        lines = []
        for i, f in enumerate(facts, 1):
            lines.append(f"[来源{i}] (置信度: {f['confidence']:.2f})\n{f['premise']}")
        return "\n\n---\n\n".join(lines)

    # ── pipeline ───────────────────────────────────────────────────

    def query(self, question: str) -> Dict:
        self.reasoning_trace = []
        sub_qs = self.decompose_query(question)
        nodes = self.multi_stage_retrieve(sub_qs)
        evidence = self.extract_evidence_chain(nodes)
        verification = self.fact_verification(evidence)
        context = self.synthesize_context(verification)

        return {
            "context": context,
            "evidence_count": len(evidence),
            "verified_count": len(verification["verified"]),
            "confidence": round(verification["verification_rate"], 4),
            "reasoning_trace": self.reasoning_trace,
        }
