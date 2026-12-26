#!/usr/bin/env bash
set -e

ROOT_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "Starting LeafGuard AI FastAPI backend on http://127.0.0.1:8000 ..."
"$ROOT_DIR/backend/.venv/bin/uvicorn" main:app --app-dir "$ROOT_DIR/backend" --host 127.0.0.1 --port 8000 &
BACKEND_PID=$!

cleanup() {
  echo "Stopping servers..."
  kill "$BACKEND_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

echo "Starting LeafGuard AI React frontend on http://localhost:5173 ..."
npm --prefix "$ROOT_DIR/frontend" run dev
