"""Colorimetría y escenas Polaroid compartidas por los reels de Integrio.
Uso: from extras import grade, Polaroids, recorte
"""
import math
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance
from motor import W, H

# ---------- Colorimetría ----------
# Neutra (sin tinte cálido), niveles estirados, medios más luminosos,
# contraste en S suave y saturación alta, con algo de vibrancia en los colores apagados.
x = np.arange(256) / 255.0
niv = np.clip((x - 0.035) / (0.94 - 0.035), 0, 1)        # punto negro y punto blanco
niv = niv ** 0.88                                          # más brillo en medios
niv = niv - 0.30 * np.sin(2 * np.pi * niv) / (2 * np.pi)   # contraste en S
LUT = np.clip(niv * 255, 0, 255).astype(np.uint8)
PESOS = np.array([0.299, 0.587, 0.114], np.float32)

def grade(im):
    a = LUT[np.asarray(im.convert('RGB'))].astype(np.float32)
    lum = a @ PESOS
    sat = a.max(-1) - a.min(-1)                             # vibrancia: sube más lo apagado
    k = 1.30 + 0.25 * (1 - sat / 255.0)
    a = lum[..., None] + (a - lum[..., None]) * k[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------- Polaroids ----------
def recorte(im, cx, cy, s):
    """Recorte 3:4 de ancho s (fracción del ancho) centrado en (cx, cy)."""
    w = s * im.width; h = w * 4 / 3
    if h > im.height: h = im.height; w = h * 3 / 4
    x0 = min(max(cx * im.width - w / 2, 0), im.width - w)
    y0 = min(max(cy * im.height - h / 2, 0), im.height - h)
    return im.crop((int(x0), int(y0), int(x0 + w), int(y0 + h)))

def back_out(t):
    t = min(max(t, 0.0), 1.0); c = 1.6
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2

class Polaroids:
    """Las fotos entran una a una: clic (destello), caen girando un poco con rebote
    y se revelan de blanco a color, quedando una sobre otra."""
    POS = [(-70, -40, -8), (80, 10, 7), (-90, 55, 4), (75, -60, -6), (-35, 30, 9), (50, 45, -4)]

    def __init__(self, fotos, paso=0.78, final=1.6, texto=None):
        self.texto, self.paso = texto, paso
        self.dur = paso * len(fotos) + final
        pw, ph = 720, 960                                  # foto 3:4
        m, mb = 34, 150                                    # marco y pie de la Polaroid
        self.items = []
        for i, (ruta, cx, cy, s) in enumerate(fotos):
            foto = grade(recorte(Image.open(ruta).convert('RGB'), cx, cy, s).resize((pw, ph), Image.LANCZOS))
            marco = Image.new('RGBA', (pw + 2 * m, ph + m + mb), (255, 253, 249, 255))
            marco.paste(foto, (m, m))
            sombra = Image.new('RGBA', (marco.width + 120, marco.height + 120), (0, 0, 0, 0))
            ImageDraw.Draw(sombra).rectangle((60, 75, 60 + marco.width, 75 + marco.height), fill=(20, 14, 10, 120))
            sombra = sombra.filter(ImageFilter.GaussianBlur(22))
            dx, dy, rot = self.POS[i % len(self.POS)]
            self.items.append(dict(marco=marco, sombra=sombra, foto_box=(m, m, m + pw, m + ph),
                                   dx=dx, dy=dy, rot=rot, t0=0.25 + i * paso))
        # Fondo: la primera foto muy desenfocada y oscurecida, con un acercamiento lento
        base = grade(Image.open(fotos[0][0]).convert('RGB'))
        esc = max(W / base.width, H / base.height) * 1.08
        base = base.resize((int(base.width * esc), int(base.height * esc)), Image.LANCZOS)
        base = base.filter(ImageFilter.GaussianBlur(38))
        self.fondo = ImageEnhance.Brightness(base).enhance(0.62)

    def cuadro(self, t):
        z = 1 + 0.04 * t / self.dur
        sw, sh = self.fondo.size
        base = min(sw / W, sh / H) / 1.04 / z
        cw, ch = W * base, H * base
        k = base
        lienzo = self.fondo.transform((W, H), Image.AFFINE, (k, 0, (sw - cw) / 2, 0, k, (sh - ch) / 2),
                                      resample=Image.BICUBIC).convert('RGBA')
        destello = 0.0
        for it in self.items:
            lt = t - it['t0']
            if lt < 0: break
            p = back_out(lt / 0.42)
            esc = 1.22 - 0.22 * p
            rot = it['rot'] * min(lt / 0.42, 1.0) + 9 * (1 - min(lt / 0.42, 1.0)) * (1 if it['rot'] > 0 else -1)
            a = min(lt / 0.10, 1.0)
            marco = it['marco'].copy()
            rev = min(lt / 0.55, 1.0)                     # revelado: de blanco a la foto
            if rev < 1:
                velo = Image.new('RGBA', marco.size, (0, 0, 0, 0))
                ImageDraw.Draw(velo).rectangle(it['foto_box'], fill=(255, 255, 255, int(235 * (1 - rev) ** 1.6)))
                marco = Image.alpha_composite(marco, velo)
            for capa, extra in ((it['sombra'], (0, 0)), (marco, (0, 0))):
                c = capa.rotate(rot, resample=Image.BICUBIC, expand=True)
                c = c.resize((max(1, int(c.width * esc)), max(1, int(c.height * esc))), Image.BICUBIC)
                if a < 1: c.putalpha(c.getchannel('A').point(lambda v: int(v * a)))
                lienzo.alpha_composite(c, (int(W / 2 + it['dx'] - c.width / 2), int(H / 2 - 120 + it['dy'] - c.height / 2)))
            if lt < 0.16: destello = max(destello, 0.38 * (1 - lt / 0.16))
        if destello > 0:
            lienzo = Image.blend(lienzo, Image.new('RGBA', (W, H), (255, 255, 255, 255)), destello)
        return lienzo.convert('RGB')
