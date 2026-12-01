#!/usr/bin/env python3
"""seo-bots-guia-comentarios (1-dic-2026): guía paso a paso «Cómo contestar comentarios y DMs
automáticamente» (ES) y «How to auto-reply to comments and DMs» (EN) para neuri.bots, con HowTo +
FAQPage, fuentes oficiales con fecha y capturas reales del producto. Mismo patrón que
scripts/seo-alternativas-manychat.py; envuelto con scripts/brand-chrome.py.

VISTA PREVIA: las dos páginas llevan <meta name="robots" content="noindex"> (PREVIA = True) para que no
entren al sitemap ni a Google mientras Ricardo no dé su sí. Para publicar: PREVIA = False, volver a
correr esto y seguir docs/seo/guia-comentarios-publicar.md.

Reglas: cada límite de plataforma sale de la documentación oficial de Meta o TikTok en la fecha que se
dice; lo que neuri.bots hace sale de /estado de sd.neuri.tech (1-dic-2026) y de sus términos y
privacidad. No se promete lo que está apagado: DMs de TikTok = «pronto» (tiktokDm: esperando).
Capturas: solo pantallas reales (sd.neuri.tech/entrar, el alta y el demo de /sigue-disponible/ con
negocio de ejemplo). Las pantallas de «Mi asistente» necesitan sesión: van como «captura pendiente»
hasta tomarlas del negocio de prueba; nunca se dibuja una interfaz inventada.

Uso: python3 scripts/seo-guia-comentarios.py && python3 scripts/csp-meta.py
"""
import html, importlib.util, json, pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("bc", R / "scripts/brand-chrome.py")
bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)

PREVIA = True
ISO = "2026-12-01"
HOY = {"es": "1 de diciembre de 2026", "en": "December 1, 2026"}
ORG = {"@id": "https://neuri.tech/#org"}
ES, EN = "sigue-disponible/contestar-comentarios-instagram/", "en/still-available/auto-reply-instagram-comments/"

# ---------------------------------------------------------------------------------------------
# Fuentes (consultadas el 1-dic-2026):
#  Meta  Instagram Platform «Private Replies»: 1 mensaje por comentario, dentro de 7 días del comentario
#        (Live: solo durante la transmisión); seguir solo si la persona contesta, dentro de 24 h.
#  Meta  «Messenger Platform and IG Messaging API policy»: ventana estándar de 24 h (hasta 7 días desde
#        un anuncio de Click-to-Messenger/Direct); private replies de página dentro de 7 días; aviso de
#        experiencia automatizada cuando la ley lo pide.
#  Meta  WhatsApp «Send messages»: ventana de atención de 24 h desde que el cliente escribe o llama;
#        cerrada, solo plantillas aprobadas.
#  Meta  WhatsApp «Upcoming pricing updates…»: desde el 1-oct-2026 Meta cobra por mensaje los mensajes
#        de servicio (gratis desde el 1-nov-2024 hasta entonces).
#  Meta  Ayuda de Meta Business Suite «About Inbox automations»: respuesta instantánea, mensaje de
#        ausencia, preguntas frecuentes, ubicación, contacto, horario, palabras clave (solo escritorio,
#        hasta 5, exactas, se mandan a los 15 min si no contestas) y comentario a mensaje (solo escritorio,
#        comentarios con ciertos hashtags).
#  TikTok API for Business, Organic API: contestar, dar me gusta y ocultar comentarios en videos orgánicos
#        de la cuenta propia.
#  TikTok «Access to Business Messaging API»: solo cuentas con acceso avanzado o Business verificadas; en
#        EE. UU. el desarrollador debe pasar además la revisión de seguridad de datos de EE. UU.
#  Neuri sd.neuri.tech/estado (1-dic-2026): meta open, whatsapp on, tiktok on, tiktokDm esperando,
#        cerebroComentarios on (like, gracias, ocultar), palabraMagica on. Términos v0.24 sección 9 y
#        privacidad v1.24: comentarios de TikTok de primer nivel de las últimas 48 h. Precios en
#        /sigue-disponible/ (Básico US$49, Pro US$69; 7 días gratis, se cobra el día 8).
# ---------------------------------------------------------------------------------------------

E = html.escape
U = {
    "ig": "https://developers.facebook.com/documentation/instagram-platform/private-replies",
    "msg": "https://developers.facebook.com/documentation/business-messaging/messenger-platform/policy/",
    "wa": "https://developers.facebook.com/documentation/business-messaging/whatsapp/messages/send-messages",
    "wap": "https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages",
    "mbs": "https://www.facebook.com/business/help/395965998733706",
    "tt": "https://business-api.tiktok.com/gateway/docs/index?identify_key=c0138ffadd90a955c1f0670a56fe348d1d40680b3c89461e09f78ed26785164b&language=ENGLISH&doc_id=1735713875563521",
    "ttdm": "https://business-api.tiktok.com/portal/docs/access-to-business-messaging-api/v1.3",
}
DIM = {("entrar", "es"): (720, 1558), ("entrar", "en"): (720, 1558), ("alta", "es"): (720, 1706),
       ("alta", "en"): (720, 1704), ("demo", "es"): (720, 1474), ("demo", "en"): (720, 1474)}


def txt(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def tabla(th, rows, aria):
    head = "".join(f'<th scope="col">{c}</th>' for c in th)
    body = "".join("<tr>" + f'<th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return (f'<div class="tabla" tabindex="0" role="region" aria-label="{aria}"><table>\n'
            f"<tr>{head}</tr>\n{body}</table></div>\n")


def faq_html(titulo, qs):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>\n" for q, a in qs)
    return f'<section id="preguntas"><h2>{titulo}</h2>\n<div class="faq">\n{items}</div></section>\n'


def faq_ld(qs, lang):
    return {"@type": "FAQPage", "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in qs]}


def fuentes_html(titulo, fs):
    li = "".join(f'<li><a href="{E(h)}" rel="nofollow">{n}</a> — {d}</li>' for h, n, d in fs)
    return f'<section id="fuentes"><h2>{titulo}</h2><ul class="nota">{li}</ul></section>\n'


def figura(k, lang, alt, cap):
    w, h = DIM[(k, lang)]
    return (f'<figure><img src="/img/guia-comentarios-{k}-{lang}.jpg" width="{w}" height="{h}" alt="{E(alt)}" loading="lazy" decoding="async">'
            f"<figcaption>{cap}</figcaption></figure>")


def pendiente(t):
    return f'<div class="pendiente" role="note">{t}</div>'


def pasos_html(pasos):
    li = "".join(f'<li id="paso-{i}"><h3>{n}</h3><p>{t}</p>{extra}</li>\n' for i, (n, t, extra, _img) in enumerate(pasos, 1))
    return f'<ol class="pasos">\n{li}</ol>\n'


def howto_ld(p, pasos):
    url = "https://neuri.tech/" + p["path"]
    steps = []
    for i, (n, t, _extra, img) in enumerate(pasos, 1):
        s = {"@type": "HowToStep", "position": i, "name": txt(n), "text": txt(t), "url": f"{url}#paso-{i}"}
        if img:
            s["image"] = f"https://neuri.tech/img/guia-comentarios-{img}-{p['lang']}.jpg"
        steps.append(s)
    return {"@type": "HowTo", "name": p["h1"], "description": p["desc"], "inLanguage": p["lang"],
            "totalTime": "PT15M", "supply": [{"@type": "HowToSupply", "name": x} for x in p["supply"]],
            "step": steps}


# ── ES ─────────────────────────────────────────────────────────────────────────────────────────
PASOS_ES = [
 ("Prueba cómo contestaría con tu tipo de negocio",
  "En el demo de <a href=\"/sigue-disponible/#demo\">neuri.bots</a> eliges tu giro, el tono y qué debe resolver solo, y le escribes como si fueras cliente. Así ves antes de pagar cómo contesta «¿sigue disponible?», el precio y los apartados.",
  figura("demo", "es", "Demo de neuri.bots: un cliente pregunta si sigue disponible el ropero y el asistente contesta con el precio y lo aparta",
         "Demo de la página de neuri.bots con un negocio de ejemplo (Tienda de Mariana). Captura del 1 de diciembre de 2026."), "demo"),
 ("Date de alta: tus datos, tu negocio y cómo cobras",
  "Son 4 pasos y unos 3 minutos. Pones tu nombre, tu celular de EE. UU., tu correo, tu giro y tus formas de pago, y la hoja con tus piezas, precios y entregas. Pones tu tarjeta al darte de alta: los primeros 7 días son gratis y se cobra el día 8.",
  figura("alta", "es", "Formulario de alta de neuri.bots, paso 1 de 4: nombre, celular y correo",
         "Paso 1 del alta en neuri.tech/sigue-disponible. Captura del 1 de diciembre de 2026."), "alta"),
 ("Entra a Mi asistente",
  "Mi asistente es el panel donde conectas tus redes y ves cada plática. Entras sin contraseña: con Google o con un link que te llega al correo.",
  figura("entrar", "es", "Pantalla para entrar a Mi asistente de neuri.bots: continuar con Google o recibir un link por correo",
         "sd.neuri.tech/entrar. Captura del 1 de diciembre de 2026."), "entrar"),
 ("Conecta Instagram y el Messenger de tu página de Facebook",
  "Se conectan con la conexión oficial de Meta, sin compartir contraseñas. En Instagram necesitas una cuenta profesional (de empresa o de creador). Desde ese momento contesta los mensajes directos con la información de tu hoja.",
  pendiente("Captura pendiente: botón «Conectar Instagram» en Mi asistente. Se toma con el negocio de prueba antes de publicar."), None),
 ("Conecta WhatsApp (si vendes por ahí)",
  "Desde Mi asistente conectas el número de WhatsApp de tu negocio, también con la conexión oficial de Meta. Contesta igual que en Instagram. Meta cobra algunos mensajes de WhatsApp; ese cobro va en tu cuenta de WhatsApp Business, no con Neuri.",
  pendiente("Captura pendiente: conexión de WhatsApp en Mi asistente."), None),
 ("Conecta TikTok para contestar comentarios",
  "Con la API oficial de TikTok, el asistente lee los comentarios de primer nivel de las últimas 48 horas en tus videos recientes. Contesta en público solo si la respuesta cabe completa, oculta los que parecen estafa o spam, y lo que necesita una persona te lo pasa. Los mensajes directos de TikTok todavía no: llegan pronto.",
  pendiente("Captura pendiente: conexión de TikTok en Mi asistente."), None),
 ("Prende el asistente de comentarios y tu palabra para mandar link",
  "El asistente de comentarios está apagado hasta que lo prendes. Con él, en Instagram, Facebook y TikTok da «me gusta», contesta un «¡gracias!» corto, oculta spam o te avisa. Si eliges una palabra (por ejemplo LINK), a quien la comenta en Instagram le llega tu link por mensaje privado: Meta deja mandar uno por comentario, dentro de 7 días.",
  pendiente("Captura pendiente: interruptor del asistente de comentarios y campo de la palabra en Mi asistente."), None),
 ("Revisa lo que contestó y lo que te pasó a ti",
  "Cada plática queda en Mi asistente con su etiqueta (apartó, preguntó precio…). Los regateos y lo que no sabe te llegan aparte, por correo y en el panel. Lo pausas con un toque cuando quieras.",
  pendiente("Captura pendiente: bandeja de Mi asistente con pláticas de ejemplo del negocio de prueba."), None),
]

Q_ES = [
 ("¿Se pueden contestar los comentarios de Instagram automáticamente gratis?",
  "Sí, con lo que trae Meta Business Suite en la computadora: la automatización «comentario a mensaje» contesta por mensaje a los comentarios que traen ciertos hashtags, y las palabras clave contestan mensajes que traen hasta 5 palabras exactas. Sirve si siempre contestas lo mismo. Para contestar cada pregunta distinta con tus precios y tu inventario necesitas un asistente conectado a la API oficial."),
 ("¿Cómo hago que conteste «¿sigue disponible?» solo?",
  "Necesita saber qué piezas tienes: neuri.bots lee tu hoja de catálogo y contesta si sigue, el precio, la entrega y los apartados. Antes de mandar un precio lo revisa contra tu hoja; si no está, te pasa la plática."),
 ("¿Puedo mandarle mensaje privado a todos los que comentan?",
  "Solo uno por comentario y dentro de 7 días del comentario; en un Live, solo mientras dura la transmisión. Si la persona contesta, tienes 24 horas para seguir la plática. Son reglas de Meta para cualquier herramienta (consultadas el 1 de diciembre de 2026)."),
 ("¿Contesta los mensajes directos de TikTok?",
  "Todavía no: hoy neuri.bots contesta los comentarios de TikTok. Los mensajes directos usan la Business Messaging API de TikTok, que en EE. UU. pide una revisión de seguridad de datos adicional; te avisamos cuando estén disponibles para tu negocio."),
 ("¿Cuánto cuesta contestar por WhatsApp?",
  "neuri.bots cobra un precio fijo (Básico US$49 o Pro US$69 al mes) sin cobro por mensaje. Aparte, desde el 1 de octubre de 2026 Meta cobra por mensaje los mensajes de servicio de WhatsApp a tu cuenta de WhatsApp Business. Y si pasan 24 horas desde el último mensaje del cliente, solo se pueden mandar plantillas aprobadas."),
 ("¿Me pueden bloquear la cuenta por usar un bot?",
  "neuri.bots usa la conexión oficial de Meta y la API oficial de TikTok, no apps piratas ni tu contraseña, respeta los límites de arriba y avisa al cliente que habla con un asistente automático."),
]


def cuerpo_es():
    reglas = tabla(
        ["Red", "Qué se puede contestar solo", "Límite oficial", "Fuente"],
        [("Instagram", "Comentarios en público y un mensaje privado a quien comenta; mensajes directos",
          "Un mensaje privado por comentario, dentro de 7 días (en Live, solo durante la transmisión). Si la persona contesta, 24 h para seguir.",
          f'<a href="{U["ig"]}" rel="nofollow">Meta, Private Replies</a>'),
         ("Facebook (Messenger de tu página)", "Comentarios de tu página y mensajes de Messenger",
          "Mensaje privado a un comentario dentro de 7 días. Ventana de 24 h desde el último mensaje del cliente (hasta 7 días si llegó por un anuncio de Messenger).",
          f'<a href="{U["msg"]}" rel="nofollow">Meta, política de Messenger e IG</a>'),
         ("WhatsApp", "Mensajes (no hay comentarios)",
          "24 h desde que el cliente escribe; después, solo plantillas aprobadas. Desde el 1 de octubre de 2026 Meta cobra los mensajes de servicio.",
          f'<a href="{U["wa"]}" rel="nofollow">Meta, WhatsApp</a>'),
         ("TikTok", "Contestar, dar me gusta y ocultar comentarios en tus videos",
          "Los mensajes directos por API piden cuenta Business verificada o con acceso avanzado y, en EE. UU., una revisión de seguridad de datos adicional.",
          f'<a href="{U["ttdm"]}" rel="nofollow">TikTok, Business Messaging API</a>')],
        "Tabla de límites por red — desliza para ver todas las columnas")
    neuri = tabla(
        ["Canal", "Comentarios", "Mensajes directos"],
        [("Instagram", "Sí", "Sí"), ("Facebook", "Sí", "Sí (Messenger)"), ("WhatsApp", "No aplica", "Sí"),
         ("TikTok", "Sí", "Pronto")],
        "Qué contesta neuri.bots hoy")
    return (
     "<section><h2>Las reglas de cada red</h2>\n<p>Valen para cualquier herramienta, la nuestra incluida. Conviene conocerlas antes de elegir.</p>\n" + reglas +
     f'<p class="nota">Consultado en la documentación oficial el {HOY["es"]}. Las plataformas cambian sus reglas; revisa las fuentes al final.</p></section>\n'
     "<section><h2>Opción gratis: las automatizaciones de Meta</h2>\n"
     f'<p>Si contestas casi siempre lo mismo, prueba primero lo que ya trae <a href="{U["mbs"]}" rel="nofollow">Meta Business Suite</a> para Instagram, Facebook y WhatsApp:</p>\n'
     "<ul><li><b>Respuesta instantánea</b> al primer mensaje y <b>mensaje de ausencia</b>.</li>"
     "<li><b>Preguntas frecuentes</b>, ubicación, contacto y horario.</li>"
     "<li><b>Palabras clave</b> (solo en computadora): hasta 5 palabras exactas por respuesta; se manda a los 15 minutos si no contestaste tú.</li>"
     "<li><b>Comentario a mensaje</b> (solo en computadora): contesta por mensaje a los comentarios que traen ciertos hashtags.</li></ul>\n"
     "<p>No sabe qué piezas te quedan ni a qué precio. Cuando cada cliente pregunta algo distinto, hace falta un asistente que lea tu catálogo.</p></section>\n"
     "<section><h2>Paso a paso con neuri.bots</h2>\n"
     "<p>neuri.bots lo hacemos en Neuri. Hoy contesta esto:</p>\n" + neuri +
     '<p class="nota">Estado del servicio consultado el 1 de diciembre de 2026.</p>\n'
     + pasos_html(PASOS_ES) +
     '<p><a href="/sigue-disponible/#alta"><b>Quiero mi asistente →</b></a> · <a href="/sigue-disponible/creadores/">Si eres creador: comentan una palabra y les llega tu link</a></p></section>\n'
     "<section><h2>Precio</h2><p>Básico US$49 y Pro US$69 al mes, fijo: sin cobro por contacto ni por mensaje (hasta 1,000 mensajes al día por cuenta). "
     "Los primeros 7 días son gratis y se cobra el día 8; sin contrato. Los cobros de Meta por mensajes de WhatsApp van aparte, en tu cuenta de WhatsApp Business. "
     '<a href="/sigue-disponible/#precios">Ver precios</a>.</p></section>\n')


FUENTES_ES = [
 (U["ig"], "Meta para desarrolladores: Private Replies (Instagram)", HOY["es"]),
 (U["msg"], "Meta para desarrolladores: política de Messenger Platform e IG Messaging API", HOY["es"]),
 (U["wa"], "Meta para desarrolladores: WhatsApp, ventana de atención al cliente", HOY["es"]),
 (U["wap"], "Meta para desarrolladores: WhatsApp, cobro de mensajes de servicio desde el 1-oct-2026", HOY["es"]),
 (U["mbs"], "Ayuda de Meta Business Suite: automatizaciones de la bandeja", HOY["es"]),
 (U["tt"], "TikTok API for Business: comentarios de videos orgánicos", HOY["es"]),
 (U["ttdm"], "TikTok API for Business: acceso a Business Messaging API", HOY["es"]),
 ("/sigue-disponible/#precios", "neuri.bots: precios", HOY["es"]),
 ("/sigue-disponible/terminos/", "neuri.bots: términos (sección 9, comentarios de TikTok)", HOY["es"]),
]

# ── EN ─────────────────────────────────────────────────────────────────────────────────────────
PASOS_EN = [
 ("Try how it would answer for your type of business",
  "In the <a href=\"/en/still-available/#demo\">neuri.bots</a> demo you pick your business type, the tone and what it should handle on its own, then message it as a customer. You see how it answers “is this still available?”, prices and holds before you pay.",
  figura("demo", "en", "neuri.bots demo: a customer asks if the dresser is still available and the assistant answers with the price and holds it",
         "Demo on the neuri.bots page with a sample business (Mariana’s Finds). Screenshot taken December 1, 2026."), "demo"),
 ("Sign up: your details, your business and how you get paid",
  "It takes 4 steps and about 3 minutes: your name, US cell number, email, business type and payment methods, plus the sheet with your items, prices and delivery. You add your card when you sign up; the first 7 days are free and you’re charged on day 8.",
  figura("alta", "en", "neuri.bots sign-up form, step 1 of 4: name, cell number and email",
         "Step 1 of sign-up at neuri.tech/en/still-available. Screenshot taken December 1, 2026."), "alta"),
 ("Sign in to My assistant",
  "My assistant is the dashboard where you connect your accounts and see every conversation. No password: sign in with Google or with a link sent to your email.",
  figura("entrar", "en", "neuri.bots sign-in screen: continue with Google or get a link by email",
         "sd.neuri.tech/entrar. Screenshot taken December 1, 2026."), "entrar"),
 ("Connect Instagram and your Facebook Page’s Messenger",
  "They connect through Meta’s official connection, with no password sharing. On Instagram you need a professional (business or creator) account. From then on it answers DMs with the information in your sheet.",
  pendiente("Screenshot pending: “Connect Instagram” button in My assistant. To be taken with the test business before publishing."), None),
 ("Connect WhatsApp (if you sell there)",
  "From My assistant you connect your business’s WhatsApp number, also through Meta’s official connection. It answers the same way as on Instagram. Meta charges for some WhatsApp messages; that fee goes to your WhatsApp Business account, not to Neuri.",
  pendiente("Screenshot pending: WhatsApp connection in My assistant."), None),
 ("Connect TikTok to answer comments",
  "Through TikTok’s official API, the assistant reads top-level comments from the last 48 hours on your recent videos. It replies publicly only when the full answer fits, hides comments that look like scams or spam, and hands you anything that needs a person. TikTok direct messages aren’t available yet: coming soon.",
  pendiente("Screenshot pending: TikTok connection in My assistant."), None),
 ("Turn on the comment assistant and your link keyword",
  "The comment assistant stays off until you turn it on. On Instagram, Facebook and TikTok it likes comments, replies with a short “thank you!”, hides spam or alerts you. If you pick a keyword (for example LINK), people who comment it on Instagram get your link by private message: Meta allows one per comment, within 7 days.",
  pendiente("Screenshot pending: comment assistant switch and keyword field in My assistant."), None),
 ("Review what it answered and what it handed to you",
  "Every conversation stays in My assistant with its label (held an item, asked the price…). Haggling and anything it doesn’t know reach you separately, by email and in the dashboard. Pause it with one tap anytime.",
  pendiente("Screenshot pending: My assistant inbox with sample conversations from the test business."), None),
]

Q_EN = [
 ("Can I auto-reply to Instagram comments for free?",
  "Yes, with Meta Business Suite on desktop: the “comment to message” automation replies by message to comments with specific hashtags, and custom keywords reply to messages that contain up to 5 exact keywords. It works if you always say the same thing. To answer each different question with your prices and stock you need an assistant connected to the official API."),
 ("How do I get it to answer “is this still available?” on its own?",
  "It needs to know what you have: neuri.bots reads your catalog sheet and answers availability, price, delivery and holds. Before sending a price it checks it against your sheet; if it isn’t there, it hands you the chat."),
 ("Can I DM everyone who comments?",
  "Only one message per comment, within 7 days of the comment; on a Live, only while it’s broadcasting. If the person replies, you have 24 hours to keep the conversation going. These are Meta’s rules for every tool (checked December 1, 2026)."),
 ("Does it answer TikTok DMs?",
  "Not yet: today neuri.bots answers TikTok comments. DMs use TikTok’s Business Messaging API, which requires an extra US data security review; we’ll let you know when they’re available for your business."),
 ("How much does answering on WhatsApp cost?",
  "neuri.bots charges a flat price (Basic US$49 or Pro US$69 a month) with no per-message fee. Separately, since October 1, 2026 Meta charges per message for WhatsApp service messages, billed to your WhatsApp Business account. And once 24 hours pass since the customer’s last message, only approved templates can be sent."),
 ("Can my account get banned for using a bot?",
  "neuri.bots uses Meta’s official connection and TikTok’s official API, not unofficial apps or your password, follows the limits above, and tells customers they’re talking to an automated assistant."),
]


def cuerpo_en():
    reglas = tabla(
        ["Network", "What can be answered automatically", "Official limit", "Source"],
        [("Instagram", "Public comment replies and one private message to the commenter; DMs",
          "One private message per comment, within 7 days (on Live, only during the broadcast). If the person replies, 24 h to continue.",
          f'<a href="{U["ig"]}" rel="nofollow">Meta, Private Replies</a>'),
         ("Facebook (your Page’s Messenger)", "Page comments and Messenger messages",
          "Private reply to a comment within 7 days. 24-hour window from the customer’s last message (up to 7 days if it came from a Messenger ad).",
          f'<a href="{U["msg"]}" rel="nofollow">Meta, Messenger and IG policy</a>'),
         ("WhatsApp", "Messages (there are no comments)",
          "24 h from the customer’s message; after that, only approved templates. Since October 1, 2026 Meta charges for service messages.",
          f'<a href="{U["wa"]}" rel="nofollow">Meta, WhatsApp</a>'),
         ("TikTok", "Reply to, like and hide comments on your videos",
          "DMs via API require a verified Business account or Advanced Access and, in the US, an extra data security review.",
          f'<a href="{U["ttdm"]}" rel="nofollow">TikTok, Business Messaging API</a>')],
        "Limits by network — swipe to see all columns")
    neuri = tabla(
        ["Channel", "Comments", "Direct messages"],
        [("Instagram", "Yes", "Yes"), ("Facebook", "Yes", "Yes (Messenger)"), ("WhatsApp", "Not applicable", "Yes"),
         ("TikTok", "Yes", "Coming soon")],
        "What neuri.bots answers today")
    return (
     "<section><h2>Each network’s rules</h2>\n<p>They apply to every tool, ours included. Know them before you choose.</p>\n" + reglas +
     f'<p class="nota">Checked in the official documentation on {HOY["en"]}. Platforms change their rules; see the sources at the end.</p></section>\n'
     "<section><h2>The free option: Meta’s automations</h2>\n"
     f'<p>If you mostly say the same thing, start with what <a href="{U["mbs"]}" rel="nofollow">Meta Business Suite</a> already includes for Instagram, Facebook and WhatsApp:</p>\n'
     "<ul><li><b>Instant reply</b> to the first message and <b>away message</b>.</li>"
     "<li><b>Frequently asked questions</b>, location, contact info and hours.</li>"
     "<li><b>Custom keywords</b> (desktop only): up to 5 exact keywords per reply; sent after 15 minutes if you haven’t replied.</li>"
     "<li><b>Comment to message</b> (desktop only): replies by message to comments with specific hashtags.</li></ul>\n"
     "<p>It doesn’t know which items you still have or their price. When every customer asks something different, you need an assistant that reads your catalog.</p></section>\n"
     "<section><h2>Step by step with neuri.bots</h2>\n"
     "<p>neuri.bots is made by us at Neuri. Today it answers:</p>\n" + neuri +
     '<p class="nota">Service status checked December 1, 2026.</p>\n'
     + pasos_html(PASOS_EN) +
     '<p><a href="/en/still-available/#signup"><b>Get my assistant →</b></a> · <a href="/en/still-available/creators/">Creators: people comment a word and get your link</a></p></section>\n'
     "<section><h2>Price</h2><p>Basic US$49 and Pro US$69 a month, flat: no per-contact or per-message fee (up to 1,000 messages a day per account). "
     "The first 7 days are free and you’re charged on day 8; no contract. Meta’s WhatsApp message fees are separate, on your WhatsApp Business account. "
     '<a href="/en/still-available/#precios">See pricing</a>.</p></section>\n')


FUENTES_EN = [
 (U["ig"], "Meta for Developers: Private Replies (Instagram)", HOY["en"]),
 (U["msg"], "Meta for Developers: Messenger Platform and IG Messaging API policy", HOY["en"]),
 (U["wa"], "Meta for Developers: WhatsApp customer service window", HOY["en"]),
 (U["wap"], "Meta for Developers: WhatsApp service messages billed from Oct 1, 2026", HOY["en"]),
 (U["mbs"], "Meta Business Suite Help: Inbox automations", HOY["en"]),
 (U["tt"], "TikTok API for Business: organic video comments", HOY["en"]),
 (U["ttdm"], "TikTok API for Business: access to the Business Messaging API", HOY["en"]),
 ("/en/still-available/#precios", "neuri.bots: pricing", HOY["en"]),
 ("/en/still-available/terms/", "neuri.bots: terms (section 9, TikTok comments)", HOY["en"]),
]

SUPPLY_ES = ["Cuenta profesional de Instagram o página de Facebook", "Hoja con tus piezas, precios, entregas y pagos"]
SUPPLY_EN = ["Instagram professional account or Facebook Page", "Sheet with your items, prices, delivery and payments"]

PAGINAS = [
 dict(path=ES, alt=EN, lang="es", pasos=PASOS_ES, supply=SUPPLY_ES,
      title="Cómo contestar comentarios de Instagram automáticamente",
      desc="Guía paso a paso para contestar solo comentarios y DMs de Instagram, Facebook, TikTok y WhatsApp: reglas oficiales de Meta y TikTok con fecha, la opción gratis y cómo hacerlo con neuri.bots.",
      h1="Cómo contestar comentarios y DMs automáticamente en Instagram, Facebook, TikTok y WhatsApp",
      lead=("<b>Respuesta corta:</b> si siempre contestas lo mismo, usa las automatizaciones gratis de Meta Business Suite (respuesta instantánea, palabras clave y «comentario a mensaje»). "
            "Si cada cliente pregunta algo distinto («¿sigue disponible?», precio, entrega), conecta un asistente por la API oficial que lea tu catálogo. "
            "En Instagram y Facebook puedes mandar <b>un</b> mensaje privado por comentario dentro de 7 días, y seguir 24 horas si la persona contesta."),
      aviso="Esta guía la hace Neuri (neuri.tech), que hace neuri.bots. Cada límite de plataforma lleva su fuente oficial y fecha, y decimos cuándo te basta la opción gratis.",
      cuerpo=cuerpo_es, faq_t="Preguntas frecuentes", faq=Q_ES, fuentes_t="Fuentes", fuentes=FUENTES_ES),
 dict(path=EN, alt=ES, lang="en", pasos=PASOS_EN, supply=SUPPLY_EN,
      title="How to auto-reply to Instagram comments and DMs",
      desc="Step-by-step guide to auto-reply to comments and DMs on Instagram, Facebook, TikTok and WhatsApp: Meta’s and TikTok’s official rules with dates, the free option, and how to do it with neuri.bots.",
      h1="How to auto-reply to comments and DMs on Instagram, Facebook, TikTok and WhatsApp",
      lead=("<b>Short answer:</b> if you always say the same thing, use Meta Business Suite’s free automations (instant reply, keywords and “comment to message”). "
            "If every customer asks something different (“is this still available?”, price, delivery), connect an assistant through the official API that reads your catalog. "
            "On Instagram and Facebook you can send <b>one</b> private message per comment within 7 days, and keep going for 24 hours if the person replies."),
      aviso="This guide is written by Neuri (neuri.tech), the maker of neuri.bots. Every platform limit has its official source and date, and we say when the free option is enough.",
      cuerpo=cuerpo_en, faq_t="Common questions", faq=Q_EN, fuentes_t="Sources", fuentes=FUENTES_EN),
]

CSS = ("<style>.pasos>li{display:grid;gap:8px}.pasos h3{font-size:20px;line-height:1.3;margin:0;display:flex;gap:10px;align-items:baseline}"
       ".pasos h3::before{content:counter(p);flex:none;display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;"
       "background:var(--acc);color:var(--on-acc);font-size:15px;font-weight:700}"
       ".pasos>li>p{margin:0;max-width:62ch}.pasos figure{max-width:300px;width:100%;margin:8px 0 0}"
       ".pasos figcaption{font-size:13px;color:var(--muted);padding:10px 14px;border-top:1px solid var(--line)}"
       ".pendiente{max-width:300px;margin:8px 0 0;padding:22px 18px;border:2px dashed var(--line);border-radius:var(--radius);"
       "color:var(--muted);font-size:14px}</style>")


def build(p):
    lang, url = p["lang"], "https://neuri.tech/" + p["path"]
    alt_url = "https://neuri.tech/" + p["alt"]
    es_url, en_url = (url, alt_url) if lang == "es" else (alt_url, url)
    og = f'https://neuri.tech/assets/og/{bc.OG[("bots", lang)]}.png'
    locale = "es_US" if lang == "es" else "en_US"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": p["h1"], "description": p["desc"], "url": url, "inLanguage": lang,
         "datePublished": ISO, "dateModified": ISO, "publisher": ORG,
         "about": [{"@type": "SoftwareApplication", "name": "neuri.bots", "applicationCategory": "BusinessApplication"}]},
        howto_ld(p, p["pasos"]), faq_ld(p["faq"], lang)]}
    robots = '<meta name="robots" content="noindex">\n' if PREVIA else ""
    head = (f'<!doctype html>\n<html lang="{lang}" data-brand="bots">\n<head>\n'
            f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{p["title"]}</title>'
            f'<meta name="description" content="{E(p["desc"])}">\n{robots}<link rel="canonical" href="{url}">\n'
            f'<link rel="alternate" hreflang="en-US" href="{en_url}">\n'
            f'<link rel="alternate" hreflang="es-US" href="{es_url}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{en_url}">\n'
            f'<meta property="og:type" content="article"><meta property="og:site_name" content="Neuri"><meta property="og:locale" content="{locale}">\n'
            f'<meta property="og:title" content="{E(p["h1"])}"><meta property="og:description" content="{E(p["desc"])}"><meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
            '<script src="/assets/analytics.js" defer></script>\n</head>\n<body>\n')
    content = (f"{CSS}\n<h1>{p['h1']}</h1>\n<p class=\"lead\">{p['lead']}</p>\n<p class=\"nota\">{p['aviso']}</p>\n"
               + p["cuerpo"]() + faq_html(p["faq_t"], p["faq"]) + fuentes_html(p["fuentes_t"], p["fuentes"]))
    f = R / p["path"] / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(head + "<main>\n<!--contenido-->\n" + content + "<!--/contenido-->\n</main>\n<footer></footer>\n</body>\n</html>\n", encoding="utf-8")
    bc.build(p["path"], ("bots", lang, "/" + p["alt"], "doc"))


if __name__ == "__main__":
    for p in PAGINAS:
        build(p)
