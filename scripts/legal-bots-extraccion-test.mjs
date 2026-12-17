// Candado: «Uso de las respuestas de la IA» en términos v0.35 de neuri.bots, ES/EN, en revisión de abogado (legal/draft-bots-17dic).
import { readFileSync } from "node:fs";
const C = [
  ["sigue-disponible/terminos/index.html", ["Versión 0.35", "data-terms-extraccion", "<b>v0.35 · 17-dic-2026:</b>", "En revisión de abogado"]],
  ["en/still-available/terms/index.html", ["Version 0.35", "data-terms-extraccion", "<b>v0.35 · Dec 17, 2026:</b>", "Under attorney review"]],
];
let f = 0;
for (const [p, t] of C) {
  const s = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!s.includes(x)) { f++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (!f) console.log("✓ Uso de respuestas de la IA en términos (ES/EN)");
process.exit(f ? 1 : 0);
