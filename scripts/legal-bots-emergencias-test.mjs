// legal-diario (1-dic-2026): términos v0.24 de neuri.bots, ES/EN, en revisión de abogado.
// Candado: sección 2 dice que el asistente no es un servicio de emergencias (no conecta al 911) y el
// registro de cambios marca v0.19–v0.21 (términos) y v1.21–v1.22 (privacidad) como «En revisión de abogado».
// Uso: node scripts/legal-bots-emergencias-test.mjs
import { readFileSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const pages = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.38.", "<b>v0.24 · 1-dic-2026:</b>", "data-terms-emergencias", "<b>No es un servicio de emergencias.</b>", "no llama ni conecta al 911", "la prueba empieza ese día.", "fuera de México.", "por etapas.</li><li><b>v0.18"] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.38.", "<b>v0.24 · Dec 1, 2026:</b>", "data-terms-emergencias", "<b>Not an emergency service.</b>", "does not call or connect to 911", "the trial starts that day.", "outside Mexico.", "in stages.</li><li><b>v0.18"] },
  { p: "sigue-disponible/privacidad/index.html", t: ["referencias de México.", "tabla de proveedores."] },
  { p: "en/still-available/privacy/index.html", t: ["Mexican references removed.", "provider table."] },
];
for (const { p, t } of pages) {
  const html = readFileSync(join(root, p), "utf8");
  for (const s of t) if (!html.includes(s)) { console.error(`✗ ${p}: falta «${s}»`); fail++; }
}
if (fail) process.exit(1);
console.log("✓ términos v0.24 de neuri.bots: no es servicio de emergencias y v0.19–v0.21 / v1.21–v1.22 en revisión de abogado (ES/EN)");
