/* dz-h-20261201-bots-alta-premium · alta de neuri.bots (EN y ES). No toca la lógica de sd-alta.*.js:
   lee qué paso está visible y lo que la persona escribe. Sin JS el alta queda igual que antes. */
(function () {
  var wiz = document.getElementById('wiz'), form = document.getElementById('f'), head = document.getElementById('wizHead');
  if (!wiz || !form || !head) return;
  var EN = (document.documentElement.lang || '').slice(0, 2) === 'en';
  var RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var steps = [].slice.call(form.querySelectorAll('.paso'));
  var NAMES = EN ? ['About you', 'Your business', 'How you handle buyers', 'Your plan'] : ['Tus datos', 'Tu negocio', 'Cómo atiendes', 'Tu plan'];

  /* ---------- barra de 4 pasos con nombre ---------- */
  var ol = document.createElement('ol'); ol.className = 'ap-steps'; ol.setAttribute('aria-hidden', 'true');
  ol.innerHTML = NAMES.map(function (n) { return '<li><span><b>' + n + '</b></span></li>'; }).join('');
  head.appendChild(ol);
  var lis = [].slice.call(ol.children), cur = 0;
  function sync() {
    var n = 0; steps.forEach(function (s, i) { if (!s.hidden) n = i + 1; });
    if (!n || n === cur) return;
    lis.forEach(function (li, i) { li.classList.toggle('done', i < n - 1); li.classList.toggle('on', i === n - 1); });
    var s = steps[n - 1];
    if (cur && !RM) { s.classList.remove('ap-in', 'ap-back'); void s.offsetWidth; s.classList.add('ap-in'); if (n < cur) s.classList.add('ap-back'); }
    cur = n;
  }
  steps.forEach(function (s) { new MutationObserver(sync).observe(s, { attributes: true, attributeFilter: ['hidden'] }); });
  sync();

  /* ---------- columna izquierda: lo que tu asistente va a contestar ---------- */
  var col = wiz.parentNode && wiz.parentNode.firstElementChild;
  if (!col || col === wiz) return;
  var box = document.createElement('div'); box.className = 'ap-vista'; box.setAttribute('aria-hidden', 'true');
  box.innerHTML = '<canvas></canvas><div class="ap-tel"><header><span class="ap-av"></span><span><b class="ap-nom"></b><small><i></i>' + (EN ? 'Instagram · answering now' : 'Instagram · contestando ahora') + '</small></span></header>' +
    '<div class="ap-b ap-in-b"></div><div class="ap-b ap-out"></div><div class="ap-meta"></div></div>' +
    '<p class="ap-nota">' + (EN ? 'This is your assistant <em>as you type.</em> Sample reply; the real one uses your prices and your rules.' : 'Así va quedando tu asistente <em>mientras escribes.</em> Respuesta de ejemplo; la real usa tus precios y tus reglas.') + '</p>';
  col.appendChild(box);
  var $ = function (s) { return box.querySelector(s); };
  function val(n, max) { var e = form.elements[n]; return e && e.value ? String(e.value).trim().replace(/\s+/g, ' ').slice(0, max || 80) : ''; }
  function giro() { var g = form.querySelector('input[name=giro]:checked'); return g ? (g.nextElementSibling && g.nextElementSibling.textContent || '').trim() : ''; }
  function item() {
    var v = val('vendes', 60).split(/[,;·]| and | y /)[0].trim().replace(/[.!?]+$/, '');
    if (v && v.length <= 40) return v.toLowerCase();
    return EN ? 'white dresser' : 'ropero blanco';
  }
  function texts() {
    var neg = val('negocio', 40) || (EN ? 'Your business' : 'Tu negocio');
    var it = item(), ent = val('entrega', 70).replace(/[.]+$/, ''), hor = val('horario', 50).replace(/[.]+$/, '');
    var q = EN ? 'Hi! Is the ' + it + ' still available?' : '¡Hola! ¿Sigue disponible ' + (/^(el|la|los|las|un|una) /i.test(it) ? '' : 'el ') + it + '?';
    var a = EN ? 'Yes, it’s still available! ' : '¡Sí, sigue disponible! ';
    if (ent) a += (EN ? 'Pickup: ' : 'Entrega: ') + ent + '. ';
    if (hor) a += (EN ? 'We’re open ' : 'Abrimos ') + hor + '. ';
    a += EN ? 'Want me to hold it for you?' : '¿Te lo aparto?';
    return { neg: neg, q: q, a: a };
  }
  var last = '', tm;
  function render(now) {
    var t = texts();
    $('.ap-nom').textContent = t.neg; $('.ap-av').textContent = t.neg.charAt(0).toUpperCase();
    $('.ap-in-b').textContent = t.q;
    var key = t.q + '|' + t.a; if (key === last) return; last = key;
    var out = $('.ap-out'), meta = $('.ap-meta');
    clearTimeout(tm);
    if (now || RM) { out.className = 'ap-b ap-out'; out.textContent = t.a; meta.textContent = EN ? 'Answered · 2.1 s' : 'Contestada · 2.1 s'; return; }
    out.className = 'ap-b ap-out typing'; out.innerHTML = '<i></i><i></i><i></i>'; meta.textContent = '';
    tm = setTimeout(function () { out.className = 'ap-b ap-out ap-new'; out.textContent = t.a; meta.textContent = EN ? 'Answered · ' + (1.4 + Math.random()).toFixed(1) + ' s' : 'Contestada · ' + (1.4 + Math.random()).toFixed(1) + ' s'; }, 650);
  }
  var deb; form.addEventListener('input', function () { clearTimeout(deb); deb = setTimeout(render, 350); });
  form.addEventListener('change', function () { render(); });
  render(true);

  /* red de puntos que se asienta detrás del celular (misma familia que la landing) */
  var cv = $('canvas'), cx = cv.getContext && cv.getContext('2d'); if (!cx) return;
  var W, H, P = [], t0 = 0, vis = false, raf, dpr = Math.min(devicePixelRatio || 1, 2);
  function size() {
    var r = box.getBoundingClientRect(); W = r.width; H = r.height; if (!W) return;
    cv.width = W * dpr; cv.height = H * dpr; cx.setTransform(dpr, 0, 0, dpr, 0, 0); P = [];
    var n = Math.round(Math.min(70, W * H / 3800));
    for (var i = 0; i < n; i++) P.push({ hx: Math.random() * W, hy: Math.random() * H, x: W / 2 + (Math.random() - .5) * W * 1.6, y: H / 2 + (Math.random() - .5) * H * 1.6, r: 1 + Math.random() * 1.2, ph: Math.random() * 6.28, s: .2 + Math.random() * .4, acc: Math.random() < .08 });
  }
  function frame(now) {
    if (!t0) t0 = now; var t = (now - t0) / 1000, e = RM ? 1 : 1 - Math.pow(1 - Math.min(1, t / 2.2), 4);
    cx.clearRect(0, 0, W, H);
    for (var i = 0; i < P.length; i++) { var p = P[i]; p.cx = p.x + (p.hx + Math.sin(t * p.s + p.ph) * 8 - p.x) * e; p.cy = p.y + (p.hy + Math.cos(t * p.s * .8 + p.ph) * 7 - p.y) * e; }
    for (i = 0; i < P.length; i++) for (var j = i + 1; j < P.length; j++) { var a = P[i], b = P[j], dx = a.cx - b.cx, dy = a.cy - b.cy, d = dx * dx + dy * dy; if (d < 10000) { cx.strokeStyle = 'rgba(11,94,58,' + ((1 - Math.sqrt(d) / 100) * .16 * e).toFixed(3) + ')'; cx.beginPath(); cx.moveTo(a.cx, a.cy); cx.lineTo(b.cx, b.cy); cx.stroke(); } }
    for (i = 0; i < P.length; i++) { p = P[i]; cx.fillStyle = p.acc ? '#22A866' : '#0B5E3A'; cx.globalAlpha = (p.acc ? .9 : .34) * e; cx.beginPath(); cx.arc(p.cx, p.cy, p.acc ? 2.6 : p.r, 0, 6.283); cx.fill(); }
    cx.globalAlpha = 1;
    if (!RM && vis) raf = requestAnimationFrame(frame);
  }
  size();
  addEventListener('resize', function () { size(); if (RM) frame(performance.now()); });
  if (RM || !('IntersectionObserver' in window)) { frame(performance.now()); return; }
  new IntersectionObserver(function (es) { vis = es[0].isIntersecting; if (vis) { if (!W) size(); cancelAnimationFrame(raf); raf = requestAnimationFrame(frame); } }).observe(box);
})();
