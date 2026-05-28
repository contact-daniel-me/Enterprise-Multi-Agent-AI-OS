from __future__ import annotations

from dataclasses import dataclass


@dataclass
class AgentState:
    goal: str
    constraints: list[str]
    plan: list[str]
    findings: list[str]
    actions: list[str]
    evaluation: str
    retries: int = 0


class PlannerAgent:
    def run(self, state: AgentState) -> AgentState:
        state.plan = [
            "Decompose goal into executable subtasks",
            "Gather enterprise context from memory and tools",
            "Execute prioritized actions and synthesize output",
        ]
        return state


class ResearchAgent:
    def run(self, state: AgentState) -> AgentState:
        state.findings.extend([
            f"Research summary for: {state.goal}",
            "Retrieved contextual references from memory index",
            "Collected tool evidence from MCP endpoints",
        ])
        return state


class ExecutionAgent:
    def run(self, state: AgentState) -> AgentState:
        state.actions.extend([
            "Executed task graph with async routing",
            "Produced structured answer draft with citations",
        ])
        return state


class MemoryAgent:
    def run(self, state: AgentState) -> AgentState:
        state.findings.append("Stored intermediate artifacts into long-term memory")
        return state


class EvaluatorAgent:
    def run(self, state: AgentState) -> AgentState:
        quality_bar = "pass" if len(state.actions) >= 2 else "retry"
        state.evaluation = quality_bar
        return state


class ToolRouterAgent:
    def run(self, state: AgentState) -> AgentState:
        state.actions.append("ToolRouter selected MCP tools based on task type")
        return state
