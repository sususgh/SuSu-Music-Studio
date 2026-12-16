import json
import mimetypes
from pathlib import Path
from urllib.parse import urlparse, parse_qs, unquote
import httpx
from .config import settings

class AceStepClient:
    def __init__(self):
        self.base = settings.acestep_url
        self.timeout = httpx.Timeout(settings.timeout_seconds, connect=15)
        self.headers = {"Authorization": "Bearer " + settings.acestep_key} if settings.acestep_key else {}

    async def health(self):
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(self.base + "/health", headers=self.headers)
            response.raise_for_status()
            return response.json()

    async def submit(self, prompt, lyrics, duration, thinking=True, instrumental=False):
        payload = {"prompt": prompt, "lyrics": lyrics, "audio_duration": duration,
                   "thinking": thinking, "instrumental": instrumental}
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(self.base + "/release_task", json=payload, headers=self.headers)
            response.raise_for_status()
            body = response.json()
        if body.get("code", 200) != 200:
            raise RuntimeError(body.get("error") or "ACE-Step rejected generation request")
        data = body.get("data") or {}
        task_id = data.get("task_id") or data.get("id")
        if not task_id:
            raise RuntimeError("ACE-Step response did not contain task_id: " + str(body))
        return task_id

    async def query(self, task_id):
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(self.base + "/query_result",
                json={"task_id_list": [task_id]}, headers=self.headers)
            response.raise_for_status()
            body = response.json()
        if body.get("code", 200) != 200:
            raise RuntimeError(body.get("error") or "ACE-Step status query failed")
        data = body.get("data") or []
        return data[0] if data else {"status": 0, "result": None}

    async def download_result(self, result_string, target_stem: Path):
        parsed = json.loads(result_string) if isinstance(result_string, str) else result_string
        if isinstance(parsed, dict):
            parsed = [parsed]
        if not parsed:
            raise RuntimeError("ACE-Step completed but returned no audio result")
        audio_ref = parsed[0].get("file") or parsed[0].get("audio_url")
        if not audio_ref:
            raise RuntimeError("ACE-Step result does not contain an audio file reference")
        if audio_ref.startswith("http://") or audio_ref.startswith("https://"):
            url = audio_ref
        elif audio_ref.startswith("/"):
            url = self.base + audio_ref
        else:
            raise RuntimeError("Unexpected audio reference returned by ACE-Step")

        remote_path = parse_qs(urlparse(url).query).get("path", [""])[0]
        suffix = Path(unquote(remote_path)).suffix.lower()
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(url, headers=self.headers)
            response.raise_for_status()
            if suffix not in {".wav", ".mp3", ".flac", ".ogg", ".m4a"}:
                content_type = response.headers.get("content-type", "").split(";")[0].strip()
                suffix = mimetypes.guess_extension(content_type) or ".audio"
            output_path = target_stem.with_suffix(suffix)
            output_path.write_bytes(response.content)
        return parsed[0], output_path
