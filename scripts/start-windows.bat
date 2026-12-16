@echo off
setlocal
cd /d "%~dp0\.."
if not exist .venv\Scripts\python.exe py -3.12 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -e .
if not exist .env copy .env.example .env
python -c "from pathlib import Path; import secrets; p=Path('.env'); s=p.read_text(encoding='utf-8'); s=s.replace('replace-with-a-long-random-secret', secrets.token_urlsafe(32)); p.write_text(s, encoding='utf-8'); print('SuSu Music Studio access token:'); print([x.split('=',1)[1] for x in s.splitlines() if x.startswith('SUSU_ACCESS_TOKEN=')][0])"
echo Keep this token private. Enter it in your phone browser on the same trusted Wi-Fi.
echo ACE-Step API must be running separately at http://127.0.0.1:8001.
python -m uvicorn susu_music_studio.main:app --host 0.0.0.0 --port 8000
pause
