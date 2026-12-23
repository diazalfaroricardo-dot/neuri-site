// bots-movil-super-clean-1216: en celular el menú no se corta a 320 px, la comparativa con ManyChat cabe y el pie no pega links.
// Uso: CHROME=ruta node scripts/movil-arreglos-1216-test.mjs
import { existsSync, readFileSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join, normalize, resolve } from "node:path";
import { chromium } from "playwright-core";

const ROOT = resolve(new URL("..", import.meta.url).pathname);
const TIPOS = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2" };
const server = createServer((req, res) => {
  let p = join(ROOT, normalize(decodeURIComponent(new URL(req.url, "http://x").pathname)));
  if (p.startsWith(ROOT) && existsSync(p) && statSync(p).isDirectory()) p = join(p, "index.html");
  if (!p.startsWith(ROOT) || !existsSync(p)) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "content-type": TIPOS[extname(p)] || "application/octet-stream" });
  res.end(readFileSync(p));
});
await new Promise((r) => server.listen(0, "127.0.0.1", r));
const base = `http://127.0.0.1:${server.address().port}`;
let fail = 0;
const ok = (c, m) => { if (!c) { console.log("FAIL", m); fail++; } else console.log("OK  ", m); };
const browser = await chromium.launch({ executablePath: process.env.CHROME || undefined });
const ctx = await browser.newContext({ viewport: { width: 320, height: 640 }, isMobile: true, hasTouch: true, bypassCSP: true });
const page = await ctx.newPage();
await page.route((u) => !String(u).startsWith(base), (r) => r.abort());
for (const ruta of ["/sigue-disponible/", "/en/still-available/", "/sigue-disponible/comida/", "/en/still-available/food/"]) {
  await page.goto(base + ruta, { waitUntil: "load" });
  const m = await page.evaluate(() => ({ w: document.documentElement.scrollWidth, b: document.querySelector(".burger")?.getBoundingClientRect().right ?? 0, pegados: [...document.querySelectorAll("footer li")].filter((l) => l.querySelectorAll("a").length > 1).length }));
  ok(m.w <= 320 && m.b <= 320, `${ruta}@320 sin cortes (ancho ${m.w}, menú hasta ${Math.round(m.b)})`);
  ok(!m.pegados, `${ruta} pie: un link por renglón`);
}
for (const ruta of ["/sigue-disponible/vs-manychat/", "/en/still-available/vs-manychat/", "/sigue-disponible/alternativas-manychat/", "/en/still-available/manychat-alternatives/"]) {
  await page.goto(base + ruta, { waitUntil: "load" });
  const fuera = await page.evaluate(() => [...document.querySelectorAll(".tabla.cmp td")].filter((t) => t.getBoundingClientRect().right > innerWidth).length);
  const n = await page.locator(".tabla.cmp td").count();
  ok(n > 0 && !fuera, `${ruta}@320: las ${n} celdas caben`);
}
// Portada corta: cabe en 12 pantallas, lo plegado se abre con un toque o por link, y en compu no cambia nada.
for (const ruta of ["/sigue-disponible/", "/en/still-available/"]) {
  const c = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, bypassCSP: true });
  const p = await c.newPage();
  await p.route((u) => !String(u).startsWith(base), (r) => r.abort());
  await p.goto(base + ruta, { waitUntil: "load" });
  await p.waitForTimeout(800);
  const alto = await p.evaluate(() => document.documentElement.scrollHeight);
  ok(alto <= 844 * 12, `${ruta}@390: ${(alto / 844).toFixed(1)} pantallas (tope 12)`);
  const orden = await p.evaluate(() => [...document.querySelectorAll(".pz-plan")].sort((x, y) => x.getBoundingClientRect().top - y.getBoundingClientRect().top).map((x) => x.classList.contains("pro")));
  ok(orden[0] === false, `${ruta}@390: Básico va primero`);
  for (const s of ["#dc-a", "#con-tu-ia"]) {
    await p.locator(`[data-mv-abre="${s}"]`).click();
    ok(await p.locator(s).isVisible(), `${ruta}@390: ${s} se abre con un toque`);
  }
  // El alta completa: los 4 pasos muestran sus campos (el paso 2 usaba id="giros", igual que una sección plegada; desde 22-dic es id="giros-alta").
  const pasos = await p.evaluate(() => [...document.querySelectorAll("fieldset[data-step]")].map((f) => {
    const antes = f.hidden; f.hidden = false;
    const mal = [...f.querySelectorAll(".f")].filter((x) => !x.hidden && !x.offsetHeight && !x.querySelector("#otroNegocio")).length + [...f.querySelectorAll(".tipos,.pills")].filter((x) => !x.closest("[hidden]") && !x.offsetHeight).length;
    f.hidden = antes; return mal;
  }));
  ok(pasos.length === 4 && pasos.every((n) => !n), `${ruta}@390: los 4 pasos del alta completos (${pasos})`);
  await p.goto(`${base}${ruta}#calculadora`, { waitUntil: "load" });
  await p.reload();
  ok(await p.locator("#calculadora").isVisible(), `${ruta}@390: un link a #calculadora la abre`);
  await c.close();
  const e = await browser.newContext({ viewport: { width: 1280, height: 800 }, bypassCSP: true });
  const q = await e.newPage();
  await q.route((u) => !String(u).startsWith(base), (r) => r.abort());
  await q.goto(base + ruta, { waitUntil: "load" });
  ok((await q.locator("#calculadora").isVisible()) && !(await q.locator(".mv-abre").first().isVisible()), `${ruta}@1280: sin cambios`);
  await e.close();
}
await browser.close();
server.close();
process.exit(fail ? 1 : 0);
