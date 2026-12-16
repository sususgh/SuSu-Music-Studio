import asyncio
import mimetypes
import secrets
import uuid
from pathlib import Path
import httpx
from fastapi import FastAPI, HTTPException, Header, Depends
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field
from . import __version__
from .config import settings
from .store import init_db, create_job, update_job, get_job, list_jobs
from .acestep import AceStepClient

app = FastAPI(title="SuSu Music Studio", version=__version__)
ace = AceStepClient()

@app.on_event("startup")
def startup():
    init_db()

def authorize(authorization: str | None = Header(default=None)):
    if not settings.access_token or settings.access_token == "replace-with-a-long-random-secret":
        raise HTTPException(503, "Set a private SUSU_ACCESS_TOKEN in .env before using the studio.")
    supplied = authorization.removeprefix("Bearer ").strip() if authorization else ""
    if not secrets.compare_digest(supplied, settings.access_token):
        raise HTTPException(401, "Invalid studio access token.")
    return True

class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=4000)
    lyrics: str = Field(default="", max_length=12000)
    duration: int = Field(default=180, ge=10, le=600)
    thinking: bool = True
    instrumental: bool = False

class ChatRequest(BaseModel):
    messages: list[dict]
    temperature: float = Field(default=0.7, ge=0, le=2)

@app.get("/", response_class=HTMLResponse)
def home():
    return Path(__file__).parent.joinpath("static/index.html").read_text(encoding="utf-8")

@app.get("/api/health")
async def health(_=Depends(authorize)):
    try:
        await ace.health()
        return {"status":"ok", "version":__version__, "acestep_connected":True}
    except Exception as exc:
        return {"status":"ok", "version":__version__, "acestep_connected":False, "acestep_error":str(exc)}

async def run_generation(job_id, request):
    try:
        update_job(job_id, status="submitting")
        task_id = await ace.submit(request.prompt, request.lyrics, request.duration,
                                   request.thinking, request.instrumental)
        update_job(job_id, ace_task_id=task_id, status="running")
        deadline = asyncio.get_running_loop().time() + settings.timeout_seconds
        while asyncio.get_running_loop().time() < deadline:
            await asyncio.sleep(settings.poll_interval)
            result = await ace.query(task_id)
            state = int(result.get("status", 0))
            if state == 1:
                output_stem = settings.output_dir / job_id
                meta, output_path = await ace.download_result(result.get("result"), output_stem)
                update_job(job_id, status="succeeded", audio_path=str(output_path),
                           params={"request":request.model_dump(), "result":meta})
                return
            if state == 2:
                raise RuntimeError(result.get("error") or result.get("message") or "ACE-Step generation failed")
        raise TimeoutError("Generation timed out; inspect ACE-Step server logs.")
    except Exception as exc:
        update_job(job_id, status="failed", error=str(exc))

@app.post("/api/generate")
async def generate(request: GenerateRequest, _=Depends(authorize)):
    job_id = str(uuid.uuid4())
    create_job(job_id, request.prompt, request.lyrics, request.model_dump())
    asyncio.create_task(run_generation(job_id, request))
    return {"job_id":job_id, "status":"queued"}

@app.get("/api/jobs")
def jobs(_=Depends(authorize)):
    return list_jobs()

@app.get("/api/jobs/{job_id}")
def job(job_id: str, _=Depends(authorize)):
    item = get_job(job_id)
    if not item:
        raise HTTPException(404, "Job not found")
    return item

@app.get("/api/audio/{job_id}")
def audio(job_id: str, _=Depends(authorize)):
    item = get_job(job_id)
    if not item or item["status"] != "succeeded" or not item["audio_path"]:
        raise HTTPException(404, "Audio is not ready")
    path = Path(item["audio_path"]).resolve()
    if settings.output_dir.resolve() not in path.parents or not path.is_file():
        raise HTTPException(404, "Audio file not found")
    media_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
    return FileResponse(path, media_type=media_type, filename=path.name)

@app.post("/api/ai/chat")
async def ai_chat(request: ChatRequest, _=Depends(authorize)):
    if not settings.ai_base_url or not settings.ai_model or not settings.ai_api_key:
        raise HTTPException(503, "Configure AI_BASE_URL, AI_MODEL and AI_API_KEY in .env first.")
    headers = {"Authorization":"Bearer " + settings.ai_api_key}
    payload = {"model":settings.ai_model, "messages":request.messages, "temperature":request.temperature}
    async with httpx.AsyncClient(timeout=120) as client:
        response = await client.post(settings.ai_base_url + "/chat/completions", json=payload, headers=headers)
        response.raise_for_status()
        return response.json()

@app.get("/api/config")
def config(_=Depends(authorize)):
    return {"ai_configured":bool(settings.ai_base_url and settings.ai_model and settings.ai_api_key),
            "acestep_url":settings.acestep_url}
