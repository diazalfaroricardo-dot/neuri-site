// Candado: CRM del dueño en términos v0.34 y privacidad v1.31 de neuri.bots, ES/EN, en revisión de abogado.
import { readFileSync } from "node:fs";
const C = [
  ["sigue-disponible/privacidad/index.html", ["data-privacy-crm", "No mandamos contactos de SMS, TikTok, Telegram", "<b>v1.31 · 15-dic-2026:</b>"]],
  ["en/still-available/privacy/index.html", ["data-privacy-crm", "We don't send contacts from SMS, TikTok, Telegram", "<b>v1.31 · Dec 15, 2026:</b>"]],
  ["sigue-disponible/terminos/index.html", ["data-terms-crm", "solo agregamos la nota", "<b>v0.34 · 15-dic-2026:</b>"]],
  ["en/still-available/terms/index.html", ["data-terms-crm", "we only add the note", "<b>v0.34 · Dec 15, 2026:</b>"]],
];
let f = 0;
for (const [p, t] of C) {
  const s = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!s.includes(x)) { f++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (!f) console.log("✓ CRM en términos y privacidad (ES/EN)");
process.exit(f ? 1 : 0);
