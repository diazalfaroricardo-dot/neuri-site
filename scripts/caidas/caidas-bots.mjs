#!/usr/bin/env node
// Caídas de neuri.bots (backlog/bots-respaldos-monitoreo-1201). Lo corre .github/workflows/caidas-bots.yml
// cada 10 min. Doc: docs/CAIDAS-BOTS.md. SOLO LEE: unas pocas peticiones GET sin secretos.
//
//   node scripts/caidas/caidas-bots.mjs [--sin-issues] [--hora-phoenix N]
//
// Una ruta está «caída» solo si sus 3 intentos (20 s entre cada uno) fallan: un parpadeo no avisa.
// Con GITHUB_TOKEN + GITHUB_REPOSITORY abre UN issue «Caída: neuri.bots» (etiquetas caida + vigilante:
// la ronda de Gloria lo vuelve tarjeta en Mission Control), lo actualiza EN SILENCIO mientras siga
// (editar el cuerpo no notifica) y lo cierra con un comentario cuando todo vuelve a verde.
// Horas de silencio: de 22:00 a 06:59 Phoenix no abre, no comenta y no cierra nada (cero
// notificaciones); revisa igual y deja el resumen. La primera corrida de las 7:00 hace lo pendiente.
// Nunca sale con código ≠ 0 por una caída (una corrida roja manda correo de GitHub a cualquier hora).
import { writeFileSync } from "node:fs";

const BASE = (process.env.CAIDAS_URL || "https://sd.neuri.tech").replace(/\/$/, "");
const INTENTOS = Number(process.env.CAIDAS_INTENTOS || 3);
const PAUSA_MS = Number(process.env.CAIDAS_PAUSA_MS || 20000);
const TIMEOUT_MS = 15000;
const ETIQUETA = "caida";
const TITULO = "Caída: neuri.bots";
const MARCA = "<!-- caidas-bots -->";

// Rutas críticas: qué debe contestar cada una. 403 en /meta/webhook sin token = la app está viva y
// enruta (Meta verifica con su token); un 5xx o sin respuesta = caída.
export const RUTAS = [
  { ruta: "/health", nombre: "salud", valido: (r) => r.status === 200 && saludOk(r.cuerpo) },
  { ruta: "/entrar", nombre: "entrar (login)", valido: (r) => r.status === 200 },
  { ruta: "/estado", nombre: "estado público", valido: (r) => r.status === 200 },
  { ruta: "/health/flags", nombre: "banderas", valido: (r) => r.status === 200 },
  { ruta: "/meta/webhook", nombre: "webhook de Meta", valido: (r) => r.status > 0 && r.status < 500 },
];

export function saludOk(cuerpo) {
  try {
    const j = JSON.parse(cuerpo);
    return j.ok !== false;
  } catch {
    return false;
  }
}

/** Hora de Phoenix (UTC−7 todo el año) → ¿silencio? De 22:00 a 06:59 no se notifica nada. */
export function enSilencio(horaPhoenix) {
  return horaPhoenix >= 22 || horaPhoenix < 7;
}

export function horaPhoenix(fecha = new Date()) {
  return (fecha.getUTCHours() + 24 - 7) % 24;
}

const espera = (ms) => new Promise((r) => setTimeout(r, ms));

async function pedir(url) {
  const t0 = Date.now();
  try {
    const r = await fetch(url, {
      redirect: "manual",
      signal: AbortSignal.timeout(TIMEOUT_MS),
      headers: { "user-agent": "neuri-caidas/1 (GitHub Actions; solo lectura)" },
    });
    const cuerpo = await r.text();
    return { status: r.status, ms: Date.now() - t0, cuerpo };
  } catch (e) {
    return { status: 0, ms: Date.now() - t0, cuerpo: "", error: String(e?.cause?.code || e?.name || e) };
  }
}

export async function revisar(rutas = RUTAS, { pedirFn = pedir, pausa = PAUSA_MS, intentos = INTENTOS } = {}) {
  const filas = [];
  for (const r of rutas) {
    let ultimo;
    for (let i = 1; i <= intentos; i++) {
      ultimo = await pedirFn(`${BASE}${r.ruta}`);
      ultimo.intentos = i;
      if (r.valido(ultimo)) break;
      if (i < intentos) await espera(pausa);
    }
    filas.push({ ruta: r.ruta, nombre: r.nombre, ok: r.valido(ultimo), status: ultimo.status, error: ultimo.error, ms: ultimo.ms, intentos: ultimo.intentos });
  }
  return filas;
}

async function gh(metodo, ruta, cuerpo) {
  const r = await fetch(`https://api.github.com${ruta}`, {
    method: metodo,
    headers: {
      authorization: `Bearer ${process.env.GITHUB_TOKEN}`,
      accept: "application/vnd.github+json",
      "x-github-api-version": "2022-11-28",
      ...(cuerpo ? { "content-type": "application/json" } : {}),
    },
    body: cuerpo ? JSON.stringify(cuerpo) : undefined,
  });
  if (!r.ok && !(metodo === "POST" && ruta.endsWith("/labels") && r.status === 422)) {
    throw new Error(`GitHub ${metodo} ${ruta} → ${r.status} ${(await r.text()).slice(0, 200)}`);
  }
  return r.status === 204 ? null : r.json();
}

/** Decide qué hacer con el issue: pura, para probarla sin red. */
export function decidir({ caidas, abierto, silencio }) {
  if (silencio) return caidas.length ? (abierto ? "actualizar" : "esperar-7am") : abierto ? "esperar-7am" : "nada";
  if (caidas.length) return abierto ? "actualizar" : "abrir";
  return abierto ? "cerrar" : "nada";
}

async function sincronizar(caidas, filas, hora, corrida, silencio) {
  const repo = process.env.GITHUB_REPOSITORY;
  const abiertos = (await gh("GET", `/repos/${repo}/issues?labels=${ETIQUETA}&state=open&per_page=100`))
    .filter((i) => !i.pull_request && (i.body || "").includes(MARCA));
  const abierto = abiertos[0];
  const accion = decidir({ caidas, abierto: Boolean(abierto), silencio });
  const tabla = filas.map((f) => `| \`${f.ruta}\` | ${f.ok ? "✅" : "❌"} | ${f.status || f.error} | ${f.ms} ms | ${f.intentos} |`).join("\n");
  const cuerpo = `${MARCA}\n**neuri.bots (${BASE}) no responde bien** · última revisión ${hora} Phoenix · [corrida](${corrida})\n\n` +
    `| Ruta | Estado | Respuesta | Tiempo | Intentos |\n|---|---|---|---|---|\n${tabla}\n\n` +
    "Qué revisar: Railway → neuri-bots → Deployments (último deploy y logs) y `/health` (jobs daily/weekly). " +
    "Si el último deploy rompió algo: Redeploy del anterior.\n\n" +
    "_Lo abre y lo cierra solo `.github/workflows/caidas-bots.yml` (docs/CAIDAS-BOTS.md). Sin avisos de 22:00 a 06:59 Phoenix._";
  if (accion === "abrir") {
    for (const [name, color, description] of [
      [ETIQUETA, "B60205", "neuri.bots caído (lo abre y cierra caidas-bots.yml)"],
      ["vigilante", "B60205", "Vigilante: la ronda de Gloria lo vuelve tarjeta"],
    ]) await gh("POST", `/repos/${repo}/labels`, { name, color, description });
    const n = await gh("POST", `/repos/${repo}/issues`, { title: TITULO, labels: [ETIQUETA, "vigilante"], body: cuerpo });
    return `abierto #${n.number}`;
  }
  if (accion === "actualizar") {
    await gh("PATCH", `/repos/${repo}/issues/${abierto.number}`, { body: cuerpo }); // en silencio
    return `actualizado #${abierto.number}`;
  }
  if (accion === "cerrar") {
    await gh("POST", `/repos/${repo}/issues/${abierto.number}/comments`, { body: `Recuperado: todo en verde en la corrida del ${hora} Phoenix ([corrida](${corrida})).` });
    await gh("PATCH", `/repos/${repo}/issues/${abierto.number}`, { state: "closed", state_reason: "completed" });
    return `cerrado #${abierto.number}`;
  }
  return accion;
}

async function principal() {
  const args = process.argv.slice(2);
  const sinIssues = args.includes("--sin-issues");
  const forzada = args.includes("--hora-phoenix") ? Number(args[args.indexOf("--hora-phoenix") + 1]) : null;
  const h = forzada ?? horaPhoenix();
  const silencio = enSilencio(h);
  const filas = await revisar();
  const caidas = filas.filter((f) => !f.ok);
  const hora = new Date().toLocaleString("es-MX", { timeZone: "America/Phoenix", dateStyle: "medium", timeStyle: "short" });
  const corrida = process.env.GITHUB_RUN_ID
    ? `${process.env.GITHUB_SERVER_URL}/${process.env.GITHUB_REPOSITORY}/actions/runs/${process.env.GITHUB_RUN_ID}`
    : "(local)";
  let accion = "sin-issues";
  if (!sinIssues && process.env.GITHUB_TOKEN && process.env.GITHUB_REPOSITORY) {
    try {
      accion = await sincronizar(caidas, filas, hora, corrida, silencio);
    } catch (e) {
      accion = `error con issues: ${e.message}`;
    }
  }
  const md = `### Caídas de neuri.bots · ${hora} Phoenix${silencio ? " · horas de silencio" : ""}\n\n` +
    `${caidas.length ? `❌ **${caidas.length} ruta(s) caída(s)**` : "✅ Todo en verde"} · issue: ${accion}\n\n` +
    `| Ruta | Estado | Respuesta | Tiempo | Intentos |\n|---|---|---|---|---|\n` +
    filas.map((f) => `| \`${f.ruta}\` | ${f.ok ? "✅" : "❌"} | ${f.status || f.error} | ${f.ms} ms | ${f.intentos} |`).join("\n") + "\n";
  writeFileSync("caidas.md", md);
  writeFileSync("caidas.json", JSON.stringify({ hora, silencio, ok: caidas.length === 0, accion, filas }, null, 2));
  console.log(md);
  console.log(`ok=${caidas.length ? 0 : 1}`);
}

if (import.meta.url === `file://${process.argv[1]}`) await principal();
