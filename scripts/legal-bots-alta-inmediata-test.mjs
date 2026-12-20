// Candado: «Alta inmediata» en privacidad v1.36 de neuri.bots, ES/EN, en revisión de abogado (legal/draft-bots-18dic).
import { readFileSync } from "node:fs";
const C = [
  ["sigue-disponible/privacidad/index.html", ["Versión 1.38 (vigente", "data-privacy-alta-inmediata", "vence a las 24 horas", "<b>v1.36 · 18-dic-2026:</b>", "En revisión de abogado"]],
  ["en/still-available/privacy/index.html", ["Version 1.38 (in force", "data-privacy-alta-inmediata", "expires after 24 hours", "<b>v1.36 · Dec 18, 2026:</b>", "Under attorney review"]],
];
let f = 0;
for (const [p, t] of C) {
  const s = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!s.includes(x)) { f++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (!f) console.log("✓ Alta inmediata en privacidad (ES/EN)");
process.exit(f ? 1 : 0);
