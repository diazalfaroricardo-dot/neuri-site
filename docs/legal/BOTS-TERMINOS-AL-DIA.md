# neuri.bots: términos y privacidad siempre al día

Decisión de Ricardo (chat 1-dic-2026 21:40): «añade todo lo que tú puedas a nuestros terms and conditions,
ya que venga el primer cliente agarramos abogado, tenlos al día though».

## Regla permanente

1. **Cada función que se enciende actualiza términos y privacidad el mismo día.** Antes de prender una bandera
   de neuri-bazar (`BOTS_*` en `neuri_flags`) que cambie lo que el asistente hace, cobra o guarda, el equipo
   legal publica en neuri-site:
   - `sigue-disponible/terminos/` y `en/still-available/terms/` (términos de neuri.bots),
   - `sigue-disponible/privacidad/` y `en/still-available/privacy/` (aviso de privacidad),
   con versión nueva, renglón en el registro de cambios y la marca «En revisión de abogado» / «Under attorney review».
   Si una función se describe antes de encenderse, lleva «aplica cuando la función esté disponible».
   Al encenderla se quita esa frase el mismo día.
2. **Solo lo que hace el código.** El texto sale de leer el código de `neuri-bazar/packages/sd-setup`, no del
   backlog ni del copy de venta. Si el texto promete algo que el código no hace, se arregla primero el texto
   (o se avisa al equipo de bots).
3. **`TERMS_VERSION` de bots.** Cada vez que sube la versión de los términos, el equipo de bots sube
   `TERMS_VERSION` en `packages/sd-setup/src/server.ts` (es lo que se guarda cuando el negocio acepta en el alta).
   Legal no toca ese repo: lo anota para la orquestadora.
4. **Candados de pruebas.** Al subir versión se actualizan los candados `Versión 0.x` / `Version 1.x` de
   `scripts/*-test.mjs` en el mismo commit (si no, el CI «visual» de main queda rojo, como el issue #15).
5. **Abogado:** se contrata cuando entre el primer cliente que paga, no antes. Hasta entonces, cada cambio queda
   marcado «en revisión de abogado» y sus dudas se juntan en el hub (items/d09-abogado) para esa primera revisión.

## Versiones

| Fecha | Términos | Privacidad | Qué |
|---|---|---|---|
| 1-dic-2026 | v0.26 | v1.25 | Aviso de bot (California SB 1001, Utah, Maine), precio de cuentas extra, recibo de cada cobro, mandar archivo (`/f/<token>`), Lead Ads (un mensaje por formulario, horario, estados más estrictos), bajas por cualquier medio razonable, regla «al día» en la sección 9. Candado: `scripts/legal-bots-terminos-al-dia-test.mjs`. |
| 2-dic-2026 | v0.27 | v1.26 | Respuestas a comentarios de TikTok en pausa desde el 1-dic (TikTok quitó una respuesta por spam comercial; solo hay pruebas internas en una cuenta de prueba de Neuri); se vuelven a encender cuenta por cuenta cuando Neuri lo anuncie. Lo que se hace con los datos de TikTok cuando esté encendido no cambia. Candados: `scripts/bots-terminos-una-cuenta-test.mjs`, `scripts/legal-bots-tiktok-dm-test.mjs`. Falta: bots sube `TERMS_VERSION` a 0.27. |
| 4-dic-2026 | v0.28 | v1.26 | Sección 5: al darte de alta guardas tu tarjeta hoy (Stripe Checkout en modo guardar tarjeta, sin monto ni plan; `BOTS_CHECKOUT_SETUP` y `BOTS_CHECKOUT_SETUP_USD` encendidas) y los 7 días de prueba empiezan cuando prendes tu asistente (decía «ese día empieza tu prueba» al poner la tarjeta). Candado: `scripts/legal-bots-tarjeta-hoy-test.mjs`. |
| 4-dic-2026 | v0.29 | v1.27 | «Recepcionista con IA» (código `recepcionista.ts`, `BOTS_RECEPCIONISTA_IA`, apagada): aviso de IA y de transcripción al inicio, grabación solo si el dueño la prende, acciones de lista cerrada con el «sí» de quien llama, US$49/mes con 80 min y minutos extra a US$0.50 solo si el dueño los acepta. Aplica cuando la función esté disponible. Candado: `scripts/legal-bots-recepcionista-test.mjs`. Falta: bots sube `TERMS_VERSION` a 0.29. |
| 8-dic-2026 | v0.30 | v1.28 | Comentario → mensaje privado en Instagram (`BOTS_COMENTARIO_DM`, apagada; código `meta/comentarioDm.ts`: respuesta pública rotativa sin precio, UNA privada oficial por comentario en 7 días, tope 150/mes, apartado en vivo por orden de llegada) y saludo a seguidores nuevos (`BOTS_SEGUIDOR_DM`, apagada; solo con el evento oficial de Meta). Aplica cuando la función esté disponible; sin precio publicado (el add-on aún no existe en Stripe). Candado: `scripts/legal-bots-comentario-dm-test.mjs`. Falta: bots sube `TERMS_VERSION` a 0.30. |
| 9-dic-2026 | v0.31 | v1.29 | Referidos con tope (`BOTS_REFERIDOS_CREDITO`, apagada; `sd-setup/src/referral.ts`: quien recomienda gana un mes de su plan tras el primer pago real del referido, tope = lo que pagó, una vez por referido) y origen del alta (utm_*, dominio de origen y página del alta a `/intake`, `alta_recibida` en PostHog; sitio o tienda opcional, `BOTS_ALTA_EQUIPO` apagada). En revisión de abogado. |
| 20-dic-2026 | v0.37 | v1.39 | Comentarios de TikTok: de «en pausa desde el 1-dic» a disponibles para todo negocio que conecte su TikTok Business, con el filtro siempre prendido (código `tiktok/candadoPublico.ts`, `cumplimiento.ts`, `escudo.ts`; rama de bots `build/bots-tiktok-abrir-clientes-1220`, que ya sube `TERMS_VERSION` a 0.37). Se une el mismo día que `BOTS_TIKTOK=1`. Candados: `scripts/bots-terminos-una-cuenta-test.mjs`, `scripts/legal-bots-tiktok-dm-test.mjs`. En revisión de abogado. |
