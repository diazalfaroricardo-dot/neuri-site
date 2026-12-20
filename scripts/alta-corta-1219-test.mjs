// bots-alta-corta-1219 (🔒 BOTS_ALTA_CORTA): giros en la portada, asistente + canal + permisos en una pantalla, ES/EN.
// Nada sale a producción. Uso: CHROME=/ruta/chrome AXE=/ruta/axe.min.js [SHOTS=/dir] node scripts/alta-corta-1219-test.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { chromium } from "playwright-core";
const ROOT = new URL("..", import.meta.url).pathname;
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
const srv = createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, "http://x").pathname);
  if (p.endsWith("/")) p += "index.html";
  try { const b = readFileSync(join(ROOT, p)); r.writeHead(200, { "content-type": MIME[extname(p)] || "application/octet-stream" }); r.end(b); } catch { r.writeHead(404); r.end(); }
});
await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
const BASE = `http://127.0.0.1:${srv.address().port}`;
const axe = process.env.AXE ? readFileSync(process.env.AXE, "utf8") : "";
const b = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
async function abrir(path, w, corta = true) {
  const p = await b.newPage({ viewport: { width: w, height: 844 } }), st = { enviado: null, plan: null, errs: [] };
  p.on("pageerror", (e) => st.errs.push(e.message));
  await p.addInitScript(() => { try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch {} });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => {
    const u = new URL(r.request().url()), cors = { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type" };
    const j = (o) => r.fulfill({ status: 200, contentType: "application/json", headers: cors, body: JSON.stringify(o) });
    if (u.hostname !== "sd.neuri.tech") return r.abort();
    if (r.request().method() === "OPTIONS") return r.fulfill({ status: 204, headers: cors });
    if (u.pathname === "/estado") return j({ meta: "open", whatsapp: "on", altaInmediata: { estado: "on" }, altaGiro: { estado: "on" }, altaCorta: corta ? "on" : "off" });
    if (u.pathname === "/alta/vista") {
      const q = JSON.parse(r.request().postData()); st.plan = q.plan;
      return j({ ok: true, giro: q.giro, faltaHorario: false, respuestas: [{ q: "q", a: "a" }], detalle: { confirma: [{ id: "horario", n: "Horario", t: "¿A qué hora abres?", o: ["9 a 5"], multi: false }], respuestas: [{ id: "r1", q: "¿Cuánto cuesta?", a: "Depende; dime cuál <b>quieres</b>." }] }, ...(corta ? { corta: true, casilla: { resumen: "Se renueva sola por $49 USD.", texto: "Entiendo que se renueva." } } : {}) });
    }
    if (u.pathname === "/intake") { st.enviado = JSON.parse(r.request().postData()); return j(/^ya\+/.test(st.enviado.correo) ? { id: "qa", existing: true } : { id: "qa", connect: "open", connectUrl: "https://sd.neuri.tech/pagar?t=qa&autorenew=1" }); }
    return r.fulfill({ status: 200, contentType: "text/html", body: "<h1>Stripe</h1>" });
  });
  await p.goto(BASE + path, { waitUntil: "domcontentloaded" }); await p.waitForSelector("#ar");
  return { p, st };
}
const revisa = async (p, w, zona, donde) => {
  await p.waitForTimeout(600);
  const r = await p.evaluate((z) => ({ sw: document.documentElement.scrollWidth, chicos: [...document.querySelectorAll(`${z} button, ${z} summary, ${z} input:not([type=checkbox])`)].filter((e) => e.offsetParent && e.getBoundingClientRect().height < 44).map((e) => e.outerHTML.slice(0, 80)), casillas: [...document.querySelectorAll(`${z} input[type=checkbox]`)].filter((e) => e.getBoundingClientRect().width < 24).length }), zona);
  assert.ok(r.sw <= w, `${donde}: se desborda a ${r.sw}`); assert.deepEqual(r.chicos, [], `${donde}: botones de menos de 44 px`); assert.equal(r.casillas, 0, `${donde}: casilla de menos de 24 px`);
  if (axe) { if (!(await p.evaluate(() => !!window.axe))) await p.evaluate(axe); const v = await p.evaluate(async (z) => (await window.axe.run(z, { runOnly: ["wcag2a", "wcag2aa"] })).violations.map((x) => x.id + " " + x.nodes[0].html.slice(0, 120)), zona); assert.deepEqual(v, [], `${donde}: axe`); }
};
for (const [l, path] of [["es", "/sigue-disponible/"], ["en", "/en/still-available/"]]) {
  { const { p } = await abrir(path, 390, false); await p.waitForTimeout(400); assert.equal(await p.locator("#ar-hero").count(), 0, `${l}: apagada no cambia la portada`); assert.ok(await p.locator('#inicio .cta-row a.btn-m').isVisible()); await p.close(); }
  for (const w of [360, 390, 1280]) {
    const d = `${l} ${w}`, { p, st } = await abrir(path, w);
    const foto = async (n, z) => { if (process.env.SHOTS) { await p.waitForTimeout(900); await p.locator(z).screenshot({ path: `${process.env.SHOTS}/${l}-${w}-${n}.png` }); } };
    await p.waitForSelector("#ar-hero"); assert.ok(!(await p.locator("#inicio .cta-row a.btn-m").isVisible()), `${d}: un solo camino en la portada`); await revisa(p, w, "#ar-hero", `${d} portada`);
    await p.click('#ar-hero [data-hg="salon"]');
    assert.equal(await p.evaluate(() => document.activeElement.id), "ar-neg", `${d}: listo para escribir el nombre`);
    await p.waitForTimeout(400); const y = await p.locator("#ar-neg").evaluate((e) => e.getBoundingClientRect().bottom); assert.ok(y > 60 && y < 500, `${d}: el nombre queda a la vista arriba del teclado (${Math.round(y)})`);
    await revisa(p, w, "#ar", `${d} nombre`); await foto(1, "#ar");
    await p.click("#ar-cg"); assert.equal(await p.locator('[data-g="salon"]').getAttribute("aria-pressed"), "true", `${d}: Cambiar enseña los giros`);
    await p.fill("#ar-neg", "Ana <i>Nails"); await p.click("#ar-go"); await p.waitForSelector("#ar-f3");
    assert.match(st.plan, /49/, `${d}: pide la casilla de su plan`);
    assert.equal(await p.locator("#ar-wa").count(), 0, `${d}: ya no pide celular`); assert.equal(await p.locator("#ar-rk").isChecked(), false, `${d}: la casilla nunca viene marcada`); assert.equal(await p.locator("#ar-ok").isChecked(), false);
    await revisa(p, w, "#ar", `${d} asistente`); await foto(2, "#ar");
    await p.click(".ar-aj summary"); await p.waitForSelector("#ar-nva"); await revisa(p, w, "#ar", `${d} ajustar`); await p.click("[data-o]"); await p.waitForSelector("[data-re]");
    await p.click('[data-c="Instagram"]'); await p.fill("#ar-mail", `delivered+${l}${w}@resend.dev`);
    await p.click("#ar-go"); assert.ok(await p.locator("#ar-e3").isVisible()); await p.check("#ar-ok"); await p.click("#ar-go"); assert.equal(st.enviado, null, `${d}: sin aceptar la renovación no manda nada`);
    await p.goBack(); await p.waitForSelector("#ar-f1"); assert.equal(await p.locator("#ar-neg").inputValue(), "Ana <i>Nails"); await p.click("#ar-go"); await p.waitForSelector("#ar-f3");
    assert.match(await p.locator("#ar-mail").inputValue(), /delivered/, `${d}: Atrás no borra el correo`); assert.equal(await p.locator('[data-c="Instagram"]').getAttribute("aria-pressed"), "true");
    await p.check("#ar-rk"); await p.click("#ar-go"); await p.waitForURL(/\/pagar/);
    const e = st.enviado; assert.equal(e.autorenew, "1"); assert.equal(e.renovacion, "Se renueva sola por $49 USD. Entiendo que se renueva."); assert.ok(!("whatsapp" in e)); assert.equal(e.donde, "Instagram"); assert.equal(e.consent, "on");
    assert.deepEqual(st.errs, [], d); console.log("OK", d); await p.close();
  }
  { // Correo que ya existe → otro correo regresa a la misma pantalla.
    const { p, st } = await abrir(path, 390); await p.click('#ar-hero [data-hg="barberia"]'); await p.fill("#ar-neg", "Barba"); await p.click("#ar-go"); await p.waitForSelector("#ar-f3");
    await p.fill("#ar-mail", "ya+qa@resend.dev"); await p.check("#ar-ok"); await p.check("#ar-rk"); await p.click("#ar-go"); await p.click("#ar-otro"); await p.waitForSelector("#ar-f3"); assert.equal(await p.locator("#ar-mail").inputValue(), "");
    assert.deepEqual(st.errs, []); console.log("OK", l, "ya existe"); await p.close();
  }
}
await b.close(); srv.close();
