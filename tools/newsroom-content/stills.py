#!/usr/bin/env python3
"""Piezas fijas (carruseles 1080x1350 e imágenes) a partir de los artículos del Newsroom de neuri.bots.
Estilo aprobado por Ricardo el 5-dic: fondo sólido del color de marca + objeto de producto (celular, recibo,
tarjeta de comentarios), Geist, CTA por marca. Salida: html/<pieza>-<n>.html → render.mjs → png/."""
import html, json, pathlib

D = pathlib.Path(__file__).parent
(D / "html").mkdir(exist_ok=True)
E = html.escape

CSS = """
@font-face{font-family:Geist;src:url(../fonts/geist-latin-wght.woff2) format("woff2");font-weight:100 900}
@font-face{font-family:GeistMono;src:url(../fonts/geist-mono-latin-wght.woff2) format("woff2");font-weight:100 900}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:Geist,sans-serif;-webkit-font-smoothing:antialiased;position:relative}
.g{background:radial-gradient(1100px 800px at 80% -10%,#167A4F 0%,#0B5E3A 55%,#084A2E 100%);color:#fff}
.c{background:#F6F4EE;color:#05080D}
.k{background:radial-gradient(1000px 700px at 20% 0%,#16202A 0%,#05080D 70%);color:#fff}
.pad{position:absolute;inset:0;padding:88px 84px}
.top{display:flex;justify-content:space-between;align-items:center;font:500 24px GeistMono,monospace;letter-spacing:.02em;opacity:.72}
.mark{display:flex;align-items:center;gap:12px;font:700 30px Geist;letter-spacing:-.02em;opacity:1}
.mark i{width:34px;height:34px;border-radius:10px;background:#8FE0B4;display:inline-block;position:relative}
.c .mark i{background:#0B5E3A}
.mark i::after{content:"";position:absolute;left:9px;top:9px;width:16px;height:13px;border-radius:4px 4px 4px 1px;background:#0B5E3A}
.c .mark i::after{background:#F6F4EE}
.mark b{font-weight:700}.mark span{color:#8FE0B4}.c .mark span{color:#0B5E3A}
h1{font-weight:600;font-size:96px;line-height:.98;letter-spacing:-.045em;max-width:900px}
h2{font-weight:600;font-size:76px;line-height:1.02;letter-spacing:-.04em;max-width:900px}
.sub{font-size:36px;line-height:1.3;letter-spacing:-.01em;max-width:840px;opacity:.86;margin-top:28px}
.src{position:absolute;left:84px;bottom:72px;font:400 22px GeistMono;opacity:.62;max-width:900px}
.mint{color:#8FE0B4}.green{color:#0B5E3A}
.obj{position:absolute;filter:drop-shadow(0 60px 80px rgba(0,0,0,.38)) drop-shadow(0 12px 18px rgba(0,0,0,.18))}
.c .obj{filter:drop-shadow(0 50px 70px rgba(5,8,13,.18)) drop-shadow(0 10px 16px rgba(5,8,13,.08))}
/* recibo */
.rc{width:520px;background:#FFFDF8;color:#05080D;padding:44px 40px 54px;font:500 25px GeistMono;
  -webkit-mask:radial-gradient(14px at 50% 100%,#0000 98%,#000) 50% 100%/36px 100% repeat-x}
.rc .t{font:600 30px Geist;letter-spacing:-.02em;margin-bottom:6px}
.rc .s{font-size:20px;color:#56635C;margin-bottom:26px}
.rc .l{display:flex;justify-content:space-between;padding:12px 0;border-top:2px dashed #D8D6CF}
.rc .tot{display:flex;justify-content:space-between;padding-top:20px;margin-top:8px;border-top:3px solid #05080D;font:700 40px Geist;letter-spacing:-.02em}
.rc .note{margin-top:22px;font-size:18px;color:#56635C}
/* celular */
.ph{width:470px;height:960px;border-radius:72px;background:#05080D;padding:16px}
.ph .sc{width:100%;height:100%;border-radius:58px;background:#F2F1EC;overflow:hidden;position:relative;display:flex;flex-direction:column}
.ph .bar{height:120px;background:#fff;border-bottom:1px solid #E1E3DC;display:flex;align-items:flex-end;gap:14px;padding:0 26px 18px;font:600 24px Geist;color:#05080D}
.ph .av{width:44px;height:44px;border-radius:50%;background:#0B5E3A}
.ph .bar small{display:block;font:400 17px Geist;color:#56635C}
.ph .ms{flex:1;padding:26px 20px;display:flex;flex-direction:column;gap:14px;justify-content:flex-end}
.b{max-width:82%;padding:16px 20px;border-radius:26px;font:400 23px/1.32 Geist;color:#05080D}
.b.in{background:#fff;align-self:flex-start;border-bottom-left-radius:8px}
.b.out{background:#0B5E3A;color:#fff;align-self:flex-end;border-bottom-right-radius:8px}
.b.wait{background:#fff;color:#8A938D;align-self:flex-end;font-style:italic}
.tag{display:inline-block;font:500 16px GeistMono;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:4px 10px;margin-bottom:8px}
/* comentarios */
.cm{width:640px;background:#fff;color:#05080D;border-radius:36px;padding:34px 34px 20px}
.cm .h{font:600 24px Geist;margin-bottom:18px;display:flex;justify-content:space-between}
.cm .h span{font-weight:400;color:#56635C}
.cr{display:flex;gap:16px;padding:14px 0}
.cr .a{width:48px;height:48px;border-radius:50%;flex:none}
.cr b{display:block;font:600 19px Geist;color:#56635C;margin-bottom:2px}
.cr p{font:400 24px/1.3 Geist}
.cr.rep{margin-left:64px}
.cr.rep .a{background:#0B5E3A}
.cr.rep b{color:#0B5E3A}
.chips{display:flex;flex-wrap:wrap;gap:16px;max-width:880px}
.chip{font:500 38px Geist;letter-spacing:-.02em;padding:18px 30px;border-radius:999px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.22)}
.c .chip{background:#fff;border-color:#E1E3DC}
.chip.x{text-decoration:line-through;opacity:.5}
ol.rules{list-style:none;counter-reset:r;display:grid;gap:26px;margin-top:56px;max-width:900px}
ol.rules li{counter-increment:r;display:flex;gap:26px;font:500 36px/1.25 Geist;letter-spacing:-.015em}
ol.rules li::before{content:counter(r,decimal-leading-zero);font:500 26px GeistMono;color:#0B5E3A;padding-top:8px;flex:none}
.cta{display:inline-flex;align-items:center;gap:16px;margin-top:48px;background:#fff;color:#05080D;font:600 34px Geist;padding:26px 40px;border-radius:999px}
.g .cta{background:#fff}.c .cta{background:#05080D;color:#fff}
.url{margin-top:28px;font:500 26px GeistMono;opacity:.75}
.b.bot{background:#E4E3DE;color:#56635C;align-self:flex-end;border-bottom-right-radius:8px}
.ap{padding:30px 26px;display:flex;flex-direction:column;gap:16px;background:#F6F4EE;flex:1}
.ap .nh{font:600 20px Geist;color:#0B5E3A}.ap h4{font:600 32px/1.1 Geist;letter-spacing:-.03em;color:#05080D}
.ap .ln{height:14px;border-radius:7px;background:#E1E3DC}.ap .ln.s{width:70%}
.ap .btn{margin-top:10px;align-self:flex-start;background:#05080D;color:#fff;font:600 19px Geist;padding:12px 20px;border-radius:999px}
.meter{width:560px;background:#fff;color:#05080D;border-radius:32px;padding:34px}
.meter .t{font:500 22px GeistMono;color:#56635C}.meter .n{font:600 84px Geist;letter-spacing:-.04em;margin:6px 0 18px}
.meter .bar{height:22px;border-radius:11px;background:#E3EFE7;position:relative;overflow:visible}
.meter .bar i{position:absolute;left:0;top:0;height:22px;border-radius:11px;background:#0B5E3A;width:42%}
.meter .bar u{position:absolute;left:42%;top:0;height:22px;border-radius:0 11px 11px 0;background:#9A3D12;width:58%;text-decoration:none}
.meter .lg{display:flex;justify-content:space-between;margin-top:14px;font:500 20px GeistMono;color:#56635C}
.bub{position:absolute;background:#fff;color:#05080D;font:500 44px Geist;letter-spacing:-.02em;padding:22px 34px;border-radius:40px 40px 40px 10px}
"""


def page(bg, body, n=None, tot=None, src=None):
    top = (f'<div class="top"><div class="mark"><i></i><b>neuri<span>.bots</span></b></div>'
           f'<div>{"Newsroom" if n is None else f"{n:02d} / {tot:02d}"}</div></div>')
    s = f'<div class="src">{src}</div>' if src else ""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{bg}"><div class="pad">{top}{body}</div>{s}</body></html>')


def receipt(title, sub, lines, total, note=""):
    ls = "".join(f'<div class="l"><span>{E(a)}</span><span>{E(b)}</span></div>' for a, b in lines)
    return (f'<div class="rc"><div class="t">{E(title)}</div><div class="s">{E(sub)}</div>{ls}'
            f'<div class="tot"><span>Total</span><span>{E(total)}</span></div>'
            + (f'<div class="note">{E(note)}</div>' if note else "") + '</div>')


def phone(name, msgs, status="en línea"):
    ms = "".join(f'<div class="b {k}">{t}</div>' for k, t in msgs)
    return (f'<div class="ph"><div class="sc"><div class="bar"><div class="av"></div><div>{E(name)}<small>{E(status)}</small></div></div>'
            f'<div class="ms">{ms}</div></div></div>')


def art_phone(tag, title):
    return (f'<div class="ph"><div class="sc"><div class="bar"><div class="av"></div><div>neuri.tech<small>Newsroom</small></div></div>'
            f'<div class="ap"><span class="tag">{E(tag)}</span><h4>{E(title)}</h4><div class="ln"></div><div class="ln"></div><div class="ln s"></div>'
            f'<div class="ln"></div><div class="ln s"></div><div class="btn">Quiero mi asistente</div></div></div></div>')


def comments(title, rows):
    rs = ""
    for who, txt, col, rep in rows:
        rs += (f'<div class="cr{" rep" if rep else ""}"><div class="a" style="background:{col}"></div>'
               f'<div><b>{E(who)}</b><p>{txt}</p></div></div>')
    return f'<div class="cm"><div class="h">{E(title)}</div>{rs}</div>'


SRC_MC = "Ejemplo con números inventados de un bot que cobra por contacto."
ART = "neuri.tech › Newsroom"
OUT = {}

# ── A. Precios de ManyChat ──────────────────────────────────────────────────
viral = receipt("Bot con cobro por contacto", "Mes viral · 6,000 personas te escriben",
                [("Plan base", "US$40.00"), ("2,500 contactos incluidos", "US$0.00"), ("3,500 extra × US$0.05", "US$175.00")],
                "US$215.00", "Ejemplo con números inventados.")
fijo = receipt("neuri.bots Básico", "Mes viral · 6,000 personas te escriben",
               [("Plan Básico", "US$49.00"), ("Contactos", "Sin conteo"), ("Cobro por mensaje", "US$0.00")],
               "US$49.00", "Precio fijo por negocio.")
OUT["a-car"] = [
    page("g", '<div style="margin-top:120px"><h1>Tu mes viral no debería costarte más.</h1>'
              '<p class="sub">Hay bots que cobran por cada persona que te escribe. Esto es lo que significa para tu negocio.</p></div>'
              f'<div class="obj" style="right:-60px;bottom:-140px;transform:rotate(-7deg)">{viral}</div>', 1, 5),
    page("c", '<div style="margin-top:110px"><h2>Hay bots que cobran por <span class="green">contacto activo</span>.</h2>'
              '<p class="sub">Cada persona con la que tu bot platica en el mes cuenta. Te incluyen un número de contactos y cada uno extra se cobra aparte.</p></div>'
              '<div class="obj" style="left:84px;bottom:170px"><div class="meter"><div class="t">Contactos activos · mes viral</div><div class="n">6,000</div>'
              '<div class="bar"><i></i><u></u></div><div class="lg"><span>2,500 incluidos</span><span>+3,500 × US$0.05</span></div></div></div>',
         2, 5, SRC_MC),
    page("g", '<div style="margin-top:96px"><h2>Un reel pega. Te escriben 6,000.</h2></div>'
              f'<div class="obj" style="left:50%;top:420px;transform:translateX(-50%) rotate(2deg)">{viral}</div>', 3, 5,
         "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2>Con <span class="green">neuri.bots</span>, el mes viral cuesta igual.</h2></div>'
              f'<div class="obj" style="left:50%;top:420px;transform:translateX(-50%) rotate(-2deg)">{fijo}</div>', 4, 5,
         "neuri.bots: US$49 al mes, hasta 1,000 mensajes al día por cuenta."),
    page("g", '<div style="margin-top:110px;max-width:470px"><h1 style="font-size:84px">Crece sin miedo a la factura.</h1>'
              '<p class="sub">Lee la comparación completa, con fuentes y fecha.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:330px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Comparativa", "Precio fijo vs. cobro por contacto")}</div>', 5, 5),
]
OUT["a-img"] = [page("c", '<div style="margin-top:40px"><h2>Mismo mes.<br>Dos facturas.</h2></div>'
                     f'<div class="obj" style="left:40px;top:430px;transform:rotate(-5deg) scale(.86);transform-origin:top left">{viral}</div>'
                     f'<div class="obj" style="right:40px;top:500px;transform:rotate(4deg) scale(.86);transform-origin:top right">{fijo}</div>',
                     src="Ejemplo con números inventados.")]

# ── B. Palabras clave vs IA ─────────────────────────────────────────────────
q = "oye cuanto sale el de la foto y si lo mandan a Houston?"
OUT["b-car"] = [
    page("g", '<div style="margin-top:120px;max-width:560px"><h1 style="font-size:88px">Tus clientes no escriben «PRECIO».</h1></div>'
              f'<div class="obj" style="right:10px;top:330px;transform:rotate(5deg)">{phone("Tu tienda", [("in", "hola!"), ("in", E(q))])}</div>', 1, 5),
    page("c", '<div style="margin-top:110px;max-width:470px"><h2 style="font-size:58px">Un bot de palabras clave espera la palabra exacta.</h2>'
              '<p class="sub">Si no la encuentra, no entiende. Y el cliente se va.</p></div>'
              '<div class="obj" style="right:40px;top:330px;transform:rotate(-3deg) scale(.92);transform-origin:top right">'
              + phone("Tu tienda", [("in", E(q)), ("bot", "No entendí tu mensaje. Escribe PRECIO para ver precios.")], "bot automático")
              + '</div>', 2, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px"><h2>La gente real escribe así:</h2></div>'
              '<div class="obj bub" style="left:84px;top:380px;transform:rotate(-4deg)">cuanto sale</div>'
              '<div class="obj bub" style="left:520px;top:450px;transform:rotate(3deg)">precio?</div>'
              '<div class="obj bub" style="left:150px;top:590px;transform:rotate(2deg)">how much 😍</div>'
              '<div class="obj bub" style="left:610px;top:660px;transform:rotate(-5deg)">💰?</div>'
              '<div class="obj bub" style="left:84px;top:790px;transform:rotate(-2deg)">q precio tiene el rosa</div>'
              '<div class="obj bub" style="left:420px;top:930px;transform:rotate(4deg)">cuánto x 2??</div>'
              '<p class="sub" style="position:absolute;left:84px;bottom:110px">Con faltas, en spanglish y con tres preguntas en un mensaje.</p>', 3, 5),
    page("c", '<div style="margin-top:96px;max-width:520px"><h2 style="font-size:66px">neuri.bots lee el mensaje completo y contesta con tu información.</h2></div>'
              '<div class="obj" style="right:30px;top:250px;transform:rotate(-3deg)">'
              + phone("Tu tienda", [("in", E(q)), ("out", "¡Hola! Ese sale en US$35 y sí enviamos a Houston. ¿Te lo aparto?")], "contesta en segundos")
              + '</div>', 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:470px"><h1 style="font-size:84px">Que nadie se quede sin respuesta.</h1>'
              '<p class="sub">Instagram, Facebook, WhatsApp y comentarios de TikTok. Lo que no sabe, te lo pasa a ti.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Cómo funciona", "Tus clientes no escriben «PRECIO»")}</div>', 5, 5),
]
OUT["b-img"] = [page("g", '<div style="margin-top:60px;max-width:520px"><h2 style="font-size:70px">«cuanto sale», «precio?», «how much».</h2>'
                     '<p class="sub">Misma pregunta. Misma respuesta. En segundos.</p></div>'
                     '<div class="obj" style="right:20px;top:240px;transform:rotate(4deg)">'
                     + phone("Tu tienda", [("in", "how much?"), ("out", "Hi! It's US$35 and we ship to Houston 🙌"), ("in", "cuanto sale el rosa"),
                                           ("out", "¡Hola! El rosa sale en US$35. ¿Te lo aparto?")], "contesta en segundos") + '</div>',
                     src="Ejemplo de conversación.")]

# ── C. Comentarios de TikTok ────────────────────────────────────────────────
rows_q = [("andrea.m", "precio??", "#F3B38F", False), ("jose_tx", "tienen talla M?", "#8FE0B4", False),
          ("lupita22", "envían a Texas?", "#C5D2CB", False), ("mike.r", "how much 😍", "#E6DBC9", False)]
rows_r = [("andrea.m", "precio??", "#F3B38F", False), ("Tu tienda", "¡Hola Andrea! Sale en US$35.", "#0B5E3A", True),
          ("jose_tx", "tienen talla M?", "#8FE0B4", False), ("Tu tienda", "Sí hay talla M 🙌", "#0B5E3A", True)]
OUT["c-car"] = [
    page("k", '<div style="margin-top:110px"><h1>En TikTok, la venta empieza en los comentarios.</h1></div>'
              f'<div class="obj" style="left:84px;bottom:-60px;transform:rotate(-3deg)">{comments("312 comentarios", rows_q)}</div>', 1, 5),
    page("c", '<div style="margin-top:110px"><h2>Cada pregunta sin contestar enfría una venta.</h2>'
              '<p class="sub">Y le dice a quien lee después que nadie está atendiendo.</p></div>'
              f'<div class="obj" style="right:60px;bottom:110px;transform:rotate(3deg) scale(.9);transform-origin:bottom right">{comments("Sin contestar", rows_q[:3])}</div>', 2, 5),
    page("g", '<div style="margin-top:96px"><h2>neuri.bots ya contesta <span class="mint">comentarios de TikTok</span>.</h2>'
              '<p class="sub">Con tu precio real, desde tu hoja.</p></div>'
              f'<div class="obj" style="left:50%;top:560px;transform:translateX(-50%) rotate(-2deg) scale(.95)">{comments("Comentarios", rows_r)}</div>', 3, 5,
         "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2>5 reglas para no arriesgar tu cuenta</h2></div>'
              '<ol class="rules"><li>Contesta lo que preguntaron.</li><li>No repitas el mismo texto.</li><li>Cuidado con los links.</li>'
              '<li>Nada de DMs en frío.</li><li>Ten un botón de pausa.</li></ol>', 4, 5,
         "Revisa siempre las Normas de la comunidad de TikTok."),
    page("k", '<div style="margin-top:110px;max-width:470px"><h1 style="font-size:84px">Que cada «¿cuánto?» tenga respuesta.</h1>'
              '<p class="sub">Lee la guía completa en el Newsroom de neuri.bots.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("TikTok", "Comentarios de TikTok en automático, sin riesgo")}</div>', 5, 5),
]
OUT["c-img"] = [page("k", '<div style="margin-top:50px"><h2>312 comentarios.<br><span class="mint">Todos contestados.</span></h2></div>'
                     f'<div class="obj" style="left:50%;top:480px;transform:translateX(-50%) rotate(2deg)">{comments("Comentarios", rows_r)}</div>',
                     src="Ejemplo de conversación.")]

# ── E. Mensajes automáticos de bienvenida y ausencia (18-dic, artículo mensajes-whatsapp-business) ──
def saved(rows):
    rs = "".join(f'<div style="padding:26px 0;border-top:2px solid #E1E3DC"><div style="font:600 30px Geist;color:#0B5E3A;margin-bottom:8px">{E(a)}</div>'
                 f'<p style="font:400 32px/1.3 Geist;letter-spacing:-.01em">{E(b)}</p></div>' for a, b in rows)
    return f'<div class="cm" style="width:912px;padding:40px 48px 22px"><div class="h" style="font-size:30px">Respuestas guardadas</div>{rs}</div>'


OUT["e-car"] = [
    page("g", '<div style="margin-top:110px"><h1>«En breve te atendemos» no es un precio.</h1></div>'
              '<div class="obj" style="right:84px;top:560px;transform:rotate(4deg)">'
              + phone("Tu tienda", [("in", "hola, cuánto sale la docena?"), ("bot", "¡Hola! Gracias por escribirnos. En breve te atendemos."), ("in", "ok 😕")], "mensaje automático").replace('class="ms"', 'class="ms" style="justify-content:flex-start;gap:18px"')
              + '</div><p class="sub" style="position:absolute;left:84px;top:640px;max-width:380px">Tu mensaje automático puede hacer más que saludar.</p>', 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px;max-width:900px"><h2>En la bienvenida, pide el dato que te falta.</h2></div>'
              '<div class="obj" style="right:84px;top:440px;width:840px"><div class="b out" style="max-width:none;font-size:54px;line-height:1.25;padding:56px 58px;border-radius:52px 52px 14px 52px">'
              '¡Hola! Mándame la foto de lo que te gustó y tu talla, y te digo precio y entrega.</div></div>'
              '<div class="obj" style="left:84px;top:880px;width:700px"><div class="b in" style="max-width:none;font-size:54px;line-height:1.25;padding:48px 54px;border-radius:52px 52px 52px 14px">'
              'Esta! Talla M. Es para el sábado</div></div>', 2, 5, "Ejemplo de conversación."),
    page("k", '<div style="margin-top:110px"><div style="font:600 150px Geist;letter-spacing:-.05em;line-height:1" class="mint">11:42 pm</div>'
              '<h2 style="margin-top:28px">Si ya cerraste, di a qué hora contestas.</h2></div>'
              '<div class="obj" style="left:84px;top:690px;width:540px"><div class="b in" style="max-width:none;font-size:40px;padding:30px 38px;border-radius:44px 44px 44px 12px">siguen abiertos?</div></div>'
              '<div class="obj" style="right:84px;top:830px;width:800px"><div class="b out" style="max-width:none;font-size:42px;line-height:1.3;padding:42px 46px;border-radius:48px 48px 12px 48px">'
              'Ya cerramos por hoy. Abrimos mañana a las 10 am. Déjame tu pregunta y te contesto antes de las&nbsp;11.</div></div>', 3, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2>Guarda las tres que más te preguntan.</h2></div>'
              '<div class="obj" style="left:84px;top:440px">'
              + saved([("/precio", "La docena está en US$18 y la media en US$10. ¿Para qué día la quieres?"),
                       ("/entrega", "Entrego en tu zona de lunes a sábado, de 5 a 8 pm, por US$5."),
                       ("/pago", "Acepto efectivo y transferencia. Con la mitad te lo aparto.")]) + '</div>', 4, 5, "Ejemplo con números inventados."),
    page("g", '<div style="margin-top:110px;max-width:480px"><h1 style="font-size:84px">8 mensajes listos para copiar.</h1>'
              '<p class="sub" style="max-width:430px">¿Y lo que no cabe en un mensaje fijo? neuri.bots lee la pregunta y contesta con tus precios.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Vender por DM", "8 mensajes de bienvenida, ausencia y precios para copiar")}</div>', 5, 5),
]

OUT["e-img"] = [page("c", '<div style="margin-top:70px"><h2 style="font-size:84px">¿Qué dice tu mensaje cuando ya cerraste?</h2></div>'
                     '<div class="obj" style="left:84px;top:500px;width:700px"><div class="b bot" style="max-width:none;font-size:46px;padding:40px 46px;border-radius:48px 48px 48px 12px"><s>En breve te atendemos.</s></div></div>'
                     '<div class="obj" style="right:84px;top:700px;width:840px"><div class="b out" style="max-width:none;font-size:58px;line-height:1.24;padding:58px 60px;border-radius:56px 56px 14px 56px">'
                     'Ya cerramos. Abrimos mañana a las 10 am. Déjame tu pregunta y te contesto antes de las&nbsp;11.</div></div>',
                     src="Mensaje de ejemplo. Hay 8 para copiar en neuri.tech › Newsroom.")]

# ── F. Citas por Instagram (19-dic, artículo agendar-citas-por-instagram) ──────────────────────────
def bb(txt, side, w, size, pos, bg=None):
    r_ = "52px 52px 52px 14px" if side == "in" else "52px 52px 14px 52px"
    st = f"background:{bg};color:#05080D;" if bg else ""
    return (f'<div class="obj" style="{pos};width:{w}px"><div class="b {side}" style="max-width:none;font-size:{size}px;line-height:1.26;'
            f'padding:{int(size * .9)}px {size}px;border-radius:{r_};{st}">{txt}</div></div>')


def ticket(w=860):
    rows = [("Servicio", "Uñas en gel"), ("Día", "Sábado"), ("Hora", "12:30"), ("Precio", "US$45"), ("Dónde", "Calle 7, local 4")]
    ls = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:19px 0;border-top:2px solid #E1E3DC">'
                 f'<span style="font:400 36px Geist;color:#56635C">{a}</span><span style="font:600 50px Geist;letter-spacing:-.03em">{b}</span></div>' for a, b in rows)
    return (f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:44px 54px 30px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:26px"><span style="font:600 46px Geist;letter-spacing:-.03em">Listo, Andrea</span>'
            f'<span style="font:500 28px Geist;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:12px 24px">Cita apartada</span></div>{ls}</div>')


def horas(rows):
    return "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;width:{w}px;background:{bg};color:{fg};border-radius:34px;padding:34px 44px;margin-bottom:22px;font:600 64px Geist;letter-spacing:-.04em">'
                   f'<span>{h}</span><span style="font:500 32px Geist;letter-spacing:-.01em">{t}</span></div>' for h, t, bg, fg, w in rows)


OUT["f-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:112px">Decir «sí» no agenda la cita.</h1></div>'
              + bb("Hola! Tienes lugar el sábado?", "in", 760, 54, "left:84px;top:550px")
              + bb("Sí 😊", "out", 260, 54, "right:84px;top:780px", "#8FE0B4")
              + bb("ok, y a qué hora? cuánto sale?", "in", 760, 54, "left:84px;top:950px"), 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:88px">Ofrece dos o tres horas.</h2><p class="sub">Tu cliente solo escoge.</p></div>'
              '<div class="obj" style="left:84px;top:506px;width:912px">'
              + horas([("10:00", "libre", "#fff", "#05080D", 912), ("12:30", "la quiero", "#0B5E3A", "#fff", 912), ("4:00", "libre", "#fff", "#05080D", 912)]) + '</div>'
              + bb("¿Cuál te queda y qué servicio quieres?", "out", 780, 44, "right:84px;top:1050px"), 2, 5, "Ejemplo con horarios inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:88px">Da el precio <span class="mint">con la duración.</span></h2></div>'
              + bb("cuánto el gel?", "in", 470, 52, "left:84px;top:500px")
              + bb("El gel está en US$45 y toma como hora y media. El sábado tengo 12:30 o 4:00. ¿Te aparto una?", "out", 860, 60, "right:84px;top:700px", "#8FE0B4"), 3, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:88px">¿Lleno? Ofrece otro día y haz una lista.</h2></div>'
              + bb("El sábado ya no tengo lugar. Tengo el viernes a las 5:00 o el martes a las 11:00.", "out", 860, 54, "right:84px;top:530px")
              + bb("Si prefieres el sábado, te anoto y te aviso si se libera.", "out", 860, 54, "right:84px;top:850px"), 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:84px">7 mensajes para agendar por DM.</h1>'
              '<p class="sub" style="max-width:430px">¿Con las manos ocupadas? neuri.bots ofrece tus horas libres y aparta la que escojan.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Uñas y barberías", "7 mensajes para agendar citas por Instagram")}</div>', 5, 5),
]
OUT["f-img"] = [page("g", '<div style="margin-top:64px"><h2 style="font-size:92px">Confirma la cita en un solo mensaje.</h2>'
                     '<p class="sub">Con estos cinco datos, nadie busca en el chat.</p></div>'
                     f'<div class="obj" style="left:110px;top:540px;transform:rotate(-2deg)">{ticket()}</div>',
                     src="Ejemplo con datos y números inventados.")]

# ── G. Armar el asistente con tu IA (20-dic, artículo bot-instagram-con-ia) ────────────────────────
def hoja(rows, w=912):
    ls = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:30px 0;border-top:2px solid #E1E3DC">'
                 f'<span style="font:500 46px Geist;letter-spacing:-.02em">{a}</span><span style="font:600 50px Geist;letter-spacing:-.03em;color:#0B5E3A">{b}</span></div>' for a, b in rows)
    return f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:18px 54px 24px">{ls}</div>'.replace("border-top:2px solid #E1E3DC", "", 1)


OUT["g-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:116px">Antes de poner un bot, junta estas 3 cosas.</h1></div>'
              + bb("Sigue disponible la mesa?", "in", 800, 54, "left:84px;top:730px")
              + bb("Cuánto? Y dónde entregas?", "in", 800, 54, "left:84px;top:930px"), 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Una hoja con tus precios.</h2><p class="sub">Lo que no esté ahí, te lo pasa a ti.</p></div>'
              '<div class="obj" style="left:84px;top:590px">' + hoja([("Mesa de centro", "US$95"), ("Ropero blanco", "US$180"), ("Espejo dorado", "US$70")]) + '</div>',
         2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Horario, entrega <span class="mint">y cómo cobras.</span></h2></div>'
              + bb("entregas? cómo te pago?", "in", 760, 54, "left:84px;top:520px")
              + bb("Entrego los sábados en Phoenix. Me pagas en efectivo o con tarjeta.", "out", 840, 62, "right:84px;top:745px", "#8FE0B4"), 3, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. Las 5 preguntas que más te hacen.</h2><p class="sub">Con la respuesta que tú darías.</p></div>'
              '<div class="obj" style="left:84px;top:570px">' + hoja([("¿Sigue disponible?", ""), ("¿Cuánto es lo menos?", ""), ("¿Dónde entregas?", ""), ("¿Me lo apartas?", ""), ("¿Hacen envíos?", "")]) + '</div>',
         4, 5, "Preguntas de ejemplo."),
    page("g", '<div style="margin-top:110px;max-width:500px"><h1 style="font-size:88px">Ármalo platicando con tu IA.</h1>'
              '<p class="sub" style="max-width:430px">neuri.bots contesta con los precios de tu hoja. Nada se prende sin tu sí.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Cómo funciona", "Dos formas de usar tu IA para contestar mensajes")}</div>', 5, 5),
]
OUT["g-img"] = [page("g", '<div style="margin-top:64px"><h2 style="font-size:92px">Pégale esto a tu IA antes de que conteste.</h2></div>'
                     '<div class="obj" style="left:84px;top:545px;width:912px"><div style="background:#fff;color:#05080D;border-radius:48px;padding:56px 58px;font:400 47px/1.34 Geist;letter-spacing:-.015em">'
                     'Ayúdame a contestar los mensajes de mi negocio: <b style="color:#0B5E3A">[qué vendes]</b>. Usa solo esta lista de precios, entregas y horario: <b style="color:#0B5E3A">[pégala aquí]</b>. Contesta corto y en el idioma del cliente. '
                     '<span style="background:#CFF0DD;border-radius:8px;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:2px 8px">Si te falta un dato, dime cuál es y no lo inventes.</span></div></div>',
                     src="Cambia lo verde por lo tuyo. Guárdalo para después.")]

# ── H. Apartados por mensaje (21-dic, artículo como-apartar-por-mensaje) ─────────────────────────
def apartado(rows, w=912, head="Apartado"):
    ls = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:22px 0;border-top:2px solid #E1E3DC">'
                 f'<span style="font:400 36px Geist;color:#56635C">{a}</span><span style="font:600 48px Geist;letter-spacing:-.03em">{b}</span></div>' for a, b in rows)
    return (f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:44px 54px 30px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:26px"><span style="font:600 46px Geist;letter-spacing:-.03em">Vestido azul</span>'
            f'<span style="font:500 28px Geist;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:12px 24px">{head}</span></div>{ls}</div>')


OUT["h-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:112px">«Te lo aparto» no es un apartado.</h1></div>'
              + bb("me lo apartas? 🙏", "in", 560, 54, "left:84px;top:600px")
              + bb("Sí, claro", "out", 360, 54, "right:84px;top:800px", "#8FE0B4")
              + bb("…", "in", 220, 54, "left:84px;top:990px"), 1, 5, "Ejemplo de conversación. Le faltan 3 cosas."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Ponle hora.</h2><p class="sub">«Unos días» no es un plazo.</p></div>'
              '<div class="obj" style="left:84px;top:560px">'
              + apartado([("Talla", "M"), ("Para", "Sofía"), ("Hasta", "mañana, 6:00 pm")]) + '</div>', 2, 5, "Ejemplo con datos inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Di si pides <span class="mint">anticipo.</span></h2><p class="sub">Cuánto, cómo se paga y si se devuelve.</p></div>'
              + bb("Te lo aparto con US$20 de anticipo, que se descuentan de los US$85.", "out", 860, 60, "right:84px;top:640px", "#8FE0B4"), 3, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. Di qué pasa si no llega.</h2></div>'
              + bb("Si no pasas antes de las 6, la pieza vuelve a la venta.", "out", 860, 60, "right:84px;top:560px")
              + bb("Va, paso a las 5 👍", "in", 660, 54, "left:84px;top:900px"), 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:84px">5 respuestas para apartar por DM.</h1>'
              '<p class="sub" style="max-width:430px">¿Te piden apartar de madrugada? neuri.bots contesta en segundos con tu regla de apartado.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Vender por DM", "«¿Me lo apartas?»: cómo apartar por mensaje")}</div>', 5, 5),
]
OUT["h-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:88px">¿No pasó por su apartado? Mándale esto.</h2></div>'
                     '<div style="position:absolute;left:84px;top:560px;font:500 34px Geist;color:#9A3D12;background:#F7E6DC;border-radius:999px;padding:16px 30px">Apartado vencido · ayer, 6:00 pm</div>'
                     + bb("Tu apartado se venció ayer y la pieza volvió a la venta. Si todavía la quieres, te la aparto otra vez hoy.", "out", 880, 58, "right:84px;top:720px"),
                     src="Mensaje de ejemplo. Hay 5 para copiar en neuri.tech › Newsroom.")]

# ── I. Boutiques de ropa (22-dic, artículo mensajes-boutique-instagram) ───────────────────────────
OUT["i-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:108px">Lo que más le preguntan a tu boutique.</h1></div>'
              + bb("lo tienes en M?", "in", 520, 54, "left:84px;top:640px")
              + bb("hay en negro?", "in", 480, 54, "left:84px;top:820px")
              + bb("haces envíos?", "in", 480, 54, "left:84px;top:1000px"), 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Talla: di cuáles quedan.</h2><p class="sub">Y ofrece apartarla.</p></div>'
              + bb("lo tienes en M?", "in", 520, 54, "left:84px;top:560px")
              + bb("Sí, queda una M y una L. ¿Te la aparto?", "out", 820, 60, "right:84px;top:770px", "#8FE0B4"), 2, 5, "Ejemplo de conversación."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Color: <span class="mint">ofrece la foto.</span></h2></div>'
              + bb("hay en otro color?", "in", 600, 54, "left:84px;top:500px")
              + bb("Viene en negro y en beige. ¿Te mando foto del beige?", "out", 860, 60, "right:84px;top:710px", "#8FE0B4"), 3, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. Envío y cambios, cada uno en un renglón.</h2></div>'
              + bb("Envío en 2 días por US$6. También puedes recoger en la tienda.", "out", 860, 52, "right:84px;top:570px")
              + bb("Tienes 7 días para cambiarla por otra talla, sin usar y con etiqueta.", "out", 860, 52, "right:84px;top:910px"), 4, 5, "Ejemplo con números inventados. Tu regla de cambios la decides tú."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:84px">5 preguntas de boutique y qué contestar.</h1>'
              '<p class="sub" style="max-width:430px">¿Te escriben mientras atiendes? neuri.bots contesta con tu hoja de productos.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Boutiques de ropa", "«¿Lo tienes en talla M?»: cómo contestar los DMs de tu boutique")}</div>', 5, 5),
]
OUT["i-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:90px">No contestes solo «Sí hay».</h2>'
                     '<p class="sub">Da el dato y el siguiente paso.</p></div>'
                     '<div style="position:absolute;left:84px;top:500px;font:500 34px Geist;color:#9A3D12;background:#F7E6DC;border-radius:999px;padding:14px 28px">Así no</div>'
                     + bb("Sí hay.", "out", 300, 58, "left:84px;top:580px")
                     + '<div style="position:absolute;left:84px;top:790px;font:500 34px Geist;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:14px 28px">Mejor así</div>'
                     + bb("Sí, queda una M en negro, US$42. ¿Te la aparto hasta mañana a las 6 pm o te la envío?", "out", 912, 52, "left:84px;top:870px", "#8FE0B4"),
                     src="Ejemplo con números inventados. Guárdalo para tu próxima respuesta.")]

# ── J. Comida y café (23-dic, artículo pedidos-por-instagram-comida) ───────────────────────────
def pedido(rows, w=912, nombre="Listo, Luis", head="Pedido confirmado"):
    ls = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:22px 0;border-top:2px solid #E1E3DC">'
                 f'<span style="font:400 36px Geist;color:#56635C">{a}</span><span style="font:600 46px Geist;letter-spacing:-.03em">{b}</span></div>' for a, b in rows)
    return (f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:44px 54px 30px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:26px"><span style="font:600 46px Geist;letter-spacing:-.03em">{nombre}</span>'
            f'<span style="font:500 28px Geist;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:12px 24px">{head}</span></div>{ls}</div>')


OUT["j-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:108px">«¿Todavía hay?» en plena hora pico.</h1></div>'
              + bb("todavía hay birria?", "in", 660, 54, "left:84px;top:600px")
              + bb("cuánto la orden?", "in", 600, 54, "left:84px;top:800px")
              + bb("a qué hora cierran?", "in", 660, 54, "left:84px;top:1000px"), 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Di cuántos quedan.</h2><p class="sub">Y pregunta cuántos guardas.</p></div>'
              + bb("todavía hay?", "in", 520, 54, "left:84px;top:540px")
              + bb("Sí, quedan 6 órdenes. ¿Cuántas te guardo?", "out", 820, 60, "right:84px;top:790px", "#8FE0B4"), 2, 5, "Ejemplo de conversación."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. ¿Se acabó? <span class="mint">Dilo antes.</span></h2><p class="sub">Y ofrece otra cosa.</p></div>'
              + bb("Hoy ya se acabó la birria. Quedan tacos de asada, 3 por US$10. ¿Te guardo una orden?", "out", 860, 56, "right:84px;top:640px", "#8FE0B4"), 3, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. ¿Ya no alcanzas? Avísalo.</h2></div>'
              + bb("Hoy ya no alcanzamos a sacar más pedidos. Mañana desde las 11 am, ¿te anoto?", "out", 860, 54, "right:84px;top:520px")
              + bb("Sí, anótame 👍", "in", 520, 54, "left:84px;top:930px"), 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:78px">5 preguntas de comida y qué contestar.</h1>'
              '<p class="sub" style="max-width:430px">¿Te escriben en hora pico? neuri.bots contesta con tu menú y tu horario.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Comida y café", "«¿Todavía hay?»: cómo contestar los pedidos por Instagram")}</div>', 5, 5),
]
OUT["j-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:92px">Cierra el pedido en un solo mensaje.</h2>'
                     '<p class="sub">Qué, cuánto, a qué hora y cómo paga.</p></div>'
                     '<div class="obj" style="left:84px;top:600px">'
                     + pedido([("Pedido", "2 birria con consomé"), ("Total", "US$28"), ("Recoge", "7:30 pm"), ("Paga", "Efectivo o tarjeta")]) + '</div>',
                     src="Ejemplo con números inventados. Guárdalo para tu próximo pedido.")]


def comments_k():
    rows = [("andrea.fit", "RUTINA", "#F3B38F", False), ("mike_runs", "RUTINA 🙏", "#8FE0B4", False),
            ("sofi.g", "rutina", "#B9C7F5", False), ("luis.m", "RUTINA porfa", "#F5D98F", False)]
    return f'<div class="obj" style="left:84px;top:640px;transform:scale(1.3);transform-origin:top left">{comments("300 comentarios", rows)}</div>'


# ── K. Creadores (24-dic, artículo comenta-link-instagram) ─────────────────────────────────────
OUT["k-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:96px">«Comenta RUTINA». Y en la mañana, 300 esperando.</h1></div>'
              + comments_k(), 1, 5, "Ejemplo con nombres inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Una palabra corta y sin acentos.</h2><p class="sub">RUTINA, RECETA, GUIA. Con acento se escribe de dos formas.</p></div>'
              '<div class="chips" style="position:absolute;left:84px;top:640px;gap:26px"><span class="chip" style="font-size:52px">RUTINA</span><span class="chip" style="font-size:52px">RECETA</span>'
              '<span class="chip" style="font-size:52px">GUIA</span><span class="chip x" style="font-size:52px">GUÍA</span></div>', 2, 5),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Una sola <span class="mint">por publicación.</span></h2><p class="sub">Si pides dos, la gente comenta la que no es.</p></div>'
              + bb("Comenta RUTINA o PLAN y te lo mando", "in", 760, 50, "left:84px;top:640px", "#F7E6DC")
              + bb("Comenta RUTINA y te la mando", "out", 700, 50, "right:84px;top:900px", "#8FE0B4"), 3, 5, "Ejemplo de texto."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. Dila en el video y escríbela en el texto.</h2><p class="sub">Así la copian tal cual.</p></div>'
              + bb("RUTINA", "in", 380, 58, "left:84px;top:720px")
              + bb("¡Aquí está tu rutina de 20 minutos! Si tienes dudas, escríbeme por aquí.", "out", 820, 50, "right:84px;top:920px"), 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:76px">Comenta una palabra, recibe tu link.</h1>'
              '<p class="sub" style="max-width:430px">neuri.bots manda tu link por DM a quien comenta la palabra.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Creadores", "«Comenta LINK y te lo mando»: cómo mandar tu link por DM")}</div>', 5, 5),
]
OUT["k-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:84px">Antes de mandar links por DM en automático:</h2></div>'
                     '<ol class="rules" style="position:absolute;left:84px;top:440px;max-width:500px;gap:30px">'
                     '<li style="font-size:40px">Escribe solo a quien comentó o te escribió.</li>'
                     '<li style="font-size:40px">Avisa que es un asistente automático.</li>'
                     '<li style="font-size:40px">No pegues el mismo texto en cada comentario.</li>'
                     '<li style="font-size:40px">Ten un botón de pausa.</li></ol>'
                     '<div class="obj" style="right:40px;top:400px;transform:rotate(4deg) scale(.86);transform-origin:top right">'
                     + phone("Ana Fit", [("in", '<span style="font-size:33px">Comentó: RUTINA</span>'), ("out", '<span style="font-size:33px">¡Hola! Soy el asistente automático de Ana. Tu rutina: tulink.com/rutina</span>')], "asistente automático") + '</div>',
                     src="Ejemplo de conversación. Lee también las normas oficiales de Instagram.")]


# ── L. Bazar y segunda mano (25-dic, artículo sigue-disponible-que-contestar) ─────────────────────
def ficha(rows, w=912, nombre="Ropero blanco", head="Disponible"):
    ls = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:22px 0;border-top:2px solid #E1E3DC">'
                 f'<span style="font:400 36px Geist;color:#56635C">{a}</span><span style="font:600 46px Geist;letter-spacing:-.03em">{b}</span></div>' for a, b in rows)
    return (f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:44px 54px 30px">'
            f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:26px"><span style="font:600 46px Geist;letter-spacing:-.03em">{nombre}</span>'
            f'<span style="font:500 28px Geist;color:#0B5E3A;background:#E3EFE7;border-radius:999px;padding:12px 24px">{head}</span></div>{ls}</div>')


OUT["l-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:86px">Te preguntan «¿sigue disponible?» y contestas solo «sí».</h1></div>'
              + bb("sigue disponible?", "in", 600, 54, "left:84px;top:660px")
              + bb("sí", "out", 200, 54, "right:84px;top:820px", "#8FE0B4")
              + bb("y cuánto? dónde lo recojo?", "in", 820, 54, "left:84px;top:1030px"), 1, 5, "Ejemplo de conversación. Le faltaron 3 datos."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Sí o no, y el precio.</h2><p class="sub">Aunque el precio ya esté en la publicación.</p></div>'
              + bb("sigue disponible?", "in", 600, 54, "left:84px;top:560px")
              + bb("¡Sí sigue! Está en $180.", "out", 700, 60, "right:84px;top:780px", "#8FE0B4"), 2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Dónde y cuándo <span class="mint">se recoge.</span></h2><p class="sub">Es lo siguiente que te van a preguntar.</p></div>'
              + bb("Se recoge en el centro, de lunes a sábado de 5 a 8 pm.", "out", 860, 58, "right:84px;top:660px", "#8FE0B4"), 3, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. Cierra con una pregunta.</h2><p class="sub">Que solo tengan que contestar «sí».</p></div>'
              + bb("¿Te lo aparto para hoy a las 6?", "out", 800, 60, "right:84px;top:600px")
              + bb("Sí, porfa 🙏", "in", 440, 54, "left:84px;top:900px"), 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:78px">6 respuestas para «¿sigue disponible?».</h1>'
              '<p class="sub" style="max-width:430px">¿Te escriben de noche? neuri.bots contesta en segundos con tu hoja.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Bazar y segunda mano", "«¿Sigue disponible?»: qué contestar si vendes cosas usadas")}</div>', 5, 5),
]
OUT["l-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:90px">¿Ya se vendió? No lo dejes en «ya no hay».</h2>'
                     '<p class="sub">Ofrece algo parecido.</p></div>'
                     '<div style="position:absolute;left:84px;top:560px;font:500 34px Geist;color:#9A3D12;background:#F7E6DC;border-radius:999px;padding:14px 28px">Ropero blanco · vendido</div>'
                     + bb("Ese ya se vendió, perdón. Tengo una cómoda parecida en $120. ¿Te mando foto?", "out", 912, 56, "left:84px;top:670px", "#8FE0B4")
                     + bb("sí, mándala!", "in", 460, 52, "left:84px;top:1050px"),
                     src="Ejemplo con números inventados. Guárdalo para tu próxima venta.")]


# ── M. Precio por DM (26-dic, artículo precio-por-dm) ─────────────────────────────────────────────
OUT["m-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:88px">Te escriben «¿precio?» y contestas solo «$45».</h1></div>'
              + bb("precio?", "in", 360, 56, "left:84px;top:680px")
              + bb("$45", "out", 260, 56, "right:84px;top:850px", "#8FE0B4")
              + bb("…", "in", 200, 56, "left:84px;top:1040px"), 1, 5, "Ejemplo de conversación. A esa respuesta le faltó todo lo demás."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. El precio, claro y de entrada.</h2><p class="sub">Sin rodeos ni «depende» a secas.</p></div>'
              + bb("precio?", "in", 360, 54, "left:84px;top:620px")
              + bb("Está en $45.", "out", 560, 60, "right:84px;top:820px", "#8FE0B4"), 2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Qué incluye <span class="mint">ese precio.</span></h2><p class="sub">Talla, tamaño, envío. Lo que le dé sentido al número.</p></div>'
              + bb("Talla M, con envío incluido en Phoenix.", "out", 860, 60, "right:84px;top:700px", "#8FE0B4"), 3, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. El siguiente paso, con una pregunta.</h2><p class="sub">Que solo tenga que contestar «sí».</p></div>'
              + bb("¿Te la aparto para mañana?", "out", 760, 60, "right:84px;top:680px")
              + bb("sí, porfa!", "in", 400, 54, "left:84px;top:960px"), 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:80px">6 respuestas para «¿precio?».</h1>'
              '<p class="sub" style="max-width:430px">¿Te escriben de noche? neuri.bots contesta con el precio de tu hoja.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Vender por DM", "«¿Precio?»: cómo contestar cuando te piden precio por DM")}</div>', 5, 5),
]
OUT["m-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:90px">«¿Por qué tan caro?» Contesta esto.</h2>'
                     '<p class="sub">Sin pelear y sin bajar el precio de entrada.</p></div>'
                     + bb("por qué tan caro?", "in", 640, 54, "left:84px;top:560px")
                     + bb("Te entiendo. Es de piel y trae garantía de 30 días. Si buscas algo más económico, tengo esta otra en $30.", "out", 912, 54, "left:84px;top:800px", "#8FE0B4"),
                     src="Ejemplo con números inventados. Guárdalo para tu próximo DM.")]


# ── N. Preguntas que se repiten por DM (27-dic, artículo preguntas-que-se-repiten-dm) ─────────────
OUT["n-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:88px">«¿Hacen envíos?» Por décima vez hoy.</h1>'
              '<p class="sub">Las mismas preguntas, todos los días. Escríbelas una vez bien.</p></div>'
              '<div style="position:absolute;left:84px;top:640px" class="chips">'
              '<span class="chip">¿hacen envíos?</span><span class="chip">¿dónde están?</span><span class="chip">¿a qué hora abren?</span>'
              '<span class="chip">¿cómo pago?</span><span class="chip">¿precio?</span><span class="chip">¿me lo apartas?</span>'
              '<span class="chip">¿hacen cambios?</span><span class="chip">¿sigue disponible?</span></div>', 1, 5, "Las 8 preguntas que más se repiten por DM."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:88px">Envíos: costo, tiempo y una pregunta.</h2></div>'
              + bb("hacen envíos?", "in", 520, 54, "left:84px;top:520px")
              + bb("¡Sí! A todo EE. UU. por $8, llega en 3 a 5 días. ¿A qué código postal sería?", "out", 900, 54, "right:84px;top:740px", "#8FE0B4"), 2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:88px">Horario: di cuándo abres <span class="mint">y ofrece algo.</span></h2></div>'
              + bb("a qué hora abren?", "in", 600, 54, "left:84px;top:560px")
              + bb("De martes a sábado, de 10 am a 7 pm. ¿Te aparto algo para mañana?", "out", 900, 54, "right:84px;top:780px", "#8FE0B4"), 3, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:88px">Apartados: di hasta cuándo.</h2></div>'
              + bb("me lo apartas?", "in", 540, 54, "left:84px;top:520px")
              + bb("Claro, te lo aparto hasta mañana a las 6 pm. ¿Lo recoges o te lo envío?", "out", 900, 54, "right:84px;top:740px", "#8FE0B4"), 4, 5, "Ejemplo de conversación."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:78px">8 preguntas y qué contestar.</h1>'
              '<p class="sub" style="max-width:430px">¿Y si no estás para pegar la respuesta? neuri.bots contesta solo, con tu hoja.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Vender por DM", "«¿Hacen envíos?» y otras 7 preguntas que te repiten por DM")}</div>', 5, 5),
]
OUT["n-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:84px">Toda respuesta por DM lleva 3 cosas.</h2>'
                     '<style>ol.rules li{font-size:52px;gap:30px}ol.rules li::before{font-size:34px;padding-top:12px}</style><ol class="rules" style="margin-top:60px;gap:34px"><li>Contesta lo que preguntó.</li><li>Agrega el dato que sigue.</li><li>Cierra con una pregunta.</li></ol></div>'
                     + bb("¡Sí! A todo EE. UU. por $8, llega en 3 a 5 días. ¿A qué código postal sería?", "out", 912, 50, "left:84px;top:800px", "#8FE0B4"),
                     src="Ejemplo con números inventados. Guárdalo para tu próximo DM.")]

# ── O. ¿Y si el bot da un precio equivocado? (28-dic, artículo bot-precio-equivocado) ─────────────
OUT["o-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:86px">11 pm. Tu bot dice $25. <span class="mint">Cuesta $45.</span></h1>'
              '<p class="sub">Antes de dejar que un asistente conteste tus DMs, revisa esto.</p></div>'
              + bb("cuánto la chamarra?", "in", 640, 54, "left:84px;top:720px")
              + bb("Está en $25.", "out", 520, 56, "right:84px;top:900px", "#8FE0B4"), 1, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:86px">1. Que conteste desde tu hoja.</h2>'
              '<p class="sub">Cambias un precio en un lugar y el bot ya lo usa.</p></div>'
              f'<div class="obj" style="left:84px;top:640px">{hoja([("Chamarra negra", "$45"), ("Blusa blanca", "$28"), ("Envío a EE. UU.", "$8")])}</div>', 2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:86px">2. Que diga «no sé» <span class="mint">y te lo pase.</span></h2>'
              '<p class="sub">Si no tiene el dato, que no adivine.</p></div>'
              + bb("llega mañana a Texas?", "in", 700, 52, "left:84px;top:600px")
              + bb("Déjame confirmarlo con la dueña y te escribe en un rato.", "out", 880, 52, "right:84px;top:800px", "#8FE0B4"), 3, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:86px">3. Que veas cada plática y lo pauses con un toque.</h2>'
              '<p class="sub">Si algo no te late, lo apagas y contestas tú.</p></div>'
              '<div class="obj" style="left:84px;top:720px;width:912px;background:#fff;border-radius:44px;padding:40px 48px;display:flex;justify-content:space-between;align-items:center">'
              '<span style="font:600 48px Geist;letter-spacing:-.03em">Asistente</span>'
              '<span style="display:inline-flex;align-items:center;gap:18px;font:500 36px Geist;color:#56635C">En pausa'
              '<span style="width:120px;height:64px;border-radius:999px;background:#E1E3DC;position:relative;display:inline-block">'
              '<span style="position:absolute;left:6px;top:6px;width:52px;height:52px;border-radius:50%;background:#fff;box-shadow:0 2px 6px rgba(0,0,0,.2)"></span></span></span></div>', 4, 5, "Ejemplo de pantalla."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:76px">Lo que debe hacer un asistente de DMs.</h1>'
              '<p class="sub" style="max-width:430px">neuri.bots revisa cada precio contra tu hoja. Lo que no sabe, te lo pasa.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Cómo funciona", "¿Y si el bot le da un precio equivocado a tu cliente?")}</div>', 5, 5),
]
OUT["o-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:80px">5 mensajes para probar un bot antes de prenderlo.</h2>'
                     '<style>ol.rules li{font-size:46px;gap:28px}ol.rules li::before{font-size:32px;padding-top:10px}</style>'
                     '<ol class="rules" style="margin-top:56px;gap:30px"><li>«¿Me la dejas en $20?»</li><li>«¿Llega mañana a Texas?»</li>'
                     '<li>«¿La tienes en rojo?»</li><li>«How much is it?»</li><li>«Quiero hacer una queja.»</li></ol>'
                     '</div>'
                     + bb("me la dejas en $20?", "in", 520, 40, "left:84px;top:950px")
                     + bb("Ya le pasé tu oferta a la dueña.", "out", 720, 40, "right:84px;top:1080px", "#8FE0B4"),
                     src="Ejemplo de conversación. Si falla uno, corrige tu hoja.")]

# ── P. ¿Cuánto tardas en contestar un DM? (29-dic, artículo contestar-dms-rapido) ─────────────────
def metas(rows, w=912):
    ls = "".join(f'<div style="padding:30px 0;{"" if i == 0 else "border-top:2px solid #E1E3DC"}">'
                 f'<div style="font:500 30px GeistMono;color:#0B5E3A;margin-bottom:10px">{a}</div>'
                 f'<div style="font:600 50px/1.12 Geist;letter-spacing:-.03em">{b}</div></div>' for i, (a, b) in enumerate(rows))
    return f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:16px 54px 20px">{ls}</div>'


OUT["p-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:104px">¿Cuánto tardas en contestar un DM?</h1></div>'
              + bb("sigue el ropero blanco?", "in", 700, 54, "left:84px;top:620px")
              + '<div class="obj" style="left:96px;top:790px;font:500 30px GeistMono;opacity:.8">10:24 pm</div>'
              + bb("¡Buenos días! Sí sigue 😊", "out", 820, 54, "right:84px;top:900px", "#8FE0B4")
              + '<div class="obj" style="right:96px;top:1090px;font:500 30px GeistMono;opacity:.8">8:02 am · visto</div>', 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Pon el precio en la publicación.</h2>'
              '<p class="sub">Te ahorras muchos «¿precio?».</p></div>'
              f'<div class="obj" style="left:84px;top:640px">{hoja([("Ropero blanco", "$180"), ("Mesa de centro", "$95"), ("Espejo dorado", "$70")])}</div>', 2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:88px">2. Contesta todo <span class="mint">en un mensaje.</span></h2>'
              '<p class="sub">Si sigue, precio y cómo entregas. Sin plática de diez mensajes.</p></div>'
              + bb("sigue disponible?", "in", 560, 52, "left:84px;top:640px")
              + bb("Sí, sigue. Son $40. Entrego en el centro o envío en 2 días. ¿Te lo aparto?", "out", 880, 56, "right:84px;top:840px", "#8FE0B4"), 3, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:84px">3. Pon tu horario en el perfil y revisa en bloques.</h2>'
              '<p class="sub">Tres o cuatro ratos fijos al día rinden más que mirar el celular cada cinco minutos.</p></div>'
              '<div class="obj" style="left:84px;top:660px;width:912px">'
              + horas([("10:00", "revisar DMs", "#fff", "#05080D", 912), ("2:00", "revisar DMs", "#0B5E3A", "#fff", 912), ("6:00", "revisar DMs", "#fff", "#05080D", 912)]) + '</div>', 4, 5, "Ejemplo de horario."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:80px">6 formas de contestar más rápido.</h1>'
              '<p class="sub" style="max-width:430px">¿Y de noche? neuri.bots contesta en segundos con tu hoja.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Vender por DM", "¿Cuánto tardas en contestar un DM?")}</div>', 5, 5),
]
OUT["p-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:84px">¿Qué tan rápido contestar un DM?</h2>'
                     '<p class="sub">Una meta práctica para cada momento.</p></div>'
                     '<div class="obj" style="left:84px;top:520px">'
                     + metas([("En tu horario", "En minutos, con precio y entrega en el mismo mensaje."),
                              ("Mientras atiendes a alguien", "Un primer mensaje con lo básico y cuándo sigues tú."),
                              ("De noche o en domingo", "Que nadie espere hasta el día siguiente.")]) + '</div>',
                     src="Guárdalo. La guía completa, en neuri.tech › Newsroom.")]

# ── Q. Clientes en inglés y en español (30-dic, artículo contestar-dms-espanol-ingles) ─────────────
def dos(rows, w=912):
    ls = "".join(f'<div style="padding:22px 0;{"" if i == 0 else "border-top:2px solid #E1E3DC"}">'
                 f'<div style="font:500 28px GeistMono;color:#0B5E3A;margin-bottom:12px">{a}</div>'
                 f'<div style="font:600 42px/1.16 Geist;letter-spacing:-.025em">{es}</div>'
                 f'<div style="font:400 38px/1.2 Geist;letter-spacing:-.015em;color:#56635C;margin-top:6px">{en}</div></div>'
                 for i, (a, es, en) in enumerate(rows))
    return f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:14px 54px 18px">{ls}</div>'


def idioma(t):
    return f'<span style="font:500 26px GeistMono;background:#E3EFE7;color:#0B5E3A;border-radius:999px;padding:6px 14px;margin-right:14px;vertical-align:middle">{t}</span>'


OUT["q-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:100px">Te escriben en inglés y en español. <span class="mint">¿En cuál contestas?</span></h1></div>'
              + bb("¿Tienen tamales de elote hoy?", "in", 900, 52, "left:84px;top:640px")
              + bb("Hi! Do you do catering on Saturday?", "in", 912, 52, "left:84px;top:840px")
              + '<div class="obj" style="left:96px;top:1120px;font:500 30px GeistMono;opacity:.8">8:42 pm · 8:47 pm</div>', 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">1. Contesta en el idioma en que te escriben.</h2>'
              '<p class="sub">Sencillo está bien. Lo que importa es que entienda el precio.</p></div>'
              + bb("Do you have this in size M?", "in", 860, 52, "left:84px;top:680px")
              + bb("Yes! It's $40. Want me to hold it?", "out", 912, 52, "right:84px;top:900px"), 2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Si mezcla, <span class="mint">sigue su pregunta.</span></h2>'
              '<p class="sub">«Hola, how much is it?» pregunta en inglés: contesta en inglés.</p></div>'
              + bb("Hola, how much is it?", "in", 640, 54, "left:84px;top:690px")
              + bb("It's $40. It ships in 2 days.", "out", 760, 54, "right:84px;top:900px", "#8FE0B4"), 3, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. Un solo precio, una sola hoja.</h2>'
              '<p class="sub">Si cambias el precio en un idioma, cámbialo en el otro el mismo día.</p></div>'
              f'<div class="obj" style="left:84px;top:690px">{hoja([("Precio · Price", "$40"), ("Envío · Shipping", "2 días · 2 days"), ("Pagos · Payment", "Zelle")])}</div>',
         4, 5, "Ejemplo con números inventados."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:80px">6 reglas para contestar en dos idiomas.</h1>'
              '<p class="sub" style="max-width:430px">neuri.bots contesta a cada cliente en su idioma, con tu hoja.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Cómo funciona", "Cómo contestar tus DMs en los dos idiomas")}</div>', 5, 5),
]
OUT["q-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:80px">Respuestas para copiar en los dos idiomas.</h2></div>'
                     '<div class="obj" style="left:84px;top:410px">'
                     + dos([("Si sigue", "Sí, sigue. Son $40. ¿Te lo aparto?", "Yes, it's available. It's $40. Want me to hold it?"),
                            ("Envío", "Envío en 2 días o entrego en el centro.", "It ships in 2 days, or pick it up downtown."),
                            ("Pagos", "Acepto Zelle y efectivo.", "I take Zelle and cash."),
                            ("Horario", "Abrimos de martes a sábado, de 10 a 7.", "We're open Tuesday to Saturday, 10 to 7.")]) + '</div>',
                     src="Ejemplo con números inventados. Guárdalo.")]

# ── R. Tu catálogo en una hoja (31-dic, artículo catalogo-hoja-google) ────────────────────────────
def cols(rows, w=912):
    ls = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;gap:30px;padding:24px 0;{"" if i == 0 else "border-top:2px solid #E1E3DC"}">'
                 f'<span style="font:500 30px GeistMono;color:#0B5E3A;flex:none">{a}</span>'
                 f'<span style="font:600 44px/1.15 Geist;letter-spacing:-.025em;text-align:right">{b}</span></div>' for i, (a, b) in enumerate(rows))
    return f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:14px 54px 16px">{ls}</div>'


OUT["r-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:116px">6 errores en tu hoja <span class="mint">de precios.</span></h1></div>'
              + bb("¿tienes el vestido azul en M y cuánto con envío?", "in", 860, 52, "left:84px;top:760px")
              + '<div class="obj" style="left:96px;top:1010px;font:500 30px GeistMono;opacity:.8">10:15 pm · sin contestar</div>', 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:88px">1. Escribe el precio. Nunca «precio por DM».</h2>'
              '<p class="sub">Si no está escrito, nadie contesta rápido. Ni tú.</p></div>'
              f'<div class="obj" style="left:84px;top:700px">{hoja([("Vestido azul de flores", "$45"), ("Envío", "$8"), ("Recoger", "En el centro")])}</div>',
         2, 5, "Ejemplo con números inventados."),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:92px">2. Un precio <span class="mint">por fila.</span></h2>'
              '<p class="sub">Si la talla L cuesta más, ponla en su propia fila, con su precio.</p></div>'
              '<style>.chip{font-size:52px;padding:26px 42px}</style><div class="obj" style="left:84px;top:640px"><div class="chips" style="flex-direction:column;align-items:flex-start;gap:34px;max-width:912px">'
              '<span class="chip x">Tallas S a L: dos precios</span><span class="chip">Fila 1: tallas S y M</span>'
              '<span class="chip" style="background:#8FE0B4;color:#05080D;border-color:#8FE0B4">Fila 2: talla L, con su precio</span></div></div>', 3, 5),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:92px">3. Marca lo vendido el mismo día.</h2>'
              '<p class="sub">Así no prometes algo que ya no tienes.</p></div>'
              f'<div class="obj" style="left:84px;top:660px">{hoja([("Vestido azul · S", "Sí"), ("Vestido azul · M", "Apartado"), ("Vestido azul · L", "No")])}</div>',
         4, 5, "Ejemplo de hoja."),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:80px">Los 6 errores y las columnas que sí van.</h1>'
              '<p class="sub" style="max-width:430px">neuri.bots contesta con tu hoja y revisa cada precio contra ella.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Cómo funciona", "Tu catálogo en una hoja: cómo armarlo para contestar DMs")}</div>', 5, 5),
]
OUT["r-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:84px">Las 6 columnas de tu catálogo.</h2>'
                     '<p class="sub">Una fila por producto. Nada de fórmulas.</p></div>'
                     '<div class="obj" style="left:84px;top:450px">'
                     + cols([("Producto", "Vestido azul de flores"), ("Precio", "$45"), ("Variantes", "S, M y L"), ("Disponible", "Sí"),
                             ("Entrega", "Envío $8 o recoger"), ("Notas", "Largo 110 cm, algodón")]) + '</div>',
                     src="Ejemplo con números inventados. Guárdalo.")]

# ── S. Mensajes de tu página de Facebook (1-ene-2027, artículo mensajes-pagina-facebook) ───────────
def resp(rows, w=912):
    ls = "".join(f'<div style="padding:15px 0;{"" if i == 0 else "border-top:2px solid #E1E3DC"}">'
                 f'<div style="font:500 26px GeistMono;color:#0B5E3A;margin-bottom:8px">{a}</div>'
                 f'<div style="font:500 36px/1.22 Geist;letter-spacing:-.02em">{b}</div></div>'
                 for i, (a, b) in enumerate(rows))
    return f'<div style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:12px 50px 16px">{ls}</div>'


OUT["s-car"] = [
    page("g", '<div style="margin-top:110px"><h1 style="font-size:104px">Te escribieron a tu página. <span class="mint">Lo viste 3 días después.</span></h1></div>'
              + bb("hola, sigue el ropero blanco? cuánto y dónde lo entregas?", "in", 880, 50, "left:84px;top:760px")
              + '<div class="obj" style="left:96px;top:1010px;font:500 30px GeistMono;opacity:.8">Messenger · 9:40 pm · sin contestar</div>', 1, 5, "Ejemplo de conversación."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:88px">1. Tu página no es tu perfil.</h2>'
              '<p class="sub">Los mensajes de tu página llegan por tus posts, tus anuncios y el botón de mensaje. Esos son los que hay que contestar rápido.</p></div>'
              '<style>.chip{font-size:46px;padding:24px 38px}</style><div class="obj" style="left:84px;top:760px"><div class="chips" style="flex-direction:column;align-items:flex-start;gap:30px">'
              '<span class="chip">Perfil personal</span>'
              '<span class="chip" style="background:#0B5E3A;color:#fff;border-color:#0B5E3A">Página de tu negocio</span></div></div>', 2, 5),
    page("k", '<div style="margin-top:96px"><h2 style="font-size:88px">2. Precio y <span class="mint">una pregunta fácil.</span></h2>'
              '<p class="sub">Así la plática sigue y no se enfría.</p></div>'
              + bb("cuánto?", "in", 330, 54, "left:84px;top:640px")
              + bb("Son $60 y la entrega en el centro es gratis. ¿Lo quieres hoy o mañana?", "out", 860, 52, "right:84px;top:830px", "#8FE0B4"), 3, 5, "Ejemplo con números inventados."),
    page("c", '<div style="margin-top:96px"><h2 style="font-size:80px">3. Lo que se repite, automático. Lo&nbsp;demás, a&nbsp;ti.</h2></div>'
              '<div class="obj" style="left:84px;top:600px"><div class="chips" style="max-width:912px">'
              '<span class="chip" style="background:#0B5E3A;color:#fff;border-color:#0B5E3A">Si sigue</span><span class="chip" style="background:#0B5E3A;color:#fff;border-color:#0B5E3A">Precio</span>'
              '<span class="chip" style="background:#0B5E3A;color:#fff;border-color:#0B5E3A">Entrega</span><span class="chip" style="background:#0B5E3A;color:#fff;border-color:#0B5E3A">Pagos</span>'
              '<span class="chip" style="background:#0B5E3A;color:#fff;border-color:#0B5E3A">Horario</span></div>'
              '<div style="font:500 30px GeistMono;color:#56635C;margin:56px 0 26px">Te llega a ti</div><div class="chips" style="max-width:912px">'
              '<span class="chip">Regateo</span><span class="chip">Cambios</span><span class="chip">Quejas</span></div></div>', 4, 5),
    page("g", '<div style="margin-top:110px;max-width:490px"><h1 style="font-size:80px">6 respuestas para copiar en Messenger.</h1>'
              '<p class="sub" style="max-width:430px">neuri.bots contesta el Messenger de tu página con tu hoja.</p>'
              f'<div class="cta">Link en el perfil →</div><div class="url">{ART}</div></div>'
              f'<div class="obj" style="right:30px;top:360px;transform:rotate(5deg) scale(.92);transform-origin:top right">{art_phone("Vender por DM", "Mensajes de tu página de Facebook: cómo contestarlos rápido")}</div>', 5, 5),
]
OUT["s-img"] = [page("c", '<div style="margin-top:64px"><h2 style="font-size:80px">6 respuestas para tu Messenger.</h2>'
                     '<p class="sub">Cámbialas por tus precios y guárdalas.</p></div>'
                     '<div class="obj" style="left:84px;top:450px">'
                     + resp([("Si sigue", "Sí, sigue disponible. Son $60. ¿Te lo aparto?"),
                             ("Precio", "Cuesta $60 y la entrega en el centro es gratis."),
                             ("Entrega", "Entrego de martes a sábado, o lo mando por $8."),
                             ("Pagos", "Acepto Zelle y efectivo. ¿Cuál prefieres?"),
                             ("Fuera de horario", "Ya cerramos. Abrimos mañana a las 10 am."),
                             ("Para revisar", "Déjame revisarlo y te contesto hoy antes de las 6.")]) + '</div>',
                     src="Ejemplo con números inventados. Guárdalo.")]

for k, pages in OUT.items():
    for i, h in enumerate(pages, 1):
        (D / "html" / f"{k}-{i}.html").write_text(h, encoding="utf-8")
print(sum(len(v) for v in OUT.values()), "páginas")
