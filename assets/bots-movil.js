// Portada corta en celular (bots-movil-super-clean-1216): encabezado que se esconde, secciones que se abren con un toque.
(function () {
  var w = window, d = document, h = d.querySelector('.hdr'), y = scrollY, en = d.documentElement.lang.slice(0, 2) === 'en';
  if (!h) return;
  addEventListener('scroll', function () {
    var n = scrollY;
    if (Math.abs(n - y) > 6) { h.classList.toggle('lejos', n > y && n > 160); y = n; }
    if (n > 240) d.body.classList.add('bajo');
  }, { passive: true });
  h.addEventListener('focusin', function () { h.classList.remove('lejos'); });
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-mv-abre]'); if (!b) return;
    var t = d.querySelector(b.getAttribute('data-mv-abre')); if (!t) return;
    var ya = t.classList.toggle(b.getAttribute('data-mv-clase') || 'abre');
    b.setAttribute('aria-expanded', ya);
    if (b.dataset.mvOculta !== undefined) b.parentNode.remove();
    dispatchEvent(new Event('resize'));
    if (ya && b.dataset.mvOculta === undefined) t.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
  });
  // Un link a una sección que en celular va cerrada (citas, comida, correos) la abre antes de llegar.
  var cel = matchMedia('(max-width:760px)');
  function destino(h, ir) {
    var t = cel.matches && /^#[\w-]+$/.test(h) && d.querySelector(h); if (!t) return;
    var c = t.closest('#dc-a') || t; if (c.offsetParent !== null || c.offsetHeight) return;
    c.classList.add('abre'); dispatchEvent(new Event('resize')); if (ir) t.scrollIntoView();
  }
  destino(location.hash, true);
  addEventListener('hashchange', function () { destino(location.hash, true); });
  d.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"]'); if (a) destino(a.getAttribute('href'));
    if (e.target.closest('[data-fix-mail]')) d.body.classList.add('otro');
  }, true);
  // El asistente de ventas se abre desde el menú: en celular el globo caía encima de los títulos.
  function globo() {
    var v = d.getElementById('neuri-vendedor'), r = v && v.shadowRoot, l = r && r.querySelector('.l'), hoja = d.querySelector('.sheet-in');
    if (!l || !hoja || hoja.querySelector('.mv-preg')) return !!l;
    var st = d.createElement('style'); st.textContent = '@media (max-width:760px){.l{display:none!important}}'; r.appendChild(st);
    var b = d.createElement('button'); b.type = 'button'; b.className = 'mv mv-preg';
    b.innerHTML = (en ? 'Ask Neuri a question' : 'Pregúntale a Neuri') + ' <span aria-hidden="true">→</span>';
    b.onclick = function () { var x = d.querySelector('.burger'); if (x && x.getAttribute('aria-expanded') === 'true') x.click(); l.click(); };
    hoja.insertBefore(b, hoja.querySelector('.kw')); return true;
  }
  if (!globo()) { var mo = new MutationObserver(function () { if (globo()) mo.disconnect(); }); mo.observe(d.body, { childList: true }); }
})();
