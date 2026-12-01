// legal-neuri-site-pendientes (30-nov-2026): términos de neuri.bots v0.18 y privacidad v1.20, ES/EN.
// Candado: «Otra cuenta del mismo negocio» (50 %, hasta 3 extra por red, Facebook y TikTok, prorrateo), «Desconectar
// una cuenta», aviso de asistente automático que ya no se puede quitar, responsabilidad del conector de IA y
// «Protección de tus cuentas» (escudo), con «aplica cuando la función esté disponible» y «en revisión de abogado».
// Refleja neuri-bazar 75d822c, f538521, da186f6 y f7621cd. Uso: node scripts/legal-bots-cuentas-extra-test.mjs [--live]
import { readFileSync } from "node:fs";
import { join } from "node:path";

const root = new URL("..", import.meta.url).pathname;
const live = process.argv.includes("--live");
const leer = async (p) =>
  live ? (await fetch(`https://neuri.tech/${p.replace("index.html", "")}?t=${Date.now()}`)).text() : readFileSync(join(root, p), "utf8");
const VIEJO = /Por omisión, la primera respuesta a cada persona avisa|By default, the first reply to each person says it.s an automated|Por omisión, la primera respuesta|By default, the first reply to each person says it’s your automated|antes de conectarlas|before connecting them/;
const pages = [
  { p: "sigue-disponible/terminos/index.html", t: ["Versión 0.23.", "data-terms-cuenta-extra", "<b>Otra cuenta del mismo negocio</b> (<i>aplica cuando la función esté disponible para tu plan</i>)", "otra página de Facebook u otra cuenta de TikTok", "«Mi asistente → Tus cuentas conectadas»", "<b>el 50 % del precio mensual de tu plan</b>, en la moneda de tu plan", "el cargo proporcional del primer mes", "<b>hasta 3 cuentas extra por red</b>", "data-terms-desconectar", "<b>Desconectar una cuenta.</b>", "se desconectan juntas porque usan la misma conexión de Meta", "data-terms-aviso-bot", "Puedes cambiar el texto del aviso, pero no quitarlo", "California y Utah", "data-terms-mcp-responsable", "cuenta como hecho desde tu cuenta, y tú respondes por ello", "data-terms-escudo", "<b>Protección de tus cuentas</b> (<i>aplica cuando la función esté disponible</i>)", "no es una pausa por incumplir estos términos", "<b>v0.18 · 30-nov-2026:</b>"], review: "En revisión de abogado" },
  { p: "en/still-available/terms/index.html", t: ["Version 0.23.", "data-terms-cuenta-extra", "<b>Another account for the same business</b> (<i>applies once the feature is available for your plan</i>)", "another Facebook Page or another TikTok account", "“My assistant → Your connected accounts”", "<b>50% of your plan's monthly price</b>, in your plan's currency", "the prorated charge for the first month", "<b>up to 3 extra accounts per network</b>", "data-terms-desconectar", "<b>Disconnecting an account.</b>", "disconnect together because they use the same Meta connection", "data-terms-aviso-bot", "You can change the wording of that notice but not remove it", "California and Utah", "data-terms-mcp-responsable", "counts as done from your account, and you are responsible for it", "data-terms-escudo", "<b>Protecting your accounts</b> (<i>applies once the feature is available</i>)", "it is not a suspension for breaching these terms", "<b>v0.18 · Nov 30, 2026:</b>"], review: "Under attorney review" },
  { p: "sigue-disponible/privacidad/index.html", t: ["Versión 1.24 (vigente", 'id="cuentas-extra"', "data-privacy-cuentas-extra", "(Instagram, Facebook o TikTok)", "su acceso cifrado igual que con la cuenta del plan", "queda quién la desconectó y cuándo", 'id="proteccion-cuentas"', "data-privacy-escudo", "sin tokens ni datos de tus clientes", "<b>v1.20 · 30-nov-2026:</b>"], review: "En revisión de abogado" },
  { p: "en/still-available/privacy/index.html", t: ["Version 1.24 (in force", 'id="extra-accounts"', "data-privacy-cuentas-extra", "(Instagram, Facebook or TikTok)", "its encrypted access token just as for the plan's account", "keeps who disconnected it and when", 'id="account-protection"', "data-privacy-escudo", "with no tokens or customer data", "<b>v1.20 · Nov 30, 2026:</b>"], review: "Under attorney review" },
];
let fail = 0;
for (const { p, t, review } of pages) {
  const html = await leer(p);
  for (const n of t) if (!html.includes(n)) { console.error(`✗ ${p}: falta «${n}»`); fail++; }
  const cl = (html.match(/<li><b>v(?:0\.18|1\.20) · [^<]*<\/b>([\s\S]*?)<\/li>/) || [])[1] || "";
  if (!cl.includes(review)) { console.error(`✗ ${p}: la entrada nueva del registro no dice «${review}»`); fail++; }
  if (VIEJO.test(html)) { console.error(`✗ ${p}: quedó texto viejo (aviso por omisión o cuentas por correo)`); fail++; }
}
if (fail) { console.error(`${fail} fallas`); process.exit(1); }
console.log(`✓ términos v0.18 y privacidad v1.20 de neuri.bots (ES/EN): cuentas extra, desconectar, aviso de bot, conector de IA y escudo${live ? " (en vivo)" : ""}`);
