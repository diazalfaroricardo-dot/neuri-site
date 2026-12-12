#!/usr/bin/env python3
"""estrategia-calculadora-ventas-perdidas-1212 (Ricardo aprobó publicar SOLO la de neuri.bots, ES/EN, 12-dic-2026).
Viene de seo/herramientas-gratis (6cfe014, 23-nov): página propia, indexable, sin pedir correo, con schema
WebApplication + FAQPage. Misma fórmula y valores iniciales que la sección #calculadora de la landing
(assets/bots-v3.js): mensajes/día × 30 × % tarde × % que compra × venta promedio; se paga con
ceil(49 / venta promedio) ventas. Los números iniciales son EJEMPLOS editables, rotulados como tales.

- /sigue-disponible/calculadora-dms/        ES
- /en/still-available/dms-calculator/       EN
Uso: python3 scripts/seo-calculadora-dms.py   (luego csp-meta.py y seo.py si cambian scripts en línea)
"""
import html, importlib.util, json, pathlib, re

R = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("bc", R / "scripts/brand-chrome.py")
bc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)
ISO = "2026-12-12"
E = html.escape
ES_URL, EN_URL = "https://neuri.tech/sigue-disponible/calculadora-dms/", "https://neuri.tech/en/still-available/dms-calculator/"

CSS = """<style data-calc>
.calc{display:grid;gap:18px;grid-template-columns:minmax(0,1fr)}
@media (min-width:760px){.calc{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)}}
.calc-in{display:grid;gap:14px;min-width:0}
.calc-in label{display:grid;gap:6px;font-weight:600;color:var(--ink);font-size:15px}
.calc-in label small{font-weight:400;color:var(--muted);font-size:13.5px}
.calc-in input{font:inherit;font-variant-numeric:tabular-nums;min-height:44px;padding:8px 12px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);width:100%}
.calc-out{display:grid;gap:10px;align-content:start;background:var(--tint);border-radius:12px;padding:18px;min-width:0}
.calc-out .k{font-size:14px;color:var(--tint-ink);font-weight:600}
.calc-out .big{font-weight:600;font-size:clamp(34px,6vw,46px);line-height:1.05;letter-spacing:-.03em;color:var(--ink);font-variant-numeric:tabular-nums}
.calc-out dl{display:grid;grid-template-columns:1fr auto;gap:6px 12px;margin:0;font-size:15px}
.calc-out dt{color:var(--text)}.calc-out dd{margin:0;font-weight:600;color:var(--ink);font-variant-numeric:tabular-nums;text-align:right}
.calc-out p{margin:0;font-size:15px;color:var(--text)}
.calc-out .cta{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;border-radius:999px;background:var(--btn);color:var(--on-btn);font-weight:600;text-decoration:none;justify-self:start}
.ejemplo{font-size:13.5px;color:var(--muted)}
</style>"""


def faq_ld(qs, lang):
    txt = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()
    return {"@type": "FAQPage", "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": txt(q), "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in qs]}


def faq_html(qs, es):
    return ('<section id="preguntas"><h2>' + ("Preguntas frecuentes" if es else "Questions") + '</h2>\n<div class="faq">\n'
            + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>\n" for q, a in qs) + "</div></section>\n")


BOTS_FAQ = [
 ("¿Cómo se calcula lo que pierdo?",
  "Mensajes al día × 30 días × el porcentaje que contestas tarde o nunca × de cada 100 que contestas, cuántos compran × lo que vale una venta. Es la misma fórmula de la calculadora de neuri.bots en su página principal."),
 ("¿De dónde salen los números que vienen puestos?",
  "Son un ejemplo para que veas cómo funciona: 30 mensajes al día, 40 % sin contestar a tiempo, 20 de cada 100 compran y US$60 por venta. Cámbialos por los tuyos; no son promedios del mercado."),
 ("¿Tengo que dejar mi correo para ver el resultado?",
  "No. El cálculo se hace en tu navegador y no guardamos lo que escribes."),
 ("¿Cuántas ventas necesito recuperar para pagar neuri.bots?",
  "El plan Básico cuesta US$49 al mes. Divide 49 entre lo que vale una venta: con ventas de US$60, se paga con 1 venta al mes."),
]
BOTS_BODY = """<h1>¿Cuánto pierdes por DMs sin contestar?</h1>
<p class="lead"><b>Respuesta corta:</b> multiplica los mensajes que te llegan al día por 30, por el porcentaje que contestas tarde o nunca, por cuántos de cada 100 compran y por lo que vale una venta. Pon tus números abajo y lo ves al instante, sin dejar tu correo.</p>
<section aria-label="Calculadora">
<form class="calc" id="calc" onsubmit="return false">
 <div class="calc-in">
  <label for="c-msgs">Mensajes que te llegan al día<input id="c-msgs" type="number" inputmode="numeric" min="0" step="1" value="30"></label>
  <label for="c-late">De esos, los que contestas tarde o nunca (%)<input id="c-late" type="number" inputmode="numeric" min="0" max="100" step="1" value="40"></label>
  <label for="c-close">De cada 100 que sí contestas, ¿cuántos compran?<input id="c-close" type="number" inputmode="numeric" min="0" max="100" step="1" value="20"></label>
  <label for="c-ticket">Lo que vale una venta en promedio (USD)<input id="c-ticket" type="number" inputmode="decimal" min="0" step="1" value="60"></label>
  <p class="ejemplo">Los valores que vienen puestos son un ejemplo. Cámbialos por los tuyos.</p>
 </div>
 <div class="calc-out" aria-live="polite">
  <span class="k">Al mes se te van (USD)</span>
  <div class="big" id="r-money">$4,320</div>
  <dl><dt>Ventas perdidas al mes</dt><dd id="r-sales">72</dd>
  <dt>Mensajes sin respuesta a tiempo al mes</dt><dd id="r-lost">360</dd>
  <dt>Al año (USD)</dt><dd id="r-year">$51,840</dd></dl>
  <p>El plan Básico de neuri.bots cuesta US$49 al mes. <span id="r-be">Se paga con 1 venta.</span></p>
  <a class="cta" href="/sigue-disponible/#alta">Quiero mi asistente</a>
 </div>
</form></section>
<section><h2>Cómo leer el resultado</h2>
<p>Quien pregunta «¿sigue disponible?» y no recibe respuesta en minutos suele seguir buscando. La calculadora cuenta solo esos mensajes: los que contestas tarde o nunca, y de ellos, los que habrían comprado con la misma proporción que tus ventas de hoy.</p>
<ul><li><b>Mensajes sin respuesta a tiempo al mes</b> = mensajes al día × 30 × % tarde o nunca.</li>
<li><b>Ventas perdidas</b> = esos mensajes × de cada 100, cuántos compran.</li>
<li><b>Dinero</b> = ventas perdidas × lo que vale una venta.</li></ul>
<p>Si quieres un número más conservador, baja el porcentaje de los que compran: no todos los que escriben tarde se van.</p></section>
<section><h2>Cómo recuperarlas</h2><p>neuri.bots contesta «¿sigue disponible?», precio, entrega y pagos al momento por Instagram, Messenger y WhatsApp con la información de tu hoja, y te pasa la plática cuando no sabe algo. Precio fijo de US$49 al mes, sin cobro por mensaje.</p>
<p><a href="/sigue-disponible/"><b>Ver cómo funciona →</b></a></p></section>
"""


def bots_js(es):
    return ("""<script>(function(){var f=function(i){return document.getElementById(i)},n=function(i){var v=parseFloat(f(i).value);return isFinite(v)&&v>0?v:0},fmt=new Intl.NumberFormat('en-US',{maximumFractionDigits:0});
function calc(){var m=n('c-msgs'),l=Math.min(n('c-late'),100),c=Math.min(n('c-close'),100),t=n('c-ticket');
var lost=m*30*(l/100),ventas=lost*(c/100),money=ventas*t;
f('r-money').textContent='$'+fmt.format(Math.round(money));f('r-sales').textContent=fmt.format(Math.round(ventas));
f('r-lost').textContent=fmt.format(Math.round(lost));f('r-year').textContent='$'+fmt.format(Math.round(money*12));
var be=t>0?Math.max(1,Math.ceil(49/t)):0;f('r-be').textContent=be?""" + ("('Se paga con '+be+(be===1?' venta.':' ventas.')):'Pon lo que vale una venta para ver cuántas necesitas.';}" if es else "(be===1?'Win back 1 sale a month and it pays for itself.':'Win back '+be+' sales a month and it pays for itself.'):'Enter your average sale to see how many you need.';}") + """
f('calc').addEventListener('input',calc);calc();})();</script>""")

EN_FAQ = [
 ("How do you work out what I lose?",
  "Messages per day × 30 days × the share you answer late or never × out of 100 you answer, how many buy × what one sale is worth. It’s the same formula as the calculator on the neuri.bots main page."),
 ("Where do the starting numbers come from?",
  "They’re an example so you can see how it works: 30 messages a day, 40% not answered in time, 20 out of 100 buy and US$60 per sale. Swap in your own; they aren’t market averages."),
 ("Do I have to leave my email to see the result?",
  "No. The math runs in your browser and we don’t save what you type."),
 ("How many sales do I need to win back to pay for neuri.bots?",
  "The Basic plan is US$49 a month. Divide 49 by what one sale is worth: with US$60 sales, 1 sale a month pays for it."),
]

EN_BODY = """<h1>How much do unanswered DMs cost you?</h1>
<p class="lead"><b>Short answer:</b> multiply the messages you get per day by 30, by the share you answer late or never, by how many out of 100 buy and by what one sale is worth. Enter your numbers below and see it right away, no email needed.</p>
<section aria-label="Calculator">
<form class="calc" id="calc" onsubmit="return false">
 <div class="calc-in">
  <label for="c-msgs">Messages you get per day<input id="c-msgs" type="number" inputmode="numeric" min="0" step="1" value="30"></label>
  <label for="c-late">Of those, the ones you answer late or never (%)<input id="c-late" type="number" inputmode="numeric" min="0" max="100" step="1" value="40"></label>
  <label for="c-close">Out of 100 you do answer, how many buy?<input id="c-close" type="number" inputmode="numeric" min="0" max="100" step="1" value="20"></label>
  <label for="c-ticket">Your average sale (USD)<input id="c-ticket" type="number" inputmode="decimal" min="0" step="1" value="60"></label>
  <p class="ejemplo">The starting values are an example. Swap in your own.</p>
 </div>
 <div class="calc-out" aria-live="polite">
  <span class="k">Every month you lose (USD)</span>
  <div class="big" id="r-money">$4,320</div>
  <dl><dt>Sales lost per month</dt><dd id="r-sales">72</dd>
  <dt>Messages not answered in time per month</dt><dd id="r-lost">360</dd>
  <dt>Per year (USD)</dt><dd id="r-year">$51,840</dd></dl>
  <p>The neuri.bots Basic plan is US$49 a month. <span id="r-be">Win back 1 sale a month and it pays for itself.</span></p>
  <a class="cta" href="/en/still-available/#signup">Get my assistant</a>
 </div>
</form></section>
<section><h2>How to read the result</h2>
<p>Someone who asks “is this still available?” and doesn’t hear back within minutes usually keeps looking. The calculator only counts those messages: the ones you answer late or never, and of those, the ones that would have bought at the same rate as your sales today.</p>
<ul><li><b>Messages not answered in time per month</b> = messages per day × 30 × % late or never.</li>
<li><b>Sales lost</b> = those messages × out of 100, how many buy.</li>
<li><b>Money</b> = sales lost × what one sale is worth.</li></ul>
<p>For a more conservative number, lower the share that buys: not everyone you answer late walks away.</p></section>
<section><h2>How to win them back</h2><p>neuri.bots answers “is this still available?”, price, pickup and payment questions right away on Instagram, Messenger and WhatsApp, using the info in your sheet, and hands the chat to you when it doesn’t know something. Flat price of US$49 a month, no per-message fees.</p>
<p><a href="/en/still-available/"><b>See how it works →</b></a></p></section>
"""

PAGES = [
 dict(path="sigue-disponible/calculadora-dms/", lang="es", alt="/en/still-available/dms-calculator/", url=ES_URL, loc="es_US",
      title="¿Cuánto pierdes por DMs sin contestar? Calculadora",
      desc="Calculadora gratis: cuánto dinero pierdes al mes por los mensajes de Instagram, Messenger y WhatsApp que contestas tarde o nunca. Sin dejar tu correo.",
      name="Calculadora de DMs sin contestar", body=BOTS_BODY, faq=BOTS_FAQ),
 dict(path="en/still-available/dms-calculator/", lang="en", alt="/sigue-disponible/calculadora-dms/", url=EN_URL, loc="en_US",
      title="How much do unanswered DMs cost you? Calculator",
      desc="Free calculator: how much money you lose each month from Instagram, Messenger and WhatsApp messages you answer late or never. No email needed.",
      name="Unanswered DMs calculator", body=EN_BODY, faq=EN_FAQ),
]


def build(p):
    es = p["lang"] == "es"
    og = f'https://neuri.tech/assets/og/{bc.OG[("bots", p["lang"])]}.png'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "name": p["name"], "url": p["url"], "inLanguage": p["lang"], "description": p["desc"],
         "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "isAccessibleForFree": True,
         "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
         "datePublished": ISO, "dateModified": ISO, "publisher": {"@id": "https://neuri.tech/#org"}},
        faq_ld(p["faq"], p["lang"])]}
    head = (f'<!doctype html>\n<html lang="{p["lang"]}" data-brand="bots">\n<head>\n'
            f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(p["title"])}</title>'
            f'<meta name="description" content="{E(p["desc"])}">\n<link rel="canonical" href="{p["url"]}">\n'
            f'<link rel="alternate" hreflang="es-US" href="{ES_URL}">\n<link rel="alternate" hreflang="en-US" href="{EN_URL}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{EN_URL}">\n'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Neuri"><meta property="og:locale" content="{p["loc"]}">\n'
            f'<meta property="og:title" content="{E(p["title"])}"><meta property="og:description" content="{E(p["desc"])}"><meta property="og:url" content="{p["url"]}">\n'
            f'<meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
            '<script src="/assets/analytics.js" defer></script>\n</head>\n<body>\n')
    content = "<!--contenido-->\n" + CSS + "\n" + p["body"] + faq_html(p["faq"], es) + bots_js(es) + "\n<!--/contenido-->\n"
    f = R / p["path"] / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(head + "<main>\n" + content + "</main>\n<footer></footer>\n</body>\n</html>\n", encoding="utf-8")
    bc.build(p["path"], ("bots", p["lang"], p["alt"], "doc"))


if __name__ == "__main__":
    for p in PAGES:
        build(p)
