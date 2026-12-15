# Como instalar las herramientas de La Tercera

Se hace **una sola vez**. Despues se actualiza solo.

## En Cowork o en claude.ai

1. Entra a **claude.ai** y abri el menu de la izquierda.
2. Busca **Customize** (en algunas versiones dice **Explore**) y entra a **Plugins**.
3. Tocá **Add** y despues **Add marketplace**.
4. Pegá esto y confirmá:

   ```
   latercera-bariloche/cowork
   ```

5. Te va a aparecer el plugin **La Tercera - Comunicacion**. Tocá **Install**.
6. Si te ofrece **Sync automatically**, dejalo prendido: asi te llegan solas las mejoras.

Listo. No hay nada mas que configurar.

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
/plugin marketplace add latercera-bariloche/cowork
/plugin install la-tercera@la-tercera-bariloche
```

## Si algo no anda

**No me aparece "Add marketplace".** Fijate que estes en la seccion Plugins y no en
Skills. Son parecidas pero distintas.

**Instale el plugin pero Claude no usa las skills.** Contale explicitamente que es para
La Tercera: "usa la skill de flyers de La Tercera". A partir de ahi las agarra solo.

**Los flyers no se renderizan.** El renderizador necesita Pillow. Pedile a Claude que
corra `pip install pillow` y que vuelva a intentar.

**Quiero ver que cambio.** En Customize > Plugins, abri el plugin y toca
**Check for updates**.

## Que NO hace falta

- No hace falta instalar nada en tu computadora.
- No hace falta saber programar.
- No hace falta tener Canva abierto (aunque para piezas raras sigue siendo la mejor
  herramienta; estas skills son para lo que hacemos seguido).
