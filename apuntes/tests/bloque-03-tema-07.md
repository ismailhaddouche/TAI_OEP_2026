# Test III.7. Aplicaciones web. Desarrollo web front-end y en servidor, multiplataforma y multidispositivo. Lenguajes: HTML, XML y sus derivaciones. Navegadores y lenguajes de programación web. Lenguajes de script.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Un encabezado debe desplazarse normalmente hasta alcanzar el umbral `top`, quedar adherido y no salir de los límites establecidos por su bloque contenedor. Seleccione el valor de `position` apropiado.

- a) `sticky`
- b) `fixed`
- c) `absolute`
- d) `static`

**2.** ¿Qué comando del compilador de TypeScript transforma fuentes TypeScript a JavaScript?

- a) `node-gyp`
- b) `npm init`
- c) `tsc`
- d) `eslint`

**3.** En un esquema XSD solo se permiten valores expresamente enumerados. Indique la faceta que permite declarar cada uno como un valor individual, en lugar de describirlos mediante una expresión regular.

- a) `xs:totalDigits`
- b) `xs:enumeration`
- c) `xs:pattern`
- d) `xs:whiteSpace`

**4.** Se quiere recorrer un objeto JavaScript como una lista de pares `[clave, valor]`, considerando solo sus propiedades propias enumerables con claves de cadena. La operación adecuada es:

- a) `Object.assign()`
- b) `Object.entries()`
- c) `Object.values()`
- d) `Object.keys()`

**5.** De varias promesas de entrada, la primera en completarse se rechaza. Interesa obtener el valor de la primera que se cumpla, sin fallar mientras aún pueda cumplirse alguna. Seleccione el método.

- a) `Promise.any()`
- b) `Promise.race()`
- c) `Promise.allSettled()`
- d) `Promise.all()`

**6.** Una imagen se agrupa en un elemento `figure` y debe tener un texto que actúe como su leyenda. El elemento que representa esa leyenda es:

- a) `figcaption`
- b) `caption`
- c) `legend`
- d) `summary`

**7.** ¿Qué atributo XSD permite texto intercalado con elementos en un tipo complejo según su modelo de contenido?

- a) `nillable="true"`
- b) `mixed="true"`
- c) `use="required"`
- d) `abstract="true"`

**8.** ¿Qué compositor XSD 1.0 permite elementos en cualquier orden, sujeto a las restricciones de ocurrencia de esa versión?

- a) `xs:sequence`
- b) `xs:all`
- c) `xs:restriction`
- d) `xs:choice`

**9.** En un documento XML se necesita incluir texto con caracteres de marcado ordinarios, sin que estos se interpreten como marcado. Señale la construcción apropiada.

- a) CDATA.
- b) ATTLIST.
- c) DOCTYPE.
- d) NAMESPACE.

**10.** Una expresión XPath 1.0 debe transformar la cadena «  uno   dos  » en «uno dos», eliminando espacios en los extremos y reduciendo los consecutivos. Indique la función adecuada.

- a) `concat()`
- b) `normalize-space()`
- c) `substring()`
- d) `translate()`

**11.** Para marcar semánticamente el contenido dominante del cuerpo de una página, excluyendo cabeceras y pies generales, se utiliza el elemento HTML:

- a) `section`
- b) `main`
- c) `footer`
- d) `header`

**12.** ¿Qué tipo de atributo DTD permite identificar de forma única un elemento dentro del documento válido?

- a) `CDATA`
- b) `ID`
- c) `NMTOKENS`
- d) `IDREF`

**13.** El array `datos` debe conservar su identidad, pero hay que reemplazar dos elementos consecutivos a partir de un índice. Seleccione el método que cambia el array original.

- a) `slice()`
- b) `splice()`
- c) `concat()`
- d) `map()`

**14.** ¿Qué declaración DTD define los atributos de un tipo de elemento?

- a) `ATTLIST`
- b) `ENTITY`
- c) `NOTATION`
- d) `ELEMENT`

**15.** Una aplicación web necesita interceptar determinadas peticiones de red dentro de su ámbito y decidir por programa cuándo servir recursos almacenados en caché. Indique el componente que ofrece esa capacidad.

- a) Dedicated Worker.
- b) Service Worker.
- c) WebSocket.
- d) CSSOM.

**16.** Una cuadrícula CSS debe declarar tres columnas explícitas de tamaños definidos. Seleccione la propiedad que permite especificar esas pistas.

- a) `grid-template-columns`
- b) `grid-auto-flow`
- c) `justify-items`
- d) `grid-column-end`

**17.** ¿Qué extensión PHP permite acceder a MySQL mediante una interfaz procedural u orientada a objetos?

- a) DOM.
- b) MySQLi.
- c) PDO_PGSQL.
- d) OpenSSL.

**18.** Se desea ofrecer sugerencias en un campo `input`, sin sustituir el campo por una lista de selección. Para vincularlas mediante el atributo `list` se utiliza:

- a) `optgroup`
- b) `output`
- c) select exclusivamente
- d) `datalist`

**19.** ¿Qué motor de JavaScript utiliza habitualmente Chromium?

- a) SpiderMonkey.
- b) JavaScriptCore.
- c) V8.
- d) Gecko.

**20.** En un manejador de eventos no pasivo, ¿qué método de `Event` cancela la acción predeterminada de un evento cancelable?

- a) `stopPropagation()`
- b) `stopImmediatePropagation()`
- c) `dispatchEvent()`
- d) `preventDefault()`

**21.** ¿Qué organismo mantiene HTML Living Standard?

- a) ECMA International.
- b) WHATWG.
- c) OMG.
- d) IETF.

**22.** ¿Qué norma especifica el lenguaje ECMAScript?

- a) ECMA-335.
- b) ECMA-376.
- c) ECMA-404.
- d) ECMA-262.

**23.** ¿En qué estado de XMLHttpRequest están disponibles por primera vez el estado HTTP y las cabeceras de la respuesta?

- a) 1 (OPENED).
- b) 2 (HEADERS_RECEIVED).
- c) 4 (DONE).
- d) 3 (LOADING).

**24.** ¿Qué especificación describe los selectores CSS de nivel 4?

- a) Selectors Level 4.
- b) CSS Grid Layout Level 1.
- c) Media Queries Level 4.
- d) CSS Box Model Level 3.

**25.** ¿Qué declaración activa el modo estándar en un documento HTML moderno sin referenciar una DTD?

- a) `<!DOCTYPE XML>`
- b) `<?html version="5"?>`
- c) `<!DOCTYPE html>`
- d) `<meta http-equiv="doctype">`

**26.** En JavaScript, `contador` puede contener cero, que es un valor válido. Se necesita elegir un valor alternativo solo si contiene `null` o `undefined`. Seleccione el operador apropiado.

- a) `?:`
- b) ?.
- c) `===`
- d) `??`

**27.** ¿Qué faceta XSD fija un límite superior excluido?

- a) `xs:maxLength`
- b) `xs:maxExclusive`
- c) `xs:minExclusive`
- d) `xs:maxInclusive`

**28.** Se escribe un selector para los elementos `li` que son hijos directos de `ul`, sin incluir los que están más abajo en el árbol. Indique el combinador que debe ir entre ambos selectores.

- a) `+`
- b) `~`
- c) `>`
- d) Espacio en blanco.

**29.** Una página debe asociar un archivo de subtítulos a un vídeo. El elemento HTML destinado a incorporar ese tipo de pista temporizada es:

- a) `source`
- b) `track`
- c) `picture`
- d) `caption`

**30.** ¿Qué versión de XPath incorporó tanto mapas como arrays a su modelo de datos?

- a) XPath 3.1.
- b) XPath 2.0.
- c) XPath 1.0.
- d) XPath 3.0.

**31.** Dentro del ámbito de una restricción de identidad XSD, todos los campos seleccionados para la identificación deben estar presentes y sus valores combinados deben ser únicos. Señale la restricción que exige ambas condiciones.

- a) `xs:assert`
- b) `xs:unique`
- c) `xs:key`
- d) `xs:keyref`

**32.** En un grupo XSD se declaran varias partículas alternativas. Cada ocurrencia del grupo admite una de ellas, en lugar de exigir la secuencia completa. Seleccione el compositor.

- a) `xs:complexContent`
- b) `xs:all`
- c) `xs:sequence`
- d) `xs:choice`

**33.** Desde un nodo de contexto interesa seleccionar todos sus hermanos posteriores, pero no los posteriores que tengan otro padre. Seleccione el eje XPath adecuado.

- a) `descendant`
- b) `preceding-sibling`
- c) `following`
- d) `following-sibling`

**34.** ¿Qué regla CSS define etapas de una animación mediante fotogramas clave?

- a) `@page`
- b) `@supports`
- c) `@media`
- d) `@keyframes`

**35.** Los elementos de un contenedor flexible deben poder pasar a otra línea si no caben, en vez de mantenerse necesariamente en una sola. La propiedad que controla esta posibilidad es:

- a) `flex-basis`
- b) `align-items`
- c) `flex-grow`
- d) `flex-wrap`

**36.** Dos scripts clásicos externos se declaran en un documento HTML. Se quiere que se descarguen sin detener el análisis, y que se ejecuten después de este, respetando su orden. Indique el atributo apropiado.

- a) `async`
- b) `defer`
- c) `crossorigin`
- d) `nomodule`

**37.** Junto a cada aviso se quiere generar un icono mediante CSS antes de su contenido, sin modificar el HTML. Seleccione el pseudoelemento.

- a) `::selection`
- b) `:root`
- c) `:first-child`
- d) `::before`

**38.** ¿Qué indicador DTD establece que un atributo debe aparecer necesariamente?

- a) `#FIXED`
- b) `#IMPLIED`
- c) `#PCDATA`
- d) `#REQUIRED`

**39.** ¿Qué versión de XML Schema incorporó aserciones mediante xs:assert?

- a) XSD 1.0.
- b) DTD 1.0.
- c) XSD 1.1.
- d) XML 1.0.

**40.** En CSS se quiere que una propiedad tome explícitamente el valor calculado del padre, incluso si por defecto esa propiedad no se hereda. El valor global que lo fuerza es:

- a) `initial`
- b) `revert`
- c) `inherit`
- d) `revert-layer`

**41.** ¿Qué atributo global permite almacenar datos personalizados accesibles mediante dataset en el DOM?

- a) `data-*`
- b) `aria-*`
- c) `itemprop`
- d) `contenteditable`

**42.** Un proyecto PHP instala dependencias publicadas en Packagist y necesita reproducir las versiones fijadas en un fichero de bloqueo. Seleccione el gestor de paquetes indicado.

- a) Yarn.
- b) Composer.
- c) Bundler.
- d) pip.

**43.** ¿Qué interfaz histórica permite comunicar un servidor web con programas externos?

- a) ECMAScript.
- b) CSSOM.
- c) DOM.
- d) CGI.

**44.** En un formulario se quiere agrupar semánticamente los controles de la dirección postal. Seleccione el elemento HTML previsto para ese grupo.

- a) `fieldset`
- b) `formgroup`
- c) `datalist`
- d) optgroup exclusivamente

**45.** ¿Qué atributo reserva XML para declarar un espacio de nombres predeterminado?

- a) `namespace`
- b) `xml:lang`
- c) `xmlns`
- d) `targetNamespace`

**46.** ¿Qué vocabulario XML del W3C se orienta a representar notación matemática?

- a) Atom.
- b) SVG.
- c) MathML.
- d) WSDL.

**47.** ¿Qué afirmación sobre un espacio de nombres predeterminado en XML es correcta?

- a) Se aplica automáticamente a todos los atributos sin prefijo.
- b) No se aplica automáticamente a atributos sin prefijo.
- c) Impide declarar otros prefijos.
- d) Obliga a descargar un esquema desde su URI.

**48.** ¿Qué elemento HTML especifica una oportunidad de salto de línea?

- a) `pre`
- b) `br`
- c) `hr`
- d) `wbr`

**49.** En una fila flexible se quiere repartir el espacio a lo largo del eje principal. Indique la propiedad de Flexbox que establece la alineación en ese eje.

- a) `align-self`
- b) `flex-wrap`
- c) `justify-content`
- d) `align-items`

**50.** ¿Qué función PHP recupera la siguiente fila de un resultado MySQLi como array asociativo?

- a) `mysqli_connect()`
- b) `mysqli_fetch_assoc()`
- c) `mysqli_num_rows()`
- d) `mysqli_fetch_row()`

**51.** ¿Qué pseudoclase CSS selecciona un elemento que es el primer hijo de su padre?

- a) `:root`
- b) `:first-of-type`
- c) `:first-child`
- d) `:only-of-type`

**52.** Se accede a una variable declarada con `let` antes de que haya sido inicializada, dentro de su zona muerta temporal. El tipo de error en JavaScript es:

- a) `ReferenceError`
- b) `SyntaxError`
- c) `RangeError`
- d) `TypeError`

**53.** ¿Cuál de estas funciones no pertenece a la biblioteca estándar de XPath 1.0?

- a) `sum()`
- b) `last()`
- c) `count()`
- d) `avg()`

**54.** Una hoja CSS añade ciertas declaraciones solo si el navegador reconoce una característica. Indique la regla que expresa esa condición.

- a) `@supports`
- b) `@charset`
- c) `@keyframes`
- d) `@import`

**55.** ¿Qué atributo de un control determina su nombre en los datos enviados por un formulario?

- a) `name`
- b) `title`
- c) `class`
- d) `id`

**56.** ¿Qué característica es imprescindible para que un documento XML esté bien formado?

- a) Una declaración de codificación UTF-16.
- b) Una DTD externa obligatoria.
- c) Un XSD asociado obligatoriamente.
- d) Un único elemento documento o raíz.

**57.** Un procesador XML debe notificar al manejador eventos como el inicio y cierre de elementos, sin construir obligatoriamente el árbol en memoria. Señale la API que aplica ese modelo.

- a) XPath.
- b) JAXB.
- c) DOM.
- d) SAX.

**58.** ¿Qué propiedad CSS controla el orden de apilamiento de cajas cuando resulta aplicable?

- a) `float`
- b) `z-index`
- c) `overflow`
- d) `order`

**59.** Un script busca el primer elemento que coincide con el selector CSS `.aviso`. Seleccione el método del DOM que devuelve esa coincidencia individual.

- a) `querySelector()`
- b) `createElement()`
- c) `getElementsByClassName()`
- d) `querySelectorAll()`

**60.** ¿Qué tecnología de la familia XSL describe la composición y el formato de documentos paginados?

- a) XPath.
- b) XQuery.
- c) XSD.
- d) XSL-FO.

**61.** ¿Qué combinador CSS selecciona el hermano siguiente inmediato?

- a) `>`
- b) `+`
- c) `~`
- d) Espacio en blanco.

**62.** ¿Qué entidad general predefinida de XML representa el carácter ampersand?

- a) `&copy;`
- b) `&amp;`
- c) `&euro;`
- d) `&nbsp;`

**63.** ¿Qué valor de rel en un elemento link indica la URL preferida entre documentos equivalentes?

- a) `manifest`
- b) `preload`
- c) `canonical`
- d) `alternate`

**64.** ¿Qué lenguaje de validación XML permite expresar reglas mediante aserciones y se apoya habitualmente en XPath?

- a) WSDL.
- b) XSL-FO.
- c) Schematron.
- d) CSS.

**65.** Una ayuda contextual debe poder expandirse y contraerse como control de divulgación en HTML. Indique el elemento adecuado.

- a) `details`
- b) `output`
- c) `dialog`
- d) `datalist`

**66.** ¿Qué método de Array devuelve el índice del primer elemento que cumple un predicado o −1?

- a) `find()`
- b) `findIndex()`
- c) `every()`
- d) `includes()`

**67.** ¿Qué regla CSS permite definir capas de cascada?

- a) `@layer`
- b) `@font-face`
- c) `@media`
- d) `@keyframes`

**68.** ¿Qué framework utiliza Dart para el desarrollo de interfaces multiplataforma?

- a) Angular.
- b) Ionic.
- c) Flutter.
- d) React Native.

**69.** ¿Qué palabra reservada de PHP resuelve conflictos entre métodos de traits al indicar cuál prevalece?

- a) `insteadof`
- b) `namespace`
- c) `extends`
- d) `implements`

**70.** ¿En qué edición de ECMAScript se incorporaron let, const, clases y módulos?

- a) ECMAScript 5.
- b) ECMAScript 2016.
- c) ECMAScript 2017.
- d) ECMAScript 2015 (ES6).

**71.** ¿Qué función PHP ordena un array por valores ascendentes conservando la asociación con sus claves?

- a) `sort()`
- b) `ksort()`
- c) `asort()`
- d) `rsort()`

**72.** ¿Qué API del navegador ofrece una base de datos asíncrona de objetos con índices?

- a) Web Storage.
- b) Cookie Store.
- c) WebSocket.
- d) IndexedDB.

**73.** Una biblioteca necesita encapsular un selector compuesto sin sumar ninguna especificidad, ni siquiera la de sus argumentos. Seleccione la pseudoclase funcional apropiada.

- a) `:not()`
- b) `:has()`
- c) `:is()`
- d) `:where()`

**74.** ¿Qué versión de XML publicó W3C como recomendación en 1998?

- a) XML 3.0.
- b) XML 1.1.
- c) XML 2.0.
- d) XML 1.0.

**75.** Se debe asociar el texto «Correo electrónico» con un control de formulario etiquetable mediante su identificador. El elemento HTML previsto para esa asociación es:

- a) legend exclusivamente
- b) `output`
- c) `caption`
- d) `label`

**76.** ¿Qué compositor XSD exige que las partículas se presenten en el orden declarado?

- a) `xs:choice`
- b) `xs:all`
- c) `xs:attributeGroup`
- d) `xs:sequence`

**77.** ¿Qué unidad de CSS Grid representa una fracción del espacio disponible en las pistas flexibles?

- a) `rem`
- b) `pt`
- c) `vw`
- d) `fr`

**78.** En JavaScript se quiere obtener otro array que contenga solo los pedidos pendientes, sin transformar los elementos que cumplen la condición. Indique el método.

- a) `reduce()`
- b) `map()`
- c) `filter()`
- d) `find()`

**79.** ¿Qué atributo de img permite ofrecer candidatos de imagen con diferentes resoluciones o anchuras?

- a) `alt`
- b) `decoding`
- c) `srcset`
- d) `loading`

**80.** ¿Qué atributo de input permite expresar una expresión regular que debe satisfacer el valor según las reglas HTML?

- a) `step`
- b) `placeholder`
- c) `pattern`
- d) `minlength`

**81.** ¿Qué almacenamiento del navegador conserva pares clave-valor separados por origen y contexto de navegación de nivel superior?

- a) `localStorage`
- b) `IndexedDB`
- c) `sessionStorage`
- d) Cache API

**82.** Una caja declara una anchura y se quiere que esta incluya tanto el relleno como el borde. Seleccione el valor de `box-sizing` que adopta ese modelo.

- a) `content-box`
- b) `border-box`
- c) `margin-box`
- d) `padding-box`

**83.** ¿Qué construcción permite incorporar componentes de un esquema con otro espacio de nombres?

- a) `xs:extension`
- b) `xs:restriction`
- c) `xs:include`
- d) `xs:import`

**84.** ¿Qué unidad CSS es relativa al tamaño de fuente del elemento raíz?

- a) `ch`
- b) `vh`
- c) `rem`
- d) `em`

**85.** ¿Qué tecnología gestiona pools de procesos PHP y recibe peticiones FastCGI?

- a) Composer.
- b) Eloquent.
- c) PHP-FPM.
- d) Artisan.

**86.** ¿Qué pseudoclase de Selectors Level 4 permite seleccionar un elemento en función de relaciones con otros elementos, por ejemplo, sus descendientes?

- a) `:root`
- b) `:lang()`
- c) `:has()`
- d) `:where()`

**87.** ¿Qué instrucción XSLT 1.0 permite elegir entre varias condiciones mediante when y otherwise?

- a) `xsl:choose`
- b) `xsl:for-each`
- c) `xsl:variable`
- d) `xsl:if`

**88.** ¿Qué combinación de componentes identifica la pila MEAN?

- a) MySQL, Express, Angular y Node.js.
- b) MongoDB, Express, Angular y Node.js.
- c) MongoDB, Express, React y Node.js.
- d) MongoDB, Express, Vue y Node.js.

**89.** Un formulario `POST` debe enviar un archivo junto a campos de texto. Indique el valor de `enctype` que permite empaquetar el contenido en partes.

- a) `text/html`
- b) `application/xml`
- c) `multipart/form-data`
- d) `application/json`

**90.** Un campo de texto con nombre debe permanecer visible y enviarse en el formulario, pero el usuario no debe poder editarlo. Seleccione el atributo apropiado.

- a) `readonly`
- b) `hidden`
- c) `disabled`
- d) `inert`

**91.** ¿Qué valor de maxOccurs representa ausencia de límite superior declarado?

- a) `unbounded`
- b) `infinite`
- c) `optional`
- d) `unlimited`

**92.** ¿Qué instrucción de XSLT procesa los nodos seleccionados utilizando reglas de plantilla?

- a) `xsl:value-of`
- b) `xsl:apply-templates`
- c) `xsl:output`
- d) `xsl:copy-of`

**93.** ¿Qué valor de rel impide que un nuevo contexto de navegación conserve acceso a la ventana de origen mediante window.opener?

- a) `nofollow`
- b) `external`
- c) `noopener`
- d) `canonical`

**94.** ¿De qué lenguaje de marcado deriva históricamente HTML?

- a) SGML.
- b) Markdown.
- c) CSS.
- d) JSON.

**95.** ¿En qué edición de ECMAScript se introdujeron las funciones async y await?

- a) ECMAScript 2017.
- b) ECMAScript 2015.
- c) ECMAScript 2009.
- d) ECMAScript 2020.

**96.** ¿Qué función CSS permite utilizar el valor de una propiedad personalizada declarada con prefijo de dos guiones?

- a) `var()`
- b) `calc()`
- c) `attr()`
- d) `url()`

**97.** ¿Qué eje XPath incluye los ancestros y el propio nodo de contexto?

- a) `ancestor-or-self`
- b) `parent`
- c) `ancestor`
- d) `descendant-or-self`

**98.** ¿Qué elemento HTML representa contenido autónomo que podría distribuirse independientemente?

- a) `aside`
- b) `nav`
- c) `article`
- d) `span`

**99.** ¿Qué motor de renderizado utiliza habitualmente Firefox de escritorio?

- a) Blink.
- b) WebKit.
- c) Trident.
- d) Gecko.

**100.** ¿Qué función PHP convierte caracteres especiales a entidades HTML según sus opciones, para utilizar texto en un contexto HTML adecuado?

- a) `htmlspecialchars()`
- b) `urlencode()`
- c) `json_encode()`
- d) `strip_tags()`

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 26 | D | 51 | C | 76 | D |
| 2 | C | 27 | B | 52 | A | 77 | D |
| 3 | B | 28 | C | 53 | D | 78 | C |
| 4 | B | 29 | B | 54 | A | 79 | C |
| 5 | A | 30 | A | 55 | A | 80 | C |
| 6 | A | 31 | C | 56 | D | 81 | C |
| 7 | B | 32 | D | 57 | D | 82 | B |
| 8 | B | 33 | D | 58 | B | 83 | D |
| 9 | A | 34 | D | 59 | A | 84 | C |
| 10 | B | 35 | D | 60 | D | 85 | C |
| 11 | B | 36 | B | 61 | B | 86 | C |
| 12 | B | 37 | D | 62 | B | 87 | A |
| 13 | B | 38 | D | 63 | C | 88 | B |
| 14 | A | 39 | C | 64 | C | 89 | C |
| 15 | B | 40 | C | 65 | A | 90 | A |
| 16 | A | 41 | A | 66 | B | 91 | A |
| 17 | B | 42 | B | 67 | A | 92 | B |
| 18 | D | 43 | D | 68 | C | 93 | C |
| 19 | C | 44 | A | 69 | A | 94 | A |
| 20 | D | 45 | C | 70 | D | 95 | A |
| 21 | B | 46 | C | 71 | C | 96 | A |
| 22 | D | 47 | B | 72 | D | 97 | A |
| 23 | B | 48 | D | 73 | D | 98 | C |
| 24 | A | 49 | C | 74 | D | 99 | D |
| 25 | C | 50 | B | 75 | D | 100 | A |
