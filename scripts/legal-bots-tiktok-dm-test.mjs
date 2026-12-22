// tiktok-dm-revision-eeuu-1130 (30-nov-2026): privacidad de neuri.bots v1.19 y términos v0.17, ES/EN.
// Candado para la revisión de seguridad de TikTok (DSPR + USDS): el aviso describe los mensajes directos de
// TikTok (API oficial, hash, Claude solo en EE. UU., 90 días) y ya no menciona leer TikTok LIVE por medios no
// oficiales. Uso: node scripts/legal-bots-tiktok-dm-test.mjs
import { readFileSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
const PROHIBIDO = /tiktok-live|data-privacy-tiktok-live|data-terms-tiktok-live|connects like any viewer|se conecta como cualquier espectador|unofficial reading|lectura no oficial|Mi live de TikTok|My TikTok live/;
const pages = [
  { p: "sigue-disponible/privacidad/index.html", t: ["Versión 1.40 (vigente", "data-privacy-tiktok-dm", "API oficial de Business Messaging", "procesado solo en Estados Unidos", "se borra a los 90 días", "(procesado solo en EE. UU.)", "<b>Comentarios de TikTok</b> (disponibles cuando el negocio conecta", "TikTok (comentarios)"] },
  { p: "en/still-available/privacy/index.html", t: ["Version 1.40 (in force", "data-privacy-tiktok-dm", "official Business Messaging API", "processed only in the United States", "deleted after 90 days", "(processing only in the US)", "<b>TikTok comments</b> (available when the business connects", "TikTok (comments)"] },
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.38", "v0.17 · 30-nov-2026"] },
  { p: "en/still-available/terms/index.html", t: ["Version 0.38", "v0.17 · Nov 30, 2026"] },
];
let fail = 0;
for (const { p, t } of pages) {
  const html = readFileSync(join(root, p), "utf8");
  for (const n of t) if (!html.includes(n)) { console.error(`✗ ${p}: falta «${n}»`); fail++; }
  // legal-bots-tiktok-pausa-1202: no volver al texto viejo «ya disponible» sin filtro. bots-tiktok-abrir-clientes-1220
  // (v0.37 / v1.39): disponibles otra vez, pero solo con el texto nuevo (filtro siempre prendido).
  if (/TikTok<\/b> \((?:ya disponible|available now)\)|comments<\/b> \(available now\)|ya se pueden conectar desde «Mi asistente» \(detalle de TikTok|TikTok comments<\/b> can already be connected/.test(html)) { console.error(`✗ ${p}: dice que los comentarios de TikTok ya están disponibles (están en pausa)`); fail++; }
  if (PROHIBIDO.test(html)) { console.error(`✗ ${p}: todavía describe leer TikTok LIVE por medios no oficiales`); fail++; }
}
if (fail) { console.error(`${fail} fallas`); process.exit(1); }
console.log("✓ privacidad v1.19 y términos v0.17 de neuri.bots: DMs de TikTok descritos, sin TikTok LIVE no oficial");
