# TAI OEP 2026 · Material de preparación

<p align="center">
  <img src="recursos/apps/assets/readme-cabecera.svg" alt="Un repositorio para tortugas sin gorra que van a por la suya. Tortuga con gorra del Grupo TAI AGE." width="900">
</p>

Material independiente y gratuito para preparar el ingreso libre en el Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado (TAI). Producto colaborativo del Grupo TAI AGE. El banco de supuestos admite Desarrollo (bloques II + III) y Sistemas (bloques II + IV). No es material oficial.

**Material cerrado a fecha de 28/12/2026.** El temario y sus materiales complementarios quedan consolidados. A partir de esa fecha solo se aceptan [Issues](https://github.com/ismailhaddouche/TAI_OEP_2026/issues/new/choose) para corregir material ya incluido o aportar nuevos supuestos completos de Desarrollo o Sistemas. No se aceptan propuestas de ampliación del temario, nuevos tests o flashcards ni peticiones de otros materiales. Se mantiene la infraestructura de edición, publicación y estudio.

[Apps de estudio](#practicar-en-línea) · [Descargas PDF](#descargar-los-seis-pdf) · [Organización del material](#material) · [Autoría](#autoría) · [Licencia](#licencia-de-uso-del-material)

[Adaptar el proyecto](#adaptar-el-proyecto) · [Publicar desde un fork](#publicar-las-apps-desde-un-fork) · [Generar PDF](#generar-los-pdf) · [Validar fuentes](#validar-las-fuentes-sin-generar-pdf) · [Material por tema](#material-por-tema) · [Exámenes oficiales](#exámenes-oficiales) · [Supuestos prácticos](#supuestos-prácticos)

## Practicar en línea

<!-- FORK: sustituye la base https://ismailhaddouche.github.io/TAI_OEP_2026/ en los cinco enlaces de esta tabla por la URL de Pages de tu copia. -->

Las apps permiten estudiar los apuntes y practicar con las mismas flashcards, los mismos tests y supuestos prácticos del repositorio, además de examinarte con los cuadernillos oficiales de convocatorias anteriores. El material original del grupo también está disponible en los [PDF descargables](#descargar-los-seis-pdf).

| App | Cómo se usa |
| --- | --- |
| [Apuntes TAI AGE](https://ismailhaddouche.github.io/TAI_OEP_2026/apuntes/) | Elige bloque, tema y apartado; avanza por párrafos, tablas y diagramas en el orden original. |
| [Flashcards TAI AGE](https://ismailhaddouche.github.io/TAI_OEP_2026/flashcards/) | Selecciona varios bloques y los temas que quieras de cada uno. Sortea flashcards con reparto equilibrado por tema. Gira cada flashcard y deslízala a la izquierda para repetirla o a la derecha si ya la sabes. Puedes deshacer la última decisión. |
| [Tests TAI AGE](https://ismailhaddouche.github.io/TAI_OEP_2026/tests/) | Selecciona varios bloques y temas; sortea preguntas con reparto equilibrado por tema. Corrige al momento o al finalizar y revisa los errores y las omisiones. |
| [Supuestos TAI AGE](https://ismailhaddouche.github.io/TAI_OEP_2026/practico/) | Elige la modalidad (Desarrollo II + III o Sistemas II + IV) y después un supuesto disponible. Consulta el enunciado y el diagrama durante sus 20 preguntas y corrige al momento o al finalizar. |
| [Exámenes TAI AGE](https://ismailhaddouche.github.io/TAI_OEP_2026/examenes/) | Elige el año, el modelo y uno de los dos supuestos. Responde en orden, con corrección inmediata o al finalizar, y obtén las puntuaciones de teoría y práctica con la plantilla definitiva. |

Las cinco apps comparten el estilo de cuaderno cuadriculado de los PDF, con contornos rectos, la tortuga con gorra del grupo y acentos del color correspondiente al bloque activo. Cada sesión dura hasta que reinicias, recargas o cierras la página. Las cinco apps se reconstruyen automáticamente desde las fuentes con cada publicación.

<a id="descargar-los-cinco-pdf"></a>

## Descargar los seis PDF

<!-- FORK: si publicas tus propias Releases, sustituye https://github.com/ismailhaddouche/TAI_OEP_2026/releases/ en los seis enlaces de esta sección por la URL de Releases de tu copia. -->

| Volumen | Contenido | Descarga directa |
| --- | --- | --- |
| Apuntes | Temario completo, 34 temas, con resaltado fluorescente de lo esencial. | [Apuntes-TAI-2026.pdf](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Apuntes-TAI-2026.pdf) |
| Flashcards | 3.400 flashcards, 6.801 páginas incluida la portada. | [Flashcards-TAI-2026.pdf](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Flashcards-TAI-2026.pdf) |
| Tests | 34 tests por tema con 3.784 preguntas (incluyen 384 de exámenes oficiales vigentes), claves y explicaciones. | [Tests-TAI-2026.pdf](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Tests-TAI-2026.pdf) |
| Supuestos de Desarrollo (II + III) | Banco de casos de 20 preguntas, con claves y explicaciones; 15 casos en el cierre editorial. Ribete verde y azul. | [Supuestos-Desarrollo-TAI-2026.pdf](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Supuestos-Desarrollo-TAI-2026.pdf) |
| Supuestos de Sistemas (II + IV) | Banco de casos de 20 preguntas, con claves y explicaciones; sin casos publicados en el cierre editorial. Ribete verde y granate. | [Supuestos-Sistemas-TAI-2026.pdf](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Supuestos-Sistemas-TAI-2026.pdf) |
| Resúmenes | 34 resúmenes de dos páginas, uno por tema. | [Resumenes-TAI-2026.pdf](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Resumenes-TAI-2026.pdf) |

Los enlaces apuntan a la [última release publicada](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest) y no requieren iniciar sesión. No es necesario clonar el repositorio ni instalar herramientas para descargar los PDF. Los seis archivos se publican juntos después de superar la exportación y sus controles automáticos. Si prefieres estudiar sin resaltado, puedes [generar tu propia copia del PDF](#apuntes-con-o-sin-resaltado).

## Material

El [programa oficial](skills/contenido.md) establece los 34 temas, distribuidos en cuatro bloques:

| Bloque | Temas | Acceso al material |
| --- | ---: | --- |
| I. Organización del Estado y Administración electrónica | 9 | [Bloque I](#bloque-i-organización-del-estado-y-administración-electrónica) |
| II. Tecnología básica | 6 | [Bloque II](#bloque-ii-tecnología-básica) |
| III. Desarrollo de sistemas | 9 | [Bloque III](#bloque-iii-desarrollo-de-sistemas) |
| IV. Sistemas y comunicaciones | 10 | [Bloque IV](#bloque-iv-sistemas-y-comunicaciones) |

| Volumen | Función | Fuentes editables |
| --- | --- | --- |
| Apuntes | Desarrollar y comprender los conceptos del programa. | [I](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/) · [II](apuntes/bloque-02-tecnologia-basica/) · [III](apuntes/bloque-03-desarrollo-de-sistemas/) · [IV](apuntes/bloque-04-sistemas-y-comunicaciones/) |
| Flashcards | Recuperar de memoria términos, tecnologías, fechas y datos. | [JSON](apuntes/flashcards/) |
| Tests | Comprobar conocimientos con cuatro alternativas y una respuesta válida. | [JSON](apuntes/tests/) |
| Supuestos | Aplicar conocimientos de Tecnología básica y Desarrollo o Sistemas, con claves y explicaciones por caso. | [JSON y diagramas](apuntes/practico/) |
| Exámenes | Cuestionarios históricos de ingreso libre de 2021, 2023, 2024 (A) y 2026 (A y extraordinario), con reservas, ambos supuestos y plantillas definitivas. | [JSON](apuntes/examenes/) · [Capturas originales](recursos/examenes/) |
| Resúmenes | Sintetizar los conceptos en dos páginas visuales por tema. | [JSON](apuntes/resumenes/) |

Los exámenes oficiales son un archivo histórico del INAP, separado del material original del grupo y de los seis PDF. Se incorporan únicamente cuadernillos oficiales con texto extraíble directamente del PDF, sin OCR ni capturas de páginas completas; las figuras originales se conservan como imágenes cuando son necesarias. No se duplican modelos que solo reordenan preguntas. Su app respeta el orden original y muestra las reservas; solo cuenta las que sustituyen a preguntas anuladas. La puntuación directa de cada parte resta un tercio por error, sin penalizar las preguntas en blanco. Se conservan los enunciados, alternativas y claves de su convocatoria, incluidas las preguntas anuladas; no se actualizan para adaptarlos al temario vigente.

## Autoría

**Producto colaborativo del grupo TAI AGE**

© 2026 Grupo TAI AGE.

- [Web del grupo TAI AGE](https://sites.google.com/view/preparataiage/inicio)
- [TAI AGE TELEGRAM](https://t.me/+a6PXipLM0B1mNGJk)

### Licencia de uso del material

El material de estudio original, incluidos los seis PDF y los anexos explicativos, se ofrece bajo [Creative Commons Atribución-NoComercial-CompartirIgual 4.0 Internacional (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/). Puedes compartirlo y adaptarlo para fines no comerciales con atribución. Si compartes una adaptación, indica los cambios y distribúyela bajo la misma licencia o una compatible.

La [licencia MIT](LICENSE) se aplica al código de los generadores, no al material de estudio. Los elementos de terceros siguen sujetos a las condiciones de sus titulares.

## Adaptar el proyecto

- [AGENTS.md](AGENTS.md): instrucciones de mantenimiento y flujo de trabajo.
- [Programa oficial](skills/contenido.md): referencia inmutable para títulos y numeración.
- [Guía editorial](skills/estilo.md): reglas de contenido, estilo, diagramas y maquetación.
- [Guía de edición y exportación](skills/editar-y-exportar.md): dependencias, comandos, validación y publicación.

Los recursos editables se encuentran en [recursos/](recursos/), incluida la [hoja CSS común](recursos/estilo.css), los [iconos](recursos/iconos/tai.json) y el [ejemplo Mermaid](recursos/ejemplos/raid-1.mmd). Crear un fork no modifica la licencia del material.

Las [apps de estudio](skills/app-web.md) tienen su propia guía de edición, prueba y despliegue en GitHub Pages.

### Publicar las apps desde un fork

No necesitas cambiar ningún identificador en el JavaScript, las rutas de imágenes ni el workflow de Pages si mantienes la rama `main`. El enlace «GitHub» del menú de todas las apps y del portal apunta automáticamente al repositorio de tu copia.

1. Crea tu copia con **Fork**. Puedes elegir otro nombre de repositorio.
2. En **Actions**, habilita los workflows de tu copia. Si están restringidos por una organización, consulta sus permisos.
3. En **Settings → Pages → Build and deployment → Source**, selecciona **GitHub Actions**. Si configuras el entorno `github-pages`, permite desplegar desde `main`.
4. Haz un push a `main` o lanza **Actions → Publicar apps de estudio → Run workflow → main**. El workflow construye las cinco apps y las publica juntas desde `dist/apps/`. No necesitas crear una rama `gh-pages`, subir los archivos generados ni configurar un token o secreto personal.
5. Copia la URL que aparece en **Settings → Pages**. Normalmente es `https://TU_USUARIO.github.io/TU_REPOSITORIO/`; las cinco apps están en `apuntes/`, `flashcards/`, `tests/`, `practico/` y `examenes/`. Si el repositorio es el sitio de usuario o usas un dominio personalizado, usa directamente la URL que indica Pages.

Consulta la [guía oficial de publicación](https://docs.github.com/es/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) y la [guía de las apps](skills/app-web.md#publicar). Pages es público por defecto; la disponibilidad depende del plan y la configuración del repositorio.

#### Parámetros que se deben adaptar

| Parámetro | Dónde | Qué cambiar en el fork |
| --- | --- | --- |
| Propietario y nombre del repositorio | [publicar-apps.yml](.github/workflows/publicar-apps.yml) | Nada: `github.server_url` y `github.repository` identifican automáticamente tu copia. `github.sha` fija los enlaces de cada exportación al commit correspondiente. |
| Enlaces de las cinco apps | [README.md](README.md#practicar-en-línea) | Cambia la base `https://ismailhaddouche.github.io/TAI_OEP_2026/` por la URL de Pages de tu copia, conservando las cinco rutas. |
| Publicación opcional de PDF en Releases | [exportar-pdf.yml](.github/workflows/exportar-pdf.yml) | Por defecto, los forks reciben los PDF en Artifacts. Para publicar también tus Releases, crea una **variable de repositorio** llamada `PUBLICAR_PDF_EN_RELEASES` con valor `true` en **Settings → Secrets and variables → Actions → Variables**. No cambies la condición del original. |
| Enlaces de descarga de los PDF | [README.md](README.md#descargar-los-seis-pdf) | Si habilitas tus propias Releases, reemplaza la base de las seis URL de Releases por la de tu copia. Si no, deja claro que los enlaces corresponden al original y descarga tus PDF desde Artifacts. |
| Enlaces al temario al generar en local | [configuracion.py](scripts/configuracion.py) | El valor por defecto es el repositorio original; puedes sustituirlo mediante las variables de entorno indicadas abajo, sin editar código. |
| Rama de publicación | [.github/workflows/](.github/workflows/) | Mantén `main` para no tocar nada. Si la renombras, ajusta los disparadores, la condición y las dos comprobaciones de rama en el workflow PDF, el entorno de Pages y la referencia local. |

Para generar las apps localmente con enlaces a tu copia, instala las dependencias de la [guía](skills/app-web.md#probar-en-local) y ejecuta:

```bash
python -m scripts.apps_web --repositorio https://github.com/TU_USUARIO/TU_REPOSITORIO --referencia main
python -m http.server 8000 --directory dist/apps
```

Para cambiar la referencia local de **ambos** generadores (apps y PDF), establece `GITHUB_REPOSITORY=TU_USUARIO/TU_REPOSITORIO` y `GITHUB_SHA=main` o el SHA del commit. `GITHUB_SERVER_URL` es opcional; por defecto es `https://github.com`. Los argumentos explícitos de `scripts.apps_web` prevalecen sobre estas variables. En GitHub Actions no debes configurarlas: GitHub las suministra automáticamente.

En Bash:

```bash
export GITHUB_REPOSITORY=TU_USUARIO/TU_REPOSITORIO
export GITHUB_SHA=main
```

En PowerShell:

```powershell
$env:GITHUB_REPOSITORY = "TU_USUARIO/TU_REPOSITORIO"
$env:GITHUB_SHA = "main"
```

La atribución al Grupo TAI AGE y la licencia del material se conservan; indica los cambios de tu adaptación.

## Generar los PDF

Con las dependencias de la [guía de exportación](skills/editar-y-exportar.md#en-local) instaladas, ejecuta desde la raíz:

```bash
python -m scripts.pdf
```

El [lanzador](scripts/pdf/todos.py) genera los seis PDF en `dist/`. Para generar un volumen individual, añade `apuntes`, `flashcards`, `tests`, `supuestos-desarrollo`, `supuestos-sistemas` o `resumenes`. El comando `python -m scripts.pdf supuestos` genera ambos PDF de Supuestos. Cuando una modalidad no tenga casos, su PDF contiene un aviso explícito y no preguntas ficticias.

Las fuentes normativas y oficiales son obligatorias al final de cada archivo Markdown de Apuntes, para poder consultar y verificar las referencias en el repositorio. El apartado completo se omite de los PDF en todas las exportaciones; las referencias integradas en el contenido y los anexos explicativos se conservan.

### Apuntes con o sin resaltado

Los PDF publicados incluyen el resaltado fluorescente en los párrafos y celdas de las tablas que contienen los conceptos esenciales. Esto permite una lectura comprensiva intermedia entre los resúmenes y el temario completo.

| Resultado | Comando |
| --- | --- |
| Solo Apuntes con resaltado (predeterminado) | `python -m scripts.pdf apuntes` |
| Solo Apuntes sin resaltado | `python -m scripts.pdf apuntes --sin-resaltado` |
| Los seis PDF, con Apuntes resaltados | `python -m scripts.pdf todos` |
| Los seis PDF, con Apuntes sin resaltado | `python -m scripts.pdf todos --sin-resaltado` |

`--sin-resaltado` elimina únicamente el fondo amarillo, sin cambiar el contenido, las tablas, las imágenes, la negrita ni el color del texto. No afecta a Resúmenes, Tests, Supuestos ni Flashcards.

Para conservar las dos versiones sin sobrescribir una con la otra, usa carpetas de salida independientes:

```bash
python -m scripts.pdf apuntes --salida dist/con-resaltado
python -m scripts.pdf apuntes --sin-resaltado --salida dist/sin-resaltado
```

Otras opciones de exportación: `--sin-cuadricula` elimina la cuadrícula, `--sin-nota-portada` omite el subtítulo de la portada y `--help` muestra todos los parámetros. Se pueden combinar con `--sin-resaltado`.

GitHub Actions ejecuta automáticamente la [exportación](.github/workflows/exportar-pdf.yml) en cada push a `main`, usando el resaltado predeterminado. La publicación anterior permanece disponible hasta que finalice correctamente la siguiente.

## Validar las fuentes sin generar PDF

Desde la raíz, con Python 3.12 y sin instalar dependencias de exportación:

```bash
python -m scripts.pdf.validar_fuentes
python -m scripts.pdf.validar_flashcards
python -m scripts.pdf.validar_tests
python -m scripts.pdf.validar_supuestos
python -m scripts.validar_modalidades
python -m scripts.validar_examenes
```

El primer comando valida las fuentes de los seis PDF y exige una explicación en cada pregunta de Tests y Supuestos. También comprueba la concordancia con las claves y los enlaces a los apartados citados. Los demás comandos comprueban por separado Flashcards, Tests, Supuestos y Exámenes. El validador general rechaza Markdown de material de estudio fuera de los 34 Apuntes. Los JSON de Tests y Supuestos son la única fuente de preguntas y correcciones; los generadores producen los solucionarios y anexos sin crear archivos fuente duplicados. GitHub Actions valida las fuentes en las solicitudes de cambio a `main`, antes de cada exportación y antes de construir las apps. La prueba web coteja cada pregunta publicada con los JSON originales. La exactitud del contenido y la maquetación de los PDF se revisan aparte.

## Material por tema

Cada fila reúne las fuentes de un tema. Solo los Apuntes se mantienen en Markdown; los demás materiales se mantienen en JSON. Cada JSON de Tests contiene todas las preguntas, alternativas, claves, explicaciones y, cuando procede, origen oficial; las tablas de claves y los anexos explicativos se generan directamente para el PDF. Consulta la [guía de edición](skills/editar-y-exportar.md#editar-tests-y-supuestos). Los Tests incluyen un mínimo de 100 preguntas por tema y preguntas oficiales vigentes adicionales, clasificadas por materia. Se conserva la clave definitiva y el origen en el campo `origin`; las preguntas anuladas, desactualizadas o ambiguas no se incorporan. Los Exámenes mantienen intactos los cuadernillos históricos. Como puntuación de entrenamiento, resta un tercio por cada error; las respuestas en blanco no penalizan.

### Bloque I. Organización del Estado y Administración electrónica

| Tema | Apuntes | Flashcards | Tests | Resúmenes |
| --- | --- | --- | --- | --- |
| I.1. La Constitución Española de 1978. Derechos y deberes fundamentales. Su garantía y suspensión. La Corona: funciones constitucionales del Rey. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-01.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-01.json) | [Tests](apuntes/tests/bloque-01-tema-01.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-01.json) |
| I.2. Las Cortes Generales: atribuciones del Congreso de los Diputados y del Senado. El Tribunal Constitucional: composición y atribuciones. El Defensor del Pueblo. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-02.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-02.json) | [Tests](apuntes/tests/bloque-01-tema-02.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-02.json) |
| I.3. El Gobierno: composición, nombramiento y cese. Las funciones del Gobierno. Relaciones entre el Gobierno y las Cortes Generales. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-03.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-03.json) | [Tests](apuntes/tests/bloque-01-tema-03.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-03.json) |
| I.4. El texto refundido del Estatuto Básico del Empleado Público y demás normativa de aplicación: derechos y deberes, formas de provisión de puestos, promoción interna y carrera profesional; situaciones administrativas, incompatibilidades y régimen sancionador. La Ley 19/2013, de 9 de diciembre, de transparencia, acceso a la información pública y buen gobierno. La Agenda 2030 y los Objetivos de Desarrollo Sostenible. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-04.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-04.json) | [Tests](apuntes/tests/bloque-01-tema-04.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-04.json) |
| I.5. Políticas de igualdad y contra la violencia de género. Políticas de igualdad de trato y no discriminación de las personas LGTBI. Discapacidad y dependencia: régimen jurídico. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-05.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-05.json) | [Tests](apuntes/tests/bloque-01-tema-05.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-05.json) |
| I.6. La sociedad de la información. Identidad y firma electrónica: régimen jurídico. El DNI electrónico. La Agenda Digital para España. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-06.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-06.json) | [Tests](apuntes/tests/bloque-01-tema-06.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-06.json) |
| I.7. La protección de datos personales y su régimen jurídico: principios, derechos y obligaciones. Derechos digitales. Reglamento europeo de inteligencia artificial y su adaptación al ordenamiento jurídico español. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-07.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-07.json) | [Tests](apuntes/tests/bloque-01-tema-07.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-07.json) |
| I.8. Acceso electrónico de los ciudadanos a los servicios públicos y normativa de desarrollo. La gestión electrónica de los procedimientos administrativos: registros, notificaciones y uso de medios electrónicos. Esquema Nacional de Seguridad y de Interoperabilidad. Guías CCN-STIC 800. Normas técnicas de Interoperabilidad. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-08.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-08.json) | [Tests](apuntes/tests/bloque-01-tema-08.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-08.json) |
| I.9. Instrumentos para el acceso electrónico a las Administraciones públicas: sedes electrónicas, canales y puntos de acceso, identificación y autenticación. Infraestructuras y servicios comunes en materia de administración electrónica. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-09.md) | [Flashcards](apuntes/flashcards/bloque-01-tema-09.json) | [Tests](apuntes/tests/bloque-01-tema-09.json) | [Resúmenes](apuntes/resumenes/bloque-01/tema-09.json) |

### Bloque II. Tecnología básica

| Tema | Apuntes | Flashcards | Tests | Resúmenes |
| --- | --- | --- | --- | --- |
| II.1. Informática básica. Representación y comunicación de la información: elementos constitutivos de un sistema de información. Características y funciones. Arquitectura de ordenadores. Componentes internos de los equipos microinformáticos. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-01.md) | [Flashcards](apuntes/flashcards/bloque-02-tema-01.json) | [Tests](apuntes/tests/bloque-02-tema-01.json) | [Resúmenes](apuntes/resumenes/bloque-02/tema-01.json) |
| II.2. Periféricos: conectividad y administración. Elementos de impresión. Elementos de almacenamiento. Elementos de visualización y digitalización. Elementos de videoconferencia. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-02.md) | [Flashcards](apuntes/flashcards/bloque-02-tema-02.json) | [Tests](apuntes/tests/bloque-02-tema-02.json) | [Resúmenes](apuntes/resumenes/bloque-02/tema-02.json) |
| II.3. Tipos abstractos y estructuras de datos. Organizaciones de ficheros. Algoritmos. Formatos de información y ficheros. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-03.md) | [Flashcards](apuntes/flashcards/bloque-02-tema-03.json) | [Tests](apuntes/tests/bloque-02-tema-03.json) | [Resúmenes](apuntes/resumenes/bloque-02/tema-03.json) |
| II.4. Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-04.md) | [Flashcards](apuntes/flashcards/bloque-02-tema-04.json) | [Tests](apuntes/tests/bloque-02-tema-04.json) | [Resúmenes](apuntes/resumenes/bloque-02/tema-04.json) |
| II.5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-05.md) | [Flashcards](apuntes/flashcards/bloque-02-tema-05.json) | [Tests](apuntes/tests/bloque-02-tema-05.json) | [Resúmenes](apuntes/resumenes/bloque-02/tema-05.json) |
| II.6. Fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación. Uso responsable y riesgos. Inteligencia de negocio y cuadros de mando. OLTP y OLAP. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-06.md) | [Flashcards](apuntes/flashcards/bloque-02-tema-06.json) | [Tests](apuntes/tests/bloque-02-tema-06.json) | [Resúmenes](apuntes/resumenes/bloque-02/tema-06.json) |

### Bloque III. Desarrollo de sistemas

| Tema | Apuntes | Flashcards | Tests | Resúmenes |
| --- | --- | --- | --- | --- |
| III.1. Modelado de datos, metodologías y reglas. Entidades, atributos y relaciones. Diseño de bases de datos. Diseño lógico y físico. El modelo lógico relacional. Normalización. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-01.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-01.json) | [Tests](apuntes/tests/bloque-03-tema-01.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-01.json) |
| III.2. Lenguajes de programación. Representación de tipos de datos. Operadores. Instrucciones condicionales. Bucles y recursividad. Procedimientos, funciones y parámetros. Vectores y registros. Estructura de un programa. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-02.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-02.json) | [Tests](apuntes/tests/bloque-03-tema-02.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-02.json) |
| III.3. Lenguajes de interrogación de bases de datos. Estándar ANSI SQL. Procedimientos almacenados. Eventos y disparadores. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-03.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-03.json) | [Tests](apuntes/tests/bloque-03-tema-03.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-03.json) |
| III.4. Diseño y programación orientada a objetos. Elementos y componentes software: objetos, clases, herencia, métodos, sobrecarga. Ventajas e inconvenientes. Patrones de diseño y lenguaje de modelado unificado (UML). | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-04.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-04.json) | [Tests](apuntes/tests/bloque-03-tema-04.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-04.json) |
| III.5. Arquitectura Java EE/Jakarta EE y plataforma.NET: componentes, persistencia y seguridad. Características, elementos, lenguajes y funciones en ambos entornos. Desarrollo de interfaces. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-05.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-05.json) | [Tests](apuntes/tests/bloque-03-tema-05.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-05.json) |
| III.6. Arquitectura de sistemas cliente/servidor y multicapas: componentes y operación. Arquitecturas de servicios web y protocolos asociados. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-06.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-06.json) | [Tests](apuntes/tests/bloque-03-tema-06.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-06.json) |
| III.7. Aplicaciones web. Desarrollo web front-end y en servidor, multiplataforma y multidispositivo. Lenguajes: HTML, XML y sus derivaciones. Navegadores y lenguajes de programación web. Lenguajes de script. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-07.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-07.json) | [Tests](apuntes/tests/bloque-03-tema-07.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-07.json) |
| III.8. Accesibilidad, diseño universal y usabilidad. Acceso y usabilidad de las tecnologías, productos y servicios relacionados con la sociedad de la información. Confidencialidad y disponibilidad de la información en puestos de usuario final. Conceptos de seguridad en el desarrollo de los sistemas. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-08.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-08.json) | [Tests](apuntes/tests/bloque-03-tema-08.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-08.json) |
| III.9. Repositorios: estructura y actualización. Generación de código y documentación. Metodologías de desarrollo de aplicaciones: enfoques clásicos y ágiles. Modelos de integración continua: herramientas y aplicaciones. Pruebas. Programas para control de versiones. Plataformas de desarrollo colaborativo de software. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-09.md) | [Flashcards](apuntes/flashcards/bloque-03-tema-09.json) | [Tests](apuntes/tests/bloque-03-tema-09.json) | [Resúmenes](apuntes/resumenes/bloque-03/tema-09.json) |

### Bloque IV. Sistemas y comunicaciones

| Tema | Apuntes | Flashcards | Tests | Resúmenes |
| --- | --- | --- | --- | --- |
| IV.1. Administración del sistema operativo y software de base. Actualización, mantenimiento y reparación del sistema operativo. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-01.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-01.json) | [Tests](apuntes/tests/bloque-04-tema-01.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-01.json) |
| IV.2. Administración de bases de datos. Sistemas de almacenamiento y su virtualización. Políticas, sistemas y procedimientos de backup y su recuperación. Backup de sistemas físicos y virtuales. Virtualización de sistemas y virtualización de puestos de usuario. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-02.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-02.json) | [Tests](apuntes/tests/bloque-04-tema-02.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-02.json) |
| IV.3. Administración de servidores de correo electrónico y sus protocolos. Administración de contenedores y microservicios. Cloud Computing. IaaS, PaaS, SaaS. Nubes privadas, públicas e híbridas. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-03.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-03.json) | [Tests](apuntes/tests/bloque-04-tema-03.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-03.json) |
| IV.4. Administración de redes de área local. Gestión de usuarios. Gestión de dispositivos. Monitorización y control de tráfico. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-04.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-04.json) | [Tests](apuntes/tests/bloque-04-tema-04.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-04.json) |
| IV.5. Conceptos de seguridad de los sistemas de información. Seguridad física. Seguridad lógica. Amenazas y vulnerabilidades. Técnicas criptográficas y protocolos seguros. Mecanismos de firma digital. Infraestructura física de un CPD: acondicionamiento y equipamiento. Sistemas de gestión de incidencias. Control remoto de puestos de usuario. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-05.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-05.json) | [Tests](apuntes/tests/bloque-04-tema-05.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-05.json) |
| IV.6. Comunicaciones. Medios de transmisión. Modos de comunicación. Equipos terminales y equipos de interconexión y conmutación. Redes de comunicaciones. Redes de conmutación y redes de difusión. Comunicaciones móviles e inalámbricas. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-06.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-06.json) | [Tests](apuntes/tests/bloque-04-tema-06.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-06.json) |
| IV.7. El modelo TCP/IP y el modelo de referencia de interconexión de sistemas abiertos (OSI) de ISO. Protocolos TCP/IP. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-07.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-07.json) | [Tests](apuntes/tests/bloque-04-tema-07.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-07.json) |
| IV.8. Internet: arquitectura de red. Origen, evolución y estado actual. Principales servicios. Protocolos HTTP, HTTPS y SSL/TLS. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-08.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-08.json) | [Tests](apuntes/tests/bloque-04-tema-08.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-08.json) |
| IV.9. Seguridad y protección en redes de comunicaciones. Seguridad perimetral. Acceso remoto seguro a redes. Redes privadas virtuales (VPN). Seguridad en el puesto del usuario. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-09.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-09.json) | [Tests](apuntes/tests/bloque-04-tema-09.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-09.json) |
| IV.10. Redes locales. Tipología. Técnicas de transmisión. Métodos de acceso. Dispositivos de interconexión. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-10.md) | [Flashcards](apuntes/flashcards/bloque-04-tema-10.json) | [Tests](apuntes/tests/bloque-04-tema-10.json) | [Resúmenes](apuntes/resumenes/bloque-04/tema-10.json) |

### Exámenes oficiales

| Fecha del examen | Convocatoria | Modelo | JSON | Cuestionario oficial | Plantilla definitiva |
| --- | --- | --- | --- | --- | --- |
| 06/11/2021 | 2019 | — | [Examen](apuntes/examenes/tai-l-2021.json) | [Cuestionario](https://sede.inap.gob.es/documents/59312/1925774/cues_1er_ejer_TAI-L_oep19_154AB89SD658.pdf/ac7ec9d6-3ac6-4457-6687-6ecf53aa158e) | [Respuestas](https://sede.inap.gob.es/documents/59312/1925774/Plantilla_definitivaTAI-LEjercicionico2019_154AB89SD658.pdf/3a177074-d70b-2fda-e9ec-38cc0942944d) |
| 17/09/2023 | 2022 | — | [Examen](apuntes/examenes/tai-l-2023.json) | [Cuestionario](https://sede.inap.gob.es/documents/59312/2194858/Cuestionario%2BTAI-L_2023.pdf/505d8c94-69a3-2971-b013-76c83e442ba1) | [Respuestas](https://sede.inap.gob.es/documents/59312/2194858/PlantillaRespuestas%2BDEFINITIVA%2BTAI-L_oep2022.pdf/54977d89-8c20-cb49-d715-23cb72681c35) |
| 14/12/2024 | 2024 | A | [Examen](apuntes/examenes/tai-l-2024-a.json) | [Cuestionario](https://sede.inap.gob.es/documents/59312/2364268/Cuestionario_TAI_LI_2024_A_M8L91VL1CL_154AB89SD658.pdf/43a5d8c6-3f74-dbca-8452-c00408125ff8) | [Respuestas](https://sede.inap.gob.es/documents/59312/2364268/Plantilla%2BCuestionario_TAI_LI_2024_A_definitiva.pdf/927bb295-6199-2a83-20e1-8cf970aa177e) |
| 23/05/2026 | 2025 | A | [Examen](apuntes/examenes/tai-l-2026-a.json) | [Cuestionario](https://sede.inap.gob.es/sites/sede/files/public/2026-05/Cuestionario%20TAI-L-ModeloA.pdf) | [Respuestas](https://sede.inap.gob.es/sites/sede/files/public/2026-10/PlantillarespuestasDefTAI-L-A_G4WN8WY1M8_154AB89SD658.pdf) |
| 24/07/2026 | 2025 | Extraordinario | [Examen](apuntes/examenes/tai-l-2026-extraordinario.json) | [Cuestionario](https://sede.inap.gob.es/sites/sede/files/public/2026-07/cuestionario_TAI-L_ext_9QVS9NM8ER_154AB89SD658.pdf) | [Respuestas](https://sede.inap.gob.es/sites/sede/files/public/2026-10/PlantillarespuestasDefTAI-L-EXTRAORDINARIO_1E0IFRJ3RK_154AB89SD658.pdf) |

## Supuestos prácticos

Cada JSON contiene la modalidad (`modality`: `desarrollo` o `sistemas`), el enunciado, el diagrama enlazado, las 20 preguntas, sus claves y explicaciones. Los casos existentes conservan su numeración; los nuevos reciben el siguiente ID global (a partir del 16), independientemente de su modalidad. Las aportaciones se realizan mediante [Issues](https://github.com/ismailhaddouche/TAI_OEP_2026/issues/new/choose), con las fuentes completas y el diagrama editable.

### Supuestos prácticos de Desarrollo

Bloques II (verde) + III (azul).

| Supuesto (JSON) |
| --- |
| [1. Desarrollo de una aplicación para gestionar pedidos y existencias de material](apuntes/practico/supuesto-01.json) |
| [2. Desarrollo de una aplicación para gestionar préstamos de equipamiento](apuntes/practico/supuesto-02.json) |
| [3. Desarrollo de una aplicación para tramitar solicitudes de ayuda](apuntes/practico/supuesto-03.json) |
| [4. Desarrollo de una aplicación para asistir en la consulta de documentación mediante inteligencia artificial](apuntes/practico/supuesto-04.json) |
| [5. Desarrollo de una aplicación para importar y validar registros de inventario](apuntes/practico/supuesto-05.json) |
| [6. Desarrollo de una aplicación para tramitar solicitudes electrónicas y emitir justificantes](apuntes/practico/supuesto-06.json) |
| [7. Desarrollo de una aplicación para gestionar incidencias y notificar su resolución](apuntes/practico/supuesto-07.json) |
| [8. Desarrollo de una aplicación para asignar y revisar expedientes](apuntes/practico/supuesto-08.json) |
| [9. Desarrollo de una aplicación para controlar el acceso a expedientes electrónicos](apuntes/practico/supuesto-09.json) |
| [10. Desarrollo de una aplicación para gestionar cursos e inscripciones del personal](apuntes/practico/supuesto-10.json) |
| [11. Desarrollo de una aplicación para tramitar expedientes y vincular documentos](apuntes/practico/supuesto-11.json) |
| [12. Desarrollo de una aplicación para gestionar documentos y controlar sus versiones](apuntes/practico/supuesto-12.json) |
| [13. Desarrollo de una aplicación para reservar citas de atención al ciudadano](apuntes/practico/supuesto-13.json) |
| [14. Desarrollo de una aplicación para clasificar y localizar solicitudes pendientes](apuntes/practico/supuesto-14.json) |
| [15. Desarrollo de una aplicación para registrar y aprobar solicitudes internas de material](apuntes/practico/supuesto-15.json) |

### Supuestos prácticos de Sistemas

Bloques II (verde) + IV (granate). No hay supuestos de esta modalidad publicados a fecha de cierre (28/12/2026).
