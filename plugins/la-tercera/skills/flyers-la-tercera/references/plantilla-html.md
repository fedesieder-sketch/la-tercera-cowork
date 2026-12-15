# La plantilla HTML (solo si tenes navegador)

El camino principal de esta skill es `scripts/render_placa.py`, que no necesita navegador
y por eso funciona en Cowork. Esta plantilla HTML es el camino viejo, y sigue siendo util
cuando:

- estas trabajando en la app de escritorio o en tu compu, con Chrome o Edge instalado, y
- la pieza necesita algo que el spec de Python no da (una forma, un degrade raro, un
  recorte particular), y queres tocar CSS a mano.

## Archivos

- `assets/plantilla/placa.html` — el HTML. Lee los textos de `placas.js`.
- `assets/plantilla/placas.js` — los textos y encuadres, como ejemplo (son los de la
  campana "Ninguna familia sin cena").

## Como se usa

1. Copia los dos archivos a la carpeta de la campana, junto con una carpeta `fotos/`.
2. Edita `placas.js` con tus textos.
3. Abri `placa.html?id=1-1` en el navegador para ver como va quedando.
4. Para el PNG, saca una captura con Chrome en modo headless:

```bash
"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --disable-gpu \
  --hide-scrollbars --allow-file-access-from-files --window-size=1080,1350 \
  --virtual-time-budget=4000 --screenshot="C:/ruta/render/1-1.png" \
  "file:///C:/ruta/placa.html?id=1-1"
```

Para historias: `--window-size=1080,1920` y agregale `&fmt=story` a la URL.

## Ojo

- La plantilla usa rutas relativas (`../fuentes/`, `../logos/`). Si la copias a otro lado,
  arregla esas rutas.
- Open Sans no trae la flecha del carrusel; en el navegador la saca de una tipografia del
  sistema. En otra computadora puede verse distinta. El renderizador de Python la dibuja,
  asi que ahi siempre sale igual.
- Lo que hagas aca **no** vuelve solo al spec de Python. Si la pieza va a repetirse,
  conviene llevarla al spec.
