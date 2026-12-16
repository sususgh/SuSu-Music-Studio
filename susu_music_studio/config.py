import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Settings:
    host = os.getenv("SUSU_HOST", "0.0.0.0")
    port = int(os.getenv("SUSU_PORT", "8000"))
    access_token = os.getenv("SUSU_ACCESS_TOKEN", "")
    database = Path(os.getenv("SUSU_DATABASE", "./data/susu_music.sqlite3"))
    output_dir = Path(os.getenv("SUSU_OUTPUT_DIR", "./outputs"))
    acestep_url = os.getenv("ACESTEP_API_URL", "http://127.0.0.1:8001").rstrip("/")
    acestep_key = os.getenv("ACESTEP_API_KEY", "")
    poll_interval = float(os.getenv("ACESTEP_POLL_INTERVAL", "5"))
    timeout_seconds = int(os.getenv("ACESTEP_TIMEOUT_SECONDS", "3600"))
    ai_base_url = os.getenv("AI_BASE_URL", "").rstrip("/")
    ai_model = os.getenv("AI_MODEL", "")
    ai_api_key = os.getenv("AI_API_KEY", "")

settings = Settings()
settings.database.parent.mkdir(parents=True, exist_ok=True)
settings.output_dir.mkdir(parents=True, exist_ok=True)
