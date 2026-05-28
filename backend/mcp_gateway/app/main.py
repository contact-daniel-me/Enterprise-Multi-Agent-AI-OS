from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="MAOS MCP Gateway", version="1.0.0")


class MCPCall(BaseModel):
    server: str
    operation: str
    context: dict


@app.get("/healthz")
async def healthz() -> dict:
    return {"status": "ok", "service": "mcp-gateway"}


@app.post("/v1/mcp/invoke")
async def invoke_mcp(call: MCPCall) -> dict:
    return {
        "status": "ok",
        "server": call.server,
        "operation": call.operation,
        "context_keys": list(call.context.keys()),
    }
