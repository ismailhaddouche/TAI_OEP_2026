# Editar y exportar

## Desde un fork

1. Si tu cuenta tiene permiso, usa **Fork** en GitHub. No hace falta publicar la copia para generar los PDF.
2. En la copia, entra en **Actions** y habilita los workflows si GitHub lo pide.
3. Ve a **Exportar los cuatro PDF A4 de TAI → Run workflow** y elige la rama.
4. Abre esa ejecución y descarga los cuatro archivos en **Artifacts**. No hacen falta secretos ni tokens adicionales: la acción solo lee el repositorio y sube los PDF de esa ejecución.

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

El lanzador `scripts/pdf/todos.py` llama a los cuatro generadores independientes. Si solo quieres regenerar uno, puedes llamarlo directamente:

| PDF | Comando |
| --- | --- |
| Apuntes | `python -m scripts.pdf.apuntes` |
| Resúmenes | `python -m scripts.pdf.resumenes` |
| Supuestos prácticos | `python -m scripts.pdf.supuestos` |
| Test | `python -m scripts.pdf.tests` |

Para generar solo Resúmenes, instala las dependencias de Python de `requirements.txt` y las fuentes. No necesitas instalar Pandoc, Node.js ni el navegador Chromium.

## Mazo de repaso espaciado (Anki)

`scripts/pdf/anki.py` genera, a partir de las mismas fichas de `apuntes/resumenes/bloque-*/tema-*.json`, un paquete `dist/Resumenes-TAI-2026.apkg` importable en [Anki](https://apps.ankiweb.net/). No modifica los JSON fuente ni forma parte de `python -m scripts.pdf` (no es uno de los cuatro volúmenes PDF): se ejecuta aparte.

```bash
python -m pip install -r requirements.txt
python -m scripts.pdf.anki
```

Cada recuadro de cada ficha se convierte en una tarjeta Básica (anverso con el título y el contexto del tema; reverso con sus líneas), agrupadas en subdecks `TAI 2026 > Bloque X > ID Título`. Los identificadores de notas y mazos son deterministas: reimportar un paquete regenerado actualiza las tarjetas existentes en vez de duplicarlas.
- `python -m scripts.pdf --help` muestra las opciones para cambiar la carpeta de salida, omitir el subtítulo de la portada o indicar un navegador o directorio de fuentes.
- La entrada `python scripts/exportar_pdf.py` sigue generando los tres volúmenes de Markdown.

## Validar los tests sin generar un PDF

Desde la raíz, ejecuta `python -m scripts.pdf.validar_tests`. Solo requiere Python y comprueba el inventario frente al programa oficial, los enunciados, las cuatro opciones de cada pregunta y la tabla de claves. El workflow lo ejecuta antes de instalar las dependencias de exportación. La comprobación no determina si el contenido de una respuesta es correcto.

## Dónde cambiar cada cosa

| Para cambiar… | Edita… |
| --- | --- |
| Temas de los apuntes | `apuntes/bloque-*/` |
| Tests y sus claves | `apuntes/tests/` |
| Enunciados, diagramas y claves de los supuestos | `apuntes/practico/` |
| Fichas visuales | `apuntes/resumenes/bloque-*/tema-*.json` |
| Estilo general | `recursos/estilo.css` |
| Texto y enlaces de portada, firma, ribetes y cuadrícula | `scripts/pdf/estilo/` |
| Motor común de Markdown, Mermaid e índices | `scripts/pdf/motor_markdown.py` |
| Diseño y comprobaciones de las fichas | `scripts/pdf/resumenes.py` |
| Generación del mazo Anki a partir de las fichas | `scripts/pdf/anki.py` |

Para editar contenido, sigue la [guía editorial](estilo.md). Si cambias la cantidad de temas, revisa `scripts/pdf/programa.py`; los recuentos de preguntas y supuestos se comprueban en sus propios generadores. Después de editar, genera el PDF correspondiente y comprueba las páginas afectadas.

## Estilos e iconos

`recursos/estilo.css` contiene la tipografía, paleta y reglas A4 comunes. Para un visor propio, convierte el Markdown a HTML, carga esta hoja después del CSS general y envuelve el contenido en una clase `tai-tema` (o `markdown-body`). GitHub no carga este CSS para su vista Markdown. Para reproducir la paginación, firma, índices y ribetes de los PDF, usa los generadores del proyecto.

El [paquete local de iconos](../recursos/iconos/tai.json) y el [ejemplo RAID 1](../recursos/ejemplos/raid-1.mmd) complementan los nodos y conexiones de Mermaid. En un renderizador que admita iconos, registra el paquete `tai` antes de dibujar; donde no se pueda registrar (por ejemplo, en el visor nativo de GitHub), usa las formas nativas equivalentes. Consulta el [apartado 7.6 de la guía editorial](estilo.md#76-iconos-e-imágenes-integrados-en-mermaid).

Si el exportador de Resúmenes no encuentra las fuentes DejaVu Sans, indica la carpeta que contiene `DejaVuSans.ttf` y `DejaVuSans-Bold.ttf` con `--directorio-fuentes carpeta`. Usa Liberation Sans cuando está disponible y DejaVu Sans para los símbolos restantes.
