# Anexo explicativo de supuestos · Supuesto 11. Desarrollo de una aplicación para tramitar expedientes y vincular documentos

[Enunciado y cuestionario](../supuesto-11-enunciado.md) · [Solucionario](../supuesto-11-solucion.md)

## Pregunta 1 · D

Cada expediente tiene una clave foránea obligatoria a una unidad. La unidad puede aparecer en varios expedientes o en ninguno, como Contratación. [Bloque III, tema 1, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#24-cardinalidad-y-participación).

## Pregunta 2 · C

La unicidad de la pareja expediente y documento evita guardar dos veces el mismo vínculo. Un expediente o un documento puede repetirse por separado en parejas distintas. [Bloque III, tema 1, § 3.2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#325-claves-simples-y-compuestas).

## Pregunta 3 · D

La clave provisional es compuesta y el estado depende solo de `expediente_id`. La dependencia de un atributo no primo respecto de una parte de la clave incumple 2FN. [Bloque III, tema 1, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#73-segunda-forma-normal-2fn).

## Pregunta 4 · C

La clave foránea exige una fila de unidad con identificador 99. Como no existe en los datos dados, se rechaza la inserción por integridad referencial. [Bloque III, tema 3, § 2.2.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#221-tipos-sql-y-restricciones-de-integridad).

## Pregunta 5 · B

`GROUP BY u.id` forma un grupo por unidad y `ORDER BY u.id` los ordena por identificador. El `LEFT JOIN` conserva Contratación con `e.id` nulo y `COUNT(e.id)` da cero para esa unidad. [Bloque III, tema 3, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#53-agrupar-incluyendo-filas-sin-correspondencia).

## Pregunta 6 · B

El `WHERE` conserva solo pendientes antes de agrupación. `HAVING COUNT(*) >= 2` aplica el mínimo al número de filas de cada grupo. [Bloque III, tema 3, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#52-group-by-y-having).

## Pregunta 7 · A

El filtro exige a la vez la unidad 10 y una fecha nula. Los expedientes 101 y 103 están pendientes y cumplen ambas condiciones. El 102 tiene fecha de cierre. [Bloque III, tema 3, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#34-null-y-lógica-ternaria).

## Pregunta 8 · A

`ROLLBACK` revierte los cambios de T1. Como 101 estaba pendiente y sin fecha de cierre antes de la actualización, esos valores se conservan. [Bloque III, tema 3, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#74-transacciones-y-propiedades-acid).

## Pregunta 9 · B

El índice compuesto sobre unidad y estado puede apoyar la consulta por ambos atributos. `CREATE INDEX` sin `UNIQUE` permite repetir la combinación. [Bloque III, tema 3, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#82-índices-y-optimización-en-oracle).

## Pregunta 10 · D

`JdbcTemplate` pertenece a Spring JDBC. Ejecuta las consultas declaradas por la aplicación mediante JDBC y admite el enlace de valores. [Bloque III, tema 5, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#15-bibliotecas-estándar-y-herramientas-externas).

## Pregunta 11 · C

La llamada se hace sobre el literal no nulo `"PENDIENTE"`. `String.equals` compara el contenido y devuelve falso si el argumento es nulo. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias).

## Pregunta 12 · C

La sobrescritura conserva el tipo de retorno `void`, el parámetro `String` y la visibilidad `public`. Así cumple el contrato del método abstracto. [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos).

## Pregunta 13 · A

`filter` conserva los expedientes 101, 103 y 105, y `map` extrae el asunto de cada uno. `forEachOrdered` los pasa al notificador en el orden de la lista. [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 14 · B

`@ManyToOne(optional = false)` exige una unidad por expediente y permite compartirla entre varios. `nullable = false` declara la columna obligatoria y omitir `unique = true` permite repetir su valor. [Bloque III, tema 5, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#33-relaciones-carga-y-cascadas).

## Pregunta 15 · A

`ResponseEntity.created(uri)` construye la respuesta con estado 201 y cabecera `Location`. Invocar `build()` produce una respuesta sin añadir contenido. [Bloque III, tema 5, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#15-bibliotecas-estándar-y-herramientas-externas) y [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 16 · D

El alimentador permite pasar varias hojas y el escáner dúplex capta las dos caras. OCR convierte el texto de las imágenes en caracteres consultables. [Bloque II, tema 2, § 5.1](../../bloque-02-tecnologia-basica/tema-02.md#51-escáneres-y-captura-de-documentos) y [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-formatos-tratamiento-y-reconocimiento).

## Pregunta 17 · A

El prefijo ocupa 16 bytes, ya que cada byte contiene 8 bits y `128 / 8 = 16`. Contando desde cero, el primer byte posterior al prefijo está en el desplazamiento 16. [Bloque II, tema 1, § 2.2](../../bloque-02-tecnologia-basica/tema-01.md#22-unidades-de-información).

## Pregunta 18 · B

El atributo `for` de `label` referencia el identificador `asunto`. Esa coincidencia asocia explícitamente el texto visible al control. [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios).

## Pregunta 19 · C

Las longitudes 5 y 100 son los extremos válidos. Los valores 4 y 101 comprueban respectivamente el rechazo inmediatamente por debajo y por encima. [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).

## Pregunta 20 · D

OpenAPI Generator toma el contrato OpenAPI como entrada y genera bibliotecas cliente para distintos lenguajes y plataformas. [Bloque III, tema 9, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#23-documentación).
