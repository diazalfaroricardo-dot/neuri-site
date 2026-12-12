// dz-1212 · Candado de la tanda de diseño del 12-dic (vista previa para el sí de Ricardo):
// menú del celular (ES/EN), horas en 12 h en inglés, zona tranquila de la red del hero y alta de bots con avance visible.
import { readFileSync } from "node:fs";
const leer = (f) => readFileSync(new URL(`../${f}`, import.meta.url), "utf8");
let fail = 0;
const ok = (c, m) => { if (c) console.log(`✓ ${m}`); else { console.error(`✗ ${m}`); fail++; } };

// 1 · Menú del celular (dz-h-20261123-tech-menu-celular + dzp-p-20261123-tech-menu-celular)
for (const [f, L] of [["index.html", { talk: "Talk to Neuri", menu: "Menu", demo: "Book a 15-min demo" }], ["es/index.html", { talk: "Hablar con Neuri", menu: "Menú", demo: "Agenda una demo de 15 min" }]]) {
  const h = leer(f), head = (h.match(/<header[\s\S]*?<\/header>/) || [""])[0], sheet = (h.match(/<nav class="msheet"[\s\S]*?<\/nav>/) || [""])[0];
  ok(head.includes(`<a class="mtalk" href="mailto:hola@neuri.tech">${L.talk}</a>`) && /<button type="button" class="mb" id="mb" aria-expanded="false" aria-controls="msheet">/.test(head), `${f}: pastilla «${L.talk}» y botón «${L.menu}» en el encabezado`);
  ok(!head.includes('id="msheet"'), `${f}: la hoja vive fuera del encabezado (el blur no la recorta)`);
  ok((sheet.match(/class="mp st"/g) || []).length === 4 && /neuri\.bots[\s\S]*neuri\.bazar[\s\S]*neuri\.consulting[\s\S]*neuri\.marketing/.test(sheet), `${f}: hoja con los 4 productos`);
  ok(/sd\.neuri\.tech/.test(sheet) && /bazar\.neuri\.tech/.test(sheet) && /consulting\.neuri\.tech/.test(sheet) && /marketing\.neuri\.tech/.test(sheet), `${f}: hoja con Entrar a cada producto`);
  ok(/aria-current="page">(EN|ES)</.test(sheet) && sheet.includes(L.demo) && /calendly\.com/.test(sheet), `${f}: hoja con EN/ES y la demo`);
  ok(h.includes('/assets/menu-cel.css') && h.includes('/assets/menu-cel.js'), `${f}: carga menu-cel.css y menu-cel.js`);
}
const css = leer("assets/menu-cel.css");
ok(/\.mtalk,\.mb\{display:none\}/.test(css) && /@media \(max-width:760px\)/.test(css), "menu-cel.css: escritorio sin cambios, solo ≤760 px");
ok(/prefers-reduced-motion:reduce/.test(css), "menu-cel.css: sin movimiento con reduced-motion");
const js = leer("assets/menu-cel.js");
ok(/Escape/.test(js) && /aria-expanded/.test(js) && /inert/.test(js), "menu-cel.js: Esc cierra, aria-expanded y hoja inerte cerrada");

// 2 · Horas en 12 h en /en/ (dz-h-20261123-tech-horas-24h)
const dia = leer("assets/dia.js");
ok(/if \(EN\) \{ var H = Math\.floor\(m \/ 60\); return \(\(H % 12\) \|\| 12\)/.test(dia), "dia.js: en inglés, 12 h con am/pm");
ok(/clock\.innerHTML = hhmm\(/.test(dia) && /<small class="ap">/.test(dia), "dia.js: el reloj grande lleva am/pm chico");
const en = leer("index.html");
const reloj24 = [...en.matchAll(/(?:·|>)\s*([01]\d|2[0-3]):[0-5]\d(?! ?[ap]m)(?=\s*(?:<|·))/g)].map((m) => m[0]);
ok(!reloj24.length, `index.html: sin horas de 24 h en el texto (${reloj24.slice(0, 3).join(", ")})`);
ok(/class="ap">am<\/small><\/div>/.test(en) && /\.ap\{font-family:var\(--mono\)/.test(en), "index.html: reloj inicial 6:30 am con am/pm en Geist Mono");
ok(/neuri\.bazar · 23:40<\/span>/.test(leer("es/index.html")), "es/index.html: el español se queda en 24 h");

// 3 · Red del hero sin cruzar el texto (dz-h-20261130-tech-red-sobre-texto)
const red = leer("assets/hero-red.js");
ok(/LOW = \.15/.test(red) && /querySelectorAll\('h1, \.sub p'\)/.test(red) && /function fade\(/.test(red), "hero-red.js: zona tranquila al 15 % detrás del titular y el subtítulo");

// 4 · Alta de neuri.bots (dz-h-20261201-bots-alta-premium)
for (const f of ["en/still-available/index.html", "sigue-disponible/index.html"]) {
  const h = leer(f);
  ok(h.includes('/assets/alta-premium.css') && h.includes('/assets/alta-premium.js'), `${f}: carga el alta con avance visible`);
}
const ap = leer("assets/alta-premium.js");
ok(/About you', 'Your business', 'How you handle buyers', 'Your plan'/.test(ap) && /Tus datos', 'Tu negocio', 'Cómo atiendes', 'Tu plan'/.test(ap), "alta-premium.js: barra con los 4 pasos con nombre (EN/ES), igual que sd-alta");
ok(/textContent = t\.q/.test(ap) && !/innerHTML = t\./.test(ap), "alta-premium.js: lo que escribe la persona entra como texto, nunca como HTML");

if (fail) { console.error(`✗ ${fail} fallas`); process.exit(1); }
console.log("✓ dz-1212: menú del celular, 12 h en inglés, red sin cruzar el texto y alta con avance");
