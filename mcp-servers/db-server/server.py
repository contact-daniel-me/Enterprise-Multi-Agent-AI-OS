from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="DB MCP Server", version="1.0.0")


class QueryRequest(BaseModel):
    sql: str


@app.post("/query")
async def query_db(request: QueryRequest) -> dict:
    return {"status": "ok", "rows": [], "sql": request.sql}
