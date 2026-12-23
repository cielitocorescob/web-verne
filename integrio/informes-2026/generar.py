#!/usr/bin/env python3
"""Genera los informes de aprendizaje 2026 de Integrio en dos formatos (A y B).
Uso: python3 generar.py <id_nino> [A|B|AB]
Lee datos/ninos.json (textos) y datos/fotos.json (fotos y descripciones por niño).
Escribe html/<id>-<formato>.html; render.js los pasa a PNG y PDF A4."""
import json, sys, os, html
D = os.path.dirname(os.path.abspath(__file__))
ninos = {n['id']: n for n in json.load(open(f'{D}/datos/ninos.json'))['ninos']}
fotos = json.load(open(f'{D}/datos/fotos.json'))
e = html.escape

HEAD = '''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{t}</title><style>
@font-face{{font-family:'Andes Rounded';font-weight:900;src:url(../../fonts-marca/AndesRounded-Black.otf)}}
@font-face{{font-family:'Andes Rounded';font-weight:700;src:url(../../fonts-marca/AndesRounded-Bold.otf)}}
@font-face{{font-family:'Poppins';font-weight:400;src:url(../fonts/Poppins-400.woff2)}}
@font-face{{font-family:'Poppins';font-weight:500;src:url(../fonts/Poppins-500.woff2)}}
@font-face{{font-family:'Poppins';font-weight:600;src:url(../fonts/Poppins-600.woff2)}}
@page{{size:210mm 297mm;margin:0}}
:root{{--terracota:#c07a5a;--amarillo:#f5bb4d;--teal:#538797;--verde:#bfd0b0;--verde-osc:#94a883;--crema:#fffcf8;--crema-am:#fde6bf;--rosa:#f8ece4;--gris:#5b5957;--gris-osc:#3f3b38}}
*{{box-sizing:border-box;margin:0;padding:0}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{background:#e9e4de}}
.pg{{position:relative;width:794px;height:1123px;overflow:hidden;background:var(--crema);color:var(--gris);font-family:'Poppins',sans-serif;margin:0 auto 30px;page-break-after:always}}
@media print{{body{{background:none}}.pg{{margin:0}}}}
.h{{font-family:'Andes Rounded';font-weight:900;line-height:1.04;color:var(--gris-osc)}}
.hb{{font-family:'Andes Rounded';font-weight:700}}
.ph{{background-size:cover;background-position:center}}
p{{font-size:14.5px;line-height:1.65}}
.tag{{display:inline-block;font-size:11.5px;font-weight:500;padding:4px 11px 3px;border-radius:20px;margin:0 5px 6px 0}}
.lineas i{{display:block;height:34px;border-bottom:1.3px solid #e3d3c7}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
<symbol id="iso" viewBox="0 0 100 150"><circle cx="50" cy="21" r="20" fill="#f5bb4d"/><rect x="6" y="50" width="88" height="27" rx="3" fill="#bfd0b0"/><path d="M9 84h82a3 3 0 0 1 3 3v61H74a24 24 0 0 0-48 0H6V87a3 3 0 0 1 3-3z" fill="#538797"/></symbol>
<symbol id="isob" viewBox="0 0 100 150"><g fill="#fff"><circle cx="50" cy="21" r="20"/><rect x="6" y="50" width="88" height="27" rx="3"/><path d="M9 84h82a3 3 0 0 1 3 3v61H74a24 24 0 0 0-48 0H6V87a3 3 0 0 1 3-3z"/></g></symbol>
<symbol id="ok" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="casa" viewBox="0 0 24 24"><path d="M3.5 11L12 4l8.5 7M6 9.5V20h12V9.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</defs></svg>
'''

def foto(n, f):
    return f'../fotos/{n["id"]}/{f}'

def pie(n, num, color='var(--terracota)'):
    return f'''<div style="position:absolute;left:64px;right:64px;bottom:34px;display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#a89c93">
<span style="display:flex;align-items:center;gap:8px"><svg width="12" height="18" viewBox="0 0 100 150"><use href="#iso"/></svg>Integrio, creciendo juntos</span>
<span>{e(n["nombre"])}, recorrido de aprendizaje 2026</span><span style="color:{color};font-weight:600">{num}</span></div>'''

def carta(n):
    o = n['pronombre']
    return (f'Este cuaderno reúne momentos del año de {n["nombre"]} en Integrio. Cada fotografía y cada palabra '
            f'hacen visible su manera de aprender: sus preguntas, sus descubrimientos y los vínculos que construyó. '
            f'Es para que lo guarden en familia y lo miren junto a {"ella" if o=="a" else "él"}.')

# ---------------- FORMATO A: documentación, sobrio y editorial ----------------
def formato_a(n, fx):
    F = fx['fotos']; nom = e(n['nombre'])
    out = []
    # 1 portada
    out.append(f'''<section class="pg" id="a1">
<svg style="position:absolute;left:0;top:0" width="794" height="1123"><g opacity=".8">
<rect x="640" y="70" width="46" height="46" rx="5" fill="#f3e3d8" transform="rotate(14 663 93)"/><circle cx="700" cy="1040" r="22" fill="#e7efe1"/><path d="M700 960l60 22-48 46z" fill="#fde6bf"/></g></svg>
<div style="position:absolute;left:64px;top:70px;display:flex;align-items:center;gap:10px" class="hb"><svg width="26" height="39" viewBox="0 0 100 150"><use href="#iso"/></svg><span style="font-size:22px;color:var(--gris-osc)">integrio</span></div>
<div class="ph" style="position:absolute;left:64px;right:64px;top:170px;height:610px;border-radius:999px 999px 26px 26px;background-image:url({foto(n,fx["portada"])});background-position:50% 35%"></div>
<div style="position:absolute;left:64px;right:64px;top:820px">
<span class="tag" style="background:var(--rosa);color:var(--terracota);font-size:13px">Recorrido de aprendizaje 2026</span>
<div class="h" style="font-size:96px;margin-top:10px;color:var(--terracota)">{nom}</div>
<p style="font-size:16px;margin-top:10px;color:var(--gris-osc)">{e(n["aula"])}<br>Informe del IV bimestre</p></div>
</section>''')
    # 2 carta + recorrido
    out.append(f'''<section class="pg" id="a2">
<div style="position:absolute;left:64px;right:64px;top:70px">
<div class="hb" style="font-size:15px;color:var(--terracota)">Querida familia</div>
<p style="margin-top:10px;font-size:15px;color:var(--gris-osc)">{carta(n)}</p>
<div style="height:2px;background:var(--rosa);margin:34px 0"></div>
<div class="h" style="font-size:44px">Su recorrido</div>
<p style="margin-top:18px;font-size:15.5px;line-height:1.75">{e(n["recorrido"])}</p>
</div>
<div class="ph" style="position:absolute;left:64px;right:64px;bottom:80px;height:440px;border-radius:22px;background-image:url({foto(n,F[0]["f"])});background-position:{F[0]["pos"]}"></div>
{pie(n,2)}</section>''')
    # 3 lenguajes: 4 experiencias
    cards = ''
    for k, x in enumerate(F[:4]):
        tags = ''.join(f'<span class="tag" style="background:var(--rosa);color:var(--terracota)">{e(t)}</span>' for t in x['fortalece'])
        cards += f'''<div><div class="ph" style="height:250px;border-radius:{"999px 999px 18px 18px" if k%3==0 else "18px"};background-image:url({foto(n,x["f"])});background-position:{x["pos"]}"></div>
<div class="h" style="font-size:20px;margin-top:14px">{e(x["titulo"])}</div>
<p style="font-size:12.8px;line-height:1.55;margin-top:6px">{e(x["texto"])}</p><div style="margin-top:8px">{tags}</div></div>'''
    out.append(f'''<section class="pg" id="a3">
<div style="position:absolute;left:64px;right:64px;top:64px"><div class="h" style="font-size:44px">Sus cien lenguajes</div>
<p style="margin-top:6px;font-size:13.5px">Momentos en los que {nom} exploró, creó y se encontró con otros.</p></div>
<div style="position:absolute;left:64px;right:64px;top:170px;display:grid;grid-template-columns:1fr 1fr;gap:26px 30px">{cards}</div>
{pie(n,3)}</section>''')
    # 4 logros, casa, mensaje y familia
    logros = ''.join(f'<div style="display:flex;gap:12px;align-items:flex-start;margin-top:12px"><span style="flex:none;width:26px;height:26px;border-radius:50%;background:var(--verde);color:#fff;display:flex;align-items:center;justify-content:center"><svg width="15" height="15"><use href="#ok"/></svg></span><p style="font-size:14.5px;padding-top:2px">{e(l)}</p></div>' for l in n['logros'])
    out.append(f'''<section class="pg" id="a4">
<div style="position:absolute;left:64px;right:64px;top:64px;bottom:96px;display:flex;flex-direction:column;justify-content:space-between">
<div><div class="h" style="font-size:36px">Lo que celebramos</div>{logros}
<div style="display:flex;flex-wrap:wrap;margin-top:22px">{"".join(f'<span class="tag" style="background:#edf2e8;color:#6f8560;font-size:12.5px">{e(l)}</span>' for l in n["lenguajes"])}</div></div>
<div style="background:var(--rosa);border-radius:20px;padding:24px 28px;display:flex;gap:16px">
<svg width="30" height="30" style="flex:none;color:var(--terracota)"><use href="#casa"/></svg>
<div><div class="hb" style="font-size:16px;color:var(--terracota)">Para seguir acompañando en casa</div><p style="margin-top:6px;font-size:14px">{e(n["casa"])}</p></div></div>
<div style="border-left:3px solid var(--amarillo);padding-left:20px">
<div class="hb" style="font-size:15px;color:var(--gris-osc)">Un mensaje para {nom}</div>
<p style="margin-top:6px;font-size:17px;font-style:italic;color:var(--gris-osc)">{e(n["mensaje"])}</p>
<p style="margin-top:6px;font-size:12.5px">Sus maestras</p></div>
<div><div class="hb" style="font-size:15px;color:var(--gris-osc)">Y ustedes, ¿qué le quieren decir?</div>
<p style="font-size:12.5px;margin-top:2px">Un espacio para que la familia escriba a {nom}.</p>
<div class="lineas" style="margin-top:6px"><i></i><i></i><i></i><i></i><i></i></div></div>
<div style="display:flex;gap:60px;margin-top:10px;font-size:12px">
<div style="flex:1;border-top:1.3px solid var(--gris);padding-top:6px">Maestra del aula</div><div style="flex:1;border-top:1.3px solid var(--gris);padding-top:6px">Dirección</div></div>
</div>{pie(n,4)}</section>''')
    return ''.join(out)

# ---------------- FORMATO B: historia de aprendizaje, bloques de color ----------------
def formato_b(n, fx):
    F = fx['fotos']; nom = e(n['nombre'])
    out = []
    out.append(f'''<section class="pg" id="b1" style="background:var(--terracota);color:#fff">
<svg style="position:absolute;left:0;top:0" width="794" height="1123"><g>
<rect x="60" y="80" width="70" height="70" rx="7" fill="#f5bb4d" transform="rotate(-10 95 115)"/><circle cx="700" cy="140" r="46" fill="#538797"/>
<path d="M650 900l90 32-70 70z" fill="#bfd0b0"/><rect x="40" y="980" width="120" height="44" rx="6" fill="#d9967a" transform="rotate(8 100 1002)"/><circle cx="740" cy="1060" r="26" fill="#f5bb4d"/></g></svg>
<div style="position:absolute;left:0;right:0;top:120px;text-align:center">
<div style="width:430px;height:430px;margin:0 auto;border-radius:50%;padding:14px;background:var(--amarillo)"><div class="ph" style="width:100%;height:100%;border-radius:50%;background-image:url({foto(n,fx["portada"])});background-position:50% 30%"></div></div>
<p class="hb" style="font-size:20px;margin-top:46px;opacity:.95">Mi recorrido 2026</p>
<div class="h" style="color:#fff;font-size:110px;margin-top:6px">{nom}</div>
<p style="font-size:16px;margin-top:12px">{e(n["aula"])}, informe del IV bimestre</p></div>
<div style="position:absolute;left:0;right:0;bottom:56px;display:flex;justify-content:center;align-items:center;gap:10px" class="hb"><svg width="22" height="33" viewBox="0 0 100 150"><use href="#isob"/></svg><span style="font-size:20px">integrio</span></div>
</section>''')
    out.append(f'''<section class="pg" id="b2">
<div style="position:absolute;left:0;right:0;top:0;height:460px;background:var(--rosa)"></div>
<div style="position:absolute;left:64px;top:64px;width:360px"><span class="tag" style="background:#fff;color:var(--terracota)">Para la familia</span>
<p style="margin-top:14px;font-size:14px;color:var(--gris-osc)">{carta(n)}</p></div>
<div class="ph" style="position:absolute;right:64px;top:64px;width:290px;height:370px;border-radius:22px;border:8px solid #fff;background-image:url({foto(n,F[0]["f"])});background-position:{F[0]["pos"]}"></div>
<div style="position:absolute;left:64px;right:64px;top:520px">
<div class="h" style="font-size:42px">Así vivió <span style="color:var(--terracota)">este año</span></div>
<p style="margin-top:22px;font-size:18px;line-height:1.85;color:var(--gris-osc)">{e(n["recorrido"])}</p>
<div style="margin-top:24px">{"".join(f'<span class="tag" style="background:var(--crema-am);color:#a8741f;font-size:12.5px">{e(l)}</span>' for l in n["lenguajes"])}</div></div>
{pie(n,2)}</section>''')
    colores = [('var(--teal)', '#e8f0f2'), ('#c8902a', '#fdf1da'), ('#6f8560', '#edf2e8')]
    resto = ''
    for k, x in enumerate(F[1:4]):
        c, bg = colores[k]
        resto += f'''<div style="display:grid;grid-template-columns:190px 1fr;gap:20px;background:{bg};border-radius:20px;padding:14px;align-items:center">
<div class="ph" style="height:150px;border-radius:14px;background-image:url({foto(n,x["f"])});background-position:{x["pos"]}"></div>
<div><div class="h" style="font-size:20px;color:{c}">{e(x["titulo"])}</div><p style="font-size:12.8px;line-height:1.55;margin-top:6px">{e(x["texto"])}</p>
<p style="font-size:11.5px;margin-top:6px;color:{c};font-weight:600">Fortalece: {e(", ".join(x["fortalece"]).lower().capitalize())}</p></div></div>'''
    x = F[0]
    out.append(f'''<section class="pg" id="b3">
<div style="position:absolute;left:64px;right:64px;top:60px"><div class="h" style="font-size:40px">Historias para contar</div></div>
<div style="position:absolute;left:64px;right:64px;top:130px;display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:center">
<div class="ph" style="height:300px;border-radius:999px 999px 20px 20px;background-image:url({foto(n,x["f"])});background-position:{x["pos"]}"></div>
<div><div class="hb" style="font-size:13px;color:var(--terracota)">Lo que vimos</div><div class="h" style="font-size:26px;margin-top:4px">{e(x["titulo"])}</div>
<p style="font-size:13.5px;margin-top:8px">{e(x["texto"])}</p>
<div class="hb" style="font-size:13px;color:var(--terracota);margin-top:14px">Lo que aprende</div>
<div style="margin-top:6px">{"".join(f'<span class="tag" style="background:var(--rosa);color:var(--terracota)">{e(t)}</span>' for t in x["fortalece"])}</div></div></div>
<div style="position:absolute;left:64px;right:64px;top:460px;display:flex;flex-direction:column;gap:16px">{resto}</div>
{pie(n,3)}</section>''')
    logros = ''.join(f'<div style="background:{bg};border-radius:20px;padding:26px 22px 30px"><div class="h" style="font-size:44px;color:{c}">{k+1}</div><p style="font-size:13.5px;margin-top:8px;color:var(--gris-osc)">{e(l)}</p></div>'
                     for k, (l, (c, bg)) in enumerate(zip(n['logros'], [('var(--terracota)', 'var(--rosa)'), ('var(--teal)', '#e8f0f2'), ('#6f8560', '#edf2e8')])))
    out.append(f'''<section class="pg" id="b4">
<div style="position:absolute;left:64px;right:64px;top:60px;bottom:96px;display:flex;flex-direction:column;justify-content:space-between"><div><div class="h" style="font-size:40px">Lo que celebramos</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px">{logros}</div></div>
<div style="background:var(--amarillo);border-radius:22px;padding:24px 28px;color:var(--gris-osc)">
<div class="hb" style="font-size:16px">En casa pueden…</div><p style="margin-top:6px;font-size:14.5px">{e(n["casa"])}</p></div>
<div style="text-align:center;padding:0 30px">
<div class="h" style="font-size:26px;color:var(--terracota)">Para {nom}</div>
<p style="margin-top:8px;font-size:17px;font-style:italic;color:var(--gris-osc)">{e(n["mensaje"])}</p></div>
<div style="border:1.5px dashed #e0c9ba;border-radius:20px;padding:20px 26px">
<div class="hb" style="font-size:14px;color:var(--gris-osc)">La familia escribe</div>
<div class="lineas"><i></i><i></i><i></i><i></i><i></i></div></div>
<div style="display:flex;gap:60px;font-size:12px">
<div style="flex:1;border-top:1.3px solid var(--gris);padding-top:6px">Maestra del aula</div><div style="flex:1;border-top:1.3px solid var(--gris);padding-top:6px">Dirección</div></div>
</div>{pie(n,4)}</section>''')
    return ''.join(out)

if __name__ == '__main__':
    nid = sys.argv[1]; fmts = sys.argv[2] if len(sys.argv) > 2 else 'AB'
    n, fx = ninos[nid], fotos[nid]
    os.makedirs(f'{D}/html', exist_ok=True)
    for fm in fmts:
        from formato_c import formato_c
        body = {'A': formato_a, 'B': formato_b, 'C': formato_c}[fm](n, fx)
        open(f'{D}/html/{nid}-{fm}.html', 'w').write(HEAD.format(t=f'Integrio, informe {n["nombre"]} {fm}') + body + '</body></html>')
        print('ok', nid, fm)
