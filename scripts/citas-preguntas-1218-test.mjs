// bots-google-respuestas-claras-1218: en la página de citas (ES/EN) cada pregunta del FAQPage se ve en la
// página con la misma respuesta, y los canales dicen lo mismo que la landing y /estado: comentarios de
// TikTok activos y SMS «pronto» (sitio-copy-tiktok-sms-1222). Ya no dice «por etapas».
// Lee los archivos del repo: puede correr antes de publicar.
import { readFileSync } from "node:fs";
const txt = (s) => s.replace(/<[^>]+>/g, "").trim();
let fail = 0;
for (const [f, etapas, viejo] of [
  ["sigue-disponible/citas/index.html", /En TikTok ya contesta los comentarios\. Los mensajes de texto \(SMS\) llegan pronto/, /por etapas/],
  ["en/still-available/appointments/index.html", /On TikTok it already answers comments\. Text messages \(SMS\) are coming soon/, /in stages/],
]) {
  const h = readFileSync(new URL(`../${f}`, import.meta.url), "utf8");
  const ld = [...h.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/gs)].map((m) => JSON.parse(m[1])).find((j) => j["@type"] === "FAQPage");
  const vis = new Map([...h.matchAll(/<details><summary>(.*?)<\/summary><p>(.*?)<\/p><\/details>/gs)].map((m) => [txt(m[1]), txt(m[2])]));
  const mal = (ld?.mainEntity ?? []).filter((q) => vis.get(q.name) !== q.acceptedAnswer.text).map((q) => q.name);
  const ok = ld?.mainEntity.length === 5 && vis.size === 5 && !mal.length && (h.match(new RegExp(etapas.source, "g")) ?? []).length === 2 && !viejo.test(h);
  if (!ok) fail++;
  console.log(`${ok ? "OK " : "FALLA"} ${f} · ${vis.size} preguntas${mal.length ? ` · distintas: ${mal.join(" | ")}` : ""}`);
}
process.exit(fail ? 1 : 0);
