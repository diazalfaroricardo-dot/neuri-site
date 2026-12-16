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
  // «Ver todas las preguntas» vive después de la lista, que se dibuja con script.
  function preg() {
    var p = d.querySelector('#preguntas>div');
    if (!p || p.querySelector('.mv-mas') || p.parentNode.classList.contains('todas')) return;
    var q = d.createElement('p'); q.className = 'mv mv-mas';
    q.innerHTML = '<button type="button" class="mv-abre" data-mv-abre="#preguntas" data-mv-clase="todas" data-mv-oculta>' + (en ? 'See all questions' : 'Ver todas las preguntas') + '</button>';
    p.appendChild(q);
  }
  preg();
  var caja = d.querySelector('#dc-b') || d.querySelector('#preguntas');
  if (caja && w.MutationObserver) new MutationObserver(preg).observe(caja, { childList: true, subtree: true });
})();
