// Pruebas del monitor de caídas de neuri.bots (scripts/caidas/caidas-bots.mjs). Sin red: pedir simulado.
import assert from "node:assert/strict";
import { test } from "node:test";
import { RUTAS, decidir, enSilencio, horaPhoenix, revisar, saludOk } from "./caidas/caidas-bots.mjs";

test("horas de silencio 22:00–06:59 Phoenix", () => {
  for (const h of [22, 23, 0, 3, 6]) assert.equal(enSilencio(h), true, `h=${h}`);
  for (const h of [7, 12, 21]) assert.equal(enSilencio(h), false, `h=${h}`);
  assert.equal(horaPhoenix(new Date("2026-12-02T05:00:00Z")), 22);
  assert.equal(horaPhoenix(new Date("2026-12-02T14:00:00Z")), 7);
});

test("decidir: de día abre, actualiza y cierra; de noche nunca abre ni cierra", () => {
  const c = [{ ruta: "/health" }];
  assert.equal(decidir({ caidas: c, abierto: false, silencio: false }), "abrir");
  assert.equal(decidir({ caidas: c, abierto: true, silencio: false }), "actualizar");
  assert.equal(decidir({ caidas: [], abierto: true, silencio: false }), "cerrar");
  assert.equal(decidir({ caidas: [], abierto: false, silencio: false }), "nada");
  assert.equal(decidir({ caidas: c, abierto: false, silencio: true }), "esperar-7am");
  assert.equal(decidir({ caidas: c, abierto: true, silencio: true }), "actualizar"); // editar cuerpo no notifica
  assert.equal(decidir({ caidas: [], abierto: true, silencio: true }), "esperar-7am");
});

test("saludOk: 200 con ok:false o cuerpo no JSON es rojo", () => {
  assert.equal(saludOk('{"ok":true}'), true);
  assert.equal(saludOk('{"ok":false}'), false);
  assert.equal(saludOk("<html>"), false);
});

test("revisar: un parpadeo no es caída; 3 fallas sí; 403 del webhook es vivo", async () => {
  const llamadas = {};
  const pedirFn = async (url) => {
    const ruta = new URL(url).pathname;
    llamadas[ruta] = (llamadas[ruta] || 0) + 1;
    if (ruta === "/health") return llamadas[ruta] === 1 ? { status: 0, ms: 1, cuerpo: "" } : { status: 200, ms: 1, cuerpo: '{"ok":true}' };
    if (ruta === "/estado") return { status: 502, ms: 1, cuerpo: "" };
    if (ruta === "/meta/webhook") return { status: 403, ms: 1, cuerpo: "" };
    return { status: 200, ms: 1, cuerpo: "" };
  };
  const filas = await revisar(RUTAS, { pedirFn, pausa: 0, intentos: 3 });
  const por = Object.fromEntries(filas.map((f) => [f.ruta, f]));
  assert.equal(por["/health"].ok, true);
  assert.equal(por["/health"].intentos, 2);
  assert.equal(por["/estado"].ok, false);
  assert.equal(por["/estado"].intentos, 3);
  assert.equal(por["/meta/webhook"].ok, true);
  assert.equal(filas.filter((f) => !f.ok).length, 1);
});
