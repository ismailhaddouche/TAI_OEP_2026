# Editar y exportar

## En GitHub

### Repositorio original

Cada push a `main` activa el [workflow de exportación](../.github/workflows/exportar-pdf.yml). GitHub Actions valida las fuentes de los cinco volúmenes, genera los cinco PDF y publica la nueva versión en Releases cuando todos están subidos. Se crea una release borrador por commit y se comprueba que siga siendo el último de `main` antes de publicar; las ejecuciones antiguas no deben reemplazar la versión más reciente. Mientras tanto, los [enlaces directos del README](../README.md#descargar-los-cinco-pdf) siguen apuntando a la última versión publicada.

Para ejecutar el workflow manualmente, abre **Actions → Exportar los cinco PDF A4 de TAI → Run workflow**. Elige la rama `main` para publicar en Releases. En otras ramas, los PDF quedan disponibles en **Artifacts** dentro de la ejecución.

### Desde un fork

1. Si tu cuenta tiene permiso, usa **Fork** en GitHub. No hace falta publicar la copia para generar los PDF.
2. En la copia, entra en **Actions** y habilita los workflows si GitHub lo pide.
3. Ve a **Exportar los cinco PDF A4 de TAI → Run workflow** y elige la rama.
4. Abre esa ejecución y descarga los cinco volúmenes en **Artifacts**. Cada ZIP contiene un PDF.

La exportación desde un fork usa los permisos de lectura del workflow. Los artefactos se conservan durante 30 días. La publicación automática en Releases está configurada para la rama `main` del repositorio original.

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

El lanzador `scripts/pdf/todos.py` llama a los cinco generadores independientes. Si solo quieres regenerar uno, puedes llamarlo directamente:

| PDF | Comando |
| --- | --- |
| Apuntes | `python -m scripts.pdf.apuntes` |
| Resúmenes | `python -m scripts.pdf.resumenes` |
| Supuestos prácticos | `python -m scripts.pdf.supuestos` |
| Test | `python -m scripts.pdf.tests` |
| Flashcards | `python -m scripts.pdf.flashcards` |

Para generar solo Resúmenes o Flashcards, instala las dependencias de Python de `requirements.txt` y las fuentes. No necesitas instalar Pandoc, Node.js ni el navegador Chromium.
- `python -m scripts.pdf --help` muestra las opciones para cambiar la carpeta de salida, omitir el subtítulo de la portada o indicar un navegador o directorio de fuentes.
- `python -m scripts.pdf --sin-cuadricula` exporta los cinco volúmenes sin cuadrícula (Flashcards siempre usa fondo liso). También puedes añadir `--sin-cuadricula` a cualquiera de los comandos de la tabla. La cuadrícula está activada por defecto.
- La entrada `python scripts/exportar_pdf.py` sigue generando los tres volúmenes de Markdown.

## Validar las fuentes sin generar un PDF

Desde la raíz, con Python y sin dependencias externas:

```bash
python -m scripts.pdf.validar_fuentes
```

El control comprueba los 34 apuntes y su cabecera oficial, los 34 tests de 100 preguntas y sus claves, las 34 fichas JSON (identificador, dos páginas y entre cinco y ocho tarjetas por página), los 34 mazos de 100 flashcards (título oficial, identificadores consecutivos, textos no vacíos y anversos únicos) y los 15 supuestos de 20 preguntas con sus solucionarios. Rechaza archivos inesperados de los formatos previstos. El workflow lo ejecuta antes de instalar las dependencias de exportación.

`python -m scripts.pdf.validar_flashcards` comprueba solo los mazos JSON. `python -m scripts.pdf.validar_tests` sigue disponible para comprobar únicamente los tests. Ninguno de estos controles certifica la veracidad, la dificultad, la unicidad semántica de la respuesta válida ni la maquetación A4. Esas comprobaciones requieren revisión editorial o visual, según corresponda.

## Dónde cambiar cada cosa

| Para cambiar… | Edita… |
| --- | --- |
| Temas de los apuntes | `apuntes/bloque-*/` |
| Tests y sus claves | `apuntes/tests/` |
| Enunciados, diagramas y claves de los supuestos | `apuntes/practico/` |
| Fichas visuales | `apuntes/resumenes/bloque-*/tema-*.json` |
| Flashcards | `apuntes/flashcards/bloque-NN-tema-NN.json` |
| Diseño y comprobaciones de las flashcards | `scripts/pdf/flashcards.py` |
| Estilo general | `recursos/estilo.css` |
| Texto y enlaces de portada, firma, ribetes y cuadrícula | `scripts/pdf/estilo/` |
| Motor común de Markdown, Mermaid e índices | `scripts/pdf/motor_markdown.py` |
| Diseño y comprobaciones de las fichas | `scripts/pdf/resumenes.py` |
| Inventario de temas, bloques y supuestos | `scripts/pdf/programa.py` |
| Validación de fuentes | `scripts/pdf/validar_fuentes.py`, `scripts/pdf/validar_tests.py`, `scripts/pdf/validar_flashcards.py` |
| Publicación en Releases | `.github/workflows/exportar-pdf.yml` |

Para editar contenido, sigue la [guía editorial](estilo.md). Si cambias la cantidad de temas, revisa `scripts/pdf/programa.py`; los recuentos de preguntas, flashcards y supuestos se comprueban en sus propios generadores. Después de editar, valida las fuentes y revisa el diff. Genera el PDF correspondiente solo si se solicita una exportación local o una comprobación de diseño. En las revisiones ordinarias de contenido, la inspección visual del PDF corresponde al usuario; GitHub Actions conserva sus controles automáticos.

## Estilos e iconos

`recursos/estilo.css` contiene la tipografía, paleta y reglas A4 comunes. Para un visor propio, convierte el Markdown a HTML, carga esta hoja después del CSS general y envuelve el contenido en una clase `tai-tema` (o `markdown-body`). GitHub no carga este CSS para su vista Markdown. Para reproducir la paginación, firma, índices y ribetes de los PDF, usa los generadores del proyecto.

El [paquete local de iconos](../recursos/iconos/tai.json) y el [ejemplo RAID 1](../recursos/ejemplos/raid-1.mmd) complementan los nodos y conexiones de Mermaid. En un renderizador que admita iconos, registra el paquete `tai` antes de dibujar; donde no se pueda registrar (por ejemplo, en el visor nativo de GitHub), usa las formas nativas equivalentes. Consulta el [apartado 7.6 de la guía editorial](estilo.md#76-iconos-e-imágenes-integrados-en-mermaid).

Si el exportador de Resúmenes o Flashcards no encuentra las fuentes DejaVu Sans, indica la carpeta que contiene `DejaVuSans.ttf` y `DejaVuSans-Bold.ttf` con `--directorio-fuentes carpeta`. Resúmenes usa Liberation Sans cuando está disponible y DejaVu Sans para los símbolos restantes. Flashcards usa DejaVu Sans en ambas caras para preservar literalmente los símbolos técnicos.

### Maquetación de supuestos

Los diagramas principales son SVG vectoriales editables en `apuntes/practico/diagramas/`. El generador mide las etiquetas después de ajustar el SVG a A4 y exige un mínimo de 9 pt, mantiene el enunciado en la primera página y comprueba las 20 preguntas del caso y su solucionario. No reducir las fuentes para ganar espacio: compactar la distribución del diagrama. Las preguntas se mantienen juntas cuando caben en una página; las de mayor extensión pueden continuar en la siguiente conservando sus alternativas agrupadas.

### Mantenimiento y publicación de flashcards

- Fuentes: `apuntes/flashcards/bloque-NN-tema-NN.json`, con 34 mazos y 100 tarjetas cada uno. Conserva los títulos oficiales, el esquema y los identificadores.
- Valida con `python -m scripts.pdf.validar_flashcards` y `python -m scripts.pdf.validar_fuentes`. La revisión editorial se rige por el apartado 21.4 de [estilo.md](estilo.md).
- Para exportar únicamente este volumen, utiliza `python -m scripts.pdf flashcards` o `python -m scripts.pdf.flashcards`. El archivo de salida es `dist/Flashcards-TAI-2026.pdf`.
- El workflow sube el artefacto `Flashcards-TAI-2026` y publica `Flashcards-TAI-2026.pdf` junto a los otros cuatro PDF en la release del commit vigente de `main`. El [enlace directo](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Flashcards-TAI-2026.pdf) y la columna de enlaces JSON de los 34 temas deben mantenerse en el README.

### Maquetación de flashcards

El volumen Flashcards usa A4 vertical, portada común, ribetes de bloque, firma y numeración propia. Cada tarjeta ocupa dos páginas consecutivas: anverso blanco con la definición y reverso verde claro con el término, centrados y con tipografía grande. No hay cuadrícula ni páginas separadoras entre tarjetas. El índice de marcadores del visor permite saltar a cualquiera de los 34 temas sin añadir páginas. En total: 3.400 tarjetas, 6.800 páginas de contenido y una portada. El generador comprueba el número de páginas, el orden, la lectura íntegra del texto, los marcadores y los elementos comunes antes de sustituir el PDF anterior.
