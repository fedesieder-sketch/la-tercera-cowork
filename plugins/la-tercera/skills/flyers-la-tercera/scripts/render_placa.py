#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renderiza placas de La Tercera a PNG, sin navegador ni internet.

Uso:
    python render_placa.py placas.json --salida render/
    python render_placa.py placas.json --ids 1-1 1-2
    python render_placa.py una-placa.json --salida render/ --nombre portada

Los campos del JSON estan documentados en ../references/spec.md
Necesita Pillow:  pip install pillow
"""
import argparse
import json
import os
import re
import sys

try:
    from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
except ImportError:
    sys.exit("Falta Pillow. Instalalo con:  pip install pillow")

AQUI = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(AQUI), "assets")
FUENTES = os.path.join(ASSETS, "fuentes")
LOGOS = os.path.join(ASSETS, "logos")

ANCHO = 1080
ALTO = {"feed": 1350, "story": 1920, "cuadrado": 1080}
CELESTE = "#3ED6D2"
NEGRO_MARCA = "#161817"

# Medidas del layout (px sobre 1080 de ancho), sacadas de las piezas aprobadas.
MARGEN = 120          # margen lateral del bloque de texto
ANCHO_BLOQUE = 840    # ancho util del bloque
ABAJO = {"feed": 290, "story": 470, "cuadrado": 230}   # distancia del bloque al borde inferior
LOGO_ABAJO = {"feed": 36, "story": 300, "cuadrado": 36}
LOGO_ANCHO = 86


# ---------------------------------------------------------------- tipografias

_cache = {}


def fuente(familia, tam, negrita=False):
    """Devuelve una ImageFont. Bebas no tiene negrita: se simula con trazo."""
    clave = (familia, int(tam), negrita)
    if clave in _cache:
        return _cache[clave]
    archivo = "BebasNeue-Regular.ttf" if familia == "bebas" else "OpenSans.ttf"
    ruta = os.path.join(FUENTES, archivo)
    if not os.path.exists(ruta):
        sys.exit("No encuentro la tipografia %s. Tendria que estar en %s" % (archivo, FUENTES))
    f = ImageFont.truetype(ruta, max(1, int(tam)))
    f.negrita_real = False
    if familia == "open" and negrita:
        for intento in (lambda: f.set_variation_by_name("Bold"),
                        lambda: f.set_variation_by_axes([700])):
            try:                  # OpenSans.ttf es variable: pedimos el eje Bold
                intento()
                f.negrita_real = True
                break
            except Exception:
                continue          # sin ejes variables: queda el trazo como plan B
    _cache[clave] = f
    return f


def ancho_texto(texto, f, trazo=0):
    if not texto:
        return 0
    caja = f.getbbox(texto, stroke_width=trazo)
    return caja[2] - caja[0]


# -------------------------------------------------------------------- colores

def rgb(c):
    c = c.lstrip("#")
    if len(c) == 3:
        c = "".join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


# ------------------------------------------------------------------- el fondo

def capa_color(color, tam):
    return Image.new("RGB", tam, rgb(color))


def recortar_cubriendo(img, tam, zoom=1.0, fx=0.5, fy=0.5):
    """Agranda la foto para que cubra la placa (y un poco mas, con zoom)."""
    w, h = tam
    escala = max(w / img.width, h / img.height) * max(1.0, float(zoom))
    nueva = (max(w, int(img.width * escala + 0.5)), max(h, int(img.height * escala + 0.5)))
    img = img.resize(nueva, Image.LANCZOS)
    x = int((img.width - w) * min(max(fx, 0.0), 1.0))
    y = int((img.height - h) * min(max(fy, 0.0), 1.0))
    return img.crop((x, y, x + w, y + h))


def grano(tam, semilla=7, fuerza=0.9):
    """Ruido de pelicula. Pillow no acepta semilla, asi que corremos el ruido."""
    n = Image.effect_noise(tam, 48).convert("L")
    if semilla:
        dx, dy = (int(semilla) * 37) % tam[0], (int(semilla) * 53) % tam[1]
        n = ImageChops.offset(n, dx, dy)
    n = ImageEnhance.Contrast(n).enhance(1.7)
    return n.convert("RGB"), float(fuerza)


def velo(tam, paradas=None):
    """Degrade negro de arriba y de abajo, para que el texto se lea."""
    w, h = tam
    paradas = paradas or [(0.0, 0.35), (0.22, 0.05), (0.36, 0.12), (0.54, 0.58), (1.0, 0.76)]
    mascara = Image.new("L", (1, h))
    px = mascara.load()
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(paradas) - 1):
            t0, a0 = paradas[i]
            t1, a1 = paradas[i + 1]
            if t0 <= t <= t1:
                k = 0 if t1 == t0 else (t - t0) / (t1 - t0)
                px[0, y] = int(255 * (a0 + (a1 - a0) * k))
                break
    return mascara.resize((w, h))


def armar_fondo(p, tam, base_json):
    fondo = capa_color(p.get("fondo", "#000000"), tam)
    ruta_foto = p.get("foto")
    if ruta_foto:
        ruta = ruta_foto if os.path.isabs(ruta_foto) else os.path.join(base_json, ruta_foto)
        if not os.path.exists(ruta):
            sys.exit("No encuentro la foto: %s" % ruta)
        enc = p.get("encuadre") or {}
        foto = Image.open(ruta).convert("RGB")
        if p.get("color_foto", False) is not True:
            foto = ImageOps.grayscale(foto).convert("RGB")
        foto = ImageEnhance.Contrast(foto).enhance(enc.get("contraste", 1.15))
        foto = ImageEnhance.Brightness(foto).enhance(enc.get("brillo", 1.05))
        foto = foto.filter(ImageFilter.GaussianBlur(enc.get("desenfoque", 0.6)))
        fondo = recortar_cubriendo(foto, tam, enc.get("zoom", 1.0),
                                   (enc.get("x", 0.0) + 1) / 2, (enc.get("y", 0.0) + 1) / 2)
    if p.get("tinte"):
        fondo = ImageChops.multiply(fondo, capa_color(p["tinte"], tam))
    if p.get("sombra"):
        fondo = ImageChops.screen(fondo, capa_color(p["sombra"], tam))
    if p.get("grano", 0.9):
        g, fuerza = grano(tam, p.get("semilla", 7), p.get("grano", 0.9))
        fondo = Image.blend(fondo, ImageChops.overlay(fondo, g), min(1.0, fuerza))
    if p.get("velo", True) and p.get("foto"):
        fondo = Image.composite(Image.new("RGB", tam, (0, 0, 0)), fondo, velo(tam, p.get("velo_paradas")))
    return fondo


# -------------------------------------------------------- texto con <b> y <a>

TROZO = re.compile(r"(<b>|</b>|<a>|</a>|<br>)", re.I)


def trozos(texto):
    """Parte 'hola <b>mundo</b>' en [(palabra, negrita, acento), ...] y saltos."""
    salida, negrita, acento = [], False, False
    for parte in TROZO.split(texto or ""):
        bajo = parte.lower()
        if bajo in ("<b>", "</b>"):
            negrita = bajo == "<b>"
        elif bajo in ("<a>", "</a>"):
            acento = bajo == "<a>"
        elif bajo == "<br>":
            salida.append(("\n", negrita, acento))
        elif parte:
            for palabra in re.split(r"(\s+)", parte):
                if palabra:
                    salida.append((palabra, negrita, acento))
    return salida


def envolver(texto, tam, ancho_max, familia="open"):
    """Corta el texto en lineas. Devuelve [[(palabra, negrita, acento, fuente)]]."""
    lineas, linea, x = [], [], 0
    for palabra, negrita, acento in trozos(texto):
        if palabra == "\n":
            lineas.append(linea)
            linea, x = [], 0
            continue
        f = fuente(familia, tam, negrita)
        w = ancho_texto(palabra, f)
        if x + w > ancho_max and linea and palabra.strip():
            lineas.append(linea)
            linea, x = [], 0
            if not palabra.strip():
                continue
        linea.append((palabra, negrita, acento, f))
        x += w
    if linea:
        lineas.append(linea)
    return [l for l in lineas if l]


def dibujar_parrafo(draw, texto, x, y, tam, ancho_max, color, acento, interlinea=1.32,
                    familia="open", centrado=False):
    alto_linea = int(tam * interlinea)
    for linea in envolver(texto, tam, ancho_max, familia):
        while linea and not linea[-1][0].strip():
            linea.pop()
        ancho = sum(ancho_texto(p, f) for p, _, _, f in linea)
        cx = x + (ancho_max - ancho) // 2 if centrado else x
        for palabra, negrita, ac, f in linea:
            trazo = 1 if (negrita and not getattr(f, "negrita_real", False)) else 0
            draw.text((cx, y), palabra, font=f, fill=rgb(acento) if ac else rgb(color),
                      stroke_width=0, stroke_fill=None)
            if trazo:
                draw.text((cx, y), palabra, font=f, fill=rgb(acento) if ac else rgb(color),
                          stroke_width=trazo, stroke_fill=rgb(acento) if ac else rgb(color))
            cx += ancho_texto(palabra, f)
        y += alto_linea
    return y


def medir_parrafo(texto, tam, ancho_max, interlinea=1.32, familia="open"):
    return len(envolver(texto, tam, ancho_max, familia)) * int(tam * interlinea)


# ---------------------------------------------------------------- el titulo

def titulo_lineas(filas, ancho_bloque):
    """Calcula el tamano de cada linea para que ocupe el ancho pedido."""
    salida = []
    for fila in filas:
        texto = fila[0]
        negrita = bool(fila[1]) if len(fila) > 1 else False
        objetivo = fila[2] if len(fila) > 2 and fila[2] else (ancho_bloque - 3 if negrita else ancho_bloque)
        objetivo = objetivo * ancho_bloque / ANCHO_BLOQUE
        f = fuente("bebas", 100, negrita)
        w = ancho_texto(texto.upper(), f, 2 if negrita else 0)
        tam = int(100 * objetivo / max(1, w))
        salida.append((texto.upper(), negrita, tam))
    return salida


def alto_titulo(lineas):
    return sum(int(t * 0.94) for _, _, t in lineas)


def dibujar_titulo(draw, lineas, x, y, color, centrado=False, ancho_bloque=ANCHO_BLOQUE):
    for texto, negrita, tam in lineas:
        f = fuente("bebas", tam, negrita)
        trazo = 2 if negrita else 0
        caja = f.getbbox(texto, stroke_width=trazo)
        cx = x + (ancho_bloque - (caja[2] - caja[0])) // 2 if centrado else x
        draw.text((cx - caja[0], y - caja[1]), texto, font=f, fill=rgb(color),
                  stroke_width=trazo, stroke_fill=rgb(color))
        y += int(tam * 0.94)
    return y


# ------------------------------------------------------------------ la flecha

def dibujar_flechas(draw, cx, cy, color, tam=52, cuantas=2):
    """Dibuja la flecha doble del carrusel. Ninguna de las dos tipografias la trae."""
    largo = tam * 1.05
    sep = tam * 0.42
    grosor = max(3, int(tam * 0.085))
    cabeza = tam * 0.3
    total = cuantas * largo + (cuantas - 1) * sep
    x = cx - total / 2
    for _ in range(cuantas):
        fin = x + largo
        draw.line([(x, cy), (fin, cy)], fill=rgb(color), width=grosor)
        draw.line([(fin - cabeza, cy - cabeza), (fin, cy)], fill=rgb(color), width=grosor)
        draw.line([(fin - cabeza, cy + cabeza), (fin, cy)], fill=rgb(color), width=grosor)
        x = fin + sep


# ------------------------------------------------------------------- la placa

def render(pid, p, base_json, salida):
    formato = p.get("formato", "feed")
    if formato not in ALTO:
        sys.exit("Formato desconocido: %s (usa feed, story o cuadrado)" % formato)
    alto = ALTO[formato]
    tam = (ANCHO, alto)
    color = p.get("color", "#FFFFFF")
    acento = p.get("acento", CELESTE)
    margen = p.get("margen", MARGEN)
    ancho_bloque = ANCHO - 2 * margen
    centrado = bool(p.get("centrado"))

    img = armar_fondo(p, tam, base_json).convert("RGB")
    draw = ImageDraw.Draw(img)

    # --- alto del bloque, para anclarlo abajo
    piezas = []
    if p.get("etiqueta"):
        piezas.append(("etiqueta", int(56 * 1.25) + 34))
    if p.get("datos"):
        piezas.append(("datos", int(p.get("datos_tam", 34) * 1.35 * 2) + 30))
    lineas_tit = titulo_lineas(p["titulo"], ancho_bloque) if p.get("titulo") else []
    if lineas_tit:
        piezas.append(("titulo", alto_titulo(lineas_tit)))
    if p.get("bajada"):
        tam_b = p.get("bajada_tam", 43)
        piezas.append(("bajada", 34 + medir_parrafo(p["bajada"], tam_b, ancho_bloque)))
    if p.get("cuentas"):
        piezas.append(("cuentas", 36 + int(92 * 1.02) * len(p["cuentas"])))
    if p.get("alias"):
        piezas.append(("alias", 38 + int(38 * 1.3) + 118 + (int(31 * 1.3) if p.get("alias_pie") else 0)))
    altura = sum(h for _, h in piezas)

    y = p.get("desde_arriba") if p.get("desde_arriba") else None
    if y is None:
        if centrado:
            y = (alto - altura) // 2
        else:
            y = alto - p.get("abajo", ABAJO[formato]) - altura

    # --- etiqueta
    if p.get("etiqueta"):
        f = fuente("bebas", 56)
        t = p["etiqueta"].upper()
        w = ancho_texto(t, f)
        x0 = margen + (ancho_bloque - w - 40) // 2 if centrado else margen
        draw.rectangle([x0, y, x0 + w + 40, y + int(56 * 1.25)], fill=rgb(acento))
        draw.text((x0 + 20, y + 6), t, font=f, fill=rgb(p.get("etiqueta_color", NEGRO_MARCA)))
        y += int(56 * 1.25) + 34

    # --- datos: fecha y hora a la izquierda, lugar a la derecha
    if p.get("datos"):
        d = p["datos"]
        tam_d = p.get("datos_tam", 34)
        izq = d.get("izq") or []
        der = d.get("der") or []
        izq = [izq] if isinstance(izq, str) else izq
        der = [der] if isinstance(der, str) else der
        for i in range(max(len(izq), len(der))):
            f1 = fuente("open", tam_d, i == 0)
            if i < len(izq):
                draw.text((margen, y), izq[i], font=f1, fill=rgb(color))
            if i < len(der):
                f2 = fuente("open", tam_d, i == 0)
                w = ancho_texto(der[i], f2)
                draw.text((ANCHO - margen - w, y), der[i], font=f2, fill=rgb(color))
            y += int(tam_d * 1.35)
        y += 30

    # --- titulo
    if lineas_tit:
        y = dibujar_titulo(draw, lineas_tit, margen, y, color, centrado, ancho_bloque)

    # --- bajada
    if p.get("bajada"):
        y += 34
        y = dibujar_parrafo(draw, p["bajada"], margen, y, p.get("bajada_tam", 43),
                            ancho_bloque, color, acento, centrado=centrado)

    # --- cuentas ("Entre 2: $12.500 c/u")
    if p.get("cuentas"):
        y += 36
        f = fuente("bebas", 92)
        for etiqueta, valor in p["cuentas"]:
            t1 = etiqueta.upper() + " "
            w = ancho_texto(t1, f) + ancho_texto(valor.upper(), f)
            cx = margen + (ancho_bloque - w) // 2 if centrado else margen
            draw.text((cx, y), t1, font=f, fill=rgb(color))
            draw.text((cx + ancho_texto(t1, f), y), valor.upper(), font=f, fill=rgb(acento))
            y += int(92 * 1.02)

    # --- alias de donacion
    if p.get("alias"):
        y += 38
        f = fuente("open", 38)
        t = p.get("alias_titulo", "Dona al alias")
        cx = margen + (ancho_bloque - ancho_texto(t, f)) // 2 if centrado else margen
        draw.text((cx, y), t, font=f, fill=rgb(color))
        y += int(38 * 1.3) + 4
        fa = fuente("bebas", 110)
        nombre = p["alias"].upper()
        cx = margen + (ancho_bloque - ancho_texto(nombre, fa)) // 2 if centrado else margen
        draw.text((cx, y), nombre, font=fa, fill=rgb(acento))
        y += 118
        if p.get("alias_pie"):
            fp = fuente("open", 31)
            cx = margen + (ancho_bloque - ancho_texto(p["alias_pie"], fp)) // 2 if centrado else margen
            draw.text((cx, y), p["alias_pie"], font=fp, fill=rgb(color))
            y += int(31 * 1.3)

    # --- pie suelto
    if p.get("pie"):
        f = fuente("open", 40)
        yp = p.get("pie_y", int(alto * 0.84))
        dibujar_parrafo(draw, p["pie"], margen, yp, 40, ancho_bloque, color, acento, centrado=True)

    # --- flecha de carrusel
    if p.get("flecha"):
        # Ninguna de las dos tipografias trae la flecha, asi que la dibujamos.
        dibujar_flechas(draw, ANCHO // 2, alto - 204 + 26, color, p.get("flecha_tam", 52))

    # --- logo (siempre)
    nombre_logo = p.get("logo", "cuadrado-blanco")
    if nombre_logo:
        ruta_logo = os.path.join(LOGOS, "Logo.LaTercera-%s.png" % nombre_logo)
        if not os.path.exists(ruta_logo):
            sys.exit("No encuentro el logo '%s'. Hay: %s" % (
                nombre_logo, ", ".join(sorted(x[16:-4] for x in os.listdir(LOGOS)))))
        logo = Image.open(ruta_logo).convert("RGBA")
        ancho_logo = p.get("logo_ancho", LOGO_ANCHO if "cuadrado" in nombre_logo else 240)
        logo = logo.resize((ancho_logo, max(1, int(logo.height * ancho_logo / logo.width))), Image.LANCZOS)
        ly = alto - p.get("logo_abajo", LOGO_ABAJO[formato]) - logo.height
        img.paste(logo, ((ANCHO - logo.width) // 2, ly), logo)

    os.makedirs(salida, exist_ok=True)
    destino = os.path.join(salida, "%s.png" % pid)
    img.save(destino, "PNG")
    return destino


def main():
    ap = argparse.ArgumentParser(description="Renderiza placas de La Tercera a PNG")
    ap.add_argument("spec", help="archivo JSON con las placas")
    ap.add_argument("--salida", default="render", help="carpeta de salida (por defecto: render/)")
    ap.add_argument("--ids", nargs="*", help="solo estas placas")
    ap.add_argument("--nombre", default="placa", help="nombre del PNG si el JSON es una sola placa")
    a = ap.parse_args()

    with open(a.spec, encoding="utf-8") as fh:
        datos = json.load(fh)
    base = os.path.dirname(os.path.abspath(a.spec))
    campos = ("formato", "titulo", "bajada", "foto", "datos", "logo", "fondo", "etiqueta")
    una_sola = any(k in datos for k in campos)
    placas = {a.nombre: datos} if una_sola else datos
    for pid, p in placas.items():
        if not isinstance(p, dict):
            sys.exit("La placa '%s' no es un objeto JSON." % pid)
    ids = a.ids or list(placas.keys())
    for pid in ids:
        if pid not in placas:
            sys.exit("No hay una placa con id '%s'. Hay: %s" % (pid, ", ".join(placas)))
        print("ok %s" % render(pid, placas[pid], base, a.salida))


if __name__ == "__main__":
    main()
