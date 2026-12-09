#!/usr/bin/env python3
"""Motor de reels de Integrio: movimiento suave sin temblor.

Cada cuadro se calcula con precisión de subpíxel (transformación afín con PIL),
así el zoom avanza de forma continua en lugar de saltar de píxel en píxel como
el filtro zoompan de ffmpeg. Las tomas se encadenan con fundidos y los textos
entran con fundido y una subida corta.

Se usa desde el editar3.py de cada reel:
    from motor import Foto, Video, Cierre, render
"""
import math, os, subprocess, glob
import numpy as np
from PIL import Image

W, H, FPS = 1080, 1920, 30
XF = 0.7  # duración del fundido entre tomas (s)


def suave(t):
    """Curva de velocidad: arranca y termina con calma pero nunca se detiene del todo."""
    t = min(max(t, 0.0), 1.0)
    return 0.55 * (0.5 - 0.5 * math.cos(math.pi * t)) + 0.45 * t


def entra(t):
    """Salida rápida y llegada lenta (ease-out cúbico) para los textos."""
    t = min(max(t, 0.0), 1.0)
    return 1 - (1 - t) ** 3


class Foto:
    def __init__(self, ruta, dur, mov='in', zoom=0.06, foco=(0.5, 0.5), deriva=(0.0, 0.0), texto=None):
        """mov: 'in' acerca, 'out' aleja. foco: punto (0-1) que queda centrado.
        deriva: desplazamiento total muy leve del encuadre (fracción del ancho/alto)."""
        self.dur, self.mov, self.zoom, self.foco, self.deriva, self.texto = dur, mov, zoom, foco, deriva, texto
        im = Image.open(ruta).convert('RGB')
        # Se reescala una sola vez a un tamaño que cubre el cuadro con el zoom máximo,
        # así cada cuadro se muestrea casi 1:1 y queda nítido.
        cubre = max(W / im.width, H / im.height) * (1 + zoom) * 1.02
        self.im = im.resize((math.ceil(im.width * cubre), math.ceil(im.height * cubre)), Image.LANCZOS)

    def cuadro(self, t):
        p = suave(t / self.dur)
        z = 1 + self.zoom * (p if self.mov == 'in' else 1 - p)
        sw, sh = self.im.size
        base = min(sw / W, sh / H)          # escala con la que el cuadro cubre la foto entera
        cw, ch = W * base / z, H * base / z
        cx = self.foco[0] * sw + self.deriva[0] * sw * (p - 0.5)
        cy = self.foco[1] * sh + self.deriva[1] * sh * (p - 0.5)
        x0 = min(max(cx - cw / 2, 0), sw - cw)
        y0 = min(max(cy - ch / 2, 0), sh - ch)
        k = cw / W
        return self.im.transform((W, H), Image.AFFINE, (k, 0, x0, 0, k, y0), resample=Image.BICUBIC)


class Video:
    def __init__(self, ruta, ini, fin, vel=1.0, texto=None, foco=0.5):
        """vel < 1 ralentiza (usar con clips de 60 cps para que siga fluido)."""
        self.texto = texto
        self.dur = (fin - ini) / vel
        vf = (f"setpts=PTS/{vel},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
              f"crop={W}:{H}:(iw-{W})*{foco}:(ih-{H})/2,format=rgb24")
        raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(ini), '-to', str(fin), '-i', ruta,
                              '-an', '-vf', vf, '-f', 'rawvideo', '-'], check=True, capture_output=True).stdout
        n = len(raw) // (W * H * 3)
        self.fr = np.frombuffer(raw[:n * W * H * 3], np.uint8).reshape(n, H, W, 3)

    def cuadro(self, t):
        i = min(int(round(t * FPS)), len(self.fr) - 1)
        return Image.fromarray(self.fr[i])


class Cierre:
    def __init__(self, carpeta):
        self.fr = sorted(glob.glob(os.path.join(carpeta, 'c*.png')))
        self.dur = len(self.fr) / FPS
        self.texto = None

    def cuadro(self, t):
        return Image.open(self.fr[min(int(t * FPS), len(self.fr) - 1)]).convert('RGB')


class Texto:
    def __init__(self, png, degradado):
        im = Image.open(png).convert('RGBA')
        x0, y0, x1, y1 = im.getbbox()
        self.pos = (x0 - 20, y0 - 30)
        self.im = im.crop((x0 - 20, y0 - 30, x1 + 20, y1 + 30))
        self.g = degradado

    def aplicar(self, base, t, dur):
        """Entra a los 0.45 s, sale antes del fundido a la siguiente toma."""
        a_in = entra((t - 0.45) / 0.9)
        a_out = 1 - entra((t - (dur - XF - 0.55)) / 0.5)
        a = max(0.0, min(a_in, a_out))
        if a <= 0:
            return base
        g = self.g.copy(); g.putalpha(g.getchannel('A').point(lambda v: int(v * a)))
        base = Image.alpha_composite(base.convert('RGBA'), g)
        dy = 26 * (1 - a_in)  # subida suave, con precisión de subpíxel
        capa = self.im.transform(self.im.size, Image.AFFINE, (1, 0, 0, 0, 1, -dy), resample=Image.BICUBIC)
        capa.putalpha(capa.getchannel('A').point(lambda v: int(v * a)))
        lienzo = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        lienzo.paste(capa, self.pos)
        return Image.alpha_composite(base, lienzo)


def render(tomas, capas, salida):
    """tomas: lista de Foto/Video/Cierre. capas: carpeta con tN.png y degradado.png."""
    deg = Image.open(os.path.join(capas, 'degradado.png')).convert('RGBA')
    textos = [Texto(os.path.join(capas, f't{s.texto}.png'), deg) if s.texto is not None else None for s in tomas]
    inicios, t = [], 0.0
    for s in tomas:
        inicios.append(t); t += s.dur - XF
    total = t + XF
    n = int(round(total * FPS))
    ff = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow',
                           '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', salida], stdin=subprocess.PIPE)
    for f in range(n):
        tt = f / FPS
        capas_activas = []
        for i, s in enumerate(tomas):
            lt = tt - inicios[i]
            if 0 <= lt < s.dur:
                im = s.cuadro(lt).convert('RGBA')
                if textos[i]:
                    im = textos[i].aplicar(im, lt, s.dur)
                # opacidad de la toma entrante durante el fundido
                op = 1.0 if i == 0 else min(lt / XF, 1.0)
                capas_activas.append((im, 0.5 - 0.5 * math.cos(math.pi * op)))
        cuadro = capas_activas[0][0]
        for im, op in capas_activas[1:]:
            cuadro = Image.blend(cuadro, im, op)
        ff.stdin.write(cuadro.convert('RGB').tobytes())
    ff.stdin.close(); ff.wait()
    print(f'{salida}: {total:.1f} s')
