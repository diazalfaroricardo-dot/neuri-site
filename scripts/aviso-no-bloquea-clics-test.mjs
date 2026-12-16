// tech-aviso-bloquea-clics-1215 (15-dic-2026). Al contestar el aviso de anuncios (assets/consent.js) la tarjeta se
// volvía transparente pero seguía encima: se quedaba con los clics y con el foco de esa zona hasta recargar.
// Aquí: visible mientras pregunta; al contestar, los clics pasan y sus botones salen del teclado; se puede reabrir.
// Uso: CHROME=ruta node scripts/aviso-no-bloquea-clics-test.mjs [--live]
import { existsSync, readFileSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join, normalize, resolve } from "node:path";
import { chromium } from "playwright-core";

const ROOT = resolve(new URL("..", import.meta.url).pathname);
const TIPOS = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2" };
const server = createServer((req, res) => {
  let p = join(ROOT, normalize(decodeURIComponent(new URL(req.url, "http://x").pathname)));
  if (p.startsWith(ROOT) && existsSync(p) && statSync(p).isDirectory()) p = join(p, "index.html");
  if (!p.startsWith(ROOT) || !existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "content-type": TIPOS[extname(p)] || "application/octet-stream" });
  res.end(readFileSync(p));
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const base = process.argv.includes("--live") ? "https://neuri.tech" : `http://127.0.0.1:${server.address().port}`;
let fail = 0;
const ok = (c, m) => { if (!c) { console.log("FAIL", m); fail++; } else console.log("OK  ", m); };
const browser = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
for (const reduce of ["no-preference", "reduce"])
  for (const ruta of ["/", "/sigue-disponible/", "/en/still-available/"])
    for (const width of [1440, 390])
      for (const boton of ["no", "yes"]) {
        const ctx = await browser.newContext({ viewport: { width, height: width < 700 ? 844 : 900 }, reducedMotion: reduce, bypassCSP: true });
        const page = await ctx.newPage();
        await page.route((u) => !String(u).startsWith(base), (r) => r.abort()); // sin PostHog ni Meta: no suma visitas
        await page.goto(base + ruta, { waitUntil: "load" });
        if (width < 700 && ruta !== "/") await page.evaluate(() => scrollTo({ top: 300, behavior: "instant" })); // bots-movil-super-clean-1216: sale al bajar
        await page.locator(".nc-bar.on").waitFor({ timeout: 8000 });
        await page.waitForTimeout(700);
        const q = `${ruta}@${width} ${boton} ${reduce}`;
        const mirar = () => page.evaluate(() => {
          const b = document.querySelector(".nc-bar"), r = b.getBoundingClientRect(), n = b.querySelector(".nc-no");
          n.focus();
          const foco = document.activeElement === n; n.blur();
          return { encima: b.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)), foco, op: getComputedStyle(b).opacity };
        });
        const antes = await mirar();
        ok(antes.encima && antes.foco && antes.op === "1", `${q}: visible y usable mientras pregunta`);
        await page.locator(`.nc-bar [data-c="${boton}"]`).click();
        await page.waitForTimeout(700);
        const fin = await mirar();
        ok(!fin.encima, `${q}: al contestar ya no bloquea los clics`);
        ok(!fin.foco, `${q}: al contestar sus botones salen del teclado`);
        ok(await page.evaluate(() => JSON.parse(localStorage.getItem("neuri_consent_v1")).c) === (boton === "yes" ? "granted" : "denied"), `${q}: la respuesta queda guardada`);
        await page.evaluate(() => window.neuriConsent.open());
        await page.waitForTimeout(700);
        const otra = await mirar();
        ok(otra.encima && otra.foco && otra.op === "1", `${q}: se puede volver a abrir`);
        await ctx.close();
      }
await browser.close(); server.close();
console.log(fail ? `${fail} fallas` : "todo bien");
process.exit(fail ? 1 : 0);
