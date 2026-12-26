# Anexo explicativo de tests · III.7. Aplicaciones web. Desarrollo web front-end y en servidor, multiplataforma y multidispositivo. Lenguajes: HTML, XML y sus derivaciones. Navegadores y lenguajes de programación web. Lenguajes de script.

[Cuestionario y solucionario](../bloque-03-tema-07.md)

## Pregunta 1 · C

`position: sticky` mantiene la caja en el flujo normal y ajusta su desplazamiento al alcanzar el umbral declarado, como `top`. El desplazamiento se limita al espacio de su bloque contenedor. [W3C, CSS Positioned Layout](https://www.w3.org/TR/css-position-3/) · [Bloque III, tema 7, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#42-posicionamiento).

## Pregunta 2 · D

`tsc` es el compilador de TypeScript. Puede comprobar tipos y emitir JavaScript al compilar un archivo o un proyecto según su configuración. [TypeScript, opciones del compilador](https://www.typescriptlang.org/docs/handbook/compiler-options.html) · [Bloque III, tema 7, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#101-entornos-y-lenguajes).

## Pregunta 3 · C

`xs:enumeration` restringe los valores admitidos a los que se enumeran en el tipo derivado. Cada elemento de faceta aporta uno de esos valores. [W3C, XML Schema 1.0, tipos de datos](https://www.w3.org/TR/xmlschema-2/) · [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 4 · C

`Object.entries(objeto)` devuelve pares `[clave, valor]` por cada propiedad propia y enumerable con clave de cadena. Omite las propiedades heredadas y las que tienen clave simbólica. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 5 · D

`Promise.any()` espera el primer cumplimiento. Rechaza con `AggregateError` si todas las promesas rechazan o el iterable está vacío. En el enunciado, `Promise.race()` rechazaría al terminar la primera promesa. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#95-scripts-y-asincronía).

## Pregunta 6 · D

`figcaption` proporciona una leyenda para el contenido del `figure` al que pertenece. Se coloca como primer o último hijo de esa figura. [HTML Living Standard, figure y figcaption](https://html.spec.whatwg.org/multipage/grouping-content.html#the-figcaption-element) · [Bloque III, tema 7, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#23-enlaces-imágenes-y-multimedia).

## Pregunta 7 · B

`mixed="true"` permite que un tipo complejo contenga texto intercalado con elementos. Los elementos siguen sujetos al compositor y a las ocurrencias declaradas. [W3C, XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/) · [Bloque III, tema 7, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#63-namespaces-reutilización-e-identidad).

## Pregunta 8 · B

En XSD 1.0, `xs:all` permite que sus elementos se presenten en cualquier orden. Dentro de ese grupo, cada elemento declarado puede aparecer como máximo una vez. [W3C, XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/) · [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 9 · C

Una sección `CDATA` indica que su contenido se interpreta como texto. Dentro de ella, caracteres como `<` y `&` pueden aparecer literalmente y el delimitador de cierre `]]>` termina la sección. [W3C, XML 1.0](https://www.w3.org/TR/xml/) · [Bloque III, tema 7, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#51-estructura-y-buena-formación) · [Bloque III, tema 7, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#52-entidades-y-espacios-de-nombres).

## Pregunta 10 · C

`normalize-space()` retira los espacios en blanco de los extremos y reduce cada secuencia interna de espacios en blanco reconocidos por XML a un espacio. En el ejemplo devuelve «uno dos». [W3C, XPath 1.0](https://www.w3.org/TR/xpath-10/) · [Bloque III, tema 7, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#72-ejes-y-funciones).

## Pregunta 11 · A

`main` representa el contenido dominante del documento. Los elementos comunes de sitio, como una navegación o un pie generales, quedan normalmente fuera de ese contenido. [HTML Living Standard, main](https://html.spec.whatwg.org/multipage/grouping-content.html#the-main-element) · [Bloque III, tema 7, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#22-atributos-semántica-y-texto).

## Pregunta 12 · D

Un atributo DTD de tipo `ID` identifica un elemento. El mismo valor de identificador no puede repetirse en otro atributo de tipo `ID` del documento. [W3C, XML 1.0](https://www.w3.org/TR/xml/) · [Bloque III, tema 7, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#61-dtd).

## Pregunta 13 · A

`splice()` modifica el array original, eliminando e insertando elementos desde el índice indicado. El objeto array conserva su identidad y el método devuelve los elementos retirados. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 14 · B

La declaración `ATTLIST` asocia atributos a un tipo de elemento y puede indicar para cada uno su tipo, valor por defecto u obligatoriedad. [W3C, XML 1.0](https://www.w3.org/TR/xml/) · [Bloque III, tema 7, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#61-dtd).

## Pregunta 15 · C

Un Service Worker puede responder a eventos `fetch` de clientes que controla. Su manejador decide si devuelve una respuesta de la caché, solicita un recurso a la red o combina ambas estrategias. [W3C, Service Workers](https://www.w3.org/TR/service-workers/) · [Bloque III, tema 7, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#96-ajax-y-apis-del-navegador).

## Pregunta 16 · A

`grid-template-columns` define las pistas de columna explícitas. Se pueden indicar uno a uno sus tamaños o usar `repeat()` cuando el patrón se repite. [W3C, CSS Grid](https://www.w3.org/TR/css-grid-1/) · [Bloque III, tema 7, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#43-flexbox-y-grid).

## Pregunta 17 · B

MySQLi es la extensión PHP para acceder a MySQL que ofrece interfaces de programación procedural y orientada a objetos. Ambas operan sobre el mismo mecanismo de conexión y resultados. [Manual de PHP, extensión MySQLi](https://www.php.net/manual/es/book.mysqli.php) · [Bloque III, tema 7, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#104-clases-acceso-a-datos-e-infraestructura-php).

## Pregunta 18 · D

`datalist` contiene las opciones que se sugieren al escribir. El atributo `list` del `input` apunta al `id` de ese `datalist` y el campo sigue admitiendo texto conforme a sus reglas. [HTML Living Standard, input](https://html.spec.whatwg.org/multipage/input.html) · [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios).

## Pregunta 19 · A

Chromium emplea V8 para ejecutar JavaScript. Blink desempeña el papel de motor de renderizado, que es distinto del de interpretar o compilar el lenguaje. [Proyecto V8, documentación](https://v8.dev/) · [Bloque III, tema 7, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#91-navegadores-y-motores).

## Pregunta 20 · D

`preventDefault()` solicita que no se realice la acción predeterminada asociada a un evento cancelable. Para que surta efecto, el manejador que lo invoca no puede ser pasivo. [WHATWG, DOM Standard](https://dom.spec.whatwg.org/) · [Bloque III, tema 7, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#94-dom-y-eventos).

## Pregunta 21 · D

WHATWG mantiene HTML como Living Standard. La especificación evoluciona continuamente e incluye tanto el marcado como normas de comportamiento de los navegadores. [WHATWG, HTML Living Standard](https://html.spec.whatwg.org/) · [Bloque III, tema 7, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#21-documento-html) · [Bloque III, tema 7, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#91-navegadores-y-motores).

## Pregunta 22 · A

ECMA-262 especifica la sintaxis, los tipos y la semántica del lenguaje ECMAScript. Las API del navegador, como el DOM, se especifican en documentos aparte. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#92-ecmascript-y-sintaxis).

## Pregunta 23 · C

`HEADERS_RECEIVED` es el estado 2 de `XMLHttpRequest`. Se alcanza una vez recibidas las cabeceras de la respuesta, cuando ya están disponibles el estado HTTP y dichas cabeceras. [WHATWG, XMLHttpRequest Standard](https://xhr.spec.whatwg.org/) · [Bloque III, tema 7, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#96-ajax-y-apis-del-navegador).

## Pregunta 24 · D

Selectors Level 4 especifica la sintaxis y el significado de selectores HTML y XML, incluidos combinadores, pseudoclases y mecanismos como `:where()` y `:has()`. [W3C, Selectors Level 4](https://www.w3.org/TR/selectors-4/) · [Bloque III, tema 7, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#32-selectores) · [Bloque III, tema 7, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#33-pseudoclases-y-pseudoelementos).

## Pregunta 25 · C

`<!DOCTYPE html>` es el preámbulo del HTML actual que indica al navegador el modo sin peculiaridades. Su forma abreviada no incluye referencias a una DTD. [HTML Living Standard, doctype](https://html.spec.whatwg.org/multipage/syntax.html#the-doctype) · [Bloque III, tema 7, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#21-documento-html).

## Pregunta 26 · B

`contador ?? alternativa` usa la alternativa solo si `contador` es `null` o `undefined`. Si vale cero, el resultado es cero. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#92-ecmascript-y-sintaxis).

## Pregunta 27 · D

`xs:maxExclusive` exige un valor estrictamente inferior al límite indicado. El valor del límite queda excluido incluso aunque se satisfagan las demás restricciones. [W3C, XML Schema 1.0, tipos de datos](https://www.w3.org/TR/xmlschema-2/) · [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 28 · D

El combinador `>` exige que el elemento de la derecha sea hijo directo del de la izquierda. Así, `ul > li` excluye los `li` situados más abajo de ese `ul`. [W3C, Selectors Level 4](https://www.w3.org/TR/selectors-4/) · [Bloque III, tema 7, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#32-selectores).

## Pregunta 29 · D

`track` asocia al vídeo un archivo de datos temporizados. Su atributo `kind` permite indicar si la pista aporta subtítulos, transcripción u otro tipo de contenido. [HTML Living Standard, track](https://html.spec.whatwg.org/multipage/media.html#the-track-element) · [Bloque III, tema 7, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#23-enlaces-imágenes-y-multimedia).

## Pregunta 30 · D

XPath 3.1 trabaja con el modelo de datos XDM 3.1, que incluye mapas y arrays. Las expresiones pueden crear y consultar ambas estructuras. [W3C, XPath 3.1](https://www.w3.org/TR/xpath-31/) · [Bloque III, tema 7, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#71-expresiones-y-selección) · [Bloque III, tema 7, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#82-xquery-y-procesamiento).

## Pregunta 31 · B

`xs:key` exige que estén presentes los valores de todos los campos de identificación para los elementos seleccionados. Sus combinaciones deben ser únicas dentro del ámbito de la restricción. [W3C, XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/) · [Bloque III, tema 7, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#63-namespaces-reutilización-e-identidad).

## Pregunta 32 · C

`xs:choice` permite elegir una de las partículas del grupo en cada ocurrencia. Si el grupo admite repetirse, la elección puede variar entre ocurrencias. [W3C, XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/) · [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 33 · C

El eje `following-sibling` recorre los nodos siguientes que comparten padre con el nodo de contexto. Así excluye los nodos posteriores que pertenecen a otros subárboles. [W3C, XPath 1.0](https://www.w3.org/TR/xpath-10/) · [Bloque III, tema 7, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#72-ejes-y-funciones).

## Pregunta 34 · D

`@keyframes` define el estado de las propiedades CSS en etapas concretas de una animación. Las etapas se pueden identificar mediante porcentajes o mediante `from` y `to`. [W3C, CSS Animations](https://www.w3.org/TR/css-animations-1/) · [Bloque III, tema 7, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#44-responsive-y-animación).

## Pregunta 35 · A

`flex-wrap` determina si una caja flexible usa una sola línea o puede crear otras. El valor `wrap` permite pasar los elementos a otra línea si no caben. [W3C, CSS Flexbox](https://www.w3.org/TR/css-flexbox-1/) · [Bloque III, tema 7, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#43-flexbox-y-grid).

## Pregunta 36 · A

En scripts clásicos externos, `defer` permite descargar los archivos mientras se analiza HTML. Los scripts se ejecutan después del análisis en el orden de su declaración. [HTML Living Standard, script](https://html.spec.whatwg.org/multipage/scripting.html#the-script-element) · [Bloque III, tema 7, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#95-scripts-y-asincronía).

## Pregunta 37 · C

`::before` crea una caja generada antes del contenido del elemento. La propiedad `content` puede proporcionar el texto o el icono que aparecerá en ella. [W3C, CSS Pseudo-Elements](https://www.w3.org/TR/css-pseudo-4/#generated-content) · [Bloque III, tema 7, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#33-pseudoclases-y-pseudoelementos).

## Pregunta 38 · B

`#REQUIRED` indica en una declaración DTD que el atributo debe estar presente en cada elemento de ese tipo. Su omisión infringe la validez respecto a la DTD. [W3C, XML 1.0](https://www.w3.org/TR/xml/) · [Bloque III, tema 7, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#61-dtd).

## Pregunta 39 · D

XSD 1.1 incorpora `xs:assert` para evaluar condiciones sobre instancias de un tipo complejo. La condición se expresa mediante una expresión XPath. [W3C, XML Schema 1.1, estructuras](https://www.w3.org/TR/xmlschema11-1/) · [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 40 · B

`inherit` asigna a una propiedad el valor calculado de esa propiedad en el padre. Tiene efecto incluso si la propiedad normalmente no se hereda. [W3C, CSS Cascading and Inheritance Level 5](https://www.w3.org/TR/css-cascade-5/) · [Bloque III, tema 7, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#34-cascada-especificidad-y-herencia).

## Pregunta 41 · B

Un atributo cuyo nombre empieza por `data-` almacena información personalizada en el elemento. Por ejemplo, `data-id` se puede leer como `elemento.dataset.id`. [HTML Living Standard, atributos data-*](https://html.spec.whatwg.org/multipage/dom.html#custom-data-attribute) · [Bloque III, tema 7, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#22-atributos-semántica-y-texto) · [Bloque III, tema 7, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#94-dom-y-eventos).

## Pregunta 42 · C

Composer administra dependencias de PHP y consulta repositorios como Packagist. `composer install` utiliza `composer.lock` para instalar las versiones fijadas cuando existe el archivo. [Composer, uso básico](https://getcomposer.org/doc/01-basic-usage.md) · [Bloque III, tema 7, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#102-ecosistemas-herramientas-y-pilas) · [Bloque III, tema 7, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#104-clases-acceso-a-datos-e-infraestructura-php).

## Pregunta 43 · D

Common Gateway Interface (CGI) define cómo un servidor web pasa datos de petición a un programa externo y recibe su salida para construir la respuesta. [RFC 3875, CGI](https://www.rfc-editor.org/rfc/rfc3875) · [Bloque III, tema 7, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#101-entornos-y-lenguajes).

## Pregunta 44 · A

`fieldset` agrupa semánticamente controles relacionados de un formulario. Se puede usar `legend` para dar un nombre al grupo, como «Dirección postal». [HTML Living Standard, fieldset](https://html.spec.whatwg.org/multipage/form-elements.html#the-fieldset-element) · [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios).

## Pregunta 45 · D

La declaración `xmlns="URI"` configura el espacio de nombres predeterminado para los elementos sin prefijo comprendidos en su ámbito. [W3C, Namespaces in XML 1.0](https://www.w3.org/TR/xml-names/) · [Bloque III, tema 7, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#52-entidades-y-espacios-de-nombres).

## Pregunta 46 · C

MathML define vocabulario de marcado para representar notación matemática. Puede expresar, por ejemplo, relaciones estructuradas como fracciones, potencias y raíces. [W3C, MathML](https://www.w3.org/TR/mathml-core/) · [Bloque III, tema 7, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#83-vocabularios-y-formatos).

## Pregunta 47 · C

La declaración de espacio de nombres predeterminado se aplica a los nombres de elementos sin prefijo. Un atributo sin prefijo carece de espacio de nombres por esa declaración. [W3C, Namespaces in XML 1.0](https://www.w3.org/TR/xml-names/) · [Bloque III, tema 7, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#52-entidades-y-espacios-de-nombres).

## Pregunta 48 · C

`wbr` indica una posición en la que el navegador puede partir una línea si necesita ajustar el texto. El salto se usa según el ancho disponible. [HTML Living Standard, wbr](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-wbr-element) · [Bloque III, tema 7, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#22-atributos-semántica-y-texto).

## Pregunta 49 · C

`justify-content` distribuye y alinea los elementos a lo largo del eje principal de Flexbox. En una fila, ese eje corresponde a la dirección en que se colocan los elementos. [W3C, CSS Flexbox](https://www.w3.org/TR/css-flexbox-1/) · [Bloque III, tema 7, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#43-flexbox-y-grid).

## Pregunta 50 · A

`mysqli_fetch_assoc()` recupera la fila siguiente del resultado y devuelve un array asociativo. Los nombres de las columnas son las claves de ese array. [Manual de PHP, mysqli_fetch_assoc](https://www.php.net/manual/es/mysqli-result.fetch-assoc.php) · [Bloque III, tema 7, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#104-clases-acceso-a-datos-e-infraestructura-php).

## Pregunta 51 · B

`:first-child` coincide con un elemento que es el primero entre sus hermanos de tipo elemento. Un nodo de texto anterior no altera esa posición. [W3C, Selectors Level 4](https://www.w3.org/TR/selectors-4/) · [Bloque III, tema 7, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#33-pseudoclases-y-pseudoelementos).

## Pregunta 52 · D

Una declaración `let` ya tiene un enlace léxico en su ámbito antes de que se inicialice. Intentar leerlo en ese intervalo, llamado zona muerta temporal, produce `ReferenceError`. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#92-ecmascript-y-sintaxis).

## Pregunta 53 · D

XPath 1.0 proporciona funciones de agregación como `count()` y `sum()`. `avg()` no forma parte de su biblioteca estándar y está disponible en versiones posteriores. [W3C, XPath 1.0](https://www.w3.org/TR/xpath-10/) · [Bloque III, tema 7, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#72-ejes-y-funciones).

## Pregunta 54 · D

`@supports` aplica un bloque de declaraciones cuando el navegador reconoce la condición de soporte declarada. Así se pueden ofrecer reglas específicas para implementaciones que admitan cierta característica. [W3C, CSS Conditional Rules](https://www.w3.org/TR/css-conditional-3/#at-supports) · [Bloque III, tema 7, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#44-responsive-y-animación).

## Pregunta 55 · A

El atributo `name` fija la clave que se usa al construir los datos del formulario. Si el control tiene `name="contacto"`, su valor se envía con esa clave aunque el texto visible sea «Correo». [HTML Living Standard, input](https://html.spec.whatwg.org/multipage/input.html) · [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios) · [Bloque III, tema 7, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#26-envío-y-validación).

## Pregunta 56 · D

Un documento XML bien formado tiene exactamente un elemento documento. Los demás elementos del documento quedan dentro de él, aunque pueden existir ciertos nodos como comentarios fuera de la raíz. [W3C, XML 1.0](https://www.w3.org/TR/xml/) · [Bloque III, tema 7, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#51-estructura-y-buena-formación).

## Pregunta 57 · C

SAX entrega al programa eventos de análisis, como la apertura y el cierre de un elemento. El manejador puede procesarlos secuencialmente sin construir un árbol completo. [Oracle, paquetes SAX en Java SE 17](https://docs.oracle.com/en/java/javase/17/docs/api/java.xml/org/xml/sax/package-summary.html) · [Bloque III, tema 7, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#82-xquery-y-procesamiento).

## Pregunta 58 · A

`z-index` influye en el orden en que se pintan las cajas cuando resulta aplicable. La comparación entre valores tiene lugar dentro de sus contextos de apilamiento. [W3C, CSS Positioned Layout](https://www.w3.org/TR/css-position-3/) · [Bloque III, tema 7, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#42-posicionamiento).

## Pregunta 59 · A

`querySelector(".aviso")` devuelve el primer elemento que coincide con ese selector en el ámbito de búsqueda. Si no encuentra ninguno, devuelve `null`. [WHATWG, DOM Standard](https://dom.spec.whatwg.org/) · [Bloque III, tema 7, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#94-dom-y-eventos).

## Pregunta 60 · B

XSL-FO define objetos de formato para la composición de documentos paginados. Permite controlar, entre otras cosas, regiones de página, saltos y diseño de bloques. [W3C, XSL 1.1](https://www.w3.org/TR/xsl11/) · [Bloque III, tema 7, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#81-xsl-y-transformación).

## Pregunta 61 · D

El combinador `+` selecciona un elemento que sigue inmediatamente, como hermano, al elemento situado a su izquierda. Ambos deben compartir el mismo padre. [W3C, Selectors Level 4](https://www.w3.org/TR/selectors-4/) · [Bloque III, tema 7, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#32-selectores).

## Pregunta 62 · B

`&amp;` es la referencia a la entidad predefinida que representa el carácter ampersand. Permite incluir ese carácter como contenido donde el parser podría interpretarlo como el inicio de una referencia. [W3C, XML 1.0](https://www.w3.org/TR/xml/) · [Bloque III, tema 7, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#52-entidades-y-espacios-de-nombres).

## Pregunta 63 · A

`rel="canonical"` identifica la URL preferente como representante del contenido duplicado. Ofrece a los motores de búsqueda una señal de canonicalización. [RFC 6596, relación canonical](https://www.rfc-editor.org/rfc/rfc6596.html) · [Bloque III, tema 7, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#21-documento-html).

## Pregunta 64 · A

Schematron valida documentos mediante aserciones aplicadas a nodos de contexto. Sus reglas suelen usar XPath para seleccionar nodos y evaluar las condiciones. [ISO/IEC 19757-3, Schematron](https://www.iso.org/standard/74515.html) · [Bloque III, tema 7, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#63-namespaces-reutilización-e-identidad) · [Bloque III, tema 7, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#83-vocabularios-y-formatos).

## Pregunta 65 · C

`details` aporta un control de divulgación que se puede abrir y cerrar. Su elemento `summary` permite definir el texto o contenido que lo identifica en el estado contraído. [HTML Living Standard, details](https://html.spec.whatwg.org/multipage/interactive-elements.html#the-details-element) · [Bloque III, tema 7, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#23-enlaces-imágenes-y-multimedia).

## Pregunta 66 · A

`findIndex()` recorre el array hasta que el predicado se cumple y devuelve la posición de esa primera coincidencia. Si no hay ninguna, devuelve `-1`. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 67 · B

`@layer` declara capas de cascada y permite establecer su orden de precedencia. La posición de la capa se evalúa antes que la especificidad entre declaraciones de esas capas. [W3C, CSS Cascading and Inheritance Level 5](https://www.w3.org/TR/css-cascade-5/) · [Bloque III, tema 7, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#34-cascada-especificidad-y-herencia).

## Pregunta 68 · C

Flutter utiliza Dart para declarar la interfaz mediante widgets y definir su comportamiento. El mismo proyecto puede dirigirse a varias plataformas compatibles. [Flutter, documentación técnica](https://docs.flutter.dev/resources/architectural-overview) · [Bloque III, tema 7, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#111-modelos-y-frameworks).

## Pregunta 69 · C

`insteadof` permite escoger la implementación de un método cuando dos traits ofrecen métodos con el mismo nombre. Identifica qué trait aporta la implementación que prevalece. [Manual de PHP, traits](https://www.php.net/manual/es/language.oop5.traits.php) · [Bloque III, tema 7, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#104-clases-acceso-a-datos-e-infraestructura-php).

## Pregunta 70 · C

ECMAScript 2015, también llamado ES6, incorporó enlaces léxicos con `let` y `const`, sintaxis de clases y módulos con `import` y `export`. [ECMAScript 2015, 6.ª edición](https://262.ecma-international.org/6.0/) · [Bloque III, tema 7, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#92-ecmascript-y-sintaxis).

## Pregunta 71 · B

`asort()` ordena el array por los valores en sentido ascendente y conserva la asociación de cada valor con su clave. La operación modifica el array pasado a la función. [Manual de PHP, asort](https://www.php.net/manual/es/function.asort.php) · [Bloque III, tema 7, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#103-php-sintaxis-y-datos).

## Pregunta 72 · D

IndexedDB almacena datos estructurados de forma asíncrona en almacenes de objetos. Permite crear índices para consultar por propiedades distintas de la clave principal. [W3C, Indexed Database API](https://www.w3.org/TR/IndexedDB/) · [Bloque III, tema 7, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#96-ajax-y-apis-del-navegador).

## Pregunta 73 · C

`:where()` usa sus argumentos para determinar qué coincide, pero tanto la pseudoclase como sus argumentos aportan una especificidad de cero. [W3C, Selectors Level 4](https://www.w3.org/TR/selectors-4/) · [Bloque III, tema 7, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#33-pseudoclases-y-pseudoelementos) · [Bloque III, tema 7, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#34-cascada-especificidad-y-herencia).

## Pregunta 74 · A

XML 1.0 se publicó por primera vez como Recomendación del W3C en 1998. La especificación define la sintaxis básica y las condiciones de buena formación de XML. [W3C, Recomendación XML 1.0 de 1998](https://www.w3.org/TR/1998/REC-xml-19980210) · [Bloque III, tema 7, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#51-estructura-y-buena-formación).

## Pregunta 75 · C

`label` asocia el texto con el control. Para una asociación explícita, su atributo `for` debe coincidir con el `id` del control etiquetable. [HTML Living Standard, label](https://html.spec.whatwg.org/multipage/forms.html#the-label-element) · [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios).

## Pregunta 76 · B

`xs:sequence` exige que las partículas que aparecen lo hagan en el orden declarado. La opcionalidad o repetición de cada partícula se regula por sus ocurrencias. [W3C, XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/) · [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 77 · B

La unidad `fr` asigna una fracción del espacio disponible a una pista flexible de grilla. Por ejemplo, `1fr 2fr` da a la segunda pista el doble de peso al distribuir el espacio flexible. [W3C, CSS Grid](https://www.w3.org/TR/css-grid-1/) · [Bloque III, tema 7, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#43-flexbox-y-grid).

## Pregunta 78 · C

`filter()` crea un nuevo array con los pedidos para los que el predicado resulta verdadero. Cada elemento conservado se añade sin transformarlo. [ECMA-262, especificación de ECMAScript](https://tc39.es/ecma262/) · [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 79 · C

`srcset` enumera candidatos de imagen con descriptores de densidad o anchura. El navegador elige el recurso conforme al tamaño requerido y a las características del dispositivo. [HTML Living Standard, imágenes](https://html.spec.whatwg.org/multipage/images.html) · [Bloque III, tema 7, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#23-enlaces-imágenes-y-multimedia).

## Pregunta 80 · D

`pattern` establece la expresión regular que debe satisfacer el valor no vacío del `input` cuando la restricción es aplicable. El navegador comprueba el valor completo. [HTML Living Standard, input](https://html.spec.whatwg.org/multipage/input.html) · [Bloque III, tema 7, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#26-envío-y-validación).

## Pregunta 81 · B

`sessionStorage` se separa por origen y por contexto de navegación de nivel superior. Se puede reutilizar en las recargas de esa pestaña mientras exista la sesión de página. [HTML Living Standard, sessionStorage](https://html.spec.whatwg.org/multipage/webstorage.html#the-sessionstorage-attribute) · [Bloque III, tema 7, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#96-ajax-y-apis-del-navegador).

## Pregunta 82 · C

`box-sizing: border-box` hace que la anchura declarada incluya el contenido, el relleno y el borde. El margen sigue quedando fuera de esa medida. [W3C, CSS Sizing, box-sizing](https://www.w3.org/TR/css-sizing-3/#box-sizing) · [Bloque III, tema 7, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#41-modelo-de-caja-y-flujo).

## Pregunta 83 · C

`xs:import` permite hacer referencia a componentes de un espacio de nombres distinto del espacio de destino del esquema actual. [W3C, XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/) · [Bloque III, tema 7, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#63-namespaces-reutilización-e-identidad).

## Pregunta 84 · A

`rem` mide un múltiplo del tamaño de fuente del elemento raíz. Por ejemplo, con una fuente raíz de 16 píxeles, `1.5rem` corresponde a 24 píxeles. [W3C, CSS Values and Units](https://www.w3.org/TR/css-values-3/#font-relative-lengths) · [Bloque III, tema 7, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#41-modelo-de-caja-y-flujo).

## Pregunta 85 · D

PHP-FPM administra grupos de procesos PHP y recibe solicitudes mediante FastCGI. Un servidor web puede delegarle la ejecución de los scripts de la aplicación. [Manual de PHP, FastCGI Process Manager](https://www.php.net/manual/es/install.fpm.php) · [Bloque III, tema 7, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#104-clases-acceso-a-datos-e-infraestructura-php).

## Pregunta 86 · B

`:has()` comprueba si se cumple un selector relativo al elemento candidato. Por ejemplo, `article:has(> img)` selecciona artículos que tienen una imagen como hija directa. [W3C, Selectors Level 4](https://www.w3.org/TR/selectors-4/) · [Bloque III, tema 7, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#33-pseudoclases-y-pseudoelementos) · [Bloque III, tema 7, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#34-cascada-especificidad-y-herencia).

## Pregunta 87 · C

`xsl:choose` recorre las alternativas `xsl:when` por orden y ejecuta la primera cuya prueba resulte verdadera. `xsl:otherwise` proporciona la alternativa restante si no se cumple ninguna. [W3C, XSLT 1.0](https://www.w3.org/TR/xslt-10/) · [Bloque III, tema 7, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#81-xsl-y-transformación).

## Pregunta 88 · B

MEAN combina MongoDB como base de datos, Express y Node.js en el servidor, y Angular en la interfaz web. Las letras recogen esos cuatro componentes. [MongoDB, componentes de la pila MEAN](https://www.mongodb.com/resources/languages/mean-stack) · [Bloque III, tema 7, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#102-ecosistemas-herramientas-y-pilas).

## Pregunta 89 · A

`multipart/form-data` codifica los datos en partes separadas, lo que permite transportar campos de texto y archivos en el mismo envío `POST`. [HTML Living Standard, envío de formularios](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#form-submission-algorithm) · [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios) · [Bloque III, tema 7, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#26-envío-y-validación).

## Pregunta 90 · C

`readonly` impide editar un control de texto sin excluirlo del conjunto de datos que se envía cuando tiene nombre. `disabled` sí impide que el control se envíe. [HTML Living Standard, input](https://html.spec.whatwg.org/multipage/input.html) · [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios) · [Bloque III, tema 7, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#26-envío-y-validación).

## Pregunta 91 · B

`maxOccurs="unbounded"` indica que el esquema no fija un máximo de repeticiones para la partícula. Sigue aplicándose el mínimo que indique `minOccurs`. [W3C, XML Schema 1.0, estructuras](https://www.w3.org/TR/xmlschema-1/) · [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 92 · A

`xsl:apply-templates` selecciona nodos y hace que el procesador aplique las reglas de plantilla adecuadas a cada uno. El atributo `select` puede precisar qué nodos se procesan. [W3C, XSLT 1.0](https://www.w3.org/TR/xslt-10/) · [Bloque III, tema 7, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#81-xsl-y-transformación).

## Pregunta 93 · A

`rel="noopener"` solicita que el nuevo contexto de navegación se abra sin una referencia a la ventana que lo originó. De ese modo, `window.opener` no proporciona acceso a esa ventana. [HTML Living Standard, relación noopener](https://html.spec.whatwg.org/multipage/links.html#link-type-noopener) · [Bloque III, tema 7, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#23-enlaces-imágenes-y-multimedia).

## Pregunta 94 · B

La primera posición es 0. Solo se identifica la ausencia al comparar estrictamente el resultado con `false`. [Bloque III, tema 7, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#103-php-sintaxis-y-datos).

## Pregunta 95 · A

ECMAScript 2017 incorporó las funciones asíncronas. Una función declarada con `async` devuelve una promesa y `await` permite esperar el resultado dentro de ella. [ECMAScript 2017, 8.ª edición](https://262.ecma-international.org/8.0/) · [Bloque III, tema 7, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#95-scripts-y-asincronía).

## Pregunta 96 · A

`var(--nombre)` sustituye la referencia por el valor de una propiedad personalizada. Puede incluir un valor de respaldo como segundo argumento. [W3C, CSS Custom Properties](https://www.w3.org/TR/css-variables-1/#using-variables) · [Bloque III, tema 7, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#34-cascada-especificidad-y-herencia).

## Pregunta 97 · C

`ancestor-or-self` selecciona el propio nodo de contexto y los nodos que son sus ancestros. Incluye así el nodo actual además de los que están por encima en el árbol. [W3C, XPath 1.0](https://www.w3.org/TR/xpath-10/) · [Bloque III, tema 7, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#72-ejes-y-funciones).

## Pregunta 98 · B

`article` agrupa una pieza autónoma y redistribuible de contenido. Una entrada de blog o un artículo de noticias son ejemplos de ese uso semántico. [HTML Living Standard, article](https://html.spec.whatwg.org/multipage/sections.html#the-article-element) · [Bloque III, tema 7, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#22-atributos-semántica-y-texto).

## Pregunta 99 · D

Gecko es el motor de renderizado que utiliza habitualmente Firefox de escritorio. SpiderMonkey es su motor de JavaScript. [Mozilla, documentación de Gecko](https://developer.mozilla.org/en-US/docs/Glossary/Gecko) · [Bloque III, tema 7, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#91-navegadores-y-motores).

## Pregunta 100 · C

`htmlspecialchars()` convierte caracteres con significado especial en HTML, como `&` y `<`, en referencias. Las opciones y la codificación elegidas determinan, entre otras cosas, el tratamiento de las comillas. [Manual de PHP, htmlspecialchars](https://www.php.net/manual/es/function.htmlspecialchars.php) · [Bloque III, tema 7, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#103-php-sintaxis-y-datos).

## Pregunta 101 · A

Sass, Less y Stylus generan CSS a partir de sintaxis con variables, funciones y otras extensiones. [Bloque III, tema 7, § 3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#3-css-reglas-selectores-y-cascada) · [INAP · 2021-11-06 · pregunta 39](../../examenes/tai-l-2021.json).

## Pregunta 102 · C

Ruby on Rails es un framework web escrito en Ruby que organiza el desarrollo según MVC. [Bloque III, tema 7, § 10](../../bloque-03-desarrollo-de-sistemas/tema-07.md#10-desarrollo-en-servidor-y-lenguajes-de-script) · [INAP · 2021-11-06 · pregunta 50](../../examenes/tai-l-2021.json).

## Pregunta 103 · C

Los comentarios XML se delimitan con `<!-- y -->`; no se permite una secuencia interna de dos guiones. [Bloque III, tema 7, § 5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#5-xml-sintaxis-y-namespaces) · [INAP · 2021-11-06 · pregunta 52](../../examenes/tai-l-2021.json).

## Pregunta 104 · B

JavaScript trata las funciones como valores de primera clase: se pueden almacenar, pasar y devolver. [Bloque III, tema 7, § 9](../../bloque-03-desarrollo-de-sistemas/tema-07.md#9-navegadores-y-javascript) · [INAP · 2021-11-06 · reserva 5](../../examenes/tai-l-2021.json).

## Pregunta 105 · C

Gecko es el motor de renderizado de Firefox desarrollado por Mozilla, distinto de Blink o WebKit. [Bloque III, tema 7, § 9](../../bloque-03-desarrollo-de-sistemas/tema-07.md#9-navegadores-y-javascript) · [INAP · 2023-09-17 · pregunta 53](../../examenes/tai-l-2023.json).

## Pregunta 106 · D

JDBC es una API de Java para acceso a bases de datos, no un framework JavaScript. [Bloque III, tema 7, § 9](../../bloque-03-desarrollo-de-sistemas/tema-07.md#9-navegadores-y-javascript) · [INAP · 2023-09-17 · pregunta 55](../../examenes/tai-l-2023.json).

## Pregunta 107 · A

Go se utiliza para servicios y aplicaciones backend; no está limitado a presentación web. [Bloque III, tema 7, § 10](../../bloque-03-desarrollo-de-sistemas/tema-07.md#10-desarrollo-en-servidor-y-lenguajes-de-script) · [INAP · 2023-09-17 · reserva 4](../../examenes/tai-l-2023.json).

## Pregunta 108 · B

onmouseover es el manejador asociado a la entrada del puntero sobre un elemento; no requiere clic. [Bloque III, tema 7, § 9](../../bloque-03-desarrollo-de-sistemas/tema-07.md#9-navegadores-y-javascript) · [INAP · 2024-12-14 · pregunta 49](../../examenes/tai-l-2024-a.json).

## Pregunta 109 · A

Q equivale a un cuarto de milímetro y es una unidad absoluta de CSS; em, rem y vw son relativas. [Bloque III, tema 7, § 3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#3-css-reglas-selectores-y-cascada) · [INAP · 2024-12-14 · reserva 4](../../examenes/tai-l-2024-a.json).

## Pregunta 110 · D

Un documento XML bien formado tiene exactamente un elemento raíz que contiene el resto de elementos. [Bloque III, tema 7, § 5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#5-xml-sintaxis-y-namespaces) · [INAP · 2026-05-23 · pregunta 53](../../examenes/tai-l-2026-a.json).

## Pregunta 111 · D

jQuery es una biblioteca de JavaScript para manipulación del DOM, eventos y otras tareas, no un lenguaje. [Bloque III, tema 7, § 9](../../bloque-03-desarrollo-de-sistemas/tema-07.md#9-navegadores-y-javascript) · [INAP · 2026-07-24 · pregunta 48](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 112 · C

La igualdad débil == en JavaScript convierte tipos: 123 == '123' es verdadero; === sería falso. [Bloque III, tema 7, § 9](../../bloque-03-desarrollo-de-sistemas/tema-07.md#9-navegadores-y-javascript) · [INAP · 2026-07-24 · pregunta 50](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 113 · B

JavaScript y Java son lenguajes diferentes; JavaScript está normalizado por ECMAScript y no forma parte de la plataforma Java. [Bloque III, tema 7, § 9](../../bloque-03-desarrollo-de-sistemas/tema-07.md#9-navegadores-y-javascript) · [INAP · 2026-07-24 · pregunta 52](../../examenes/tai-l-2026-extraordinario.json).
