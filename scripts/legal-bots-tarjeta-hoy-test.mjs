// publicar-bots-checkout-setup (4-dic-2026): términos v0.28 de neuri.bots, ES/EN, en revisión de abogado.
// Con BOTS_CHECKOUT_SETUP / BOTS_CHECKOUT_SETUP_USD encendidas, Stripe Checkout solo guarda la tarjeta
// (mode=setup, sin monto ni plan) y la prueba de 7 días empieza al prender el asistente. Los términos
// decían que la prueba empezaba «ese día» al poner la tarjeta: no debe volver.
import { readFileSync } from "node:fs";

const casos = [
  {
    p: "sigue-disponible/terminos/index.html",
    t: ["Versión 0.29.", "guardas tu tarjeta hoy y no se cobra nada", "los 7 días de prueba empiezan cuando prendes tu asistente", "<b>v0.28 · 4-dic-2026:</b> sección 5:"],
    viejo: /ese día empieza tu prueba/,
    rev: "En revisión de abogado.",
  },
  {
    p: "en/still-available/terms/index.html",
    t: ["Version 0.29.", "you save your card today and nothing is charged", "your 7-day trial starts when you turn your assistant on", "<b>v0.28 · Dec 4, 2026:</b> section 5:"],
    viejo: /your trial starts that day/,
    rev: "Under attorney review.",
  },
];
let mal = 0;
for (const c of casos) {
  const h = readFileSync(c.p, "utf8");
  for (const t of c.t) if (!h.includes(t)) { console.error(`✗ ${c.p}: falta «${t}»`); mal++; }
  if (c.viejo.test(h)) { console.error(`✗ ${c.p}: sigue el texto viejo ${c.viejo}`); mal++; }
  const i = h.indexOf("<b>v0.28 ·");
  if (i < 0 || !h.slice(i, h.indexOf("</li>", i)).includes(c.rev)) { console.error(`✗ ${c.p}: la nota v0.28 no dice «${c.rev}»`); mal++; }
}
if (mal) process.exit(1);
console.log("✓ términos v0.28 de neuri.bots: guardas tu tarjeta hoy; los 7 días empiezan al prender (ES/EN)");
