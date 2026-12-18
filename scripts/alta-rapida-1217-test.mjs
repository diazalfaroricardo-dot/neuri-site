// bots-alta-inmediata-1217: alta nueva de neuri.bots, ES/EN a 360, 390 y 1280.
// Sirve el sitio local y contesta por sd.neuri.tech (nada sale a producción). Con SD=http://127.0.0.1:puerto usa un
// sd-setup local de verdad. Revisa: apagada = forma de siempre; encendida = giro → pláticas → horario → envío.
// Uso: CHROME=/ruta/chrome AXE=/ruta/axe.min.js [SD=http://127.0.0.1:4000] [SHOTS=/dir] node scripts/alta-rapida-1217-test.mjs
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
async function abrir(path, w, on) {
  const p = await b.newPage({ viewport: { width: w, height: 844 } });
  const st = { enviado: null, errs: [] };
  p.on("pageerror", (e) => st.errs.push(e.message));
  await p.addInitScript(() => { try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch {} });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, async (r) => {
    const u = new URL(r.request().url());
    const cors = { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type" };
    const json = (o, s = 200) => r.fulfill({ status: s, contentType: "application/json", headers: cors, body: JSON.stringify(o) });
    if (u.hostname !== "sd.neuri.tech") return r.abort();
    if (r.request().method() === "OPTIONS") return r.fulfill({ status: 204, headers: cors });
    if (u.pathname === "/estado") return json({ meta: "open", whatsapp: "on", altaInmediata: { estado: on ? "on" : "off" } });
    if (u.pathname === "/intake") st.enviado = JSON.parse(r.request().postData());
    if (process.env.SD) { const x = await fetch(process.env.SD + u.pathname + u.search, { method: r.request().method(), headers: { "content-type": "application/json" }, body: r.request().postData() || undefined, redirect: "manual" }); return r.fulfill({ status: x.status, headers: { ...cors, "content-type": x.headers.get("content-type") || "text/plain" }, body: await x.text() }); }
    if (u.pathname === "/alta/vista") { const q = JSON.parse(r.request().postData()); return json({ ok: true, giro: q.giro, faltaHorario: !q.horario, respuestas: [...(q.horario ? [{ q: "¿A qué hora abren?", a: `Nuestro horario es ${q.horario}.` }] : []), { q: "¿Cuánto cuesta?", a: "Depende; dime cuál <b>quieres</b>." }] }); }
    if (u.pathname === "/alta/previa") return json(JSON.parse(r.request().postData()).pre === "ok" ? { ok: true, whatsapp: "+16025550142", correo: "" } : { ok: false }, 200);
    if (u.pathname === "/intake" && /^ya\+/.test(st.enviado.correo)) return json({ id: "qa", existing: true });
    if (u.pathname === "/intake") return json({ id: "qa", status: "awaiting_connection", missing: [], connect: "open", connectUrl: "https://sd.neuri.tech/conectar?t=qa" });
    return r.fulfill({ status: 200, contentType: "text/html", body: "<h1>tarjeta</h1>" });
  });
  await p.goto(BASE + path, { waitUntil: "domcontentloaded" });
  return { p, st };
}
const revisa = async (p, w, donde) => {
  const r = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, chicos: [...document.querySelectorAll("#ar button, #ar input:not([type=checkbox])")].filter((e) => e.offsetParent && e.getBoundingClientRect().height < 44).map((e) => e.outerHTML.slice(0, 80)), sin: [...document.querySelectorAll("#ar input")].filter((e) => !e.labels.length).length }));
  assert.ok(r.sw <= w, `${donde}: se desborda a ${r.sw}`); assert.deepEqual(r.chicos, [], `${donde}: botones de menos de 44 px`); assert.equal(r.sin, 0, `${donde}: campo sin etiqueta`);
  if (axe) { await p.waitForTimeout(500); if (!(await p.evaluate(() => !!window.axe))) await p.evaluate(axe); const v = await p.evaluate(async () => (await window.axe.run("#ar", { runOnly: ["wcag2a", "wcag2aa"] })).violations.map((x) => x.id + " " + x.nodes[0].html.slice(0, 120))); assert.deepEqual(v, [], `${donde}: axe`); }
};
for (const [l, path] of [["es", "/sigue-disponible/"], ["en", "/en/still-available/"]]) {
  { const { p } = await abrir(path, 390, false); await p.waitForTimeout(900); assert.ok(await p.locator("#f").isVisible(), `${l}: apagada debe quedar la forma de siempre`); assert.equal(await p.locator("#ar").count(), 0); await p.close(); }
  { const { p } = await abrir(path + "?alta=abc", 390, true); await p.waitForTimeout(900); assert.ok(await p.locator("#f").isVisible(), `${l}: un alta empezada sigue en su forma`); await p.close(); }
  for (const w of [360, 390, 1280]) {
    const d = `${l} ${w}`, { p, st } = await abrir(path, w, true);
    const foto = async (n) => { if (process.env.SHOTS) { await p.waitForTimeout(950); await p.locator("#wiz").screenshot({ path: `${process.env.SHOTS}/${l}-${w}-${n}.png` }); } };
    await p.waitForSelector("#ar"); assert.ok(!(await p.locator("#f").isVisible()), `${d}: la forma vieja no debe verse`);
    await revisa(p, w, d + " paso 1"); await foto(1);
    await p.click("#ar-go"); assert.ok(await p.locator("#ar-e").isVisible(), `${d}: avisa si falta el giro`);
    await p.click('[data-g=""]'); assert.ok(await p.locator('[data-m="otro"]').isVisible(), `${d}: Otro abre más giros`);
    await p.click('[data-g="salon"]'); await p.click("#ar-go"); assert.equal(await p.locator("#ar-neg").getAttribute("aria-invalid"), "true");
    await p.fill("#ar-neg", "Ana <i>Nails"); await p.click("#ar-go");
    await p.waitForSelector("#ar-chat"); assert.equal(await p.locator("#ar i:not(.on):not([class=''])").filter({ hasText: "Nails" }).count(), 0, `${d}: el nombre no es HTML`);
    await p.waitForTimeout(950); assert.equal(await p.locator("#ar-chat .ar-m").count(), 2); await revisa(p, w, d + " paso 2"); await foto(2);
    await p.click("[data-h] >> nth=1"); await p.waitForSelector(".ar-h.ok"); await p.waitForTimeout(950);
    assert.match(await p.locator("#ar-chat").innerText(), /10 (a|to) 6/, `${d}: contesta con su horario`); await foto(3);
    await p.click("#ar-go"); await p.waitForSelector("#ar-mail"); await revisa(p, w, d + " paso 3"); await foto(4);
    await p.click("#ar-go"); assert.equal(await p.locator("#ar-wa").getAttribute("aria-invalid"), "true");
    await p.fill("#ar-wa", "602 555 0100"); await p.fill("#ar-mail", `delivered+${l}${w}@resend.dev`);
    await p.click("#ar-go"); assert.equal(st.enviado, null, `${d}: sin permiso no manda nada`);
    await p.click("#ar-back"); await p.waitForSelector("#ar-chat"); await p.click("#ar-go");
    assert.equal(await p.locator("#ar-wa").inputValue(), "602 555 0100", `${d}: regresar no borra lo escrito`);
    await p.check("#ar-ok"); await p.click("#ar-go"); await p.waitForURL(/sd\.neuri\.tech\/conectar/);
    assert.equal(st.enviado.giroPre, "salon"); assert.equal(st.enviado.donde, "WhatsApp"); assert.equal(st.enviado.consent, "on"); assert.equal(st.enviado.idioma, l); assert.match(st.enviado.horario, /10/); assert.match(st.enviado.plan, /49/);
    assert.deepEqual(st.errs, [], d); console.log("OK", d); await p.close();
  }
}
// 17-dic 20:43 y 20:45 (Ricardo): el cierre se queda a la vista y con diseño; el celular llega de WhatsApp sellado.
for (const [l, path] of [["es", "/sigue-disponible/"], ["en", "/en/still-available/"]]) {
  const { p, st } = await abrir(path + "?pre=ok&utm_source=wa#x", 390, true);
  await p.waitForSelector("#ar"); assert.ok(!p.url().includes("pre="), `${l}: el sello se quita de la dirección`); assert.ok(p.url().includes("utm_source=wa"), `${l}: lo demás se queda`);
  await p.click('[data-g="salon"]'); await p.fill("#ar-neg", "Ana Nails"); await p.click("#ar-go"); await p.waitForSelector("#ar-chat"); await p.click("#ar-go"); await p.waitForSelector("#ar-wa");
  assert.equal(await p.locator("#ar-wa").inputValue(), "+16025550142", `${l}: su celular ya viene puesto`); assert.ok(await p.locator(".ar-pre").isVisible()); await revisa(p, 390, l + " prellenado");
  await p.fill("#ar-mail", "ya+qa@resend.dev"); await p.check("#ar-ok"); await p.click("#ar-go"); await p.waitForSelector(".ar-fin"); await p.waitForTimeout(700);
  const y = await p.locator(".ar-fin h3").evaluate((e) => e.getBoundingClientRect().top); assert.ok(y > 0 && y < 600, `${l}: el cierre queda a la vista (${y})`);
  await revisa(p, 390, l + " cierre"); await p.click("#ar-otro"); await p.waitForSelector("#ar-f3"); assert.equal(await p.locator("#ar-mail").inputValue(), "");
  assert.deepEqual(st.errs, [], l); console.log("OK", l, "cierre y prellenado"); await p.close();
}
// 18-dic 09:00 (Ricardo «A»): en celular el aviso de anuncios espera a que terminen el alta.
{
  const p = await b.newPage({ viewport: { width: 390, height: 844 } }); let pixel = 0;
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, (r) => { const u = r.request().url(); if (u.includes("facebook")) pixel++; const j = (o) => r.fulfill({ status: 200, contentType: "application/json", headers: { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type" }, body: JSON.stringify(o) });
    return u.endsWith("/estado") ? j({ whatsapp: "on", altaInmediata: { estado: "on" } }) : u.endsWith("/alta/vista") ? j({ ok: true, giro: "salon", faltaHorario: false, respuestas: [{ q: "q", a: "a" }] }) : u.endsWith("/intake") ? j({ id: "qa", existing: true }) : r.abort(); });
  await p.addInitScript(() => { window.__NEURI_ANALYTICS_FORCE = true; });
  await p.goto(BASE + "/sigue-disponible/#alta", { waitUntil: "domcontentloaded" }); await p.waitForSelector("#ar"); if (!(await p.locator('script[src*="consent.js"]').count())) await p.addScriptTag({ url: "/assets/consent.js" });
  await p.waitForSelector(".nc-bar.on", { state: "attached" }); await p.locator("#wiz").scrollIntoViewIfNeeded(); await p.waitForTimeout(900);
  const ve = () => p.locator(".nc-bar").isVisible();
  assert.equal(await ve(), false, "el aviso no tapa el alta");
  await p.click('[data-g="salon"]'); await p.fill("#ar-neg", "Ana"); await p.click("#ar-go"); await p.waitForSelector("#ar-chat"); await p.click("#ar-go"); await p.fill("#ar-wa", "6025550100"); await p.fill("#ar-mail", "a@b.co"); await p.check("#ar-ok"); assert.equal(await ve(), false);
  await p.click("#ar-go"); await p.waitForSelector(".ar-fin"); await p.waitForTimeout(900); assert.equal(await ve(), true, "al terminar sí pregunta");
  assert.equal(pixel, 0, "sin respuesta no hay pixel"); console.log("OK aviso de anuncios espera al alta"); await p.close();
}
await b.close(); srv.close();
