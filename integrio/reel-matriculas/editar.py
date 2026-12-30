#!/usr/bin/env python3
# Reel de matrículas 2027: vacantes abiertas y cupos limitados (sin precios).
# Antes: node ../reel-motor/textos.js .  y  node ../reel-motor/cierre.js cierre.html out/cierre 4
import sys; sys.path.insert(0, '../reel-motor')
from motor import Foto, Cierre, render
from extras import grade, Polaroids
C, T = '../campana-2027/fotos/', '../talleres-verano/fotos/'
tomas = [
    Foto(C + 'fachada.png',  3.4, 'out', 0.07, (0.5, 0.5),  texto=0),
    Foto('fotos/aula-sol.jpg', 3.6, 'in', 0.04, (0.5, 0.5), deriva=(0.40, 0), texto=1),
    Foto(C + 'patio.jpg',    2.9, 'out', 0.06, (0.45, 0.5), deriva=(0.04, 0), texto=2),
    Polaroids([(T + 'grupo-hojas.jpg', 0.5, 0.5, 0.95), (T + 'circulos.jpg', 0.5, 0.5, 0.95),
               (T + 'pintura.jpg', 0.5, 0.5, 0.95), (T + 'arena.jpg', 0.5, 0.5, 0.95)], texto=3),
    Foto(T + 'sonrisa.jpg',  3.0, 'in',  0.06, (0.5, 0.45), texto=4),
    Foto('fotos/aula-bloques.jpg', 3.4, 'out', 0.04, (0.52, 0.5), deriva=(0.30, 0), texto=5),
    Cierre('out/cierre'),
]
for s in tomas:
    if isinstance(s, Foto): s.cuadro = (lambda f: (lambda t: grade(f(t))))(s.cuadro)
render(tomas, 'out/capas', 'out/integrio-reel-matriculas-2027.mp4')
