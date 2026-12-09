#!/usr/bin/env python3
# Reel "Recorrido por Integrio" v3: movimiento suave y pausado, fundidos entre tomas.
# Requiere: node ../reel-motor/textos.js . ; node ../reel-motor/cierre.js cierre.html out/cierre3 3.5
import sys; sys.path.insert(0, '../reel-motor')
from motor import Foto, Cierre, render
F = '../campana-2027/fotos/'
tomas = [
    Foto(F + 'fachada.png',         3.6, 'out', 0.07, (0.45, 0.5), texto=0),
    Foto(F + 'aula.jpg',            3.3, 'in',  0.06, (0.5, 0.5),  texto=1),
    Foto(F + 'patio.jpg',           3.3, 'out', 0.06, (0.4, 0.5), deriva=(0.03, 0), texto=2),
    Foto(F + 'arenero.jpg',         3.3, 'in',  0.06, (0.5, 0.55), texto=3),
    Foto(F + 'psicomotricidad.jpg', 3.3, 'out', 0.06, (0.5, 0.5),  texto=4),
    Foto(F + 'pizarra.jpg',         3.3, 'in',  0.06, (0.55, 0.5), texto=5),
    Foto(F + 'patio-aulas.jpg',     3.6, 'out', 0.07, (0.5, 0.5),  texto=6),
    Cierre('out/cierre3'),
]
render(tomas, 'out/capas', 'out/integrio-reel-recorrido-v3.mp4')
