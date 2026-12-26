# Anexo explicativo de tests · III.3. Lenguajes de interrogación de bases de datos. Estándar ANSI SQL. Procedimientos almacenados. Eventos y disparadores.

[Cuestionario y solucionario](../bloque-03-tema-03.md)

## Pregunta 1 · D

`COMMIT` confirma los cambios de una transacción y `ROLLBACK` los revierte. Ambas instrucciones pertenecen al lenguaje de control de transacciones (TCL). [Bloque III, tema 3, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#13-categorías-de-instrucciones) · [Bloque III, tema 3, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#74-transacciones-y-propiedades-acid).

## Pregunta 2 · C

`AUTHID CURRENT_USER` aplica los derechos del invocador al ejecutar la rutina. `AUTHID DEFINER` conserva el contexto de derechos del definidor. [Oracle 19c, derechos de invocador y definidor](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/invokers-rights-and-definers-rights-authid-property.html) · [Bloque III, tema 3, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#93-procedimientos-almacenados-en-oracle).

## Pregunta 3 · D

El `LEFT JOIN` conserva a cada cliente sin pedidos y rellena con nulos las columnas de `p`. Como `p.id` es una clave primaria y nunca es nulo en un pedido real, `WHERE p.id IS NULL` selecciona exactamente esos clientes. [Oracle 19c, reuniones](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Joins.html) · [Bloque III, tema 3, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#44-diferencia-entre-on-y-where-en-outer-join) · [Bloque III, tema 3, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#45-outer-join-y-where-is-null).

## Pregunta 4 · C

SQL:2003 incorporó los generadores de secuencia. `CREATE SEQUENCE` define un objeto que suministra números sucesivos independientemente de una tabla concreta. [ISO/IEC 9075-2:2003](https://www.iso.org/standard/34133.html) · [Bloque III, tema 3, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#12-ansi-sql-e-isoiec-9075) · [Bloque III, tema 3, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#25-objetos-de-esquema-secuencias-e-identidades).

## Pregunta 5 · C

En MySQL 8.4 se declara la tarea con `CREATE EVENT`. Para una sola ejecución se indica el momento con `ON SCHEDULE AT` y, tras `DO`, la acción. [MySQL 8.4, CREATE EVENT](https://dev.mysql.com/doc/refman/8.4/en/create-event.html) · [Bloque III, tema 3, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#114-mysql-event-scheduler).

## Pregunta 6 · D

`ALL` exige que la comparación sea verdadera para cada valor que devuelve la subconsulta. Si esta no devuelve filas, la condición universal se cumple. [MySQL 8.4, subconsultas con ALL](https://dev.mysql.com/doc/refman/8.4/en/all-subqueries.html) · [Bloque III, tema 3, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#61-subconsultas-escalares-y-de-varias-filas).

## Pregunta 7 · B

SQL Server Agent administra trabajos programados compuestos por pasos. Un trabajo puede tener una programación asociada y ejecutarse automáticamente cuando el agente está activo. [Microsoft Learn, SQL Server Agent](https://learn.microsoft.com/en-us/ssms/agent/sql-server-agent) · [Bloque III, tema 3, § 11.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#115-comparación-de-planificadores).

## Pregunta 8 · C

`WITH` define una expresión común de tabla o CTE. El resto de la sentencia puede usar su nombre para referirse al resultado intermedio. [PostgreSQL 18, consultas WITH](https://www.postgresql.org/docs/18/queries-with.html) · [Bloque III, tema 3, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#65-tablas-derivadas-y-expresiones-comunes-de-tabla).

## Pregunta 9 · B

`SYSDATE` devuelve un `DATE` con la fecha y la hora del sistema del servidor Oracle. `CURRENT_DATE` usa la zona horaria de la sesión. [Oracle 19c, SYSDATE](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/SYSDATE.html) · [Bloque III, tema 3, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#36-funciones-específicas-de-oracle).

## Pregunta 10 · A

La especificación del paquete declara la interfaz pública. El `PACKAGE BODY` implementa sus subprogramas y puede añadir elementos privados. [Oracle 19c, paquetes PL/SQL](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/plsql-packages.html) · [Bloque III, tema 3, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#96-paquetes-plsql).

## Pregunta 11 · C

`TRUNCATE TABLE` elimina todas las filas y conserva la definición de la tabla. Para eliminar solo las filas que cumplen un predicado se utiliza `DELETE` con `WHERE`. [Oracle 19c, TRUNCATE TABLE](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/TRUNCATE-TABLE.html) · [Bloque III, tema 3, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#73-diferencias-entre-delete-truncate-y-drop).

## Pregunta 12 · C

`EXISTS` resulta verdadero si la subconsulta devuelve al menos una fila. Una subconsulta correlacionada puede comprobar esa existencia para cada cliente de la consulta exterior. [Bloque III, tema 3, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#62-subconsultas-correlacionadas-y-exists).

## Pregunta 13 · D

SQL/PSM es la parte de ISO/IEC 9075 dedicada a los módulos almacenados persistentes. Define construcciones procedimentales para rutinas almacenadas. [ISO/IEC 9075-4:2023, SQL/PSM](https://www.iso.org/standard/76585.html) · [Bloque III, tema 3, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#12-ansi-sql-e-isoiec-9075) · [Bloque III, tema 3, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#91-concepto-finalidad-y-diferencias).

## Pregunta 14 · A

Si se omite el modo de un parámetro formal en PL/SQL, se interpreta como `IN`. El parámetro recibe un valor de entrada. [Oracle 19c, parámetros de subprogramas](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/subprogram-parameters.html) · [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql) · [Bloque III, tema 3, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#93-procedimientos-almacenados-en-oracle).

## Pregunta 15 · A

En el modelo evento–condición–acción, el evento activa el disparador. Si la condición aplicable se cumple, se ejecuta la acción. [Bloque III, tema 3, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#101-concepto-y-mecanismo-evento-condición-acción).

## Pregunta 16 · C

`CASE` selecciona el resultado del primer `WHEN` que cumple su condición. `ELSE` proporciona el valor que corresponde cuando no se cumple ningún caso. [Bloque III, tema 3, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#35-funciones-escalares-y-case).

## Pregunta 17 · C

`BULK COLLECT` recupera varias filas a la vez en una o varias colecciones PL/SQL. Así se reduce el número de intercambios con el motor SQL respecto a recuperar una fila en cada `FETCH`. [Oracle 19c, operaciones SQL en bloque](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/bulk-sql-and-bulk-binding.html) · [Bloque III, tema 3, § 7.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#77-registro-de-transacciones-y-operaciones-masivas) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 18 · A

En un patrón `LIKE`, `_` representa exactamente un carácter y `%` admite una secuencia de longitud variable. `LIKE 'A__'` describe el prefijo y los dos caracteres adicionales. [Bloque III, tema 3, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#33-predicados-y-operadores).

## Pregunta 19 · D

En `CREATE EVENT` de MySQL, `ON SCHEDULE EVERY 1 DAY` programa una ejecución recurrente cada día. `AT` fija la fecha y hora de una única ejecución. [MySQL 8.4, CREATE EVENT](https://dev.mysql.com/doc/refman/8.4/en/create-event.html) · [Bloque III, tema 3, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#114-mysql-event-scheduler).

## Pregunta 20 · D

`STR_TO_DATE` interpreta una cadena empleando el formato indicado y devuelve un valor temporal. `DATE_FORMAT` realiza la conversión inversa en el sentido de producir texto a partir de una fecha. [MySQL 8.4, funciones temporales](https://dev.mysql.com/doc/refman/8.4/en/date-and-time-functions.html#function_str-to-date) · [Bloque III, tema 3, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#35-funciones-escalares-y-case).

## Pregunta 21 · C

El disparador `INSTEAD OF` intercepta la operación sobre la vista y ejecuta la acción definida en su cuerpo. Esa acción puede escribir en las tablas base que correspondan. [Oracle 19c, disparadores DML](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/dml-triggers.html) · [Bloque III, tema 3, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#102-before-after-e-instead-of) · [Bloque III, tema 3, § 10.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#105-disparadores-before-e-instead-of).

## Pregunta 22 · D

`DROP TABLE` elimina tanto las filas como el objeto de esquema que las contiene. Tras la operación, la tabla ya no está disponible como estructura. [Bloque III, tema 3, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#24-modificación-y-eliminación-de-estructuras) · [Bloque III, tema 3, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#73-diferencias-entre-delete-truncate-y-drop).

## Pregunta 23 · A

La confirmación en dos fases (2PC) pregunta primero a los participantes si están preparados. El coordinador decide después si todos confirman o si se aborta la transacción. [Oracle 19c, transacciones distribuidas](https://docs.oracle.com/en/database/oracle/oracle-database/19/admin/managing-distributed-transactions.html) · [Bloque III, tema 3, § 7.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#76-transacciones-locales-y-distribuidas).

## Pregunta 24 · A

`ORDER BY nota DESC, id ASC` ordena primero de mayor a menor nota. Dentro de cada empate, el identificador menor aparece antes. [Bloque III, tema 3, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#32-duplicados-y-ordenación).

## Pregunta 25 · C

En Oracle, `FOR EACH ROW` hace que la sección de fila del disparador DML se ejecute una vez por cada fila afectada y pueda usar sus valores anterior y nuevo. [Oracle 19c, disparadores DML](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/dml-triggers.html) · [Bloque III, tema 3, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#103-nivel-de-fila-y-nivel-de-instrucción) · [Bloque III, tema 3, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#104-auditoría-de-notas-en-oracle).

## Pregunta 26 · B

`DENY` registra una denegación explícita de un permiso en Transact-SQL. `REVOKE` retira una concesión o denegación previa del permiso. [Microsoft Learn, DENY](https://learn.microsoft.com/en-us/sql/t-sql/statements/deny-transact-sql) · [Bloque III, tema 3, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#13-categorías-de-instrucciones) · [Bloque III, tema 3, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#83-privilegios-y-roles-en-oracle).

## Pregunta 27 · B

`CREATE EVENT TRIGGER` registra en PostgreSQL un disparador que responde a eventos DDL admitidos, como `ddl_command_end`. [PostgreSQL 18, CREATE EVENT TRIGGER](https://www.postgresql.org/docs/18/sql-createeventtrigger.html) · [Bloque III, tema 3, § 10.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#106-comparación-de-disparadores-por-motor) · [Bloque III, tema 3, § 11.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#113-disparadores-ddl-y-eventos-del-sistema-en-oracle).

## Pregunta 28 · B

`EXECUTE IMMEDIATE` ejecuta una sentencia o un bloque PL/SQL construidos en tiempo de ejecución. Los valores externos pueden pasarse como parámetros enlazados. [Oracle 19c, SQL dinámico nativo](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/native-dynamic-sql.html) · [Bloque III, tema 3, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#84-sql-estático-dinámico-y-parametrizado) · [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql).

## Pregunta 29 · D

PostgreSQL expone los argumentos escritos al crear el disparador en el array `TG_ARGV`. El primer argumento está en la posición 0 de ese array. [PostgreSQL 18, funciones de disparador](https://www.postgresql.org/docs/18/plpgsql-trigger.html) · [Bloque III, tema 3, § 10.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#107-riesgos-y-criterios-de-uso).

## Pregunta 30 · A

`SYS_REFCURSOR` es un tipo de cursor de referencia débil predefinido por Oracle. Puede apuntar a resultados de estructuras distintas sin declarar un tipo de fila fijo. [Oracle 19c, variables cursor](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/cursor-variables.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 31 · D

`SIGNAL` permite a un programa almacenado de MySQL generar una condición de error. Se puede indicar su `SQLSTATE` y un mensaje explicativo. [MySQL 8.4, SIGNAL](https://dev.mysql.com/doc/refman/8.4/en/signal.html) · [Bloque III, tema 3, § 9.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#97-comparación-de-dialectos).

## Pregunta 32 · C

`CHECK` rechaza una fila cuando la condición resulta falsa. Si al evaluarla se obtiene `UNKNOWN` por un nulo, la fila puede pasar la restricción y hace falta `NOT NULL` cuando también deba impedirse ese valor. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 3, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#22-tipos-y-restricciones) · [Bloque III, tema 3, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#34-null-y-lógica-ternaria).

## Pregunta 33 · B

PL/SQL asigna el resultado de una expresión a una variable con `:=`. El operador `=` se emplea para comparar valores dentro de una condición. [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql).

## Pregunta 34 · D

`%ROWTYPE` declara un registro con campos que corresponden a las columnas de una tabla o del resultado de un cursor. Puede usarse para recoger una fila completa. [Oracle 19c, atributo %ROWTYPE](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/ROWTYPE-attribute.html) · [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 35 · C

SQL:2016 incorporó funcionalidades SQL/JSON para consultar datos JSON desde SQL. Entre ellas figuran expresiones que seleccionan datos mediante una ruta. [ISO/IEC 9075-2:2016](https://www.iso.org/standard/63556.html) · [Bloque III, tema 3, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#12-ansi-sql-e-isoiec-9075).

## Pregunta 36 · D

Un `SELECT INTO` escalar espera exactamente una fila. Como la búsqueda devuelve dos, PL/SQL genera `TOO_MANY_ROWS`. [Oracle 19c, SELECT INTO](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/SELECT-INTO-statement.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 37 · A

`DBMS_SCHEDULER` es el paquete de Oracle que gestiona trabajos y sus calendarios. Permite, por ejemplo, definir ejecuciones únicas o recurrentes. [Oracle 19c, DBMS_SCHEDULER](https://docs.oracle.com/en/database/oracle/oracle-database/19/arpls/DBMS_SCHEDULER.html) · [Bloque III, tema 3, § 11.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#112-oracle-dbms_scheduler).

## Pregunta 38 · B

En los disparadores de SQL Server, `deleted` contiene las imágenes anteriores e `inserted` las nuevas. Un `UPDATE` puede aportar filas a las dos tablas lógicas. [Microsoft Learn, tablas inserted y deleted](https://learn.microsoft.com/en-us/sql/relational-databases/triggers/use-the-inserted-and-deleted-tables) · [Bloque III, tema 3, § 10.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#106-comparación-de-disparadores-por-motor).

## Pregunta 39 · D

Al comparar la expresión con cada alternativa, `DECODE` considera equivalentes dos nulos. Esta regla es propia de `DECODE` en Oracle. [Oracle 19c, DECODE](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/DECODE.html) · [Bloque III, tema 3, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#36-funciones-específicas-de-oracle).

## Pregunta 40 · A

`VARCHAR2` almacena cadenas de longitud variable. Su límite se puede especificar en bytes con `BYTE` o en caracteres con `CHAR`. [Oracle 19c, tipos de datos SQL](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Data-Types.html) · [Bloque III, tema 3, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#22-tipos-y-restricciones).

## Pregunta 41 · A

En PostgreSQL, una función de disparador DML ordinaria se declara con `RETURNS trigger`. Los disparadores de eventos DDL usan un tipo de retorno distinto, `event_trigger`. [PostgreSQL 18, funciones de disparador](https://www.postgresql.org/docs/18/plpgsql-trigger.html) · [Bloque III, tema 3, § 10.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#106-comparación-de-disparadores-por-motor) · [Bloque III, tema 3, § 10.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#107-riesgos-y-criterios-de-uso).

## Pregunta 42 · D

`MERGE` permite actualizar coincidencias con `WHEN MATCHED` e insertar ausencias con `WHEN NOT MATCHED`. En Oracle 19c, la rama de actualización también puede eliminar las filas que acaba de actualizar si sus nuevos valores cumplen `DELETE WHERE`. [Oracle 19c, MERGE](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/MERGE.html) · [Bloque III, tema 3, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#72-merge-y-operaciones-de-inserción-o-actualización).

## Pregunta 43 · B

`SYS_CONNECT_BY_PATH` concatena los valores desde la raíz hasta la fila actual utilizando el separador indicado. Así se obtiene una ruta para cada fila del recorrido jerárquico. [Oracle 19c, SYS_CONNECT_BY_PATH](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/SYS_CONNECT_BY_PATH.html) · [Bloque III, tema 3, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#67-consultas-jerárquicas-en-oracle).

## Pregunta 44 · B

En `NUMBER(p,s)` de Oracle 19c, la precisión explícita `p` admite hasta 38 dígitos decimales. La escala `s` es un parámetro distinto. [Oracle 19c, tipos de datos SQL](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Data-Types.html) · [Bloque III, tema 3, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#22-tipos-y-restricciones).

## Pregunta 45 · D

En Oracle 19c, `MINUS` devuelve las filas distintas de la primera consulta que no aparecen en la segunda. El orden de los operandos determina el sentido de la diferencia. [Oracle 19c, operadores de conjuntos](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/The-UNION-ALL-INTERSECT-MINUS-Operators.html) · [Bloque III, tema 3, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#54-operaciones-de-conjuntos).

## Pregunta 46 · D

En el cuerpo PL/SQL de un disparador por fila de Oracle, `:OLD` accede a los valores anteriores y `:NEW` a los nuevos. Cada referencia se completa con el nombre de la columna. [Oracle 19c, disparadores DML](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/dml-triggers.html) · [Bloque III, tema 3, § 10.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#104-auditoría-de-notas-en-oracle).

## Pregunta 47 · A

PL/pgSQL es un lenguaje procedimental de PostgreSQL. Amplía SQL con variables, bloques y estructuras de control para escribir rutinas y funciones de disparador. [PostgreSQL 18, PL/pgSQL](https://www.postgresql.org/docs/18/plpgsql-overview.html) · [Bloque III, tema 3, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#15-principales-gestores-relacionales) · [Bloque III, tema 3, § 9.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#97-comparación-de-dialectos).

## Pregunta 48 · B

`LEVEL` da la profundidad de una fila dentro de una consulta jerárquica de Oracle. La raíz tiene nivel 1 y cada salto hacia un descendiente incrementa el valor. [Bloque III, tema 3, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#67-consultas-jerárquicas-en-oracle).

## Pregunta 49 · B

`LAG(importe)` recupera el importe de la fila anterior en el orden de la ventana. Al particionar por tienda y ordenar por fecha e identificador, la búsqueda queda restringida a la tienda correcta. [Bloque III, tema 3, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#66-funciones-de-ventana).

## Pregunta 50 · C

`@@ROWCOUNT` expone el total de filas afectadas o leídas por la última instrucción de Transact-SQL. Debe consultarse justo después del `UPDATE` para evitar que otra instrucción modifique su valor. [Microsoft Learn, @@ROWCOUNT](https://learn.microsoft.com/en-us/sql/t-sql/functions/rowcount-transact-sql) · [Bloque III, tema 3, § 9.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#97-comparación-de-dialectos).

## Pregunta 51 · D

`DISTINCT` compara la combinación de columnas o expresiones de la lista `SELECT`. Deja una sola aparición de cada fila de resultado. [Bloque III, tema 3, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#32-duplicados-y-ordenación).

## Pregunta 52 · D

`COUNT(*)` cuenta las tres filas. `COUNT(columna)` devuelve 1 y tanto `SUM(columna)` como `AVG(columna)` devuelven 7, pues las tres funciones omiten los valores nulos de la columna. [Bloque III, tema 3, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#51-funciones-de-agregación).

## Pregunta 53 · A

SQLite ejecuta el motor dentro del proceso de la aplicación a través de una biblioteca. La aplicación accede a la base sin conectarse a un servidor independiente. [SQLite, arquitectura del motor](https://www.sqlite.org/about.html) · [Bloque III, tema 3, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#15-principales-gestores-relacionales).

## Pregunta 54 · D

`DBMS_SCHEDULER.CREATE_JOB` crea un trabajo en Oracle. Puede asociar la acción y su programación directamente o referenciando objetos del planificador. [Oracle 19c, DBMS_SCHEDULER](https://docs.oracle.com/en/database/oracle/oracle-database/19/arpls/DBMS_SCHEDULER.html) · [Bloque III, tema 3, § 11.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#112-oracle-dbms_scheduler).

## Pregunta 55 · D

`INSTR` busca una subcadena y devuelve su posición. Aplicada al guion `-`, indica dónde aparece dentro del código. [Oracle 19c, INSTR](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/INSTR.html) · [Bloque III, tema 3, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#36-funciones-específicas-de-oracle).

## Pregunta 56 · B

`FULL OUTER JOIN` conserva las coincidencias, las inscripciones sin pago y los pagos sin inscripción. Rellena con nulos los atributos del lado sin pareja. [Oracle 19c, reuniones](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Joins.html) · [Bloque III, tema 3, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#43-left-join-right-join-y-full-outer-join).

## Pregunta 57 · A

`START WITH` selecciona las filas que actuarán como raíces. `CONNECT BY` define la relación que Oracle usa para encontrar descendientes. [Oracle 19c, consultas jerárquicas](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Hierarchical-Queries.html) · [Bloque III, tema 3, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#67-consultas-jerárquicas-en-oracle).

## Pregunta 58 · B

`COALESCE` examina los argumentos en el orden indicado y devuelve el primero distinto de `NULL`. Si no hay ningún teléfono informado, devuelve `NULL`. [Bloque III, tema 3, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#34-null-y-lógica-ternaria).

## Pregunta 59 · A

Tras un `FETCH`, `%FOUND` indica si la operación recuperó una fila. `%NOTFOUND` señala lo contrario. [Oracle 19c, atributos de cursores](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/named-cursor-attribute.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 60 · A

`CAST(expresión AS tipo)` declara una conversión explícita e indica el tipo de destino. Su aplicación requiere que la conversión sea válida en el motor. [Bloque III, tema 3, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#35-funciones-escalares-y-case).

## Pregunta 61 · B

`CREATE`, `ALTER` y `DROP` definen, modifican y eliminan objetos de la base de datos. Se clasifican como instrucciones de definición de datos o DDL. [Bloque III, tema 3, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#13-categorías-de-instrucciones) · [Bloque III, tema 3, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#24-modificación-y-eliminación-de-estructuras).

## Pregunta 62 · D

`event_scheduler` es la variable de sistema de MySQL que controla el funcionamiento del Event Scheduler. Que exista un evento declarado es independiente de que el planificador esté activo. [MySQL 8.4, configuración del Event Scheduler](https://dev.mysql.com/doc/refman/8.4/en/events-configuration.html) · [Bloque III, tema 3, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#114-mysql-event-scheduler).

## Pregunta 63 · B

`OPEN` abre el cursor y prepara el resultado, `FETCH` recupera filas y `CLOSE` libera el cursor cuando termina el recorrido. [Oracle 19c, cursores estáticos](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/static-sql.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 64 · A

`UNION ALL` concatena las filas de consultas compatibles manteniendo todas las repeticiones. `UNION` elimina las filas duplicadas. [Bloque III, tema 3, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#54-operaciones-de-conjuntos).

## Pregunta 65 · A

Un `SELECT INTO` escalar necesita una fila para asignar el resultado a las variables. Si la búsqueda devuelve cero filas, Oracle lanza `NO_DATA_FOUND`. [Oracle 19c, SELECT INTO](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/SELECT-INTO-statement.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 66 · B

ANSI aprobó la primera edición del estándar SQL en 1986. La adopción internacional por ISO se produjo posteriormente. [NIST, evolución del estándar de SQL](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication500-187.pdf) · [Bloque III, tema 3, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#12-ansi-sql-e-isoiec-9075).

## Pregunta 67 · B

`NULLIF(a, b)` devuelve `NULL` si la comparación `a = b` resulta verdadera. En los demás casos devuelve el valor de `a`. [Bloque III, tema 3, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#34-null-y-lógica-ternaria).

## Pregunta 68 · C

`DECIMAL(p,s)` representa un número decimal exacto con precisión y escala. La precisión limita el total de dígitos y la escala establece cuántos corresponden a la parte decimal. [Bloque III, tema 3, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#22-tipos-y-restricciones).

## Pregunta 69 · C

Oracle reserva para `RAISE_APPLICATION_ERROR` el intervalo cerrado de −20999 a −20000. El código y el mensaje permiten comunicar al invocador el error de aplicación. [Oracle 19c, RAISE_APPLICATION_ERROR](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/plsql-error-handling.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 70 · C

En PostgreSQL, `ROLLBACK TO SAVEPOINT p` deshace los cambios posteriores a `p`, incluido el `INSERT`. Los cambios anteriores se conservan y la transacción sigue abierta. [PostgreSQL 17, ROLLBACK TO SAVEPOINT](https://www.postgresql.org/docs/17/sql-rollback-to.html) · [Bloque III, tema 3, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#74-transacciones-y-propiedades-acid).

## Pregunta 71 · B

En un cursor explícito, `%ROWCOUNT` cuenta las filas recuperadas hasta ese momento. Un `FETCH` que no recupera una fila no aumenta el total. [Oracle 19c, atributos de cursores](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/named-cursor-attribute.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 72 · B

ISO/IEC 9075 es la familia internacional que define SQL. Sus partes cubren el marco, el lenguaje básico y extensiones como módulos persistentes o consultas sobre grafos. [ISO/IEC 9075-1:2023](https://www.iso.org/standard/76583.html) · [Bloque III, tema 3, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#12-ansi-sql-e-isoiec-9075).

## Pregunta 73 · D

`NVL2(expr, valor_si_no_nulo, valor_si_nulo)` devuelve el segundo argumento si `expr` tiene valor. Si `expr` es nulo, devuelve el tercero. [Oracle 19c, NVL2](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/NVL2.html) · [Bloque III, tema 3, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#36-funciones-específicas-de-oracle).

## Pregunta 74 · D

`SUBSTR` extrae una subcadena desde la posición indicada. Se puede indicar además cuántos caracteres debe abarcar. [Oracle 19c, SUBSTR](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/SUBSTR.html) · [Bloque III, tema 3, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#36-funciones-específicas-de-oracle).

## Pregunta 75 · A

`DENSE_RANK` da el mismo rango a las filas empatadas y continúa sin saltos. En el caso planteado, los rangos son 1, 1 y 2. [Bloque III, tema 3, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#66-funciones-de-ventana).

## Pregunta 76 · A

MySQL 8.4 admite disparadores DML ordinarios por fila. `FOR EACH ROW` indica que se ejecutan para cada fila afectada. [MySQL 8.4, CREATE TRIGGER](https://dev.mysql.com/doc/refman/8.4/en/create-trigger.html) · [Bloque III, tema 3, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#103-nivel-de-fila-y-nivel-de-instrucción) · [Bloque III, tema 3, § 10.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#106-comparación-de-disparadores-por-motor).

## Pregunta 77 · D

`ROWID` representa la dirección de una fila en Oracle. `ROWNUM` se refiere al orden en que la consulta selecciona las filas y tiene un propósito distinto. [Oracle 19c, ROWID](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/ROWID-Pseudocolumn.html) · [Bloque III, tema 3, § 3.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#37-pseudocolumnas-y-limitación-de-filas) · [Bloque III, tema 3, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#82-índices-y-optimización-en-oracle).

## Pregunta 78 · A

El tipo `DATE` de Oracle 19c almacena año, mes, día, hora, minuto y segundo. No conserva fracciones de segundo ni zona horaria. [Oracle 19c, tipos de datos SQL](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Data-Types.html) · [Bloque III, tema 3, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#22-tipos-y-restricciones) · [Bloque III, tema 3, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#36-funciones-específicas-de-oracle).

## Pregunta 79 · A

`sp_add_job` crea la definición de un trabajo de SQL Server Agent. Los pasos y los horarios se asocian mediante operaciones específicas del agente. [Microsoft Learn, sp_add_job](https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sp-add-job-transact-sql) · [Bloque III, tema 3, § 11.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#115-comparación-de-planificadores).

## Pregunta 80 · C

La inserción duplica un valor sujeto a una restricción de unicidad que se comprueba en la propia sentencia. Oracle señala esa infracción de clave única mediante `DUP_VAL_ON_INDEX`. [Oracle 19c, excepciones predefinidas](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/predefined-exceptions.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 81 · D

La parametrización envía los valores externos como datos enlazados a marcadores. Así el motor puede distinguir esos valores de la estructura SQL de la consulta. [Bloque III, tema 3, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#84-sql-estático-dinámico-y-parametrizado) · [Bloque III, tema 3, § 9.8](../../bloque-03-desarrollo-de-sistemas/tema-03.md#98-seguridad-rendimiento-y-mantenimiento).

## Pregunta 82 · B

`DECLARE` abre la sección declarativa opcional del bloque anónimo PL/SQL. Le sigue `BEGIN`, que inicia la parte ejecutable. [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql).

## Pregunta 83 · D

`HAVING SUM(importe) > 1000` filtra los grupos después de la agregación por cliente. `WHERE` filtra filas individuales antes de agrupar. [Bloque III, tema 3, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#52-group-by-y-having).

## Pregunta 84 · D

`USING (columna)` explicita una columna de igual nombre a ambos lados de la reunión. La igualdad se establece sin repetir la columna con los dos calificadores. [Bloque III, tema 3, § 4.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#46-using-natural-join-y-self-join).

## Pregunta 85 · B

`%TYPE` toma el tipo de una única variable o columna. `%ROWTYPE` se emplea cuando se requiere un registro con todos los campos de la fila. [Oracle 19c, atributo %TYPE](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/TYPE-attribute.html) · [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql).

## Pregunta 86 · A

SQL/PGQ corresponde a la parte 16 de ISO/IEC 9075:2023. Define consultas SQL sobre grafos de propiedades. [ISO/IEC 9075-16:2023, SQL/PGQ](https://www.iso.org/standard/79473.html) · [Bloque III, tema 3, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#12-ansi-sql-e-isoiec-9075).

## Pregunta 87 · C

Un sinónimo da un nombre alternativo al objeto de Oracle. El usuario sigue necesitando los privilegios exigidos por el objeto subyacente. [Oracle 19c, CREATE SYNONYM](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/CREATE-SYNONYM.html) · [Bloque III, tema 3, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#25-objetos-de-esquema-secuencias-e-identidades) · [Bloque III, tema 3, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#83-privilegios-y-roles-en-oracle).

## Pregunta 88 · A

`FETCH FIRST n ROWS ONLY` limita el número de filas devueltas y está disponible en Oracle desde 12c. Un `ORDER BY` define cuáles deben ocupar esas primeras posiciones. [Oracle 19c, SELECT](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/SELECT.html) · [Bloque III, tema 3, § 3.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#37-pseudocolumnas-y-limitación-de-filas).

## Pregunta 89 · C

`NATURAL JOIN` toma todas las columnas cuyos nombres coinciden y las compara por igualdad. Con `USING` se indica expresamente qué nombres se comparan. [Bloque III, tema 3, § 4.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#46-using-natural-join-y-self-join).

## Pregunta 90 · A

`GO` separa lotes en clientes de SQL Server como SSMS y sqlcmd. El cliente interpreta la orden y envía al servidor las sentencias de cada lote. [Microsoft Learn, separador GO](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/sql-server-utilities-statements-go) · [Bloque III, tema 3, § 9.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#97-comparación-de-dialectos).

## Pregunta 91 · C

`TO_DATE` interpreta texto y devuelve un valor `DATE` en Oracle. La máscara explícita permite indicar qué parte corresponde al día, al mes y al año. [Oracle 19c, TO_DATE](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/TO_DATE.html) · [Bloque III, tema 3, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#36-funciones-específicas-de-oracle).

## Pregunta 92 · A

En PostgreSQL 18, `NULLS NOT DISTINCT` hace que la comprobación de unicidad trate los nulos como iguales. Una restricción `UNIQUE` de una sola columna con esa opción admite como máximo un nulo. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 3, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#22-tipos-y-restricciones).

## Pregunta 93 · C

PL/SQL es la extensión procedimental de Oracle Database. Añade bloques, variables, estructuras de control y manejo de excepciones al trabajo con sentencias SQL. [Oracle 19c, referencia PL/SQL](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/) · [Bloque III, tema 3, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#15-principales-gestores-relacionales) · [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql).

## Pregunta 94 · C

`AFTER` fija el momento del disparador respecto de la operación DML. La transacción aún puede revertirse porque la operación y la confirmación son momentos distintos. [Oracle 19c, disparadores DML](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/dml-triggers.html) · [Bloque III, tema 3, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#102-before-after-e-instead-of) · [Bloque III, tema 3, § 10.7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#107-riesgos-y-criterios-de-uso).

## Pregunta 95 · A

`DBMS_OUTPUT.PUT_LINE` deposita mensajes en un búfer de salida. El cliente debe recuperar ese búfer para mostrar los mensajes. [Oracle 19c, DBMS_OUTPUT](https://docs.oracle.com/en/database/oracle/oracle-database/19/arpls/DBMS_OUTPUT.html) · [Bloque III, tema 3, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#96-paquetes-plsql).

## Pregunta 96 · B

SQL:1999 amplió el estándar con consultas recursivas y capacidades objeto-relacionales. La recursión permite, por ejemplo, expresar un recorrido jerárquico con una CTE. [Oracle, referencias al estándar SQL:1999](https://docs.oracle.com/cd/B13789_01/server.101/b10759/intro002.htm) · [Bloque III, tema 3, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#12-ansi-sql-e-isoiec-9075) · [Bloque III, tema 3, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#65-tablas-derivadas-y-expresiones-comunes-de-tabla).

## Pregunta 97 · D

`NOCOPY` sugiere al compilador de PL/SQL que evite ciertas copias de parámetros `OUT` e `IN OUT`. El compilador puede ignorar la sugerencia. [Oracle 19c, parámetros de subprogramas](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/subprogram-parameters.html) · [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql).

## Pregunta 98 · D

`CROSS JOIN` produce el producto cartesiano. Si las tablas contienen m y n filas, la reunión genera m × n parejas sin condición de coincidencia. [Bloque III, tema 3, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#41-cross-join-y-producto-cartesiano).

## Pregunta 99 · C

En Oracle Database 19c, `BOOLEAN` se puede declarar en PL/SQL. Esa disponibilidad no permite usarlo como tipo de columna SQL en dicha versión. [Oracle 19c, tipos predefinidos de PL/SQL](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/plsql-predefined-data-types.html) · [Bloque III, tema 3, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#22-tipos-y-restricciones) · [Bloque III, tema 3, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#92-fundamentos-de-plsql).

## Pregunta 100 · A

`PRAGMA EXCEPTION_INIT` vincula el nombre de una excepción declarada en PL/SQL con un código de error de Oracle. Después se puede usar ese nombre en un manejador `WHEN`. [Oracle 19c, EXCEPTION_INIT](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/EXCEPTION_INIT-pragma.html) · [Bloque III, tema 3, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-03.md#95-cursores-y-excepciones-en-plsql).

## Pregunta 101 · D

BEFORE UPDATE OF Salario ON Empleados es el inicio del disparador que vigila actualizaciones de ese campo. [Bloque III, tema 3, § 10](../../bloque-03-desarrollo-de-sistemas/tema-03.md#10-disparadores) · [INAP · 2021-11-06 · pregunta 42](../../examenes/tai-l-2021.json).

## Pregunta 102 · A

SAVEPOINT crea un punto dentro de una transacción al que se puede regresar con ROLLBACK TO sin revertir todo. [Bloque III, tema 3, § 7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#7-manipulación-de-datos-y-transacciones) · [INAP · 2021-11-06 · pregunta 43](../../examenes/tai-l-2021.json).

## Pregunta 103 · A

DELETE elimina filas; DROP elimina objetos o estructuras como una tabla o una base de datos. [Bloque III, tema 3, § 7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#7-manipulación-de-datos-y-transacciones) · [INAP · 2023-09-17 · pregunta 22](../../examenes/tai-l-2023.json).

## Pregunta 104 · B

Las anomalías normalizadas incluyen lecturas sucias, no repetibles y fantasma; lecturas hundidas no es una de ellas. [Bloque III, tema 3, § 7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#7-manipulación-de-datos-y-transacciones) · [INAP · 2023-09-17 · pregunta 42](../../examenes/tai-l-2023.json).

## Pregunta 105 · B

DELETE elimina datos conservando la definición de tabla, a diferencia de DROP TABLE. [Bloque III, tema 3, § 7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#7-manipulación-de-datos-y-transacciones) · [INAP · 2023-09-17 · pregunta 43](../../examenes/tai-l-2023.json).

## Pregunta 106 · C

DROP TABLE elimina definición y filas; DELETE elimina filas y mantiene la estructura. [Bloque III, tema 3, § 2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#2-esquema-de-trabajo-y-definición-de-datos) · [INAP · 2024-12-14 · pregunta 38](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · A

DENY en Transact-SQL expresa una denegación explícita de permisos y forma parte del control de acceso DCL. [Bloque III, tema 3, § 8](../../bloque-03-desarrollo-de-sistemas/tema-03.md#8-vistas-índices-permisos-y-acceso-desde-aplicaciones) · [INAP · 2026-05-23 · pregunta 42](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · C

ROLLBACK revierte una transacción desde su inicio o, con la cláusula correspondiente, hasta un SAVEPOINT. [Bloque III, tema 3, § 7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#7-manipulación-de-datos-y-transacciones) · [INAP · 2026-05-23 · pregunta 43](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · D

La sintaxis BEFORE UPDATE ON Departamento identifica el momento y evento del disparador y la tabla. [Bloque III, tema 3, § 10](../../bloque-03-desarrollo-de-sistemas/tema-03.md#10-disparadores) · [INAP · 2026-05-23 · pregunta 44](../../examenes/tai-l-2026-a.json).

## Pregunta 110 · B

SQL Server distingue disparadores DML, DDL y LOGON, vinculados a cambios de datos, estructura e inicio de sesión. [Bloque III, tema 3, § 10](../../bloque-03-desarrollo-de-sistemas/tema-03.md#10-disparadores) · [INAP · 2026-07-24 · pregunta 38](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 111 · A

En ANSI SQL Repeatable Read elimina lecturas sucias y no repetibles, pero puede permitir fantasmas; Serializable también los evita. [Bloque III, tema 3, § 7](../../bloque-03-desarrollo-de-sistemas/tema-03.md#7-manipulación-de-datos-y-transacciones) · [INAP · 2026-07-24 · pregunta 39](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 112 · D

INSTR busca desde posición 3 la segunda aparición de or: la primera desde allí comienza en 5 y la segunda en 14. [Bloque III, tema 3, § 3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#3-consultas-select-expresiones-y-filtros) · [INAP · 2026-07-24 · pregunta 40](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 113 · A

SQL Server distingue procedimientos definidos por el usuario, temporales, de sistema y extendidos. [Bloque III, tema 3, § 9](../../bloque-03-desarrollo-de-sistemas/tema-03.md#9-procedimientos-y-funciones-almacenadas) · [INAP · 2026-07-24 · reserva 4](../../examenes/tai-l-2026-extraordinario.json).
