// mejoras1212-copy-sin-promesas (12-dic-2026): ninguna página de neuri.bots promete
// 1) mejorar métricas de TikTok Shop (los chats que resuelve un bot no cuentan como respuesta del vendedor en la Shop),
// 2) «todo en automático» / «on autopilot»: lo que necesita la decisión del dueño le llega a él,
// 3) ni dice que TikTok viene «pronto» sin más: desde el 10-dic contesta comentarios de TikTok (los DMs, aún no).
// Uso: node scripts/copy-sin-promesas-1212-test.mjs
import { readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
const root = new URL("..", import.meta.url).pathname;
const texto = (s) => s.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, " ").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ");
const files = ["llms.txt", "scripts/vs-paginas.py"];
for (const dir of ["sigue-disponible", "en/still-available"]) {
  files.push(`${dir}/index.html`);
  for (const d of readdirSync(join(root, dir))) if (statSync(join(root, dir, d)).isDirectory()) files.push(`${dir}/${d}/index.html`);
}
const reglas = [
  [/TikTok Shop[^.]{0,80}(tiempo de respuesta|response (time|rate)|métrica|metric|calificaci|rating|score|puntaje)|(tiempo de respuesta|response (time|rate))[^.]{0,80}TikTok Shop/i, "promete métricas de TikTok Shop"],
  [/todo en autom[aá]tico|todo autom[aá]tico|en piloto autom[aá]tico|on autopilot|fully automated|everything (is )?automatic/i, "promete «todo en automático»"],
  [/(?<!DMs de )TikTok y SMS,? pronto|TikTok and SMS (are )?(soon|coming)|TikTok,? (pronto|soon)\b/i, "dice que TikTok viene pronto (ya contesta comentarios)"],
];
let fallas = 0;
for (const f of files) {
  let s;
  try { s = readFileSync(join(root, f), "utf8"); } catch { continue; }
  const t = f.endsWith(".html") ? texto(s) : s;
  for (const [re, m] of reglas) { const x = t.match(re); if (x) { console.error(`✗ ${f}: ${m} («${x[0]}»)`); fallas++; } }
}
console.log(fallas ? `${fallas} falla(s)` : `✓ ${files.length} archivos de neuri.bots sin promesas de métricas ni «todo en automático»`);
process.exit(fallas ? 1 : 0);
