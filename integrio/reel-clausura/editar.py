#!/usr/bin/env python3
# Reel recap del cierre del año 2026: zoom suave sin temblor y fundidos.
# Antes: node ../reel-motor/textos.js .  y  node ../reel-motor/cierre.js cierre.html out/cierre 4
# Las fotos y videos de los niños viven en fotos/ y videos/ (no se suben al repositorio).
import sys; sys.path.insert(0, '../reel-motor')
from motor import Foto, Video, Cierre, render
V, F = 'videos/', 'fotos/'
tomas = [
    Video(V + 'decor.mov',      0.4, 3.4, vel=0.75, texto=0),
    Video(V + 'boletines.mov',  1.0, 3.8),
    Video(V + 'muestra.mov',    4.6, 7.6, texto=2),
    Video(V + 'cuadro.mov',     0.4, 2.5, vel=0.75),
    Video(V + 'show.mov',       0.8, 4.3, texto=4),
    Video(V + 'burbujas.mov',   2.4, 5.9, texto=5),
    Foto(F + 'maryanna-burbujas.jpg', 2.8, 'in', 0.06, (0.42, 0.5)),
    Video(V + 'paracaidas.mov', 0.4, 3.9, texto=7),
    Foto(F + 'monstruos.jpg',   2.7, 'out', 0.06, (0.5, 0.5)),
    Video(V + 'panuelos.mov',   6.0, 9.2),
    Foto(F + 'gallina.jpg',     2.7, 'in', 0.06, (0.46, 0.5)),
    Foto(F + 'renzo.jpg',       3.0, 'in', 0.05, (0.43, 0.55), texto=11),
    Foto(F + 'maryanna.jpg',    2.4, 'out', 0.05, (0.45, 0.5)),
    Foto(F + 'dayra.jpg',       2.4, 'in', 0.05, (0.44, 0.55)),
    Foto(F + 'alvaro.jpg',      2.4, 'out', 0.05, (0.47, 0.55)),
    Foto(F + 'adrian.jpg',      2.4, 'in', 0.05, (0.45, 0.6)),
    Foto(F + 'carlos.jpg',      2.4, 'out', 0.05, (0.46, 0.55)),
    Video(V + 'salida.mov',     0.05, 2.4),
    Foto(F + 'tira.jpg',        3.0, 'in', 0.06, (0.5, 0.48), texto=19),
    Video(V + 'grupal.mov',     4.0, 8.2, texto=20),
    Cierre('out/cierre'),
]

# Colorimetría: el material del celular sale lavado bajo el toldo azul.
# Curva en S suave, más saturación, un toque cálido y negros un poco más firmes.
import numpy as np
from PIL import Image
x = np.arange(256) / 255.0
curva = x - 0.35 * np.sin(2 * np.pi * x) / (2 * np.pi)  # S suave: más contraste en medios
curva = np.clip((curva - 0.02) / 0.98, 0, 1)             # negros un poco más firmes
LUT = [np.clip(curva * k * 255, 0, 255).astype(np.uint8) for k in (1.035, 1.0, 0.95)]

def grade(im):
    a = np.asarray(im.convert('RGB'))
    a = np.stack([LUT[c][a[..., c]] for c in range(3)], -1).astype(np.float32)
    lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
    a = lum[..., None] + (a - lum[..., None]) * 1.22
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

for s in tomas:
    if not isinstance(s, Cierre):
        s.cuadro = (lambda f: (lambda t: grade(f(t))))(s.cuadro)

if __name__ == '__main__' and len(sys.argv) > 1:   # python3 editar.py prueba -> cuadros de muestra
    import os; os.makedirs('out/prueba', exist_ok=True)
    for i, s in enumerate(tomas[:-1]):
        f = s.cuadro.__closure__[0].cell_contents
        antes, despues = f(s.dur / 2).convert('RGB'), grade(f(s.dur / 2))
        lado = Image.new('RGB', (1080, 960)); lado.paste(antes.resize((540, 960)), (0, 0)); lado.paste(despues.resize((540, 960)), (540, 0))
        lado.save(f'out/prueba/{i:02d}.jpg', quality=80)
    sys.exit()
render(tomas, 'out/capas', 'out/integrio-reel-cierre-2026.mp4')
