// premium-bots-servicio-1129 (D-11, 29-nov): en escritorio ninguna tarjeta del hero tapa la conversación del
// teléfono (.np-chat), tampoco con el puntero en las esquinas (paralaje), ni tapa el texto de la columna izquierda.
// 1280 y 1440, ES/EN. A 390 no se toca (lo cuida bots-premium-1126-test).
// Uso: node scripts/bots-hero-chat-libre-1129-test.mjs [base]   (por defecto el servidor local de correr-pruebas.sh;
// en vivo: https://neuri.tech)
import { chromium } from "playwright-core";
const base = process.argv[2] || "http://127.0.0.1:8765";
const exe = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const b = await chromium.launch({ executablePath: exe });
let fails = 0;
const ok = (c, m) => { console.log((c ? "OK  " : "FALLA ") + m); if (!c) fails++; };
for (const path of ["/sigue-disponible/", "/en/still-available/"]) {
  for (const [width, height] of [[1280, 900], [1440, 900], [1366, 768]]) {
    const p = await b.newPage({ viewport: { width, height } });
    await p.goto(base + path, { waitUntil: "load" });
    await p.waitForTimeout(4500);
    for (const [mx, my] of [[null, null], [0.02, 0.02], [0.98, 0.98], [0.02, 0.98], [0.98, 0.02]]) {
      if (mx !== null) {
        const r = await p.evaluate(() => { const x = document.querySelector("#inicio").getBoundingClientRect(); return [x.left, x.top, x.width, Math.min(x.height, innerHeight - x.top)]; });
        await p.mouse.move(r[0] + r[2] * mx, r[1] + r[3] * my);
        await p.waitForTimeout(1200);
      }
      const r = await p.evaluate(() => {
        const cut = (k, c) => Math.min(k.right, c.right) - Math.max(k.left, c.left) > 0 && Math.min(k.bottom, c.bottom) - Math.max(k.top, c.top) > 0;
        const chat = document.querySelector(".np-chat").getBoundingClientRect();
        const lineas = [...document.querySelectorAll("#inicio h1, #inicio .lead, .cta-row a, .demo-cal, .np-can, .hx-trust span")].flatMap((e) => { const g = document.createRange(); g.selectNodeContents(e); return [...g.getClientRects()]; });
        const cards = [...document.querySelectorAll(".np-noti")].filter((n) => getComputedStyle(n).display !== "none").map((n) => n.getBoundingClientRect());
        return { n: cards.length, chat: cards.filter((k) => cut(k, chat)).length, texto: cards.filter((k) => lineas.some((l) => cut(k, l))).length };
      });
      const t = `${path} ${width}×${height} puntero ${mx === null ? "fuera" : `${mx},${my}`}`;
      ok(r.n === 3, `${t}: 3 tarjetas visibles (${r.n})`);
      ok(r.chat === 0, `${t}: ninguna tarjeta tapa la conversación (${r.chat})`);
      ok(r.texto === 0, `${t}: ninguna tarjeta tapa el texto (${r.texto})`);
    }
    await p.close();
  }
}
await b.close();
process.exit(fails ? 1 : 0);
