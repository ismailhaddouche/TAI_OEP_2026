# Guía editorial y de maquetación · TAI 2026

**Versión 1.11 · Norma editorial obligatoria del proyecto**

Esta guía regula los apuntes, los resúmenes visuales, los tests, los supuestos prácticos, las flashcards y sus anexos explicativos. Define su redacción, estructura, representación visual y controles de calidad. La [guía de edición y exportación](editar-y-exportar.md) documenta las herramientas y los comandos.

El programa oficial de referencia es [contenido.md](contenido.md), archivo protegido e inmutable. La guía determina **cómo se elaboran y presentan los seis PDF**, no modifica qué exige el programa ni sustituye la comprobación de los hechos y las normas.

## 1. Organización de la publicación

**Cierre editorial: 28/12/2026.** Solo se aceptan Issues con correcciones justificadas del material ya incluido o nuevos supuestos completos de Desarrollo y Sistemas. No se amplían los demás materiales. Las reglas de esta guía siguen vigentes para corregir el contenido y mantener la infraestructura, la publicación y las apps de estudio.

### 1.1. Archivos y denominaciones

Las denominaciones únicas de las secciones y volúmenes son **Apuntes, Flashcards, Tests, Supuestos, Exámenes y Resúmenes**. Usar estos nombres en el portal, los menús, las portadas, el README, las guías, los scripts, los mensajes, los artefactos y los enlaces. En texto corriente, usar sus formas en minúscula y el singular cuando se trate de un elemento (flashcard, test, supuesto, examen, resumen). No traducir flashcards ni usar denominaciones alternativas para los materiales. Los recuadros de los resúmenes y las píldoras de lectura de los apuntes no son flashcards. Conservar los términos técnicos y las citas de los exámenes oficiales sin alterarlos.

En el temario completo, cada tema corresponde a un único archivo Markdown UTF-8 y cada bloque a una carpeta bajo `apuntes/`. Los materiales complementarios se guardan en `apuntes/resumenes/`, `apuntes/tests/`, `apuntes/practico/` y `apuntes/flashcards/` (apartado 21). Los números de archivo llevan dos dígitos; la numeración que se muestra al lector no lleva ceros iniciales.

```text
apuntes/
├── bloque-01-organizacion-del-estado-y-administracion-electronica/
│   ├── tema-01.md
│   └── ... hasta tema-09.md
├── bloque-02-tecnologia-basica/
│   └── tema-01.md ... tema-06.md
├── bloque-03-desarrollo-de-sistemas/
│   └── tema-01.md ... tema-09.md
├── bloque-04-sistemas-y-comunicaciones/
│   └── tema-01.md ... tema-10.md
├── flashcards/
│   └── bloque-NN-tema-NN.json
├── tests/
│   └── bloque-NN-tema-NN.json
├── practico/
│   ├── supuesto-NN.json
│   └── diagramas/
├── examenes/
│   └── tai-l-*.json
└── resumenes/
    └── bloque-NN/tema-NN.json
```

- Copiar literalmente el número y título oficial del tema de `skills/contenido.md`, incluida su puntuación y capitalización.
- Identificar el bloque mediante su número romano y su denominación oficial.
- Solo los 34 Apuntes tienen fuentes Markdown. Flashcards, Tests, Supuestos, Exámenes y Resúmenes usan JSON; los diagramas y las interfaces conservan sus propios formatos. No crear archivos duplicados, versiones alternativas de un mismo tema ni anexos innecesarios. Los recursos técnicos editables de diagramas especializados pueden acompañar al Markdown cuando no sea posible incorporarlos directamente.
- Conservar las rutas y los enlaces existentes al editar. No modificar los apuntes de otros temas salvo que sea necesario para una revisión transversal o se haya solicitado.

### 1.2. Estructura de un tema

Todos los temas siguen esta plantilla:

```markdown
# Tema 9. Título oficial completo del tema.

**Bloque I. Organización del Estado y Administración electrónica**

## 1. Primer apartado

Párrafo académico.

### 1.1. Primer subapartado

Desarrollo del concepto.

#### 1.1.1. División específica

Desarrollo de la división.

## 2. Segundo apartado

Desarrollo del apartado.

## Fuentes normativas y oficiales

- [Denominación de la fuente](URL oficial).
```

El ejemplo utiliza el bloque I; debe sustituirse por el bloque correspondiente cuando proceda. El título mostrado como ejemplo es un marcador, no una denominación oficial.

- Un solo encabezado de nivel 1 (`#`) por tema.
- Los apartados principales usan `## 1.`, `## 2.`, etc.; los subapartados, `### 1.1.`, `### 1.2.`; el cuarto nivel, `#### 1.1.1.`.
- La numeración es continua dentro de cada nivel y se reinicia al cambiar el apartado superior. No saltar niveles ni utilizar encabezados de quinto o sexto nivel en los apuntes ordinarios.
- El cuarto nivel se reserva para divisiones con contenido propio; no se crea para un único párrafo breve que pueda integrarse en el superior.
- Los títulos de apartados son nominales, descriptivos y concisos. Las referencias a artículos se colocan entre paréntesis cuando ayudan a identificar la materia.
- `## Fuentes normativas y oficiales` es obligatorio en cada archivo Markdown de Apuntes, es siempre el último encabezado y no se numera. El generador de PDF omite el apartado completo, sin modificar el Markdown.
- No añadir portada independiente, índice manual, objetivos de aprendizaje, preguntas de examen, recapitulaciones repetitivas, consejos de estudio, epílogos editoriales ni fechas de creación, elaboración, actualización, revisión o consulta. Una síntesis objetiva o un esquema se admite dentro de su apartado si aclara relaciones que no resultan evidentes en el texto. No añadir resúmenes visuales ni imágenes de repaso al final de los temas: los resúmenes se mantienen exclusivamente en `apuntes/resumenes/`.

## 2. Redacción, extensión y coherencia

### 2.1. Registro académico

Redactar en español, con un tono impersonal, expositivo, neutral y preciso, propio de un manual. Las definiciones preceden a sus propiedades, los principios generales a sus especialidades y los fundamentos a los procedimientos. La materia debe seguir un orden lógico, no el orden de un material complementario.

- Definir las siglas en su primera aparición relevante: denominación completa seguida de la sigla entre paréntesis. Mantener la misma denominación durante el tema.
- Preferir frases directas y párrafos breves centrados en una sola idea. Dividir un párrafo si acumula definiciones, condiciones y excepciones difíciles de distinguir.
- Mantener términos jurídicos y técnicos exactos. No sustituir conceptos diferentes por sinónimos imprecisos.
- Distinguir obligaciones, facultades, excepciones y condiciones de aplicación; conservar los cuantificadores, plazos y sujetos responsables.
- Definir, comparar o describir procesos; no dirigir al lector instrucciones de estudio. Evitar «en este tema veremos», «es importante destacar», «conviene recordar», «para el examen», «no confundir» y expresiones equivalentes. Expresar directamente la diferencia objetiva.
- Incorporar ejemplos concretos únicamente cuando aclaren un concepto; distinguirlos de las reglas generales. No presentar ejemplos como hechos normativos.

| Redacción que debe evitarse | Redacción académica |
| --- | --- |
| Conviene recordar que la identificación no es lo mismo que la firma. | La identificación acredita la identidad; la firma vincula al firmante con los datos firmados. |
| En este tema veremos las funciones del registro. | El registro electrónico permite presentar y anotar escritos y comunicaciones. |
| Es muy importante saber que TCP establece conexiones. | TCP es un protocolo de transporte orientado a conexión. |

### 2.2. Alcance y nivel de detalle

- Cubrir todos los conceptos del título oficial con el nivel de profundidad adecuado al programa TAI. No introducir complejidad técnica o jurídica que no aporte comprensión.
- Emplear párrafos para definiciones y relaciones causales, listas para enumeraciones y requisitos, tablas para comparaciones y diagramas para estructuras o procesos.
- No repetir en párrafos lo que ya queda plenamente explicado en una tabla o lista. El texto que acompaña a un diagrama debe aportar contexto, condiciones, interpretación o matices.
- Tratar cada concepto en su apartado principal y remitir a él si aparece en otro lugar. Entre temas, conservar una definición mínima necesaria para la comprensión autónoma y enlazar el desarrollo correspondiente.
- En los bloques técnicos, priorizar la definición, la distinción con conceptos cercanos y un ejemplo representativo. Conservar cálculos, tablas o sintaxis cuando sean necesarios para aplicar el programa o interpretar un ejercicio. Evitar demostraciones, catálogos y variantes de nivel universitario que no aclaren el concepto; si basta con reconocer una técnica, explicar para qué sirve y cuándo se aplica.
- Antes de reducir o trasladar contenido, revisar los resúmenes, los tests y los supuestos relacionados. Si una pregunta exige memorizar un detalle prescindible, reformularla para evaluar el fundamento, sin recortar el programa oficial.
- Mantener diferencias de extensión justificadas por el alcance de cada tema. La uniformidad no exige igual número de páginas, apartados, tablas ni diagramas.
- Una revisión editorial no debe suprimir hechos, excepciones o referencias relevantes para conseguir una reducción arbitraria de longitud.
- Integrar aportaciones externas de forma orgánica: incorporar el término, la definición o la distinción dentro del apartado donde se estudia el concepto. No reproducir la estructura de otro temario, ni crear epígrafes de relleno para justificar una fuente.
- En tecnología básica, desarrollo y sistemas, incluir ejemplos representativos de tecnologías, productos, estándares, protocolos y herramientas cuando ayuden a reconocer familias y diferencias preguntables; no convertirlos en inventarios de marcas ni tutoriales de instalación.
- En legislación, sintetizar requisitos, sujetos, competencias, mayorías, plazos y excepciones con su fundamento. En el bloque I, dar prioridad al programa oficial y a las reglas de fuentes primarias que permiten resolver preguntas del nivel de los cuestionarios de ingreso libre. Limitar los antecedentes, catálogos y explicaciones repetidas. Formular las reglas jurídicas desde el precepto aplicable y prescindir de desarrollos doctrinales y criterios interpretativos. Conservar la cobertura de las normas técnicas, guías y servicios expresamente incluidos en el programa. Evitar afirmaciones absolutas cuando existan condiciones o excepciones.
- Los cálculos y la sintaxis se conservan cuando permiten resolver ejercicios propios de TAI; la formulación matemática interna de técnicas se limita al nivel necesario para identificar y aplicar el concepto.

### 2.3. Normas, fechas y terminología

- Citar los artículos concretos cuando delimitan una regla. En referencias breves usar `art.` y `arts.`; desarrollar la denominación de la norma cuando se presenta por primera vez.
- Utilizar rangos con raya corta tipográfica (–), por ejemplo `arts. 9–11`, y porcentajes con espacio antes del símbolo: `40 %`.
- Escribir fechas de acontecimientos con día, mes en letras y año cuando se conozca la fecha completa, especialmente en todo el tema 1 del bloque I. No inventar un día o mes. Las denominaciones oficiales, como «Constitución Española de 1978», se conservan literalmente.
- Para una regla vigente, usar la norma aplicable. Si se ha derogado, sustituirla por la que la reemplaza o retirar la referencia si no existe sustitución. No añadir notas editoriales sobre esos cambios. Las referencias históricas se conservan solo cuando la propia historia forma parte de la materia. No añadir datos sobre herramientas, versiones o instituciones sin comprobar su vigencia cuando sea material.

- Conservar las denominaciones originales de productos, distribuciones, herramientas, lenguajes, protocolos, estándares y API (por ejemplo, Alpine Linux, PowerShell, Bash y Shell). No traducir nombres propios ni inventar equivalentes literales como «caparazón» para Shell. Los conceptos con traducción técnica asentada pueden explicarse en español, conservando la denominación inglesa cuando facilite su identificación.
- Reservar los acentos graves para comandos, cmdlets, opciones, identificadores de código, nombres de archivo, rutas, variables, palabras reservadas y otros valores de sintaxis literal, también en tablas. Mantener exactamente sus mayúsculas, puntuación y sintaxis. Los nombres propios, productos, distribuciones, tecnologías, algoritmos y términos técnicos en inglés se escriben con la misma tipografía del texto general, sin fondo gris ni formato de código por el mero hecho de estar en inglés. Los nombres descriptivos de estados también usan la tipografía normal; los identificadores o valores literales de una API conservan el formato de código cuando proceda. La sintaxis de Mermaid y de los demás lenguajes permanece en su idioma original; las etiquetas explicativas pueden estar en español. Desactivar la traducción automática del visor si altera el contenido.

## 3. Convenciones Markdown: espaciado y sangrías

Las convenciones se aplican al Markdown de los Apuntes y al texto Markdown incluido en los campos de los JSON cuando corresponda. En los JSON, no insertar saltos reales dentro de cadenas: utilizar `\n` y preservar la sangría del código.

### 3.1. Espaciado en el archivo fuente

| Elemento | Convención obligatoria |
| --- | --- |
| Encabezados | Un espacio entre las almohadillas y el texto; una línea en blanco antes y después. |
| Párrafos | Separados por una única línea en blanco, sin sangría inicial. |
| Listas | Una línea en blanco antes y después del conjunto; elementos consecutivos sin líneas vacías innecesarias. |
| Tablas | Una línea en blanco antes y después; cada fila en una sola línea de Markdown. |
| Bloques de código y Mermaid | Una línea en blanco antes y después; cercas de tres acentos graves con el lenguaje indicado. |
| Final del archivo | Una sola nueva línea final, sin líneas vacías sobrantes ni espacios finales. |

El título inicial no lleva línea vacía previa. No utilizar tabulaciones, saltos manuales para simular maquetación, secuencias de espacios para alinear columnas, ni separadores horizontales decorativos. Los párrafos se escriben como unidades lógicas y el visor se encarga del ajuste de línea.

### 3.2. Listas y numeraciones

- Usar `- ` en las listas sin orden. Reservar `1. `, `2. `, `3. ` para procesos, secuencias o clasificaciones numeradas. No utilizar emojis, iconos o viñetas decorativas.
- El marcador y el texto empiezan en la misma línea. No separar un número de su concepto mediante un salto manual.
- Evitar listas anidadas si una tabla o subapartado resulta más claro. Cuando se necesiten, utilizar cuatro espacios de sangría por nivel, sin tabulaciones; alinear la continuación de un elemento con su contenido.
- Los elementos breves que son simples etiquetas mantienen puntuación uniforme; las oraciones completas terminan en punto. No mezclar ambos criterios arbitrariamente.
- No simular listas con sucesiones de párrafos separados por saltos de línea. Las listas del interior de nodos Mermaid tienen una convención propia (apartado 7.4).

### 3.3. Énfasis y código

| Recurso | Uso |
| --- | --- |
| `<u>concepto</u>` | Conceptos fundamentales en su primera definición relevante; subrayar solo la expresión precisa. |
| `**dato**` | Fechas, plazos, mayorías, cifras, condiciones decisivas y énfasis puntual; también la línea de bloque y los títulos independientes de diagramas. |
| `*texto*` | Uso excepcional, conforme a convenciones ortográficas o denominaciones; no sustituye la jerarquía de títulos. |
| `<mark>fragmento</mark>` | Solo en Apuntes: fondo fluorescente para la capa de estudio intermedia; conserva la negrita, el subrayado, los enlaces y los colores originales. |
| Acentos graves | Comandos, identificadores, nombres de archivos, rutas, expresiones de código y sintaxis literal. |

No poner párrafos enteros en negrita o subrayado. No subrayar cada repetición de un término. La jerarquía se expresa mediante encabezados, no mediante líneas en negrita que actúen como apartados sin numeración. La única excepción habitual son los títulos de tablas y diagramas.

**Capa de estudio resaltada (Apuntes).** Seleccionar dentro de cada párrafo los términos, frases y cláusulas esenciales para el examen: definiciones, reglas, contrastes, condiciones, excepciones, cifras, procedimientos y resultados de ejemplos representativos. No resaltar un párrafo entero si basta con destacar sus partes relevantes; dejar sin marcar los conectores, explicaciones secundarias y transiciones que no aportan una regla. Conservar el sujeto, los requisitos, el ámbito y las excepciones imprescindibles para no inducir a error. La selección es editorial por tema y por conjunto conceptual, no por probabilidades, frecuencia de palabras o coincidencias con los tests. Priorizar todos los epígrafes del programa, con más detalle que los Resúmenes y menos que el temario completo. Mantener sin resaltar el contexto secundario, los desarrollos largos, las repeticiones, las tablas de referencia poco prioritarias y las fuentes. En tablas, priorizar las filas y fragmentos de celda que conserven la relación entre concepto y explicación; cuando una comparación sea esencial, destacar todos sus elementos necesarios (por ejemplo, los capítulos y secciones del título I de la Constitución, con sus materias y rangos de artículos), no filas aisladas. Los datos secundarios pueden quedar sin marcar. No alterar encabezados ni delimitadores. No marcar código cercado, diagramas, rótulos ni títulos. No resaltar únicamente palabras aisladas ni todas las negritas. Usar etiquetas `<mark>...</mark>` sin atributos, bien cerradas, en el mismo párrafo o celda; no anidarlas. La capa se revisa al modificar el temario y puede quitarse en la exportación con `--sin-resaltado` sin perder texto. Mantener el resaltado en una fracción minoritaria y útil de la lectura; no imponer una cuota por página o tema.

El código de varias líneas se incluye en bloques cercados con su lenguaje (por ejemplo, `sql`, `python`, `java`, `bash`, `text`). Mantener la indentación propia del lenguaje; usar ejemplos breves, válidos y relacionados con la explicación.

## 4. Identidad visual y maquetación A4

### 4.1. Paleta

En Apuntes, Tests y Supuestos se mantiene la siguiente paleta. Los resúmenes pueden utilizar una paleta semántica ampliada (apartado 21.3); Apuntes admite el fondo fluorescente de estudio indicado en 3.3:

| Función | Color |
| --- | --- |
| Título principal y nodo principal de un esquema | Rojo `#C00000` |
| Encabezados secundarios, términos destacados y categorías de esquemas | Azul tinta `#174A9C` |
| Cuerpo, bordes, flechas y texto explicativo | Negro `#000000` |

El soporte habitual es blanco (`#FFFFFF`) con cuadrícula escolar tenue. Flashcards usa fondo liso blanco en los anversos y verde claro (`#DDF2E3`) en los reversos, según el apartado 21.4. El blanco y el gris neutro de la cuadrícula se reservan al fondo, no constituyen colores de contenido adicionales. Los enlaces, encabezados de tablas y términos destacados respetan la paleta. No usar degradados, sombras, rellenos de colores, fondos de aviso, ilustraciones ornamentales ni iconos decorativos. La única excepción para sombras es la distinción funcional de planos en imágenes independientes, conforme al apartado 6.2. Los ribetes y recuadros funcionales son elementos de diseño. La excepción cromática y tipográfica para los resúmenes se regula en el apartado 21.3. En Apuntes se admite exclusivamente el fondo fluorescente amarillo semitransparente del marcado de estudio (apartado 3.3), sin alterar los colores de texto ni las medidas. No se aplica a los demás volúmenes.

### 4.2. Geometría y tipografía de impresión

Solo los Apuntes tienen archivos Markdown como fuente editable. Flashcards, Tests, Supuestos, Exámenes y Resúmenes se editan en JSON. En los campos textuales de Tests y Supuestos, Markdown es marcado interno, no un archivo editable paralelo; el generador lo compone en memoria para el PDF. Los valores de esta tabla son **especificaciones de presentación A4**, no propiedades de Markdown o JSON. Los cuerpos de los supuestos, los resúmenes y las flashcards tienen ajustes propios, descritos en el apartado 21. La maquetación solo se considera verificada tras renderizar.

| Propiedad | Valor de referencia de la publicación |
| --- | --- |
| Papel | A4 vertical, 210 × 297 mm. |
| Márgenes | Superior 20 mm; izquierdo 25 mm; derecho 15 mm; inferior 20 mm. |
| Área útil | 170 × 257 mm, antes de ajustes propios de cabecera y pie. |
| Cuadrícula | 5 × 5 mm, fina y uniforme hasta los bordes de todas las páginas, incluidas portadas, índices, solucionarios y supuestos. |
| Tipografía | Inter, con Arial y sans-serif como alternativas. |
| Cuerpo | 11 pt, peso 400, interlineado 1,5. |
| Título H1 | 16 pt, peso 600, rojo; ajustar mediante saltos naturales, no reducir hasta perder legibilidad. |
| H2 | 13 pt, peso 600, azul tinta. |
| H3 | 12 pt, peso 600, azul tinta. |
| H4 | 11 pt, peso 600, azul tinta. |
| Tablas | 10,5–11 pt; encabezado azul tinta, cuerpo negro. |
| Código | 10 pt, fuente monoespaciada; conservar sangría. |
| Títulos de figuras | 11 pt, peso 600, color de subtítulo. |

La familia tipográfica, tamaños y colores se aplican mediante la [hoja de estilos común](../recursos/estilo.css), cuya integración se documenta en la [guía de edición y exportación](editar-y-exportar.md#estilos-e-iconos). No incluir estilos HTML particulares en cada tema ni confiar en los colores predeterminados de GitHub para reproducir el resultado impreso.

### 4.3. Ritmo vertical y alineación

Valores objetivo para la hoja de estilos de impresión:

| Elemento | Separación |
| --- | --- |
| Párrafos | 0 pt antes, 6 pt después. |
| H1 | 0 pt antes, 10 pt después. |
| H2 | 12 pt antes, 6 pt después. |
| H3 | 10 pt antes, 4 pt después. |
| H4 | 8 pt antes, 4 pt después. |
| Listas | 6 pt antes y después del conjunto; 2 pt entre elementos. |
| Sangría de listas | 4 mm por nivel, con sangría francesa para las continuaciones. |
| Tablas y diagramas | 8 pt antes y después; título unido al recurso. |
| Celdas de tabla | 2 mm de relleno vertical y 2 mm horizontal como referencia. |

Alinear el cuerpo a la izquierda, sin justificar ni sangrar el inicio de párrafos. Mantener las listas, tablas y gráficos dentro de los márgenes. No aumentar el espacio entre párrafos para rellenar páginas.

### 4.4. Cabecera, pie y paginación

La numeración es independiente por PDF, no por tema. La portada cuenta como página 1, sin número visible. El pie lleva «TAI AGE TELEGRAM» enlazado al grupo a la izquierda en todas las páginas, incluidas portadas y solucionarios, y el número a la derecha desde la segunda página. Los encabezados de contenido identifican el bloque y el tema, cuestionario o caso cuando corresponda. Cabecera y pie ocupan sus zonas reservadas.

- **Portadas** de Apuntes, Tests, Supuestos, Resúmenes y Flashcards. Debajo del título y el subtítulo figuran «Producto colaborativo del grupo TAI AGE» y los enlaces a la web y Telegram. La licencia CC BY-NC-SA 4.0 incluye el enlace oficial, la atribución al grupo, el uso no comercial, la indicación de cambios y la obligación de aplicar la misma licencia o una compatible al compartir adaptaciones. El autor en los metadatos es «Grupo TAI AGE». `--sin-nota-portada` omite el subtítulo «Material de preparación para TAI» o, en Supuestos, «Bloques II y III» o «Bloques II y IV». Cada modalidad tiene portada propia titulada «Supuestos de Desarrollo» o «Supuestos de Sistemas».
- **Índices:** uno propio en Apuntes, Tests y Supuestos; ninguno en Resúmenes; marcadores PDF por bloque y tema en Flashcards, sin páginas adicionales de índice.
- **Ribete:** franja horizontal superior en las páginas de estudio de Apuntes, Tests (incluidos sus solucionarios), Resúmenes y Flashcards. I morado `#4F3A87`, II verde `#126458`, III azul `#214F8B`, IV granate `#8B4354`. No se añade a portadas ni índices. Supuestos usa dos mitades iguales del ribete, una para II y otra para III (Desarrollo) o IV (Sistemas), en enunciados, preguntas, solucionarios y anexos. Los dos PDF se publican por separado y mantienen el índice y la numeración independientes.

- Mantener los encabezados junto al primer párrafo o elemento que introducen.
- Evitar líneas viudas y huérfanas (al menos dos líneas juntas cuando el motor lo permita).
- Evitar partir una fila de tabla o un diagrama entre páginas; repetir encabezados de tablas en páginas siguientes.
- Trasladar un diagrama completo a la página siguiente si no cabe. Si excede el área útil, rediseñarlo en partes coherentes en lugar de reducirlo hasta resultar ilegible.
- No insertar números de página, cabeceras repetidas ni saltos de página manuales en el Markdown. Aplicar paginación automática con un motor compatible y comprobar el resultado real.

## 5. Tablas

Las tablas se utilizan para comparar conceptos, enumerar características, resumir normas, plazos, funciones o clases de elementos. No se usan para maquetar texto.

```markdown
| Concepto | Función |
| --- | --- |
| Identificación | Determinar la identidad. |
| Autenticación | Comprobar la identidad declarada. |
```

- Escribir una fila de cabecera y una fila separadora con `---` por columna; dejar un espacio a ambos lados del contenido delimitado por barras verticales.
- Usar títulos de columna breves y homogéneos. Priorizar dos o tres columnas, y añadir más solo cuando aporten información comparable y puedan leerse a ancho A4.
- En la exportación A4, una cabecera de una sola palabra debe permanecer en una línea; las cabeceras de varias palabras solo pueden partirse entre palabras completas. Usar anchos de columna automáticos, sin porcentajes que compriman los rótulos. Si la tabla excede el ancho útil, reducir el relleno horizontal o reorganizarla sin perder información; no fragmentar palabras ni reducir arbitrariamente la tipografía.
- Mantener cada celda concisa; dividir tablas demasiado anchas por criterios de contenido, sin eliminar datos.
- Alinear las columnas de texto a la izquierda; los datos puramente numéricos pueden alinearse a la derecha mediante `---:` cuando facilite la comparación.
- El encabezado se imprime en azul tinta, el contenido en negro, con bordes negros finos y fondo transparente. No utilizar colores alternos para las filas.
- Si el contexto inmediato no identifica la tabla, colocar un título académico breve en negrita antes de ella.
- Eliminar filas de datos duplicadas accidentales. Las cabeceras repetidas en tablas distintas y los requisitos comunes a diferentes supuestos no son por sí mismos duplicidades.

## 6. Selección de recursos visuales y notaciones

Un recurso visual debe aportar claridad estructural o funcional. Se selecciona por la naturaleza de la información, no por ornamentación.

| Información | Recurso adecuado |
| --- | --- |
| Comparaciones, tipos, plazos y requisitos | Tabla Markdown. |
| Procedimientos, decisiones, algoritmos y estados | Diagrama de flujo. |
| Clasificaciones, taxonomías, órganos y responsabilidades | Árbol o esquema jerárquico. |
| Componentes, capas, conexiones e infraestructuras | Diagrama de bloques o arquitectura. |
| Mensajes entre actores ordenados en el tiempo | Diagrama de secuencia. |
| Ciclo de vida de una entidad o sistema | Diagrama de estados. |
| Cronología o evolución de versiones | Línea temporal o tabla cronológica. |
| Entidades, atributos y relaciones conceptuales | ER de Chen o EER según corresponda. |
| Modelo relacional, multiplicidad y opcionalidad | Pata de gallo. |
| Clases y relaciones de diseño orientado a objetos | UML de clases. |
| Funcionalidades y roles externos | UML de casos de uso. |
| Comportamiento y concurrencia | UML de actividades. |
| Módulos, agrupaciones e instancias | UML de componentes, paquetes u objetos. |
| Nodos de ejecución y artefactos | UML de despliegue. |
| Hardware, sistemas operativos y virtualización | Diagramas de bloques o arquitectura. |
| Topologías, VLAN, subredes, interfaces y comunicaciones | Diagramas de red y direccionamiento IP. |
| Subnetting, VLSM y encaminamiento | Árboles de prefijos, esquemas y tablas de cálculo. |
| Controles de seguridad, IDS, IPS y DMZ | Diagramas de zonas y flujos de tráfico. |
| Campos binarios, memoria, señales y temporización | Diagramas de campos, memoria y cronogramas. |
| Objetos, mecanismos físicos y distribuciones espaciales que ganen claridad con un dibujo | Ilustración técnica o infografía minimalista (apartado 6.2). |

### 6.1. Formas y conexiones

Rectángulos para conceptos, componentes y actividades; rombos para decisiones o relaciones cuando la notación lo requiera; elipses y círculos para los símbolos que les correspondan. Usar formas especiales únicamente cuando tengan significado técnico (por ejemplo, triángulos EER, cilindros para almacenamiento o símbolos de UML). No sustituir símbolos normalizados por formas decorativas.

- Líneas continuas para relaciones directas, flechas para flujos o dependencias dirigidas y líneas discontinuas para relaciones secundarias, informativas o de supervisión, según el significado del esquema.
- No utilizar una flecha direccional si solo existe una relación de clasificación o pertenencia. Etiquetar las conexiones si su significado no se deduce con claridad.
- Evitar cruces innecesarios, flechas superpuestas y etiquetas sobre otros nodos.
- Preservar la semántica de la notación. Las líneas dobles de Chen o los símbolos de UML no deben reinterpretarse como conectores decorativos.
- En arquitectura, identificar componentes, límites, interfaces y protocolos cuando sean relevantes; en secuencia, distinguir participantes, dirección de mensajes y respuestas; en estados, indicar transiciones y condiciones.

### 6.2. Imágenes, ilustraciones e infografías didácticas

Las imágenes independientes son recursos explicativos integrados en los apuntes, no carteles ni piezas promocionales. Se crean desde cero cuando una representación gráfica de objetos, estructuras, distribuciones, comparaciones espaciales o mecanismos aporta una comprensión más inmediata que el texto, una tabla o Mermaid. Conservar los diagramas Mermaid que sean correctos y claros; no duplicar su información en otra figura sin una ventaja didáctica concreta.

- **Contexto y títulos:** aprovechar el encabezado y la explicación del apartado donde se inserta la imagen. Omitir el título dentro de la imagen cuando el contexto ya lo identifica. Si resulta imprescindible, usar una sola línea de texto sencilla, proporcionada y sin ribetes, barras laterales, subrayados decorativos, bandas, cápsulas ni iconos junto al título. Preferir un rótulo Markdown externo cuando sea necesario.
- **Paleta:** utilizar exclusivamente negro #000000, azul tinta #174A9C, rojo #C00000 y blanco #FFFFFF. El negro predomina en dibujos, textos, contornos y conexiones; el azul tinta identifica categorías o rótulos relevantes y el rojo se reserva para el concepto principal o un énfasis informativo puntual. No utilizar colores adicionales ni grandes superficies de color.
- **Composición:** fondo blanco, recuadros rectangulares sencillos de borde negro fino, sin rellenos de color, con separación uniforme, alineación clara y espacio en blanco proporcionado. No envolver toda la figura en un marco ornamental ni crear recuadros de presentación. Usar resaltados discretos únicamente cuando aporten significado; evitar sombras por defecto y admitir una sombra mínima solo si distingue planos o componentes que de otro modo se confundirían.
- **Ilustraciones:** dibujos lineales minimalistas, predominantemente negros, de trazo uniforme y formas reconocibles. Cada icono debe representar un elemento real o aclarar una relación o función. Suprimir dibujos de ambientación, dispositivos genéricos junto a títulos, pictogramas redundantes, destellos, adornos, degradados, texturas, brillos y efectos tridimensionales ornamentales.
- **Texto y relaciones:** mantener la tipografía común (Inter o Arial), con tamaños proporcionados y etiquetas breves en español. No repetir definiciones completas ya presentes en el apartado. Conservar denominaciones técnicas y símbolos normalizados. Usar flechas solo para relaciones dirigidas, no para yuxtaponer conceptos independientes. No transmitir significado exclusivamente mediante el color.
- **Integración:** almacenar los originales en `recursos/imagenes/`, preferentemente SVG editable para dibujos técnicos o PNG cuando resulte necesario. Usar nombres descriptivos en minúsculas, sin tildes ni espacios; enlazar mediante rutas relativas Markdown y texto alternativo descriptivo. Insertar cada recurso junto a la explicación correspondiente, sin títulos duplicados, pies ornamentales ni variantes repetidas.
- **Comprobación:** revisar la exactitud técnica, la ortografía, la legibilidad al ancho útil A4, la paleta, las rutas y el resultado en el visor. Eliminar todo elemento que pueda suprimirse sin pérdida de información o claridad. Si no se ha comprobado el renderizado real, comunicarlo fuera de los apuntes.

La sencillez gráfica prevalece sobre la apariencia de infografía: no utilizar elementos visuales cuya única función sea llenar espacio, decorar, identificar un tema ya identificado o repetir información del texto contiguo.

## 7. Diagramas Mermaid: estilo común de los cuatro bloques

### 7.1. Ubicación y títulos

Integrar cada diagrama en el apartado al que pertenece, normalmente después de la definición o explicación necesaria para interpretarlo. El título es una línea en negrita, académica y descriptiva, separada por una línea en blanco del bloque Mermaid. Si un subapartado numerado es exclusivamente un esquema y su encabezado ya lo identifica, no repetir un título adicional.

### 7.2. Configuración obligatoria de flowcharts

Los diagramas de flujo, jerarquía y bloques del bloque I utilizan una configuración común. Reproducir literalmente este bloque de configuración y las tres clases visuales en los nuevos diagramas de flujo, jerarquía o bloques basados en Mermaid. Solo varían los identificadores, etiquetas, relaciones, formas, asignación de clases y la dirección justificada del diagrama. Los iconos e imágenes técnicas integrados se rigen por el apartado 7.6.

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  flowchart:
    htmlLabels: false
    nodeSpacing: 14
    rankSpacing: 20
    padding: 8
    diagramPadding: 12
    useMaxWidth: true
    curve: linear
---
flowchart TD
    A["Concepto principal"] --> B["Categoría"]
    B --> C["· Primer elemento<br/>· Segundo elemento<br/>   continuación del segundo<br/>· Tercer elemento"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B categoria;
    class C detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Parámetro | Valor | Función |
| --- | --- | --- |
| Tema | base | Base neutra para la paleta del proyecto. |
| Tipografía | Arial, sans-serif | Legibilidad y uniformidad de los nodos. |
| Tamaño | 15px | Texto común de los diagramas. |
| htmlLabels | false | Etiquetas SVG en lugar de contenedores HTML. |
| nodeSpacing | 14 | Separación entre nodos del mismo nivel. |
| rankSpacing | 20 | Separación entre niveles. |
| padding | 8 | Relleno interior de los nodos. |
| diagramPadding | 12 | Margen interno del diagrama. |
| useMaxWidth | true | Ajuste al ancho del contenedor. |
| curve | linear | Conectores rectos. |

No mezclar tamaños de letra o configuraciones particulares arbitrariamente. Los parámetros comunes no garantizan por sí solos un resultado sin recortes.

### 7.3. Jerarquía y construcción de nodos

- Clase `principal`: relleno blanco, texto rojo, borde negro de 1,5 px y negrita. Identifica el concepto principal, inicio o raíz.
- Clase `categoria`: relleno blanco, texto azul tinta, borde negro de 1 px y negrita. Identifica categorías, componentes relevantes, etapas o decisiones.
- Clase `detalle`: relleno blanco, texto negro y borde negro de 1 px. Contiene explicaciones, resultados o elementos subordinados.
- Asignar explícitamente una clase a todos los nodos. Las líneas y flechas son negras de 1 px. No introducir otros colores, sombras o estilos aislados.
- Emplear identificadores cortos, únicos y estables, y etiquetas entre comillas. Indentar cuatro espacios en las declaraciones Mermaid; utilizar dos espacios por nivel de YAML.
- Preferir `flowchart TD` para secuencias y flujos verticales. `flowchart LR` es apropiado para árboles de raíz, categorías y detalles cuando los textos de las cajas son densos y la distribución lateral facilita la lectura. Elegir según la anchura y altura disponibles, no forzar una dirección única.
- Mantener etiquetas breves. Como referencia práctica, procurar líneas de unos 25–32 caracteres, sin convertirlo en un límite que fracture términos. Si el texto no cabe, ajustar la división semántica o repartir los conceptos en varios nodos.
- No convertir cada frase del tema en una caja. Un esquema debe poder comprenderse siguiendo sus conexiones.

### 7.4. Listas, enumeraciones, sangría y saltos dentro de las cajas

Estas reglas son obligatorias para **todos** los diagramas, no solo los flowcharts, cuando contienen listas de conceptos. Los símbolos formales (visibilidad UML, cardinalidad, operadores, direcciones y prefijos, entre otros) conservan su sintaxis y no reciben viñetas adicionales.

1. Cuando una caja contenga varios conceptos independientes, marcar cada elemento con el punto medio `·` seguido de un espacio inseparable (Unicode U+00A0). No colocar viñetas a títulos, subtítulos ni fragmentos que pertenezcan a la misma expresión.
2. Si la lista es numerada, usar `1. Texto`, `2. Texto`, etc., con espacio inseparable entre el número y la primera palabra. Mantener la numeración original cuando forme parte de una clasificación oficial. No añadir una viñeta redundante delante del número.
3. El marcador o número debe permanecer unido al comienzo del elemento. Está prohibido un salto `<br/>` inmediatamente después del marcador, de `1.` o de cualquier ordinal. También deben evitarse números de artículos, siglas o palabras partidas de forma ambigua.
4. Utilizar `<br/>` para introducir los cambios de línea deliberados. Si un concepto ocupa varias líneas, introducir la continuación con tres espacios inseparables, sin repetir la viñeta. La continuación debe pertenecer inequívocamente al mismo elemento.
5. No insertar un punto medio en cada línea de forma automática: distinguir elementos de lista, títulos y continuaciones. No marcar como lista una definición de una sola frase o un nombre de órgano dividido por su longitud.
6. Si el visor no conserva la sangría o separa los marcadores, acortar las etiquetas sin perder significado o dividir el nodo. El objetivo es la legibilidad del resultado, no únicamente la presencia de caracteres en el código.

En este ejemplo los espacios después de los puntos medios y al comienzo de las continuaciones son inseparables reales:

```text
· 53–54: garantías
· Amparo: 14, 15–29 y 30.2
· 55 y 116: suspensión
· Alarma: no suspende
· Excepción y sitio:
   suspensión autorizada
· 55.2: suspensión individual
   (17.2, 18.2 y 18.3)
```

Ejemplo de etiqueta numerada (mantener el espacio inseparable después del punto):

```text
A["1. Conectividad<br/>2. 5G<br/>3. Ciberseguridad<br/>4. Datos e IA"]
```

Ejemplo incorrecto: `A["1.<br/>Conectividad<br/>2.<br/>5G"]`. Ejemplo incorrecto: tratar «suspensión autorizada» como un elemento distinto de «Excepción y sitio». Usar la división de cajas si una lista larga deja de ser legible.

### 7.5. Renderizado y comprobación

- Revisar sintaxis, identificadores, clases, conexiones, direcciones, etiquetas y caracteres especiales.
- Comprobar que el diagrama tiene un título y que no incluye listas ambiguas, numeraciones aisladas o elementos sin conexión injustificada.
- Renderizar con el visor o motor previsto cuando esté disponible. Revisar el ancho, alto, recortes, solapamientos, sangrías, tamaño de texto, márgenes y legibilidad en escala A4.
- Si no se puede comprobar el resultado visual, comunicar esa limitación fuera de los apuntes. No declarar que un diagrama se ha renderizado, que cabe en A4 o que no tiene recortes basándose solo en la sintaxis.
- Para otros tipos Mermaid, como secuencias, clases y estados, aplicar la misma tipografía, fondo, paleta y trazos con los parámetros compatibles con esa notación. No copiar opciones exclusivas de flowchart a tipos que no las admitan.

### 7.6. Iconos e imágenes integrados en Mermaid

El diagrama debe seguir siendo código Mermaid editable. Las imágenes y los iconos técnicos complementan sus nodos; **no sustituyen el diagrama por una imagen estática**. Mermaid conserva la responsabilidad sobre las conexiones, etiquetas, agrupaciones, jerarquía y distribución. No generar una infografía completa para insertar en un nodo Mermaid. Las ilustraciones independientes que aporten una ventaja didáctica se regulan en el apartado 6.2 y no se confunden con los iconos integrados en Mermaid.

#### 7.6.1. Identidad de los recursos gráficos

| Elemento | Criterio obligatorio |
| --- | --- |
| Función | Identificar un dispositivo, componente, actor o concepto técnico que se distingue mejor visualmente. |
| Formato | SVG vectorial preferente; PNG solo si el contenido exige una imagen rasterizada. |
| Paleta | Blanco, negro, azul tinta #174A9C y rojo #C00000, con el mismo significado que el apartado 4.1. |
| Trazo | Contorno limpio y uniforme, sin sombras, degradados, perspectiva 3D ni texturas. |
| Tamaño | Icono de 24–40 px de referencia; hasta 60 px para un componente central si lo requiere el esquema. |
| Etiquetas | Texto Mermaid en Arial 15 px, en español, independiente del dibujo. |
| Posición | Icono arriba o junto al rótulo cuando lo permita el motor, con separación suficiente. |

Un icono debe reconocerse en impresión monocroma. No transmitir información exclusivamente por color. No incluir texto explicativo extenso dentro del SVG, marcas de agua, fechas editoriales, logotipos innecesarios ni firmas. No usar emojis como iconos técnicos.

Utilizar un mismo símbolo para el mismo tipo de elemento en toda la publicación: disco, servidor, procesador, memoria, router, conmutador, cortafuegos, impresora, pantalla, escáner y otros dispositivos. Los símbolos formales de UML, ER, redes y otras notaciones mantienen prioridad sobre la iconografía.

#### 7.6.2. Integración nativa: nodos icon e img

En versiones compatibles de Mermaid (flowcharts desde 11.3.0), utilizar preferentemente el nodo nativo de icono con un paquete previamente registrado por el renderizador, o el nodo nativo de imagen. La sintaxis y el registro de paquetes se consultan en la [documentación oficial de Mermaid](https://mermaid.js.org/syntax/flowchart.html#special-shapes-in-mermaid-flowcharts-v11-3-0) y [registro de iconos](https://mermaid.js.org/config/icons.html).

Ejemplo de declaración de un icono del paquete local `tai` (requiere registrar previamente `recursos/iconos/tai.json`):

```text
D1@{ icon: "tai:disco", label: "Disco 1", pos: "t", h: 36 }
```

Ejemplo de declaración de un nodo de imagen (el renderizador debe resolver esta ruta respecto al documento o establecer una base de resolución equivalente):

```text
D2@{ img: "../../recursos/iconos/disco.svg", label: "Disco 2", pos: "t", h: 36, constraint: "on" }
```

Los dos ejemplos son alternativas; no duplicar icono e imagen para representar el mismo componente. Mantener la configuración del apartado 7.2, incluida `htmlLabels: false`. No inyectar etiquetas HTML con imágenes, scripts ni estilos particulares en los temas; el registro de iconos corresponde al renderizador, no al Markdown. Las imágenes representan elementos concretos, no contienen conexiones o un diagrama completo prerenderizado.

#### 7.6.3. Almacenamiento y reutilización

Los recursos gráficos se almacenan en la raíz del repositorio, bajo `recursos/`.

```text
recursos/
├── iconos/
│   ├── disco.svg
│   └── tai.json
└── ejemplos/
    └── raid-1.mmd
```

Usar nombres descriptivos en minúsculas, sin espacios ni tildes, y guiones cuando sean necesarios. Conservar los originales vectoriales y, si se utiliza un paquete de iconos, su definición editable. Reutilizar símbolos existentes antes de crear otros. No depender de archivos alojados en sitios externos o servicios que puedan desaparecer. No incorporar dependencias remotas de imágenes para representar contenido privado.

Los iconos se diseñan para el proyecto o proceden de recursos con licencia compatible; conservar atribución y licencia cuando corresponda en `recursos/`, sin añadir materiales complementarios a la bibliografía académica. En SVG, evitar código ejecutable, referencias externas, fuentes incrustadas y contenido remoto.

#### 7.6.4. Compatibilidad y degradación segura

- Comprobar la versión de Mermaid y las capacidades del visor real, no únicamente las de Mermaid Live. GitHub puede utilizar una versión o configuración diferente de un renderizador local.
- Un nodo `icon` requiere que el paquete se haya registrado en el motor. Un nodo `img` requiere que el recurso sea accesible al motor y que la política de seguridad permita cargarlo. Un enlace relativo de Markdown no garantiza que se resuelva del mismo modo dentro de Mermaid.
- No utilizar enlaces raw públicos para acceder a recursos privados del repositorio ni publicar archivos privados para resolver un problema de renderizado.
- Si el visor de los apuntes no permite registrar el paquete o cargar la imagen, usar la forma nativa equivalente de Mermaid, manteniendo etiquetas y relaciones. Por ejemplo, `D[("Disco 1")]` representa almacenamiento mediante un cilindro. Los ejemplos enriquecidos pueden conservarse en `recursos/ejemplos/` para el renderizador compatible; no insertar dos versiones del mismo esquema en los apuntes.
- No cambiar la configuración de seguridad del motor para forzar la carga de recursos. No introducir un diagrama que deje de renderizar en el visor habitual sin advertirlo y proporcionar una representación compatible.
- Comprobar la figura en el visor habitual y en el renderizador A4 antes de adoptar una variante enriquecida de manera general. Si no se dispone de ellos, informar de que se ha preparado la integración, pero no se ha verificado visualmente.

#### 7.6.5. Aplicación a RAID y almacenamiento

Representar cada disco como un dispositivo reconocible (icono vectorial o cilindro nativo). Mostrar los bloques de cada banda como etiquetas o nodos diferenciados, con un orden de lectura inequívoco. El mismo bloque replicado conserva su identificador. P y Q indican paridades independientes; no confundir una banda de datos con un disco ni un espejo con un conjunto distribuido.

En RAID 0 y RAID 1, identificar los bloques de origen y su distribución o duplicación. En RAID 4, 5 y 6, mostrar una banda por fila conceptual y un disco por columna, identificando expresamente la posición de las paridades. En RAID 10 y 0+1, delimitar los grupos y rotular RAID 0 o RAID 1 según su organización. Las conexiones deben mostrar el reparto lógico y no sugerir que los discos se copian entre sí en un orden temporal ficticio.

La capacidad, discos mínimos y tolerancia a fallos se mantienen en tablas o texto del tema, evitando duplicar un resumen completo en cada figura. Cuando se explique la reconstrucción, identificar el bloque perdido y los bloques disponibles, sin representar el icono como único indicador del fallo.

El archivo `recursos/ejemplos/raid-1.mmd` es un ejemplo técnico editable de integración de iconos. No es una infografía ni un sustituto de los apuntes.

## 8. Notaciones especializadas para los bloques técnicos

Las reglas visuales comunes no sustituyen las convenciones formales de cada modelo. Estas normas desarrollan los tipos de diagramas necesarios para los cuatro bloques, tanto los utilizados en el bloque I como los especializados de los bloques técnicos.

### 8.1. Entidad-relación conceptual: Chen

| Elemento | Símbolo |
| --- | --- |
| Entidad fuerte / débil | Rectángulo / rectángulo doble. |
| Relación / relación identificadora | Rombo / rombo doble. |
| Atributo simple | Óvalo. |
| Clave | Nombre subrayado dentro del óvalo. |
| Clave parcial de entidad débil | Subrayado discontinuo según la convención adoptada. |
| Atributo compuesto | Óvalo conectado a los óvalos de sus componentes. |
| Atributo multivaluado | Óvalo doble. |
| Atributo derivado | Óvalo de contorno discontinuo. |
| Participación total / parcial | Línea doble / línea simple. |
| Cardinalidad | Etiquetas 1, N o M en los extremos correspondientes. |

Conectar las entidades a través de relaciones, asignar atributos a la entidad o relación adecuada y diferenciar cardinalidad de participación. Representar entidades débiles con su relación identificadora, participación total y clave parcial. En relaciones recursivas o de grado superior a dos, indicar roles cuando sean necesarios. Si se usa una variante mínimo-máximo, mantenerla uniforme y explicitarla.

Emplear una herramienta que reproduzca Chen realmente, como PlantUML con `@startchen` o SVG editable. No presentar `erDiagram` de Mermaid como notación Chen si no reproduce sus formas y conexiones.

### 8.2. EER: generalización y especialización

Utilizar el triángulo invertido de generalización/especialización (ES-UN), con el supertipo encima y los subtipos debajo. Todas las conexiones se representan mediante líneas simples. No sustituir el triángulo por un rombo ni combinar variantes de la notación. Distinguir dos restricciones independientes:

| Restricción | Representación adoptada |
| --- | --- |
| Total | Círculo en la línea entre el supertipo y el triángulo; toda instancia pertenece al menos a un subtipo. |
| Parcial | Sin círculo en la línea superior; una instancia puede no pertenecer a ningún subtipo. |
| Exclusiva o disjunta | Arco entre las ramas inferiores; una instancia pertenece como máximo a un subtipo. |
| Solapada o inclusiva | Sin arco entre las ramas inferiores; una instancia puede pertenecer a varios subtipos. |

Las cuatro combinaciones son total-exclusiva (círculo y arco), parcial-exclusiva (solo arco), total-solapada (solo círculo) y parcial-solapada (ninguno). Incluir una leyenda y, cuando se expliquen las restricciones, representar los cuatro casos por separado. La subclase hereda atributos y relaciones aplicables de la superclase. Las variantes que utilizan d/o y líneas dobles pueden explicarse textualmente como alternativas, pero no deben mezclarse con la convención gráfica del proyecto.

### 8.3. Pata de gallo (Crow's Foot)

| Multiplicidad | Símbolos | Interpretación |
| --- | --- | --- |
| 0..1 | Círculo + barra | Cero o uno. |
| 1..1 | Barra + barra | Exactamente uno. |
| 0..N | Círculo + pata de gallo | Cero o muchos. |
| 1..N | Barra + pata de gallo | Uno o muchos. |

Mostrar mínimo y máximo en ambos extremos y distinguir participación opcional y obligatoria. La multiplicidad del extremo indica cuántas instancias de esa entidad pueden corresponder a una instancia de la opuesta. Usar rectángulos para entidades o tablas y terminadores convencionales, sin rombos Chen. Mostrar claves primarias y foráneas según el nivel del modelo; no convertir automáticamente una relación conceptual N:M en una tabla intermedia.

### 8.4. UML, secuencias y estados

Mantener los símbolos y relaciones propios de UML: clases y compartimentos, multiplicidades, flechas de generalización y realización, agregación y composición según corresponda. No confundir dirección de una asociación con una dependencia.

En diagramas de secuencia, identificar participantes y líneas de vida, mensajes y retornos; usar fragmentos condicionales o repetitivos solo cuando sean necesarios. En diagramas de estados, diferenciar estados, transiciones, condiciones y estados inicial/final. Aplicar la paleta común sin sacrificar la semántica.

### 8.5. Formatos editables y coherencia

No mezclar Chen, EER, pata de gallo y UML en un mismo modelo salvo que exista una notación expresamente definida y justificada. Presentar las distintas representaciones en diagramas separados. Conservar el código fuente o un formato vectorial editable; si Mermaid no admite los símbolos requeridos, emplear un formato adecuado, como PlantUML o SVG. Mantener accesible la descripción textual del modelo.

### 8.6. Diagramas de flujo y algoritmos

Representar el orden de ejecución de un proceso, algoritmo, procedimiento administrativo o sistema de decisiones. La dirección preferente es vertical (`flowchart TD`); la horizontal se admite si facilita la lectura. Aplicar la configuración común del apartado 7.2.

| Elemento | Representación | Función |
| --- | --- | --- |
| Inicio y fin | Óvalo o rectángulo con extremos redondeados | Entrada y terminación del flujo. |
| Proceso | Rectángulo | Operación, cálculo o actividad. |
| Decisión | Rombo | Evaluación de una condición y selección de una rama. |
| Entrada o salida | Paralelogramo | Lectura de datos o emisión de resultados. |
| Subproceso | Rectángulo con doble borde lateral | Operación desarrollada en otro flujo. |
| Conector | Círculo pequeño identificado | Continuidad de un flujo sin líneas largas o cruzadas. |
| Flujo | Flecha | Orden y dirección de ejecución. |

- Formular las decisiones mediante condiciones concretas. Identificar cada salida del rombo con «Sí/No», valores, casos o condiciones mutuamente comprensibles.
- Representar la inicialización, la condición, la actualización y el retorno de los bucles cuando sean relevantes. La flecha de retorno debe llegar a la condición correcta.
- No confundir un estado con una acción. Los diagramas de flujo describen ejecución; los de estados, el ciclo de vida de una entidad.
- Representar todas las salidas relevantes, incluidas las excepciones y terminaciones anticipadas. No añadir ramas ficticias para completar la estética.
- Para un proceso distribuido entre responsables, utilizar carriles o agrupaciones por actor cuando ayuden a distinguir responsabilidades. Si se emplea BPMN, respetar sus símbolos propios y no denominar BPMN a un flowchart genérico.
- En esquemas resumidos de procedimiento pueden omitirse los terminales si la figura es explícitamente parcial. En algoritmos completos se deben identificar inicio, fin y condiciones de terminación.
- Mantener las etiquetas del proceso coherentes con el pseudocódigo, las variables, las condiciones y los resultados descritos.

**Convenciones Mermaid para un flujo completo**

```text
A(["Inicio"]) --> B[/"Leer datos"/]
B --> C{"¿Datos válidos?"}
C -->|Sí| D["Procesar datos"]
C -->|No| E["Informar del error"]
D --> F(["Fin"])
E --> F
```

Este es el cuerpo del diagrama: incorporar la configuración y las clases del apartado 7.2 al convertirlo en un bloque Mermaid completo.

### 8.7. Diagramas de clases UML

Representar la estructura estática de clases, interfaces y relaciones. Cada clase se dibuja como un rectángulo dividido, cuando corresponda, en nombre, atributos y operaciones. El nombre se destaca en azul tinta; atributos y operaciones se imprimen en negro. Mantener los tres colores del proyecto.

| Visibilidad | Símbolo |
| --- | --- |
| Pública | `+` |
| Privada | `-` |
| Protegida | `#` |
| De paquete | `~` |

| Relación | Notación UML |
| --- | --- |
| Asociación | Línea continua; indicar navegabilidad solo si aporta información. |
| Generalización | Línea continua con triángulo hueco dirigido a la superclase. |
| Realización | Línea discontinua con triángulo hueco dirigido al contrato o interfaz. |
| Dependencia | Línea discontinua con flecha abierta hacia el elemento utilizado. |
| Agregación compartida | Rombo hueco en el extremo del todo. |
| Composición | Rombo relleno de negro en el extremo del compuesto. |

- Los atributos siguen el patrón `visibilidad nombre: Tipo` y las operaciones `visibilidad nombre(parámetros): TipoRetorno`. Utilizar tipos y firmas coherentes con el lenguaje si el modelo es de implementación.
- Mostrar multiplicidades `1`, `0..1`, `0..*`, `1..*` u otras restricciones justificadas en los extremos correspondientes. Identificar roles cuando ayuden a interpretar la asociación.
- Distinguir clase abstracta, interfaz y clase concreta mediante la notación UML apropiada. Representar miembros estáticos mediante subrayado o una convención explícita compatible con el formato.
- No atribuir a la agregación una semántica universal de ciclo de vida. Distinguirla de la propiedad exclusiva y la semántica de composición.
- No confundir herencia, asociación y dependencia. No sustituir sus símbolos por una flecha genérica.
- Los signos de visibilidad ya distinguen las filas: no añadir viñetas decorativas a atributos y métodos. Mantener cada firma en una sola línea cuando sea posible; no separar el signo de visibilidad del miembro.
- Utilizar `classDiagram` de Mermaid cuando represente correctamente la notación necesaria, o PlantUML/SVG editable cuando sea preciso. No aplicar parámetros específicos de flowcharts a un diagrama de clases.
- Si se estudia un patrón de diseño, identificar los participantes por su función y mantener sus nombres en el diagrama y en el ejemplo de código.

### 8.8. Diagramas de casos de uso UML

Representar las funcionalidades observables del sistema desde la perspectiva de los actores externos. No describir pantallas, tablas de datos ni detalles de implementación como si fueran casos de uso.

| Elemento | Representación |
| --- | --- |
| Actor | Figura convencional UML o clasificador con estereotipo de actor. |
| Sistema | Rectángulo identificado que delimita el sujeto modelado. |
| Caso de uso | Elipse con nombre de acción. |
| Asociación actor-caso | Línea continua. |
| Inclusión | Flecha discontinua con «include», del caso que incluye al incluido. |
| Extensión | Flecha discontinua con «extend», del caso que amplía al caso base. |
| Generalización | Línea continua con triángulo hueco hacia el actor o caso general. |

- Los actores representan roles humanos o sistemas externos, no personas concretas. Situarlos fuera del límite del sistema.
- Los casos de uso se sitúan dentro del límite y se nombran mediante verbo en infinitivo y objeto: «Consultar expediente», «Registrar solicitud».
- Distinguir comportamiento incluido como parte del caso base de comportamiento añadido bajo condiciones de extensión. No usar «include» o «extend» para expresar un simple orden temporal.
- Mantener las relaciones legibles y evitar conexiones entre todos los actores y todos los casos por defecto.
- Si el sistema es amplio, elaborar diagramas separados por subsistema, conjunto funcional o perspectiva, conservando actores y denominaciones.
- Usar una notación editable que admita los casos de uso UML reales, como PlantUML. No sustituir elipses y actores por un flowchart y presentarlo como UML.

### 8.9. Diagramas de secuencia UML y protocolos

Mostrar interacciones ordenadas temporalmente entre participantes. Disponer los participantes en horizontal y el avance temporal de arriba abajo. Las líneas de vida, activaciones y mensajes deben ser distinguibles en negro.

- Identificar cada participante por su rol o componente; mantener nombres idénticos a los del diagrama de arquitectura.
- Mostrar origen, destino, nombre de operación, argumentos relevantes y retorno cuando aclare el intercambio. Distinguir llamada síncrona, mensaje asíncrono y respuesta según la notación empleada.
- Las respuestas son discontinuas cuando se usa esa convención UML. Las activaciones representan ejecución, no todo el tiempo de existencia del objeto.
- Para alternativas, utilizar fragmentos `alt` con condiciones; para comportamiento opcional, `opt`; para repetición, `loop`. Mantener condiciones y mensajes dentro de su fragmento.
- Representar creación y destrucción de participantes solo si forman parte de la interacción.
- No interpretar la distancia vertical como duración real si el gráfico no tiene escala temporal. La numeración de mensajes es opcional y nunca queda separada de su etiqueta.
- Para DNS, TCP, TLS, HTTP, SMTP, autenticación y otros protocolos, distinguir mensajes, confirmaciones y errores; indicar las versiones si cambian el intercambio.
- Preferir `sequenceDiagram` de Mermaid o la notación UML correspondiente. Aplicar tipografía Arial 15 px, fondo blanco, líneas negras, categorías en azul y texto negro con opciones compatibles con el tipo de diagrama.

### 8.10. Diagramas de estados y actividades UML

Los diagramas de estados describen estados estables de una entidad y las transiciones provocadas por eventos. Los diagramas de actividades describen comportamiento y flujos de control u objetos.

| Elemento | Criterio |
| --- | --- |
| Estado inicial | Círculo negro. |
| Estado | Rectángulo de esquinas redondeadas, identificado por una situación. |
| Transición | Flecha con evento, guarda y efecto cuando proceda. |
| Estado final | Círculo negro inscrito en otro círculo. |
| Decisión y unión de alternativas | Rombo con guardas explícitas. |
| Bifurcación y sincronización | Barra de sincronización UML para flujos paralelos. |
| Carril de actividad | Agrupación de las actividades por responsable o función. |

- Diferenciar `evento [guarda] / efecto`, estado y actividad. No utilizar un nombre de proceso para un estado si no describe una situación de la entidad.
- Incluir todas las transiciones relevantes y sus condiciones. No inventar un estado final en un servicio permanente.
- Distinguir una bifurcación paralela de una decisión excluyente y una sincronización de una unión de alternativas.
- Utilizar `stateDiagram-v2` para estados cuando resulte suficiente; para actividades UML complejas, emplear PlantUML u otro formato fiel a la notación.
- Si se muestran estados compuestos, regiones concurrentes o historial, explicar únicamente los símbolos que aparezcan y sean necesarios.

### 8.11. Diagramas de componentes, paquetes, objetos y despliegue UML

| Tipo | Qué representa | Criterio gráfico |
| --- | --- | --- |
| Componentes | Módulos de software, dependencias e interfaces | Rectángulos con estereotipo/símbolo de componente e interfaces provistas o requeridas. |
| Paquetes | Organización lógica de elementos y dependencias entre agrupaciones | Símbolo de carpeta UML; dependencias con dirección. |
| Objetos | Instancias y vínculos en un instante | Nombre de instancia y clase subrayados; valores de atributos cuando proceda. |
| Despliegue | Nodos de ejecución y artefactos desplegados | Nodos, entornos de ejecución, artefactos y caminos de comunicación. |

- Distinguir clase de objeto, componente de artefacto, paquete de módulo desplegable, entorno de ejecución de dispositivo físico.
- En componentes, indicar las interfaces y dependencias significativas, sin representar toda llamada como un enlace físico.
- En despliegue, mostrar cliente, servidor, VM, contenedor u otro entorno según el nivel del modelo. Identificar qué artefacto se ejecuta o aloja en qué nodo; etiquetar canales de comunicación relevantes.
- No mezclar niveles lógico y físico sin declarar sus relaciones. Los diagramas complementarios deben conservar nomenclatura y alcance.
- Utilizar herramientas compatibles con cada notación; mantener la fuente editable y aplicar la paleta y los trazos comunes sin perder símbolos.

### 8.12. Diagramas de sistemas, hardware y arquitectura

Representar componentes y conexiones según el propósito: arquitectura lógica, física, funcional o de despliegue. Identificar el alcance de la vista en el título.

| Vista | Elementos principales |
| --- | --- |
| Arquitectura de ordenadores | CPU, unidad de control, ALU, registros, memoria, E/S, buses. |
| Sistemas operativos | Usuario, aplicaciones, llamadas al sistema, núcleo, controladores, hardware. |
| Cliente/servidor | Cliente, servidor, intercambio de solicitudes y respuestas. |
| Multicapa | Presentación, lógica de negocio, acceso a datos y dependencias. |
| Servicios y microservicios | Servicios, interfaces, comunicaciones, almacenamiento y límites. |
| Virtualización | Hardware, hipervisor, sistemas invitados, contenedores y redes virtuales según corresponda. |
| Almacenamiento | Discos, controladoras, RAID, volúmenes, cabinas, NAS/SAN y copias. |
| Centro de proceso de datos | Zonas, equipos, alimentación, climatización, redundancia y controles cuando sean pertinentes. |

- Usar cajas simples y agrupaciones con borde negro. Nombrar componentes por su función, no por marcas, salvo cuando el producto sea objeto de estudio.
- Distinguir flujo de datos, señales de control, dependencias y enlaces físicos. Etiquetar buses, interfaces, protocolos, puertos o medios cuando aporten precisión.
- Mostrar límites de hardware, sistema operativo, aplicación, red, nube o dominio de confianza cuando aclaren relaciones. No representar las capas lógicas como si siempre fueran servidores distintos.
- En virtualización y contenedores, no confundir imagen, instancia, volumen, sistema invitado e hipervisor. En RAID, indicar organización de bloques y paridad; usar etiquetas o tramas en lugar de colores adicionales.
- En esquemas de memoria, almacenamiento y buses, identificar tamaños, posiciones, direcciones o canales solo si se explican. No utilizar cajas de distinto tamaño para insinuar capacidades cuantitativas no calculadas.
- Para procesos, planificación y arquitectura de CPU, emplear cronogramas, diagramas de bloques y tablas según la información. Diferenciar ejecución secuencial, paralela, segmentada e interrupciones cuando sean materia del tema.
- En copias de seguridad, representar claramente origen, copia, destino, retención y restauración; no confundir el sentido de una copia con el de una recuperación.

### 8.13. Diagramas de redes y comunicaciones

Seleccionar y titular la vista: topología física, topología lógica, segmentación, encaminamiento, arquitectura de servicios, modelo de capas o flujo de tráfico. Una misma figura no debe intentar mostrar todas las vistas si pierde claridad.

| Elemento | Etiqueta mínima cuando sea relevante |
| --- | --- |
| Host o terminal | Función, identificador e interfaz. |
| Conmutador | Identificador, puertos o VLAN según la finalidad. |
| Router | Interfaces, redes conectadas y encaminamiento. |
| Punto de acceso | Red inalámbrica o segmento y enlace ascendente. |
| Cortafuegos | Zonas o interfaces y flujo filtrado. |
| Servidor | Servicio o función y protocolo de acceso. |
| Enlace | Medio, interfaz, sentido o capacidad si forma parte de la explicación. |
| Subred o segmento | Identificador y prefijo cuando corresponda. |
| Túnel VPN | Extremos, red subyacente y tráfico protegido. |

- Utilizar rectángulos o símbolos técnicos convencionales simples con etiquetas explícitas. Mantener la misma representación de los dispositivos a lo largo del bloque; evitar fotografías e iconos decorativos.
- Diferenciar enlaces cableados, inalámbricos, virtuales y túneles mediante etiquetas y estilos de línea definidos en una leyenda cuando haga falta.
- Dibujar los límites de LAN, WAN, VLAN, DMZ, red interna, nube y redes de usuarios mediante agrupaciones, sin asignar una dirección de host a una red completa.
- Representar enlaces bidireccionales mediante líneas sin dirección o mediante flechas de doble sentido según el significado. Si se describe un flujo concreto, indicar origen, destino, sentido y controles intermedios.
- No confundir switch de capa 2, router, punto de acceso, repetidor y cortafuegos. Un dispositivo multicapa debe etiquetarse según la función representada.
- Las topologías de bus, estrella, anillo, árbol y malla deben mostrar las conexiones que las definen. Distinguir topología física y lógica si no coinciden.
- En comunicaciones móviles e inalámbricas, distinguir terminales, acceso radio, estaciones, infraestructura central y enlaces de transporte según el alcance. No utilizar una línea sin identificar para representar indistintamente radio y cable.
- En modelos OSI y TCP/IP, alinear capas en columnas o bloques; identificar sus funciones, protocolos y unidades de datos. Las correspondencias aproximadas no deben dibujarse como equivalencias exactas.
- En encapsulación, representar el orden de incorporación y retirada de cabeceras y tráileres cuando proceda. Mantener la correspondencia entre capa, unidad de datos, dirección y dispositivo.
- Para temporización, señales y medios de transmisión, identificar ejes, unidades, niveles y escala; no dibujar amplitud, frecuencia, fase o duración como proporcionales sin base.

### 8.14. Diagramas de direccionamiento IP, subnetting y encaminamiento

Las direcciones pertenecen a interfaces, las redes se identifican por sus prefijos y las rutas describen destinos y siguientes saltos. Estas tres entidades no deben confundirse.

- Mantener una dirección IP, máscara, prefijo CIDR o dirección MAC como unidad indivisible. No introducir saltos entre octetos, alrededor de la barra de prefijo ni después de un número de enumeración.
- En topologías, escribir el prefijo junto al segmento y la dirección de host junto a su interfaz. Identificar la puerta de enlace dentro del segmento correspondiente y, si el diagrama lo requiere, sus demás interfaces.
- En árboles de subnetting, mostrar red de origen, subredes hijas, longitud de prefijo y bloques asignados. Las subredes hijas no deben solaparse ni exceder la red de origen. En VLSM, indicar los diferentes tamaños y su criterio de asignación.
- En tablas IPv4, indicar red/prefijo, máscara, rango de direcciones asignables, broadcast y capacidad cuando sean aplicables. Distinguir direcciones totales de direcciones de host utilizables.
- No aplicar indiscriminadamente la fórmula de hosts utilizables basada en restar dos direcciones. Tratar los prefijos /31 de enlaces punto a punto y /32 según su contexto.
- En IPv6, indicar prefijo, dirección, interfaz, ámbito y tipo de dirección cuando proceda. No incluir una columna de broadcast IPv6 ni restar dos direcciones por analogía con IPv4. No confundir multicast, unicast y anycast.
- En encaminamiento, mostrar destino, prefijo, siguiente salto, interfaz de salida y métrica solo cuando corresponda. Distinguir ruta conectada, ruta estática, ruta aprendida y ruta por defecto. La elección de una ruta debe seguir los criterios del escenario modelado.
- En NAT, distinguir direcciones y puertos antes y después de la traducción; identificar zona interna y externa. No confundir NAT con filtrado de tráfico.
- Utilizar rangos de documentación o direcciones privadas en ejemplos ficticios, sin datos de redes reales. Comprobar aritméticamente cada red, broadcast, rango, pertenencia y solapamiento antes de publicar.

**Ejemplo de división de una red IPv4 de documentación**

| Subred | Máscara | Hosts asignables | Broadcast | Capacidad de hosts |
| --- | --- | --- | --- | --- |
| `192.0.2.0/25` | `255.255.255.128` | `192.0.2.1–192.0.2.126` | `192.0.2.127` | 126 |
| `192.0.2.128/25` | `255.255.255.128` | `192.0.2.129–192.0.2.254` | `192.0.2.255` | 126 |

La red de origen es `192.0.2.0/24`. La tabla es un modelo de presentación; si los rangos no caben en A4, dividir la columna en primera y última dirección o distribuir los datos en tablas relacionadas sin partir una dirección.

### 8.15. Diagramas de seguridad, IDS, IPS y perímetro

- Identificar las zonas de confianza, el origen y destino del tráfico, el elemento de control y su posición relativa.
- Diferenciar IDS (detección de intrusiones) e IPS (prevención de intrusiones). Un IDS de red puede analizar una copia del tráfico; un IPS en línea puede intervenir en el flujo. No convertir estas disposiciones típicas en una regla universal sobre todas las implementaciones.
- Representar el tráfico principal con líneas continuas y la copia para monitorización o las alertas con líneas discontinuas, identificadas explícitamente. No usar una flecha discontinua sin indicar su función cuando pueda confundirse con un enlace.
- Diferenciar filtrado de paquetes, inspección, proxy, WAF, VPN, autenticación y correlación de eventos. No identificar un producto con todas estas funciones por defecto.
- En escenarios de DMZ, cortafuegos y VPN, mostrar interfaces y límites de red, servicios expuestos y flujos permitidos que formen parte del ejemplo. Evitar representar una arquitectura concreta como única solución válida.
- En diagramas criptográficos, distinguir texto original, resumen, claves, firma, cifrado, validación y resultado. No usar colores adicionales para distinguir claves o zonas: recurrir a nombres, formas y patrones.
- Utilizar escenarios ficticios centrados en el funcionamiento y la protección de sistemas. No incorporar configuraciones reales, credenciales ni detalles operativos ajenos al objetivo académico.

### 8.16. Diagramas de datos, memoria, formatos y cronogramas

Además de ER, EER y UML, utilizar esquemas especializados cuando sean necesarios:

| Recurso | Convención |
| --- | --- |
| Arrays, matrices y registros | Casillas alineadas con índices y valores; indicar el tamaño y el origen de índices. |
| Listas enlazadas, pilas y colas | Nodos y referencias; identificar cabeza, cima, frente o final. |
| Árboles y grafos | Identificar raíz, nodos, aristas, orientación y pesos si corresponden. |
| Mapas de memoria | Direcciones simbólicas o calculadas, límites, campos y unidades; no mezclar direcciones virtuales y físicas. |
| Formatos binarios y cabeceras | Campos en orden, desplazamientos y longitudes en bits u octetos; indicar si la escala no es proporcional. |
| Cronogramas | Eje temporal, unidad, eventos y estados; mantener el orden y las duraciones cuando sean cuantitativas. |
| Historial Git | Commits y relaciones de ascendencia; ramas y etiquetas como referencias identificadas. |
| Árbol de directorios | Jerarquía textual monoespaciada, nombres y sangrías coherentes. |

En formatos binarios, mantener juntos el nombre y longitud del campo cuando sea posible. En diagramas de memoria y estructuras de datos, indicar si una dirección o referencia es simbólica. No representar como valores reales los datos inventados para un ejemplo.

### 8.17. Selección del formato y validación específica

| Tipo de figura | Formato preferente, sujeto a compatibilidad |
| --- | --- |
| Flujo, jerarquía, arquitectura y red sencilla | Mermaid flowchart con configuración del apartado 7.2. |
| Clases | Mermaid classDiagram o PlantUML. |
| Secuencia | Mermaid sequenceDiagram o PlantUML. |
| Estados | Mermaid stateDiagram-v2 o PlantUML. |
| Casos de uso, actividades, componentes, paquetes, objetos y despliegue | PlantUML u otro formato editable que reproduzca la notación. |
| ER Chen y EER | PlantUML cuando soporte los símbolos requeridos, o SVG editable. |
| Pata de gallo | Mermaid erDiagram u otra herramienta compatible. |
| Topología compleja, cabeceras de paquetes, buses y señales | SVG editable o herramienta técnica adecuada. |

- No sustituir un diagrama especializado por uno genérico si se pierde la semántica. Si el visor no admite un formato, conservar su fuente editable y proporcionar una representación compatible y una descripción textual. Mantener rutas relativas.
- Las clases visuales, el tamaño y la tipografía del apartado 7 se adaptan a las opciones reales de cada lenguaje de diagramación. No inventar parámetros ni exigir clases de Mermaid en PlantUML o SVG.
- En los diagramas técnicos, distinguir viñetas de listas, signos de visibilidad UML, multiplicidades, direcciones IP, fórmulas y notaciones propias. Los signos técnicos no se sustituyen por puntos medios ni se separan de sus valores.
- Validar tanto el modelo como el código: conexiones, símbolos, cardinalidades, direcciones, interfaces, guardas, orden temporal y consistencia con los ejemplos.
- Comprobar el resultado a ancho útil A4 de 170 mm, incluidos título, leyenda, bordes y etiquetas; si no se puede renderizar, informar de la limitación. No considerar la mera validez sintáctica una prueba de legibilidad.
- Dividir diagramas grandes por vista, capa, subsistema o fase. Repetir los elementos de enlace estrictamente necesarios, conservando identificadores y relaciones entre figuras.

## 9. Fuentes y referencias internas

- El último apartado de cada Markdown de Apuntes es obligatorio y se denomina exactamente `## Fuentes normativas y oficiales`. No se exportan al PDF ni el encabezado ni las referencias de este apartado; deben conservarse en el Markdown para mantener la trazabilidad. Las referencias integradas en el contenido y los enlaces de los anexos explicativos se mantienen.
- Presentar cada fuente mediante un elemento `- [Denominación precisa](URL oficial).` Si se especifican artículos consultados, colocarlos tras el enlace, antes del punto final.
- Priorizar BOE, EUR-Lex, organismos públicos competentes y documentación oficial de estándares y tecnologías. Enlazar la fuente primaria concreta, preferentemente el texto consolidado cuando proceda.
- No incluir documentos, PDF, enlaces de Drive o apuntes de academia aportados por el usuario en la bibliografía. Pueden utilizarse para detectar lagunas, pero las afirmaciones se contrastan con fuentes oficiales.
- **Prohibición absoluta de fechas editoriales en los apuntes:** no incluir fechas de creación, elaboración, redacción, preparación, generación, modificación, última actualización, revisión, edición, verificación, comprobación o consulta de fuentes. No incluirlas en títulos, introducciones, notas, tablas, bibliografía, pies, cabeceras, metadatos Markdown/YAML ni comentarios HTML. Tampoco fórmulas como «Actualizado a…», «Información vigente a…», «Revisado el…», «Fecha de consulta…» o «Apuntes elaborados el…» cuando describan la elaboración del material. La trazabilidad se conserva exclusivamente fuera de los apuntes (por ejemplo, historial Git). Las fechas históricas, normativas, de lanzamiento o publicación de tecnologías, plazos y datos temporales que formen parte de la materia sí se conservan cuando son pertinentes y verificables.
- Eliminar referencias repetidas al mismo recurso sin perder enlaces relevantes. Mantener denominaciones y puntuación coherentes.
- Las referencias entre temas son relativas, por ejemplo `[tema 8](tema-08.md)` o `[tema 8, apartado 3](tema-08.md#3-notificaciones-electrónicas)`. Entre bloques, utilizar la ruta relativa correspondiente. Comprobar los destinos y anclas después de renumerar un encabezado.

## 10. Código fuente: presentación y exactitud

### 10.1. Regla general

El código de los apuntes tiene finalidad académica: mostrar sintaxis, comportamiento, estructura y relaciones de los lenguajes y herramientas del programa. No se convierte un tema en un manual completo de instalación ni en un proyecto de software. Los ejemplos deben ser pequeños, representativos, coherentes con la explicación y preferentemente reproducibles.

- Identificar el lenguaje y, cuando afecte a la sintaxis, la edición, versión, entorno, dialecto o implementación. No atribuir a todo un lenguaje una extensión propia de un compilador, biblioteca o proveedor.
- Escribir una introducción que indique qué construcciones aparecen, el código y, si aporta información, la salida esperada o una explicación del resultado. No repetir línea por línea lo que ya expresa el ejemplo.
- Utilizar bloques cercados con un identificador de lenguaje reconocido; no presentar código de varias líneas como prosa, HTML ejecutable en el documento, captura de pantalla ni imagen.
- Para expresiones cortas, palabras reservadas, métodos, atributos, nombres de archivos y rutas, utilizar código en línea. Mantener mayúsculas, minúsculas, puntos, paréntesis y símbolos exactos.
- Si el fragmento es parcial, identificarlo como tal; un ejemplo completo debe incluir las declaraciones, importaciones y dependencias imprescindibles. No utilizar puntos suspensivos dentro de código presentado como compilable.
- No inventar APIs, resultados, mensajes de error, opciones ni nombres de paquetes. No afirmar que un programa fue ejecutado, compilado o probado si no se hizo.
- Los nombres y datos pueden ser ejemplos ficticios, explícitamente identificados cuando sea necesario. Utilizar datos no personales, dominios de ejemplo y credenciales ficticias; nunca copiar secretos, tokens o información privada.
- No traducir palabras reservadas ni nombres de APIs. Los comentarios explicativos y el texto de salida pueden escribirse en español; conservar las cadenas literales si su valor es relevante.

### 10.2. Lenguajes de los bloques de código

| Contenido | Identificador Markdown |
| --- | --- |
| HTML, HTML semántico y fragmentos de marcado web | `html` |
| XML, XSD, XSLT, SOAP, configuración XML | `xml` |
| CSS | `css` |
| JavaScript y ejemplos ECMAScript | `javascript` |
| TypeScript | `typescript` |
| Java y Jakarta EE | `java` |
| C# y .NET | `csharp` |
| C y C++ | `c`, `cpp` |
| Python, PHP y otros lenguajes de script | `python`, `php` |
| SQL y extensiones procedimentales | `sql` |
| JSON y YAML | `json`, `yaml` |
| Shell POSIX y Bash | `sh`, `bash` |
| PowerShell y consola de Windows | `powershell`, `bat` |
| HTTP y mensajes de protocolos | `http` o `text` según el visor |
| Configuración, consola, salidas y pseudocódigo | `text` o el lenguaje real |
| Dockerfile | `dockerfile` |
| Diagramas Mermaid | `mermaid` |

Usar el identificador más específico disponible. Si un formato no cuenta con resaltado compatible, utilizar `text`. No etiquetar pseudocódigo como Java, C# o Python ni etiquetar una salida como si fuera código ejecutable.

### 10.3. Sangría, espacios y nombres

| Elemento | Convención |
| --- | --- |
| Indentación | Cuatro espacios por nivel en Java, C#, C, C++, Python, SQL y pseudocódigo; dos en HTML, XML, CSS, JavaScript, TypeScript, JSON y YAML. |
| Tabulaciones | No utilizarlas para indentar, salvo cuando el formato las exija (por ejemplo, recetas Makefile); explicar esa excepción. |
| Longitud | Objetivo de 80 caracteres por línea; dividir por límites sintácticos si el ancho de impresión no basta. |
| Operadores | Un espacio a cada lado de operadores binarios cuando el lenguaje lo permita. |
| Separadores | Un espacio después de comas; no insertar espacios en nombres, literales ni operadores compuestos. |
| Bloques | Separar unidades lógicas con una línea vacía, sin exceso de líneas en blanco. |
| Comentarios | Solo cuando aporten intención, precondiciones o explicación de una construcción no evidente. |
| Identificadores | Descriptivos y consistentes, adecuados a las convenciones del lenguaje. |

Usar las convenciones habituales de nomenclatura: `PascalCase` para clases Java y C#, `camelCase` para variables y métodos Java y JavaScript, `PascalCase` para miembros públicos C#, `snake_case` en Python y SQL cuando se definan nombres propios. Los identificadores oficiales de APIs, esquemas o especificaciones no se renombran. No imponer una convención que contradiga una sintaxis o el significado de un ejemplo.

### 10.4. Presentación visual del código

- Tipografía monoespaciada, preferentemente Consolas, Liberation Mono o monospace, tamaño de referencia 10 pt e interlineado 1,4–1,5.
- Fondo blanco o transparente, bordes negros finos cuando sea necesario, relleno de referencia 2,5 mm y separación de 8 pt del texto circundante.
- El resaltado sintáctico respeta la paleta general: palabras reservadas y elementos sintácticos destacados en azul tinta, código ordinario, literales y comentarios en negro. El rojo se reserva al título principal o a un encabezado de figura; no se incorpora una paleta multicolor de IDE.
- No depender exclusivamente del color para comunicar sintaxis: conservar comillas, símbolos, palabras reservadas y comentarios.
- No añadir números de línea decorativos ni copiar los números de un editor. Si se necesitan referencias a líneas concretas, utilizar numeración exterior al código o explicar el fragmento por su identificador; nunca alterar el código copiable.
- Evitar desbordamientos horizontales y recortes. Reorganizar líneas en puntos sintácticamente válidos, sin romper una palabra reservada, URL, cadena, expresión regular, operador o escape. En formatos sensibles a espacios y saltos de línea, conservar la sintaxis exacta y dividir el ejemplo por unidades lógicas, no insertar saltos arbitrarios.
- Conservar un bloque breve en una página siempre que sea posible. Si un listado es largo, dividirlo por clases, funciones, archivos o fragmentos funcionales con títulos descriptivos; no cortarlo a mitad de una expresión.
- No utilizar HTML en línea para colorear el código fuente ni escribir `<br/>` dentro de él con finalidad de maquetación.

### 10.5. Entrada, salida y comprobación

Las entradas y salidas se presentan en bloques independientes del código. Identificar cada una mediante un título breve, como **Entrada de ejemplo** y **Salida esperada**. Distinguir resultados deterministas de los que dependen del entorno, del tiempo, de la concurrencia o del estado de una base de datos. No inventar capturas ni registros de ejecución.

Si un ejemplo tiene un error intencionado, titularlo **Ejemplo incorrecto** y explicar la causa y la corrección. No mezclarlo con el ejemplo válido sin indicar la diferencia. Cuando sea posible, comprobar la sintaxis y ejecutar ejemplos seguros en un entorno aislado, sin alterar sistemas, recursos externos ni archivos reales.

## 11. Marcado, formatos de intercambio y desarrollo web

### 11.1. HTML

- Usar etiquetas y atributos en minúsculas, comillas dobles para valores y dos espacios de sangría. Conservar la sintaxis propia de HTML; no tratarlo como XML.
- En documentos completos, incluir `<!DOCTYPE html>`, idioma, codificación, título y estructura `html`, `head` y `body`. Identificar como fragmento una selección que no necesite todo el documento.
- Mostrar la estructura semántica mediante elementos adecuados: encabezados, secciones, navegación, contenido principal, tablas y formularios. No abusar de `div` o `span` si existe un elemento semántico apropiado.
- Mantener la jerarquía de encabezados, asociar etiquetas con campos, usar texto alternativo pertinente en imágenes y distinguir un enlace de un botón. La accesibilidad forma parte de los ejemplos, incluso si se explica otra materia.
- Escribir entidades y caracteres correctamente. No confundir elementos vacíos de HTML con elementos XML autocerrados.
- Si se explica HTML, incluir la etiqueta literalmente dentro de un bloque cercado o código en línea; no introducir etiquetas de ejemplo como HTML activo en los apuntes.

**Ejemplo de formulario HTML**

```html
<form action="/buscar" method="get">
  <label for="consulta">Consulta</label>
  <input id="consulta" name="q" type="search" required>
  <button type="submit">Buscar</button>
</form>
```

El ejemplo muestra un fragmento de formulario. No presupone que exista un servidor en la ruta indicada.

### 11.2. XML, XSD, DTD, XPath, XSLT y SOAP

- Respetar mayúsculas y minúsculas, anidación, cierre de elementos, un único elemento raíz en documentos completos y comillas en atributos.
- Usar dos espacios por nivel. Si el contenido mixto es significativo, no cambiar espacios o saltos sin analizar su efecto.
- Distinguir documento bien formado de documento válido. En ejemplos de validación, indicar el esquema o DTD utilizado y hacer coincidir nombres, tipos y espacios de nombres.
- Introducir prefijos y URI de espacios de nombres antes de utilizarlos. No inventar esquemas oficiales ni confundir el identificador de un espacio de nombres con un recurso que necesariamente deba descargarse.
- Escapar caracteres reservados con las entidades pertinentes; utilizar CDATA solo cuando su finalidad se explique. No confundir las reglas XML, HTML y JSON.
- Para XPath y XSLT, indicar la versión cuando cambien operadores, funciones o resultados. Mantener coherencia entre el XML de entrada, la expresión o transformación y su resultado.
- En SOAP, distinguir sobre, cabecera y cuerpo, así como versión y espacio de nombres. No confundir SOAP con WSDL, REST o HTTP.

**Documento XML de ejemplo**

```xml
<?xml version="1.0" encoding="UTF-8"?>
<catalogo>
  <libro id="L01">
    <titulo>Redes</titulo>
    <precio moneda="EUR">20.00</precio>
  </libro>
</catalogo>
```

La expresión XPath `/catalogo/libro/titulo` selecciona los elementos `titulo` de los libros del catálogo.

### 11.3. CSS y diseño adaptable

- Usar dos espacios de sangría, una declaración por línea, llaves claras y punto y coma al final de cada declaración. Utilizar selectores descriptivos y evitar reglas duplicadas.
- Distinguir selector, declaración, propiedad, valor, especificidad, cascada, herencia y modelo de caja.
- Mantener unidades correctas y expresar las condiciones de diseño adaptable mediante los mecanismos correspondientes; no mezclar ejemplos de CSS con estilos editoriales de los apuntes.
- La paleta obligatoria regula cómo se imprime el código y los diagramas de los apuntes. Si un ejemplo académico necesita estudiar un valor de color diferente, un gradiente o la propiedad `box-shadow`, conservar la sintaxis como texto de código; no usar ese valor como decoración real de la publicación.
- En ejemplos de maquetación, señalar el HTML al que se aplica el CSS cuando sea necesario. Preferir tamaños relativos y comportamientos flexibles donde corresponda.

```css
.contenedor {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}

@media (max-width: 40rem) {
  .contenedor {
    grid-template-columns: 1fr;
  }
}
```

### 11.4. JavaScript y TypeScript

- Usar dos espacios, llaves en bloques y punto y coma en sentencias de ejemplo. Mantener un criterio de comillas coherente. Emplear `const` cuando no se reasigne y `let` cuando proceda; mostrar `var` al explicar sus características.
- Diferenciar ECMAScript del entorno de ejecución, el DOM, las APIs web, Node.js y las bibliotecas. Identificar el entorno si el código depende de él.
- Mostrar conversiones, igualdad, ámbito, funciones, objetos, arrays, eventos, promesas y excepciones con ejemplos pequeños y resultados explícitos cuando aclaren la materia.
- No introducir TypeScript como sintaxis válida de JavaScript. Identificar tipos, interfaces, genéricos y la transformación a JavaScript en su contexto.
- Separar código síncrono y asíncrono cuando se comparen; indicar el orden de ejecución si es relevante y no garantizar un orden dependiente de factores externos.
- No utilizar código que dependa de credenciales reales, acceso a internet o servicios privados. Usar datos locales o ejemplos simulados y distinguir una simulación de una petición ejecutada.

```javascript
const notas = [4, 7, 9];

const aprobadas = notas.filter(nota => nota >= 5);
console.log(aprobadas);
```

**Salida esperada**

```text
[7, 9]
```

```typescript
interface Usuario {
  id: number;
  nombre: string;
}

function saludar(usuario: Usuario): string {
  return `Hola, ${usuario.nombre}`;
}
```

### 11.5. JSON, YAML y otros formatos

- JSON: dos espacios por nivel, claves y cadenas entre comillas dobles, sin comentarios ni comas finales en JSON estricto. Diferenciar número, cadena, booleano, nulo, objeto y array.
- YAML: dos espacios por nivel, sin tabuladores en la indentación. Distinguir mapeos, secuencias, escalares, anclas y bloques literales cuando corresponda; entrecomillar valores que puedan interpretarse de forma ambigua.
- CSV: identificar delimitador, cabecera, codificación, comillas y escape. No presuponer que todos los ficheros usan coma ni que todos admiten el mismo dialecto.
- INI, TOML y otros formatos: utilizar su sintaxis real, no mezclarla con JSON o YAML.
- Los datos de los ejemplos relacionados deben coincidir; no presentar dos formatos con estructuras incompatibles como si fueran una conversión equivalente.

```json
{
  "id": 1,
  "nombre": "Redes",
  "activo": true,
  "etiquetas": ["TCP", "IP"]
}
```

```yaml
id: 1
nombre: Redes
activo: true
etiquetas:
  - TCP
  - IP
```

### 11.6. HTTP, API y servicios web

Representar peticiones y respuestas por separado, con línea inicial, cabeceras, línea vacía y cuerpo cuando proceda. Identificar método, recurso, código de estado, tipo de contenido y versión de protocolo. No presentar HTTP/2 o HTTP/3 como si su representación en la red fuera idéntica a la sintaxis textual de HTTP/1.1.

```http
GET /api/libros/1 HTTP/1.1
Host: example.org
Accept: application/json
```

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 8

{"id":1}
```

Distinguir la interfaz de un servicio, sus formatos, transporte, autenticación y comportamiento. En REST, describir recursos y semántica de operaciones; en SOAP, la estructura del mensaje y el contrato cuando proceda. En arquitectura cliente/servidor, indicar qué se ejecuta en cada lado. No identificar REST con JSON ni un servicio web con una única tecnología.

## 12. Programación y plataformas de desarrollo

### 12.1. Java

- Indentar cuatro espacios, colocar llaves de apertura en la misma línea y usar nombres de clases en PascalCase, métodos y variables en camelCase y constantes según la convención del lenguaje.
- En programas completos, incluir clase, método de entrada cuando corresponda e importaciones necesarias. El nombre del archivo debe ser coherente con la clase pública.
- Distinguir tipos primitivos y referencias, alcance y vida de las variables, parámetros, retorno, excepciones, arrays y colecciones.
- En ejemplos orientados a objetos, diferenciar clase e instancia, visibilidad, constructor, encapsulación, herencia, sobrecarga, sobrescritura y polimorfismo. Usar anotaciones válidas cuando sean pertinentes.
- Identificar la versión de Java cuando se utilicen características cuya disponibilidad dependa de ella. No confundir Java SE, JVM, JDK, bibliotecas y plataformas empresariales.

```java
public class Ejemplo {
    public static int sumar(int a, int b) {
        return a + b;
    }

    public static void main(String[] args) {
        System.out.println(sumar(2, 3));
    }
}
```

### 12.2. C# y .NET

- Indentar cuatro espacios y colocar las llaves de clases, métodos y bloques en líneas propias, conforme al estilo habitual de C#.
- Utilizar PascalCase para tipos y miembros públicos, camelCase para parámetros y variables locales. No confundir palabras reservadas y nombres de tipos propios de C# con Java.
- Distinguir tipos por valor y referencia, propiedades y campos, interfaces y clases, genéricos, delegados, eventos y excepciones.
- Identificar si el ejemplo usa un programa con método `Main` o instrucciones de nivel superior; no mezclar estilos sin explicar la versión o contexto.
- Distinguir .NET, .NET Framework, CLR, C#, ASP.NET y las bibliotecas que correspondan. No presentar como intercambiables las APIs de versiones incompatibles.

```csharp
using System;

public class Ejemplo
{
    public static int Sumar(int a, int b)
    {
        return a + b;
    }

    public static void Main()
    {
        Console.WriteLine(Sumar(2, 3));
    }
}
```

Los dos ejemplos anteriores tienen la misma finalidad: ilustrar parámetros, método estático, retorno y llamada. Su salida esperada es `5`.

### 12.3. C, C++ y Python

En C, indicar tipos, dimensiones de arrays, punteros y gestión de memoria cuando afecten al ejemplo. Evitar accesos fuera de límites, lecturas de variables no inicializadas y comportamiento indefinido. En C++, diferenciar el lenguaje de C, mostrar las cabeceras necesarias y explicar la gestión de recursos y las referencias según el nivel de la materia.

En Python, la sangría forma parte de la sintaxis: utilizar cuatro espacios, nombres descriptivos y bloques reales. No añadir llaves o terminadores procedentes de otros lenguajes. Identificar la versión cuando se utilice sintaxis específica. En ejemplos de scripting, distinguir operaciones de entrada y salida de efectos externos.

```c
#include <stdio.h>

int main(void) {
    int valores[] = {2, 3, 5};
    printf("%d\n", valores[0]);
    return 0;
}
```

```cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<int> valores{2, 3, 5};
    std::cout << valores.at(0) << '\n';
    return 0;
}
```

```python
def sumar(a, b):
    return a + b


print(sumar(2, 3))
```

No añadir un ejemplo equivalente en todos los lenguajes si no contribuye al objetivo del apartado. Las comparaciones se hacen con el mismo problema y los mismos datos.

### 12.4. Otros lenguajes de script

PHP, Ruby, VB.NET u otros lenguajes se presentan con su sintaxis y convenciones propias, solo cuando guarden relación con el programa. En PHP, diferenciar el código ejecutado en el servidor del HTML que recibe el navegador; indicar si el fragmento incluye las etiquetas de apertura necesarias. No mezclar ejemplos de servidor y cliente en un único bloque sin distinguir su responsabilidad.

### 12.5. Jakarta EE, .NET y arquitecturas por capas

- Identificar plataforma, componentes, responsabilidad de cada capa y relación entre contratos, implementaciones y configuración.
- Diferenciar las denominaciones históricas Java EE y Jakarta EE; especificar el espacio de nombres `javax.*` o `jakarta.*` según la versión del ejemplo. No mezclarlos como si fueran equivalentes en cualquier entorno.
- Para persistencia, distinguir modelo de objetos, mapeo, entidad, repositorio, contexto y transacción según la tecnología. No confundir ORM con el motor de base de datos.
- Para seguridad, distinguir autenticación, autorización, validación, gestión de sesión y protección del transporte.
- Identificar dependencias y entorno si el ejemplo usa anotaciones, paquetes, contenedores o bibliotecas no disponibles en el lenguaje base.
- Utilizar diagramas de capas o secuencia para mostrar la interacción entre presentación, lógica de negocio, acceso a datos y servicios externos. No dibujar una capa lógica como si necesariamente correspondiera a un servidor físico.

## 13. Algoritmos, tipos abstractos y estructuras de datos

### 13.1. Pseudocódigo

Usar bloques `text` con cuatro espacios de sangría. Mantener un único convenio para cada algoritmo: asignación mediante `←`, comparaciones explícitas, bloques `SI ... FIN SI`, `PARA ... FIN PARA`, `MIENTRAS ... FIN MIENTRAS`, y `DEVOLVER` para el resultado. No simular que es un lenguaje ejecutable. Indicar entradas, salidas, precondiciones y rango de índices cuando sean relevantes.

```text
FUNCIÓN buscar(vector, objetivo)
    PARA i DESDE 0 HASTA longitud(vector) - 1
        SI vector[i] = objetivo
            DEVOLVER i
        FIN SI
    FIN PARA
    DEVOLVER -1
FIN FUNCIÓN
```

El ejemplo utiliza índices desde cero y devuelve `-1` si el elemento no está presente. Las condiciones límite y el caso de colección vacía deben ser coherentes con el algoritmo mostrado.

### 13.2. Representación de estructuras

- Arrays y matrices: mostrar índice, dimensión, posición y contenido sin confundir índices y valores.
- Listas enlazadas: identificar nodos, referencias, cabeza y fin; mostrar flechas dirigidas cuando representen enlaces.
- Pilas y colas: marcar explícitamente cima, frente y final; distinguir LIFO y FIFO y representar operaciones de entrada y extracción.
- Árboles: raíz, ramas y hojas; indicar orden de recorrido, claves y propiedades del árbol cuando corresponda.
- Grafos: vértices, aristas, dirección y pesos cuando existan. No usar una flecha para una arista no dirigida.
- Tablas hash: distinguir función hash, índice, colisiones y estrategia de resolución. No presentar distribución uniforme como garantía absoluta.
- Ficheros: identificar registros, campos, claves, organización, acceso y posición; separar estructura lógica y soporte físico.

En esquemas de memoria, indicar direcciones o referencias simbólicas sin presentar direcciones inventadas como resultados reales. Mantener la numeración junto al elemento y utilizar una leyenda si aparecen abreviaturas.

### 13.3. Complejidad y trazas

Expresar complejidad con notación coherente (`O(1)`, `O(log n)`, `O(n)`, `O(n log n)`, `O(n²)`). Indicar qué representa `n`, qué operación se mide y si se trata de tiempo o espacio, caso peor, medio o mejor cuando proceda. No confundir cota asintótica con duración medida.

Para algoritmos de ordenación, búsqueda o recursividad, utilizar trazas pequeñas en tablas: paso, estado, operación y resultado. No repetir todas las iteraciones si una selección explicada basta. Mostrar casos base, condiciones de terminación y cambios de estado.

## 14. Bases de datos, modelos y SQL

### 14.1. Del modelo conceptual al físico

Distinguir claramente los niveles conceptual, lógico y físico. Las entidades y relaciones se representan con la notación elegida en el apartado 8; el esquema relacional se expresa mediante relaciones, atributos, claves y restricciones. Los índices, particiones y organización de almacenamiento pertenecen al nivel físico cuando corresponda.

| Relación | Atributos | Clave primaria | Clave foránea |
| --- | --- | --- | --- |
| Departamento | id, nombre | id | — |
| Empleado | id, nombre, departamento_id | id | departamento_id → Departamento.id |

Utilizar nombres consistentes entre diagramas, tablas, dependencias funcionales, enunciados y consultas. Identificar PK, FK, claves candidatas, claves compuestas y nulabilidad según el ejemplo; no inferir restricciones que no estén definidas.

### 14.2. Normalización y álgebra relacional

- Expresar dependencias funcionales con `X → Y`; identificar determinantes, atributos dependientes y claves.
- Distinguir dependencias parciales, transitivas y multivaluadas cuando corresponda; explicar qué condición satisface cada forma normal.
- Mostrar una tabla inicial pequeña y las relaciones resultantes; mantener atributos y claves coherentes. No asegurar pérdida nula o preservación de dependencias sin justificarlo.
- En álgebra relacional, distinguir selección, proyección, producto, unión, diferencia y reunión; definir símbolos y condiciones. No confundir selección relacional con la cláusula SQL `SELECT`.

### 14.3. Convenciones SQL

- Palabras reservadas SQL en mayúsculas, identificadores de ejemplo en minúsculas y snake_case. Respetar la sensibilidad a mayúsculas y las reglas de delimitación del motor.
- Indentar cuatro espacios; separar cláusulas principales en líneas distintas; colocar condiciones largas en líneas coherentes. Cerrar las sentencias con punto y coma cuando proceda.
- Cadenas entre comillas simples; distinguir identificadores delimitados de literales. No usar comillas tipográficas.
- Especificar SQL estándar o el dialecto concreto (PostgreSQL, MySQL, SQL Server, Oracle u otro) si la sintaxis depende del motor.
- Separar definición de estructuras, manipulación, consulta, control de acceso y transacciones según la materia; mantener ejemplos reproducibles con datos ficticios.
- En consultas con agrupación, distinguir `WHERE` y `HAVING`; en reuniones, indicar la condición y el efecto sobre filas sin correspondencia; en comparaciones con `NULL`, usar las operaciones apropiadas.
- Mostrar una salida tabular pequeña cuando aclare la consulta. Si se garantiza orden, incluir `ORDER BY`. No afirmar un orden implícito.
- Evitar concatenación de entradas externas en SQL; para aplicaciones, mostrar parámetros mediante la sintaxis real de la API usada. Las consultas destructivas se explican en contexto de práctica, no contra datos reales.

```sql
SELECT departamento_id, COUNT(*) AS total
FROM empleado
WHERE departamento_id IS NOT NULL
GROUP BY departamento_id
HAVING COUNT(*) >= 2
ORDER BY departamento_id;
```

La tabla de datos utilizada debe contener filas suficientes para que las condiciones y la agrupación tengan significado. Si no se ha definido, el ejemplo es un fragmento ilustrativo, no una ejecución verificada.

### 14.4. Procedimientos, funciones, eventos y disparadores

Identificar el dialecto y el motor. Mostrar nombre, parámetros, cuerpo, condición de activación y resultado cuando proceda. Distinguir procedimientos almacenados, funciones, disparadores y eventos programados; no combinar sintaxis de distintos motores en un mismo ejemplo.

Para transacciones, señalar inicio, operaciones, confirmación y reversión; distinguir ACID, aislamiento, bloqueo y problemas de concurrencia. En una traza de concurrencia, identificar las sesiones y su orden temporal. No atribuir a todos los motores el mismo nivel de aislamiento predeterminado.

### 14.5. NoSQL y administración de bases de datos

Distinguir modelos documental, clave-valor, columnas anchas y grafos según la materia. Identificar el producto al mostrar su sintaxis; JSON como formato de datos no equivale por sí solo a una consulta documental. En ejemplos de backup, restauración, replicación e índices, señalar el alcance, los requisitos y el efecto operativo sin usar recursos reales.

## 15. Sistemas operativos, terminales y configuración

### 15.1. Comandos y consolas

- Identificar sistema operativo, shell y, cuando sea relevante, distribución, permisos y versión. No mezclar sintaxis POSIX, Bash, CMD y PowerShell.
- Distinguir comando, opciones, argumentos, entrada/salida y código de retorno. Los símbolos de prompt (`$`, `#`, `PS>`) se omiten del bloque copiable; si se muestran en una transcripción, explicitar que no forman parte del comando.
- No anteponer privilegios elevados por rutina. Explicar los requisitos de autorización y el efecto de comandos administrativos.
- Usar rutas ficticias o de práctica, nombres coherentes y valores seguros. No introducir operaciones destructivas, cambios de permisos globales o desactivación de protecciones como ejemplos de uso habitual. Si una operación potencialmente destructiva es parte del temario, explicar su alcance y practicar únicamente sobre un entorno aislado.
- Distinguir salida esperada, salida ilustrativa y salida real obtenida. No inventar capturas de consola.

**Comando Bash**

```bash
ls -l ./apuntes
```

**Comando PowerShell**

```powershell
Get-ChildItem -Path .\apuntes
```

Ambos ejemplos ilustran el listado de una carpeta local; no garantizan que exista en un entorno distinto.

### 15.2. Archivos, procesos y permisos

- Mantener rutas exactas según el sistema; identificar rutas absolutas y relativas, separadores y variables de entorno.
- Representar árboles de directorios con caracteres de árbol en bloques `text`; no utilizar espacios para simular columnas fuera de bloques monoespaciados.
- En permisos, mostrar sujeto, objeto, permiso, modo simbólico o numérico y efecto. Distinguir permisos de archivo, ACL, propietarios, grupos y permisos efectivos.
- Para procesos, hilos, servicios y planificación, usar tablas o líneas temporales pequeñas con estados y cambios; no confundir procesos lógicos con núcleos físicos.
- Para memoria virtual, indicar página, marco, dirección lógica y física; distinguir desplazamiento, tabla y mecanismos de traducción.
- En sistemas de archivos y almacenamiento, distinguir volumen lógico, partición, sistema de archivos, dispositivo y soporte físico. No atribuir límites universales a una implementación concreta.

### 15.3. Configuraciones, servicios y contenedores

Nombrar el formato y el archivo al que corresponde cada fragmento (por ejemplo, Dockerfile, YAML de despliegue o configuración de servicio). Mantener sangrías, variables y dependencias consistentes. Distinguir configuración declarativa, comando de administración y salida de estado.

```dockerfile
FROM nginx:alpine
COPY index.html /usr/share/nginx/html/index.html
```

El fragmento presupone un archivo `index.html` en el contexto de construcción y una imagen disponible. Una etiqueta móvil como `alpine` no identifica una versión inmutable; en un ejemplo reproducible debe fijarse una versión o digest comprobado, sin inventarlo.

Para virtualización, diferenciar hipervisor, máquina virtual, sistema invitado, contenedor, imagen, volumen y red. Para microservicios, indicar límites, comunicación, dependencia y almacenamiento; no confundir unidad de despliegue con proceso o servidor físico.

### 15.4. Almacenamiento, copias y recuperación

Utilizar diagramas de bloques para discos, RAID, cabinas, almacenamiento lógico y conectividad. Indicar datos, paridad, redundancia y capacidad útil según la configuración. Diferenciar redundancia, replicación, instantánea, copia de seguridad y recuperación; ninguna se presenta como sustitución automática de las restantes.

En planes de backup, representar origen, copia, destino, frecuencia, retención, verificación y restauración. Distinguir RPO (pérdida admisible) y RTO (tiempo objetivo de recuperación). Los ejemplos de capacidad y tiempos deben indicar supuestos, unidad y cálculo.

## 16. Redes, comunicaciones y seguridad

### 16.1. Diagramas de red y arquitectura

- Identificar nodos por su función: host, conmutador, router, cortafuegos, punto de acceso, servidor o servicio. Utilizar símbolos simples o normalizados, con nombres claros; no recurrir a iconos decorativos.
- Etiquetar interfaces, segmentos, VLAN, subredes, protocolos y dirección de flujo cuando sean relevantes. No confundir vínculo físico, enlace lógico y sesión de aplicación.
- Distinguir topología física y lógica, dominio de difusión, encaminamiento, segmentación y límites de confianza. Usar agrupaciones con bordes finos negros cuando aclaren zonas.
- Mostrar conexiones bidireccionales mediante líneas o flechas con significado explícito. En un flujo, señalar origen, destino y dirección; evitar cruces.
- Utilizar direcciones de documentación o redes privadas en escenarios ficticios. No usar configuraciones de redes reales ni datos de usuarios.
- En mapas de protocolos, indicar capa, función y unidades de datos; distinguir OSI de TCP/IP y sus correspondencias aproximadas, sin imponer equivalencias exactas donde no existan.

### 16.2. Mensajes y formatos de protocolos

Representar tramas, paquetes, segmentos y cabeceras con tablas o diagramas de campos. Identificar orden, longitud en bits u octetos, campos opcionales y unidades; las anchuras gráficas solo son proporcionales si se han calculado. Si la escala no es proporcional, indicarlo.

En secuencias de establecimiento, transferencia y cierre, distinguir actor, mensaje, orden, confirmación, respuesta y condición. Los números de secuencia o tiempos pueden ser simbólicos si se explica; no presentarlos como capturas reales.

| Campo ilustrativo | Longitud | Función |
| --- | --- | --- |
| Dirección de origen IPv4 | 32 bits | Identificar la dirección de origen del paquete. |
| Dirección de destino IPv4 | 32 bits | Identificar la dirección de destino. |

La tabla representa campos seleccionados, no una cabecera IPv4 completa. El esquema de una cabecera completa debe incluir todos los campos correspondientes y conservar su orden.

### 16.3. Direccionamiento y cálculos de red

Escribir direcciones IP, máscaras, prefijos y direcciones MAC como código en línea. Distinguir IPv4 e IPv6, longitud de prefijo, máscara, identificador de red y rango asignable según el caso. Indicar las excepciones de redes especiales cuando sean pertinentes, sin aplicar mecánicamente una fórmula a todos los prefijos.

Mostrar el planteamiento y el resultado, con supuestos explícitos. Cuando se utilicen puertos, protocolos o versiones que dependen de una asignación o especificación, comprobar la documentación correspondiente. Los puertos habituales no se presentan como una restricción absoluta si son configurables.

### 16.4. Seguridad, criptografía y control de acceso

- Distinguir activo, amenaza, vulnerabilidad, riesgo, impacto, medida y control.
- En diagramas criptográficos, identificar mensaje, clave pública y privada, resumen, firma, cifrado y verificación. No representar una firma como simple cifrado con la clave privada ni confundir integridad, confidencialidad y autenticación.
- En TLS, VPN, acceso remoto y redes perimetrales, mostrar actores, límites de confianza y tráfico protegido. No afirmar que un protocolo o algoritmo es seguro en cualquier configuración.
- Mantener las explicaciones de vulnerabilidades, amenazas y ataques en un contexto académico, de prevención, detección y defensa. Evitar instrucciones operativas que faciliten daños a sistemas reales. Los escenarios prácticos se limitan a entornos de laboratorio autorizados y datos sintéticos.
- En seguridad web, diferenciar validación de entrada, codificación de salida, consultas parametrizadas, autenticación, autorización y gestión de sesiones; no sustituir estas medidas por una única técnica universal.
- Para protección del puesto de usuario y administración, explicar alcance y consecuencias de las medidas; no introducir contraseñas, claves reales ni comandos de desactivación de seguridad como configuraciones recomendadas.

## 17. Fórmulas, representación de datos y magnitudes

### 17.1. Notación matemática

Usar código en línea para expresiones cortas de programación y notación matemática para fórmulas. Las fórmulas sencillas deben ser legibles también como texto; para fórmulas complejas puede utilizarse LaTeX compatible con el renderizador, con delimitadores Markdown admitidos. No confundir operadores matemáticos con operadores de un lenguaje.

Definir cada símbolo y unidad inmediatamente antes o después de la expresión. Especificar condiciones de aplicación, aproximaciones y redondeo. Separar fórmula, sustitución y resultado si el cálculo lo requiere. No añadir fórmulas sin explicación ni inventar datos numéricos.

### 17.2. Bases numéricas y codificación

- Identificar base de representación mediante subíndice o texto inequívoco. No confundir una secuencia binaria con su valor decimal.
- Utilizar código monoespaciado para secuencias de bits, hexadecimal, máscaras y bytes. Agrupar bits para facilitar lectura cuando no cambie el significado.
- En ejemplos de complemento a dos, signo y magnitud, coma flotante o codificación de caracteres, indicar longitud, formato, orden de bits o bytes y supuestos.
- Diferenciar carácter, punto de código, unidad de código, byte y codificación. No confundir el tamaño de un carácter visible con una cantidad fija de bytes en todos los formatos.
- Mantener alineadas las columnas en tablas de conversión y señalar qué valores son representables o qué casos provocan desbordamiento.

### 17.3. Unidades y cálculos

| Magnitud | Convención |
| --- | --- |
| Capacidad | B, kB, MB, GB y KiB, MiB, GiB según base decimal o binaria. |
| Velocidad de transmisión | bit/s, kbit/s, Mbit/s, Gbit/s; distinguir de B/s. |
| Tiempo | s, ms, µs, ns según escala. |
| Frecuencia | Hz, kHz, MHz, GHz. |
| Tamaño físico | mm, cm, m cuando corresponda. |

Mantener un espacio entre número y símbolo de unidad, salvo excepciones ortográficas convencionales. No mezclar prefijos decimales y binarios ni bits y bytes. En texto español usar coma decimal para magnitudes; en código y formatos que requieran punto decimal, preservar la sintaxis.

Ejemplo: una transferencia ideal de 80 Mbit a 20 Mbit/s requiere 4 s, sin contar cabeceras, latencia u otras pérdidas. El cálculo debe mostrar el supuesto de velocidad constante; no presentarlo como duración medida.

### 17.4. Gráficos y tablas de datos

Los gráficos cuantitativos se utilizan cuando revelan una tendencia, comparación o distribución que una tabla no muestra con igual claridad. Indicar título, magnitud, unidades, escala, leyenda y origen de los datos. Diferenciar datos reales, simulados e ilustrativos.

Aplicar solo los tres colores de contenido: distinguir series con trazos continuos/discontinuos, marcadores, tramas, etiquetas y formas. Evitar gráficos tridimensionales, ejes engañosos y escalas truncadas sin indicación. No utilizar gráficos circulares para magnitudes que no forman un total interpretable.

## 18. Desarrollo colaborativo, repositorios, pruebas y documentación

### 18.1. Repositorios y control de versiones

- Utilizar comandos Git reales y bloques `bash` o `text` según el caso. Explicar el estado previo, el efecto en el árbol de trabajo, índice o historial y las condiciones de uso.
- Diferenciar repositorio local y remoto, área de preparación, commit, rama, etiqueta, merge y rebase. No confundir guardar un archivo con registrar un commit ni registrar un commit con publicarlo.
- Usar diagramas de historial con nodos para commits y líneas para relaciones de ascendencia. Identificar ramas como referencias móviles y etiquetas según su naturaleza. No presentar ramas como carpetas físicas.
- En ejemplos de colaboración, identificar clonación, cambios, revisión, integración y resolución de conflictos. No mezclar comandos propios de una plataforma con operaciones universales de Git.
- No mostrar tokens, contraseñas, claves SSH ni URL privadas. Los identificadores de commit ficticios se señalan como ilustrativos.

```bash
git status
git add ejemplo.md
git diff --cached
git commit -m "Añadir ejemplo"
```

El ejemplo presupone un repositorio de práctica con el archivo indicado. No implica que se hayan ejecutado los comandos.

### 18.2. Metodologías, diseño y pruebas

Distinguir modelo de ciclo de vida, metodología, marco de trabajo, técnica y herramienta. Representar fases, iteraciones y entregables mediante diagramas de flujo o tablas comparativas sin inventar duraciones universales.

- Pruebas: separar nivel, objetivo, técnica, datos, resultado esperado y criterio de aceptación. Identificar pruebas unitarias, integración, sistema y aceptación según corresponda; no confundir niveles con técnicas de caja negra o blanca.
- En tablas de casos de prueba, utilizar entradas concretas y resultados verificables, incluyendo casos límite y errores cuando aporten comprensión.
- En un ejemplo automatizado, indicar lenguaje y biblioteca de pruebas, dependencia y unidad probada. No mostrar una prueba que reproduzca exactamente la implementación sin verificar comportamiento.
- Para generación de código y documentación, distinguir código fuente, artefactos generados, especificaciones, comentarios y documentación pública. No rellenar el código con comentarios obvios.
- Para integración y despliegue continuos, representar etapas y condiciones de paso; distinguir construir, comprobar, empaquetar, publicar y desplegar.

| Caso | Entrada | Resultado esperado |
| --- | --- | --- |
| Suma ordinaria | 2, 3 | 5 |
| Valor neutro | 0, 3 | 3 |
| Valores negativos | -2, -3 | -5 |

### 18.3. Accesibilidad, usabilidad y diseño universal

Los apuntes y sus ejemplos deben respetar la legibilidad y el acceso al contenido: estructura semántica, contraste suficiente, orden de lectura, alternativas textuales para figuras, tablas con cabeceras y ausencia de información transmitida solo mediante color.

Distinguir accesibilidad, usabilidad, diseño universal y adaptación. Si se describe una norma, criterio o nivel de conformidad, identificar su versión y ámbito y contrastar la fuente oficial. No atribuir a una comprobación automática una certificación completa de accesibilidad.

## 19. Control de calidad específico de los bloques técnicos

Además del control editorial general, comprobar en los temas que incluyan código o modelos técnicos:

- [ ] Cada ejemplo identifica lenguaje, formato, dialecto y entorno cuando son necesarios.
- [ ] La sintaxis se conserva; las sangrías, operadores, comillas, espacios y caracteres reservados son correctos.
- [ ] Las cercas Markdown incluyen el lenguaje y no dejan etiquetas HTML/XML activas accidentalmente.
- [ ] Los ejemplos completos son coherentes; los fragmentos parciales y los ejemplos incorrectos están identificados.
- [ ] Código, entradas, salidas, explicaciones, tablas y diagramas usan los mismos nombres, datos y supuestos.
- [ ] Los resultados esperados son correctos; se distingue una comprobación estática de una ejecución real.
- [ ] Las versiones, estándares, APIs y comandos están contextualizados; no se confunden tecnologías o dialectos.
- [ ] Los bloques de código y las fórmulas son legibles en A4, sin saltos que alteren la sintaxis.
- [ ] Los diagramas respetan sus notaciones, cardinalidades, límites, direcciones y semántica; se ha aplicado la sección específica del apartado 8 según su tipo.
- [ ] En UML, los símbolos, multiplicidades, roles, relaciones, actores, límites y firmas corresponden al modelo.
- [ ] En sistemas y comunicaciones, se distinguen vistas lógicas y físicas, capas, interfaces, protocolos, segmentos y zonas.
- [ ] Los esquemas IP contienen prefijos, direcciones, máscaras, rangos, capacidad y broadcast solo cuando correspondan; los cálculos, pertenencias y solapamientos se han verificado.
- [ ] En diagramas de seguridad, se distinguen tráfico, copia de monitorización, alertas y controles en línea cuando aparecen.
- [ ] Las magnitudes, unidades, índices, cálculos y condiciones límite son coherentes.
- [ ] No aparecen datos privados, credenciales, instrucciones destructivas sin contexto ni referencias a sistemas reales no autorizados.
- [ ] Las comprobaciones realizadas y las limitaciones se comunican fuera de los apuntes, sin añadir fechas editoriales.

## 20. Control de calidad obligatorio

Antes de guardar o publicar cualquier tema, comprobar:

- [ ] Título y bloque coinciden literalmente con `skills/contenido.md`; no se ha modificado dicho archivo.
- [ ] Archivo y ruta correctos, UTF-8; en Apuntes, un único H1 y cabecera del bloque uniforme. En Tests y Supuestos, un JSON por tema o caso, con ID, título, preguntas, alternativas, clave y explicación; los encabezados de PDF se generan automáticamente.
- [ ] Apartados y subapartados numerados sin saltos, sin jerarquías artificiales ni secciones editoriales.
- [ ] Redacción académica, clara y precisa; siglas definidas, hechos y referencias normativas contrastados cuando corresponda.
- [ ] Sin duplicaciones innecesarias; se conservan las condiciones, excepciones, cifras y relaciones relevantes.
- [ ] Espaciado, sangrías, negritas, subrayados, listas y tablas conforme a esta guía.
- [ ] Diagramas necesarios, identificados por el contexto o por un título no redundante, con notación correcta, configuración común, clases y conexiones válidas.
- [ ] Las imágenes e infografías independientes cumplen el apartado 6.2: solo aportan información visual útil, sin ribetes, adornos, títulos duplicados ni iconos de ambientación; respetan la paleta, las rutas relativas, el texto alternativo y la legibilidad.
- [ ] Si el diagrama utiliza iconos o imágenes, los recursos están en `recursos/`, respetan la paleta, conservan sus etiquetas Mermaid y se ha comprobado la compatibilidad o aplicado una forma nativa alternativa.
- [ ] Las listas de los nodos tienen marcadores claros; ninguna numeración o viñeta queda aislada y las continuaciones se distinguen.
- [ ] Cada Markdown de Apuntes conserva el apartado final obligatorio de fuentes oficiales, que se omite del PDF; en Tests y Supuestos las referencias se integran en cada explicación JSON. Fuentes oficiales únicamente; sin materiales aportados por el usuario ni fechas editoriales de ningún tipo, incluidas fechas de creación, elaboración, actualización, revisión, verificación y consulta; enlaces relativos válidos.
- [ ] En temas técnicos, se ha aplicado también el control específico del apartado 19, incluidas la sintaxis y la coherencia de los ejemplos.
- [ ] Se ha comprobado el renderizado y la maquetación A4 si se entrega una versión visual o impresa; si no ha sido posible, se ha comunicado la limitación fuera del archivo.
- [ ] El cambio no altera archivos ajenos al alcance autorizado; se verifica el archivo guardado y se informa de las modificaciones.

Las especificaciones de esta guía son obligatorias para los agentes. Las medidas compartidas de maquetación deben implementarse en los módulos comunes; las específicas de cada volumen, en su generador, no mediante estilos aislados por tema. Cualquier cambio de criterio editorial requiere actualizar expresamente esta guía antes de aplicarlo de manera general; no inventar excepciones por tema.

## 21. Material complementario

### 21.1. Tests por tema

- Un archivo JSON en `apuntes/tests/bloque-NN-tema-NN.json` por tema: 34 Tests con un mínimo de 100 preguntas por tema; su número puede variar. `id` identifica el tema (por ejemplo `I.1`), `title` reproduce el título oficial y `questions` contiene las preguntas consecutivas. El generador construye los encabezados, la línea de bloque, el cuestionario, el solucionario y el anexo explicativo.
- Asignar cada pregunta al tema del programa que desarrolla el conocimiento necesario para resolverla. Si una tecnología aparece en varios temas, el enunciado debe evaluar la función que corresponde a su tema. Comparar los cuestionarios de temas relacionados y sustituir las preguntas que planteen la misma decisión con los mismos conocimientos.
- Preguntas consecutivas, cuatro alternativas `a)` a `d)` y una sola respuesta defendible. Combinar definiciones, comparaciones y aplicaciones breves. Reservar los ejercicios largos para los supuestos. Evitar pistas por longitud, preguntas que revelen otras respuestas y patrones mecánicos en las claves. Los distractores deben pertenecer al mismo ámbito conceptual, resultar plausibles y mantener una estructura gramatical comparable. No delatar la clave mediante tecnicismos exclusivos de la correcta, absolutos gratuitos, opciones caricaturescas o una precisión desproporcionada. Revisar la distribución de letras sin imponer una secuencia artificial ni cambiar la respuesta solo por equilibrar frecuencias.
- Tomar como referencia las formas de los cuestionarios oficiales TAI de ingreso libre, para la redacción de preguntas propias, sin imponer cuotas: alternar interrogaciones directas, enunciados que completan las opciones, selección razonada, comparaciones y situaciones breves con datos relevantes. Evitar tanto las cadenas de «¿Qué…?» como reemplazarlas sistemáticamente por un mismo «Indique…» o «Señale…».
- Incorporar las preguntas teóricas de los Exámenes del INAP, incluidas reservas, si son vigentes, inequívocas y encajan en el programa. No incorporar anuladas, obsoletas ni repeticiones. Conservar enunciado, alternativas y clave definitiva; se admite solo contextualizar un enunciado genérico o marcar sintaxis para la lectura. Cada pregunta oficial contiene `origin` con `exam`, `date`, `type` (pregunta o reserva) y `number`; el generador añade la cita al JSON oficial en la explicación. Si hay redundancia con una pregunta propia, conserva la oficial vigente y reformula o elimina la propia. No alterar los Exámenes históricos.
- Alternar preguntas afirmativas con negaciones y excepciones pertinentes. Hacer visible la palabra que cambia el sentido («NO», «INCORRECTA», «EXCEPTO»), evitar la doble negación y comprobar las cuatro opciones con la polaridad del enunciado.
- Añadir contexto solo si precisa la decisión o permite aplicar el concepto, no si anticipa la solución. Al reformular un enunciado, contrastarlo con sus cuatro alternativas y conservar el ámbito, las condiciones, la polaridad y la única respuesta válida. No convertir una afirmación correcta en una pregunta por la incorrecta sin volver a revisar todas las opciones.
- Precisar contexto, norma, versión, dialecto, datos iniciales o condiciones cuando puedan cambiar la respuesta. Verificar la clave contra los apuntes del proyecto y las referencias autorizadas, sin convertir el test en el límite del temario.
- Solucionario único generado a partir de `answer`, con número y letra, sin explicaciones ni marcas en el cuestionario del PDF. La tabla de cuatro pares de columnas admite celdas vacías al final de las columnas cuando el número de preguntas no es divisible por cuatro. No incluir secciones de fuentes, bibliografía, comentarios editoriales ni instrucciones introductorias repetidas. La comprobación de fuentes se hace antes de editar.

### 21.2. Supuestos prácticos de Desarrollo y Sistemas

- Mantener un banco ampliable numerado globalmente en `apuntes/practico/`, con un JSON `supuesto-NN.json` por caso: `id` numérico, `modality` (`desarrollo` o `sistemas`), `title`, `statement` con el enunciado y su diagrama y `questions` con las 20 preguntas. El número y el prefijo «Supuesto N.» se generan a partir de `id`. Los 15 casos originales son de Desarrollo y conservan sus IDs; los nuevos se numeran desde 16, sin reiniciar por modalidad. Cada modalidad se calibra con el supuesto oficial correspondiente.
- Desarrollo combina los bloques II y III; Sistemas combina II y IV. Las explicaciones enlazan exclusivamente a los apartados de los bloques de su modalidad y el caso cubre ambos. Para Sistemas, plantear un encargo verosímil de administración, mantenimiento, redes, virtualización, almacenamiento o seguridad de un organismo público. El título identifica el encargo de Sistemas; el diagrama puede ser de red, infraestructura, topología, almacenamiento o flujo operativo. Mantener el predominio del bloque IV y la aportación de Tecnología básica. Aplicar los mismos controles de estructura, preguntas, claves, explicaciones y legibilidad que a Desarrollo.
- La exportación separa los casos, claves y anexos por modalidad. Los PDF son independientes; si una modalidad sigue vacía, mostrar un aviso de ausencia de casos en vez de contenido ficticio. La app filtra por modalidad antes de elegir el caso.
- Cada caso tiene 20 preguntas: la pauta editorial para nuevos casos de Desarrollo es 2 de Tecnología básica (bloque II) ligadas al ejercicio y 18 de Desarrollo. Dentro de las de Desarrollo, incluir al menos 2 preguntas que evalúen explícitamente el conocimiento de nombres concretos de tecnologías, productos, frameworks, bibliotecas, SGBD o herramientas y sus funciones, características o ámbito de aplicación. Preferir preguntas en las que las cuatro alternativas sean nombres concretos (por ejemplo, Hibernate ORM, Dapper, Mockito, Angular, PostgreSQL, MongoDB, SQLite, Docker Compose, Sphinx, Maven o SonarQube), con una única elección defendible por las características planteadas. También se admite identificar una característica distintiva de una tecnología nombrada si se evalúa su identidad o propósito, no solo su sintaxis. No computan para el mínimo las preguntas sobre comandos, opciones de consola, etiquetas, métodos, fragmentos de código o conceptos genéricos, aunque mencionen una tecnología. Variar ecosistemas y familias entre casos, contextualizar su necesidad en el desarrollo o las pruebas del supuesto y evitar preguntas cuya respuesta esté revelada en el enunciado. La mayoría debe seguir evaluando programación, SQL, interpretación del modelo u otras tareas de desarrollo.
- En Desarrollo, el campo `title` comienza por «Desarrollo de una aplicación para» seguido de su finalidad funcional, no de una lista de tecnologías ni de una etiqueta de dificultad. El PDF antepone «Supuesto N.» automáticamente. Mantener el título sincronizado con el README.
- En Desarrollo, plantear un encargo verosímil de desarrollo para un organismo público: finalidad, usuarios u operaciones, entorno técnico y reglas o datos estrictamente necesarios para resolver las preguntas. Usar los bloques II y III, con predominio de Desarrollo. La distribución de dos preguntas de Tecnología básica es una decisión del proyecto, no una cuota fijada por el BOE. Tomar los supuestos reales como referencia de nivel y forma, sin copiarlos; se admiten casos originales y tecnologías relevantes del programa.
- Enunciado breve, autónomo y en texto. Un único diagrama principal útil para resolver preguntas: clases UML, entidad-relación, esquema relacional SQL, secuencia, proceso, arquitectura de aplicación o estructura de datos cuando corresponda. Seleccionar la notación por su utilidad para el caso, comprobar nombres, cardinalidades, relaciones y flujo frente al enunciado y las preguntas, sin revelar soluciones adicionales. Mantener estilo coherente entre casos; no añadir otros diagramas ni tablas al enunciado. Los fragmentos necesarios de código, datos o fórmulas pueden ir junto a la pregunta correspondiente.
- En los supuestos se permite SVG vectorial editable en `apuntes/practico/diagramas/` para controlar la composición y asegurar la legibilidad A4. Conservar todas las relaciones y símbolos relevantes. Las etiquetas impresas deben medir al menos 9 pt, preferentemente 10–12 pt; reducir márgenes y separaciones internas antes que el texto. El generador comprueba el cuerpo efectivo de las etiquetas y rechaza los diagramas que no alcanzan el mínimo. Mantener el enunciado y su figura en una página, y agrupar cada pregunta con su código y sus cuatro alternativas cuando quepa completa.
- El enunciado con el diagrama cabe en la primera página A4 y el cuestionario empieza en la segunda. Si falta espacio, condensar el texto y ajustar proporcionalmente el diagrama, sin sacrificar la lectura de etiquetas o cardinalidades.
- Cuatro alternativas A–D, una sola respuesta válida. Revisar que el enunciado aporte todos los datos y que las preguntas que se apoyan en el diagrama exijan leerlo.
- En Desarrollo, alternar preguntas de interpretación y ejecución de código, selección del fragmento correcto, modelado, SQL, protocolos, pruebas y herramientas. En los casos centrados en programación, bases de datos o desarrollo web, dar un peso preferente a seleccionar código entre cuatro alternativas, en lugar de limitarse a calcular su salida. Incluir diferencias reales de palabras reservadas, firmas, operadores, métodos, API, anotaciones, etiquetas, atributos y cláusulas; conservar ejercicios de ejecución cuando aporten un razonamiento distinto. No confundir cuatro resultados numéricos o nombres de comandos con cuatro fragmentos de código. No imponer una cuota rígida a los casos de modelado, ingeniería del software o seguridad. En la selección de código, precisar lenguaje, versión, tipos, ámbito, datos iniciales y objetivo cuando sean determinantes; presentar cuatro fragmentos plausibles y contrastar cada uno por sintaxis y comportamiento. Evitar que la respuesta esté reproducida literalmente en el enunciado u otra pregunta, salvo cuando la interpretación del fragmento sea el propio ejercicio.
- Revisar los distractores de forma independiente: mismo ámbito conceptual, alternativas mutuamente excluyentes, longitud y precisión comparables y ausencia de absolutos gratuitos. No exigir que una respuesta dependa de haber acertado otra; los fragmentos compartidos se pueden referenciar por su número. Comprobar la clave después de cada sustitución o cambio de posición. Al cambiar una opción o reordenarla, actualizar y cotejar la clave.
- Solucionario de una página, únicamente números y letras A/B/C/D; sin explicaciones, cálculos, bibliografía ni secciones de fuentes. Evitar que diferentes casos repitan secuencias completas de respuestas.

### 21.3. Resúmenes

- Resumenes en `apuntes/resumenes/bloque-NN/tema-NN.json`: uno por tema y exactamente dos páginas A4 por resumen, más una portada común. No llevan índice.
- Usar recuadros de distintos tamaños según la jerarquía de la información. Los fondos deben seguir siendo claros y permitir apreciar la cuadrícula. No saturar la página con detalles secundarios.
- Priorizar conceptos básicos, diferencias decisivas, plazos, mayorías, condiciones y excepciones que cambien una respuesta. Contrastar con los apuntes completos, sin repetirlos ni seleccionar contenido únicamente porque apareció en un test. No recortar una regla esencial para resolver un desbordamiento: repartirla mejor o quitar redundancia.
- **Énfasis visual exclusivo de Resúmenes.** En el texto de cada recuadro, usar `**concepto**` (negrita azul tinta `#174A9C`) para términos, tecnologías y categorías; `[[dato]]` (negrita granate `#9B2525`) para cifras, plazos, mayorías, puertos y valores decisivos; `<u>distinción</u>` (subrayado verde petróleo `#126458`) para contrastes, condiciones y excepciones relevantes. El resto del texto permanece negro. No utilizar estos colores como única señal: los datos van en negrita y las distinciones subrayadas. El marcado es local, no anidado, y no admite HTML arbitrario. No destacar frases enteras ni marcar todos los números indiscriminadamente. Se mantienen los énfasis convencionales de los otros volúmenes sin aplicarles esta paleta ampliada.
- Distribuir los énfasis de manera selectiva, normalmente uno o dos fragmentos breves por línea. Conservar el estilo Bento, los márgenes A4, el cuerpo de 10–11 pt y la cuadrícula; ajustar primero el espaciado interior y el reparto de contenidos, no reducir el cuerpo por debajo de 10 pt. Mantener el sentido y la sintaxis literal de los términos técnicos.
- Cada resumen contiene `id` (por ejemplo, `II.6`), `title` abreviado y dos entradas en `pages`. Cada página contiene `subtitle` y entre cinco y ocho `cards`; cada recuadro lleva `title` y `lines` (lista de textos no vacíos). El título del resumen puede ser abreviado; el título de los apuntes y el test debe ser el oficial completo. Mantener la plantilla y verificar que no se corte texto.

### 21.4. Flashcards

**Inventario y esquema.** Un mazo por tema en `apuntes/flashcards/bloque-NN-tema-NN.json`: 34 archivos UTF-8 y 100 flashcards por tema, 3.400 en total. El identificador del tema y el título oficial literal se conservan. Cada flashcard tiene un identificador entero consecutivo del 1 al 100, un anverso (`front`) y un reverso (`back`).

Ejemplo parcial del esquema (el mazo completo siempre contiene 100 flashcards):

```json
{
  "id": "III.1",
  "title": "Modelado de datos, metodologías y reglas. Entidades, atributos y relaciones. Diseño de bases de datos. Diseño lógico y físico. El modelo lógico relacional. Normalización.",
  "flashcards": [
    {
      "id": 1,
      "front": "Atributo o conjunto de atributos que identifica de manera unívoca cada tupla de una relación y se ha elegido entre las claves candidatas.",
      "back": "Clave primaria"
    }
  ]
}
```

**Redacción y precisión.**

- Anverso: definición, pregunta o enunciado autónomo de una frase u oración, con el contexto necesario para identificar una sola respuesta defendible.
- Reverso: término, tecnología, biblioteca, comando, cifra, fecha o referencia normativa concreta, siempre más breve que el anverso.
- Evitar pistas, respuestas reveladas, ambigüedades, siglas homónimas sin contexto, respuestas genéricas y duplicidades semánticas. Mantener el texto plano, las mayúsculas, los símbolos, los nombres de API y la sintaxis literal de lenguajes y comandos.

**Selección y auditoría.**

- Distribuir las flashcards entre los apartados del tema según su relevancia para TAI. Conservar los fundamentos y detalles preguntables antes de introducir tecnologías secundarias.
- En legislación, incluir artículos, plazos, mayorías, fechas, condiciones y excepciones pertinentes. En los bloques técnicos, priorizar también tecnologías, bibliotecas, frameworks, protocolos, comandos y estándares concretos.
- Contrastar exactitud y vigencia con los apuntes y fuentes primarias. Utilizar recursos de terceros y mazos Anki antiguos como referencia para detectar carencias, sin copiar sus textos ni asumir su exactitud.
- Revisar las flashcards afectadas cuando cambien los apuntes o la normativa. Sustituir conceptos secundarios sin alterar el número de flashcards ni sus identificadores.

**Validación de fuentes.** Exigir textos no vacíos, anversos únicos por tema y reversos únicos en los bloques II, III y IV. En el bloque I se permiten coincidencias justificadas por hechos distintos, como plazos o mayorías. Ejecutar `python -m scripts.pdf.validar_flashcards` y `python -m scripts.pdf.validar_fuentes`. La revisión semántica es independiente de los controles estructurales.

**Maquetación y navegación.**

| Elemento | Especificación |
| --- | --- |
| Formato | A4 vertical, portada común y numeración propia. |
| Anverso | Fondo blanco liso `#FFFFFF`, rótulo PREGUNTA, definición centrada. |
| Reverso | Fondo verde claro liso `#DDF2E3`, rótulo RESPUESTA, término centrado. |
| Tipografía | Texto oscuro de alto contraste, tamaño amplio adaptado al contenido. |
| Identificación | Ribete de bloque, identificador y título del tema, mismo número de flashcard en ambas caras, firma y número de página. |
| Secuencia | Pregunta seguida inmediatamente de respuesta; sin cuadrícula ni páginas separadoras. |
| Navegación | Marcadores PDF jerárquicos por bloque y tema, sin páginas adicionales de índice. |
| Extensión | 6.800 páginas de flashcards más una portada: 6.801 páginas. |

Flashcards no utiliza la paleta semántica de Resúmenes. El generador comprueba el recuento, el orden de las caras, sus fondos, los marcadores y la recuperación íntegra del texto, además de los elementos comunes de estilo.

### 21.5. Verificación de la exportación

- En las revisiones ordinarias de contenido, ejecutar `python -m scripts.pdf.validar_fuentes` y revisar las fuentes modificadas. No generar ni inspeccionar PDF localmente salvo solicitud expresa. Si se solicita exportar, usar el generador correspondiente; para cambios del motor, dependencias o estilo compartido, usar los cinco generadores y sus seis PDF. La [guía de edición y exportación](editar-y-exportar.md) documenta la generación local y la publicación en GitHub.
- Cuando se revise el resultado visual de una exportación, comprobar portadas, cuadrícula, firma, ribetes, numeración e índices según el apartado 4.4. Revisar la lectura de los diagramas, el primer folio de cada enunciado afectado, la sincronización de respuestas, las dos páginas por resumen y la secuencia pregunta-respuesta de Flashcards. Las validaciones automáticas no sustituyen la revisión de exactitud ni una comprobación visual cuando cambie el diseño.
- Para compartir los PDF publicados, usar los [enlaces directos del README](../README.md#descargar-los-seis-pdf).

### 21.6. Anexos explicativos

- Guardar cada explicación en el campo `explanation` del objeto de pregunta de Tests o Supuestos, con Markdown para enlaces, énfasis y código. Los campos `prompt` y `options` admiten Markdown (las cuatro alternativas son cadenas de una línea, con código en línea cuando sea necesario); `statement` contiene los párrafos, subtítulos, tablas y enlace al diagrama del caso. No mantener archivos de explicaciones o claves duplicados.
- El generador produce un H1 que identifica el Test o Supuesto y un enlace al JSON. Cada explicación del PDF lleva el encabezado `## Pregunta N · X` generado desde el `id` y `answer`. No repetir esos encabezados ni la clave en el campo de explicación. Ordenar las preguntas por ID consecutivo.
- Justificar la opción en una o dos frases. En preguntas de excepción, identificar el hecho que hace falsa la opción. En los supuestos, aplicar los datos del enunciado, la regla técnica, el cálculo o la traza que resuelve el ejercicio.
- Cerrar cada explicación con enlaces al bloque, tema y apartado concreto de los apuntes. Añadir el precepto o estándar cuando delimite la respuesta. Comprobar el enlace, la corrección de la clave y la correspondencia con el enunciado.
- Cada pregunta de los 34 Tests y de todos los Supuestos requiere una explicación no vacía, con enlaces a los apartados de Apuntes y a las fuentes oficiales pertinentes. El origen INAP de Tests oficiales se declara en `origin`. El validador comprueba los enlaces locales. Mantener la numeración original.
- Los PDF mantienen la tabla de claves de cada cuestionario y reúnen los anexos en una sección final con índice y marcadores. Las referencias de los anexos PDF enlazan a los apartados de los apuntes de la versión publicada. El README enlaza el JSON íntegro de cada tema o supuesto. Los enlaces a Markdown en los PDF se conservan para consultar los Apuntes.
