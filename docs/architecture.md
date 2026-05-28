# System Architecture

## Service Boundaries

- `api-gateway`: authn/authz, rate limiting, public ingress
- `orchestrator`: agent graph execution, task planning, retries, reflection
- `memory-service`: long-term memory and context persistence
- `tool-router`: tool classification and MCP endpoint selection
- `mcp-gateway`: secured MCP invocation bridge
- `workers`: async background processing

## Distributed Design Principles

- Stateless compute services for horizontal scaling
- Redis-backed asynchronous task processing
- PostgreSQL for durable metadata and audit data
- Vector stores for semantic memory and retrieval
- Retry policy at workflow and tool-call layers

## Agent Communication

Agents communicate through shared state and event envelopes:

```json
{
  "run_id": "uuid",
  "agent": "planner",
  "input": {"goal": "..."},
  "output": {"plan": ["..."]},
  "trace": {"latency_ms": 42}
}
```
