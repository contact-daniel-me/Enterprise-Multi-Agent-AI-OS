from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import JSONResponse
import httpx
from jose import JWTError, jwt

from backend.shared.app.config import get_settings

app = FastAPI(title="MAOS API Gateway", version="1.0.0")


def verify_jwt(authorization: str = Header(default="")) -> dict:
    settings = get_settings()
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing bearer token")
    token = authorization.split(" ", 1)[1]
    try:
        payload = jwt.decode(token, settings.jwt_secret, algorithms=[settings.jwt_algorithm])
    except JWTError as exc:
        raise HTTPException(status_code=401, detail="Invalid token") from exc
    return payload


def require_role(payload: dict, required: str) -> None:
    roles = payload.get("roles", [])
    if required not in roles:
        raise HTTPException(status_code=403, detail="Forbidden")


@app.get("/healthz")
async def healthz() -> dict:
    return {"status": "ok", "service": "api-gateway"}


@app.post("/v1/workflows/run")
async def run_workflow_proxy(body: dict, auth=Depends(verify_jwt)) -> JSONResponse:
    require_role(auth, "operator")
    async with httpx.AsyncClient(timeout=45) as client:
        response = await client.post("http://orchestrator:8001/v1/workflows/run", json=body)
    return JSONResponse(status_code=response.status_code, content=response.json())
