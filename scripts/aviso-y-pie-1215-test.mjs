// dz-h-20261214-tech-aviso-tapa-portada + dz-h-20261214-tech-pie-duplicados (15-dic-2026).
// Aviso de anuncios (assets/consent.js): compacto, sin tapar titular, texto ni botones de la primera pantalla a 1440;
// en celular no toca el titular ni el botón principal, y el pie queda legible. La lógica de consentimiento es la de
// siempre: nada de Meta antes de «Aceptar», «Rechazar» no carga nada, y DNT / GPC no muestran aviso.
// Pie de la portada (EN y ES): sin enlaces repetidos y sin un enlace solo en el último renglón.
// Uso: CHROME=ruta AXE=ruta/axe.min.js node scripts/aviso-y-pie-1215-test.mjs
import { existsSync, readFileSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { homedir } from "node:os";
import { extname, join, normalize, resolve } from "node:path";
import { chromium } from "playwright-core";

const ROOT = resolve(new URL("..", import.meta.url).pathname);
const AXE = process.env.AXE || join(homedir(), "neuri-bazar/node_modules/.pnpm/axe-core@4.10.3/node_modules/axe-core/axe.min.js");
if (!existsSync(AXE)) { console.log("sin axe-core"); process.exit(1); }
const axeSrc = readFileSync(AXE, "utf8");
const TIPOS = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2" };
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
const browser = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
async function abrir(ruta, width, { reduce = true, init } = {}) {
  const ctx = await browser.newContext({ viewport: { width, height: width < 700 ? 844 : 900 }, reducedMotion: reduce ? "reduce" : "no-preference", bypassCSP: true });
  if (init) await ctx.addInitScript(init);
  const page = await ctx.newPage();
  const meta = [];
  await page.route((u) => !String(u).startsWith(base), (r) => { if (/facebook/.test(r.request().url())) meta.push(r.request().url()); return r.abort(); });
  await page.goto(base + ruta, { waitUntil: "load" });
  return { page, meta, ctx };
}
const guardado = (page) => page.evaluate(() => JSON.parse(localStorage.getItem("neuri_consent_v1") || "null")?.c ?? null);

for (const ruta of ["/", "/es/", "/en/still-available/", "/sigue-disponible/", "/en/bazar/", "/bazar/", "/en/marketing/", "/marketing/"])
  for (const width of [1440, 390]) {
    const { page, meta, ctx } = await abrir(ruta, width);
    const q = `${ruta}@${width}`;
    if (width < 700 && /sigue-disponible|still-available/.test(ruta)) await page.evaluate(() => scrollTo({ top: 300, behavior: "instant" })); // bots-movil-super-clean-1216: en celular el aviso sale al bajar
    await page.locator(".nc-bar.on").waitFor({ timeout: 8000 });
    await page.waitForTimeout(400);
    const m = await page.evaluate(() => {
      const bar = document.querySelector(".nc-bar"), b = bar.getBoundingClientRect(), vw = innerWidth;
      const ve = (e) => e.checkVisibility({ opacityProperty: true, visibilityProperty: true });
      const toca = (e) => { const r = e.getBoundingClientRect(); return r.width > 1 && r.height > 1 && r.left < b.right && r.right > b.left && r.top < b.bottom && r.bottom > b.top; };
      const tapa = (sel) => [...document.querySelectorAll(sel)].filter((e) => !bar.contains(e) && !e.closest('[aria-hidden="true"]') && ve(e) && toca(e)).map((e) => `${e.tagName} ${(e.textContent || "").trim().slice(0, 24)}`);
      const cta = [...document.querySelectorAll("main a,main button,section a,section button")].find((e) => !bar.contains(e) && ve(e) && e.getBoundingClientRect().height >= 40 && e.getBoundingClientRect().top > 60);
      const [no, si] = [...bar.querySelectorAll("button")].map((e) => e.getBoundingClientRect());
      return { alto: b.height, dentro: b.left >= 0 && b.right <= vw && b.bottom <= innerHeight && b.top >= 0, tapa: tapa("h1,h2,h3,p,a,button,figure,input,textarea"), h1: tapa("h1"), cta: cta ? toca(cta) : null,
        iguales: Math.abs(no.width - si.width) < 1 && Math.abs(no.height - si.height) < 1 && no.height >= 44, txt: bar.innerText, priv: bar.querySelector("a")?.getAttribute("href"), mot: getComputedStyle(bar).transitionDuration, foco: bar.contains(document.activeElement) };
    });
    ok(m.dentro && m.alto <= (width > 700 ? 80 : 200), `${q} compacto: ${Math.round(m.alto)} px de alto`);
    if (width > 700) ok(!m.tapa.length, `${q} no tapa nada de la primera pantalla ${m.tapa.slice(0, 3).join(" | ")}`);
    else ok(!m.h1.length && m.cta === false, `${q} no toca el titular ni el primer botón`);
    ok(m.iguales && !m.foco, `${q} Rechazar y Aceptar del mismo tamaño (≥44 px), nada elegido de antemano`);
    ok(/Meta/.test(m.txt) && /Facebook/.test(m.txt) && /Instagram/.test(m.txt) && /(anonymous analytics|analítica anónima)/.test(m.txt) && /legal\/#(site|sitio)-h$/.test(m.priv), `${q} dice quién, para qué y liga a privacidad`);
    ok(m.mot.split(",").every((t) => parseFloat(t) < 0.001), `${q} sin movimiento con prefers-reduced-motion`);
    ok(!meta.length && (await guardado(page)) === null, `${q} nada de Meta ni respuesta guardada antes de elegir`);
    await page.addScriptTag({ content: axeSrc });
    const v = await page.evaluate(async () => (await window.axe.run(".nc-bar", { runOnly: ["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"] })).violations.flatMap((x) => x.nodes.map((n) => `${x.id} ${n.target}`)));
    ok(!v.length, `${q} aviso: axe A/AA 0 ${v.join(" | ")}`);
    // Al recorrer la página los botones siguen a la vista y al final el último enlace del pie no queda debajo.
    const tapados = [];
    for (const y of [0.15, 0.4, 0.7, 1]) {
      await page.evaluate((y) => scrollTo({ top: document.documentElement.scrollHeight * y, behavior: "instant" }), y);
      await page.waitForTimeout(250);
      // Ricardo 18-dic 09:00: en celular espera mientras el alta está en pantalla (y vuelve al salir de ahí).
      if (width < 1024 && (await page.evaluate(() => { const z = document.getElementById("wiz")?.getBoundingClientRect(); return !!z && z.top < innerHeight && z.bottom > 0 && !!document.querySelector(".nc-bar.espera"); }))) continue;
      if (!(await page.evaluate(() => [...document.querySelectorAll(".nc-bar button")].every((b) => { const r = b.getBoundingClientRect(); return b.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)); })))) tapados.push(y);
    }
    ok(!tapados.length, `${q} Rechazar y Aceptar a la vista en todo el recorrido ${tapados}`);
    const libre = await page.evaluate(() => { const a = [...document.querySelectorAll("footer a")].filter((e) => e.offsetParent).pop(); if (!a) return true; const r = a.getBoundingClientRect(), b = document.querySelector(".nc-bar").getBoundingClientRect(); return r.bottom <= b.top + 1 || r.top >= b.bottom; });
    ok(libre, `${q} el último enlace del pie se puede leer con el aviso abierto`);
    await ctx.close();
  }

// La respuesta: cada botón hace lo suyo y el aviso cerrado no estorba los clics de abajo.
for (const [boton, quiere] of [["no", "denied"], ["yes", "granted"]]) {
  const { page, meta, ctx } = await abrir("/", 390, { reduce: false });
  await page.locator(".nc-bar.on").waitFor();
  await page.locator(`.nc-bar [data-c=${boton}]`).click();
  await page.waitForTimeout(900);
  ok((await guardado(page)) === quiere, `«${boton}» guarda ${quiere}`);
  ok(boton === "yes" ? meta.some((u) => /fbevents/.test(u)) : !meta.length, `«${boton}» ${boton === "yes" ? "carga" : "no carga"} el pixel`);
  ok(await page.evaluate(() => !document.elementFromPoint(innerWidth / 2, innerHeight - 60)?.closest(".nc-bar")), `«${boton}» el aviso cerrado no bloquea clics`);
  await page.locator("footer [data-consent-open]").click();
  ok(await page.locator(".nc-bar.on").isVisible(), `«${boton}» «Ad preferences» lo vuelve a abrir`);
  await ctx.close();
}
for (const [nombre, init] of [["DNT", () => Object.defineProperty(navigator, "doNotTrack", { get: () => "1" })], ["GPC", () => Object.defineProperty(navigator, "globalPrivacyControl", { get: () => true })]]) {
  const { page, meta, ctx } = await abrir("/", 390, { init });
  await page.waitForTimeout(2000);
  ok(!(await page.locator(".nc-bar").count()) && !meta.length, `${nombre}: sin aviso y sin pixel`);
  await ctx.close();
}

for (const ruta of ["/", "/es/"])
  for (const width of [360, 390, 600, 768, 1024, 1280, 1440, 1920]) {
    const { page, ctx } = await abrir(ruta, width, { init: () => localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })) });
    const p = await page.evaluate(() => {
      const a = [...document.querySelectorAll("footer a")], filas = {};
      a.forEach((e) => { const t = Math.round(e.getBoundingClientRect().top); filas[t] = (filas[t] || 0) + 1; });
      const x = a.map((e) => e.textContent.trim().replace(/^English: /, "").toLowerCase());
      return { rep: x.filter((t, i) => x.indexOf(t) !== i), filas: Object.values(filas), sw: document.documentElement.scrollWidth > innerWidth };
    });
    ok(!p.rep.length && p.filas.at(-1) > 1 && !p.sw, `pie ${ruta}@${width}: renglones ${p.filas.join("/")}${p.rep.length ? `, repetidos: ${p.rep.join(", ")}` : ""}`);
    await ctx.close();
  }
await browser.close();
server.close();
console.log(fail ? `${fail} fallas` : "todo bien");
process.exit(fail ? 1 : 0);
