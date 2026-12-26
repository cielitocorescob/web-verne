#!/usr/bin/env python3
"""Etiquetas para atar el boletín enrollado: 8 por hoja A4, con línea de corte.
Formas geométricas de la marca (círculo, barra y arco del isotipo) en color."""
import os
D = os.path.dirname(os.path.abspath(__file__))
NINOS = ['Adrián', 'Alessandro', 'Álvaro', 'Carlos', 'Danna', 'Dayra', 'Emilio', 'Emilio',
         'Guillermo', 'Isabella', 'Mariano', 'Maryanna', 'Renzo', 'Salvador']
# fondo de la franja, color de acento
PALETA = [('#fde6bf', '#c07a5a'), ('#e8f0f2', '#538797'), ('#edf2e8', '#94a883'), ('#f8ece4', '#c07a5a')]
AM, VE, TE, TC = '#f5bb4d', '#bfd0b0', '#538797', '#c07a5a'

def etiqueta(nombre, k):
    fondo, acento = PALETA[k % len(PALETA)]
    tam = '31pt' if len(nombre) <= 7 else ('27pt' if len(nombre) <= 8 else '23pt')
    return f'''<div class="et">
<div class="franja" style="background:{fondo}">
 <svg width="30mm" height="45mm" viewBox="0 0 100 150"><circle cx="50" cy="21" r="20" fill="{AM}"/><rect x="6" y="50" width="88" height="27" rx="3" fill="{VE}"/><path d="M9 84h82a3 3 0 0 1 3 3v61H74a24 24 0 0 0-48 0H6V87a3 3 0 0 1 3-3z" fill="{TE}"/></svg>
</div>
<svg style="position:absolute;right:13mm;top:4mm" width="6mm" height="6mm" viewBox="0 0 10 10"><path d="M1 1l8 3-6 5z" fill="{TC}"/></svg>
<svg style="position:absolute;right:20mm;bottom:5mm" width="4.5mm" height="4.5mm" viewBox="0 0 10 10"><rect x="1" y="1" width="8" height="8" rx="1" fill="{AM}" transform="rotate(14 5 5)"/></svg>
<svg style="position:absolute;right:7mm;bottom:6mm" width="4mm" height="4mm" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4.5" fill="{TE}"/></svg>
<div class="hoyo"></div>
<div class="txt">
 <div class="cab" style="color:{acento}">Noticias de un gran año</div>
 <div class="nom" style="font-size:{tam}">{nombre}</div>
 <div class="sub">Edición especial de fin de año 2026</div>
</div></div>'''

items = [etiqueta(n, k) for k, n in enumerate(NINOS)]
paginas = [items[i:i + 8] for i in range(0, len(items), 8)]
html = '''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Integrio, etiquetas del boletín</title><style>
@font-face{font-family:'Andes Rounded';font-weight:900;src:url(../fonts-marca/AndesRounded-Black.otf)}
@font-face{font-family:'Andes Rounded';font-weight:700;src:url(../fonts-marca/AndesRounded-Bold.otf)}
@font-face{font-family:'Poppins';font-weight:400;src:url(fonts/Poppins-400.woff2)}
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Poppins';color:#3f3b38}
.hoja{width:210mm;height:297mm;padding:14mm 13mm;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);page-break-after:always;align-content:start}
.et{position:relative;height:67mm;border:.25mm dashed #aaa;display:flex;overflow:hidden;background:#fff}
.franja{width:28mm;flex:none;display:flex;align-items:center;justify-content:center}
.franja svg{width:15mm;height:22.5mm}
.conf{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.hoyo{position:absolute;right:5mm;top:5mm;width:4.5mm;height:4.5mm;border-radius:50%;border:.3mm solid #3f3b38;background:#fff}
.txt{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 7mm 0 6mm}
.cab{font-family:'Andes Rounded';font-weight:700;font-size:10pt}
.nom{font-family:'Andes Rounded';font-weight:900;line-height:1.02;margin-top:2mm;color:#3f3b38}
.sub{font-size:7.5pt;margin-top:2.5mm}
</style></head><body>
''' + ''.join(f'<section class="hoja">{"".join(p)}</section>' for p in paginas) + '</body></html>'
open(f'{D}/etiquetas.html', 'w').write(html)
print('ok', len(items), 'etiquetas en', len(paginas), 'hojas')
