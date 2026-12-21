// Candado: CRM del dueño en términos v0.34 y privacidad v1.31 de neuri.bots, ES/EN, en revisión de abogado.
// legal/bots-crm-captura-1221 (términos v0.38, privacidad v1.40, 21-dic-2026): captura al momento
// (BOTS_CRM_CAPTURA de neuri-bazar #365): quien deja correo, teléfono o nombre en un DM de Instagram, Messenger
// o WhatsApp llega al CRM aunque no compre, y al cerrar la nota es un resumen con su primer mensaje.
import { readFileSync } from "node:fs";
const C = [
  ["sigue-disponible/privacidad/index.html", ["data-privacy-crm", "No mandamos contactos de SMS, TikTok, Telegram", "<b>v1.31 · 15-dic-2026:</b>",
    "data-privacy-crm-captura", "Versión 1.40 (vigente desde el 21 de diciembre de 2026)", "<b>aunque no apartes ni compres</b>",
    "<b>tu primer mensaje</b> (hasta 200 caracteres)", "no cambiamos ni borramos nada", "No viaja nada de SMS, TikTok, el chat web, Telegram ni comentarios",
    "spam o posible estafa", "Solo escribimos, nunca borramos.", "<b>v1.40 · 21-dic-2026:</b>", "Igual que los términos v0.38", "hoy apagada", "En revisión de abogado."]],
  ["en/still-available/privacy/index.html", ["data-privacy-crm", "We don't send contacts from SMS, TikTok, Telegram", "<b>v1.31 · Dec 15, 2026:</b>",
    "data-privacy-crm-captura", "Version 1.40 (in force since December 21, 2026)", "<b>even if you don't place a hold or buy</b>",
    "<b>your first message</b> (up to 200 characters)", "we don't change or delete anything", "Nothing travels from SMS, TikTok, the website chat, Telegram or comments",
    "spam or a possible scam", "We only write, we never delete.", "<b>v1.40 · Dec 21, 2026:</b>", "Same as terms v0.38", "off today", "Under attorney review."]],
  ["sigue-disponible/terminos/index.html", ["data-terms-crm", "solo agregamos la nota", "<b>v0.34 · 15-dic-2026:</b>",
    "data-terms-crm-captura", "Versión 0.38.", "aunque no aparte ni compre", "su primer mensaje", "nunca cambiamos ni borramos",
    "<b>v0.38 · 21-dic-2026:</b>", "Igual que la privacidad v1.40", "En revisión de abogado."]],
  ["en/still-available/terms/index.html", ["data-terms-crm", "we only add the note", "<b>v0.34 · Dec 15, 2026:</b>",
    "data-terms-crm-captura", "Version 0.38.", "even if they don't place a hold or buy", "their first message", "we never change or delete",
    "<b>v0.38 · Dec 21, 2026:</b>", "Same as privacy v1.40", "Under attorney review."]],
];
let f = 0;
for (const [p, t] of C) {
  const s = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!s.includes(x)) { f++; console.error(`✗ ${p}: falta «${x}»`); }
  // La captura nunca debe prometer canales que no viajan (SMS, TikTok, web, Telegram).
  const cap = (s.match(/data-(?:privacy|terms)-crm-captura>([\s\S]*?)<\/(?:li|span)>/) || [])[1] || "";
  if (/(?:y|and) (?:SMS|TikTok|Telegram)[^.]*(?:creamos|we create)/.test(cap)) { f++; console.error(`✗ ${p}: la captura nombra un canal que no viaja`); }
  // Solo una entrada v1.40 / v0.38 en el registro.
  for (const v of ["<b>v1.40 ·", "<b>v0.38 ·"]) if (s.split(v).length > 2) { f++; console.error(`✗ ${p}: ${v} repetida`); }
}
if (!f) console.log("✓ CRM y captura al momento en términos y privacidad (ES/EN)");
process.exit(f ? 1 : 0);
