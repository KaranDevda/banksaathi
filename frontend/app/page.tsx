"use client";
import { useRef, useState } from "react";

const API = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

type Source = { n: number; title: string; section?: string; url: string; date?: string; text: string };
type Msg = {
  role: "user" | "assistant"; content: string; sources?: Source[]; queryId?: number | null;
  error?: boolean; rated?: number; debug?: any;
};

const EXAMPLES = [
  "What documents are needed for KYC?",
  "यूपीआई से गलत खाते में पैसे चले गए तो क्या करें?",
  "UPI se galat account mein paise chale gaye, ab kya karu?",
  "How do I complain to the RBI Ombudsman?",
];

export default function Home() {
  const [msgs, setMsgs] = useState<Msg[]>([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [panel, setPanel] = useState<Source | null>(null);
  const [debug, setDebug] = useState(false);
  const bottom = useRef<HTMLDivElement>(null);

  const update = (fn: (m: Msg) => Msg) =>
    setMsgs((prev) => prev.map((m, i) => (i === prev.length - 1 ? fn(m) : m)));

  async function send(q: string) {
    q = q.trim();
    if (!q || busy) return;
    const history = msgs.filter((m) => !m.error).slice(-4).map((m) => ({ role: m.role, content: m.content }));
    setMsgs((p) => [...p, { role: "user", content: q }, { role: "assistant", content: "" }]);
    setInput(""); setBusy(true);
    try {
      const res = await fetch(`${API}/chat`, {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: q, history }),
      });
      if (res.status === 429) throw new Error("You're asking too fast (or the daily limit was reached). Please wait a bit and try again.");
      if (!res.ok || !res.body) throw new Error("Something went wrong on the server. Please try again.");
      const reader = res.body.getReader(); const dec = new TextDecoder(); let buf = "";
      for (;;) {
        const { value, done } = await reader.read(); if (done) break;
        buf += dec.decode(value, { stream: true });
        const parts = buf.split("\n\n"); buf = parts.pop() ?? "";
        for (const p of parts) {
          const ev = /event: (\w+)/.exec(p)?.[1]; const data = /data: ([\s\S]*)/.exec(p)?.[1];
          if (!ev || !data) continue; const d = JSON.parse(data);
          if (ev === "sources") update((m) => ({ ...m, sources: d.sources }));
          else if (ev === "token") update((m) => ({ ...m, content: m.content + d.text }));
          else if (ev === "done") update((m) => ({ ...m, content: d.answer || "No answer was produced. Please rephrase.", queryId: d.query_id, debug: d }));
          else if (ev === "error") throw new Error(d.message);
        }
      }
    } catch (e: any) {
      const msg = e instanceof TypeError ? "Can't reach the BankSaathi server right now. Please try again shortly." : e.message;
      update((m) => ({ ...m, content: msg, error: true }));
    } finally { setBusy(false); setTimeout(() => bottom.current?.scrollIntoView({ behavior: "smooth" }), 50); }
  }

  async function rate(i: number, rating: number) {
    const id = msgs[i].queryId; if (!id) return;
    setMsgs((p) => p.map((m, j) => (j === i ? { ...m, rated: rating } : m)));
    fetch(`${API}/feedback`, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query_id: id, rating }) }).catch(() => {});
  }

  function render(m: Msg) {
    const parts = m.content.split(/(\[\d+\])/g);
    return parts.map((p, i) => {
      const n = /^\[(\d+)\]$/.exec(p)?.[1];
      const src = n && m.sources?.find((s) => s.n === Number(n));
      return src ? (
        <button key={i} onClick={() => setPanel(src)}
          className="inline-block align-baseline mx-0.5 px-1.5 text-xs rounded bg-blue-100 text-blue-800 hover:bg-blue-200">{n}</button>
      ) : <span key={i}>{p}</span>;
    });
  }

  return (
    <div className="max-w-5xl mx-auto px-4 py-6 flex gap-4">
      <div className="flex-1 min-w-0">
        {msgs.length === 0 && (
          <div className="text-center py-10">
            <h1 className="text-2xl font-semibold mb-2">Ask about Indian banking</h1>
            <p className="text-slate-600 mb-6">English, हिन्दी or Hinglish — answers cite official RBI, NPCI and DICGC documents.</p>
            <div className="grid sm:grid-cols-2 gap-2">
              {EXAMPLES.map((e) => (
                <button key={e} onClick={() => send(e)} className="text-left p-3 bg-white border rounded-lg hover:border-blue-400">{e}</button>
              ))}
            </div>
          </div>
        )}
        <div className="space-y-4">
          {msgs.map((m, i) => (
            <div key={i} className={m.role === "user" ? "text-right" : ""}>
              <div className={`inline-block max-w-full text-left rounded-lg px-4 py-3 whitespace-pre-wrap ${
                m.role === "user" ? "bg-blue-600 text-white" : m.error ? "bg-red-50 text-red-800 border border-red-200" : "bg-white border"}`}>
                {m.role === "assistant" && !m.content && busy ? <span className="animate-pulse">Searching official documents…</span> : render(m)}
              </div>
              {m.role === "assistant" && m.queryId && (
                <div className="mt-1 text-sm text-slate-500 space-x-2">
                  <button disabled={!!m.rated} onClick={() => rate(i, 1)} className={m.rated === 1 ? "opacity-100" : "opacity-60 hover:opacity-100"}>👍</button>
                  <button disabled={!!m.rated} onClick={() => rate(i, -1)} className={m.rated === -1 ? "opacity-100" : "opacity-60 hover:opacity-100"}>👎</button>
                  {debug && m.debug && <span className="text-xs">first token {m.debug.first_token_ms}ms · {JSON.stringify(m.debug.timings)}</span>}
                </div>
              )}
            </div>
          ))}
          <div ref={bottom} />
        </div>
        <form onSubmit={(e) => { e.preventDefault(); send(input); }} className="sticky bottom-0 bg-slate-50 pt-3 flex gap-2">
          <input value={input} onChange={(e) => setInput(e.target.value)} maxLength={500} placeholder="Ask your question…"
            className="flex-1 border rounded-lg px-3 py-2 bg-white" />
          <button disabled={busy} className="px-4 rounded-lg bg-blue-600 text-white disabled:opacity-50">Send</button>
        </form>
        <label className="text-xs text-slate-500 mt-2 inline-flex gap-1 items-center">
          <input type="checkbox" checked={debug} onChange={(e) => setDebug(e.target.checked)} /> Debug timings
        </label>
      </div>
      {panel && (
        <aside className="fixed inset-0 sm:static sm:w-80 bg-white border rounded-lg p-4 overflow-y-auto sm:max-h-[80vh] z-10">
          <div className="flex justify-between items-start mb-2">
            <div className="font-medium text-sm">[{panel.n}] {panel.title}</div>
            <button onClick={() => setPanel(null)} className="text-slate-500">✕</button>
          </div>
          <div className="text-xs text-slate-500 mb-2">{panel.section}{panel.date ? ` · ${panel.date}` : ""}</div>
          <p className="text-sm whitespace-pre-wrap mb-3">{panel.text}</p>
          <a href={panel.url} target="_blank" rel="noreferrer" className="text-sm text-blue-700 hover:underline">Open official page ↗</a>
        </aside>
      )}
    </div>
  );
}
