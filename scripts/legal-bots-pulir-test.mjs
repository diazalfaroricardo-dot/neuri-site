// Candado: «Pulir» en privacidad v1.35 de neuri.bots, ES/EN, en revisión de abogado (legal/gap-bots-pulir).
import { readFileSync } from "node:fs";
const C = [
  ["sigue-disponible/privacidad/index.html", ["Versión 1.37 (vigente", "data-privacy-pulir", "<b>v1.35 · 17-dic-2026:</b>", "En revisión de abogado"]],
  ["en/still-available/privacy/index.html", ["Version 1.37 (in force", "data-privacy-pulir", "<b>v1.35 · Dec 17, 2026:</b>", "Under attorney review"]],
];
let f = 0;
for (const [p, t] of C) {
  const s = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!s.includes(x)) { f++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (!f) console.log("✓ Pulir en privacidad (ES/EN)");
process.exit(f ? 1 : 0);
