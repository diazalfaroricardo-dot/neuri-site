// A249: la FAQ «¿Me cobran por cada mensaje o cliente?» existe en las 3 copias (JSON-LD, HTML, datos JS) ES/EN
// y el tope que promete (1,000 al día) es el mismo que usa el servidor (packages/sd-setup META_DAILY_CAP).
// bots-precio-sentimiento-1217: las 3 copias dicen también el tope de respuestas con IA (200 al día,
// CLAUDE_DAILY_CAP del servidor) y qué pasa después (contesta lo sencillo y le pasa lo demás al dueño).
// Uso: node scripts/faq-precio-fijo-test.mjs [--live]
import { readFileSync, existsSync } from "node:fs";
import { landingSource } from "./landing-src.mjs";
import { homedir } from "node:os";
const live = process.argv.includes("--live");
const pages = [
  ["sigue-disponible/index.html", "¿Me cobran por cada mensaje o cliente?", "1,000 mensajes al día", "tu plan incluye 200 respuestas escritas con IA al día (las preguntas que tu hoja no resuelve); después sigue contestando lo sencillo con tu hoja, como si sigue disponible, precio o entrega, y lo demás te lo pasa a ti."],
  ["en/still-available/index.html", "Do you charge per message or per contact?", "1,000 messages a day", "your plan includes 200 AI-written replies a day (the questions your sheet doesn’t answer); after that it keeps answering the simple ones from your sheet, like availability, price or delivery, and hands the rest to you."],
];
let fail = 0;
for (const [p, q, cap, ia] of pages) {
  const html = await landingSource(p, live);
  const n = html.split(q).length - 1;
  const nIa = html.split(ia).length - 1;
  const ok = n === 3 && html.includes(cap) && nIa === 3;
  if (!ok) fail++;
  console.log(`${ok ? "OK   " : "FALLA"} ${p}${live ? " (en vivo)" : ""} · ${n}/3 copias · tope ${html.includes(cap) ? "✓" : "✗"} · tope IA ${nIa}/3`);
}
const send = `${homedir()}/neuri-bazar/packages/sd-setup/src/meta/send.ts`;
if (existsSync(send)) {
  const m = readFileSync(send, "utf8").match(/META_DAILY_CAP = ([\d_]+)/);
  const v = m ? Number(m[1].replace(/_/g, "")) : NaN;
  const ok = v === 1000;
  if (!ok) fail++;
  console.log(`${ok ? "OK   " : "FALLA"} servidor META_DAILY_CAP = ${v} (la FAQ dice 1,000)`);
}
const eng = `${homedir()}/neuri-bazar/packages/sd-setup/src/engine.ts`;
if (existsSync(eng)) {
  const m = readFileSync(eng, "utf8").match(/CLAUDE_DAILY_CAP = ([\d_]+)/);
  const v = m ? Number(m[1].replace(/_/g, "")) : NaN;
  const ok = v === 200;
  if (!ok) fail++;
  console.log(`${ok ? "OK   " : "FALLA"} servidor CLAUDE_DAILY_CAP = ${v} (la FAQ dice 200)`);
}
process.exit(fail ? 1 : 0);
