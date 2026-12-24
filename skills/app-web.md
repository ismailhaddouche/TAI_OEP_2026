---
name: apps-web-tai
description: Mantener, validar y publicar las apps estáticas de apuntes, tests, supuestos prácticos y flashcards del temario TAI en GitHub Pages.
---

# Apps de estudio

Las interfaces usan HTML, CSS y módulos JavaScript sin dependencias externas. El portal y los recursos compartidos viven en `recursos/apps/`.

Las apps son la versión interactiva de los apuntes, tests, supuestos prácticos y flashcards que se publican en PDF. Ambos formatos se generan a partir de las mismas fuentes del repositorio. El README reúne los [accesos para practicar en línea](../README.md#practicar-en-línea) y las [descargas en PDF](../README.md#descargar-los-cinco-pdf).

| App | Interfaz | Fuente de datos |
| --- | --- | --- |
| Apuntes | `apuntes/app/` | Temas Markdown de `apuntes/bloque-*/tema-*.md` |
| Tests | `apuntes/tests/app/` | Cuestionarios Markdown y sus anexos en `apuntes/tests/` |
| Supuestos prácticos | `apuntes/practico/app/` | Enunciados, solucionarios, diagramas y anexos en `apuntes/practico/` |
| Flashcards | `apuntes/flashcards/app/` | Mazos JSON de `apuntes/flashcards/` |

## Editar

Cambia las preguntas, claves y explicaciones en los cuestionarios, solucionarios y anexos. Cambia las tarjetas en los JSON por tema. Los tests y las flashcards conservan los 34 títulos del programa oficial. El constructor incorpora también los 15 supuestos, con los enunciados y las preguntas en el orden de cada fuente, y vuelca los datos en `dist/apps/`. Tests y supuestos comparten el formato de pregunta en la exportación web.

El `app.js` de tests, supuestos y flashcards configura su sesión a través de [`common.js`](../recursos/apps/assets/common.js), que carga el banco y gestiona los errores. El [selector y el sorteo por bloque o tema](../recursos/apps/assets/bank.js) se comparten entre tests y flashcards. El [renderizado Markdown](../recursos/apps/assets/markdown.js) se comparte entre tests, supuestos y flashcards; el lector usa Pandoc.

Tests y supuestos comparten la [plantilla del examen](../recursos/apps/examen.html) y su [controlador](../recursos/apps/assets/quiz.js). Las flashcards gestionan su cola, gestos y la opción de deshacer en [`study.js`](../apuntes/flashcards/app/study.js). Los nombres del JavaScript usan `camelCase` y las constantes usan `UPPER_CASE`. El constructor Python usa `snake_case` para funciones y variables. Los textos de la interfaz están en español.

Conserva las rutas relativas de los recursos para que funcionen bajo el prefijo del repositorio o en un fork. El contenido didáctico se inserta como texto y se da formato a los fragmentos de código y a los enlaces. Las citas de los anexos apuntan a los archivos del repositorio y al apartado correspondiente.

## Estilo compartido

Las cuatro apps y el portal usan `recursos/apps/assets/base.css`: fondo blanco, texto negro, azul bolígrafo (`#174A9C`) para navegación y acciones principales y rojo (`#C00000`) para títulos, avisos y errores. La corrección de respuestas añade siempre una etiqueta textual, no depende solo del color.

La estética es la de un cuaderno: cuadrícula gris #EEEEEE de 5 mm como los PDF, contornos rectos de grosor uniforme y sin sombras decorativas. Los controles conservan superficies de alto contraste. El logotipo compartido y favicon es [tortuga.svg](../recursos/apps/assets/tortuga.svg), una tortuga con gorra; usa siempre rutas relativas. El portal funciona como índice de cuatro secciones.

Los acentos de bloque se generan en `dist/apps/assets/bloques.css` desde `COLORES_BLOQUES` en [scripts/pdf/estilo/__init__.py](../scripts/pdf/estilo/__init__.py), la misma paleta que usa el ribete superior de los PDF. No dupliques sus valores en CSS ni JavaScript. El atributo `data-block` y las variables `--block-color` y `--block-tint` aplican contornos de grosor uniforme, etiquetas y fondos suaves, sin destacar un único borde al contenido activo, sin cambiar la navegación general.

- Apuntes: el tema seleccionado determina el bloque de todas sus píldoras.
- Tests y flashcards: el bloque se actualiza con cada pregunta o tarjeta, incluso en sesiones mezcladas. El mapa de preguntas y el desglose de resultados conservan el color de cada bloque.
- Supuestos: el enunciado es de Desarrollo (III). Cada pregunta toma el bloque de las referencias de su anexo explicativo; si cita varios bloques o ninguno, conserva la base neutra.

## Lector de apuntes

El constructor descubre los temas de las carpetas de bloques por su numeración, obtiene los encabezados del Markdown (todos los niveles) y genera un índice y un JSON por tema. No se editan los JSON generados ni se mantienen listas manuales de apartados.

- El lector conserva el marcado fluorescente `<mark>` de las fuentes de Apuntes, sin alterar sus colores de texto.
- Cada encabezado tiene una píldora propia para anunciar el cambio de apartado. La jerarquía se conserva y el selector incluye sus descendientes.
- Cada párrafo ocupa una píldora; si suma menos de 50 palabras, se añade el siguiente párrafo del mismo encabezado hasta alcanzar 50 palabras o encontrar otro tipo de bloque. No se corta un párrafo largo ni se mezclan secciones.
- Las tablas, listas, fragmentos de código e imágenes se mantienen completos en píldoras independientes; las tablas se desplazan horizontalmente y las imágenes se pueden abrir a tamaño completo. Las leyendas en negrita que preceden inmediatamente a una figura o tabla se conservan con ella.
- Mermaid se renderiza a archivos SVG durante la construcción con Chromium; las imágenes originales se copian al sitio. La app no descarga Mermaid ni necesita un servicio externo en tiempo de lectura. Los enlaces locales de los apuntes apuntan a su fuente en el repositorio.
- Un cambio del Markdown, sus apartados o imágenes se incorpora al reconstruir con `scripts.apps_web`. El selector, las píldoras y su orden se generan de nuevo.

## Probar en local

Desde la raíz, ejecuta:

```bash
# Instalar Pandoc con el gestor de paquetes del sistema.
python -m pip install playwright
python -m playwright install chromium
npm install --no-save --package-lock=false mermaid@11.12.0
python -m scripts.apps_web
python -m scripts.validar_app_apuntes
python -m scripts.validar_app_estilo
python -m http.server 8000 --directory dist/apps
```

Abre [el portal de las apps](http://localhost:8000/) para comprobar las cuatro interfaces. El validador del lector contrasta todos los bloques de texto, tablas y diagramas con la fuente, verifica sus recursos y prueba la navegación en Chromium móvil. El validador de estilo comprueba el logotipo, la cuadrícula, los bordes uniformes, la navegación y los colores de bloque en las cinco páginas en móvil y escritorio. El constructor comprueba los 34 cuestionarios, los 34 mazos, los 15 supuestos y sus anexos. Si cambias los validadores, ejecuta también `python -m scripts.pdf.validar_fuentes`.

- En apuntes, selecciona un apartado con subapartados, verifica que se anuncien sus encabezados y que las tablas e imágenes se vean completas. Prueba los botones, las flechas y los gestos, incluyendo la última píldora.
- En tests, inicia una sesión por bloques o por tema. Cada inicio vuelve a sortear preguntas sin repetirlas dentro del test. Cuando eliges varios bloques, el muestreo incluye al menos una pregunta de cada uno. Comprueba la corrección inmediata y usa el navegador de preguntas en el modo final para cambiar una respuesta. Finaliza y revisa los errores y las omisiones.
- En supuestos, elige un caso y abre su diagrama. Comprueba el enunciado, las preguntas con código y las explicaciones en los dos modos. En el modo final, verifica que puedes modificar respuestas y finalizar con preguntas pendientes.
- En flashcards, la izquierda devuelve la tarjeta al final de la cola y la derecha la retira. Deshacer restaura la última tarjeta y su estado. Verifica los botones, las flechas y los gestos en móvil. Reiniciar sortea una selección con la misma configuración y recargar vuelve a la pantalla de configuración.

## Publicar

En **Settings → Pages → Build and deployment**, elige **GitHub Actions** como origen. El [workflow de las apps](../.github/workflows/publicar-apps.yml) se ejecuta en cada push a `main` y de forma manual en **Actions**. Publica el portal, `apuntes/`, `tests/`, `practico/` y `flashcards/` en la URL de Pages del repositorio. En un fork, habilita Actions y selecciona GitHub Actions en Pages. El propietario, nombre del repositorio y commit se obtienen automáticamente de los contextos de GitHub; solo actualiza los enlaces de la tabla de apps del README con la URL que indica Pages. No necesitas secretos ni una rama `gh-pages`. Mantén las rutas relativas de HTML, JavaScript, CSS, datos e imágenes. El [apartado de configuración del fork](../README.md#publicar-las-apps-desde-un-fork) reúne las instrucciones y ejemplos para generar en local. Los valores locales compartidos están en [configuracion.py](../scripts/configuracion.py); `--repositorio` y `--referencia` los sustituyen sin cambiar código.
