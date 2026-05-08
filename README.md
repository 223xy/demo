# Demo Projects

A collection of AI-powered applications and presentations.

## Projects

### 1. DocuMind AI — 智能文档理解与问答系统

A next-generation intelligent document Q&A platform based on **RAG + Multi-Agent Collaboration + Long-Chain Reasoning**.

**Core Features:**
- Multi-agent orchestration (Orchestrator → Retriever → Analyzer → Verifier → Critic → Synthesizer)
- 6-step long-chain reasoning with cross-verification
- Multi-strategy retrieval (vector + BM25 + knowledge graph)
- Self-critique with iterative improvement (up to 3 rounds)
- Traceable, auditable answers with citations

**Tech Stack:**
| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| Backend | Python 3.12 + FastAPI |
| Embedding | text-embedding-3-large |
| LLM | Claude API (Anthropic) |
| Deployment | Docker Compose |

**Quick Start:**
```bash
# Start all services
bash documind-ai/start.sh

# Or with Docker
docker compose -f documind-ai/docker/docker-compose.yml up -d
```
- API: http://localhost:8000
- UI: http://localhost:8501

### 2. Embodied Intelligence — 具身智能概念报告

A presentation introducing the concept of **Embodied Intelligence** (具身智能), covering fundamentals, technical architecture, application scenarios, and future trends.

**Files:**
- `具身智能概念报告.pptx` — Editable PowerPoint presentation
- `ppt/` — Interactive web version (open `ppt/index.html` in browser)

### 3. PPT Generated Projects

Auto-generated presentation projects from source documents:
- `documind-ai-ppt/` — DocuMind AI project presentation
- `embodied-intelligence-pptx/` — Embodied intelligence presentation (PPTX format)

## Directory Structure

```
demo/
├── documind-ai/                    # DocuMind AI application
│   ├── backend/                    # FastAPI backend
│   │   ├── app/
│   │   │   ├── api/                # REST API routes
│   │   │   ├── core/               # RAG engine & agent orchestrator
│   │   │   └── models/             # Pydantic schemas
│   │   └── tests/
│   ├── frontend/                   # Streamlit UI
│   ├── docker/                     # Docker deployment configs
│   ├── data/                       # Document storage & vector DB
│   ├── scripts/                    # Utility scripts
│   └── start.sh                    # Quick start script
├── embodied-intelligence/          # Embodied intelligence presentation
│   ├── 具身智能概念报告.pptx        # PPTX file
│   └── ppt/                        # Web slide deck
└── projects/                       # Auto-generated PPT projects
    ├── documind-ai-ppt_*/
    └── embodied-intelligence-pptx_*/
```

## Requirements

- Python 3.12+
- Anthropic API key (set `ANTHROPIC_API_KEY` env var)
- Docker (optional, for containerized deployment)

## License

MIT
