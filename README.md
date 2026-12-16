# SuSu Music Studio

**Create Your Own Music. Sing Your Own Songs.**

Local-first AI music studio for Windows 10 and Linux, with a responsive phone browser interface.

## 0.3.0-dev: first real generation integration

This milestone connects one studio UI to a real ACE-Step 1.5 REST server:
- Submit song generation jobs and poll asynchronous status.
- Download generated audio into the local library.
- Use the same UI from desktop or phone browser.
- Optional OpenAI-compatible text AI gateway (OpenAI, DeepSeek and compatible providers).
- Bearer-token protection for API routes.

This is an early runnable integration milestone, not yet a professional DAW. Multitrack editing, stem separation, mastering, QR pairing and robust remote-access onboarding remain future work.

## Requirements

- Python 3.11 or 3.12.
- ACE-Step 1.5 installed and running as a REST API, default URL http://127.0.0.1:8001.
- Model checkpoints are downloaded separately according to ACE-Step instructions.

Official ACE-Step: https://github.com/ACE-Music/ACE-Step-1.5
API docs: https://github.com/ACE-Music/ACE-Step-1.5/blob/main/docs/en/API.md

## Windows 10

Run scripts/start-windows.bat. Edit .env and set SUSU_ACCESS_TOKEN to a long random secret. Start ACE-Step 1.5 API separately. Open http://127.0.0.1:8000.

## Linux

Run:
    chmod +x scripts/start-linux.sh
    ./scripts/start-linux.sh

Open http://127.0.0.1:8000.

## ACE-Step settings

ACESTEP_API_URL defaults to http://127.0.0.1:8001. Set ACESTEP_API_KEY if the ACE-Step server requires authentication.

The integration uses POST /release_task, POST /query_result and GET /v1/audio?path=... as documented by ACE-Step.

## Optional AI writing assistant

Set in .env:
    AI_BASE_URL=https://api.openai.com/v1
    AI_MODEL=gpt-4.1-mini
    AI_API_KEY=your-api-key

For DeepSeek or another OpenAI-compatible provider, use that provider's official base URL, model and API key. ChatGPT subscriptions are separate from API billing.

## Phone access

The server listens on 0.0.0.0 by default. From a phone on the same trusted Wi-Fi, open the computer's LAN IP on port 8000 and enter the SUSU_ACCESS_TOKEN. Do not expose port 8000 directly to the public internet. For off-site access, use a private VPN such as Tailscale or an authenticated HTTPS reverse proxy.

## Licensing

This repository's app code is MIT-licensed. ACE-Step source, model checkpoints, datasets, codecs and dependencies retain their own licenses. Verify the exact checkpoint terms before commercial distribution. Source-code licensing does not automatically grant model-weight or output rights.

See docs/ROADMAP.md and docs/SECURITY.md.
