// D-10 (22-nov, «EE. UU. primero») — neuri.bots visto por visitantes de EE. UU.:
//  - /bots/ lleva al español aunque el teléfono esté en inglés (21-dic-2026); ?lang=en → inglés;
//  - /en/still-available/ (y sus subpáginas) sin México, MXN ni pesos visibles;
//  - /sigue-disponible/ y subpáginas en USD para todos salvo ?moneda=mxn o zona horaria de México;
//  - /sigue-disponible/ no abre con la barra en inglés aunque el teléfono esté en inglés (lang.js);
//  - 390 y 1280 sin scroll horizontal; axe AA 0 en lo tocado.
// Uso: node scripts/d10-eeuu-bots-test.mjs [base]   (sin base, revisa los archivos de este repo, no lo publicado; no envía ningún alta)
import { existsSync, readFileSync } from "node:fs";
import { createRequire } from "node:module";

const req = createRequire(import.meta.url);
let chromium;
try {
  ({ chromium } = req("playwright"));
} catch (_) {
  ({ chromium } = req("playwright-core"));
}
let axeSrc = "";
try {
  axeSrc = readFileSync(req.resolve("axe-core/axe.min.js"), "utf8");
} catch (_) {}
const LOCAL = !process.argv[2];
const RAIZ = new URL("..", import.meta.url).pathname.replace(/\/$/, "");
const TIPOS = { html: "text/html", js: "text/javascript", css: "text/css", json: "application/json", svg: "image/svg+xml", webp: "image/webp", png: "image/png", jpg: "image/jpeg", woff2: "font/woff2", mp4: "video/mp4" };
const BASE = (process.argv[2] || "https://neuri.tech").replace(/\/$/, "");
const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
const MX = /M[ée]xico|\bMXN\b|\bpesos?\b|\+52|CDMX|\bRFC\b|\bSAT\b/;
let fail = 0;
const bad = (m) => {
  fail++;
  console.error("✗", m);
};
const ok = (m) => console.log("✓", m);

async function page(w, locale, tz, { human = false } = {}) {
  const ctx = await b.newContext({ viewport: { width: w, height: 844 }, locale, timezoneId: tz });
  if (human) await ctx.addInitScript(() => (window.__nInternal = true) && Object.defineProperty(navigator, "webdriver", { get: () => false }));
  if (LOCAL)
    await ctx.route("https://neuri.tech/**", (rt) => {
      const ruta = decodeURIComponent(new URL(rt.request().url()).pathname);
      const f = RAIZ + ruta + (ruta.endsWith("/") ? "index.html" : "");
      if (!existsSync(f)) return rt.fulfill({ status: 404, body: "" });
      return rt.fulfill({ status: 200, body: readFileSync(f), contentType: TIPOS[f.split(".").pop()] ?? "application/octet-stream" });
    });
  const p = await ctx.newPage();
  p._errs = [];
  p.on("pageerror", (e) => p._errs.push(e.message));
  return p;
}
const visible = (p) =>
  p.evaluate(() => {
    // Lo que se ve: sin <script>/<style>/<template> ni el pliegue del aviso legal.
    return document.body.innerText;
  });

async function axe(p, where) {
  if (!axeSrc) return;
  // El hero de bots (premium) entra con animaciones de una sola vez (las notificaciones del celular aparecen
  // escalonadas). Si axe mide a media animación, lee un fondo intermedio y marca color-contrast falso
  // (visto en CI: «Diego R. now» 2.81:1 a media entrada; ya entrado pasa). Se espera a que terminen las
  // animaciones finitas (máx. 6 s); las infinitas (pulsos, ondas) no se esperan.
  await p.evaluate(() =>
    Promise.race([
      Promise.all(
        document
          .getAnimations()
          .filter((a) => a.effect?.getTiming().iterations !== Infinity)
          .map((a) => a.finished.catch(() => {})),
      ),
      new Promise((r) => setTimeout(r, 6000)),
    ]),
  );
  await p.addScriptTag({ content: axeSrc });
  const r = await p.evaluate(async () => {
    // biome-ignore lint: axe global
    const res = await window.axe.run(document, { runOnly: ["wcag2a", "wcag2aa"] });
    return res.violations.map((v) => `${v.id}(${v.nodes.length})`);
  });
  if (r.length) bad(`${where}: axe AA ${r.join(", ")}`);
}

for (const w of [390, 1280]) {
  // 1) /bots/ → español siempre; inglés solo con ?lang=en.
  for (const [loc, want, q] of [
    ["en-US", "/sigue-disponible/", ""],
    ["es-US", "/sigue-disponible/", ""],
    ["en-US", "/en/still-available/", "?lang=en"],
  ]) {
    const p = await page(w, loc, "America/Phoenix");
    await p.goto(`${BASE}/bots/${q}`, { waitUntil: "domcontentloaded" });
    await p.waitForURL(`**${want}*`, { timeout: 15000 }).catch(() => {});
    const path = new URL(p.url()).pathname;
    path === want ? ok(`${w} /bots/${q} ${loc} → ${path}`) : bad(`${w} /bots/${q} ${loc} → ${path} (esperado ${want})`);
    await p.context().close();
  }

  // 2) Páginas en inglés: nada de México.
  for (const path of ["/en/still-available/", "/en/still-available/appointments/", "/en/still-available/vs-manychat/"]) {
    const p = await page(w, "en-US", "America/Chicago");
    await p.goto(`${BASE}${path}`, { waitUntil: "networkidle" });
    await p.waitForTimeout(800);
    const t = await visible(p);
    const m = t.match(MX);
    m ? bad(`${w} ${path}: dice «${m[0]}»`) : ok(`${w} ${path}: sin México/MXN`);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    if (sw > w) bad(`${w} ${path}: scroll horizontal ${sw}`);
    const loc = await p.getAttribute('meta[property="og:locale"]', "content");
    if (loc !== "en_US") bad(`${w} ${path}: og:locale ${loc}`);
    const xd = await p.getAttribute('link[hreflang="x-default"]', "href");
    if (!xd?.includes("/en/still-available/")) bad(`${w} ${path}: x-default ${xd}`);
    if (p._errs.length) bad(`${w} ${path}: errores JS ${p._errs.join(" | ")}`);
    if (path === "/en/still-available/" && w === 390) await axe(p, `${w} ${path}`);
    await p.context().close();
  }

  // 3) Página en español (hispanos en EE. UU.): USD en zona de EE. UU. y en una zona neutra.
  for (const [path, tz] of [
    ["/sigue-disponible/", "America/Los_Angeles"],
    ["/sigue-disponible/", "Europe/London"],
    ["/sigue-disponible/citas/", "America/New_York"],
    ["/sigue-disponible/vs-manychat/", "America/Phoenix"],
  ]) {
    const p = await page(w, "es-US", tz);
    await p.goto(`${BASE}${path}`, { waitUntil: "networkidle" });
    await p.waitForTimeout(1200);
    const t = await visible(p);
    const m = t.match(MX);
    m ? bad(`${w} ${path} (${tz}): dice «${m[0]}»`) : ok(`${w} ${path} (${tz}): sin México/MXN`);
    if (path !== "/sigue-disponible/vs-manychat/" && !/\$49/.test(t)) bad(`${w} ${path} (${tz}): no muestra $49`);
    if (path === "/sigue-disponible/") {
      const plans = await p.$$eval("input[name=plan]", (rs) => rs.map((r) => r.value));
      if (!plans.every((v) => /USD/.test(v))) bad(`${w} ${path} (${tz}): plan ${plans}`);
      const be = await p.textContent("#o-be").catch(() => "");
      if (be && !/1|2/.test(be)) bad(`${w} ${path}: calculadora ${be}`);
    }
    const loc = await p.getAttribute('meta[property="og:locale"]', "content");
    if (loc !== "es_US") bad(`${w} ${path}: og:locale ${loc}`);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    if (sw > w) bad(`${w} ${path}: scroll horizontal ${sw}`);
    if (p._errs.length) bad(`${w} ${path}: errores JS ${p._errs.join(" | ")}`);
    if (path === "/sigue-disponible/" && tz === "America/Los_Angeles" && w === 1280) await axe(p, `${w} ${path}`);
    await p.context().close();
  }

  // 4) Clientes de siempre: zona de México (o ?moneda=mxn) siguen viendo pesos.
  {
    const p = await page(w, "es-MX", "America/Mexico_City");
    await p.goto(`${BASE}/sigue-disponible/?src=d10`, { waitUntil: "networkidle" });
    await p.waitForTimeout(800);
    const plans = await p.$$eval("input[name=plan]", (rs) => rs.map((r) => r.value));
    plans[0] === "Básico ($899)" ? ok(`${w} zona México → pesos`) : bad(`${w} zona México: ${plans}`);
    await p.context().close();
  }

  // 5) Barra de idioma: navegador en inglés en la página en español → sin barra en inglés, pero con el botón EN del menú.
  {
    const p = await page(w, "en-GB", "Europe/London", { human: true });
    await p.goto(`${BASE}/sigue-disponible/`, { waitUntil: "domcontentloaded" });
    await p.waitForTimeout(1500);
    const bar = await p.$("#neuri-lang-sug");
    const en = await p.$('a[hreflang="en"][href^="/en/still-available/"]');
    !bar && en ? ok(`${w} /sigue-disponible/ abre en español, sin barra en inglés y con botón EN`) : bad(`${w} barra en inglés: ${!!bar}, botón EN: ${!!en}`);
    await p.context().close();
    const q = await page(w, "en-US", "America/Phoenix");
    await q.goto(`${BASE}/en/still-available/`, { waitUntil: "domcontentloaded" });
    const es = await q.$('a[hreflang="es"][href*="/sigue-disponible/"]');
    es ? ok(`${w} toggle ES en /en/still-available/`) : bad(`${w} sin toggle ES`);
    if (es) {
      await es.click();
      await q.waitForURL("**/sigue-disponible/**", { timeout: 10000 }).catch(() => {});
      const lang = await q.getAttribute("html", "lang");
      lang === "es" ? ok(`${w} toggle ES abre español`) : bad(`${w} toggle ES → lang ${lang}`);
    }
    await q.context().close();
  }
}
await b.close();
console.log(fail ? `D-10 bots: ${fail} fallas` : "D-10 bots ✓");
process.exit(fail ? 1 : 0);
