---
name: apps-web-tai
description: Mantener, validar y publicar las apps estáticas de tests, supuestos prácticos y flashcards del temario TAI en GitHub Pages.
---

# Apps de estudio

Las interfaces usan HTML, CSS y módulos JavaScript sin dependencias externas. El portal y los recursos compartidos viven en `recursos/apps/`.

Las apps son la versión interactiva de los tests, supuestos prácticos y flashcards que se publican en PDF. Ambos formatos se generan a partir de las mismas fuentes del repositorio. El README reúne los [accesos para practicar en línea](../README.md#practicar-en-línea) y las [descargas en PDF](../README.md#descargar-los-cinco-pdf).

| App | Interfaz | Fuente de datos |
| --- | --- | --- |
| Tests | `apuntes/tests/app/` | Cuestionarios Markdown y sus anexos en `apuntes/tests/` |
| Supuestos prácticos | `apuntes/practico/app/` | Enunciados, solucionarios, diagramas y anexos en `apuntes/practico/` |
| Flashcards | `apuntes/flashcards/app/` | Mazos JSON de `apuntes/flashcards/` |

## Editar

Cambia las preguntas, claves y explicaciones en los cuestionarios, solucionarios y anexos. Cambia las tarjetas en los JSON por tema. Los tests y las flashcards conservan los 34 títulos del programa oficial. El constructor incorpora también los 15 supuestos, con los enunciados y las preguntas en el orden de cada fuente, y vuelca los datos en `dist/apps/`. Tests y supuestos comparten el formato de pregunta en la exportación web.

El `app.js` de cada app configura su sesión a través de [`common.js`](../recursos/apps/assets/common.js), que carga el banco y gestiona los errores. El [selector y el sorteo por bloque o tema](../recursos/apps/assets/bank.js) se comparten entre tests y flashcards. El [renderizado Markdown](../recursos/apps/assets/markdown.js) se comparte entre las tres apps.

Tests y supuestos comparten la [plantilla del examen](../recursos/apps/examen.html) y su [controlador](../recursos/apps/assets/quiz.js). Las flashcards gestionan su cola, gestos y la opción de deshacer en [`study.js`](../apuntes/flashcards/app/study.js). Los nombres del JavaScript usan `camelCase` y las constantes usan `UPPER_CASE`. El constructor Python usa `snake_case` para funciones y variables. Los textos de la interfaz están en español.

Conserva las rutas relativas de los recursos para que funcionen bajo el prefijo del repositorio o en un fork. El contenido didáctico se inserta como texto y se da formato a los fragmentos de código y a los enlaces. Las citas de los anexos apuntan a los archivos del repositorio y al apartado correspondiente.

## Probar en local

Desde la raíz, ejecuta:

```bash
python -m scripts.apps_web
python -m http.server 8000 --directory dist/apps
```

Abre [el portal de las apps](http://localhost:8000/) para comprobar las tres interfaces. El constructor comprueba los 34 cuestionarios, los 34 mazos, los 15 supuestos y sus anexos. Si cambias los validadores, ejecuta también `python -m scripts.pdf.validar_fuentes`.

- En tests, inicia una sesión por bloques o por tema. Cada inicio vuelve a sortear preguntas sin repetirlas dentro del test. Cuando eliges varios bloques, el muestreo incluye al menos una pregunta de cada uno. Comprueba la corrección inmediata y usa el navegador de preguntas en el modo final para cambiar una respuesta. Finaliza y revisa los errores y las omisiones.
- En supuestos, elige un caso y abre su diagrama. Comprueba el enunciado, las preguntas con código y las explicaciones en los dos modos. En el modo final, verifica que puedes modificar respuestas y finalizar con preguntas pendientes.
- En flashcards, la izquierda devuelve la tarjeta al final de la cola y la derecha la retira. Deshacer restaura la última tarjeta y su estado. Verifica los botones, las flechas y los gestos en móvil. Reiniciar sortea una selección con la misma configuración y recargar vuelve a la pantalla de configuración.

## Publicar

En **Settings → Pages → Build and deployment**, elige **GitHub Actions** como origen. El [workflow de las apps](../.github/workflows/publicar-apps.yml) se ejecuta en cada push a `main` y de forma manual en **Actions**. Publica el portal, `tests/`, `practico/` y `flashcards/` en la URL de Pages del repositorio. Usa las URL del fork si lo publicas en otro repositorio.
