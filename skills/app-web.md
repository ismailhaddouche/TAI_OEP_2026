---
name: apps-web-tai
description: Mantener, validar y publicar las apps estáticas de apuntes, flashcards, tests, supuestos prácticos y exámenes oficiales del temario TAI en GitHub Pages.
---

# Apps de estudio

Las interfaces usan HTML, CSS y módulos JavaScript sin dependencias externas. El portal y los recursos compartidos viven en `recursos/apps/`.

Las apps son la versión interactiva de los apuntes, flashcards, tests y supuestos prácticos que se publican en PDF. Ambos formatos se generan a partir de las mismas fuentes del repositorio. La app de exámenes oficiales se genera desde el archivo histórico del INAP y es independiente de los PDF y los bancos de práctica. El README reúne los [accesos para practicar en línea](../README.md#practicar-en-línea) y las [descargas en PDF](../README.md#descargar-los-seis-pdf).

| App | Interfaz | Fuente de datos |
| --- | --- | --- |
| Apuntes | `apuntes/app/` | Temas Markdown de `apuntes/bloque-*/tema-*.md` |
| Flashcards | `apuntes/flashcards/app/` | Mazos JSON de `apuntes/flashcards/` |
| Tests | `apuntes/tests/app/` | JSON por tema de `apuntes/tests/` |
| Supuestos | `apuntes/practico/app/` | JSON por caso de `apuntes/practico/` y SVG de `apuntes/practico/diagramas/` |
| Exámenes | `apuntes/examenes/app/` | JSON de `apuntes/examenes/` y capturas originales de `recursos/examenes/` |

## Editar

Cambia las preguntas, claves y explicaciones en el mismo objeto del JSON de Tests o Supuestos; cambia `statement` para el enunciado general del Supuesto. Cambia las flashcards en los JSON por tema. Los tests y las flashcards conservan los 34 títulos del programa oficial. El constructor incorpora también todos los supuestos de ambas modalidades, con los enunciados y las preguntas en el orden de cada fuente, y vuelca los datos en `dist/apps/`. Tests y supuestos comparten el formato de pregunta en la exportación web. Los Tests admiten un número variable de preguntas por tema (mínimo 100); el constructor obtiene el total de los arrays `questions`. Los datos de `dist/apps/` son derivados: nunca editar los `data.json` de salida. La validación de la app coteja enunciados, alternativas, claves y explicaciones con los JSON fuente de los 34 temas y todos los casos. Las preguntas procedentes del INAP conservan su metadato `origin`, del que se genera el enlace al examen original. Los campos Markdown se conservan y el constructor transforma `answer` (A–D) al índice de la opción que usa la interfaz; no se modifica la corrección ni el diseño.

El `app.js` de tests, supuestos y flashcards configura su sesión a través de [`common.js`](../recursos/apps/assets/common.js), que carga el banco y gestiona los errores. El [selector múltiple y el sorteo equilibrado por tema](../recursos/apps/assets/bank.js) se comparten entre tests y flashcards. El [renderizado Markdown](../recursos/apps/assets/markdown.js) se comparte entre tests, supuestos y flashcards; el lector usa Pandoc.

Tests y supuestos comparten la [plantilla del examen](../recursos/apps/examen.html) y su [controlador](../recursos/apps/assets/quiz.js). Las flashcards gestionan su cola, gestos y la opción de deshacer en [`study.js`](../apuntes/flashcards/app/study.js). Los nombres del JavaScript usan `camelCase` y las constantes usan `UPPER_CASE`. El constructor Python usa `snake_case` para funciones y variables. Los textos de la interfaz están en español.

Conserva las rutas relativas de los recursos para que funcionen bajo el prefijo del repositorio o en un fork. Todas las cabeceras (portal y cinco apps) incluyen un enlace «GitHub»; el generador sustituye `__TAI_REPOSITORIO__` por la URL de `--repositorio` o el contexto de Actions, sin hardcodear el repositorio original. El contenido didáctico se inserta como texto y se da formato a los fragmentos de código y a los enlaces. Las citas de los anexos apuntan a los archivos del repositorio y al apartado correspondiente.

## Selección de bloques y temas (Tests y Flashcards)

- La configuración empieza con todos los bloques y temas marcados. Permite marcar/desmarcar bloques individualmente o todos a la vez. Solo se muestran los grupos de temas de los bloques marcados; cada grupo aparece colapsado por defecto y solo se despliega mediante su encabezado. Marcar o desmarcar temas preserva el estado de los grupos visibles. Permite marcar/desmarcar cada tema o todos sus temas. El control global de temas actúa únicamente sobre los bloques visibles.
- Desmarcar un bloque excluye inmediatamente su banco. Si se vuelve a marcar en la misma configuración, se recupera la selección de temas de ese bloque, con su grupo colapsado. No se guarda al recargar la app. Sin temas seleccionados, no se puede comenzar una sesión.
- El máximo de preguntas o flashcards se calcula sumando las entradas de los temas seleccionados, sin importar la cantidad de otros temas. El mínimo cubre los bloques con al menos un tema marcado.
- Cada inicio o reinicio realiza un sorteo nuevo y sin reposición, con reparto lo más equilibrado posible **por tema**, no por bloque. Por ejemplo, 20 preguntas de 5 temas son 4 preguntas de cada tema, escogidas aleatoriamente del banco del tema y mezcladas al final. Las plazas sobrantes se asignan aleatoriamente entre temas; si un tema se agota se redistribuyen. Si la cantidad es menor que el número de temas, se sortean temas distintos, con al menos uno de cada bloque con temas seleccionados.
- `bank.js` contiene la selección y el algoritmo común. Ambas apps deben mantener la misma configuración, estética, límites y comportamiento (sin alterar los modos de corrección ni la cola de repaso).

## Selección de modalidad (Supuestos)

- Antes de elegir el caso, seleccionar Desarrollo (bloques II + III) o Sistemas (bloques II + IV). No hay modalidad preseleccionada. Se muestran únicamente los casos de la modalidad elegida, conservando el ID global de la fuente.
- Cambiar de modalidad limpia la selección anterior y deshabilita el inicio hasta elegir un caso. Cuando una modalidad esté vacía, mostrar un aviso explícito y deshabilitar el selector y el inicio; no crear ejercicios ficticios.
- Los nuevos casos válidos entran automáticamente al reconstruir la app desde los JSON, sin listas manuales. Las respuestas y los dos modos de corrección se mantienen sin cambios. Al recargar se reinicia la aplicación.

## Estilo compartido

Las cinco apps y el portal usan `recursos/apps/assets/base.css`: fondo blanco, texto negro, azul bolígrafo (`#174A9C`) para navegación y acciones principales y rojo (`#C00000`) para títulos, avisos y errores. La corrección de respuestas añade siempre una etiqueta textual, no depende solo del color.

La estética es la de un cuaderno: cuadrícula gris #EEEEEE de 5 mm como los PDF, contornos rectos de grosor uniforme y sin sombras decorativas. Los controles conservan superficies de alto contraste. El logotipo compartido y favicon es [tortuga.svg](../recursos/apps/assets/tortuga.svg), una tortuga con gorra; usa siempre rutas relativas. El portal funciona como índice de cinco secciones. El orden de sus accesos y de los menús de las apps es fijo: Apuntes → Flashcards → Tests → Supuestos → Exámenes. En los menús, GitHub aparece al final.

Los acentos de bloque se generan en `dist/apps/assets/bloques.css` desde `COLORES_BLOQUES` en [scripts/pdf/estilo/__init__.py](../scripts/pdf/estilo/__init__.py), la misma paleta que usa el ribete superior de los PDF. No dupliques sus valores en CSS ni JavaScript. El atributo `data-block` y las variables `--block-color` y `--block-tint` aplican contornos de grosor uniforme, etiquetas y fondos suaves, sin destacar un único borde al contenido activo, sin cambiar la navegación general.

- Apuntes: el tema seleccionado determina el bloque de todas sus píldoras.
- Tests y flashcards: el bloque se actualiza con cada pregunta o flashcard, incluso en sesiones mezcladas. El mapa de preguntas y el desglose de resultados conservan el color de cada bloque.
- Supuestos: cada caso declara `modality` y la exportación incluye `modalityLabel` y `blocks` desde el inventario canónico. El enunciado y el selector muestran un ribete de dos colores (II + III o II + IV). El contorno del enunciado emplea el bloque principal III o IV. Cada pregunta toma el bloque de los enlaces a Apuntes de su campo `explanation`; si cita ambos bloques, conserva la base neutra.
- Exámenes: la primera parte conserva la base neutra; la segunda usa el bloque III o IV del supuesto elegido. No se asigna un bloque a las preguntas de teoría sin clasificación oficial.

## Lector de apuntes

El constructor descubre los temas de las carpetas de bloques por su numeración, obtiene los encabezados del Markdown (todos los niveles) y genera un índice y un JSON por tema. No se editan los JSON generados ni se mantienen listas manuales de apartados.

- El lector conserva el marcado fluorescente `<mark>` de las fuentes de Apuntes, sin alterar sus colores de texto.
- Cada encabezado tiene una píldora propia para anunciar el cambio de apartado. La jerarquía se conserva y el selector incluye sus descendientes.
- Cada párrafo ocupa una píldora; si suma menos de 50 palabras, se añade el siguiente párrafo del mismo encabezado hasta alcanzar 50 palabras o encontrar otro tipo de bloque. No se corta un párrafo largo ni se mezclan secciones.
- Las tablas, listas, fragmentos de código e imágenes se mantienen completos en píldoras independientes; las tablas se desplazan horizontalmente y las imágenes se pueden abrir a tamaño completo. Las leyendas en negrita que preceden inmediatamente a una figura o tabla se conservan con ella.
- Mermaid se renderiza a archivos SVG durante la construcción con Chromium; las imágenes originales se copian al sitio. La app no descarga Mermaid ni necesita un servicio externo en tiempo de lectura. Los enlaces locales de los apuntes apuntan a su fuente en el repositorio.
- Un cambio del Markdown, sus apartados o imágenes se incorpora al reconstruir con `scripts.apps_web`. El selector, las píldoras y su orden se generan de nuevo.

## Exámenes

Solo se incorporan cuadernillos del INAP cuyo texto se pueda extraer directamente del PDF, sin OCR ni captura de páginas; se conservan imágenes de figuras originales cuando son necesarias. Las claves definitivas prevalecen y pueden cotejarse visualmente si la plantilla es una imagen. No se duplican modelos que únicamente reordenan preguntas.

El constructor descubre los JSON de `apuntes/examenes/` y conserva íntegra su estructura dentro de `dist/apps/examenes/data.json`, como una lista de exámenes ordenados por fecha. Copia las capturas a `dist/apps/examenes/recursos/examenes/`, manteniendo las rutas relativas de cada JSON. No se editan los datos generados ni se incluye un listado fijo de años. `python -m scripts.validar_examenes` comprueba el inventario, las preguntas, las claves, las anulaciones y las rutas de imágenes antes de publicar.

- Elige un examen por fecha y modelo, y solo uno de sus dos supuestos. Se conservan las 85 preguntas de teoría (80 ordinarias y 5 reservas) y las 25 del supuesto elegido (20 ordinarias y 5 reservas) en su orden original, sin sorteo ni reordenación de las alternativas.
- Al pasar a la segunda parte, anuncia el supuesto que va a comenzar. El botón «Ver enunciado» permanece disponible durante la práctica y permite abrir su texto con las capturas originales. Conserva la posición de cada captura con `despues_de_parrafo` y los contextos intercalados con `contextos`.
- En la corrección inmediata, confirma una respuesta o la deja en blanco y muestra la clave, acierto, error o anulación. En la corrección final, permite navegar y modificar las respuestas sin revelar las claves hasta finalizar el examen.
- Calcula la puntuación directa de cada parte por separado: aciertos − errores/3. Las preguntas en blanco no penalizan, las anuladas no puntúan y las reservas válidas sustituyen a las ordinarias anuladas por su orden, sin contar las restantes. Los máximos son 80 puntos en teoría y 20 en práctica. No identifiques estas cifras con la calificación transformada del proceso selectivo.
- Mantén el archivo histórico separado del banco de tests y de los supuestos redactados por el grupo. Las claves definitivas pertenecen a cada convocatoria; no se ajustan retrospectivamente a la normativa o tecnologías vigentes.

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
python -m scripts.validar_app_examenes
python -m http.server 8000 --directory dist/apps
```

Si se ha construido con `--repositorio` y `--referencia` personalizados, pasa los mismos parámetros a `scripts.validar_app_estilo` para cotejar los enlaces generados.

Abre [el portal de las apps](http://localhost:8000/) para comprobar las cinco interfaces. El validador del lector contrasta todos los bloques de texto, tablas y diagramas con la fuente, verifica sus recursos y prueba la navegación en Chromium móvil. El validador de estilo comprueba el logotipo, la cuadrícula, los bordes uniformes, la navegación y los colores de bloque en las seis páginas en móvil y escritorio. El constructor comprueba los 34 cuestionarios, los 34 mazos, todos los supuestos y sus anexos, y el archivo de exámenes oficiales. Si cambias los validadores, ejecuta también `python -m scripts.pdf.validar_fuentes`.

- En apuntes, selecciona un apartado con subapartados, verifica que se anuncien sus encabezados y que las tablas e imágenes se vean completas. Prueba los botones, las flechas y los gestos, incluyendo la última píldora.
- En Tests y Flashcards, prueba una selección de varios bloques y temas concretos. Verifica que solo aparezcan los temas elegidos, que los límites se actualicen y que, al elegir 5 temas y 20 entradas, salgan exactamente 4 de cada uno, sin repeticiones. Prueba también una cantidad no divisible y desmarca un bloque y vuelve a marcarlo. Cada nuevo inicio o reinicio sortea de nuevo. Comprueba la corrección inmediata y usa el navegador de preguntas en el modo final para cambiar una respuesta. Finaliza y revisa los errores y las omisiones.
- En supuestos, prueba ambas modalidades, el cambio de modalidad, el filtrado de casos y el estado vacío. Elige un caso y abre su diagrama. Comprueba el enunciado, las preguntas con código y las explicaciones en los dos modos. En el modo final, verifica que puedes modificar respuestas y finalizar con preguntas pendientes.
- En exámenes oficiales, comprueba los años y modelos, la transición entre partes y la consulta del enunciado. Prueba los dos modos, incluyendo cambios de respuesta, anulaciones, reservas computables, omisiones y las puntuaciones separadas.
- En flashcards, la izquierda devuelve la flashcard al final de la cola y la derecha la retira. Deshacer restaura la última flashcard y su estado. Verifica los botones, las flechas y los gestos en móvil. Reiniciar sortea una selección con la misma configuración y recargar vuelve a la pantalla de configuración.

## Publicar

En **Settings → Pages → Build and deployment**, elige **GitHub Actions** como origen. El [workflow de las apps](../.github/workflows/publicar-apps.yml) se ejecuta en cada push a `main` y de forma manual en **Actions**. Publica el portal, `apuntes/`, `flashcards/`, `tests/`, `practico/` y `examenes/` en la URL de Pages del repositorio. En un fork, habilita Actions y selecciona GitHub Actions en Pages. El propietario, nombre del repositorio y commit se obtienen automáticamente de los contextos de GitHub; solo actualiza los enlaces de la tabla de apps del README con la URL que indica Pages. No necesitas secretos ni una rama `gh-pages`. Mantén las rutas relativas de HTML, JavaScript, CSS, datos e imágenes. El [apartado de configuración del fork](../README.md#publicar-las-apps-desde-un-fork) reúne las instrucciones y ejemplos para generar en local. Los valores locales compartidos están en [configuracion.py](../scripts/configuracion.py); `--repositorio` y `--referencia` los sustituyen sin cambiar código.
