import json
import sqlite3
from datetime import datetime, timezone
from .config import settings

def connect():
    db = sqlite3.connect(settings.database)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS jobs (
            id TEXT PRIMARY KEY, ace_task_id TEXT, status TEXT NOT NULL,
            prompt TEXT NOT NULL, lyrics TEXT NOT NULL, params TEXT NOT NULL,
            audio_path TEXT, error TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL
        )""")

def now():
    return datetime.now(timezone.utc).isoformat()

def create_job(job_id, prompt, lyrics, params):
    stamp = now()
    with connect() as db:
        db.execute("INSERT INTO jobs(id,status,prompt,lyrics,params,created_at,updated_at) VALUES(?,?,?,?,?,?,?)",
                   (job_id, "queued", prompt, lyrics, json.dumps(params, ensure_ascii=False), stamp, stamp))

def update_job(job_id, **fields):
    fields["updated_at"] = now()
    keys = list(fields)
    values = [json.dumps(v, ensure_ascii=False) if isinstance(v, (dict,list)) else v for v in fields.values()]
    with connect() as db:
        db.execute("UPDATE jobs SET " + ",".join(k + "=?" for k in keys) + " WHERE id=?", (*values, job_id))

def get_job(job_id):
    with connect() as db:
        row = db.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
    if not row:
        return None
    item = dict(row)
    item["params"] = json.loads(item["params"])
    return item

def list_jobs(limit=50):
    with connect() as db:
        rows = db.execute("SELECT * FROM jobs ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
    result = []
    for row in rows:
        item = dict(row)
        item["params"] = json.loads(item["params"])
        result.append(item)
    return result
