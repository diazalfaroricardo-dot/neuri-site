// bots-auditoria-1221: un precio en el alta y la vista previa contesta con él; y la portada no brinca al cargar los giros. ES/EN.
// Uso: CHROME=/ruta/chrome [SHOTS=/dir] [VIVO=1 pide /alta/vista de verdad; no crea altas] node scripts/alta-precio-1221-test.mjs
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { chromium } from "playwright-core";
const ROOT = new URL("..", import.meta.url).pathname;
const MIME = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
const srv = createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, "http://x").pathname); if (p.endsWith("/")) p += "index.html";
  try { const b = readFileSync(join(ROOT, p)); r.writeHead(200, { "content-type": MIME[extname(p)] || "application/octet-stream" }); r.end(b); } catch { r.writeHead(404); r.end(); }
});
await new Promise((ok) => srv.listen(0, "127.0.0.1", ok));
const BASE = `http://127.0.0.1:${srv.address().port}`, SHOTS = process.env.SHOTS;
const b = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
const cors = { "access-control-allow-origin": "*", "access-control-allow-headers": "content-type" };
for (const [l, path, q, dice, malo] of [["es", "/sigue-disponible/", /cu[aá]nto cuesta/i, "gel", "Escribe qué es"], ["en", "/en/still-available/", /how much/i, "gel manicure", "Type what it is"]]) {
  for (const w of [390, 1280]) {
    const d = `${l} ${w}`, p = await b.newPage({ viewport: { width: w, height: w === 390 ? 844 : 900 } }); let intake = null;
    await p.addInitScript(() => {
      try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch {}
      window.__cls = 0; new PerformanceObserver((x) => x.getEntries().forEach((e) => { if (!e.hadRecentInput) window.__cls += e.value; })).observe({ type: "layout-shift", buffered: true });
    });
    await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, async (r) => {
      const u = new URL(r.request().url()), j = (o) => r.fulfill({ status: 200, contentType: "application/json", headers: cors, body: JSON.stringify(o) });
      if (u.hostname !== "sd.neuri.tech") return r.abort();
      if (r.request().method() === "OPTIONS") return r.fulfill({ status: 204, headers: cors });
      if (u.pathname === "/estado") { await new Promise((ok) => setTimeout(ok, 700)); return j({ meta: "open", whatsapp: "on", tiktok: "on", tiktokAlcance: "todos", altaInmediata: { estado: "on" }, altaGiro: { estado: "on" }, altaCorta: "on" }); }
      if (u.pathname === "/alta/vista") {
        if (process.env.VIVO) { const v = await fetch("https://sd.neuri.tech/alta/vista", { method: "POST", headers: { "content-type": "application/json" }, body: r.request().postData() }); return j(await v.json()); }
        const c = JSON.parse(r.request().postData());
        return j({ ok: true, giro: c.giro, faltaHorario: false, respuestas: [], prueba: c.prueba ? { q: c.prueba.q, a: c.prueba.a.replace(/\$(\d+)/, "$1 USD") } : undefined, corta: true, casilla: { resumen: "r", texto: "t" }, detalle: { datos: {}, confirma: [], respuestas: [{ id: "b0", q: l === "en" ? "How much is it?" : "¿Cuánto cuesta?", a: "Depende" }, { id: "b1", q: "otra", a: "sí" }] } });
      }
      if (u.pathname === "/intake") { intake = JSON.parse(r.request().postData()); return j({ id: "qa" }); }
      return r.abort();
    });
    await p.goto(BASE + path, { waitUntil: "load" }); await p.waitForSelector("#ar"); await p.waitForTimeout(1800);
    const cls = await p.evaluate(() => window.__cls); assert.ok(cls < 0.1, `${d}: la portada brinca (${cls.toFixed(3)})`); console.log(`  ${d}: brinco ${cls.toFixed(3)}`);
    if (SHOTS) await p.screenshot({ path: `${SHOTS}/${l}-${w}-0.png` });
    await p.click('#ar-hero [data-hg="salon"]'); await p.fill("#ar-neg", "Ana Nails");
    await p.fill("#ar-pre", "gel"); await p.click("#ar-go"); assert.match(await p.locator("#ar-e").innerText(), new RegExp(malo), `${d}: sin precio, lo dice`);
    await p.fill("#ar-pre", l === "en" ? "Gel manicure $45" : "Gel $45"); if (SHOTS) await p.locator("#ar").screenshot({ path: `${SHOTS}/${l}-${w}-1.png` });
    await p.click("#ar-go"); await p.waitForSelector("#ar-chat"); await p.waitForTimeout(1500);
    const chat = await p.locator("#ar-chat").innerText(); assert.match(chat, q, `${d}: pregunta del precio`); assert.match(chat.toLowerCase(), new RegExp(dice)); assert.match(chat, /45/, `${d}: contesta con su precio`); assert.doesNotMatch(chat, /Depende|It depends/, `${d}: ya no dice «depende»`);
    const chips = await p.locator("#ar-pq [data-q]").allInnerTexts(); assert.equal(chips.filter((t) => q.test(t)).length, 1, `${d}: una sola pregunta de precio`);
    if (SHOTS) await p.locator("#ar").screenshot({ path: `${SHOTS}/${l}-${w}-2.png` }); console.log("  " + chat.replace(/\n+/g, " → "));
    await p.fill("#ar-mail", "qa@example.com"); await p.check("#ar-ok"); if (await p.locator("#ar-rk").count()) await p.check("#ar-rk"); await p.click("#ar-f3 .ar-go"); await p.waitForTimeout(500);
    assert.match(intake.detalle.respuestas[0].a, /45/, `${d}: el precio se guarda con el alta`);
    // Regresar y borrarlo lo quita.
    await p.close();
  }
}
await b.close(); srv.close(); console.log("✓ alta con un precio y portada sin brinco (ES/EN, 390 y 1280)");
