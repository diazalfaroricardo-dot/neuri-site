// bots-alta-calidad-giro-1218: pantalla 2 editable, ES/EN a 360, 390 y 1280, contra un sd-setup local de verdad con
// BOTS_ALTA_GIRO (SD=, lector del sitio simulado). CLIENTES= regresa las altas guardadas, para comparar.
// Uso: CHROME=… AXE=… SD=http://127.0.0.1:4000 CLIENTES=http://127.0.0.1:4001 [SHOTS=/dir] node scripts/alta-calidad-1218-test.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { chromium } from "playwright-core";
if (!process.env.SD) { console.log("SALTADA: necesita un sd-setup local (SD=)"); process.exit(0); }
const ROOT = new URL("..", import.meta.url).pathname, { SD, CLIENTES, SHOTS } = process.env;
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
const srv = createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, "http://x").pathname); if (p.endsWith("/")) p += "index.html";
  try { const b = readFileSync(join(ROOT, p)); r.writeHead(200, { "content-type": MIME[extname(p)] || "application/octet-stream" }); r.end(b); } catch { r.writeHead(404); r.end(); }
});
await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
const BASE = `http://127.0.0.1:${srv.address().port}`, axe = process.env.AXE ? readFileSync(process.env.AXE, "utf8") : "";
const b = await chromium.launch({ executablePath: process.env.CHROME });
async function abrir(path, w) {
  const p = await b.newPage({ viewport: { width: w, height: 844 } }), st = { enviado: null, errs: [], cae: false };
  p.on("pageerror", (e) => st.errs.push(e.message));
  await p.addInitScript(() => { try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch {} });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, async (r) => {
    const u = new URL(r.request().url()), headers = { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type" };
    if (u.hostname !== "sd.neuri.tech" || st.cae) return r.abort();
    if (r.request().method() === "OPTIONS") return r.fulfill({ status: 204, headers });
    if (u.pathname === "/intake") st.enviado = JSON.parse(r.request().postData());
    const x = await fetch(SD + u.pathname + u.search, { method: r.request().method(), headers: { "content-type": "application/json" }, body: r.request().postData() || undefined });
    return r.fulfill({ status: x.status, headers: { ...headers, "content-type": x.headers.get("content-type") || "text/plain" }, body: await x.text() });
  });
  await p.goto(BASE + path, { waitUntil: "domcontentloaded" }); await p.waitForSelector("#ar");
  return { p, st };
}
const revisa = async (p, w, donde) => {
  await p.waitForTimeout(1300);
  const r = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, chicos: [...document.querySelectorAll("#ar button, #ar textarea, #ar input:not([type=checkbox])")].filter((e) => e.offsetParent && e.getBoundingClientRect().height < 44).map((e) => e.outerHTML.slice(0, 90)), sin: [...document.querySelectorAll("#ar input, #ar textarea")].filter((e) => !e.labels.length && !e.getAttribute("aria-label")).length }));
  assert.ok(r.sw <= w, `${donde}: se desborda a ${r.sw}`); assert.deepEqual(r.chicos, [], `${donde}: menos de 44 px`); assert.equal(r.sin, 0, `${donde}: campo sin etiqueta`);
  if (axe) { if (!(await p.evaluate(() => !!window.axe))) await p.evaluate(axe); const v = await p.evaluate(async () => (await window.axe.run("#ar", { runOnly: ["wcag2a", "wcag2aa"] })).violations.map((x) => x.id + " " + x.nodes[0].html.slice(0, 120))); assert.deepEqual(v, [], `${donde}: axe`); }
};
const dice = async (p, re, d) => { await p.waitForFunction((s) => new RegExp(s, "i").test(document.querySelector("#ar-chat .ar-m.b:not(.ar-ty)")?.textContent || ""), re, { timeout: 6000 }).catch(async () => assert.fail(`${d}: esperaba ${re} y dice «${await p.locator("#ar-chat").innerText()}»`)); };
for (const [l, path, T] of [
  ["es", "/sigue-disponible/", { corte: "Corte", tinte: "Tinte", otra: "keratina", reK: "hacemos keratina", si: "Sí", reC: "sin cita", dep: "Depende del servicio", q: "¿Hablan inglés?", a: "Sí, desde $30.", reA: "desde 30 USD", dato: "Hay estacionamiento atrás", h: "Lunes a sábado de 9 a 7", nueva: "¿Cuándo abres?", h2: "Martes a sábado de 10 a 6" }],
  ["en", "/en/still-available/", { corte: "Haircut", tinte: "Hair color", otra: "keratin", reK: "offer haircut.*keratin", si: "Yes", reC: "walk-ins are welcome", dep: "Depends on the service", q: "Do you speak Spanish?", a: "Yes, from $30.", reA: "from 30 USD", dato: "Parking in the back", h: "Monday to Saturday, 9 to 7", nueva: "When are you open?", h2: "Tuesday to Saturday, 10 to 6" }],
]) for (const w of [360, 390, 1280]) {
  const d = `${l} ${w}`, { p, st } = await abrir(path, w), correo = `delivered+c${l}${w}${Date.now()}@resend.dev`;
  const foto = async (n) => { if (SHOTS) { await p.waitForTimeout(1000); await p.locator("#wiz").screenshot({ path: `${SHOTS}/${l}-${w}-${n}.png` }); } };
  await revisa(p, w, d + " paso 1"); await foto("1");
  await p.click('[data-g="cabello"]'); await p.fill("#ar-neg", "Salón <b>Luz"); await p.fill("#ar-sit", "salonluz.com"); await p.click("#ar-go");
  await p.waitForSelector("#ar-cf .ar-cf"); assert.match(await p.locator("#ar-ld").innerText(), /1200 W Main/); await revisa(p, w, d + " paso 2"); await foto("2");
  if (SHOTS && w === 390) await p.screenshot({ path: `${SHOTS}/${l}-vista.png` });
  // Servicios: marca dos, agrega uno suyo y confirma.
  const op = (t) => p.locator("#ar-cf .ar-q", { hasText: new RegExp(`^${t}$`) }).click();
  await op(T.corte); await op(T.tinte); await p.click("#ar-ot"); await p.fill("#ar-op", T.otra); await p.keyboard.press("Enter"); await foto("3"); await p.click("#ar-li"); await dice(p, T.reK, d);
  await op(T.dep); await dice(p, T.dep, d); await op(T.si); await dice(p, T.reC, d); await p.waitForSelector(".ar-re"); await revisa(p, w, d + " resumen"); await foto("4");
  // Cambia una ya contestada, edita una respuesta, agrega pregunta, dato y corrige el horario.
  await p.click('[data-re="1"]'); await op("No"); await dice(p, l === "es" ? "No pedimos depósito" : "don't ask for a deposit", d); await p.waitForSelector(".ar-re");
  await p.click("#ar-lz"); await revisa(p, w, d + " editar"); await p.fill("#ar-fa", ""); await p.click("#ar-fo .ar-ls"); assert.ok(await p.locator("#ar-fe").isVisible(), d);
  await p.fill("#ar-fa", "http://malo.com"); await p.click("#ar-fo .ar-ls"); await p.waitForFunction(() => /ligas|links/.test(document.querySelector("#ar-fe").textContent)); await p.fill("#ar-fa", "Nada de depósito / No deposit."); await foto("5"); await p.click("#ar-fo .ar-ls"); await dice(p, "Nada de dep", d);
  await p.click("#ar-nva"); await p.fill("#ar-fq", T.q); await p.fill("#ar-fa", T.a); await p.click("#ar-fo .ar-ls"); await dice(p, T.reA, d);
  await p.click("#ar-md"); await p.fill("#ar-ed", T.dato); await p.keyboard.press("Enter"); assert.match(await p.locator("#ar-ld").innerText(), new RegExp(T.dato));
  await p.click('[data-ed="hours"]'); await p.fill("#ar-ed", T.h); await p.click("#ar-eo"); await dice(p, T.h, d);
  await p.click('[data-ed="payment_methods"]'); await p.fill("#ar-ed", "http://x.co"); await p.click("#ar-eo"); await p.waitForSelector("#ar-e:visible"); await p.fill("#ar-ed", "Zelle"); await p.click("#ar-eo"); await p.waitForSelector("#ar-eo", { state: "detached" });
  // Sin red no pierde nada y avisa.
  st.cae = true; await p.click('[data-re="2"]'); await p.locator("#ar-cf .ar-q").nth(1).click(); await p.waitForSelector("#ar-e:visible"); assert.ok(await p.locator(".ar-re, #ar-cf .ar-q").count()); st.cae = false;
  await revisa(p, w, d + " editado"); await foto("6");
  const ver = await p.locator("#ar-pq [data-q]").allInnerTexts();
  await p.click("#ar-go"); await p.waitForSelector("#ar-wa"); await p.click("#ar-back"); await p.waitForSelector("#ar-cf"); assert.deepEqual(await p.locator("#ar-pq [data-q]").allInnerTexts(), ver, `${d}: regresar no borra`);
  await p.click("#ar-go"); await p.fill("#ar-wa", "602 555 0100"); await p.fill("#ar-mail", correo); await p.check("#ar-ok"); await p.click("#ar-go"); await p.waitForSelector(".ar-fin"); await foto("7");
  // Lo guardado es lo que se vio.
  const c = (await (await fetch(CLIENTES)).json()).find((x) => x.intake.correo === correo), todas = [...[1, 2, 3, 4, 5].map((n) => c.myFields[`faq_${n}`]).filter(Boolean).map((t) => t.split(" | ")[0]), ...(c.aprende || []).map((x) => x.q)];
  assert.deepEqual(todas, ver, `${d}: preguntas guardadas`); assert.equal(c.myFields.hours, T.h); assert.equal(c.myFields.payment_methods, "Zelle"); assert.ok(c.datosDueno.includes(T.dato)); assert.deepEqual(c.booking.services.map((s) => s.name), [T.corte, T.tinte]); assert.equal(c.booking.hours["1"][0][0], "09:00");
  assert.deepEqual(st.errs, [], d); console.log("OK", d, `${ver.length} preguntas`); await p.close();
  // Sin página, o si no se pudo leer: primero el horario; cada giro llega al final con tres toques.
  for (const [g, sit] of w === 390 ? [["salon", ""], ["barberia", ""], ["jardineria", "falla.com"], ["limpieza", ""], ["taqueria", ""], ["boutique", ""], ["taller", ""], ["perfumeria", ""], ["bienes_raices", ""], ["fitness", ""], ["otro", ""]] : []) {
    const { p, st } = await abrir(path, w); if (!(await p.locator(`[data-g="${g}"]`).count())) await p.click('[data-g=""]');
    await p.click(`[data-g="${g}"], [data-m="${g}"]`); await p.fill("#ar-neg", "QA"); if (sit) await p.fill("#ar-sit", sit); await p.click("#ar-go"); await p.waitForSelector("#ar-cf .ar-cf"); assert.equal(await p.locator("#ar-cq").innerText(), T.nueva);
    for (let n = 0; n < 3; n++) { await p.waitForFunction((k) => document.querySelector(".ar-fi small")?.textContent.startsWith(k), String(n + 1)); const li = await p.locator("#ar-li").count() || !(await p.locator("#ar-cf [data-o]").count()); if (await p.locator("#ar-cf [data-o]").count()) await p.locator("#ar-cf [data-o]").first().click(); else { await p.fill("#ar-op", "Mesa, Tempe"); await p.keyboard.press("Enter"); } if (li) await p.click("#ar-li"); }
    await p.waitForSelector(".ar-re"); await revisa(p, w, `${d} ${g}`); assert.deepEqual(st.errs, []); console.log("OK", l, g); await p.close();
  }
}
await b.close(); srv.close();
