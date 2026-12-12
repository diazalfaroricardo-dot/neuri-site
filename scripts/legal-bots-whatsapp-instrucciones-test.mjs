// Candado: términos v0.33 y privacidad v1.30 de neuri.bots (12-dic-2026, equipo-acciones-ronda-1212 punto 4):
// con WhatsApp, Neuri actúa solo como proveedor de servicios del negocio, bajo sus instrucciones, y no usa datos
// de WhatsApp para entrenar, ajustar ni mejorar modelos de IA. ES/EN, en revisión de abogado.
// Uso: node scripts/legal-bots-whatsapp-instrucciones-test.mjs
import { readFileSync } from "node:fs";
const root = new URL("..", import.meta.url).pathname;
const casos = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.33.", "data-terms-whatsapp-instrucciones", "<b>WhatsApp: solo bajo tus instrucciones.</b>", "solo como tu proveedor de servicios", "no usa datos de WhatsApp para entrenar, ajustar ni mejorar modelos de inteligencia artificial", "<b>v0.33 · 12-dic-2026:</b>", "En revisión de abogado"] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.33.", "data-terms-whatsapp-instrucciones", "<b>WhatsApp: only on your instructions.</b>", "only as your service provider", "does not use WhatsApp data to train, fine-tune or improve artificial intelligence models", "<b>v0.33 · Dec 12, 2026:</b>", "Under attorney review"] },
  { p: "sigue-disponible/privacidad/index.html", t: ["Versión 1.30 (vigente desde el 12 de diciembre de 2026)", "data-privacy-whatsapp-instrucciones", "solo como proveedor de servicios del negocio y bajo sus instrucciones", "no usa datos de WhatsApp para entrenar", "<b>v1.30 · 12-dic-2026:</b>", "(v1.30) de neuri.bots"] },
  { p: "en/still-available/privacy/index.html", t: ["Version 1.30 (in force since December 12, 2026)", "data-privacy-whatsapp-instrucciones", "only as the business’s service provider and on its instructions", "does not use WhatsApp data to train", "<b>v1.30 · Dec 12, 2026:</b>", "in force (v1.30)"] },
];
let fallas = 0;
for (const { p, t } of casos) {
  const s = readFileSync(root + p, "utf8");
  for (const x of t) if (!s.includes(x)) { console.error(`✗ ${p}: falta «${x}»`); fallas++; }
  if ((s.match(/data-(terms|privacy)-whatsapp-instrucciones/g) || []).length !== 1) { console.error(`✗ ${p}: la cláusula debe aparecer una vez`); fallas++; }
}
if (fallas) process.exit(1);
console.log("✓ términos v0.33 y privacidad v1.30 de neuri.bots: WhatsApp solo bajo instrucciones del negocio y sin entrenar modelos (ES/EN), en revisión de abogado");
