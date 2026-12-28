# Editar y exportar

Guía operativa para mantener las fuentes, generar los seis PDF y publicar versiones completas. Los criterios de redacción y diseño se definen en [estilo.md](estilo.md); las reglas de trabajo en [AGENTS.md](../AGENTS.md).

[GitHub](#en-github) · [Exportación local](#en-local) · [Validación](#validar-las-fuentes-sin-generar-un-pdf) · [Editar Tests y Supuestos](#editar-tests-y-supuestos) · [Arquitectura](#dónde-cambiar-cada-cosa) · [Comprobación de publicación](#comprobar-una-publicación)

## En GitHub

### Repositorio original

Las solicitudes de cambio con destino a `main` ejecutan la validación de fuentes en Python. La exportación y la publicación se ejecutan según los eventos descritos a continuación.

Cada push a `main` activa el [workflow de exportación](../.github/workflows/exportar-pdf.yml). GitHub Actions valida las fuentes de los seis PDF, genera los seis PDF y publica la nueva versión en Releases cuando todos están subidos. Se crea una release borrador por commit y se comprueba que siga siendo el último de `main` antes de publicar; las ejecuciones antiguas no deben reemplazar la versión más reciente. Mientras tanto, los [enlaces directos del README](../README.md#descargar-los-seis-pdf) siguen apuntando a la última versión publicada.

Para ejecutar el workflow manualmente, abre **Actions → Exportar los seis PDF A4 de TAI → Run workflow**. Elige la rama `main` para publicar en Releases. En otras ramas, los PDF quedan disponibles en **Artifacts** dentro de la ejecución.

### Desde un fork

1. Si tu cuenta tiene permiso, usa **Fork** en GitHub. No hace falta publicar la copia para generar los PDF.
2. En la copia, entra en **Actions** y habilita los workflows si GitHub lo pide.
3. Ve a **Exportar los seis PDF A4 de TAI → Run workflow** y elige la rama.
4. Abre esa ejecución y descarga los seis PDF en **Artifacts**. Cada ZIP contiene un PDF.

La exportación desde un fork usa los permisos de lectura del workflow. Los artefactos se conservan durante 30 días. La publicación automática en Releases está activada para la rama `main` del repositorio original. En un fork, puedes habilitarla en **Settings → Secrets and variables → Actions → Variables** creando la variable de repositorio `PUBLICAR_PDF_EN_RELEASES=true`. No es necesario editar el workflow ni aportar tokens personales. Actualiza en ese caso los enlaces de Releases en el README. Consulta [cómo adaptar el fork](../README.md#publicar-las-apps-desde-un-fork).

Esto describe la parte técnica. La [licencia del material de estudio](../README.md#licencia-de-uso-del-material) no cambia por crear un fork; el permiso para crear un fork privado depende de la configuración del repositorio y de la organización en GitHub.

## En local

Instala Python 3.12 y, para los PDF de Apuntes, Tests y Supuestos, Node.js 22, Chromium y Pandoc (también convierte el Markdown interno generado a partir de JSON). Instala también las fuentes DejaVu Sans y Liberation Sans (en Debian/Ubuntu: `sudo apt-get install pandoc fonts-dejavu-core fonts-liberation`). Desde la raíz:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
npm install --no-save --package-lock=false mermaid@11.12.0
python -m scripts.pdf
```

En PowerShell, activa el entorno con `.venv\Scripts\Activate.ps1`. En Linux, si faltan bibliotecas de Chromium, usa `python -m playwright install --with-deps chromium`.

El lanzador `scripts/pdf/todos.py` llama a los cinco generadores independientes (Supuestos produce dos PDF por modalidad) y no reemplaza los PDF existentes hasta que termina la generación de todos los volúmenes solicitados. Para generar solo uno, usa el subcomando o el módulo correspondiente:

| Volumen | Comando principal | Archivo de salida en `dist/` |
| --- | --- | --- |
| Apuntes | `python -m scripts.pdf apuntes` | `Apuntes-TAI-2026.pdf` |
| Flashcards | `python -m scripts.pdf flashcards` | `Flashcards-TAI-2026.pdf` |
| Tests | `python -m scripts.pdf tests` | `Tests-TAI-2026.pdf` |
| Supuestos de Desarrollo | `python -m scripts.pdf supuestos-desarrollo` | `Supuestos-Desarrollo-TAI-2026.pdf` |
| Supuestos de Sistemas | `python -m scripts.pdf supuestos-sistemas` | `Supuestos-Sistemas-TAI-2026.pdf` |
| Resúmenes | `python -m scripts.pdf resumenes` | `Resumenes-TAI-2026.pdf` |

También puedes invocar directamente los módulos `scripts.pdf.apuntes`, `scripts.pdf.flashcards`, `scripts.pdf.tests`, `scripts.pdf.supuestos` y `scripts.pdf.resumenes` mediante `python -m`. `python -m scripts.pdf supuestos` o `python -m scripts.pdf.supuestos` exportan ambas modalidades; el módulo directo admite `--modalidad desarrollo` o `--modalidad sistemas`.

Para generar solo Resúmenes o Flashcards, instala las dependencias de Python de `requirements.txt` y las fuentes. No necesitas instalar Pandoc, Node.js ni el navegador Chromium.
- `python -m scripts.pdf --help` muestra las opciones para cambiar la carpeta de salida, omitir el subtítulo de la portada o indicar un navegador o directorio de fuentes.
- `python -m scripts.pdf --sin-cuadricula` exporta los seis PDF sin cuadrícula (Flashcards siempre usa fondo liso). También puedes añadir `--sin-cuadricula` a cualquiera de los comandos de la tabla. La cuadrícula está activada por defecto salvo en Flashcards.
- El PDF de Apuntes incluye por defecto el resaltado fluorescente de estudio. `python -m scripts.pdf apuntes --sin-resaltado` lo genera sin ese fondo; `python -m scripts.pdf todos --sin-resaltado` hace lo mismo al exportar los seis PDF. El texto y los demás énfasis se conservan; no afecta a los otros volúmenes.
- Cada Markdown de Apuntes debe conservar su apartado final `## Fuentes normativas y oficiales`. El generador de PDF lo omite íntegramente en todas las exportaciones (con o sin resaltado); la validación exige que exista en los archivos originales. Las referencias integradas en el contenido y los anexos explicativos se conservan.
- La entrada `python scripts/exportar_pdf.py` sigue generando Apuntes, Tests y los dos PDF de Supuestos.

## Validar las fuentes sin generar un PDF

Desde la raíz, con Python y sin dependencias externas:

```bash
python -m scripts.pdf.validar_fuentes
python -m scripts.validar_modalidades
```

| Fuente | Inventario y comprobaciones |
| --- | --- |
| Apuntes | 34 temas, títulos, cabeceras, inventario, etiquetas de código y rutas de imágenes Markdown. |
| Flashcards | 34 mazos de 100 flashcards, título literal, ID consecutivo, anversos únicos en todo el banco y reversos únicos en los bloques técnicos. |
| Tests | 34 cuestionarios de al menos 100 preguntas por tema, de extensión variable, JSON con alternativas, claves y explicaciones; sin duplicados literales entre tests y entre el 15 % y el 35 % de claves de cada letra por test. Las preguntas con referencia INAP se cotejan con el JSON histórico: enunciado, alternativas, clave definitiva, ausencia de anulación y unicidad de origen. |
| Supuestos | Banco ampliable de JSON de 20 preguntas con enunciado y diagrama, alternativas, claves y explicaciones; entre tres y siete claves de cada letra por caso. |
| Resúmenes | 34 resúmenes JSON; dos páginas con cinco a ocho recuadros por página. |
| Anexos explicativos | Una explicación obligatoria por pregunta dentro de cada JSON de Tests o Supuestos; enlaces válidos a los apartados citados. Los anexos se generan exclusivamente al exportar. |

El validador general exige exactamente los 34 archivos Markdown de Apuntes y rechaza Markdown nuevo en las demás carpetas de material. Comprueba los inventarios JSON, las claves duplicadas dentro de los JSON de Tests y Supuestos e imágenes sin referencia en `recursos/imagenes/`. GitHub Actions lo ejecuta antes de instalar las dependencias de exportación.

`python -m scripts.pdf.validar_flashcards` comprueba los mazos JSON. `python -m scripts.pdf.validar_tests` comprueba el banco de tests y verifica su cobertura, las claves y los enlaces; `python -m scripts.pdf.validar_supuestos` comprueba los casos. `python -m scripts.validar_modalidades` verifica una incorporación futura de Sistemas en una copia temporal, rechaza referencias cruzadas entre modalidades y coteja los seis nombres de salida. La revisión editorial comprueba la exactitud, la dificultad, la unicidad de la respuesta válida y que los apartados citados respalden cada explicación. La maquetación A4 se comprueba visualmente.

## Editar Tests y Supuestos

| Material | Fuente única | Cobertura |
| --- | --- | --- |
| Tests | `apuntes/tests/bloque-NN-tema-NN.json` | 34 temas; mínimo 100 preguntas por tema. |
| Supuestos | `apuntes/practico/supuesto-NN.json` | 15 casos iniciales de Desarrollo, ampliable a ambas modalidades; 20 preguntas por caso; SVG en `apuntes/practico/diagramas/`. |

Los JSON de Tests tienen `id` (por ejemplo, `I.1`), `title` (título literal del programa) y `questions`. Los de Supuestos tienen `id` entero, `modality` (obligatorio: `desarrollo` o `sistemas`), `title`, `statement` (Markdown con el enunciado y el enlace al diagrama) y `questions`. Los casos 1–15 de Desarrollo conservan su ID y contenido. Para añadir un caso admitido mediante Issue, crea el siguiente `supuesto-NN.json` (a partir de 16) y su SVG único; no reinicies la numeración para Sistemas. Declara la modalidad y cita únicamente apartados de los bloques correspondientes: II + III para Desarrollo, II + IV para Sistemas, incluyendo los dos a lo largo de las 20 preguntas. El generador y la app descubren automáticamente los casos. Añade el enlace al apartado de la modalidad en el README. No es necesario editar listas, límites o workflows. Cada pregunta utiliza el mismo formato:

```json
{
  "id": 1,
  "prompt": "Enunciado de la pregunta",
  "options": ["Primera alternativa", "Segunda alternativa", "Tercera alternativa", "Cuarta alternativa"],
  "answer": "B",
  "explanation": "Justificación de la opción correcta y [apartado de Apuntes](../bloque-01-organizacion-del-estado-y-administracion-electronica/tema-01.md#21-fundamento-nacionalidad-e-igualdad-artículos-1014)."
}
```

El ejemplo solo ilustra el formato. `id` es consecutivo, `options` se ordena de A a D y `answer` es la letra de la alternativa correcta. El texto admite Markdown (código con cercas de lenguaje, tablas y enlaces) dentro de las cadenas JSON; los saltos de línea se escriben como `\n`. Las alternativas son cuatro cadenas de una línea, en UTF-8, y los enlaces locales se resuelven desde la carpeta del propio JSON (por ejemplo `../bloque-01-…/tema-01.md#apartado`, no `../../` como en un anexo separado). No insertar H1 ni números de pregunta dentro de `prompt` o encabezados en `explanation`: se generan a partir de los IDs. En una pregunta oficial de Tests, añade `origin` con los datos del cuadernillo histórico:

```json
{ "exam": "tai-l-2021", "date": "2021-11-06", "type": "pregunta", "number": 1 }
```

Para una reserva, usa `"type": "reserva"`. No repitas la cita INAP en `explanation`; se genera automáticamente. Conserva las preguntas oficiales vigentes si coinciden con preguntas propias, corrigiendo o retirando estas últimas. El campo `answer` es la única clave; no hay tablas ni archivos de solucionario o explicaciones que se deban mantener en paralelo. El validador contrasta `origin` con el JSON histórico y rechaza claves modificadas, preguntas anuladas y orígenes duplicados.

Después de editar, comprueba los enlaces a los apartados de Apuntes y ejecuta `python -m scripts.pdf.validar_fuentes`. El motor común [cuestionarios.py](../scripts/pdf/cuestionarios.py) genera el Markdown en memoria para conservar la presentación de los PDF: cuestionarios, tablas de claves y anexos explicativos con índice y marcadores. Las apps leen los mismos JSON y mantienen sus modos de corrección. GitHub Actions fija los enlaces al commit de la exportación; localmente pueden adaptarse con `GITHUB_REPOSITORY` y `GITHUB_SHA` según el [README](../README.md#parámetros-que-se-deben-adaptar).

### Flujo de datos

- Apuntes: Markdown → Pandoc → HTML para el lector y el PDF.
- Tests y Supuestos: JSON → validación de estructura, claves, explicaciones y procedencia → Markdown/HTML en memoria para PDF y JSON de sesión para las apps. Ninguno de estos archivos generados es una fuente editable.
- Flashcards y Resúmenes: JSON → generador PDF propio (Flashcards también se publica en la app).
- Exámenes: JSON histórico → app, sin PDF adicional.

Los workflows usan las mismas fuentes desde la raíz y validan antes de construir.

## Dónde cambiar cada cosa

| Para cambiar… | Edita… |
| --- | --- |
| Temas de los apuntes | `apuntes/bloque-*/` |
| Tests, claves y explicaciones | `apuntes/tests/bloque-NN-tema-NN.json` |
| Supuestos, claves y explicaciones | `apuntes/practico/supuesto-NN.json` |
| Diagramas de Supuestos | `apuntes/practico/diagramas/` |
| Formato común de los cuestionarios | `scripts/pdf/cuestionarios.py` |
| Resúmenes | `apuntes/resumenes/bloque-*/tema-*.json` |
| Flashcards | `apuntes/flashcards/bloque-NN-tema-NN.json` |
| Diseño y comprobaciones de las flashcards | `scripts/pdf/flashcards.py` |
| Estilo general | `recursos/estilo.css` |
| Texto y enlaces de portada, firma, ribetes y cuadrícula | `scripts/pdf/estilo/` |
| Motor común de Markdown, Mermaid e índices | `scripts/pdf/motor_markdown.py` |
| Diseño y comprobaciones de los resúmenes | `scripts/pdf/resumenes.py` |
| Inventario y metadatos canónicos de temas, bloques y supuestos | `scripts/pdf/programa.py` |
| Validación de fuentes | `scripts/pdf/validar_fuentes.py`, `scripts/pdf/validar_tests.py`, `scripts/pdf/validar_supuestos.py`, `scripts/pdf/validar_flashcards.py` |
| Publicación en Releases | `.github/workflows/exportar-pdf.yml` |

Para editar contenido, sigue la [guía editorial](estilo.md). Material cerrado el 28/12/2026: solo se admiten correcciones del material incluido o nuevos supuestos de Desarrollo y Sistemas mediante Issue. No alterar el programa oficial ni ampliar los otros materiales. Los recuentos de preguntas, flashcards y supuestos se comprueban en sus validadores y generadores. Después de editar, valida las fuentes y revisa el diff. Genera el PDF correspondiente solo si se solicita una exportación local o una comprobación de diseño. En las revisiones ordinarias de contenido, la inspección visual del PDF corresponde al usuario; GitHub Actions conserva sus controles automáticos.

## Estilos e iconos

`recursos/estilo.css` contiene la tipografía, paleta y reglas A4 comunes. Para un visor propio, convierte el Markdown a HTML, carga esta hoja después del CSS general y envuelve el contenido en una clase `tai-tema` (o `markdown-body`). GitHub no carga este CSS para su vista Markdown. Para reproducir la paginación, firma, índices y ribetes de los PDF, usa los generadores del proyecto.

El [paquete local de iconos](../recursos/iconos/tai.json) y el [ejemplo RAID 1](../recursos/ejemplos/raid-1.mmd) complementan los nodos y conexiones de Mermaid. En un renderizador que admita iconos, registra el paquete `tai` antes de dibujar; donde no se pueda registrar (por ejemplo, en el visor nativo de GitHub), usa las formas nativas equivalentes. Consulta el [apartado 7.6 de la guía editorial](estilo.md#76-iconos-e-imágenes-integrados-en-mermaid).

Si el exportador de Resúmenes o Flashcards no encuentra las fuentes DejaVu Sans, indica la carpeta que contiene `DejaVuSans.ttf` y `DejaVuSans-Bold.ttf` con `--directorio-fuentes carpeta`. Resúmenes usa Liberation Sans cuando está disponible y DejaVu Sans para los símbolos restantes. Flashcards usa DejaVu Sans en ambas caras para preservar literalmente los símbolos técnicos.

### Maquetación de supuestos

Cada modalidad tiene portada, índice, numeración, casos, solucionarios y anexos propios. El ribete superior se divide en dos mitades de los colores canónicos: II verde y III azul para Desarrollo; II verde y IV granate para Sistemas. El PDF sin casos publica una entrada de aviso de banco vacío, sin ejercicios ni soluciones ficticios. Los diagramas principales son SVG vectoriales editables en `apuntes/practico/diagramas/`. El generador mide las etiquetas después de ajustar el SVG a A4 y exige un mínimo de 9 pt, mantiene el enunciado en la primera página y comprueba las 20 preguntas del caso y su solucionario. No reducir las fuentes para ganar espacio: compactar la distribución del diagrama. Las preguntas se mantienen juntas cuando caben en una página; las de mayor extensión pueden continuar en la siguiente conservando sus alternativas agrupadas.

### Fuentes de flashcards

Cada mazo sigue el esquema de [estilo.md, apartado 21.4](estilo.md#214-flashcards). Los JSON están en `apuntes/flashcards/`. La edición del contenido no requiere modificar el generador ni el workflow. Valida con `python -m scripts.pdf.validar_flashcards` antes de la validación general.

### Maquetación de flashcards

El volumen Flashcards usa A4 vertical, portada común, ribetes de bloque, firma y numeración propia. Cada flashcard ocupa dos páginas consecutivas: anverso blanco con la definición y reverso verde claro con el término, centrados y con tipografía grande. No hay cuadrícula ni páginas separadoras entre flashcards. El índice de marcadores del visor permite saltar a cualquiera de los 34 temas sin añadir páginas. En total: 3.400 flashcards, 6.800 páginas de contenido y una portada. El generador comprueba el número de páginas, el orden, la lectura íntegra del texto, los marcadores y los elementos comunes antes de sustituir el PDF anterior.

## Comprobar una publicación

1. En la pestaña **Actions** del repositorio que mantienes, abre la ejecución correspondiente al commit de `main`. Comprueba que los pasos de validación, generación y subida de los seis artefactos hayan terminado correctamente.
2. En los registros de generación, comprueba los recuentos fijos: Resúmenes, 69 páginas; Flashcards, 6.801 páginas. Los otros PDF pueden variar de extensión según el contenido.
3. Comprueba el trabajo de publicación y verifica en **Releases** de ese mismo repositorio que la etiqueta `pdf-<SHA>` corresponde al commit publicado y que figuran los seis PDF no vacíos, con los nombres de la tabla de exportación.
4. Comprueba los seis enlaces de descarga del README y, cuando se modifique el inventario o las rutas, sus enlaces por tema. No confundas una ejecución exitosa que ha omitido la publicación por existir un commit posterior con una release nueva.

Si falla la validación, corrige el archivo y vuelve a ejecutar los controles de fuentes. Si falla la exportación, revisa el mensaje del generador y las dependencias. Si falla la publicación, comprueba los registros del trabajo `publicar` y el estado de la release. No publiques una versión parcial ni edites los PDF generados como sustituto de corregir las fuentes. La versión anterior permanece disponible hasta que una nueva release completa se publica.

## Apps de apuntes, flashcards, tests, supuestos prácticos y exámenes oficiales

La [guía de las apps](app-web.md) describe la prueba en local y su publicación conjunta en GitHub Pages. Los exámenes oficiales se distribuyen como archivo histórico JSON y app; no forman un PDF adicional.
