// bots-alta-desde-platica-1218: el alta abre con lo que el dueño platicó por WhatsApp. Contra un sd-setup local con
// BOTS_ALTA_PLATICA y BOTS_ALTA_GIRO (en local WhatsApp está apagado: sin canal dicho, sale Instagram). PRE = JSON {es,en,medio,nada} con el «?pre=…» de cada plática de prueba.
// Uso: CHROME=… AXE=… SD=http://127.0.0.1:4000 CLIENTES=http://127.0.0.1:4001 PRE=/tmp/pre.json [SHOTS=/dir] node scripts/alta-platica-1218-test.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { chromium } from "playwright-core";
if (!process.env.SD) { console.log("SALTADA: necesita un sd-setup local (SD=)"); process.exit(0); }
const ROOT = new URL("..", import.meta.url).pathname, { SD, CLIENTES, SHOTS } = process.env, PRE = JSON.parse(readFileSync(process.env.PRE, "utf8"));
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
const srv = createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, "http://x").pathname); if (p.endsWith("/")) p += "index.html";
  try { const b = readFileSync(join(ROOT, p)); r.writeHead(200, { "content-type": MIME[extname(p)] || "application/octet-stream" }); r.end(b); } catch { r.writeHead(404); r.end(); }
});
await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
const BASE = `http://127.0.0.1:${srv.address().port}`, axe = process.env.AXE ? readFileSync(process.env.AXE, "utf8") : "";
const b = await chromium.launch({ executablePath: process.env.CHROME });
async function abrir(path, w) {
  const p = await b.newPage({ viewport: { width: w, height: 844 } }), errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.addInitScript(() => { try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch {} });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, async (r) => {
    const u = new URL(r.request().url()), headers = { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type" };
    if (u.hostname !== "sd.neuri.tech") return r.abort();
    if (r.request().method() === "OPTIONS") return r.fulfill({ status: 204, headers });
    const x = await fetch(SD + u.pathname + u.search, { method: r.request().method(), headers: { "content-type": "application/json" }, body: r.request().postData() || undefined });
    return r.fulfill({ status: x.status, headers: { ...headers, "content-type": x.headers.get("content-type") || "text/plain" }, body: await x.text() });
  });
  await p.goto(BASE + path, { waitUntil: "domcontentloaded" }); await p.waitForSelector("#ar");
  return { p, errs };
}
for (const [l, path, T] of [
  ["es", "/sigue-disponible/", { neg: "Maribel Nails", h: "Martes a sábado de 10 a 7", precio: /40 USD.*55 USD/, q: "¿Cuánto cuesta el gel?", sale: "platicamos", canal: "Instagram", wa: "+16025550101" }],
  ["en", "/en/still-available/", { neg: "Sparkle Homes", h: "Monday to Friday, 8 to 4", precio: /140 USD.*220 USD/, q: "How much is a cleaning?", sale: "our chat", canal: "Instagram", wa: "+16025550102" }],
]) for (const w of [360, 390, 1280]) {
  const d = `${l} ${w}`, { p, errs } = await abrir(path + PRE[l], w), correo = `delivered+p${l}${w}${Date.now()}@resend.dev`;
  await p.waitForSelector("#ar-cf", { timeout: 8000 }); await p.waitForFunction(() => document.querySelector("#ar-chat .ar-m.b:not(.ar-ty)"));
  assert.ok(!p.url().includes("pre="), `${d}: el sello sale de la dirección`);
  assert.match(await p.locator("#ar").innerText(), new RegExp(`${T.neg}[\\s\\S]*${T.sale}`)); assert.ok((await p.locator("#ar-ld").innerText()).includes(T.h), d);
  assert.equal(await p.locator("#ar-pq [data-q]").first().innerText(), T.q); assert.match(await p.locator("#ar-chat .ar-m.b").innerText(), T.precio);
  const ver = await p.locator("#ar-pq [data-q]").allInnerTexts();
  assert.equal(ver.filter((x) => /cu[aá]nto c|how much/i.test(x)).length, 1, `${d}: una sola pregunta de precio`);
  const sw = await p.evaluate(() => document.documentElement.scrollWidth); assert.ok(sw <= w, `${d}: se desborda a ${sw}`);
  if (axe) { await p.evaluate(axe); assert.deepEqual(await p.evaluate(async () => (await window.axe.run("#ar", { runOnly: ["wcag2a", "wcag2aa"] })).violations.map((x) => x.id)), [], d); }
  if (SHOTS) { await p.waitForTimeout(900); await p.locator("#wiz").screenshot({ path: `${SHOTS}/${l}-${w}-2.png` }); }
  await p.click("#ar-go"); await p.waitForSelector("#ar-wa"); assert.equal(await p.inputValue("#ar-wa"), T.wa);
  assert.equal(await p.locator('[data-c][aria-pressed="true"]').innerText(), T.canal); if (SHOTS) { await p.waitForTimeout(900); await p.locator("#wiz").screenshot({ path: `${SHOTS}/${l}-${w}-3.png` }); }
  await p.fill("#ar-mail", correo); await p.check("#ar-ok"); await p.click("#ar-go"); await p.waitForSelector(".ar-fin");
  const c = (await (await fetch(CLIENTES)).json()).find((x) => x.intake.correo === correo);
  assert.equal(c.intake.negocio, T.neg); assert.equal(c.myFields.hours, T.h); assert.match(c.myFields.faq_1, T.precio);
  assert.deepEqual([...[1, 2, 3, 4, 5].map((n) => c.myFields[`faq_${n}`]).filter(Boolean).map((t) => t.split(" | ")[0]), ...(c.aprende || []).map((x) => x.q)], ver);
  assert.deepEqual(errs, [], d); console.log("OK", d); await p.close();
}
{ // Dijo su giro pero no el nombre: se queda en la pantalla 1 con lo demás puesto.
  const { p, errs } = await abrir("/sigue-disponible/" + PRE.medio, 390); await p.waitForSelector('[data-g="salon"][aria-pressed="true"]'); assert.ok(await p.locator("#ar-neg").isVisible());
  await p.fill("#ar-neg", "Uñas QA"); await p.click("#ar-go"); await p.waitForSelector("#ar-cf"); await p.waitForFunction(() => /40 USD/.test(document.querySelector("#ar-chat")?.textContent)); assert.deepEqual(errs, []); console.log("OK sin nombre"); await p.close();
}
{ // Sin plática: el alta de siempre, con su celular.
  const { p, errs } = await abrir("/sigue-disponible/" + PRE.nada, 390); await p.waitForTimeout(1500); assert.equal(await p.inputValue("#ar-neg"), ""); assert.ok(!(await p.locator("#ar").innerText()).includes("platicamos")); assert.deepEqual(errs, []); console.log("OK sin plática"); await p.close();
}
await b.close(); srv.close();
