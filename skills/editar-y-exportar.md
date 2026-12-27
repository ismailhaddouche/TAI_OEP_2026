# Editar y exportar

Guía operativa para mantener las fuentes, generar los cinco volúmenes y publicar versiones completas. Los criterios de redacción y diseño se definen en [estilo.md](estilo.md); las reglas de trabajo en [AGENTS.md](../AGENTS.md).

[GitHub](#en-github) · [Exportación local](#en-local) · [Validación](#validar-las-fuentes-sin-generar-un-pdf) · [Anexos explicativos](#editar-un-anexo-explicativo) · [Arquitectura](#dónde-cambiar-cada-cosa) · [Comprobación de publicación](#comprobar-una-publicación)

## En GitHub

### Repositorio original

Las solicitudes de cambio con destino a `main` ejecutan la validación de fuentes en Python. La exportación y la publicación se ejecutan según los eventos descritos a continuación.

Cada push a `main` activa el [workflow de exportación](../.github/workflows/exportar-pdf.yml). GitHub Actions valida las fuentes de los cinco volúmenes, genera los cinco PDF y publica la nueva versión en Releases cuando todos están subidos. Se crea una release borrador por commit y se comprueba que siga siendo el último de `main` antes de publicar; las ejecuciones antiguas no deben reemplazar la versión más reciente. Mientras tanto, los [enlaces directos del README](../README.md#descargar-los-cinco-pdf) siguen apuntando a la última versión publicada.

Para ejecutar el workflow manualmente, abre **Actions → Exportar los cinco PDF A4 de TAI → Run workflow**. Elige la rama `main` para publicar en Releases. En otras ramas, los PDF quedan disponibles en **Artifacts** dentro de la ejecución.

### Desde un fork

1. Si tu cuenta tiene permiso, usa **Fork** en GitHub. No hace falta publicar la copia para generar los PDF.
2. En la copia, entra en **Actions** y habilita los workflows si GitHub lo pide.
3. Ve a **Exportar los cinco PDF A4 de TAI → Run workflow** y elige la rama.
4. Abre esa ejecución y descarga los cinco volúmenes en **Artifacts**. Cada ZIP contiene un PDF.

La exportación desde un fork usa los permisos de lectura del workflow. Los artefactos se conservan durante 30 días. La publicación automática en Releases está activada para la rama `main` del repositorio original. En un fork, puedes habilitarla en **Settings → Secrets and variables → Actions → Variables** creando la variable de repositorio `PUBLICAR_PDF_EN_RELEASES=true`. No es necesario editar el workflow ni aportar tokens personales. Actualiza en ese caso los enlaces de Releases en el README. Consulta [cómo adaptar el fork](../README.md#publicar-las-apps-desde-un-fork).

Esto describe la parte técnica. La [licencia del material de estudio](../README.md#licencia-de-uso-del-material) no cambia por crear un fork; el permiso para crear un fork privado depende de la configuración del repositorio y de la organización en GitHub.

## En local

Instala Python 3.12 y, para el exportador de Markdown, Node.js 22 y Pandoc. Instala también las fuentes DejaVu Sans y Liberation Sans (en Debian/Ubuntu: `sudo apt-get install pandoc fonts-dejavu-core fonts-liberation`). Desde la raíz:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
npm install --no-save --package-lock=false mermaid@11.12.0
python -m scripts.pdf
```

En PowerShell, activa el entorno con `.venv\Scripts\Activate.ps1`. En Linux, si faltan bibliotecas de Chromium, usa `python -m playwright install --with-deps chromium`.

El lanzador `scripts/pdf/todos.py` llama a los cinco generadores independientes y no reemplaza los PDF existentes hasta que termina la generación de todos los volúmenes solicitados. Para generar solo uno, usa el subcomando o el módulo correspondiente:

| Volumen | Comando principal | Archivo de salida en `dist/` |
| --- | --- | --- |
| Apuntes | `python -m scripts.pdf apuntes` | `Apuntes-TAI-2026.pdf` |
| Flashcards | `python -m scripts.pdf flashcards` | `Flashcards-TAI-2026.pdf` |
| Tests | `python -m scripts.pdf tests` | `Tests-TAI-2026.pdf` |
| Supuestos | `python -m scripts.pdf supuestos` | `Supuestos-TAI-2026.pdf` |
| Resúmenes | `python -m scripts.pdf resumenes` | `Resumenes-TAI-2026.pdf` |

También puedes invocar directamente los módulos `scripts.pdf.apuntes`, `scripts.pdf.flashcards`, `scripts.pdf.tests`, `scripts.pdf.supuestos` y `scripts.pdf.resumenes` mediante `python -m`.

Para generar solo Resúmenes o Flashcards, instala las dependencias de Python de `requirements.txt` y las fuentes. No necesitas instalar Pandoc, Node.js ni el navegador Chromium.
- `python -m scripts.pdf --help` muestra las opciones para cambiar la carpeta de salida, omitir el subtítulo de la portada o indicar un navegador o directorio de fuentes.
- `python -m scripts.pdf --sin-cuadricula` exporta los cinco volúmenes sin cuadrícula (Flashcards siempre usa fondo liso). También puedes añadir `--sin-cuadricula` a cualquiera de los comandos de la tabla. La cuadrícula está activada por defecto salvo en Flashcards.
- El PDF de Apuntes incluye por defecto el resaltado fluorescente de estudio. `python -m scripts.pdf apuntes --sin-resaltado` lo genera sin ese fondo; `python -m scripts.pdf todos --sin-resaltado` hace lo mismo al exportar los cinco PDF. El texto y los demás énfasis se conservan; no afecta a los otros volúmenes.
- Cada Markdown de Apuntes debe conservar su apartado final `## Fuentes normativas y oficiales`. El generador de PDF lo omite íntegramente en todas las exportaciones (con o sin resaltado); la validación exige que exista en los archivos originales. Las referencias integradas en el contenido y los anexos explicativos se conservan.
- La entrada `python scripts/exportar_pdf.py` sigue generando los tres volúmenes de Markdown.

## Validar las fuentes sin generar un PDF

Desde la raíz, con Python y sin dependencias externas:

```bash
python -m scripts.pdf.validar_fuentes
```

| Fuente | Inventario y comprobaciones |
| --- | --- |
| Apuntes | 34 temas, títulos, cabeceras, inventario, etiquetas de código y rutas de imágenes Markdown. |
| Flashcards | 34 mazos de 100 flashcards, título literal, ID consecutivo, anversos únicos en todo el banco y reversos únicos en los bloques técnicos. |
| Tests | 34 cuestionarios de al menos 100 preguntas por tema, de extensión variable, con alternativas y claves; sin duplicados literales entre tests y entre el 15 % y el 35 % de claves de cada letra por test. Las preguntas con referencia INAP se cotejan con el JSON histórico: enunciado, alternativas, clave definitiva, ausencia de anulación y unicidad de origen. |
| Supuestos | 15 casos de 20 preguntas, alternativas y solucionarios con entre tres y siete claves de cada letra por caso. |
| Resúmenes | 34 resúmenes JSON; dos páginas con cinco a ocho recuadros por página. |
| Anexos explicativos | Inventario obligatorio de 34 anexos de Tests con una explicación por cada pregunta del tema y 20 explicaciones por supuesto. Orden, concordancia con las claves y enlaces válidos al apartado citado en cada explicación. |

El validador general rechaza archivos inesperados de los formatos previstos e imágenes sin referencia en `recursos/imagenes/`. GitHub Actions lo ejecuta antes de instalar las dependencias de exportación.

`python -m scripts.pdf.validar_flashcards` comprueba los mazos JSON. `python -m scripts.pdf.validar_tests` comprueba el banco de tests y verifica la cobertura, las claves y los enlaces de sus anexos. La revisión editorial comprueba la exactitud, la dificultad, la unicidad de la respuesta válida y que los apartados citados respalden cada explicación. La maquetación A4 se comprueba visualmente.

## Editar un anexo explicativo

| Material | Ruta del anexo | Cobertura |
| --- | --- | --- |
| Tests por tema | `apuntes/tests/explicaciones/bloque-NN-tema-NN.md` | 34 anexos obligatorios; una explicación por pregunta, con origen oficial cuando proceda. |
| Supuesto práctico | `apuntes/practico/explicaciones/supuesto-NN.md` | Veinte explicaciones por cada uno de los quince casos. |

Conserva el número de la pregunta y la letra del solucionario. Si cambia la clave, actualiza también la letra del encabezado del anexo. Revisa la justificación y sigue el enlace al apartado de los apuntes para comprobar que respalda la respuesta. [Convenciones de los anexos](estilo.md#216-anexos-explicativos).

Ejecuta `python -m scripts.pdf.validar_fuentes` desde la raíz para comprobar el inventario, la cobertura, las claves y los enlaces. Los generadores añaden los anexos al final de `Tests-TAI-2026.pdf` y `Supuestos-TAI-2026.pdf`, con una entrada en el índice por tema o supuesto. GitHub Actions fija los enlaces al commit de la exportación. En local apuntan por defecto a `main` del repositorio original; para un fork define `GITHUB_REPOSITORY` y `GITHUB_SHA` como se indica en el [README](../README.md#parámetros-que-se-deben-adaptar). La configuración está centralizada en [scripts/configuracion.py](../scripts/configuracion.py).

## Dónde cambiar cada cosa

| Para cambiar… | Edita… |
| --- | --- |
| Temas de los apuntes | `apuntes/bloque-*/` |
| Tests y sus claves | `apuntes/tests/` |
| Enunciados, diagramas y claves de los supuestos | `apuntes/practico/` |
| Anexos explicativos de tests | `apuntes/tests/explicaciones/` |
| Anexos explicativos de supuestos | `apuntes/practico/explicaciones/` |
| Resúmenes | `apuntes/resumenes/bloque-*/tema-*.json` |
| Flashcards | `apuntes/flashcards/bloque-NN-tema-NN.json` |
| Diseño y comprobaciones de las flashcards | `scripts/pdf/flashcards.py` |
| Estilo general | `recursos/estilo.css` |
| Texto y enlaces de portada, firma, ribetes y cuadrícula | `scripts/pdf/estilo/` |
| Motor común de Markdown, Mermaid e índices | `scripts/pdf/motor_markdown.py` |
| Diseño y comprobaciones de los resúmenes | `scripts/pdf/resumenes.py` |
| Inventario de temas, bloques y supuestos | `scripts/pdf/programa.py` |
| Validación de fuentes | `scripts/pdf/validar_fuentes.py`, `scripts/pdf/validar_tests.py`, `scripts/pdf/validar_flashcards.py` |
| Publicación en Releases | `.github/workflows/exportar-pdf.yml` |

Para editar contenido, sigue la [guía editorial](estilo.md). No alteres el inventario ni el programa oficial salvo autorización expresa. Los recuentos de preguntas, flashcards y supuestos se comprueban en sus validadores y generadores. Después de editar, valida las fuentes y revisa el diff. Genera el PDF correspondiente solo si se solicita una exportación local o una comprobación de diseño. En las revisiones ordinarias de contenido, la inspección visual del PDF corresponde al usuario; GitHub Actions conserva sus controles automáticos.

## Estilos e iconos

`recursos/estilo.css` contiene la tipografía, paleta y reglas A4 comunes. Para un visor propio, convierte el Markdown a HTML, carga esta hoja después del CSS general y envuelve el contenido en una clase `tai-tema` (o `markdown-body`). GitHub no carga este CSS para su vista Markdown. Para reproducir la paginación, firma, índices y ribetes de los PDF, usa los generadores del proyecto.

El [paquete local de iconos](../recursos/iconos/tai.json) y el [ejemplo RAID 1](../recursos/ejemplos/raid-1.mmd) complementan los nodos y conexiones de Mermaid. En un renderizador que admita iconos, registra el paquete `tai` antes de dibujar; donde no se pueda registrar (por ejemplo, en el visor nativo de GitHub), usa las formas nativas equivalentes. Consulta el [apartado 7.6 de la guía editorial](estilo.md#76-iconos-e-imágenes-integrados-en-mermaid).

Si el exportador de Resúmenes o Flashcards no encuentra las fuentes DejaVu Sans, indica la carpeta que contiene `DejaVuSans.ttf` y `DejaVuSans-Bold.ttf` con `--directorio-fuentes carpeta`. Resúmenes usa Liberation Sans cuando está disponible y DejaVu Sans para los símbolos restantes. Flashcards usa DejaVu Sans en ambas caras para preservar literalmente los símbolos técnicos.

### Maquetación de supuestos

Los diagramas principales son SVG vectoriales editables en `apuntes/practico/diagramas/`. El generador mide las etiquetas después de ajustar el SVG a A4 y exige un mínimo de 9 pt, mantiene el enunciado en la primera página y comprueba las 20 preguntas del caso y su solucionario. No reducir las fuentes para ganar espacio: compactar la distribución del diagrama. Las preguntas se mantienen juntas cuando caben en una página; las de mayor extensión pueden continuar en la siguiente conservando sus alternativas agrupadas.

### Fuentes de flashcards

Cada mazo sigue el esquema de [estilo.md, apartado 21.4](estilo.md#214-flashcards). Los JSON están en `apuntes/flashcards/`. La edición del contenido no requiere modificar el generador ni el workflow. Valida con `python -m scripts.pdf.validar_flashcards` antes de la validación general.

### Maquetación de flashcards

El volumen Flashcards usa A4 vertical, portada común, ribetes de bloque, firma y numeración propia. Cada flashcard ocupa dos páginas consecutivas: anverso blanco con la definición y reverso verde claro con el término, centrados y con tipografía grande. No hay cuadrícula ni páginas separadoras entre flashcards. El índice de marcadores del visor permite saltar a cualquiera de los 34 temas sin añadir páginas. En total: 3.400 flashcards, 6.800 páginas de contenido y una portada. El generador comprueba el número de páginas, el orden, la lectura íntegra del texto, los marcadores y los elementos comunes antes de sustituir el PDF anterior.

## Comprobar una publicación

1. En la pestaña **Actions** del repositorio que mantienes, abre la ejecución correspondiente al commit de `main`. Comprueba que los pasos de validación, generación y subida de los cinco artefactos hayan terminado correctamente.
2. En los registros de generación, comprueba los recuentos fijos: Resúmenes, 69 páginas; Flashcards, 6.801 páginas. Los otros PDF pueden variar de extensión según el contenido.
3. Comprueba el trabajo de publicación y verifica en **Releases** de ese mismo repositorio que la etiqueta `pdf-<SHA>` corresponde al commit publicado y que figuran los cinco PDF no vacíos, con los nombres de la tabla de exportación.
4. Comprueba los cinco enlaces de descarga del README y, cuando se modifique el inventario o las rutas, sus enlaces por tema. No confundas una ejecución exitosa que ha omitido la publicación por existir un commit posterior con una release nueva.

Si falla la validación, corrige el archivo y vuelve a ejecutar los controles de fuentes. Si falla la exportación, revisa el mensaje del generador y las dependencias. Si falla la publicación, comprueba los registros del trabajo `publicar` y el estado de la release. No publiques una versión parcial ni edites los PDF generados como sustituto de corregir las fuentes. La versión anterior permanece disponible hasta que una nueva release completa se publica.

## Apps de apuntes, flashcards, tests, supuestos prácticos y exámenes oficiales

La [guía de las apps](app-web.md) describe la prueba en local y su publicación conjunta en GitHub Pages. Los exámenes oficiales se distribuyen como archivo histórico JSON y app; no forman un sexto PDF.
