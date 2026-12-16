#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Arma La-Tercera-Comunicacion.zip, el paquete para repartir a mano.

    python armar-zip.py

El zip se sube en claude.ai > Customize > Plugins > Add > Upload plugin.
Correlo cada vez que cambies una skill, y volve a repartirlo.
"""
import os
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.join(AQUI, "plugins", "la-tercera")
DESTINO = os.path.join(AQUI, "La-Tercera-Comunicacion.zip")
SALTAR = {"__pycache__", "render", ".git"}

n = 0
with zipfile.ZipFile(DESTINO, "w", zipfile.ZIP_DEFLATED) as z:
    for carpeta, dirs, archivos in os.walk(PLUGIN):
        dirs[:] = [d for d in dirs if d not in SALTAR]
        for a in sorted(archivos):
            if a.endswith(".pyc"):
                continue
            ruta = os.path.join(carpeta, a)
            z.write(ruta, os.path.relpath(ruta, PLUGIN).replace("\\", "/"))
            n += 1

print("Listo: %s" % DESTINO)
print("%d archivos, %.1f MB" % (n, os.path.getsize(DESTINO) / 1024 / 1024))
