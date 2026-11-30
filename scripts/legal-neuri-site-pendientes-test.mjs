// legal-neuri-site-pendientes (D-09, 25-nov-2026): lo que Ricardo pidió publicar en vivo marcado «En revisión
// de abogado / Under attorney review» mientras el abogado lo revisa. Revisa, ES y EN:
// «Clientes en México» y uso justo en términos de bots y bazar, «Pagos a tus vendedores» en bazar, y en
// neuri.tech /legal los socios con suscripción regalada («Aplica cuando la función esté disponible»).
// Uso: node scripts/legal-neuri-site-pendientes-test.mjs
import { readFileSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
const ES_MX = ["data-terms-mx", "<b>Clientes en México.</b>", "Ley Federal de Protección al Consumidor", "PROFECO", "tu negocio está fuera de México"];
const EN_MX = ["data-terms-mx", "<b>Customers in Mexico.</b>", "Federal Consumer Protection Law", "PROFECO", "your business is outside Mexico"];
const ES_UJ = ['id="uso-justo"', "data-terms-fairuse", "al menos 7 días", "No se vale evadir los límites", "al menos 30 días"];
const EN_UJ = ['id="fair-use"', "data-terms-fairuse", "at least 7 days", "Don't evade limits", "at least 30 days' notice"];
const pages = [
  ["sigue-disponible/terminos/index.html", "Versión 0.16", ["data-terms-carrito", "<b>Carrito abandonado de Shopify</b>", "<b>El consentimiento es responsabilidad tuya</b>", "data-terms-pedir-resena", "<b>Pedir reseña</b> (ya disponible, opcional)", "<b>nunca por WhatsApp</b>", "dentro de las 24 horas de su último mensaje", "hasta que vuelva a escribir START", "16 CFR parte 465", "el asistente de comentarios no pide reseñas a quien te elogia", "data-terms-tiktok-live", "<b>Ventas en vivo de TikTok:</b>", "lectura no oficial del chat público", "Neuri no responde por comentarios que no lleguen", "data-terms-tracking", "<b>Rastreo de envíos:</b>", "un extra con su propio precio mensual", "no sustituye tu atención al cliente si algo se pierde", ...ES_MX, ...ES_UJ, "canales, mensajes o respuestas de IA", "lo que Meta cobra por mensajes de WhatsApp"], "En revisión de abogado", 4],
  ["en/still-available/terms/index.html", "Version 0.16", ["data-terms-carrito", "<b>Shopify abandoned cart</b>", "<b>Consent is your responsibility</b>", "data-terms-pedir-resena", "<b>Ask for a review</b> (available now, optional)", "<b>never on WhatsApp</b>", "within 24 hours of their last message", "until they write START again", "16 CFR Part 465", "the comment assistant doesn't ask people who praise you for a review", "data-terms-tiktok-live", "<b>TikTok live selling:</b>", "unofficial reading of the public chat", "Neuri isn't responsible for comments that don't come through", "data-terms-tracking", "<b>Shipment tracking:</b>", "an add-on with its own monthly price", "doesn't replace your own customer service if a package is lost", ...EN_MX, ...EN_UJ, "channels, messages or AI replies", "what Meta charges for WhatsApp messages"], "Under attorney review", 4],
  ["bazar/terminos/index.html", "Versión 0.10", [...ES_MX, ...ES_UJ, "puestos, piezas publicadas o créditos de IA", 'id="pagos-vendedores"', "data-terms-payouts", "Neuri no recibe, guarda ni envía ese dinero", "no presenta formularios 1099", "Tu bazar te paga por transferencia bancaria después de cada cierre", "data-terms-return-window", "Plazo de devolución (cuando esté disponible)", "de 0 a 90 días", "Neuri solo hace la cuenta con lo que registras", 'id="fondo-blanco"', "data-terms-white-bg", "sin mandarlas a otra empresa", "conservamos la foto original"], "En revisión de abogado", 7],
  ["en/bazar/terms/index.html", "Version 0.10", [...EN_MX, ...EN_UJ, "booths, published items or AI credits", 'id="paying-vendors"', "data-terms-payouts", "Neuri does not receive, hold or send that money", "does not file 1099s", "Your store pays you by bank transfer after each closing", "data-terms-return-window", "Return window (once available)", "0 to 90 days", "Neuri only does the math with what you record", 'id="white-background"', "data-terms-white-bg", "without sending them to another company", "we keep the original photo"], "Under attorney review", 7],
  ["sigue-disponible/privacidad/index.html", "Versión 1.18", ["data-privacy-mandar-archivo", "data-privacy-carrito", "data-privacy-meta-capi", 'id="medicion-anuncios-meta"', "data-privacy-pedir-resena", "<b>Pedir reseña</b> (opcional; solo si el negocio lo usa)", "nunca por WhatsApp", "una clave irreversible (hash) de que ya se te pidió", "No te manda el link de reseña por elogiar al negocio", 'id="ventas-vivo-tiktok"', "data-privacy-tiktok-live", "Ventas en vivo de TikTok (opcional)", "sin tu contraseña y sin publicar nada en tu nombre", "Nombraremos al proveedor en la tabla de proveedores antes de encenderla", "no contestamos en TikTok por ti", 'id="derechos-estatales"', 'id="rastreo-envios"', "data-privacy-tracking", "Rastreo de envíos (opcional)", "mandamos solo el número de guía", "No les mandamos el nombre, el teléfono ni la dirección de tu cliente", "plantilla de servicio aprobada por Meta", "USPS, UPS, FedEx y Ship24"], "En revisión de abogado", 7],
  ["en/still-available/privacy/index.html", "Version 1.18", ["data-privacy-mandar-archivo", "data-privacy-carrito", "data-privacy-meta-capi", 'id="meta-ad-measurement"', "data-privacy-pedir-resena", "<b>Ask for a review</b> (optional; only if the business uses it)", "never on WhatsApp", "an irreversible key (hash) showing it was already sent", "It doesn't send you the review link for praising the business", 'id="tiktok-live-selling"', "data-privacy-tiktok-live", "TikTok live selling (optional)", "without your password and without posting anything in your name", "We will name the provider in the providers table before turning it on", "we don't reply on TikTok for you", 'id="us-state-rights"', 'id="shipment-tracking"', "data-privacy-tracking", "Shipment tracking (optional)", "we send only the tracking number", "We don't send them your customer's name, phone number or address", "Meta-approved utility template", "USPS, UPS, FedEx and Ship24"], "Under attorney review", 7],
  ["bazar/privacidad/index.html", "Versión 0.7", ['id="derechos-estatales"', 'id="fotos-piezas"', "data-privacy-white-bg", "el recorte se hace en nuestros servidores", "la foto original se conserva mientras exista la pieza"], "En revisión de abogado", 4],
  ["en/bazar/privacy/index.html", "Version 0.7", ['id="us-state-rights"', 'id="item-photos"', "data-privacy-white-bg", "the cut-out is done on our servers", "the original photo is kept as long as the item exists"], "Under attorney review", 4],
  ["legal/index.html", "Versión 1.1", ['id="socios-h"', "data-legal-partners", "Aplica cuando la función esté disponible", "No es canjeable por dinero", "Neuri me regala el plan", "Términos del afiliado", "Ley Federal de Protección al Consumidor"], "En revisión de abogado", 4],
  ["en/legal/index.html", "Version 1.1", ['id="partners-h"', "data-legal-partners", "Applies once the feature is available", "can't be exchanged for money", "Neuri gifts me the plan", "Affiliate terms", "Federal Consumer Protection Law"], "Under attorney review", 4],
];
let fail = 0;
// 28-nov-2026: copiloto de TikTok LIVE «Tu vivo» (bots privacidad v1.15, términos v0.14) y plazo de devolución +
// fondo blanco (bazar términos v0.10, privacidad v0.7). Solo el copiloto: los leads de TikTok LIVE esperan al abogado.
const SIN_LEADS = /TIKTOK_LIVE_LEADS|Euler Stream|TikTool/;
// 29-nov-2026: «Pedir reseña» ya encendida (neuri-bazar 7e52d2d): nunca por WhatsApp y el asistente de comentarios
// ya no pide reseña tras un elogio. El aviso no puede volver a decir que el asistente de comentarios manda el link.
const GATING = /mandarte una sola vez el link para dejar una reseña|send you a Google review link once/;
for (const [p, version, needles, review, minReview] of pages) {
  const html = readFileSync(join(root, p), "utf8");
  for (const n of [version, ...needles])
    if (!html.includes(n)) { console.error(`✗ ${p}: falta «${n}»`); fail++; }
  const c = html.split(review).length - 1;
  if (c < minReview) { console.error(`✗ ${p}: «${review}» aparece ${c} veces (mínimo ${minReview})`); fail++; }
  if (/still-available|sigue-disponible/.test(p) && GATING.test(html)) { console.error(`✗ ${p}: dice que el asistente de comentarios manda el link de reseña`); fail++; }
  if (/still-available|sigue-disponible/.test(p) && SIN_LEADS.test(html)) { console.error(`✗ ${p}: menciona leads de TikTok LIVE o un proveedor sin elegir`); fail++; }
  if (/\[(pendiente|NOMBRE|FECHA|place|lugar)/i.test(html.replace(/<script[\s\S]*?<\/script>/g, ""))) { console.error(`✗ ${p}: quedó un [marcador] sin rellenar`); fail++; }
}
if (fail) process.exit(1);
console.log(`✓ legal-neuri-site-pendientes: ${pages.length} páginas con las cláusulas en vivo y «en revisión de abogado»`);
