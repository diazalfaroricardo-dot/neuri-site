// analitica-captura-caida-1204: las pruebas que apagan navigator.webdriver para parecer un teléfono
// real (lang.js, idioma, D-10) visitan neuri.tech en vivo y PostHog las contaba como personas
// (is_internal=false): ~90 % de las «vistas» de neuri.tech eran este robot, solo en días con push.
// Candado: toda prueba que apague webdriver también pone window.__nInternal = true, y analytics.js
// marca is_internal con esa bandera aunque webdriver sea false y el UA sea de iPhone.
// Uso: node scripts/robot-interno-test.mjs
import { readdirSync, readFileSync } from "node:fs";

let fail = 0;
const ok = (c, m) => { if (!c) { console.error(`✗ ${m}`); fail++; } else console.log(`✓ ${m}`); };

const dir = new URL("./", import.meta.url);
const apaga = /defineProperty\(\s*(navigator|Navigator\.prototype)\s*,\s*["']webdriver["']\s*,\s*\{\s*get:\s*\(\)\s*=>\s*false/;
let n = 0;
for (const f of readdirSync(dir).filter((x) => /\.(mjs|js)$/.test(x) && x !== "robot-interno-test.mjs")) {
  const src = readFileSync(new URL(f, dir), "utf8");
  if (!apaga.test(src)) continue;
  n++;
  ok(/__nInternal\s*=\s*true/.test(src), `${f}: apaga webdriver y se marca interno (window.__nInternal = true)`);
}
ok(n > 0, `hay pruebas que apagan webdriver (${n})`);

// analytics.js respeta la bandera aunque el robot parezca un iPhone real.
const src = readFileSync(new URL("../assets/analytics.js", import.meta.url), "utf8");
function corre(win0) {
  const el = () => ({ parentNode: { insertBefore() {} }, classList: { add() {} } });
  const doc = { readyState: "complete", createElement: el, getElementsByTagName: () => [el()], head: { appendChild() {} },
    documentElement: { lang: "es" }, querySelector: () => null, querySelectorAll: () => [], getElementById: () => null, addEventListener() {} };
  const win = { requestIdleCallback: () => 0, addEventListener() {}, ...win0 };
  const nav = { userAgent: "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148", webdriver: false };
  const loc = { hostname: "neuri.tech", protocol: "https:", pathname: "/sigue-disponible/", href: "https://neuri.tech/sigue-disponible/", search: "", host: "neuri.tech" };
  new Function("window", "document", "location", "navigator", src)(win, doc, loc, nav);
  const ph = win.posthog;
  const cfg = ph._i[0][1];
  return { reg: ph.find((x) => x[0] === "register")[1].is_internal, send: cfg.before_send({ properties: {} }).properties.is_internal };
}
const robot = corre({ __nInternal: true });
ok(robot.reg === true && robot.send === true, "robot con webdriver=false y __nInternal → is_internal true");
const persona = corre({});
ok(persona.reg === false && persona.send === false, "persona real (iPhone) → is_internal false");

if (fail) { console.error(`${fail} fallas`); process.exit(1); }
