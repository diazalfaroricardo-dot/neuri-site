#!/usr/bin/env python3
"""newsroom-bots (17-dic-2026): Newsroom de neuri.bots — artículos sobre funciones, comparativas y
cómo vender por mensajes, en español (/sigue-disponible/newsroom/) e inglés (/en/still-available/newsroom/).

Pedido de Ricardo (17-dic): «una pestaña en neuri.bots y en neuri.tech, una especie de newsroom donde
hablemos de neuri.bots, de los features, de cómo es mejor que la competencia, y que ayude a las IA que
buscan en muchas páginas a encontrarnos».

Para IA y buscadores: Article + BreadcrumbList en cada artículo, CollectionPage + ItemList en el índice,
fecha visible, fuentes con fecha, feed Atom por idioma y (al publicar) entradas en llms.txt y sitemap.xml.

VISTA PREVIA: PREVIA = True pone noindex y no toca sitemap ni llms.txt. Para publicar seguir
docs/seo/newsroom-publicar.md.

Reglas (las de las páginas «vs»): cada dato de un competidor sale de su sitio, centro de ayuda o blog
oficial con la fecha de consulta; sin reseñas ni testimonios; neuri.bots solo dice lo que ya dice su landing.

Uso: python3 scripts/newsroom-bots.py && python3 scripts/csp-meta.py
"""
import html, importlib.util, json, pathlib, re, urllib.parse

R = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("bc", R / "scripts/brand-chrome.py")
bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)

PREVIA = False
ISO = "2026-12-17"
MESES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
         "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}


def fecha(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} de {MESES['es'][m - 1]} de {y}" if lang == "es" else f"{MESES['en'][m - 1]} {d}, {y}"


FECHA = {"es": fecha(ISO, "es"), "en": fecha(ISO, "en")}
ORG = {"@type": "Organization", "@id": "https://neuri.tech/#org", "name": "Neuri LLC", "url": "https://neuri.tech/"}
BASE = {"es": "sigue-disponible/newsroom/", "en": "en/still-available/newsroom/"}
E = html.escape

# ---------------------------------------------------------------------------------------------
# Fuentes (consultadas el 17-dic-2026):
#  ManyChat  help.manychat.com/hc/en-us/articles/25800228332572 (plan Pro): US$39 mes a mes o US$29 al mes
#            pagando el año; hasta 2,500 contactos activos; hasta 3 canales; IA incluida; 2 lugares de bandeja,
#            US$25 por lugar extra (máx. 3); contacto extra US$0.05 (mensual) o US$0.038 (anual).
#            manychat.com/blog/manychat-pricing-is-changing: planes Free, Essential, Pro, Business, Advanced;
#            cobro por plan + contactos activos del mes (se reinician cada mes, aun en planes anuales); ejemplo
#            Essential US$17 con 250 contactos y US$0.10 por contacto extra; tope de excedente configurable;
#            pagar el año ahorra «hasta 30 %».
#            help.manychat.com/hc/en-us/articles/17961702404892 (TikTok): «Comment-to-Message Triggers» en
#            «coming soon».
#  WhatsApp  (18-dic-2026) whatsappbusiness.com/es-la/…/automation-101-whatsapp-business-app: bienvenida automática a
#            clientes nuevos; Herramientas > Mensaje de bienvenida. faq.whatsapp.com/2565868990219715: ausencia siempre,
#            horario personalizado o fuera del horario (pide horario en el perfil); se elige quién lo recibe.
#            faq.whatsapp.com/1791149784551042: hasta 50 respuestas rápidas, con «/».
#  neuri.bots /sigue-disponible/ y /sigue-disponible/vs-manychat/ (17-dic-2026): Básico US$49, Pro US$69, precio
#            fijo sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta); Instagram,
#            Messenger, WhatsApp y comentarios de TikTok; DMs de TikTok y SMS pronto; contesta desde tu hoja;
#            listo en unos 15 min; se arma con el formulario o con tu propia IA; 7 días gratis, cobro el día 8.
#            /sigue-disponible/citas/ (19-dic-2026, versión desplegada 434c426): ofrece 3 horarios, lista de espera,
#            cambios por chat, anticipo con tu link, aviso por correo; recordatorios dentro de las 24 h de Meta; agenda
#            y recordatorios en Pro.
#  Claude    (20-dic-2026) support.claude.com/en/articles/11175166: conectores propios en Free, Pro, Max, Team y Enterprise;
#            Free, uno solo; página de conectores > Add > Add custom connector; avisa conectar solo servidores de confianza.
#  neuri.bots (20-dic-2026) /sigue-disponible/ y sd.neuri.tech/ia: se arma con Claude o ChatGPT (ChatGPT: solo desde la
#            computadora y según el plan); correo y código de 6 dígitos; nada se prende sin el sí del dueño.
#            La ayuda de OpenAI no se pudo abrir: no se cita ningún dato de sus planes.
#  neuri.bots (21-dic-2026) sigue-disponible/index.html de main 9db9eb0 (WebFetch sin permiso en esa corrida): «¿Cómo apartas
#            una pieza? Tu asistente se lo dice a quien pida que le apartes algo. Si lo dejas vacío, aparta 24 horas.»;
#            Básico «Contesta y aparta», etiqueta a tus compradores (apartó…); US$49 y US$69, precio fijo.
#  neuri.bots (22-dic-2026) sigue-disponible/index.html de main 52a9935 (WebFetch sin permiso en esta corrida): tipo de
#            negocio «Ropa o boutique» / «Tienda de ropa: Tallas, apartados, envíos»; contesta con la información de tu hoja y
#            revisa cada precio contra tu hoja; lo que no sabe te lo pasa; Instagram, Messenger y WhatsApp; Básico US$49, precio fijo.
#  neuri.bots (23-dic-2026) sigue-disponible/index.html y sigue-disponible/comida/ de main 3d8f9ec (WebFetch sin permiso en
#            esta corrida): Instagram, Messenger y WhatsApp; contesta con tus precios y tu horario; lo difícil te llega a ti; lo
#            pausas con un toque; español e inglés; Básico US$49 precio fijo, no cobra por mensaje.
#  neuri.bots (24-dic-2026) sigue-disponible/index.html y sigue-disponible/creadores/ (y EN) de main 47dce3c (WebFetch sin
#            permiso en esta corrida): comentan una palabra y les llega tu link por DM; bandeja de marcas con media kit; gracias
#            por mención; contactos en tu hoja; reporte semanal; cuenta profesional; conexión oficial de Meta; mismos planes,
#            Básico US$49, precio fijo, no cobra por mensaje; avisa que es un asistente automático.
#  neuri.bots (25-dic-2026) sigue-disponible/index.html y en/still-available/index.html de main 5fd378d (WebFetch sin permiso
#            en esta corrida): tipo «Bazar o segunda mano» / «Resale or thrift»; contesta Instagram, Messenger y WhatsApp con tu
#            hoja y revisa cada precio contra ella; aparta 24 h si no pones reglas; el regateo te llega a ti; los mensajes de
#            Marketplace de tu perfil personal no se pueden conectar; español e inglés; pausa con un toque; Básico US$49 precio fijo.
#  neuri.bots (26-dic-2026) sigue-disponible/index.html y en/still-available/index.html de main bfe4b00 (WebFetch sin permiso
#            en esta corrida): contesta en Instagram, Messenger y WhatsApp con tus precios; revisa cada precio contra tu hoja; si
#            el precio no está o no sabe, te pasa la plática y avisa al cliente; regateo a ti; español e inglés; pausa con un
#            toque; Básico US$49 y Pro US$69, precio fijo sin cobro por contacto ni por mensaje, hasta 1,000 mensajes al día.
#  neuri.bots (27-dic-2026) sigue-disponible/index.html y en/still-available/index.html de main 56c76fd (WebFetch sin permiso
#            en esta corrida): Básico contesta si sigue, precio, entrega y pagos + «Tus 5 preguntas frecuentes»; revisa cada
#            precio contra tu hoja; lo que no sabe te lo pasa y avisa al cliente; Instagram, Messenger y WhatsApp; español e
#            inglés; pausa con un toque; Básico US$49 y Pro US$69, precio fijo, sin cobro por contacto ni mensaje, hasta 1,000/día.
#  neuri.bots (28-dic-2026) sigue-disponible/index.html y en/still-available/index.html de main f0489df (WebFetch sin permiso
#            en esta corrida): revisa cada precio contra tu hoja; si el precio no está o no sabe, te pasa la conversación y avisa
#            al cliente; «Es una IA y se puede equivocar, por eso ves cada plática en Mi asistente y puedes pausarlo»; regateo te
#            llega aparte; conexión oficial de Meta; avisa que es un asistente automático; demo con tu tipo de negocio; Básico
#            US$49 y Pro US$69, precio fijo, sin cobro por contacto ni mensaje, hasta 1,000/día.
#  neuri.bots (29-dic-2026) sigue-disponible/index.html, en/still-available/index.html y calculadora-dms/ de main 41538c3 (WebFetch
#            sin permiso en esta corrida): contesta en segundos, día y noche; Instagram, Facebook, WhatsApp y comentarios de TikTok;
#            SMS pronto; con tus precios; lo que necesita tu decisión te llega; pausa con un toque en Mi asistente; conexión oficial
#            de Meta; español e inglés; Básico US$49 y Pro US$69, sin cobro por contacto ni mensaje, hasta 1,000/día; 7 días, cobro día 8.
#  neuri.bots (30-dic-2026) sigue-disponible/index.html y en/still-available/index.html de main 25a870d (WebFetch sin permiso
#            en esta corrida): «Contestamos a tus clientes en español y en inglés»; «Neuri les contesta en el idioma en que te
#            escriben, con tus precios y tu horario, y lo difícil te lo pasa a ti»; Instagram, Messenger, WhatsApp y comentarios de
#            TikTok; conexión oficial de Meta; listo en unos 15 min; pausa con un toque; Básico US$49 y Pro US$69, precio fijo, sin
#            cobro por contacto ni mensaje, hasta 1,000/día.
#  neuri.bots (31-dic-2026) sigue-disponible/index.html y en/still-available/index.html de main 5096202 (WebFetch sin permiso
#            en esta corrida): «Tu hoja de productos y precios, tu horario, dónde entregas y cómo cobras. Neuri revisa al instante y
#            te dice si falta algo. Hazlo en el formulario o conversando con tu IA»; «Usa esta hoja de Google como mi catálogo»;
#            antes de mandar un precio lo revisa contra tu hoja; si no está o no sabe, te pasa la conversación y avisa al cliente;
#            «Lo armas en minutos»; Instagram, Messenger, WhatsApp y comentarios de TikTok; pausa con un toque; Básico US$49 y Pro
#            US$69, precio fijo, sin cobro por contacto ni mensaje, hasta 1,000/día.
#  neuri.bots (1-ene-2027) sigue-disponible/index.html y en/still-available/index.html de main 00faba0 (WebFetch sin permiso
#            en esta corrida): contesta en Instagram y en el Messenger de tu página de Facebook con la información de tu hoja;
#            «Si solo vendes en Marketplace con tu perfil personal, la de Facebook te puede bastar»; para empezar: tu Instagram o
#            tu página de Facebook y una hoja; conexión oficial de Meta, sin apps raras ni contraseñas; avisa que es un asistente
#            automático; revisa cada precio contra tu hoja; lo que no sabe te lo pasa; pausa con un toque; Básico US$49 y Pro US$69,
#            precio fijo, sin cobro por contacto ni mensaje, hasta 1,000/día.
# ---------------------------------------------------------------------------------------------

F_MC_PRO = ("https://help.manychat.com/hc/en-us/articles/25800228332572", "ManyChat Help Center — plan Pro")
F_MC_PLANES = ("https://manychat.com/pricing", "ManyChat — pricing")
F_MC_BLOG = ("https://manychat.com/blog/manychat-pricing-is-changing/", "ManyChat Blog — Manychat pricing is changing")
F_MC_TT = ("https://help.manychat.com/hc/en-us/articles/17961702404892-Use-cases-and-strategies-for-TikTok-automations-on-Manychat",
           "ManyChat Help Center — TikTok automations")
F_WA_AUTO = ("https://whatsappbusiness.com/es-la/resources/resource-library/automation-101-whatsapp-business-app/",
             "WhatsApp Business — guía de automatización de la app")
F_WA_AUSENCIA = ("https://faq.whatsapp.com/2565868990219715/?cms_platform=android", "WhatsApp Help Center — away messages")
F_WA_RAPIDAS = ("https://faq.whatsapp.com/1791149784551042/?cms_platform=android", "WhatsApp Help Center — quick replies")
F_CL_CON = ("https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp", "Claude Help Center — custom connectors")
# Un link a la app lleva el idioma de la página (scripts/links-idioma-test.mjs): fuente por idioma.
F_NB_IA = {"es": ("https://sd.neuri.tech/ia?lang=es", "neuri.bots — conectar con Claude o ChatGPT"),
           "en": ("https://sd.neuri.tech/ia?lang=en", "neuri.bots — connect with Claude or ChatGPT")}
F_NB_CR = {"es": ("https://neuri.tech/sigue-disponible/creadores/", "neuri.bots — para creadores"),
           "en": ("https://neuri.tech/en/still-available/creators/", "neuri.bots — for creators")}
F_NB = {"es": ("https://neuri.tech/sigue-disponible/", "neuri.bots — precios y canales"),
        "en": ("https://neuri.tech/en/still-available/", "neuri.bots — pricing and channels")}

def fuentes_de(a, lang):
    """Fuentes del artículo; una fuente puede ser {idioma: (url, nombre)}."""
    return [f[lang] if isinstance(f, dict) else f for f in a["fuentes"]]


CTA = {"es": ('<aside class="nr-cta"><p><b>Pruébalo 7 días.</b> Se cobra el día 8; si cancelas antes, no pagas.</p>'
              '<p><a class="nr-btn" href="/sigue-disponible/#alta">Quiero mi asistente</a> '
              '<a href="/sigue-disponible/#como-funciona">Ver cómo funciona</a></p></aside>'),
       "en": ('<aside class="nr-cta"><p><b>Try it for 7 days.</b> You are charged on day 8; cancel before and you pay nothing.</p>'
              '<p><a class="nr-btn" href="/en/still-available/#signup">Get my assistant</a> '
              '<a href="/en/still-available/#como-funciona">See how it works</a></p></aside>')}

# ── Artículos ─────────────────────────────────────────────────────────────────────────────────
# Artículos, el más nuevo PRIMERO (el primero sale grande en el índice). Cada uno lleva "iso" (fecha de
# publicación AAAA-MM-DD); los tres primeros salieron el 17-dic-2026.
ART = [
 {"id": "messenger", "iso": "2027-01-01", "reel": "messenger",
  "slug": {"es": "mensajes-pagina-facebook/", "en": "facebook-page-messages/"},
  "tema": {"es": "Vender por DM", "en": "Selling by DM"},
  "min": 4,
  "about": ["Facebook Messenger", "Facebook Pages", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "Mensajes de tu página de Facebook: cómo contestarlos rápido sin vivir pegado a Messenger",
   "seo": "Contestar los mensajes de tu página de Facebook",
   "desc": "Cómo contestar los mensajes de la página de Facebook de tu negocio: página o perfil personal, 6 respuestas para copiar en Messenger y qué conviene automatizar.",
   "lead": "Publicaste en tu página, alguien preguntó «¿cuánto?» por Messenger y lo viste tres días después, entre avisos de Instagram y WhatsApp. Para entonces, quizá ya le había comprado a otro.",
   "body": """
<p>Esta guía es para negocios en EE. UU. que tienen una página de Facebook y reciben preguntas por Messenger. Los precios y las conversaciones de los ejemplos son inventados.</p>
<h2>Por qué los mensajes de tu página se quedan sin contestar</h2>
<p>Casi nadie se olvida de Messenger a propósito. Pasa que los mensajes de la página llegan a una bandeja distinta a la de tu perfil, se mezclan con Instagram y WhatsApp, y muchos preguntan lo mismo: si sigue, cuánto cuesta, dónde entregas y cómo te pagan. Cuando contestas todo a mano, lo que llegó de noche o en un día ocupado se queda para después.</p>
<p>Y quien pregunta por Messenger casi siempre está comparando. Si tardas, le compra a quien contestó primero (hablamos de eso en <a href="/sigue-disponible/newsroom/contestar-dms-rapido/">cuánto tardas en contestar un DM</a>).</p>
<h2>Página o perfil personal: la diferencia que importa</h2>
<p>No es lo mismo el Messenger de tu página de negocio que el de tu perfil personal. Si solo vendes en Marketplace con tu perfil personal, Facebook ya trae una respuesta automática a «¿sigue disponible?» dentro de Marketplace, y esa te puede bastar. Si tienes una página de negocio, ahí te escriben por tus posts, tus anuncios y el botón de mensaje, y esos mensajes son los que vale la pena contestar bien y rápido.</p>
<h2>6 respuestas para copiar en Messenger</h2>
<p>Ejemplo con números inventados. Cambia los datos por los tuyos:</p>
<ol>
<li><b>Si sigue:</b> «Sí, sigue disponible. Son $60. ¿Te lo aparto?»</li>
<li><b>Precio:</b> «Cuesta $60 y la entrega en el centro es gratis. ¿Lo quieres hoy o mañana?»</li>
<li><b>Entrega:</b> «Entrego en el centro de martes a sábado, o lo mando por $8. ¿Qué te queda mejor?»</li>
<li><b>Pagos:</b> «Acepto Zelle y efectivo. Te mando los datos cuando me digas cuál prefieres.»</li>
<li><b>Fuera de horario:</b> «Ya cerramos. Abrimos mañana a las 10 am. Déjame tu pregunta y te contesto temprano.»</li>
<li><b>Lo que no sabes de memoria:</b> «Déjame revisarlo y te contesto hoy antes de las 6.»</li>
</ol>
<p>Fíjate que cada respuesta termina con una pregunta fácil de contestar. Así la plática sigue y no se enfría.</p>
<h2>Un caso: el mismo mensaje, dos noches</h2>
<p>Ejemplo de conversación: a las 9:40 pm alguien escribe a tu página «hola, sigue el ropero blanco? cuánto y dónde lo entregas?». Si contestas al día siguiente, a veces ya compró en otro lado. Si la respuesta llega en segundos, con el precio de tu hoja y tu zona de entrega, esa persona aparta esa misma noche y tú solo confirmas en la mañana.</p>
<h2>Qué sí conviene automatizar</h2>
<p>Lo que se repite y tiene una respuesta fija: si sigue, el precio, la entrega, los pagos y el horario. Lo que pide tu criterio, como un regateo, un cambio o una queja, es mejor que te llegue a ti (aquí tienes <a href="/sigue-disponible/newsroom/precio-por-dm/">cómo contestar cuando te piden precio por DM</a>). Antes de prender cualquier respuesta automática, lee las normas oficiales de Meta para mensajes de negocios y avisa a tus clientes que hablan con un asistente.</p>
<h2>Cómo lo resuelve neuri.bots</h2>
<p><a href="/sigue-disponible/">neuri.bots</a> contesta en el Messenger de tu página de Facebook, y también en Instagram, en WhatsApp y en los comentarios de TikTok, con la información de tu hoja: precios, entregas, apartados y formas de pago. Usa la conexión oficial de Meta, sin apps raras ni contraseñas compartidas, y siempre le avisa al comprador que habla con un asistente automático.</p>
<p>Antes de mandar un precio, lo revisa contra tu hoja. Si el precio no está o le preguntan algo que no sabe, te pasa la conversación y le avisa al cliente que tú le contestas. Contesta en español o en inglés, según como le escriban, y lo pausas con un toque cuando quieras.</p>
<p>Para empezar solo necesitas tu página de Facebook o tu cuenta de Instagram y una hoja con tus piezas, precios, entregas y formas de pago. El Básico cuesta US$49 al mes y el Pro US$69, precio fijo, sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta).</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Abre la bandeja de tu página y contesta lo que quedó pendiente.</li>
<li>Copia las 6 respuestas en tus notas, con tus precios reales.</li>
<li>Apunta las 5 preguntas que más te llegan por Messenger esta semana.</li>
</ol>
"""},
  "en": {
   "title": "Facebook Page messages: how to answer them fast without living in Messenger",
   "seo": "How to answer your Facebook Page messages",
   "desc": "How to answer the messages on your business Facebook Page: Page vs. personal profile, 6 Messenger replies you can copy, and what is worth automating.",
   "lead": "You posted on your Page, someone asked “how much?” on Messenger, and you saw it three days later, buried under Instagram and WhatsApp alerts. By then, they may have bought from someone else.",
   "body": """
<p>This guide is for small businesses in the US that have a Facebook Page and get questions on Messenger. Prices and conversations in the examples are made up.</p>
<h2>Why Page messages slip through</h2>
<p>Nobody ignores Messenger on purpose. Page messages land in a different inbox than your personal one, they pile up next to Instagram and WhatsApp, and most of them ask the same things: is it still available, how much, where's pickup, how do I pay. When you answer everything by hand, whatever came in late at night or on a busy day waits.</p>
<p>And people who ask on Messenger are usually shopping around. If you're slow, they buy from whoever answered first (more on that in <a href="/en/still-available/newsroom/how-fast-to-answer-dms/">how fast you should answer DMs</a>).</p>
<h2>Page or personal profile: the difference that matters</h2>
<p>Your business Page's Messenger isn't the same as your personal profile's. If you only sell on Marketplace from your personal profile, Facebook already has an auto-reply for “is this still available?” inside Marketplace, and that may be all you need. If you have a business Page, that's where people reach you from your posts, your ads and the message button, and those are the messages worth answering well and fast.</p>
<h2>6 Messenger replies you can copy</h2>
<p>Example with made-up numbers. Swap in your own details:</p>
<ol>
<li><b>Still available:</b> “Yes, it's still available. It's $60. Want me to hold it for you?”</li>
<li><b>Price:</b> “It's $60, and pickup downtown is free. Do you want it today or tomorrow?”</li>
<li><b>Delivery:</b> “I do pickup downtown Tuesday to Saturday, or I can ship it for $8. Which works better?”</li>
<li><b>Payment:</b> “I take Zelle and cash. I'll send you the details once you pick one.”</li>
<li><b>After hours:</b> “We're closed for the day. We open tomorrow at 10 am. Leave your question and I'll get back to you first thing.”</li>
<li><b>When you need to check:</b> “Let me check and I'll get back to you today before 6.”</li>
</ol>
<p>Notice every reply ends with an easy question. That keeps the chat going instead of going cold.</p>
<h2>One message, two different nights</h2>
<p>Example conversation: at 9:40 pm someone messages your Page, “hi, is the white dresser still available? how much and where do you deliver?” If you answer the next day, sometimes they've already bought elsewhere. If the answer comes in seconds, with the price from your sheet and your delivery area, they put it on hold that same night and you just confirm in the morning.</p>
<h2>What's worth automating</h2>
<p>Anything that repeats and has a fixed answer: availability, price, delivery, payment and hours. Anything that needs your judgment, like haggling, an exchange or a complaint, is better sent to you (here's <a href="/en/still-available/newsroom/price-by-dm/">how to answer when people ask for the price by DM</a>). Before you turn on any auto-reply, read Meta's official rules for business messaging and let customers know they're talking to an assistant.</p>
<h2>How neuri.bots handles it</h2>
<p><a href="/en/still-available/">neuri.bots</a> answers your Facebook Page's Messenger, plus Instagram, WhatsApp and TikTok comments, using the info in your sheet: prices, delivery, holds and payment options. It uses Meta's official connection, with no shady apps or shared passwords, and it always tells buyers they're talking to an automated assistant.</p>
<p>Before it sends a price, it checks it against your sheet. If a price isn't there, or someone asks something it doesn't know, it passes you the conversation and lets the customer know you'll reply. It answers in English or Spanish, depending on how people write, and you pause it with one tap anytime.</p>
<p>To get started you only need your Facebook Page or Instagram account and a sheet with your items, prices, delivery and payment options. Basic is US$49 a month and Pro is US$69, flat price, with no per-contact or per-message fees (up to 1,000 messages a day per account).</p>
<h2>Start today</h2>
<ol>
<li>Open your Page inbox and clear what's waiting.</li>
<li>Save the 6 replies in your notes, with your real prices.</li>
<li>Write down the 5 questions you get most on Messenger this week.</li>
</ol>
"""}},
 {"id": "hoja", "iso": "2026-12-31", "reel": "hoja",
  "slug": {"es": "catalogo-hoja-google/", "en": "google-sheet-catalog/"},
  "tema": {"es": "Cómo funciona", "en": "How it works"},
  "min": 4,
  "about": ["Google Sheets", "Instagram", "WhatsApp", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "Tu catálogo en una hoja de Google: cómo armarlo para contestar DMs rápido y sin errores",
   "seo": "Catálogo en hoja de Google para tus DMs",
   "desc": "Cómo armar un catálogo en una hoja de Google para vender por Instagram y WhatsApp: qué columnas poner, 6 errores comunes y cómo lo usa tu asistente de DMs.",
   "lead": "«¿Cuánto el vestido azul?» Buscas la foto, tratas de recordar si ya se vendió y adivinas el precio que pusiste hace dos semanas. Una hoja bien armada te ahorra esa búsqueda cada vez que alguien te escribe.",
   "body": """
<p>Esta guía es para negocios en EE. UU. que venden por Instagram, Facebook o WhatsApp y quieren tener sus productos y precios en un solo lugar. Los productos y precios de los ejemplos son inventados.</p>
<h2>Por qué una hoja y no tu memoria</h2>
<p>Casi todos los DMs preguntan lo mismo: si sigue, cuánto cuesta, en qué talla o sabor, y cómo te pagan. Si esa información vive en tu cabeza, en fotos viejas y en notas sueltas, cada respuesta te toma minutos. Si vive en una hoja, la encuentras en segundos, y cualquier persona que te ayude contesta lo mismo que tú.</p>
<p>Una hoja de Google sirve porque es gratis, la abres desde el celular y la puedes compartir. No necesitas fórmulas: solo filas y columnas.</p>
<h2>Las columnas que sí necesitas</h2>
<p>Una fila por producto o servicio. Ejemplo con números inventados:</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Columna</th><th scope="col">Qué va</th><th scope="col">Ejemplo</th></tr></thead>
<tbody>
<tr><td>Producto</td><td>El nombre como lo diría tu cliente</td><td>Vestido azul de flores</td></tr>
<tr><td>Precio</td><td>Solo el número</td><td>$45</td></tr>
<tr><td>Variantes</td><td>Talla, color, sabor o tamaño</td><td>S, M y L</td></tr>
<tr><td>Disponible</td><td>Sí, no o apartado</td><td>Sí</td></tr>
<tr><td>Entrega</td><td>Envío, recoger o las dos, con su costo</td><td>Envío $8 o recoger en el centro</td></tr>
<tr><td>Notas</td><td>Medidas, material o lo que siempre te preguntan</td><td>Largo 110 cm, algodón</td></tr>
</tbody></table></div>
<p>Aparte de los productos, ten escritos tu horario, dónde entregas y cómo cobras. Son las otras preguntas que más llegan.</p>
<h2>6 errores que hacen que contestes mal</h2>
<ol>
<li><b>«Precio por DM» en la columna de precio.</b> Si el precio no está escrito, nadie puede contestarlo rápido, ni tú. Escribe el número.</li>
<li><b>Dos precios en una celda.</b> Si la talla L cuesta más, ponla en su propia fila con su precio.</li>
<li><b>Lo vendido sigue diciendo «sí».</b> Márcalo el mismo día. Es lo que evita prometer algo que ya no tienes.</li>
<li><b>Nombres que solo entiendes tú.</b> «Mod-114» no le dice nada a tu cliente. «Vestido azul de flores» sí.</li>
<li><b>Precios viejos.</b> Si subiste un precio en tu post, súbelo en la hoja el mismo día. Que digan lo mismo.</li>
<li><b>«A tratar».</b> Si te gusta negociar, escribe el precio que publicas y deja el regateo para ti. Tenemos una guía de <a href="/sigue-disponible/newsroom/como-responder-regateo/">qué contestar cuando te regatean</a>.</li>
</ol>
<h2>Un caso: la misma pregunta, dos hojas</h2>
<p>Ejemplo de conversación: a las 10:15 pm alguien escribe «¿tienes el vestido azul en M y cuánto con envío?». Con una hoja que dice «Vestido azul de flores · $45 · S, M y L · Sí · envío $8», la respuesta sale completa: sí hay en M, son $45 más $8 de envío, ¿te lo aparto? Con una hoja que dice «vestido azul · precio por DM», la respuesta se queda para mañana, y para mañana quizá ya compró en otro lado.</p>
<h2>Cómo lo usa neuri.bots</h2>
<p><a href="/sigue-disponible/">neuri.bots</a> contesta tus mensajes de Instagram, del Messenger de tu página y de WhatsApp, y también comentarios de TikTok, con la información de tu hoja. Al darte de alta le das tu hoja, tu horario, dónde entregas y cómo cobras, y Neuri la revisa al instante y te dice si falta algo. Lo haces en el formulario o con tu propia IA, con una frase como «usa esta hoja de Google como mi catálogo».</p>
<p>Antes de mandar un precio, lo revisa contra tu hoja. Si el precio no está o le preguntan algo que no sabe, te pasa la conversación y le avisa al cliente. Por eso una hoja al día importa tanto: tu asistente contesta con lo que diga ahí (más sobre esto en <a href="/sigue-disponible/newsroom/bot-precio-equivocado/">qué pasa si un bot da un precio equivocado</a>).</p>
<p>Lo armas en minutos y lo pausas con un toque. El Básico cuesta US$49 al mes y el Pro US$69, precio fijo, sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta).</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Abre una hoja nueva y escribe las 6 columnas.</li>
<li>Llena primero tus 10 productos más preguntados.</li>
<li>Cada noche, marca lo que se vendió y lo que apartaste.</li>
</ol>
"""},
  "en": {
   "title": "Your catalog in a Google Sheet: how to set it up so DM replies are fast and prices are right",
   "seo": "Google Sheet catalog for your DMs",
   "desc": "How to build a simple Google Sheet catalog for selling on Instagram and WhatsApp: the columns to include, 6 common mistakes, and how a DM assistant uses it.",
   "lead": "“How much is the blue dress?” You scroll for the photo, try to remember if it sold, and guess the price you posted two weeks ago. A well-built sheet saves you that search every time someone messages you.",
   "body": """
<p>This guide is for small businesses in the US that sell on Instagram, Facebook or WhatsApp and want their products and prices in one place. Products and prices in the examples are made up.</p>
<h2>Why a sheet beats your memory</h2>
<p>Most DMs ask the same few things: is it still available, how much, what sizes or flavors, and how can I pay. When that lives in your head, old photos and scattered notes, every reply takes minutes. When it lives in a sheet, you find it in seconds, and anyone helping you gives the same answer you would.</p>
<p>A Google Sheet works because it's free, opens on your phone and is easy to share. No formulas needed. Just rows and columns.</p>
<h2>The columns you actually need</h2>
<p>One row per product or service. Example with made-up numbers:</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Column</th><th scope="col">What goes in it</th><th scope="col">Example</th></tr></thead>
<tbody>
<tr><td>Product</td><td>The name your customer would use</td><td>Blue floral dress</td></tr>
<tr><td>Price</td><td>Just the number</td><td>$45</td></tr>
<tr><td>Options</td><td>Size, color, flavor or size of order</td><td>S, M and L</td></tr>
<tr><td>Available</td><td>Yes, no or on hold</td><td>Yes</td></tr>
<tr><td>Delivery</td><td>Shipping, pickup or both, with the cost</td><td>$8 shipping or pickup downtown</td></tr>
<tr><td>Notes</td><td>Measurements, material, or whatever people always ask</td><td>43 in long, cotton</td></tr>
</tbody></table></div>
<p>Besides your products, keep your hours, where you deliver and how you get paid written down. Those are the other questions that come in all day.</p>
<h2>6 mistakes that lead to wrong replies</h2>
<ol>
<li><b>“DM for price” in the price column.</b> If the price isn't written down, nobody can answer fast, including you. Write the number.</li>
<li><b>Two prices in one cell.</b> If the large costs more, give it its own row and price.</li>
<li><b>Sold items still say “yes.”</b> Update it the same day. That's what keeps you from promising something you no longer have.</li>
<li><b>Names only you understand.</b> “Style-114” means nothing to a buyer. “Blue floral dress” does.</li>
<li><b>Old prices.</b> If you raised a price in your post, change it in the sheet the same day. They should always match.</li>
<li><b>“Negotiable.”</b> If you like to haggle, write the price you post and keep the haggling for yourself. Here's our guide on <a href="/en/still-available/newsroom/how-to-answer-lowball-offers/">answering lowball offers</a>.</li>
</ol>
<h2>One question, two sheets</h2>
<p>Example conversation: at 10:15 pm someone writes “do you have the blue dress in M, and how much with shipping?” If your sheet says “Blue floral dress · $45 · S, M and L · Yes · $8 shipping,” the full answer is right there: yes, M is available, it's $45 plus $8 shipping, want me to hold it? If it says “blue dress · DM for price,” the reply waits until morning, and by then they may have bought somewhere else.</p>
<h2>How neuri.bots uses it</h2>
<p><a href="/en/still-available/">neuri.bots</a> answers your Instagram messages, your Page's Messenger and your WhatsApp, plus TikTok comments, using the info in your sheet. When you sign up you give it your sheet, your hours, pickup or delivery and payment options, and Neuri checks it instantly and tells you if anything is missing. Use the form, or your own AI with something like “use this Google Sheet as my catalog.”</p>
<p>Before it sends a price, it checks it against your sheet. If a price isn't there, or a buyer asks something it doesn't know, it passes you the conversation and lets the customer know. That's why an up-to-date sheet matters so much: your assistant answers with what it says (more on that in <a href="/en/still-available/newsroom/chatbot-wrong-price/">what happens if a bot quotes the wrong price</a>).</p>
<p>You set it up in minutes and pause it with one tap. Basic is US$49 a month and Pro is US$69, flat price, with no per-contact or per-message fees (up to 1,000 messages a day per account).</p>
<h2>Start today</h2>
<ol>
<li>Open a new sheet and add the 6 columns.</li>
<li>Fill in your 10 most-asked-about products first.</li>
<li>Every night, mark what sold and what's on hold.</li>
</ol>
"""}},
 {"id": "idiomas", "iso": "2026-12-30", "reel": "idiomas",
  "slug": {"es": "contestar-dms-espanol-ingles/", "en": "answer-dms-spanish-english/"},
  "tema": {"es": "Cómo funciona", "en": "How it works"},
  "min": 4,
  "about": ["Instagram", "WhatsApp", "Facebook Messenger", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "Clientes que te escriben en inglés y en español: cómo contestar tus DMs en los dos idiomas",
   "seo": "Contestar DMs en español y en inglés",
   "desc": "Qué hacer cuando tus clientes te escriben en inglés, en español o en los dos: 6 reglas, respuestas para copiar en ambos idiomas y qué hacer con el spanglish.",
   "lead": "«Hi! Do you have this in size M?» Llega a las 9 pm. Piensas la respuesta en español, la pasas por el traductor, la corriges y la mandas veinte minutos después. A veces, para entonces, ya le compró a otro.",
   "body": """
<p>Esta guía es para negocios hispanos en EE. UU. que venden por Instagram, Facebook o WhatsApp y atienden clientes en los dos idiomas. Los nombres, precios y mensajes son ejemplos inventados.</p>
<h2>Por qué te pasa tan seguido</h2>
<p>Tu clientela de siempre te escribe en español. La gente nueva que te encuentra en Instagram o en una búsqueda muchas veces te escribe en inglés. Y hay quien mezcla los dos en el mismo mensaje: «Hola, is this still available?». Las tres cosas son normales y las tres son ventas.</p>
<p>El problema no es el idioma. Es el tiempo: cada mensaje en el idioma que menos usas te toma más, y un DM contestado tarde suele perder la venta (lo explicamos en <a href="/sigue-disponible/newsroom/contestar-dms-rapido/">cuánto tardas en contestar un DM</a>).</p>
<h2>6 reglas para contestar en dos idiomas</h2>
<ol>
<li><b>Contesta en el idioma en que te escriben.</b> Si te escriben en inglés, contesta en inglés, aunque sea sencillo. Al cliente le importa entender el precio, no que suene perfecto.</li>
<li><b>Si mezcla, sigue su pregunta.</b> «Hola, how much is it?» lleva la pregunta en inglés: contesta en inglés. Si de verdad no sabes, contesta corto en los dos.</li>
<li><b>Escribe tus respuestas fijas una vez, en los dos idiomas.</b> Si sigue, precio, envío, pagos, apartado y horario. Tenlas en una nota para copiar y pegar.</li>
<li><b>Un solo precio, una sola hoja.</b> Que el precio y el horario sean iguales en las dos versiones. Si cambias uno, cambia el otro el mismo día.</li>
<li><b>Frases cortas, sin modismos.</b> «Sí hay, son $40» se traduce fácil. «Está bien padre y te sale baratísimo» no.</li>
<li><b>Si no entendiste algo, pregunta.</b> Talla, fecha o dirección: mejor una pregunta corta que adivinar y mandar lo equivocado.</li>
</ol>
<h2>Respuestas para copiar en los dos idiomas</h2>
<p>Cambia los precios y datos por los tuyos.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Te preguntan</th><th scope="col">En español</th><th scope="col">En inglés</th></tr></thead>
<tbody>
<tr><td>Si sigue</td><td>Sí, sigue. Son $40. ¿Te lo aparto?</td><td>Yes, it's available. It's $40. Want me to hold it?</td></tr>
<tr><td>Envío</td><td>Envío en 2 días o entrego en el centro.</td><td>It ships in 2 days, or you can pick it up downtown.</td></tr>
<tr><td>Pagos</td><td>Acepto Zelle y efectivo.</td><td>I take Zelle and cash.</td></tr>
<tr><td>Horario</td><td>Abrimos de martes a sábado, de 10 a 7.</td><td>We're open Tuesday to Saturday, 10 to 7.</td></tr>
</tbody></table></div>
<p>¿Quieres la lista completa de preguntas que más se repiten? Está en <a href="/sigue-disponible/newsroom/preguntas-que-se-repiten-dm/">las 8 preguntas que te repiten por DM</a>.</p>
<h2>Un ejemplo de una noche normal</h2>
<p>Ejemplo de conversación: a las 8:42 pm alguien pregunta «¿Tienen tamales de elote hoy?». Cinco minutos después otra persona escribe «Do you do catering for 30 people on Saturday?». La primera se contesta sola: hay, cuánto cuestan y hasta qué hora abren. La segunda necesita una cotización, así que lo justo es decirle que se la pasas a la dueña y que le llega pronto. Dos idiomas, dos respuestas distintas, y ninguna se queda sin contestar.</p>
<h2>Cómo lo hace neuri.bots</h2>
<p><a href="/sigue-disponible/">neuri.bots</a> contesta a cada cliente en el idioma en que te escribe, español o inglés, con los precios y el horario de tu hoja. Funciona en tus mensajes de Instagram, del Messenger de tu página y de WhatsApp, y también en comentarios de TikTok. Lo que necesita tu decisión, como una cotización o un regateo, te llega a ti, y lo pausas con un toque.</p>
<p>Usa la conexión oficial de Meta y queda listo en unos 15 minutos. El Básico cuesta US$49 al mes y el Pro US$69, precio fijo, sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta).</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Cuenta cuántos mensajes en inglés te llegaron esta semana.</li>
<li>Escribe tus 5 respuestas más usadas en español y en inglés, con el mismo precio.</li>
<li>Decide quién contesta a la hora en que tú no puedes, en los dos idiomas.</li>
</ol>
"""},
  "en": {
   "title": "Customers message you in English and Spanish: how to answer your DMs in both languages",
   "seo": "Answer DMs in Spanish and English",
   "desc": "What to do when customers message you in English, Spanish or both: 6 simple rules, replies to copy in both languages, and how to handle Spanglish messages.",
   "lead": "“Hola, is this still available?” Your regulars write in Spanish, new followers write in English, and some mix both in one line. Every one of them is a sale, as long as someone answers in a language they understand.",
   "body": """
<p>This guide is for small businesses in the US that sell on Instagram, Facebook or WhatsApp and get messages in both English and Spanish. Names, prices and messages are made-up examples.</p>
<h2>Why it keeps happening</h2>
<p>If your business grew through word of mouth in a Spanish-speaking community, your regulars probably message you in Spanish. People who find you on Instagram or through a search often write in English. And some switch mid-sentence. All three are normal, and all three are buyers.</p>
<p>The language isn't the real problem. Time is. Every message in the language you use less takes longer to answer, and a late reply often loses the sale (more on that in <a href="/en/still-available/newsroom/how-fast-to-answer-dms/">how fast to answer a DM</a>).</p>
<h2>6 rules for answering in two languages</h2>
<ol>
<li><b>Reply in the language they wrote in.</b> Simple is fine. Buyers care about understanding the price, not perfect grammar.</li>
<li><b>If they mix, follow the question.</b> “Hola, how much is it?” asks in English, so answer in English. If you can't tell, keep it short and answer in both.</li>
<li><b>Write your saved replies once, in both languages.</b> Still available, price, shipping, payment, holds and hours. Keep them in a note to copy and paste.</li>
<li><b>One price, one sheet.</b> Keep prices and hours the same in both versions. Change one, change the other the same day.</li>
<li><b>Short sentences, no slang.</b> “Yes, it's $40” translates cleanly. Local slang often doesn't.</li>
<li><b>If you didn't understand, ask.</b> Size, date or address: one short question beats guessing and sending the wrong thing.</li>
</ol>
<h2>Replies to copy in both languages</h2>
<p>Swap in your own prices and details.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">They ask about</th><th scope="col">In English</th><th scope="col">In Spanish</th></tr></thead>
<tbody>
<tr><td>Still available</td><td>Yes, it's available. It's $40. Want me to hold it?</td><td>Sí, sigue. Son $40. ¿Te lo aparto?</td></tr>
<tr><td>Shipping</td><td>It ships in 2 days, or you can pick it up downtown.</td><td>Envío en 2 días o entrego en el centro.</td></tr>
<tr><td>Payment</td><td>I take Zelle and cash.</td><td>Acepto Zelle y efectivo.</td></tr>
<tr><td>Hours</td><td>We're open Tuesday to Saturday, 10 to 7.</td><td>Abrimos de martes a sábado, de 10 a 7.</td></tr>
</tbody></table></div>
<p>Want the full list of questions buyers repeat? See <a href="/en/still-available/newsroom/repeat-questions-dm/">the 8 questions buyers ask over and over</a>.</p>
<h2>A normal evening, for example</h2>
<p>Example conversation: at 8:42 pm someone asks “¿Tienen tamales de elote hoy?” Five minutes later someone else writes “Do you do catering for 30 people on Saturday?” The first one is easy: yes, here's the price, here's when you close. The second needs a quote, so the fair answer is that you'll pass it to the owner and they'll hear back soon. Two languages, two different replies, and nobody left waiting.</p>
<h2>How neuri.bots handles it</h2>
<p><a href="/en/still-available/">neuri.bots</a> answers each customer in the language they write in, Spanish or English, using the prices and hours in your sheet. It works on your Instagram messages, your Page's Messenger and your WhatsApp, plus TikTok comments. Anything that needs your call, like a quote or haggling, comes to you, and you can pause it with one tap.</p>
<p>It uses Meta's official connection and is ready in about 15 minutes. Basic is US$49 a month and Pro is US$69, flat price, with no per-contact or per-message fees (up to 1,000 messages a day per account).</p>
<h2>Start today</h2>
<ol>
<li>Count how many English messages you got this week.</li>
<li>Write your 5 most-used replies in English and Spanish, with the same price.</li>
<li>Decide who answers, in both languages, during the hours you can't.</li>
</ol>
"""}},
 {"id": "rapido", "iso": "2026-12-29", "reel": "rapido",
  "slug": {"es": "contestar-dms-rapido/", "en": "how-fast-to-answer-dms/"},
  "tema": {"es": "Vender por DM", "en": "Selling by DM"},
  "min": 4,
  "about": ["Instagram", "WhatsApp", "Facebook Messenger", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "¿Cuánto tardas en contestar un DM? Lo que pasa con los mensajes que ves al día siguiente",
   "seo": "¿Qué tan rápido contestar un DM?",
   "desc": "Por qué un DM contestado tarde suele perder la venta, qué tan rápido conviene contestar en Instagram, Facebook y WhatsApp, y 6 formas de lograrlo sin estrés.",
   "lead": "Te escribió a las 10:24 pm: «¿Sigue el ropero blanco?». Lo viste a las 8 de la mañana y le contestaste feliz. Ya no respondió. Muchas veces no es que no le gustó: es que alguien más le contestó primero.",
   "body": """
<p>Esta guía es para quien vende por Instagram, Facebook o WhatsApp y siente que se le van clientes entre un mensaje y otro. Los nombres, precios y mensajes son ejemplos inventados.</p>
<h2>Por qué contestar tarde cuesta ventas</h2>
<p>Quien pregunta por DM casi nunca le escribe a un solo vendedor. Ve tu publicación, ve otras dos parecidas y manda el mismo mensaje a los tres. El primero que contesta con precio y cómo entregar suele quedarse con la venta.</p>
<ul>
<li><b>Las ganas se enfrían.</b> Pregunta con el celular en la mano y la idea fresca. A las ocho horas ya está en otra cosa.</li>
<li><b>Otro contesta antes.</b> No hace falta que sea más barato; basta con que conteste.</li>
<li><b>Tu mensaje se pierde.</b> Cuando por fin contestas, queda abajo de otras veinte pláticas.</li>
</ul>
<h2>¿Qué tan rápido es «rápido»?</h2>
<p>No hay un número oficial. Lo que sí sabes es cuándo te escriben tus clientes: muchas veces de noche, en el descanso del trabajo o el fin de semana, justo cuando tú no estás. Una meta práctica se ve así:</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Cuándo llega</th><th scope="col">Meta práctica</th></tr></thead>
<tbody>
<tr><td>En tu horario</td><td>Contestar en minutos, con precio y cómo entregar en el mismo mensaje.</td></tr>
<tr><td>Mientras atiendes a alguien</td><td>Un primer mensaje que conteste lo básico y diga cuándo sigues tú.</td></tr>
<tr><td>De noche o en domingo</td><td>Que nadie se quede sin respuesta hasta el día siguiente.</td></tr>
</tbody></table></div>
<h2>6 formas de contestar más rápido sin vivir pegado al celular</h2>
<ol>
<li><b>Pon el precio en la publicación.</b> Te ahorras muchos «¿precio?». Si no quieres, ten la respuesta lista (lee <a href="/sigue-disponible/newsroom/precio-por-dm/">cómo contestar «¿precio?» por DM</a>).</li>
<li><b>Escribe tus respuestas una sola vez.</b> Las preguntas se repiten: si sigue, precio, envío, pagos, apartado. Tenlas en una nota para copiar y pegar.</li>
<li><b>Contesta todo en un mensaje.</b> «Sí, sigue. Son $40. Entrego en el centro o envío en 2 días. Acepto Zelle.» Evita la plática de diez mensajes.</li>
<li><b>Pon tu horario en el perfil.</b> Quien escribe de noche sabe cuándo esperar respuesta.</li>
<li><b>Revisa en bloques.</b> Tres o cuatro ratos fijos al día rinden más que mirar el celular cada cinco minutos.</li>
<li><b>Deja que algo conteste por ti fuera de horario.</b> Aunque sea para lo básico, y que lo difícil te llegue a ti.</li>
</ol>
<p>Para armar tus respuestas fijas, te sirve <a href="/sigue-disponible/newsroom/preguntas-que-se-repiten-dm/">las 8 preguntas que más te repiten por DM</a>.</p>
<h2>Haz la cuenta</h2>
<p>Ejemplo con números inventados: te llegan 30 mensajes al día y 10 los contestas tarde. Si de esos 10 uno solo te hubiera comprado una pieza de $40, son unos $1,200 al mes que se fueron con otro vendedor. Pon tus propios números en la <a href="/sigue-disponible/calculadora-dms/">calculadora de DMs</a>.</p>
<h2>Cómo lo hace neuri.bots</h2>
<p><a href="/sigue-disponible/">neuri.bots</a> contesta en segundos, de día y de noche, tus mensajes de Instagram, del Messenger de tu página y de WhatsApp, y también comentarios de TikTok. Contesta con los precios y la información de tu hoja, en español y en inglés. Lo que necesita tu decisión, como un regateo, te llega a ti, y lo pausas con un toque en Mi asistente.</p>
<p>Usa la conexión oficial de Meta y le avisa al comprador que habla con un asistente automático. El Básico cuesta US$49 al mes y el Pro US$69, precio fijo, sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta).</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Fíjate a qué horas te llegan más mensajes esta semana.</li>
<li>Escribe tus 5 respuestas que más usas, con precio y entrega en el mismo texto.</li>
<li>Decide quién o qué contesta en las horas en que tú no puedes.</li>
</ol>
"""},
  "en": {
   "title": "How fast should you answer a DM? What happens to the messages you see the next morning",
   "seo": "How fast should you answer a DM?",
   "desc": "Why a late reply to a DM often loses the sale, how fast to answer on Instagram, Facebook and WhatsApp, and 6 ways to get there without living on your phone.",
   "lead": "They messaged at 10:24 pm: “Is the white dresser still there?” You saw it at 8 am and replied right away. No answer. Often it isn't that they changed their mind. Someone else just got back to them first.",
   "body": """
<p>This guide is for anyone selling on Instagram, Facebook or WhatsApp who feels buyers slip away between messages. Names, prices and messages are made-up examples.</p>
<h2>Why late replies cost you sales</h2>
<p>A buyer asking by DM rarely messages just one seller. They see your post, see two similar ones, and send all three the same question. The first to reply with a price and a way to get it usually wins the sale.</p>
<ul>
<li><b>Interest cools off.</b> They ask with the phone in hand and the idea fresh. Eight hours later, they've moved on.</li>
<li><b>Someone else answers first.</b> They don't need to be cheaper. They just need to reply.</li>
<li><b>Your reply gets buried.</b> By the time you answer, you're under twenty other chats.</li>
</ul>
<h2>How fast is “fast”?</h2>
<p>There's no official number. What you do know is when your buyers write: often at night, on a work break or on the weekend, right when you're not around. A practical target looks like this:</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">When it comes in</th><th scope="col">Practical target</th></tr></thead>
<tbody>
<tr><td>During your hours</td><td>Reply within minutes, with price and pickup or shipping in the same message.</td></tr>
<tr><td>While you're with a customer</td><td>A first reply that covers the basics and says when you'll follow up.</td></tr>
<tr><td>At night or on Sunday</td><td>Nobody waits until tomorrow for an answer.</td></tr>
</tbody></table></div>
<h2>6 ways to reply faster without living on your phone</h2>
<ol>
<li><b>Put the price in the post.</b> It cuts out a lot of “how much?” messages. If you'd rather not, keep the answer ready (see <a href="/en/still-available/newsroom/price-by-dm/">how to answer “price?” by DM</a>).</li>
<li><b>Write your answers once.</b> The questions repeat: still available, price, shipping, payment, holds. Keep them in a note to copy and paste.</li>
<li><b>Answer everything in one message.</b> “Yes, it's available. It's $40. Pickup downtown or it ships in 2 days. I take Zelle.” Skip the ten-message back-and-forth.</li>
<li><b>Put your hours in your profile.</b> Late-night buyers know when to expect you.</li>
<li><b>Check in blocks.</b> Three or four set times a day beat glancing at your phone every five minutes.</li>
<li><b>Let something answer for you after hours.</b> Even just the basics, with the tricky ones coming to you.</li>
</ol>
<p>To build your saved answers, start with <a href="/en/still-available/newsroom/repeat-questions-dm/">the 8 questions buyers ask over and over</a>.</p>
<h2>Run the numbers</h2>
<p>Example with made-up numbers: you get 30 messages a day and answer 10 of them late. If just one of those 10 would have bought a $40 item, that's about $1,200 a month going to another seller. Plug in your own numbers in the <a href="/en/still-available/dms-calculator/">DMs calculator</a>.</p>
<h2>How neuri.bots handles it</h2>
<p><a href="/en/still-available/">neuri.bots</a> answers in seconds, day and night, on your Instagram, your Page's Messenger and your WhatsApp, plus TikTok comments. It replies with the prices and info in your sheet, in Spanish and English. Anything that needs your call, like haggling, comes to you, and you pause it with one tap in My assistant.</p>
<p>It uses Meta's official connection and tells buyers they're talking to an automated assistant. Basic is US$49 a month and Pro is US$69, flat price, with no per-contact or per-message fees (up to 1,000 messages a day per account).</p>
<h2>Start today</h2>
<ol>
<li>Notice what times most of your messages come in this week.</li>
<li>Write the 5 answers you use most, with price and delivery in the same text.</li>
<li>Decide who or what answers during the hours you can't.</li>
</ol>
"""}},
 {"id": "errores-bot", "iso": "2026-12-28", "reel": "errores",
  "slug": {"es": "bot-precio-equivocado/", "en": "chatbot-wrong-price/"},
  "tema": {"es": "Cómo funciona", "en": "How it works"},
  "min": 4,
  "about": ["Instagram", "WhatsApp", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "¿Y si el bot le da un precio equivocado a tu cliente? Lo que debe hacer un asistente de DMs",
   "seo": "¿Y si el bot da un precio equivocado?",
   "desc": "Qué puede salir mal cuando un asistente contesta tus DMs, las 5 cosas que debe hacer para no darle a tu cliente un precio equivocado y cómo probarlo antes.",
   "lead": "Son las 11 de la noche y tu asistente le contesta a una clienta que la chamarra cuesta $25. Cuesta $45. Ese miedo frena a muchos dueños antes de prender un bot, y es razonable. También tiene solución.",
   "body": """
<p>Esta guía es para quien vende por Instagram, Facebook o WhatsApp y está pensando en dejar que un asistente conteste por él. Los nombres, precios y mensajes son ejemplos inventados.</p>
<h2>Qué puede salir mal</h2>
<p>Un asistente con inteligencia artificial entiende lo que le escriben aunque venga con faltas o en otro idioma. Eso es lo bueno. Lo delicado es que, si no tiene el dato, puede intentar adivinarlo. Estos son los errores que más cuestan:</p>
<ul>
<li><b>Un precio viejo:</b> subiste la chamarra a $45 y el bot sigue diciendo $25.</li>
<li><b>Un dato inventado:</b> le preguntan si llega mañana a Texas y contesta que sí, sin saberlo.</li>
<li><b>Un descuento que no diste:</b> le piden «lo menos» y el bot baja el precio por su cuenta.</li>
<li><b>Una plática que necesitaba a una persona:</b> una queja, un pedido grande o algo delicado que se queda en respuestas automáticas.</li>
</ul>
<p>Ejemplo con números inventados.</p>
<h2>Las 5 cosas que debe hacer un asistente de DMs</h2>
<p>Antes de prender cualquier herramienta, revisa que haga esto. Si no lo hace, el riesgo lo cargas tú.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Debe…</th><th scope="col">Por qué importa</th></tr></thead>
<tbody>
<tr><td>Contestar desde una sola fuente tuya</td><td>Si tus precios viven en una hoja, cambias un número y el bot lo usa. Nada de precios regados en cinco lugares.</td></tr>
<tr><td>Revisar el precio antes de mandarlo</td><td>Un precio equivocado es el error que más cuesta. Lo ideal es que lo compare contra tu lista antes de contestar.</td></tr>
<tr><td>Decir «no sé» y pasártelo</td><td>Si no tiene el dato, que no adivine: que te pase la plática y le avise al cliente que tú contestas.</td></tr>
<tr><td>Dejarte ver cada plática</td><td>Si puedes leer lo que contestó, encuentras un error el mismo día y lo corriges.</td></tr>
<tr><td>Pausarse con un toque</td><td>El día que algo no te late, lo apagas en un segundo y contestas tú.</td></tr>
</tbody></table></div>
<p>Dos detalles más: que use la conexión oficial de la plataforma y que le avise al comprador que habla con un asistente automático. Si vendes por Instagram o Facebook, lee también las normas oficiales de Meta para mensajes automáticos.</p>
<h2>Pruébalo antes de prenderlo</h2>
<p>No le creas al anuncio, ni al nuestro. Escríbele al asistente como si fueras un cliente difícil:</p>
<ol>
<li>«¿Me la dejas en $20?» Debe pasarte el regateo, no bajar el precio solo.</li>
<li>«¿Llega mañana a Texas?» Si no tiene tus tiempos de envío, debe decir que te pregunta.</li>
<li>«¿La tienes en rojo?» Si no está en tu hoja, no debe decir que sí.</li>
<li>«How much is it?» Debe contestar en inglés con el mismo precio.</li>
<li>«Quiero hacer una queja.» Debe pasártela a ti.</li>
</ol>
<p>Si pasa las cinco, vas bien. Si falla una, corrige tu hoja o tus reglas y vuelve a probar. Para entender por qué un bot que solo busca palabras clave se pierde con estos mensajes, lee <a href="/sigue-disponible/newsroom/palabras-clave-vs-ia/">por qué tus clientes no escriben «PRECIO»</a>, y para el regateo, <a href="/sigue-disponible/newsroom/como-responder-regateo/">qué contestar cuando te piden lo menos</a>.</p>
<h2>Cómo lo hace neuri.bots</h2>
<p><a href="/sigue-disponible/">neuri.bots</a> contesta en tu Instagram, en el Messenger de tu página y en tu WhatsApp con la información de tu hoja. Antes de mandar un precio lo revisa contra tu hoja. Si el precio no está o le preguntan algo que no sabe, te pasa la conversación y le avisa al cliente que tú le contestas. Lo que necesita tu decisión, como un regateo, te llega aparte.</p>
<p>Es una IA y se puede equivocar; por eso ves cada plática en Mi asistente y lo pausas con un toque. Usa la conexión oficial de Meta y le avisa al comprador que habla con un asistente automático. Puedes probar el demo de la página con tu tipo de negocio antes de darte de alta.</p>
<p>El Básico cuesta US$49 al mes y el Pro US$69, precio fijo, sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta).</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Pon tus precios, envíos y reglas de apartado en una sola hoja.</li>
<li>Escribe tus 5 mensajes difíciles de prueba.</li>
<li>Antes de prender cualquier asistente, pruébalo con ellos y revisa sus primeras pláticas.</li>
</ol>
"""},
  "en": {
   "title": "What if the bot gives your customer the wrong price? 5 things a DM assistant must do",
   "seo": "What if a chatbot quotes the wrong price?",
   "desc": "What can go wrong when an assistant answers your DMs, the 5 things it must do so it never quotes a customer the wrong price, and how to test it first.",
   "lead": "It's 11 pm and your assistant tells a customer the jacket is $25. It's $45. That fear stops a lot of sellers from turning on a bot, and it's a fair fear. It also has a fix.",
   "body": """
<p>This guide is for anyone selling on Instagram, Facebook or WhatsApp who's thinking about letting an assistant reply for them. Names, prices and messages are made-up examples.</p>
<h2>What can go wrong</h2>
<p>An AI assistant understands messages even with typos or in another language. That's the upside. The catch: if it doesn't have the answer, it may try to guess. These are the mistakes that cost the most:</p>
<ul>
<li><b>An old price:</b> you raised the jacket to $45 and the bot still says $25.</li>
<li><b>A made-up fact:</b> someone asks if it arrives in Texas tomorrow and it says yes without knowing.</li>
<li><b>A discount you never gave:</b> a buyer asks for your lowest price and the bot drops it on its own.</li>
<li><b>A chat that needed a human:</b> a complaint, a big order or something sensitive stuck in auto-replies.</li>
</ul>
<p>Example with made-up numbers.</p>
<h2>The 5 things a DM assistant must do</h2>
<p>Before you turn on any tool, check that it does this. If it doesn't, you carry the risk.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">It must…</th><th scope="col">Why it matters</th></tr></thead>
<tbody>
<tr><td>Answer from one source you control</td><td>If your prices live in one sheet, you change a number and the bot uses it. No prices scattered across five places.</td></tr>
<tr><td>Check the price before sending it</td><td>A wrong price is the most expensive mistake. Ideally it compares against your list before it replies.</td></tr>
<tr><td>Say “I don't know” and hand it to you</td><td>If it doesn't have the answer, it shouldn't guess: it should pass you the chat and tell the buyer you'll reply.</td></tr>
<tr><td>Let you see every chat</td><td>If you can read what it said, you catch a mistake the same day and fix it.</td></tr>
<tr><td>Pause with one tap</td><td>The day something feels off, you switch it off in a second and reply yourself.</td></tr>
</tbody></table></div>
<p>Two more details: it should use the platform's official connection, and it should tell buyers they're talking to an automated assistant. If you sell on Instagram or Facebook, also read Meta's official rules for automated messaging.</p>
<h2>Test it before you turn it on</h2>
<p>Don't take the ad's word for it, ours included. Message the assistant like a tough customer:</p>
<ol>
<li>“Can you do $20?” It should pass the haggling to you, not cut the price on its own.</li>
<li>“Will it get to Texas tomorrow?” If it doesn't have your shipping times, it should say it'll check with you.</li>
<li>“Do you have it in red?” If it's not in your sheet, it shouldn't say yes.</li>
<li>“¿Cuánto cuesta?” It should answer in Spanish with the same price.</li>
<li>“I want to make a complaint.” It should hand that one to you.</li>
</ol>
<p>Pass all five and you're in good shape. Fail one, fix your sheet or your rules and test again. To see why a keyword-only bot gets lost with messages like these, read <a href="/en/still-available/newsroom/keywords-vs-ai/">why buyers never type “PRICE”</a>, and for haggling, <a href="/en/still-available/newsroom/how-to-answer-lowball-offers/">what to reply to lowball offers</a>.</p>
<h2>How neuri.bots handles it</h2>
<p><a href="/en/still-available/">neuri.bots</a> answers on your Instagram, your Page's Messenger and your WhatsApp using the info in your sheet. Before it sends a price, it checks it against your sheet. If a price isn't there, or a buyer asks something it doesn't know, it passes you the chat and tells the buyer you'll reply. Anything that needs your call, like haggling, comes to you separately.</p>
<p>It's an AI and can get things wrong, so you see every chat in My assistant and pause it with one tap. It uses Meta's official connection and tells buyers they're talking to an automated assistant. You can try the demo on the page with your type of business before you sign up.</p>
<p>Basic is US$49 a month and Pro is US$69, flat price, with no per-contact or per-message fees (up to 1,000 messages a day per account).</p>
<h2>Start today</h2>
<ol>
<li>Put your prices, shipping and hold rules in a single sheet.</li>
<li>Write your 5 tough test messages.</li>
<li>Before you turn on any assistant, test it with them and read its first chats.</li>
</ol>
"""}},
 {"id": "faq-dm", "iso": "2026-12-27", "reel": "faq",
  "slug": {"es": "preguntas-que-se-repiten-dm/", "en": "repeat-questions-dm/"},
  "tema": {"es": "Vender por DM", "en": "Selling by DM"},
  "min": 4,
  "about": ["Instagram", "WhatsApp", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "«¿Hacen envíos?» y otras 7 preguntas que te repiten por DM: qué contestar a cada una",
   "seo": "Preguntas que te repiten por DM",
   "desc": "Las 8 preguntas que más se repiten en tus DMs, con una respuesta lista para copiar para cada una y cómo dejarlas contestadas sin vivir en el celular.",
   "lead": "Abres Instagram y ahí están otra vez: «¿hacen envíos?», «¿dónde están?», «¿aceptan Zelle?». Las contestaste ayer, y antier. Hoy toca escribirlas una vez bien y dejar de teclearlas.",
   "body": """
<p>Esta guía es para quien vende por Instagram, Facebook o WhatsApp. Los nombres, precios y mensajes son ejemplos inventados; cámbialos por los tuyos.</p>
<h2>Por qué te preguntan siempre lo mismo</h2>
<p>Cada persona que te escribe llega por primera vez. No vio la publicación de ayer ni leyó tu biografía completa. Para ti es la décima vez en el día; para ella es su única pregunta.</p>
<p>La buena noticia: casi todo lo que te preguntan cabe en una lista corta. Si la escribes una vez, contestas rápido, igual para todos y sin errores de dedo.</p>
<h2>Las 8 preguntas y qué contestar</h2>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Te preguntan…</th><th scope="col">Contesta</th></tr></thead>
<tbody>
<tr><td>«¿Hacen envíos?»</td><td>«¡Sí! A todo EE. UU. por $8, llega en 3 a 5 días. En Phoenix también puedes recoger gratis. ¿A qué código postal sería?»</td></tr>
<tr><td>«¿Dónde están?»</td><td>«Estamos en el centro de Phoenix. Te mando la ubicación exacta cuando confirmes tu pedido. ¿Qué te gustaría llevar?»</td></tr>
<tr><td>«¿A qué hora abren?»</td><td>«De martes a sábado, de 10 am a 7 pm. Por aquí te contesto aunque esté cerrado. ¿Te aparto algo para mañana?»</td></tr>
<tr><td>«¿Aceptan Zelle?»</td><td>«Sí: Zelle, efectivo y tarjeta. Te paso los datos cuando confirmes. ¿Qué te llevas?»</td></tr>
<tr><td>«¿Sigue disponible?»</td><td>«¡Sí, todavía la tengo! Está en $45. ¿Te la aparto?»</td></tr>
<tr><td>«¿Precio?»</td><td>«Está en $45, talla M, con envío incluido en Phoenix. ¿Te la mando?»</td></tr>
<tr><td>«¿Me lo apartas?»</td><td>«Claro, te lo aparto hasta mañana a las 6 pm. ¿Lo recoges o te lo envío?»</td></tr>
<tr><td>«¿Hacen cambios?»</td><td>«Sí, tienes 7 días para cambiarla por otra talla, sin usar y con etiqueta. ¿Qué talla buscas?»</td></tr>
</tbody></table></div>
<p>Ejemplo de conversación con números inventados.</p>
<h2>La regla de las tres cosas</h2>
<p>Fíjate que todas las respuestas tienen la misma forma:</p>
<ol>
<li><b>Contesta lo que preguntó</b>, de entrada y sin rodeos.</li>
<li><b>Agrega el dato que sigue</b>: el costo del envío, el horario, cómo pagar. Lo que te iba a preguntar después.</li>
<li><b>Cierra con una pregunta</b> que mueva la venta: «¿te lo aparto?», «¿a qué código postal?».</li>
</ol>
<p>Una respuesta que solo dice «sí» obliga al cliente a escribir otra vez. Cada vuelta extra es una oportunidad de que se distraiga y se vaya.</p>
<h2>Dónde guardar tus respuestas</h2>
<ul>
<li><b>En tu celular:</b> como respuestas rápidas en Instagram o WhatsApp Business. Las pegas con un par de toques.</li>
<li><b>En tu perfil:</b> horario, zona y formas de pago en la biografía. No evita todas las preguntas, pero ayuda.</li>
<li><b>En una sola hoja:</b> precios, envíos y reglas de apartado en un mismo lugar, para que nunca digas dos cosas distintas.</li>
</ul>
<p>Si quieres respuestas más a fondo para dos de estas preguntas, aquí está <a href="/sigue-disponible/newsroom/precio-por-dm/">qué contestar cuando te piden precio</a> y <a href="/sigue-disponible/newsroom/como-apartar-por-mensaje/">cómo apartar por mensaje</a>.</p>
<h2>Cómo lo hace neuri.bots</h2>
<p>Las respuestas rápidas te ahorran teclear, pero igual tienes que estar ahí para pegarlas. <a href="/sigue-disponible/">neuri.bots</a> contesta solo en tu Instagram, en el Messenger de tu página y en tu WhatsApp, en segundos y a cualquier hora, con la información de tu hoja.</p>
<p>El plan Básico contesta si sigue, precio, entrega y pagos, y además tus 5 preguntas frecuentes. Antes de mandar un precio lo revisa contra tu hoja. Si le preguntan algo que no sabe, te pasa la plática y le avisa al cliente que tú le contestas. Contesta en español o en inglés, según le escriban, y lo pausas con un toque.</p>
<p>El Básico cuesta US$49 al mes y el Pro US$69, precio fijo, sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta).</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Revisa tus últimos 20 DMs y anota las preguntas que se repiten.</li>
<li>Escribe una respuesta para cada una con la regla de las tres cosas.</li>
<li>Guárdalas como respuestas rápidas y pon tu horario en la biografía.</li>
</ol>
"""},
  "en": {
   "title": "“Do you ship?” and 7 more questions buyers DM you every day: what to reply to each",
   "seo": "Questions buyers DM you every day",
   "desc": "The 8 questions buyers send to your DMs over and over, with a ready-to-copy reply for each one and how to keep them answered without living on your phone.",
   "lead": "You open Instagram and there they are again: “do you ship?”, “where are you located?”, “do you take Zelle?”. You answered them yesterday, and the day before. Today, write them once and stop retyping.",
   "body": """
<p>This guide is for anyone selling on Instagram, Facebook or WhatsApp. Names, prices and messages are made-up examples; swap in your own.</p>
<h2>Why buyers keep asking the same thing</h2>
<p>Every person who messages you is new. They didn't see yesterday's post or read your whole bio. For you it's the tenth time today; for them it's their only question.</p>
<p>The good news: almost everything buyers ask fits on a short list. Write it once and you reply fast, the same way for everyone, with no typos.</p>
<h2>The 8 questions and what to reply</h2>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">They ask…</th><th scope="col">Reply</th></tr></thead>
<tbody>
<tr><td>“Do you ship?”</td><td>“Yes! Anywhere in the US for $8, arrives in 3 to 5 days. In Phoenix you can also pick up for free. What's your ZIP?”</td></tr>
<tr><td>“Where are you located?”</td><td>“We're in downtown Phoenix. I'll send the exact address once you confirm your order. What would you like?”</td></tr>
<tr><td>“What are your hours?”</td><td>“Tuesday to Saturday, 10 am to 7 pm. I answer here even when we're closed. Want me to hold something for tomorrow?”</td></tr>
<tr><td>“Do you take Zelle?”</td><td>“Yes: Zelle, cash and card. I'll send the details when you confirm. What are you getting?”</td></tr>
<tr><td>“Still available?”</td><td>“Yes, I still have it! It's $45. Want me to hold it?”</td></tr>
<tr><td>“Price?”</td><td>“It's $45, size M, with free delivery in Phoenix. Should I send it?”</td></tr>
<tr><td>“Can you hold it?”</td><td>“Sure, I'll hold it until tomorrow at 6 pm. Pickup or shipping?”</td></tr>
<tr><td>“Do you do exchanges?”</td><td>“Yes, you have 7 days to swap it for another size, unworn with tags. What size are you looking for?”</td></tr>
</tbody></table></div>
<p>Sample conversation with made-up numbers.</p>
<h2>The three-part rule</h2>
<p>Notice every reply has the same shape:</p>
<ol>
<li><b>Answer what they asked</b>, right away, no dodging.</li>
<li><b>Add the next fact</b>: shipping cost, hours, how to pay. Whatever they were going to ask next.</li>
<li><b>End with a question</b> that moves the sale: “want me to hold it?”, “what's your ZIP?”</li>
</ol>
<p>A reply that just says “yes” makes the buyer write again. Every extra round trip is another chance for them to get distracted and leave.</p>
<h2>Where to keep your replies</h2>
<ul>
<li><b>On your phone:</b> as quick replies in Instagram or WhatsApp Business. Paste them in a couple of taps.</li>
<li><b>In your profile:</b> hours, area and payment methods in your bio. It won't stop every question, but it helps.</li>
<li><b>In one sheet:</b> prices, shipping and hold rules in a single place, so you never say two different things.</li>
</ul>
<p>For deeper answers to two of these, here's <a href="/en/still-available/newsroom/price-by-dm/">what to reply when buyers ask the price</a> and <a href="/en/still-available/newsroom/how-to-hold-items-by-dm/">how to hold items by DM</a>.</p>
<h2>How neuri.bots handles it</h2>
<p>Quick replies save typing, but you still have to be there to paste them. <a href="/en/still-available/">neuri.bots</a> answers on its own on your Instagram, your Page's Messenger and your WhatsApp, in seconds and at any hour, using the info in your sheet.</p>
<p>The Basic plan answers availability, price, pickup and payment, plus your top 5 questions. Before it sends a price, it checks it against your sheet. If a buyer asks something it doesn't know, it passes you the chat and tells them you'll reply. It answers in English or Spanish, whichever the buyer uses, and you pause it with one tap.</p>
<p>Basic is US$49 a month and Pro is US$69, flat price, with no per-contact or per-message fees (up to 1,000 messages a day per account).</p>
<h2>Start today</h2>
<ol>
<li>Scroll through your last 20 DMs and write down the questions that repeat.</li>
<li>Write one reply for each, using the three-part rule.</li>
<li>Save them as quick replies and put your hours in your bio.</li>
</ol>
"""}},
 {"id": "precio-dm", "iso": "2026-12-26", "reel": "precio-dm",
  "slug": {"es": "precio-por-dm/", "en": "price-by-dm/"},
  "tema": {"es": "Vender por DM", "en": "Selling by DM"},
  "min": 4,
  "about": ["Instagram", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "«¿Precio?»: cómo contestar cuando te piden precio por DM, sin perder la venta",
   "seo": "¿Precio? Qué contestar por DM",
   "desc": "Qué contestar cuando te escriben «¿precio?» por Instagram, Facebook o WhatsApp: la fórmula de 3 partes, 6 respuestas para copiar y errores que enfrían la venta.",
   "lead": "Te llega un DM con una sola palabra: «¿precio?». Contestas «$45» y la plática se muere ahí. No es que el precio estuviera mal: le faltó todo lo demás.",
   "body": """
<p>Esta guía es para quien vende por Instagram, Facebook o WhatsApp: ropa, comida, servicios, piezas usadas o lo que sea. Los nombres, precios y mensajes son ejemplos inventados.</p>
<h2>Quien pregunta el precio ya está medio convencido</h2>
<p>Nadie pregunta cuánto cuesta algo que no le interesa. «¿Precio?» suele llegar cuando ya vio la foto, le gustó y está viendo si le alcanza. Es el momento más caliente de la plática.</p>
<p>Por eso pesa tanto cómo y cuándo contestas. Si tardas horas o contestas solo con un número, le dejas a él todo el trabajo de seguir preguntando.</p>
<h2>La fórmula de 3 partes</h2>
<ol>
<li><b>El precio, claro y de entrada.</b> Sin rodeos ni «depende» a secas.</li>
<li><b>Qué incluye.</b> Talla, tamaño, envío, cuánto dura el servicio. Lo que haga que el número tenga sentido.</li>
<li><b>El siguiente paso, con una pregunta.</b> «¿Te lo aparto?», «¿Para cuándo lo quieres?», «¿Te mando la liga para pagar?»</li>
</ol>
<p>Precio solo: «$45». Con la fórmula: «Está en $45, talla M, con envío incluido en Phoenix. ¿Te la aparto para mañana?».</p>
<h2>Seis respuestas para copiar</h2>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Si te preguntan…</th><th scope="col">Contesta</th></tr></thead>
<tbody>
<tr><td>Una pieza</td><td>«¡Hola! Está en $45, talla M. Se recoge en el centro o te la mando por $6. ¿Te la aparto?»</td></tr>
<tr><td>Un servicio</td><td>«Las uñas acrílicas están desde $40; con diseño, desde $55. Tengo lugar el jueves a las 4. ¿Te lo agendo?»</td></tr>
<tr><td>Comida</td><td>«La docena está en $18 y la media en $10. Hoy hay hasta las 8 pm. ¿Cuántas te aparto?»</td></tr>
<tr><td>Varias piezas</td><td>«Si te llevas las 3, quedan en $110 en vez de $125. ¿Te las junto?»</td></tr>
<tr><td>«¿Por qué tan caro?»</td><td>«Te entiendo. Es de piel y trae garantía de 30 días. Si buscas algo más económico, tengo esta otra en $30.»</td></tr>
<tr><td>Envío fuera de tu zona</td><td>«Sí envío a todo EE. UU. A tu código postal sale en $9 y llega en 3 a 5 días. ¿Te paso el total?»</td></tr>
</tbody></table></div>
<p>Ejemplo de conversación con números inventados. Cambia precios, zona y horario por los tuyos.</p>
<h2>¿Precio en la publicación o por DM?</h2>
<p>Las dos formas funcionan. Lo que importa es que, si alguien pregunta, le contestes rápido y con lo mismo que le dirías a cualquiera.</p>
<ul>
<li><b>Precio en la publicación:</b> menos preguntas repetidas y llegan compradores que ya saben cuánto cuesta.</li>
<li><b>Precio por DM:</b> abres plática con cada interesado y puedes ofrecer tallas, combos o fechas. Funciona solo si contestas a tiempo.</li>
</ul>
<p>Si en los comentarios te piden precio, contéstale también ahí («¡Te mandé DM!») para que sepa dónde buscar. Revisa las normas de Instagram, Facebook y TikTok antes de automatizar comentarios o mensajes.</p>
<h2>Errores que enfrían la venta</h2>
<ul>
<li><b>Contestar «te mando inbox» y no mandar nada.</b> Es la forma más rápida de perder a alguien que ya quería comprar.</li>
<li><b>Mandar la lista completa</b> cuando preguntaron por una sola cosa. Contesta lo que preguntó y ofrece el resto después.</li>
<li><b>Precios distintos para la misma pieza.</b> Si dos personas se enteran, pierdes confianza. Ten tus precios en un solo lugar.</li>
<li><b>No cerrar con una pregunta.</b> Sin siguiente paso, la plática se queda en «ok, gracias».</li>
</ul>
<p>Si después del precio llega el «¿cuánto es lo menos?», <a href="/sigue-disponible/newsroom/como-responder-regateo/">aquí explicamos qué contestar sin regalar tu ganancia</a>. Y si vendes muebles o cosas usadas, <a href="/sigue-disponible/newsroom/sigue-disponible-que-contestar/">esta guía es para el «¿sigue disponible?»</a>.</p>
<h2>Cómo lo hace neuri.bots</h2>
<p>Cuando alguien pregunta «¿precio?» en tu Instagram, en el Messenger de tu página o en tu WhatsApp, <a href="/sigue-disponible/">neuri.bots</a> contesta en segundos con el precio de tu hoja, y antes de mandarlo lo revisa contra ella. Así todos reciben el mismo precio, a cualquier hora.</p>
<p>Si el precio no está en tu hoja o le preguntan algo que no sabe, no inventa: te pasa la plática y le avisa al cliente que tú le contestas. Los regateos también te llegan a ti. Contesta en español o en inglés, según te escriban, y lo pausas con un toque.</p>
<p>El plan Básico cuesta US$49 al mes y el Pro US$69, precio fijo, sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta).</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Escribe tu respuesta de precio con la fórmula de 3 partes.</li>
<li>Guárdala como respuesta rápida en Instagram o WhatsApp.</li>
<li>Junta tus precios en una sola hoja, para que siempre digas lo mismo.</li>
</ol>
"""},
  "en": {
   "title": "“Price?” How to reply when buyers ask for the price by DM, without losing the sale",
   "seo": "“Price?” What to reply by DM",
   "desc": "What to reply when someone DMs “price?” on Instagram, Facebook or WhatsApp: a 3-part formula, 6 replies you can copy and the mistakes that cool a sale down.",
   "lead": "A DM comes in with one word: “price?” You reply “$45” and the conversation dies right there. The price wasn't wrong. Everything else was missing.",
   "body": """
<p>This guide is for anyone selling on Instagram, Facebook or WhatsApp: clothes, food, services, secondhand items, anything. Names, prices and messages are made-up examples.</p>
<h2>Someone asking the price is already halfway in</h2>
<p>Nobody asks what something costs unless they want it. “Price?” usually shows up after they saw the photo, liked it and are checking if it fits their budget. It's the warmest point of the conversation.</p>
<p>That's why how and when you reply matters so much. Wait hours, or answer with just a number, and you leave all the work of asking again to them.</p>
<h2>The 3-part formula</h2>
<ol>
<li><b>The price, clear and up front.</b> No dodging, no bare “it depends.”</li>
<li><b>What's included.</b> Size, delivery, how long the service takes. Whatever makes the number make sense.</li>
<li><b>The next step, as a question.</b> “Want me to hold it?” “When do you need it?” “Should I send the payment link?”</li>
</ol>
<p>Price alone: “$45.” With the formula: “It's $45, size M, with free delivery in Phoenix. Want me to hold it for tomorrow?”</p>
<h2>Six replies you can copy</h2>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">If they ask about…</th><th scope="col">Reply</th></tr></thead>
<tbody>
<tr><td>One item</td><td>“Hi! It's $45, size M. Pickup downtown, or I can ship it for $6. Want me to hold it?”</td></tr>
<tr><td>A service</td><td>“Acrylic nails start at $40; with art, from $55. I have Thursday at 4 open. Want me to book you?”</td></tr>
<tr><td>Food</td><td>“A dozen is $18, half a dozen $10. Available today until 8 pm. How many should I save for you?”</td></tr>
<tr><td>Several items</td><td>“If you take all 3, they're $110 instead of $125. Want me to bundle them?”</td></tr>
<tr><td>“Why so expensive?”</td><td>“I get it. It's real leather with a 30-day guarantee. If you want something lighter on the budget, this one is $30.”</td></tr>
<tr><td>Shipping out of town</td><td>“Yes, I ship anywhere in the US. To your ZIP it's $9 and takes 3 to 5 days. Want the total?”</td></tr>
</tbody></table></div>
<p>Sample conversation with made-up numbers. Swap in your own prices, area and hours.</p>
<h2>Price in the post, or by DM?</h2>
<p>Both work. What matters is that when someone asks, you reply fast and tell them the same thing you'd tell anyone.</p>
<ul>
<li><b>Price in the post:</b> fewer repeat questions, and the buyers who write already know the cost.</li>
<li><b>Price by DM:</b> you start a conversation with every interested buyer and can offer sizes, bundles or dates. It only works if you answer in time.</li>
</ul>
<p>If someone asks for the price in the comments, reply there too (“Sent you a DM!”) so they know where to look. Read Instagram's, Facebook's and TikTok's rules before you automate comments or messages.</p>
<h2>Mistakes that cool a sale down</h2>
<ul>
<li><b>Saying “check your DMs” and never sending anything.</b> The fastest way to lose someone who already wanted to buy.</li>
<li><b>Sending your whole price list</b> when they asked about one thing. Answer what they asked and offer the rest later.</li>
<li><b>Different prices for the same item.</b> If two buyers compare notes, you lose trust. Keep your prices in one place.</li>
<li><b>Not ending with a question.</b> With no next step, the chat stalls at “ok, thanks.”</li>
</ul>
<p>When “what's your lowest?” follows the price, <a href="/en/still-available/newsroom/how-to-answer-lowball-offers/">here's how to answer without giving away your margin</a>. And if you sell furniture or secondhand items, <a href="/en/still-available/newsroom/is-this-still-available-reply/">this guide covers “is this still available?”</a>.</p>
<h2>How neuri.bots handles it</h2>
<p>When someone asks “price?” on your Instagram, your Page's Messenger or your WhatsApp, <a href="/en/still-available/">neuri.bots</a> replies in seconds with the price from your sheet, and checks it against the sheet before sending. Everyone gets the same price, at any hour.</p>
<p>If the price isn't in your sheet, or a buyer asks something it doesn't know, it doesn't make things up: it passes you the chat and tells the buyer you'll reply. Haggling goes to you too. It replies in English or Spanish, whichever the buyer uses, and you pause it with one tap.</p>
<p>The Basic plan is US$49 a month and Pro is US$69, flat price, with no per-contact or per-message fees (up to 1,000 messages a day per account).</p>
<h2>Start today</h2>
<ol>
<li>Write your price reply with the 3-part formula.</li>
<li>Save it as a quick reply on Instagram or WhatsApp.</li>
<li>Put all your prices in one sheet so you always say the same thing.</li>
</ol>
"""}},
 {"id": "bazar", "iso": "2026-12-25", "reel": "bazar",
  "slug": {"es": "sigue-disponible-que-contestar/", "en": "is-this-still-available-reply/"},
  "tema": {"es": "Bazar y segunda mano", "en": "Resale and secondhand"},
  "min": 4,
  "about": ["Facebook Marketplace", "neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "«¿Sigue disponible?»: qué contestar si vendes muebles y cosas de segunda mano",
   "seo": "¿Sigue disponible? Qué contestar",
   "desc": "Qué contestar cuando te escriben «¿sigue disponible?» si vendes muebles o cosas usadas: 6 respuestas para copiar y los 4 datos que no pueden faltar.",
   "lead": "Publicas un ropero a las 8 pm y a las 10 ya tienes doce mensajes que dicen lo mismo: «¿sigue disponible?». Contestas a la mañana siguiente y varios ya le compraron a otro.",
   "body": """
<p>Esta guía es para quien vende muebles, ropa usada, aparatos o «de todo» por Marketplace, Instagram o grupos de compra y venta. Los nombres, precios y mensajes son ejemplos inventados.</p>
<h2>Qué pregunta de verdad «¿sigue disponible?»</h2>
<p>Casi nadie lo escribe solo para saber si sigue. Es la forma rápida de abrir la plática. Detrás vienen tres preguntas: cuánto, dónde se recoge y cuándo.</p>
<p>Si contestas solo «sí», el comprador tiene que volver a escribir. Y cada vuelta es una oportunidad de que se vaya con otro vendedor.</p>
<h2>Una buena respuesta lleva 4 datos</h2>
<ul>
<li><b>Sí o no, de entrada.</b></li>
<li><b>El precio</b>, aunque ya esté en la publicación.</li>
<li><b>Dónde y cuándo</b> se recoge, o si entregas.</li>
<li><b>Una pregunta que cierre:</b> «¿Te lo aparto para hoy a las 6?»</li>
</ul>
<h2>Seis respuestas para copiar</h2>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Si…</th><th scope="col">Contesta</th></tr></thead>
<tbody>
<tr><td>Sí sigue</td><td>«¡Sí sigue! Está en $180. Se recoge en el centro, de lunes a sábado de 5 a 8 pm. ¿Te lo aparto para hoy?»</td></tr>
<tr><td>Ya se vendió</td><td>«Ese ya se vendió, perdón. Tengo una cómoda parecida en $120. ¿Te mando foto?»</td></tr>
<tr><td>Alguien lo apartó</td><td>«Está apartado hasta las 8 pm. Si no pasan por él, te aviso a ti primero. ¿Te anoto?»</td></tr>
<tr><td>Preguntan medidas</td><td>«Mide 180 cm de alto, 90 de ancho y 50 de fondo. ¿Te mando foto con la cinta?»</td></tr>
<tr><td>Preguntan cómo pagar</td><td>«Acepto efectivo y Zelle. Se paga al recoger.»</td></tr>
<tr><td>Escriben de noche</td><td>«¡Sí sigue! Mañana desde las 9 am quedamos en la hora. Déjame el día que te queda.»</td></tr>
</tbody></table></div>
<p>Ejemplo de conversación con datos inventados. Cambia el precio, la zona y el horario por los tuyos.</p>
<h2>Tres cosas que te ahorran mensajes</h2>
<ol>
<li><b>Marca como vendido en cuanto se vaya.</b> Una publicación vieja te sigue trayendo preguntas que ya no tienen buena respuesta.</li>
<li><b>Pon medidas y zona en la publicación.</b> Después del precio, son lo que más se repite.</li>
<li><b>Ten escritas tus reglas para apartar:</b> cuántas horas, si pides anticipo y qué pasa si no llegan. <a href="/sigue-disponible/newsroom/como-apartar-por-mensaje/">Aquí van 5 respuestas para apartar</a>.</li>
</ol>
<p>Y si después del «sí» llega el «¿cuánto es lo menos?», <a href="/sigue-disponible/newsroom/como-responder-regateo/">aquí explicamos qué contestar sin regalar tu ganancia</a>.</p>
<h2>Lo que conviene saber de Marketplace</h2>
<p>Los mensajes de Marketplace que llegan a tu perfil personal se quedan en tu Messenger personal, y ningún asistente de neuri.bots se conecta ahí. Si vendes seguido, te conviene tener la página de Facebook o el Instagram de tu negocio y publicar ahí también tus piezas, para que esas preguntas sí se contesten solas.</p>
<p>Si vendes de vez en cuando con tu perfil, contestar tú, o las herramientas que ya trae Facebook, te puede bastar. Revisa las normas de Marketplace antes de automatizar algo.</p>
<h2>Cómo lo hace neuri.bots</h2>
<p>Cuando alguien escribe «¿sigue disponible?» en tu Instagram, en el Messenger de tu página o en tu WhatsApp, <a href="/sigue-disponible/">neuri.bots</a> contesta en segundos con lo que dice tu hoja: si sigue, el precio, dónde entregas y cómo cobras. Antes de mandar un precio, lo revisa contra tu hoja.</p>
<p>Si le piden apartar, aparta con tus reglas (si no pusiste ninguna, 24 horas). Si le regatean, no decide: te pasa la oferta a ti. Contesta en español o en inglés, según te escriban, y lo pausas con un toque. El plan Básico cuesta US$49 al mes, precio fijo, sin cobro por mensaje. Al darte de alta eliges «Bazar o segunda mano» y se prende lo que le sirve a tu giro.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Copia la primera respuesta y ponle tu precio y tu zona.</li>
<li>Agrega medidas a tus 3 publicaciones con más preguntas.</li>
<li>Marca como vendido lo que ya se fue.</li>
</ol>
"""},
  "en": {
   "title": "“Is this still available?” What to reply when you sell furniture and secondhand stuff",
   "seo": "“Is this still available?” What to reply",
   "desc": "What to reply when buyers ask “is this still available?” about your furniture or secondhand items: 6 replies to copy and the 4 details to include.",
   "lead": "You list a dresser at 8 pm and by 10 you have twelve messages that all say the same thing: “is this still available?” You reply the next morning, and several of them already bought from someone else.",
   "body": """
<p>This guide is for people who sell furniture, used clothes, appliances or a bit of everything on Marketplace, Instagram or buy-and-sell groups. Names, prices and messages are made-up examples.</p>
<h2>What “is this still available?” really asks</h2>
<p>Almost nobody types it just to check. It's the quick way to start the conversation. Behind it come three questions: how much, where to pick it up and when.</p>
<p>If you reply with a plain “yes,” the buyer has to write again. Every extra round trip is a chance for them to move on to another seller.</p>
<h2>A good reply carries 4 details</h2>
<ul>
<li><b>Yes or no, up front.</b></li>
<li><b>The price</b>, even if it's already in the listing.</li>
<li><b>Where and when</b> to pick it up, or whether you deliver.</li>
<li><b>A question that closes:</b> “Want me to hold it for you for 6 pm today?”</li>
</ul>
<h2>Six replies you can copy</h2>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">If…</th><th scope="col">Reply</th></tr></thead>
<tbody>
<tr><td>It's available</td><td>“Yes, still available! It's $180. Pickup is downtown, Monday to Saturday, 5 to 8 pm. Want me to hold it for today?”</td></tr>
<tr><td>It sold</td><td>“Sorry, that one sold. I have a similar dresser for $120. Want a photo?”</td></tr>
<tr><td>Someone's holding it</td><td>“It's on hold until 8 pm. If they don't show, you're first in line. Want me to put you down?”</td></tr>
<tr><td>They ask for size</td><td>“It's 71 inches tall, 35 wide and 20 deep. Want a photo with the tape measure?”</td></tr>
<tr><td>They ask how to pay</td><td>“Cash or Zelle. You pay at pickup.”</td></tr>
<tr><td>It's late at night</td><td>“Yes, still available! Tomorrow from 9 am we can set a time. Tell me which day works for you.”</td></tr>
</tbody></table></div>
<p>Sample conversation with made-up details. Swap in your own price, area and hours.</p>
<h2>Three habits that save you messages</h2>
<ol>
<li><b>Mark it sold the moment it's gone.</b> An old listing keeps bringing in questions with no good answer.</li>
<li><b>Put size and area in the listing.</b> After price, they're the most repeated questions.</li>
<li><b>Write down your hold rules:</b> how many hours, whether you take a deposit and what happens if they don't show. <a href="/en/still-available/newsroom/how-to-hold-items-by-dm/">Here are 5 replies for holds</a>.</li>
</ol>
<p>And when “what's your lowest?” follows the “yes,” <a href="/en/still-available/newsroom/how-to-answer-lowball-offers/">here's how to answer without giving away your margin</a>.</p>
<h2>What to know about Marketplace</h2>
<p>Marketplace messages sent to your personal profile stay in your personal Messenger, and neuri.bots can't connect there. If you sell often, it helps to have a Facebook Page or a business Instagram and list your items there too, so those questions get answered on their own.</p>
<p>If you only sell now and then from your profile, answering yourself, or the tools Facebook already includes, may be all you need. Read Marketplace's policies before you automate anything.</p>
<h2>How neuri.bots handles it</h2>
<p>When someone asks “is this still available?” on your Instagram, your Page's Messenger or your WhatsApp, <a href="/en/still-available/">neuri.bots</a> replies in seconds with what your sheet says: whether it's available, the price, where you deliver and how you get paid. It checks every price against your sheet before sending it.</p>
<p>If they ask for a hold, it holds the item with your rules (24 hours if you set none). If they haggle, it doesn't decide: it passes the offer to you. It replies in English or Spanish, whichever the buyer uses, and you pause it with one tap. The Basic plan is US$49 a month, flat price, no per-message charges. When you sign up you pick “Resale or thrift” and it turns on what fits your business.</p>
<h2>Start today</h2>
<ol>
<li>Copy the first reply and add your price and area.</li>
<li>Add measurements to your 3 listings that get the most questions.</li>
<li>Mark sold whatever is already gone.</li>
</ol>
"""}},
 {"id": "creadores", "iso": "2026-12-24", "reel": "creadores",
  "slug": {"es": "comenta-link-instagram/", "en": "comment-link-instagram-dm/"},
  "tema": {"es": "Creadores", "en": "Creators"},
  "min": 4,
  "about": ["Instagram", "neuri.bots"],
  "fuentes": [F_NB, F_NB_CR],
  "es": {
   "title": "«Comenta LINK y te lo mando»: cómo mandar tu link por DM sin vivir pegado al celular",
   "seo": "Comenta LINK: cómo mandar tu link por DM",
   "desc": "Cómo funciona «comenta una palabra y te llega el link», qué palabra elegir, qué decir en el DM y cómo contestar a las marcas, sin pasar la noche en el celular.",
   "lead": "Subiste un video, dijiste «comenta RUTINA y te la mando» y en la mañana tienes 300 comentarios esperando. Mandar el link uno por uno te come el día, y quien comentó a las 11 pm ya se olvidó de ti a las 9 am.",
   "body": """
<p>Esta guía es para creadores de fitness, recetas, belleza, finanzas personales o cualquier tema donde regalas una guía, una rutina o un código. Los nombres, palabras y mensajes son ejemplos inventados.</p>
<h2>Por qué «comenta una palabra» funciona</h2>
<p>«Link en la bio» le pide a tu seguidor tres pasos: salir del video, entrar a tu perfil y encontrar el link correcto. «Comenta RUTINA» le pide uno, y el link le llega a su bandeja. Además, cada comentario es alguien que levantó la mano: le interesa lo que ofreces.</p>
<p>Lo difícil es contestar a tiempo: si el link llega horas después, la persona ya está viendo otra cosa.</p>
<h2>Elige bien la palabra</h2>
<ul>
<li><b>Corta y sin acentos:</b> RUTINA, RECETA, GUIA. Una palabra con acento se escribe de dos formas.</li>
<li><b>Una sola por publicación.</b> Si pides dos, la gente comenta la que no es.</li>
<li><b>Dila en el video y escríbela en el texto.</b> Así la copian tal cual.</li>
<li><b>Que tenga que ver con lo que regalas.</b> «Comenta GUIA» dice qué va a recibir; «comenta SÍ» no.</li>
</ul>
<h2>Qué decir en el DM</h2>
<p>El mensaje que llega con el link es tu primera plática con esa persona. Que sea corto, que dé lo prometido y que deje la puerta abierta.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Palabra</th><th scope="col">Qué recibe</th><th scope="col">Ejemplo de DM</th></tr></thead>
<tbody>
<tr><td>RUTINA</td><td>Tu rutina en PDF</td><td>«¡Aquí está tu rutina de 20 minutos! Si tienes dudas con algún ejercicio, escríbeme por aquí.»</td></tr>
<tr><td>RECETA</td><td>La receta del video</td><td>«Te dejo la receta completa. Si la haces, etiquétame en tu historia.»</td></tr>
<tr><td>CODIGO</td><td>Tu código de descuento</td><td>«Tu código es ANA10. Vale hasta el domingo en la tienda del link.»</td></tr>
<tr><td>GUIA</td><td>Tu guía gratis</td><td>«Aquí está la guía. ¿Qué te gustaría que explique en el próximo video?»</td></tr>
</tbody></table></div>
<p>Ejemplo de conversación con datos inventados. No prometas en el DM nada que el link no tenga.</p>
<h2>Lo que llega después del link</h2>
<p>Cuando el link funciona, llegan las preguntas que se repiten: «¿sirve si voy empezando?», «¿cuánto cuesta tu programa?», «¿haces colaboraciones?». Ten escritas esas respuestas en una hoja. Y cuando una marca pregunte tus tarifas, contesta con tu media kit y apunta quién fue, para darle seguimiento tú.</p>
<p>Ojo: en los comentarios una palabra exacta sirve, pero en los DMs la gente escribe como quiere. Por eso un bot que solo busca palabras se pierde con «oye cuánto sale tu plan». <a href="/sigue-disponible/newsroom/palabras-clave-vs-ia/">Aquí explicamos por qué</a>.</p>
<h2>Para no tener problemas con la plataforma</h2>
<ol>
<li><b>Escribe solo a quien comentó o te escribió.</b> Nada de DMs en frío.</li>
<li><b>Avisa que es un asistente automático.</b> Tu seguidor sabe con quién habla.</li>
<li><b>No repitas el mismo texto en cada comentario.</b> Varía o contesta por DM.</li>
<li><b>Ten un botón de pausa</b> por si algo se ve raro.</li>
</ol>
<p>Las reglas cambian: antes de automatizar, lee las normas oficiales de Instagram y de Meta. Si también usas TikTok, <a href="/sigue-disponible/newsroom/comentarios-tiktok-automaticos/">aquí van las buenas prácticas para sus comentarios</a>.</p>
<h2>Cómo lo hace neuri.bots</h2>
<p>Con <a href="/sigue-disponible/">neuri.bots</a> eliges la palabra (por ejemplo LINK) y a quien la comenta le llega tu link por DM. Cuando una marca pregunta tarifas, contesta con tu media kit y te la pasa a ti. Agradece por DM a quien te etiqueta en sus historias, guarda tus colaboraciones en tu hoja y cada semana te llega un resumen. En la <a href="/sigue-disponible/creadores/">página de neuri.bots para creadores</a> lo ves con un ejemplo.</p>
<p>Necesitas una cuenta de Instagram profesional (creador o empresa). Usa la conexión oficial de Meta, lo pausas con un toque y lo que no sabe te lo pasa a ti. Son los mismos planes que cualquier negocio: desde US$49 al mes, precio fijo, sin cobro por mensaje.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Elige una palabra corta para tu próximo video.</li>
<li>Escribe el DM que va con el link, con lo que prometiste.</li>
<li>Junta en una hoja tus 5 preguntas más repetidas y tu media kit.</li>
</ol>
"""},
  "en": {
   "title": "“Comment LINK and I'll send it”: how to send your link by DM without living on your phone",
   "seo": "Comment LINK: how to send your link by DM",
   "desc": "How “comment a word, get the link” works, which word to pick, what your DM should say and how to answer brands, without spending your night glued to your phone.",
   "lead": "You posted a video, said “comment WORKOUT and I'll send it,” and by morning 300 comments are waiting. Sending the link one by one eats your day, and whoever commented at 11 pm has forgotten about you by 9 am.",
   "body": """
<p>This guide is for creators in fitness, recipes, beauty, personal finance or any niche where you give away a guide, a routine or a code. The names, words and messages are made-up examples.</p>
<h2>Why “comment a word” works</h2>
<p>“Link in bio” asks your follower for three steps: leave the video, open your profile and find the right link. “Comment WORKOUT” asks for one, and the link lands in their inbox. And every comment is someone raising their hand: they want what you're offering.</p>
<p>The hard part is answering in time: if the link shows up hours later, they've already moved on.</p>
<h2>Pick the right word</h2>
<ul>
<li><b>Short and simple:</b> WORKOUT, RECIPE, GUIDE. Skip anything people might spell two ways.</li>
<li><b>One per post.</b> Ask for two and people comment the wrong one.</li>
<li><b>Say it in the video and write it in the caption.</b> That way they copy it exactly.</li>
<li><b>Match it to the freebie.</b> “Comment GUIDE” tells them what's coming; “comment YES” doesn't.</li>
</ul>
<h2>What your DM should say</h2>
<p>The message that carries your link is your first conversation with that person. Keep it short, deliver what you promised and leave the door open.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Word</th><th scope="col">What they get</th><th scope="col">Sample DM</th></tr></thead>
<tbody>
<tr><td>WORKOUT</td><td>Your routine as a PDF</td><td>“Here's your 20-minute workout! Questions about any move? Message me here.”</td></tr>
<tr><td>RECIPE</td><td>The recipe from the video</td><td>“Here's the full recipe. If you make it, tag me in your story.”</td></tr>
<tr><td>CODE</td><td>Your discount code</td><td>“Your code is ANA10. It works until Sunday at the shop in the link.”</td></tr>
<tr><td>GUIDE</td><td>Your free guide</td><td>“Here's the guide. What should I cover in my next video?”</td></tr>
</tbody></table></div>
<p>Sample conversation with made-up details. Don't promise anything in the DM that the link doesn't deliver.</p>
<h2>What comes after the link</h2>
<p>When the link works, the repeat questions follow: “is this ok for beginners?”, “how much is your program?”, “do you do collabs?”. Keep those answers written in a sheet. And when a brand asks for your rates, reply with your media kit and note who it was so you can follow up yourself.</p>
<p>One catch: an exact word works in comments, but in DMs people write however they like. That's why a bot that only looks for keywords gets lost with “hey how much is ur plan.” <a href="/en/still-available/newsroom/keywords-vs-ai/">Here's why</a>.</p>
<h2>Staying in good standing with the platform</h2>
<ol>
<li><b>Only message people who commented or wrote to you.</b> No cold DMs.</li>
<li><b>Say it's an automated assistant.</b> Your follower knows who they're talking to.</li>
<li><b>Don't paste the same text under every comment.</b> Vary it or reply by DM.</li>
<li><b>Keep a pause button</b> in case something looks off.</li>
</ol>
<p>Rules change: before you automate, read Instagram's and Meta's official policies. If you're on TikTok too, <a href="/en/still-available/newsroom/auto-reply-tiktok-comments/">here are good practices for its comments</a>.</p>
<h2>How neuri.bots does it</h2>
<p>With <a href="/en/still-available/">neuri.bots</a> you pick the word (say, LINK) and whoever comments it gets your link by DM. When a brand asks for rates, it replies with your media kit and passes it to you. It thanks people by DM when they tag you in their stories, keeps your collaborations in your sheet and sends you a weekly summary. The <a href="/en/still-available/creators/">neuri.bots page for creators</a> shows it with an example.</p>
<p>You need a professional Instagram account (creator or business). It uses Meta's official connection, you pause it with one tap and anything it doesn't know goes to you. Same plans as any business: from US$49 a month, flat price, no per-message charges.</p>
<h2>To start today</h2>
<ol>
<li>Pick a short word for your next video.</li>
<li>Write the DM that goes with the link, with what you promised.</li>
<li>Put your top 5 repeat questions and your media kit in one sheet.</li>
</ol>
"""}},
 {"id": "comida", "iso": "2026-12-23", "reel": "comida",
  "slug": {"es": "pedidos-por-instagram-comida/", "en": "food-orders-instagram-dms/"},
  "tema": {"es": "Comida y café", "en": "Food and coffee"},
  "min": 4,
  "about": ["neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "«¿Todavía hay?»: cómo contestar los pedidos por Instagram de tu negocio de comida",
   "seo": "Pedidos por Instagram para tu negocio de comida",
   "desc": "Qué contestar cuando te preguntan si todavía hay, cuánto cuesta, qué lleva y a qué hora pasan, con mensajes para copiar para tu negocio de comida o café.",
   "lead": "A la hora de más trabajo tienes las manos ocupadas y el celular no para: «¿todavía hay?», «¿cuánto la orden?», «¿a qué hora paso?». Cada uno de esos mensajes es alguien con hambre que ya decidió comprar. Si nadie le contesta pronto, pide en otro lado.",
   "body": """
<p>Esta guía es para taquerías, food trucks, panaderías, cafés, sushi o cualquier negocio que recibe pedidos por mensaje. Los platillos, precios y pláticas son ejemplos inventados.</p>
<h2>Las cinco preguntas que más llegan</h2>
<p>Casi todos los mensajes de un negocio de comida caben aquí. La columna del medio es lo que necesitas tener escrito para contestar en segundos.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Te preguntan</th><th scope="col">Lo que necesitas saber</th><th scope="col">Ejemplo de respuesta</th></tr></thead>
<tbody>
<tr><td>«¿Todavía hay?»</td><td>Qué queda hoy</td><td>«Sí, quedan 6 órdenes de birria. ¿Cuántas te guardo?»</td></tr>
<tr><td>«¿Cuánto cuesta?»</td><td>Menú con precios y extras</td><td>«La orden de 3 es US$12; con consomé, US$14.»</td></tr>
<tr><td>«¿Qué lleva?»</td><td>Ingredientes de cada platillo</td><td>«Lleva carne de res, cebolla y cilantro, con salsa aparte.»</td></tr>
<tr><td>«¿A qué hora paso?»</td><td>Horario y cuánto tardas en tenerlo listo</td><td>«Queda en 20 minutos. Abrimos hasta las 9 pm.»</td></tr>
<tr><td>«¿Hacen entregas?»</td><td>Zonas, costo o si solo es para recoger</td><td>«Por ahora solo para recoger, en la esquina de la calle 16.»</td></tr>
</tbody></table></div>
<p>Ejemplo con números inventados. Si no estás seguro de un ingrediente, no adivines: dilo y pregúntalo en la cocina.</p>
<h2>Cierra el pedido en un solo mensaje</h2>
<p>El pedido se pierde en el ir y venir: qué quiere, cuántos, a qué hora, cómo paga. Junta todo en una confirmación y la persona solo tiene que decir «sí».</p>
<ul>
<li><b>No:</b> «Ok, ahorita te lo preparo.»</li>
<li><b>Mejor:</b> «Listo: 2 órdenes de birria con consomé, US$28. Pasas a las 7:30 pm. Pagas al recoger en efectivo o con tarjeta. ¿Lo confirmo?»</li>
</ul>
<p>Con eso no hay dudas de cuánto es ni de a qué hora. Y si la persona tarda en pasar, tienes el mensaje para recordarle.</p>
<h2>Di «se acabó» antes de que pregunten</h2>
<p>Lo que más molesta es preguntar, esperar y que al final ya no haya. Cuando se te acabe algo, dilo en tu historia y contesta con otra opción:</p>
<ul>
<li>«Hoy ya se acabó la birria. Quedan tacos de asada, la orden de 3 en US$10. ¿Te guardo una?»</li>
<li>«Mañana abrimos a las 11 am. Si quieres, te aparto una orden desde ahora.»</li>
</ul>
<h2>No aceptes más de lo que alcanzas</h2>
<p>En un día lleno, aceptar todos los pedidos termina en gente esperando y reseñas molestas. Es mejor avisar con amabilidad: «Hoy ya no alcanzamos a sacar más pedidos. Mañana desde las 11 am, ¿te anoto?». La persona sabe qué pasa y tú no quedas mal.</p>
<p>Si cierras temprano o descansas un día, pon tu horario en el mensaje automático. <a href="/sigue-disponible/newsroom/mensajes-whatsapp-business/">Aquí tienes ocho mensajes de bienvenida y ausencia para copiar</a>.</p>
<h2>Tu menú, en una sola hoja</h2>
<p>Una hoja con una fila por platillo (nombre, precio, extras, qué lleva y si hay hoy) te sirve para contestar rápido, para no dar un precio viejo y para saber qué se vende más.</p>
<h2>Cuando te escriben en plena hora pico</h2>
<p>Para eso está <a href="/sigue-disponible/">neuri.bots</a>: contesta en segundos en Instagram, Messenger y WhatsApp con tus precios y tu horario, tomados de tu hoja. Lo que no sabe te lo pasa a ti, y lo pausas con un toque cuando quieras. En la <a href="/sigue-disponible/comida/">página de neuri.bots para comida y café</a> ves cómo funciona con pedidos.</p>
<p>Desde el plan Básico, de US$49 al mes con precio fijo: no cobra por mensaje ni por contacto. Contesta en español y en inglés.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Escribe tu menú con precios y extras en una hoja.</li>
<li>Guarda en tu celular la confirmación de pedido de arriba, con tus datos.</li>
<li>Decide cuántos pedidos alcanzas en tu hora más llena y avísalo cuando llegues al tope.</li>
</ol>
"""},
  "en": {
   "title": "“Do you still have any?” How to answer food orders in your Instagram DMs",
   "seo": "Answering food orders in your Instagram DMs",
   "desc": "What to reply when people ask if you still have it, how much it costs, what's in it and when to pick up, with messages to copy for your food or coffee spot.",
   "lead": "During your busiest hour your hands are full and your phone keeps buzzing: “still have any?”, “how much for an order?”, “what time can I come by?”. Every one of those is a hungry person who already decided to buy. If nobody answers soon, they order somewhere else.",
   "body": """
<p>This guide is for taco shops, food trucks, bakeries, coffee shops, sushi spots or anyone who takes orders by message. The dishes, prices and chats are made-up examples.</p>
<h2>The five questions you get most</h2>
<p>Almost every message a food business gets fits here. The middle column is what you need written down to answer in seconds.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">They ask</th><th scope="col">What you need to know</th><th scope="col">Sample reply</th></tr></thead>
<tbody>
<tr><td>“Still have any?”</td><td>What's left today</td><td>“Yes, 6 orders of birria left. How many should I save for you?”</td></tr>
<tr><td>“How much?”</td><td>Menu with prices and add-ons</td><td>“An order of 3 is US$12; with consommé, US$14.”</td></tr>
<tr><td>“What's in it?”</td><td>Ingredients for each dish</td><td>“Beef, onion and cilantro, with salsa on the side.”</td></tr>
<tr><td>“When can I pick up?”</td><td>Hours and how long it takes</td><td>“Ready in 20 minutes. We're open until 9 pm.”</td></tr>
<tr><td>“Do you deliver?”</td><td>Areas, cost, or pickup only</td><td>“Pickup only for now, at the corner of 16th Street.”</td></tr>
</tbody></table></div>
<p>Example with made-up numbers. If you're not sure about an ingredient, don't guess: say so and check with the kitchen.</p>
<h2>Close the order in one message</h2>
<p>Orders get lost in the back and forth: what, how many, what time, how they'll pay. Put it all in one confirmation so all they have to say is “yes.”</p>
<ul>
<li><b>Not this:</b> “Ok, I'll get it ready.”</li>
<li><b>Better:</b> “Got it: 2 orders of birria with consommé, US$28. Pickup at 7:30 pm. Pay cash or card when you get here. Should I confirm it?”</li>
</ul>
<p>Now there's no question about the total or the time, and if they run late you have the message right there to remind them.</p>
<h2>Say “sold out” before they ask</h2>
<p>Nothing's more annoying than asking, waiting, and hearing it's gone. When you run out, post it in your story and reply with another option:</p>
<ul>
<li>“The birria's sold out for today. We still have carne asada tacos, US$10 for 3. Want me to save you an order?”</li>
<li>“We open at 11 am tomorrow. I can hold an order for you now if you'd like.”</li>
</ul>
<h2>Don't take more than you can make</h2>
<p>On a packed day, saying yes to every order means people waiting and unhappy reviews. Let them know kindly instead: “We can't take more orders today. Want me to put you down for tomorrow at 11 am?” They know what's going on, and you keep your word.</p>
<p>If you close early or take a day off, put your hours in your automatic reply. <a href="/en/still-available/newsroom/whatsapp-business-messages/">Here are eight greeting and away messages you can copy</a>.</p>
<h2>Your menu, in one sheet</h2>
<p>A sheet with one row per dish (name, price, add-ons, what's in it, and whether you have it today) helps you answer fast, avoid quoting an old price and see what sells most.</p>
<h2>When messages hit during the rush</h2>
<p>That's what <a href="/en/still-available/">neuri.bots</a> is for: it answers in seconds on Instagram, Messenger and WhatsApp with your prices and hours, straight from your sheet. Anything it doesn't know goes to you, and you can pause it with one tap. The <a href="/en/still-available/food/">neuri.bots page for food and coffee</a> shows how it works with orders.</p>
<p>It starts with the Basic plan, US$49 a month at a flat price: no per-message or per-contact charges. It replies in English and Spanish.</p>
<h2>To start today</h2>
<ol>
<li>Write your menu, with prices and add-ons, in a sheet.</li>
<li>Save the order confirmation above on your phone, with your details.</li>
<li>Decide how many orders you can handle in your busiest hour, and say so when you hit that number.</li>
</ol>
"""}},
 {"id": "boutique", "iso": "2026-12-22", "reel": "boutique",
  "slug": {"es": "mensajes-boutique-instagram/", "en": "boutique-instagram-dms/"},
  "tema": {"es": "Boutiques de ropa", "en": "Clothing boutiques"},
  "min": 4,
  "about": ["neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "«¿Lo tienes en talla M?»: cómo contestar los DMs de tu boutique, con respuestas para copiar",
   "seo": "Cómo contestar los mensajes de tu boutique",
   "desc": "Talla, color, medidas, envío y cambios: las cinco preguntas que más le llegan a una boutique por Instagram, qué contestar en cada una y qué tener listo antes.",
   "lead": "Si vendes ropa por Instagram, ya sabes cómo llegan los mensajes: «¿en M?», «¿hay en negro?», «¿cuánto mide de largo?». Son preguntas cortas, pero cada una es alguien que ya vio la prenda y la quiere. Si tarda en llegar la respuesta, esa persona sigue viendo otras tiendas.",
   "body": """
<p>Aquí tienes las cinco preguntas que más se repiten en una boutique, qué contestar en cada una y qué tener listo para no buscar el dato cada vez. Las prendas, precios y pláticas son ejemplos inventados.</p>
<h2>Las cinco preguntas que más llegan</h2>
<p>Casi todos los mensajes de una tienda de ropa caben en esta tabla. La columna del medio es lo que necesitas tener a la mano para contestar en segundos.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">Te preguntan</th><th scope="col">Lo que necesitas saber</th><th scope="col">Ejemplo de respuesta</th></tr></thead>
<tbody>
<tr><td>«¿Lo tienes en M?»</td><td>Qué tallas quedan de cada prenda</td><td>«Sí, queda una M y una L. ¿Te la aparto?»</td></tr>
<tr><td>«¿Hay en otro color?»</td><td>Colores disponibles</td><td>«Viene en negro y en beige. ¿Te mando foto del beige?»</td></tr>
<tr><td>«¿Cuánto mide?»</td><td>Medidas de la prenda en pulgadas</td><td>«Mide 38 in de largo y 18 in de hombro a hombro.»</td></tr>
<tr><td>«¿Haces envíos?»</td><td>Zonas, costo y tiempo de entrega</td><td>«Sí, envío en 2 días por US$6. También puedes recoger en la tienda.»</td></tr>
<tr><td>«¿Y si no me queda?»</td><td>Tu regla de cambios</td><td>«Tienes 7 días para cambiarla por otra talla, sin usar y con etiqueta.»</td></tr>
</tbody></table></div>
<p>Ejemplo con números inventados. Tu regla de cambios la decides tú: escríbela igual para todos y ponla también en tu perfil.</p>
<h2>Contesta con el dato y una pregunta</h2>
<p>«Sí hay» deja la plática colgada. Una buena respuesta da el dato que pidieron y propone el siguiente paso: apartar, mandar foto, cobrar o enviar.</p>
<ul>
<li><b>No:</b> «Sí hay.»</li>
<li><b>Mejor:</b> «Sí, queda una M en negro, US$42. ¿Te la aparto hasta mañana a las 6 pm o te la envío?»</li>
</ul>
<p>Con la segunda, la persona solo tiene que decir «apártamela». Si la apartas, pon hasta cuándo: <a href="/sigue-disponible/newsroom/como-apartar-por-mensaje/">aquí tienes cinco respuestas de apartado para copiar</a>.</p>
<h2>Las medidas ahorran más mensajes que las fotos</h2>
<p>La talla cambia de una marca a otra, por eso preguntan «¿cuánto mide?». Mide cada prenda una vez (largo, busto o pecho, cintura) y anótalo junto a la talla. Así contestas en segundos y llegan menos cambios después.</p>
<p>Si vendes piezas únicas o de segunda mano, dilo desde la primera respuesta: «Es pieza única, talla M, mide 27 in de largo.» Así nadie te pregunta si hay otra.</p>
<h2>Ten todo en una sola hoja</h2>
<p>El dato que más falta hace es qué queda. Una hoja con una fila por prenda y columnas de talla, color, medidas, precio y «apartado hasta» te sirve para contestar, para no vender dos veces la misma pieza y para saber qué volver a publicar.</p>
<h2>Cuando te escriben mientras atiendes</h2>
<p>Los mensajes llegan justo cuando tienes gente en la tienda, estás empacando o ya te dormiste. Para eso está <a href="/sigue-disponible/">neuri.bots</a>: contesta en segundos en Instagram, Messenger y WhatsApp con la información de tu hoja de productos, y antes de mandar un precio lo revisa contra tu hoja. Si preguntan por una talla o un dato que no está, te pasa la plática y le avisa al cliente que tú le contestas. Al darte de alta eliges «Ropa o boutique» y escribes cómo apartas, cómo entregas y cómo cobras.</p>
<p>Viene desde el plan Básico, de US$49 al mes con precio fijo: no cobra por mensaje ni por contacto. Y si después de la talla te piden descuento, <a href="/sigue-disponible/newsroom/como-responder-regateo/">esto puedes contestar al «¿cuánto es lo menos?»</a>.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Mide tus diez prendas más preguntadas y anota las medidas junto a la talla.</li>
<li>Escribe tu regla de cambios en un renglón y ponla en tu perfil.</li>
<li>Guarda en las notas de tu celular la respuesta «dato + siguiente paso» para talla, color y envío.</li>
</ol>
"""},
  "en": {
   "title": "“Do you have it in a medium?” How to answer your boutique's DMs, with replies to copy",
   "seo": "How to answer your boutique's Instagram DMs",
   "desc": "Size, color, measurements, shipping and exchanges: the five questions a clothing boutique gets most on Instagram, what to answer, and what to have ready first.",
   "lead": "If you sell clothes on Instagram, you know how the messages come in: “in M?”, “black?”, “how long is it?”. They're short, but each one is someone who already saw the piece and wants it. If your reply takes a while, they keep scrolling other shops.",
   "body": """
<p>Here are the five questions boutiques get over and over, what to say to each, and what to keep handy so you're not digging for the answer every time. The pieces, prices and chats are made-up examples.</p>
<h2>The five questions you get most</h2>
<p>Almost every message a clothing shop gets fits in this table. The middle column is what you need on hand to answer in seconds.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t">
<thead><tr><th scope="col">They ask</th><th scope="col">What you need to know</th><th scope="col">Sample reply</th></tr></thead>
<tbody>
<tr><td>“Do you have it in M?”</td><td>Which sizes are left for each piece</td><td>“Yes, I have one M and one L left. Want me to hold it?”</td></tr>
<tr><td>“Other colors?”</td><td>Colors in stock</td><td>“It comes in black and beige. Want a photo of the beige?”</td></tr>
<tr><td>“How long is it?”</td><td>Measurements in inches</td><td>“It's 38 in long and 18 in shoulder to shoulder.”</td></tr>
<tr><td>“Do you ship?”</td><td>Areas, cost and delivery time</td><td>“Yes, 2-day shipping for US$6. You can also pick it up at the shop.”</td></tr>
<tr><td>“What if it doesn't fit?”</td><td>Your exchange rule</td><td>“You have 7 days to swap it for another size, unworn with tags.”</td></tr>
</tbody></table></div>
<p>Example with made-up numbers. Your exchange rule is your call: word it the same for everyone and put it in your bio too.</p>
<h2>Answer with the detail and a question</h2>
<p>“Yes, we have it” leaves the chat hanging. A good reply gives the detail they asked for and suggests the next step: hold it, send a photo, take payment or ship it.</p>
<ul>
<li><b>Not this:</b> “Yes, we have it.”</li>
<li><b>Better:</b> “Yes, one M left in black, US$42. Want me to hold it until 6 pm tomorrow, or should I ship it?”</li>
</ul>
<p>With the second one, all they have to say is “hold it.” If you do, say until when: <a href="/en/still-available/newsroom/how-to-hold-items-by-dm/">here are five hold replies you can copy</a>.</p>
<h2>Measurements save more messages than photos</h2>
<p>Sizes vary from brand to brand, which is why people ask “how long is it?”. Measure each piece once (length, bust or chest, waist) and write it next to the size. You'll answer in seconds and get fewer exchanges later.</p>
<p>If you sell one-of-a-kind or secondhand pieces, say so in your first reply: “It's a one-off, size M, 27 in long.” That way nobody asks if you have another.</p>
<h2>Keep it all in one sheet</h2>
<p>What you need most often is what's left. A sheet with one row per piece and columns for size, color, measurements, price and “on hold until” helps you answer, keeps you from selling the same piece twice and shows you what to post again.</p>
<h2>When they message while you're busy</h2>
<p>Messages show up right when you have customers in the shop, you're packing orders or you've gone to bed. That's what <a href="/en/still-available/">neuri.bots</a> is for: it answers in seconds on Instagram, Messenger and WhatsApp using your product sheet, and it checks every price against your sheet before sending it. If someone asks about a size or detail that isn't there, it hands you the chat and tells the customer you'll reply. When you sign up, you pick “Clothing or boutique” and write how you hold items, deliver and get paid.</p>
<p>It comes with the Basic plan, a flat US$49 a month: no charge per message or per contact. And if they ask for a discount after the size, <a href="/en/still-available/newsroom/how-to-answer-lowball-offers/">here's what to say to “what's your lowest?”</a></p>
<h2>Start today</h2>
<ol>
<li>Measure your ten most-asked-about pieces and write the numbers next to the size.</li>
<li>Write your exchange rule in one line and put it in your bio.</li>
<li>Save the “detail + next step” reply for size, color and shipping in your phone's notes.</li>
</ol>
"""}},
 {"id": "apartados", "iso": "2026-12-21", "reel": "apartados",
  "slug": {"es": "como-apartar-por-mensaje/", "en": "how-to-hold-items-by-dm/"},
  "tema": {"es": "Vender por DM", "en": "Selling by DM"},
  "min": 4,
  "about": ["neuri.bots"],
  "fuentes": [F_NB],
  "es": {
   "title": "«¿Me lo apartas?»: cómo apartar por mensaje, con 5 respuestas para copiar",
   "seo": "Cómo apartar por mensaje: reglas y respuestas",
   "desc": "Tres reglas para apartar por Instagram, Facebook o WhatsApp, cinco respuestas para copiar y qué hacer cuando no pasan por la pieza que les guardaste.",
   "lead": "«¿Me lo apartas?» es de los mejores mensajes que te pueden llegar: alguien ya eligió. También sale caro cuando sale mal. La pieza se queda guardada, no se la vendes a nadie más y la persona nunca llega.",
   "body": """
<p>Aquí tienes tres reglas para apartar por mensaje, cinco respuestas para copiar y qué hacer cuando no pasan. Los productos, precios y pláticas son ejemplos inventados.</p>
<h2>Decide tus reglas antes de que te pregunten</h2>
<p>Un apartado sin reglas se vuelve un «luego te digo». Contesta esto una vez y úsalo igual con todos:</p>
<ul>
<li><b>¿Por cuánto tiempo?</b> Un plazo corto y con hora: «hasta mañana a las 6 pm». «Unos días» no es un plazo.</li>
<li><b>¿Pides anticipo?</b> En piezas caras o únicas, un anticipo hace que la persona sí venga. Di desde el principio cuánto es, cómo se paga y si se devuelve o no.</li>
<li><b>¿Qué pasa si no llega?</b> «Si no pasas antes de las 6, la pieza vuelve a estar a la venta.» Decirlo al apartar te ahorra la plática incómoda de después.</li>
</ul>
<p>Escríbelo en un solo renglón, porque lo vas a repetir muchas veces. Por ejemplo, con números inventados: «Aparto 24 horas sin anticipo. Piezas de más de US$100, con US$20 de anticipo.»</p>
<h2>Cinco respuestas para copiar</h2>
<p>Cambia la pieza, la hora y el precio por los tuyos. Son ejemplos con números inventados.</p>
<ul>
<li><b>Apartado simple:</b> «¡Claro! Te aparto el vestido azul talla M hasta mañana a las 6 pm. ¿Pasas por él o te lo envío?»</li>
<li><b>Con anticipo:</b> «Te lo aparto con US$20 de anticipo, que se descuentan de los US$85. En cuanto me llegue, queda a tu nombre.»</li>
<li><b>Recordatorio:</b> «¡Hola! Tu chamarra sigue apartada hasta hoy a las 6 pm. ¿Todavía pasas?»</li>
<li><b>Se venció:</b> «Tu apartado se venció ayer y la pieza volvió a la venta. Si todavía la quieres, te la aparto otra vez hoy.»</li>
<li><b>Ya la apartó alguien más:</b> «Esa está apartada hasta las 6 pm. Si la liberan, te aviso primero. ¿Te mando opciones parecidas?»</li>
</ul>
<p>Todas dicen qué se aparta, hasta cuándo y qué sigue. Si falta una de las tres cosas, el apartado se vuelve un pendiente más.</p>
<h2>Lleva la cuenta en un solo lugar</h2>
<p>Lo que cuesta es acordarte de qué apartaste, para quién y hasta cuándo, con pláticas abiertas en Instagram, Facebook y WhatsApp a la vez.</p>
<p>Una columna «apartado hasta» en tu hoja de productos ya ayuda mucho. Lo importante es que todo esté en un mismo lugar y que lo revises cada mañana, antes de publicar piezas nuevas.</p>
<h2>Los apartados de la madrugada</h2>
<p>Mucha gente aparta de noche, viendo publicaciones antes de dormir. Si le contestas hasta la mañana, puede que ya le haya escrito a otro vendedor.</p>
<p>Para eso está <a href="/sigue-disponible/">neuri.bots</a>. Contesta en segundos el «¿me lo apartas?» en Instagram, Messenger y WhatsApp, también de madrugada. En tu alta escribes cómo apartas y el asistente se lo dice a quien te pida apartar algo; si lo dejas vacío, aparta 24 horas. Cada plática queda etiquetada en Mi asistente, así que en la mañana ves de un vistazo quién apartó. Y si le preguntan algo que no sabe, te lo pasa a ti.</p>
<p>Viene desde el plan Básico, de US$49 al mes con precio fijo. Si además del apartado te piden descuento, <a href="/sigue-disponible/newsroom/como-responder-regateo/">aquí tienes qué contestar al «¿cuánto es lo menos?»</a>.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Escribe tu regla de apartado en un renglón: cuánto tiempo, si pides anticipo y qué pasa si no llegan.</li>
<li>Guarda en las notas de tu celular la respuesta de apartado simple y la de «se venció».</li>
<li>Revisa lo que tienes apartado hoy y mándale un recordatorio a quien se le vence.</li>
</ol>
"""},
  "en": {
   "title": "“Can you hold it for me?” How to hold items by DM, with 5 replies to copy",
   "seo": "How to hold items for customers by DM",
   "desc": "Three rules for holding items on Instagram, Facebook or WhatsApp, five replies you can copy, and what to do when buyers don't show up for what you saved.",
   "lead": "“Can you hold it for me?” is one of the best messages you can get, because someone already picked. It's also costly when it goes wrong. The item sits on the shelf, you can't sell it to anyone else, and the buyer never shows.",
   "body": """
<p>Here are three rules for holding items by DM, five replies you can copy, and what to do when people don't come. The items, prices and chats are made-up examples.</p>
<h2>Set your rules before anyone asks</h2>
<p>A hold with no rules turns into “I'll let you know.” Answer these once and use them the same way with everyone:</p>
<ul>
<li><b>For how long?</b> A short window with a time on it: “until 6 pm tomorrow.” “A few days” isn't a deadline.</li>
<li><b>Do you take a deposit?</b> For pricey or one-of-a-kind items, a deposit makes people actually come. Say up front how much, how they pay it and whether it's refundable.</li>
<li><b>What if they don't show?</b> “If you can't make it by 6, it goes back up for sale.” Saying it when you hold the item saves you the awkward chat later.</li>
</ul>
<p>Keep it to one line, since you'll repeat it a lot. For example, with made-up numbers: “I hold items for 24 hours, no deposit. Over US$100, I take a US$20 deposit.”</p>
<h2>Five replies you can copy</h2>
<p>Swap in your own item, time and price. These are examples with made-up numbers.</p>
<ul>
<li><b>Simple hold:</b> “Sure! I'll hold the blue dress in a medium until 6 pm tomorrow. Do you want to pick it up, or should I ship it?”</li>
<li><b>With a deposit:</b> “I can hold it with a US$20 deposit, which comes off the US$85. As soon as it comes through, it's yours.”</li>
<li><b>Reminder:</b> “Hi! Your jacket is still on hold until 6 pm today. Are you still coming by?”</li>
<li><b>Hold expired:</b> “Your hold ended yesterday and the item went back up for sale. If you still want it, I can hold it again today.”</li>
<li><b>Someone else has it:</b> “That one's on hold until 6 pm. If it frees up, you'll hear from me first. Want me to send similar ones?”</li>
</ul>
<p>Each one says what's on hold, until when, and what happens next. Leave out any of those three and the hold turns into one more loose end.</p>
<h2>Keep track in one place</h2>
<p>The hard part is remembering what you held, for whom and until when, especially with chats open on Instagram, Facebook and WhatsApp at the same time.</p>
<p>An “on hold until” column in your product sheet goes a long way. What matters is that it all lives in one place and you check it every morning, before you post anything new.</p>
<h2>The 2 am holds</h2>
<p>Lots of people ask for holds at night, scrolling before bed. If you only answer in the morning, they may have already messaged another seller.</p>
<p>That's where <a href="/en/still-available/">neuri.bots</a> comes in. It answers “can you hold it?” in seconds on Instagram, Messenger and WhatsApp, including in the middle of the night. When you sign up, you write how you hold items, and the assistant tells that to anyone who asks; leave it blank and it holds for 24 hours. Every chat gets a tag in My assistant, so in the morning you can see at a glance who put something on hold. And if someone asks something it doesn't know, it passes it to you.</p>
<p>It's included in the Basic plan, a flat US$49 a month. If the buyer also asks for a discount, <a href="/en/still-available/newsroom/how-to-answer-lowball-offers/">here's how to answer “what's your lowest?”</a></p>
<h2>Start today</h2>
<ol>
<li>Write your hold rule in one line: how long, whether you take a deposit, and what happens if they don't show.</li>
<li>Save the simple-hold reply and the expired-hold reply in your phone's notes.</li>
<li>Look at what you have on hold today and send a reminder to anyone whose hold ends today.</li>
</ol>
"""}},
 {"id": "ia-propia", "iso": "2026-12-20", "reel": "ia",
  # Carrusel del 22-dic; cambiar al reel cuando salga (programado 24-dic).
  "posts": {"Instagram": "https://www.instagram.com/reel/DhV_P-SBTyQ/"},
  "slug": {"es": "bot-instagram-con-ia/", "en": "instagram-bot-with-ai/"},
  "tema": {"es": "Cómo funciona", "en": "How it works"},
  "min": 4,
  "about": ["neuri.bots", "ChatGPT", "Claude"],
  "fuentes": [F_CL_CON, F_NB_IA],
  "es": {
   "title": "¿ChatGPT puede contestar tus mensajes de Instagram? Dos formas de usarlo en tu negocio",
   "seo": "ChatGPT para contestar mensajes de Instagram",
   "desc": "Con tu IA puedes redactar respuestas y pegarlas tú, o armar un asistente que las mande desde tu cuenta. Qué pedirle, qué tener listo y qué nunca darle.",
   "lead": "ChatGPT te escribe una buena respuesta en segundos. Luego hay que copiarla, abrir Instagram y pegarla, y así con cada cliente. Puedes usarlo de ese modo, o pedirle que te arme un asistente que conteste desde tu cuenta.",
   "body": """
<p>Lo mismo vale para Claude. Si ya platicas con alguno de los dos, tienes la mitad del camino. Los negocios y datos de abajo son ejemplos inventados.</p>
<h2>Forma 1: la IA redacta y tú pegas</h2>
<p>Sirve desde hoy y no conectas nada. Copia este texto, cambia lo que está entre corchetes y pégalo en tu chat:</p>
<ul>
<li>«Ayúdame a contestar los mensajes de mi negocio: [muebles usados en Phoenix]. Usa solo esta lista de precios, entregas y horario: [pégala aquí]. Contesta corto y en el idioma del cliente. Si te falta un dato, dime cuál es y no lo inventes.»</li>
</ul>
<p>La última frase es la que más te cuida. Sin ella, la respuesta puede traer un precio que tú nunca diste. Y cuando pegues el mensaje de un cliente, quítale el nombre, el teléfono y la dirección.</p>
<p>El límite eres tú: si estás manejando o dormido, nadie copia ni pega.</p>
<h2>Forma 2: la IA te arma un asistente que contesta</h2>
<p>Para que una respuesta salga de tu cuenta hace falta un servicio conectado a Instagram. <a href="/sigue-disponible/">neuri.bots</a> hace esa parte con la conexión oficial de Meta, y lo puedes armar platicando con tu propia IA. Le das este link:</p>
<p><b>https://sd.neuri.tech/mcp</b></p>
<ul>
<li><b>En Claude:</b> en la página de conectores toca «Add», luego «Add custom connector», y pega el link. Su centro de ayuda dice que el plan gratis permite un conector propio (a 20 de diciembre de 2026).</li>
<li><b>En ChatGPT:</b> se hace desde la computadora y depende de tu plan. <a href="https://sd.neuri.tech/ia?lang=es">Esta página</a> te lleva paso a paso.</li>
</ul>
<p>Entras con tu correo y un código de 6 dígitos. Después le hablas normal:</p>
<ol>
<li>«Da de alta mi tienda: vendo muebles usados en Phoenix y entrego los sábados.»</li>
<li>«Usa esta hoja de Google como mi catálogo.»</li>
<li>«¿Ya está contestando?»</li>
</ol>
<p>Nada se prende sin tu sí. Cuando lo conectas, contesta en Instagram, Messenger y WhatsApp con los precios de tu hoja, en español o en inglés. Le avisa al cliente que habla con un asistente automático, y lo que no sabe te lo pasa a ti.</p>
<h2>Qué tener listo antes de empezar</h2>
<ul>
<li>Una hoja con tus productos o servicios y su precio, uno por renglón: mesa de centro, US$95; ropero blanco, US$180; espejo dorado, US$70 (números inventados). <a href="/sigue-disponible/hoja/">Así se publica para que el asistente la lea</a>.</li>
<li>Tu horario, dónde entregas y cómo cobras. Por ejemplo: «Entrego los sábados en Phoenix. Me pagas en efectivo o con tarjeta.»</li>
<li>Las cinco preguntas que más te hacen, con la respuesta que tú darías. En una tienda de muebles pueden ser «¿sigue disponible?», «¿cuánto es lo menos?», «¿dónde entregas?», «¿me lo apartas?» y «¿hacen envíos?».</li>
</ul>
<h2>Lo que nunca escribes en el chat</h2>
<p>Contraseñas, números de tarjeta y datos personales de tus clientes. Conecta solo servicios en los que confías y lee cada permiso antes de aceptarlo. También revisa las primeras conversaciones: una IA se puede equivocar. A neuri.bots lo pausas con un toque.</p>
<h2>¿Cuál elegir?</h2>
<p>Si te llegan pocos mensajes y los contestas el mismo día, la forma 1 te puede bastar. Si te escriben mientras trabajas o duermes, la forma 2 te quita el copiar y pegar. neuri.bots cuesta desde US$49 al mes, precio fijo: Neuri no cobra por mensaje. Tu plan de ChatGPT o Claude, si pagas uno, va aparte.</p>
<p>¿No usas ninguna IA? También lo armas con un formulario. Y si quieres ver por qué un bot de palabras clave se atora con «oye cuanto sale el de la foto», <a href="/sigue-disponible/newsroom/palabras-clave-vs-ia/">lo explicamos aquí</a>.</p>
"""},
  "en": {
   "title": "Can ChatGPT answer your Instagram DMs? Two ways to use it in your business",
   "seo": "Can ChatGPT answer Instagram DMs?",
   "desc": "Your AI can draft replies for you to paste, or help you set up an assistant that sends them from your account. What to ask, have ready and keep private.",
   "lead": "ChatGPT can write a good reply in seconds. Then you have to copy it, open Instagram and paste it, once per customer. You can work that way, or you can ask it to set up an assistant that replies from your account.",
   "body": """
<p>The same goes for Claude. If you already chat with either one, you're halfway there. The businesses and details below are made-up examples.</p>
<h2>Option 1: the AI drafts, you paste</h2>
<p>This works today and there's nothing to connect. Copy the text, change what's in brackets and paste it into your chat:</p>
<ul>
<li>“Help me answer messages for my business: [used furniture in Phoenix]. Only use this list of prices, delivery details and hours: [paste it here]. Keep replies short and in the customer's language. If you're missing a detail, tell me which one and don't make it up.”</li>
</ul>
<p>That last sentence protects you the most. Without it, a reply could include a price you never gave. And when you paste in a customer's message, take out their name, phone number and address.</p>
<p>The catch is that it needs you there. While you're driving or asleep, nobody is copying and pasting.</p>
<h2>Option 2: the AI sets up an assistant that replies</h2>
<p>For a reply to go out from your account, you need a service connected to Instagram. <a href="/en/still-available/">neuri.bots</a> handles that part through Meta's official connection, and you can set it up by chatting with your own AI. You give it this link:</p>
<p><b>https://sd.neuri.tech/mcp</b></p>
<ul>
<li><b>In Claude:</b> on the connectors page, click “Add,” then “Add custom connector,” and paste the link. Its help center says the free plan allows one custom connector (as of December 20, 2026).</li>
<li><b>In ChatGPT:</b> you do it from a computer, and it depends on your plan. <a href="https://sd.neuri.tech/ia?lang=en">This page</a> walks you through it.</li>
</ul>
<p>You sign in with your email and a 6-digit code. After that, just talk to it:</p>
<ol>
<li>“Sign up my shop: I sell used furniture in Phoenix and deliver on Saturdays.”</li>
<li>“Use this Google Sheet as my catalog.”</li>
<li>“Is it answering yet?”</li>
</ol>
<p>Nothing turns on until you say yes. Once connected, it answers on Instagram, Messenger and WhatsApp with the prices from your sheet, in English or Spanish. It tells customers they're talking to an automated assistant, and it passes you anything it doesn't know.</p>
<h2>What to have ready</h2>
<ul>
<li>A sheet with your products or services and their prices, one per row: coffee table, US$95; white dresser, US$180; gold mirror, US$70 (made-up numbers). <a href="/en/still-available/sheet/">Here's how to publish it so the assistant can read it</a>.</li>
<li>Your hours, where you deliver and how you take payment. For example: “I deliver in Phoenix on Saturdays. Cash or card both work.”</li>
<li>The five questions you get most, with the answers you'd give. For a furniture shop that might be “still available?”, “what's your lowest?”, “where do you deliver?”, “can you hold it?” and “do you ship?”</li>
</ul>
<h2>What never goes in the chat</h2>
<p>Passwords, card numbers and your customers' personal details. Only connect services you trust, and read each permission before you accept it. Check the first few conversations too, because an AI can get things wrong. You can pause neuri.bots with one tap.</p>
<h2>Which one should you pick?</h2>
<p>If you get a handful of messages and answer them the same day, option 1 may be all you need. If people write while you're working or asleep, option 2 ends the copying and pasting. neuri.bots starts at US$49 a month, a flat price, and Neuri doesn't charge per message. Your ChatGPT or Claude plan, if you pay for one, is separate.</p>
<p>Don't use any AI? You can set it up with a form instead. And if you're wondering why a keyword bot gets stuck on “hey how much is the one in the pic,” <a href="/en/still-available/newsroom/keywords-vs-ai/">we explain it here</a>.</p>
"""}},
 {"id": "citas", "iso": "2026-12-19", "reel": "citas",
  "posts": {"Instagram": "https://www.instagram.com/reel/DhMZZaXC-JO/",
            "TikTok": "https://www.tiktok.com/@neuri.bots/video/7721423732341886238"},
  "slug": {"es": "agendar-citas-por-instagram/", "en": "book-appointments-on-instagram/"},
  "tema": {"es": "Uñas y barberías", "en": "Nails and barbers"},
  "min": 4,
  "about": ["neuri.bots"],
  "fuentes": [],
  "es": {
   "title": "«¿Tienes lugar el sábado?»: 7 mensajes para agendar citas por Instagram",
   "seo": "Cómo agendar citas por Instagram: 7 mensajes",
   "desc": "Siete mensajes para copiar si haces uñas, pestañas o cortes: ofrecer horas, dar precio, pedir anticipo, confirmar, recordar y qué decir si ya estás lleno.",
   "lead": "«¿Tienes lugar el sábado?» Si contestas «sí», la cita todavía no existe: faltan la hora, el servicio y el precio. Estos siete mensajes sirven para agendar citas por Instagram con menos vueltas, sea que hagas uñas, pestañas o cortes.",
   "body": """
<p>Los servicios, horarios y precios son ejemplos con números inventados. Cámbialos por los tuyos.</p>
<h2>Ofrece horas, no un «sí»</h2>
<p>Con «sí, ¿a qué hora puedes?» el cliente tiene que adivinar tu agenda. Si le das dos o tres horas libres, solo escoge.</p>
<ul>
<li><b>1. Preguntan por un día:</b> «¡Hola! El sábado tengo 10:00, 12:30 y 4:00. ¿Cuál te queda y qué servicio quieres?»</li>
<li><b>2. Preguntan el precio:</b> «El gel está en US$45 y toma como hora y media. El sábado tengo 12:30 o 4:00. ¿Te aparto una?»</li>
</ul>
<p>Pon la duración junto al precio. Quien tiene una hora de comida necesita ese dato antes de apartar.</p>
<h2>Si pides anticipo, explica las reglas antes</h2>
<ul>
<li><b>3. Anticipo:</b> «Para apartar tu lugar pido US$15, que se descuentan del total. Si necesitas cambiar la cita, avísame un día antes y lo paso a la nueva fecha. ¿Te mando el link?»</li>
</ul>
<p>Decide tus reglas primero: cuánto pides, hasta cuándo se puede cambiar y qué pasa si no llegan. Escríbelas igual para todos y mándalas antes de cobrar, no después.</p>
<h2>Confirma con todos los datos en un solo mensaje</h2>
<ul>
<li><b>4. Confirmación:</b> «Listo, Andrea: gel, sábado 12:30, US$45. Estoy en la calle 7, local 4. Si algo cambia, escríbeme por aquí.»</li>
<li><b>5. Recordatorio, un día antes:</b> «¡Hola, Andrea! Te espero mañana a las 12:30 para tu gel. ¿Todo bien con la hora?»</li>
</ul>
<p>Servicio, día, hora, precio y dirección. Así nadie tiene que buscar hacia arriba en el chat, ni tu cliente ni tú.</p>
<h2>Cuando ya estás lleno o te cancelan</h2>
<ul>
<li><b>6. Día lleno:</b> «El sábado ya no tengo lugar. Tengo el viernes a las 5:00 o el martes a las 11:00. Si prefieres el sábado, te anoto y te aviso si se libera.»</li>
<li><b>7. Se liberó un lugar:</b> «Se abrió el sábado a las 4:00. ¿Lo quieres? Te lo guardo hasta las 6 de hoy.»</li>
</ul>
<p>El séptimo solo funciona si llevas la lista. Una nota en el celular con nombre, servicio y día es suficiente para empezar.</p>
<h2>¿Y cuando tienes las manos ocupadas?</h2>
<p>Estos mensajes los mandas tú. Si recibes pocos al día, guárdalos en tus notas y con eso te puede bastar.</p>
<p>El problema llega cuando te escriben a media aplicación o a medio corte. Para eso está <a href="/sigue-disponible/citas/">neuri.bots para citas</a>:</p>
<ul>
<li>Ofrece tres horas de tu agenda y aparta la que el cliente escoja. No ofrece una que ya tenga cita.</li>
<li>Si el día está lleno, anota a la persona y le ofrece el lugar que se libere. También cambia o cancela citas por chat.</li>
<li>Si quieres anticipo, manda tu propio link de pago. El dinero va directo a ti y tú marcas cuándo llegó.</li>
<li>Te avisa por correo de cada cita nueva, cambiada o cancelada. Lo que no sabe contestar te lo pasa.</li>
</ul>
<p>También manda recordatorios, con un límite: salen solo dentro de las 24 horas que Meta permite después del último mensaje de tu cliente. Si apartó hace una semana y no ha vuelto a escribir, mándale tú el mensaje 5.</p>
<p>La agenda y los recordatorios vienen en el plan Pro, de US$69 al mes, precio fijo sin cobro por mensaje. Contesta en español y en inglés, y le avisa al cliente que habla con un asistente automático. Los detalles están en <a href="/sigue-disponible/">la página de neuri.bots</a>.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Anota cada servicio con su precio y su duración.</li>
<li>Guarda los mensajes 1, 4 y 6 con tus datos.</li>
<li>Busca a quien te preguntó por un día esta semana y se quedó sin hora. Mándale dos opciones.</li>
</ol>
<p>¿También te escriben por WhatsApp? Aquí hay <a href="/sigue-disponible/newsroom/mensajes-whatsapp-business/">ocho mensajes de bienvenida, ausencia y precios</a>.</p>
"""},
  "en": {
   "title": "“Any openings Saturday?” 7 messages for booking appointments on Instagram",
   "seo": "How to book appointments on Instagram DMs",
   "desc": "Seven messages to copy if you do nails, lashes or haircuts: offering times, giving a price, asking for a deposit, confirming, and what to say when you're full.",
   "lead": "“Any openings Saturday?” If you answer “yes,” you still don't have an appointment. You need a time, a service and a price. These seven messages help you book appointments on Instagram with less back and forth, whether you do nails, lashes or haircuts.",
   "body": """
<p>Services, times and prices are examples with made-up numbers. Swap in your own.</p>
<h2>Offer times instead of a “yes”</h2>
<p>“Yes, what time works for you?” makes the client guess your schedule. Give them two or three open times and all they have to do is pick.</p>
<ul>
<li><b>1. They ask about a day:</b> “Hi! Saturday I have 10:00, 12:30 and 4:00. Which one works, and what are you getting done?”</li>
<li><b>2. They ask the price:</b> “Gel is US$45 and takes about an hour and a half. Saturday I have 12:30 or 4:00. Want me to hold one?”</li>
</ul>
<p>Put the length next to the price. Someone coming in on a lunch break needs to know that before they book.</p>
<h2>If you take a deposit, explain the rules first</h2>
<ul>
<li><b>3. Deposit:</b> “I ask for US$15 to hold your spot, and it comes off your total. If you need to move it, tell me the day before and I'll apply it to the new date. Want the link?”</li>
</ul>
<p>Settle your rules ahead of time: how much you ask for, how late someone can reschedule, and what happens if they don't show. Use the same wording for everyone, and send it before you charge.</p>
<h2>Confirm everything in one message</h2>
<ul>
<li><b>4. Confirmation:</b> “You're set, Andrea: gel, Saturday at 12:30, US$45. I'm on 7th Street, suite 4. If anything changes, message me here.”</li>
<li><b>5. Reminder, the day before:</b> “Hi Andrea! See you tomorrow at 12:30 for your gel. Does that time still work?”</li>
</ul>
<p>Service, day, time, price and address. Nobody has to scroll back through the chat to find them, and that includes you.</p>
<h2>When you're full, or someone cancels</h2>
<ul>
<li><b>6. Full day:</b> “I'm booked up Saturday. I have Friday at 5:00 or Tuesday at 11:00. If you'd rather have Saturday, I'll put you on my list and let you know if something opens.”</li>
<li><b>7. A spot opened:</b> “Saturday at 4:00 just opened up. Do you want it? I can hold it until 6 tonight.”</li>
</ul>
<p>Number seven only works if you keep the list. A note on your phone with the name, service and day is enough to start.</p>
<h2>What about when your hands are full?</h2>
<p>You send these messages yourself. If you only get a few a day, save them in your notes and that may be all you need.</p>
<p>It gets harder when people write while you're in the middle of a set or a fade. That's what <a href="/en/still-available/appointments/">neuri.bots for appointments</a> is for:</p>
<ul>
<li>It offers three times from your schedule and holds the one the client picks. It doesn't offer a slot that's already booked.</li>
<li>If the day is full, it puts them on a waitlist and offers the spot that opens up. Clients can also reschedule or cancel by chat.</li>
<li>If you want a deposit, it sends your own payment link. The money goes straight to you, and you mark when it arrives.</li>
<li>It emails you about every new, changed or canceled appointment, and passes you anything it can't answer.</li>
</ul>
<p>It sends reminders too, with one limit: they only go out within the 24 hours Meta allows after your client's last message. If someone booked a week ago and hasn't written since, send message 5 yourself.</p>
<p>Booking and reminders come with the Pro plan, US$69 a month, a flat price with no per-message charge. It answers in English and Spanish and tells clients they're talking to an automated assistant. The details are on <a href="/en/still-available/">the neuri.bots page</a>.</p>
<h2>Start today</h2>
<ol>
<li>Write down each service with its price and how long it takes.</li>
<li>Save messages 1, 4 and 6 with your own details.</li>
<li>Find someone who asked about a day this week and never got a time. Send them two options.</li>
</ol>
<p>Do clients write to you on WhatsApp too? Here are <a href="/en/still-available/newsroom/whatsapp-business-messages/">eight greeting, away and price messages</a>.</p>
"""}},
 {"id": "wa-mensajes", "iso": "2026-12-18", "reel": "mensajes",
  # Reel del 22-dic (Instagram).
  "posts": {"Instagram": "https://www.instagram.com/reel/DhQ1unLnng-/"},
  "slug": {"es": "mensajes-whatsapp-business/", "en": "whatsapp-business-messages/"},
  "tema": {"es": "Vender por DM", "en": "Selling by DM"},
  "min": 4,
  "about": ["WhatsApp Business", "neuri.bots"],
  "fuentes": [F_WA_AUTO, F_WA_AUSENCIA, F_WA_RAPIDAS],
  "es": {
   "title": "Mensajes para WhatsApp Business: 8 ejemplos de bienvenida, ausencia y precios para copiar",
   "seo": "Mensaje de bienvenida WhatsApp Business: ejemplos",
   "desc": "Ocho mensajes listos para copiar en WhatsApp Business: bienvenida, ausencia y respuestas rápidas. Dónde se activan y qué hacer con lo que no contestan.",
   "lead": "«¡Hola! Gracias por escribirnos, en breve te atendemos.» Tu cliente preguntó un precio y eso no es un precio. Aquí van ocho mensajes para WhatsApp Business que sí adelantan la venta, listos para copiar.",
   "body": """
<p>Los nombres, horarios y precios son ejemplos con datos y números inventados. Cámbialos por los tuyos.</p>
<h2>Mensaje de bienvenida: 2 ejemplos</h2>
<p>Es el saludo automático para clientes nuevos. Se activa en <b>Herramientas &gt; Mensaje de bienvenida</b>. Úsalo para pedir el dato que te falta y así te ahorras una vuelta.</p>
<ul>
<li><b>Tienda:</b> «¡Hola! Soy Mariana, de Tienda de Mariana. Mándame la foto de lo que te gustó y tu talla, y te digo precio y entrega.»</li>
<li><b>Citas:</b> «¡Hola! Para apartarte lugar dime qué servicio quieres, qué día y si prefieres mañana o tarde. Uñas en gel desde US$40.»</li>
</ul>
<h2>Mensaje de ausencia: 3 ejemplos</h2>
<p>Sale cuando no estás. Está en <b>Herramientas &gt; Mensaje de ausencia</b>, y puede salir todo el tiempo, en un periodo que tú elijas o solo fuera de tu horario. Esa última opción aparece si ya pusiste tu horario en el perfil del negocio. También eliges quién lo recibe.</p>
<ul>
<li><b>De noche:</b> «Ya cerramos por hoy. Abrimos mañana a las 10 am. Déjame tu pregunta y te contesto antes de las 11.»</li>
<li><b>Días cerrados:</b> «Cerramos el 24 y 25 de diciembre. Los pedidos que lleguen esos días los confirmo el 26 por la mañana.»</li>
<li><b>Con las manos ocupadas:</b> «Estoy atendiendo a un cliente. Contesto mensajes a la 1 y a las 5. Si es para hoy, escribe HOY y te busco primero.»</li>
</ul>
<p>Promete una hora solo si la vas a cumplir. Si dices «antes de las 11» y contestas a las 4, hubiera sido mejor no poner hora.</p>
<h2>Respuestas rápidas: 3 ejemplos</h2>
<p>Son textos guardados que tú mandas con un atajo: escribes «/» en el chat y eliges. Se crean en <b>Herramientas &gt; Respuestas rápidas</b> y puedes guardar hasta 50.</p>
<ul>
<li><b>/precio:</b> «La docena está en US$18 y la media en US$10. ¿Para qué día la quieres?»</li>
<li><b>/entrega:</b> «Entrego en tu zona de lunes a sábado, de 5 a 8 pm, por US$5. También puedes recoger sin costo. ¿Qué te queda mejor?»</li>
<li><b>/pago:</b> «Acepto efectivo y Zelle. Con la mitad te lo aparto y el resto lo pagas al recibir.»</li>
</ul>
<p>Los tres terminan en un siguiente paso o en una condición clara. Así el cliente sabe qué contestar.</p>
<h2>Lo que estos mensajes no hacen</h2>
<p>La bienvenida y la ausencia son textos fijos: quien pregunta «¿tienes en negro?» recibe lo mismo que quien pregunta «¿dónde estás?». Las respuestas rápidas sí contestan la pregunta, pero alguien tiene que abrir el chat y mandarlas.</p>
<p>Si te llegan pocos mensajes y casi siempre traes el celular a la mano, con esto te puede bastar. Empieza por aquí.</p>
<p>Si se te juntan mientras trabajas o duermes, ahí entra <a href="/sigue-disponible/">neuri.bots</a>. Lee la pregunta y contesta en segundos con los precios, horarios y entregas de tu hoja, en español o en inglés. Le avisa al cliente que habla con un asistente automático. Lo que no sabe te lo pasa a ti, y lo pausas con un toque. Funciona en WhatsApp, Instagram, Messenger y comentarios de TikTok por un precio fijo desde US$49 al mes. En WhatsApp, Meta puede cobrar algunos mensajes; ese cobro va en tu cuenta de WhatsApp Business.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Pon tu horario en el perfil del negocio y activa el mensaje de ausencia fuera de ese horario.</li>
<li>Abre tus últimos 20 chats y anota las tres preguntas que más se repiten. Esas son tus primeras respuestas rápidas.</li>
<li>Escríbete desde otro teléfono y lee lo que recibe tu cliente.</li>
</ol>
<p>¿Una de esas tres preguntas es «¿cuánto es lo menos?»? Tenemos <a href="/sigue-disponible/newsroom/como-responder-regateo/">seis respuestas para el regateo</a>.</p>
"""},
  "en": {
   "title": "WhatsApp Business messages: 8 greeting, away and price replies you can copy",
   "seo": "WhatsApp Business greeting message examples",
   "desc": "Eight messages you can copy into WhatsApp Business: greetings, away messages and quick replies. Where to turn each one on, and what to do about the rest.",
   "lead": "“Hi! Thanks for reaching out, we'll be with you shortly.” Your customer asked for a price, and that isn't one. Here are eight WhatsApp Business messages that move the sale along, ready to copy.",
   "body": """
<p>Names, hours and prices are examples with made-up details and numbers. Swap in your own.</p>
<h2>Greeting message: 2 examples</h2>
<p>This is the automatic hello for new customers. Turn it on in <b>Tools &gt; Greeting message</b>. Use it to ask for the one detail you always end up asking for anyway.</p>
<ul>
<li><b>Shop:</b> “Hi! This is Mariana from Mariana's Shop. Send me a photo of what you liked and your size, and I'll get you price and delivery.”</li>
<li><b>Appointments:</b> “Hi! To save you a spot, tell me which service, which day, and morning or afternoon. Gel nails start at US$40.”</li>
</ul>
<h2>Away message: 3 examples</h2>
<p>This one goes out when you can't answer. It's in <b>Tools &gt; Away message</b>, and you can schedule it for all the time, for a period you pick, or only outside business hours. That last option shows up once your hours are in your business profile. You also choose who gets it.</p>
<ul>
<li><b>At night:</b> “We're closed for today and open at 10 am tomorrow. Leave your question and I'll answer before 11.”</li>
<li><b>Days off:</b> “We're closed December 24 and 25. I'll confirm any orders from those days on the morning of the 26th.”</li>
<li><b>Hands full:</b> “I'm with a customer right now. I check messages at 1 and at 5. If you need it today, write TODAY and I'll get to you first.”</li>
</ul>
<p>Only promise a time you'll keep. If you say “before 11” and answer at 4, you'd have been better off not giving a time.</p>
<h2>Quick replies: 3 examples</h2>
<p>These are saved messages you send with a shortcut: type “/” in the chat and pick one. Create them in <b>Tools &gt; Quick replies</b>. You can save up to 50.</p>
<ul>
<li><b>/price:</b> “A dozen is US$18 and a half dozen is US$10. What day do you need them?”</li>
<li><b>/delivery:</b> “I deliver locally Monday to Saturday, 5 to 8 pm, for US$5. Pickup is free. Which works better for you?”</li>
<li><b>/payment:</b> “I take cash and Zelle. Half holds it for you, and you pay the rest when you get it.”</li>
</ul>
<p>Each one ends with a next step or a clear condition, so the customer knows what to say back.</p>
<h2>What these messages won't do</h2>
<p>Greeting and away messages are fixed text. Someone asking “do you have it in black?” gets the same words as someone asking “where are you located?” Quick replies do answer the question, but a person has to open the chat and send them.</p>
<p>If you only get a few messages and your phone is usually in your hand, this may be all you need. Start here.</p>
<p>If messages pile up while you work or sleep, that's the job <a href="/en/still-available/">neuri.bots</a> does. It reads the question and answers in seconds with the prices, hours and delivery details on your sheet, in English or Spanish. It tells customers they're talking to an automated assistant, hands you whatever it doesn't know, and pauses with one tap. It works on WhatsApp, Instagram, Messenger and TikTok comments for a flat price from US$49 a month. On WhatsApp, Meta may charge for some messages; that goes on your own WhatsApp Business account.</p>
<h2>Start today</h2>
<ol>
<li>Add your hours to your business profile and turn on the away message outside those hours.</li>
<li>Open your last 20 chats and write down the three questions that repeat most. Those are your first quick replies.</li>
<li>Message yourself from another phone and read what your customer gets.</li>
</ol>
<p>Is one of the three “what's your lowest?” Here are <a href="/en/still-available/newsroom/how-to-answer-lowball-offers/">six replies for lowball offers</a>.</p>
"""}},
 {"id": "regateo", "iso": "2026-12-17", "reel": "regateo",
  "posts": {"Instagram": "https://www.instagram.com/reel/DhYLkfSHAdO/"},
  "slug": {"es": "como-responder-regateo/", "en": "how-to-answer-lowball-offers/"},
  "tema": {"es": "Vender por DM", "en": "Selling by DM"},
  "min": 4,
  "about": ["neuri.bots"],
  "fuentes": [],
  "es": {
   "title": "«¿Cuánto es lo menos?»: qué contestar cuando te regatean por mensaje",
   "seo": "Cómo responder cuando te regatean por mensaje",
   "desc": "Seis respuestas para copiar cuando un cliente te pide descuento por DM, cómo fijar tu precio mínimo antes de contestar y qué hacer con los regateos de noche.",
   "lead": "Quien pregunta «¿cuánto es lo menos?» ya vio tu precio y sigue ahí: le interesa. Lo que contestes en ese mensaje decide si vendes, a cuánto y con qué ganancia.",
   "body": """
<h2>Fija tu precio mínimo antes de contestar</h2>
<p>Ejemplo con números inventados: vendes una chamarra en US$50 y a ti te cuesta US$30. Ganas US$20. Si la dejas en US$40, ganas US$10. Bajaste el precio 20 % y tu ganancia se fue a la mitad: ahora tienes que vender dos para ganar lo mismo.</p>
<p>Por eso conviene decidir el número con calma, no con el cliente esperando. Anota junto a cada producto hasta dónde puedes bajar. Si no puedes bajar nada, anótalo también.</p>
<h2>Seis respuestas para copiar</h2>
<p>Cambia los precios por los tuyos. Los de aquí son ejemplos con números inventados.</p>
<ul>
<li><b>Precio firme:</b> «¡Hola! El precio es US$50 y ya es el final. Incluye la entrega en tu zona. ¿Te la aparto?»</li>
<li><b>Descuento por llevar más:</b> «Por una, US$50. Si te llevas dos, te las dejo en US$90.»</li>
<li><b>Descuento a cambio de algo:</b> «Te la dejo en US$45 si pasas por ella hoy y pagas completo.»</li>
<li><b>Otra opción:</b> «Esa no la puedo bajar, pero tengo esta otra en US$35. ¿Te mando fotos?»</li>
<li><b>Oferta muy baja:</b> «Gracias por tu oferta. En US$20 no me sale, pero en US$45 sí te la dejo.»</li>
<li><b>Necesitas pensarlo:</b> «Déjame revisarlo y te confirmo hoy antes de las 6.» Y confirma antes de las 6.</li>
</ul>
<p>Casi todas terminan igual: con un precio claro y un siguiente paso. Un «no» solo cierra la plática. Un «no, pero tengo esto» la deja abierta.</p>
<h2>Tres errores que salen caros</h2>
<ul>
<li>Bajar el precio en el primer mensaje. El cliente va a pensar que todavía hay espacio.</li>
<li>Decir «es la última» cuando no lo es. Si la persona ve la misma pieza publicada al otro día, ya no te cree el precio tampoco.</li>
<li>Dar un precio distinto a cada quien sin motivo. La gente se platica lo que pagó. Si hay descuento, que tenga una razón que puedas explicar: dos piezas, pago hoy, recoger en persona.</li>
</ul>
<h2>El regateo de las 11 de la noche</h2>
<p>Estas preguntas también llegan cuando ya cerraste, y a veces vienen mezcladas: «¿sigue disponible?, ¿cuánto es lo menos?, ¿dónde entregas?». Dos de esas tres tienen respuesta fija. Solo una necesita que decidas tú.</p>
<p>Así lo reparte <a href="/sigue-disponible/">neuri.bots</a>. Contesta en segundos la disponibilidad, el precio y la entrega con la información de tu hoja. Si alguien regatea, le dice que el precio lo decides tú, te pasa la oferta y te avisa por correo y en Mi asistente. No negocia por ti ni inventa descuentos.</p>
<p>Si ya tienes un precio especial por dos piezas, ponlo en tu hoja como un producto más. Como el asistente <a href="/sigue-disponible/newsroom/palabras-clave-vs-ia/">lee el mensaje completo</a> y no busca una palabra exacta, tu cliente puede preguntar como le salga.</p>
<h2>Para empezar hoy</h2>
<ol>
<li>Escribe tu precio mínimo de los cinco productos que más te preguntan.</li>
<li>Guarda dos de las respuestas de arriba en las notas de tu celular, con tus precios.</li>
<li>Revisa los regateos que dejaste sin contestar esta semana y mándales una.</li>
</ol>
"""},
  "en": {
   "title": "“What's your lowest?” How to answer lowball offers in your DMs",
   "seo": "How to answer lowball offers in your DMs",
   "desc": "Six replies you can copy when a customer asks for a discount by DM, how to set your lowest price before you answer, and what to do with late-night haggling.",
   "lead": "Someone who asks “what's your lowest?” has seen your price and is still there. They're interested. Your next message decides whether you sell, for how much, and what you keep.",
   "body": """
<h2>Set your floor before you reply</h2>
<p>Example with made-up numbers: you sell a jacket for US$50 and it costs you US$30. You make US$20. Let it go for US$40 and you make US$10. The price dropped 20% and your profit dropped by half, so now you have to sell two to make the same money.</p>
<p>That's a number to pick when nobody is waiting on you. Next to each product, write down how low you can go. If the answer is “not at all,” write that down too.</p>
<h2>Six replies you can copy</h2>
<p>Swap in your own prices. These are examples with made-up numbers.</p>
<ul>
<li><b>Firm price:</b> “Hi! It's US$50, and that's my final price. Local delivery is included. Want me to hold it for you?”</li>
<li><b>Buy more, pay less:</b> “It's US$50 for one. Take two and I'll do US$90.”</li>
<li><b>Give a little, get a little:</b> “I can do US$45 if you pick it up today and pay in full.”</li>
<li><b>Offer something else:</b> “I can't go lower on that one, but I have this one for US$35. Want pictures?”</li>
<li><b>Very low offer:</b> “Thanks for the offer. I can't do US$20, but I can do US$45.”</li>
<li><b>You need a minute:</b> “Let me check and I'll get back to you today before 6.” Then get back to them before 6.</li>
</ul>
<p>Most of them end the same way, with a clear price and a next step. A plain “no” ends the chat. “No, but I have this” keeps it going.</p>
<h2>Three mistakes that cost you</h2>
<ul>
<li>Dropping your price in the first message. The buyer will figure there's still room.</li>
<li>Saying “it's the last one” when it isn't. If they see the same item posted the next day, they won't believe your price either.</li>
<li>Giving everyone a different price for no reason. People compare what they paid. If there's a discount, have a reason you can say out loud: two items, paying today, picking it up.</li>
</ul>
<h2>The 11 pm haggler</h2>
<p>These messages also land after you've closed, and sometimes they come bundled: “still available? what's your lowest? where do you deliver?” Two of those three have a set answer. Only one needs you.</p>
<p>That's how <a href="/en/still-available/">neuri.bots</a> splits the work. It answers availability, price and delivery in seconds, using the information on your sheet. If someone haggles, it tells them you decide the price, passes you the offer, and lets you know by email and in My assistant. It doesn't negotiate for you or make up discounts.</p>
<p>Already have a two-item price? Add it to your sheet as its own product. The assistant <a href="/en/still-available/newsroom/keywords-vs-ai/">reads the whole message</a> instead of hunting for an exact word, so customers can ask however they like.</p>
<h2>Start today</h2>
<ol>
<li>Write down your lowest price for the five products people ask about most.</li>
<li>Save two of the replies above in your phone's notes, with your prices in them.</li>
<li>Find the offers you left unanswered this week and send one back.</li>
</ol>
"""}},
 {"id": "precios", "iso": "2026-12-17", "reel": "precios",
  # Carrusel del 18-dic; cambiar al reel cuando salga (programado 21-dic).
  "posts": {"Instagram": "https://www.instagram.com/reel/DhN4XOyhGz_/",
            "TikTok": "https://www.tiktok.com/@neuri.bots/video/7720373009697099038",
            "Facebook": "https://www.facebook.com/1555055923316016/posts/1578107781010830"},
  "slug": {"es": "manychat-precios-2026/", "en": "manychat-pricing-2026/"},
  "tema": {"es": "Comparativa", "en": "Comparison"},
  "min": 5,
  "about": ["ManyChat", "neuri.bots"],
  "fuentes": [F_MC_PRO, F_MC_PLANES, F_MC_BLOG],
  "es": {
   "title": "ManyChat cambió sus precios en 2026: qué significa para tu negocio",
   "seo": "Precios de ManyChat 2026: qué cambió y cuánto cuesta",
   "desc": "ManyChat ahora cobra por contactos activos al mes. Te explicamos cómo funciona, cuánto puede subir tu factura en un mes bueno y qué alternativa tiene precio fijo.",
   "lead": "Desde 2026, ManyChat cobra según cuántas personas te escriben cada mes. El mes que un video se te hace viral, tu factura sube. Justo cuando más te escriben.",
   "body": """
<h2>Qué cambió</h2>
<p>ManyChat pasó a cinco planes (Free, Essential, Pro, Business y Advanced) y ahora cobra el plan <b>más</b> los contactos activos del mes. Un contacto activo es cualquier persona con la que tu bot platica ese mes. El conteo vuelve a cero cada mes, aunque pagues el año.</p>
<p>El plan Pro, el que incluye WhatsApp e IA, cuesta <b>US$39 al mes</b> (US$29 si pagas el año) e incluye hasta <b>2,500 contactos activos</b> y hasta 3 canales. Cada contacto arriba de eso cuesta <b>US$0.05</b>. Cada lugar extra en la bandeja cuesta US$25 al mes.</p>
<h2>Cuánto puede subir en un mes bueno</h2>
<p>Ejemplo con números inventados: tu tienda tiene un mes normal de 1,800 personas escribiendo. Pagas US$39. Un reel pega y ese mes te escriben 6,000. Si te quedas en Pro, son 3,500 contactos extra × US$0.05 = US$175, más los US$39 del plan: <b>US$214 ese mes</b>. Si ese mes subes al plan Business (US$99, hasta 7,500 contactos activos), pagas <b>US$99</b>.</p>
<p>ManyChat deja poner un tope de excedente y avisa cuando te acercas al límite. Ayuda, pero el tope significa que, al llegar, tu bot deja de atender a esa gente o te toca subir de plan.</p>
<h2>Cómo cobra neuri.bots</h2>
<p>neuri.bots cobra un precio fijo por negocio: <b>US$49 al mes</b> el Básico y US$69 el Pro. No cuenta contactos ni mensajes (hasta 1,000 mensajes al día por cuenta). El mes viral cuesta lo mismo que el mes tranquilo.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t"><tr><th scope="col"></th><th scope="col">ManyChat Pro</th><th scope="col">neuri.bots Básico</th></tr>
<tr><th scope="row">Precio base</th><td>US$39 al mes (US$29 pagando el año)</td><td>US$49 al mes</td></tr>
<tr><th scope="row">Contactos incluidos</th><td>2,500 activos al mes</td><td>Sin conteo de contactos</td></tr>
<tr><th scope="row">Contacto extra</th><td>US$0.05 c/u</td><td>No aplica</td></tr>
<tr><th scope="row">Mes con 6,000 personas</th><td>US$99 si subes a Business; US$214 si te quedas en Pro (ejemplo)</td><td>US$49</td></tr></table></div>
<h2>¿Entonces cuál?</h2>
<p>Si te escriben pocas personas y te gusta armar flujos, ManyChat puede salirte barato. Si vendes por DMs y tus meses suben y bajan, un precio fijo te deja crecer sin miedo a la factura. Para la comparación completa, lee <a href="/sigue-disponible/vs-manychat/">neuri.bots vs ManyChat</a>.</p>
"""},
  "en": {
   "title": "ManyChat changed its pricing in 2026: what it means for your business",
   "seo": "ManyChat pricing 2026: what changed, what it costs",
   "desc": "ManyChat now bills by monthly active contacts. Here's how it works, how much a good month can cost you, and which alternative charges a flat price.",
   "lead": "Since 2026, ManyChat bills by how many people message you each month. The month a video goes viral, your bill goes up. Right when the most people are writing.",
   "body": """
<h2>What changed</h2>
<p>ManyChat moved to five plans (Free, Essential, Pro, Business and Advanced) and now bills the plan <b>plus</b> the month's active contacts. An active contact is anyone your bot talks to that month. The count resets every month, even on annual billing.</p>
<p>Pro, the plan that includes WhatsApp and AI, costs <b>US$39 a month</b> (US$29 billed yearly) and includes up to <b>2,500 active contacts</b> and up to 3 channels. Each contact above that costs <b>US$0.05</b>. Each extra inbox seat costs US$25 a month.</p>
<h2>How much a good month can cost</h2>
<p>Example with made-up numbers: in a normal month 1,800 people message your shop. You pay US$39. A reel takes off and 6,000 people write that month. If you stay on Pro, that's 3,500 extra contacts × US$0.05 = US$175, plus the US$39 plan: <b>US$214 that month</b>. If you move up to the Business plan that month (US$99, up to 7,500 active contacts), you pay <b>US$99</b>.</p>
<p>ManyChat lets you set an overage cap and warns you as you near the limit. That helps, but a cap means that once you hit it, your bot stops serving those people or you move up a plan.</p>
<h2>How neuri.bots charges</h2>
<p>neuri.bots charges a flat price per business: <b>US$49 a month</b> for Basic and US$69 for Pro. It doesn't count contacts or messages (up to 1,000 messages a day per account). The viral month costs the same as the quiet one.</p>
<div class="nr-tw" tabindex="0" role="region" aria-label="Tabla"><table class="nr-t"><tr><th scope="col"></th><th scope="col">ManyChat Pro</th><th scope="col">neuri.bots Basic</th></tr>
<tr><th scope="row">Base price</th><td>US$39/month (US$29 billed yearly)</td><td>US$49/month</td></tr>
<tr><th scope="row">Contacts included</th><td>2,500 active per month</td><td>No contact count</td></tr>
<tr><th scope="row">Extra contact</th><td>US$0.05 each</td><td>Not applicable</td></tr>
<tr><th scope="row">Month with 6,000 people</th><td>US$99 if you move up to Business; US$214 if you stay on Pro (example)</td><td>US$49</td></tr></table></div>
<h2>So which one?</h2>
<p>If few people message you and you enjoy building flows, ManyChat can be cheap. If you sell through DMs and your months go up and down, a flat price lets you grow without fearing the bill. For the full comparison, read <a href="/en/still-available/vs-manychat/">neuri.bots vs ManyChat</a>.</p>
"""}},

 {"id": "ia", "iso": "2026-12-17", "reel": "palabras",
  # Reel del 19-dic.
  "posts": {"Instagram": "https://www.instagram.com/reel/DhIu0cLBf9L/",
            "TikTok": "https://www.tiktok.com/@neuri.bots/video/7720372534675328287",
            "Facebook": "https://www.facebook.com/reel/1169989555635402/"},
  "slug": {"es": "palabras-clave-vs-ia/", "en": "keywords-vs-ai/"},
  "tema": {"es": "Cómo funciona", "en": "How it works"},
  "min": 4,
  "about": ["neuri.bots", "ManyChat"],
  "fuentes": [F_MC_PRO],
  "es": {
   "title": "Tus clientes no escriben «PRECIO»: por qué los bots de palabras clave pierden ventas",
   "seo": "Bots de palabras clave vs. IA que entiende",
   "desc": "La gente escribe «cuanto sale», «precio?» o «how much». Un bot de palabras clave no los entiende. Así contesta una IA que lee el mensaje completo.",
   "lead": "La venta se gana o se pierde en el primer mensaje. Y casi nadie escribe la palabra exacta que tu bot está esperando.",
   "body": """
<h2>La venta se pierde en el primer mensaje</h2>
<p>Un cliente ve tu video y escribe: <i>«oye cuanto sale el de la foto y si lo mandan a Houston?»</i>. Un bot de palabras clave busca «PRECIO» o «ENVÍO». No las encuentra. No contesta, o contesta otra cosa. Ese cliente ya se fue.</p>
<h2>Cómo funcionan los bots de flujos</h2>
<p>Herramientas como ManyChat se arman con disparadores: si alguien escribe una palabra o toca un botón, arranca un flujo. Funcionan muy bien para promociones tipo «comenta LINK y te lo mando». Su IA ayuda con preguntas más abiertas desde el plan Pro, pero el flujo lo sigues armando tú.</p>
<p>La gente real no escribe como un flujo. Escribe con faltas, mezcla inglés y español, pregunta tres cosas en un mensaje y manda emojis en vez de palabras.</p>
<h2>Cómo contesta neuri.bots</h2>
<p>neuri.bots lee el mensaje completo, entiende qué quiere la persona y contesta con la información de tu negocio: lo que está en tu hoja de catálogo, tus precios, cómo entregas y cómo cobras.</p>
<ul><li>«cuanto sale», «precio?», «how much» y «💰?» llevan a la misma respuesta.</li>
<li>Si preguntan dos cosas, contesta las dos.</li>
<li>Contesta en español o en inglés, según escriba tu cliente.</li>
<li>Lo que no sabe no lo inventa: te lo pasa a ti para que decidas.</li></ul>
<h2>Velocidad: la otra mitad de la venta</h2>
<p>Quien pregunta por DM está listo para comprar en ese momento. neuri.bots contesta en segundos, de día y de noche, en Instagram, Facebook, WhatsApp y comentarios de TikTok. Y lo pausas con un toque cuando quieras contestar tú.</p>
<h2>Sin armar flujos</h2>
<p>No tienes que adivinar qué palabras va a usar tu cliente. Llenas tu hoja con tus piezas, precios, entregas y pagos, lo ves contestar antes de poner tu tarjeta y conectas tu cuenta. Si ya usas Claude o ChatGPT, lo puedes armar platicando con tu propia IA.</p>
"""},
  "en": {
   "title": "Your customers don't type “PRICE”: why keyword bots lose sales",
   "seo": "Keyword bots vs. AI that understands",
   "desc": "People type “how much”, “price?” or “cuanto sale”. A keyword bot doesn't get it. Here's how an AI that reads the whole message answers.",
   "lead": "The sale is won or lost on the first message. And almost nobody types the exact word your bot is waiting for.",
   "body": """
<h2>The sale is lost on the first message</h2>
<p>A customer sees your video and writes: <i>“hey how much is the one in the pic and do u ship to Houston?”</i>. A keyword bot looks for “PRICE” or “SHIPPING”. It doesn't find them. It stays quiet or answers something else. That customer is gone.</p>
<h2>How flow bots work</h2>
<p>Tools like ManyChat are built on triggers: when someone types a word or taps a button, a flow starts. They work great for “comment LINK and I'll send it” promos. Their AI helps with open questions from the Pro plan up, but you still build the flow.</p>
<p>Real people don't write like a flow. They make typos, mix English and Spanish, ask three things in one message and send emojis instead of words.</p>
<h2>How neuri.bots answers</h2>
<p>neuri.bots reads the whole message, works out what the person wants and answers with your business's information: what's on your catalog sheet, your prices, how you deliver and how you get paid.</p>
<ul><li>“how much”, “price?”, “cuanto sale” and “💰?” all lead to the same answer.</li>
<li>If they ask two things, it answers both.</li>
<li>It replies in English or Spanish, depending on how your customer writes.</li>
<li>It doesn't make things up: what it doesn't know goes to you to decide.</li></ul>
<h2>Speed: the other half of the sale</h2>
<p>Someone asking by DM is ready to buy right then. neuri.bots answers in seconds, day and night, on Instagram, Facebook, WhatsApp and TikTok comments. And you pause it with one tap whenever you want to reply yourself.</p>
<h2>No flows to build</h2>
<p>You don't have to guess which words your customer will use. Fill in your sheet with your items, prices, delivery and payment, see it reply before you add your card, then connect your account. If you already use Claude or ChatGPT, you can set it up by chatting with your own AI.</p>
"""}},

 {"id": "tiktok", "iso": "2026-12-17", "reel": "tiktok",
  # Reel del 23-dic en Instagram; Facebook sigue con el carrusel del 20-dic.
  "posts": {"Instagram": "https://www.instagram.com/reel/DhTB9TZR83j/",
            "Facebook": "https://www.facebook.com/1555055923316016/posts/1580176947470580"},
  "slug": {"es": "comentarios-tiktok-automaticos/", "en": "auto-reply-tiktok-comments/"},
  "tema": {"es": "TikTok", "en": "TikTok"},
  "min": 4,
  "about": ["TikTok", "neuri.bots", "ManyChat"],
  "fuentes": [F_MC_TT],
  "es": {
   "title": "Cómo contestar comentarios de TikTok en automático sin poner tu cuenta en riesgo",
   "seo": "Contestar comentarios de TikTok en automático",
   "desc": "En TikTok la venta empieza en los comentarios. Qué herramientas los contestan hoy, cuáles todavía no, y buenas prácticas para no tener problemas con la plataforma.",
   "lead": "En TikTok, la pregunta «¿cuánto cuesta?» casi nunca llega por DM. Llega en los comentarios de tu video, frente a todos, y se pierde entre cientos.",
   "body": """
<h2>La venta en TikTok empieza en los comentarios</h2>
<p>Cuando un video pega, los comentarios se llenan de preguntas: precio, tallas, envíos, dónde comprar. Cada pregunta sin contestar es una venta que se enfría, y también una señal para quien lee después de que nadie atiende.</p>
<h2>Qué hacen las herramientas hoy</h2>
<p>ManyChat ya trabaja con mensajes directos de TikTok. En su centro de ayuda, los disparadores desde comentarios («Comment-to-Message Triggers») siguen en la lista de <i>coming soon</i>, consultado el 17 de diciembre de 2026.</p>
<p>neuri.bots ya contesta <b>comentarios de TikTok</b>, además de Instagram, Facebook y WhatsApp. Los DMs de TikTok vienen pronto. Contesta con la información de tu hoja, así que la respuesta al «¿cuánto?» sale con tu precio real.</p>
<h2>Buenas prácticas para no arriesgar tu cuenta</h2>
<ol><li><b>Contesta lo que preguntaron.</b> Una respuesta útil y corta vale más que un texto de venta pegado en cada comentario.</li>
<li><b>No repitas el mismo texto.</b> Respuestas idénticas en cientos de comentarios parecen spam.</li>
<li><b>Cuidado con los links.</b> No llenes los comentarios de enlaces; lleva la plática a donde tu cliente pueda comprar con calma.</li>
<li><b>No mandes DMs en frío.</b> Escribe primero solo a quien te escribió o te comentó.</li>
<li><b>Ten un botón de pausa.</b> Si algo se ve raro, poder pausar el canal en un toque te protege.</li></ol>
<p>neuri.bots se conecta por las vías oficiales de cada plataforma, se pausa con un toque y te pasa a ti lo que no sabe contestar. Las reglas de TikTok cambian; revisa sus Normas de la comunidad antes de automatizar cualquier cosa.</p>
"""},
  "en": {
   "title": "How to auto-reply to TikTok comments without putting your account at risk",
   "seo": "How to auto-reply to TikTok comments safely",
   "desc": "On TikTok, the sale starts in the comments. Which tools answer them today, which don't yet, and good practices to stay out of trouble with the platform.",
   "lead": "On TikTok, “how much?” rarely arrives by DM. It shows up in your video's comments, in front of everyone, and gets lost among hundreds.",
   "body": """
<h2>On TikTok, the sale starts in the comments</h2>
<p>When a video takes off, the comments fill with questions: price, sizes, shipping, where to buy. Every unanswered question is a sale cooling off, and a signal to everyone reading later that nobody is home.</p>
<h2>What the tools do today</h2>
<p>ManyChat already works with TikTok direct messages. In its help center, comment triggers (“Comment-to-Message Triggers”) are still listed as <i>coming soon</i>, as checked on December 17, 2026.</p>
<p>neuri.bots already answers <b>TikTok comments</b>, plus Instagram, Facebook and WhatsApp. TikTok DMs are coming soon. It answers from your sheet, so the reply to “how much?” carries your real price.</p>
<h2>Good practices to keep your account safe</h2>
<ol><li><b>Answer what they asked.</b> A short, useful reply beats a sales pitch pasted under every comment.</li>
<li><b>Don't repeat the same text.</b> Identical replies on hundreds of comments look like spam.</li>
<li><b>Go easy on links.</b> Don't flood comments with links; move the conversation to where your customer can buy calmly.</li>
<li><b>No cold DMs.</b> Only message people who wrote or commented first.</li>
<li><b>Keep a pause button.</b> If something looks off, pausing the channel in one tap protects you.</li></ol>
<p>neuri.bots connects through each platform's official channels, pauses with one tap and hands you whatever it can't answer. TikTok's rules change; check its Community Guidelines before automating anything.</p>
"""}},
]

# Redes de neuri.bots (las mismas que el sameAs del sitio + TikTok). Cuando una pieza ya está publicada, el artículo
# lleva "posts": {"Instagram": url, ...} y el link va directo al post; si no, al perfil.
REDES = [("Instagram", "https://www.instagram.com/neuri.tech"), ("TikTok", "https://www.tiktok.com/@neuri.bots"),
         ("Facebook", "https://www.facebook.com/neuri.tech")]
MEDIA = "/sigue-disponible/newsroom/media/"
# Iconos de redes (trazos de simple-icons 13, CC0). Van junto al título del índice y en el pie de todo el Newsroom.
ICONOS = {
    "Instagram": "M7.0301.084c-1.2768.0602-2.1487.264-2.911.5634-.7888.3075-1.4575.72-2.1228 1.3877-.6652.6677-1.075 1.3368-1.3802 2.127-.2954.7638-.4956 1.6365-.552 2.914-.0564 1.2775-.0689 1.6882-.0626 4.947.0062 3.2586.0206 3.6671.0825 4.9473.061 1.2765.264 2.1482.5635 2.9107.308.7889.72 1.4573 1.388 2.1228.6679.6655 1.3365 1.0743 2.1285 1.38.7632.295 1.6361.4961 2.9134.552 1.2773.056 1.6884.069 4.9462.0627 3.2578-.0062 3.668-.0207 4.9478-.0814 1.28-.0607 2.147-.2652 2.9098-.5633.7889-.3086 1.4578-.72 2.1228-1.3881.665-.6682 1.0745-1.3378 1.3795-2.1284.2957-.7632.4966-1.636.552-2.9124.056-1.2809.0692-1.6898.063-4.948-.0063-3.2583-.021-3.6668-.0817-4.9465-.0607-1.2797-.264-2.1487-.5633-2.9117-.3084-.7889-.72-1.4568-1.3876-2.1228C21.2982 1.33 20.628.9208 19.8378.6165 19.074.321 18.2017.1197 16.9244.0645 15.6471.0093 15.236-.005 11.977.0014 8.718.0076 8.31.0215 7.0301.0839m.1402 21.6932c-1.17-.0509-1.8053-.2453-2.2287-.408-.5606-.216-.96-.4771-1.3819-.895-.422-.4178-.6811-.8186-.9-1.378-.1644-.4234-.3624-1.058-.4171-2.228-.0595-1.2645-.072-1.6442-.079-4.848-.007-3.2037.0053-3.583.0607-4.848.05-1.169.2456-1.805.408-2.2282.216-.5613.4762-.96.895-1.3816.4188-.4217.8184-.6814 1.3783-.9003.423-.1651 1.0575-.3614 2.227-.4171 1.2655-.06 1.6447-.072 4.848-.079 3.2033-.007 3.5835.005 4.8495.0608 1.169.0508 1.8053.2445 2.228.408.5608.216.96.4754 1.3816.895.4217.4194.6816.8176.9005 1.3787.1653.4217.3617 1.056.4169 2.2263.0602 1.2655.0739 1.645.0796 4.848.0058 3.203-.0055 3.5834-.061 4.848-.051 1.17-.245 1.8055-.408 2.2294-.216.5604-.4763.96-.8954 1.3814-.419.4215-.8181.6811-1.3783.9-.4224.1649-1.0577.3617-2.2262.4174-1.2656.0595-1.6448.072-4.8493.079-3.2045.007-3.5825-.006-4.848-.0608M16.953 5.5864A1.44 1.44 0 1 0 18.39 4.144a1.44 1.44 0 0 0-1.437 1.4424M5.8385 12.012c.0067 3.4032 2.7706 6.1557 6.173 6.1493 3.4026-.0065 6.157-2.7701 6.1506-6.1733-.0065-3.4032-2.771-6.1565-6.174-6.1498-3.403.0067-6.156 2.771-6.1496 6.1738M8 12.0077a4 4 0 1 1 4.008 3.9921A3.9996 3.9996 0 0 1 8 12.0077",
    "TikTok": "M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z",
    "Facebook": "M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z",
}


def redes_iconos(lang, cls="", a=None):
    """Iconos de redes. Con un artículo, cada icono lleva al post de ese tema; sin post publicado, al perfil."""
    posts = (a or {}).get("posts", {})
    sig = "Síguenos en" if lang == "es" else "Follow us on"
    ver = "Ver este tema en" if lang == "es" else "See this topic on"
    return (f'<div class="nr-soc{cls}">' + "".join(
        f'<a href="{posts.get(n, u)}" rel="noopener" aria-label="{ver if n in posts else sig} {n}" title="{ver if n in posts else sig} {n}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
        f'<path fill="currentColor" d="{ICONOS[n]}"/></svg></a>' for n, u in REDES) + "</div>")


# Compartir el artículo (no confundir con «síguenos»): cada botón lleva el link de ESTE artículo.
COMP = {
    "WhatsApp": ("https://wa.me/?text={tu}", "M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"),
    "Facebook": ("https://www.facebook.com/sharer/sharer.php?u={u}", ICONOS["Facebook"]),
    "X": ("https://twitter.com/intent/tweet?text={t}&url={u}", "M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"),
}


def compartir(a, lang):
    q = lambda x: urllib.parse.quote(x, safe="")
    url, tit = url_of(lang, a), html.unescape(a[lang]["title"])
    h, en, cop, ok, mas = (("Comparte", "Compartir en", "Copiar link", "Link copiado", "Más opciones") if lang == "es"
                           else ("Share", "Share on", "Copy link", "Link copied", "More options"))
    links = "".join(
        f'<a href="{E(u.format(u=q(url), t=q(tit), tu=q(tit + " " + url)))}" target="_blank" rel="noopener nofollow" aria-label="{en} {n}" title="{en} {n}">'
        f'<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="{d}"/></svg></a>' for n, (u, d) in COMP.items())
    return (f'<div class="nr-share" role="group" aria-label="{h}" data-url="{url}" data-titulo="{E(tit)}"><b>{h}</b>{links}'
            f'<button type="button" data-copiar data-ok="{ok}" hidden><span>{cop}</span></button>'
            f'<button type="button" data-menu hidden><span>{mas}</span></button><i role="status"></i></div>\n')


def redes_links(a, lang):
    posts = a.get("posts", {})
    ver = "Ver en" if lang == "es" else "See it on"
    sig = "Síguenos en" if lang == "es" else "Follow us on"
    return "".join(f'<a class="nr-red" href="{posts.get(n, u)}" rel="noopener">{ver if n in posts else sig} {n}</a>' for n, u in REDES)


GUIAS = {"es": [("/sigue-disponible/vs-manychat/", "neuri.bots vs ManyChat", "Precio, canales y cómo se arma, lado a lado."),
                 ("/sigue-disponible/alternativas-manychat/", "Alternativas a ManyChat en español", "Seis opciones con precios y para quién conviene cada una."),
                 ("/novedades/", "Novedades de Neuri", "Lo que salió, con fecha.")],
         "en": [("/en/still-available/vs-manychat/", "neuri.bots vs ManyChat", "Price, channels and setup, side by side."),
                ("/en/still-available/manychat-alternatives/", "ManyChat alternatives", "Six options with prices and who each one fits."),
                ("/en/whats-new/", "What's new at Neuri", "What shipped, with dates.")]}

CSS = ("<style>"
       ".nr-crumb{font-size:13px;color:var(--muted,#6A6F69);margin:0 0 18px}.nr-crumb a{color:inherit}"
       ".nr-meta{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13.5px;color:var(--muted,#6A6F69);margin:6px 0 28px}"
       ".nr-tag{display:inline-block;align-self:flex-start;font-size:12.5px;font-weight:500;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:3px 10px}"
       ".nr-grid{display:grid;gap:14px;grid-template-columns:1fr;margin:8px 0 40px;padding:0;list-style:none}"
       "@media(min-width:640px){.nr-grid{grid-template-columns:repeat(2,1fr)}.nr-grid .nr-first{grid-column:1/-1}}"
       ".nr-card{position:relative;display:flex;flex-direction:column;gap:10px;height:100%;box-sizing:border-box;background:#fff;border:1px solid #E4E2DB;border-radius:18px;padding:22px;"
       "transition:transform .5s cubic-bezier(.16,1,.3,1),box-shadow .5s cubic-bezier(.16,1,.3,1)}"
       ".nr-card:hover{transform:translateY(-3px);box-shadow:0 40px 80px -60px rgba(5,8,13,.35)}"
       ".nr-card h3{font-size:20px;line-height:1.2;letter-spacing:-.02em;font-weight:500;margin:4px 0 0}"
       ".nr-first h3{font-size:clamp(24px,2.6vw,32px);letter-spacing:-.03em}"
       ".nr-card h3 a{color:#05080D;text-decoration:none}.nr-card h3 a::after{content:'';position:absolute;inset:0;border-radius:18px}"
       ".nr-card h3 a:focus-visible{outline:none}.nr-card:focus-within{outline:2px solid #0B5E3A;outline-offset:3px}"
       ".nr-card p{margin:0;color:#3D423E}.nr-card .nr-meta{margin:auto 0 0}"
       ".nr-list{list-style:none;padding:0;margin:8px 0 40px;border-top:1px solid #E4E2DB}"
       ".nr-list li{border-bottom:1px solid #E4E2DB;padding:14px 0}.nr-list a{font-weight:500}.nr-list span{display:block;color:#6A6F69;font-size:14.5px}"
       ".nr-tw{overflow-x:auto;max-width:100%}.nr-t{width:100%;min-width:0!important;table-layout:fixed;border-collapse:collapse;margin:14px 0 8px;font-size:15px}.nr-t th,.nr-t td{overflow-wrap:anywhere;text-align:left;padding:10px 8px;border-bottom:1px solid #E4E2DB;vertical-align:top}"
       ".nr-t thead th,.nr-t tr:first-child th{font-weight:500;color:#05080D}.nr-t td{font-variant-numeric:tabular-nums}"
       ".nr-cta{background:#fff;border:1px solid #E4E2DB;border-radius:18px;padding:22px;margin:36px 0}"
       ".nr-cta p{margin:.2em 0 .6em}.nr-btn{display:inline-flex;align-items:center;height:40px;padding:0 18px;border-radius:999px;background:#05080D;color:#fff!important;text-decoration:none;font-weight:500;font-size:14px;margin-right:14px}"
       ".nr-fuentes{font-size:13.5px;color:#6A6F69}"
       ".nr-video{display:grid;gap:18px;grid-template-columns:1fr;align-items:center;background:#0B5E3A;color:#fff;border-radius:18px;padding:22px;margin:36px 0}"
       "@media(min-width:640px){.nr-video{grid-template-columns:minmax(0,260px) 1fr}}"
       ".nr-video video{width:100%;max-width:260px;aspect-ratio:9/16;border-radius:14px;background:#084A2E;display:block}"
       ".nb-wrap .nr-video h2{color:#fff;margin:0 0 6px}.nb-wrap .nr-video p{color:#DCEBE2;margin:0 0 14px}"
       ".nr-reds{display:flex;flex-wrap:wrap;gap:10px}"
       ".nr-red{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,.35);color:#fff!important;text-decoration:none;font-weight:500;font-size:14.5px}"
       ".nr-red:hover{background:rgba(255,255,255,.12)}"
       ".nr-reels{list-style:none;padding:0;margin:8px 0 18px;display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}"
       ".nr-reels a{display:block;text-decoration:none;color:#05080D;font-size:14px;font-weight:500;line-height:1.3}"
       ".nr-reels img{width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:14px;display:block;margin-bottom:8px}"
       ".nr-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:4px 24px;margin:18px 0 12px}.nb-wrap .nr-top h1{margin:0}"
       ".nr-soc{display:flex;gap:10px}.nr-soc a{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;box-sizing:border-box;border-radius:999px;border:1px solid #D5D3CB;background:#fff;color:#05080D;text-decoration:none;transition:background .2s,color .2s}"
       ".nr-soc a:hover{background:#0B5E3A;border-color:#0B5E3A;color:#fff}.nr-soc a:focus-visible{outline:2px solid #0B5E3A;outline-offset:3px}"
       ".nb-foot .nr-soc a{background:transparent;border-color:rgba(255,255,255,.28);color:#fff}.nb-foot .nr-soc a:hover{background:#fff;color:#05080D}.nb-foot .nr-soc a:focus-visible{outline-color:#fff}"
       ".nr-share{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 28px}.nr-share b{font-weight:500;font-size:14.5px;margin-right:4px}"
       ".nr-share a,.nr-share button{display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box;height:44px;min-width:44px;border-radius:999px;border:1px solid #D5D3CB;background:#fff;color:#05080D;font:500 14px/1 inherit;font-family:inherit;cursor:pointer;transition:background .25s,color .25s,border-color .25s}"
       ".nr-share button{padding:0 18px}.nr-share [hidden]{display:none}.nr-share a:hover,.nr-share button:hover{background:#0B5E3A;border-color:#0B5E3A;color:#fff}"
       ".nr-share a:focus-visible,.nr-share button:focus-visible{outline:2px solid #0B5E3A;outline-offset:3px}.nr-share i{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}"
       "article+.nr-share{border-top:1px solid #E4E2DB;padding-top:22px;margin-top:32px}"
       ".nr-band{background:#0B5E3A;border-radius:18px;padding:16px 18px;margin:0 0 40px}"
       "@media(prefers-reduced-motion:reduce){.nr-card{transition:none}.nr-card:hover{transform:none}}"
       "@media(max-width:560px){.nr-t{font-size:14px}.nr-t th,.nr-t td{padding:8px 4px}}"
       # Pulido premium 18-dic: aire entre título, entrada y artículos; texto a medida de lectura.
       ".nr-top{margin:10px 0 18px;gap:16px 24px}.nb-wrap .nr-top+.lead{max-width:46ch;margin-bottom:44px}"
       ".nr-grid{gap:18px;margin:16px 0 64px}.nr-card{padding:26px;border-radius:20px}.nr-first .nr-card{padding:34px}"
       ".nr-first h3{max-width:22ch;text-wrap:balance}.nr-card p{text-wrap:pretty}"
       ".nb-wrap .nr-meta{margin:0 0 22px}.nb-wrap .nr-card .nr-meta{margin:auto 0 0;padding-top:8px}"
       "article{font-size:18px;line-height:1.65}article>h2,article section>h2{font-size:26px!important;letter-spacing:-.025em!important;font-weight:500!important;margin:48px 0 14px!important}"
       "article p,article li{color:#3D423E}article li{margin:0 0 10px}article li b,article li strong{font-weight:600;color:#05080D}"
       ".nr-share{margin:0 0 40px}"
       "@media(max-width:560px){.nr-card{padding:22px}.nr-first .nr-card{padding:24px}article{font-size:17px}article>h2,article section>h2{font-size:23px!important;margin-top:40px!important}}"
       "</style>")

T = {"es": {"news": "Newsroom", "h1": "Newsroom de neuri.bots", "seo": "Newsroom de neuri.bots: artículos y guías",
            "lead": "Artículos sobre cómo vender por mensajes, qué hace neuri.bots y cómo se compara con otras herramientas. Con fuentes y fecha.",
            "art": "Artículos", "guias": "Comparativas y guías", "min": "min de lectura", "pub": "Publicado el",
            "fuentes": "Fuentes", "consult": "consultado el", "home": "neuri.bots", "feed": "Suscríbete por RSS",
            "desc": "Artículos de neuri.bots: cómo vender por mensajes de Instagram, Facebook y WhatsApp y comentarios de TikTok, funciones y comparativas con ManyChat y otras herramientas."},
     "en": {"news": "Newsroom", "h1": "neuri.bots Newsroom", "seo": "neuri.bots Newsroom: articles and guides",
            "lead": "Articles on selling through messages, what neuri.bots does and how it compares with other tools. With sources and dates.",
            "art": "Articles", "guias": "Comparisons and guides", "min": "min read", "pub": "Published",
            "fuentes": "Sources", "consult": "checked", "home": "neuri.bots", "feed": "Subscribe via RSS",
            "desc": "neuri.bots articles: how to sell through Instagram, Facebook and WhatsApp messages and TikTok comments, features and comparisons with ManyChat and other tools."}}


def head(lang, url, alt_url, title, desc, ld, kind="article", iso=None):
    iso = iso or ISO
    es_url, en_url = (url, alt_url) if lang == "es" else (alt_url, url)
    og = f'https://neuri.tech/assets/og/{bc.OG[("bots", lang)]}.png'
    robots = '<meta name="robots" content="noindex">\n' if PREVIA else ""
    feed = "https://neuri.tech/" + BASE[lang] + "feed.xml"
    return (f'<!doctype html>\n<html lang="{lang}" data-brand="bots">\n<head>\n'
            f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title>'
            f'<meta name="description" content="{E(desc)}">\n{robots}<link rel="canonical" href="{url}">\n'
            f'<link rel="alternate" hreflang="en-US" href="{en_url}">\n<link rel="alternate" hreflang="es-US" href="{es_url}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{en_url}">\n'
            f'<link rel="alternate" type="application/atom+xml" title="{T[lang]["h1"]}" href="{feed}">\n'
            f'<meta property="og:type" content="{kind}"><meta property="og:site_name" content="Neuri"><meta property="og:locale" content="{"es_US" if lang == "es" else "en_US"}">\n'
            f'<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">\n'
            + (f'<meta property="article:published_time" content="{iso}">\n' if kind == "article" else "")
            + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
            '<script src="/assets/analytics.js" defer></script>\n</head>\n<body>\n')


def write(rel, lang, alt_rel, h, content, iso=None, art=None):
    iso = iso or ISO
    f = R / rel / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(h + "<main>\n<!--contenido-->\n" + CSS + "\n" + content + "<!--/contenido-->\n</main>\n"
                 f'<footer><span data-actualizado>{"Actualizado el" if lang == "es" else "Updated"} '
                 f'<time datetime="{iso}">{fecha(iso, lang)}</time></span></footer>\n</body>\n</html>\n', encoding="utf-8")
    bc.build(rel, ("bots", lang, "/" + alt_rel, "doc"))
    # Redes en el pie, solo en el Newsroom (el pie común vive en brand-chrome.py).
    p = f.read_text(encoding="utf-8")
    pie = '</nav><p class="nb-foot-legal">'
    assert p.count(pie) == 1, rel
    f.write_text(p.replace(pie, "</nav>" + redes_iconos(lang, a=art) + pie[6:]), encoding="utf-8")


def crumbs(lang, items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def url_of(lang, a=None):
    return "https://neuri.tech/" + BASE[lang] + (a["slug"][lang] if a else "")


def build_article(a, lang):
    other = "en" if lang == "es" else "es"
    c, t = a[lang], T[lang]
    iso = a.get("iso", ISO)
    url, alt = url_of(lang, a), url_of(other, a)
    land = F_NB[lang][0]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": c["title"], "description": c["desc"], "url": url, "mainEntityOfPage": url,
         "inLanguage": lang, "datePublished": iso, "dateModified": iso, "author": ORG, "publisher": ORG,
         "image": f'https://neuri.tech/assets/og/{bc.OG[("bots", lang)]}.png',
         "isPartOf": {"@type": "CollectionPage", "url": url_of(lang), "name": t["h1"]},
         "about": [{"@type": "SoftwareApplication", "name": n, "applicationCategory": "BusinessApplication"} for n in a["about"] if n != "TikTok"],
         "citation": [u for u, _ in fuentes_de(a, lang)]},
        crumbs(lang, [(t["home"], land), (t["news"], url_of(lang)), (c["title"], url)])]}
    vid = ""
    if a.get("reel"):
        ld["@graph"].append({"@type": "VideoObject", "name": c["title"], "description": c["desc"], "uploadDate": iso, "duration": "PT15S",
                             "inLanguage": "es", "thumbnailUrl": f"https://neuri.tech{MEDIA}{a['reel']}.jpg",
                             "contentUrl": f"https://neuri.tech{MEDIA}{a['reel']}.mp4", "publisher": ORG})
        h2, p = (("Este artículo en 15 segundos", "Míralo y compártelo. Publicamos uno nuevo cada día en nuestras redes.") if lang == "es"
                 else ("This article in 15 seconds", "Watch and share it (in Spanish). We post a new one every day on our socials."))
        vid = (f'<div class="nr-video"><video src="{MEDIA}{a["reel"]}.mp4" poster="{MEDIA}{a["reel"]}.jpg" controls playsinline preload="none" '
               f'aria-label="{E(c["title"])}"></video><div><h2>{h2}</h2><p>{p}</p><div class="nr-reds">{redes_links(a, lang)}</div></div></div>\n')
    fuentes = "".join(f'<li><a href="{u}" rel="nofollow">{n}</a> — {t["consult"]} {fecha(iso, lang)}</li>' for u, n in fuentes_de(a, lang))
    fuentes += f'<li><a href="{F_NB[lang][0]}">{F_NB[lang][1]}</a> — {t["consult"]} {fecha(iso, lang)}</li>'
    content = (f'<p class="nr-crumb"><a href="/{BASE[lang]}">{t["news"]}</a> / {a["tema"][lang]}</p>\n'
               f'<h1>{c["title"]}</h1>\n<p class="lead">{c["lead"]}</p>\n'
               f'<p class="nr-meta"><span class="nr-tag">{a["tema"][lang]}</span><span>{t["pub"]} <time datetime="{iso}">{fecha(iso, lang)}</time></span>'
               f'<span>{a["min"]} {t["min"]}</span><span>Neuri</span></p>\n{compartir(a, lang)}'
               f'<article>{c["body"]}</article>\n{compartir(a, lang)}{vid}{CTA[lang]}\n'
               f'<section><h2>{t["fuentes"]}</h2><ul class="nr-fuentes">{fuentes}</ul></section>\n<script src="/assets/compartir.js" defer></script>\n')
    write(BASE[lang] + a["slug"][lang], lang, BASE[other] + a["slug"][other],
          head(lang, url, alt, c.get("seo", c["title"]) + " · neuri.bots", c["desc"], ld, iso=iso), content, iso=iso, art=a)


def build_index(lang):
    other = "en" if lang == "es" else "es"
    t = T[lang]
    url = url_of(lang)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": t["h1"], "description": t["desc"], "url": url, "inLanguage": lang,
         "publisher": ORG, "dateModified": ISO,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "url": url_of(lang, a), "name": a[lang]["title"]} for i, a in enumerate(ART)]}},
        crumbs(lang, [(t["home"], F_NB[lang][0]), (t["news"], url)])]}
    cards = "".join(
        f'<li class="nr-card{" nr-first" if i == 0 else ""}"><span class="nr-tag">{a["tema"][lang]}</span>'
        f'<h3><a href="/{BASE[lang]}{a["slug"][lang]}">{a[lang]["title"]}</a></h3><p>{a[lang]["desc"]}</p>'
        f'<p class="nr-meta"><time datetime="{a.get("iso", ISO)}">{fecha(a.get("iso", ISO), lang)}</time><span>{a["min"]} {t["min"]}</span></p></li>'
        for i, a in enumerate(ART))
    guias = "".join(f'<li><a href="{h}">{n}</a><span>{d}</span></li>' for h, n, d in GUIAS[lang])
    reels = "".join(f'<li><a href="/{BASE[lang]}{a["slug"][lang]}"><img src="{MEDIA}{a["reel"]}.jpg" alt="" loading="lazy">{a[lang]["title"]}</a></li>'
                    for a in ART if a.get("reel"))
    redes_h = "En video" if lang == "es" else "On video"
    band = (f'<h2>{redes_h}</h2>\n<ul class="nr-reels">{reels}</ul>\n<div class="nr-band"><div class="nr-reds">'
            + "".join(f'<a class="nr-red" href="{u}" rel="noopener">{"Síguenos en" if lang == "es" else "Follow us on"} {n}</a>' for n, u in REDES)
            + '</div></div>\n') if reels else ""
    content = (f'<div class="nr-top"><h1>{t["h1"]}</h1>{redes_iconos(lang)}</div>\n<p class="lead">{t["lead"]}</p>\n'
               f'<h2>{t["art"]}</h2>\n<ul class="nr-grid">{cards}</ul>\n{band}'
               f'<h2>{t["guias"]}</h2>\n<ul class="nr-list">{guias}</ul>\n'
               f'<p class="nr-fuentes"><a href="/{BASE[lang]}feed.xml">{t["feed"]}</a></p>\n{CTA[lang]}\n')
    write(BASE[lang], lang, BASE[other], head(lang, url, url_of(other), t["seo"], t["desc"], ld, "website"), content)


def build_feed(lang):
    t = T[lang]
    entries = "".join(
        f'<entry><title>{E(a[lang]["title"])}</title><link href="{url_of(lang, a)}"/><id>{url_of(lang, a)}</id>'
        f'<published>{a.get("iso", ISO)}T12:00:00Z</published><updated>{a.get("iso", ISO)}T12:00:00Z</updated><summary>{E(a[lang]["desc"])}</summary></entry>\n'
        for a in ART)
    (R / BASE[lang] / "feed.xml").write_text(
        f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{lang}">\n'
        f'<title>{t["h1"]}</title><link href="{url_of(lang)}"/><link rel="self" href="{url_of(lang)}feed.xml"/>'
        f'<id>{url_of(lang)}</id><updated>{ISO}T12:00:00Z</updated><author><name>Neuri LLC</name></author>\n{entries}</feed>\n',
        encoding="utf-8")


if __name__ == "__main__":
    ISO = max([ISO] + [a["iso"] for a in ART if "iso" in a])
    for lang in ("es", "en"):
        for a in ART:
            build_article(a, lang)
        build_index(lang)
        build_feed(lang)
