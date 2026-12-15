---
name: flyers-la-tercera
description: Disena y renderiza flyers y placas de La Tercera Bariloche para Instagram (feed y story) con las tipografias, colores, layout y logo de la orga. Usala para cualquier flyer, placa o carrusel.
---

# Flyers y placas de La Tercera

Esta skill arma piezas graficas con la identidad visual de La Tercera (Bariloche) y las
deja renderizadas en PNG, listas para subir a Instagram.

## Regla de oro

**Ante la duda, preguntar. Siempre.** No inventes fecha, hora, lugar, precios, alias de
donacion ni nombres. Si falta un dato, pedilo antes de disenar.

## Paso 1 — Juntar la informacion

Antes de abrir nada, chequea que tengas:

- **Que es** la actividad (el titulo).
- **Cual es la palabra clave** del titulo, la que va grande y en negrita.
- **Fecha y hora** (si todavia no estan definidas, no van en el flyer: van en el copy).
- **Lugar y direccion.**
- **Bajada**: una linea que explique o invite.
- **Extras**: premios, invitadxs, inscripciones, telefono, bono contribucion, alias.
- **Si es carrusel** (una sola placa o varias).
- **Que foto** usar, si hay.

Si hay mucho texto, no lo metas todo en una placa: proponé un carrusel (portada + placa
de informacion).

## Paso 2 — Escribir el spec

Cada placa es un objeto JSON. Varias placas van en un archivo `placas.json`:

```json
{
  "1-1": {
    "formato": "feed",
    "foto": "fotos/olla-fuego.jpg",
    "encuadre": { "zoom": 1.9, "x": 0.0, "y": 0.88 },
    "tinte": "#b8732a",
    "titulo": [["Ninguna familia", false], ["sin cena", true]],
    "bajada": "Queremos que <b>300 familias</b> de Bariloche tengan su cena navidena.",
    "flecha": true
  }
}
```

Los campos estan todos documentados en `references/spec.md`. Lee ese archivo antes de
escribir el primer spec.

## Paso 3 — Renderizar

```bash
python "$CLAUDE_SKILL_DIR/scripts/render_placa.py" placas.json --salida render/
```

`$CLAUDE_SKILL_DIR` es la carpeta de esta skill. Si la variable no esta definida, buscá
donde quedo instalada la skill y usá la ruta completa: el script, las tipografias y los
logos van juntos, asi que tiene que ser el que esta dentro de la skill.

- Sin argumentos de ids, renderiza todas las placas del archivo.
- `--ids 1-1 1-2` renderiza solo esas.
- El script no necesita navegador ni internet: usa Pillow y las tipografias que vienen
  en `assets/fuentes/`.
- Si falta Pillow: `pip install pillow`.

Para ver que salio, abri el PNG. Mira el resultado antes de mostrarlo: que el titulo no
se corte, que el texto se lea sobre la foto, que el logo este.

## Paso 4 — Revisar antes de entregar

- [ ] Solo Bebas Neue (titulos) y Open Sans (textos). Ninguna otra tipografia.
- [ ] Titulo en dos niveles: parte en regular, palabra clave en negrita y mucho mas grande.
- [ ] Todo el titulo en MAYUSCULAS, alineado a la izquierda.
- [ ] Fecha y hora a la izquierda, lugar y direccion a la derecha, arriba del titulo.
- [ ] El logo esta: chico, centrado, abajo.
- [ ] Sobre foto, el texto va en blanco. Nunca negro.
- [ ] Se lee facil en un telefono, con el brillo bajo.
- [ ] La foto esta agrandada como textura, con grano, no como ilustracion.
- [ ] Flecha solo si hay una placa siguiente.

## Lo que no hay que hacer

- Texto negro sobre foto.
- Logo grande. El logo es un sello, funciona chiquito.
- Inventar variantes del logo o co-branding sin preguntar.
- Mas de dos tipografias.
- Llenar la pieza: el espacio vacio es parte del estilo.

## Mas detalle

- `references/identidad.md` — tipografias, colores, layout, logo, fotos. La guia completa.
- `references/spec.md` — todos los campos del JSON, con ejemplos.
- `assets/ejemplo/placas.json` — un spec minimo para copiar y empezar.
- `references/plantilla-html.md` — como usar la plantilla HTML (solo si tenes Chrome,
  por ejemplo en la app de escritorio; en Cowork usa el renderizador de Python).
