---
name: apps-web-tai
description: Mantener, validar y publicar las apps estáticas de tests y flashcards del temario TAI en GitHub Pages.
---

# Apps de estudio

Las interfaces usan HTML, CSS y módulos JavaScript sin dependencias externas. El portal y los recursos compartidos viven en `recursos/apps/`.

| App | Interfaz | Fuente de datos |
| --- | --- | --- |
| Tests | `apuntes/tests/app/` | Cuestionarios Markdown y sus anexos en `apuntes/tests/` |
| Flashcards | `apuntes/flashcards/app/` | Mazos JSON de `apuntes/flashcards/` |

## Editar

Cambia las preguntas, claves y explicaciones en los cuestionarios y sus anexos. Cambia las tarjetas en los JSON por tema. El constructor toma de esas fuentes los 34 temas y conserva los títulos del programa oficial. Guarda los datos en `dist/apps/`, que se vuelve a construir en GitHub Actions.

Conserva las rutas relativas de los recursos para que funcionen bajo el prefijo del repositorio o en un fork. El contenido didáctico se inserta como texto y se da formato a los fragmentos de código y a los enlaces. Las citas de los anexos apuntan a los archivos del repositorio y al apartado correspondiente.

## Probar en local

Desde la raíz, ejecuta:

```bash
python -m scripts.apps_web
python -m http.server 8000 --directory dist/apps
```

Abre [el portal de las apps](http://localhost:8000/) para comprobar ambas interfaces. El constructor comprueba los 34 cuestionarios, los 34 anexos y los 34 mazos. Si cambias los validadores, ejecuta también `python -m scripts.pdf.validar_fuentes`.

- En tests, inicia una sesión con uno o varios bloques. Cada inicio vuelve a sortear las preguntas sin repetirlas dentro del test. El muestreo incluye al menos una pregunta de cada bloque seleccionado. Comprueba la respuesta y su justificación en el modo inmediato. En el modo final, cambia alguna respuesta con **Anterior** y **Siguiente**, finaliza y revisa la corrección.
- En flashcards, elige bloques y número de tarjetas. Puedes limitar el repaso a un tema de los bloques marcados. La izquierda devuelve la tarjeta al final de la cola y la derecha la retira de la sesión. Al reiniciar se sortea una nueva selección con la misma configuración y el contador vuelve a cero. Recargar o cerrar la página descarta la sesión. Comprueba también los botones y las flechas del teclado.

## Publicar

En **Settings → Pages → Build and deployment**, elige **GitHub Actions** como origen. El [workflow de las apps](../../.github/workflows/publicar-apps.yml) se ejecuta en cada push a `main` y de forma manual en **Actions**. Publica el portal, `tests/` y `flashcards/` en la URL de Pages del repositorio. Usa las URL del fork si lo publicas en otro repositorio.
