// Candado: términos v0.31 (referidos con tope) y privacidad v1.29 (origen del alta y sitio opcional) de neuri.bots, ES/EN, en revisión de abogado.
import { readFileSync } from "node:fs";
import { join } from "node:path";
const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const pages = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.32", "data-terms-referidos-tope", "<b>v0.31 · 9-dic-2026:</b>", "nunca pasa de lo que ese negocio pagó", "aplica cuando la función esté disponible", "En revisión de abogado"] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.32", "data-terms-referidos-tope", "<b>v0.31 · Dec 9, 2026:</b>", "never exceeds what that business paid", "applies once the feature is available", "Under attorney review"] },
  { p: "sigue-disponible/privacidad/index.html", t: ["Versión 1.29 (vigente", "data-privacy-alta-origen", "<b>v1.29 · 9-dic-2026:</b>", "utm_source", "solo el dominio del sitio", "sitio o tienda", "En revisión de abogado"] },
  { p: "en/still-available/privacy/index.html", t: ["Version 1.29 (in force", "data-privacy-alta-origen", "<b>v1.29 · Dec 9, 2026:</b>", "utm_source", "only the domain of the site", "website or store", "Under attorney review"] },
];
for (const { p, t } of pages) {
  const h = readFileSync(join(root, p), "utf8");
  for (const s of t) if (!h.includes(s)) { console.error(`✗ ${p}: falta «${s}»`); fail++; }
}
if (fail) process.exit(1);
console.log("✓ términos v0.31 y privacidad v1.29 de neuri.bots: referidos con tope y origen del alta (ES/EN), en revisión de abogado");
