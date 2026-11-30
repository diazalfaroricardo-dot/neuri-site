/* Vendedor de IA de neuri.tech: un globo en todas las páginas que platica con el visitante,
   le recomienda el producto que de verdad le sirve y le da el siguiente paso con su link.
   - Contesta Claude desde consulting.neuri.tech/api/vendedor con la hoja de productos de Neuri y
     sus tres principios: Autónomo, Honesto, Bajo tu mando. La conversación se guarda allá y
     Ricardo la ve en consulting.neuri.tech/panel/vendedor.
   - Aquí solo vive la vista: Shadow DOM (no choca con el CSS de cada página), hereda la letra de la
     página y toma el color del producto. Conversación en sessionStorage para seguirla entre páginas.
   - Analítica sin texto libre: vendedor_open {page} · vendedor_message {page, n} · vendedor_cta {host}.
   - Pregunta primero a /api/vendedor/estado: si la IA no contesta, el globo no aparece.
   - ?vendedor=0 lo oculta (capturas, pruebas). window.__NEURI_VENDEDOR_API cambia el servidor. */
(() => {
  try {
    if (window.__neuriVendedor) return;
    window.__neuriVendedor = true;
    const qs = new URLSearchParams(location.search);
    if (qs.get("vendedor") === "0") return;
    if (/bot|crawl|spider|slurp|lighthouse|facebookexternalhit/i.test(navigator.userAgent)) return;

    const API = window.__NEURI_VENDEDOR_API || "https://consulting.neuri.tech/api/vendedor";
    // N30: «escribiendo» = red neuronal de 3 capas (SVG + CSS, sin librerías); toma --a de cada app. El lector oye T.typing.
    const NN =
      '<svg class="nn" viewBox="0 0 44 26" aria-hidden="true" focusable="false"><path d="M4 13 16 4M4 13H16M4 13 16 22M16 4 28 7M16 4 28 19M16 13 28 7M16 13 28 19M16 22 28 7M16 22 28 19M28 7 40 13M28 19 40 13"/>' +
      [0, 1, 2].map((i) => `<circle class="p t${i}" r="1.4"/>`).join("") +
      '<circle class="n e" cx="4" cy="13" r="2.6"/><circle class="n k2" cx="16" cy="4" r="2.1"/><circle class="n k2" cx="16" cy="13" r="2.1"/><circle class="n k2" cx="16" cy="22" r="2.1"/><circle class="n k3" cx="28" cy="7" r="2.1"/><circle class="n k3" cx="28" cy="19" r="2.1"/><circle class="n e k4" cx="40" cy="13" r="2.6"/></svg>';
    // N31: el símbolo del agente (globo y encabezado) es la misma red, más firme y calmada en reposo.
    const SYM = NN.replace('class="nn"', 'class="nn sym"');
    // En consulting.neuri.tech las rutas son /precios, /ejemplo…: se presentan como /consultoria/… para
    // que el saludo, el color y la hoja de productos sean los de neuri.consulting.
    const sub = /^consulting\./.test(location.hostname) ? "/consultoria" : "";
    const path = sub + location.pathname.replace(/index\.html$/, "");
    const lang = (document.documentElement.lang || "es").slice(0, 2) === "en" ? "en" : "es";
    const es = lang === "es";
    let KEY = "neuri-vendedor";

    // Color y saludo por producto (cada página conserva su marca).
    const P = [
      {
        re: /^\/(en\/)?(sigue-disponible|still-available)/,
        th: "bots",
        es: "¡Hola! Soy el asistente de Neuri (una IA). ¿Te ayudo a ver si neuri.bots le sirve a tu negocio?",
        en: "Hi! I'm Neuri's assistant (an AI). Want help seeing if neuri.bots fits your business?",
        qes: ["¿Cuánto cuesta?", "¿Ya funciona con Instagram?", "Vendo en Marketplace"],
        qen: ["How much is it?", "Does it work with Instagram yet?", "I sell on Marketplace"],
      },
      {
        re: /^\/(en\/)?bazar/,
        th: "bazar",
        es: "¡Hola! Soy el asistente de Neuri (una IA). ¿Cuántos vendedores tiene tu bazar? Te digo qué plan te toca.",
        en: "Hi! I'm Neuri's assistant (an AI). How many vendors does your market have? I'll tell you which plan fits.",
        qes: ["Tengo unos 40 vendedores", "¿Cómo es la prueba gratis?", "Quiero ver una demo"],
        qen: ["I have about 40 vendors", "How does the free trial work?", "I'd like a demo"],
      },
      {
        re: /^\/(consultoria|en\/ai-consulting)/,
        th: "consult",
        es: "Hola, soy el asistente de neuri.consulting (una IA). Cuéntame qué hace tu empresa y te digo por dónde empezar con IA.",
        en: "Hi, I'm the neuri.consulting assistant (an AI). Tell me what your company does and I'll suggest where to start with AI.",
        qes: ["¿Qué incluye el diagnóstico?", "Queremos automatizar ventas", "¿Cuánto cuesta?"],
        qen: ["What's in the assessment?", "We want to automate sales", "How much is it?"],
      },
      {
        re: /^\/(en\/)?marketing/,
        th: "mkt",
        es: "¡Hola! Soy el asistente de Neuri (una IA). neuri.marketing arma los posts y reels del mes con tu estilo, y tú los apruebas desde el celular. El alta ya está abierta: ¿te cuento qué plan te queda?",
        en: "Hi! I'm Neuri's assistant (an AI). neuri.marketing drafts your month of posts and reels in your style, and you approve them from your phone. Sign-up is open: want help picking a plan?",
        qes: ["¿Cuánto cuesta?", "¿Publica sin que yo lo vea?", "Tengo una cafetería"],
        qen: ["How much is it?", "Does it post without my OK?", "I run a coffee shop"],
      },
    ];
    const home = {
      th: "home",
      es: "¡Hola! Soy el asistente de Neuri (una IA). Cuéntame qué negocio tienes y te digo qué te sirve, sin rodeos.",
      en: "Hi! I'm Neuri's assistant (an AI). Tell me about your business and I'll tell you what fits, straight up.",
      qes: ["Vendo por Instagram", "Tengo un bazar", "Quiero usar IA en mi empresa"],
      qen: ["I sell on Instagram", "I run a flea market", "I want AI in my company"],
    };
    const prod = P.find((p) => p.re.test(path)) || home;
    // Paleta de cada landing (mismos hex que sus :root). a = acento · ai = acento al pasar · on = texto sobre acento ·
    // bg = hoja · cv = fondo de la plática · ink/sub = texto · ln = líneas · tint = chips · dot = punto «en línea» ·
    // ttl = letra del título (consulting usa su serif).
    const TH = {
      home: { a: "#8FE0B4", ai: "#B5EDCD", on: "#05080D", bg: "#0B1118", cv: "#05080D", ab: "#111922", ink: "#E9EEF2", sub: "#9AA6B2", ln: "rgba(233,238,242,.12)", tint: "rgba(143,224,180,.12)", dot: "#8FE0B4", ring: "#F3B38F", pl: ["#05080D", "#B4441A", "#C2341D"] },
      bots: { a: "#0B5E3A", ai: "#084A2D", on: "#FFFFFF", bg: "#FFFFFF", cv: "#F6F4EE", ab: "#FFFFFF", ink: "#05080D", sub: "#56635C", ln: "#E1E3DC", tint: "#E3EFE7", dot: "#0B5E3A", ring: "#8FE0B4" },
      bazar: { a: "#B4441A", ai: "#8A3313", on: "#FFFFFF", bg: "#FFFFFF", cv: "#F7F1E8", ab: "#FFFFFF", ink: "#05080D", sub: "#5E554C", ln: "#E6DBC9", tint: "#F6E7DA", dot: "#B4441A", ring: "#F3B38F" },
      consult: { a: "#1F7A52", ai: "#145C3C", on: "#FFFFFF", bg: "#FFFFFF", cv: "#FBFAF7", ab: "#FFFFFF", ink: "#0A1A14", sub: "#4B5B54", ln: "#E4E1DA", tint: "#EAF3EE", dot: "#1F7A52", ring: "#8FE0B4", ttl: '"Instrument Serif",Georgia,serif' },
      mkt: { a: "#C2341D", ai: "#9E2914", on: "#FFFFFF", bg: "#FFFFFF", cv: "#FFF8F2", ab: "#FFFFFF", ink: "#0B1118", sub: "#5B6670", ln: "#F0E4DA", tint: "#F4ECE4", dot: "#C2341D", ring: "#FFC857" },
    };
    const C = TH[prod.th] || TH.home;
    // QA #27: una conversación por producto (la de Marketing no aparece dentro de neuri.bots).
    KEY = `neuri-vendedor:${prod.th || "home"}`;
    // Los «planetas» que giran alrededor de Neuri: un color por producto (menta, durazno, sol).
    const PL = ["#8FE0B4", "#F3B38F", "#FFC857"];
    const A = C.a;

    // Estado (sigue entre páginas en la misma pestaña).
    let st = { id: "", msgs: [], open: false };
    try {
      st = Object.assign(st, JSON.parse(sessionStorage.getItem(KEY) || "{}"));
    } catch (_) {}
    const save = () => {
      try {
        sessionStorage.setItem(KEY, JSON.stringify({ id: st.id, msgs: st.msgs.slice(-40), open: st.open, page: path }));
      } catch (_) {}
    };
    const newId = () => {
      const b = new Uint8Array(16);
      crypto.getRandomValues(b);
      return Array.from(b, (x) => x.toString(16).padStart(2, "0")).join("");
    };
    if (!st.id) st.id = newId();
    const track = (ev, props) => {
      try {
        window.posthog && window.posthog.capture && window.posthog.capture(ev, props);
      } catch (_) {}
    };

    const T = es
      ? {
          launch: "¿Te ayudo a elegir?",
          title: "Asistente de Neuri",
          sub: "IA · En línea · Solo info de Neuri",
          ph: "Escribe tu pregunta…",
          send: "Enviar",
          close: "Cerrar",
          open: "Abrir el asistente de ventas de Neuri",
          note: "Es una IA. No inventa precios: si no sabe algo, te pasa con el equipo de Neuri. No compartas datos de tarjeta.",
          err: "No pude conectarme. Escríbenos a hola@neuri.tech y te contestamos.",
          typing: "Escribiendo…",
          reset: "Empezar de nuevo",
        }
      : {
          launch: "Need help choosing?",
          title: "Neuri assistant",
          sub: "AI · Online · Neuri info only",
          ph: "Type your question…",
          send: "Send",
          close: "Close",
          open: "Open Neuri's sales assistant",
          note: "This is an AI. It won't make up prices: if it doesn't know, it hands you to the Neuri team. Don't share card details.",
          err: "I couldn't connect. Email hola@neuri.tech and we'll get back to you.",
          typing: "Typing…",
          reset: "Start over",
        };

    const host = document.createElement("div");
    host.id = "neuri-vendedor";
    host.style.cssText = "position:fixed;right:0;bottom:0;z-index:2147483000;width:0;height:0";
    const root = host.attachShadow({ mode: "open" });
    root.innerHTML = `<style>
:host{all:initial}
*{box-sizing:border-box;font-family:inherit;margin:0}
.w{--p1:${(C.pl || PL)[0]};--p2:${(C.pl || PL)[1]};--p3:${(C.pl || PL)[2]};--a:${C.a};--ai:${C.ai};--on:${C.on};--bg:${C.bg};--cv:${C.cv};--ab:${C.ab};--ink:${C.ink};--sub:${C.sub};--ln:${C.ln};--tint:${C.tint};--dot:${C.dot};--ring:${C.ring};--f:"Geist",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,system-ui,sans-serif;--mono:"Geist Mono",ui-monospace,SFMono-Regular,Menlo,monospace;--ttl:${C.ttl || "var(--f)"};font-family:var(--f);color:var(--ink);-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}
.l{position:fixed;right:16px;bottom:calc(16px + var(--nv-lift,0px));display:flex;align-items:center;gap:10px;height:52px;padding:0 20px 0 7px;border:0;border-radius:999px;background:var(--a);color:var(--on);font:600 15px/1 var(--f);letter-spacing:-.015em;box-shadow:0 18px 40px -14px color-mix(in srgb,var(--a) 70%,#000),0 2px 6px rgba(5,8,13,.16),inset 0 1px 0 rgba(255,255,255,.18);cursor:pointer;transition:transform .25s cubic-bezier(.22,1,.36,1),box-shadow .25s ease,bottom .2s ease,background .2s ease,opacity .18s ease,visibility .18s}
.l:hover{transform:translateY(-2px);background:var(--ai)}
.l:focus-visible,.x:focus-visible,.s:focus-visible,.q:focus-visible,.c:focus-visible,.r:focus-visible{outline:3px solid var(--ring);outline-offset:2px}
.l .av{width:38px;height:38px;border-radius:50%;background:color-mix(in srgb,var(--on) 14%,transparent);display:grid;place-items:center;flex:none;position:relative}
.av svg{display:block}
.l .av::after{content:"";position:absolute;inset:-3px;border-radius:50%;border:2px solid var(--ring);opacity:0;animation:pulse 2.8s cubic-bezier(.22,1,.36,1) 1.2s 3}
@keyframes pulse{0%{opacity:.7;transform:scale(.85)}100%{opacity:0;transform:scale(1.35)}}
.l.mini{padding:0;width:52px;justify-content:center}
.l.mini .tx{display:none}
.l.mini .av{background:transparent}
.l[hidden]{display:none}
.l.wait,.l.tapa{opacity:0;visibility:hidden;pointer-events:none;transform:translateY(8px)}
.l.sube{transition-property:transform,box-shadow,background,opacity,visibility}
/* bots-globo-tapa-cta-1129: se esconde al instante (sin desvanecerse encima de un botón); al volver sí aparece con transición */
.l.wait,.l.tapa{transition-duration:0s}
.p{position:fixed;right:16px;bottom:16px;width:min(392px,calc(100vw - 32px));height:min(600px,calc(100dvh - 32px));display:flex;flex-direction:column;background:var(--bg);color:var(--ink);border-radius:24px;overflow:hidden;box-shadow:0 40px 90px -30px rgba(5,8,13,.5),0 12px 28px -16px rgba(5,8,13,.22),0 0 0 1px var(--ln);transform-origin:bottom right;animation:in .32s cubic-bezier(.22,1,.36,1)}
.p[hidden]{display:none}
@keyframes in{from{opacity:0;transform:translateY(14px) scale(.97)}to{opacity:1;transform:none}}
@keyframes up{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@keyframes fire{0%,100%{opacity:.35;transform:scale(.8)}30%{opacity:1;transform:scale(1.25)}}
@keyframes t0{0%{transform:translate(4px,13px);opacity:0}15%,85%{opacity:1}33%{transform:translate(16px,13px)}66%{transform:translate(28px,19px)}100%{transform:translate(40px,13px);opacity:0}}@keyframes t1{0%{transform:translate(4px,13px);opacity:0}15%,85%{opacity:1}33%{transform:translate(16px,4px)}66%{transform:translate(28px,7px)}100%{transform:translate(40px,13px);opacity:0}}@keyframes t2{0%{transform:translate(4px,13px);opacity:0}15%,85%{opacity:1}33%{transform:translate(16px,22px)}66%{transform:translate(28px,19px)}100%{transform:translate(40px,13px);opacity:0}}
@media (prefers-reduced-motion:reduce){.p,.b,.c,.qs{animation:none}.l{transition:none}.l .av::after{animation:none}}
@media (max-width:480px){.p{right:0;bottom:0;width:100vw;height:100dvh;border-radius:0}}
.h{display:flex;align-items:center;gap:12px;padding:14px 10px 14px 16px;background:var(--bg);color:var(--ink);border-bottom:1px solid var(--ln)}
.h .av{width:40px;height:40px;border-radius:50%;background:var(--a);color:var(--on);display:grid;place-items:center;flex:none;position:relative}
.h .av em{position:absolute;right:-2px;bottom:-2px;width:11px;height:11px;border-radius:50%;background:#8FE0B4;border:2px solid var(--bg)}
.h b{display:block;font:600 16px/1.15 var(--ttl);letter-spacing:-.02em}
.h b.sf{font:400 21px/1.05 var(--ttl);letter-spacing:-.01em}
.h small{display:flex;align-items:center;gap:6px;font:500 10.5px/1.3 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--sub);margin-top:4px}
.h .sp{flex:1;min-width:0}
.x{width:44px;height:44px;border:0;border-radius:14px;background:transparent;color:var(--sub);cursor:pointer;display:grid;place-items:center;transition:background .15s ease,color .15s ease}
.x:hover{background:var(--tint);color:var(--ink)}
.m{flex:1;overflow-y:auto;padding:20px 16px 10px;display:flex;flex-direction:column;gap:10px;background:var(--cv);overscroll-behavior:contain;scrollbar-width:thin}
.b{max-width:86%;padding:11px 14px;border-radius:18px;font:400 15px/1.5 var(--f);letter-spacing:-.005em;white-space:pre-wrap;overflow-wrap:anywhere;animation:up .28s cubic-bezier(.22,1,.36,1)}
.b.a{align-self:flex-start;background:var(--ab);color:var(--ink);box-shadow:0 0 0 1px var(--ln),0 1px 2px rgba(5,8,13,.04);border-bottom-left-radius:6px}
.b.u{align-self:flex-end;background:var(--a);color:var(--on);border-bottom-right-radius:6px}
.b.t{padding:9px 14px}
.nn{display:block;width:46px;height:26px;overflow:visible}
.nn path{fill:none;stroke:var(--a);stroke-opacity:.22}
.nn .n{fill:var(--a);transform-box:fill-box;transform-origin:center;animation:fire 1.5s cubic-bezier(.4,0,.2,1) infinite}
.nn .k2{animation-delay:.22s}.nn .k3{animation-delay:.44s}.nn .k4{animation-delay:.66s}
.nn .p{fill:var(--a);opacity:0}
.nn .t0{animation:t0 1.5s cubic-bezier(.4,0,.2,1) infinite}
.nn .t1{animation:t1 1.5s cubic-bezier(.4,0,.2,1) infinite}
.nn .t2{animation:t2 1.5s cubic-bezier(.4,0,.2,1) infinite}
.nn .t1{animation-delay:.5s}
.nn .t2{animation-delay:1s}
.sym{--a:var(--on);--d:3.2s;width:32px;height:19px}
.l.mini .sym{width:37px;height:22px}
.sym path{stroke-opacity:.42;stroke-width:1.15}
.sym .n{r:2.7px;animation:symfire var(--d) cubic-bezier(.4,0,.2,1) infinite}
.sym .e{r:3.3px}
.sym .k2{animation-delay:calc(var(--d)*.12)}
.sym .k3{animation-delay:calc(var(--d)*.24)}
.sym .k4{animation-delay:calc(var(--d)*.36)}
.sym .p{r:1.9px}
.sym .t0{fill:var(--p1);animation-duration:var(--d);animation-delay:0s}
.sym .t1{fill:var(--p2);animation-duration:var(--d);animation-delay:calc(var(--d)/3)}
.sym .t2{fill:var(--p3);animation-duration:var(--d);animation-delay:calc(var(--d)*2/3)}
@keyframes symfire{0%,100%{opacity:.62;transform:none}30%{opacity:1;transform:scale(1.2)}}
.l:hover .sym{--d:1.9s}
.w.busy .sym{--d:1.2s}
@media (prefers-reduced-motion:reduce){.nn .n,.nn .p{animation:none}}
.c{align-self:flex-start;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;margin:0 0 4px;border-radius:999px;background:var(--a);border:0;color:var(--on);font:600 14px/1 var(--f);letter-spacing:-.01em;text-decoration:none;box-shadow:0 8px 20px -10px color-mix(in srgb,var(--a) 80%,#000);animation:up .28s cubic-bezier(.22,1,.36,1);transition:background .15s ease,transform .15s ease}
.c:hover{background:var(--ai);transform:translateY(-1px)}
.qs{display:flex;flex-wrap:wrap;gap:8px;padding:4px 0 6px;animation:up .32s cubic-bezier(.22,1,.36,1)}
.q{min-height:44px;padding:0 15px;border-radius:999px;border:1px solid var(--ln);background:var(--ab);color:var(--ink);font:500 14px/1 var(--f);letter-spacing:-.01em;cursor:pointer;transition:background .15s ease,border-color .15s ease,color .15s ease}
.q:hover{background:var(--tint);border-color:var(--a);color:var(--ink)}
.f{display:flex;align-items:flex-end;gap:6px;margin:10px 12px 6px;padding:5px 5px 5px 6px;border:1px solid var(--ln);border-radius:20px;background:var(--ab);transition:border-color .15s ease,box-shadow .15s ease}
.f:focus-within{border-color:var(--a);box-shadow:0 0 0 4px var(--tint)}
.i{flex:1;min-width:0;min-height:44px;max-height:120px;padding:11px 10px;border:0;border-radius:14px;font:400 16px/1.35 var(--f);color:var(--ink);resize:none;background:transparent;outline:none}
.i::placeholder{color:var(--sub);opacity:.85}
.s{width:44px;height:44px;flex:none;border:0;border-radius:15px;background:var(--a);color:var(--on);cursor:pointer;display:grid;place-items:center;transition:background .15s ease,transform .15s ease}
.s:hover{background:var(--ai)}
.s:active{transform:scale(.94)}
.s:disabled{opacity:.4;cursor:default}
.n{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:0 16px 8px;background:var(--bg);font:400 11.5px/1.4 var(--f);color:var(--sub)}
.r{border:0;background:none;padding:0 2px;min-height:44px;color:var(--sub);font:500 11.5px/1 var(--f);text-decoration:underline;text-underline-offset:3px;cursor:pointer;white-space:nowrap}
.r:hover{color:var(--ink)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
</style>
<div class="w">
<button class="l" type="button" aria-label="${T.launch} ${T.open}"><span class="av" aria-hidden="true">${SYM}</span><span class="tx">${T.launch}</span></button>
<section class="p" role="dialog" aria-modal="false" aria-label="${T.title}" hidden>
<header class="h"><span class="av" aria-hidden="true">${SYM}</span><span class="sp"><b${C.ttl ? ' class="sf"' : ""}>${T.title}</b><small>${T.sub}</small></span>
<button class="x" type="button" aria-label="${T.close}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M4 4l10 10M14 4L4 14" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></header>
<div class="m" aria-live="polite"></div>
<form class="f"><label class="sr" for="nv-i">${T.ph}</label><textarea id="nv-i" class="i" rows="1" maxlength="1200" placeholder="${T.ph}"></textarea><input class="sr" id="nv-w" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="s" type="submit" aria-label="${T.send}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M3 9h11M10 4.5L14.5 9 10 13.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button></form>
<div class="n"><span>${T.note}</span><button class="r" type="button">${T.reset}</button></div>
</section></div>`;

    const $ = (s) => root.querySelector(s);
    const launch = $(".l"),
      panel = $("section.p"), // la red también trae circle.p
      list = $(".m"),
      form = $(".f"),
      input = $(".i"),
      sendBtn = $(".s");

    const bubble = (role, text) => {
      const d = document.createElement("div");
      d.className = `b ${role === "user" ? "u" : "a"}`;
      d.textContent = text;
      list.appendChild(d);
      return d;
    };
    const ctaLink = (cta) => {
      if (!cta || !cta.url || !cta.texto) return;
      if (!/^(https:\/\/(neuri\.tech|consulting\.neuri\.tech|calendly\.com)\/|mailto:hola@neuri\.tech$)/.test(cta.url)) return;
      const a = document.createElement("a");
      a.className = "c";
      a.href = cta.url;
      a.textContent = `${cta.texto} →`;
      if (!/^https:\/\/neuri\.tech\//.test(cta.url) && !cta.url.startsWith("mailto:")) {
        a.target = "_blank";
        a.rel = "noopener";
      }
      a.addEventListener("click", () => {
        let h = "mail";
        try {
          h = new URL(cta.url).host || "mail";
        } catch (_) {}
        track("vendedor_cta", { host: h, page: path });
        st.open = false;
        save();
      });
      list.appendChild(a);
    };
    const quick = () => {
      const box = document.createElement("div");
      box.className = "qs";
      for (const q of es ? prod.qes : prod.qen) {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "q";
        b.textContent = q;
        b.addEventListener("click", () => {
          box.remove();
          ask(q);
        });
        box.appendChild(b);
      }
      list.appendChild(box);
    };
    const render = () => {
      list.textContent = "";
      bubble("assistant", es ? prod.es : prod.en);
      if (!st.msgs.length) quick();
      for (const m of st.msgs) {
        bubble(m.role, m.text);
        if (m.cta) ctaLink(m.cta);
      }
      list.scrollTop = list.scrollHeight;
    };

    let busy = false;
    const ask = async (text) => {
      text = (text || "").trim().slice(0, 1200);
      if (!text || busy) return;
      busy = true;
      root.querySelector(".w").classList.add("busy");
      sendBtn.disabled = true;
      root.querySelector(".qs")?.remove();
      st.msgs.push({ role: "user", text });
      save();
      bubble("user", text);
      const typing = bubble("assistant", "");
      typing.classList.add("t");
      typing.innerHTML = `${NN}<span class="sr">${T.typing}</span>`;
      list.scrollTop = list.scrollHeight;
      track("vendedor_message", { page: path, n: st.msgs.filter((m) => m.role === "user").length });
      let reply = { respuesta: T.err, cta: { texto: "hola@neuri.tech", url: "mailto:hola@neuri.tech" } };
      try {
        const ctl = new AbortController();
        const to = setTimeout(() => ctl.abort(), 35000);
        const r = await fetch(API, {
          method: "POST",
          headers: { "content-type": "application/json" },
          body: JSON.stringify({ id: st.id, lang, page: path, text, website: root.querySelector("#nv-w")?.value || undefined }),
          signal: ctl.signal,
        });
        clearTimeout(to);
        const j = await r.json();
        if (j && typeof j.respuesta === "string") reply = j;
      } catch (_) {}
      typing.remove();
      st.msgs.push({ role: "assistant", text: reply.respuesta, cta: reply.cta || null });
      save();
      bubble("assistant", reply.respuesta);
      ctaLink(reply.cta);
      list.scrollTop = list.scrollHeight;
      busy = false;
      root.querySelector(".w").classList.remove("busy");
      sendBtn.disabled = false;
      if (st.open && matchMedia("(hover:hover)").matches) input.focus();
    };

    const setOpen = (o, focus) => {
      st.open = o;
      save();
      panel.hidden = !o;
      launch.hidden = o;
      if (o) {
        render();
        if (focus !== false) setTimeout(() => input.focus(), 30);
      } else if (focus !== false) launch.focus();
    };
    launch.addEventListener("click", () => {
      track("vendedor_open", { page: path });
      setOpen(true);
    });
    $(".x").addEventListener("click", () => setOpen(false));
    $(".r").addEventListener("click", () => {
      st = { id: newId(), msgs: [], open: true };
      save();
      render();
      input.focus();
    });
    root.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && !panel.hidden) setOpen(false);
    });
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const v = input.value;
      input.value = "";
      input.style.height = "";
      ask(v);
    });
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey && !e.isComposing) {
        e.preventDefault();
        form.requestSubmit();
      }
    });
    input.addEventListener("input", () => {
      input.style.height = "";
      input.style.height = `${Math.min(input.scrollHeight, 120)}px`;
    });

    // Zona segura (premium-arreglo-tech-1126), la misma regla en todas las landings de neuri.tech:
    // 1) aparece hasta pasar el hero (a cualquier ancho), 2) sube por encima de cualquier barra fija de abajo
    // («Prueba gratis», «7-day free trial», .dock de bots…) y 3) se esconde mientras quedaría encima de
    // contenido: texto, enlaces, botones, deslizadores, los enlaces del pie, la demo (#demo) o lo marcado con data-globo-evita.
    const VW = () => document.documentElement.clientWidth || innerWidth;
    const fijo = (el) => {
      for (let e = el; e && e !== document.body && e !== document.documentElement; e = e.parentElement) {
        const p = getComputedStyle(e).position;
        if (p === "fixed" || p === "sticky") return e;
      }
      return null;
    };
    let liftAntes = 0;
    const lift = () => {
      let px = 0;
      const barras = new Set(document.querySelectorAll(".sticky, .cta-fijo, .dock"));
      // Cualquier otra barra fija pegada abajo (se busca por posición, no por clase).
      for (const x of [VW() - 40, VW() / 2, 24]) {
        for (const el of document.elementsFromPoint(x, innerHeight - 6)) {
          if (el === host) continue;
          const f = fijo(el);
          if (f) barras.add(f);
          break;
        }
      }
      for (const el of barras) {
        // bots-onboarding-1124: la barra «.dock» entra deslizándose (transform); se mide donde va a
        // quedar, no donde va, para que el globo suba con ella y nunca tape su botón al entrar.
        if (el.classList.contains("dock") && !el.classList.contains("show")) continue;
        const cs = getComputedStyle(el);
        if (cs.opacity === "0" || cs.display === "none" || cs.visibility === "hidden") continue;
        const r = el.getBoundingClientRect();
        if (r.height > innerHeight * 0.5) continue; // un fondo o panel a pantalla completa no es barra
        let dy = 0;
        try {
          if (cs.transform && cs.transform !== "none") dy = new DOMMatrixReadOnly(cs.transform).m42;
        } catch {}
        const top = r.top - dy;
        if (r.height && top < innerHeight && top + r.height > innerHeight - 140) px = Math.max(px, innerHeight - top + 4);
      }
      // bots-globo-tapa-cta-1129: al subir (entra una barra) el globo salta a su lugar sin la transición de
      // «bottom» (.2s), que a media subida pisaba el botón de la barra («Quiero mi asistente»); al bajar sí se anima.
      const nuevo = Math.round(px);
      if (nuevo > liftAntes) {
        launch.classList.add("sube");
        host.style.setProperty("--nv-lift", `${nuevo}px`);
        void launch.offsetHeight; // aplica el salto antes de devolver la transición
        launch.classList.remove("sube");
      } else host.style.setProperty("--nv-lift", `${nuevo}px`);
      liftAntes = nuevo;
      return px;
    };
    // ¿Dónde va a quedar el globo? (no donde va a media transición).
    const destino = (px) => {
      const w = launch.offsetWidth || 52,
        h = launch.offsetHeight || 52;
      const right = VW() - 16,
        bottom = innerHeight - 16 - px;
      return { left: right - w, right, top: bottom - h, bottom };
    };
    const CONT = 'a,button,input,select,textarea,label,summary,video,iframe,[role="slider"],[role="button"],[contenteditable],[data-globo-evita]';
    const choca = (a, b, m) => a.left - m < b.right && a.right + m > b.left && a.top - m < b.bottom && a.bottom + m > b.top;
    const pisa = (lr) => {
      const m = 8;
      // T60: con la demo (#demo) en pantalla el globo no tapa el teléfono de muestra.
      const d = document.getElementById("demo");
      const dr = d && d.getBoundingClientRect();
      if (dr && dr.top < innerHeight - 70 && dr.bottom > innerHeight - 70) return true;
      // 575: el botón principal de un asistente («Siguiente») y lo marcado con data-globo-evita.
      for (const s of document.querySelectorAll("#siguiente, [data-globo-evita]")) {
        if (s.offsetParent && choca(lr, s.getBoundingClientRect(), m)) return true;
      }
      // Se baja por el árbol solo por las ramas que cruzan el globo (por geometría, no por hit-test:
      // la historia de la portada usa pointer-events:none en tarjetas visibles).
      const area = VW() * innerHeight;
      const baja = (el, clip) => {
        for (const e of el.children) {
          if (e === host || e.tagName === "SCRIPT" || e.tagName === "STYLE") continue;
          const r = e.getBoundingClientRect();
          const cs = getComputedStyle(e);
          if (cs.display === "contents") {
            if (baja(e, clip)) return true;
            continue;
          }
          if (!r.width || !r.height || cs.visibility === "hidden" || cs.opacity === "0") continue;
          const vis = {
            left: Math.max(r.left, clip.left),
            right: Math.min(r.right, clip.right),
            top: Math.max(r.top, clip.top),
            bottom: Math.min(r.bottom, clip.bottom),
          };
          const corta = cs.overflow !== "visible" || cs.position === "fixed";
          if (corta && (vis.left >= vis.right || vis.top >= vis.bottom)) continue;
          if (!choca(lr, corta ? vis : r, m)) {
            // Un contenedor sin recorte puede tener hijos fuera de su caja: solo se salta si recorta.
            if (corta || !e.children.length) continue;
          } else {
            // Los íconos y adornos SVG (órbitas, redes) no cuentan; las maquetas de teléfono y recibos sí (caja con fondo).
            if (e.matches(CONT) || /^(IMG|VIDEO|IFRAME)$/.test(e.tagName)) return true;
            // Un canvas en el flujo es contenido (la planta de puestos de bazar); uno absoluto o fijo es fondo (redes, estrellas).
            if (e.tagName === "CANVAS") {
              if (cs.position === "static" || cs.position === "relative") return true;
              continue;
            }
            const bg = cs.backgroundColor;
            const fondo = bg && bg !== "transparent" && !/,\s*0\)$/.test(bg);
            if (r.width * r.height < area * 0.25 && (fondo || parseFloat(cs.borderTopWidth) > 0 || cs.boxShadow !== "none")) return true;
            for (const n of e.childNodes) {
              if (n.nodeType !== 3 || !n.data.trim()) continue;
              const rg = document.createRange();
              rg.selectNodeContents(n);
              for (const t of rg.getClientRects()) if (t.width && choca(lr, t, m)) return true;
            }
          }
          if (baja(e, corta ? vis : clip)) return true;
        }
        return false;
      };
      return baja(document.body, { left: 0, top: 0, right: VW(), bottom: innerHeight });
    };
    // El hero se deja limpio: el globo espera a que la persona baje (a cualquier ancho).
    // Una página corta (404, avisos) no tiene hero que proteger: ahí manda solo la regla de no pisar contenido.
    const enHero = () => document.documentElement.scrollHeight - innerHeight > innerHeight * 0.75 && scrollY < innerHeight * 0.75;
    let raf = 0,
      tras = 0,
      tras2 = 0;
    const place = () => {
      raf = 0;
      if (!launch.isConnected) return;
      const px = lift();
      // Con el foco del teclado encima, el globo se queda a la vista: nunca se esconde un control enfocado (teclado-oculto).
      const foco = root.activeElement === launch;
      launch.classList.toggle("wait", !st.open && enHero());
      let tapa = !st.open && !foco && !enHero() && pisa(destino(px));
      // En celular, si la etiqueta larga («¿Te ayudo a elegir?») no cabe sin pisar algo, queda como círculo.
      if (tapa && !launch.classList.contains("mini") && matchMedia("(max-width:480px)").matches) {
        launch.classList.add("mini");
        tapa = pisa(destino(px));
      }
      launch.classList.toggle("tapa", tapa);
    };
    const onMove = () => {
      if (!raf) raf = requestAnimationFrame(place);
      // Barras y tarjetas entran con transición: se vuelve a medir cuando ya terminaron.
      clearTimeout(tras);
      clearTimeout(tras2);
      tras = setTimeout(place, 450);
      tras2 = setTimeout(place, 1100);
    };
    addEventListener("scroll", onMove, { passive: true });
    addEventListener("resize", onMove);
    launch.addEventListener("focus", place);
    launch.addEventListener("blur", onMove);

    const mount = () => {
      document.body.appendChild(host);
      // T44 (B-N2/A10): en celular el globo empieza chico y no tapa el hero (p. ej. «Sin tarjeta · Sin contrato»).
      // dz-h-20261125-marketing-boton-flotante: en neuri.marketing aparece con su etiqueta corta, no como círculo mudo.
      if (matchMedia("(max-width:480px)").matches && !st.open && !(prod.th === "mkt" && !st.msgs.length)) launch.classList.add("mini");
      addEventListener("click", () => setTimeout(place, 60), { passive: true });
      if (st.msgs.length) launch.classList.add("mini");
      // QA #27: solo se reabre solo en la misma página y nunca a 480 px o menos (taparía el formulario).
      if (st.open && st.page === path && !matchMedia("(max-width:480px)").matches) setOpen(true, false);
      // Ya vio la página un rato sin abrirlo: el globo se hace pequeño para no estorbar.
      else {
        st.open = false;
        setTimeout(() => {
          launch.classList.add("mini");
          place();
        }, 25000);
      }
      place();
      // La demo y otras piezas se pintan tarde (T24): una segunda medición cuando ya están.
      setTimeout(place, 1200);
    };
    // Solo aparece si la IA contesta de verdad (si la llave falla, nadie ve un asistente roto).
    const start = () =>
      fetch(`${API}/estado`, { cache: "no-store" })
        .then((r) => r.json())
        .then((j) => {
          if (j && j.activo) mount();
        })
        .catch(() => {});
    if (document.body) start();
    else document.addEventListener("DOMContentLoaded", start);
  } catch (_) {}
})();
