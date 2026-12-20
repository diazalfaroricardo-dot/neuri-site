// bots-landing-obligatorios-1219: el paso 3 del alta marca «se necesita» solo lo que /intake exige de verdad.
// EXIGE copia requiredFor() de neuri-bazar (packages/sd-setup/src/fields.ts): si cambia allá, cambia aquí.
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";
const r = (p) => readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
const EXIGE = { bazar: ["l-pagos"], ropa: ["l-pagos"], citas: [], comida: [], otro: [], creador: [] };
const CAMPOS = ["horario", "entrega", "l-pagos"];
for (const [html, js, libre] of [
  ["sigue-disponible/index.html", "assets/sd-alta.es.js", /nada de esto es obligatorio/i],
  ["en/still-available/index.html", "assets/sd-alta.en.js", /none of this is required/i],
]) {
  const h = r(html);
  for (const id of CAMPOS) {
    const m = h.match(new RegExp(`(?:for|id)="${id}"[^>]*>[^<]*<span class="opt" data-req="([^"]*)"`));
    assert.ok(m, `${html}: ${id} sin data-req`);
    const req = m[1].split(" ").filter(Boolean);
    for (const g of Object.keys(EXIGE)) assert.equal(req.includes(g), EXIGE[g].includes(id), `${html}: ${id} · ${g}`);
  }
  const why = JSON.parse(r(js).match(/WHY3=(\{[^}]*\})/)[1]);
  for (const g of Object.keys(EXIGE)) assert.equal(libre.test(why[g]), EXIGE[g].length === 0, `${js}: texto de ${g}`);
}
console.log("alta-obligatorios-1219: ok");
