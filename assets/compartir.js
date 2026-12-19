// Botones para compartir de los artículos del Newsroom: copiar el link y, en el celular, el menú del teléfono.
(function () {
  function avisa(caja, boton, texto) {
    var t = boton.querySelector("span"), antes = boton.dataset.txt || (boton.dataset.txt = t.textContent);
    t.textContent = texto; caja.querySelector("[role=status]").textContent = texto;
    clearTimeout(boton._t); boton._t = setTimeout(function () { t.textContent = antes; }, 2200);
  }
  function copia(url) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(url);
    return new Promise(function (ok, no) {
      var i = document.createElement("textarea"); i.value = url; i.style.cssText = "position:fixed;opacity:0";
      document.body.appendChild(i); i.select(); var r = document.execCommand("copy"); i.remove(); r ? ok() : no();
    });
  }
  document.querySelectorAll(".nr-share").forEach(function (caja) {
    var url = caja.dataset.url, b = caja.querySelector("[data-copiar]"), m = caja.querySelector("[data-menu]");
    b.hidden = false;
    b.addEventListener("click", function () {
      copia(url).then(function () { avisa(caja, b, b.dataset.ok); }, function () { window.prompt(b.dataset.txt || "", url); });
    });
    if (navigator.share && matchMedia("(pointer:coarse)").matches) {
      m.hidden = false;
      m.addEventListener("click", function () { navigator.share({ title: caja.dataset.titulo, url: url }).catch(function () {}); });
    }
  });
})();
