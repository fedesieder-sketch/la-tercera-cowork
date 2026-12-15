---
name: videos-la-tercera
description: Planifica, guiona y arma videos de La Tercera Bariloche: entrevistas, reels de resumen y piezas de campana, con los cortes, subtitulos y colores de la orga.
---

# Videos de La Tercera

La orga hace, sobre todo, tres cosas en video: **entrevistas** a compas y vecinxs
("Historias que hacen ronda", "Mate con militancia"), **reels de resumen** de la semana y
**piezas de campana** cortas. Esta skill tiene los criterios de la casa para las tres.

## Lo primero: que se puede hacer donde

| Tarea | En Cowork | En la compu con las herramientas |
|---|---|---|
| Guion, estructura, seleccion de frases | si | si |
| Subtitulos a partir de una transcripcion | si | si |
| Copy del posteo | si | si |
| Placa de portada o de cierre | si (skill `flyers-la-tercera`) | si |
| Cortar, sincronizar camaras, exportar | no | si |

Cowork no tiene ffmpeg ni las camaras: no intentes editar ahi. Lo que si podes hacer es
dejar **todo lo decidido** (que frase entra, en que orden, que dice cada placa) para que el
armado final sea mecanico.

Si alguien tiene el conector de **HyperFrames** instalado, ese es el camino para armar
piezas de motion y placas animadas sin tocar la compu.

## Antes de empezar

- ¿De que proyecto o secretaria sale el video?
- ¿Para donde va? Reel vertical (1080x1920) es el formato por defecto.
- ¿Cuanto dura? Las entrevistas de la orga se editan a **2 minutos**. Los resumenes, menos.
- ¿Hay transcripcion? Si no, pedila o generala antes de guionar.
- ¿Quien aparece y dio su ok para que se publique? **Esto se pregunta siempre.**

## Entrevistas

La forma de la casa, aprendida en "Historias que hacen ronda":

1. **Entra la voz, no la presentacion.** Arranca con una frase fuerte de la persona, no con
   "hola, soy...".
2. **Una idea por bloque.** Cada corte tiene que cerrar una idea; no se corta a mitad de
   una frase.
3. **Cortar solo en las pausas** del audio. Si la pausa cae en la frase siguiente, se
   respeta la frase y se mueve el corte.
4. **Las pausas largas se acortan**, no se dejan enteras.
5. **Alternar camara** entre plano abierto y cerrado en cada corte, con un movimiento muy
   leve (se acerca en el abierto, se abre en el cerrado). Cortes secos.
6. **Tarjeta de cierre** con la frase que resume la entrevista.
7. El **logo celeste** va arriba a la derecha, chico.

Lo que no: musica arriba de la voz, efectos de transicion, texto que tape la cara.

## Subtitulos

Los subtitulos son obligatorios: la mayoria mira sin audio.

- Estilo karaoke: **Open Sans 800, blanca**, con la palabra que se esta diciendo en un
  **recuadro magenta `#C21E9E`**.
- Las tarjetas de frase van en **Bebas**, sobre papel con cinta **celeste `#3ED6D2`**, y la
  palabra clave en magenta.
- Renglones cortos: tres o cuatro palabras. Se lee en un telefono, en movimiento.
- Corregir siempre la transcripcion automatica a mano: nombres propios, "x" inclusiva,
  palabras de la zona. Whisper se come los nombres mapuche y los apodos.

## Reels de resumen

Misma logica que el copy de resumen (skill `copys-la-tercera`): una actividad por bloque,
con su placa o su clip, y cierre de identidad. Que cada bloque diga **para que** fue esa
actividad, no solo que paso.

## Como entregar el trabajo

Si no podes renderizar, deja un documento con:

- La lista de cortes: tiempo de entrada y salida de cada frase que entra, con el texto.
- El orden final.
- Que dice cada placa y en que momento aparece.
- El copy del posteo.
- Que falta y quien lo tiene que hacer.

Eso es lo que hace que el armado final lleve una tarde y no una semana.

## Mas detalle

- `references/edicion.md` — las herramientas de edicion que tiene la orga, que hace cada
  una y que hace falta para correrlas.
