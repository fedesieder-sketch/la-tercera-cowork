# Como instalar las herramientas de La Tercera

Se hace **una sola vez**. Despues se actualiza solo.

## Camino 1: con el archivo (el que anda hoy)

Si te pasaron el archivo **La-Tercera-Comunicacion.zip** por WhatsApp o por Drive:

1. Bajalo a la computadora. No hace falta descomprimirlo.
2. Entra a **claude.ai** y abri el menu de la izquierda.
3. En el menu de la izquierda, toca **Plugins**.
4. Toca **Agregar** y despues **Subir plugin**.
5. Elegi el archivo .zip.

Listo. La contra de este camino: cuando el paquete mejore, hay que repetirlo con el
archivo nuevo.

## Camino 2: con el repositorio (se actualiza solo)

1. Entra a **claude.ai**.
2. En el menu de la izquierda, toca **Plugins**.
3. Arriba a la derecha, toca **Agregar**.
4. En la lista, elegi **Agregar marketplace**.
5. Elegi **Agregar desde un repositorio** (la opcion de abajo).
6. En **URL** pega esto y toca **Sincronizar**:

   ```
   fedesieder-sketch/la-tercera-cowork
   ```

7. Te va a aparecer **La Tercera - Comunicacion**. Toca **Instalar**. Si te ofrece
   sincronizar automaticamente, dejalo prendido: asi te llegan solas las mejoras.

Hay un instructivo en PDF con las capturas de cada paso en
[instructivo/](instructivo/).

## Como se usa

No hay que acordarse de ningun comando. Le escribis a Claude lo que necesitas, en
castellano, y el solo agarra la herramienta que corresponde:

- "Necesito un flyer para la trivia del lunes 12 a las 18:30 en Casa Macacha, con bono
  contribucion."
- "Escribime el copy de Instagram para este flyer."
- "Armame el resumen de la semana para el reel."
- "¿Que tengo que tener en cuenta para editar la entrevista a Ayelen?"

Si te falta un dato, Claude te lo va a pedir en vez de inventarlo. Esa es la idea.

## En Claude Code (la version de terminal)

```
/plugin marketplace add fedesieder-sketch/la-tercera-cowork
/plugin install la-tercera@la-tercera-bariloche
```

## Si algo no anda

**No encuentro "Agregar marketplace".** Fijate que estes en **Plugins**, la del menu de
la izquierda, y que hayas tocado **Agregar** arriba a la derecha. Es la ultima opcion de
esa lista.

**Instale el plugin pero Claude no usa las skills.** Contale explicitamente que es para
La Tercera: "usa la skill de flyers de La Tercera". A partir de ahi las agarra solo.

**Los flyers no se renderizan.** El renderizador necesita Pillow. Pedile a Claude que
corra `pip install pillow` y que vuelva a intentar.

**Quiero ver que cambio.** En Plugins, abri el plugin y buscá la opcion de sincronizar.

## Que NO hace falta

- No hace falta instalar nada en tu computadora.
- No hace falta saber programar.
- No hace falta tener Canva abierto (aunque para piezas raras sigue siendo la mejor
  herramienta; estas skills son para lo que hacemos seguido).
