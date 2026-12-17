# Anexo explicativo de supuestos · Supuesto 6. Desarrollo de una aplicación para tramitar solicitudes electrónicas y emitir justificantes

[Enunciado y cuestionario](../supuesto-06-enunciado.md) · [Solucionario](../supuesto-06-solucion.md)

## Pregunta 1 · C

Base64 agrupa hasta tres octetos por bloque de cuatro caracteres. Con siete octetos hacen falta tres bloques, lo que da doce caracteres contando el relleno. [Bloque II, tema 1, § 2.7.1](../../bloque-02-tecnologia-basica/tema-01.md#271-formatos-de-intercambio).

## Pregunta 2 · B

El campo `codigo` está habilitado y tiene nombre, por lo que su valor se envía aunque sea de solo lectura. El `fieldset` deshabilitado excluye a `unidad` porque ese campo queda fuera de su primer `legend`. [Bloque III, tema 7, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#26-envío-y-validación).

## Pregunta 3 · C

`fieldset` agrupa los controles relacionados y `legend` proporciona el rótulo común del grupo. [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios).

## Pregunta 4 · D

Los paneles parten de 100 px cada uno. Los 300 px sobrantes se reparten en proporción 1:2. A recibe 100 px adicionales y B recibe 200 px adicionales. [Bloque III, tema 7, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#43-flexbox-y-grid).

## Pregunta 5 · C

Las comillas dobles agrupan `Cable, adaptador` en un solo campo. Las dos comas exteriores delimitan los tres campos del registro. [Bloque II, tema 3, § 4.2.1](../../bloque-02-tecnologia-basica/tema-03.md#421-csv).

## Pregunta 6 · B

La función flecha conserva el acceso a la variable `total` de `crearContador`. Con `total += n` se guarda la suma en esa variable y se devuelve su nuevo valor en cada llamada. [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 7 · A

`Promise.all([a, b])` cumple con un array en el orden de entrada una vez cumplidas ambas promesas. Si alguna se rechaza, la promesa resultante también se rechaza. [Bloque III, tema 7, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#95-scripts-y-asincronía).

## Pregunta 8 · D

La comparación `r.ok === true` selecciona la variante con `ok: true`. En esa rama, `r.id` tiene tipo `number`. [Bloque III, tema 7, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#101-entornos-y-lenguajes).

## Pregunta 9 · A

En PHP, el operador `===` compara identidad de tipo y valor sin aplicar coerción. La cadena `"101"` no satisface la comparación con el entero 101. [Bloque III, tema 7, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#103-php-sintaxis-y-datos).

## Pregunta 10 · B

El marcador `:codigo` pertenece al texto de la consulta. `execute` entrega el contenido de `$codigo` como valor del parámetro de la sentencia preparada. [Bloque III, tema 7, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#104-clases-acceso-a-datos-e-infraestructura-php).

## Pregunta 11 · B

El prefijo identifica los elementos del espacio de nombres del documento. El predicado conserva los trámites R1 y R3 y la ruta selecciona sus títulos. [Bloque III, tema 7, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#71-expresiones-y-selección).

## Pregunta 12 · C

En XPath 1.0, esos nombres de elemento sin prefijo buscan elementos sin espacio de nombres. Los de X1 pertenecen al espacio de nombres predeterminado del documento y no coinciden. [Bloque III, tema 7, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#71-expresiones-y-selección).

## Pregunta 13 · A

Los atributos `minOccurs` y `maxOccurs` limitan las apariciones del elemento local. Los valores 1 y 3 definen el intervalo inclusivo solicitado. [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 14 · A

`xsl:sort` se incluye antes de las demás instrucciones del bucle. Selecciona la prioridad, la compara como número y aplica orden ascendente. [Bloque III, tema 7, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#81-xsl-y-transformación).

## Pregunta 15 · A

La columna `solicitud_id` de `justificante` es única. Cambiar solo el identificador de la nueva fila no evita repetir la solicitud 101. [Bloque III, tema 3, § 2.2.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#221-tipos-sql-y-restricciones-de-integridad).

## Pregunta 16 · C

Composer lee el manifiesto `composer.json` y guarda las versiones resueltas en `composer.lock`. Esas versiones pueden reinstalarse de forma reproducible. [Bloque III, tema 7, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#102-ecosistemas-herramientas-y-pilas).

## Pregunta 17 · D

La API entiende la petición pero rechaza el tipo de su contenido porque admite JSON. El error de formato del cuerpo corresponde a 415. [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado).

## Pregunta 18 · D

WCAG 2.2, criterio 3.3.1, exige identificar el elemento con error y describirlo en texto cuando se detecta automáticamente. El borde puede mantenerse como señal complementaria. [Bloque III, tema 8, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-08.md#32-criterios-de-conformidad).

## Pregunta 19 · C

`LEFT JOIN` conserva las filas de `solicitud` sin coincidencia en `justificante`. El predicado de enlace vincula cada justificante con su solicitud. [Bloque III, tema 3, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#43-left-join-right-join-y-full-outer-join).

## Pregunta 20 · B

Selenium WebDriver controla un navegador y permite automatizar las interacciones del usuario. T1 puede enviar el formulario y comprobar el justificante en la interfaz. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).
