from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="MAOS Memory Service", version="1.0.0")

MEMORY: dict[str, dict] = {}


class MemoryRecord(BaseModel):
    key: str
    value: dict


@app.get("/healthz")
async def healthz() -> dict:
    return {"status": "ok", "service": "memory-service"}


@app.post("/v1/memory/upsert")
async def upsert_memory(record: MemoryRecord) -> dict:
    MEMORY[record.key] = record.value
    return {"status": "stored", "key": record.key}


@app.get("/v1/memory/{key}")
async def get_memory(key: str) -> dict:
    return {"key": key, "value": MEMORY.get(key)}
