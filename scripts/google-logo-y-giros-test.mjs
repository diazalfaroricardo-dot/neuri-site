// google-logo-y-giros-1219. Google enseñaba un globo gris en vez del logo porque el ícono iba escrito dentro de
// la página (data:), y mandaba a «/en/still-available/appointments/», que seguía con el diseño oscuro de noviembre.
// Uso: node scripts/google-logo-y-giros-test.mjs
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const root = join(dirname(fileURLToPath(import.meta.url)), "..");
let mal = 0;
const ok = (c, m) => { if (!c) { mal++; console.error(`✗ ${m}`); } };
const paginas = execFileSync("git", ["ls-files", "*.html"], { cwd: root, encoding: "utf8" }).split("\n").filter((f) => /(^|\/)index\.html$|^404\.html$/.test(f));
for (const f of paginas) {
  const iconos = [...readFileSync(join(root, f), "utf8").matchAll(/<link rel="icon" href="([^"]+)"/g)].map((m) => m[1]);
  ok(iconos.includes("/favicon.ico"), `${f}: falta /favicon.ico`);
  for (const i of iconos) ok(i.startsWith("/") && existsSync(join(root, i)), `${f}: el ícono ${i.slice(0, 40)} no es un archivo que Google pueda bajar`);
}
for (const d of ["sigue-disponible/citas", "sigue-disponible/comida", "sigue-disponible/creadores", "en/still-available/appointments", "en/still-available/food", "en/still-available/creators"]) {
  const h = readFileSync(join(root, d, "index.html"), "utf8");
  for (const css of ["bots-premium.css", "bots-movil.css", "bots-giros.css"]) ok(h.includes(`/assets/${css}`), `${d}: sin ${css} (diseño viejo)`);
}
// El botón Atrás del teléfono regresa un paso del alta.
ok(/popstate/.test(readFileSync(join(root, "assets/sd-alta-rapida.js"), "utf8")), "alta rápida: Atrás saca de la página");
console.log(mal ? `${mal} fallas` : `✓ ${paginas.length} páginas con ícono que Google puede leer y giros con el diseño de hoy`);
process.exit(mal ? 1 : 0);
