# Como sumarle una skill al paquete

Una skill es una carpeta con un archivo `SKILL.md` adentro. Nada mas.

## Lo mas facil: pedirselo a Claude

Clona este repositorio (`git clone https://github.com/fedesieder-sketch/la-tercera-cowork.git`), abri una sesion de Claude Code ahi adentro
y decile algo como:

> Agregá una skill nueva al plugin de La Tercera, que se llame `newsletter-la-tercera` y
> sirva para armar el newsletter bimensual. Segui la forma de las que ya estan.

Despues revisa lo que escribio y subilo.

## A mano

1. Crea la carpeta `plugins/la-tercera/skills/<nombre-de-la-skill>/`.
2. Adentro, un `SKILL.md` que empiece asi:

   ```markdown
   ---
   name: nombre-de-la-skill
   description: Para que sirve y cuando usarla. Maximo 200 caracteres.
   ---

   # Titulo

   El contenido: como se hace la cosa, paso a paso.
   ```

   El `name` tiene que ser **igual** al nombre de la carpeta.

3. Si la skill necesita archivos de apoyo, van en subcarpetas:
   - `references/` para documentos largos que Claude lee cuando los necesita
   - `assets/` para tipografias, logos, plantillas
   - `scripts/` para programas

4. Subi el cambio a este repositorio.

Al resto de lxs compas le llega sola la proxima vez que Claude sincronice, o cuando toquen
**Check for updates**.

## Como escribir una buena skill

- La `description` es lo unico que Claude lee siempre. Tiene que decir **cuando** usarla,
  no solo que hace. Si dice "para flyers de La Tercera", se activa cuando alguien pide un
  flyer de La Tercera.
- Escribi instrucciones, no explicaciones. "Pedi la fecha antes de disenar" funciona mejor
  que "es importante tener la fecha".
- Lo largo va en `references/`, no en el `SKILL.md`. El `SKILL.md` se lee entero cada vez.
- Pone los errores que ya cometimos. Eso es lo que no esta en ningun lado.

## Antes de subir

Si tenes Claude Code instalado, podes chequear que no haya errores:

```
claude plugin validate .
```

Tiene que terminar con **Validation passed**.
