# El spec de una placa

Una placa es un objeto JSON. Un archivo puede tener varias, con un id cada una:

```json
{
  "1-1": { "formato": "feed", "titulo": [["Torneo de"], ["Catan", true]] },
  "1-2": { "formato": "feed", "titulo": [["Como", false], ["anotarse", true]] }
}
```

Render: `python "$CLAUDE_SKILL_DIR/scripts/render_placa.py" placas.json --salida render/`
Sale un PNG por id: `render/1-1.png`, `render/1-2.png`.

Las rutas de las fotos son relativas **al archivo JSON**.

## Campos

### Formato y fondo

| Campo | Por defecto | Que hace |
|---|---|---|
| `formato` | `"feed"` | `feed` 1080x1350, `story` 1080x1920, `cuadrado` 1080x1080 |
| `fondo` | `"#000000"` | Color de fondo si no hay foto |
| `foto` | — | Ruta a la foto, relativa al JSON |
| `encuadre` | — | Objeto, ver abajo |
| `color_foto` | `false` | `true` deja la foto en color (lo normal es blanco y negro + tinte) |
| `tinte` | — | Color que se multiplica sobre la foto. Es lo que da el tono monocromatico |
| `sombra` | — | Color que se suma en las sombras, para que no queden negro puro |
| `grano` | `0.9` | Fuerza del grano, de 0 a 1. `0` lo apaga |
| `semilla` | `7` | Cambia el dibujo del grano. Usa una distinta por placa |
| `velo` | `true` | Degrade negro para que se lea el texto. `false` lo saca |

**`encuadre`**: como se recorta la foto.

| Campo | Por defecto | Que hace |
|---|---|---|
| `zoom` | `1.0` | 1.0 = cubre justo. 1.9 = muy agrandada, como textura |
| `x` | `0` | De `-1` (pegado a la izquierda) a `1` (a la derecha) |
| `y` | `0` | De `-1` (arriba) a `1` (abajo) |
| `contraste` | `1.15` | |
| `brillo` | `1.05` | |
| `desenfoque` | `0.6` | Desenfoque suave, en px |

### Textos

| Campo | Por defecto | Que hace |
|---|---|---|
| `titulo` | — | Lista de lineas: `[texto, negrita, ancho]` |
| `bajada` | — | Parrafo en Open Sans debajo del titulo |
| `bajada_tam` | `43` | Tamano de la bajada en px |
| `datos` | — | `{"izq": [...], "der": [...]}`, el bloque de fecha y lugar |
| `datos_tam` | `34` | |
| `etiqueta` | — | Chip de color arriba del titulo, ej. "EN CASA LATE" |
| `etiqueta_color` | `#161817` | Color del texto del chip |
| `cuentas` | — | `[["Entre 2:", "$12.500 c/u"], ...]`, en Bebas grande |
| `alias` | — | Alias de donacion, en Bebas y color de acento |
| `alias_titulo` | `"Dona al alias"` | La linea de arriba del alias |
| `alias_pie` | — | Letra chica debajo del alias (ej. la asociacion civil) |
| `pie` | — | Linea suelta centrada, abajo |
| `flecha` | `false` | La flecha doble del carrusel |

**`titulo`**: cada linea es `[texto, negrita, ancho]`.

- `texto`: se pasa a MAYUSCULAS solo.
- `negrita` (opcional): `true` para la palabra clave.
- `ancho` (opcional): el ancho en px que tiene que ocupar esa linea. Sin esto, la linea se
  estira hasta el ancho del bloque. Usalo para que una linea quede mas corta a proposito.

```json
"titulo": [["Una cena tambien"], ["puede armarse", false, 470], ["entre muchxs", true]]
```

**Enfasis dentro de los parrafos** (`bajada`, `pie`):

- `<b>texto</b>` -> negrita
- `<a>texto</a>` -> color de acento
- `<br>` -> salto de linea

### Colores y posicion

| Campo | Por defecto | Que hace |
|---|---|---|
| `color` | `"#FFFFFF"` | Color del texto. Sobre foto va blanco, siempre |
| `acento` | `"#3ED6D2"` | El celeste del logo, o el acento que elijas |
| `margen` | `120` | Margen lateral |
| `centrado` | `false` | Centra todo el bloque de texto |
| `abajo` | `290` feed / `470` story | Distancia del bloque al borde de abajo |
| `desde_arriba` | — | Ancla el bloque a esta altura en vez de anclarlo abajo |

### Logo

| Campo | Por defecto | Que hace |
|---|---|---|
| `logo` | `"cuadrado-blanco"` | `cuadrado-blanco`, `cuadrado-celeste`, `cuadrado-negro`, `blanco`, `celeste` |
| `logo_ancho` | `86` apilado / `240` horizontal | Ancho en px |
| `logo_abajo` | `36` feed / `300` story | Distancia al borde de abajo |

Poner `"logo": null` saca el logo. **No lo hagas**: el logo va siempre.

## Ejemplo completo

```json
{
  "1-1": {
    "formato": "feed",
    "foto": "fotos/ronda.jpg",
    "encuadre": { "zoom": 1.6, "x": -1.0, "y": 0.8 },
    "tinte": "#1f3b6e",
    "semilla": 12,
    "datos": { "izq": ["Sabado 26/09", "11:30 H"], "der": ["CIC B 2 DE ABRIL", "Las Quintas"] },
    "titulo": [["Hacer"], ["ronda", true]],
    "bajada": "Entre charla y mates intercambiamos plantines, semillas y saberes huerteros. <b>Si no tenes, veni igual.</b>",
    "flecha": true,
    "logo": "cuadrado-blanco"
  },
  "1-2": {
    "formato": "feed",
    "foto": "fotos/ronda.jpg",
    "encuadre": { "zoom": 1.6, "x": 0.9, "y": 0.2 },
    "tinte": "#1f3b6e",
    "semilla": 31,
    "desde_arriba": 180,
    "titulo": [["Como", false, 300], ["sumarte", true, 520]],
    "bajada": "Lleva lo que tengas: semillas, macetitas, plantines, tierra.<br>Hay espacio con propuesta para las infancias.<br><br>Escribinos por mensaje y te contamos."
  }
}
```

## Cuando el spec no alcanza

Si la pieza necesita algo que estos campos no dan (una forma, un collage, una tipografia
puesta en diagonal), no fuerces el spec: avisale a quien pidio el flyer y proponé hacerlo
en Canva, o usa la plantilla HTML (`references/plantilla-html.md`) si tenes navegador.
