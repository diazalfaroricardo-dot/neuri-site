// Candado (axe «list», auditoría 21-dic): un <ul>/<ol> nunca va suelto dentro de otra lista. En los términos ES/EN
// de neuri.bots el registro de cambios traía «</li><ul><li>» tras la v0.36 y axe marcaba la lista mal formada.
// Una sublista válida va DENTRO de un <li>: «<li>… <ul>…</ul></li>».
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative } from "node:path";
import { fileURLToPath } from "node:url";
const ROOT = fileURLToPath(new URL("..", import.meta.url));
const SUELTA = /<\/li>\s*<(ul|ol)\b|<(ul|ol)\b[^>]*>\s*<(ul|ol)\b/;
const malas = [];
const walk = (d) => {
  for (const n of readdirSync(d)) {
    if (n.startsWith(".") || ["node_modules", "scripts", "test-results"].includes(n)) continue;
    const f = join(d, n);
    if (statSync(f).isDirectory()) walk(f);
    else if (n.endsWith(".html") && SUELTA.test(readFileSync(f, "utf8"))) malas.push(relative(ROOT, f));
  }
};
walk(ROOT);
for (const m of malas) console.error(`✗ ${m}: una lista va suelta dentro de otra (ponla dentro de un <li>)`);
if (!malas.length) console.log("✓ ninguna lista suelta dentro de otra lista (axe «list»)");
process.exit(malas.length ? 1 : 0);
