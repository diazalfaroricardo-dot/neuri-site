// legal-bots-cobro-meta-1130 (30-nov-2026): términos de neuri.bots v0.22, ES/EN.
// Desde el 1-oct-2026 Meta cobra mensajes de servicio de WhatsApp (además de los de plantilla) según
// https://developers.facebook.com/docs/whatsapp/pricing/ (actualizada 18-nov-2026). Candado: ninguna página
// pública vuelve a decir que las respuestas dentro de las 24 h «no se cobran» / «are not charged», y la
// cláusula dice que Meta puede cobrar, que va en la cuenta de WhatsApp Business del cliente y que Neuri no
// cobra por mensaje. Uso: node scripts/legal-bots-cobro-meta-test.mjs
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join, relative } from "node:path";

const root = new URL("..", import.meta.url).pathname;
// Afirmación vieja: respuestas/mensajes de servicio dentro de 24 h gratis o sin cobro.
const PROHIBIDO = [
  /no se cobran?\b[^.<]{0,80}24 ?(h|horas)\b/i,
  /24 ?(h|horas)\b[^.<]{0,120}(no se cobran?|sin costo|son gratis|gratuitas)/i,
  /24[ -]?(h|hours?)\b[^.<]{0,120}(are not charged|aren['’]t charged|not be charged|are free|free of charge|no charge)/i,
  /(not charged|free of charge|no charge)[^.<]{0,80}24[ -]?(h|hours?)\b/i,
  /(mensajes de servicio|service messages|service conversations)[^.<]{0,40}(son gratis|no se cobran|are free|are not charged)/i,
];
function* html(dir) {
  for (const n of readdirSync(dir)) {
    if (n.startsWith(".") || n === "node_modules" || n === "scripts" || n === "tools") continue;
    const p = join(dir, n);
    if (statSync(p).isDirectory()) yield* html(p);
    else if (/\.(html|txt|md)$/.test(n)) yield p;
  }
}
let fail = 0;
let n = 0;
for (const p of html(root)) {
  const s = readFileSync(p, "utf8").replace(/<[^>]+>/g, "");
  n++;
  for (const r of PROHIBIDO) if (r.test(s)) { console.error(`✗ ${relative(root, p)}: vuelve a decir que Meta no cobra las respuestas de 24 h (${r})`); fail++; }
}
const pages = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.31", "<b>v0.22 · 30-nov-2026:</b>", "Neuri no cobra por mensaje", "Meta puede cobrar algunos mensajes", "tanto de servicio", "como de plantilla, según sus tarifas vigentes", "Ese cobro va en tu cuenta de WhatsApp Business", "no con Neuri", "https://developers.facebook.com/docs/whatsapp/pricing/", "En revisión de abogado."] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.31", "<b>v0.22 · Nov 30, 2026:</b>", "Neuri does not charge per message", "Meta may charge for some messages", "both service messages", "and template messages, under its current rates", "That charge goes on your WhatsApp Business account", "not to Neuri", "https://developers.facebook.com/docs/whatsapp/pricing/", "Under attorney review."] },
  // Coherencia con la FAQ de la landing (crecer, f65628a).
  { p: "sigue-disponible/index.html", t: ["En WhatsApp, Meta puede cobrar algunos mensajes. Ese cobro va en tu cuenta de WhatsApp Business, no con Neuri."] },
  { p: "en/still-available/index.html", t: ["On WhatsApp, Meta may charge for some messages. That charge goes on your WhatsApp Business account, not to Neuri."] },
];
for (const { p, t } of pages) {
  const s = readFileSync(join(root, p), "utf8");
  for (const x of t) if (!s.includes(x)) { console.error(`✗ ${p}: falta «${x}»`); fail++; }
}
// La cláusula no repite cifras de Meta (cambian); si algún día las pone, debe citar la fuente en la misma cláusula.
for (const p of ["sigue-disponible/terminos/index.html", "en/still-available/terms/index.html"]) {
  const li = (readFileSync(join(root, p), "utf8").match(/<li data-terms-meta-fees>.*?<\/li>/s) || [""])[0];
  if (!li) { console.error(`✗ ${p}: falta la cláusula data-terms-meta-fees`); fail++; }
  if (/\d[\d,]*\s*(mensajes|messages)|\$\s?\d/.test(li) && !li.includes("developers.facebook.com/docs/whatsapp/pricing")) { console.error(`✗ ${p}: cifras de Meta sin citar la fuente`); fail++; }
}
if (fail) { console.error(`${fail} fallas`); process.exit(1); }
console.log(`✓ términos v0.22 de neuri.bots: Meta puede cobrar mensajes de servicio y plantilla, en la cuenta de WhatsApp Business, Neuri no cobra por mensaje; ${n} páginas sin «24 h no se cobran»`);
