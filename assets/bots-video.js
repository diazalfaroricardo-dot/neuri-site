/* Video demo de bots: carga perezosa, se reproduce solo en pantalla, sonido con un toque, cambia de video. */
(function(){
  var sec=document.querySelector('[data-vd]'); if(!sec) return;
  var v=sec.querySelector('video'), son=sec.querySelector('.vd-son'), play=sec.querySelector('.vd-play'),
      bar=sec.querySelector('.vd-barra i'), ops=[].slice.call(sec.querySelectorAll('.vd-op'));
  var rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  var visto=false, enVista=false, quiere=!rm;
  function carga(){ if(v.getAttribute('src')) return; v.src=v.dataset.src; v.load(); }
  function pinta(){ sec.classList.toggle('paused', v.paused); }
  function intenta(){ if(!enVista||!quiere) { v.pause(); pinta(); return; } carga(); var p=v.play(); if(p&&p.catch) p.catch(function(){ quiere=false; pinta(); }); }
  v.addEventListener('play',pinta); v.addEventListener('pause',pinta);
  if(rm) sec.classList.add('paused');
  var raf=0; function tick(){ if(v.duration) bar.style.transform='scaleX('+(v.currentTime/v.duration).toFixed(4)+')'; raf=v.paused?0:requestAnimationFrame(tick); }
  v.addEventListener('playing',function(){ if(!raf) raf=requestAnimationFrame(tick); });
  if('IntersectionObserver' in window){
    if(sec.getBoundingClientRect().top>innerHeight) sec.classList.add('pend');
    new IntersectionObserver(function(es){ es.forEach(function(e){
      enVista=e.isIntersecting && e.intersectionRatio>0.35;
      if(e.isIntersecting && !visto){ visto=true; sec.classList.remove('pend'); }
      intenta();
    }); },{threshold:[0,0.35,0.6],rootMargin:'200px 0px 0px 0px'}).observe(sec);
  } else { enVista=true; intenta(); }
  play.addEventListener('click',function(){ quiere=true; enVista=true; carga(); v.play(); });
  v.addEventListener('click',function(){ if(v.paused){ quiere=true; v.play(); } else { quiere=false; v.pause(); } });
  son.addEventListener('click',function(){
    var on=son.getAttribute('aria-pressed')!=='true';
    son.setAttribute('aria-pressed',String(on)); son.querySelector('.t').textContent=on?'Silenciar':'Activar sonido';
    v.muted=!on; if(on){ quiere=true; carga(); v.play(); }
  });
  ops.forEach(function(b,i){
    b.addEventListener('click',function(){
      ops.forEach(function(o){ o.setAttribute('aria-selected',String(o===b)); o.tabIndex=o===b?0:-1; });
      v.poster=b.dataset.poster; v.dataset.src=b.dataset.src; v.setAttribute('aria-label',b.dataset.label);
      v.removeAttribute('src'); bar.style.transform='scaleX(0)'; quiere=true; enVista=true; carga(); v.play().catch(function(){});
    });
    b.addEventListener('keydown',function(e){
      var k=e.key==='ArrowDown'||e.key==='ArrowRight'?1:e.key==='ArrowUp'||e.key==='ArrowLeft'?-1:0; if(!k) return;
      e.preventDefault(); var n=ops[(i+k+ops.length)%ops.length]; n.focus(); n.click();
    });
  });
})();
