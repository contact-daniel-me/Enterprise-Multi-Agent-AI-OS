from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="GitHub MCP Server", version="1.0.0")


class GitHubRequest(BaseModel):
    repo: str
    action: str


@app.post("/action")
async def github_action(request: GitHubRequest) -> dict:
    return {"status": "ok", "repo": request.repo, "action": request.action}
