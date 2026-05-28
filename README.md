# Enterprise Multi-Agent AI Operating System

Production-style reference platform for autonomous multi-agent reasoning, planning, execution, memory management, tool routing, and distributed orchestration.

## Overview

This project simulates a large-scale AI infrastructure stack used by enterprise AI teams:

- Multi-agent orchestration with `LangGraph` (primary) and extensibility for `CrewAI`
- MCP-compatible tool servers for external capabilities
- RAG pipelines with pluggable vector stores (`Pinecone`, `ChromaDB`, `FAISS`)
- FastAPI microservices, Redis queues, PostgreSQL, WebSocket streaming
- Observability with Prometheus + Grafana
- Security controls (JWT, RBAC, rate limiting, audit logging, guardrails)
- Containerized deployment (Docker), Kubernetes manifests, Terraform IaC

## High-Level Architecture

```mermaid
flowchart TD
    UI[React Dashboard] -->|REST/WebSocket| GW[API Gateway]
    GW --> ORCH[Agent Orchestrator Service]
    GW --> MEM[Memory Service]
    GW --> TOOL[Tool Router Service]
    ORCH --> REDIS[(Redis Queue)]
    ORCH --> PG[(PostgreSQL)]
    ORCH --> VS[(Vector Stores)]
    VS --> Pinecone[Pinecone]
    VS --> Chroma[ChromaDB]
    VS --> Faiss[FAISS]
    TOOL --> MCP[MCP Gateway]
    MCP --> DBMCP[DB MCP Server]
    MCP --> FSMCP[Filesystem MCP Server]
    MCP --> WEBMCP[Web Search MCP Server]
    MCP --> APIMCP[API MCP Server]
    MCP --> GHMCP[GitHub MCP Server]
    ORCH --> OBS[Prometheus/Grafana]
```

## Agent System

Specialized agents:

- Planner Agent
- Research Agent
- Execution Agent
- Memory Agent
- Evaluator Agent
- Tool Router Agent

Each workflow run maintains:

- Shared context state
- Structured task graph
- Reflection/retry loop
- Tool call trace + evaluation outcomes

## Repository Layout

```text
.
├── backend/
│   ├── orchestrator/         # LangGraph workflow + API
│   ├── memory_service/       # Context, long-term memory, indexing
│   ├── tool_router/          # Tool selection, MCP routing
│   ├── mcp_gateway/          # MCP client + secure context transport
│   ├── workers/              # Background queue workers
│   ├── shared/               # Shared config, auth, models, logging
│   └── tests/
├── frontend/
│   └── dashboard/            # React + TypeScript monitoring UI
├── mcp-servers/
│   ├── db-server/
│   ├── filesystem-server/
│   ├── websearch-server/
│   ├── api-server/
│   └── github-server/
├── deploy/
│   ├── docker/
│   ├── kubernetes/
│   └── terraform/
├── docs/
│   ├── architecture.md
│   ├── api.md
│   ├── deployment.md
│   └── workflows.md
└── .github/workflows/
```

## Quick Start

1. Copy environment variables:

   - `cp .env.example .env`

2. Start local stack:

   - `docker compose -f deploy/docker/docker-compose.yml up --build`

3. Services:

   - API Gateway: `http://localhost:8000`
   - Orchestrator: `http://localhost:8001`
   - Memory: `http://localhost:8002`
   - Tool Router: `http://localhost:8003`
   - Grafana: `http://localhost:3000`
   - Prometheus: `http://localhost:9090`
   - Dashboard: `http://localhost:5173`

## Core Capabilities

- Dynamic task delegation and async orchestration
- Reflection loop with evaluator-based quality checks
- RAG context injection with hybrid retrieval strategy
- MCP protocol integration for tool interoperability
- Event-driven communication through Redis streams/queues
- Enterprise authn/authz and audit trails

## Example Workflow

`POST /v1/workflows/run`

```json
{
  "goal": "Analyze support ticket trends, summarize root causes, and create a mitigation plan",
  "constraints": ["use internal KB", "cite source snippets"],
  "max_iterations": 3
}
```

Expected orchestration:

1. Planner decomposes objective
2. Research retrieves evidence from RAG + web/API tools
3. Execution composes deliverables and tool outputs
4. Evaluator checks factuality/quality and requests revision if needed
5. Memory agent persists outcomes + indexed learnings

## Security

- JWT auth with signed tokens
- RBAC policy checks on routes/tools
- API rate limiting middleware
- Input/output guardrails (prompt injection, PII leakage checks)
- Secret references through environment or secret manager bindings
- Immutable audit log events

## CI/CD

GitHub Actions includes:

- Lint + type checks + tests
- Container image build and push
- IaC validation
- Kubernetes manifest validation

## Status

This scaffold is intentionally enterprise-shaped and implementation-ready:

- Includes runnable service skeletons and data contracts
- Enables incremental hardening for production environments
- Designed for extension by platform and ML engineering teams
