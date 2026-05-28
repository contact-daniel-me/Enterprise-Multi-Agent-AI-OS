from fastapi import FastAPI
from prometheus_client import Counter, Histogram, generate_latest
from starlette.responses import PlainTextResponse

from backend.shared.app.schemas import WorkflowRequest, WorkflowResponse
from .workflow import run_autonomous_workflow

app = FastAPI(title="MAOS Orchestrator", version="1.0.0")

WORKFLOW_COUNT = Counter("workflow_runs_total", "Total workflow runs")
WORKFLOW_LATENCY = Histogram("workflow_run_seconds", "Workflow runtime")


@app.get("/healthz")
async def healthz() -> dict:
    return {"status": "ok", "service": "orchestrator"}


@app.post("/v1/workflows/run", response_model=WorkflowResponse)
async def run_workflow(request: WorkflowRequest) -> WorkflowResponse:
    WORKFLOW_COUNT.inc()
    with WORKFLOW_LATENCY.time():
        result = run_autonomous_workflow(
            goal=request.goal,
            constraints=request.constraints,
            max_iterations=request.max_iterations,
        )
    return WorkflowResponse(**result)


@app.get("/metrics")
async def metrics() -> PlainTextResponse:
    return PlainTextResponse(generate_latest().decode("utf-8"))
