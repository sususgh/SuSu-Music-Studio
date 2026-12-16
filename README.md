# SuSu Music Studio

**Create Your Own Music. Sing Your Own Songs.**

Local-first AI music studio for Windows 10 and Linux, with a responsive phone browser interface.

## 0.3.0-dev: first real generation integration

This milestone connects one studio UI to a real ACE-Step 1.5 REST server:
- Submit song generation jobs and poll asynchronous status.
- Download generated audio into the local library, preserving the returned audio format.
- Use the same UI from desktop or phone browser.
- Optional OpenAI-compatible text AI gateway (OpenAI, DeepSeek and compatible providers).
- Bearer-token protection for API routes.

This is an early runnable integration milestone, not yet a professional DAW. Multitrack editing, stem separation, mastering, QR pairing and robust remote-access onboarding remain future work.

## Requirements

- Python 3.11 or 3.12.
- Git.
- ACE-Step 1.5 and a compatible model checkpoint. First model setup can require substantial disk space, memory and download time.

Official ACE-Step: https://github.com/ACE-Music/ACE-Step-1.5
API docs: https://github.com/ACE-Music/ACE-Step-1.5/blob/main/docs/en/API.md

## Windows 10

1. Install Python 3.12 and Git.
2. Run scripts/install-and-run-acestep-windows.bat in one terminal. It clones ACE-Step 1.5, installs its dependencies and starts its API on 127.0.0.1:8001. Initial setup/model downloads may take a long time.
3. In a second terminal, run scripts/start-windows.bat. It installs the studio and starts it on port 8000.
4. Open http://127.0.0.1:8000 on the PC.

## Linux

1. Run scripts/install-and-run-acestep-linux.sh in one terminal.
2. In a second terminal, run:
       chmod +x scripts/start-linux.sh
       ./scripts/start-linux.sh
3. Open http://127.0.0.1:8000.

## ACE-Step settings

ACESTEP_API_URL defaults to http://127.0.0.1:8001. Set ACESTEP_API_KEY if the ACE-Step server requires authentication. The integration uses POST /release_task, POST /query_result and GET /v1/audio?path=... as documented by ACE-Step.

## Optional AI writing assistant

Set in .env:
    AI_BASE_URL=https://api.openai.com/v1
    AI_MODEL=gpt-4.1-mini
    AI_API_KEY=your-api-key

For DeepSeek or another OpenAI-compatible provider, use that provider's official base URL, model and API key. ChatGPT subscriptions are separate from API billing.

## Phone access

The studio server listens on 0.0.0.0 by default. From a phone on the same trusted Wi-Fi, open the computer's LAN IP on port 8000 and enter the SUSU_ACCESS_TOKEN printed by the studio start script. Do not expose port 8000 directly to the public internet. For off-site access, use a private VPN such as Tailscale or an authenticated HTTPS reverse proxy.

## Licensing

This repository's app code is MIT-licensed. ACE-Step source, model checkpoints, datasets, codecs and dependencies retain their own licenses. Verify the exact checkpoint terms before commercial distribution. Source-code licensing does not automatically grant model-weight or output rights.

See docs/ROADMAP.md and docs/SECURITY.md.
