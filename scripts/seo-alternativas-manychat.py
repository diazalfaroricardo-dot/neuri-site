#!/usr/bin/env python3
"""seo-bots-alternativas-manychat (1-dic-2026): «Alternativas a ManyChat en español» (ES) y
«ManyChat alternatives for Instagram shops» (EN), con el mismo template que scripts/seo-contenido-p1.py
(rama seo/contenido-p1): tabla, a favor / en contra, FAQ con FAQPage y fuentes con fecha, envuelto con
scripts/brand-chrome.py.

VISTA PREVIA: las dos páginas llevan <meta name="robots" content="noindex"> (PREVIA = True) para que no
entren al sitemap ni a Google mientras Ricardo no dé su sí. Para publicar: PREVIA = False, volver a
correr esto y seguir docs/seo/alternativas-manychat-publicar.md.

Reglas (las de p1): cada dato de un competidor sale de su sitio (o de su centro de ayuda / blog oficial)
en la fecha que se dice; sin reseñas, sin testimonios, sin cifras inventadas; si no se pudo confirmar,
«ver su sitio». Neuri se presenta como Neuri y dice que hace neuri.bots; neuri.bots va al final.

Uso: python3 scripts/seo-alternativas-manychat.py && python3 scripts/csp-meta.py
"""
import html, importlib.util, json, pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("bc", R / "scripts/brand-chrome.py")
bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)

PREVIA = False
ISO = "2026-12-01"
HOY = {"es": "1 de diciembre de 2026", "en": "December 1, 2026"}
ORG = {"@id": "https://neuri.tech/#org"}
ES, EN = "sigue-disponible/alternativas-manychat/", "en/still-available/manychat-alternatives/"

# ---------------------------------------------------------------------------------------------
# Fuentes (fecha de consulta):
#  ManyChat   help.manychat.com «Manychat subscription: How to choose» (1-dic-2026): 14 · 29 · 69 · 139 al mes
#             pagando el año, de 25 a 25,000 contactos activos, plan gratis hasta 25. manychat.com/pricing
#             (14-nov-2026, /sigue-disponible/vs-manychat/): 17 · 39 · 99 · 199 mes a mes; el precio depende
#             del país de facturación. El 1-dic manychat.com/pricing no se pudo leer directo.
#             4-dic-2026 (elección A de Ricardo): help.manychat.com «Billing FAQ»: «The Pro plan starts at $15/month
#             for up to 500 contacts» → la página dice «Pro desde US$15».
#  SendPulse  sendpulse.com/pricing/messengers (1-dic-2026): gratis 3 bots, 500 suscriptores, 10,000 mensajes;
#             Standard desde US$9.60 y Pro desde US$20 al mes pagando el año (−20 %); mes a mes no se muestra.
#  respond.io respond.io/pricing (23-nov-2026, p1): 79 · 159 · 279 pagando el año; blog oficial
#             respond.io/blog/respondio-pricing (27-sep-2026, leído 1-dic): Starter US$99 mes a mes.
#             El 1-dic respond.io/pricing no se pudo leer directo.
#  Jotform    jotform.com/ai/instagram-agent/pricing (1-dic-2026): Starter gratis 5 agentes / 100 conversaciones;
#             Bronze US$39 (US$34 pagando el año) 1,000 conversaciones; al llegar al límite deja de contestar.
#  Tidio      help.tidio.com/articles/pricing (actualizado 24-nov-2026, leído 4-dic-2026): Starter solo personas
#             US$29 al mes (100 conversaciones) o con Lyro (IA) US$39 al mes (50 conversaciones compartidas).
#             Free 50 conversaciones con personas al mes + 50 de Lyro una vez (tidio.com/pricing, 1-dic-2026).
#  Wati       wati.io/pricing (1-dic-2026): Growth US$59 al mes pagando el año (3 usuarios), Pro 119, Business
#             279; 7 días de prueba; mensajes de plantilla de WhatsApp se cobran aparte. Mes a mes no se muestra.
#  neuri.bots /sigue-disponible/ (1-dic-2026): Básico US$49, Pro US$69; 7 días gratis, se cobra el día 8.
# ---------------------------------------------------------------------------------------------

E = html.escape


CMP_CSS = re.search(r"CMP_CSS = '(.*?)'\n", (pathlib.Path(__file__).resolve().parent / "vs-paginas.py").read_text(encoding="utf-8"))[1]


def tabla(th, rows, aria):
    # En celular (≤560px) la tabla pasa a tarjetas por fila, igual que las páginas «vs».
    head = "".join(f'<th role="columnheader" scope="col">{c}</th>' for c in th)
    body = "".join('<tr role="row">' + f'<th role="rowheader" scope="row">{r[0]}</th>'
                   + "".join(f'<td role="cell" data-label="{h}">{c}</td>' for h, c in zip(th[1:], r[1:])) + "</tr>" for r in rows)
    return (f'{CMP_CSS}<div class="tabla cmp" tabindex="0" role="region" aria-label="{aria}"><table role="table">\n'
            f'<tr class="cmp-cab" role="row">{head}</tr>\n{body}</table></div>\n')


def faq_html(titulo, qs):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>\n" for q, a in qs)
    return f'<section id="preguntas"><h2>{titulo}</h2>\n<div class="faq">\n{items}</div></section>\n'


def txt(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def faq_ld(qs, lang):
    return {"@type": "FAQPage", "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in qs]}


def fuentes_html(titulo, fs):
    li = "".join(f'<li><a href="{h}" rel="nofollow">{n}</a> — {d}</li>' for h, n, d in fs)
    return f'<section><h2>{titulo}</h2><ul class="nota">{li}</ul></section>\n'


def opcion(n, nombre, conviene, pro, contra, extra=""):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return (f"<section><h2>{n}. {nombre}</h2>\n<p>{conviene}</p>\n"
            f'<div class="procon"><div><h3>{"A favor" if n_lang[0] == "es" else "Pros"}</h3><ul>{li(pro)}</ul></div>'
            f'<div><h3>{"En contra" if n_lang[0] == "es" else "Cons"}</h3><ul>{li(contra)}</ul></div></div>\n{extra}</section>\n')


n_lang = ["es"]

# ── ES ─────────────────────────────────────────────────────────────────────────────────────────
Q_ES = [
 ("¿Cuál es la mejor alternativa a ManyChat en español?",
  "Depende de por qué te quieres cambiar. Si quieres seguir armando flujos y empezar gratis, SendPulse (hasta 500 suscriptores). Si buscas un agente de IA con plan gratis, Jotform o Tidio, con límite de conversaciones. Si tienes un equipo contestando WhatsApp e Instagram, respond.io o Wati. Si vendes por Instagram y casi todo es «¿sigue disponible?», neuri.bots, que hacemos nosotros, contesta desde tu hoja por US$49 al mes fijo."),
 ("¿Hay alternativas gratis a ManyChat?",
  "Sí, con límites (datos de sus sitios el 1 de diciembre de 2026): SendPulse gratis con 3 bots, 500 suscriptores y 10,000 mensajes al mes; Jotform gratis con 100 conversaciones al mes; Tidio gratis con 50 conversaciones con personas al mes. ManyChat mismo es gratis hasta 25 contactos. neuri.bots no tiene plan gratis: los primeros 7 días son gratis y se cobra el día 8."),
 ("¿Por qué ManyChat sube de precio cada mes?",
  "Porque cada plan trae un tope de contactos activos (de 25 a 25,000) y arriba del tope pasas a un plan más caro o pagas por contacto extra. SendPulse también sube con tus suscriptores, y Jotform, Tidio y respond.io cuentan conversaciones o contactos. neuri.bots cobra un precio fijo, sin contar contactos ni mensajes (hasta 1,000 mensajes al día por cuenta)."),
 ("¿Cuál conviene para una tienda que vende por Instagram?",
  "Si la mayoría de tus DMs son «¿sigue disponible?», precio, entrega y apartados, te conviene algo que conteste desde tu catálogo sin que armes flujos: eso hace neuri.bots. Si quieres armar campañas, sorteos o embudos a tu gusto, ManyChat o SendPulse te dan más control."),
 ("¿Cómo me cambio de ManyChat sin problemas?",
  "Desconecta ManyChat de tu Instagram antes de conectar otro bot, para que no contesten dos a la vez. En neuri.bots solo necesitas tu cuenta de Instagram o tu página de Facebook y una hoja con tus piezas, precios, entregas y pagos; lo ves contestar antes de poner tu tarjeta y se conecta con la conexión oficial de Meta."),
 ("¿Y si también vendo por WhatsApp?",
  "ManyChat (desde Pro), SendPulse, respond.io, Wati, Tidio y neuri.bots contestan en WhatsApp. En WhatsApp, Meta cobra algunos mensajes (por ejemplo, plantillas); ese cobro es aparte del precio de cada herramienta."),
]

def cuerpo_es():
    n_lang[0] = "es"
    t = tabla(
        ["Opción", "Precio de entrada al mes", "Plan gratis", "Cómo cobra", "Consultado"],
        [("ManyChat", "Pro desde US$15 (hasta 500 contactos)", "Sí, hasta 25 contactos", "Por contactos activos", "4 dic 2026 (ayuda)"),
         ("Jotform AI Agents", "US$39 mes a mes (US$34 pagando el año)", "Sí, 100 conversaciones al mes", "Por conversaciones", "1 dic 2026"),
         ("respond.io", "US$99 mes a mes (US$79 pagando el año)", "No; prueba gratis", "Plan + contactos activos al mes", "23 nov 2026 (precios) · 1 dic 2026 (blog)"),
         ("SendPulse", "US$9.60 pagando el año; mes a mes: ver su sitio", "Sí, 500 suscriptores y 10,000 mensajes", "Por suscriptores", "1 dic 2026"),
         ("Tidio", "Starter US$29 mes a mes, solo personas (US$39 con Lyro, su IA)", "Sí, 50 conversaciones con personas al mes", "Por conversaciones", "4 dic 2026 (ayuda)"),
         ("Wati", "US$59 pagando el año; mes a mes: ver su sitio", "No; 7 días de prueba", "Plan + usuarios; plantillas de WhatsApp aparte", "1 dic 2026"),
         ("neuri.bots (nuestro)", "<b>US$49 fijo</b> (Pro US$69)", "No; 7 días gratis, se cobra el día 8", "Precio fijo, sin cobro por contacto ni por mensaje", "1 dic 2026")],
        "Tabla — desliza para ver todas las columnas")
    return (
     "<section><h2>Las 7 opciones en una tabla</h2>\n" + t +
     '<p class="nota">Precios en dólares de EE. UU., tomados de la página de precios o del centro de ayuda de cada uno en la fecha de la última columna. '
     "Pueden cambiar y algunos dependen de tu país; revisa las fuentes abajo antes de pagar.</p>\n"
     '<p class="nota"><b>Cómo ordenamos:</b> primero ManyChat, que es la que quieres comparar; luego las demás en orden alfabético; neuri.bots al final porque es nuestra.</p></section>\n'
     + opcion(1, "ManyChat — el punto de partida",
        "<b>Para quién:</b> quien quiere armar sus propios flujos, sorteos y embudos en muchos canales.",
        ["Editor de flujos con plantillas; el más conocido.", "Instagram, Messenger, WhatsApp, TikTok, Telegram, SMS y correo.", "Plan gratis hasta 25 contactos."],
        ["Pro desde US$15 al mes con hasta 500 contactos; el precio sube con tus contactos activos.", "Su IA viene desde el plan Pro; el precio final depende del país de facturación.", "Tú armas y mantienes cada flujo."],
        '<p><a href="/sigue-disponible/vs-manychat/">neuri.bots vs ManyChat, punto por punto</a></p>')
     + opcion(2, "Jotform AI Agents — agente de IA con plan gratis",
        "<b>Para quién:</b> quien ya usa Jotform o quiere un agente de IA para Instagram sin pagar al principio.",
        ["Plan gratis: 5 agentes y 100 conversaciones al mes.", "Bronze US$39 al mes (US$34 pagando el año) con 1,000 conversaciones.", "Se entrena con tu información y tus formularios."],
        ["Al llegar al límite de conversaciones, el agente deja de contestar hasta el siguiente mes o hasta que subas de plan.", "El límite se comparte con todos tus agentes de Jotform."])
     + opcion(3, "respond.io — bandeja para equipos",
        "<b>Para quién:</b> equipos con varias personas contestando y WhatsApp tan importante como Instagram.",
        ["Bandeja compartida para varios agentes y canales.", "Automatizaciones e IA para repartir y contestar conversaciones."],
        ["Sin plan gratis; Starter US$99 mes a mes (US$79 pagando el año).", "Cobra también por contactos activos al mes.", "Pensado para equipos: para una sola persona puede sobrar."])
     + opcion(4, "SendPulse — plan gratis amplio",
        "<b>Para quién:</b> quien quiere seguir armando flujos como en ManyChat y empezar gratis.",
        ["Gratis: 3 bots, 500 suscriptores y 10,000 mensajes al mes.", "Standard desde US$9.60 y Pro desde US$20 al mes pagando el año.", "Sitio en español; también hace correo."],
        ["El precio sube con tus suscriptores.", "Su página no muestra el precio mes a mes.", "Igual que ManyChat, tú armas los flujos."])
     + opcion(5, "Tidio — chat de tu sitio con IA",
        "<b>Para quién:</b> tiendas con página web que quieren un solo lugar para el chat del sitio y las redes.",
        ["Plan gratis con 50 conversaciones con personas al mes, y 50 conversaciones de su IA (Lyro) una sola vez.", "Starter US$29 al mes con 100 conversaciones con personas; con Lyro (su IA) US$39 al mes y 50 conversaciones."],
        ["Cuenta conversaciones: con Lyro, la IA y tu equipo comparten el mismo límite del mes.", "Está pensado sobre todo para el chat de tu sitio web."])
     + opcion(6, "Wati — WhatsApp primero",
        "<b>Para quién:</b> negocios que venden sobre todo por WhatsApp y además atienden Instagram.",
        ["Bandeja con WhatsApp, Instagram, Facebook y TikTok.", "Growth US$59 al mes pagando el año, con 3 usuarios; 7 días de prueba."],
        ["Los mensajes de plantilla de WhatsApp se cobran aparte.", "Su página no muestra el precio mes a mes; sin plan gratis."])
     + opcion(7, "neuri.bots — la hacemos nosotros",
        "<b>Para quién:</b> tiendas que venden por Instagram, Messenger o WhatsApp y contestan lo mismo todo el día.",
        ["Contesta «¿sigue disponible?», precio, entrega y pagos con la información de tu hoja, y revisa cada precio contra tu hoja antes de mandarlo.",
         "Aparta piezas y manda tu link a quien comenta.", "Básico US$49 y Pro US$69 al mes, fijo: sin cobro por contacto ni por mensaje; mes a mes, sin contrato."],
        ["No es un editor de flujos: no armas embudos ni sorteos a tu gusto.", "Sin plan gratis (7 días gratis; se cobra el día 8).",
         "Es una IA y se puede equivocar: si no sabe algo te pasa la plática, y ves cada conversación."],
        '<p><a href="/sigue-disponible/#alta"><b>Quiero mi asistente →</b></a></p>')
     + "<section><h2>Cómo elegir en 3 preguntas</h2><ol>"
       "<li><b>¿Quieres armar flujos o que ya conteste?</b> Armar: ManyChat o SendPulse. Que conteste solo: un agente de IA (Jotform, Tidio) o neuri.bots si vendes por Instagram.</li>"
       "<li><b>¿Contestas tú o un equipo?</b> Equipo con bandeja compartida: respond.io o Wati.</li>"
       "<li><b>¿Cuánto pagarás cuando crezcas?</b> Compara el precio con 1,000 o 5,000 contactos o conversaciones al mes, no solo el de entrada.</li></ol></section>\n")


FUENTES_ES = [
 ("https://help.manychat.com/hc/en-us/articles/25800347122716-Manychat-subscription-How-to-choose-the-right-one-for-you", "Manychat: cómo elegir tu suscripción (centro de ayuda)", HOY["es"]),
 ("https://help.manychat.com/hc/en-us/articles/14281409288604-Billing-FAQ", "Manychat: preguntas de cobro (centro de ayuda)", "4 de diciembre de 2026"),
 ("https://www.jotform.com/ai/instagram-agent/pricing/", "jotform.com/ai/instagram-agent/pricing", HOY["es"]),
 ("https://respond.io/pricing", "respond.io/pricing", "23 de noviembre de 2026"),
 ("https://respond.io/blog/respondio-pricing", "respond.io: cómo elegir tu plan (blog oficial, 27 de septiembre de 2026)", "leído el " + HOY["es"]),
 ("https://sendpulse.com/pricing/messengers", "sendpulse.com/pricing/messengers", HOY["es"]),
 ("https://help.tidio.com/articles/pricing/", "Tidio: planes y precios (centro de ayuda, actualizado el 24 de noviembre de 2026)", "4 de diciembre de 2026"),
 ("https://wati.io/pricing", "wati.io/pricing", HOY["es"]),
 ("/sigue-disponible/#precios", "neuri.bots: precios", HOY["es"]),
]

# ── EN ─────────────────────────────────────────────────────────────────────────────────────────
Q_EN = [
 ("What is the best ManyChat alternative for an Instagram shop?",
  "It depends on why you want to switch. To keep building flows and start free, SendPulse (up to 500 subscribers). For an AI agent with a free plan, Jotform or Tidio, with conversation limits. For a team answering WhatsApp and Instagram, respond.io or Wati. If you sell on Instagram and most DMs are “is this still available?”, neuri.bots, which we make, answers from your sheet for a flat US$49 a month, in English and Spanish."),
 ("Are there free ManyChat alternatives?",
  "Yes, with limits (from their sites on December 1, 2026): SendPulse is free for 3 bots, 500 subscribers and 10,000 messages a month; Jotform is free for 100 conversations a month; Tidio is free for 50 human conversations a month. ManyChat itself is free up to 25 contacts. neuri.bots has no free plan: the first 7 days are free and you are charged on day 8."),
 ("Why does ManyChat get more expensive every month?",
  "Each plan has an active-contact cap (from 25 to 25,000); above it you move to a pricier plan or pay per extra contact. SendPulse also grows with subscribers, and Jotform, Tidio and respond.io count conversations or contacts. neuri.bots charges a flat price, with no per-contact or per-message fee (up to 1,000 messages a day per account)."),
 ("Is there a ManyChat alternative that answers in Spanish?",
  "Most tools on this list can reply in Spanish if you set them up that way, and SendPulse has a Spanish site. neuri.bots is built for shops in the US and Mexico that sell in Spanish and English, and replies in the buyer's language."),
 ("How do I switch from ManyChat?",
  "Disconnect ManyChat from your Instagram before connecting another bot, so two bots don't reply at once. For neuri.bots you only need your Instagram account or Facebook Page and a sheet with your items, prices, delivery and payment options; you see it reply before you add your card, and it connects through Meta's official connection."),
 ("What about WhatsApp?",
  "ManyChat (from Pro), SendPulse, respond.io, Wati, Tidio and neuri.bots answer on WhatsApp. Meta charges for some WhatsApp messages (such as templates); that fee is separate from each tool's price."),
]


def cuerpo_en():
    n_lang[0] = "en"
    t = tabla(
        ["Option", "Entry price per month", "Free plan", "How it charges", "Checked"],
        [("ManyChat", "Pro from US$15 (up to 500 contacts)", "Yes, up to 25 contacts", "By active contacts", "Dec 4, 2026 (help)"),
         ("Jotform AI Agents", "US$39 monthly (US$34 billed yearly)", "Yes, 100 conversations a month", "By conversations", "Dec 1, 2026"),
         ("respond.io", "US$99 monthly (US$79 billed yearly)", "No; free trial", "Plan + monthly active contacts", "Nov 23, 2026 (pricing) · Dec 1, 2026 (blog)"),
         ("SendPulse", "US$9.60 billed yearly; monthly: see their site", "Yes, 500 subscribers and 10,000 messages", "By subscribers", "Dec 1, 2026"),
         ("Tidio", "Starter US$29 monthly, human only (US$39 with Lyro, its AI)", "Yes, 50 human conversations a month", "By conversations", "Dec 4, 2026 (help)"),
         ("Wati", "US$59 billed yearly; monthly: see their site", "No; 7-day trial", "Plan + seats; WhatsApp templates extra", "Dec 1, 2026"),
         ("neuri.bots (ours)", "<b>US$49 flat</b> (Pro US$69)", "No; 7 days free, charged on day 8", "Flat price, no per-contact or per-message fee", "Dec 1, 2026")],
        "Table — swipe to see all columns")
    return (
     "<section><h2>All 7 options in one table</h2>\n" + t +
     '<p class="nota">Prices in US dollars, taken from each pricing page or help center on the date in the last column. '
     "They can change and some depend on your country; check the sources below before you pay.</p>\n"
     '<p class="nota"><b>How we ordered them:</b> ManyChat first, since it is what you are comparing against; then the rest alphabetically; neuri.bots last because it is ours.</p></section>\n'
     + opcion(1, "ManyChat — the starting point",
        "<b>Best for:</b> people who want to build their own flows, giveaways and funnels across many channels.",
        ["Flow builder with templates; the best known.", "Instagram, Messenger, WhatsApp, TikTok, Telegram, SMS and email.", "Free plan up to 25 contacts."],
        ["Pro from US$15 a month for up to 500 contacts; price grows with active contacts.", "AI starts on Pro; the final price depends on your billing country.", "You build and maintain every flow."],
        '<p><a href="/en/still-available/vs-manychat/">neuri.bots vs ManyChat, point by point</a></p>')
     + opcion(2, "Jotform AI Agents — AI agent with a free plan",
        "<b>Best for:</b> Jotform users, or anyone who wants an Instagram AI agent without paying up front.",
        ["Free plan: 5 agents and 100 conversations a month.", "Bronze US$39 a month (US$34 billed yearly) with 1,000 conversations.", "Trains on your information and your forms."],
        ["When you hit the conversation limit, the agent stops replying until next month or until you upgrade.", "The limit is shared across all your Jotform agents."])
     + opcion(3, "respond.io — inbox for teams",
        "<b>Best for:</b> teams with several people replying, where WhatsApp matters as much as Instagram.",
        ["Shared inbox for many agents and channels.", "Automations and AI to route and answer conversations."],
        ["No free plan; Starter US$99 monthly (US$79 billed yearly).", "Also charges by monthly active contacts.", "Built for teams: may be more than a solo seller needs."])
     + opcion(4, "SendPulse — generous free plan",
        "<b>Best for:</b> people who want to keep building flows like in ManyChat and start free.",
        ["Free: 3 bots, 500 subscribers and 10,000 messages a month.", "Standard from US$9.60 and Pro from US$20 a month billed yearly.", "Also does email marketing; site in Spanish."],
        ["Price grows with subscribers.", "Its page doesn't show the monthly-billing price.", "Like ManyChat, you build the flows."])
     + opcion(5, "Tidio — website chat with AI",
        "<b>Best for:</b> shops with a website that want one place for site chat and social.",
        ["Free plan with 50 human conversations a month, plus 50 AI (Lyro) conversations once.", "Starter US$29 a month with 100 human conversations; with Lyro (its AI) US$39 a month and 50 conversations."],
        ["Counts conversations: with Lyro, the AI and your team share the same monthly limit.", "Built mainly around your website chat."])
     + opcion(6, "Wati — WhatsApp first",
        "<b>Best for:</b> businesses that sell mostly on WhatsApp and also handle Instagram.",
        ["Inbox with WhatsApp, Instagram, Facebook and TikTok.", "Growth US$59 a month billed yearly, 3 seats; 7-day trial."],
        ["WhatsApp template messages are charged separately.", "Its page doesn't show the monthly price; no free plan."])
     + opcion(7, "neuri.bots — made by us",
        "<b>Best for:</b> shops that sell on Instagram, Messenger or WhatsApp and answer the same questions all day.",
        ["Answers “is this still available?”, price, delivery and payment from your sheet, and checks every price against your sheet before sending it.",
         "Holds items and sends your link to people who comment.", "Basic US$49 and Pro US$69 a month, flat: no per-contact or per-message fee; month to month, no contract."],
        ["Not a flow builder: you don't design custom funnels or giveaways.", "No free plan (7 days free; charged on day 8).",
         "It's AI and can make mistakes: when it doesn't know, it hands you the chat, and you see every conversation."],
        '<p><a href="/en/still-available/#alta"><b>Get my assistant →</b></a></p>')
     + "<section><h2>How to choose in 3 questions</h2><ol>"
       "<li><b>Build flows, or have it just answer?</b> Build: ManyChat or SendPulse. Just answer: an AI agent (Jotform, Tidio), or neuri.bots if you sell on Instagram.</li>"
       "<li><b>Is it you or a team?</b> A team with a shared inbox: respond.io or Wati.</li>"
       "<li><b>What will you pay as you grow?</b> Compare the price at 1,000 or 5,000 contacts or conversations a month, not just the entry price.</li></ol></section>\n")


FUENTES_EN = [(h, n.replace("Manychat: cómo elegir tu suscripción (centro de ayuda)", "Manychat: how to choose your subscription (help center)")
               .replace("respond.io: cómo elegir tu plan (blog oficial, 27 de septiembre de 2026)", "respond.io: how to choose a plan (official blog, Sept 27, 2026)")
               .replace("neuri.bots: precios", "neuri.bots: pricing")
               .replace("Manychat: preguntas de cobro (centro de ayuda)", "Manychat: billing FAQ (help center)")
               .replace("Tidio: planes y precios (centro de ayuda, actualizado el 24 de noviembre de 2026)", "Tidio: plans and pricing (help center, updated November 24, 2026)").replace("/sigue-disponible/#precios", "/en/still-available/#precios"),
               d.replace(HOY["es"], HOY["en"]).replace("14 de noviembre de 2026", "November 14, 2026").replace("4 de diciembre de 2026", "December 4, 2026")
               .replace("23 de noviembre de 2026", "November 23, 2026").replace("leído el", "read on"))
              for h, n, d in FUENTES_ES]
FUENTES_EN[-1] = ("/en/still-available/#precios", "neuri.bots: pricing", HOY["en"])

PAGINAS = [
 dict(path=ES, alt=EN, lang="es",
      title="Alternativas a ManyChat en español (2026): 7 opciones",
      desc="7 alternativas a ManyChat para tiendas que venden por Instagram: precio de entrada con fecha y fuente, plan gratis, cómo cobra y a favor y en contra de cada una.",
      h1="Alternativas a ManyChat en español (2026): 7 opciones para tiendas de Instagram",
      lead=("<b>Respuesta corta:</b> si ManyChat te sale caro porque cobra por contactos, las alternativas más usadas son <b>SendPulse</b> (gratis hasta 500 suscriptores), "
            "<b>Jotform</b> y <b>Tidio</b> (agentes de IA con plan gratis y límite de conversaciones), y <b>respond.io</b> y <b>Wati</b> (bandejas para equipos, desde US$59–79 al mes pagando el año). "
            "Si tienes una tienda que vende por Instagram y casi todo es «¿sigue disponible?», <b>neuri.bots</b> contesta desde tu hoja por US$49 al mes fijo."),
      aviso="Esta guía la hace Neuri (neuri.tech), que hace neuri.bots. Por eso va al final, cada precio lleva su fecha y su fuente, y decimos cuándo conviene otra.",
      cuerpo=cuerpo_es, faq_t="Preguntas frecuentes", faq=Q_ES, fuentes_t="Fuentes", fuentes=FUENTES_ES,
      about=["ManyChat", "Jotform AI Agents", "respond.io", "SendPulse", "Tidio", "Wati", "neuri.bots"]),
 dict(path=EN, alt=ES, lang="en",
      title="ManyChat alternatives for Instagram shops (2026)",
      desc="7 ManyChat alternatives for shops that sell on Instagram: dated entry prices with sources, free plans, how each one charges, and honest pros and cons.",
      h1="ManyChat alternatives for Instagram shops (2026): 7 options",
      lead=("<b>Short answer:</b> if ManyChat gets expensive because it charges by contacts, the common alternatives are <b>SendPulse</b> (free up to 500 subscribers), "
            "<b>Jotform</b> and <b>Tidio</b> (AI agents with free plans and conversation limits), and <b>respond.io</b> and <b>Wati</b> (team inboxes, from US$59–79 a month billed yearly). "
            "If you run a shop that sells on Instagram and most DMs are “is this still available?”, <b>neuri.bots</b> answers from your sheet, in English or Spanish, for a flat US$49 a month."),
      aviso="This guide is written by Neuri (neuri.tech), the maker of neuri.bots. That's why it's listed last, every price has a date and a source, and we say when another tool fits better.",
      cuerpo=cuerpo_en, faq_t="Common questions", faq=Q_EN, fuentes_t="Sources", fuentes=FUENTES_EN,
      about=["ManyChat", "Jotform AI Agents", "respond.io", "SendPulse", "Tidio", "Wati", "neuri.bots"]),
]

CSS = ("<style>.procon{display:grid;gap:12px;grid-template-columns:1fr}"
       "@media(min-width:720px){.procon{grid-template-columns:1fr 1fr}}"
       ".procon h3{margin:.4em 0 .2em}</style>")


def build(p):
    lang, url = p["lang"], "https://neuri.tech/" + p["path"]
    alt_url = "https://neuri.tech/" + p["alt"]
    es_url, en_url = (url, alt_url) if lang == "es" else (alt_url, url)
    og = f'https://neuri.tech/assets/og/{bc.OG[("bots", lang)]}.png'
    locale = "es_US" if lang == "es" else "en_US"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": p["h1"], "description": p["desc"], "url": url, "inLanguage": lang,
         "datePublished": ISO, "dateModified": ISO, "publisher": ORG,
         "about": [{"@type": "SoftwareApplication", "name": n, "applicationCategory": "BusinessApplication"} for n in p["about"]]},
        faq_ld(p["faq"], lang)]}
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
