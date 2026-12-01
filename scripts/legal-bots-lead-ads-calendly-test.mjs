// legal-bots-lead-ads-calendly-1201 (1-dic-2026): privacidad v1.23 y términos v0.23 de neuri.bots, ES/EN.
// Dos funciones nuevas, opcionales y APAGADAS por omisión (neuri-bazar 647314d y 8de59e8):
// «Lead Ads al instante» (BOTS_LEAD_ADS) y Calendly (BOTS_CALENDLY). Candado: las páginas dicen que son
// opcionales y apagadas, que Neuri actúa por cuenta del negocio (encargado/processor), qué datos, dónde,
// cuánto tiempo, la baja con STOP, que solo se escribe a quien marcó la casilla, y que el consentimiento
// (TCPA, CTIA y condiciones de Lead Ads de Meta) es del negocio. Calendly: nombre, correo y zona horaria.
// Uso: node scripts/legal-bots-lead-ads-calendly-test.mjs
import { readFileSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const pages = [
  {
    p: "sigue-disponible/privacidad/index.html",
    t: [
      "Versión 1.23 (vigente desde el 1 de diciembre de 2026)", "<b>v1.23 · 1-dic-2026:</b>",
      '<h3 id="lead-ads">Lead Ads al instante (opcional, apagado por omisión)</h3>', "data-privacy-lead-ads", "data-privacy-sms-lead-ads",
      "viene apagada", "<b>por cuenta de ese negocio y solo para él</b>", "Neuri actúa como encargado (proveedor de servicios) del negocio",
      "condiciones de Lead Ads de Meta", "<b>Solo te escribimos si marcaste la casilla del formulario para recibir mensajes del negocio.</b>",
      "<b>Si no marcaste la casilla, no te escribimos</b>", "responde STOP (o BAJA)", "máximo 14 horas", "un hash del lead 30 días",
      "se borra a los 90 días", "Máximo 200 de estos mensajes por negocio al mes", "Solo de 8:00 a 21:00 de tu hora",
      '<h3 id="calendly">Calendly (integración opcional)</h3>', "data-privacy-calendly", "<b>cifrado</b>",
      "<b>el asistente te pide tu correo</b>", "<b>tu nombre, tu correo y tu zona horaria</b>", "Guardamos tu correo y esos links en la cita",
      "<tr><td>Calendly</td>", "<li><b>Lead Ads al instante</b> (cuando esté disponible):", "<li><b>Calendly</b> (cuando esté disponible):",
    ],
  },
  {
    p: "en/still-available/privacy/index.html",
    t: [
      "Version 1.23 (in force since December 1, 2026)", "<b>v1.23 · Dec 1, 2026:</b>",
      '<h3 id="lead-ads">Instant Lead Ads (optional, off by default)</h3>', "data-privacy-lead-ads", "data-privacy-sms-lead-ads",
      "it starts off", "<b>on behalf of that business and only for it</b>", "Neuri acts as the business's processor (service provider)",
      "Meta's Lead Ads terms", "<b>We only message you if you checked the form's box to receive messages from the business.</b>",
      "<b>If you didn't check the box, we don't message you</b>", "reply STOP", "at most 14 hours", "a hash of the lead for 30 days",
      "deleted after 90 days", "At most 200 of these messages per business per month", "Only from 8:00 a.m. to 9:00 p.m. your time",
      '<h3 id="calendly">Calendly (optional integration)</h3>', "data-privacy-calendly", "<b>encrypted</b>",
      "<b>the assistant asks for your email</b>", "<b>your name, your email and your time zone</b>", "We keep your email and those links with the appointment",
      "<tr><td>Calendly</td>", "<li><b>Instant Lead Ads</b> (once available):", "<li><b>Calendly</b> (once available):",
    ],
  },
  {
    p: "sigue-disponible/terminos/index.html",
    t: [
      "Versión 0.23.", "<b>v0.23 · 1-dic-2026:</b>", "data-terms-lead-ads", "<b>Lead Ads al instante</b> (opcional; apagado hasta que tú lo enciendas)",
      "<b>por cuenta tuya</b> (Neuri actúa como tu encargado)", "solo si la persona marcó las casillas de consentimiento de tu formulario",
      "<b>El consentimiento es responsabilidad tuya</b>: que tu formulario tenga una casilla de consentimiento clara",
      "que pueden aplicar cargos por mensajes y datos", "STOP", "HELP", "(TCPA)", "(CTIA)", "las condiciones de Lead Ads de Meta",
      "data-terms-calendly", "<b>Calendly</b> (integración opcional; apagada hasta que esté disponible y tú la conectes)",
      "el nombre, el correo y la zona horaria del cliente", "con tres excepciones:", "un mensaje de bienvenida a quien llenó un formulario",
      "En revisión de abogado.",
    ],
  },
  {
    p: "en/still-available/terms/index.html",
    t: [
      "Version 0.23.", "<b>v0.23 · Dec 1, 2026:</b>", "data-terms-lead-ads", "<b>Instant Lead Ads</b> (optional; off until you turn it on)",
      "<b>on your behalf</b> (Neuri acts as your processor)", "only if the person checked your form's consent boxes",
      "<b>Consent is your responsibility</b>: that your form has a clear consent checkbox",
      "message and data rates may apply", "STOP", "HELP", "(TCPA)", "(CTIA)", "Meta's Lead Ads terms",
      "data-terms-calendly", "<b>Calendly</b> (optional integration; off until it is available and you connect it)",
      "the customer's name, email and time zone", "with three exceptions:", "one welcome message to someone who filled out a form",
      "Under attorney review.",
    ],
  },
];
for (const { p, t } of pages) {
  const s = readFileSync(join(root, p), "utf8");
  for (const x of t) if (!s.includes(x)) { console.error(`✗ ${p}: falta «${x}»`); fail++; }
  // Ya no puede decir «dos excepciones» en la sección de SMS.
  if (/con dos excepciones|with two exceptions/.test(s)) { console.error(`✗ ${p}: sigue diciendo «dos excepciones»`); fail++; }
  // Cada bloque nuevo lleva su marca de revisión de abogado.
  for (const attr of ["data-privacy-lead-ads-detalle", "data-privacy-calendly", "data-terms-lead-ads", "data-terms-calendly"]) {
    const m = s.match(new RegExp(`<(li|p|ul) ${attr}>.*?</\\1>`, "s"));
    if (m && !/En revisión de abogado|Under attorney review/.test(m[0])) { console.error(`✗ ${p}: ${attr} sin «en revisión de abogado»`); fail++; }
  }
  // Nunca debe decir que ya está disponible o encendido.
  const bloque = (s.match(/data-(?:privacy|terms)-lead-ads[^>]*>.*?<\/(?:p|li)>/s) || [""])[0];
  if (/ya disponible|available now/i.test(bloque)) { console.error(`✗ ${p}: Lead Ads aparece como ya disponible`); fail++; }
}
if (fail) { console.error(`${fail} fallas`); process.exit(1); }
console.log("✓ privacidad v1.23 y términos v0.23 de neuri.bots: Lead Ads al instante y Calendly, opcionales y apagados, ES/EN");
