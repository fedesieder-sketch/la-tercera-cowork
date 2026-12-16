#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Marca una captura: recuadro de color alrededor de lo que hay que tocar.

    python marcar.py capturas/01-menu.png 20 480 520 530
"""
import sys
from PIL import Image, ImageDraw

CELESTE = (62, 214, 210)


def marcar(ruta, caja, salida=None, grosor=None, radio=None):
    im = Image.open(ruta).convert("RGB")
    d = ImageDraw.Draw(im)
    g = grosor or max(3, int(min(im.size) * 0.012))
    r = radio if radio is not None else g * 3
    d.rounded_rectangle(caja, radius=r, outline=CELESTE, width=g)
    im.save(salida or ruta)
    return salida or ruta


if __name__ == "__main__":
    ruta = sys.argv[1]
    caja = [int(v) for v in sys.argv[2:6]]
    print(marcar(ruta, caja))
