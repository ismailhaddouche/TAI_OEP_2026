# Anexo explicativo de tests · II.5. Sistemas de gestión de bases de datos

[Cuestionario y solucionario](../../tests/bloque-02-tema-05.md)

## Pregunta 2 · D

Los sistemas NoSQL abarcan distintos modelos y sus garantías dependen del gestor. MongoDB admite transacciones multidocumento en configuraciones compatibles. [Bloque II, tema 5, § 5.1](../../bloque-02-tecnologia-basica/tema-05.md#51-familias-de-modelos) y [§ 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 6 · A

La búsqueda inicial desciende por las claves separadoras hasta la primera hoja. Los enlaces entre hojas permiten recorrer el intervalo desde ese punto. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 17 · C

El optimizador estima el coste de planes de ejecución, incluidas las opciones de acceso y de reunión. Los privilegios regulan las operaciones que un rol puede realizar sobre la base de datos. [Bloque II, tema 5, § 2.2](../../bloque-02-tecnologia-basica/tema-05.md#22-procesamiento-de-consultas-y-gestión-de-datos) y [§ 9](../../bloque-02-tecnologia-basica/tema-05.md#9-seguridad-y-acceso).

## Pregunta 24 · D

`COMMIT` confirma una transacción. `CREATE TABLE`, `ALTER TABLE` y `DROP TABLE` operan sobre la definición del esquema. [Bloque II, tema 5, § 2.3](../../bloque-02-tecnologia-basica/tema-05.md#23-lenguajes-e-interfaces).

## Pregunta 29 · B

`PX 60` fija 60 milisegundos. Para fijar 60 segundos se puede usar `PX 60000`, `EX 60` o la forma `SETEX` con 60 como tiempo de vida. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 39 · B

En replicación asíncrona, el primario puede confirmar al cliente mientras las réplicas todavía tienen cambios pendientes. Una réplica promocionada tras un fallo puede carecer de esos cambios. [Bloque II, tema 5, § 8.2](../../bloque-02-tecnologia-basica/tema-05.md#82-topologías-y-confirmación-de-las-réplicas).

## Pregunta 53 · A

Incrustar los datos permite recuperarlos con el documento principal y modificar sus campos en una escritura atómica. Las copias del mismo dato en otros documentos requieren actualizaciones propias. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 57 · B

Una relación es un conjunto de tuplas sin orden intrínseco. La clave primaria aporta identificación, mientras que el dominio delimita los valores de un atributo y el grado cuenta los atributos. [Bloque II, tema 5, § 3.1](../../bloque-02-tecnologia-basica/tema-05.md#31-modelo-relacional) y [§ 3.2](../../bloque-02-tecnologia-basica/tema-05.md#32-claves-e-integridad).

## Pregunta 63 · A

La vista ordinaria define una tabla virtual a partir de una consulta. La vista materializada almacena el resultado y necesita un mecanismo de refresco. [Bloque II, tema 5, § 3.3](../../bloque-02-tecnologia-basica/tema-05.md#33-tablas-y-vistas).

## Pregunta 69 · C

La partición divide filas o columnas entre fragmentos. La replicación conserva copias del mismo conjunto de datos o fragmento en distintos nodos. [Bloque II, tema 5, § 8.1](../../bloque-02-tecnologia-basica/tema-05.md#81-partición-replicación-y-escalabilidad).

## Pregunta 76 · A

En una colección ordinaria no fragmentada, el campo `_id` identifica un documento de forma única. Una segunda inserción con el mismo valor vulnera esa unicidad. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 94 · A

El registro del cambio debe quedar persistente antes de que se escriba la página de datos modificada. El orden permite reconstruir los cambios a partir del registro si se produce un fallo. [Bloque II, tema 5, § 6.4](../../bloque-02-tecnologia-basica/tema-05.md#64-registro-y-recuperación).

## Pregunta 100 · C

La inserción activa las posiciones que se consultarán al comprobar ese elemento. En el filtro estándar sin borrados, esas posiciones permanecen activas. Un elemento ausente sí puede compartirlas con elementos insertados y producir un falso positivo. [Bloque II, tema 5, § 7.3](../../bloque-02-tecnologia-basica/tema-05.md#73-árboles-lsm-y-filtro-de-bloom).
