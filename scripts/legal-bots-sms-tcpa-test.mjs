// Candado legal/bots-sms-tcpa-1208: términos v0.31 y privacidad v1.29 de neuri.bots (ES/EN) dicen el primer mensaje
// (negocio, asistente automático, cargos, HELP/AYUDA, STOP/BAJA), el aviso al encender SMS y «sin promociones sin
// consentimiento previo, expreso y por escrito (TCPA)». En revisión de abogado. Textos completos: docs/legal/BOTS-SMS-TCPA-1208.md.
import { readFileSync } from "node:fs";
const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const ok = (c, m) => { if (!c) { fail++; console.log("✗", m); } else console.log("✓", m); };
for (const { p, t } of [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.31.", "data-terms-sms-primer", "data-terms-sms-encender", "data-terms-sms-marketing", "consentimiento previo, expreso y por escrito", "<b>v0.31 · 8-dic-2026:</b>", "En revisión de abogado."] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.31.", "data-terms-sms-primer", "data-terms-sms-encender", "data-terms-sms-marketing", "prior express written consent", "<b>v0.31 · Dec 8, 2026:</b>", "Under attorney review."] },
  { p: "sigue-disponible/privacidad/index.html", t: ["Versión 1.29 (vigente", "data-privacy-sms-consentimiento", "<b>v1.29 · 8-dic-2026:</b>"] },
  { p: "en/still-available/privacy/index.html", t: ["Version 1.29 (in force", "data-privacy-sms-consentimiento", "<b>v1.29 · Dec 8, 2026:</b>"] },
  { p: "docs/legal/BOTS-SMS-TCPA-1208.md", t: ["En revisión de abogado", "Msg & data rates may apply", "Reply HELP for help, STOP to opt out", "Checklist de encendido"] },
]) {
  const h = readFileSync(root + p, "utf8");
  for (const s of t) ok(h.includes(s), `${p}: «${s}»`);
}
// El texto de «Llamada perdida» propuesto cabe en el aviso de la página Text us (no la contradice): nunca marketing.
const tu = readFileSync(root + "en/still-available/text-us/index.html", "utf8");
ok(/no promotions or marketing/.test(tu), "Text us sigue diciendo «no promotions or marketing»");
if (fail) process.exit(1);
console.log("✓ SMS TCPA/CTIA: términos v0.31 y privacidad v1.29 (ES/EN), en revisión de abogado");
