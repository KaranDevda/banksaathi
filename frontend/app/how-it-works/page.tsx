import fs from "fs";
import path from "path";

export default function HowItWorks() {
  let results: any = { runs: [] };
  try { results = JSON.parse(fs.readFileSync(path.join(process.cwd(), "public", "results.json"), "utf-8")); } catch {}
  const cols: [string, string][] = [["recall@5", "Recall@5"], ["mrr", "MRR"], ["faithfulness", "Faithfulness"],
    ["correctness_pass", "Correctness"], ["refusal_accuracy", "Refusal acc."], ["latency_p95_ms", "p95 ms"], ["cost_per_query_usd", "$/query"]];
  return (
    <div className="max-w-3xl mx-auto px-4 py-8 space-y-6">
      <h1 className="text-2xl font-semibold">How BankSaathi works</h1>
      <p>Your question is rewritten into a standalone English query, searched two ways (vector meaning + keyword terms), merged with
        Reciprocal Rank Fusion, reranked by a cross-encoder, and the top 5 passages go to Claude, which must answer only from them.
        Our code then verifies every [n] citation points to a real passage.</p>
      <ol className="list-decimal pl-5 space-y-1 text-slate-700">
        <li>Understand &amp; rewrite (Claude Haiku)</li><li>Hybrid search: pgvector + Postgres full-text (top 30 each)</li>
        <li>RRF fusion (top 40)</li><li>Rerank with bge-reranker-v2-m3 (top 5)</li>
        <li>Generate with citations, only from sources</li><li>Verify citations in code; stream to you</li>
      </ol>
      <h2 className="text-xl font-semibold">Evaluation results</h2>
      {results.runs?.length ? (
        <div className="overflow-x-auto"><table className="text-sm border w-full bg-white">
          <thead><tr><th className="p-2 text-left">Run</th>{cols.map(([, l]) => <th key={l} className="p-2">{l}</th>)}</tr></thead>
          <tbody>{results.runs.map((r: any) => (
            <tr key={r.run} className="border-t"><td className="p-2">{r.run}</td>
              {cols.map(([k]) => <td key={k} className="p-2 text-center">{r.overall?.[k] ?? "–"}</td>)}</tr>))}</tbody>
        </table></div>
      ) : <p className="text-slate-500">No results published yet. Run the evals, then copy summaries into <code>public/results.json</code>.</p>}
    </div>
  );
}
