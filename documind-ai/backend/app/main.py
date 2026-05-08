"""DocuMind AI — FastAPI Application Entry Point"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import qa

app = FastAPI(title="DocuMind AI", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(qa.router, prefix="/api/v1", tags=["Q&A"])


@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "2.0.0"}
