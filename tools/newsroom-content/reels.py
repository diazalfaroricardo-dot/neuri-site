#!/usr/bin/env python3
"""Reels 1080x1920, 15 s, HyperFrames + GSAP, a partir de los artículos del Newsroom de neuri.bots.
Estilo aprobado: color de marca + objeto de producto + gancho en el cuadro 0 + CTA. Sonido: efectos de la
librería de HyperFrames en las acciones visibles (no hay fuente de música en este entorno)."""
import html, os, pathlib, shutil, sys

D = pathlib.Path(__file__).parent
SC = pathlib.Path(os.environ.get("NR_NODE", D.parent.parent))  # carpeta con node_modules (gsap, hyperframes)
SFX = SC / "node_modules/hyperframes/dist/skills/media-use/audio/assets/sfx"
FONTS = pathlib.Path(os.environ.get("NR_FONTS", D.parent.parent / "assets/fonts"))
OUT = pathlib.Path(os.environ.get("NR_OUT", D))
E = html.escape

BASE_CSS = """
@font-face{font-family:Geist;src:url(assets/fonts/geist-latin-wght.woff2) format("woff2");font-weight:100 900}
@font-face{font-family:GeistMono;src:url(assets/fonts/geist-mono-latin-wght.woff2) format("woff2");font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0B5E3A}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Geist,sans-serif;color:#fff;-webkit-font-smoothing:antialiased;
  background:radial-gradient(1300px 1100px at 85% 0%,#167A4F 0%,#0B5E3A 55%,#084A2E 100%)}
.clip{position:absolute}
.full{left:0;top:0;width:1080px;height:1920px}
.mark{left:90px;top:270px;display:flex;align-items:center;gap:14px;font:700 34px Geist;letter-spacing:-.02em}
.mark i{width:40px;height:40px;border-radius:12px;background:#8FE0B4;display:inline-block}
.mark span{color:#8FE0B4}
.hook{left:90px;top:520px;width:900px;font-weight:600;font-size:112px;line-height:.98;letter-spacing:-.045em}
.cap{left:90px;bottom:300px;width:900px;font:400 26px GeistMono;opacity:.7}
.obj{filter:drop-shadow(0 60px 80px rgba(0,0,0,.38)) drop-shadow(0 12px 18px rgba(0,0,0,.18))}
.rc{width:640px;background:#FFFDF8;color:#05080D;padding:52px 48px 64px;font:500 30px GeistMono;
  -webkit-mask:radial-gradient(16px at 50% 100%,#0000 98%,#000) 50% 100%/40px 100% repeat-x}
.rc .t{font:600 38px Geist;letter-spacing:-.02em}.rc .s{font-size:24px;color:#56635C;margin:6px 0 30px}
.rc .l{display:flex;justify-content:space-between;padding:14px 0;border-top:2px dashed #D8D6CF}
.rc .tot{display:flex;justify-content:space-between;padding-top:22px;margin-top:8px;border-top:4px solid #05080D;font:700 52px Geist;letter-spacing:-.02em}
.ph{width:600px;height:1180px;border-radius:88px;background:#05080D;padding:18px}
.ph .sc{width:100%;height:100%;border-radius:72px;background:#F2F1EC;overflow:hidden;position:relative}
.ph .bar{position:absolute;left:0;right:0;top:0;height:150px;background:#fff;border-bottom:1px solid #E1E3DC;display:flex;align-items:flex-end;gap:16px;padding:0 32px 22px;font:600 30px Geist;color:#05080D}
.ph .av{width:54px;height:54px;border-radius:50%;background:#0B5E3A}
.ph .bar small{display:block;font:400 21px Geist;color:#56635C}
.bb{position:absolute;max-width:440px;padding:20px 26px;border-radius:30px;font:400 29px/1.32 Geist;color:#05080D}
.bb.in{left:24px;background:#fff;border-bottom-left-radius:10px}
.bb.out{right:24px;background:#0B5E3A;color:#fff;border-bottom-right-radius:10px}
.bb.bot{right:24px;background:#E4E3DE;color:#56635C;border-bottom-right-radius:10px}
.dots{right:24px;background:#fff;padding:22px 28px;border-radius:30px;display:flex;gap:10px}
.dots i{width:14px;height:14px;border-radius:50%;background:#8A938D;display:block}
.cm{width:820px;background:#fff;color:#05080D;border-radius:44px;padding:40px 40px 24px}
.cm .h{font:600 30px Geist;margin-bottom:12px}
.cr{display:flex;gap:18px;padding:14px 0}
.cr .a{width:58px;height:58px;border-radius:50%;flex:none}
.cr b{display:block;font:600 22px Geist;color:#56635C}
.cr p{font:400 30px/1.3 Geist}
.cr.rep{margin-left:76px}.cr.rep .a{background:#0B5E3A}.cr.rep b{color:#0B5E3A}
.end{left:90px;top:620px;width:900px}
.end h2{font-weight:600;font-size:104px;line-height:1;letter-spacing:-.045em}
.end p{font-size:40px;line-height:1.3;opacity:.86;margin-top:30px}
.end .cta{display:inline-flex;margin-top:56px;background:#fff;color:#05080D;font:600 40px Geist;padding:30px 46px;border-radius:999px}
.end .url{margin-top:30px;font:500 30px GeistMono;opacity:.75}
"""


def receipt(id_, title, sub, lines, total_id, total):
    ls = "".join(f'<div class="l"><span>{E(a)}</span><span{f" id={i}" if i else ""}>{E(b)}</span></div>' for a, b, i in lines)
    return (f'<div class="rc"><div class="t">{E(title)}</div><div class="s">{E(sub)}</div>{ls}'
            f'<div class="tot"><span>Total</span><span id="{total_id}">{E(total)}</span></div></div>')


def end_card(title, sub, start, dur=3.0):
    return (f'<div id="end" class="clip end" data-start="{start}" data-duration="{dur}" data-track-index="9">'
            f'<div id="endin"><h2>{title}</h2><p>{sub}</p><div class="cta">Link en el perfil →</div>'
            f'<div class="url">neuri.tech › Newsroom</div></div></div>')


def audio(items):
    out = ""
    for n, (f, t, vol) in enumerate(items):
        dur = {"whoosh-short":.57,"whoosh":.57,"pop":.72,"typing":1.5,"click-soft":.36}[f]
        out += (f'<audio id="s{n}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t}" data-duration="{dur}" '
                f'data-track-index="{20 + n}" data-volume="{vol}"></audio>\n')
    return out


def doc(title, body, script, sfx):
    return f"""<!doctype html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<title>{E(title)}</title><script src="assets/gsap.min.js"></script><style>{BASE_CSS}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="15" data-width="1080" data-height="1920">
<div id="brand" class="clip mark" data-start="0" data-duration="15" data-track-index="1"><i></i><b>neuri<span>.bots</span></b></div>
{body}
{audio(sfx)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{script}
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>
"""


REELS = {}

# ── A: precios ─────────────────────────────────────────────────────────────
mc = receipt("mc", "Bot con cobro por contacto", "Personas que te escriben este mes",
             [("Plan base", "US$40.00", None), ("Contactos activos", "1,800", "cnt"), ("Extra × US$0.05", "US$0.00", "ext")],
             "tot", "US$40.00")
nb = receipt("nb", "neuri.bots Básico", "Personas que te escriben este mes",
             [("Plan Básico", "US$49.00", None), ("Contactos activos", "6,000", None), ("Cobro por contacto", "US$0.00", None)],
             "tot2", "US$49.00")
REELS["a-precios"] = doc("Precio fijo vs cobro por contacto", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="2.6" data-track-index="2"><div id="hk">¿Tu bot te cobra más cuando te va bien?</div></div>
<div id="r1" class="clip" data-start="2.4" data-duration="9.6" data-track-index="3" style="left:220px;top:640px;transform:scale(1.18);transform-origin:top center"><div id="r1in" class="obj">{mc}</div></div>
<div id="lab1" class="clip cap" data-start="2.6" data-duration="9.4" data-track-index="4">Ejemplo con números inventados</div>
<div id="r2" class="clip" data-start="8.0" data-duration="4.0" data-track-index="5" style="left:220px;top:720px;transform:scale(1.18);transform-origin:top center"><div id="r2in" class="obj">{nb}</div></div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="6" style="top:400px;font-size:72px"><div id="t2in">Con neuri.bots, igual.</div></div>
{end_card("Precio fijo.<br>Crece sin miedo.", "Lee la comparación completa en el Newsroom de neuri.bots.", 12.0)}
""", """
tl.fromTo("#hk",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},0.05);
tl.to("#hk",{opacity:0,y:-30,duration:.35,ease:"power2.in"},2.2);
tl.fromTo("#r1in",{y:900,rotation:-6},{y:0,rotation:-3,duration:.7,ease:"power3.out"},2.45);
const c={v:1800};
tl.to(c,{v:6000,duration:3.4,ease:"power1.inOut",onUpdate:()=>{
  const n=Math.round(c.v);document.getElementById("cnt").textContent=n.toLocaleString("en-US");
  const ex=Math.max(0,n-2500)*0.05;document.getElementById("ext").textContent="US$"+ex.toFixed(2);
  document.getElementById("tot").textContent="US$"+(40+ex).toFixed(2);}},3.3);
tl.fromTo("#tot",{scale:1},{scale:1.12,duration:.18,yoyo:true,repeat:1,ease:"power2.out"},6.7);
tl.to("#r1in",{x:-260,y:-120,scale:.78,opacity:.45,rotation:-8,duration:.6,ease:"power2.inOut"},7.9);
tl.fromTo("#r2in",{y:900,rotation:6},{y:0,rotation:3,duration:.7,ease:"power3.out"},8.05);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.3);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.6,ease:"power3.out"},12.05);
""", [("whoosh-short", 2.42, 0.7), ("typing", 3.4, 0.35), ("typing", 4.95, 0.35), ("pop", 6.68, 0.8),
      ("whoosh", 7.95, 0.7), ("pop", 8.7, 0.7), ("whoosh-short", 12.0, 0.6)])

# ── B: palabras clave vs IA ─────────────────────────────────────────────────
q = "oye cuanto sale el de la foto y si lo mandan a Houston?"
REELS["b-palabras"] = doc("Palabras clave vs IA", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="2.6" data-track-index="2"><div id="hk">Tus clientes no escriben «PRECIO».</div></div>
<div id="ph" class="clip" data-start="2.4" data-duration="9.6" data-track-index="3" style="left:240px;top:560px;transform:scale(.86);transform-origin:top center"><div id="phin" class="obj">
<div class="ph"><div class="sc"><div class="bar"><div class="av"></div><div>Tu tienda<small style="position:relative;height:26px"><span id="st1" style="position:absolute;white-space:nowrap">bot de palabras clave</span><span id="st2" style="position:absolute;white-space:nowrap;opacity:0;color:#0B5E3A">neuri.bots · contesta en segundos</span></small></div></div>
<div id="m1" class="bb in" style="top:430px">{E(q)}</div>
<div id="m2" class="bb bot" style="top:640px">No entendí tu mensaje. Escribe PRECIO para ver precios.</div>
<div id="m3" class="bb dots" style="top:640px;position:absolute"><i></i><i></i><i></i></div>
<div id="m4" class="bb out" style="top:640px">¡Hola! Ese sale en US$35 y sí enviamos a Houston. ¿Te lo aparto?</div>
</div></div></div></div>
<div id="lab" class="clip cap" data-start="2.6" data-duration="9.4" data-track-index="4" style="bottom:260px">Ejemplo de conversación</div>
<div id="t1" class="clip hook" data-start="5.0" data-duration="2.5" data-track-index="5" style="top:390px;font-size:64px;color:#F3B38F"><div id="t1in">Así pierdes la venta.</div></div>
<div id="t2" class="clip hook" data-start="7.6" data-duration="4.4" data-track-index="6" style="top:390px;font-size:64px"><div id="t2in">neuri.bots entiende y contesta.</div></div>
{end_card("Que nadie se quede sin respuesta.", "Instagram, Facebook, WhatsApp y comentarios de TikTok.", 12.0)}
""", """
tl.fromTo("#hk",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},0.05);
tl.to("#hk",{opacity:0,y:-30,duration:.35,ease:"power2.in"},2.2);
tl.fromTo("#phin",{y:1000,rotation:4},{y:0,rotation:2,duration:.75,ease:"power3.out"},2.45);
tl.fromTo("#m1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power2.out"},3.4);
tl.fromTo("#m2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power2.out"},4.7);
tl.fromTo("#t1in",{opacity:0,y:20},{opacity:1,y:0,duration:.4},5.05);
tl.to("#m2",{opacity:0,x:120,duration:.4,ease:"power2.in"},7.4);
tl.to("#st1",{opacity:0,duration:.25},7.6);tl.to("#st2",{opacity:1,duration:.25},7.7);
tl.fromTo("#m3",{opacity:0},{opacity:1,duration:.2},7.9);
tl.fromTo("#m3 i",{y:0},{y:-10,duration:.25,stagger:.12,yoyo:true,repeat:3,ease:"sine.inOut"},8.0);
tl.to("#m3",{opacity:0,duration:.15},9.3);
tl.fromTo("#m4",{opacity:0,y:30,scale:.96},{opacity:1,y:0,scale:1,duration:.4,ease:"back.out(1.6)"},9.35);
tl.fromTo("#t2in",{opacity:0,y:20},{opacity:1,y:0,duration:.4},7.65);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.6,ease:"power3.out"},12.05);
""", [("whoosh-short", 2.42, 0.7), ("click-soft", 3.42, 0.8), ("click-soft", 4.72, 0.6), ("whoosh", 7.4, 0.6),
      ("typing", 7.95, 0.35), ("pop", 9.37, 0.8), ("whoosh-short", 12.0, 0.6)])

# ── C: comentarios de TikTok ───────────────────────────────────────────────
qs = [("andrea.m", "precio??", "#F3B38F", "¡Hola Andrea! Sale en US$35."), ("jose_tx", "tienen talla M?", "#8FE0B4", "Sí hay talla M 🙌"),
      ("lupita22", "envían a Texas?", "#C5D2CB", "Sí, enviamos a todo EE. UU.")]
rows = ""
for i, (w, t, c, r) in enumerate(qs):
    rows += (f'<div id="q{i}" class="cr"><div class="a" style="background:{c}"></div><div><b>{w}</b><p>{t}</p></div></div>'
             f'<div id="a{i}" class="cr rep"><div class="a"></div><div><b>Tu tienda</b><p>{r}</p></div></div>')
REELS["c-tiktok"] = doc("Comentarios de TikTok", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="2.6" data-track-index="2"><div id="hk">312 comentarios. ¿Cuántos contestaste?</div></div>
<div id="cm" class="clip" data-start="2.4" data-duration="9.6" data-track-index="3" style="left:130px;top:620px;transform:scale(1.05);transform-origin:top center"><div id="cmin" class="obj">
<div class="cm"><div class="h"><span id="cnt">312</span> comentarios</div>{rows}</div></div></div>
<div id="lab" class="clip cap" data-start="2.6" data-duration="9.4" data-track-index="4">Ejemplo de conversación</div>
<div id="t1" class="clip hook" data-start="3.0" data-duration="3.6" data-track-index="5" style="top:380px;font-size:64px;color:#F3B38F"><div id="t1in">Cada uno es una venta esperando.</div></div>
<div id="t2" class="clip hook" data-start="6.8" data-duration="5.2" data-track-index="6" style="top:380px;font-size:64px"><div id="t2in">neuri.bots contesta con tu precio real.</div></div>
{end_card("Que cada «¿cuánto?» tenga respuesta.", "Lee la guía en el Newsroom de neuri.bots.", 12.0)}
""", """
tl.fromTo("#hk",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},0.05);
tl.to("#hk",{opacity:0,y:-30,duration:.35,ease:"power2.in"},2.2);
tl.fromTo("#cmin",{y:1000,rotation:-4},{y:0,rotation:-2,duration:.75,ease:"power3.out"},2.45);
tl.set(["#a0","#a1","#a2"],{opacity:0},0);
["#q0","#q1","#q2"].forEach((s,i)=>tl.fromTo(s,{opacity:0,x:-40},{opacity:1,x:0,duration:.3,ease:"power2.out"},3.2+i*0.45));
tl.fromTo("#t1in",{opacity:0,y:20},{opacity:1,y:0,duration:.4},3.05);
tl.to("#t1in",{opacity:0,duration:.3},6.3);
tl.fromTo("#t2in",{opacity:0,y:20},{opacity:1,y:0,duration:.4},6.85);
["#a0","#a1","#a2"].forEach((s,i)=>tl.fromTo(s,{opacity:0,y:16},{opacity:1,y:0,duration:.4,ease:"power2.out"},7.4+i*0.9));
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.6,ease:"power3.out"},12.05);
""", [("whoosh-short", 2.42, 0.7), ("click-soft", 3.22, 0.6), ("click-soft", 3.67, 0.6), ("click-soft", 4.12, 0.6),
      ("pop", 7.45, 0.7), ("pop", 8.35, 0.7), ("pop", 9.25, 0.7), ("whoosh-short", 12.0, 0.6)])

# ── D: regateo (17-dic) ────────────────────────────────────────────────────
# Uso: NR_NODE=<carpeta con node_modules> NR_OUT=<salida> python3 reels.py d-regateo
gan = receipt("gan", "Chamarra", "Lo que te queda por pieza",
              [("Precio", "US$50.00", "pr"), ("Te cuesta", "US$30.00", None)], "tot", "US$20.00").replace("<span>Total</span>", "<span>Ganas</span>").replace('class="s"', 'class="s" style="font-size:28px"')
REELS["d-regateo"] = doc("¿Cuánto es lo menos?", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="2.7" data-track-index="2" style="top:390px;font-size:128px"><div id="hk">«¿Cuánto es lo menos?»</div></div>
<div id="b0" class="clip" data-start="0" data-duration="2.7" data-track-index="3" style="left:90px;top:860px"><div id="b0in" class="obj" style="width:820px;background:#fff;color:#05080D;border-radius:56px 56px 56px 14px;padding:44px 48px;font:400 54px/1.25 Geist">hola! me gustó la chamarra, en cuánto me la dejas?</div></div>
<div id="b1" class="clip" data-start="1.0" data-duration="1.7" data-track-index="4" style="left:600px;top:1180px"><div id="b1in" class="obj" style="background:#8FE0B4;border-radius:56px 56px 14px 56px;padding:44px 52px;display:flex;gap:20px"><i class="dt"></i><i class="dt"></i><i class="dt"></i></div></div>
<style>.dt{{width:26px;height:26px;border-radius:50%;background:#0B5E3A;display:block}}</style>
<div id="t1" class="clip hook" data-start="2.7" data-duration="2.2" data-track-index="5" style="top:390px;font-size:88px"><div id="t1in">Antes de bajarlo, haz esta cuenta.</div></div>
<div id="t2" class="clip hook" data-start="4.9" data-duration="2.7" data-track-index="5" style="top:390px;font-size:88px"><div id="t2in">Bajas 20 %.<br><span style="color:#F3B38F">Ganas la mitad.</span></div></div>
<div id="r1" class="clip" data-start="2.7" data-duration="4.9" data-track-index="3" style="left:130px;top:760px;width:760px"><div id="r1in" class="obj" style="transform-origin:top left"><div style="zoom:1.2">{gan}</div></div></div>
<div id="t3" class="clip hook" data-start="7.6" data-duration="4.4" data-track-index="5" style="top:390px;font-size:88px"><div id="t3in">Si bajas, que sea a cambio de algo.</div></div>
<div id="m1" class="clip" data-start="7.6" data-duration="4.4" data-track-index="3" style="left:90px;top:760px"><div id="m1in" class="obj" style="width:700px;background:#fff;color:#05080D;border-radius:52px 52px 52px 14px;padding:38px 44px;font:400 48px/1.25 Geist">en cuánto me la dejas?</div></div>
<div id="m2" class="clip" data-start="8.6" data-duration="3.4" data-track-index="4" style="left:140px;top:960px"><div id="m2in" class="obj" style="width:800px;background:#8FE0B4;color:#05080D;border-radius:52px 52px 14px 52px;padding:42px 46px;font:500 54px/1.25 Geist">Por una, US$50. Si te llevas dos, te las dejo en US$90.</div></div>
<div id="lab" class="clip cap" data-start="2.8" data-duration="9.2" data-track-index="6" style="bottom:430px;font-size:30px;opacity:.85">Ejemplo con números inventados</div>
{end_card("6 respuestas para copiar.", "Lee la guía en el Newsroom de neuri.bots.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:2.2,ease:"none"},0);
tl.fromTo("#b1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.0);
tl.fromTo("#b1in .dt",{y:0},{y:-12,duration:.22,stagger:.11,yoyo:true,repeat:3,ease:"sine.inOut"},1.3);
tl.to(["#hk","#b0in","#b1in"],{opacity:0,y:-40,duration:.28,ease:"power2.in"},2.4);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},2.75);
tl.fromTo("#r1in",{y:900,rotation:-5},{y:0,rotation:-2,duration:.65,ease:"power3.out"},2.75);
tl.to("#t1in",{opacity:0,duration:.2},4.68);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},5.5);
const c={v:50};
tl.to(c,{v:40,duration:1.0,ease:"power1.inOut",onUpdate:()=>{const n=Math.round(c.v);
  document.getElementById("pr").textContent="US$"+n+".00";document.getElementById("tot").textContent="US$"+(n-30)+".00";}},4.4);
tl.fromTo("#tot",{scale:1},{scale:1.14,transformOrigin:"right center",duration:.18,yoyo:true,repeat:1,ease:"power2.out"},5.45);
tl.to(["#t2in","#r1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.33);
tl.fromTo("#t3in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},7.65);
tl.fromTo("#m1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},7.75);
tl.fromTo("#m2in",{opacity:0,y:50},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.65);
tl.to(["#t3in","#m1in","#m2in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("click-soft", 0.12, 0.6), ("typing", 1.0, 0.35), ("whoosh-short", 2.6, 0.7), ("pop", 5.45, 0.8),
      ("whoosh", 7.35, 0.6), ("click-soft", 7.8, 0.6), ("pop", 8.7, 0.8), ("whoosh-short", 11.95, 0.6)])

# ── E: mensajes automáticos (18-dic) ───────────────────────────────────────
def bub(id_, txt, side, w, size=50, bg=None):
    bg = bg or ("#fff" if side == "in" else "#8FE0B4")
    r = "52px 52px 52px 14px" if side == "in" else "52px 52px 14px 52px"
    return (f'<div id="{id_}" class="obj" style="width:{w}px;background:{bg};color:#05080D;border-radius:{r};padding:40px 46px;'
            f'font:400 {size}px/1.25 Geist">{txt}</div>')


REELS["e-mensajes"] = doc("Mensajes automáticos que sí adelantan la venta", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="2.9" data-track-index="2" style="top:390px;font-size:116px"><div id="hk">«En breve te atendemos» no es un precio.</div></div>
<div id="b0" class="clip" data-start="0" data-duration="2.9" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "hola, cuánto sale la docena?", "in", 720, 54)}</div>
<div id="b1" class="clip" data-start="0.7" data-duration="2.2" data-track-index="4" style="left:150px;top:1150px">{bub("b1in", "¡Hola! Gracias por escribirnos. En breve te atendemos.", "out", 760, 54, "#D5DDD8")}</div>
<div id="t1" class="clip hook" data-start="2.9" data-duration="4.5" data-track-index="5" style="top:390px;font-size:96px"><div id="t1in">Mejor pide el dato que te falta.</div></div>
<div id="c1" class="clip" data-start="3.3" data-duration="4.1" data-track-index="3" style="left:150px;top:760px">{bub("c1in", "¡Hola! Mándame la foto de lo que te gustó y tu talla, y te digo precio y entrega.", "out", 840, 56)}</div>
<div id="c2" class="clip" data-start="4.9" data-duration="2.5" data-track-index="4" style="left:90px;top:1150px">{bub("c2in", "Esta! Talla M. Es para el sábado", "in", 720, 56)}</div>
<div id="t2" class="clip hook" data-start="7.4" data-duration="4.6" data-track-index="5" style="top:390px;font-size:96px"><div id="t2in"><span class="mint" style="color:#8FE0B4">11:42 pm.</span><br>Di a qué hora contestas.</div></div>
<div id="d1" class="clip" data-start="7.8" data-duration="4.2" data-track-index="3" style="left:90px;top:800px">{bub("d1in", "siguen abiertos?", "in", 540, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1000px">{bub("d2in", "Ya cerramos por hoy. Abrimos mañana a las 10 am. Déjame tu pregunta y te contesto antes de las 11.", "out", 840, 56)}</div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="6" style="bottom:400px;font-size:30px;opacity:.85">Ejemplo de conversación</div>
{end_card("8 mensajes para copiar.", "Bienvenida, ausencia y precios.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:2.4,ease:"none"},0);
tl.fromTo("#b1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.75);
tl.to(["#hk","#b0in","#b1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},2.63);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},2.95);
tl.fromTo("#c1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},3.35);
tl.fromTo("#c2in",{opacity:0,y:60},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.95);
tl.to(["#t1in","#c1in","#c2in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.12);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},7.45);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},7.85);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.to(["#t2in","#d1in","#d2in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.78, 0.6), ("whoosh-short", 2.6, 0.7), ("pop", 3.4, 0.7), ("click-soft", 5.0, 0.8),
      ("whoosh", 7.1, 0.6), ("click-soft", 7.9, 0.7), ("pop", 9.0, 0.8), ("whoosh-short", 11.95, 0.6)])

# ── F: citas por DM (19-dic) ───────────────────────────────────────────────
def slot(id_, h, t):
    return (f'<div id="{id_}" style="position:relative;display:flex;justify-content:space-between;align-items:center;width:810px;background:#fff;color:#05080D;border-radius:40px;'
            f'padding:40px 50px;margin-bottom:24px;font:600 76px Geist;letter-spacing:-.04em"><span>{h}</span><span id="{id_}t" style="font:500 38px Geist;letter-spacing:-.01em">{t}</span></div>')


REELS["f-citas"] = doc("¿Tienes lugar el sábado?", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.4" data-track-index="2" style="top:390px;font-size:108px"><div id="hk">Seis mensajes y todavía sin cita.</div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.4" data-track-index="3" style="left:90px;top:660px">{bub("b0in", "tienes lugar el sábado?", "in", 690, 52)}</div>
<div id="b1" class="clip" data-start="0" data-duration="4.4" data-track-index="4" style="left:630px;top:810px">{bub("b1in", "Sí 😊", "out", 270, 52, "#D5DDD8")}</div>
<div id="b2" class="clip" data-start="0.7" data-duration="3.7" data-track-index="5" style="left:90px;top:960px">{bub("b2in", "a qué hora?", "in", 400, 52)}</div>
<div id="b3" class="clip" data-start="1.3" data-duration="3.1" data-track-index="6" style="left:300px;top:1110px">{bub("b3in", "A qué hora puedes?", "out", 600, 52, "#D5DDD8")}</div>
<div id="b4" class="clip" data-start="1.9" data-duration="2.5" data-track-index="7" style="left:90px;top:1260px">{bub("b4in", "en la tarde, qué tienes?", "in", 660, 52)}</div>
<div id="b5" class="clip" data-start="2.5" data-duration="1.9" data-track-index="8" style="left:500px;top:1410px">{bub("b5in", "Déjame ver", "out", 400, 52, "#D5DDD8")}</div>
<div id="t1" class="clip hook" data-start="4.4" data-duration="3.4" data-track-index="2" style="top:390px;font-size:108px"><div id="t1in">Mejor ofrece tus horas libres.</div></div>
<div id="h1" class="clip" data-start="4.5" data-duration="3.3" data-track-index="3" style="left:90px;top:700px"><div id="h1in" class="obj">{slot("s1", "10:00", "libre")}{slot("s2", "12:30", "libre")}{slot("s3", "4:00", "libre")}</div></div>
<div id="t2" class="clip hook" data-start="7.8" data-duration="4.2" data-track-index="2" style="top:390px;font-size:96px"><div id="t2in">neuri.bots las ofrece y aparta <span style="color:#8FE0B4">mientras trabajas.</span></div></div>
<div id="c1" class="clip" data-start="8.0" data-duration="4.0" data-track-index="3" style="left:90px;top:800px">{bub("c1in", "la de 12:30 porfa!", "in", 560, 56)}</div>
<div id="c2" class="clip" data-start="9.0" data-duration="3.0" data-track-index="4" style="left:120px;top:970px">{bub("c2in", "Listo, Andrea: gel, sábado 12:30, US$45. Te espero.", "out", 780, 58)}</div>
<div id="c3" class="clip" data-start="10.0" data-duration="2.0" data-track-index="5" style="left:530px;top:1235px"><div id="c3in" style="background:#fff;color:#0B5E3A;font:600 40px Geist;padding:24px 40px;border-radius:999px">Cita apartada</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:270px;font-size:30px;opacity:.85">Ejemplo con datos y números inventados</div>
{end_card("7 mensajes para agendar por DM.", "Para uñas, pestañas y barberías.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:4,ease:"none"},0);
[["#b2in",.75],["#b3in",1.35],["#b4in",1.95],["#b5in",2.55]].forEach(([s,t])=>tl.fromTo(s,{opacity:0,y:40},{opacity:1,y:0,duration:.32,ease:"power3.out"},t));
tl.to(["#hk","#b0in","#b1in","#b2in","#b3in","#b4in","#b5in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},4.1);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.45);
tl.fromTo(["#s1","#s2","#s3"],{opacity:0,y:70},{opacity:1,y:0,duration:.4,stagger:.16,ease:"power3.out"},4.6);
tl.to("#s2",{backgroundColor:"#8FE0B4",scale:1.04,duration:.3,ease:"power2.out"},6.2);
tl.to("#s2t",{opacity:0,duration:.1},6.2);tl.set("#s2t",{textContent:"la quiero"},6.31);tl.to("#s2t",{opacity:1,duration:.15},6.32);
tl.to(["#t1in","#h1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.52);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},7.85);
tl.fromTo("#c1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.1);
tl.fromTo("#c2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},9.05);
tl.fromTo("#c3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"back.out(1.6)"},10.05);
tl.to(["#t2in","#c1in","#c2in","#c3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("click-soft", 0.78, 0.6), ("click-soft", 1.38, 0.6), ("click-soft", 1.98, 0.6), ("click-soft", 2.58, 0.6), ("whoosh-short", 4.05, 0.7),
      ("pop", 6.2, 0.8), ("whoosh", 7.45, 0.6), ("click-soft", 8.15, 0.7), ("pop", 9.1, 0.8), ("pop", 10.08, 0.5), ("whoosh-short", 11.95, 0.6)])

# ── G: armar el asistente con tu IA (20-dic) ───────────────────────────────
def btn(id_, txt):
    return f'<div id="{id_}" style="background:#05080D;color:#fff;font:600 42px Geist;padding:26px 44px;border-radius:999px">{txt}</div>'


REELS["g-ia"] = doc("Tu IA escribe, ¿y quién pega?", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="3.9" data-track-index="2" style="top:390px;font-size:112px"><div id="hk">Tu IA escribe la respuesta. <span style="color:#8FE0B4">¿Y quién la pega?</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="3.9" data-track-index="3" style="left:90px;top:850px">{bub("b0in", "sigue disponible la mesa?", "in", 780, 54)}</div>
<div id="p0" class="clip" data-start="0" data-duration="3.9" data-track-index="4" style="left:330px;top:1015px"><div id="p0in" style="display:flex;gap:20px">{btn("k1", "Copiar")}{btn("k2", "Pegar")}</div></div>
<div id="b1" class="clip" data-start="1.3" data-duration="2.6" data-track-index="5" style="left:90px;top:1160px">{bub("b1in", "cuánto por el ropero?", "in", 640, 54)}</div>
<div id="p1" class="clip" data-start="1.8" data-duration="2.1" data-track-index="6" style="left:330px;top:1325px"><div id="p1in" style="display:flex;gap:20px">{btn("k3", "Copiar")}{btn("k4", "Pegar")}</div></div>
<div id="t1" class="clip hook" data-start="3.9" data-duration="4.0" data-track-index="2" style="top:390px;font-size:104px"><div id="t1in">Mejor pídele que te arme un asistente.</div></div>
<div id="c1" class="clip" data-start="4.2" data-duration="3.7" data-track-index="3" style="left:130px;top:800px">{bub("c1in", "Da de alta mi tienda: vendo muebles usados en Phoenix y entrego los sábados.", "out", 830, 54)}</div>
<div id="c2" class="clip" data-start="5.5" data-duration="2.4" data-track-index="4" style="left:90px;top:1140px">{bub("c2in", "Listo. ¿Lo prendo?", "in", 560, 54)}</div>
<div id="c3" class="clip" data-start="6.4" data-duration="1.5" data-track-index="5" style="left:780px;top:1310px">{bub("c3in", "Sí", "out", 180, 54)}</div>
<div id="t2" class="clip hook" data-start="7.9" data-duration="4.1" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta <span style="color:#8FE0B4">desde tu cuenta.</span></div></div>
<div id="d1" class="clip" data-start="8.1" data-duration="3.9" data-track-index="3" style="left:90px;top:700px">{bub("d1in", "sigue disponible la mesa? cuánto?", "in", 760, 56)}</div>
<div id="d2" class="clip" data-start="8.6" data-duration="3.4" data-track-index="4" style="left:140px;top:960px">{bub("d2in", "¡Sí! La mesa de centro cuesta US$95 y entrego los sábados.", "out", 820, 60)}</div>
<div id="d3" class="clip" data-start="10.1" data-duration="1.9" data-track-index="5" style="left:400px;top:1300px"><div id="d3in" style="background:#fff;color:#0B5E3A;font:600 40px Geist;padding:24px 40px;border-radius:999px">Con el precio de tu hoja</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación, números inventados</div>
{end_card("Ármalo platicando con tu IA.", "Dos formas de usarla para contestar mensajes.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.5,ease:"none"},0);
const tap=(s,t)=>{tl.to(s,{scale:.9,backgroundColor:"#8FE0B4",color:"#05080D",duration:.1,ease:"power2.out"},t);tl.to(s,{scale:1,duration:.16,ease:"power2.out"},t+.11);};
tap("#k1",.45);tap("#k2",.9);
tl.fromTo("#b1in",{opacity:0,y:40},{opacity:1,y:0,duration:.32,ease:"power3.out"},1.35);
tl.fromTo("#p1in",{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:"power3.out"},1.85);
tap("#k3",2.4);tap("#k4",2.85);
tl.to(["#hk","#b0in","#p0in","#b1in","#p1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.62);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},3.95);
tl.fromTo("#c1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},4.25);
tl.fromTo("#c2in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},5.55);
tl.fromTo("#c3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.3,ease:"power3.out"},6.45);
tl.to(["#t1in","#c1in","#c2in","#c3in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.62);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},7.95);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.15);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.65);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.15);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("click-soft", 0.45, 0.7), ("click-soft", 0.9, 0.7), ("pop", 1.4, 0.5), ("click-soft", 2.4, 0.7), ("click-soft", 2.85, 0.7), ("whoosh-short", 3.6, 0.7),
      ("typing", 4.3, 0.3), ("pop", 5.6, 0.6), ("pop", 6.45, 0.8), ("whoosh", 7.55, 0.6), ("click-soft", 8.2, 0.7), ("pop", 8.7, 0.8), ("whoosh-short", 11.95, 0.6)])

# ── H: apartados por mensaje (21-dic) ──────────────────────────────────────
def pill(id_, txt, bg="#fff", fg="#0B5E3A"):
    return f'<div id="{id_}" style="background:{bg};color:{fg};font:600 40px Geist;padding:24px 40px;border-radius:999px">{txt}</div>'


REELS["h-apartados"] = doc("Apartados de madrugada", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">Te pidió apartar a la 1&nbsp;am. <span style="color:#8FE0B4">Contestaste a las&nbsp;9.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:860px">{bub("b0in", "apártame la mesa porfa 🙏", "in", 820, 56)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1020px"><div id="k0in" style="font:500 34px GeistMono;opacity:.8">1:05 am · sin respuesta</div></div>
<div id="b1" class="clip" data-start="1.8" data-duration="2.4" data-track-index="5" style="left:260px;top:1110px">{bub("b1in", "¡Buenos días! Claro, te la aparto", "out", 730, 52, "#D5DDD8")}</div>
<div id="b2" class="clip" data-start="2.7" data-duration="1.5" data-track-index="6" style="left:90px;top:1340px">{bub("b2in", "ya le escribí a otro 😕", "in", 620, 52)}</div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:104px"><div id="t1in">Escribe tu regla de apartado <span style="color:#8FE0B4">una vez.</span></div></div>
<div id="r1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:860px"><div id="r1in" class="obj" style="width:900px;background:#fff;color:#05080D;border-radius:44px;padding:46px 54px;font:500 50px/1.3 Geist;letter-spacing:-.02em">
<div style="font:500 30px GeistMono;color:#56635C;margin-bottom:18px">Cómo apartas</div>Aparto 24 horas, sin anticipo.</div></div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta <span style="color:#8FE0B4">en segundos.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:780px">{bub("d1in", "apártame la mesa porfa 🙏", "in", 820, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1010px">{bub("d2in", "¡Claro! Te la aparto 24 horas, hasta mañana a la 1 am.", "out", 840, 56)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1370px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "1:05 am")}{pill("p2", "Apartó", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación</div>
{end_card("5 respuestas para apartar por DM.", "Y qué hacer cuando no pasan por la pieza.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0},{opacity:.8,duration:.3},0.6);
tl.fromTo("#b1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.85);
tl.fromTo("#b2in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.75);
tl.to(["#hk","#b0in","#k0in","#b1in","#b2in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#r1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},4.55);
tl.to(["#t1in","#r1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.1, 0.6), ("pop", 1.9, 0.5), ("pop", 2.8, 0.7), ("whoosh-short", 3.9, 0.7), ("typing", 4.6, 0.3),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])

# ── I: boutiques de ropa (22-dic) ──────────────────────────────────────────
def ficha(id_, rows, w=900):
    ls = "".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:22px 0;border-top:2px solid #E1E3DC">'
                 f'<span style="font:400 38px Geist;color:#56635C">{a}</span><span style="font:600 52px Geist;letter-spacing:-.03em">{b}</span></div>' for a, b in rows)
    return (f'<div id="{id_}" class="obj" style="width:{w}px;background:#fff;color:#05080D;border-radius:44px;padding:44px 54px 30px">'
            f'<div style="font:600 48px Geist;letter-spacing:-.03em;margin-bottom:22px">Vestido negro</div>{ls}</div>')


REELS["i-boutique"] = doc("Medidas de boutique", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">«¿Cuánto mide de largo?» <span style="color:#8FE0B4">Y tú empacando.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "cuánto mide de largo el vestido negro?", "in", 860, 56)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1180px"><div id="k0in" style="font:500 34px GeistMono;opacity:.8">9:40 pm · sin respuesta</div></div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:104px"><div id="t1in">Mide cada prenda <span style="color:#8FE0B4">una vez.</span></div></div>
<div id="r1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:760px">{ficha("r1in", [("Talla", "M"), ("Largo", "38 in"), ("Hombro a hombro", "18 in")])}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta <span style="color:#8FE0B4">con tu hoja.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:760px">{bub("d1in", "cuánto mide de largo el vestido negro?", "in", 860, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1040px">{bub("d2in", "Mide 38 in de largo. ¿Te lo aparto?", "out", 760, 60)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1420px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "9:40 pm")}{pill("p2", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con medidas inventadas</div>
{end_card("5 preguntas de boutique y qué contestar.", "Talla, color, medidas, envío y cambios.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0},{opacity:.8,duration:.3},0.8);
tl.to(["#hk","#b0in","#k0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#r1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},4.55);
tl.to(["#t1in","#r1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.1, 0.6), ("click-soft", 0.85, 0.6), ("whoosh-short", 3.9, 0.7), ("typing", 4.6, 0.3),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])

# ── J: comida y café (23-dic) ─────────────────────────────────────────────
REELS["j-comida"] = doc("Hora pico", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:104px"><div id="hk">Hora pico. <span style="color:#8FE0B4">Y nadie contesta.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "todavía hay birria?", "in", 640, 58)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1150px"><div id="k0in" style="font:500 34px GeistMono;opacity:.8">12:40 pm · sin respuesta</div></div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:104px"><div id="t1in">Cada uno <span style="color:#8FE0B4">ya quería comprar.</span></div></div>
<div id="r1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:860px">{bub("r1in", "ya no, gracias. pedí en otro lado", "in", 820, 58)}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta <span style="color:#8FE0B4">con tu menú.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:760px">{bub("d1in", "todavía hay birria?", "in", 640, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1000px">{bub("d2in", "Sí, quedan 6 órdenes, US$12 cada una. ¿Cuántas te guardo?", "out", 840, 56)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1420px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "12:40 pm")}{pill("p2", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con precios inventados</div>
{end_card("5 preguntas de comida y qué contestar.", "«¿Todavía hay?», precio, hora y «se acabó».", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0},{opacity:.8,duration:.3},0.8);
tl.to(["#hk","#b0in","#k0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#r1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},4.85);
tl.to(["#t1in","#r1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.1, 0.6), ("click-soft", 0.85, 0.6), ("whoosh-short", 3.9, 0.7), ("pop", 4.9, 0.6),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])

# ── K: creadores (24-dic) ─────────────────────────────────────────────────
def cmk(id_, rows):
    rs = "".join(f'<div class="cr"><div class="a" style="background:{c}"></div><div><b style="font-size:28px">{E(w)}</b><p style="font-size:36px">{E(t)}</p></div></div>' for w, t, c in rows)
    return f'<div id="{id_}" class="obj"><div class="cm"><div class="h" style="font-size:36px"><span id="kc">0</span> comentarios</div>{rs}</div></div>'


REELS["k-creadores"] = doc("Comenta RUTINA", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:104px"><div id="hk">300 comentarios. <span style="color:#8FE0B4">Y el link, uno por uno.</span></div></div>
<div id="c0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:130px;top:780px">{cmk("c0in", [("andrea.fit", "RUTINA", "#F3B38F"), ("mike_runs", "RUTINA 🙏", "#8FE0B4"), ("luis.m", "RUTINA porfa", "#F5D98F")])}</div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:104px"><div id="t1in">Quien comentó de noche <span style="color:#8FE0B4">ya se fue.</span></div></div>
<div id="q1" class="clip" data-start="4.4" data-duration="3.8" data-track-index="3" style="left:90px;top:900px"><div id="q1in" style="display:flex;flex-direction:column;align-items:flex-start;gap:22px">{pill("qa", "11:02 pm · comentó RUTINA")}{pill("qb", "9:15 am · le mandaste el link", "#F7E6DC", "#9A3D12")}</div></div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">Comenta la palabra. <span style="color:#8FE0B4">Le llega tu link.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:760px">{bub("d1in", "RUTINA", "in", 380, 58)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1000px">{bub("d2in", "¡Aquí está tu rutina de 20 minutos! tulink.com/rutina", "out", 840, 56)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1420px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "11:02 pm")}{pill("p2", "Link enviado", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con nombres inventados</div>
{end_card("Comenta una palabra, recibe tu link.", "Qué palabra elegir y qué decir en el DM.", 12.0)}
""", """
const kc={v:0};
tl.to(kc,{v:300,duration:3.2,ease:"power2.out",onUpdate:()=>{document.getElementById("kc").textContent=Math.round(kc.v);}},0.2);
tl.fromTo("#c0in",{y:80,opacity:0},{y:0,opacity:1,duration:.5,ease:"power3.out"},0.1);
tl.to(["#hk","#c0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#qa",{opacity:0,x:-40},{opacity:1,x:0,duration:.4,ease:"power3.out"},4.6);
tl.fromTo("#qb",{opacity:0,x:-40},{opacity:1,x:0,duration:.4,ease:"power3.out"},5.6);
tl.to(["#t1in","#q1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.15, 0.6), ("typing", 0.6, 0.3), ("whoosh-short", 3.9, 0.7), ("click-soft", 4.65, 0.6), ("pop", 5.65, 0.7),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])

# ── L: bazar y segunda mano (25-dic) ──────────────────────────────────────
REELS["l-bazar"] = doc("Sigue disponible", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">«¿Sigue disponible?» a las 10&nbsp;pm. <span style="color:#8FE0B4">Contestas a las&nbsp;9&nbsp;am.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "sigue disponible el ropero?", "in", 820, 58)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1150px"><div id="k0in" style="font:500 34px GeistMono;opacity:.8">10:24 pm · sin respuesta</div></div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:104px"><div id="t1in">Para entonces <span style="color:#8FE0B4">ya compró en otro lado.</span></div></div>
<div id="r1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:900px">{bub("r1in", "ya no, gracias. ya compré uno 😕", "in", 820, 58)}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta <span style="color:#8FE0B4">con tu hoja.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:760px">{bub("d1in", "sigue disponible el ropero?", "in", 860, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:230px;top:1030px">{bub("d2in", "¡Sí sigue! Está en $180. ¿Te lo aparto?", "out", 760, 58)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1440px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "10:24 pm")}{pill("p2", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con precios inventados</div>
{end_card("6 respuestas para «¿sigue disponible?».", "Qué contestar si vendes cosas usadas.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0},{opacity:.8,duration:.3},0.8);
tl.to(["#hk","#b0in","#k0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#r1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},4.85);
tl.to(["#t1in","#r1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.1, 0.6), ("click-soft", 0.85, 0.6), ("whoosh-short", 3.9, 0.7), ("pop", 4.9, 0.6),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])

# ── M: precio por DM (26-dic) ─────────────────────────────────────────────
REELS["m-precio"] = doc("Precio por DM", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">Le dijiste «te mando inbox». <span style="color:#8FE0B4">Y se te pasó.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "precio?", "in", 400, 58)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1120px"><div id="k0in" style="font:500 34px GeistMono;opacity:.8">11:08 pm · sin respuesta</div></div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:104px"><div id="t1in">Al otro día: <span style="color:#8FE0B4">ya no le interesa.</span></div></div>
<div id="r1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:900px">{bub("r1in", "ya no, gracias", "in", 560, 58)}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta <span style="color:#8FE0B4">con el precio de tu hoja.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:860px">{bub("d1in", "precio?", "in", 400, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:230px;top:1060px">{bub("d2in", "Está en $45, talla M. ¿Te la aparto?", "out", 760, 58)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1440px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "11:08 pm")}{pill("p2", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con precios inventados</div>
{end_card("6 respuestas para «¿precio?».", "Qué contestar por DM sin perder la venta.", 12.0)}
""", """
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0},{opacity:.8,duration:.3},0.8);
tl.to(["#hk","#b0in","#k0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#r1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},4.85);
tl.to(["#t1in","#r1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.1, 0.6), ("click-soft", 0.85, 0.6), ("whoosh-short", 3.9, 0.7), ("pop", 4.9, 0.6),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])


# ── N: preguntas que se repiten por DM (27-dic) ──────────────────────────
REELS["n-faq"] = doc("Preguntas que se repiten", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">Las mismas 8 preguntas. <span style="color:#8FE0B4">Todos los días.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:860px">{bub("b0in", "hacen envíos?", "in", 520, 56)}</div>
<div id="b1" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:330px;top:1040px">{bub("b1in", "dónde están?", "in", 500, 56)}</div>
<div id="b2" class="clip" data-start="0" data-duration="4.2" data-track-index="5" style="left:90px;top:1220px">{bub("b2in", "me lo apartas?", "in", 540, 56)}</div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:100px"><div id="t1in">Las respuestas guardadas <span style="color:#8FE0B4">igual las pegas tú.</span></div></div>
<div id="k1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:960px">{pill("k1in", "9:47 pm · 6 sin contestar")}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta <span style="color:#8FE0B4">solo, con tu hoja.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:840px">{bub("d1in", "hacen envíos?", "in", 520, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1040px">{bub("d2in", "¡Sí! A todo EE. UU. por $8. ¿A qué código postal?", "out", 840, 56)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1460px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "9:47 pm")}{pill("p2", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con precios inventados</div>
{end_card("8 preguntas y qué contestar.", "Envíos, horario, pagos y más, para copiar.", 12.0)}
""", """
tl.fromTo("#b0in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},0);
tl.fromTo("#b1in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},0.9);
tl.fromTo("#b2in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},1.8);
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.to(["#hk","#b0in","#b1in","#b2in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#k1in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.4,ease:"power3.out"},4.85);
tl.to(["#t1in","#k1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.05, 0.6), ("pop", 0.95, 0.6), ("pop", 1.85, 0.6), ("whoosh-short", 3.9, 0.7), ("click-soft", 4.9, 0.6),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])


# ── O: ¿y si el bot da un precio equivocado? (28-dic) ────────────────────
REELS["o-errores"] = doc("Precio equivocado", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:104px"><div id="hk">11 pm. Tu bot dice $25. <span style="color:#8FE0B4">Cuesta $45.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "cuánto la chamarra?", "in", 640, 56)}</div>
<div id="b1" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:430px;top:1090px">{bub("b1in", "Está en $25.", "out", 560, 56)}</div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:100px"><div id="t1in">neuri.bots revisa el precio <span style="color:#8FE0B4">contra tu hoja.</span></div></div>
<div id="k1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:960px"><div id="k1in" style="display:flex;gap:18px">{pill("p0", "Chamarra negra")}{pill("p00", "$45", "#8FE0B4", "#05080D")}</div></div>
<div id="k2" class="clip" data-start="5.4" data-duration="2.8" data-track-index="4" style="left:150px;top:1140px">{bub("k2in", "Está en $45. ¿Te la aparto?", "out", 800, 56)}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">Y lo que no sabe, <span style="color:#8FE0B4">te lo pasa a ti.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:840px">{bub("d1in", "llega mañana a Texas?", "in", 680, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1040px">{bub("d2in", "Le pregunto a la dueña y te escribe en un rato.", "out", 840, 56)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1460px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "11:02 pm")}{pill("p2", "Te la pasó", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con números inventados</div>
{end_card("Lo que debe hacer un asistente de DMs.", "Y 5 mensajes para probarlo antes de prenderlo.", 12.0)}
""", """
tl.fromTo("#b0in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},0);
tl.fromTo("#b1in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},1.1);
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.to(["#hk","#b0in","#b1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#k1in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.4,ease:"power3.out"},4.85);
tl.fromTo("#k2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},5.45);
tl.to(["#t1in","#k1in","#k2in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.05, 0.6), ("pop", 1.15, 0.6), ("whoosh-short", 3.9, 0.7), ("click-soft", 4.9, 0.6), ("pop", 5.5, 0.6),
      ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])


# ── P: contestar rápido (29-dic) ───────────────────────────────────────────
def vend(id_, who, t, bg="#fff", fg="#05080D", tag=""):
    return (f'<div id="{id_}" style="display:flex;justify-content:space-between;align-items:center;width:900px;background:{bg};color:{fg};'
            f'border-radius:36px;padding:34px 44px;margin-bottom:24px;font:600 52px Geist;letter-spacing:-.03em"><span>{who}</span>'
            f'<span style="font:500 36px GeistMono">{t}{tag}</span></div>')


REELS["p-rapido"] = doc("Contestar rápido", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:104px"><div id="hk">Mandó el mismo DM <span style="color:#8FE0B4">a 3 vendedores.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "hola, sigue disponible?", "in", 760, 58)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1150px"><div id="k0in" style="font:500 34px GeistMono;opacity:.8">10:24 pm · enviado 3 veces</div></div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:100px"><div id="t1in">El primero que contesta <span style="color:#8FE0B4">suele quedarse con la venta.</span></div></div>
<div id="v" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:900px">{vend("v1", "Vendedor 1", "10:25 pm", "#8FE0B4")}{vend("v2", "Vendedor 2", "11:40 pm")}{vend("v3", "Tú", "8:02 am")}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:100px"><div id="t2in">neuri.bots contesta en segundos, <span style="color:#8FE0B4">de día y de noche.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:840px">{bub("d1in", "hola, sigue disponible?", "in", 760, 56)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1060px">{bub("d2in", "¡Sí sigue! Son $40. Entrego en el centro o envío en 2 días. ¿Te lo aparto?", "out", 840, 54)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1385px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "10:24 pm")}{pill("p2", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con números inventados</div>
{end_card("¿Cuánto tardas en contestar un DM?", "Y 6 formas de contestar más rápido.", 12.0)}
""", """
tl.fromTo("#b0in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},0);
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0},{opacity:.8,duration:.3},0.8);
tl.to(["#hk","#b0in","#k0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#v1",{opacity:0,x:-60},{opacity:1,x:0,duration:.35,ease:"power3.out"},4.7);
tl.fromTo("#v2",{opacity:0,x:-60},{opacity:1,x:0,duration:.35,ease:"power3.out"},5.3);
tl.fromTo("#v3",{opacity:0,x:-60},{opacity:1,x:0,duration:.35,ease:"power3.out"},5.9);
tl.to(["#t1in","#v1","#v2","#v3"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.05, 0.6), ("click-soft", 0.85, 0.6), ("whoosh-short", 3.9, 0.7), ("click-soft", 4.75, 0.6), ("click-soft", 5.35, 0.6),
      ("click-soft", 5.95, 0.6), ("whoosh", 7.9, 0.6), ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])


# ── Q: clientes en inglés y en español (30-dic) ───────────────────────────
REELS["q-idiomas"] = doc("Clientes en inglés y en español", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">Te escriben en inglés <span style="color:#8FE0B4">y en español.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:820px">{bub("b0in", "¿Tienen tamales de elote hoy?", "in", 860, 54)}</div>
<div id="b1" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1060px">{bub("b1in", "Hi! Do you do catering for 30 people on Saturday?", "in", 900, 54)}</div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:100px"><div id="t1in">Y tú, con el traductor, <span style="color:#8FE0B4">veinte minutos.</span></div></div>
<div id="tr" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:90px;top:900px"><div id="trin" style="display:flex;flex-direction:column;gap:26px">{pill("p0", "traduciendo…", "#fff", "#56635C")}<div style="font:500 44px GeistMono;opacity:.85">8:47 pm → 9:07 pm</div></div></div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:96px"><div id="t2in">neuri.bots contesta a cada uno <span style="color:#8FE0B4">en su idioma.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:150px;top:820px">{bub("d1in", "¡Sí hay! ¿Te aparto una?", "out", 840, 54)}</div>
<div id="d2" class="clip" data-start="8.9" data-duration="3.1" data-track-index="4" style="left:150px;top:1020px">{bub("d2in", "Yes, we do! I'll pass your date to the owner for a quote.", "out", 840, 54)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1400px"><div id="d3in" style="display:flex;gap:18px">{pill("p1", "ES · EN")}{pill("p2", "Cotización → a ti", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación</div>
{end_card("Clientes en inglés y en español", "6 reglas para contestar en los dos idiomas.", 12.0)}
""", """
tl.fromTo("#b0in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},0);
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#b1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.9);
tl.to(["#hk","#b0in","#b1in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#trin",{opacity:0,x:-60},{opacity:1,x:0,duration:.4,ease:"power3.out"},4.7);
tl.fromTo("#p0",{opacity:1},{opacity:.45,duration:.5,yoyo:true,repeat:5,ease:"sine.inOut"},5.1);
tl.to(["#t1in","#trin"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},8.95);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.05, 0.6), ("pop", 0.95, 0.6), ("whoosh-short", 3.9, 0.7), ("typing", 4.8, 0.5), ("whoosh", 7.9, 0.6),
      ("pop", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])


# ── R: catálogo en una hoja (31-dic) ──────────────────────────────────────
REELS["r-hoja"] = doc("Tu catálogo en una hoja", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">«Precio por DM» <span style="color:#8FE0B4">en tu hoja.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "¿tienes el vestido azul en M y cuánto con envío?", "in", 860, 54)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1230px"><div id="k0in" style="display:flex;gap:18px">{pill("p0", "Vestido azul")}{pill("p00", "precio por DM", "#fff", "#9A3D12")}</div></div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:100px"><div id="t1in">La respuesta se queda <span style="color:#8FE0B4">para mañana.</span></div></div>
<div id="m1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:150px;top:860px">{bub("m1in", "¡Buenos días! Sí hay, ahorita te paso el precio.", "out", 840, 54)}</div>
<div id="m2" class="clip" data-start="4.5" data-duration="3.7" data-track-index="4" style="left:90px;top:1180px"><div id="m2in" style="display:flex;gap:18px">{pill("p1", "10:15 pm → 8:02 am")}</div></div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:92px"><div id="t2in">neuri.bots contesta con tu hoja <span style="color:#8FE0B4">y revisa cada precio.</span></div></div>
<div id="d1" class="clip" data-start="8.4" data-duration="3.6" data-track-index="3" style="left:90px;top:800px"><div id="d1in" style="display:flex;gap:18px">{pill("p2", "Vestido azul de flores")}{pill("p3", "$45", "#8FE0B4", "#05080D")}</div></div>
<div id="d2" class="clip" data-start="8.3" data-duration="3.7" data-track-index="4" style="left:150px;top:980px">{bub("d2in", "Sí hay en M. $45 + $8 de envío. ¿Te lo aparto?", "out", 840, 54)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1330px"><div id="d3in" style="display:flex;gap:18px">{pill("p4", "10:15 pm")}{pill("p5", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con números inventados</div>
{end_card("Tu catálogo en una hoja.", "Las 6 columnas que sí necesitas, en el Newsroom.", 12.0)}
""", """
tl.fromTo("#b0in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},0);
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},1.0);
tl.to(["#hk","#b0in","#k0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#m1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},5.0);
tl.fromTo("#m2in",{opacity:0,x:-60},{opacity:1,x:0,duration:.35,ease:"power3.out"},5.6);
tl.to(["#t1in","#m1in","#m2in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d1in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},8.45);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.35);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d1in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.05, 0.6), ("click-soft", 1.05, 0.6), ("whoosh-short", 3.9, 0.7), ("pop", 5.05, 0.7), ("click-soft", 5.65, 0.6),
      ("whoosh", 7.9, 0.6), ("click-soft", 8.5, 0.6), ("pop", 9.0, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])


# ── S: mensajes de tu página de Facebook (1-ene-2027) ─────────────────────
REELS["s-messenger"] = doc("Mensajes de tu página de Facebook", f"""
<div id="hook" class="clip hook" data-start="0" data-duration="4.2" data-track-index="2" style="top:390px;font-size:100px"><div id="hk">Te escribieron a tu página <span style="color:#8FE0B4">el martes.</span></div></div>
<div id="b0" class="clip" data-start="0" data-duration="4.2" data-track-index="3" style="left:90px;top:900px">{bub("b0in", "hola, sigue el ropero blanco? cuánto y dónde lo entregas?", "in", 880, 54)}</div>
<div id="k0" class="clip" data-start="0" data-duration="4.2" data-track-index="4" style="left:90px;top:1250px"><div id="k0in" style="display:flex;gap:18px">{pill("p0", "Messenger")}{pill("p00", "9:40 pm", "#fff", "#56635C")}</div></div>
<div id="t1" class="clip hook" data-start="4.2" data-duration="4.0" data-track-index="2" style="top:390px;font-size:100px"><div id="t1in">Lo viste <span style="color:#8FE0B4">el viernes.</span></div></div>
<div id="m1" class="clip" data-start="4.5" data-duration="3.7" data-track-index="3" style="left:150px;top:760px">{bub("m1in", "¡Hola! Perdón la tardanza, sí sigue.", "out", 840, 54)}</div>
<div id="m2" class="clip" data-start="4.5" data-duration="3.7" data-track-index="4" style="left:90px;top:1020px">{bub("m2in", "ah, ya compré uno, gracias", "in", 700, 54)}</div>
<div id="t2" class="clip hook" data-start="8.2" data-duration="3.8" data-track-index="2" style="top:390px;font-size:92px"><div id="t2in">neuri.bots contesta en segundos, <span style="color:#8FE0B4">con tu hoja.</span></div></div>
<div id="d2" class="clip" data-start="8.3" data-duration="3.7" data-track-index="4" style="left:150px;top:860px">{bub("d2in", "Sí sigue. Son $60 y la entrega en el centro es gratis. ¿Te lo aparto?", "out", 840, 54)}</div>
<div id="d3" class="clip" data-start="10.2" data-duration="1.8" data-track-index="5" style="left:90px;top:1330px"><div id="d3in" style="display:flex;gap:18px">{pill("p4", "9:40 pm")}{pill("p5", "Contestada", "#8FE0B4", "#05080D")}</div></div>
<div id="lab" class="clip cap" data-start="0" data-duration="12" data-track-index="10" style="bottom:300px;font-size:30px;opacity:.85">Ejemplo de conversación con números inventados</div>
{end_card("Mensajes de tu página de Facebook.", "6 respuestas para copiar, en el Newsroom.", 12.0)}
""", """
tl.fromTo("#b0in",{opacity:0,y:40},{opacity:1,y:0,duration:.3,ease:"power3.out"},0);
tl.fromTo("#hk",{scale:1},{scale:1.03,transformOrigin:"left center",duration:3.8,ease:"none"},0);
tl.fromTo("#k0in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},1.0);
tl.to(["#hk","#b0in","#k0in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},3.92);
tl.fromTo("#t1in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.25);
tl.fromTo("#m1in",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},4.9);
tl.fromTo("#m2in",{opacity:0,y:60},{opacity:1,y:0,duration:.4,ease:"power3.out"},6.0);
tl.to(["#t1in","#m1in","#m2in"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},7.92);
tl.fromTo("#t2in",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.25);
tl.fromTo("#d2in",{opacity:0,y:60},{opacity:1,y:0,duration:.4,ease:"power3.out"},8.6);
tl.fromTo("#d3in",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.35,ease:"power3.out"},10.25);
tl.to(["#t2in","#d2in","#d3in"],{opacity:0,y:-30,duration:.22,ease:"power2.in"},11.76);
tl.fromTo("#endin",{opacity:0,y:40},{opacity:1,y:0,duration:.5,ease:"power3.out"},12.02);
""", [("pop", 0.05, 0.6), ("click-soft", 1.05, 0.6), ("whoosh-short", 3.9, 0.7), ("pop", 4.95, 0.7), ("pop", 6.05, 0.6),
      ("whoosh", 7.9, 0.6), ("pop", 8.65, 0.8), ("click-soft", 10.3, 0.7), ("whoosh-short", 11.95, 0.6)])


solo = sys.argv[1:]
for name, h in REELS.items():
    if solo and name not in solo:
        continue
    p = OUT / name
    (p / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    (p / "assets" / "sfx").mkdir(exist_ok=True)
    for f in FONTS.glob("*.woff2"):
        shutil.copy(f, p / "assets" / "fonts" / f.name)
    for f in ["whoosh-short", "whoosh", "pop", "typing", "click-soft"]:
        shutil.copy(SFX / f"{f}.mp3", p / "assets" / "sfx" / f"{f}.mp3")
    shutil.copy(SC / "node_modules/gsap/dist/gsap.min.js", p / "assets" / "gsap.min.js")
    (p / "index.html").write_text(h, encoding="utf-8")
    for extra in ["hyperframes.json", "meta.json", "package.json"]:
        src = D.parent / "r1" / extra
        if src.exists() and not (p / extra).exists():
            shutil.copy(src, p / extra)
print("ok", list(REELS))
