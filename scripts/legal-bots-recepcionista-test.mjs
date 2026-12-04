// Candado: términos v0.29 y privacidad v1.27 de neuri.bots dicen la Recepcionista con IA (ES/EN), apagada y en revisión de abogado.
import { readFileSync } from "node:fs";
import { join } from "node:path";
const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const pages = [
  { p: "sigue-disponible/terminos/index.html", t: ["<b>Recepcionista con IA</b> (opcional; aplica cuando la función esté disponible)", "es un asistente de IA, no una persona", "<b>v0.29 · 4-dic-2026:</b>", "US$49 al mes e incluye 80 minutos"] },
  { p: "en/still-available/terms/index.html", t: ["<b>AI receptionist</b> (optional; applies once the feature is available)", "it is an AI assistant, not a person", "<b>v0.29 · Dec 4, 2026:</b>", "US$49 a month and includes 80 minutes"] },
  { p: "sigue-disponible/privacidad/index.html", t: ["<b>Recepcionista con IA</b> (opcional; aplica cuando la función esté disponible)", "<b>v1.27 · 4-dic-2026:</b>"] },
  { p: "en/still-available/privacy/index.html", t: ["<b>AI receptionist</b> (optional; applies once the feature is available)", "<b>v1.27 · Dec 4, 2026:</b>"] },
];
for (const { p, t } of pages) {
  const h = readFileSync(join(root, p), "utf8");
  for (const s of t) if (!h.includes(s)) { console.error(`✗ ${p}: falta «${s}»`); fail++; }
}
if (fail) process.exit(1);
console.log("✓ términos v0.29 y privacidad v1.27 de neuri.bots: Recepcionista con IA (ES/EN), apagada, en revisión de abogado");
