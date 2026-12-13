# AGENTS.md · TAI OEP 2026

Estas instrucciones se aplican al mantenimiento del repositorio de preparación para el ingreso libre en el Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado.

## 1. Documentos de referencia

| Archivo | Qué consultar |
| --- | --- |
| [Programa oficial](skills/contenido.md) | Bloques, numeración, títulos y alcance de cada tema. |
| [Guía editorial](skills/estilo.md) | Reglas obligatorias de redacción, estructura, diagramas, fuentes, maquetación y control de calidad. |
| [Guía de edición y exportación](skills/editar-y-exportar.md) | Dependencias, comandos, publicación en Releases y exportación desde un fork. |
| [README.md](README.md) | Autoría del Grupo TAI AGE, enlaces a la web y Telegram, licencias, mapa del material y descarga de los PDF. Es el único README del repositorio. |

`skills/contenido.md` se consulta en modo de solo lectura y se conserva intacto, incluida su ruta. Copia literalmente la numeración y los títulos oficiales, con su puntuación y capitalización. Las correcciones del material se hacen en los archivos de estudio correspondientes.

Antes de editar cualquier material de estudio, lee íntegramente la guía editorial vigente. Aplica también el apartado 21 a tests, supuestos, resúmenes y flashcards. La guía es la única referencia para los criterios editoriales. Si el usuario solicita un cambio general de criterio, actualiza la guía y aplica el cambio de forma coherente.

## 2. Qué editar y dónde

| Volumen | Archivos fuente | Generador |
| --- | --- | --- |
| Apuntes | `apuntes/bloque-*/tema-NN.md`. Un Markdown por tema. | [apuntes.py](scripts/pdf/apuntes.py) |
| Test | `apuntes/tests/bloque-NN-tema-NN.md`. El cuestionario y su solucionario están en el mismo archivo. | [tests.py](scripts/pdf/tests.py) |
| Supuestos prácticos | `apuntes/practico/supuesto-NN-enunciado.md` y `apuntes/practico/supuesto-NN-solucion.md`. Casos de la opción de Desarrollo. | [supuestos.py](scripts/pdf/supuestos.py) |
| Resúmenes | `apuntes/resumenes/bloque-NN/tema-NN.json`. Una ficha de dos páginas A4 por tema. | [resumenes.py](scripts/pdf/resumenes.py) |
| Flashcards | `apuntes/flashcards/bloque-NN-tema-NN.json`. 100 tarjetas por tema, con anverso y reverso. | [flashcards.py](scripts/pdf/flashcards.py) |

- [recursos/](recursos/) reúne la hoja CSS común, las imágenes, los iconos y los ejemplos editables. Conserva rutas y enlaces al editar.
- [motor_markdown.py](scripts/pdf/motor_markdown.py) comparte el procesamiento de Markdown, Mermaid e índices entre Apuntes, Test y Supuestos prácticos. Resúmenes y Flashcards se generan a partir de JSON. Flashcards valida además sus mazos con [validar_flashcards.py](scripts/pdf/validar_flashcards.py). [programa.py](scripts/pdf/programa.py) mantiene el inventario común de bloques, temas y supuestos. [validar_fuentes.py](scripts/pdf/validar_fuentes.py) comprueba las fuentes de los cinco volúmenes sin exportarlos.
- [scripts/pdf/estilo/](scripts/pdf/estilo/) concentra los elementos compartidos de los PDF. Mantén la atribución al Grupo TAI AGE y sus enlaces en consonancia con el README y el apartado 4.4 de la guía editorial.
- [todos.py](scripts/pdf/todos.py) coordina los cinco generadores. [exportar_pdf.py](scripts/exportar_pdf.py) conserva la entrada anterior para los tres volúmenes de Markdown.

## 3. Edición y revisión del material

1. **Delimita el cambio.** Comprueba el tema en el programa y revisa cómo encaja en el archivo. Antes de reducir o mover contenido, consulta los tests, fichas, flashcards y supuestos relacionados. Limita la edición al alcance solicitado y conserva el trabajo previo.
2. **Ajusta el nivel a TAI.** Cubre el título oficial y explica los conceptos con definiciones claras, distinciones útiles y ejemplos pertinentes. Conserva las condiciones, cifras, excepciones, cálculos y detalles técnicos necesarios para comprender o aplicar la materia. Elimina las repeticiones, las aclaraciones sobre el propio material y la complejidad que quede fuera del nivel requerido. Integra tecnologías, siglas, nombres de herramientas y distinciones útiles en su apartado natural; no crees anexos ni apartados artificiales para incorporar detalles de fuentes externas. No añadas resúmenes visuales al final de los apuntes: pertenecen a las fichas independientes.
3. **Contrasta los hechos.** Usa fuentes primarias y normativa vigente cuando proceda. Los documentos aportados por el usuario sirven para orientar y contrastar la revisión. Reserva el apartado final «Fuentes normativas y oficiales» para los apuntes completos y cita en él únicamente fuentes oficiales. Conserva las fechas que forman parte de la materia y deja las fechas editoriales en el historial de Git.
4. **Comprueba los recursos visuales y técnicos.** Aplica la configuración común de Mermaid y las reglas de integración de imágenes e iconos del apartado 7.6. Usa la notación del apartado 8 que corresponda a cada diagrama y recurre a un formato editable compatible si Mermaid carece de los símbolos necesarios.
5. **Valida el resultado.** Aplica los controles del apartado 20 y, cuando corresponda, del apartado 19 para bloques técnicos y del apartado 21 para material complementario. Comprueba los títulos, la numeración, las rutas, las anclas y la coherencia entre apuntes, fichas, flashcards, preguntas y claves cuando el cambio los afecte. Revisa el diff y comunica las comprobaciones realizadas y las limitaciones.

### 3.1. Mantenimiento de flashcards

- Mantén los 34 mazos JSON de `apuntes/flashcards/` y las 100 tarjetas por tema (3.400 en total), con títulos oficiales e identificadores consecutivos. No cambies el esquema `id`, `title`, `flashcards` ni los campos `id`, `front`, `back` de cada tarjeta.
- Aplica el apartado 21.4 de la guía editorial: enunciados autónomos de una frase u oración, respuestas específicas y breves, sin pistas ni ambigüedades. Prioriza conceptos examinables, tecnologías, bibliotecas, comandos, normativa, fechas y cifras. Contrasta los recursos Anki y materiales antiguos con los apuntes y fuentes oficiales; no importes sus errores ni dupliques tarjetas.
- Si se actualizan apuntes o normativa, revisa las flashcards afectadas junto con los demás materiales relacionados. Sustituye conceptos secundarios antes de alterar el número de tarjetas.
- Conserva el quinto volumen `Flashcards-TAI-2026.pdf`: portada y 6.800 páginas de tarjetas, pregunta blanca seguida inmediatamente de respuesta verde claro, marcadores por bloque y tema, sin cuadrícula. Mantén en el README la descarga directa y la columna Flashcards con los 34 enlaces JSON.

## 4. Validación y exportación

Las dependencias de Python están en [requirements.txt](requirements.txt). La guía de edición y exportación documenta el resto de la instalación.

- En las revisiones de contenido, valida las fuentes y su coherencia, no generes ni inspecciones PDF localmente salvo petición expresa. El usuario se ocupa de la verificación visual y de maquetación de los PDF. Los controles automáticos del proceso de exportación en CI se mantienen.
- Ejecuta `python -m scripts.pdf.validar_fuentes` al modificar material de estudio, inventarios, validadores o el workflow. No requiere dependencias externas. No confundas su resultado con una revisión semántica.
- Si cambias flashcards, ejecuta `python -m scripts.pdf.validar_flashcards` y revisa la precisión de las definiciones. Las páginas de pregunta y respuesta se mantienen consecutivas, con fondo blanco y verde respectivamente.
- Si cambias un test, ejecuta `python -m scripts.pdf.validar_tests` desde la raíz. Este comando valida los archivos Markdown. Comprueba aparte la exactitud de las respuestas y la concordancia de las claves con las opciones.
- Para una exportación solicitada, usa `python -m scripts.pdf <volumen>` con `apuntes`, `tests`, `supuestos`, `resumenes` o `flashcards`. El comando `python -m scripts.pdf` exporta los cinco. La salida predeterminada es `dist/`, excluida de Git.
- Para cambios exclusivamente documentales, revisa el diff, los enlaces y las referencias a rutas y comandos.

[Exportar los cinco PDF A4 de TAI](.github/workflows/exportar-pdf.yml) se ejecuta con cada push a `main` y admite la ejecución manual. Valida las fuentes de los cinco volúmenes antes de exportar y sube un artefacto por volumen. En `main` del repositorio original, publica los cinco PDF juntos en Releases. Los [enlaces directos del README](README.md#descargar-los-cinco-pdf) apuntan a la última versión publicada. La [guía de exportación](skills/editar-y-exportar.md#en-github) describe la publicación y la descarga de artefactos desde un fork.
