"""Q&A and document ingestion endpoints."""
import os
import asyncio
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional

from app.core.agent_orchestrator import MultiAgentOrchestrator
from app.core.rag_engine import LongChainRAG
from app.config import config

router = APIRouter()

# ── request / response models ──────────────────────────────────────

class QuestionRequest(BaseModel):
    question: str
    reasoning_depth: int = Field(default=3, ge=1, le=6)
    enable_agents: bool = True


class AnswerResponse(BaseModel):
    answer: str
    confidence: float
    reasoning_trace: List[str]
    execution_trace: List[dict]
    agents_involved: List[str]
    iterations: int


class IngestResponse(BaseModel):
    status: str
    doc_id: str
    chunks: int


# ── helpers ────────────────────────────────────────────────────────

def extract_text(file_path: str) -> str:
    """Extract text from PDF, DOCX, or TXT files."""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        from pypdf2 import PdfReader
        reader = PdfReader(file_path)
        return "\n".join(p.extract_text() or "" for p in reader.pages)
    elif ext == ".docx":
        from docx import Document
        doc = Document(file_path)
        return "\n".join(p.text for p in doc.paragraphs)
    elif ext == ".txt":
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    elif ext in (".md", ".markdown"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    else:
        raise ValueError(f"Unsupported file type: {ext}")


# ── endpoints ──────────────────────────────────────────────────────

@router.post("/ask", response_model=AnswerResponse)
async def ask_question(req: QuestionRequest):
    """Ask a question using multi-agent reasoning."""
    orch = MultiAgentOrchestrator()
    result = await orch.execute(req.question)

    return AnswerResponse(
        answer=result["answer"],
        confidence=result["rag_confidence"],
        reasoning_trace=result["reasoning_trace"],
        execution_trace=result["execution_trace"],
        agents_involved=[
            "Orchestrator", "Retriever", "Analyzer",
            "Verifier", "Synthesizer", "Critic"
        ],
        iterations=result["iterations"],
    )


@router.post("/ingest", response_model=IngestResponse)
async def ingest_document(file: UploadFile = File(...), title: Optional[str] = Form(None)):
    """Upload and index a document."""
    os.makedirs(config.docs_dir, exist_ok=True)

    doc_id = title or os.path.splitext(file.filename)[0]
    save_path = os.path.join(config.docs_dir, file.filename)

    content = await file.read()
    with open(save_path, "wb") as f:
        f.write(content)

    text = extract_text(save_path)
    if not text or not text.strip():
        raise HTTPException(400, "Could not extract text from file")

    rag = LongChainRAG()
    chunks = rag.ingest_text(text, doc_id, {"source": file.filename, "title": doc_id})

    return IngestResponse(status="ok", doc_id=doc_id, chunks=chunks)


@router.get("/documents")
async def list_documents():
    """List indexed documents."""
    rag = LongChainRAG()
    docs = rag.list_documents()
    return {"documents": [{"name": d["title"], "chunks": d["chunks"]} for d in docs]}
