from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="MAOS Tool Router", version="1.0.0")


class ToolRouteRequest(BaseModel):
    task_type: str
    payload: dict


@app.get("/healthz")
async def healthz() -> dict:
    return {"status": "ok", "service": "tool-router"}


@app.post("/v1/tools/route")
async def route_tool(request: ToolRouteRequest) -> dict:
    routing_table = {
        "database": "mcp://db-server/query",
        "filesystem": "mcp://filesystem-server/read",
        "websearch": "mcp://websearch-server/search",
        "api": "mcp://api-server/request",
        "github": "mcp://github-server/action",
    }
    endpoint = routing_table.get(request.task_type, "mcp://api-server/request")
    return {"selected_endpoint": endpoint, "payload": request.payload}
