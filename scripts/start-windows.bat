@echo off
setlocal
cd /d "%~dp0\.."
if not exist .venv\Scripts\python.exe py -3.12 -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -e .
if not exist .env copy .env.example .env
echo Edit .env and set SUSU_ACCESS_TOKEN to a long random secret.
echo Start ACE-Step 1.5 API separately at http://127.0.0.1:8001.
python -m uvicorn susu_music_studio.main:app --host 0.0.0.0 --port 8000
pause
