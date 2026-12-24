/* Matemáticas con historia · José M. Fernández · CC BY-NC-SA 4.0
   YouTube solo se carga cuando la persona pulsa el video o un capítulo (youtube-nocookie). */
(function(){
"use strict";
var X=window.TX,B=document.body,fs=[].slice.call(document.querySelectorAll('.ficha'));
function get(k){try{return localStorage.getItem(k);}catch(e){return null;}}
function set(k,v){try{localStorage.setItem(k,v);}catch(e){}}
function boton(id,cl,on,off){var b=document.getElementById(id);function p(v){B.classList.toggle(cl,v);b.setAttribute('aria-pressed',v);b.textContent=v?on:off;}
  p(get('mch-'+cl)==='1');b.addEventListener('click',function(){var v=!B.classList.contains(cl);p(v);set('mch-'+cl,v?'1':'0');});}
boton('b-grande','grande','A− '+X.chico,'A+ '+X.grande);boton('b-contraste','contraste',X.normal,X.contraste);
document.getElementById('idioma').addEventListener('click',function(){set('mch-idioma',this.dataset.idioma);if(location.hash)this.href=this.getAttribute('href').split('#')[0]+location.hash;});
function quitar(f){var i=f.querySelector('iframe');if(i){i.remove();f.querySelector('.poner').hidden=false;}f.querySelectorAll('[aria-current]').forEach(function(a){a.removeAttribute('aria-current');});}
function poner(f,t){fs.forEach(quitar);var m=f.querySelector('.marco'),i=document.createElement('iframe');
  i.src='https://www.youtube-nocookie.com/embed/'+f.dataset.yt+'?autoplay=1&rel=0&cc_load_policy=1&hl='+X.lang+'&start='+t;i.title=f.dataset.tit;
  i.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';i.allowFullscreen=true;i.referrerPolicy='strict-origin-when-cross-origin';
  m.querySelector('.poner').hidden=true;m.appendChild(i);
  var a=t?f.querySelector('.capitulos [data-t="'+t+'"]'):null;if(a)a.setAttribute('aria-current','true');
  var r=m.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)m.scrollIntoView({block:'center'});i.focus();}
fs.forEach(function(f){
  f.addEventListener('toggle',function(){if(!f.open)quitar(f);});
  f.querySelectorAll('[data-t]').forEach(function(a){a.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();poner(f,+a.dataset.t);});});
  f.querySelector('.copiar').addEventListener('click',function(){var b=this,s=b.textContent,u=location.href.split('#')[0]+'#'+f.id;
    function ok(){b.textContent=X.copiado;document.getElementById('aviso').textContent=X.copiado;setTimeout(function(){b.textContent=s;},2200);}
    if(navigator.clipboard)navigator.clipboard.writeText(u).then(ok,function(){prompt('',u);});else prompt('',u);});
});
document.getElementById('abrir').addEventListener('click',function(){fs.forEach(function(f){f.open=true;});});
document.getElementById('cerrar').addEventListener('click',function(){fs.forEach(function(f){f.open=false;});});
function ir(){var f=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(f&&f.classList.contains('docente')){f.closest('.ficha').open=true;f.open=true;requestAnimationFrame(function(){f.scrollIntoView();f.querySelector('summary').focus({preventScroll:true});});return;}if(f&&f.classList.contains('ficha')){f.open=true;requestAnimationFrame(function(){f.scrollIntoView();f.querySelector('summary').focus({preventScroll:true});});}}
addEventListener('hashchange',ir);document.querySelectorAll('a.video').forEach(function(a){a.addEventListener('click',function(){if(a.hash===location.hash)ir();});});ir();
})();
