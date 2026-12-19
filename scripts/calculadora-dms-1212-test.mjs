// estrategia-calculadora-ventas-perdidas-1212 (Ricardo aprobó 12-dic publicar solo la de neuri.bots, ES/EN):
// /sigue-disponible/calculadora-dms/ y /en/still-available/dms-calculator/ existen, se enlazan entre sí (hreflang),
// están en el sitemap y llms.txt, no piden correo, calculan igual que la landing y la landing enlaza a cada una.
// Uso: node scripts/calculadora-dms-1212-test.mjs [base]   (por defecto el servidor local de correr-pruebas.sh)
import { readFileSync } from "node:fs";
import { chromium } from "playwright-core";
const root = new URL("..", import.meta.url).pathname;
const base = process.argv[2] || "http://127.0.0.1:8765";
let fails = 0;
const ok = (c, m) => { console.log((c ? "OK  " : "FALLA ") + m); if (!c) fails++; };
const P = [
  ["sigue-disponible/calculadora-dms/", "sigue-disponible/index.html", "es", /Se paga con 2 ventas\./],
  ["en/still-available/dms-calculator/", "en/still-available/index.html", "en", /Win back 2 sales a month/],
];
const sm = readFileSync(root + "sitemap.xml", "utf8"), llms = readFileSync(root + "llms.txt", "utf8");
for (const [path, landing, lang] of P) {
  const h = readFileSync(root + path + "index.html", "utf8");
  ok(h.includes(`<html lang="${lang}" data-brand="bots">`), `${path}: idioma ${lang} y marca bots`);
  ok(/hreflang="es-US" href="https:\/\/neuri\.tech\/sigue-disponible\/calculadora-dms\/"/.test(h) && /hreflang="en-US" href="https:\/\/neuri\.tech\/en\/still-available\/dms-calculator\/"/.test(h), `${path}: par hreflang ES/EN`);
  ok(!/noindex/.test(h) && /"@type": "WebApplication"/.test(h), `${path}: indexable con WebApplication`);
  ok(!/type="email"|name="email"/.test(h), `${path}: no pide correo`);
  ok(/US\$49/.test(h) && !/US\$29/.test(h), `${path}: precio US$49 (sin cambio)`);
  ok(sm.includes(`https://neuri.tech/${path}`), `${path}: en sitemap.xml`);
  ok(llms.includes(`https://neuri.tech/${path}`), `${path}: en llms.txt`);
  ok(readFileSync(root + landing, "utf8").includes(`href="/${path}"`), `${landing}: enlaza a la calculadora completa`);
}
const b = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
for (const [path, , , be] of P) for (const width of [390, 1440]) {
  const p = await b.newPage({ viewport: { width, height: 900 } });
  const errs = [];
  p.on("pageerror", (e) => errs.push(e.message));
  await p.goto(base + "/" + path, { waitUntil: "load" });
  const ini = await p.textContent("#r-money");
  await p.fill("#c-msgs", "10"); await p.fill("#c-late", "50"); await p.fill("#c-close", "10"); await p.fill("#c-ticket", "40");
  const r = await p.evaluate(() => ({ m: document.querySelector("#r-money").textContent, s: document.querySelector("#r-sales").textContent, be: document.querySelector("#r-be").textContent, over: document.documentElement.scrollWidth > innerWidth }));
  const t = `${path} ${width}`;
  ok(ini === "$4,320", `${t}: ejemplo inicial $4,320 (${ini})`);
  // 10 × 30 × 50 % = 150 sin contestar; × 10 % = 15 ventas; × $40 = $600; ceil(49/40) = 2 ventas
  ok(r.m === "$600" && r.s === "15", `${t}: calcula 10×30×50 %×10 %×$40 = $600 y 15 ventas (${r.m}, ${r.s})`);
  ok(be.test(r.be), `${t}: se paga con 2 ventas (${r.be})`);
  ok(!r.over, `${t}: sin scroll horizontal`);
  ok(errs.length === 0, `${t}: sin errores de JS ${errs.join(" | ")}`);
  await p.close();
}
await b.close();
process.exit(fails ? 1 : 0);
