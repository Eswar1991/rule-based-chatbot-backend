#!/usr/bin/env bash

set -e

cd "$(dirname "$0")"

if [ ! -d ".venv" ]; then
  echo "❌ .venv not found in rule-based-chatbot-backend"
  echo "Create it first with: python -m venv .venv"
  exit 1
fi

source .venv/bin/activate

echo "🚀 Starting Rule-Based Chatbot Backend on port 8001..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001