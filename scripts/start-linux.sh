#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
if [ ! -f .env ]; then cp .env.example .env; fi
echo "Edit .env and set SUSU_ACCESS_TOKEN to a long random secret."
echo "Start ACE-Step 1.5 API separately at http://127.0.0.1:8001."
python -m uvicorn susu_music_studio.main:app --host 0.0.0.0 --port 8000
