from pydantic import BaseModel, Field


class WorkflowRequest(BaseModel):
    goal: str = Field(min_length=5)
    constraints: list[str] = Field(default_factory=list)
    max_iterations: int = Field(default=3, ge=1, le=10)


class WorkflowResponse(BaseModel):
    run_id: str
    status: str
    plan: list[str]
    findings: list[str]
    actions: list[str]
    evaluation: str
    memory_key: str
