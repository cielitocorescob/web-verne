"""Formato C: boletín de fin de año en una sola página A4.
Fondo blanco, texto en negro y solo las fotografías a color.
Es una pieza fotográfica sobre las vivencias del niño en el aula; el recorrido
detallado va en el informe aparte. Campos por niño en ninos.json: titular, bajada,
dia, disfruta, mensaje. En fotos.json: portada, portada_pie y 4 fotos con tema y pie."""
from html import escape as e

MASTHEAD = 'Noticias de un gran año'
NEGRO = '#111'

def foto(n, f):
    return f'../fotos/{n["id"]}/{f}'

def formato_c(n, fx):
    F = fx['fotos']; nom = e(n['nombre'])
    st = f'color:{NEGRO}'
    regla = f'border-top:1.6px solid {NEGRO}'
    fina = f'.7px solid {NEGRO}'
    ph = lambda f, pos, extra='': f'<div class="ph" style="background-image:url({foto(n, f)});background-position:{pos};{extra}"></div>'
    grid = ''
    for x in F[:4]:
        grid += (f'<div>{ph(x["f"], x["pos"], "height:150px")}'
                 f'<div class="h" style="font-size:15px;margin-top:7px;{st}">{e(x["tema"])}</div>'
                 f'<p style="font-size:10.8px;line-height:1.45;margin-top:2px;{st}">{e(x["pie"])}</p></div>')
    ex = fx.get('extra', [])[:2]
    extra = ''
    if ex:
        celdas = ''.join(f'<div>{ph(x["f"], x["pos"], "height:112px")}<p style="font-size:9.8px;line-height:1.35;font-style:italic;margin-top:3px;{st}">{e(x["pie"])}</p></div>' for x in ex)
        extra = f'<div style="display:grid;grid-template-columns:repeat({len(ex)},1fr);gap:8px;margin-top:10px">{celdas}</div>'
    disfruta = f'<p style="font-size:11.5px;line-height:1.45;margin-top:3px;{st}">' + e(', '.join([t if i == 0 else t[0].lower() + t[1:] for i, t in enumerate(n.get('disfruta', n['lenguajes']))])) + '.</p>'
    return f'''<section class="pg" id="c1" style="background:#fff;{st}">
<div style="position:absolute;left:48px;right:48px;top:36px;bottom:30px;display:flex;flex-direction:column">
 <div style="{regla};padding-top:5px;display:flex;justify-content:space-between;font-size:10.5px"><span>Informativo | Vivencias</span><span>Edición especial de fin de año</span><span>Diciembre de 2026</span></div>
 <div class="h" style="font-size:52px;line-height:1;white-space:nowrap;text-align:center;margin-top:12px;{st}">{MASTHEAD}</div>
 <div style="{regla};border-bottom:{fina};margin-top:10px;padding:4px 0;display:flex;justify-content:space-between;font-size:10.5px">
  <span>{e(n["aula"])}</span><span>Cierre del año 2026</span><span>Precio: un abrazo</span></div>
 <div class="h" style="font-size:28px;line-height:1.08;margin-top:10px;{st}">{e(n.get("titular", n["nombre"] + " cierra un año lleno de descubrimientos"))}</div>
 <p style="font-size:12px;font-style:italic;margin-top:4px;{st}">{e(n.get("bajada", ""))}</p>
 <div style="display:grid;grid-template-columns:1.6fr 1fr;gap:20px;margin-top:12px">
  <div style="display:flex;flex-direction:column">{ph(fx["portada"], "50% 28%", "flex:1;min-height:300px")}
   <p style="font-size:10.5px;font-style:italic;margin-top:5px;{st}">{e(fx.get("portada_pie", ""))}</p></div>
  <div style="border-left:{fina};padding-left:18px;display:flex;flex-direction:column">
   <div class="h" style="font-size:19px;{st}">Un día con {nom}</div>
   <p style="font-size:12.2px;line-height:1.55;margin-top:6px;{st}"><span class="h" style="float:left;font-size:38px;line-height:.9;margin:3px 5px 0 0;{st}">{nom[0]}</span>{e(n.get("dia", "")[1:])}</p>
   {extra}
   <div style="border-top:{fina};margin-top:auto;padding-top:8px"><div class="h" style="font-size:15px;{st}">Lo que más disfruta</div>{disfruta}</div></div></div>
 <div style="{regla};margin-top:14px;padding-top:6px"><div class="h" style="font-size:19px;{st}">Sus días en el aula</div></div>
 <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:8px">{grid}</div>
 <div style="{regla};margin-top:auto;padding-top:10px;display:grid;grid-template-columns:auto 1fr;gap:18px;align-items:baseline">
  <div class="h" style="font-size:17px;{st}">Carta a {nom}</div>
  <p style="font-size:13px;line-height:1.5;font-style:italic;{st}">{e(n["mensaje"])}</p></div>
 <div style="border-top:{fina};margin-top:10px;padding-top:4px;display:flex;justify-content:space-between;font-size:9.5px"><span>Integrio, creciendo juntos</span><span>{nom}, cierre del año 2026</span></div>
</div></section>'''
