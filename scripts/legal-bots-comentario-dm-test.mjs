// Candado: términos v0.30 y privacidad v1.28 de neuri.bots dicen comentario→DM y saludo a seguidores (ES/EN), apagados y en revisión de abogado.
import { readFileSync } from "node:fs";
import { join } from "node:path";
const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const pages = [
  { p: "sigue-disponible/terminos/index.html", t: ["data-terms-comentario-dm", "data-terms-seguidor-dm", "<b>v0.30 · 8-dic-2026:</b>", "tope de 150 comentarios", "aplica cuando la función esté disponible"] },
  { p: "en/still-available/terms/index.html", t: ["data-terms-comentario-dm", "data-terms-seguidor-dm", "<b>v0.30 · Dec 8, 2026:</b>", "cap of 150 comments", "applies once the feature is available"] },
  { p: "sigue-disponible/privacidad/index.html", t: ["data-privacy-comentario-dm", "<b>v1.28 · 8-dic-2026:</b>", "Versión 1.29 (vigente"] },
  { p: "en/still-available/privacy/index.html", t: ["data-privacy-comentario-dm", "<b>v1.28 · Dec 8, 2026:</b>", "Version 1.29 (in force"] },
];
for (const { p, t } of pages) {
  const h = readFileSync(join(root, p), "utf8");
  for (const s of t) if (!h.includes(s)) { console.error(`✗ ${p}: falta «${s}»`); fail++; }
}
if (fail) process.exit(1);
console.log("✓ términos v0.30 y privacidad v1.28 de neuri.bots: comentario→DM y seguidores (ES/EN), apagados, en revisión de abogado");
