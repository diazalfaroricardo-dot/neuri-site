// bots-terminos-al-dia-1201 (1-dic-2026): términos v0.26 y privacidad v1.25 de neuri.bots, ES/EN, en revisión
// de abogado. Aviso de bot (California SB 1001, Utah, Maine), precio de cuentas extra, recibo de cada cobro,
// mandar archivo (/f/<token>), Lead Ads (un mensaje, horario, estados más estrictos), bajas por cualquier medio
// razonable y la regla «cada función que se enciende queda en términos y privacidad el mismo día».
// Lo que dicen estos textos sale del código de neuri-bazar (packages/sd-setup): avisoAsistente.ts, cuentaExtra.ts,
// multiNegocio.ts, billing.ts (BOTS_RECIBO_PROPIO), mandarArchivo.ts, leadAds.ts y sms/sms.ts.
import { readFileSync } from "node:fs";

const casos = [
  {
    p: "sigue-disponible/terminos/index.html",
    rev: "En revisión de abogado",
    t: [
      "Versión 0.27.", "versión 0.27: qué hace", "<b>v0.26 · 1-dic-2026:</b>",
      "SB 1001, Código de Negocios y Profesiones, §17940", "ley de inteligencia artificial de Utah", "como Maine",
      "tiene que seguir diciendo que es un asistente o un bot", "den a entender que el asistente es una persona",
      "US$24.50 al mes con el plan Básico y US$34.50 al mes con el Pro", "se cobra ese mismo día",
      "data-terms-recibo", "<b>Recibo de cada cobro</b>", "Lo manda Stripe o Neuri, uno solo por cobro",
      "data-terms-al-dia", "a más tardar el día en que se enciende",
      "data-terms-mandar-archivo", "<b>Mandar un archivo a quien lo pida</b>", "<code>/f/&lt;token&gt;/…</code>",
      "quien tenga ese link puede abrir el archivo", "hasta 4 MB", "«Dejar de mandar»",
      "data-terms-lead-ads-horario", "un solo mensaje de bienvenida por formulario", "más de 14 horas", "Florida, Oklahoma o Maryland",
      "data-terms-sms-bajas", "de cualquier forma razonable",
      "data-terms-filtro", "data-terms-us-only",
    ],
    marcados: ["data-terms-aviso-bot", "data-terms-recibo", "data-terms-mandar-archivo", "data-terms-lead-ads", "data-terms-sms-bajas"],
  },
  {
    p: "en/still-available/terms/index.html",
    rev: "Under attorney review",
    t: [
      "Version 0.27.", "version 0.27: what the assistant", "<b>v0.26 · Dec 1, 2026:</b>",
      "SB 1001, Business and Professions Code §17940", "Utah's artificial intelligence law", "such as Maine",
      "it must still say it is an assistant or a bot", "say or imply the assistant is a person",
      "US$24.50 a month on the Basic plan and US$34.50 a month on Pro", "made the same day",
      "data-terms-recibo", "<b>A receipt for every charge</b>", "It is sent by Stripe or by Neuri, only one per charge",
      "data-terms-al-dia", "no later than the day it is turned on",
      "data-terms-mandar-archivo", "<b>Send a file to anyone who asks</b>", "<code>/f/&lt;token&gt;/…</code>",
      "anyone who has that link can open the file", "up to 4 MB", "“Stop sending,”",
      "data-terms-lead-ads-horario", "Only one welcome message is sent per form", "more than 14 hours", "Florida, Oklahoma or Maryland",
      "data-terms-sms-bajas", "in any reasonable way",
      "data-terms-filtro", "data-terms-us-only",
    ],
    marcados: ["data-terms-aviso-bot", "data-terms-recibo", "data-terms-mandar-archivo", "data-terms-lead-ads", "data-terms-sms-bajas"],
  },
  {
    p: "sigue-disponible/privacidad/index.html",
    rev: "En revisión de abogado",
    t: ["Versión 1.26 (vigente", "(v1.26) de neuri.bots", "<b>v1.25 · 1-dic-2026:</b>", "data-privacy-recibo", "el identificador de la última factura con recibo", "data-privacy-sms-help", "Si respondes HELP (o AYUDA)", "data-privacy-aviso-bot", "bots de California (SB 1001)", "data-privacy-mandar-archivo"],
    marcados: ["data-privacy-recibo", "data-privacy-sms-help", "data-privacy-aviso-bot"],
  },
  {
    p: "en/still-available/privacy/index.html",
    rev: "Under attorney review",
    t: ["Version 1.26 (in force", "in force (v1.26)", "<b>v1.25 · Dec 1, 2026:</b>", "data-privacy-recibo", "the ID of the last invoice we sent a receipt for", "data-privacy-sms-help", "If you reply HELP", "data-privacy-aviso-bot", "California's bot disclosure law (SB 1001)", "data-privacy-mandar-archivo"],
    marcados: ["data-privacy-recibo", "data-privacy-sms-help", "data-privacy-aviso-bot"],
  },
];

let mal = 0;
for (const c of casos) {
  const h = readFileSync(c.p, "utf8");
  for (const t of c.t) if (!h.includes(t)) { console.error(`✗ ${c.p}: falta «${t}»`); mal++; }
  // Cada parte nueva lleva su marca «en revisión de abogado» antes de cerrar su renglón.
  for (const m of c.marcados) {
    const i = h.indexOf(m);
    if (i < 0) continue;
    const fin = h.indexOf("</li>", i);
    if (!h.slice(i, fin).includes(c.rev)) { console.error(`✗ ${c.p}: ${m} sin «${c.rev}»`); mal++; }
  }
  // Versiones viejas fuera del encabezado y de las descripciones.
  if (/Versi[oó]n 0\.25\.|Version 0\.25\.|versi[oó]n 0\.18|version 0\.18|\(v1\.24\)|in force \(v1\.24\)|Versi[oó]n 1\.24 \(/.test(h)) { console.error(`✗ ${c.p}: quedó una versión vieja`); mal++; }
}
if (mal) process.exit(1);
console.log("✓ términos v0.26 y privacidad v1.25 de neuri.bots al día (ES/EN, en revisión de abogado)");
