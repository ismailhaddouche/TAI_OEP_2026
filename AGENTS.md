# AGENTS.md · TAI OEP 2026

Estas instrucciones se aplican al mantenimiento del repositorio de preparación para el ingreso libre en el Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado.

## 1. Documentos de referencia

| Archivo | Qué consultar |
| --- | --- |
| [Programa oficial](skills/contenido.md) | Bloques, numeración, títulos y alcance de cada tema. |
| [Guía editorial](skills/estilo.md) | Reglas obligatorias de redacción, estructura, diagramas, fuentes, maquetación y control de calidad. |
| [Apps de estudio](skills/app-web.md) | Fuentes, validación y publicación de las apps de apuntes, flashcards, tests, supuestos prácticos y exámenes oficiales. |
| [Guía de edición y exportación](skills/editar-y-exportar.md) | Dependencias, comandos, publicación en Releases y exportación desde un fork. |
| [README.md](README.md) | Autoría del Grupo TAI AGE, enlaces a la web y Telegram, licencias, mapa del material y descarga de los PDF. Es el único README del repositorio. |

`skills/contenido.md` se consulta en modo de solo lectura y se conserva intacto, incluida su ruta. Copia literalmente la numeración y los títulos oficiales, con su puntuación y capitalización. Las correcciones del material se hacen en los archivos de estudio correspondientes.

Usa siempre las denominaciones de materiales fijadas en el apartado 1.1 de la guía editorial: Apuntes, Flashcards, Tests, Supuestos, Exámenes y Resúmenes.

Antes de editar cualquier material de estudio, lee íntegramente la guía editorial vigente. Aplica también el apartado 21 a tests, supuestos, resúmenes y flashcards. La guía es la única referencia para los criterios editoriales. Si el usuario solicita un cambio general de criterio, actualiza la guía y aplica el cambio de forma coherente.

## 2. Inventario y archivos de trabajo

| Volumen | Archivos fuente | Generador |
| --- | --- | --- |
| Apuntes | `apuntes/bloque-*/tema-NN.md`. 34 archivos Markdown, uno por tema. | [apuntes.py](scripts/pdf/apuntes.py) |
| Flashcards | `apuntes/flashcards/bloque-NN-tema-NN.json`. 34 mazos de 100 flashcards (3.400 en total). | [flashcards.py](scripts/pdf/flashcards.py) |
| Tests | `apuntes/tests/bloque-NN-tema-NN.json`. 34 cuestionarios con un mínimo de 100 preguntas por tema, con alternativas, claves, explicaciones y procedencia oficial en el mismo archivo. | [tests.py](scripts/pdf/tests.py) |
| Supuestos | `apuntes/practico/supuesto-NN.json`. 15 casos de Desarrollo de 20 preguntas, con enunciado, alternativas, claves y explicaciones; diagramas SVG en `apuntes/practico/diagramas/`. | [supuestos.py](scripts/pdf/supuestos.py) |
| Exámenes | `apuntes/examenes/tai-l-*.json`. Archivo histórico de ingreso libre con imágenes originales en `recursos/examenes/<id>/`. | App de exámenes, independiente de los PDF. |
| Resúmenes | `apuntes/resumenes/bloque-NN/tema-NN.json`. 34 resúmenes de dos páginas A4. | [resumenes.py](scripts/pdf/resumenes.py) |

- [recursos/](recursos/) reúne la hoja CSS común, las imágenes, los iconos y los ejemplos editables. Conserva rutas y enlaces al editar.
- [motor_markdown.py](scripts/pdf/motor_markdown.py) comparte el procesamiento de Markdown, Mermaid e índices entre Apuntes, Tests y Supuestos. Solo los Apuntes se mantienen en Markdown. Flashcards, Tests, Supuestos, Exámenes y Resúmenes usan JSON como fuente canónica. [cuestionarios.py](scripts/pdf/cuestionarios.py) comparte el formato de pregunta, la validación y la composición de los cuestionarios, claves y anexos PDF de Tests y Supuestos desde sus JSON. Flashcards valida además sus mazos con [validar_flashcards.py](scripts/pdf/validar_flashcards.py). [programa.py](scripts/pdf/programa.py) mantiene el inventario y los metadatos canónicos de bloques, temas y supuestos, extraídos de `skills/contenido.md`; no reconstruyas títulos desde otros materiales. [validar_fuentes.py](scripts/pdf/validar_fuentes.py) comprueba las fuentes de los cinco volúmenes sin exportarlos.
- [scripts/pdf/estilo/](scripts/pdf/estilo/) concentra los elementos compartidos de los PDF. Mantén la atribución al Grupo TAI AGE y sus enlaces en consonancia con el README y el apartado 4.4 de la guía editorial.
- [todos.py](scripts/pdf/todos.py) coordina los cinco generadores. [exportar_pdf.py](scripts/exportar_pdf.py) conserva la entrada anterior para los tres volúmenes Apuntes, Tests y Supuestos.

## 3. Edición y revisión del material

1. **Delimita el cambio.** Comprueba el tema en el programa y revisa cómo encaja en el archivo. Antes de reducir o mover contenido, consulta los tests, resúmenes, flashcards y supuestos relacionados. Limita la edición al alcance solicitado y conserva el trabajo previo.
2. **Ajusta el nivel a TAI.** Cubre el título oficial y explica los conceptos con definiciones claras, distinciones útiles y ejemplos pertinentes. Conserva las condiciones, cifras, excepciones, cálculos y detalles técnicos necesarios para comprender o aplicar la materia. Elimina las repeticiones, las aclaraciones sobre el propio material y la complejidad que quede fuera del nivel requerido. Integra tecnologías, siglas, nombres de herramientas y distinciones útiles en su apartado natural; no crees anexos ni apartados artificiales para incorporar detalles de fuentes externas. No añadas resúmenes visuales al final de los apuntes: pertenecen a los resúmenes independientes. Conserva y actualiza la capa de estudio `<mark>...</mark>` de los apuntes según el apartado 3.3; resalta contenido con sentido completo, no adornos.
3. **Contrasta los hechos.** Usa fuentes primarias y normativa vigente cuando proceda. Los documentos aportados por el usuario sirven para orientar y contrastar la revisión. Incluye obligatoriamente el apartado final «Fuentes normativas y oficiales» en cada Markdown de Apuntes y cita en él únicamente fuentes oficiales. Consérvalo en los archivos originales, pero omítelo íntegramente al generar los PDF. Conserva las fechas que forman parte de la materia y deja las fechas editoriales en el historial de Git.
4. **Comprueba los recursos visuales y técnicos.** Aplica la configuración común de Mermaid y las reglas de integración de imágenes e iconos del apartado 7.6. Usa la notación del apartado 8 que corresponda a cada diagrama y recurre a un formato editable compatible si Mermaid carece de los símbolos necesarios.
5. **Valida el resultado.** Aplica los controles del apartado 20 y, cuando corresponda, del apartado 19 para bloques técnicos y del apartado 21 para material complementario. Comprueba los títulos, la numeración, las rutas, las anclas y la coherencia entre apuntes, resúmenes, flashcards, preguntas y claves cuando el cambio los afecte. Revisa el diff y comunica las comprobaciones realizadas y las limitaciones.

### 3.1. Material complementario

El apartado 21 de [estilo.md](skills/estilo.md#21-material-complementario) es la referencia de detalle para cada formato. Mantén el inventario de la tabla anterior y los identificadores. Si cambia un concepto de los apuntes, revisa las preguntas, claves, resúmenes, flashcards y supuestos que dependan de él.

Los exámenes oficiales se conservan como archivo histórico: un JSON por cuadernillo y modelo con preguntas distintas, únicamente de PDF del INAP con texto nativo extraíble directamente (no escaneos ni OCR; las figuras se conservan como imágenes cuando es necesario), con 80 preguntas ordinarias y 5 reservas de teoría, y ambos supuestos (20 ordinarias y 5 reservas cada uno). Mantén las claves definitivas oficiales y marca las anulaciones con `anulada: true` y `respuesta: null`; no corrijas ni modernices los enunciados o alternativas auténticos. `fuente` identifica el cuestionario y la plantilla del INAP. Cada pregunta conserva su numeración, alternativas `a`–`d`, páginas e imágenes. Dentro del enunciado de un supuesto, `despues_de_parrafo` indica la posición original de una captura (índice desde 1, párrafos separados por dos saltos de línea); `contextos` guarda textos intercalados antes de preguntas concretas. Comprueba los 135 ítems de cada examen contra el original y las rutas de imágenes antes de publicar. Conserva este archivo histórico separado de Tests. Incorpora en Tests las preguntas de teoría vigentes, con referencia a su examen, número y clave definitiva; excluye anuladas, repetidas entre exámenes, desactualizadas, ambiguas o ajenas al programa. Si una pregunta oficial vigente coincide con una propia, conserva la oficial y reformula o retira la propia. El constructor descubre estos JSON e imágenes de forma automática, sin un listado manual. La app `apuntes/examenes/app/` mantiene el orden y las claves oficiales, excluye las preguntas anuladas y cuenta solo las reservas válidas que las sustituyen por orden. La puntuación directa se calcula por separado para cada parte: aciertos − errores/3, con máximo 80 y 20 respectivamente; no equivale a la calificación transformada oficial. Mantén el aviso de paso al supuesto y el botón «Ver enunciado» disponible durante la segunda parte. La corrección inmediata muestra el resultado al contestar; la corrección final permite revisar y cambiar las respuestas sin desvelar las claves.

En flashcards, conserva el esquema JSON y las 100 flashcards por tema; enunciados autónomos y respuestas breves, específicas e inequívocas. Aplica la [norma de flashcards](skills/estilo.md#214-flashcards), que reúne cobertura, auditoría y formato. Los recursos antiguos y mazos Anki orientan la selección, pero no sustituyen las fuentes primarias.

En Tests y Supuestos edita cada pregunta como un objeto JSON con `id`, `prompt`, `options` (cuatro en orden), `answer` (A–D), `explanation` (justificación y enlaces a los apuntes), y en Tests oficiales `origin` (examen, fecha, tipo y número). El caso añade `statement` con su diagrama. No se mantienen archivos Markdown paralelos de enunciado, solucionario o explicaciones. Genera las tablas de claves y los anexos explicativos de los PDF a partir de los JSON. Las apps usan los mismos datos, sin cambios de modo de corrección. La validación general prohíbe Markdown de estudio fuera de Apuntes; no edites los archivos generados en `dist/`. Los workflows verifican los JSON antes de exportar PDF o publicar apps. [Formato editorial](skills/estilo.md#216-anexos-explicativos) · [Edición y validación](skills/editar-y-exportar.md#editar-tests-y-supuestos).

## 4. Validación y exportación

Las dependencias de Python están en [requirements.txt](requirements.txt). La guía de edición y exportación documenta el resto de la instalación.

- En las revisiones de contenido, valida las fuentes y su coherencia, no generes ni inspecciones PDF localmente salvo petición expresa. El usuario se ocupa de la verificación visual y de maquetación de los PDF. Los controles automáticos del proceso de exportación en CI se mantienen.
- Ejecuta `python -m scripts.pdf.validar_fuentes` al modificar material de estudio, inventarios, validadores o el workflow. No requiere dependencias externas. No confundas su resultado con una revisión semántica.
- Si cambias el archivo de exámenes, usa `python -m scripts.validar_examenes`; si cambias la app, usa `python -m scripts.validar_app_examenes` tras construir todas las apps.
- Si cambias flashcards, ejecuta `python -m scripts.pdf.validar_flashcards` y revisa la precisión de las definiciones. Las páginas de pregunta y respuesta se mantienen consecutivas, con fondo blanco y verde respectivamente.
- Si cambias un Test, ejecuta `python -m scripts.pdf.validar_tests` desde la raíz; si cambias un Supuesto, ejecuta `python -m scripts.pdf.validar_supuestos`. Comprueba también la exactitud de las respuestas, la concordancia de las claves con las opciones y los enlaces de las explicaciones.
- Para una exportación solicitada, usa `python -m scripts.pdf <volumen>` con `apuntes`, `flashcards`, `tests`, `supuestos` o `resumenes`. El comando `python -m scripts.pdf` exporta los cinco. Apuntes incorpora el resaltado fluorescente por defecto; `--sin-resaltado` lo desactiva sin cambiar el contenido. La salida predeterminada es `dist/`, excluida de Git.
- Para cambios exclusivamente documentales, revisa el diff, los enlaces y las referencias a rutas y comandos. No regeneres archivos localmente.
- Antes de publicar, comprueba el alcance del diff y conserva los cambios preexistentes. Si se solicita push a `main`, comprueba el estado remoto y verifica el commit publicado. No crees ramas adicionales sin necesidad ni elimines ramas con trabajo no integrado.

[Exportar los cinco PDF A4 de TAI](.github/workflows/exportar-pdf.yml) valida las fuentes en las solicitudes de cambio a `main`. En cada push a `main` y en la ejecución manual, valida, exporta y sube un artefacto por volumen. En `main` del repositorio original (o un fork que active `PUBLICAR_PDF_EN_RELEASES=true`), publica los cinco PDF juntos en Releases. Los [enlaces directos del README](README.md#descargar-los-cinco-pdf) apuntan a la última versión publicada. La [guía de exportación](skills/editar-y-exportar.md#en-github) describe la publicación y la descarga de artefactos desde un fork.

Las apps se construyen con `python -m scripts.apps_web` a partir de las fuentes de apuntes, flashcards, tests, supuestos prácticos y exámenes oficiales. La paleta común de las apps se genera desde los mismos colores de bloque que los ribetes PDF. Mantén su identidad de cuaderno cuadriculado, bordes rectos y uniformes y logotipo compartido de tortuga con gorra; consulta la guía de apps antes de modificar el diseño. Mantén este orden en el portal, los menús y la documentación de las apps: Apuntes → Flashcards → Tests → Supuestos → Exámenes; GitHub cierra los menús. El [workflow de GitHub Pages](.github/workflows/publicar-apps.yml) publica las cinco apps desde `main`. Los contextos de GitHub identifican automáticamente cada fork; el [README](README.md#publicar-las-apps-desde-un-fork) documenta los ajustes locales y los enlaces que hay que adaptar.
