#!/bin/bash
# DocuMind AI — Quick Start
# Usage: bash start.sh [api|frontend|all]
# Requires: ANTHROPIC_API_KEY env var for full LLM capabilities

set -e
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
VENV_PYTHON="$SCRIPT_DIR/.venv/bin/python"

start_api() {
    echo "🚀 Starting API server on http://localhost:8000 ..."
    cd "$SCRIPT_DIR/backend"
    PYTHONPATH=. "$VENV_PYTHON" -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
}

start_frontend() {
    echo "🎨 Starting Streamlit UI on http://localhost:8501 ..."
    cd "$SCRIPT_DIR"
    "$VENV_PYTHON" -m streamlit run frontend/app.py --server.port 8501
}

case "${1:-all}" in
    api)
        start_api
        ;;
    frontend)
        start_frontend
        ;;
    all)
        echo "Starting API + Frontend..."
        start_api &
        sleep 3
        start_frontend
        ;;
    *)
        echo "Usage: bash start.sh [api|frontend|all]"
        echo ""
        echo "  api       Start API server only (port 8000)"
        echo "  frontend  Start Streamlit UI only (port 8501)"
        echo "  all       Start both (default)"
        echo ""
        echo "  Set ANTHROPIC_API_KEY for full LLM-powered answers"
        ;;
esac
