from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Filesystem MCP Server", version="1.0.0")


class ReadRequest(BaseModel):
    path: str


@app.post("/read")
async def read_file(request: ReadRequest) -> dict:
    target = Path(request.path)
    if not target.exists():
        return {"status": "not_found", "path": request.path}
    return {"status": "ok", "path": request.path, "content": target.read_text(encoding="utf-8")}
