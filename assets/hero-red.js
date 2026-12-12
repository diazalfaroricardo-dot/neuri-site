/* Hero: la red de puntos del cierre, en claro. Verde y terracota sobre papel #F6F4EE, detrás del titular.
   Mismo campo de flujo que hola.js (deriva lenta, el puntero aparta), sin formar palabra; hilos finos entre vecinos.
   prefers-reduced-motion: un cuadro quieto. Se pausa fuera de pantalla o con la pestaña oculta. */
(function () {
  var cv = document.getElementById('red'); if (!cv || !cv.getContext) return;
  var hero = cv.parentNode, day = document.getElementById('dia'), cx = cv.getContext('2d');
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var COL = ['11,94,58', '11,94,58', '31,122,82', '180,68,26', '180,68,26'];
  var N = 0, W = 0, H = 0, X, Y, VX, VY, C, S, A, t = 0, last = 0, vis = true, px = -1e4, py = -1e4, lw = -1;
  // dz-h-20261130-tech-red-sobre-texto: zona tranquila detrás del titular y el subtítulo. Ahí los puntos e hilos
  // bajan al 15 % y vuelven a su fuerza en 40 px; la red sigue viva alrededor y nada cruza las letras.
  var Z = [], PAD = 14, RAMP = 40, LOW = .15;
  function zones() {
    var c = cv.getBoundingClientRect(); Z = [];
    [].forEach.call(hero.querySelectorAll('h1, .sub p'), function (e) {
      var r = e.getBoundingClientRect(); if (!r.width) return;
      // el titular: solo hasta donde llega el texto de verdad (no el ancho de la caja)
      var rg = document.createRange(); rg.selectNodeContents(e); var rs = rg.getClientRects(), x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
      for (var i = 0; i < rs.length; i++) { x0 = Math.min(x0, rs[i].left); x1 = Math.max(x1, rs[i].right); y0 = Math.min(y0, rs[i].top); y1 = Math.max(y1, rs[i].bottom); }
      if (x1 < x0) { x0 = r.left; x1 = r.right; y0 = r.top; y1 = r.bottom; }
      Z.push([x0 - c.left - PAD, y0 - c.top - PAD, x1 - c.left + PAD, y1 - c.top + PAD]);
    });
  }
  function fade(x, y) {
    var m = 1;
    for (var i = 0; i < Z.length; i++) {
      var z = Z[i], dx = Math.max(z[0] - x, 0, x - z[2]), dy = Math.max(z[1] - y, 0, y - z[3]), d = Math.sqrt(dx * dx + dy * dy);
      if (d < RAMP) m = Math.min(m, LOW + (1 - LOW) * (d / RAMP));
    }
    return m;
  }
  function size() {
    var r = hero.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
    var top = 60, bottom = day ? day.getBoundingClientRect().top - r.top + 120 : r.height;
    W = Math.round(r.width); H = Math.round(Math.max(320, bottom + top));
    cv.style.height = H + 'px'; cv.width = W * dpr; cv.height = H * dpr; cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    N = Math.max(70, Math.min(300, Math.round(W * H / 4800)));
    X = new Float32Array(N); Y = new Float32Array(N); VX = new Float32Array(N); VY = new Float32Array(N); C = new Uint8Array(N); S = new Float32Array(N); A = new Float32Array(N);
    for (var i = 0; i < N; i++) { X[i] = Math.random() * W; Y[i] = Math.random() * H; C[i] = (Math.random() * COL.length) | 0; S[i] = 1.3 + Math.random() * .9; }
    zones(); if (reduce) draw();
  }
  function step(dt) {
    t += dt;
    for (var i = 0; i < N; i++) {
      var x = X[i], y = Y[i];
      var a = Math.sin(x * .0045 + t * .35) * 2.4 + Math.cos(y * .0052 - t * .28) * 2.4 + (i % 2 ? .6 : -.6);
      VX[i] += (Math.cos(a) * 18 - VX[i]) * Math.min(1, 1.6 * dt); VY[i] += (Math.sin(a) * 18 - VY[i]) * Math.min(1, 1.6 * dt);
      var qx = x - px, qy = y - py, q = qx * qx + qy * qy;
      if (q < 14400) { var f = (1 - q / 14400) * 900, dd = Math.sqrt(q) || 1; VX[i] += qx / dd * f * dt; VY[i] += qy / dd * f * dt; }
      x += VX[i] * dt; y += VY[i] * dt;
      if (x < -10) x = W + 10; else if (x > W + 10) x = -10; if (y < -10) y = H + 10; else if (y > H + 10) y = -10;
      X[i] = x; Y[i] = y;
    }
  }
  function draw() {
    cx.clearRect(0, 0, W, H);
    cx.lineWidth = .7;
    for (var a = 0; a < N; a++) A[a] = Z.length ? fade(X[a], Y[a]) : 1;
    for (var i = 0; i < N; i++) for (var j = i + 1; j < N; j++) {
      var dx = X[j] - X[i], dy = Y[j] - Y[i], q = dx * dx + dy * dy;
      if (q < 12100) {
        var f = Math.min(A[i], A[j]); if (f < 1 && Z.length) f = Math.min(f, fade((X[i] + X[j]) / 2, (Y[i] + Y[j]) / 2));
        cx.strokeStyle = 'rgba(11,94,58,' + ((1 - Math.sqrt(q) / 110) * .22 * f).toFixed(3) + ')'; cx.beginPath(); cx.moveTo(X[i], Y[i]); cx.lineTo(X[j], Y[j]); cx.stroke();
      }
    }
    for (var c = 0; c < COL.length; c++) {
      var al = c > 2 ? .55 : .6;
      cx.fillStyle = 'rgba(' + COL[c] + ',' + al + ')'; cx.beginPath();
      for (var k = 0; k < N; k++) if (C[k] === c && A[k] >= .999) { cx.moveTo(X[k] + S[k], Y[k]); cx.arc(X[k], Y[k], S[k], 0, 6.2832); }
      cx.fill();
      for (var k2 = 0; k2 < N; k2++) if (C[k2] === c && A[k2] < .999) { cx.fillStyle = 'rgba(' + COL[c] + ',' + (al * A[k2]).toFixed(3) + ')'; cx.beginPath(); cx.arc(X[k2], Y[k2], S[k2], 0, 6.2832); cx.fill(); }
    }
  }
  function loop(now) {
    requestAnimationFrame(loop);
    if (!vis || document.hidden) { last = now; return; }
    var dt = Math.min(.033, (now - (last || now)) / 1000); last = now; step(dt); draw();
  }
  function start() {
    lw = hero.getBoundingClientRect().width; size();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { zones(); if (reduce) draw(); });
    var rt; addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { var w = hero.getBoundingClientRect().width; if (Math.abs(w - lw) > 1) { lw = w; size(); } }, 200); });
    if (reduce) return;
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { vis = es[0].isIntersecting; }).observe(cv);
    hero.addEventListener('pointermove', function (e) { var r = cv.getBoundingClientRect(); px = e.clientX - r.left; py = e.clientY - r.top; });
    hero.addEventListener('pointerleave', function () { px = py = -1e4; });
    requestAnimationFrame(loop);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
