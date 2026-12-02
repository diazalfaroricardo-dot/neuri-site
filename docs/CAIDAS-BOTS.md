# Caídas de neuri.bots (monitoreo gratis)

backlog/bots-respaldos-monitoreo-1201 · Ricardo, 1-dic-2026 21:40: «Respaldo diario + prueba de restaurar + monitoreo gratis».

## Qué hace
`.github/workflows/caidas-bots.yml` + `scripts/caidas/caidas-bots.mjs`, **cada 10 min** (GitHub puede retrasar las corridas programadas unos minutos):

| Ruta | Verde si |
|---|---|
| `https://sd.neuri.tech/health` | 200 y `ok` no es `false` (incluye jobs daily/weekly) |
| `/entrar` | 200 (login) |
| `/estado` | 200 (estado público) |
| `/health/flags` | 200 (banderas) |
| `/meta/webhook` | cualquier respuesta < 500 (sin token Meta da 403 = la app está viva) |

- Una ruta cae solo si fallan sus **3 intentos** (20 s entre cada uno): un parpadeo no avisa.
- Abre **un** issue «Caída: neuri.bots» con etiquetas `caida` + `vigilante` (la ronda de Gloria lo vuelve tarjeta en Mission Control), lo **actualiza en silencio** (editar el cuerpo no notifica) y lo **cierra** con un comentario en la primera corrida en verde.
- **Horas de silencio 22:00–06:59 Phoenix**: revisa y deja el resumen, pero no abre, no comenta y no cierra. La primera corrida de las 7:00 hace lo pendiente.
- El job nunca termina en rojo por una caída (una corrida roja manda correo de GitHub a cualquier hora).
- Costo **$0**: neuri-site es público (minutos de Actions gratis), sin secretos, sin cuentas nuevas.

Complementa a `salud.yml` (cada 3 h, todas las apps + correo) y, en neuri-bazar, a `vigilante-integraciones.yml` (canales de clientes, cada hora de día).

## Apagar / ajustar
- Apagar: variable del repo `CAIDAS_APAGADO=1` (Settings → Secrets and variables → Actions → Variables) o «Disable workflow».
- Otra URL: variable `CAIDAS_URL`.
- Probar a mano: Actions → «Caídas bots» → Run workflow. Local: `node scripts/caidas/caidas-bots.mjs --sin-issues`.
- Pruebas: `node scripts/caidas-bots-test.mjs`.

## Límites (y la opción con cuenta, pendiente de Ricardo)
- GitHub apaga las corridas programadas de un repo público tras **60 días sin commits**; neuri-site tiene commits casi diarios.
- Resolución real ~10–15 min. Para avisos por minuto o desde varias regiones haría falta una cuenta externa gratis (UptimeRobot, 50 monitores cada 5 min). **No se creó ninguna cuenta**: queda como decisión de Ricardo. `/health` ya acepta `HEAD` para ese plan.
