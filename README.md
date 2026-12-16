# Herramientas de comunicacion de La Tercera

Este repositorio es el paquete de herramientas de comunicacion de **La Tercera**
(Bariloche), para usar con Claude: en **Cowork**, en el chat de claude.ai o en Claude Code.

Se instala una vez y despues cualquier compa puede pedirle a Claude un flyer, un copy de
Instagram o la estructura de un video, y le va a salir con la identidad de la orga: las
tipografias, los colores, el logo, el tono y los criterios que ya venimos usando.

## Que trae

| Skill | Para que sirve |
|---|---|
| **flyers-la-tercera** | Flyers y placas para feed e historias, con las tipografias, colores, layout y logo de la orga. Los renderiza a PNG |
| **copys-la-tercera** | Epigrafes de Instagram con la voz de la casa: voseo, lenguaje inclusivo, la forma de los resumenes y de las convocatorias |
| **videos-la-tercera** | Guion y armado de entrevistas, reels de resumen y piezas de campana, con los criterios de corte y subtitulos |
| **contexto-la-tercera** | Que es La Tercera, sus areas, espacios y proyectos, y la lista de datos que no se inventan nunca |

## Como se instala

En claude.ai, en **Customize > Plugins > Add > Add marketplace**, pegando:

```
fedesieder-sketch/la-tercera-cowork
```

El paso a paso esta en **[INSTALAR.md](INSTALAR.md)**. Son dos minutos y se hace una
sola vez.

Para repartir entre lxs compas hay un instructivo en PDF, con la identidad de la orga:
**[Instructivo La Tercera.pdf](instructivo/Instructivo%20La%20Tercera.pdf)**. Se arma de
nuevo con:

```
instructivo/armar-pdf.sh
```

## Como se le agregan cosas

Esta explicado en **[AGREGAR.md](AGREGAR.md)**. Cualquier compa con permiso en este
repositorio puede sumar una skill nueva, y le llega sola al resto.

## La regla de la casa

**Ante la duda, preguntar. Siempre.** Ninguna de estas skills inventa fechas, montos,
direcciones ni cantidades: si falta un dato, lo pide. Y nada se publica sin que alguien de
la orga lo apruebe.

## Licencia

El codigo y los textos de este repositorio estan bajo licencia MIT (ver `LICENSE`).
El **logo de La Tercera** no: es de la organizacion y se usa solo para comunicacion de
La Tercera. Las tipografias tienen su propia licencia libre, detallada en
`plugins/la-tercera/skills/flyers-la-tercera/assets/fuentes/LICENCIAS.md`.
