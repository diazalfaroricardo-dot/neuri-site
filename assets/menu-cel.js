/* dz-1212 · Menú del celular en neuri.tech: abre la hoja, Esc / Cerrar / tocar fuera la cierran
   y el foco regresa al botón. Al elegir una liga, la hoja se cierra. */
(function () {
  var b = document.getElementById('mb'), s = document.getElementById('msheet'), x = document.getElementById('mx'), sc = document.getElementById('mscrim');
  if (!b || !s) return;
  var R = document.documentElement;
  function set(o) {
    R.classList.toggle('m-open', o); b.setAttribute('aria-expanded', o ? 'true' : 'false');
    s.setAttribute('aria-hidden', o ? 'false' : 'true'); if (o) s.removeAttribute('inert'); else s.setAttribute('inert', '');
    if (o) setTimeout(function () { x && x.focus(); }, 30); else b.focus({ preventScroll: true });
  }
  s.setAttribute('inert', '');
  b.addEventListener('click', function () { set(true); });
  x && x.addEventListener('click', function () { set(false); });
  sc && sc.addEventListener('click', function () { set(false); });
  s.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('a')) set(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && R.classList.contains('m-open')) set(false); });
  matchMedia('(min-width:761px)').addEventListener('change', function (m) { if (m.matches && R.classList.contains('m-open')) set(false); });
})();
