# Example Workflows

## Autonomous Research-and-Execute Loop

1. Planner receives `goal` and decomposes tasks
2. Research agent performs RAG + external evidence gathering
3. Tool router picks MCP tools based on task taxonomy
4. Execution agent synthesizes output and executes approved actions
5. Evaluator checks quality and triggers retry when required
6. Memory agent persists artifacts and embeddings

## Reflection Loop

- Evaluation score below threshold => retry with revised context
- Retry budget controlled by `max_iterations`
