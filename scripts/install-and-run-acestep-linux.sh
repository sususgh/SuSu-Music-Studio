#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
command -v git >/dev/null || { echo "Install Git first."; exit 1; }
if ! command -v uv >/dev/null; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi
mkdir -p third_party
if [ ! -d third_party/ACE-Step-1.5 ]; then
  git clone https://github.com/ACE-Music/ACE-Step-1.5.git third_party/ACE-Step-1.5
fi
cd third_party/ACE-Step-1.5
uv sync
export ACESTEP_API_HOST=127.0.0.1
export ACESTEP_API_PORT=8001
uv run acestep-api
