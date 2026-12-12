// publicar-bots-hero-carril-1212 (aprobado por Ricardo 12-dic, vista previa WKqdFrBgKev8sHtTyotAzB):
// las tarjetas del hero viven en su propio carril y nunca tapan el celular.
// - Escritorio (1024, 1200, 1280, 1366×768, 1440): 3 tarjetas a la izquierda del celular, sin tocarlo, sin encimarse,
//   completas dentro de la pantalla y sin tapar el texto; cada una con su hilo hacia el celular.
// - 390 y 768: 2 tarjetas apiladas arriba del celular, a lo ancho, sin encimarse ni salirse; sin scroll horizontal.
// - El precio no cambia (sigue «desde US$49») y no hay franja «gratis · 7 días» todavía.
// Uso: node scripts/bots-hero-carril-1212-test.mjs [base]   (por defecto el servidor local de correr-pruebas.sh)
import { readFileSync } from "node:fs";
import { chromium } from "playwright-core";
const root = new URL("..", import.meta.url).pathname;
const base = process.argv[2] || "http://127.0.0.1:8765";
const exe = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
let fails = 0;
const ok = (c, m) => { console.log((c ? "OK  " : "FALLA ") + m); if (!c) fails++; };
for (const [f, re] of [["sigue-disponible/index.html", /Desde US\$49/], ["en/still-available/index.html", /From US\$49/]]) {
  const h = readFileSync(root + f, "utf8");
  ok(re.test(h) && !/US\$29/.test(h), `${f}: el precio sigue en US$49`);
  ok(!/(gratis|free)\s*·\s*7 (días|days)/i.test(h), `${f}: sin franja de oferta todavía`);
}
const b = await chromium.launch({ executablePath: exe });
for (const path of ["/sigue-disponible/", "/en/still-available/"]) {
  for (const [width, height] of [[1440, 900], [1366, 768], [1280, 800], [1200, 800], [1024, 768], [768, 1024], [390, 844]]) {
    for (const rm of [false, true]) {
      const ctx = await b.newContext({ viewport: { width, height }, reducedMotion: rm ? "reduce" : "no-preference" });
      const p = await ctx.newPage();
      const errs = [];
      p.on("pageerror", (e) => errs.push(e.message));
      await p.goto(base + path, { waitUntil: "load" });
      await p.waitForTimeout(rm ? 800 : 4500);
      const r = await p.evaluate(() => {
        const R = (e) => e.getBoundingClientRect();
        const cut = (k, c) => Math.min(k.right, c.right) - Math.max(k.left, c.left) > 1 && Math.min(k.bottom, c.bottom) - Math.max(k.top, c.top) > 1;
        const phone = R(document.querySelector(".np-phone"));
        const cards = [...document.querySelectorAll(".np-noti")].filter((n) => getComputedStyle(n).display !== "none");
        const cr = cards.map(R);
        const lineas = [...document.querySelectorAll("#inicio h1, #inicio .lead, .cta-row a, .demo-cal, .np-can, .hx-trust span")].flatMap((e) => { const g = document.createRange(); g.selectNodeContents(e); return [...g.getClientRects()]; });
        let choque = 0;
        for (let i = 0; i < cr.length; i++) for (let j = i + 1; j < cr.length; j++) if (cut(cr[i], cr[j])) choque++;
        const sy = scrollY;
        return {
          n: cards.length,
          sobreCel: cr.filter((k) => cut(k, phone)).length,
          izq: cr.every((k) => k.right <= phone.left + 1),
          arriba: cr.every((k) => k.bottom <= phone.top + 1),
          choque,
          fuera: cr.filter((k) => k.left < -1 || k.right > innerWidth + 1).length,
          texto: cr.filter((k) => lineas.some((l) => cut(k, l))).length,
          hilos: cards.filter((n) => { const a = getComputedStyle(n, "::after"); return a.content !== "none" && a.display !== "none" && parseFloat(a.width) > 10; }).length,
          over: document.documentElement.scrollWidth > innerWidth,
          ancho: cr.length ? Math.min(...cr.map((k) => k.width)) : 0,
          sy,
        };
      });
      const t = `${path} ${width}×${height}${rm ? " reducido" : ""}`;
      ok(errs.length === 0, `${t}: sin errores de JS ${errs.join(" | ")}`);
      ok(r.sobreCel === 0, `${t}: ninguna tarjeta toca el celular (${r.sobreCel})`);
      ok(r.choque === 0, `${t}: tarjetas sin encimarse (${r.choque})`);
      ok(r.fuera === 0, `${t}: tarjetas completas dentro del ancho (${r.fuera} fuera)`);
      ok(!r.over, `${t}: sin scroll horizontal`);
      if (width > 980) {
        ok(r.n === 3, `${t}: 3 tarjetas en el carril (${r.n})`);
        ok(r.izq, `${t}: el carril va a la izquierda del celular`);
        ok(r.texto === 0, `${t}: ninguna tarjeta tapa el texto (${r.texto})`);
        ok(r.hilos === 3, `${t}: cada tarjeta lleva su hilo al celular (${r.hilos})`);
      } else {
        ok(r.n === 2, `${t}: 2 tarjetas apiladas (${r.n})`);
        ok(r.arriba, `${t}: las tarjetas van arriba del celular`);
        ok(r.ancho >= Math.min(width - 48, 430), `${t}: tarjetas a lo ancho (${Math.round(r.ancho)} px)`);
      }
      await ctx.close();
    }
  }
}
await b.close();
process.exit(fails ? 1 : 0);
