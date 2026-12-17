# Anexo explicativo de supuestos · Supuesto 4. Desarrollo de una aplicación para asistir en la consulta de documentación mediante inteligencia artificial

[Enunciado y cuestionario](../supuesto-04-enunciado.md) · [Solucionario](../supuesto-04-solucion.md)

## Pregunta 1 · D

En RAG, el servicio localiza fragmentos relevantes antes de generar la respuesta y los añade a la entrada que recibe el modelo. [Bloque II, tema 6, § 4.2](../../bloque-02-tecnologia-basica/tema-06.md#42-adaptación-prompts-y-recuperación).

## Pregunta 2 · C

La clave foránea `fragmento.documento_id` identifica el documento al que pertenece cada fragmento. La reunión con `documento.id` recupera su título. [Bloque III, tema 3, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#42-inner-join).

## Pregunta 3 · D

Los índices 1 y 2 de cada tupla corresponden a unidad y similitud. La comprensión conserva la tupla completa si coincide la unidad y se alcanza el umbral inclusivo. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 4 · C

La condición usa `strip()` para distinguir cadenas vacías o compuestas solo de espacios en blanco. La rama afirmativa devuelve `texto` original y mantiene sus espacios exteriores. [Bloque III, tema 2, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#41-programación-estructurada).

## Pregunta 5 · B

En una sesión ya inicializada, `tools/list` consulta las herramientas anunciadas por el servidor sin invocar ninguna de ellas. [Bloque II, tema 6, § 5.3](../../bloque-02-tecnologia-basica/tema-06.md#53-model-context-protocol-mcp).

## Pregunta 6 · B

La respuesta JSON-RPC reutiliza el identificador de la petición. El valor 17 permite al cliente reconocer a qué solicitud corresponde. [Bloque II, tema 6, § 5.3](../../bloque-02-tecnologia-basica/tema-06.md#53-model-context-protocol-mcp).

## Pregunta 7 · A

El identificador de unidad reside en el documento. El predicado sobre `d.unidad_id` aplica la autorización al documento asociado y vincula la unidad como valor del parámetro. [Bloque III, tema 3, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#33-predicados-y-operadores) y [Bloque III, tema 3, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#84-sql-estático-dinámico-y-parametrizado).

## Pregunta 8 · D

Adapter presenta al servicio la interfaz `Generador` y traduce sus operaciones a la interfaz del proveedor existente. [Bloque III, tema 4, § 9.3.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#931-adapter).

## Pregunta 9 · B

`textContent` inserta el valor como contenido textual del nodo. El navegador lo muestra como texto sin interpretarlo como marcado HTML. [Bloque III, tema 7, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#94-dom-y-eventos).

## Pregunta 10 · C

La solicitud se entiende y la identidad ya está acreditada. El rechazo por falta de permiso, sin ocultar el recurso, corresponde a 403 Forbidden. [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado).

## Pregunta 11 · C

El plazo de 0,1 s vence durante el `sleep` de 0,2 s. La corrutina `cliente()` acepta la cancelación, por lo que `wait_for` lanza `TimeoutError` y `consultar()` devuelve `"NO_DISPONIBLE"`. [Python 3.12, asyncio.wait_for](https://docs.python.org/3.12/library/asyncio-task.html#asyncio.wait_for) · [Bloque III, tema 2, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#62-procedimientos-y-funciones).

## Pregunta 12 · B

El almacén contiene datos históricos. Agregarlos y consultarlos por dimensiones de tiempo y unidad corresponde a procesamiento analítico en línea. [Bloque II, tema 6, § 11.1](../../bloque-02-tecnologia-basica/tema-06.md#111-características).

## Pregunta 13 · D

El par mes y unidad identifica cada fila. Un mes puede repetirse en filas de unidades distintas porque la clave exige unicidad del par completo. [Bloque III, tema 1, § 3.2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#325-claves-simples-y-compuestas).

## Pregunta 14 · A

Agrupar por `unidad_id` produce un grupo por unidad. `SUM(consultas)` totaliza todas sus filas históricas y devuelve una suma por grupo. [Bloque III, tema 3, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#52-group-by-y-having).

## Pregunta 15 · B

`ROLLUP(mes, unidad_id)` genera cuatro combinaciones de mes y unidad, dos subtotales por mes y un total general. El resultado contiene siete filas. [PostgreSQL 17, conjuntos de agrupación](https://www.postgresql.org/docs/17/queries-table-expressions.html#QUERIES-GROUPING-SETS) · [Bloque III, tema 3, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#52-group-by-y-having).

## Pregunta 16 · C

La extensión `autodoc` de Sphinx incorpora los docstrings de módulos y objetos Python a la documentación generada, que puede publicarse como HTML. [Bloque III, tema 9, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#23-documentación).

## Pregunta 17 · A

El modelo representa cada mes mediante su primer día. Comparar `mes` con el literal de fecha `DATE '2026-01-01'` selecciona enero de 2026. [Bloque III, tema 3, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#14-sintaxis-identificadores-y-literales).

## Pregunta 18 · A

El decorador `@pytest.fixture` registra una fixture. pytest la resuelve cuando una función de prueba incluye su nombre entre los parámetros. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 19 · C

La multiplicidad del extremo de fragmento admite cero. Se puede almacenar el documento antes de poblar los fragmentos que deben apuntar a él. [Bloque III, tema 1, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#24-cardinalidad-y-participación).

## Pregunta 20 · B

Con ambos filtros se descartan los dos fragmentos. Si se omite el filtro de unidad, pasa el de 0,90. Si se omite el umbral, pasa el autorizado con 0,60. [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).
