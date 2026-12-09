# neuri.bots: textos de SMS para EE. UU. (TCPA + CTIA)

**En revisión de abogado / Under attorney review.** El abogado se contrata con el primer cobro (regla vigente).
Hasta entonces este texto es la propuesta de Neuri LLC y sus dudas van en el hub (items/d09-abogado).

- Backlog: `bots-sms-tras-tcpa-1208` (solo la parte legal). Ricardo, 8-dic: los SMS de EE. UU. (`/estado` sms «lista»,
  llamadaPerdida «lista») se encienden después de este texto.
- Rama: `legal/bots-sms-tcpa-1208` (sin fusionar). Términos v0.31 y privacidad v1.29 (ES/EN), candado
  `scripts/legal-bots-sms-tcpa-test.mjs`.
- No contradice lo vigente: términos §17 (v0.30), privacidad «SMS» (v1.28) y la página del opt-in A2P aprobado el
  27-nov (`/en/still-available/text-us/`): solo contestamos a quien escribe primero, atención a clientes sin marketing,
  STOP/HELP, frecuencia variable, «Msg & data rates may apply», datos de opt-in nunca para marketing.
- Lo que hace hoy el código (neuri-bazar `packages/sd-setup/src/sms/`), leído el 8-dic: `llamada.ts` manda
  «Hi, this is <negocio>. Sorry we missed you! How can we help? Reply STOP to opt out.» (sin «rates», sin HELP, sin
  decir que es un asistente); en EE. UU. el HELP lo contesta Twilio (solo en inglés) y **AYUDA no se contesta**;
  la primera respuesta a quien escribe no agrega ningún aviso. Por eso el paso 1 del checklist es que bots cambie
  esos textos antes de encender (regla «solo lo que hace el código»: los términos lo describen con «aplica cuando
  los mensajes de texto estén disponibles»).

---

## (a) Aviso que ve el dueño al encender SMS (Mi asistente)

Pantalla antes del interruptor «Encender SMS». Sin casilla marcada el botón queda apagado. Se guarda fecha, hora,
correo de la cuenta y `smsAvisoVersion: 1`.

### Español

**Antes de encender los mensajes de texto (SMS)**

Tu asistente va a contestar por SMS desde tu número de texto. En EE. UU. los mensajes salen por la campaña
registrada de Neuri LLC (A2P 10DLC) y hay reglas federales (TCPA) y de las compañías telefónicas (CTIA). Al
encenderlos aceptas esto:

1. **Solo contesta a quien te escribe.** El asistente nunca manda el primer mensaje. La única excepción es
   «Llamada perdida», si la prendes: a quien te llamó y no le contestaste le manda **un** SMS (máximo uno cada 24 h)
   y no le vuelve a escribir si no contesta.
2. **Nada de promociones.** Es atención a clientes: precios, disponibilidad, apartados, citas y pedidos. No mandas
   ofertas, cupones ni publicidad por SMS sin el consentimiento previo, expreso y por escrito de la persona. Que te
   escriban para preguntar, o te llamen, no es permiso para promociones.
3. **Pones el aviso donde muestres tu número.** En tu página, letrero o perfil, junto a tu número de texto:
   «Escríbenos al [número]. Al escribirnos aceptas recibir respuestas. Pueden aplicar cargos por mensajes y datos.
   Responde STOP para darte de baja o HELP para ayuda.» (Lo copias con un toque.)
4. **Respetas las bajas.** Si alguien responde STOP o BAJA, el asistente ya no le escribe. Si te lo pide de otra
   forma (en persona, por llamada, «ya no me escriban»), tampoco le escribas tú desde otras herramientas.
5. **No subes listas** ni usas el servicio para mensajes masivos.
6. **Tú respondes por tu negocio**: lo que vendes, tus precios y lo que tu asistente dice con tus datos.

El primer SMS a cada número dice el nombre de tu negocio, que contesta un asistente automático, que pueden aplicar
cargos y cómo pedir ayuda o darse de baja. Detalle en los [Términos §17](/sigue-disponible/terminos/#sms).

☐ Leí y acepto el aviso de SMS. · **[Encender SMS]** · *En revisión de abogado.*

### English

**Before you turn on text messages (SMS)**

Your assistant will reply by text from your texting number. In the US, messages are sent through Neuri LLC's
registered campaign (A2P 10DLC), and federal law (TCPA) and carrier rules (CTIA) apply. By turning it on you agree:

1. **It only replies to people who text you.** The assistant never sends the first message. The only exception is
   “Missed call,” if you turn it on: someone who called you and wasn't answered gets **one** text (at most once every
   24 hours) and isn't texted again if they don't reply.
2. **No promotions.** This is customer care: prices, availability, holds, appointments and orders. You don't send
   offers, coupons or ads by text without the person's prior express written consent. Someone texting you a
   question, or calling you, is not permission for promotions.
3. **You show the notice wherever you show your number.** On your website, sign or profile, next to your texting
   number: “Text us at [number]. By texting us you agree to receive replies. Msg & data rates may apply. Reply STOP
   to opt out, HELP for help.” (Copy it with one tap.)
4. **You honor opt-outs.** If someone replies STOP, the assistant stops texting them. If they ask another way (in
   person, on a call, “stop texting me”), don't text them from other tools either.
5. **No lists**, no bulk messaging.
6. **You are responsible for your business**: what you sell, your prices and what your assistant says with your data.

The first text to each number states your business name, that an automated assistant is answering, that rates may
apply, and how to get help or opt out. Details in the [Terms §17](/en/still-available/terms/#sms).

☐ I have read and accept the SMS notice. · **[Turn on SMS]** · *Under attorney review.*

---

## (b) Textos al cliente final

`{Negocio}` = `business_name`. Segmentos medidos con «Cocina de Mariana» (17 caracteres). Las tildes (á, í, ó, ú)
pasan el SMS a UCS-2 (70 caracteres por segmento): se dejan porque el costo extra es de centavos y el español sin
tildes se ve descuidado; si bots quiere 1–2 segmentos, la versión sin tildes está abajo.

### b1. «Llamada perdida» (el único SMS que el asistente inicia)

- **EN** (GSM-7, 161 caracteres → 2 segmentos; con «Msg&data» queda en 1 para nombres cortos):
  `Hi, this is {Negocio}. Sorry we missed your call! How can we help? Automated assistant. Msg & data rates may apply. Reply HELP for help, STOP to opt out.`
- **ES** (UCS-2, 4 segmentos):
  `Hola, te escribe {Negocio}. Perdón, no alcanzamos a contestar tu llamada: ¿en qué te ayudamos? Asistente automático. Pueden aplicar cargos por mensajes y datos. Responde AYUDA para ayuda o STOP/BAJA para no recibir más.`
- **ES sin tildes** (GSM-7, 2 segmentos):
  `Hola, te escribe {Negocio}. No alcanzamos a contestar tu llamada. ¿En que te ayudamos? Asistente automatico. Pueden aplicar cargos por mensajes y datos. Responde AYUDA o STOP/BAJA para no recibir mas.`

### b2. Primer SMS a quien escribió primero (una vez por número y negocio, antes de la primera respuesta)

- **EN** (1 segmento): `{Negocio}: you're texting an automated assistant. Msg & data rates may apply. Reply HELP for help, STOP to opt out.`
- **ES** (3 segmentos): `{Negocio}: te contesta un asistente automático. Pueden aplicar cargos por mensajes y datos. Responde AYUDA para ayuda o STOP/BAJA para no recibir más.`

Después sigue la respuesta normal del asistente (precio, disponibilidad, cita). Idioma: el del comprador (A256).

### b3. Respuesta a HELP / AYUDA

- **EN**: `{Negocio} (neuri.bots by Neuri LLC): automated assistant for customer questions. Msg frequency varies. Msg & data rates may apply. Help: hola@neuri.tech. Reply STOP to opt out.`
- **ES**: `{Negocio} (neuri.bots de Neuri LLC): asistente automático para dudas de clientes. La cantidad de mensajes varía. Pueden aplicar cargos. Ayuda: hola@neuri.tech. Responde STOP o BAJA para darte de baja.`

### b4. Confirmación de baja (una sola, sin nada más)

- **EN**: la de Twilio Advanced Opt-Out («You have successfully been unsubscribed… Reply START to resubscribe.»).
- **ES** (BAJA/ALTO/PARAR/CANCELAR, la manda neuri-bazar): `{Negocio}: listo, ya no te mandaremos mensajes a este número. Responde START para volver a recibirlos.`

Nada de esto lleva links, cupones ni ofertas.

---

## (c) Términos y privacidad (en la rama)

- **Términos v0.31 §17 (ES/EN)**: tres renglones nuevos, sin quitar nada de v0.30:
  «Primer mensaje» (`data-terms-sms-primer`), «Al encender los SMS» (`data-terms-sms-encender`: el aviso de arriba y
  que guardamos fecha, hora y versión aceptada) y «Promociones» (`data-terms-sms-marketing`: ninguna promoción sin
  consentimiento previo, expreso y por escrito; preguntar o llamar no es consentimiento). Registro de cambios v0.31.
- **Privacidad v1.29 «SMS» (ES/EN)**: guardamos como prueba de consentimiento la fecha y hora del primer mensaje (o
  de la llamada) y el texto del primer SMS que mandamos (`data-privacy-sms-consentimiento`). Registro v1.29.
- Todo con «aplica cuando los mensajes de texto estén disponibles» y «En revisión de abogado».
- Falta (bots, no legal): subir `TERMS_VERSION` a 0.31 en `packages/sd-setup/src/server.ts`.

---

## Checklist de encendido (1 minuto, después de los pasos de bots)

**Antes (equipo bots, en neuri-bazar, apagado detrás de `BOTS_SMS`):**
1. `llamada.ts` `TEXT_BACK` = b1; primer SMS por número = b2; HELP/AYUDA = b3 en EE. UU. (Twilio Advanced Opt-Out:
   agregar AYUDA a las palabras de ayuda y el texto b3; o contestarlo en `sms.ts` como en MX); BAJA = b4.
2. Guardar la prueba de consentimiento (hora del primer mensaje o llamada + texto del primer SMS).
3. Pantalla (a) en Mi asistente antes del interruptor, con `smsAvisoVersion`.
4. `TERMS_VERSION` = 0.31. Pruebas en verde.

**El minuto (con el sí de Ricardo a esta rama y al abogado pendiente):**
1. Fusionar `legal/bots-sms-tcpa-1208` (términos v0.31 / privacidad v1.29 en vivo).
2. Railway → neuri-bazar → `BOTS_SMS=1` solo para «Neuri Canario» (negocio de prueba).
3. Desde un celular +1: mandar «hola» al número del canario → llega b2 y luego la respuesta.
4. Mandar «HELP» → b3. Mandar «BAJA» → b4 y nada más. Mandar «START» → vuelve.
5. `BOTS_LLAMADA_PERDIDA=1` en el canario → llamar y no contestar → llega b1, una sola vez en 24 h.
6. `/estado`: `sms` y `llamadaPerdida` en «on»; abrir a clientes y quitar «aplica cuando…» de §17 el mismo día.

---

## Dudas para el abogado (items/d09-abogado)

1. **«Llamada perdida»**: ¿un SMS automático a quien llamó al negocio (solo tenemos su caller ID, no nos dio su
   número) cuenta con «prior express consent» para un mensaje informativo bajo la TCPA? Tras *Facebook v. Duguid*
   (2021) nuestro sistema no genera números al azar ni en secuencia: ¿confirma que no es ATDS y que la TCPA federal
   no exige consentimiento para ese SMS?
2. **Leyes estatales «mini-TCPA»** (Florida FTSA, Oklahoma, Maryland, Washington): ¿aplican a respuestas de atención a
   clientes y al SMS de llamada perdida, aunque el negocio venda cosas? ¿Hay que limitar horario (p. ej. 8 am–8 pm
   de Florida) para el SMS de llamada perdida si alguien llama de noche?
3. **Quién es el remitente**: todos los negocios salen por la campaña A2P 10DLC de Neuri LLC. ¿Quién responde ante la
   TCPA, Neuri LLC o el negocio? ¿Basta la asignación de responsabilidades de §17 o hace falta una cláusula de
   indemnización expresa del negocio? ¿Las reglas de TCR/Twilio para ISV piden registrar cada negocio como marca
   propia en lugar de una sola campaña?
4. **Bajas por cualquier medio razonable** (orden de la FCC de 2024 sobre revocación de consentimiento): plazo para
   respetarla y si la confirmación única (b4) cumple. ¿La baja de un número vale solo para ese negocio o para todos
   los negocios que usan Neuri?
5. **Aviso de asistente automático**: ¿«Asistente automático» / «automated assistant» basta para California
   (SB 1001), Utah y Maine en SMS?
6. **Palabras en español**: ¿BAJA/ALTO/AYUDA son suficientes junto a STOP/HELP? ¿El texto en español debe decir
   siempre también STOP (lo propuesto lo dice)?
7. **Cuánto guardar la prueba de consentimiento**: proponemos 4 años (plazo de prescripción de la TCPA). ¿Choca con
   minimizar datos en la privacidad?
8. **Marketing que sí existe** (Carrito abandonado de Shopify, Lead Ads): ¿la casilla de marketing por SMS de Shopify
   y la casilla del formulario de Meta valen como «prior express written consent» (E-SIGN) para mensajes que manda
   Neuri a nombre del negocio, tras la anulación de la regla «uno a uno» (11.º Circuito, enero 2025)?
9. **Números reasignados**: ¿conviene consultar la Reassigned Numbers Database de la FCC antes del SMS de llamada
   perdida o de Lead Ads para tener el «safe harbor»?
