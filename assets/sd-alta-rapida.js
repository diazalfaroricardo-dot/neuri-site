// bots-alta-inmediata-1217: alta nueva de neuri.bots (ES/EN). El dueño ve a su asistente contestar antes de dar su
// contacto y su tarjeta. Se enseña solo si sd.neuri.tech/estado dice altaInmediata «on»; si no, queda la de 4 pasos.
// Las respuestas vienen de /alta/vista (el mismo catálogo con que se arma su asistente). Usa los globales de sd-alta.*.js.
(function () {
  var d = document, W = d.getElementById('wiz'), old = d.getElementById('f'), q = new URLSearchParams(location.search);
  // Quien termina un alta empezada o agrega otro negocio sigue en la forma de siempre.
  if (!W || !old || !window.fetch || altaId || q.get('otro') === '1') { var h0 = d.getElementById('ar-hero'), b0 = d.querySelector('#inicio .cta-row a.btn-m'); if (h0) h0.remove(); if (b0) b0.hidden = false; return; }
  var en = d.documentElement.lang === 'en', L = function (a, b) { return en ? b : a; };
  var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); };
  var ic = function (p) { return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + p + '"/></svg>'; };
  var G = [
    ['salon', L('Uñas y belleza', 'Nails and beauty'), 'M9 21V9a3 3 0 0 1 6 0v12M9 12h6M7 21h10'],
    ['barberia', L('Barbería', 'Barbershop'), 'M6 6a2 2 0 1 0 0 .1M6 18a2 2 0 1 0 0 .1M8 7l12 10M8 17L20 7'],
    ['jardineria', L('Jardinería', 'Landscaping'), 'M12 21v-9M12 12C12 7 8 5 4 5c0 5 3 7 8 7M12 14c0-4 3-6 8-6 0 4-3 6-8 6'],
    ['limpieza', L('Limpieza', 'Cleaning'), 'M10 3h4v6h-4zM8 9h8l2 12H6z'],
    ['taqueria', L('Comida', 'Food'), 'M4 12a8 8 0 0 1 16 0zM3 16h18M5 20h14'],
    ['boutique', L('Ropa', 'Clothing'), 'M8 4l4 2 4-2 5 4-3 3-2-1v10H8V10l-2 1-3-3z'],
    ['taller', L('Taller mecánico', 'Auto repair'), 'M14 6a4 4 0 0 0-5 5L3 17l4 4 6-6a4 4 0 0 0 5-5l-3 2-3-3z'],
    ['', L('Otro', 'Other'), 'M5 12h.1M12 12h.1M19 12h.1']
  ];
  var MAS = [['perfumeria', L('Perfumes', 'Perfume')], ['bienes_raices', L('Bienes raíces', 'Real estate')], ['fitness', L('Gimnasio', 'Gym')], ['otro', L('Ninguno de estos', 'None of these')]];
  var HR = [L('Lunes a viernes de 9 a 5', 'Monday to Friday, 9 to 5'), L('Martes a sábado de 10 a 6', 'Tuesday to Saturday, 10 to 6'), L('Todos los días de 9 a 7', 'Every day, 9 to 7')];
  var CH = [['WhatsApp', 'M4 20l1.5-4A8 8 0 1 1 9 19.2z'], ['Instagram', 'M8 4h8a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V8a4 4 0 0 1 4-4zM12 9a3 3 0 1 0 .1 0'], ['Facebook', 'M14 21v-8h3l1-4h-4V7c0-1 .5-2 2-2h2V2h-3c-3 0-5 2-5 5v2H7v4h3v8']];
  var s = { giro: '', mas: false, negocio: '', precio: '', vendes: '', sitio: '', horario: '', canal: 'WhatsApp', wa: '', mail: '', ok: false, previo: false, pl: null }, paso = 1, vista = null, turno = 0, wa = true, giroNuevo = false, conFoto = false, foto = null, corta = false, box;
  var FL = '<span class="ar-fl" aria-hidden="true">' + ic('M5 12h13M13 6.5l5.5 5.5-5.5 5.5') + '</span>', GIRO = '<span class="ar-fl" aria-hidden="true">' + ic('M12 4a8 8 0 1 1-8 8') + '</span>';
  var $ = function (i) { return d.getElementById('ar-' + i); };
  // bots-alta-corta-1219 (🔒 BOTS_ALTA_CORTA): giros en la portada, y asistente, canal y permisos en la misma pantalla.
  var junta = function () { return !!(corta && vista && vista.corta && vista.detalle && x); };
  var plan = function () { return old.querySelector('input[name=plan]:checked'); };
  var track = function (n, p) { if (window.nTrack) window.nTrack(n, p); };

  function marco(titulo, cuerpo, foco) {
    box.innerHTML = '<div class="ar-top">' + (paso > 1 ? '<button type="button" class="ar-back" id="ar-back" aria-label="' + L('Atrás', 'Back') + '">' + ic('M15 5l-7 7 7 7') + '</button>' : '') +
      '<b>' + (paso > 1 ? esc(s.negocio) : 'neuri.bots') + '</b><span class="ar-bar" role="img" aria-label="' + L('Paso ' + paso + ' de ' + (corta ? 2 : 3), 'Step ' + paso + ' of ' + (corta ? 2 : 3)) + '">' + (corta ? [1, 2] : [1, 2, 3]).map(function (i) { return '<i class="' + (i <= paso ? 'on' : '') + '"></i>'; }).join('') + '</span></div>' +
      '<h3 tabindex="-1">' + titulo + '</h3>' + cuerpo;
    if ($('back')) $('back').onclick = function () { if ((history.state || {}).ar === paso) history.back(); else ir(paso - 1, false, true); };
    if (foco) { box.querySelector('h3').focus({ preventScroll: true }); W.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' }); }
  }
  // bots-alta-directa-1219: el botón Atrás del teléfono regresa un paso; antes sacaba de la página y se perdía todo.
  function marca(n, nueva) { try { history[nueva ? 'pushState' : 'replaceState']({ ar: n }, ''); } catch (e) { /* sigue */ } }
  window.addEventListener('popstate', function (e) {
    var n = (e.state || {}).ar || 1;
    if (!box || n === paso && !box.querySelector('.ar-fin') || n > 1 && !vista) return;
    ir(n, false, true);
  });
  function ir(n, quieto, regreso) {
    if (n > paso && !regreso) marca(n, true);
    paso = n; turno++;
    [0, uno, dos, tres][n](!quieto);
    if (!quieto) track('signup_step', { step: n, giro: s.giro, product: 'bots', flujo: 'rapida' });
  }

  // bots-alta-inmediata-datos-demo-1217: el nombre y los productos que ya escribió en la demo (o que trae su link) llegan
  // aquí sin volver a escribirlos. Los productos se enseñan para que los revise antes de mandarlos.
  // Lo que el dueño ya cambió aquí no se pisa.
  var tomado = { negocio: '', vendes: '' };
  function deDemo() {
    var m = window.__nbDemo || {}, de = function (a, b, c) { return String(a || q.get(b) || q.get(c) || '').trim(); };
    if (s.negocio === tomado.negocio) s.negocio = tomado.negocio = de(m.name, 'negocio', 'business').slice(0, 80);
    if (s.vendes === tomado.vendes) s.vendes = tomado.vendes = de(m.prods, 'productos', 'products').slice(0, 160);
  }
  // bots-auditoria-1221: un solo precio, y su asistente ya contesta «¿cuánto cuesta?» con el suyo en la vista previa.
  var EJ = { cabello: L('Corte $35', 'Haircut $35'), salon: L('Gel $45', 'Gel manicure $45'), barberia: L('Corte $30', 'Haircut $30'), jardineria: L('Corte de pasto $50', 'Lawn mowing $50'), limpieza: L('Limpieza de casa $120', 'House cleaning $120'), taqueria: L('Orden de tacos $12', 'Taco plate $12'), boutique: L('Vestido $40', 'Dress $40'), taller: L('Cambio de aceite $60', 'Oil change $60'), perfumeria: L('Perfume $55', 'Perfume $55'), fitness: L('Mensualidad $40', 'Monthly pass $40') };
  var conPrecio = function () { return giroNuevo && s.giro !== 'bienes_raices'; };
  var ejemplo = function () { return EJ[s.giro] || L('Gel $45', 'Haircut $35'); };
  function precioDe(t) {
    var m = /^(.*?)[\s:,\-–]*\b(desde|from)?\s*(?:US)?\$?\s?(\d[\d,]*(?:\.\d{1,2})?)\s*(?:usd|d[oó]lares|dollars|dlls)?\.?$/i.exec(t.trim());
    var n = m && m[1].replace(/[\s:,\-–$]+$/, '').replace(/\s+(a|en|por|at|for|is|cuesta)$/i, '').trim();
    if (!n || !/[a-záéíóúñ]/i.test(n)) return null;
    var cita = /^(cabello|salon|barberia|jardineria|limpieza|taller)$/.test(s.giro), fin = cita ? L(' ¿Qué día te queda bien?', ' What day works for you?') : s.giro === 'taqueria' ? L(' ¿Para cuántas personas?', ' For how many people?') : /^(boutique|perfumeria)$/.test(s.giro) ? L(' ¿Te lo aparto?', ' Want me to hold it for you?') : '';
    var c = n.charAt(0).toUpperCase() + n.slice(1);
    return { q: c + L(': ¿cuánto cuesta?', ': how much is it?'), a: c + ': ' + (m[2] ? L('desde ', 'from ') : '') + '$' + m[3] + '.' + fin };
  }
  // Va primero y quita el «depende» de fábrica. El servidor dice cómo queda guardado; eso se enseña.
  function ponPrecio(v) {
    if (!x) return; x.mias = x.mias.filter(function (m) { return !m.precio; });
    if (s.precio.trim() && v.prueba) { var m = { id: 'm' + ++x.n, q: v.prueba.q, a: v.prueba.a, precio: true }; x.mias.unshift(m); x.act = m.id; }
  }
  function formaUno(solo) {
    return '<form id="ar-f1" novalidate><label for="ar-neg"' + (solo ? ' class="ar-sr"' : '') + '>' + L('¿Cómo se llama tu negocio?', "What's your business called?") + '</label><input class="ar-in" id="ar-neg" maxlength="80" autocomplete="organization" autocapitalize="words" enterkeyhint="next" value="' + esc(s.negocio) + '">' +
      (s.vendes ? '<label for="ar-ven">' + L('Lo que vendes', 'What you sell') + ' <span class="op">' + L('(lo tomamos de tu prueba)', '(from the demo you tried)') + '</span></label><input class="ar-in" id="ar-ven" maxlength="160" value="' + esc(s.vendes) + '">' : '') +
      (conPrecio() ? '<label for="ar-pre">' + L('Lo que más te piden y su precio', 'Your most requested item or service, and its price') + ' <span class="op">' + L('(opcional)', '(optional)') + '</span></label><input class="ar-in" id="ar-pre" maxlength="80" autocapitalize="sentences" enterkeyhint="next" placeholder="' + esc(ejemplo()) + '" value="' + esc(s.precio) + '">' : '') +
      '<label for="ar-sit">' + L('Tu página web', 'Your website') + ' <span class="op">' + L('(opcional, de ahí tomamos más datos)', '(optional, we pull more details from it)') + '</span></label><input class="ar-in" id="ar-sit" maxlength="300" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" value="' + esc(s.sitio) + '">' + (conFoto ? '<div class="ar-ft" id="ar-ft"></div><input type="file" accept="image/*" id="ar-fot" tabindex="-1" aria-hidden="true" hidden>' : '') +
      '<p class="ar-err" id="ar-e" role="alert" hidden></p><button class="ar-go" id="ar-go">' + L('Ver a mi asistente', 'See my assistant') + FL + '</button></form><p class="ar-n">' + L('Todavía no pedimos tarjeta', "We're not asking for a card yet") + '</p>';
  }
  function uno(foco) {
    var ya = corta && s.deHero && s.giro && G.filter(function (g) { return g[0] === s.giro; })[0];
    if (ya) marco(L('¿Cómo se llama tu negocio?', "What's your business called?"), '<div class="ar-ya">' + ic(ya[2]) + '<b>' + ya[1] + '</b><button type="button" id="ar-cg">' + L('Cambiar', 'Change') + '</button></div>' + formaUno(true), foco);
    else marco(L('¿Qué haces?', 'What do you do?'), '<p class="ar-p">' + L('Con esto tu asistente ya sabe qué te preguntan.', 'That tells your assistant what people ask you.') + '</p><div class="ar-gs" role="group" aria-label="' + L('Tipo de negocio', 'Type of business') + '">' +
      G.map(function (g) { return '<button type="button" class="ar-g" data-g="' + g[0] + '" aria-pressed="' + (g[0] ? g[0] === s.giro : s.mas) + '">' + ic(g[2]) + '<span>' + g[1] + '</span></button>'; }).join('') + '</div>' +
      '<div class="ar-qs" id="ar-mas" role="group" aria-label="' + L('Más tipos de negocio', 'More types of business') + '"' + (s.mas ? '' : ' hidden') + '>' + MAS.map(function (g) { return '<button type="button" class="ar-q" data-m="' + g[0] + '" aria-pressed="' + (g[0] === s.giro) + '">' + g[1] + '</button>'; }).join('') + '</div>' +
      formaUno(false), foco);
    if ($('cg')) $('cg').onclick = function () { s.deHero = false; uno(true); };
    var pinta = function () {
      box.querySelectorAll('[data-g]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.g ? b.dataset.g === s.giro : s.mas); });
      box.querySelectorAll('[data-m]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.m === s.giro); });
      if ($('pre')) $('pre').placeholder = ejemplo();
      if ($('mas')) $('mas').hidden = !s.mas;
    };
    box.querySelectorAll('[data-g]').forEach(function (b) { b.onclick = function () { s.mas = !b.dataset.g; s.giro = b.dataset.g; $('e').hidden = true; pinta(); }; });
    box.querySelectorAll('[data-m]').forEach(function (b) { b.onclick = function () { s.giro = b.dataset.m; $('e').hidden = true; pinta(); }; });
    $('neg').oninput = function () { s.negocio = this.value; this.removeAttribute('aria-invalid'); };
    if ($('ven')) $('ven').oninput = function () { s.vendes = this.value; };
    if ($('pre')) $('pre').oninput = function () { s.precio = this.value; this.removeAttribute('aria-invalid'); $('e').hidden = true; };
    $('sit').oninput = function () { s.sitio = this.value; };
    $('sit').onchange = function () { var u = this.value.trim(); if (giroNuevo && u.indexOf('.') > 0) leer(u); };
    if (conFoto) { pintaFoto(); $('fot').onchange = function () { var a = this.files && this.files[0]; this.value = ''; if (a) tomaFoto(a); }; }
    $('f1').onsubmit = function (e) {
      e.preventDefault(); s.negocio = s.negocio.trim();
      var falta = !s.giro ? L('Elige qué haces.', 'Pick what you do.') : !s.negocio ? L('Escribe el nombre de tu negocio.', 'Type your business name.') : '';
      if (falta) { $('e').textContent = falta; $('e').hidden = false; if (s.giro) { $('neg').setAttribute('aria-invalid', 'true'); $('neg').focus(); } else box.querySelector(s.mas ? '[data-m]' : '[data-g]').focus(); return; }
      if (!conPrecio()) s.precio = '';
      if (s.precio.trim() && !precioDe(s.precio)) { $('e').textContent = L('Escribe qué es y cuánto cuesta, por ejemplo: ', 'Type what it is and its price, for example: ') + ejemplo(); $('e').hidden = false; $('pre').setAttribute('aria-invalid', 'true'); $('pre').focus(); return; }
      prepara($('go'), function () { ir(2); });
    };
  }

  // bots-carrera-setup-1218 (BOTS_ALTA_FOTO; Ricardo 18-dic 13:32): una foto de su lista de precios, menú o letrero
  // llena la pantalla 2. Se achica aquí, el servidor la lee y la tira, y él corrige todo antes de seguir.
  var CAM = 'M4 8h3l2-3h6l2 3h3v11H4zM12 10a3.5 3.5 0 1 0 .1 0';
  function pintaFoto() {
    var z = $('ft'); if (!z) return; var e = foto ? foto.estado : '', r = foto && foto.r;
    var halla = r && r.ok ? [r.datos.hours && L('tu horario', 'your hours'), r.datos.pickup_address && L('tu dirección', 'your address'), r.datos.payment_methods && L('tus formas de pago', 'your payment options'), r.precios.length && (r.precios.length === 1 ? L('1 precio', '1 price') : r.precios.length + L(' precios', ' prices'))].filter(Boolean) : [];
    z.innerHTML = '<button type="button" class="ar-o ar-fb" id="ar-fb"' + (e === 'lee' ? ' disabled' : '') + '>' + ic(e === 'ok' ? 'M5 12.5l4.5 4.5L19 7.5' : CAM) + '<span>' + (e === 'lee' ? L('Leyendo tu foto…', 'Reading your photo…') : e === 'ok' ? L('Cambiar la foto', 'Change the photo') : L('O toma una foto', 'Or take a photo')) + '</span></button>' +
      '<p class="ar-fn" role="status">' + (e === 'ok' ? L('Encontramos ', 'We found ') + halla.join(', ') + L('. Lo revisas en el siguiente paso.', '. You review it in the next step.') : e === 'mal' ? L('No pudimos leerla. Prueba con más luz o sigue sin foto.', "We couldn't read it. Try with more light, or continue without it.") : L('De tu lista de precios, menú o letrero. La leemos y no la guardamos.', "Of your price list, menu or sign. We read it and don't keep it.")) + '</p>';
    $('fb').onclick = function () { $('fot').click(); };
  }
  function achica(a) {
    return new Promise(function (ok) {
      var u = URL.createObjectURL(a), i = new Image(), fin = function (b) { URL.revokeObjectURL(u); ok(b); };
      i.onload = function () { var k = Math.min(1, 1600 / Math.max(i.width, i.height)), c = d.createElement('canvas'); c.width = Math.round(i.width * k); c.height = Math.round(i.height * k); c.getContext('2d').drawImage(i, 0, 0, c.width, c.height); c.toBlob(function (b) { fin(b || a); }, 'image/jpeg', .85); };
      i.onerror = function () { fin(a); }; i.src = u;
    });
  }
  function tomaFoto(a) {
    var f = foto = { estado: 'lee', r: null }; pintaFoto();
    f.espera = achica(a).then(function (b) { return fetch(SD_ENDPOINT + '/alta/foto?idioma=' + (en ? 'en' : 'es'), { method: 'POST', headers: { 'content-type': 'application/octet-stream' }, body: b }); })
      .then(function (r) { return r.ok ? r.json() : { ok: false }; }).catch(function () { return { ok: false }; })
      .then(function (r) { f.r = r; f.estado = r.ok ? 'ok' : 'mal'; if (f === foto) pintaFoto(); track('alta_foto', { ok: !!r.ok, giro: s.giro, product: 'bots', flujo: 'rapida' }); });
  }
  // Lo de la foto manda sobre lo de su página: es lo más reciente que él eligió. Sus precios entran como preguntas suyas.
  function ponFoto() {
    if (x.foto === foto) return;
    x.mias = x.mias.filter(function (m) { return !m.foto; }); x.foto = foto;
    var r = foto && foto.r; if (!r || !r.ok) return;
    for (var k in r.datos) x.datos[k] = r.datos[k];
    r.precios.slice(0, TOPE - x.mias.length).forEach(function (p) { x.mias.push({ id: 'm' + ++x.n, q: p.q, a: p.a, foto: true }); });
    var suya = x.mias.filter(function (m) { return m.foto; })[0]; if (suya) x.act = suya.id;
    x.conf = {}; x.k = 0; x.sel = [];
  }

  // Trae lo que contestaría su asistente con los datos que ya dio.
  function pedir(boton, sigue) {
    var t = boton.innerHTML; boton.disabled = true; boton.innerHTML = L('Armando…', 'Setting up…') + (boton.className === 'ar-go' ? GIRO : '');
    fetch(SD_ENDPOINT + '/alta/vista', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(cuerpo(s.precio.trim() && x ? { prueba: precioDe(s.precio) } : {})) })
      .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
      .then(function (v) { vista = v; ponPrecio(v); sigue(); }, function () {
        boton.disabled = false; boton.innerHTML = t;
        var e = $('e'); e.textContent = L('No pudimos cargarlo. Revisa tu conexión y toca otra vez.', "We couldn't load it. Check your connection and tap again."); e.hidden = false;
      });
  }

  function platica(i) {
    var r = ++turno, x = vista.respuestas[i], c = $('chat');
    if (!x) { c.innerHTML = '<div class="ar-m b">' + L('Dime tu horario y te enseño cómo contesto.', "Tell me your hours and I'll show you how I reply.") + '</div>'; return; }
    c.innerHTML = '<div class="ar-m c">' + esc(x.q) + '</div><div class="ar-m b ar-ty" aria-hidden="true"><i></i><i></i><i></i></div>';
    setTimeout(function () { if (r !== turno || !$('chat')) return; c.innerHTML = '<div class="ar-m c">' + esc(x.q) + '</div><div class="ar-m b">' + esc(x.a) + '</div>'; }, 800);
  }
  // bots-alta-calidad-giro-1218: pantalla 2 editable (diseño aprobado por Ricardo 18-dic). Solo si /alta/vista trae
  // `detalle`. El servidor arma cada respuesta: lo que se ve aquí es lo que su asistente contesta. `x` es lo del dueño.
  var OK = 'M5 12.5l4.5 4.5L19 7.5', MA = 'M12 5v14M5 12h14', TOPE = 5, NOTAS = 10, PILA = [['hours', L('Horario', 'Hours'), 'M12 4a8 8 0 1 1 0 16 8 8 0 0 1 0-16zM12 8v4.5l3 2'], ['pickup_address', L('Dirección', 'Address'), 'M12 21c4-5 6-8 6-11a6 6 0 0 0-12 0c0 3 2 6 6 11zM12 8.5a1.7 1.7 0 1 0 .1 0'], ['payment_methods', L('Pagos', 'Payments'), 'M4 7h16v11H4zM4 11h16']];
  var x = null, pide = 0, sitios = {}, calma = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function nuevo() { return { giro: s.giro, sitio: '', host: '', datos: {}, zonas: [], notas: [], conf: {}, opc: {}, fq: {}, quita: {}, mias: [], n: 0, k: 0, sel: [], otra: false, act: '', ed: '', form: '' }; }
  function cuerpo(mas) {
    var b = { giro: s.giro, idioma: en ? 'en' : 'es', horario: s.horario };
    if (corta) b.plan = plan() ? plan().value : '';
    if (x) { b.datos = x.datos; b.conf = x.conf; }
    for (var k in mas) b[k] = mas[k];
    return b;
  }
  var manda = function (ruta, b) { return fetch(SD_ENDPOINT + ruta, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(b) }).then(function (r) { if (!r.ok) throw new Error(); return r.json(); }); };
  // Lee su página desde que termina de escribirla. Una vez por dirección; si falla, se sigue sin ella.
  function leer(u) { return sitios[u] = sitios[u] || manda('/alta/sitio', { sitio: u, idioma: en ? 'en' : 'es' }).catch(function () { return { ok: false }; }); }
  function prepara(boton, sigue) {
    if (!giroNuevo) return pedir(boton, sigue);
    if (!x || x.giro !== s.giro) { var antes = x; x = nuevo(); if (antes) { x.notas = antes.notas; if (s.pl) { x.mias = antes.mias; x.n = antes.n; x.datos = antes.datos; } } else if (s.pl) siembra(s.pl); }
    var u = s.sitio.trim();
    // Si la foto todavía se está leyendo, se espera un poco; si tarda de más, se sigue sin ella.
    if (foto && foto.estado === 'lee' && !foto.tarde) {
      var tx = boton.innerHTML, f = foto; boton.disabled = true; boton.innerHTML = L('Leyendo tu foto…', 'Reading your photo…') + GIRO;
      Promise.race([f.espera, new Promise(function (ok) { setTimeout(ok, 14000); })]).then(function () { f.tarde = true; boton.disabled = false; boton.innerHTML = tx; prepara(boton, sigue); });
      return;
    }
    if (u === x.sitio) { ponFoto(); return pedir(boton, sigue); }
    var t = boton.innerHTML; boton.disabled = true; boton.innerHTML = (u ? L('Leyendo tu página…', 'Reading your website…') : L('Armando…', 'Setting up…')) + GIRO;
    Promise.race([u ? leer(u) : { ok: false }, new Promise(function (ok) { setTimeout(function () { ok({ ok: false }); }, 7000); })]).then(function (r) {
      x.sitio = u; x.host = r.ok ? r.host : ''; x.datos = r.ok ? r.datos : {}; if (s.pl) for (var k in s.pl.datos) x.datos[k] = s.pl.datos[k]; x.zonas = r.ok ? r.zonas : []; x.conf = {}; x.k = 0; x.sel = []; x.foto = null; ponFoto();
      boton.innerHTML = t; pedir(boton, sigue);
    });
  }
  // bots-alta-desde-platica-1218: lo que platicó por WhatsApp llega puesto y se corrige igual que lo demás.
  function siembra(p) {
    x.notas = p.notas.slice(0, NOTAS); for (var k in p.datos) x.datos[k] = p.datos[k];
    x.mias = p.respuestas.slice(0, TOPE).map(function (r) { return { id: 'm' + ++x.n, q: r.q, a: r.a }; });
  }
  var CUANTO = /cu[aá]nto c|precio|how much|price/i;
  // Si ya dijo su precio o contestó esa pregunta, la de fábrica sobra.
  var sobra = function (r) { if (CUANTO.test(r.q) && x.mias.some(function (m) { return m.precio; })) return true; return !!s.pl && x.mias.some(function (m) { return m.q.toLowerCase() === r.q.toLowerCase() || (CUANTO.test(m.q) && CUANTO.test(r.q)); }); };
  var resps = function () { return (s.pl ? x.mias : x.mias.filter(function (m) { return m.precio; })).concat(vista.detalle.respuestas.filter(function (r) { return !x.quita[r.id] && !sobra(r); }).map(function (r) { var e = x.fq[r.id]; return e ? { id: r.id, q: e.q, a: e.a } : r; }), s.pl ? [] : x.mias.filter(function (m) { return !m.precio; })); };
  var actual = function () { var l = resps(); return l.filter(function (r) { return r.id === x.act; })[0] || l[0]; };
  // Vuelve a pedir la vista con lo que cambió. Si falla, deja todo como estaba.
  function cambia(hace, luego, mas) {
    var antes = JSON.stringify(x), r = ++pide; hace(); $('e').hidden = true;
    manda('/alta/vista', cuerpo(mas)).then(function (v) { if (r !== pide) return; vista = v; if ($('cf')) luego(v); }, function () {
      if (r !== pide) return; x = JSON.parse(antes); if (!$('cf')) return; todo(); aviso(L('No se guardó. Revisa tu conexión y toca otra vez.', "That didn't save. Check your connection and try again."));
    });
  }
  function aviso(t) { $('e').textContent = t; $('e').hidden = false; }
  function dice(r) { var a = esc(r.a); return r.marca ? a.replace(esc(r.marca), function (m) { return '<mark>' + m + '</mark>'; }) : a; }
  function habla(id, ya) {
    x.form = ''; x.act = id || ''; var p = actual(), r = ++turno, c = $('chat'); chips();
    if (!p) { c.innerHTML = '<div class="ar-m b">' + L('Agrega una pregunta y dime qué contesto.', 'Add a question and tell me how to reply.') + '</div>'; return; }
    x.act = p.id; chips(); var q = '<div class="ar-m c">' + esc(p.q) + '</div>';
    var fin = function () { if (r !== turno || !$('chat')) return; c.innerHTML = q + '<div class="ar-m b">' + dice(p) + '</div><button type="button" class="ar-lz" id="ar-lz">' + L('Editar respuesta', 'Edit reply') + '</button>'; $('lz').onclick = function () { editor(actual()); }; };
    if (ya || calma) return fin();
    c.innerHTML = q + '<div class="ar-m b ar-ty" aria-hidden="true"><i></i><i></i><i></i></div>'; setTimeout(fin, 700);
  }
  function chips() {
    var l = resps(), act = actual();
    $('pq').innerHTML = x.form ? '' : l.map(function (r, i) { return '<button type="button" class="ar-q" data-q="' + i + '" aria-pressed="' + (r === act || (act && r.id === act.id)) + '">' + esc(r.q) + '</button>'; }).join('') + (x.mias.length < TOPE && (!junta() || box.querySelector('.ar-aj[open]')) ? '<button type="button" class="ar-q ar-nv" id="ar-nva">' + ic(MA) + L('Agregar pregunta', 'Add a question') + '</button>' : '');
    $('pq').querySelectorAll('[data-q]').forEach(function (b) { b.onclick = function () { habla(l[+b.dataset.q].id); baja(); }; });
    if ($('nva')) $('nva').onclick = function () { editor(); };
  }
  function baja() { var y = $('chat').getBoundingClientRect(); if (y.top < 70 || y.bottom > innerHeight - 90) window.scrollTo({ top: scrollY + y.top - 90, behavior: calma ? 'auto' : 'smooth' }); }
  function editor(p) {
    turno++; x.form = p ? 'edita' : 'nueva'; chips();
    $('chat').innerHTML = '<form class="ar-ed" id="ar-fo" novalidate><label for="ar-fq">' + (p ? L('Pregunta', 'Question') : L('¿Qué te preguntan seguido?', 'What do people often ask you?')) + '</label><input class="ar-in" id="ar-fq" maxlength="90" value="' + (p ? esc(p.q) : '') + '"><label for="ar-fa">' + L('Tu respuesta', 'Your reply') + '</label><textarea class="ar-in" id="ar-fa" maxlength="200">' + (p ? esc(p.a) : '') + '</textarea><p class="ar-err" id="ar-fe" role="alert" hidden></p><div class="ar-ac"><button class="ar-q ar-ls">' + L('Guardar', 'Save') + '</button><button type="button" class="ar-no" id="ar-no">' + L('Cancelar', 'Cancel') + '</button>' + (p ? '<button type="button" class="ar-no del" id="ar-del">' + L('Quitar', 'Remove') + '</button>' : '') + '</div></form>';
    $(p ? 'fa' : 'fq').focus({ preventScroll: true }); baja();
    $('no').onclick = function () { habla(x.act, true); };
    if (p) $('del').onclick = function () { x.mias = x.mias.filter(function (m) { return m.id !== p.id; }); if (!/^m\d/.test(p.id)) { x.quita[p.id] = 1; delete x.fq[p.id]; } habla(''); };
    $('fo').oninput = function (e) { e.target.removeAttribute('aria-invalid'); $('fe').hidden = true; };
    $('fo').onsubmit = function (e) {
      e.preventDefault(); var q = $('fq').value.trim(), a = $('fa').value.trim(), b = this.querySelector('.ar-ls');
      var mal = function (t, el) { b.disabled = false; $('fe').textContent = t; $('fe').hidden = false; if (el) { el.setAttribute('aria-invalid', 'true'); el.focus(); } };
      if (!q) return mal(L('Escribe la pregunta.', 'Type the question.'), $('fq')); if (!a) return mal(L('Escribe qué debe contestar.', 'Type how it should reply.'), $('fa'));
      b.disabled = true; var f = this;
      // El servidor dice cómo queda guardada; eso es lo que se enseña.
      manda('/alta/vista', cuerpo({ prueba: { q: q, a: a } })).then(function (v) {
        if ($('fo') !== f) return; var g = v.prueba;
        if (!g) return mal(L('Esa respuesta no se puede guardar. Quita ligas y símbolos raros.', "That reply can't be saved. Remove links and unusual symbols."), $('fa'));
        if (resps().some(function (r) { return r.q.toLowerCase() === g.q.toLowerCase() && (!p || r.id !== p.id); })) return mal(L('Esa pregunta ya está en tu lista.', 'That question is already on your list.'), $('fq'));
        var m = p && x.mias.filter(function (r) { return r.id === p.id; })[0];
        if (m) { m.q = g.q; m.a = g.a; habla(p.id); } else if (p) { x.fq[p.id] = { q: g.q, a: g.a }; habla(p.id); } else { var n = { id: 'm' + ++x.n, q: g.q, a: g.a }; x.mias.push(n); habla(n.id); }
      }, function () { if ($('fo') === f) mal(L('No se guardó. Revisa tu conexión y toca otra vez.', "That didn't save. Check your connection and try again.")); });
    };
  }
  function leido() {
    var f = PILA.filter(function (p) { return x.datos[p[0]] || x.ed === p[0]; }).map(function (p) { return [p[0], p[2], x.datos[p[0]] || '', p[1]]; }).concat(x.notas.map(function (t, i) { return ['n' + i, OK, t, L('Dato', 'Detail')]; }));
    if (x.ed === 'nuevo') f.push(['nuevo', OK, '', L('Dato nuevo', 'New detail')]);
    $('ld').innerHTML = '<div class="ar-ld">' + (f.length ? '<ul aria-label="' + L('Datos de tu negocio', 'Your business details') + '">' + f.map(function (p) {
      return '<li>' + ic(p[1]) + (x.ed === p[0] ? '<input id="ar-ed" aria-label="' + p[3] + '" maxlength="150" value="' + esc(p[2]) + '"' + (p[0] === 'nuevo' ? ' placeholder="' + L('Hay estacionamiento atrás', 'Parking in the back') + '"' : '') + '><button type="button" id="ar-eo">' + L('Listo', 'Done') + '</button>' : '<span>' + esc(p[2]) + '</span><button type="button" data-ed="' + p[0] + '" aria-label="' + L('Corregir ', 'Edit ') + esc(p[3].toLowerCase() + ': ' + p[2]) + '">' + L('Corregir', 'Edit') + '</button>') + '</li>';
    }).join('') + '</ul>' : '') + (!x.ed && x.notas.length < NOTAS ? '<button type="button" class="ar-mas" id="ar-md">' + ic(MA) + L('Agregar un dato', 'Add a detail') + '</button>' : '') + '</div>';
    $('ld').querySelectorAll('[data-ed]').forEach(function (b) { b.onclick = function () { x.ed = b.dataset.ed; leido(); }; });
    if ($('md')) $('md').onclick = function () { x.ed = 'nuevo'; leido(); };
    if (!$('ed')) return; $('ed').focus(); $('eo').onclick = guarda; $('ed').onkeydown = function (e) { if (e.key === 'Enter') { e.preventDefault(); guarda(); } };
  }
  function guarda() {
    var v = $('ed').value.replace(/\s+/g, ' ').trim(), j = x.ed;
    if (j === 'nuevo') { if (v) x.notas.push(v); x.ed = ''; return leido(); }
    if (/^n\d/.test(j)) { var i = +j.slice(1); if (v) x.notas[i] = v; else x.notas.splice(i, 1); x.ed = ''; return leido(); }
    // Horario, dirección o pagos: el servidor los revisa, porque de ahí salen respuestas.
    var viejo = x.datos[j];
    cambia(function () { if (v) x.datos[j] = v; else delete x.datos[j]; x.ed = ''; if (j === 'hours') { delete x.fq.horario; delete x.quita.horario; } }, function (r) {
      if (v && !r.detalle.datos[j]) { x.datos[j] = viejo; x.ed = j; leido(); $('ed').value = v; return aviso(L('Escríbelo más corto y sin ligas.', 'Make it shorter, with no links.')); }
      if (v) x.datos[j] = r.detalle.datos[j]; leido(); var f = falta(); x.k = f; x.sel = []; tarjeta(); habla(j === 'hours' && v ? 'horario' : x.act);
    });
  }
  var falta = function () { var C = vista.detalle.confirma, i = 0; while (i < C.length && x.conf[C[i].id]) i++; return i; };
  function tarjeta() {
    var C = vista.detalle.confirma, c = C[x.k], z = $('cf');
    if (!c) {
      z.innerHTML = '<div class="ar-cf"><div class="ar-he" role="status">' + ic(OK) + '<b>' + L('Tu asistente ya contesta con tus datos', 'Your assistant now replies with your details') + '</b></div><ul class="ar-re">' + C.map(function (p, i) { return '<li><span>' + esc(p.n) + ': <b>' + esc(x.conf[p.id].join(', ')) + '</b></span><button type="button" data-re="' + i + '" aria-label="' + L('Cambiar: ', 'Change: ') + esc(p.t) + '">' + L('Cambiar', 'Change') + '</button></li>'; }).join('') + '</ul></div>';
      z.querySelectorAll('[data-re]').forEach(function (b) { b.onclick = function () { x.k = +b.dataset.re; x.sel = x.conf[C[x.k].id].slice(); tarjeta(); }; });
      return;
    }
    var o = c.o.concat(c.id === 'zonas' ? x.zonas : [], x.opc[c.id] || []), abre = x.otra || !o.length;
    z.innerHTML = '<div class="ar-cf"><div class="ar-fi"><b id="ar-cq">' + esc(c.t) + '</b><small>' + (x.k + 1) + L(' de ', ' of ') + C.length + '</small></div><div class="ar-qs" role="group" aria-labelledby="ar-cq">' +
      o.map(function (t, i) { return '<button type="button" class="ar-q" data-o="' + i + '"' + (c.multi || x.conf[c.id] ? ' aria-pressed="' + (x.sel.indexOf(t) >= 0) + '"' : '') + '>' + esc(t) + '</button>'; }).join('') +
      (abre ? '' : '<button type="button" class="ar-q ar-nv" id="ar-ot">' + ic(MA) + L('Otra', 'Other') + '</button>') + (c.multi && o.length ? '<button type="button" class="ar-q ar-ls" id="ar-li"' + (x.sel.length ? '' : ' disabled') + '>' + L('Listo', 'Done') + '</button>' : '') + '</div>' +
      (abre ? '<form class="ar-es" id="ar-fp" novalidate><label for="ar-op">' + (c.multi ? L('Escríbela; separa varias con comas', 'Type it; separate several with commas') : L('Escríbela', 'Type it')) + '</label><div><input class="ar-in" id="ar-op" maxlength="' + (c.multi ? 120 : 80) + '"><button class="ar-q ar-ls">' + L('Agregar', 'Add') + '</button></div></form>' : '') + '</div>';
    z.querySelectorAll('[data-o]').forEach(function (b) { b.onclick = function () { var t = o[+b.dataset.o], i = x.sel.indexOf(t); if (!c.multi) return confirma(c, [t]); if (i < 0) x.sel.push(t); else x.sel.splice(i, 1); b.setAttribute('aria-pressed', i < 0); $('li').disabled = !x.sel.length; }; });
    if ($('ot')) $('ot').onclick = function () { x.otra = true; tarjeta(); $('op').focus(); };
    if ($('li')) $('li').onclick = function () { confirma(c, x.sel.slice()); };
    if ($('fp')) $('fp').onsubmit = function (e) {
      e.preventDefault(); var l = $('op').value.split(c.multi ? ',' : '\n').map(function (t) { t = t.replace(/[<>{}|]/g, ' ').replace(/\s+/g, ' ').trim(); return t && t.charAt(0).toUpperCase() + t.slice(1, 80); }).filter(Boolean); if (!l.length) return $('op').focus();
      l = l.map(function (t) { var y = o.filter(function (z) { return z.toLowerCase() === t.toLowerCase(); })[0]; if (!y) (x.opc[c.id] = x.opc[c.id] || []).push(t); return y || t; });
      x.otra = false; if (!c.multi) return confirma(c, [l[0]]);
      l.forEach(function (t) { if (x.sel.indexOf(t) < 0) x.sel.push(t); }); tarjeta(); $('li').focus();
    };
  }
  function confirma(c, v) {
    $('cf').querySelectorAll('button').forEach(function (b) { b.disabled = true; });
    cambia(function () { x.conf[c.id] = v; delete x.fq[c.id]; delete x.quita[c.id]; x.sel = []; x.otra = false; }, function () { x.k = falta(); tarjeta(); habla(c.id); baja(); track('alta_confirma', { giro: s.giro, pregunta: c.id, product: 'bots', flujo: 'rapida' }); });
  }
  function todo() { leido(); tarjeta(); habla(x.act, true); }
  var deFoto = function () { return !!(x.foto && x.foto.r && x.foto.r.ok); };
  function dosB(foco) {
    marco(L('Así contesta por ti', 'This is how it replies for you'), '<p class="ar-p">' + (s.pl ? L('Esto salió de lo que platicamos. Corrige lo que no esté bien.', 'This came from our chat. Fix anything that looks off.') : deFoto() ? L('Esto sacamos de tu foto. Corrige lo que no esté bien.', 'This is what we found in your photo. Fix anything that is off.') : x.host ? L('Esto sacamos de ', 'This is what we found on ') + esc(x.host) + '.' : x.sitio ? L('No pudimos leer tu página. Contesta tres cosas y míralo trabajar.', "We couldn't read your website. Answer three things and watch it work.") : junta() ? L('Toca una pregunta, como si fueras tu cliente.', 'Tap a question, as if you were your customer.') : L('Contesta tres cosas y míralo trabajar.', 'Answer three things and watch it work.')) + '</p>' +
      (x.host || s.pl || deFoto() ? '<div id="ar-ld"></div>' : '') + '<div class="ar-chat" id="ar-chat" aria-live="polite"></div><p class="ar-err" id="ar-e" role="alert" hidden></p>' + (junta() ? '' : '<div id="ar-cf"></div>') + '<div class="ar-qs" id="ar-pq" role="group" aria-label="' + L('Preguntas de clientes', 'Customer questions') + '"></div>' + (x.host || s.pl || deFoto() || junta() ? '' : '<div id="ar-ld" class="ab"></div>') +
      (junta() ? '<details class="ar-aj"><summary>' + L('Ajustar lo que contesta', 'Adjust what it says') + '</summary><div id="ar-cf"></div>' + (x.host || s.pl || deFoto() ? '' : '<div id="ar-ld" class="ab"></div>') + '</details><div class="ar-canal"><h4>' + L('¿Dónde te escriben?', 'Where do people message you?') + '</h4>' + formaCanal() + '</div>' : '<div class="ar-pie"><button type="button" class="ar-go" id="ar-go">' + L('Me gusta, seguir', 'I like it, continue') + FL + '</button></div><p class="ar-n">' + L('Siempre avisa que es un asistente automático. Cambias lo que quieras después.', "It always says it's an automated assistant. You can change anything later.") + '</p>'), foco);
    x.ed = ''; x.otra = false; x.k = falta(); leido(); tarjeta(); habla(x.act);
    if (junta()) { box.querySelector('.ar-aj').ontoggle = chips; ligaCanal(); } else $('go').onclick = function () { ir(3); };
  }
  function dos(foco, abre) {
    if (vista.detalle && x) return dosB(foco);
    var h = vista.faltaHorario && !s.horario;
    marco(L('Así contesta por ti', 'This is how it replies for you'), '<p class="ar-p">' + L('Toca una pregunta, como si fueras tu cliente.', 'Tap a question, as if you were your customer.') + '</p><div class="ar-chat" id="ar-chat" aria-live="polite"></div><div class="ar-qs" role="group" aria-label="' + L('Preguntas de clientes', 'Customer questions') + '">' +
      vista.respuestas.map(function (x, i) { return '<button type="button" class="ar-q" data-q="' + i + '">' + esc(x.q) + '</button>'; }).join('') + '</div>' +
      (h ? '<form class="ar-h" id="ar-fh" novalidate><b>' + L('¿A qué hora abres?', 'When are you open?') + '</b><div class="ar-qs">' + HR.map(function (x) { return '<button type="button" class="ar-q" data-h="' + esc(x) + '">' + x + '</button>'; }).join('') + '</div><label for="ar-hor">' + L('O escríbelo', 'Or type it') + '</label><div class="ar-fila"><input class="ar-in" id="ar-hor" maxlength="160"><button class="ar-q">' + L('Listo', 'Done') + '</button></div></form>'
        : s.horario ? '<div class="ar-h ok"><span>' + esc(s.horario) + '</span><button type="button" id="ar-ch">' + L('Cambiar', 'Change') + '</button></div>' : '') +
      '<p class="ar-err" id="ar-e" role="alert" hidden></p><button type="button" class="ar-go" id="ar-go">' + L('Me gusta, seguir', 'I like it, continue') + FL + '</button><p class="ar-n">' + L('Siempre avisa que es un asistente automático. Cambias lo que quieras después.', "It always says it's an automated assistant. You can change anything later.") + '</p>', foco);
    box.querySelectorAll('[data-q]').forEach(function (b) { b.onclick = function () { platica(+b.dataset.q); }; });
    var pon = function (v, b) {
      if (!v) return; var antes = s.horario; s.horario = v;
      pedir(b, function () {
        // El servidor no aceptó ese texto (muy largo, con link…): se queda sin horario y se lo decimos.
        if (vista.faltaHorario) { s.horario = antes; b.disabled = false; b.textContent = L('Listo', 'Done'); $('e').textContent = L('Escríbelo más corto, por ejemplo: lunes a sábado de 9 a 6.', 'Make it shorter, for example: Monday to Saturday, 9 to 6.'); $('e').hidden = false; return; }
        dos(false, vista.respuestas.findIndex(function (x) { return x.a.indexOf(v) >= 0; }));
      });
    };
    box.querySelectorAll('[data-h]').forEach(function (b) { b.onclick = function () { pon(b.dataset.h, b); }; });
    if ($('fh')) $('fh').onsubmit = function (e) { e.preventDefault(); pon($('hor').value.trim(), this.querySelector('.ar-fila button')); };
    if ($('ch')) $('ch').onclick = function () { s.horario = ''; pedir(this, function () { dos(false); $('hor').focus(); }); };
    $('go').onclick = function () { ir(3); };
    platica(abre > 0 ? abre : 0);
  }

  function tres(foco) {
    marco(L('¿Dónde te escriben?', 'Where do people message you?'), formaCanal(), foco);
    ligaCanal();
  }
  function formaCanal() {
    var pl = plan(), precio = pl ? pl.parentNode.querySelector('b').textContent : '', j = junta(), k = j && vista.casilla;
    return '<p class="ar-p">' + L('Elige uno para empezar. Los demás los sumas después.', 'Pick one to start. Add the rest later.') + '</p><div class="ar-os" role="group" aria-label="' + L('Canal', 'Channel') + '">' +
      CH.filter(function (c) { return wa || c[0] !== 'WhatsApp'; }).map(function (c) { return '<button type="button" class="ar-o" data-c="' + c[0] + '" aria-pressed="' + (c[0] === s.canal) + '">' + ic(c[1]) + '<span>' + c[0] + '</span></button>'; }).join('') + '</div>' +
      '<form id="ar-f3" novalidate>' + (j ? '' : '<label for="ar-wa">' + L('Tu celular', 'Your cell phone') + '</label><input class="ar-in" id="ar-wa" type="tel" inputmode="tel" autocomplete="tel" maxlength="25" value="' + esc(s.wa) + '">') +
      '<label for="ar-mail">' + L('Tu correo', 'Your email') + ' <span class="op">' + L('(ahí te llega tu link para entrar)', "(that's where your sign-in link goes)") + '</span></label><input class="ar-in" id="ar-mail" type="email" autocomplete="email" autocapitalize="off" spellcheck="false" maxlength="120" value="' + esc(s.mail) + '">' +
      '<div id="ar-per"></div>' + (k ? '<p class="ar-ren">' + esc(k.resumen) + '</p><label class="check"><input type="checkbox" id="ar-rk"><span>' + esc(k.texto) + '</span></label>' : '') + '<p class="ar-err" id="' + (j ? 'ar-e3' : 'ar-e') + '" role="alert" hidden></p><button class="ar-go" id="ar-go">' + (j ? L('Poner mi tarjeta', 'Add my card') : L('Poner mi tarjeta y conectar', 'Add my card and connect')) + FL + '</button></form>' +
      '<p class="ar-n">' + (j ? L('Hoy no se cobra nada. ', 'Nothing is charged today. ') : '') + L('7 días gratis desde que lo prendes. Luego ', '7 days free from the day you turn it on. Then ') + esc(precio) + L(' al mes. Cancelas cuando quieras.', ' a month. Cancel anytime.') + '</p><div id="ar-priv"></div>';
  }
  function ligaCanal() {
    var E = $('e3') || $('e');
    // El permiso y el aviso de privacidad son los mismos textos de la forma de siempre (una sola fuente).
    var per = old.querySelector('#consent').closest('label').cloneNode(true), ck = per.querySelector('input'), pv = d.getElementById('privnote').cloneNode(true);
    ck.id = 'ar-ok'; ck.removeAttribute('aria-describedby'); ck.name = ''; ck.checked = s.ok; pv.removeAttribute('id'); $('per').appendChild(per); $('priv').appendChild(pv);
    ck.onchange = function () { s.ok = ck.checked; };
    box.querySelectorAll('[data-c]').forEach(function (b) { b.onclick = function () { s.canal = b.dataset.c; box.querySelectorAll('[data-c]').forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); }; });
    if (s.previo && $('wa')) $('wa').insertAdjacentHTML('afterend', '<p class="ar-pre">' + ic('M5 12.5l4.5 4.5L19 7.5') + L('Lo tomamos de tu WhatsApp. Cámbialo si usas otro.', 'From your WhatsApp. Change it if you use another one.') + '</p>');
    if ($('wa')) $('wa').oninput = function () { s.wa = this.value; this.removeAttribute('aria-invalid'); };
    if ($('rk')) { $('rk').checked = !!s.ren; $('rk').onchange = function () { s.ren = this.checked; }; }
    $('mail').oninput = function () { s.mail = this.value; this.removeAttribute('aria-invalid'); };
    $('f3').onsubmit = function (e) {
      e.preventDefault();
      var di = function (t, el) { E.textContent = t; E.hidden = false; if (el) { if (el.type !== 'checkbox') el.setAttribute('aria-invalid', 'true'); el.focus(); } };
      if ($('wa') && s.wa.replace(/\D/g, '').length < 10) return di(L('Revisa tu celular: son 10 dígitos.', 'Check your cell phone: it needs 10 digits.'), $('wa'));
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(s.mail.trim())) return di(L('Revisa tu correo.', 'Check your email.'), $('mail'));
      if (!s.ok) return di(L('Falta tu permiso para usar estos datos.', 'We need your OK to use this information.'), ck);
      if ($('rk') && !s.ren) return di(L('Falta aceptar cómo se renueva tu plan.', 'Please accept how your plan renews.'), $('rk'));
      mandar(di, plan());
    };
  }
  function mandar(di, plan) {
    var b = $('go'), t = b.innerHTML, dato = { rapida: true, aprobo: true, giroPre: s.giro, estilo: 'cercano', negocio: s.negocio, whatsapp: s.wa.trim(), correo: s.mail.trim(), donde: s.canal, consent: 'on', idioma: en ? 'en' : 'es', plan: plan ? plan.value : '', agenda: 'No' };
    if (!dato.whatsapp) delete dato.whatsapp;
    if ($('rk')) { dato.autorenew = '1'; dato.renovacion = vista.casilla.resumen + ' ' + vista.casilla.texto; }
    if (s.vendes.trim()) dato.vendes = s.vendes.trim();
    if (s.sitio.trim()) dato.sitio = s.sitio.trim();
    if (x && vista.detalle) {
      dato.detalle = { datos: x.datos, conf: x.conf, notas: x.notas, leido: !!x.host, respuestas: resps().map(function (r) { return { q: r.q, a: r.a }; }) };
      s.horario = x.datos.hours || (x.conf.horario || [''])[0];
    }
    if (s.horario) dato.horario = s.horario;
    if (altaId) dato.id = altaId;
    if (refCode) dato.ref = refCode;
    if (srcCode) dato.origen = srcCode;
    Object.keys(utm).forEach(function (k) { dato[k] = utm[k]; });
    if (refHost) dato.referrer = 'https://' + refHost + '/';
    dato.landing = location.pathname;
    b.disabled = true; b.innerHTML = L('Guardando…', 'Saving…') + GIRO;
    fetch(SD_ENDPOINT + '/intake', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(dato) })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
      .then(function (r) {
        var j = r.j;
        if (!r.ok) { b.disabled = false; b.innerHTML = t; return di(j.message || L('Revisa tus datos e intenta otra vez.', 'Check your details and try again.')); }
        if (j.existing) return fin(L('Ese correo ya tiene un asistente', 'That email already has an assistant'), L('Te mandamos tu link para entrar. Revisa también spam.', 'We sent you your sign-in link. Check spam too.'), SD_ENDPOINT + '/entrar' + (en ? '?lang=en' : ''), L('Entrar', 'Sign in'), true);
        track('signup_submitted', { giro: s.giro, product: 'bots', flujo: 'rapida' });
        track('alta_recibida', { origen: srcCode || 'directo', meta: j.connect === 'open' ? 'open' : 'closed', product: 'bots', flujo: 'rapida', utm_source: utm.utm_source || '', utm_medium: utm.utm_medium || '', utm_campaign: utm.utm_campaign || '', referrer: refHost || '', canal: j.canal || '' });
        if (j.connectUrl) { fin(L('Tu asistente está listo', 'Your assistant is ready'), L('Te llevamos a poner tu tarjeta. Hoy no se cobra nada.', "We're taking you to add your card. Nothing is charged today."), j.connectUrl, L('Continuar', 'Continue')); location.assign(j.connectUrl); return; }
        fin(L('Recibimos tu alta', 'We got your sign-up'), L('Te mandamos un correo con el siguiente paso. Revisa también spam.', 'We emailed you the next step. Check spam too.'));
      }).catch(function () { b.disabled = false; b.innerHTML = t; di(L('No se pudo guardar. Revisa tu conexión y toca otra vez.', "We couldn't save it. Check your connection and tap again.")); });
  }
  // Cierre (Ricardo 17-dic 20:43): mismo marco y a la vista. Antes la tarjeta se encogía y quedaba el pie de la página.
  function fin(h, p, url, boton, ya) {
    turno++;
    box.innerHTML = '<div class="ar-top"><b>' + esc(s.negocio) + '</b><span class="ar-bar" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i></span></div>' +
      '<div class="ar-fin"><span class="ar-ok">' + ic(ya ? 'M4 6h16v12H4zM4 7l8 6 8-6' : 'M5 12.5l4.5 4.5L19 7.5') + '</span><h3 tabindex="-1">' + h + '</h3><p class="ar-p">' + p + '</p>' +
      (ya ? '<p class="ar-mail">' + esc(s.mail.trim()) + '</p>' : '') +
      (url ? '<a class="ar-go" href="' + esc(url) + '">' + boton + FL + '</a>' : '') +
      (ya ? '<button type="button" class="ar-otro" id="ar-otro">' + L('Usar otro correo', 'Use another email') + '</button>' : '') + '</div>';
    if ($('otro')) $('otro').onclick = function () { s.mail = ''; ir(junta() ? 2 : 3); $('mail').focus(); };
    box.querySelector('h3').focus({ preventScroll: true });
    W.scrollIntoView({ behavior: 'auto', block: 'start' });
  }

  // Con giro y nombre ya dichos se salta la pantalla 1; si falta uno, queda puesto lo demás.
  function dePlatica(p) {
    s.pl = p; s.giro = s.giro || p.giro; s.mas = MAS.some(function (g) { return g[0] === s.giro; });
    s.negocio = s.negocio || p.negocio; s.sitio = s.sitio || p.sitio;
    if (p.canal && (wa || p.canal !== 'WhatsApp')) s.canal = p.canal;
    uno(false); track('alta_platica', { giro: s.giro, completo: !!(s.giro && s.negocio), product: 'bots', flujo: 'rapida' });
    if (s.giro && s.negocio) prepara($('go'), function () { ir(2, true); track('signup_step', { step: 2, giro: s.giro, product: 'bots', flujo: 'rapida' }); });
  }
  // Quien llega del botón de WhatsApp trae su celular sellado (?pre=): se cambia por el dato y se quita de la dirección.
  function previa() {
    var t = q.get('pre'); if (!t) return;
    q.delete('pre'); var r = q.toString();
    try { history.replaceState(history.state, '', location.pathname + (r ? '?' + r : '') + location.hash); } catch (e) { /* sigue */ }
    fetch(SD_ENDPOINT + '/alta/previa', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ pre: t }) })
      .then(function (x) { return x.ok ? x.json() : null; }).then(function (x) {
        if (!x || !x.ok) return;
        if (!s.wa && x.whatsapp) { s.wa = x.whatsapp; s.previo = true; }
        if (!s.mail && x.correo) s.mail = x.correo;
        if (x.platica && giroNuevo && paso === 1) return dePlatica(x.platica);
        if (junta()) { if (paso === 2 && $('mail') && !$('mail').value) $('mail').value = s.mail; return; }
        if (paso === 3 && $('f3')) tres(false);
      }).catch(function () {});
  }

  // Los giros en la portada (vista previa 22-dic, bots-pagina-una-promesa-1222): tocar un giro primero MUESTRA
  // una respuesta de ejemplo de ese giro ahí mismo; «Quiero esto para mi negocio» es el primer paso del alta.
  var RESP = {
    cabello: [L('¿Tienes lugar para corte el sábado?', 'Any openings for a cut on Saturday?'), L('Sí, tengo 11:00 y 3:30. ¿Te aparto alguna?', 'Yes, I have 11:00 and 3:30. Want me to book one?')],
    salon: [L('¿Cuánto el gelish?', 'How much for gel nails?'), L('Gelish en manos $35. Tengo lugar mañana a las 4. ¿Te lo agendo?', 'Gel manicure is $35. I have an opening tomorrow at 4. Book it?')],
    barberia: [L('¿Atienden hoy?', 'Are you open today?'), L('Sí, hoy hasta las 8. Corte $25. ¿Te aparto 6:30?', 'Yes, until 8 today. A cut is $25. Want 6:30?')],
    jardineria: [L('¿Cuánto por cortar el pasto?', 'How much to mow the lawn?'), L('Desde $45 un patio chico. ¿Me mandas foto y tu código postal?', 'From $45 for a small yard. Can you send a photo and your ZIP code?')],
    limpieza: [L('¿Hacen limpieza profunda?', 'Do you do deep cleaning?'), L('Sí, desde $120 una casa de 2 recámaras. ¿Qué día te queda?', 'Yes, from $120 for a 2-bedroom home. What day works?')],
    taqueria: [L('¿Tienen servicio a domicilio?', 'Do you deliver?'), L('Sí, a 3 millas. Orden de 5 tacos $12. ¿Qué te mando?', 'Yes, within 3 miles. 5 tacos are $12. What can I send you?')],
    boutique: [L('¿Lo tienes en talla M?', 'Do you have it in a medium?'), L('Sí, queda una en M, $45. ¿Te la aparto hasta las 8?', 'Yes, one left in M, $45. Want me to hold it until 8?')],
    taller: [L('¿Cuánto un cambio de aceite?', 'How much for an oil change?'), L('Desde $49 con filtro. Tengo lugar mañana a las 9. ¿Te lo agendo?', 'From $49 with filter. I have 9 am tomorrow. Book it?')],
    '': [L('¿Sigue disponible?', 'Still available?'), L('¡Sí! Cuesta $180. ¿Te lo aparto?', 'Yes! It’s $180. Want me to hold it?')]
  };
  function esc(t) { return String(t).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function respuesta(b, sigue) {
    var z = d.getElementById('ar-hero'); if (!z) return sigue();
    var r = RESP[b.dataset.hg] || RESP[''], box2 = z.querySelector('.ar-resp');
    z.querySelectorAll('button[data-hg]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    if (!box2) { box2 = d.createElement('div'); box2.className = 'ar-resp'; box2.setAttribute('aria-live', 'polite'); z.appendChild(box2); }
    box2.innerHTML = '<div class="msg in">' + esc(r[0]) + '</div><div class="msg out">' + esc(r[1]) + '</div>' +
      '<small>' + L('Ejemplo · así contesta tu equipo de redes, a cualquier hora', 'Example · how your social team replies, any time') + '</small>' +
      '<button type="button" class="ar-sigue">' + L('Quiero esto para mi negocio', 'I want this for my business') + ' →</button>';
    box2.querySelector('.ar-sigue').onclick = sigue;
    track('hero_demo_respuesta', { giro: b.dataset.hg || 'otro', product: 'bots' });
  }
  function seguir(b) {
    s.giro = b.dataset.hg; s.mas = !s.giro; s.deHero = !!s.giro;
    if (paso > 1) { marca(1); paso = 1; }
    uno(false); if (s.giro) $('neg').focus({ preventScroll: true });
    // Salto directo: la animación cruza toda la página y el teclado la corta a medias. Se repite por si algo cargó en el camino.
    var llega = function () { W.scrollIntoView({ behavior: 'instant', block: 'start' }); }; llega(); setTimeout(llega, 120);
    track('signup_step', { step: 1, giro: s.giro, product: 'bots', flujo: 'rapida', desde: 'portada' });
  }
  function portada() {
    // Los botones ya vienen en el HTML: así la portada no brinca cuando carga esto.
    var z = d.getElementById('ar-hero'); if (!corta || !z) return;
    z.querySelectorAll('button[data-hg]').forEach(function (b) { b.onclick = function () { respuesta(b, function () { seguir(b); }); }; });
  }
  // Sin el alta corta, la portada vuelve a su botón de siempre.
  function sinPortada() { var z = d.getElementById('ar-hero'), b = d.querySelector('#inicio .cta-row a.btn-m'); if (z) z.remove(); if (b) b.hidden = false; }
  // Si tocan antes de que esto termine de cargar: igual ven la respuesta; «Quiero esto» se guarda y se abre solo.
  var espera = null, zH = d.getElementById('ar-hero');
  if (zH) zH.querySelectorAll('button[data-hg]').forEach(function (b) { b.onclick = function () { respuesta(b, function () { espera = b; W.scrollIntoView({ behavior: 'instant', block: 'start' }); }); }; });
  function abrir() {
    var css = d.createElement('link'); css.rel = 'stylesheet'; css.href = '/assets/sd-alta-rapida.css?v=1221';
    css.onload = function () {
      // Si ya empezó a escribir en la forma de siempre, no se la quitamos.
      if (['nombre', 'whatsapp', 'correo', 'negocio'].some(function (k) { return old.elements[k] && old.elements[k].value.trim(); }) && !q.get('correo')) return;
      box = d.createElement('div'); box.className = 'ar ph-no-capture'; box.id = 'ar';
      ['wizHead', 'f'].forEach(function (i) { d.getElementById(i).hidden = true; });
      W.appendChild(box);
      var sub = W.parentNode.querySelector('.sub'); if (sub) sub.textContent = L('7 días gratis: pones tu tarjeta al darte de alta y no se cobra nada hasta el día 8.', '7 days free: you add your card when you sign up and nothing is charged until day 8.'); // frase-tarjeta (vista previa 22-dic); sin tarjeta al encender: «7 días gratis, sin tarjeta.»
      if (!wa) s.canal = 'Instagram';
      s.mail = (q.get('correo') || '').trim().slice(0, 120);
      deDemo(); previa(); if (!(history.state || {}).ar) marca(1); ir(1, true); portada(); if (espera && corta) seguir(espera);
      // Sigue jugando con la demo de la página: el paso 1 se pone al día.
      d.addEventListener('input', function (e) {
        if (paso !== 1 || box.contains(e.target)) return;
        setTimeout(function () { var a = s.negocio + '|' + s.vendes; deDemo(); if (paso === 1 && a !== s.negocio + '|' + s.vendes) uno(false); }, 0);
      });
    };
    d.head.appendChild(css);
  }
  fetch(SD_ENDPOINT + '/estado').then(function (r) { return r.ok ? r.json() : null; }).then(function (e) {
    if (!e) return; // sin respuesta: los giros se quedan y llevan a la forma de siempre, sin mover la portada
    if (!e.altaInmediata || e.altaInmediata.estado !== 'on') return sinPortada();
    wa = e.whatsapp === 'on';
    if (e.altaGiro && e.altaGiro.estado === 'on') {
      giroNuevo = true; conFoto = e.altaFoto === 'on'; G[0][1] = L('Uñas', 'Nails');
      G.unshift(['cabello', L('Cabello', 'Hair'), 'M7 3v7a3 3 0 0 0 3 3h4a3 3 0 0 0 3-3V3M7 3h10M10 3v5M14 3v5M12 13v8']);
    }
    corta = giroNuevo && e.altaCorta === 'on'; if (!corta) sinPortada();
    abrir();
  }).catch(function () {});
})();
