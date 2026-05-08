"""Pydantic数据模型"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum


class DocumentUpload(BaseModel):
    title: str
    content: str
    file_type: str = "text"
    tags: List[str] = []


class QuestionRequest(BaseModel):
    question: str
    document_ids: Optional[List[str]] = None
    reasoning_depth: int = Field(default=3, ge=1, le=6)  # 推理链深度
    enable_agent_collaboration: bool = True


class EvidenceNode(BaseModel):
    id: str
    content: str
    score: float
    source_doc: str


class AnswerResponse(BaseModel):
    answer: str
    confidence: float
    reasoning_trace: List[str]
    evidence: List[EvidenceNode]
    agents_involved: List[str]
    processing_time_ms: int
