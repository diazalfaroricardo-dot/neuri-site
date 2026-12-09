// legal-diario (1-dic-2026): términos v0.24 de neuri.bots, ES/EN, en revisión de abogado.
// Candado: sección 2 dice que el asistente no es un servicio de emergencias (no conecta al 911) y el
// registro de cambios marca v0.19–v0.21 (términos) y v1.21–v1.22 (privacidad) como «En revisión de abogado».
// Uso: node scripts/legal-bots-emergencias-test.mjs
import { readFileSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const pages = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.31.", "<b>v0.24 · 1-dic-2026:</b>", "data-terms-emergencias", "<b>No es un servicio de emergencias.</b>", "no llama ni conecta al 911", "la prueba empieza ese día. En revisión de abogado.", "fuera de México. En revisión de abogado.", "por etapas. En revisión de abogado.</li><li><b>v0.18"] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.31.", "<b>v0.24 · Dec 1, 2026:</b>", "data-terms-emergencias", "<b>Not an emergency service.</b>", "does not call or connect to 911", "the trial starts that day. Under attorney review.", "outside Mexico. Under attorney review.", "in stages. Under attorney review.</li><li><b>v0.18"] },
  { p: "sigue-disponible/privacidad/index.html", t: ["referencias de México. En revisión de abogado.", "tabla de proveedores. En revisión de abogado."] },
  { p: "en/still-available/privacy/index.html", t: ["Mexican references removed. Under attorney review.", "provider table. Under attorney review."] },
];
for (const { p, t } of pages) {
  const html = readFileSync(join(root, p), "utf8");
  for (const s of t) if (!html.includes(s)) { console.error(`✗ ${p}: falta «${s}»`); fail++; }
}
if (fail) process.exit(1);
console.log("✓ términos v0.24 de neuri.bots: no es servicio de emergencias y v0.19–v0.21 / v1.21–v1.22 en revisión de abogado (ES/EN)");
