import { useMemo } from "react";

export function App() {
  const metrics = useMemo(
    () => [
      { label: "Workflow Success Rate", value: "98.2%" },
      { label: "Avg Agent Latency", value: "1.42s" },
      { label: "Hallucination Flag Rate", value: "1.1%" },
      { label: "Token Usage (24h)", value: "12.4M" },
    ],
    []
  );

  return (
    <main className="container">
      <h1>Enterprise Multi-Agent AI OS</h1>
      <p className="subtitle">Live operational view of autonomous agent workflows</p>

      <section className="grid">
        {metrics.map((item) => (
          <article key={item.label} className="card">
            <h3>{item.label}</h3>
            <p>{item.value}</p>
          </article>
        ))}
      </section>

      <section className="panel">
        <h2>Workflow Visualization</h2>
        <p>Planner -> Research -> Tool Router -> Execution -> Evaluator -> Memory</p>
      </section>

      <section className="panel">
        <h2>Real-Time Logs</h2>
        <pre>[10:41:11] Workflow run started{"\n"}[10:41:13] Tool Router selected websearch{"\n"}[10:41:15] Evaluation passed</pre>
      </section>
    </main>
  );
}
