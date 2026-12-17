# Anexo explicativo de supuestos · Supuesto 1. Desarrollo de una aplicación para gestionar pedidos y existencias de material

[Enunciado y cuestionario](../supuesto-01-enunciado.md) · [Solucionario](../supuesto-01-solucion.md)

## Pregunta 1 · D

El optimizador compara planes candidatos. Estima el coste de alternativas que pueden variar el orden de las reuniones o la vía de acceso a los datos. [Bloque II, tema 5, § 2.2](../../bloque-02-tecnologia-basica/tema-05.md#22-procesamiento-de-consultas-y-gestión-de-datos).

## Pregunta 2 · C

El módulo tramita operaciones individuales de escritura sobre los datos operativos del almacén. Es una carga de procesamiento de transacciones en línea, OLTP. [Bloque II, tema 6, § 11.1](../../bloque-02-tecnologia-basica/tema-06.md#111-características).

## Pregunta 3 · A

Flyway ejecuta migraciones versionadas de esquema y registra qué migraciones se han aplicado en la base. [Bloque III, tema 5, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#15-bibliotecas-estándar-y-herramientas-externas).

## Pregunta 4 · B

El pedido determina la unidad y esta su nombre. El producto determina nombre y precio, y el par determina la cantidad. Como ninguna dependencia permite deducir uno de los identificadores a partir de los demás atributos, ambos son necesarios. [Bloque III, tema 1, § 3.2.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#322-superclave-y-clave-candidata) y [Bloque III, tema 1, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#64-cierre-de-atributos-y-obtención-de-claves-candidatas).

## Pregunta 5 · D

Los valores son atómicos y se cumple la primera forma normal. El precio y el nombre del producto dependen solo de `producto_id`, que es una parte propia de la clave compuesta, por lo que se incumple 2FN. [Bloque III, tema 1, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#72-primera-forma-normal-1fn) y [Bloque III, tema 1, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#73-segunda-forma-normal-2fn).

## Pregunta 6 · C

De `pedido_id → unidad_id` y `unidad_id → unidad_nombre` se deduce `pedido_id → unidad_nombre` por transitividad. [Bloque III, tema 1, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#62-dependencias-completas-parciales-y-transitivas).

## Pregunta 7 · C

La unicidad de la combinación `(pedido_id, producto_id)` prohíbe repetir el producto dentro del mismo pedido. Otro pedido forma un par distinto y puede incluirlo. [Bloque III, tema 1, § 3.2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#325-claves-simples-y-compuestas).

## Pregunta 8 · A

La subconsulta correlacionada busca pedidos aprobados de la unidad actual. `NOT EXISTS` admite Personal, que solo tiene un pendiente, y Archivo, que carece de pedidos. [Bloque III, tema 3, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#62-subconsultas-correlacionadas-y-exists).

## Pregunta 9 · D

La reunión externa conserva Archivo y le asigna valores nulos en las columnas de `pedido`. `COUNT(p.id)` ignora esos nulos y devuelve cero para esa unidad. [Bloque III, tema 3, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#53-agrupar-incluyendo-filas-sin-correspondencia).

## Pregunta 10 · C

Q3 agrupa las líneas por pedido y suma cantidad por precio unitario. En el 101, `2 × 10 + 1 × 30 = 50` euros. [Bloque III, tema 3, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#51-funciones-de-agregación).

## Pregunta 11 · B

El filtro debe evaluar un agregado por grupo. `HAVING SUM(l.cantidad * p.precio) >= 50` se aplica después de formar los grupos. [Bloque III, tema 3, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#52-group-by-y-having).

## Pregunta 12 · C

El pedido 101 contiene 10 y 20, y el 102 contiene 20. `INTERSECT` sin `ALL` devuelve los valores presentes en ambos resultados, sin duplicados. [Bloque III, tema 3, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#54-operaciones-de-conjuntos).

## Pregunta 13 · B

La subconsulta devuelve 1 y `NULL`. La unidad 1 coincide con un valor de la lista, y las otras comparaciones conservan un resultado desconocido por el nulo. Ninguna fila satisface el `WHERE`. [Bloque III, tema 3, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#63-not-in-y-el-problema-de-los-nulos).

## Pregunta 14 · D

Los pedidos 101 y 104 empatan a 50 euros y comparten el rango 1. `DENSE_RANK` continúa sin saltos: asigna el rango 2 al pedido 102 (30 euros) y el rango 3 al 103 (20 euros). [PostgreSQL 17, funciones de ventana](https://www.postgresql.org/docs/17/functions-window.html) · [Bloque III, tema 3, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#66-funciones-de-ventana).

## Pregunta 15 · B

La misma instrucción comprueba `id = 10 AND stock >= 2` y, si se cumplen ambos predicados, actualiza el stock restando dos unidades. [Bloque III, tema 3, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#71-insert-update-y-delete).

## Pregunta 16 · C

En PostgreSQL 17, `EXPLAIN (FORMAT JSON)` devuelve el plan en JSON con los costes estimados habilitados por defecto. Añadir `ANALYZE TRUE` ejecutaría Q3. [Bloque III, tema 3, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#82-índices-y-optimización-en-oracle).

## Pregunta 17 · B

La primera actualización deja el producto 10 en 18. El retroceso al punto de salvaguarda deshace solo la segunda y conserva en 15 el producto 20. `COMMIT` confirma ese resultado. [Bloque III, tema 3, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#74-transacciones-y-propiedades-acid).

## Pregunta 18 · A

El disparador previo a la inserción solicita el primer valor de la secuencia, 1000, para la fila con identificador nulo. La segunda fila ya trae un identificador y conserva 2000. [Bloque III, tema 3, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#25-objetos-de-esquema-secuencias-e-identidades) y [Bloque III, tema 3, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#102-before-after-e-instead-of).

## Pregunta 19 · D

SQLite permite abrir un archivo de base de datos desde el proceso de la aplicación sin poner en marcha un servidor separado. [Bloque II, tema 5, § 1.2](../../bloque-02-tecnologia-basica/tema-05.md#12-modelos-y-despliegue).

## Pregunta 20 · B

Sin `GROUP BY`, la agregación devuelve una fila aun cuando no haya líneas y `SUM` resulta nulo. `NVL` lo transforma en cero y el parámetro `OUT` entrega ese valor al invocador. [Bloque III, tema 3, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#51-funciones-de-agregación) y [Bloque III, tema 3, § 9.2.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#923-modos-de-parámetros) y [Bloque III, tema 3, § 9.5.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#951-cursores-implícitos-y-select-into).
