// bots-google-respuestas-claras-1218: en la página de citas (ES/EN) cada pregunta del FAQPage se ve en la
// página con la misma respuesta, y ninguna promete TikTok ni SMS como ya disponibles.
// Lee los archivos del repo: puede correr antes de publicar.
import { readFileSync } from "node:fs";
const txt = (s) => s.replace(/<[^>]+>/g, "").trim();
let fail = 0;
for (const [f, etapas] of [
  ["sigue-disponible/citas/index.html", /TikTok y los mensajes de texto \(SMS\) se van encendiendo por etapas/],
  ["en/still-available/appointments/index.html", /TikTok and text messages \(SMS\) are being turned on in stages/],
]) {
  const h = readFileSync(new URL(`../${f}`, import.meta.url), "utf8");
  const ld = [...h.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/gs)].map((m) => JSON.parse(m[1])).find((j) => j["@type"] === "FAQPage");
  const vis = new Map([...h.matchAll(/<details><summary>(.*?)<\/summary><p>(.*?)<\/p><\/details>/gs)].map((m) => [txt(m[1]), txt(m[2])]));
  const mal = (ld?.mainEntity ?? []).filter((q) => vis.get(q.name) !== q.acceptedAnswer.text).map((q) => q.name);
  const ok = ld?.mainEntity.length === 5 && vis.size === 5 && !mal.length && etapas.test(h);
  if (!ok) fail++;
  console.log(`${ok ? "OK " : "FALLA"} ${f} · ${vis.size} preguntas${mal.length ? ` · distintas: ${mal.join(" | ")}` : ""}`);
}
process.exit(fail ? 1 : 0);
