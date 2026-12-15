# Las herramientas de edicion de la orga

La orga tiene un juego de scripts de Node + ffmpeg para editar las entrevistas. **No corren
en Cowork**: necesitan ffmpeg con libplacebo, una placa de video y los archivos crudos de
las camaras. Estan en la compu donde se edita, en `Herramientas edicion/`.

Esto esta aca para que sepas que existen y que pedir, no para que las corras.

## Que hace cada una

| Script | Para que |
|---|---|
| `preparar-camaras.js` | Toma las camaras crudas de una entrevista y deja un MP4 por camara, sincronizado por audio, del mismo largo y en SDR. Listo para arrastrar a DaVinci o CapCut |
| `auto-edl.js` | Arma la lista de cortes a partir del audio: corta solo en pausas, acorta las pausas largas, reparte entre camaras |
| `check-edl.js` | Transcribe cada corte para ver como empieza y termina, y detectar palabras comidas |
| `render-edicion.js` | Renderiza el video vertical final con los movimientos de camara, los fundidos y el logo |
| `subtitular.js` | Arma los subtitulos karaoke y las tarjetas de frase |
| `sync-tiempo-archivo.js` | Mide el desfase entre dos archivos de camara |

## El flujo completo de una entrevista

1. Sincronizar las camaras (`preparar-camaras.js`), tomando como referencia la que tiene
   mejor audio.
2. Transcribir.
3. Elegir que frases entran y en que orden. **Esto es lo que se puede hacer en Cowork.**
4. Armar el EDL (`auto-edl.js`) y revisarlo (`check-edl.js`).
5. Renderizar (`render-edicion.js`).
6. Subtitular (`subtitular.js`) y revisar la transcripcion a mano.

## Cosas que ya sabemos y conviene no volver a descubrir

- Si una camara viene partida en varios archivos, hay que sincronizar cada archivo aparte.
  Concatenarlos sale mal: el audio suele durar mas que el video y el segundo archivo queda
  corrido.
- El pasaje de HDR a SDR usa la placa de video. Si al mismo tiempo se esta transcribiendo,
  se vuelve diez veces mas lento. Una cosa a la vez.
- En el plano cerrado, si la persona esta corrida del centro, hay que mover el encuadre o
  dejar el corte abierto y tapar el salto con otra imagen.
- La transcripcion automatica siempre hay que corregirla a mano.

## Si no tenes las herramientas

Pedile el armado a quien edita, con el documento de cortes hecho (ver la skill). O edita en
CapCut con los MP4 ya sincronizados: con una camara por pista y todas arrancando en el
frame cero, es manejable.
