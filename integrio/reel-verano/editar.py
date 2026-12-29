#!/usr/bin/env python3
# Reel promocional de los Talleres de verano 2027 (sin precio: se ve por WhatsApp).
# Antes: node ../reel-motor/textos.js .  y  node ../reel-motor/cierre.js cierre.html out/cierre 4
import sys; sys.path.insert(0, '../reel-motor')
from motor import Foto, Cierre, render
from extras import grade, Polaroids
F = '../talleres-verano/fotos/'
tomas = [
    Foto(F + 'nina-arena.jpg', 3.4, 'in',  0.06, (0.5, 0.45), texto=0),
    Foto(F + 'agua.jpg',       2.8, 'out', 0.06, (0.5, 0.5),  texto=1),
    Foto(F + 'dino.jpg',       2.8, 'in',  0.06, (0.5, 0.45), texto=2),
    Foto(F + 'bebe-arroz.jpg', 2.9, 'out', 0.06, (0.5, 0.5),  texto=3),
    Polaroids([(F + 'espuma.jpg', 0.5, 0.5, 0.95), (F + 'trasvase.jpg', 0.45, 0.5, 0.95),
               (F + 'arte-hojas.jpg', 0.5, 0.45, 0.95), (F + 'pintura.jpg', 0.5, 0.5, 0.95)], texto=4),
    Foto(F + 'movimiento.jpg', 3.0, 'in',  0.06, (0.5, 0.55), texto=5),
    Cierre('out/cierre'),
]
for s in tomas:
    if isinstance(s, Foto): s.cuadro = (lambda f: (lambda t: grade(f(t))))(s.cuadro)
render(tomas, 'out/capas', 'out/integrio-reel-talleres-verano-2027.mp4')
