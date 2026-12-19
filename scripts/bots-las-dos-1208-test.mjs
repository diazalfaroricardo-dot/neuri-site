// bots-landing-las-dos-1208 + bots-seccion-espanol-landing-1208 (Ricardo 8-dic, «las dos» y sección en español):
// - Ya no dice «sin llamadas ni citas» / «no calls, no meetings»: «Míralo contestar como tu negocio antes de poner tu tarjeta» (Ricardo 18-dic 13:32; antes prometía 15 min, sin medir).
// - Oferta: 7 días de prueba, desde US$49/mes. SMS sigue «pronto»; TikTok dice «comentarios» (Ricardo 10-dic: ya contesta comentarios de TikTok, DMs aún no).
// - Sección #espanol dentro de la landing (ES y EN): «Tu negocio contesta en español, aunque tú estés en la cocina»,
//   ejemplo rotulado como inventado, sin testimonios; con JS o sin JS los 4 mensajes se ven; movimiento reducido = todo visible.
import { readFileSync } from "node:fs";
import { chromium } from "playwright-core";
const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const ok = (c, m) => { if (!c) { fail++; console.log("✗", m); } else console.log("✓", m); };
const P = [
  ["sigue-disponible/index.html", "/sigue-disponible/", /Míralo contestar como tu negocio antes de poner tu tarjeta/, /sin llamadas ni citas|15 min/, /Ejemplo con datos inventados/, /Desde US\$49/],
  ["en/still-available/index.html", "/en/still-available/", /Watch it reply as your business before you add your card/, /no calls, no meetings|15 min/, /Sample with made-up data/, /From US\$49/],
];
for (const [f, , si, no, ej, pr] of P) {
  const h = readFileSync(root + f, "utf8");
  ok(si.test(h) && !no.test(h), `${f}: «las dos» en lugar de «sin llamadas»`);
  ok(/Tu negocio contesta en español, <em>aunque tú estés en la cocina\.<\/em>/.test(h), `${f}: sección en español con su titular`);
  ok(ej.test(h) && pr.test(h), `${f}: ejemplo rotulado y oferta desde US$49`);
  ok(/TikTok<small>(comentarios|comments)<\/small>/.test(h), `${f}: TikTok dice «comentarios» (DMs aún no)`);
  ok(h.match(/id="espanol"/g).length === 1, `${f}: una sola sección #espanol`);
}
const b = await chromium.launch({ executablePath: process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" });
const base = process.env.BASE || "http://127.0.0.1:8765";
for (const [f, path] of P) for (const rm of [false, true]) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 844 }, reducedMotion: rm ? "reduce" : "no-preference" });
  const p = await ctx.newPage();
  await p.goto(base + path, { waitUntil: "load" });
  // bots-movil-super-clean-1216: en celular esta sección no sale; se mide en compu.
  await p.locator("#espanol").scrollIntoViewIfNeeded();
  await p.waitForTimeout(rm ? 300 : 6500);
  const r = await p.evaluate(() => ({ vis: [...document.querySelectorAll("#espanol .esp-m")].filter((m) => getComputedStyle(m).opacity === "1").length, sw: document.documentElement.scrollWidth, n: document.querySelector("[data-esp-n]").textContent }));
  ok(r.vis === 4 && r.n === "2", `${f} ${rm ? "movimiento reducido" : "con movimiento"}: 4 mensajes visibles y contador en 2 (${r.vis}, ${r.n})`);
  ok(r.sw <= 1280, `${f}: sin scroll horizontal a 1280 (${r.sw})`);
  await ctx.close();
}
await b.close();
if (fail) process.exit(1);
console.log("✓ bots «las dos» + sección en español");
