import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { downloadJson } from "./export";
import { Playback, reducedMotion } from "./playback";

interface CaseRow { id: string; density: number; draw: number; swiss: number; flat: number; merit: number; gain: number; retained: number }
interface Docket extends StudyData { sets: CaseRow[]; summary: { n_sets: number; retained_mean: number; ci95: [number, number] } }

const PREFS_KEY = "study-080-docket";
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const selA = document.querySelector<HTMLSelectElement>("#case-a")!;
const selB = document.querySelector<HTMLSelectElement>("#case-b")!;
const playBtn = document.querySelector<HTMLButtonElement>("#play")!;
const playState = document.querySelector<HTMLElement>("#playstate")!;
let data: Docket | undefined;
let playback: Playback | undefined;
let wired = false;

const label = (c: CaseRow) => `density ${c.density.toFixed(2)}, draw ${c.draw}`;
const byId = (id: string) => data!.sets.find((c) => c.id === id);

function rail(selected: CaseRow): string {
  const d = data!;
  const densities = [...new Set(d.sets.map((c) => c.density))];
  const W = 640, left = 56, right = 24, rowH = 34, top = 20, plotW = W - left - right;
  const H = top + rowH * densities.length + 34;
  const x = (v: number) => left + Math.max(0, Math.min(1, v)) * plotW;
  const [lo, hi] = d.summary.ci95;
  const parts: string[] = [];
  parts.push(`<rect class="band" x="${x(lo)}" y="${top - 8}" width="${x(hi) - x(lo)}" height="${rowH * densities.length + 8}"/>`);
  parts.push(`<line class="test" x1="${x(0.5)}" x2="${x(0.5)}" y1="${top - 8}" y2="${top + rowH * densities.length}"/>`);
  parts.push(`<line class="mean" x1="${x(d.summary.retained_mean)}" x2="${x(d.summary.retained_mean)}" y1="${top - 8}" y2="${top + rowH * densities.length}"/>`);
  densities.forEach((den, i) => {
    const y0 = top + i * rowH;
    parts.push(`<line class="axis" x1="${left}" x2="${W - right}" y1="${y0 + rowH / 2}" y2="${y0 + rowH / 2}"/>`);
    parts.push(`<text class="lab" x="${left - 8}" y="${y0 + rowH / 2 + 4}" text-anchor="end">${den.toFixed(2)}</text>`);
    d.sets.filter((c) => c.density === den).forEach((c) => {
      const y = y0 + 6 + (c.draw - 1) * 5;
      const on = c.id === selected.id;
      parts.push(`<line class="${on ? "tick on" : "tick"}" x1="${x(c.retained)}" x2="${x(c.retained)}" y1="${on ? y0 + 2 : y}" y2="${on ? y0 + rowH - 2 : y + 6}"/>`);
    });
  });
  const yAxis = top + rowH * densities.length + 18;
  [0, 0.5, 1].forEach((v) => parts.push(`<text class="lab" x="${x(v)}" y="${yAxis}" text-anchor="middle">${v.toFixed(1)}</text>`));
  parts.push(`<text class="lab" x="${left + plotW / 2}" y="${yAxis + 14}" text-anchor="middle">share of MERIT's gain kept by the flattened rule</text>`);
  const desc = `Share kept for ${d.sets.length} sets in ${densities.length} density rows. Mean ${d.summary.retained_mean}, 95 % interval ${lo} to ${hi}. Marked case: ${label(selected)}, share ${selected.retained.toFixed(3)}.`;
  return `<svg viewBox="0 0 ${W} ${H + 14}" role="img" aria-label="${desc}">${parts.join("")}</svg>`;
}

function reading(c: CaseRow): string {
  if (c.retained >= 0.999) return `In ${label(c)} the flattened rule keeps all of the gain: it sits outside the lottery band.`;
  if (c.retained <= 0.001) return `In ${label(c)} the flattened rule keeps none of the gain: it sits in the split inside the lottery band.`;
  return `In ${label(c)} the flattened rule keeps ${c.retained.toFixed(3)} of the gain, so both parts contribute.`;
}

function show(): void {
  const a = byId(selA.value) ?? data!.sets[0];
  const b = byId(selB.value) ?? data!.sets[1];
  const rows: [string, (c: CaseRow) => string][] = [
    ["Swiss NSF rule", (c) => c.swiss.toFixed(4)],
    ["Flattened rule", (c) => c.flat.toFixed(4)],
    ["MERIT", (c) => c.merit.toFixed(4)],
    ["Gain, MERIT minus Swiss NSF", (c) => c.gain.toFixed(4)],
    ["Share of gain kept", (c) => c.retained.toFixed(3)],
  ];
  document.querySelector("#head-a")!.textContent = `A: ${label(a)}`;
  document.querySelector("#head-b")!.textContent = `B: ${label(b)}`;
  document.querySelector("#case-rows")!.innerHTML = rows.map(([name, f]) => `<tr><th scope="row">${name}</th><td>${f(a)}</td><td>${f(b)}</td></tr>`).join("");
  document.querySelector("#reading")!.textContent = `${reading(a)} ${reading(b)}`;
  document.querySelector("#rail")!.innerHTML = rail(a);
  document.querySelector("#saved-case")!.textContent = `${label(a)}: Swiss NSF ${a.swiss.toFixed(4)}, flattened ${a.flat.toFixed(4)}, MERIT ${a.merit.toFixed(4)}, share kept ${a.retained.toFixed(3)}`;
  writePrefs(PREFS_KEY, { a: a.id, b: b.id });
}

function render(d: Docket): void {
  data = d;
  const opts = d.sets.map((c) => `<option value="${c.id}">${label(c)}</option>`).join("");
  selA.innerHTML = opts;
  selB.innerHTML = opts;
  const prefs = readPrefs(PREFS_KEY, { a: d.sets[0].id, b: d.sets[d.sets.length - 1].id });
  selA.value = byId(String(prefs.a)) ? String(prefs.a) : d.sets[0].id;
  selB.value = byId(String(prefs.b)) ? String(prefs.b) : d.sets[d.sets.length - 1].id;
  if (!wired) {
    wired = true;
    selA.addEventListener("change", show);
    selB.addEventListener("change", show);
    document.querySelector("#export")!.addEventListener("click", () => {
      const a = byId(selA.value)!, b = byId(selB.value)!;
      downloadJson(`case-note-${a.id}-vs-${b.id}.json`, { kind: "case-note", cases: [a, b], retained_difference: Number((a.retained - b.retained).toFixed(3)) }, data!, ["C1", "C2", "C5"]);
    });
    playback = new Playback(d.sets.length, 600, (i) => { selA.value = data!.sets[i].id; show(); }, (s) => {
      playState.textContent = s;
      playBtn.textContent = s === "playing" ? "Pause" : "Step through the 30 sets";
    });
    playBtn.addEventListener("click", () => { if (playState.textContent === "playing") playback!.pause(); else playback!.play(); });
    const syncMotion = () => { playBtn.hidden = reducedMotion.matches; };
    reducedMotion.addEventListener("change", syncMotion);
    syncMotion();
  }
  show();
}

async function start(): Promise<void> {
  status.hidden = false;
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    const d = (await loadData()) as Docket;
    if (!Array.isArray(d.sets) || d.sets.length === 0 || !d.summary) throw new Error("no sets");
    render(d);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
    status.classList.add("visually-quiet");
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
