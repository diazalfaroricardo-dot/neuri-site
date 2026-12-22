// premium-arreglo-bots-1126 (auditoría D-11): pulidos del hero de neuri.bots, ES/EN a 390 y 1280.
// - El párrafo no promete TikTok (en pausa desde el 1-dic, copy-bots-tiktok-apagado-1202) y su chip dice «pronto» (Ricardo 19-dic).
//   qa-site-chip-tiktok-prueba-1221: desde el 21-dic (neuri-site #46 + neuri-bazar #362) sd.neuri.tech/estado puede abrir
//   TikTok a todos; entonces assets/bots-premium.js cambia el chip. La prueba lee el mismo /estado y exige el texto exacto:
//   cerrado o en «prueba» → «TikTok pronto/soon»; abierto sin DMs → «Comentarios de TikTok»/«TikTok comments» sin «pronto»;
//   abierto con DMs → «TikTok» sin «pronto». Si /estado no contesta, la página se queda con el HTML, que desde
//   copy-bots-tiktok-pronto-1221 ya dice «Comentarios de TikTok»/«TikTok comments» sin «pronto».
// - Las etiquetas «pronto/soon» de los chips miden ≥12 px.
// - Titular y párrafo llevan velo (::before) para que la red de puntos no cruce las letras.
// - A 390 las tarjetas visibles quedan dentro del ancho y no se enciman entre sí.
// Uso: node scripts/bots-premium-1126-test.mjs [base]   (por defecto https://neuri.tech)
import { chromium } from "playwright-core";
const base = process.argv[2] || "https://neuri.tech";
const exe = process.env.CHROME || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const b = await chromium.launch({ executablePath: exe });
let fails = 0;
// Misma regla que canales() en assets/bots-premium.js.
let st = null;
try { const r = await fetch("https://sd.neuri.tech/estado", { signal: AbortSignal.timeout(8000) }); if (r.ok) st = await r.json(); } catch {}
const ttOn = !!st && (st.tiktokDm === "on" || st.tiktok === "on") && st.tiktokAlcance !== "prueba";
const ttHtml = (en) => (en ? "TikTok comments" : "Comentarios de TikTok");
const ttEsperado = (en) => !st ? ttHtml(en) : !ttOn ? `TikTok${en ? "soon" : "pronto"}` : st.tiktokDm !== "on" ? (en ? "TikTok comments" : "Comentarios de TikTok") : "TikTok";
console.log(`estado TikTok: ${st ? `tiktok=${st.tiktok} dm=${st.tiktokDm} alcance=${st.tiktokAlcance}` : "sin respuesta"} → chip esperado ES «${ttEsperado(false)}», EN «${ttEsperado(true)}»`);
const ok = (c, m) => { console.log((c ? "OK  " : "FALLA ") + m); if (!c) fails++; };
for (const [path, en] of [["/sigue-disponible/", false], ["/en/still-available/", true]]) {
  for (const width of [390, 1280]) {
    const p = await b.newPage({ viewport: { width, height: 844 } });
    await p.goto(base + path, { waitUntil: "load" });
    await p.waitForTimeout(4500);
    const r = await p.evaluate(() => {
      const lead = document.querySelector("#inicio .lead");
      const cards = [...document.querySelectorAll(".np-noti")].filter((n) => getComputedStyle(n).display !== "none").map((n) => n.getBoundingClientRect());
      let choque = 0;
      for (let i = 0; i < cards.length; i++) for (let j = i + 1; j < cards.length; j++) {
        const a = cards[i], c = cards[j];
        if (a.left < c.right - 4 && c.left < a.right - 4 && a.top < c.bottom - 4 && c.top < a.bottom - 4) choque++;
      }
      return {
        lead: lead.textContent,
        ttChip: ([...document.querySelectorAll(".np-can")].find((e) => /TikTok/.test(e.textContent)) || {}).textContent?.trim() || "",
        ttPronto: !!([...document.querySelectorAll(".np-can")].find((e) => /TikTok/.test(e.textContent)) || { classList: { contains: () => false } }).classList.contains("pronto"),
        velo: getComputedStyle(lead, "::before").content !== "none" && getComputedStyle(document.querySelector("#inicio h1"), "::before").content !== "none",
        chicas: [...document.querySelectorAll(".np-can small")].map((s) => parseFloat(getComputedStyle(s).fontSize)),
        fuera: cards.filter((c) => c.left < -1 || c.right > innerWidth + 1).length,
        choque,
      };
    });
    const t = `${path} ${width}`;
    // copy-bots-tiktok-apagado-1202: TikTok en pausa desde el 1-dic → el párrafo no promete nada de TikTok; 19-dic el chip dice «pronto».
    ok(!/TikTok/.test(r.lead), `${t}: el párrafo no promete TikTok`);
    ok(r.ttChip === ttEsperado(en) && r.ttPronto === (!!st && !ttOn), `${t}: chip de TikTok «${ttEsperado(en)}» (${r.ttChip}${r.ttPronto ? ", pronto" : ""})`);
    ok(r.chicas.every((s) => s >= 12), `${t}: «pronto» ≥12 px (${r.chicas.join(", ")})`);
    ok(r.velo, `${t}: velo detrás del titular y el párrafo`);
    if (width === 390) {
      ok(r.fuera === 0, `${t}: tarjetas dentro del ancho (${r.fuera} fuera)`);
      ok(r.choque === 0, `${t}: tarjetas sin encimarse (${r.choque})`);
    }
    await p.close();
  }
}
await b.close();
process.exit(fails ? 1 : 0);
