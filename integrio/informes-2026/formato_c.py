"""Formato C: periódico de fin de año en una sola página A4.
Fondo blanco, texto en negro y solo las fotografías a color."""
from html import escape as e

MASTHEAD = 'Noticias de un gran año'
NEGRO = '#111'

def foto(n, f):
    return f'../fotos/{n["id"]}/{f}'

def formato_c(n, fx):
    F = fx['fotos']; nom = e(n['nombre'])
    st = f'color:{NEGRO}'
    regla = f'border-top:1.6px solid {NEGRO}'
    fina = f'border-top:.7px solid {NEGRO}'
    ph = lambda f, pos, extra='': f'<div class="ph" style="background-image:url({foto(n, f)});background-position:{pos};{extra}"></div>'
    exp = ''
    for x in F[:4]:
        exp += (f'<div>{ph(x["f"], x["pos"], "height:150px")}'
                f'<div class="h" style="font-size:14px;margin-top:6px;{st}">{e(x["titulo"])}</div>'
                f'<p style="font-size:10.4px;line-height:1.45;margin-top:2px;{st}">{e(x["texto"])}</p></div>')
    logros = ''.join(f'<p style="font-size:10.8px;line-height:1.45;margin-top:3px;{st}">• {e(l)}</p>' for l in n['logros'])
    return f'''<section class="pg" id="c1" style="background:#fff;{st}">
<div style="position:absolute;left:48px;right:48px;top:36px;bottom:30px;display:flex;flex-direction:column">
 <div style="{regla};padding-top:5px;display:flex;justify-content:space-between;font-size:10.5px"><span>Informativo | Vivencias</span><span>Integrio, Lambayeque</span><span>Diciembre de 2026</span></div>
 <div style="text-align:center;margin-top:10px">
  <div class="hb" style="font-size:12px">Edición especial de fin de año</div>
  <div class="h" style="font-size:54px;line-height:1;white-space:nowrap;{st}">{MASTHEAD}</div></div>
 <div style="{regla};border-bottom:.7px solid {NEGRO};margin-top:8px;padding:4px 0;display:flex;justify-content:space-between;font-size:10.5px">
  <span>{e(n["aula"])}</span><span>Cierre del año 2026</span><span>Precio: un abrazo</span></div>
 <div class="h" style="font-size:29px;line-height:1.08;margin-top:12px;{st}">{e(n.get("titular", n["nombre"] + " cierra un año lleno de descubrimientos"))}</div>
 <p style="font-size:12px;font-style:italic;margin-top:4px;{st}">{e(n.get("bajada", "Así vivió su año en Integrio."))}</p>
 <div style="display:grid;grid-template-columns:1fr 1.35fr;gap:18px;margin-top:10px;height:330px">
  {ph(fx["portada"], "50% 30%")}
  <div style="columns:2;column-gap:18px;column-rule:.7px solid {NEGRO};text-align:justify;hyphens:auto">
   <p style="font-size:13.4px;line-height:1.7;{st}"><span class="h" style="float:left;font-size:42px;line-height:.9;margin:3px 5px 0 0;{st}">{nom[0]}</span>{e(n["recorrido"][1:])}</p></div></div>
 <div style="{regla};margin-top:12px;padding-top:6px;display:flex;justify-content:space-between;align-items:baseline">
  <div class="h" style="font-size:19px;{st}">Sus cien lenguajes</div><span style="font-size:10.5px">Momentos del año en los que {nom} exploró, creó y se encontró con otros</span></div>
 <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:8px">{exp}</div>
 <div style="{regla};margin-top:auto;padding-top:8px;display:grid;grid-template-columns:1fr 1fr 1.1fr;gap:18px">
  <div><div class="h" style="font-size:14px;{st}">Lo que celebramos</div>{logros}</div>
  <div style="border-left:.7px solid {NEGRO};padding-left:16px"><div class="h" style="font-size:14px;{st}">En casa</div><p style="font-size:10.8px;line-height:1.45;margin-top:3px;{st}">{e(n["casa"])}</p></div>
  <div style="border-left:.7px solid {NEGRO};padding-left:16px"><div class="h" style="font-size:14px;{st}">Carta a {nom}</div>
   <p style="font-size:11.4px;line-height:1.45;font-style:italic;margin-top:3px;{st}">{e(n["mensaje"])}</p><p style="font-size:10px;margin-top:3px">Sus maestras</p></div></div>
 <div style="{fina};margin-top:10px;padding-top:4px;display:flex;justify-content:space-between;font-size:9.5px"><span>Integrio, creciendo juntos</span><span>{nom}, recorrido de aprendizaje 2026</span></div>
</div></section>'''
