/*
 * Consentimiento + retargeting de neuri.tech (Meta Pixel).
 * APAGADO: con ENABLED=false no muestra banner ni carga nada. El sitio sigue igual que hoy
 * (solo PostHog anónimo, sin cookies). Ver docs/RETARGETING.md para encenderlo.
 *
 * Reglas:
 * - Nada de anuncios se carga hasta que la persona pulsa «Aceptar». «Rechazar» pesa lo mismo.
 * - Do Not Track / Global Privacy Control = rechazo automático, sin banner.
 * - La elección dura 12 meses (localStorage, solo para recordar la respuesta).
 * - Cualquier enlace con [data-consent-open] vuelve a abrir el banner (pie de página).
 * - Vista previa sin cargar el pixel: agrega ?consent_preview=1 a cualquier URL.
 */
(function () {
  var ENABLED = true;       // ← encender aquí (ver docs/RETARGETING.md)
  var PIXEL_ID = '1474893524215567';        // ← ID del dataset de Meta (Events Manager)
  var KEY = 'neuri_consent_v1';
  var MAX_AGE = 365 * 24 * 3600 * 1000;

  var w = window, d = document, l = location;
  var preview = /[?&]consent_preview=1/.test(l.search);
  if (!preview && (!ENABLED || !PIXEL_ID)) return;

  var optOut = navigator.doNotTrack === '1' || w.doNotTrack === '1' || navigator.globalPrivacyControl === true;
  var en = /^en/i.test(d.documentElement.lang || '') || /^\/en\//.test(l.pathname);
  var T = en ? {
    title: 'Can we show you Neuri ads later?',
    body: 'If you accept, we use Meta’s pixel to remember this visit and show you Neuri ads on Facebook and Instagram. Our anonymous analytics doesn’t depend on this.',
    yes: 'Accept', no: 'Decline', more: 'Privacy', href: '/en/legal/#site-h'
  } : {
    title: '¿Te podemos mostrar anuncios de Neuri después?',
    body: 'Si aceptas, usamos el pixel de Meta para recordar esta visita y mostrarte anuncios de Neuri en Facebook e Instagram. Nuestra analítica anónima no depende de esto.',
    yes: 'Aceptar', no: 'Rechazar', more: 'Privacidad', href: '/legal/#sitio-h'
  };

  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (v && (Date.now() - v.t) < MAX_AGE) return v.c;
    } catch (e) {}
    return null;
  }
  function save(c) { try { localStorage.setItem(KEY, JSON.stringify({ c: c, t: Date.now() })); } catch (e) {} }

  var loaded = false;
  function loadPixel() {
    if (loaded || !PIXEL_ID || preview) return;
    loaded = true;
    /* Snippet oficial de Meta Pixel */
    !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments) }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s) }(w, d, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
    w.fbq('consent', 'grant');
    w.fbq('init', PIXEL_ID);
    w.fbq('track', 'PageView');
  }
  // analytics.js llama esto en signup_submitted; sin consentimiento no hace nada.
  w.neuriAdsTrack = function (ev, props) {
    if (loaded && w.fbq) try { w.fbq('track', ev, props || {}); } catch (e) {}
  };

  var css = '' +
    '.nc-bar{position:fixed;z-index:9999;left:8px;right:8px;bottom:calc(8px + env(safe-area-inset-bottom,0px));max-width:1080px;margin:0 auto;box-sizing:border-box;' +
    'display:grid;gap:10px;background:var(--nc-bg);color:var(--nc-ink);border:1px solid var(--nc-line);border-radius:20px;' +
    'padding:12px 14px;box-shadow:0 18px 50px rgba(11,17,24,.14);font:400 13.5px/1.4 "Geist",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;' +
    'transform:translateY(16px);opacity:0;visibility:hidden;transition:transform .45s cubic-bezier(.2,.8,.2,1),opacity .45s,visibility 0s .45s}' +
    '.nc-bar.arriba{z-index:var(--nc-z,9999);bottom:auto;top:var(--nc-top);transform:translateY(-12px)}' +
    '.nc-bar.on{transform:none;opacity:1;visibility:visible;transition-delay:0s}' +
    // Mientras llenan el alta en celular, espera (Ricardo 18-dic): sin respuesta no se carga ningún anuncio.
    '@media (max-width:1023px){.nc-bar.on.espera{visibility:hidden;opacity:0;transform:translateY(16px)}}' +
    '@media (min-width:720px){.nc-bar{grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:24px;padding:10px 12px 10px 20px;left:16px;right:16px;bottom:16px}}' +
    '@media (prefers-reduced-motion:reduce){.nc-bar{transition:none}}' +
    '.nc-bar h2{display:flex;align-items:center;gap:9px;margin:0 0 3px;font-family:inherit;font-size:15px;line-height:1.25;font-weight:600;letter-spacing:-.02em;text-wrap:balance;color:var(--nc-ink)}' +
    '.nc-bar h2 i{flex:none;width:8px;height:8px;margin-left:4px;border-radius:50%;background:var(--nc-acc);box-shadow:0 0 0 4px var(--nc-glow)}' +
    '.nc-bar p{margin:0;color:var(--nc-text);font-size:13.5px;line-height:1.4;text-wrap:pretty}' +
    // A lo ancho, pregunta y texto corren juntos: dos renglones.
    '@media (min-width:720px){.nc-bar h2,.nc-bar p{display:inline}.nc-bar h2 i{display:inline-block;margin:0 12px 1px 4px}.nc-bar h2{margin-right:6px;font-size:14.5px}}' +
    '.nc-row{display:flex;gap:8px}' +
    '.nc-btn{flex:1 1 0;min-width:112px;min-height:44px;padding:0 18px;border-radius:999px;font-family:inherit;font-size:14.5px;line-height:1;font-weight:600;cursor:pointer;border:1.5px solid var(--nc-ink);transition:background .2s,color .2s,border-color .2s}' +
    '.nc-yes{background:var(--nc-ink);color:var(--nc-bg)}.nc-yes:hover{background:var(--nc-acc);border-color:var(--nc-acc);color:var(--nc-on-acc)}' +
    '.nc-no{background:transparent;color:var(--nc-ink)}.nc-no:hover{border-color:var(--nc-acc);color:var(--nc-acc)}' +
    '.nc-bar .nc-more{color:var(--nc-ink);text-decoration:underline;text-underline-offset:3px;padding:5px 0}' +
    '.nc-bar .nc-more:hover{color:var(--nc-acc)}' +
    '.nc-btn:focus-visible,.nc-more:focus-visible{outline:3px solid var(--nc-acc);outline-offset:2px;border-radius:999px}';

  // Paleta por producto (misma fuente que assets/brand.css).
  var P = {
    home:       ['#FFFFFF', '#0B1118', '#34404A', '#5B6670', '#E2E6EA', '#0B5E3A', '#FFFFFF'],
    bots:       ['#FFFFFF', '#05080D', '#3D4A44', '#56635C', '#E1E3DC', '#0B5E3A', '#FFFFFF'],
    bazar:      ['#FFFFFF', '#05080D', '#4E463E', '#5E554C', '#E6DBC9', '#B4441A', '#FFFFFF'],
    consulting: ['#FFFFFF', '#0A1A14', '#4B5B54', '#5E6B64', '#E4E1DA', '#1F7A52', '#FFFFFF'],
    marketing:  ['#FFFFFF', '#0B1118', '#34404A', '#5B6670', '#EADFD5', '#C2341D', '#FFFFFF']
  };
  function brand() {
    var b = d.documentElement.getAttribute('data-brand');
    if (P[b]) return b;
    var p = l.pathname.replace(/^\/en/, '');
    if (/^\/(bazar)/.test(p)) return 'bazar';
    if (/^\/(sigue-disponible|still-available|bots)/.test(p)) return 'bots';
    if (/^\/(consultoria|ai-consulting)/.test(p)) return 'consulting';
    if (/^\/marketing/.test(p)) return 'marketing';
    return 'home';
  }

  var bar, pie, piePad;
  // Dónde va: si debajo del menú hay un hueco libre, ahí (no tapa nada); si no, abajo.
  // (Arriba queda por debajo del menú, para no tapar lo que el menú despliega.) Abajo, el pie
  // gana ese alto mientras el aviso está abierto para que su último renglón se pueda leer.
  function colocar() {
    var lado = 'abajo', cab = d.querySelector('header'), r = cab && cab.getBoundingClientRect();
    bar.classList.remove('arriba');
    if (r && w.innerWidth >= 1024 && r.bottom > 0 && r.bottom < 120) {
      var t = r.bottom + 6, b = t + bar.offsetHeight + 4, x1 = bar.offsetLeft, x2 = x1 + bar.offsetWidth;
      var choca = [].some.call(d.body.querySelectorAll('h1,h2,h3,p,a,button,input,figure,img,li,span,svg'), function (e) {
        if (bar.contains(e) || cab.contains(e) || e.closest('[aria-hidden="true"],.skip')) return false;
        var q = e.getBoundingClientRect();
        return q.width > 1 && q.height > 1 && q.left < x2 && q.right > x1 && q.top < b && q.bottom > t;
      });
      if (!choca) { lado = 'arriba'; bar.style.setProperty('--nc-top', t + 'px'); bar.style.setProperty('--nc-z', (+getComputedStyle(cab).zIndex || 10000) - 1); bar.classList.add('arriba'); }
    }
    reservar(lado === 'abajo' ? bar.offsetHeight + 16 : 0);
  }
  function reservar(px) {
    if (!pie) {
      pie = [].slice.call(d.querySelectorAll('footer')).pop();
      if (!pie) return;
      piePad = parseFloat(getComputedStyle(pie).paddingBottom) || 0;
    }
    pie.style.paddingBottom = px ? piePad + px + 'px' : '';
  }
  function cerrar() { bar.classList.remove('on'); reservar(0); }
  // Solo el aviso que sale solo: quien lo abre desde el pie lo ve siempre. Termina al llegar al cierre del alta.
  function esperarAlta() {
    var z = d.getElementById('wiz'); if (!z || !w.IntersectionObserver) return;
    var dentro = false, pinta = function () { bar.classList.toggle('espera', dentro && !z.querySelector('.ar-fin')); };
    new IntersectionObserver(function (e) { dentro = e[e.length - 1].isIntersecting; pinta(); }).observe(z);
    if (w.MutationObserver) new MutationObserver(pinta).observe(z, { childList: true, subtree: true });
  }
  function show() {
    if (bar) { bar.classList.remove('espera'); colocar(); bar.classList.add('on'); return; }
    var c = P[brand()];
    var st = d.createElement('style'); st.textContent = css; d.head.appendChild(st);
    bar = d.createElement('section');
    bar.className = 'nc-bar';
    bar.setAttribute('role', 'dialog');
    bar.setAttribute('aria-labelledby', 'nc-t');
    bar.setAttribute('aria-describedby', 'nc-d');
    bar.style.cssText = '--nc-bg:' + c[0] + ';--nc-ink:' + c[1] + ';--nc-text:' + c[2] + ';--nc-muted:' + c[3] + ';--nc-line:' + c[4] + ';--nc-acc:' + c[5] + ';--nc-on-acc:' + c[6] + ';--nc-glow:' + c[5] + '33';
    bar.innerHTML = '<div><h2 id="nc-t"><i></i>' + T.title + '</h2><p id="nc-d">' + T.body +
      ' <a class="nc-more" href="' + T.href + '">' + T.more + '</a></p></div>' +
      '<div class="nc-row"><button type="button" class="nc-btn nc-no" data-c="no">' + T.no + '</button>' +
      '<button type="button" class="nc-btn nc-yes" data-c="yes">' + T.yes + '</button></div>';
    bar.addEventListener('click', function (e) {
      var b = e.target.closest('[data-c]'); if (!b) return;
      var c = b.getAttribute('data-c') === 'yes' ? 'granted' : 'denied';
      if (!preview) save(c);
      if (c === 'granted') loadPixel();
      else if (w.fbq) try { w.fbq('consent', 'revoke'); } catch (e2) {}
      cerrar();
    });
    d.body.appendChild(bar);
    colocar();
    w.addEventListener('resize', function () { if (bar.classList.contains('on')) colocar(); });
    requestAnimationFrame(function () { requestAnimationFrame(function () { bar.classList.add('on'); }); });
  }
  w.neuriConsent = { open: show };

  function start() {
    d.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('[data-consent-open]');
      if (a) { e.preventDefault(); show(); }
    });
    if (preview) { show(); return; }
    if (optOut) return;
    var c = read();
    if (c === 'granted') loadPixel();
    else if (c === null) setTimeout(function () { show(); esperarAlta(); }, 1200);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', start); else start();
})();
