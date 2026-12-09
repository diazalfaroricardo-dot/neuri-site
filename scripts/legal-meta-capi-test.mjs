// legal-meta-capi-politica-1130 (30-nov-2026): Meta aprobó page_events, instagram_manage_events y
// whatsapp_business_manage_events (29-nov) y BOTS_META_CAPI está encendida. /legal/meta (ES/EN) y la privacidad
// de neuri.bots (v1.17) explican el envío de eventos a Meta tal como lo hace neuri-bazar
// packages/sd-setup/src/metaCapi.ts: solo chats que vinieron de un anuncio (7 días), LeadSubmitted / OrderCreated /
// Purchase (con monto; Purchase sin monto no se manda), al dataset del propio negocio, solo ids de Meta + monto y
// moneda, nunca teléfono/nombre/correo; se apaga por negocio (metaCapi.off) pidiéndolo. Marcado en revisión de abogado.
// Uso: node scripts/legal-meta-capi-test.mjs [--live]
import { readFileSync } from "node:fs";
import { join } from "node:path";

const live = process.argv.includes("--live");
const root = new URL("..", import.meta.url).pathname;
const leer = async (p) =>
  live ? (await fetch(`https://neuri.tech/${p.replace("index.html", "")}?t=${Date.now()}`)).text() : readFileSync(join(root, p), "utf8");
let fallos = 0;
const ok = (c, m) => { console.log((c ? "ok   " : "FALLA") + " " + m); if (!c) fallos++; };
const EV = ["LeadSubmitted", "OrderCreated", "Purchase", "ctwa_clid"];
const casos = [
  { p: "legal/meta/index.html", t: ['id="capi-h"', "data-meta-capi", ...EV, "page_events, instagram_manage_events, whatsapp_business_manage_events", "durante los 7 días siguientes", "dataset de tu propio negocio en Meta", "Nunca mandamos el teléfono, el nombre, el correo ni el texto de los mensajes", "sin monto no se manda", "<b>Cómo se apaga:</b>", "lo pendiente se descarta", "30 de noviembre de 2026", "En revisión de abogado"] },
  { p: "en/legal/meta/index.html", t: ['id="capi-h"', "data-meta-capi", ...EV, "page_events, instagram_manage_events, whatsapp_business_manage_events", "for the next 7 days", "your own business's dataset at Meta", "We never send phone numbers, names, emails or message text", "without an amount it isn't sent", "<b>How to turn it off:</b>", "anything pending is dropped", "November 30, 2026", "Under attorney review"] },
  { p: "sigue-disponible/privacidad/index.html", t: ["Versión 1.29 (vigente", 'id="medicion-anuncios-meta"', "data-privacy-meta-capi", "data-privacy-meta-capi-us", ...EV, "durante los 7 días siguientes", "al dataset del propio negocio en Meta", "Nunca mandamos tu teléfono, nombre, correo ni el texto de tus mensajes", "<b>v1.17 · 30-nov-2026:</b>", "<b>Medición de anuncios con Meta:</b>"], no: [/si el negocio prende la medición|Conversions API\):<\/b> si el negocio la prende/] },
  { p: "en/still-available/privacy/index.html", t: ["Version 1.29 (in force", 'id="meta-ad-measurement"', "data-privacy-meta-capi", "data-privacy-meta-capi-us", ...EV, "for the next 7 days", "to the business's own dataset at Meta", "We never send your phone number, name, email or message text", "<b>v1.17 · Nov 30, 2026:</b>", "<b>Ad measurement with Meta:</b>"], no: [/if the business turns on ad measurement|Conversions API\):<\/b> if the business turns it on/] },
];
for (const c of casos) {
  const s = await leer(c.p);
  const main = (s.match(/<main[\s\S]*?<\/main>/) || [""])[0];
  for (const t of c.t) ok(main.includes(t), `${c.p}: «${t}»`);
  for (const r of c.no ?? []) ok(!r.test(main.replace(/<li><b>v1\.\d+ ·[\s\S]*?<\/li>/g, "")), `${c.p}: no dice ${r}`);
  // El código no manda PII: el texto nunca puede decir que se manda teléfono/correo con hash.
  ok(!/(mandamos|send) (tu |your )?(teléfono|phone)[^.]{0,40}(hash|cifrad)/i.test(main.replace(/(Nunca|never)[^.]*\./gi, "")), `${c.p}: no dice que mandamos teléfono con hash`);
}
process.exit(fallos ? 1 : 0);
