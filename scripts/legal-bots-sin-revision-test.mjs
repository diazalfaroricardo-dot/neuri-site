// bots-auditoria-1221: los términos y la privacidad de neuri.bots no dicen «en revisión de abogado» (no hay abogado contratado;
// Ricardo lo contrata con el primer cliente que pague). Las dudas para él viven en docs y en Mission Control, no a la vista.
import { readFileSync } from "node:fs";
let mal = 0;
for (const p of ["sigue-disponible/terminos", "sigue-disponible/privacidad", "en/still-available/terms", "en/still-available/privacy"]) {
  if (/revisión de abogado|attorney review/i.test(readFileSync(new URL(`../${p}/index.html`, import.meta.url), "utf8"))) { console.error(`✗ ${p}: dice que está en revisión de abogado`); mal++; }
}
if (mal) process.exit(1);
console.log("✓ términos y privacidad de neuri.bots sin «en revisión de abogado»");
