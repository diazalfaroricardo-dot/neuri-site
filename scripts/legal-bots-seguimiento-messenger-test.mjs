// Candado: «Seguimiento de Neuri por Messenger» en privacidad v1.37 de neuri.bots, ES/EN (neuri-bazar PR #254).
import { readFileSync } from "node:fs";
let mal = 0;
for (const [p, t] of [
  ["sigue-disponible/privacidad/index.html", ["data-privacy-seguimiento-messenger", "solo en la página de Facebook de la propia Neuri", "máximo 7 días", "<b>v1.37 · 19-dic-2026:</b>"]],
  ["en/still-available/privacy/index.html", ["data-privacy-seguimiento-messenger", "only on Neuri's own Facebook Page", "at most 7 days", "<b>v1.37 · Dec 19, 2026:</b>"]],
]) {
  const h = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!h.includes(x)) { mal++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (mal) process.exit(1);
console.log("ok seguimiento por Messenger en privacidad ES/EN");
