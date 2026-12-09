// medicion-posthog-stripe-1208: el link del video de TikTok (neuri.tech/bots?utm_source=tiktok&utm_campaign=viral-1208,
// y /en/bots) conserva utm_* y de dónde llegó (nref, solo host) al redirigir a la landing, y el alta manda a
// sd.neuri.tech/intake utm_source/utm_campaign/referrer; el evento alta_recibida los lleva también. Sin cookies ni
// almacenamiento nuevos.
// Uso: node scripts/utm-tiktok-1208-test.mjs              → repo en local, /intake simulado (no crea altas)
//      node scripts/utm-tiktok-1208-test.mjs --live       → neuri.tech con ?interno=1 y /intake real con un correo
//                                                           de prueba de Resend (alta de QA: no avisa, no cuenta, se borra sola)
import { createReadStream, existsSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join, resolve } from "node:path";
import { chromium } from "playwright-core";

const LIVE = process.argv.includes("--live");
const ROOT = resolve(new URL("..", import.meta.url).pathname);
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".woff2": "font/woff2" };
let base = "https://neuri.tech";
let srv;
if (!LIVE) {
  srv = createServer((q, s) => {
    let f = join(ROOT, decodeURIComponent(new URL(q.url, "http://x").pathname));
    if (existsSync(f) && statSync(f).isDirectory()) f = join(f, "index.html");
    if (!existsSync(f)) { s.writeHead(404); return s.end(); }
    s.writeHead(200, { "content-type": TYPES[extname(f)] ?? "application/octet-stream" });
    createReadStream(f).pipe(s);
  }).listen(0);
  base = `http://localhost:${srv.address().port}`;
}
const exe = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const b = await chromium.launch({ executablePath: exe, args: ["--headless=new"] });
let fail = 0;
const check = (ok, m) => { console.log(`${ok ? "ok " : "MAL"} ${m}`); if (!ok) fail++; };

for (const [lang, path] of [["en", "/en/bots"], ["es", "/bots?lang=es"]]) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, locale: lang === "es" ? "es-MX" : "en-US" });
  const p = await ctx.newPage();
  const errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  let sent = null;
  let resp = null;
  if (!LIVE)
    await p.route("https://sd.neuri.tech/intake", async (r) => {
      sent = JSON.parse(r.request().postData() || "{}");
      await r.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify({ id: "qa-mock", connect: "closed", canal: "social-tiktok" }) });
    });
  else
    p.on("response", async (r) => {
      if (r.url().endsWith("/intake") && r.request().method() === "POST") {
        sent = JSON.parse(r.request().postData() || "{}");
        resp = await r.json().catch(() => null);
      }
    });
  const q = `utm_source=tiktok&utm_campaign=viral-1208${LIVE ? "&interno=1" : ""}`;
  const url = `${base}${path}${path.includes("?") ? "&" : "?"}${q}`;
  await p.goto(url, { referer: "https://www.tiktok.com/", waitUntil: "networkidle" });
  const landed = new URL(p.url());
  check(/\/(sigue-disponible|en\/still-available)\/$/.test(landed.pathname), `${lang} ${path} redirige a la landing (${landed.pathname})`);
  check(landed.searchParams.get("utm_source") === "tiktok" && landed.searchParams.get("utm_campaign") === "viral-1208", `${lang} conserva utm_source y utm_campaign`);
  check(landed.searchParams.get("nref") === "www.tiktok.com", `${lang} conserva de dónde llegó (nref=${landed.searchParams.get("nref")})`);
  await p.evaluate(() => { window.__ev = []; window.nTrack = (n, pr) => window.__ev.push([n, pr]); });
  const form = p.locator("form:has(fieldset[data-step])").first();
  const next = async () => { await p.locator("#bNext").click(); await p.waitForTimeout(250); };
  const s1 = form.locator('fieldset[data-step="1"]');
  await s1.locator('[name="nombre"]').fill(lang === "es" ? "QA Neuri (borrar)" : "QA Neuri (delete)");
  await s1.locator('[name="whatsapp"]').fill("6670000000");
  await s1.locator('[name="correo"]').fill(`delivered+utm1208${Date.now().toString(36)}@resend.dev`);
  await next();
  const s2 = form.locator('fieldset[data-step="2"]');
  await s2.locator('[name="negocio"]').fill("Bazar QA Neuri utm");
  await s2.locator('input[name="giro"][value="bazar"]').check({ force: true });
  await next();
  await p.waitForTimeout(300);
  // Paso 3: una forma de pago (el /intake real la pide para dejar el alta completa).
  await form.locator("#pagosPills input").first().check({ force: true }).catch(() => {});
  await next();
  await p.waitForTimeout(300);
  await form.locator('label[for="consent"], label:has([name="consent"])').first().click();
  await form.evaluate((f) => f.requestSubmit());
  await p.waitForSelector("#ok:not([hidden])", { timeout: 20000 }).catch(() => {});
  await p.waitForTimeout(300);
  const ev = (await p.evaluate(() => (window.__ev || []).filter((e) => e[0] === "alta_recibida")))[0]?.[1] || {};
  check(sent?.utm_source === "tiktok" && sent?.utm_campaign === "viral-1208" && sent?.origen === "tiktok", `${lang} /intake lleva utm_source/utm_campaign/origen`);
  check(sent?.referrer === "https://www.tiktok.com/" && /still-available|sigue-disponible/.test(sent?.landing || ""), `${lang} /intake lleva referrer y landing (${sent?.referrer}, ${sent?.landing})`);
  // En vivo el /intake real puede pedir lo que falta (alta incompleta de QA): ahí no hay alta_recibida todavía.
  const faltan = LIVE && Array.isArray(resp?.missing) && resp.missing.length > 0;
  if (faltan) console.log(`    (en vivo el alta de QA quedó incompleta: ${resp.missing.join(", ")}; alta_recibida sale al completarla)`);
  else check(ev.utm_source === "tiktok" && ev.utm_campaign === "viral-1208" && ev.referrer === "www.tiktok.com" && ev.origen === "tiktok", `${lang} alta_recibida lleva utm y referrer ${JSON.stringify(ev)}`);
  if (LIVE) check(resp?.canal === "social-tiktok" && !resp?.existing, `${lang} sd.neuri.tech guardó el alta como social-tiktok (${JSON.stringify(resp && { canal: resp.canal, existing: resp.existing })})`);
  const guardado = await p.evaluate(() => { try { return JSON.stringify([{ ...sessionStorage }, document.cookie]); } catch { return document.cookie; } });
  check(!/tiktok/i.test(guardado), `${lang} nada de utm en cookies ni sessionStorage del sitio`);
  check(errs.length === 0, `${lang} sin errores de JS ${errs.join(" | ")}`);
  await ctx.close();
}
await b.close();
srv?.close();
process.exit(fail ? 1 : 0);
