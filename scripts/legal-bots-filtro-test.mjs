// bots-cumplimiento-salida-1201 (1-dic-2026): términos v0.25 de neuri.bots, ES/EN, en revisión de abogado.
// El filtro de cumplimiento es una ayuda, no una garantía; el negocio responde por lo que configura y
// Neuri LLC no responde por cuentas limitadas o cerradas por las plataformas.
import { readFileSync } from "node:fs";

const casos = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.27.", "<b>v0.25 · 1-dic-2026:</b>", "data-terms-filtro", "<b>Filtro de cumplimiento: una ayuda, no una garantía.</b>", "sd.neuri.tech/reglas?lang=es", "Neuri LLC no responde por contenido quitado", "Tú eres responsable de lo que configuras"] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.27.", "<b>v0.25 · Dec 1, 2026:</b>", "data-terms-filtro", "<b>Compliance filter: a help, not a guarantee.</b>", "sd.neuri.tech/reglas?lang=en", "Neuri LLC is not liable for removed content", "You are responsible for everything you set up"] },
];
let mal = 0;
for (const c of casos) {
  const h = readFileSync(c.p, "utf8");
  for (const t of c.t) if (!h.includes(t)) { console.error(`✗ ${c.p}: falta «${t}»`); mal++; }
  const i = h.indexOf("data-terms-filtro");
  const p = h.slice(i, h.indexOf("</p>", i));
  if (!/(En revisión de abogado|Under attorney review)/.test(p)) { console.error(`✗ ${c.p}: el párrafo del filtro no dice «en revisión de abogado»`); mal++; }
}
if (mal) process.exit(1);
console.log("✓ términos v0.25 de neuri.bots: filtro de cumplimiento = ayuda, no garantía; responsabilidad del negocio (ES/EN)");
