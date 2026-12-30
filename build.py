#!/usr/bin/env python3
# Genera index.html (español) y en/index.html (inglés) a partir de datos.py
from datos import V,PROX
from docentes import D
from html import escape as h
T=dict(
es=dict(hist='¿Y a quién se le ocurrió esto?',titulo='Matemáticas con historia',lema='Un tío que pregunta, un sobrino que cuenta, y las historias que hay detrás de las fórmulas.',desc='Videos animados y gratuitos de historia de las matemáticas, en español y en inglés.',saltar='Saltar al contenido',grande='Letra más grande',chico='Letra normal',contraste='Alto contraste',normal='Contraste normal',otro='English',tipo='Videoteca gratuita · Español e inglés',est='La estantería',nuevo='Nuevo',prox='Próximamente',min='unos {} min',videos='Los videos, uno por uno',ayuda='Toca un título para abrirlo. Puedes empezar en el capítulo que quieras.',abrir='Abrir todo',cerrar='Cerrar todo',ver='Ver el video',yt='Abrir en YouTube',nueva='se abre en una pestaña nueva',cap='Capítulos',tema='Qué matemáticas hay',preg='Para conversar en clase o en casa',lec='Practica después del video',copiar='Copiar el enlace a este video',copiado='¡Enlace copiado!',en_otro='Este video en inglés',arriba='Volver a la estantería',cc='Todos los videos tienen subtítulos: actívalos con el botón CC. El video se carga desde YouTube solo cuando lo pides.',para='Para quién es esta videoteca',paratxt='Para quien estudia para el GED®, para alumnos de 6.º a 8.º grado, para sus maestros y para cualquiera que un día preguntó «¿y a quién se le ocurrió esto?». No hace falta aprenderse la fórmula de memoria: si recuerdas la historia, sabrás dónde buscarla y para qué sirve.',profe='Para el docente: ideas para la clase',antes='Antes del video',durante='Durante',manos='Con las manos',ged_p='Un problema como los del GED',resp='Respuesta',dua='DUA, para que todos participen',doc='Si eres docente',doctxt='Cada video tiene su propio enlace, para llevar a tus alumnos directamente a él. La pregunta de cada ficha sirve para empezar la clase antes de ver el video, y los capítulos permiten poner solo la parte que necesitas. Al final de cada ficha hay un apartado para ti, con una actividad, un momento para detener el video y un problema con su respuesta.',mas='Más recursos gratuitos',lumi='Lumi · prekínder a 8.º grado',leo='LearnGED · preparación para el GED',canal='Lumi & Leo en YouTube',ged='GED® es una marca registrada del American Council on Education. Este material no está afiliado a GED Testing Service.',lic='Material educativo gratuito'),
en=dict(hist='Who came up with this?',titulo='Math with a Story',lema='An uncle who asks, a nephew who tells, and the stories behind the formulas.',desc='Free animated videos on the history of mathematics, in English and Spanish.',saltar='Skip to content',grande='Larger text',chico='Normal text',contraste='High contrast',normal='Normal contrast',otro='Español',tipo='Free video library · English and Spanish',est='The shelf',nuevo='New',prox='Coming soon',min='about {} min',videos='The videos, one by one',ayuda='Tap a title to open it. You can start at any chapter.',abrir='Open all',cerrar='Close all',ver='Watch the video',yt='Open on YouTube',nueva='opens in a new tab',cap='Chapters',tema='The math inside',preg='To talk about, in class or at home',lec='Practice after the video',copiar='Copy the link to this video',copiado='Link copied!',en_otro='This video in Spanish',arriba='Back to the shelf',cc='Every video has captions: turn them on with the CC button. The video loads from YouTube only when you ask for it.',para='Who this library is for',paratxt='For people studying for the GED®, for students in grades 6 to 8, for their teachers, and for anyone who ever asked, “Who came up with this?” You don’t have to memorize the formula: if you remember the story, you’ll know where to look for it and what it’s good for.',profe='For teachers: ideas for your class',antes='Before the video',durante='During the video',manos='Hands on',ged_p='A GED-style problem',resp='Answer',dua='UDL, so everyone can take part',doc='If you are a teacher',doctxt='Every video has its own link, so you can take your students straight to it. Use the question on each card to open the class before watching, and the chapters to play only the part you need. At the end of each card there is a section just for you, with an activity, a moment to pause the video and a problem with its answer.',mas='More free resources',lumi='Lumi · Pre-K to grade 8',leo='LearnGED · GED prep',canal='Lumi & Leo on YouTube',ged='GED® is a registered trademark of the American Council on Education. This material is not affiliated with GED Testing Service.',lic='Free educational material'))
seg=lambda t:sum(int(x)*60**i for i,x in enumerate(reversed(t.split(':'))))
PX='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540"><rect width="960" height="540" fill="#F5E9D0"/><circle cx="480" cy="270" r="170" fill="#1E3A5F" stroke="#D9A23B" stroke-width="14"/><text x="480" y="352" font-family="sans-serif" font-size="240" font-weight="700" text-anchor="middle" fill="#F5E9D0">?</text></svg>'
open('img/proximo.svg','w').write(PX)
def docente(i,l,t):
    if i not in D: return ''
    d=D[i][l]; f=lambda k,e:f'<dt>{t[e]}</dt><dd>{h(d[k])}</dd>'
    return f'''<details class="docente" id="docente-{i}"><summary><span class="dt">{t["profe"]}</span><span class="ds">{h(d["t"])}</span></summary>
<dl>{f("antes","antes")}{f("durante","durante")}{f("manos","manos")}<dt>{t["ged_p"]}</dt><dd>{h(d["ged"])}<br><strong>{t["resp"]}:</strong> {h(d["resp"])}</dd>{f("dua","dua")}</dl></details>'''
def historia(d,t):
    if 'hist' not in d: return ''
    x,n,a=d['hist']; return f'<div class="historia"><h3>{t["hist"]}</h3><p>{h(x)} <a href="{a}">{h(n)}</a></p></div>\n'
def pagina(l):
    t=T[l]; o='en' if l=='es' else 'es'; b='' if l=='es' else '../'; otra='en/' if l=='es' else '../'; E=[];F=[]
    for v in V:
        d=v[l]; i=v['id']; ban=f'<span class="cinta">{t["nuevo"]}</span>' if v.get('nuevo') else ''
        E.append(f'''<li><a class="video" href="#{i}"><span class="caja">{ban}<img src="{b}img/{i}-{l}.webp" width="960" height="540" alt=""></span><strong>{h(d["tit"])}</strong><span class="sub">{h(d["sub"])}</span><span class="dur">{t["min"].format(d["min"])}</span></a></li>''')
        caps=''.join(f'<li><a href="https://youtu.be/{d["yt"]}{"?t="+str(seg(a)) if seg(a) else ""}" data-t="{seg(a)}"><span class="hora">{a}</span> {h(c)}</a></li>' for a,c in d['cap'])
        lec=''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><b class="{p.lower()}">{p}</b> {h(n)}<span class="sr"> ({t["nueva"]})</span></a></li>' for p,n,u in d['lec'])
        F.append(f'''<details class="ficha" id="{i}" style="--c:{v["color"]}" data-yt="{d["yt"]}" data-tit="{h(d["tit"])}">
<summary><span class="ft">{h(d["tit"])}</span><span class="fs">{h(d["sub"])}</span></summary>
<div class="cuerpo">
<div class="col">
<div class="marco"><a class="poner" href="https://youtu.be/{d["yt"]}" data-t="0"><img src="{b}img/{i}-{l}.webp" width="960" height="540" alt="" loading="lazy"><span class="play"><span aria-hidden="true">▶</span> {t["ver"]}<span class="sr">: {h(d["tit"])}</span></span></a></div>
<p class="acciones"><a href="https://youtu.be/{d["yt"]}" target="_blank" rel="noopener">{t["yt"]}<span class="sr"> ({t["nueva"]})</span></a><button type="button" class="copiar">{t["copiar"]}</button><a href="{otra}#{i}" lang="{l}">{t["en_otro"]}</a></p>
<p class="intro">{h(d["txt"])}</p>
{historia(d,t)}<div class="pregunta"><h3>{t["preg"]}</h3><p>{h(d["preg"])}</p></div>
</div>
<div class="col">
<h3>{t["cap"]}</h3><ol class="capitulos">{caps}</ol>
<h3>{t["tema"]}</h3><ul class="temas">{"".join(f"<li>{h(x)}</li>" for x in d["tema"])}</ul>
<h3>{t["lec"]}</h3><ul class="lecciones">{lec}</ul>
</div>
{docente(i,l,t)}
<p class="arriba"><a href="#estante">↑ {t["arriba"]}</a></p>
</div></details>''')
    n,_=PROX[l]; solo=' class="solo"' if len(V)%3==0 else ''; E.append(f'<li{solo}><div class="video proximo"><span class="caja"><span class="cinta gris">{t["prox"]}</span><img src="{b}img/proximo.svg" width="960" height="540" alt=""></span><strong>{n}</strong><span class="sub">{PROX[l][1]}</span></div></li>')
    detecta="" if l=='en' else "<script>(function(){var g=null;try{g=localStorage.getItem('mch-idioma');}catch(e){}if(g==='es')return;var l=(navigator.languages&&navigator.languages[0])||navigator.language||'';if(g==='en'||(l&&!/^es\\b/i.test(l)))location.replace('en/'+location.hash);})();</script>\n"
    return f'''<!DOCTYPE html>
<!-- José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · Licencia CC BY-NC-SA 4.0 · https://creativecommons.org/licenses/by-nc-sa/4.0/ -->
<!-- Página generada por build.py: los cambios se hacen en datos.py -->
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["titulo"]} · Lumi &amp; Leo</title>
<meta name="description" content="{t["desc"]}">
<meta name="author" content="José M. Fernández">
<link rel="license" href="https://creativecommons.org/licenses/by-nc-sa/4.0/">
<link rel="alternate" hreflang="{o}" href="{otra}">
{detecta}<link rel="stylesheet" href="{b}fonts/fonts.css">
<link rel="stylesheet" href="{b}estilo.css">
</head>
<body>
<a class="saltar" href="#contenido">{t["saltar"]}</a>
<header>
<div class="barra"><button type="button" id="b-grande" aria-pressed="false">A+ {t["grande"]}</button><button type="button" id="b-contraste" aria-pressed="false">{t["contraste"]}</button><a href="{otra}" lang="{o}" hreflang="{o}" id="idioma" data-idioma="{o}">{t["otro"]}</a></div>
<p class="tipo">{t["tipo"]}</p>
<h1>{t["titulo"]}</h1>
<p class="lema">{t["lema"]}</p>
</header>
<main id="contenido">
<section aria-labelledby="t-est" id="estante"><h2 id="t-est" class="sr">{t["est"]}</h2>
<ul class="estante">
{chr(10).join(E)}
</ul></section>
<section class="fichas" aria-labelledby="t-vid"><h2 id="t-vid">{t["videos"]}</h2>
<p>{t["ayuda"]} {t["cc"]}</p>
<p class="todo"><button type="button" id="abrir">{t["abrir"]}</button><button type="button" id="cerrar">{t["cerrar"]}</button></p>
{chr(10).join(F)}
</section>
<section class="notas"><div><h2>{t["para"]}</h2><p>{t["paratxt"]}</p></div><div><h2>{t["doc"]}</h2><p>{t["doctxt"]}</p></div></section>
</main>
<footer>
<img src="{b}img/lumi-leo.webp" width="600" height="180" alt="Lumi &amp; Leo" loading="lazy">
<h2>{t["mas"]}</h2>
<ul><li><a href="https://www.lumi-educa.com">{t["lumi"]}</a></li><li><a href="https://www.learnged.com">{t["leo"]}</a></li><li><a href="https://www.youtube.com/@zhemaria">{h(t["canal"])}</a></li></ul>
<p>José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago</p>
<p>{t["lic"]} · <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="license">CC BY-NC-SA 4.0</a></p>
<p>{t["ged"]}</p>
</footer>
<p id="aviso" role="status" class="sr"></p>
<script>window.TX={{chico:"{t["chico"]}",grande:"{t["grande"]}",contraste:"{t["contraste"]}",normal:"{t["normal"]}",copiado:"{t["copiado"]}",lang:"{l}"}};</script>
<script src="{b}videoteca.js"></script>
</body>
</html>
'''
for l,f in(('es','index.html'),('en','en/index.html')): open(f,'w',encoding='utf-8').write(pagina(l))
print('ok')
