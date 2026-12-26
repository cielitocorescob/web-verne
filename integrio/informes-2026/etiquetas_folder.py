#!/usr/bin/env python3
"""Etiquetas para la portada del folder del informe final (10 x 6,8 cm, 8 por hoja A4).
Dos estilos: 1 (logo arriba, fondo claro) y 2 (panel terracota con bloques)."""
import os
D = os.path.dirname(os.path.abspath(__file__))
NINOS = ['Adrián', 'Alessandro', 'Álvaro', 'Carlos', 'Danna', 'Dayra', 'Emilio', 'Emilio',
         'Guillermo', 'Isabella', 'Mariano', 'Maryanna', 'Renzo', 'Salvador']
ISO = '<svg viewBox="0 0 100 150" style="{st}"><circle cx="50" cy="21" r="20" fill="{a}"/><rect x="6" y="50" width="88" height="27" rx="3" fill="{b}"/><path d="M9 84h82a3 3 0 0 1 3 3v61H74a24 24 0 0 0-48 0H6V87a3 3 0 0 1 3-3z" fill="{c}"/></svg>'

def tam(n, base):
    return f'{base}pt' if len(n) <= 7 else (f'{base-6}pt' if len(n) <= 8 else f'{base-11}pt')

def estilo1(n):
    iso = ISO.format(st='width:8mm;height:12mm', a='#f5bb4d', b='#bfd0b0', c='#538797')
    return f'''<div class="et e1">
<svg class="deco" viewBox="0 0 120 80" preserveAspectRatio="xMidYMid slice">
 <rect x="-6" y="62" width="22" height="22" rx="2" fill="#bfd0b0" transform="rotate(-12 5 73)"/><circle cx="114" cy="8" r="9" fill="#fde6bf"/>
 <path d="M104 80a12 12 0 0 1 24 0z" fill="#538797" opacity=".85"/><path d="M6 6l9 3-6 6z" fill="#c07a5a"/><circle cx="20" cy="74" r="2.4" fill="#f5bb4d"/></svg>
<div class="logo">{iso}<div><div class="marca">integrio</div><div class="lema">creciendo juntos</div></div></div>
<div class="nom" style="font-size:{tam(n,40)}">{n}</div>
<div class="tit">Recorrido de aprendizaje 2026</div></div>'''

def estilo2(n):
    iso = ISO.format(st='width:12mm;height:18mm', a='#f5bb4d', b='#bfd0b0', c='#fffcf8')
    return f'''<div class="et e2">
<div class="panel">
 <svg class="deco" viewBox="0 0 40 80" preserveAspectRatio="xMidYMid slice"><rect x="24" y="-4" width="14" height="14" rx="1.5" fill="#f5bb4d" transform="rotate(14 31 3)"/><circle cx="6" cy="74" r="7" fill="#538797"/><path d="M30 66l8 3-6 6z" fill="#bfd0b0"/></svg>
 {iso}<div class="marca2">integrio</div></div>
<div class="der"><div class="tit2">Recorrido de aprendizaje 2026</div>
 <div class="nom" style="font-size:{tam(n,34)}">{n}</div>
 <div class="tabs"><i style="background:#c07a5a"></i><i style="background:#f5bb4d"></i><i style="background:#bfd0b0"></i><i style="background:#538797"></i></div></div></div>'''

CSS = '''<style>
@font-face{font-family:'Andes Rounded';font-weight:900;src:url(../fonts-marca/AndesRounded-Black.otf)}
@font-face{font-family:'Andes Rounded';font-weight:700;src:url(../fonts-marca/AndesRounded-Bold.otf)}
@font-face{font-family:'Poppins';font-weight:400;src:url(fonts/Poppins-400.woff2)}
@font-face{font-family:'Poppins';font-weight:500;src:url(fonts/Poppins-500.woff2)}
@page{size:210mm 297mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{font-family:'Poppins';color:#3f3b38}
.hoja{width:210mm;height:297mm;padding:22.5mm 25mm;display:grid;grid-template-columns:repeat(2,80mm);grid-auto-rows:120mm;gap:0;justify-content:center;align-content:start;page-break-after:always}
.hoja.h{grid-template-columns:repeat(2,100mm);grid-auto-rows:68mm;padding:12.5mm 0}
.et{position:relative;width:100mm;height:68mm;overflow:hidden;outline:.25mm dashed #aaa;outline-offset:0}
.deco{position:absolute;inset:0;width:100%;height:100%}
.e1{background:#fffcf8;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.e1 .logo{position:relative;display:flex;align-items:center;gap:2.5mm;text-align:left}
.marca{font-family:'Andes Rounded';font-weight:700;font-size:15pt;line-height:1;color:#c07a5a}
.lema{font-size:7pt;font-weight:500;color:#c07a5a;margin-top:.5mm}
.e1 .nom{position:relative;font-family:'Andes Rounded';font-weight:900;color:#3f3b38;line-height:1;margin-top:5mm}
.e1 .tit{position:relative;font-size:9pt;margin-top:3.5mm;padding-top:2.5mm;border-top:.4mm solid #c07a5a}
.e2{display:flex;background:#fff}
.e2 .panel{position:relative;width:33mm;background:#c07a5a;display:flex;flex-direction:column;align-items:center;justify-content:center}
.e2 .panel svg:not(.deco){position:relative}
.marca2{position:relative;font-family:'Andes Rounded';font-weight:700;font-size:11pt;color:#fff;margin-top:2.5mm}
.der{flex:1;display:flex;flex-direction:column;justify-content:center;padding:0 6mm}
.tit2{font-size:8.5pt;font-weight:500;color:#c07a5a}
.e2 .nom{font-family:'Andes Rounded';font-weight:900;color:#3f3b38;line-height:1;margin-top:2.5mm}
.tabs{display:flex;gap:1.5mm;margin-top:5mm}.tabs i{width:9mm;height:2.2mm;border-radius:1.1mm}
</style>'''

def doc(items, titulo):
    pags = [items[i:i + 8] for i in range(0, len(items), 8)]
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{titulo}</title>{CSS}</head><body>'
            + ''.join(f'<section class="hoja h">{"".join(p)}</section>' for p in pags) + '</body></html>')

if __name__ == '__main__':
    open(f'{D}/folder-propuestas.html', 'w').write(doc([estilo1('Renzo'), estilo2('Renzo'), estilo1('Alessandro'), estilo2('Alessandro'), estilo1('Dayra'), estilo2('Dayra'), estilo1('Guillermo'), estilo2('Guillermo')], 'Integrio, propuestas de etiqueta de folder'))
    open(f'{D}/folder-1.html', 'w').write(doc([estilo1(n) for n in NINOS], 'Integrio, etiquetas de folder, propuesta 1'))
    open(f'{D}/folder-2.html', 'w').write(doc([estilo2(n) for n in NINOS], 'Integrio, etiquetas de folder, propuesta 2'))
    print('ok')
