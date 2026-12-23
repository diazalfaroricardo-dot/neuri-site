/**
 * bots-pagina-una-promesa-1222 (VISTA PREVIA, rama build/…; no se publica sin el sí de Ricardo).
 * La página de neuri.bots bajo UNA promesa: «Equipo de redes 24/7».
 *  - title, descripción y titular con la promesa (ES/EN); ya no «¿sigue disponible?» ni «en español y en inglés» como titular.
 *  - Una sola frase sobre la tarjeta junto a cada botón (.frase-tarjeta, con la variante sin tarjeta en data-sin-tarjeta).
 *  - Una sola lista de giros (la de la portada): sin la sección #giros; sus páginas quedan en el pie.
 *  - Portada móvil: tocar un giro muestra una respuesta ahí mismo y no salta al formulario.
 *  - /bots/: canonical al español, sin noindex y con salto sin JS.
 * Uso: node scripts/bots-una-promesa-1222-test.mjs   (CHROME=/ruta/a/chrome)
 */
import { createReadStream, existsSync, readFileSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join, normalize, resolve } from "node:path";
import { chromium } from "playwright-core";

const ROOT = resolve(new URL("..", import.meta.url).pathname);
const tipos = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2" };
const server = createServer((req, res) => {
  const p = normalize(decodeURIComponent(new URL(req.url, "http://x").pathname));
  let f = join(ROOT, p);
  if (!f.startsWith(ROOT)) return res.writeHead(403).end();
  if (existsSync(f) && statSync(f).isDirectory()) f = join(f, "index.html");
  if (!existsSync(f)) return res.writeHead(404).end("no");
  res.writeHead(200, { "content-type": tipos[extname(f)] || "application/octet-stream" });
  createReadStream(f).pipe(res);
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const base = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
setTimeout(() => { console.error("✗ timeout 180 s"); process.exit(2); }, 180000).unref();
let fallas = 0;
const ok = (c, m) => { console.log(`${c ? "OK  " : "FALLA"} ${m}`); if (!c) fallas++; };
const read = (p) => readFileSync(join(ROOT, p), "utf8");

for (const [p, es] of [["sigue-disponible/index.html", true], ["en/still-available/index.html", false]]) {
  const h = read(p);
  const title = (h.match(/<title>([^<]*)<\/title>/) || [])[1] || "";
  const desc = (h.match(/<meta name="description" content="([^"]*)"/) || [])[1] || "";
  const h1 = (h.match(/<h1[^>]*>(.*?)<\/h1>/s) || [])[1] || "";
  const re = es ? /equipo de redes/i : /social media team/i;
  ok(re.test(title) && /24\/7/.test(title) && re.test(desc) && /24\/7/.test(h1), `${p}: title, descripción y titular con «${es ? "Equipo de redes 24/7" : "social media team 24/7"}»`);
  ok(!/sigue disponible|still available/i.test(title), `${p}: el title ya no es «¿sigue disponible?»`);
}
const bots = read("bots/index.html");
ok(!/noindex/.test(bots) && /rel="canonical" href="https:\/\/neuri\.tech\/sigue-disponible\/"/.test(bots) && /<meta http-equiv="refresh" content="0; url=\/sigue-disponible\/">/.test(bots.replace(/<noscript>.*?<\/noscript>/gs, "")), "/bots/: canonical al español, sin noindex, salto sin JS");

for (const [path, es] of [["/sigue-disponible/", true], ["/en/still-available/", false]]) {
  for (const w of [390, 1280]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: 844 }, isMobile: w < 500, hasTouch: w < 500 });
    await ctx.addInitScript(() => { window.__nInternal = true; try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch (_) {} });
    const p = await ctx.newPage();
    await p.route((u) => !String(u).startsWith(base), (r) => r.abort());
    await p.goto(base + path, { waitUntil: "load" });
    await p.waitForTimeout(700);
    const r = await p.evaluate(() => {
      const vis = (e) => !!e.getClientRects().length && getComputedStyle(e).visibility !== "hidden";
      const frases = [...document.querySelectorAll(".frase-tarjeta")].filter(vis).map((e) => e.textContent.trim());
      const txt = document.body.innerText;
      return { frases, viejas: /antes de poner tu tarjeta|before you add your card/i.test(txt), giros: !!document.querySelector("section#giros"), pie: document.querySelectorAll("footer a[href*='citas/'],footer a[href*='appointments/']").length };
    });
    ok(r.frases.length >= 1 && new Set(r.frases).size === 1, `${path}@${w}: una sola frase sobre la tarjeta (${[...new Set(r.frases)].join(" | ")})`);
    ok(!r.viejas, `${path}@${w}: ya no dice «antes de poner tu tarjeta» junto a los botones`);
    ok(!r.giros && r.pie === 1, `${path}@${w}: una sola lista de giros; las páginas por giro en el pie`);
    if (w === 390) {
      const y0 = await p.evaluate(() => scrollY);
      const b = p.locator("#ar-hero button[data-hg='salon']");
      if (await b.count()) {
        await b.click();
        await p.waitForTimeout(600);
        const rr = await p.evaluate(() => ({ y: scrollY, resp: document.querySelector("#ar-hero .ar-resp")?.innerText || "" }));
        ok(rr.resp.includes("$35") && Math.abs(rr.y - y0) < 200, `${path}@390: tocar «${es ? "Uñas" : "Nails"}» muestra una respuesta ahí mismo y no salta (scroll ${y0}→${rr.y})`);
        await p.locator("#ar-hero .ar-sigue").click();
        await p.waitForTimeout(500);
        ok((await p.evaluate(() => scrollY)) > 1500, `${path}@390: «Quiero esto para mi negocio» lleva al alta`);
      } else ok(false, `${path}@390: hay giros en la portada`);
    }
    await ctx.close();
  }
}
await browser.close();
server.close();
console.log(fallas ? `${fallas} fallas` : "✓ una sola promesa (vista previa)");
process.exit(fallas ? 1 : 0);
