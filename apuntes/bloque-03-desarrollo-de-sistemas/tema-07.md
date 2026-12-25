# Tema 7. Aplicaciones web. Desarrollo web front-end y en servidor, multiplataforma y multidispositivo. Lenguajes: HTML, XML y sus derivaciones. Navegadores y lenguajes de programación web. Lenguajes de script.

**Bloque III. Desarrollo de sistemas**

## 1. Fundamentos de las aplicaciones web

### 1.1. Arquitectura y tecnologías

Una <mark><u>aplicación web</u> ofrece funciones mediante una interfaz web</mark>. Una <mark>página es un documento</mark> y un <mark>sitio agrupa recursos</mark>. El <mark>servidor puede entregar archivos estáticos o generar respuestas dinámicas</mark> sin entregar su código fuente.

<mark>En un formulario de matrícula, HTML (HyperText Markup Language) define los campos y sus etiquetas; CSS (Cascading Style Sheets) organiza su presentación; JavaScript puede reaccionar al envío y mostrar el resultado.</mark> Forman el front-end. El back-end aplica permisos y reglas, ofrece APIs y guarda la matrícula. Full stack abarca ambos lados.

HTML estructura el documento que ve el usuario. XML también es marcado, pero permite definir un vocabulario de datos propio, por ejemplo para intercambiar la matrícula con otro sistema.

Flux organiza la actualización de la interfaz con flujo unidireccional: una acción llega al despachador, se actualizan los almacenes de estado y la vista se vuelve a representar. Redux aplica un flujo unidireccional relacionado mediante acciones, un almacén y reductores.

### 1.2. Modelos de generación de páginas

| Modelo | Operación |
| --- | --- |
| Estático | Se entrega un documento previamente creado. |
| SSR (Server-Side Rendering) | El servidor genera HTML para la petición. |
| CSR (Client-Side Rendering) | El cliente genera o actualiza la interfaz mediante scripts. |
| SSG (Static Site Generation) | Se genera HTML durante la construcción del sitio. |
| Híbrido | Combina generación en servidor y actualización en cliente. |

<mark>MPA (Multi-Page Application) navega mediante documentos distintos; SPA (Single-Page Application) actualiza vistas de un documento principal mediante JavaScript. La hidratación añade comportamiento a HTML generado previamente. SSR y CSR pueden combinarse.</mark>

## 2. HTML: estructura y elementos

### 2.1. Documento HTML

<mark><u>HTML</u> (HyperText Markup Language)</mark> deriva históricamente de <mark>SGML (Standard Generalized Markup Language)</mark>. HTML 4.01 y XHTML son referencias históricas. <mark>HTML5 introdujo elementos semánticos, multimedia y controles nuevos</mark>; `caption` ya existía en HTML 4. La referencia mantenida de forma continua es <mark>HTML Living Standard de WHATWG</mark>.

Un elemento puede incluir etiquetas de apertura y cierre, atributos y contenido. Los elementos vacíos (`img`, `input`, `br`, `hr`, `meta`, `link`) no admiten contenido ni cierre en sintaxis HTML. Las etiquetas se escriben convencionalmente en minúsculas; un atributo booleano es verdadero por presencia, incluso `disabled="false"`.

```html
<!DOCTYPE html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Sistema de formación</title>
    <link rel="stylesheet" href="estilos.css">
    <script src="app.js" defer></script>
  </head>
  <body>
    <h1>Formación</h1>
    <p>Consulta de alumnos.</p>
  </body>
</html>
```

| Construcción | Finalidad |
| --- | --- |
| <mark>DOCTYPE html</mark> | <mark>Activa el modo estándar en navegadores HTML; no referencia una DTD de HTML5.</mark> |
| <mark>html</mark> | <mark>Elemento raíz del documento.</mark> |
| <mark>lang</mark> | <mark>Idioma del contenido.</mark> |
| <mark>head</mark> | <mark>Metadatos, título y recursos asociados.</mark> |
| <mark>meta charset</mark> | <mark>Codificación del documento.</mark> |
| <mark>meta viewport</mark> | <mark>Configura el viewport en dispositivos móviles.</mark> |
| <mark>title</mark> | <mark>Título del documento, visible habitualmente en la pestaña.</mark> |
| <mark>body</mark> | <mark>Contenido principal representado.</mark> |
| <mark>link / script</mark> | <mark>Asociación de hoja de estilo y script.</mark> |

| Construcción | Función |
| --- | --- |
| `meta name="description"` | Descripción del documento. |
| `meta name="author"` | Autor indicado por el documento. |
| `meta name="robots"` | Directivas para robots compatibles. |
| `base href` | URL base para resolver referencias relativas. |
| `link rel="canonical"` | Indica la URL preferida entre páginas equivalentes. |
| `link rel="alternate"` | Versión alternativa, por ejemplo con hreflang. |
| `link rel="icon"` | Icono del sitio. |
| `link rel="preload"` | Indicio de carga anticipada de un recurso necesario. |
| `link rel="manifest"` | Asocia el manifiesto de aplicación web. |
| `link rel="stylesheet" media="print"` | Hoja de estilos para impresión. |

`link` relaciona recursos; `a` crea un enlace navegable. Open Graph (`og:title`, `og:image`) aporta metadatos a servicios compatibles. El tipo de medio habitual es `text/html`.

### 2.2. Atributos, semántica y texto

| Atributo | Significado |
| --- | --- |
| <mark>id / class</mark> | <mark>Identificador único en el documento / conjunto de clases.</mark> |
| title | Información consultiva, no etiqueta accesible garantizada. |
| <mark>lang / dir</mark> | <mark>Idioma / dirección del texto (ltr, rtl, auto).</mark> |
| translate | Indica si debe traducirse el contenido. |
| <mark>hidden</mark> | <mark>Oculta contenido no pertinente; admite también until-found.</mark> |
| <mark>tabindex</mark> | <mark>Participación y orden de navegación secuencial por foco.</mark> |
| <mark>contenteditable</mark> | <mark>Permite edición del contenido según su valor.</mark> |
| <mark>draggable / spellcheck</mark> | <mark>Arrastre y revisión ortográfica.</mark> |
| <mark>data-*</mark> | <mark>Datos personalizados accesibles desde scripts.</mark> |
| <mark>role / aria-*</mark> | <mark>Semántica y estados de accesibilidad cuando son necesarios.</mark> |

<mark>`tabindex="0"` incorpora al orden secuencial; `-1` permite normalmente foco programático. `contenteditable` y `draggable` son enumerados. `data-nota-final="8"` se lee como cadena con `elemento.dataset.notaFinal`. Los microdatos `itemscope`, `itemtype` e `itemprop` describen entidades y propiedades de vocabularios como Schema.org.</mark>

| Elemento | Significado |
| --- | --- |
| <mark>header</mark> | <mark>Cabecera del documento o sección.</mark> |
| <mark>nav</mark> | <mark>Bloque de navegación relevante.</mark> |
| <mark>main</mark> | <mark>Contenido dominante de la página.</mark> |
| <mark>section</mark> | <mark>Sección temática, normalmente con encabezado.</mark> |
| <mark>article</mark> | <mark>Contenido autónomo reutilizable.</mark> |
| <mark>aside</mark> | <mark>Contenido relacionado de forma secundaria.</mark> |
| <mark>footer</mark> | <mark>Pie del documento o sección.</mark> |
| <mark>h1–h6</mark> | <mark>Niveles de encabezado.</mark> |
| <mark>div / span</mark> | <mark>Contenedores genéricos sin semántica específica.</mark> |

| Elemento | Función |
| --- | --- |
| p / br / hr | Párrafo, salto de línea, separación temática. |
| strong / em | Importancia y énfasis semánticos. |
| b / i | Llamada de atención y texto de voz o cualidad diferenciada. |
| mark / small | Resaltado contextual y anotación secundaria. |
| pre / code | Texto preformateado y fragmento de código. |
| blockquote / q | Cita en bloque y cita breve. |
| ul / ol / li | Lista no ordenada, ordenada y elemento de lista. |
| dl / dt / dd | Lista de descripciones, término y descripción. |

| Otros elementos de texto | Función |
| --- | --- |
| sub / sup | Subíndice / superíndice. |
| abbr / dfn | Abreviatura / término definido. |
| kbd / samp / var | Entrada del usuario / salida de programa / variable. |
| cite | Título de una obra. |
| time / data | Fecha-hora / valor legible por máquina. |
| ins / del | Contenido añadido / eliminado. |
| s / u | Información ya no exacta / anotación no textual. |
| bdi / bdo | Aislamiento / modificación de dirección bidireccional. |
| ruby / rt / rp | Anotación de texto, pronunciación y alternativa de paréntesis. |
| wbr | Oportunidad de salto de línea. |

El DOM (Document Object Model) es el árbol de nodos construido por el analizador; puede diferir del marcado original por recuperación de errores. Los encabezados indican jerarquía, no tamaño. Un enlace navega; un botón ejecuta una acción. Las listas ordenadas admiten `start`, `reversed` y `type`; `li` admite `value`.

| Referencia de carácter | Resultado |
| --- | --- |
| `&amp;` | Ampersand. |
| `&lt;` / `&gt;` | Menor que / mayor que. |
| `&quot;` / `&apos;` | Comillas dobles / apóstrofo. |
| `&nbsp;` | Espacio inseparable. |
| `&#65;` / `&#x41;` | A (decimal / hexadecimal). |

### 2.3. Enlaces, imágenes y multimedia

| Atributo o elemento | Función |
| --- | --- |
| a href | Destino de navegación. |
| target="_blank" | Nuevo contexto de navegación; habitualmente pestaña. |
| rel="noopener" | Evita acceso mediante window.opener. |
| download | Sugiere descarga, con restricciones de origen y navegador. |
| img src / alt | Recurso gráfico y alternativa textual. |
| width / height | Dimensiones intrínsecas indicadas para reservar espacio. |
| figure / figcaption | Figura y leyenda. |
| picture / source | Selección de recursos de imagen. |
| audio / video | Reproducción multimedia. |
| track | Pistas temporizadas, por ejemplo subtítulos. |

| Valor de target | Destino |
| --- | --- |
| _self | Contexto actual (por defecto). |
| _blank | Nuevo contexto. |
| _parent | Contexto padre, si existe. |
| _top | Contexto superior. |
| Nombre de contexto | Contexto con ese nombre, si puede utilizarse. |

| Elemento | Función |
| --- | --- |
| details / summary | Información desplegable con encabezado. |
| dialog | Diálogo, con métodos show(), showModal() y close(). |
| template | Fragmento inerte que puede clonarse mediante scripts. |
| canvas | Superficie de dibujo programable mediante APIs. |
| svg | Gráfico vectorial con elementos que pueden formar parte del DOM. |

Las <mark>rutas relativas se resuelven respecto a la URL base</mark>; una <mark>ruta que comienza por `/` parte de la raíz del origen</mark>. <mark>`srcset` ofrece candidatos por anchura</mark> (`640w`) <mark>o densidad</mark> (`2x`); <mark>`sizes` indica el tamaño previsto</mark> para candidatos de anchura. No se mezclan descriptores de ambos tipos en la misma lista. `picture` selecciona fuentes por condiciones o formatos. Las imágenes decorativas usan `alt=""`; el texto alternativo no es un tooltip.

`iframe` incorpora otro contexto de navegación; `sandbox` limita capacidades. `object` y `embed` incorporan recursos; `map` y `area` definen zonas enlazables con `shape`, `coords` y `href`. `usemap` asocia la imagen. `controls`, `autoplay`, `muted`, `loop`, `preload` y `poster` configuran multimedia. `track` añade pistas temporizadas. Canvas dibuja sobre píxeles; SVG representa objetos vectoriales.

### 2.4. Tablas

<mark>`table` representa datos tabulares; `caption` aporta título; `thead`, `tbody` y `tfoot` agrupan filas; `tr` define filas, `th` encabezados y `td` celdas. `rowspan` combina filas y `colspan` columnas; `colgroup` agrupa columnas. `scope` o `id` y `headers` permiten asociar encabezados.</mark>

```html
<table>
  <caption>Notas</caption>
  <tr><th scope="col">Alumno</th><th scope="col">Nota</th></tr>
  <tr><td>Ana</td><td>8</td></tr>
  <tr><td colspan="2">Fin de resultados</td></tr>
</table>
```

### 2.5. Formularios

Un <mark><u>formulario</u> reúne controles para enviar datos</mark>. <mark>`action` indica el destino y `enctype` determina la codificación</mark>. Para un envío HTTP nativo, <mark>`method` selecciona GET o POST</mark>. Dentro de `dialog`, <mark>`method="dialog"` cierra el diálogo al completar el envío sin hacer una petición HTTP</mark>. <mark>`name` determina la clave transmitida, no `id`</mark>. <mark>`label for` se vincula al identificador del control</mark>. <mark>`fieldset` y `legend` agrupan controles relacionados</mark>.

| Método o codificación | Comportamiento |
| --- | --- |
| <mark>GET</mark> | <mark>Datos en la consulta de la URL; adecuado para búsquedas.</mark> |
| <mark>POST</mark> | <mark>Datos en el contenido de la petición.</mark> |
| <mark>application/x-www-form-urlencoded</mark> | <mark>Codificación habitual de formularios sin archivos.</mark> |
| <mark>multipart/form-data</mark> | <mark>Partes separadas; necesaria para enviar archivos mediante formulario POST.</mark> |
| <mark>text/plain</mark> | <mark>Codificación de texto simple, de uso limitado.</mark> |

| Tipo de input | Finalidad |
| --- | --- |
| text / password | Texto y entrada visualmente enmascarada. |
| search / email / url / tel | Búsqueda, correo, URL y teléfono. |
| number / range | Valor numérico y deslizador. |
| date / time / datetime-local | Fecha, hora y fecha-hora local sin zona. |
| month / week | Mes y semana. |
| radio | Selección exclusiva dentro del grupo del mismo nombre y propietario de formulario. |
| checkbox | Selección independiente. |
| file | Selección de archivos. |
| hidden | Valor oculto en la interfaz, no secreto. |
| color | Selección de color. |
| submit / reset / button | Envío, restauración y acción programable. |

| Atributo | Efecto |
| --- | --- |
| <mark>value</mark> | <mark>Valor inicial o asociado al control, según tipo.</mark> |
| <mark>required</mark> | <mark>Exige un valor conforme al tipo de control.</mark> |
| <mark>minlength / maxlength</mark> | <mark>Límites de longitud para tipos compatibles.</mark> |
| <mark>min / max / step</mark> | <mark>Restricciones de valores numéricos o temporales compatibles.</mark> |
| <mark>pattern</mark> | <mark>Expresión regular para tipos de texto compatibles; se exige coincidencia completa.</mark> |
| <mark>placeholder</mark> | <mark>Pista temporal, no sustituye a label.</mark> |
| <mark>checked / selected</mark> | <mark>Selección inicial de radio, checkbox u option.</mark> |
| <mark>disabled</mark> | <mark>Deshabilita el control y lo excluye de los datos del envío nativo.</mark> |
| <mark>readonly</mark> | <mark>Impide modificación en controles compatibles, pero puede enviarse su valor.</mark> |
| <mark>multiple</mark> | <mark>Admite varios valores o archivos en tipos compatibles.</mark> |
| <mark>autocomplete</mark> | <mark>Sugiere finalidad de autocompletado.</mark> |

```html
<form action="/buscar" method="get">
  <label for="q">Nombre</label>
  <input id="q" name="q" required>
  <button type="submit">Buscar</button>
</form>
```

Con Ana se solicita `/buscar?q=Ana`. POST no cifra datos: se necesita HTTPS. `select` restringe opciones; `datalist` ofrece sugerencias mediante `list`; `optgroup` agrupa opciones; `textarea` recibe su valor inicial como contenido. `output` representa resultados; `progress` progreso de una tarea; `meter` un valor dentro de un intervalo. `form` vincula controles externos; `formaction`, `formmethod`, `formenctype` y `formtarget` permiten al botón modificar el envío. `inputmode` sugiere teclado; `accept` orienta el selector de archivos.

### 2.6. Envío y validación

```html
<form action="/procesar" method="post">
  <input name="id" value="A1" readonly>
  <input name="interno" value="7" disabled>
  <input id="auxiliar" value="visible">
  <input type="checkbox" name="avisos" value="si">
  <input type="radio" name="turno" value="m" checked>
  <input type="radio" name="turno" value="t">
  <select name="curso" multiple>
    <option value="C1" selected>Bases de datos</option>
    <option value="C2" selected>Programación</option>
  </select>
  <button type="submit" name="accion" value="guardar">
    Guardar
  </button>
</form>
```

Al activar Guardar sin cambios, se transmite:

```text
id=A1&turno=m&curso=C1&curso=C2&accion=guardar
```

<mark>En el envío nativo se omiten los controles deshabilitados y los checkbox o radio sin marcar. Por regla general, también se omiten los controles sin `name`. Un `fieldset` deshabilitado deshabilita sus controles descendientes, excepto los que están dentro de su primer `legend`.</mark> Un campo de texto con `readonly` y `name` puede enviarse si está habilitado. Un checkbox marcado sin valor explícito suele enviar `on`; `select multiple` aporta varias entradas. Solo el botón de envío activado aporta su nombre/valor. `pattern` valida el valor completo; `required` controla ausencia. `checkValidity()` comprueba, `reportValidity()` muestra errores y `setCustomValidity()` establece un error adicional. `novalidate` y `formnovalidate` desactivan validación interactiva, no la validación del servidor.

## 3. CSS: reglas, selectores y cascada

### 3.1. Reglas y hojas de estilo

<mark><u>CSS</u> (Cascading Style Sheets) asigna presentación y distribución. CSS1 consolidó reglas básicas; CSS2 incorporó posicionamiento y medios; CSS posterior evoluciona en módulos, sin una única versión monolítica CSS3. Su tipo de medio es `text/css`.</mark>

```css
p.aviso {
  color: #174a9c;
  font-size: 1rem;
  margin-block: 1rem;
}
```

`p.aviso` selecciona párrafos con la clase `aviso`. Entre llaves, cada declaración asigna un valor a una propiedad, como `color`. Los comentarios usan `/* ... */`.

| Forma de incorporación | Ejemplo |
| --- | --- |
| Externa | `<link rel="stylesheet" href="estilos.css">` |
| Interna | Elemento style en head. |
| En línea | Atributo style del elemento. |

| Regla | Función |
| --- | --- |
| @charset | Declaración de codificación en hojas externas, según sintaxis y posición. |
| @import | Importación de hojas. |
| @media | Condiciones de medios. |
| @supports | Condiciones de soporte de características. |
| @font-face | Define una fuente utilizable mediante font-family. |
| @page | Estilos de páginas impresas. |
| @keyframes | Etapas de una animación. |
| @layer | Organización de la cascada por capas. |
| @container | Condiciones del contenedor. |

Sass (SCSS), Less y Stylus se transforman a CSS; PostCSS procesa hojas mediante complementos. Bootstrap y Foundation proporcionan estilos y componentes; Tailwind CSS utiliza clases de utilidad. No son versiones del estándar.

La rejilla de Bootstrap tiene doce columnas y permite declarar anchos por punto de ruptura con clases como `col-md-6`.

### 3.2. Selectores

<mark>Selectors Level 4 define selectores modernos. El espacio representa descendencia; `>`, hijo directo; `+`, hermano siguiente inmediato; `~`, hermanos posteriores.</mark>

| Selector | Elementos seleccionados |
| --- | --- |
| <mark>`*`</mark> | <mark>Todos los elementos.</mark> |
| <mark>`p`</mark> | <mark>Elementos p.</mark> |
| <mark>`.aviso`</mark> | <mark>Elementos cuya lista de clases contiene aviso.</mark> |
| <mark>`#principal`</mark> | <mark>Elemento con id principal.</mark> |
| <mark>`p.aviso`</mark> | <mark>Elementos p de clase aviso.</mark> |
| <mark>`[required]`</mark> | <mark>Elementos con atributo required.</mark> |
| <mark>`[type="email"]`</mark> | <mark>Valor de type exactamente email.</mark> |
| <mark>`[class~="aviso"]`</mark> | <mark>Palabra aviso en la lista separada por espacios.</mark> |
| <mark>`[lang\|="es"]`</mark> | <mark>es o valor que comienza por es seguido de guion.</mark> |
| <mark>`[href^="https:"]`</mark> | <mark>Valor que empieza por https:.</mark> |
| <mark>`[href$=".pdf"]`</mark> | <mark>Valor que termina en .pdf.</mark> |
| <mark>`[href*="manual"]`</mark> | <mark>Valor que contiene manual.</mark> |
| <mark>`h1, h2`</mark> | <mark>Unión de las dos selecciones.</mark> |

```html
<section id="principal">
  <p class="aviso">A</p>
  <div>
    <p class="aviso">B</p>
  </div>
  <p>C</p>
  <p class="aviso">D</p>
</section>
```

| Selector | Resultado |
| --- | --- |
| `#principal p` | A, B, C y D (descendientes). |
| `#principal > p` | A, C y D (hijos directos). |
| `div + p` | C (hermano inmediatamente posterior). |
| `div ~ p` | C y D (hermanos posteriores). |
| `p.aviso` | A, B y D. |
| `p .aviso` | Ninguno (descendiente de p, no el propio p). |

### 3.3. Pseudoclases y pseudoelementos

<mark>Una pseudoclase selecciona según estado, posición o condición; un pseudoelemento representa una parte o contenido generado.</mark>

| Pseudoclase | Significado |
| --- | --- |
| <mark>:hover / :active</mark> | <mark>Puntero encima / activación.</mark> |
| <mark>:focus / :focus-visible</mark> | <mark>Foco / indicación de foco según heurística.</mark> |
| <mark>:link / :visited</mark> | <mark>Estado de enlace.</mark> |
| <mark>:checked / :disabled</mark> | <mark>Control marcado o deshabilitado.</mark> |
| <mark>:valid / :invalid</mark> | <mark>Estado de validación.</mark> |
| <mark>:first-child / :last-child</mark> | <mark>Primer / último elemento hijo.</mark> |
| <mark>:nth-child(2n)</mark> | <mark>Posiciones pares entre hermanos elementos.</mark> |
| <mark>:nth-of-type(2)</mark> | <mark>Segundo hermano de ese tipo.</mark> |
| <mark>:not(.aviso)</mark> | <mark>Excluye los elementos que coinciden.</mark> |
| <mark>:is(h1, h2) / :where(h1, h2)</mark> | <mark>Alternativas de selección con distinta especificidad.</mark> |
| <mark>:has(> img)</mark> | <mark>Elementos con un hijo img, en motores compatibles.</mark> |

| Pseudoelemento | Finalidad |
| --- | --- |
| <mark>::before / ::after</mark> | <mark>Contenido generado asociado al elemento.</mark> |
| <mark>::first-letter / ::first-line</mark> | <mark>Primera letra / línea.</mark> |
| <mark>::selection</mark> | <mark>Texto seleccionado.</mark> |
| <mark>::placeholder</mark> | <mark>Texto de placeholder en controles compatibles.</mark> |

| Otras pseudoclases | Selección |
| --- | --- |
| :root | Elemento raíz; especificidad de pseudoclase. |
| :empty | Sin hijos de elemento ni texto que impida la coincidencia según la implementación. |
| :only-child / :only-of-type | Único hijo elemento / único de ese tipo. |
| :nth-last-child(n) | Posición contada desde el final. |
| :lang(es) | Idioma determinado por el documento. |
| :target | Elemento objetivo del fragmento de URL. |
| :enabled / :required | Estado habilitado / obligatorio. |
| :read-only / :read-write | Estado de edición según reglas aplicables. |
| :in-range / :out-of-range | Valor dentro / fuera del intervalo admitido. |
| :placeholder-shown | El control está mostrando su texto de sugerencia. |

`:nth-child()` cuenta hermanos elemento de todos los tipos; `:nth-of-type()` cuenta solo del mismo tipo. Ambos comienzan en 1. `::marker` representa el marcador de lista; `::backdrop` el fondo de elementos de la capa superior. No se debe transmitir información imprescindible solo mediante contenido generado.

### 3.4. Cascada, especificidad y herencia

<mark>Cuando varias declaraciones asignan la misma propiedad a un elemento, la <u>cascada</u> determina cuál gana. Primero descarta las que no se aplican. Después ordena por origen e importancia, capas y contexto.</mark> Solo si siguen empatadas compara especificidad, proximidad de ámbito cuando procede y orden de aparición. `!important` afecta a la precedencia, no añade especificidad al selector.

| Origen habitual, de menor a mayor precedencia | Caso |
| --- | --- |
| <mark>Agente de usuario normal</mark> | <mark>Estilo predeterminado del navegador.</mark> |
| <mark>Usuario normal</mark> | <mark>Preferencias de estilo de usuario.</mark> |
| <mark>Autor normal</mark> | <mark>Hojas y estilos de la aplicación.</mark> |
| <mark>Animaciones CSS</mark> | <mark>Valores producidos por animaciones.</mark> |
| <mark>Autor importante</mark> | <mark>Declaraciones del autor con !important.</mark> |
| <mark>Usuario importante</mark> | <mark>Preferencias importantes del usuario.</mark> |
| <mark>Agente de usuario importante</mark> | <mark>Declaraciones importantes del navegador.</mark> |
| <mark>Transiciones CSS</mark> | <mark>Valores durante una transición activa.</mark> |

<mark>En declaraciones normales, las capas `@layer` posteriores prevalecen y las reglas sin capa superan a las de capas; para importantes se invierte el orden</mark>. La <mark>especificidad usa la tupla (A, B, C): identificadores, clases/atributos/pseudoclases, tipos/pseudoelementos</mark>. <mark>Universal y combinadores no cuentan</mark>. <mark>`:is()`, `:not()` y `:has()` adoptan la especificidad máxima de sus argumentos; `:where()` aporta cero</mark>. <mark>`:nth-child()` suma su pseudoclase y, con `of`, el máximo de los argumentos</mark>. Los estilos en línea tienen tratamiento propio.

| Selector | Especificidad (A, B, C) |
| --- | --- |
| <mark>`*`</mark> | <mark>(0, 0, 0)</mark> |
| <mark>`p`</mark> | <mark>(0, 0, 1)</mark> |
| <mark>`.aviso`</mark> | <mark>(0, 1, 0)</mark> |
| <mark>`p.aviso`</mark> | <mark>(0, 1, 1)</mark> |
| <mark>`[type="email"]:focus`</mark> | <mark>(0, 2, 0)</mark> |
| <mark>`#principal p`</mark> | <mark>(1, 0, 1)</mark> |
| <mark>`#principal .aviso:hover`</mark> | <mark>(1, 2, 0)</mark> |
| <mark>`p::first-letter`</mark> | <mark>(0, 0, 2)</mark> |
| <mark>`:where(#principal) p`</mark> | <mark>(0, 0, 1)</mark> |
| <mark>`:is(#principal, .aviso) p`</mark> | <mark>(1, 0, 1)</mark> |

| Valor global | Efecto |
| --- | --- |
| <mark>inherit</mark> | <mark>Valor calculado del padre.</mark> |
| <mark>initial</mark> | <mark>Valor inicial de la propiedad, no necesariamente el estilo predeterminado del elemento.</mark> |
| <mark>unset</mark> | <mark>inherit si la propiedad se hereda; initial si no.</mark> |
| <mark>revert</mark> | <mark>Retrocede la cascada según el origen.</mark> |
| <mark>revert-layer</mark> | <mark>Retrocede a una capa anterior según las reglas de cascada.</mark> |

`color` y `font-family` normalmente se heredan; `margin`, `border` y `width` no. Las propiedades personalizadas se declaran con `--` y se consultan mediante `var()`; se heredan por defecto. Ejemplo: `color: var(--color-principal, black);`.

## 4. CSS: maquetación y diseño adaptable

### 4.1. Modelo de caja y flujo

<mark>El modelo de caja comprende contenido, padding, borde y margen.</mark>

![Modelo de caja CSS con regiones anidadas: margen, borde, relleno y contenido.](../../recursos/imagenes/css-modelo-caja.svg)

<mark>`content-box` (valor inicial) mide solo contenido; `border-box` incluye padding y borde, no margen.</mark> Por ejemplo, `width: 200px; padding: 10px; border: 2px solid;` da 224 px hasta el borde con content-box y 200 px con border-box. Las abreviaturas `margin` y `padding` usan cuatro lados en orden superior, derecho, inferior e izquierdo; con dos valores, vertical y horizontal. Los márgenes verticales de bloques pueden colapsar; los de elementos flex/grid no colapsan de ese modo.

| Unidad | Referencia |
| --- | --- |
| <mark>px</mark> | <mark>Píxel CSS, no necesariamente píxel físico.</mark> |
| <mark>em</mark> | <mark>Tamaño de fuente del elemento; en font-size, del padre.</mark> |
| <mark>rem</mark> | <mark>Tamaño de fuente de la raíz.</mark> |
| <mark>%</mark> | <mark>Referencia dependiente de la propiedad.</mark> |
| <mark>vw / vh</mark> | <mark>Porcentaje de anchura / altura del viewport correspondiente.</mark> |
| <mark>ch</mark> | <mark>Medida aproximada basada en el glifo cero.</mark> |
| <mark>fr</mark> | <mark>Fracción del espacio distribuible en pistas Grid.</mark> |
| <mark>pt / cm / mm / Q</mark> | <mark>Unidades absolutas CSS; 1 Q equivale a 0,25 mm.</mark> |
| ex | Unidad relativa a la altura de x de la fuente. |

| Propiedad | Función |
| --- | --- |
| color / background | Color de texto / fondo. |
| font-family / font-size / font-weight | Tipografía, tamaño y peso. |
| line-height / text-align | Altura de línea y alineación del texto. |
| width / height / min-width / max-width | Dimensiones y restricciones. |
| margin / padding / border | Espacio externo, interno y borde. |
| overflow | Tratamiento del contenido desbordado. |
| border-radius | Esquinas redondeadas. |
| opacity | Opacidad de la caja y sus descendientes como grupo. |
| box-shadow | Sombra de la caja. |
| object-fit | Ajuste del contenido reemplazado, como imágenes. |

| display | Comportamiento |
| --- | --- |
| <mark>block</mark> | <mark>Caja de bloque; participa en flujo de bloques.</mark> |
| <mark>inline</mark> | <mark>Caja en línea; width y height no se aplican como a bloques no reemplazados.</mark> |
| <mark>inline-block</mark> | <mark>Caja en línea con dimensiones de bloque.</mark> |
| <mark>none</mark> | <mark>No genera caja de presentación.</mark> |
| <mark>flex / inline-flex</mark> | <mark>Contenedor de distribución flexible.</mark> |
| <mark>grid / inline-grid</mark> | <mark>Contenedor de cuadrícula.</mark> |

| Propiedad | Función o valores frecuentes |
| --- | --- |
| text-indent / letter-spacing | Sangría inicial / espaciado de letras. |
| text-decoration / text-transform | Decoración / mayúsculas, minúsculas y capitalización. |
| white-space | Tratamiento de espacios y saltos (normal, pre, nowrap, pre-wrap). |
| overflow-wrap / word-break | Oportunidades y reglas de ruptura de palabras. |
| text-overflow | Indicación de texto desbordado (clip, ellipsis). |
| background-image / repeat | Imagen o gradiente / repetición. |
| background-size | Tamaño, cover o contain. |
| background-position | Posición de la imagen. |
| background-origin / clip | Área de posicionamiento / recorte del fondo. |
| list-style-type / position / image | Tipo, posición e imagen del marcador. |
| border-collapse / border-spacing | Bordes combinados o separados y distancia. |
| table-layout | Algoritmo auto o fixed. |
| caption-side / empty-cells | Ubicación de título / visibilidad de celdas vacías según modelo. |
| column-count / column-width / column-gap | Distribución multicolumna de texto. |

`visibility: hidden` oculta el elemento, pero conserva el espacio que ocupa. `display: none` hace que no genere una caja en la maquetación y los demás elementos pueden ocupar ese espacio. `opacity: 0` lo vuelve transparente, pero conserva su caja y puede seguir recibiendo interacciones. `1in = 96px = 72pt = 2,54cm`. `vmin/vmax` usan menor/mayor dimensión del viewport; `dvh/svh/lvh`, alturas dinámica/pequeña/grande. `calc()` calcula, `min()` y `max()` seleccionan extremos y `clamp()` limita un valor preferido. `@font-face` define fuentes descargables, como WOFF2.

### 4.2. Posicionamiento

| position | Comportamiento |
| --- | --- |
| <mark>static</mark> | <mark>Flujo normal, posición predeterminada.</mark> |
| <mark>relative</mark> | <mark>Conserva su espacio y puede desplazarse visualmente.</mark> |
| <mark>absolute</mark> | <mark>Fuera de flujo normal, relativo a su bloque contenedor.</mark> |
| <mark>fixed</mark> | <mark>Fuera de flujo, habitualmente relativo al viewport.</mark> |
| <mark>sticky</mark> | <mark>Permanece en flujo y se adhiere dentro de los límites correspondientes.</mark> |

![Ejemplos esquemáticos de los cinco valores position: static, relative, absolute, fixed y sticky, con elementos A, B y C.](../../recursos/imagenes/css-position-ejemplos.svg)

<mark>`sticky` requiere un umbral como `top: 0`. `z-index` controla el orden dentro de los contextos de apilamiento; un descendiente con valor elevado no supera necesariamente otros contextos. `float` permite flujo alrededor de cajas y `clear` evita flotantes indicados.</mark>

### 4.3. Flexbox y Grid

<mark><u>Flexbox</u> distribuye elementos en una dimensión; el eje principal depende de `flex-direction` y el transversal es perpendicular. Grid organiza filas y columnas (pistas); sus intersecciones son celdas. Los hijos directos son los elementos flex/grid.</mark>

| Propiedad | Aplicación |
| --- | --- |
| <mark>flex-direction</mark> | <mark>Dirección del eje principal.</mark> |
| <mark>flex-wrap</mark> | <mark>Permite o evita nuevas líneas.</mark> |
| <mark>justify-content</mark> | <mark>Distribución de espacio en eje principal.</mark> |
| <mark>align-items</mark> | <mark>Alineación de elementos en eje transversal.</mark> |
| align-content | Distribución de líneas cuando hay espacio transversal. |
| gap | Separación entre elementos o líneas. |
| <mark>flex-grow</mark> | <mark>Factor de reparto de espacio positivo.</mark> |
| <mark>flex-shrink</mark> | <mark>Factor de reducción, ponderado por base flexible.</mark> |
| <mark>flex-basis</mark> | <mark>Tamaño base en eje principal.</mark> |
| align-self / order | Ajuste individual de alineación y orden visual. |

| Propiedad | Función |
| --- | --- |
| <mark>grid-template-columns / rows</mark> | <mark>Define pistas.</mark> |
| <mark>repeat()</mark> | <mark>Repite una definición de pistas.</mark> |
| <mark>minmax()</mark> | <mark>Define límites de tamaño.</mark> |
| <mark>grid-column / grid-row</mark> | <mark>Colocación mediante líneas o span.</mark> |
| <mark>grid-template-areas</mark> | <mark>Áreas con nombre.</mark> |
| <mark>grid-area</mark> | <mark>Asigna área o coordenadas.</mark> |
| <mark>gap</mark> | <mark>Separaciones entre pistas.</mark> |
| justify-items / align-items | Alineación dentro de áreas. |
| justify-content / align-content | Distribución de la cuadrícula dentro del contenedor. |

| Criterio | Flexbox | Grid |
| --- | --- | --- |
| <mark>Modelo</mark> | <mark>Principalmente un eje.</mark> | <mark>Dos dimensiones.</mark> |
| <mark>Adecuado para</mark> | <mark>Filas de botones y componentes.</mark> | <mark>Regiones y cuadrículas.</mark> |
| <mark>Colocación</mark> | <mark>Distribución de elementos en líneas.</mark> | <mark>Pistas, celdas y áreas.</mark> |

![Comparación de Flexbox en fila y CSS Grid con tres columnas, dos filas y un elemento que ocupa dos columnas.](../../recursos/imagenes/css-flexbox-grid.svg)

```css
.fila {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
}

.rejilla {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1rem;
}

.destacado {
  grid-column: span 2;
}
```

`flex-grow` reparte espacio libre; `flex-shrink` participa en la reducción y `flex-basis` fija el tamaño base. `fr` representa una fracción del espacio flexible disponible. `grid-column: 1 / 3` ocupa dos pistas; `grid-auto-rows` define pistas implícitas. `auto-fit` y `auto-fill` generan pistas repetidas según espacio; auto-fit colapsa pistas vacías. Las áreas nombradas han de ser rectangulares.

En un contenedor de ancho definido, `repeat(3, 1fr)` da tres columnas iguales mientras los mínimos automáticos no obliguen a ensanchar alguna. `repeat(3, minmax(0, 1fr))` permite repartir el ancho en tres partes iguales aunque el contenido tenga distintos mínimos intrínsecos. El contenido demasiado ancho puede desbordar su pista.

### 4.4. Responsive y animación

<mark>Responsive adapta la interfaz al espacio disponible. Mobile-first empieza por pantallas estrechas y amplía mediante `min-width`.</mark>

![La misma interfaz con cabecera y tres tarjetas reorganizadas en una, dos y tres columnas según el ancho de pantalla.](../../recursos/imagenes/responsive-rejilla-adaptable.svg)

```css
.tarjetas {
  display: grid;
  grid-template-columns: 1fr;
}
@media (min-width: 40rem) {
  .tarjetas { grid-template-columns: repeat(2, 1fr); }
}
@media (min-width: 64rem) {
  .tarjetas { grid-template-columns: repeat(3, 1fr); }
}
```

`@media` consulta dimensiones, medios, orientación o preferencias; `@supports` detecta capacidades; `@container` adapta componentes a su contenedor. `transform` aplica transformaciones; `transition` interpola cambios; `animation` ejecuta secuencias `@keyframes` (porcentajes, `from` y `to`). `animation-duration`, `animation-delay`, `animation-iteration-count`, `animation-direction` y `animation-fill-mode` configuran la animación. `prefers-reduced-motion` permite adaptar movimiento.

## 5. XML: sintaxis y namespaces

### 5.1. Estructura y buena formación

<mark><u>XML</u> (Extensible Markup Language) es un metalenguaje de marcado del W3C derivado de SGML. XML 1.0 fue publicado como recomendación en 1998; XML 1.1 modifica reglas de caracteres. XML define vocabularios, no la apariencia de los documentos.</mark>

| HTML | XML |
| --- | --- |
| <mark>Vocabulario de elementos definido por HTML.</mark> | <mark>Vocabulario extensible definido por la aplicación.</mark> |
| <mark>Estructura de documentos web y semántica.</mark> | <mark>Estructura e intercambio de información.</mark> |
| <mark>Analizador con recuperación de errores.</mark> | <mark>Reglas estrictas de buena formación.</mark> |
| <mark>Algunos cierres se omiten; elementos vacíos propios.</mark> | <mark>Cierre explícito o sintaxis autocerrada.</mark> |
| <mark>Nombres HTML no sensibles a mayúsculas en sintaxis HTML.</mark> | <mark>Nombres sensibles a mayúsculas.</mark> |

```xml
<?xml version="1.0" encoding="UTF-8"?>
<alumnos>
  <alumno id="A1" centro="F1">
    <nombre>Ana</nombre>
    <nota>8</nota>
  </alumno>
  <alumno id="A2" centro="F1">
    <nombre>Luis</nombre>
    <nota>4</nota>
  </alumno>
  <alumno id="A3" centro="F2">
    <nombre>Eva</nombre>
    <nota>9</nota>
  </alumno>
</alumnos>
```

<mark>El archivo `alumnos.xml` contiene los datos de los ejemplos de DTD, XSD, XPath y XSLT. La declaración XML opcional indica versión, codificación y `standalone`. Si aparece, va al inicio. Un documento bien formado cumple la sintaxis y tiene un único elemento documento o raíz; uno válido satisface además las restricciones de la DTD o esquema correspondiente.</mark>

| Regla | Ejemplo incorrecto |
| --- | --- |
| <mark>Una raíz única</mark> | <mark>`<a/><b/>`</mark> |
| <mark>Correspondencia de mayúsculas</mark> | <mark>`<Alumno></alumno>`</mark> |
| <mark>Anidación correcta</mark> | <mark>`<a><b></a></b>`</mark> |
| <mark>Atributos entre comillas</mark> | <mark>`<a id=A1/>`</mark> |
| <mark>Atributo no repetido</mark> | <mark>`<a id="1" id="2"/>`</mark> |
| <mark>Escapar caracteres reservados</mark> | <mark>`<a>5 < 8</a>`</mark> |

Un nombre no puede comenzar por un dígito. Los nombres distinguen mayúsculas; los dos puntos separan prefijo y nombre local cuando hay namespaces. `<diario/>` equivale a `<diario></diario>`. El nombre de atributo `id` no implica tipo ID automáticamente.

### 5.2. Entidades y espacios de nombres

XML predefine `&amp;`, `&lt;`, `&gt;`, `&quot;` y `&apos;`; `&nbsp;` no está predefinida. Referencias numéricas: `&#65;` o `&#x41;`. `<![CDATA[...]]>` permite texto sin interpretar marcado ni expandir entidades; no puede contener `]]>`. Los comentarios `<!-- ... -->` no admiten `--`; las instrucciones de procesamiento usan `<?destino datos?>`. La resolución de entidades externas no confiables puede originar XXE.

```xml
<alumnos xmlns="urn:formacion">
  <alumno id="A1">
    <nombre>Ana</nombre>
  </alumno>
</alumnos>
```

<mark>`xmlns` declara namespace predeterminado; `xmlns:prefijo` vincula un prefijo a URI. Los nombres expandidos constan de URI y nombre local. El namespace por defecto afecta a elementos sin prefijo. No se aplica automáticamente a atributos sin prefijo.</mark> En XPath 1.0 deben vincularse prefijos a los namespaces de los elementos, aunque el documento use uno predeterminado. Las URI no necesitan ser descargables.

## 6. DTD y XML Schema (XSD)

### 6.1. DTD

<mark>DTD (Document Type Definition) declara elementos, atributos, entidades y estructura mediante sintaxis propia. Puede ser interna o externa.</mark>

```xml
<!ELEMENT alumnos (alumno+)>
<!ELEMENT alumno (nombre, nota)>
<!ATTLIST alumno
  id ID #REQUIRED
  centro (F1|F2) #REQUIRED>
<!ELEMENT nombre (#PCDATA)>
<!ELEMENT nota (#PCDATA)>
```

```xml
<!DOCTYPE alumnos SYSTEM "alumnos.dtd">
```

`SYSTEM` señala recurso externo; `PUBLIC` añade identificador público. `<!ELEMENT ...>` declara elementos; `<!ATTLIST ...>` atributos; `<!ENTITY ...>` entidades.

| Modelo | Significado |
| --- | --- |
| <mark>`(a,b)`</mark> | <mark>a seguido de b, ambos obligatorios.</mark> |
| <mark>`(a\|b)`</mark> | <mark>Alternativa a o b.</mark> |
| <mark>`a?`</mark> | <mark>Cero o una ocurrencia.</mark> |
| <mark>`a*`</mark> | <mark>Cero o más.</mark> |
| <mark>`a+`</mark> | <mark>Una o más.</mark> |
| <mark>`(#PCDATA)`</mark> | <mark>Texto analizado.</mark> |
| <mark>`(#PCDATA\|b\|i)*`</mark> | <mark>Contenido mixto de texto y elementos indicados.</mark> |
| <mark>EMPTY</mark> | <mark>Sin contenido.</mark> |
| <mark>ANY</mark> | <mark>Contenido permitido según reglas de validez.</mark> |

| Tipo o declaración | Significado |
| --- | --- |
| <mark>CDATA</mark> | <mark>Valor de atributo textual.</mark> |
| <mark>ID</mark> | <mark>Identificador único de tipo ID en el documento.</mark> |
| <mark>IDREF / IDREFS</mark> | <mark>Referencia o lista de referencias a ID.</mark> |
| <mark>NMTOKEN / NMTOKENS</mark> | <mark>Token o lista de tokens de nombre.</mark> |
| <mark>(F1\|F2)</mark> | <mark>Enumeración de valores permitidos.</mark> |
| <mark>#REQUIRED</mark> | <mark>Atributo obligatorio.</mark> |
| <mark>#IMPLIED</mark> | <mark>Atributo opcional, sin valor predeterminado.</mark> |
| <mark>"valor"</mark> | <mark>Valor por defecto.</mark> |
| <mark>#FIXED "valor"</mark> | <mark>Valor fijo, también predeterminado si se omite.</mark> |

ID debe ser único; IDREF referencia un ID existente, sin restringir por sí solo el tipo de elemento. DTD no permite imponer directamente un rango numérico a `#PCDATA`.

### 6.2. XSD: tipos, restricciones y estructura

<mark><u>XSD</u> (XML Schema Definition) utiliza sintaxis XML y tipos de datos. XSD 1.0 es ampliamente soportado; XSD 1.1 añade aserciones `xs:assert` mediante XPath.</mark> Un tipo simple representa valores sin hijos ni atributos propios; un tipo complejo admite elementos, atributos y texto según su modelo.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:simpleType name="TipoNota">
    <xs:restriction base="xs:decimal">
      <xs:minInclusive value="0"/>
      <xs:maxInclusive value="10"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:simpleType name="TipoCentro">
    <xs:restriction base="xs:string">
      <xs:enumeration value="F1"/>
      <xs:enumeration value="F2"/>
    </xs:restriction>
  </xs:simpleType>

  <xs:complexType name="TipoAlumno">
    <xs:sequence>
      <xs:element name="nombre" type="xs:string"/>
      <xs:element name="nota" type="TipoNota"/>
    </xs:sequence>
    <xs:attribute name="id" type="xs:ID" use="required"/>
    <xs:attribute name="centro" type="TipoCentro" use="required"/>
  </xs:complexType>

  <xs:element name="alumnos">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="alumno" type="TipoAlumno"
                    minOccurs="1" maxOccurs="unbounded"/>
      </xs:sequence>
    </xs:complexType>
  </xs:element>
</xs:schema>
```

| Tipo simple incorporado | Valores de ejemplo |
| --- | --- |
| xs:string | Ana |
| xs:boolean | true, false, 1, 0 |
| xs:decimal | 8.5 |
| xs:integer / xs:int | Enteros; xs:int tiene rango de 32 bits con signo. |
| xs:nonNegativeInteger | Enteros mayores o iguales a cero. |
| xs:date / xs:dateTime | Fechas y fechas-hora en formato léxico XSD. |
| xs:ID / xs:IDREF | Identificador y referencia. |
| xs:anyURI | Identificador de recurso. |

| Compositor | Significado |
| --- | --- |
| <mark>xs:sequence</mark> | <mark>Elementos en orden declarado.</mark> |
| <mark>xs:choice</mark> | <mark>Una alternativa por ocurrencia del grupo.</mark> |
| <mark>xs:all</mark> | <mark>Elementos en cualquier orden, con restricciones de ocurrencia de la versión.</mark> |

| Atributo | Significado |
| --- | --- |
| <mark>minOccurs="0"</mark> | <mark>Elemento o partícula opcional.</mark> |
| <mark>maxOccurs="unbounded"</mark> | <mark>Sin límite superior declarado.</mark> |
| <mark>minOccurs / maxOccurs omitidos</mark> | <mark>Por defecto 1 y 1.</mark> |
| <mark>use="required"</mark> | <mark>Atributo obligatorio.</mark> |
| <mark>use="optional"</mark> | <mark>Atributo opcional, valor habitual por defecto.</mark> |
| <mark>use="prohibited"</mark> | <mark>Atributo prohibido en el contexto correspondiente.</mark> |
| <mark>default / fixed</mark> | <mark>Valor por defecto / fijo conforme al tipo y reglas de la declaración.</mark> |

| Faceta | Función |
| --- | --- |
| <mark>enumeration</mark> | <mark>Conjunto de valores permitidos.</mark> |
| <mark>pattern</mark> | <mark>Restricción léxica mediante expresión regular XSD</mark>; <mark>`[A-Z]{2}` expresa dos letras mayúsculas</mark> y <mark>`[0-9]{3}` tres dígitos</mark>. Las expresiones XSD tienen <mark>reglas propias, distintas de las de JavaScript</mark>. |
| <mark>length / minLength / maxLength</mark> | <mark>Longitud exacta o límites.</mark> |
| <mark>minInclusive / maxInclusive</mark> | <mark>Límites incluidos.</mark> |
| <mark>`xs:minExclusive` / `xs:maxExclusive`</mark> | <mark>Límites inferior / superior excluidos.</mark> |
| <mark>totalDigits / fractionDigits</mark> | <mark>Límites de dígitos totales y fraccionarios para tipos compatibles.</mark> |
| <mark>whiteSpace</mark> | <mark>Tratamiento de espacios según tipo y restricción.</mark> |

<mark>`minOccurs` y `maxOccurs` se aplican a partículas; `use` a atributos</mark>. <mark>En XSD 1.0, `xs:all` permite cualquier orden con cada elemento como máximo una vez y restricciones de ocurrencia del grupo</mark>. <mark>`xs:choice` admite una alternativa por ocurrencia</mark>. El esquema <mark>XSD admite notas de 0 a 10; la DTD no impone ese intervalo</mark>; la <mark>validez no implica necesariamente reglas de negocio completas</mark>.

### 6.3. Namespaces, reutilización e identidad

<mark>`targetNamespace` identifica el espacio de nombres al que pertenecen las declaraciones del esquema</mark>. <mark>`elementFormDefault="qualified"` exige que los elementos declarados localmente pertenezcan, por defecto, al espacio de nombres objetivo</mark>; <mark>`attributeFormDefault` establece esa regla de forma independiente para los atributos</mark>. En un documento XML, <mark>`xsi:schemaLocation` indica pares de espacio de nombres y ubicación sugerida del esquema</mark>, mientras que <mark>`xsi:noNamespaceSchemaLocation` indica una ubicación para un esquema sin espacio de nombres</mark>.

| Construcción | Función |
| --- | --- |
| <mark>`xs:include`</mark> | <mark>Incorpora esquemas de namespace compatible.</mark> |
| <mark>`xs:import`</mark> | <mark>Importa componentes de otro namespace.</mark> |
| <mark>`xs:extension`</mark> | <mark>Amplía un tipo base.</mark> |
| <mark>`xs:restriction`</mark> | <mark>Restringe valores o estructuras.</mark> |
| <mark>`xs:unique`</mark> | <mark>Unicidad de valores presentes.</mark> |
| <mark>`xs:key`</mark> | <mark>Presencia y unicidad de campos.</mark> |
| <mark>`xs:keyref`</mark> | <mark>Referencia a una clave declarada.</mark> |
| <mark>`mixed="true"`</mark> | <mark>Texto intercalado con elementos en tipo complejo.</mark> |
| <mark>`simpleContent`</mark> | <mark>Añade atributos a contenido simple conforme a sus reglas.</mark> |

| Criterio | DTD | XSD |
| --- | --- | --- |
| <mark>Sintaxis</mark> | <mark>Propia de DTD.</mark> | <mark>XML.</mark> |
| <mark>Tipos de datos</mark> | <mark>Limitados.</mark> | <mark>Amplios tipos y facetas.</mark> |
| <mark>Namespaces</mark> | <mark>Sin modelo de nombres expandidos.</mark> | <mark>Soporte integrado.</mark> |
| <mark>Cardinalidad</mark> | <mark>?, * y +.</mark> | <mark>Límites numéricos.</mark> |
| <mark>Identidad</mark> | <mark>ID e IDREF.</mark> | <mark>También key, unique y keyref.</mark> |

RELAX NG es otro lenguaje de esquemas; Schematron expresa reglas mediante aserciones, habitualmente XPath.

## 7. XPath

### 7.1. Expresiones y selección

<mark><u>XPath</u> (XML Path Language) selecciona nodos y calcula valores. XPath 1.0 emplea conjuntos de nodos, cadenas, números y booleanos. XPath 2.0 amplía tipos y secuencias; XPath 3.1 incorpora mapas y arrays. Las posiciones comienzan en 1, no en 0. Las rutas relativas parten del nodo de contexto.</mark>

| Expresión | Significado |
| --- | --- |
| <mark>`/`</mark> | <mark>Nodo raíz del documento, no necesariamente el elemento raíz.</mark> |
| <mark>`/alumnos/alumno`</mark> | <mark>Ruta absoluta de elementos.</mark> |
| <mark>alumno</mark> | <mark>Hijos alumno del contexto actual.</mark> |
| <mark>`//alumno`</mark> | <mark>Elementos alumno descendientes del documento, en esta expresión absoluta.</mark> |
| <mark>`. / ..`</mark> | <mark>Nodo actual / padre.</mark> |
| <mark>`@id`</mark> | <mark>Atributo id del contexto.</mark> |
| <mark>`* / @*`</mark> | <mark>Elementos / atributos cualesquiera del eje correspondiente.</mark> |
| <mark>`text()`</mark> | <mark>Nodos de texto del eje correspondiente.</mark> |
| <mark>`node()`</mark> | <mark>Nodos de cualquier tipo admitido por el eje.</mark> |
| <mark>`[expresión]`</mark> | <mark>Predicado que filtra la selección.</mark> |
| <mark>`a \| b`</mark> | <mark>Unión de conjuntos de nodos en XPath 1.0.</mark> |

| XPath 1.0 | Resultado |
| --- | --- |
| `/alumnos/alumno` | 3 elementos alumno. |
| `//alumno/@id` | A1, A2, A3. |
| `/alumnos/alumno[1]/nombre/text()` | Ana. |
| `/alumnos/alumno[last()]/nombre/text()` | Eva. |
| `//alumno[@centro='F1']/nombre/text()` | Ana, Luis. |
| `//alumno[nota >= 5]/nombre/text()` | Ana, Eva. |
| `//alumno[nota < 5]/@id` | A2. |
| `//alumno[@id='A3']/nota/text()` | 9. |
| `//alumno[@centro='F1' and nota >= 5]/@id` | A1. |
| `//alumno[@id='A1' or @id='A3']/@id` | A1, A3. |
| `//alumno[not(@centro='F1')]/@id` | A3. |
| `//alumno[position() mod 2 = 1]/@id` | A1, A3. |

`//alumno[1]` selecciona cada alumno que es primero entre los hijos alumno de su padre; `(//alumno)[1]` el primero global. En XPath 1.0 la comparación de conjuntos puede ser existencial: `//nota = 8` y `//nota != 8` pueden ser verdaderas simultáneamente.

### 7.2. Ejes y funciones

![Árbol XML con alumno central como nodo de contexto y ejemplos de los ejes parent, ancestor, child y following-sibling.](../../recursos/imagenes/xpath-ejes-arbol.svg)

| Eje | Dirección |
| --- | --- |
| <mark>child</mark> | <mark>Hijos.</mark> |
| <mark>parent</mark> | <mark>Padre.</mark> |
| <mark>descendant</mark> | <mark>Descendientes, sin incluir el propio nodo.</mark> |
| <mark>ancestor</mark> | <mark>Ancestros.</mark> |
| <mark>descendant-or-self</mark> | <mark>Descendientes y propio nodo.</mark> |
| <mark>ancestor-or-self</mark> | <mark>Ancestros y propio nodo.</mark> |
| <mark>following-sibling</mark> | <mark>Hermanos posteriores.</mark> |
| <mark>preceding-sibling</mark> | <mark>Hermanos anteriores.</mark> |
| <mark>`following / preceding`</mark> | <mark>Nodos posteriores / anteriores según definición del eje.</mark> |
| <mark>self</mark> | <mark>Nodo actual.</mark> |
| <mark>attribute</mark> | <mark>Atributos.</mark> |
| <mark>namespace</mark> | <mark>Nodos de namespace en XPath 1.0.</mark> |

| Expresión | Resultado |
| --- | --- |
| `count(/alumnos/alumno)` | 3 |
| `sum(//nota)` | 21 |
| `sum(//nota) div count(//nota)` | 7 |
| `count(//alumno[nota >= 5])` | 2 |
| `string(//alumno[1]/nombre)` | Ana |
| `contains('Programación', 'gram')` | true |
| `starts-with('A1', 'A')` | true |
| `substring('ABCDE', 2, 3)` | BCD |
| `normalize-space('  Ana  Luis  ')` | Ana Luis |
| `boolean(//alumno[@id='A9'])` | false |

<mark>Los atributos no son hijos en el modelo XPath. `preceding-sibling::alumno[1]` selecciona el hermano anterior inmediato de ese tipo (eje inverso). `div` divide; `mod` calcula módulo. `avg()` no existe en XPath 1.0, sí en versiones posteriores. En atributos XML se escapan `<` y `&` como `&lt;` y `&amp;`.</mark>

## 8. XSLT, XQuery y derivados de XML

### 8.1. XSL y transformación

<mark>XSL (Extensible Stylesheet Language) comprende XPath (selección), XSLT (XSL Transformations, transformación) y XSL-FO (Formatting Objects, formato paginado). XSLT puede transformar XML en HTML, XML o texto, no solo aplicar estilo. Existen XSLT 1.0, 2.0 y 3.0.</mark>

**Transformación XML**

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
    A["Documento XML"] --> C["Procesador XSLT<br/>· Evaluación XPath<br/>· Aplicación de plantillas"]
    B["Hoja XSLT"] --> C
    C --> F["Resultado<br/>HTML, XML o texto"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class C principal;
    class A,B categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Construcción XSLT 1.0 | Función |
| --- | --- |
| <mark>xsl:stylesheet / xsl:transform</mark> | <mark>Raíz de la hoja.</mark> |
| <mark>xsl:template match</mark> | <mark>Plantilla aplicable a nodos que coinciden con patrón.</mark> |
| <mark>xsl:apply-templates select</mark> | <mark>Procesa nodos seleccionados mediante plantillas.</mark> |
| <mark>xsl:value-of select</mark> | <mark>Genera el valor textual de una expresión; en 1.0, primer nodo de un conjunto convertido a cadena.</mark> |
| <mark>xsl:for-each select</mark> | <mark>Itera sobre nodos seleccionados.</mark> |
| <mark>xsl:sort</mark> | <mark>Ordena nodos; precede al contenido de iteración o aplicación.</mark> |
| <mark>xsl:if test</mark> | <mark>Genera contenido si la condición es verdadera.</mark> |
| <mark>xsl:choose / when / otherwise</mark> | <mark>Selección condicional.</mark> |
| xsl:variable / xsl:param | Vinculación de valor y parámetro. |
| xsl:call-template | Invoca una plantilla con nombre. |
| xsl:copy / xsl:copy-of | Copia superficial / copia de nodos o valor conforme a sus reglas. |
| xsl:attribute | Crea un atributo antes de generar contenido hijo. |
| xsl:output | Configura serialización de salida. |

`match` usa patrones; `select` y `test` expresiones XPath. `xsl:variable` no es variable mutable ordinaria. `class="{@centro}"` es plantilla de valor de atributo; `data-type="number"` en `xsl:sort` solicita orden numérico.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="html" encoding="UTF-8"/>

  <xsl:template match="/">
    <html lang="es">
      <head>
        <title>Alumnos aprobados</title>
      </head>
      <body>
        <h1>Alumnos aprobados</h1>
        <ul>
          <xsl:apply-templates select="alumnos/alumno[nota &gt;= 5]">
            <xsl:sort select="nota" data-type="number"
                      order="descending"/>
          </xsl:apply-templates>
        </ul>
      </body>
    </html>
  </xsl:template>

  <xsl:template match="alumno">
    <li>
      <xsl:value-of select="nombre"/>
      <xsl:text>: </xsl:text>
      <xsl:value-of select="nota"/>
    </li>
  </xsl:template>
</xsl:stylesheet>
```

La hoja selecciona aprobados y los ordena por nota descendente. `xsltproc aprobados.xsl alumnos.xml` ejecuta XSLT 1.0 si está instalado. `<?xml-stylesheet type="text/xsl" href="aprobados.xsl"?>` asocia una hoja en entornos compatibles.

### 8.2. XQuery y procesamiento

<mark>XQuery consulta y construye resultados de datos XML; XQuery 3.1 se apoya en XPath 3.1. FLWOR: for, let, where, order by, return.</mark>

```text
for $a in doc("alumnos.xml")/alumnos/alumno
where xs:decimal($a/nota) >= 5
order by xs:decimal($a/nota) descending
return <aprobado>{data($a/nombre)}</aprobado>
```

| Modelo de procesamiento | Característica |
| --- | --- |
| DOM | Construye árbol navegable y modificable en memoria. |
| SAX | Procesamiento por eventos push, adecuado para lectura secuencial. |
| StAX | Procesamiento pull; la aplicación solicita eventos. |
| XPath | Selección y evaluación de expresiones sobre modelo de datos. |
| XSLT | Transformación mediante plantillas y expresiones. |
| XQuery | Consultas y construcción de resultados. |

| API Java | Función |
| --- | --- |
| <mark>JAXP</mark> | <mark>Infraestructura de análisis, validación, XPath y transformación.</mark> |
| <mark>DocumentBuilder</mark> | <mark>Analiza documentos para obtener un DOM.</mark> |
| <mark>SAXParser</mark> | <mark>Analiza mediante eventos y manejadores.</mark> |
| <mark>XMLStreamReader</mark> | <mark>Lee eventos StAX bajo demanda.</mark> |
| <mark>Transformer</mark> | <mark>Transforma una fuente en un resultado; API TrAX de JAXP.</mark> |
| <mark>JAXB / Jakarta XML Binding</mark> | <mark>Vincula XML con clases del dominio.</mark> |

<mark>DOM construye un árbol; SAX emite eventos (push); StAX permite lectura secuencial controlada por la aplicación (pull).</mark> JAXB vincula objetos y XML; `xjc` genera clases desde esquemas. Desde JDK 11 requiere dependencias externas. En Java SE, `java.xml` contiene DOM, SAX, StAX, XPath y JAXP. Xerces procesa XML; Xalan transforma XSLT; Apache FOP procesa XSL-FO. En .NET, XmlReader lee secuencialmente; XmlDocument y XDocument ofrecen árbol; XmlSerializer vincula objetos.

### 8.3. Vocabularios y formatos

<mark>XHTML 1.0 reformula HTML 4 como XML; `application/xhtml+xml` se analiza con reglas XML, `text/html` con reglas HTML.</mark>

| Tecnología | Aplicación |
| --- | --- |
| SVG (Scalable Vector Graphics) | Gráficos vectoriales con elementos y atributos. |
| MathML | Representación de expresiones matemáticas. |
| RSS 2.0 / Atom | Sindicación y publicación de novedades. |
| SOAP / WSDL | Mensajes y descripción de servicios. |
| XSL-FO | Documentos de presentación paginada. |
| XLink / XPointer | Enlaces y referencias a fragmentos XML. |
| RDF/XML | Serialización XML de datos RDF. |
| XML Signature / XML Encryption | Firma y cifrado de datos XML. |
| ODF / OOXML | Formatos de documentos ofimáticos empaquetados con XML y otros recursos. |

| Formato o API adicional | Función |
| --- | --- |
| Jackson / Gson | Bibliotecas Java de tratamiento y vinculación JSON. |
| Jakarta JSON Processing (JSON-P) | API de análisis, generación y modelo de objetos JSON. |
| Jakarta JSON Binding (JSON-B) | Vinculación entre JSON y objetos Java. |
| Markdown / reStructuredText | Marcado ligero para documentación. |

SKOS (Simple Knowledge Organization System) es un vocabulario RDF para representar tesauros y otros esquemas de conceptos. RDF representa tripletas; OWL ontologías y SPARQL consulta grafos RDF. WebM es un contenedor multimedia. <mark>JSON (ECMA-404 y RFC 8259) representa objetos, arrays, cadenas, números, booleanos y null. Exige comillas dobles en claves y cadenas; no admite comentarios, comas finales, NaN ni Infinity.</mark> JSON Schema valida instancias JSON. YAML usa mapeos, secuencias e indentación; CSV representa datos tabulares. `btoa()` codifica octetos en Base64 y `atob()` decodifica; para Unicode arbitrario se convierten antes a bytes. Base64 no cifra.

## 9. Navegadores y JavaScript

### 9.1. Navegadores y motores

| Navegador | Renderizado | JavaScript |
| --- | --- | --- |
| Chrome / Chromium | Blink | V8 |
| Edge moderno | Blink | V8 |
| Firefox | Gecko | SpiderMonkey |
| Safari | WebKit | JavaScriptCore |

<mark>Los motores pueden variar según plataforma. El navegador analiza HTML (DOM) y CSS (CSSOM), calcula estilos y layout, pinta y compone la imagen. DevTools permite inspeccionar DOM, CSS, peticiones, consola, almacenamiento y rendimiento.</mark>

### 9.2. ECMAScript y sintaxis

<mark>JavaScript es un lenguaje de tipado dinámico basado en ECMAScript (ECMA-262). ECMAScript 2015 (ES6) introdujo `let`, `const`, clases, módulos, funciones flecha y promesas; ES2016 `**`; ECMAScript 2017 (ES2017) `async/await`; ES2020 `?.`, `??` y BigInt. El navegador añade APIs web; Node.js es un entorno de ejecución distinto. JavaScript no es Java.</mark>

| Tipo primitivo | Ejemplos |
| --- | --- |
| <mark>string</mark> | <mark>"Ana"</mark> |
| <mark>number</mark> | <mark>8, 8.5, NaN</mark> |
| <mark>bigint</mark> | <mark>123n</mark> |
| <mark>boolean</mark> | <mark>true, false</mark> |
| <mark>undefined</mark> | <mark>Variable sin valor asignado.</mark> |
| <mark>null</mark> | <mark>Ausencia explícita de valor.</mark> |
| <mark>symbol</mark> | <mark>Identificador simbólico único.</mark> |

| Expresión JavaScript | Resultado |
| --- | --- |
| `2 ** 3` | 8 |
| `7 % 3` | 1 |
| `5 / 2` | 2.5 |
| <mark>`1 + "2"`</mark> | <mark>"12"</mark> |
| <mark>`"5" - 2`</mark> | <mark>3</mark> |
| <mark>`Boolean("false")`</mark> | <mark>true</mark> |
| <mark>`0 == false`</mark> | <mark>true</mark> |
| <mark>`0 === false`</mark> | <mark>false</mark> |
| <mark>`0 \|\| 7`</mark> | <mark>7</mark> |
| `0 ?? 7` | 0 |
| `null ?? 7` | 7 |
| `typeof NaN` | "number" |
| `Number.isNaN(NaN)` | true |
| `3 << 1` | 6 |

<mark>`typeof null` devuelve `"object"` históricamente</mark>; <mark>`Array.isArray()` distingue arrays</mark>. <mark>`var` tiene ámbito de función/global y se inicializa a undefined antes de ejecutar su declaración</mark>; <mark>`let` y `const` tienen ámbito de bloque y zona muerta temporal: acceso previo a inicialización produce ReferenceError</mark>. <mark>`const` impide reasignar, no modificar propiedades del objeto</mark>. <mark>`==` permite coerción; `===` no</mark>. <mark>`??` usa alternativa solo con null o undefined</mark>; <mark>`?.` evita acceso a propiedades de valores nulos</mark>. <mark>`eval()` ejecuta código de cadena y no debe usarse con datos no confiables</mark>.

### 9.3. Funciones, objetos y arrays

<mark>Las funciones son valores de primera clase; una clausura conserva el entorno léxico. Las flechas no tienen `this` propio ni sirven como constructores; IIFE se ejecuta inmediatamente.</mark> Los objetos JavaScript se basan en prototipos. `for...of` recorre valores; `for...in` claves enumerables. Los arrays comienzan en 0.

| Método | Operación |
| --- | --- |
| <mark>push / pop</mark> | <mark>Añadir o extraer al final; modifican el array.</mark> |
| <mark>unshift / shift</mark> | <mark>Añadir o extraer al principio; modifican el array.</mark> |
| <mark>slice(inicio, fin)</mark> | <mark>Copia superficial de intervalo; fin excluido.</mark> |
| <mark>splice(inicio, cantidad, ...)</mark> | <mark>Elimina, inserta o reemplaza; modifica el array.</mark> |
| <mark>sort / reverse</mark> | <mark>Ordena o invierte el array original.</mark> |
| <mark>includes / indexOf</mark> | <mark>Comprueba presencia o localiza posición.</mark> |
| <mark>`find` / `findIndex`</mark> | <mark>Primer valor que cumple (o `undefined`) / su índice (o −1).</mark> |
| <mark>every / some</mark> | <mark>Todos o algún elemento cumplen una condición.</mark> |
| <mark>forEach</mark> | <mark>Ejecuta una función por elemento; no devuelve un array transformado.</mark> |
| <mark>join</mark> | <mark>Une representaciones en una cadena.</mark> |

| Método | Operación |
| --- | --- |
| <mark>`filter`</mark> | <mark>Nuevo array de elementos que cumplen condición.</mark> |
| <mark>`map`</mark> | <mark>Nuevo array de elementos transformados.</mark> |
| <mark>`reduce`</mark> | <mark>Acumula un resultado.</mark> |
| <mark>`Object.keys` / `Object.values` / `Object.entries`</mark> | <mark>Claves / valores / pares de propiedades propias enumerables con claves de cadena.</mark> |

`sort()` ordena por representación de cadena si no hay comparador; para números, `sort((a,b) => a-b)`. Map almacena pares clave-valor; Set valores únicos. `JSON.parse()` analiza JSON y `JSON.stringify()` serializa valores compatibles.

| Expresión regular ECMAScript | Significado |
| --- | --- |
| ^ / $ | Inicio / final según los modos aplicados. |
| [ABC] / [^ABC] | Clase de caracteres / clase negada. |
| x? / x* / x+ | Cero o uno / cero o más / uno o más. |
| x{2,4} | Entre dos y cuatro repeticiones. |
| (x) / (?:x) | Grupo de captura / grupo sin captura. |
| `a\|b` | Alternativa. |
| g / i / m / u | Indicadores global, insensible a mayúsculas, multilínea y Unicode. |

`RegExp.test()` devuelve booleano; `exec()` coincidencia o null. Los indicadores `g` y `y` pueden modificar `lastIndex`.

### 9.4. DOM y eventos

| API | Función |
| --- | --- |
| <mark>document.getElementById</mark> | <mark>Busca por identificador; devuelve elemento o null.</mark> |
| <mark>document.querySelector</mark> | <mark>Primer elemento que coincide con selector CSS.</mark> |
| <mark>document.querySelectorAll</mark> | <mark>NodeList estática de coincidencias.</mark> |
| <mark>document.createElement</mark> | <mark>Crea elemento.</mark> |
| <mark>nodeValue</mark> | <mark>Valor de un nodo de texto, comentario o atributo; en nodos de elemento devuelve null.</mark> |
| textContent | Consulta o establece el contenido textual de un nodo, incluido el de sus descendientes cuando corresponde. |
| innerHTML | Interpreta marcado; no debe recibir entradas no confiables sin tratamiento apropiado. |
| append / remove | Añade o elimina nodos. |
| classList | Manipula clases. |
| addEventListener | Registra un listener. |

| Propiedad o método | Resultado |
| --- | --- |
| <mark>document.documentElement</mark> | <mark>Elemento raíz.</mark> |
| <mark>parentNode / parentElement</mark> | <mark>Nodo padre / padre si es elemento.</mark> |
| <mark>childNodes / children</mark> | <mark>Nodos hijos / hijos elemento.</mark> |
| <mark>firstChild / firstElementChild</mark> | <mark>Primer nodo / primer elemento hijo.</mark> |
| <mark>getElementsByTagName / getElementsByClassName</mark> | <mark>HTMLCollection viva en el DOM HTML.</mark> |
| document.getElementsByName | NodeList viva de elementos con nombre correspondiente. |
| querySelectorAll | NodeList estática. |
| getAttribute / setAttribute | Lectura y escritura de atributos. |
| appendChild / removeChild | Inserción y eliminación de nodos. |

| Evento | Momento habitual |
| --- | --- |
| <mark>input</mark> | <mark>Cambio del valor por interacción.</mark> |
| <mark>change</mark> | <mark>Confirmación del cambio según el control.</mark> |
| <mark>focus / blur</mark> | <mark>Obtención / pérdida de foco; no burbujean.</mark> |
| <mark>focusin / focusout</mark> | <mark>Alternativas que burbujean.</mark> |
| <mark>keydown / keyup</mark> | <mark>Pulsación / liberación de tecla.</mark> |
| submit | Intento de envío de formulario conforme a las reglas de validación. |
| DOMContentLoaded | Análisis de documento y ejecución de scripts diferidos pertinentes completados. |
| load | Carga completada del recurso correspondiente. |

<mark>`textContent` inserta texto; `innerHTML` interpreta marcado y requiere tratamiento de datos no confiables. `childNodes` incluye nodos de texto; `children` solo elementos. Los atributos no son hijos ordinarios.</mark>

```javascript
// Con los elementos #mostrar y #salida ya presentes.
const boton = document.querySelector("#mostrar");
boton.addEventListener("click", () => {
  document.querySelector("#salida").textContent = "Hola";
});
```

<mark>La propagación distingue captura, destino y burbujeo. `event.target` identifica el objetivo; `currentTarget` el nodo cuyo listener se ejecuta. `preventDefault()` cancela la acción predeterminada si es cancelable; `stopPropagation()` detiene propagación; `stopImmediatePropagation()` también los listeners posteriores del mismo nodo.</mark> La delegación registra un listener en un ancestro. Los eventos de ratón incluyen mouseover/out, mouseenter/leave (no burbujean), mousedown/up y click; los manejadores HTML anteponen `on`. Drag and Drop usa `draggable`, dragstart, dragenter, dragover y drop; se suele cancelar dragover para admitir soltar.

### 9.5. Scripts y asincronía

| Forma de carga | Comportamiento habitual |
| --- | --- |
| <mark>script clásico externo sin atributos</mark> | <mark>Puede bloquear análisis hasta descarga y ejecución.</mark> |
| <mark>defer</mark> | <mark>Descarga en paralelo y ejecución tras análisis, antes de DOMContentLoaded, en orden documental.</mark> |
| <mark>async</mark> | <mark>Descarga en paralelo y ejecución cuando esté listo, sin garantizar orden entre scripts.</mark> |
| <mark>type="module"</mark> | <mark>Módulo ECMAScript; ejecución diferida por defecto y ámbito de módulo.</mark> |

<mark>`import` y `export` comparten miembros entre módulos. El event loop ejecuta tareas y microtareas; las reacciones de promesas se ejecutan después del código síncrono actual. Una Promise puede estar pending, fulfilled o rejected.</mark>

| Método | Comportamiento |
| --- | --- |
| <mark>`then` / `catch` / `finally`</mark> | <mark>Cumplimiento / rechazo / finalización.</mark> |
| <mark>`Promise.all`</mark> | <mark>Devuelve todos los valores en orden de entrada o rechaza cuando alguna promesa rechaza.</mark> |
| <mark>`Promise.allSettled`</mark> | <mark>Espera todos los resultados y devuelve en orden de entrada los estados con su valor o causa de rechazo.</mark> |
| <mark>`Promise.race`</mark> | <mark>Adopta el primer cumplimiento o rechazo. Con un iterable vacío queda pendiente.</mark> |
| <mark>`Promise.any`</mark> | <mark>Se cumple con el primer resultado satisfactorio. Rechaza con `AggregateError` si todas las promesas rechazan o el iterable está vacío.</mark> |

<mark>`async` devuelve promesa; `await` suspende la continuación de la función. El rechazo de una promesa combinada no cancela otras operaciones.</mark>

```javascript
console.log("A");
Promise.resolve().then(() => console.log("B"));
console.log("C");
```

Salida: A, C, B.

### 9.6. AJAX y APIs del navegador

<mark>AJAX (Asynchronous JavaScript and XML) actualiza interfaz mediante solicitudes asíncronas, sin exigir XML. Fetch (estándar WHATWG) no rechaza automáticamente ante HTTP 404 o 500; se comprueba `response.ok`. Axios es una biblioteca HTTP.</mark>

```javascript
async function consultar(id) {
  const respuesta = await fetch(
    "/api/alumnos/" + encodeURIComponent(id)
  );

  if (!respuesta.ok) {
    throw new Error("HTTP " + respuesta.status);
  }

  return await respuesta.json();
}
```

<mark>XMLHttpRequest (XHR) utiliza `open()`, `send()` y eventos como `onreadystatechange`. `status` es código HTTP; `readyState` indica progreso. El estado 2 (HEADERS_RECEIVED) indica que se han recibido las cabeceras:</mark>

| readyState | Constante | Significado |
| ---: | --- | --- |
| <mark>0</mark> | <mark>UNSENT</mark> | <mark>Sin inicializar.</mark> |
| <mark>1</mark> | <mark>OPENED</mark> | <mark>open ejecutado.</mark> |
| <mark>2</mark> | <mark>HEADERS_RECEIVED</mark> | <mark>Cabeceras recibidas.</mark> |
| <mark>3</mark> | <mark>LOADING</mark> | <mark>Recepción de contenido.</mark> |
| <mark>4</mark> | <mark>DONE</mark> | <mark>Operación finalizada, con éxito o fallo.</mark> |

| Mecanismo | Característica |
| --- | --- |
| <mark>Cookies</mark> | <mark>Datos asociados al contexto HTTP; envío según dominio, ruta y atributos.</mark> |
| <mark>localStorage</mark> | <mark>Pares clave-valor persistentes por origen, sujetos a políticas del navegador.</mark> |
| <mark>sessionStorage</mark> | <mark>Pares clave-valor por origen y contexto de navegación de nivel superior.</mark> |
| <mark>IndexedDB</mark> | <mark>Base de datos local asíncrona de objetos.</mark> |
| <mark>Cache API</mark> | <mark>Almacenamiento explícito de solicitudes y respuestas.</mark> |
| <mark>Service Worker</mark> | <mark>Se ejecuta en segundo plano y puede interceptar peticiones. Carece de acceso directo al DOM de la página.</mark> |

| Otras APIs web | Finalidad |
| --- | --- |
| Geolocation | Localización, sujeta a permisos y contexto seguro. |
| File / FileReader | Acceso a archivos seleccionados o entregados por mecanismos admitidos. |
| Drag and Drop | Interacción de arrastre y transferencia de datos. |
| Canvas | Dibujo programable. |
| Web Workers | Ejecución en trabajadores separados; mensajes mediante postMessage. |
| WebSocket / EventSource | Comunicación persistente bidireccional / eventos SSE. |

Cookies HttpOnly no son accesibles mediante scripts ordinarios; Secure limita envío al canal seguro; SameSite restringe determinados envíos entre sitios. localStorage no es almacén seguro de secretos. IndexedDB ofrece índices; Service Worker intercepta determinadas peticiones y usa Cache API. Web Workers ejecutan tareas sin acceso directo al DOM de la página; se comunican mediante mensajes. Modernizr detecta capacidades; un polyfill implementa capacidades ausentes dentro de los límites del entorno.

## 10. Desarrollo en servidor y lenguajes de script

### 10.1. Entornos y lenguajes

<mark>El back-end enruta, valida, autoriza, aplica reglas y accede a datos. Puede devolver HTML o representaciones de API. CGI (Common Gateway Interface) conecta servidor web y programas externos. FastCGI reutiliza procesos. Los lenguajes de script pueden interpretarse, compilarse a bytecode o usar JIT; script no significa necesariamente ausencia de compilación.</mark>

| Tecnología | Contexto |
| --- | --- |
| CGI | Interfaz histórica entre servidor y programa externo. |
| FastCGI | Mantiene procesos para atender múltiples solicitudes. |
| PHP | Lenguaje frecuente en servidor; ejecución mediante intérprete y entorno web. |
| Servlet / JSP / Jakarta Faces | Componentes y vistas Java. |
| ASP.NET Core / Razor | Aplicaciones web .NET. |
| Python | WSGI / ASGI; Django, Flask o FastAPI. |
| JavaScript / TypeScript | Node.js y otros runtimes; frameworks como Express. |
| Ruby | Frameworks como Ruby on Rails, que aplica la arquitectura MVC. |
| Go (Golang) | Lenguaje compilado de propósito general, utilizado en servidores HTTP, servicios concurrentes y herramientas de infraestructura. |

| Lenguaje | Rasgos y uso web |
| --- | --- |
| JavaScript | Cliente y servidor; objetos, eventos y asincronía. |
| TypeScript | Extiende JavaScript con tipos estáticos; se transforma en JavaScript. |
| PHP | Servidor, integración con plantillas y datos. |
| Python | Servidor, automatización y APIs. |
| Ruby | Servidor y automatización. |
| Perl | Procesamiento de texto y CGI histórico. |
| VBScript | Scripting histórico de Microsoft; no es una opción web moderna multiplataforma. |

TypeScript añade tipos estáticos a JavaScript y `tsc` transforma sus fuentes. En una unión discriminada, comprobar una propiedad con valores literales como `ok: true` y `ok: false` permite acotar las variantes y el tipo de sus demás propiedades dentro de cada rama. Las interfaces TypeScript no validan por sí solas datos de ejecución.

Python usa sangría para bloques, listas indexadas desde cero, diccionarios por clave y comprensiones de lista. Beautiful Soup analiza HTML/XML, openpyxl trabaja con libros XLSX y Keras se usa en aprendizaje profundo. Bash y PowerShell se usan principalmente en automatización.

### 10.2. Ecosistemas, herramientas y pilas

| Lenguaje | Gestor o sistema de paquetes | Frameworks |
| --- | --- | --- |
| PHP | Composer, composer.json | Laravel, Symfony |
| Ruby | RubyGems, Bundler, Gemfile | Rails |
| Python | pip, PyPI, pyproject.toml y requirements | Django, Flask, FastAPI |
| Perl | CPAN y clientes asociados | Catalyst |
| JavaScript | npm, Yarn, package.json | Express y otros |

| Herramienta de front-end | Función |
| --- | --- |
| npm / Yarn | Gestión de dependencias y ejecución de tareas definidas. |
| Bower | Gestor histórico de dependencias front-end. |
| Gulp / Grunt | Automatización de tareas. |
| Yeoman | Generación de estructuras de proyectos. |
| Webpack / Rollup / Parcel / Vite | Empaquetado o herramientas de construcción y desarrollo. |
| Babel / TypeScript | Transformación de código fuente. |
| Pug / Handlebars / Mustache | Generación mediante plantillas. |
| ESLint | Análisis estático de reglas de código. |
| Jest / Mocha / Jasmine | Pruebas de código JavaScript. |

| Pila | Componentes característicos |
| --- | --- |
| <mark>LAMP</mark> | <mark>Linux, Apache, MySQL/MariaDB, PHP habitualmente.</mark> |
| <mark>LEMP</mark> | <mark>Linux, Nginx, MySQL/MariaDB, PHP habitualmente.</mark> |
| <mark>WAMP / MAMP</mark> | <mark>Entorno equivalente en Windows / macOS.</mark> |
| <mark>XAMPP</mark> | <mark>Distribución multiplataforma con Apache, MariaDB, PHP y Perl.</mark> |
| <mark>MEAN</mark> | <mark>MongoDB, Express, Angular y Node.js.</mark> |
| <mark>MERN</mark> | <mark>MongoDB, Express, React, Node.js.</mark> |
| <mark>MEVN</mark> | <mark>MongoDB, Express, Vue, Node.js.</mark> |

<mark>Un gestor instala dependencias; los lockfiles registran versiones resueltas. Transpilar transforma código fuente; minificar reduce su representación y empaquetar agrupa módulos.</mark> Una biblioteca se invoca desde la aplicación; un framework puede dirigir el flujo. MongoDB almacena BSON. [MVC y MVVM](tema-04.md#961-principales-patrones-arquitectónicos) separan presentación y negocio: MVC utiliza un controlador; MVVM, un modelo de vista. WordPress, Joomla y Drupal son CMS; Moodle es una plataforma de aprendizaje; PrestaShop, comercio electrónico.

### 10.3. PHP: sintaxis y datos

<mark>PHP se ejecuta normalmente en servidor. Las variables llevan `$`; las comillas dobles permiten interpolación y las simples no; `.` concatena cadenas; `===` compara tipo y valor; `<=>` devuelve entero negativo, cero o positivo.</mark> Los arrays son mapas ordenados con claves enteras o cadenas. `foreach ($array as $clave => $valor)` recorre pares. `&` en un parámetro permite paso por referencia.

| Función | Operación |
| --- | --- |
| <mark>sort / rsort</mark> | <mark>Ordenación por valor, reasignando índices.</mark> |
| <mark>asort / arsort</mark> | <mark>Ordenación por valor, conservando claves.</mark> |
| <mark>ksort / krsort</mark> | <mark>Ordenación por clave.</mark> |
| <mark>isset</mark> | <mark>Comprueba si existe y no es null.</mark> |
| <mark>count</mark> | <mark>Número de elementos.</mark> |

| Superglobal | Información |
| --- | --- |
| <mark>$_GET / $_POST</mark> | <mark>Parámetros de consulta / datos de formulario POST según codificación.</mark> |
| <mark>$_FILES</mark> | <mark>Información de archivos enviados.</mark> |
| <mark>$_COOKIE</mark> | <mark>Cookies recibidas.</mark> |
| <mark>$_SESSION</mark> | <mark>Datos de sesión tras su inicialización correspondiente.</mark> |
| <mark>$_SERVER</mark> | <mark>Información de servidor y petición.</mark> |
| <mark>$_REQUEST</mark> | <mark>Combinación dependiente de configuración; no sustituye elegir origen explícito.</mark> |

```php
<?php
$nombre = $_GET["nombre"] ?? "Alumno";
if (!is_string($nombre)) {
    http_response_code(400);
    exit("Nombre inválido");
}
$seguro = htmlspecialchars($nombre, ENT_QUOTES, "UTF-8");
?>
<!DOCTYPE html>
<html lang="es">
  <head>
    <meta charset="utf-8">
    <title>Saludo</title>
  </head>
  <body>
    <p>Hola, <?= $seguro ?></p>
  </body>
</html>
```

`htmlspecialchars()` escapa caracteres relevantes en texto HTML según opciones; no sustituye validación. `php://input` permite leer cuerpo bruto; `json_decode()` analiza JSON, que no se incorpora automáticamente a `$_POST`. `getallheaders()` obtiene cabeceras según entorno. `preg_match()` devuelve 1, 0 o false ante error.

En PHP, `include` incorpora y ejecuta un archivo; si no puede cargarlo, emite una advertencia. `require` provoca un error en ese caso. `include_once` y `require_once` evitan volver a incluir el mismo archivo. <mark>Desde PHP 8, `$cliente?->getNombre()` devuelve `null` si `$cliente` es `null`. `strlen()` cuenta bytes; `substr()` extrae un fragmento; `strpos()` devuelve la posición de la primera coincidencia o `false`.</mark> Una coincidencia inicial produce `0`, por lo que la ausencia se comprueba con `=== false`. `trim()`, `ltrim()` y `rtrim()` recortan caracteres en ambos extremos, al inicio o al final, respectivamente.

### 10.4. Clases, acceso a datos e infraestructura PHP

<mark>PHP admite herencia simple de clases, interfaces y traits. `__construct` es constructor; `$this->` accede a miembros de instancia; `::` a miembros estáticos y constantes según contexto. `insteadof` resuelve conflictos de traits y `as` crea alias.</mark> Precedencia: método de clase, trait, heredado. Métodos mágicos: `__get`, `__set`, `__call`, `__destruct`; `spl_autoload_register()` registra cargadores.

| Tecnología o función | Finalidad |
| --- | --- |
| MySQLi | Acceso procedural u orientado a objetos a MySQL. |
| `mysqli_connect()` | Conectar. |
| `mysqli_query()` | Ejecutar sentencia; SELECT devuelve resultado si tiene éxito. |
| `mysqli_fetch_assoc()` | Siguiente fila como array asociativo. |
| PDO | Interfaz de acceso a distintos motores mediante drivers. |
| mod_php | PHP en procesos Apache. |
| PHP-FPM | FastCGI Process Manager: pools de procesos PHP; recibe FastCGI. |

Se emplean sentencias preparadas para entradas externas. Laravel usa Eloquent como ORM y Symfony puede integrar Doctrine. Migraciones versionan esquema, seeders insertan datos iniciales y factories crean datos de prueba. Artisan es la CLI de Laravel; `php artisan migrate` ejecuta migraciones pendientes. `ShouldBroadcast` identifica eventos para difusión a clientes.

## 11. Desarrollo multiplataforma y multidispositivo

### 11.1. Modelos y frameworks

| Modelo | Características |
| --- | --- |
| <mark>Web tradicional</mark> | <mark>Acceso desde navegador y URL; instalación no necesaria.</mark> |
| <mark>PWA</mark> | <mark>Aplicación web con capacidades progresivas según navegador y plataforma.</mark> |
| <mark>Nativa</mark> | <mark>Utiliza SDK y APIs específicos de plataforma.</mark> |
| <mark>Híbrida</mark> | <mark>Interfaz web dentro de un contenedor nativo.</mark> |
| <mark>Multiplataforma</mark> | <mark>Comparte parte de código o lógica entre plataformas, con adaptaciones.</mark> |

<mark>PWA (Progressive Web Application) puede utilizar manifiesto, Service Worker y caché para instalación y funciones offline según plataforma. Service Worker requiere contexto seguro salvo excepciones de desarrollo local. Angular (desde versión 2) usa TypeScript; AngularJS 1.x usa JavaScript. React es una biblioteca de UI; Vue, un framework progresivo.</mark>

Angular incorpora componentes, inyección de dependencias y bloques de control en las plantillas. El bloque `@if (...)` muestra contenido cuando se cumple una condición.

| Tecnología | Característica |
| --- | --- |
| <mark>Ionic</mark> | <mark>Componentes web para interfaces con diseño móvil.</mark> |
| <mark>Capacitor / Apache Cordova</mark> | <mark>Ejecutan la interfaz web en una vista integrada (WebView). Los complementos exponen funciones nativas, como la cámara, a JavaScript.</mark> |
| <mark>Flutter</mark> | <mark>Framework multiplataforma de Google con Dart.</mark> |
| <mark>NativeScript</mark> | <mark>Interfaces nativas para móviles mediante JavaScript o TypeScript.</mark> |
| <mark>React Native</mark> | <mark>Interfaces nativas mediante JavaScript/TypeScript.</mark> |
| <mark>.NET MAUI</mark> | <mark>Desarrollo multiplataforma .NET.</mark> |
| <mark>Material Design</mark> | <mark>Sistema de diseño de Google, no lenguaje.</mark> |

Web Push, APNs y FCM entregan notificaciones sujetas a permisos y restricciones; no requieren polling periódico del servidor de aplicación.

### 11.2. Adaptación y calidad

<mark>El [diseño adaptable](#44-responsive-y-animación) considera también la entrada, la orientación y la densidad. Progressive enhancement parte de una función básica y añade capacidades; graceful degradation mantiene una alternativa si fallan.</mark> Se prefiere detectar capacidades concretas a inferirlas del agente de usuario. Imágenes adaptables, carga diferida, compresión y menos recursos bloqueantes mejoran el rendimiento.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [WHATWG: HTML Living Standard](https://html.spec.whatwg.org/).
- [WHATWG: DOM Standard](https://dom.spec.whatwg.org/).
- [WHATWG: Fetch Standard](https://fetch.spec.whatwg.org/).
- [W3C: CSS Snapshot](https://www.w3.org/TR/CSS/).
- [W3C: Selectors Level 4](https://www.w3.org/TR/selectors-4/).
- [W3C: CSS Cascading and Inheritance Level 5](https://www.w3.org/TR/css-cascade-5/).
- [W3C: CSS Box Model Level 3](https://www.w3.org/TR/css-box-3/).
- [W3C: CSS Flexible Box Layout Module Level 1](https://www.w3.org/TR/css-flexbox-1/).
- [W3C: CSS Grid Layout Module Level 1](https://www.w3.org/TR/css-grid-1/).
- [W3C: Media Queries Level 4](https://www.w3.org/TR/mediaqueries-4/).
- [W3C: XML 1.0](https://www.w3.org/TR/xml/).
- [W3C: XML 1.1](https://www.w3.org/TR/xml11/).
- [W3C: Namespaces in XML 1.0](https://www.w3.org/TR/xml-names/).
- [W3C: XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/).
- [W3C: XML Schema 1.0, tipos de datos](https://www.w3.org/TR/xmlschema-2/).
- [W3C: XML Schema 1.1, estructuras](https://www.w3.org/TR/xmlschema11-1/).
- [W3C: XPath 1.0](https://www.w3.org/TR/xpath-10/).
- [W3C: XPath 3.1](https://www.w3.org/TR/xpath-31/).
- [W3C: XSLT 1.0](https://www.w3.org/TR/xslt-10/).
- [W3C: XSLT 3.0](https://www.w3.org/TR/xslt-30/).
- [W3C: XQuery 3.1](https://www.w3.org/TR/xquery-31/).
- [W3C: XSL](https://www.w3.org/TR/xsl11/).
- [W3C: XHTML 1.0](https://www.w3.org/TR/xhtml1/).
- [W3C: SVG](https://www.w3.org/TR/SVG2/).
- [W3C: MathML](https://www.w3.org/TR/mathml-core/).
- [IETF: RFC 4287, Atom](https://www.rfc-editor.org/rfc/rfc4287).
- [IETF: RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259).
- [ECMA International: ECMAScript, ECMA-262](https://tc39.es/ecma262/).
- [Microsoft: TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html).
- [PHP: manual oficial](https://www.php.net/manual/es/).
- [Node.js: documentación](https://nodejs.org/docs/latest/api/).
- [W3C: Service Workers](https://www.w3.org/TR/service-workers/).
- [Apache Software Foundation — Arquitectura de Cordova](https://cordova.apache.org/docs/en/latest/guide/overview/).
- [Capacitor — Comunicación con el WebView mediante complementos](https://capacitorjs.com/docs/v8/basics/using-plugins).
- [W3C: Web Application Manifest](https://www.w3.org/TR/appmanifest/).
- [W3C: validación de marcado](https://validator.w3.org/).
- [W3C: validación CSS](https://jigsaw.w3.org/css-validator/).
- [WHATWG: XMLHttpRequest Standard](https://xhr.spec.whatwg.org/).
- [Oracle: módulo java.xml de Java SE 17](https://docs.oracle.com/en/java/javase/17/docs/api/java.xml/module-summary.html).
- [Jakarta EE: XML Binding](https://jakarta.ee/specifications/xml-binding/).
- [ECMA International: ECMA-404, JSON](https://ecma-international.org/publications-and-standards/standards/ecma-404/).
- [PHP: traits](https://www.php.net/manual/es/language.oop5.traits.php).
- [PHP: FastCGI Process Manager](https://www.php.net/manual/es/install.fpm.php).
- [Schema.org: vocabularios](https://schema.org/).
- [WHATWG: HTML, manejadores de eventos](https://html.spec.whatwg.org/multipage/webappapis.html#event-handlers).
- [W3C: CSS Values and Units, nivel 3](https://www.w3.org/TR/css3-values/).
- [PHP: MySQLi](https://www.php.net/manual/es/book.mysqli.php).
- [PHP: preg_match](https://www.php.net/manual/es/function.preg-match.php).
- [WHATWG: HTML Drag and Drop](https://html.spec.whatwg.org/multipage/dnd.html).
- [W3C: RDF](https://www.w3.org/RDF/).
- [W3C: OWL](https://www.w3.org/OWL/).
- [W3C: SPARQL](https://www.w3.org/TR/sparql11-overview/).
- [Laravel: broadcasting](https://laravel.com/docs/broadcasting).
- [Google — Material Design](https://m3.material.io/).
- [W3C — Diferencias HTML5 respecto a HTML4](https://www.w3.org/TR/html5-diff/).
- [Python — Estructuras de datos](https://docs.python.org/es/3/tutorial/datastructures.html).
- [Angular — Documentación](https://angular.dev/).
- [Angular — Control de flujo en plantillas](https://angular.dev/guide/templates/control-flow).
- [Bootstrap — Sistema de rejilla](https://getbootstrap.com/docs/5.3/layout/grid/).
- [Go — Documentación](https://go.dev/doc/).
- [Redux: conceptos y flujo de datos](https://redux.js.org/tutorials/fundamentals/part-2-concepts-data-flow).
- [W3C: SKOS Primer](https://www.w3.org/TR/skos-primer/).
- [NativeScript: documentación](https://docs.nativescript.org/).
- [PHP: strpos](https://www.php.net/manual/es/function.strpos.php).
- [PHP: sintaxis de objetos y operador nullsafe](https://www.php.net/manual/es/language.oop5.basic.php).
