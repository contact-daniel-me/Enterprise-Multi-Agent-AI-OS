from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="WebSearch MCP Server", version="1.0.0")


class SearchRequest(BaseModel):
    query: str


@app.post("/search")
async def search_web(request: SearchRequest) -> dict:
    return {
        "status": "ok",
        "query": request.query,
        "results": [{"title": "Sample Result", "url": "https://example.com"}],
    }
