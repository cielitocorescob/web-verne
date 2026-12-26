#!/usr/bin/env python3
"""Etiquetas para atar el boletín enrollado: 8 por hoja A4, con línea de corte."""
import os
D = os.path.dirname(os.path.abspath(__file__))
NINOS = [('Mariano', 'Aula de 1 año'), ('Alessandro', 'Aula de 2 años'), ('Maryanna', 'Aula de 2 años'),
         ('Adrián', 'Aula de 2 años'), ('Dayra', 'Aula de 2 años'), ('Isabella', 'Aula de 2 años'),
         ('Emilio', 'Aula de 2 años'), ('Álvaro', 'Aula de 2 años'), ('Salvador', 'Aula de 2 años'),
         ('Renzo', 'Aula de 2 años'), ('Danna', 'Aula de 2 años'), ('Carlos', 'Aula de 2 años'),
         ('Guillermo', 'Aula de 1 año')]
EN_BLANCO = 3  # para completar a mano si hace falta

def etiqueta(nombre, aula):
    nom = nombre or '&nbsp;'
    linea = '' if nombre else '<div style="border-bottom:.3mm solid #111;width:62mm;margin:2mm auto 0"></div>'
    return f'''<div class="et">
<div class="hoyo"></div>
<div class="cab">Noticias de un gran año</div>
<div class="sub">Edición especial de fin de año 2026</div>
<div class="nom" style="{'' if nombre else 'height:13mm'}">{nom if nombre else ''}</div>{linea}
<div class="aula">{aula or 'Aula'}</div>
<div class="pie"><svg width="9" height="13.5" viewBox="0 0 100 150"><use href="#iso"/></svg>integrio, creciendo juntos</div>
</div>'''

items = [etiqueta(n, a) for n, a in NINOS] + [etiqueta('', '') for _ in range(EN_BLANCO)]
paginas = [items[i:i + 8] for i in range(0, len(items), 8)]
html = '''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Integrio, etiquetas del boletín</title><style>
@font-face{font-family:'Andes Rounded';font-weight:900;src:url(../fonts-marca/AndesRounded-Black.otf)}
@font-face{font-family:'Andes Rounded';font-weight:700;src:url(../fonts-marca/AndesRounded-Bold.otf)}
@font-face{font-family:'Poppins';font-weight:400;src:url(fonts/Poppins-400.woff2)}
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font-family:'Poppins';color:#111}
.hoja{width:210mm;height:297mm;padding:14mm 13mm;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);gap:0;page-break-after:always}
.et{position:relative;border:.25mm dashed #999;text-align:center;padding:9mm 8mm 6mm;display:flex;flex-direction:column;justify-content:center}
.hoyo{position:absolute;left:5mm;top:5mm;width:4.5mm;height:4.5mm;border-radius:50%;border:.3mm solid #111}
.cab{font-family:'Andes Rounded';font-weight:900;font-size:13pt;border-top:.5mm solid #111;border-bottom:.25mm solid #111;padding:1.2mm 0 .8mm}
.sub{font-size:7pt;margin-top:1.2mm}
.nom{font-family:'Andes Rounded';font-weight:900;font-size:36pt;line-height:1;margin-top:4mm}
.aula{font-size:8.5pt;margin-top:2mm}
.pie{display:flex;align-items:center;justify-content:center;gap:1.5mm;font-family:'Andes Rounded';font-weight:700;font-size:7.5pt;margin-top:5mm}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs><symbol id="iso" viewBox="0 0 100 150"><circle cx="50" cy="21" r="20" fill="#f5bb4d"/><rect x="6" y="50" width="88" height="27" rx="3" fill="#bfd0b0"/><path d="M9 84h82a3 3 0 0 1 3 3v61H74a24 24 0 0 0-48 0H6V87a3 3 0 0 1 3-3z" fill="#538797"/></symbol></defs></svg>
''' + ''.join(f'<section class="hoja">{"".join(p)}</section>' for p in paginas) + '</body></html>'
open(f'{D}/etiquetas.html', 'w').write(html)
print('ok', len(items), 'etiquetas en', len(paginas), 'hojas')
