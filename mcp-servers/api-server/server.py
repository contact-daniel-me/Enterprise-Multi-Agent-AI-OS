from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API MCP Server", version="1.0.0")


class APIRequest(BaseModel):
    endpoint: str
    method: str = "GET"


@app.post("/request")
async def api_request(request: APIRequest) -> dict:
    return {"status": "ok", "endpoint": request.endpoint, "method": request.method}
