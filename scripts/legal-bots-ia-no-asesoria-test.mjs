// Candado: «La IA no da consejos» y «Prueba de 7 días sin tarjeta» en términos v0.36 de neuri.bots, ES/EN, en revisión de abogado (legal/draft-bots-ia-no-asesoria).
import { readFileSync } from "node:fs";
const C = [
  ["sigue-disponible/terminos/index.html", ["Versión 0.36", "data-terms-ia-no-asesoria", "data-terms-sin-tarjeta", "<b>v0.36 · 19-dic-2026:</b>", "En revisión de abogado"]],
  ["en/still-available/terms/index.html", ["Version 0.36", "data-terms-ia-no-asesoria", "data-terms-sin-tarjeta", "<b>v0.36 · Dec 19, 2026:</b>", "Under attorney review"]],
];
let f = 0;
for (const [p, t] of C) {
  const s = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!s.includes(x)) { f++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (!f) console.log("✓ IA sin consejos y 7 días sin tarjeta en términos (ES/EN)");
process.exit(f ? 1 : 0);
