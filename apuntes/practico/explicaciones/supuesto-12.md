# Anexo explicativo de supuestos · Supuesto 12. Desarrollo de una aplicación para gestionar documentos y controlar sus versiones

[Enunciado y cuestionario](../supuesto-12-enunciado.md) · [Solucionario](../supuesto-12-solucion.md)

## Pregunta 1 · A

El CLR ejecuta el código intermedio CIL dentro del entorno administrado de .NET. Entre sus servicios está la gestión de memoria. [Bloque III, tema 5, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#62-cli-clr-y-ensamblados).

## Pregunta 2 · C

El operador `??` toma el entero cuando valor no es nulo y usa cero en otro caso. El resultado se suma al acumulador total. [Bloque III, tema 2, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#34-operadores-sobre-bits-y-otros-operadores).

## Pregunta 3 · A

WCF Client aporta a .NET 8 las bibliotecas cliente de `System.ServiceModel`. El cliente invoca al adaptador SOAP mediante un proxy generado a partir del WSDL del servicio. [Bloque III, tema 5, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#71-modelos-de-aplicación) y [Bloque III, tema 5, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#93-apis-http-y-comunicación).

## Pregunta 4 · D

El método de Documento es virtual y el objeto efectivo es Informe. La llamada usa la sobrescritura y, por tanto, imprime Informe. [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos).

## Pregunta 5 · D

Decorator conserva la interfaz del repositorio y envuelve el objeto existente. Puede medir cada llamada antes y después de delegarla al original. [Bloque III, tema 4, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#93-patrones-estructurales).

## Pregunta 6 · D

`Scoped` hace que las resoluciones del mismo contexto de EF Core dentro de la petición compartan una instancia. Otra petición dispone de un ámbito distinto. [Bloque III, tema 5, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#72-host-capas-e-inyección-de-dependencias).

## Pregunta 7 · A

`PARTITION BY documento_id` reinicia la numeración para cada documento. Dentro de cada grupo, `ORDER BY numero DESC` asigna la posición 1 a la versión de número más alto. [Bloque III, tema 3, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#66-funciones-de-ventana).

## Pregunta 8 · C

El filtro conserva la versión 11 del Manual y la 21 del Informe anual. La suma de sus tamaños es 120 + 150 = 270 KiB. [Bloque III, tema 3, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#51-funciones-de-agregación) y [Bloque III, tema 3, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#52-group-by-y-having).

## Pregunta 9 · D

Q3 afecta a las dos versiones del documento 1, incluso a la que ya estaba publicada. En SQL Server el disparador se ejecuta por sentencia y encuentra ambas filas en inserted, así que inserta dos filas de auditoría. [Bloque III, tema 3, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#103-nivel-de-fila-y-nivel-de-instrucción) y [Bloque III, tema 3, § 10.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#106-comparación-de-disparadores-por-motor).

## Pregunta 10 · B

`EXEC` invoca el procedimiento almacenado. La asignación a `@documento_id` pasa el valor 2 al parámetro por nombre. [Bloque III, tema 3, § 9.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#97-comparación-de-dialectos).

## Pregunta 11 · A

La ruta absoluta entra en catalogo y conserva el documento que tiene el atributo id igual a 2. Su hijo titulo contiene Informe anual. [Bloque III, tema 7, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#71-expresiones-y-selección).

## Pregunta 12 · C

El predicado restringe la ruta al documento 2 antes de seleccionar sus versiones. La función `count` cuenta esos nodos y devuelve 1. [Bloque III, tema 7, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#72-ejes-y-funciones).

## Pregunta 13 · B

`xs:positiveInteger` admite enteros estrictamente mayores que cero. `use="required"` obliga a que el elemento incluya el atributo. [Bloque III, tema 7, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#62-xsd-tipos-restricciones-y-estructura).

## Pregunta 14 · B

`xsl:value-of` obtiene el valor de cadena del hijo titulo en el contexto del documento actual. La transformación escribe el texto sin copiar su etiqueta. [Bloque III, tema 7, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#81-xsl-y-transformación).

## Pregunta 15 · D

En JSON, true sin comillas es un literal booleano. Con comillas se convierte en una cadena que no satisface el tipo exigido. [Bloque II, tema 3, § 4.2.2](../../bloque-02-tecnologia-basica/tema-03.md#422-json).

## Pregunta 16 · A

Para representar un fallo SOAP 1.2, `soap:Fault` debe ser el único elemento hijo del cuerpo de la respuesta. [W3C, SOAP 1.2, § 5.4](https://www.w3.org/TR/soap12-part1/#soapfault) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 17 · A

PNG puede preservar una imagen RGB de 24 bits con compresión sin pérdida. La paleta de 256 colores de GIF no representa todos los colores presentes en la imagen descrita. [Bloque II, tema 3, § 4.4](../../bloque-02-tecnologia-basica/tema-03.md#44-formatos-de-imagen).

## Pregunta 18 · B

Un kibibyte contiene 1024 bytes. Al multiplicar por 150 se obtienen 153 600 bytes de contenido. [Bloque II, tema 1, § 2.2](../../bloque-02-tecnologia-basica/tema-01.md#22-unidades-de-información).

## Pregunta 19 · C

Testcontainers for .NET permite que las pruebas arranquen una instancia temporal del SGBD. Así se comprueba la persistencia contra SQL Server con los disparadores y las restricciones del caso. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 20 · C

Deshabilitar DTD y entidades externas evita que el analizador resuelva referencias externas innecesarias al leer XML de terceros. La medida actúa sobre la causa de la exposición. [Bloque III, tema 6, § 11.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#113-seguridad-de-apis).
