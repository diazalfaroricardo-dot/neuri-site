// Candado: términos v0.33 de neuri.bots — «Si no se puede cobrar tu plan» (§5) y «Bandeja para contestar» (§9), ES/EN, en revisión de abogado.
import { readFileSync } from "node:fs";
const root = new URL("..", import.meta.url).pathname;
let f = 0;
const casos = [
  ["sigue-disponible/terminos/index.html", ["Versión 0.34", "data-terms-cobro-fallido", "data-terms-bandeja", "al día 3 y al día 7", "el día 8 pausamos", "<b>v0.33 · 13-dic-2026:</b>", "En revisión de abogado"]],
  ["en/still-available/terms/index.html", ["Version 0.34", "data-terms-cobro-fallido", "data-terms-bandeja", "on day 3 and day 7", "on day 8 we softly pause", "<b>v0.33 · Dec 13, 2026:</b>", "Under attorney review"]],
  ["sigue-disponible/privacidad/index.html", ["Versión 1.33", "<b>v1.30 · 13-dic-2026:</b>", "SHA-256"]],
  ["en/still-available/privacy/index.html", ["Version 1.33", "<b>v1.30 · Dec 13, 2026:</b>", "SHA-256"]],
];
for (const [p, ts] of casos) { const s = readFileSync(root + p, "utf8"); for (const t of ts) if (!s.includes(t)) { console.log("FALLA", p, t); f++; } }
if (!f) console.log("✓ términos v0.33 y privacidad v1.33 de neuri.bots (ES/EN)");
process.exit(f ? 1 : 0);
