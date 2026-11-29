const BASE = (import.meta.env.VITE_API_URL || "http://localhost:8000").replace(/\/$/, "");
async function call(path, opts = {}, tries = 1) {
  for (let i = 0; i < tries; i++) {
    try {
      const r = await fetch(BASE + path, opts);
      if (r.status === 502 || r.status === 503 && path === "/health") throw new Error("waking");
      const data = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(typeof data.detail === "string" ? data.detail : "Something went wrong. Please try again.");
      return data;
    } catch (e) {
      if (i === tries - 1) throw new Error(e.message === "waking" || e.message === "Failed to fetch" ? "The server is still waking up. Give it a minute and try again." : e.message);
      await new Promise(r => setTimeout(r, 5000));
    }
  }
}
const json = body => ({ method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
const form = obj => { const f = new FormData(); Object.entries(obj).forEach(([k, v]) => v != null && f.append(k, v)); return { method: "POST", body: f }; };
export const api = {
  wake: () => call("/health", {}, 14),           // Render free tier sleeps; retry ~70s
  cases: () => call("/cases"), traits: () => call("/traits"),
  start: b => call("/sessions?student_first=true", json(b)), openingAudio: id => call(`/sessions/${id}/opening_audio`),
  guidance: id => call(`/sessions/${id}/guidance`, { method: "POST" }),
  turn: (id, text, audio) => call(`/sessions/${id}/turn`, form({ text, audio, fast: "true" })),
  finish: id => call(`/sessions/${id}/finish`, { method: "POST" }),
  examine: id => call(`/sessions/${id}/examine`, { method: "POST" }),
  differential: id => call(`/sessions/${id}/differential`, { method: "POST" }),
  review: id => call(`/sessions/${id}/review`),
  history: () => call("/history"), savedReport: id => call(`/history/${id}/report`), progress: () => call("/progress"),
};
let cur = null;
export function stopAudio() { try { cur?.pause(); } catch {} try { window.speechSynthesis?.cancel(); } catch {} }
// Plays the server voice; if that is missing or blocked, falls back to the browser's own voice.
export async function speak(b64, text, on = {}) {
  stopAudio();
  if (b64) {
    try {
      cur = new Audio("data:audio/mpeg;base64," + b64);
      cur.onended = cur.onerror = () => on.end?.();
      await cur.play(); on.start?.(); return "audio";
    } catch {}
  }
  if (text && "speechSynthesis" in window) {
    const u = new SpeechSynthesisUtterance(text); u.rate = 0.95;
    u.onstart = () => on.start?.(); u.onend = u.onerror = () => on.end?.();
    speechSynthesis.speak(u); return "voice";
  }
  return "none";
}
