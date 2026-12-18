// si1124-demo-links (Ricardo 24-nov, «A: sí a los 4 links»): las landings de neuri-site llevan al único evento activo de
// Calendly, «Demo neuri.bots · 15 min» (slug demo-neuri-bots-15-min; desde el 9-dic «Demo Neuri» /30min quedó inactivo), con el producto ya escrito en la nota (a1) y utm por landing. Nunca al evento
// apagado «demo-neuri-bazar» ni a los otros demo-neuri-* inactivos. consultoria/ es redirección a consulting.neuri.tech
// (vive en neuri-bazar apps/consulting).
import { readFileSync } from "node:fs";
const root = new URL("..", import.meta.url).pathname;
let fail = 0;
const ok = (c, m) => { if (!c) { fail++; console.log("✗", m); } else console.log("✓", m); };
const url = (p, c) => `https://calendly.com/diazalfaroricardo/demo-neuri-bots-15-min?a1=Producto%3A+${p}&amp;utm_source=neuri&amp;utm_medium=landing&amp;utm_campaign=${c}`;
for (const [f, p, c, n] of [
  ["marketing/index.html", "Neuri+Marketing", "marketing", 1], ["en/marketing/index.html", "Neuri+Marketing", "marketing", 1],
]) {
  const h = readFileSync(root + f, "utf8");
  const links = [...h.matchAll(/href="(https:\/\/calendly\.com\/[^"]+)"/g)].map((m) => m[1]);
  ok(links.length === n && links.every((l) => l === url(p, c)), `${f}: ${n} link(s) a «Demo neuri.bots · 15 min» con «Producto: ${p.replace("+", " ")}»`);
  ok(!/demo-neuri-(?!bots-15-min)/.test(h), `${f}: sin eventos demo-neuri-* apagados`);
  ok(!/calendly\.com\/diazalfaroricardo\/30min/.test(h), `${f}: sin el evento inactivo /30min`);
}
// bazar-3-clientes-1231 (Ricardo 12-dic, «Sale»: ventas 100 % autoservicio, sin demos): la landing de neuri.bazar ya no
// lleva a Calendly; el botón y el texto llevan al recorrido de 8 pasos.
for (const [f, tour] of [["bazar/index.html", "/bazar/recorrido/"], ["en/bazar/index.html", "/en/bazar/tour/"]]) {
  const h = readFileSync(root + f, "utf8");
  ok(!/calendly\.com/.test(h), `${f}: sin links a Calendly`);
  ok((h.match(new RegExp(`href="${tour}"`, "g")) ?? []).length >= 2, `${f}: botón y texto al recorrido ${tour}`);
}
// Portada (ES/EN): botón de cierre al evento de 15 min y el texto dice 15 min.
for (const [f, t] of [["index.html", "Book a 15-min demo"], ["es/index.html", "Agenda una demo de 15 min"]]) {
  const h = readFileSync(root + f, "utf8");
  ok(h.includes('href="https://calendly.com/diazalfaroricardo/demo-neuri-bots-15-min"') && h.includes(t), `${f}: «${t}» al evento de 15 min`);
  ok(!/\/30min|30-min demo|demo de 30 min/.test(h), `${f}: sin /30min ni «30 min»`);
}
// venta-sin-llamada-1212 (Ricardo 13-dic, opción A «publicar los 4 cambios»; PR #22 / ee7c615): la landing de
// neuri.bots ya no ofrece demo ni llamada. Sin links a Calendly ni texto de link «agenda una demo» / «book a demo»;
// el hero lleva al alta con «Empieza tus 7 días» (#alta) / «Start your 7 days» (#signup).
for (const [f, alta, txt] of [["sigue-disponible/index.html", "#alta", "Empieza tus 7 días"], ["en/still-available/index.html", "#signup", "Start your 7 days"]]) {
  const h = readFileSync(root + f, "utf8");
  ok(!/calendly\.com/i.test(h), `${f}: sin links a Calendly (venta sin llamadas)`);
  const textos = [...h.matchAll(/<a\b[^>]*>([\s\S]*?)<\/a>/g)].map((m) => m[1].replace(/<[^>]+>/g, " "));
  ok(!textos.some((t) => /\b(agenda|book)\b[^<]{0,25}\bdemo\b/i.test(t)), `${f}: ningún link a una demo`);
  const re = new RegExp(`<a\\b[^>]*href="${alta}"[^>]*>${txt}</a>`);
  ok(re.test(h), `${f}: el hero lleva al alta con «${txt}» (${alta})`);
}
if (fail) process.exit(1);
console.log("✓ demo por Calendly: «Demo neuri.bots · 15 min» en marketing (ES/EN); bots sin demo (alta de 7 días); bazar lleva al recorrido");
