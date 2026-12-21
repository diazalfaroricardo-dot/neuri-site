// Candado: «Alergias y dudas en un pedido» en privacidad v1.38 de neuri.bots, ES/EN [legal/draft-bots-20dic].
import { readFileSync } from "node:fs";
let mal = 0;
for (const [p, t] of [
  ["sigue-disponible/privacidad/index.html", ["Versión 1.39 (vigente", "data-privacy-pedido-alergias", "nunca da consejos médicos", "para que el negocio lo lea antes de prepararlo", "La única excepción es una alergia", "<b>v1.38 · 20-dic-2026:</b>", "aplica cuando la función esté disponible", "En revisión de abogado."]],
  ["en/still-available/privacy/index.html", ["Version 1.39 (in force", "data-privacy-pedido-alergias", "never gives medical advice", "so the business reads it before preparing it", "The only exception is an allergy", "<b>v1.38 · Dec 20, 2026:</b>", "applies once the feature is available", "Under attorney review."]],
]) {
  const h = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!h.includes(x)) { mal++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (mal) process.exit(1);
console.log("ok alergias en pedidos en privacidad ES/EN");
