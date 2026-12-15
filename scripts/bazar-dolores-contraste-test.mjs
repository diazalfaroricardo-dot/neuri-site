// eng-alm-au-tech-a11y (15-dic-2026): la fila de dolores de neuri.bazar espera la animación con texto que ya se lee.
// Antes esperaba con opacity .15 → 1.39:1 en la carga a escritorio. Aquí: contraste AA (axe) sin scroll, la animación
// sigue viva y el aspecto final no cambia. Sirve el repo en local.
// Uso: CHROME=ruta AXE=ruta/axe.min.js node scripts/bazar-dolores-contraste-test.mjs [base, p. ej. https://neuri.tech]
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
const base = process.argv[2] || `http://127.0.0.1:${server.address().port}`;
let fail = 0;
const ok = (c, m) => { console.log(c ? "OK  " : "FAIL", m); if (!c) fail++; };
const browser = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
for (const ruta of ["/bazar/", "/en/bazar/"])
  for (const [width, height] of [[1440, 900], [390, 844]]) {
    const ctx = await browser.newContext({ viewport: { width, height }, bypassCSP: true });
    const page = await ctx.newPage();
    await page.route((u) => !String(u).startsWith(base), (r) => r.abort());
    await page.goto(base + ruta, { waitUntil: "load" });
    await page.addScriptTag({ content: axeSrc });
    const espera = () => page.evaluate(() => {
      const b = [...document.querySelectorAll(".pain-row b")];
      return { n: b.length, go: !!document.querySelector(".pain-row.go"), op: b.map((x) => +getComputedStyle(x).opacity), tr: b.map((x) => getComputedStyle(x).transform) };
    });
    const antes = await espera();
    const axe = (sel) => page.evaluate(async (sel) => (await window.axe.run(sel || document, { runOnly: ["wcag2a", "wcag2aa"] })).violations
      .flatMap((v) => v.nodes.map((n) => `${v.id} ${n.target} ${(n.any[0]?.data?.contrastRatio) || ""}`)), sel);
    const lista = (m) => (m.length ? ":\n       " + m.join("\n       ") : "");
    const fila = await axe(".pain-row");
    ok(antes.n === 5, `${ruta}@${width} cinco dolores (${antes.n})`);
    ok(!fila.length, `${ruta}@${width} dolores: axe A/AA 0 desde la carga${lista(fila)}`);
    // La página completa se mide cuando ya entró la primera tarjeta de la historia (fundido de GSAP de menos de 1 s).
    await page.waitForTimeout(2000);
    const toda = await axe();
    ok(!toda.length, `${ruta}@${width} página completa: axe A/AA 0 sin hacer scroll${lista(toda)}`);
    if (width > 760) ok(!antes.go && antes.op.every((o) => o < 1) && antes.tr.every((t) => t !== "none"), `${ruta}@${width} la fila sigue esperando para animarse (opacidad ${antes.op[0]})`);
    await page.locator(".pain-row").scrollIntoViewIfNeeded();
    await page.waitForTimeout(1500);
    const fin = await espera();
    ok(fin.op.every((o) => o === 1) && fin.tr.every((t) => /^(none|matrix\(1, 0, 0, 1, 0, 0\))$/.test(t)), `${ruta}@${width} al entrar termina igual: opacidad 1 y en su sitio`);
    await ctx.close();
  }
await browser.close();
server.close();
console.log(fail ? `${fail} fallas` : "todo bien");
process.exit(fail ? 1 : 0);
