// legal-bots-archivo-carrito-1130 (30-nov-2026): privacidad de neuri.bots v1.18 y términos v0.16, ES/EN, según
// neuri-bazar e0b8335 (docs/bots/MANDAR-ARCHIVO.md y docs/bots/CARRITO-ABANDONADO.md). Las dos funciones están
// APAGADAS: el texto dice «aplica cuando la función esté disponible», sin fechas de encendido ni «ya disponible».
// - Mandar archivo: copia del PDF/foto marcado, link privado para que Meta lo entregue, se borra al «Dejar de mandar»,
//   al borrar el archivo o la cuenta.
// - Carrito abandonado: SMS solo a +1 y a quien aceptó marketing en Shopify, 30 min y 24 h, 8–21 h, STOP; WhatsApp
//   solo más adelante; consentimiento a cargo del negocio; sección 17 con la excepción.
// Uso: node scripts/legal-bots-archivo-carrito-test.mjs [--live]
import { readFileSync } from "node:fs";
import { join } from "node:path";

const live = process.argv.includes("--live");
const root = new URL("..", import.meta.url).pathname;
const leer = async (p) =>
  live ? (await fetch(`https://neuri.tech/${p.replace("index.html", "")}?t=${Date.now()}`)).text() : readFileSync(join(root, p), "utf8");
let fallos = 0;
const ok = (c, m) => { console.log((c ? "ok   " : "FALLA") + " " + m); if (!c) fallos++; };

const casos = [
  { p: "sigue-disponible/privacidad/index.html", sel: ["data-privacy-mandar-archivo", "data-privacy-carrito"],
    t: ["Versión 1.24 (vigente", "<b>Mandarlo también a quien lo pida</b> (opcional; aplica cuando la función esté disponible)", "<b>una copia de ese archivo</b>", "Meta lo descarga de un link privado de Neuri", "al tocar «Dejar de mandar», al borrar el archivo o al borrar tu cuenta", "(salvo la copia que explicamos abajo", "<b>Carrito abandonado</b> (opcional; aplica cuando la función esté disponible y el negocio la encienda)", "aceptaste recibir mensajes de marketing en tu teléfono", "solo a números +1", "solo de 8:00 a 21:00", "Por ahora no se manda por WhatsApp", "se borran a los 3 días", "<b>Archivos para mandar</b> (cuando esté disponible)", "<b>v1.18 · 30-nov-2026:</b>"] },
  { p: "en/still-available/privacy/index.html", sel: ["data-privacy-mandar-archivo", "data-privacy-carrito"],
    t: ["Version 1.24 (in force", "<b>Also send it to anyone who asks</b> (optional; applies once the feature is available)", "<b>one copy of that file</b>", "Meta downloads it from a private Neuri link", "when you tap “Stop sending,” delete the file or delete your account", "(except for the copy explained below", "<b>Abandoned cart</b> (optional; applies once the feature is available and the business turns it on)", "agreed to receive marketing messages on your phone", "only to +1 numbers", "only from 8:00 a.m. to 9:00 p.m.", "For now it isn't sent on WhatsApp", "deleted after 3 days", "<b>Files to send</b> (once available)", "<b>v1.18 · Nov 30, 2026:</b>"] },
  { p: "sigue-disponible/terminos/index.html", sel: ["data-terms-carrito"],
    t: ["Versión 0.25", "<b>Carrito abandonado de Shopify</b> (opcional; apagado hasta que tú lo enciendas)", "<b>solo si en tu tienda aceptaron recibir mensajes de marketing en su teléfono</b>", "solo a números +1", "a los 30 minutos y otro a las 24 horas", "solo de 8:00 a 21:00", "(STOP)", "Por WhatsApp no se manda", "<b>El consentimiento es responsabilidad tuya</b>", "TCPA", "con tres excepciones", "salvo «Carrito abandonado de Shopify» (sección 9)", "<b>v0.16 · 30-nov-2026:</b>"] },
  { p: "en/still-available/terms/index.html", sel: ["data-terms-carrito"],
    t: ["Version 0.25", "<b>Shopify abandoned cart</b> (optional; off until you turn it on)", "<b>only if they agreed in your store to receive marketing messages on their phone</b>", "only to +1 numbers", "one message after 30 minutes and another after 24 hours", "only from 8:00 a.m. to 9:00 p.m.", "(STOP)", "It isn't sent on WhatsApp", "<b>Consent is your responsibility</b>", "TCPA", "with three exceptions", "except “Shopify abandoned cart” (section 9)", "<b>v0.16 · Nov 30, 2026:</b>"] },
];
for (const c of casos) {
  const s = await leer(c.p);
  const main = (s.match(/<main[\s\S]*?<\/main>/) || [""])[0];
  for (const t of c.t) ok(main.includes(t), `${c.p}: «${t}»`);
  for (const a of c.sel) {
    const bloque = (main.match(new RegExp(`<(li|span)[^>]*${a}[^>]*>([\\s\\S]*?)</\\1>`)) || [])[2] || "";
    ok(bloque.length > 200, `${c.p}: bloque ${a}`);
    // Apagadas: sin fecha de encendido ni «ya disponible».
    ok(!/ya disponible|available now|\b20\d\d\b|(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre|January|February|March|April|May|June|July|August|September|October|November|December) \d/i.test(bloque), `${c.p}: ${a} sin fecha de encendido ni «ya disponible»`);
    ok(/En revisión de abogado|Under attorney review/.test(bloque), `${c.p}: ${a} en revisión de abogado`);
  }
}
process.exit(fallos ? 1 : 0);
