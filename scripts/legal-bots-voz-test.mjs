// Candado: línea de prospectos con IA de voz y configurar platicando (BOTS_LINEA_LEADS, BOTS_VOZ_ALTA), privacidad v1.34 de neuri.bots, ES/EN, en revisión de abogado.
import { readFileSync } from "node:fs";
const C = [
  ["sigue-disponible/privacidad/index.html", ["Versión 1.39 (vigente", "data-privacy-linea-prospectos", "data-privacy-voz-alta", "es una IA y que procesa lo que dices", "No guardamos el audio", "hasta 30 días", "antes de abrir el micrófono", "Neuri no guarda el audio", "<b>v1.34 · 16-dic-2026:</b>", "aplica cuando la función esté disponible", "En revisión de abogado."]],
  ["en/still-available/privacy/index.html", ["Version 1.39 (in force", "data-privacy-linea-prospectos", "data-privacy-voz-alta", "it is an AI and that it processes what you say", "We don't keep the audio", "up to 30 days", "before opening the microphone", "Neuri doesn't keep the audio", "<b>v1.34 · Dec 16, 2026:</b>", "applies once the feature is available", "Under attorney review."]],
];
let f = 0;
for (const [p, t] of C) {
  const s = readFileSync(new URL(`../${p}`, import.meta.url), "utf8");
  for (const x of t) if (!s.includes(x)) { f++; console.error(`✗ ${p}: falta «${x}»`); }
}
if (!f) console.log("✓ Línea de prospectos y configurar platicando en privacidad (ES/EN)");
process.exit(f ? 1 : 0);
