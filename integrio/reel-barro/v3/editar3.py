#!/usr/bin/env python3
# Reel "Manos en la tierra" v3: ritmo pausado, zoom suave sin temblor, fundidos.
# Uso: python3 editar3.py IMG_9111.mov   (clip de 60 cps, se ralentiza sin saltos)
import sys; sys.path.insert(0, '../../reel-motor')
from motor import Foto, Video, Cierre, render
V2 = sys.argv[1]; F = '../fotos/'
tomas = [
    Foto(F + 'sonrisa.jpg',   3.4, 'in',  0.06, (0.5, 0.45), texto=0),
    Video(V2, 2.9, 5.1, vel=0.6, texto=1),
    Foto(F + 'frasco.jpg',    3.3, 'out', 0.06, (0.55, 0.5), texto=2),
    Foto(F + 'barro-dos.jpg', 3.2, 'in',  0.06, (0.5, 0.55), texto=3),
    Foto(F + 'vierte.jpg',    3.0, 'out', 0.05, (0.5, 0.5)),
    Foto(F + 'grupo.jpg',     3.6, 'in',  0.06, (0.5, 0.5), deriva=(0.03, 0), texto=5),
    Foto(F + 'mirada.jpg',    3.4, 'out', 0.06, (0.5, 0.45), texto=6),
    Cierre('out/cierre3'),
]
render(tomas, 'out/capas', 'out/integrio-reel-manos-en-la-tierra-v3.mp4')
