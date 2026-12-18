// bots-carrera-setup-1218: foto en el alta, ES/EN a 360, 390 y 1280, contra un sd-setup local de verdad con BOTS_ALTA_FOTO
// (SD=, lector de la foto simulado). CLIENTES= regresa las altas guardadas, para comparar.
// Uso: CHROME=… AXE=… SD=http://127.0.0.1:4000 CLIENTES=http://127.0.0.1:4001 [SHOTS=/dir] node scripts/alta-foto-1218-test.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { chromium } from "playwright-core";
const ROOT = new URL("..", import.meta.url).pathname, { SD, CLIENTES, SHOTS } = process.env;
if (!SD) { console.log("- sin SD=: se salta (necesita un sd-setup local)"); process.exit(0); }
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
const srv = createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, "http://x").pathname); if (p.endsWith("/")) p += "index.html";
  try { const b = readFileSync(join(ROOT, p)); r.writeHead(200, { "content-type": MIME[extname(p)] || "application/octet-stream" }); r.end(b); } catch { r.writeHead(404); r.end(); }
});
await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
const BASE = `http://127.0.0.1:${srv.address().port}`, axe = process.env.AXE ? readFileSync(process.env.AXE, "utf8") : "";
const b = await chromium.launch({ executablePath: process.env.CHROME });
let ip = 1;
async function abrir(path, w, sinFoto) {
  const p = await b.newPage({ viewport: { width: w, height: 844 } }), st = { errs: [], cae: false, fotos: 0 }, mia = `10.0.0.${ip++}`;
  p.on("pageerror", (e) => st.errs.push(e.message));
  await p.addInitScript(() => { try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch {} });
  await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, async (r) => {
    const q = r.request(), u = new URL(q.url()), headers = { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type" };
    if (u.hostname !== "sd.neuri.tech" || (st.cae && u.pathname === "/alta/foto")) return r.abort();
    if (q.method() === "OPTIONS") return r.fulfill({ status: 204, headers });
    if (u.pathname === "/alta/foto") st.fotos++;
    const x = await fetch(SD + u.pathname + u.search, { method: q.method(), headers: { "content-type": q.headers()["content-type"] || "application/json", "x-forwarded-for": mia }, body: q.postDataBuffer() || undefined });
    let t = await x.text(); if (sinFoto && u.pathname === "/estado") t = JSON.stringify({ ...JSON.parse(t), altaFoto: "off" });
    return r.fulfill({ status: x.status, headers: { ...headers, "content-type": x.headers.get("content-type") || "text/plain" }, body: t });
  });
  await p.goto(BASE + path, { waitUntil: "domcontentloaded" }); await p.waitForSelector("#ar");
  return { p, st };
}
const revisa = async (p, w, donde) => {
  await p.waitForTimeout(1000);
  const r = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, chicos: [...document.querySelectorAll("#ar button")].filter((e) => e.offsetParent && e.getBoundingClientRect().height < 44).map((e) => e.textContent) }));
  assert.ok(r.sw <= w, `${donde}: se desborda a ${r.sw}`); assert.deepEqual(r.chicos, [], `${donde}: menos de 44 px`);
  if (axe) { if (!(await p.evaluate(() => !!window.axe))) await p.evaluate(axe); const v = await p.evaluate(async () => (await window.axe.run("#ar", { runOnly: ["wcag2a", "wcag2aa"] })).violations.map((x) => x.id + " " + x.nodes[0].html.slice(0, 120))); assert.deepEqual(v, [], donde); }
};
// Una foto de verdad, grande (2400 px): se tiene que achicar antes de salir.
const lista = await (async () => { const p = await b.newPage({ viewport: { width: 2400, height: 1800 } }); await p.setContent('<body style="margin:0;background:#0B5E3A;color:#fff;font:120px serif;padding:120px"><h1>Ana Nails</h1><p>Gel desde $45</p><p>Acrílico $60</p><p>Martes a sábado, 10 a 6</p>'); const x = await p.screenshot(); await p.close(); return { name: "lista.png", mimeType: "image/png", buffer: x }; })();
const nada = { name: "nada.png", mimeType: "image/png", buffer: Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==", "base64") };
for (const [l, path, T] of [
  ["es", "/sigue-disponible/", { halla: /tu horario, tus formas de pago, 2 precios/, mal: /No pudimos leerla/, h: "Martes a sábado de 10 a 6", q: "¿Cuánto cuesta Gel?", a: "Gel: desde 45 USD.", foto: /Esto sacamos de tu foto/ }],
  ["en", "/en/still-available/", { halla: /your hours, your payment options, 2 prices/, mal: /couldn't read it/, h: "Tuesday to Saturday, 10 to 6", q: "How much is Gel?", a: "Gel: from 45 USD.", foto: /found in your photo/ }],
]) for (const w of [360, 390, 1280]) {
  const d = `${l} ${w}`, { p, st } = await abrir(path, w), correo = `delivered+f${l}${w}${Date.now()}@resend.dev`;
  const shot = async (n) => { if (SHOTS) { await p.waitForTimeout(900); await p.locator("#wiz").screenshot({ path: `${SHOTS}/${l}-${w}-${n}.png` }); } };
  await revisa(p, w, d + " paso 1"); await shot("1");
  await p.click('[data-g="salon"]'); await p.fill("#ar-neg", "Ana Nails");
  // Foto que no se lee: avisa y deja seguir; sin red, igual. Luego la buena.
  await p.setInputFiles("#ar-fot", nada); await p.waitForFunction((s) => new RegExp(s).test(document.querySelector(".ar-fn").textContent), T.mal.source);
  st.cae = true; await p.setInputFiles("#ar-fot", lista); await p.waitForFunction((s) => new RegExp(s).test(document.querySelector(".ar-fn").textContent), T.mal.source); st.cae = false;
  await p.setInputFiles("#ar-fot", lista); assert.ok(await p.locator("#ar-fb").isDisabled(), d);
  assert.equal(await p.inputValue("#ar-neg"), "Ana Nails", `${d}: la foto no borra lo escrito`);
  // Sigue sin esperar: el botón espera la lectura por él.
  await p.click("#ar-go"); await p.waitForSelector("#ar-cf .ar-cf");
  const t = await p.locator("#ar").innerText(); assert.match(t, T.foto); assert.ok(t.includes(T.h), d); await revisa(p, w, d + " paso 2"); await shot("2");
  await p.waitForFunction((a) => document.querySelector("#ar-chat .ar-m.b:not(.ar-ty)")?.textContent === a, T.a); assert.ok((await p.locator("#ar-pq").innerText()).includes(T.q), d);
  // Regresar y avanzar no duplica precios.
  const ver = await p.locator("#ar-pq [data-q]").allInnerTexts(); await p.click("#ar-back"); await p.waitForFunction((s) => new RegExp(s).test(document.querySelector(".ar-fn").textContent), T.halla.source); await shot("3");
  await p.click("#ar-go"); await p.waitForSelector("#ar-cf"); assert.deepEqual(await p.locator("#ar-pq [data-q]").allInnerTexts(), ver, d);
  await p.click("#ar-go"); await p.fill("#ar-wa", "602 555 0100"); await p.fill("#ar-mail", correo); await p.check("#ar-ok"); await p.click("#ar-go"); await p.waitForSelector(".ar-fin");
  const c = (await (await fetch(CLIENTES)).json()).find((x) => x.intake.correo === correo), g = JSON.stringify([c.myFields, c.aprende || []]);
  assert.equal(c.myFields.hours, T.h); assert.ok(g.includes(T.a.replace(/\.$/, "")), `${d}: guarda el precio`); assert.ok(!JSON.stringify(c).includes("base64"), d);
  assert.deepEqual(st.errs, [], d); assert.equal(st.fotos, 2, d); console.log("OK", d); await p.close();
}
{ const { p } = await abrir("/sigue-disponible/", 390, true); assert.equal(await p.locator("#ar-ft").count(), 0); console.log("OK apagada: no se ofrece"); await p.close(); }
await b.close(); srv.close();
