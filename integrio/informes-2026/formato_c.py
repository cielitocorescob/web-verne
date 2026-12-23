"""Formato C: periódico de una hoja (frente y reverso) para entregar enrollado, más etiqueta."""
from html import escape as e

MASTHEAD = 'Noticias de un gran año'

def foto(n, f):
    return f'../fotos/{n["id"]}/{f}'

def formato_c(n, fx):
    F = fx['fotos']; nom = e(n['nombre'])
    rule = 'height:1.5px;background:var(--gris-osc)'
    cab = (f'<div style="position:absolute;left:56px;right:56px;top:46px"><div style="{rule}"></div>'
           '<div style="display:flex;justify-content:space-between;font-size:11.5px;color:var(--gris);padding:7px 0 5px">'
           '<span>Informativo | Vivencias</span><span>Integrio, Lambayeque</span><span>Diciembre de 2026</span></div>'
           f'<div style="{rule};height:.8px"></div></div>')
    def pie(k):
        return ('<div style="position:absolute;left:56px;right:56px;bottom:30px;display:flex;justify-content:space-between;'
                'font-size:10.5px;color:#a89c93;border-top:.8px solid #d9cfc6;padding-top:6px">'
                f'<span>Integrio, creciendo juntos</span><span>Página {k}</span></div>')
    out = []
    mosaico = ('<div style="display:grid;grid-template-columns:1.3fr 1fr;grid-template-rows:1fr 1fr;gap:8px;height:470px">'
               f'<div class="ph" style="grid-row:span 2;background-image:url({foto(n, fx["portada"])});background-position:50% 35%"></div>'
               f'<div class="ph" style="background-image:url({foto(n, F[0]["f"])});background-position:{F[0]["pos"]}"></div>'
               f'<div class="ph" style="background-image:url({foto(n, F[3]["f"])});background-position:{F[3]["pos"]}"></div></div>')
    out.append(
        f'<section class="pg" id="c1" style="background:#fffdf9">{cab}'
        '<div style="position:absolute;left:56px;right:56px;top:92px;text-align:center">'
        '<div class="hb" style="font-size:14px;color:var(--terracota)">Edición especial de fin de año</div>'
        f'<div class="h" style="font-size:60px;line-height:1;color:var(--gris-osc);margin-top:2px;white-space:nowrap">{MASTHEAD}</div>'
        '<div style="display:flex;justify-content:space-between;align-items:center;font-size:12px;color:var(--gris);margin-top:10px;'
        'border-top:.8px solid var(--gris-osc);border-bottom:.8px solid var(--gris-osc);padding:6px 0">'
        f'<span>{e(n["aula"])}</span><span>Cierre del año 2026</span><span>Precio: un abrazo</span></div></div>'
        '<div style="position:absolute;left:56px;right:56px;top:236px">'
        f'<div class="h" style="font-size:36px;line-height:1.1">{e(n.get("titular", n["nombre"] + " cierra un año lleno de descubrimientos"))}</div>'
        f'<p style="font-size:13.5px;margin-top:8px;color:var(--gris);font-style:italic">{e(n.get("bajada", "Así vivió su año en Integrio: lo que exploró, lo que aprendió y lo que celebramos."))}</p></div>'
        f'<div style="position:absolute;left:56px;right:56px;top:356px">{mosaico}</div>'
        '<div style="position:absolute;left:56px;right:56px;top:846px">'
        '<div style="columns:2;column-gap:28px;column-rule:.8px solid #d9cfc6;text-align:justify;hyphens:auto">'
        '<p style="font-size:13.6px;line-height:1.65">'
        f'<span class="h" style="float:left;font-size:44px;line-height:.9;margin:4px 6px 0 0;color:var(--terracota)">{nom[0]}</span>'
        f'{e(n["recorrido"][1:])}</p></div></div>{pie(1)}</section>')
    exp = ''
    for x in F[:4]:
        exp += ('<div style="break-inside:avoid;margin-bottom:16px">'
                f'<div class="ph" style="height:215px;background-image:url({foto(n, x["f"])});background-position:{x["pos"]}"></div>'
                f'<div class="h" style="font-size:17px;margin-top:8px">{e(x["titulo"])}</div>'
                f'<p style="font-size:12px;line-height:1.5;margin-top:3px">{e(x["texto"])}</p>'
                f'<p style="font-size:10.5px;color:var(--terracota);margin-top:3px;font-weight:600">Fortalece: {e(", ".join(x["fortalece"]).lower().capitalize())}</p></div>')
    logros = ''.join(f'<p style="font-size:12.8px;line-height:1.5;margin-top:6px">• {e(l)}</p>' for l in n['logros'])
    tags = ''.join(f'<span class="tag" style="background:var(--rosa);color:var(--terracota)">{e(l)}</span>' for l in n['lenguajes'])
    out.append(
        f'<section class="pg" id="c2" style="background:#fffdf9">{cab}'
        '<div style="position:absolute;left:56px;right:56px;top:100px;bottom:70px;display:grid;grid-template-columns:1.55fr 1fr;gap:26px">'
        f'<div><div class="h" style="font-size:30px">Sus cien lenguajes</div><p style="font-size:12px;margin:2px 0 14px">Momentos del año en los que {nom} exploró, creó y se encontró con otros.</p>'
        f'<div style="columns:2;column-gap:20px">{exp}</div></div>'
        '<div style="border-left:.8px solid #d9cfc6;padding-left:22px;display:flex;flex-direction:column;justify-content:space-between">'
        f'<div><div class="h" style="font-size:22px;color:var(--terracota)">Lo que celebramos</div>{logros}<div style="margin-top:12px">{tags}</div></div>'
        f'<div style="background:var(--crema-am);padding:16px 16px 14px"><div class="hb" style="font-size:14px;color:#a8741f">En casa</div><p style="font-size:12.5px;line-height:1.5;margin-top:4px">{e(n["casa"])}</p></div>'
        '<div style="border-top:1.5px solid var(--gris-osc);border-bottom:1.5px solid var(--gris-osc);padding:14px 0">'
        f'<div class="hb" style="font-size:13px;color:var(--terracota)">Carta a {nom}</div>'
        f'<p style="font-size:15px;line-height:1.5;font-style:italic;margin-top:6px;color:var(--gris-osc)">{e(n["mensaje"])}</p>'
        '<p style="font-size:11.5px;margin-top:6px">Sus maestras</p></div>'
        '<div><div class="hb" style="font-size:13px;color:var(--gris-osc)">La familia responde</div>'
        '<div class="lineas"><i></i><i></i><i></i><i></i><i></i><i></i></div></div>'
        f'</div></div>{pie(2)}</section>')
    tag = ('<div style="width:330px;height:190px;border:1px dashed #cbbdb2;display:flex;overflow:hidden;background:#fff">'
           f'<div class="ph" style="width:130px;background-image:url({foto(n, fx["portada"])});background-position:50% 30%"></div>'
           '<div style="flex:1;padding:16px 16px 12px;position:relative">'
           '<div style="position:absolute;right:12px;top:12px;width:12px;height:12px;border-radius:50%;border:1.5px solid #cbbdb2"></div>'
           '<p style="font-size:10.5px;color:var(--terracota);font-weight:600;margin-right:22px">Noticias de un gran año</p>'
           f'<div class="h" style="font-size:30px;margin-top:4px">{nom}</div>'
           '<p style="font-size:10.5px;line-height:1.4;margin-top:6px">Edición especial de fin de año 2026, para leer en familia.</p>'
           '<div class="hb" style="position:absolute;left:16px;bottom:12px;display:flex;align-items:center;gap:6px;font-size:11px">'
           '<svg width="12" height="18" viewBox="0 0 100 150"><use href="#iso"/></svg>integrio</div></div></div>')
    out.append('<section class="pg" id="c3" style="background:#fff">'
               '<div style="position:absolute;left:56px;top:56px;font-size:12px;color:var(--gris)">Etiquetas para atar el informe enrollado. Recortar por la línea punteada y perforar el círculo.</div>'
               f'<div style="position:absolute;left:56px;top:96px;display:grid;grid-template-columns:1fr 1fr;gap:24px">{tag * 4}</div></section>')
    return ''.join(out)
