/**
 * bots-auditoria-pagina-1222 (22-dic-2026): arreglos técnicos de la auditoría de neuri.bots.
 *  1. Precio de planes: sin conteo animado ni entrada en gris/desenfoque; el texto es «$49»/«$69» desde el primer cuadro.
 *  2. Página ES: ejemplos a escala de dólares, iguales a EN (Ropero $180, Total $37.50; nada de $1,800/$375).
 *  3. Newsroom: la meta descripción no promete DMs de TikTok (solo comentarios).
 *  4. Un solo id="giros" en el DOM (el grupo de giros del alta ahora es #giros-alta y su aria-invalid se marca ahí).
 *  5. Fecha del pie y dateModified al día (≤ 45 días); «Preferencias de anuncios» con href real y abre el aviso.
 *  6. Celular: el aviso de anuncios no tapa la barra fija «Quiero mi asistente».
 * Uso: node scripts/bots-auditoria-1222-test.mjs [--live]   (CHROME=/ruta/a/chrome)
 */
import { createReadStream, existsSync, readFileSync, statSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join, normalize, resolve } from "node:path";
import { chromium } from "playwright-core";

const ROOT = resolve(new URL("..", import.meta.url).pathname);
const LIVE = process.argv.includes("--live");
const tipos = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml", ".png": "image/png", ".webp": "image/webp", ".woff2": "font/woff2", ".json": "application/json" };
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
const base = LIVE ? "https://neuri.tech" : `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
setTimeout(() => { console.error("✗ timeout 240 s"); process.exit(2); }, 240000).unref();
let fallas = 0;
const ok = (c, m) => { console.log(`${c ? "OK  " : "FALLA"} ${m}`); if (!c) fallas++; };
const get = async (path) => (LIVE ? (await fetch(base + path + (path.includes("?") ? "&" : "?") + "v=" + Date.now())).text() : readFileSync(join(ROOT, path, "index.html"), "utf8"));
const q = LIVE ? "?interno=1" : "";

// 2. Montos ES = EN (HTML y JS de las demos)
const es = await get("/sigue-disponible/");
const en = await get("/en/still-available/");
ok(!/\$1,800|\$375\b|\$950|Te doy \$1,200/.test(es), "ES: sin montos en escala de pesos ($1,800 / $375 / $950 / $1,200)");
ok(es.includes("<b>Ropero blanco</b><span>$180</span>") && es.includes("Total $37.50."), "ES: Ropero $180 y Total $37.50 como en EN");
ok(en.includes("<b>White dresser</b><span>$180</span>") && en.includes("Total $37.50."), "EN: White dresser $180 y Total $37.50");
if (!LIVE) {
  const demoEs = readFileSync(join(ROOT, "assets/sd-demo.es.js"), "utf8"), v3 = readFileSync(join(ROOT, "assets/bots-v3.js"), "utf8");
  const prem = readFileSync(join(ROOT, "assets/bots-premium.js"), "utf8");
  ok(!/Cuesta \$1,800|\$1,850,000|\(\$170 c\/u\)|Te doy \$1,200/.test(demoEs + v3 + prem), "JS de las demos ES (y el teléfono de la portada): ropero $180, oferta $120, casa $385,000, California $17");
}

// 3. Newsroom
for (const [path, re] of [["/sigue-disponible/newsroom/", /DMs de Instagram, Facebook, WhatsApp y TikTok/], ["/en/still-available/newsroom/", /WhatsApp and TikTok DMs/]]) {
  const h = await get(path);
  const d = (h.match(/<meta name="description" content="([^"]*)"/) || [])[1] || "";
  ok(!re.test(h) && /TikTok/.test(d) && /comentarios de TikTok|TikTok comments/.test(d), `${path}: descripción con comentarios de TikTok, sin DMs («${d.slice(0, 90)}…»)`);
}

// 5. Fecha al día
const hoy = new Date();
for (const [path, h] of [["/sigue-disponible/", es], ["/en/still-available/", en]]) {
  const vis = (h.match(/data-actualizado>[^<]*<time datetime="(\d{4}-\d{2}-\d{2})"/) || [])[1];
  const ld = (h.match(/"dateModified": "(\d{4}-\d{2}-\d{2})"/) || [])[1];
  const dias = (s) => (s ? (hoy - new Date(s + "T12:00:00Z")) / 864e5 : 1e9);
  ok(dias(vis) <= 45 && dias(ld) <= 45 && vis === ld, `${path}: «Actualizado» ${vis} y dateModified ${ld} al día`);
  ok(!/href="#" data-consent-open/.test(h) && /<a href="\/(en\/)?legal\/#(sitio|site)-h" data-consent-open>/.test(h), `${path}: «Preferencias de anuncios» con href real`);
}

for (const [path, w] of [["/sigue-disponible/", 1280], ["/en/still-available/", 1280], ["/sigue-disponible/", 390], ["/en/still-available/", 390]]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: 844 }, isMobile: w < 500, hasTouch: w < 500 });
  await ctx.addInitScript(() => { window.__nInternal = true; });
  const p = await ctx.newPage();
  if (!LIVE) await p.route((u) => !String(u).startsWith(base), (r) => r.abort());
  await p.goto(base + path + q, { waitUntil: "load" });
  await p.waitForTimeout(500);
  // 4. ids únicos (fuera de <template>)
  const dup = await p.evaluate(() => { const c = {}; document.querySelectorAll("[id]").forEach((e) => (c[e.id] = (c[e.id] || 0) + 1)); return Object.keys(c).filter((k) => c[k] > 1); });
  ok(dup.length === 0, `${path}@${w}: sin ids repetidos en el DOM (${dup.join(", ") || "ninguno"})`);
  ok(await p.evaluate(() => document.querySelectorAll("#giros-alta[role=radiogroup]").length === 1 && document.querySelector("section#giros") !== null), `${path}@${w}: #giros es la sección y #giros-alta el grupo del alta`);
  const curly = await p.evaluate(() => { let n = 0; const t = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let x; while ((x = t.nextNode())) if (/\{\{|\}\}/.test(x.nodeValue) && x.parentElement.getClientRects().length) n++; return n; });
  ok(curly === 0, `${path}@${w}: ninguna marca {{…}} visible (${curly})`);
  // 1. Precio: muestreo mientras se hace visible
  const vistos = await p.evaluate(async () => {
    const out = new Set(), sec = document.getElementById("precios"), pns = [...document.querySelectorAll("#precios .pn")];
    const mira = () => pns.forEach((e) => { const pl = e.closest(".pz-plan"), cs = getComputedStyle(pl); out.add(e.textContent + "|" + cs.opacity + "|" + (cs.filter === "none" ? "" : cs.filter) + "|" + getComputedStyle(e).color); });
    mira(); sec.scrollIntoView({ block: "center" });
    for (let i = 0; i < 40; i++) { await new Promise((r) => setTimeout(r, 25)); mira(); }
    return [...out];
  });
  const malos = vistos.filter((v) => { const [t, op, f, c] = v.split("|"); return !/^\$(49|69|899|1,299)$/.test(t) || op !== "1" || f || c !== "rgb(5, 8, 13)"; });
  ok(vistos.length > 0 && malos.length === 0, `${path}@${w}: precio fijo en tinta, sin conteo ni gris (${malos.slice(0, 3).join(" ; ") || vistos.map((v) => v.split("|")[0]).join(",")})`);
  // 5. «Preferencias de anuncios» abre el aviso
  await p.evaluate(() => { try { localStorage.setItem("neuri_consent_v1", JSON.stringify({ c: "denied", t: Date.now() })); } catch (_) {} });
  const link = p.locator("footer [data-consent-open]").first();
  await link.scrollIntoViewIfNeeded();
  await link.click();
  await p.waitForTimeout(700);
  ok(await p.evaluate(() => !!document.querySelector(".nc-bar.on")) && new URL(p.url()).pathname === path, `${path}@${w}: «Preferencias de anuncios» abre el aviso sin salir de la página`);
  await ctx.close();
}

// 6. Celular: aviso de anuncios y barra fija
for (const path of ["/sigue-disponible/", "/en/still-available/"]) {
  const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true });
  await ctx.addInitScript(() => { window.__nInternal = true; });
  const p = await ctx.newPage();
  if (!LIVE) await p.route((u) => !String(u).startsWith(base), (r) => r.abort());
  await p.goto(base + path + q, { waitUntil: "load" });
  await p.evaluate(() => scrollTo(0, document.getElementById("tu-vista").offsetTop));
  await p.waitForTimeout(2200);
  const r = await p.evaluate(() => {
    const d = document.querySelector(".dock"), b = document.querySelector(".dock .btn"), n = document.querySelector(".nc-bar.on");
    const rb = b.getBoundingClientRect(), rn = n && n.getBoundingClientRect();
    const cx = rb.left + rb.width / 2, cy = rb.top + rb.height / 2, top = document.elementFromPoint(cx, cy);
    return { dock: d.classList.contains("show"), btnTop: Math.round(rb.top), btnBottom: Math.round(rb.bottom), ncBottom: rn ? Math.round(rn.bottom) : null, encima: !!(top && b.contains(top)), vh: innerHeight };
  });
  ok(r.dock && r.ncBottom !== null && r.btnBottom <= r.vh && r.ncBottom <= r.btnTop && r.encima, `${path}@390: el aviso queda encima de «Quiero mi asistente» y el botón se puede tocar (${JSON.stringify(r)})`);
  await ctx.close();
}

await browser.close();
server.close();
console.log(fallas ? `${fallas} fallas` : "✓ auditoría de la página de bots: arreglos técnicos");
process.exit(fallas ? 1 : 0);
