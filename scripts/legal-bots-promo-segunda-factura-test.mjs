// Candado: términos v0.32 de neuri.bots — promoción «segunda factura gratis», ES/EN, en revisión de abogado (draft-bots-10dic).
import { readFileSync } from "node:fs";
const checks = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.32", "data-terms-promo-segunda-factura", "<b>v0.32 · 10-dic-2026:</b>", "una sola vez por negocio", "aplica cuando la función esté disponible", "En revisión de abogado"] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.32", "data-terms-promo-segunda-factura", "<b>v0.32 · Dec 10, 2026:</b>", "once per business", "applies once the feature is available", "Under attorney review"] },
];
let bad = 0;
for (const c of checks) { const s = readFileSync(c.p, "utf8"); for (const t of c.t) if (!s.includes(t)) { console.error(`✗ ${c.p}: falta «${t}»`); bad++; } }
if (bad) process.exit(1);
console.log("✓ términos v0.32 de neuri.bots: promoción de segunda factura (ES/EN), en revisión de abogado");
