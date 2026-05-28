from __future__ import annotations

from uuid import uuid4

from .agents import (
    AgentState,
    EvaluatorAgent,
    ExecutionAgent,
    MemoryAgent,
    PlannerAgent,
    ResearchAgent,
    ToolRouterAgent,
)


def run_autonomous_workflow(goal: str, constraints: list[str], max_iterations: int) -> dict:
    planner = PlannerAgent()
    researcher = ResearchAgent()
    executor = ExecutionAgent()
    memory = MemoryAgent()
    evaluator = EvaluatorAgent()
    tool_router = ToolRouterAgent()

    state = AgentState(
        goal=goal,
        constraints=constraints,
        plan=[],
        findings=[],
        actions=[],
        evaluation="pending",
    )

    for _ in range(max_iterations):
        state = planner.run(state)
        state = researcher.run(state)
        state = tool_router.run(state)
        state = executor.run(state)
        state = memory.run(state)
        state = evaluator.run(state)
        if state.evaluation == "pass":
            break
        state.retries += 1

    run_id = str(uuid4())
    return {
        "run_id": run_id,
        "status": "completed",
        "plan": state.plan,
        "findings": state.findings,
        "actions": state.actions,
        "evaluation": state.evaluation,
        "memory_key": f"memory:{run_id}",
    }
