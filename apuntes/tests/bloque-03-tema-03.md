# Test III.3. Lenguajes de interrogación de bases de datos. Estándar ANSI SQL. Procedimientos almacenados. Eventos y disparadores.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Dentro de SQL, `COMMIT` y `ROLLBACK` pertenecen a la siguiente categoría de instrucciones:

- a) DQL.
- b) TCL.
- c) DCL.
- d) DDL.

**2.** Un procedimiento de Oracle debe ejecutarse con los derechos de quien lo llama, en lugar de con los del propietario de la rutina. Indique la cláusula que lo declara.

- a) SECURITY DEFINER como sintaxis Oracle.
- b) `AUTHID DEFINER`.
- c) `WITH GRANT OPTION`.
- d) `AUTHID CURRENT_USER`.

**3.** Se ejecuta `SELECT c.id FROM cliente c LEFT JOIN pedido p ON p.cliente_id = c.id`. Si `p.id` es la clave primaria de `pedido`, ¿qué condición `WHERE` conserva solo los clientes sin pedidos?

- a) `p.id = NULL`.
- b) `p.id IS NOT NULL`.
- c) `p.id IS NULL`.
- d) `c.id IS NULL`.


**4.** ¿Qué edición del estándar SQL incorporó los generadores de secuencia (`CREATE SEQUENCE`)?

- a) `SQL:2003`.
- b) `SQL:2011`.
- c) `SQL-92`.
- d) `SQL-89`.

**5.** En MySQL 8.4 se prepara una tarea que ejecutará el Event Scheduler a una hora programada. La instrucción que crea la tarea es:

- a) `CREATE EVENT`.
- b) `CREATE SCHEDULE`.
- c) `CREATE EVENT TRIGGER`.
- d) `CREATE JOB`.

**6.** ¿Qué operador de comparación con subconsulta exige que la comparación sea verdadera para todos sus valores?

- a) `ALL`.
- b) `ANY`.
- c) `SOME`.
- d) `EXISTS`.

**7.** ¿Qué servicio de Microsoft SQL Server permite programar trabajos administrativos?

- a) SQL Server Browser.
- b) SQL Server Profiler.
- c) SQL Server Integration Services como planificador nativo exclusivo.
- d) SQL Server Agent.

**8.** Se quiere definir un resultado intermedio con nombre que pueda usarse como una tabla dentro de la misma sentencia SQL. La cláusula que introduce esta expresión común de tabla es:

- a) `USING`.
- b) `DECLARE`.
- c) `BEGIN`.
- d) `WITH`.

**9.** En una consulta Oracle se necesita la fecha y hora del servidor como `DATE`, no la hora en la zona de la sesión. Seleccione la función adecuada.

- a) CURRENT_DATE, que utiliza la zona de sesión.
- b) `SYSDATE`.
- c) `SYSTIMESTAMP`.
- d) `CURRENT_TIMESTAMP`.

**10.** ¿Qué objeto PL/SQL define la implementación de los subprogramas declarados en la especificación de un paquete?

- a) `SYNONYM`.
- b) TYPE BODY exclusivamente.
- c) `PACKAGE BODY`.
- d) PACKAGE exclusivamente.

**11.** ¿Qué instrucción vacía una tabla conservando su definición y no admite una cláusula `WHERE` para seleccionar filas?

- a) `DROP TABLE`.
- b) `ALTER TABLE DROP COLUMN`.
- c) `DROP DATABASE`.
- d) `TRUNCATE TABLE`.

**12.** Una consulta debe devolver solo los clientes para los que una subconsulta encuentra al menos un pedido. Seleccione el operador que comprueba la existencia de esas filas.

- a) `ALL`.
- b) `DISTINCT`.
- c) `EXISTS`.
- d) `BETWEEN`.

**13.** ¿Qué parte del estándar SQL especifica los módulos almacenados persistentes?

- a) `SQL/XML`.
- b) `SQL/MED`.
- c) `SQL/PSM`.
- d) `SQL/CLI`.

**14.** ¿Cuál es el modo predeterminado de los parámetros formales PL/SQL?

- a) `NOCOPY`.
- b) `IN`.
- c) `IN OUT`.
- d) `OUT`.

**15.** ¿Qué modelo conceptual describe la activación de un disparador?

- a) Preparación-confirmación.
- b) Evento-condición-acción.
- c) Extracción-transformación-carga.
- d) Entrada-proceso-salida exclusivamente.

**16.** Una consulta SQL debe calcular una etiqueta distinta para varios casos definidos con `WHEN` y una alternativa `ELSE`. Indique la expresión estándar que permite hacerlo.

- a) DECODE exclusivamente.
- b) `SWITCH`.
- c) IF como palabra reservada universal de expresión.
- d) `CASE`.

**17.** ¿Qué construcción de PL/SQL obtiene varias filas en colecciones mediante una operación de recuperación masiva?

- a) `BULK COLLECT`.
- b) `CONNECT BY`.
- c) `NOCOPY`.
- d) FORALL como recuperación.

**18.** Se construye un patrón de `LIKE` para códigos con prefijo `A` y dos caracteres más. Indique el comodín que representa exactamente un carácter.

- a) Asterisco (*).
- b) Porcentaje (%).
- c) Interrogación (?).
- d) Guion bajo (_).

**19.** En MySQL se define un evento que debe ejecutarse una vez al día, no en un momento aislado. La cláusula de `CREATE EVENT` que permite un intervalo periódico es:

- a) `AFTER UPDATE`.
- b) `FOR EACH ROW`.
- c) ON SCHEDULE AT exclusivamente.
- d) `ON SCHEDULE EVERY`.

**20.** ¿Qué función de MySQL 8.4 convierte una cadena con formato especificado a un valor temporal?

- a) `MONTH`.
- b) `DATE_FORMAT`.
- c) `TO_DATE`.
- d) `STR_TO_DATE`.

**21.** Al insertar en una vista, se necesita sustituir la operación solicitada por otra sobre sus tablas base. Seleccione el tipo de disparador adecuado.

- a) `AFTER`.
- b) `INSTEAD OF`.
- c) `BEFORE`.
- d) `ON COMMIT`.

**22.** ¿Qué instrucción elimina la definición de una tabla además de sus datos?

- a) `DROP TABLE`.
- b) `DELETE FROM`.
- c) `ROLLBACK`.
- d) `TRUNCATE TABLE`.

**23.** ¿Qué protocolo coordina la confirmación de transacciones distribuidas mediante preparación y decisión?

- a) MVCC.
- b) WAL.
- c) 2PC.
- d) 2PL.

**24.** En una tabla con `id` como clave primaria y `nota` no nula, ¿cómo se ordena el resultado por nota de mayor a menor, colocando antes el identificador menor cuando hay empate?

- a) `ORDER BY id ASC, nota DESC`.
- b) `ORDER BY nota DESC, id ASC`.
- c) `ORDER BY nota ASC, id ASC`.
- d) `ORDER BY nota DESC, id DESC`.


**25.** En Oracle se quiere que un disparador DML se ejecute por cada fila afectada y no una sola vez por sentencia. La cláusula que declara ese ámbito es:

- a) PER ROW como sintaxis Oracle.
- b) `ON EACH TRANSACTION`.
- c) `FOR EACH ROW`.
- d) `FOR EACH STATEMENT`.

**26.** En Transact-SQL se desea denegar expresamente un permiso, no limitarse a retirar una concesión anterior. Seleccione la instrucción correspondiente.

- a) `DENY`.
- b) `GRANT`.
- c) `DISABLE`.
- d) `REVOKE`.

**27.** ¿Qué instrucción crea un disparador de eventos DDL en PostgreSQL 18?

- a) CREATE EVENT como planificador.
- b) `CREATE EVENT TRIGGER`.
- c) CREATE RULE obligatoriamente.
- d) CREATE PROCEDURE exclusivamente.

**28.** ¿Qué instrucción ejecuta SQL dinámico nativo en PL/SQL?

- a) EXEC SQL exclusivamente.
- b) `EXECUTE IMMEDIATE`.
- c) CALL dinámico obligatorio.
- d) `PREPARE TRANSACTION`.

**29.** ¿Qué variable especial de PostgreSQL contiene los argumentos de configuración de un disparador?

- a) `@@ROWCOUNT`.
- b) `TG_ARGV`.
- c) `SQLERRM`.
- d) `SQL%ROWCOUNT`.

**30.** Un procedimiento Oracle debe devolver una referencia a un cursor de resultados sin fijar de antemano el tipo de la fila. Seleccione el tipo predefinido adecuado.

- a) `SYS_REFCURSOR`.
- b) `ROWID`.
- c) `BINARY_DOUBLE`.
- d) `PLS_INTEGER`.

**31.** Un programa almacenado de MySQL debe emitir una condición de error cuando detecta una regla de negocio incumplida. La palabra reservada que permite indicarlo es:

- a) `RAISE_APPLICATION_ERROR`.
- b) `PRAGMA EXCEPTION_INIT`.
- c) `SIGNAL`.
- d) THROW como sintaxis MySQL.

**32.** ¿Qué restricción rechaza una condición falsa, pero no necesariamente una condición desconocida por NULL?

- a) `FOREIGN KEY`.
- b) `CHECK`.
- c) `NOT NULL`.
- d) `PRIMARY KEY`.

**33.** ¿Qué operador se utiliza para la asignación de variables en PL/SQL?

- a) =>.
- b) =.
- c) ==.
- d) `:=`.

**34.** En PL/SQL se declara un registro que debe tener la misma estructura que una fila completa de una tabla o el resultado de un cursor. Indique el atributo adecuado.

- a) `%ISOPEN`.
- b) `%TYPE`.
- c) `%NOTFOUND`.
- d) `%ROWTYPE`.

**35.** ¿Qué edición del estándar introdujo capacidades de consulta sobre JSON?

- a) `SQL:2008`.
- b) `SQL:2016`.
- c) `SQL-92`.
- d) `SQL:1999`.

**36.** Un `SELECT INTO` escalar de PL/SQL devuelve dos filas al buscar un expediente. La excepción que se produce es:

- a) `ZERO_DIVIDE`.
- b) `TOO_MANY_ROWS`.
- c) `NO_DATA_FOUND`.
- d) `DUP_VAL_ON_INDEX`.

**37.** ¿Qué paquete Oracle 19c permite definir tareas y calendarios de ejecución?

- a) `DBMS_XPLAN`.
- b) `DBMS_SCHEDULER`.
- c) `DBMS_ASSERT`.
- d) `DBMS_OUTPUT`.

**38.** ¿Qué nombres reciben en SQL Server las tablas lógicas con imágenes anterior y nueva de las filas afectadas?

- a) deleted e inserted.
- b) before y after.
- c) OLD y NEW.
- d) :OLD y :NEW.

**39.** En Oracle se quiere comparar una expresión con una lista de alternativas y tratar dos nulos como equivalentes a efectos de esa comparación. Indique la función que presenta ese comportamiento.

- a) `DECODE`.
- b) `EXTRACT`.
- c) `CAST`.
- d) `INSTR`.

**40.** ¿Qué tipo de Oracle 19c representa cadenas de longitud variable y admite semántica BYTE o CHAR?

- a) `RAW`.
- b) `BINARY_FLOAT`.
- c) `CHAR`.
- d) `VARCHAR2`.

**41.** ¿Qué tipo de retorno debe tener una función de disparador DML ordinaria en PostgreSQL?

- a) `trigger`.
- b) void obligatoriamente.
- c) `event_trigger`.
- d) `boolean`.

**42.** Para sincronizar una tabla de destino con un origen, se necesita actualizar las filas que ya existen e insertar las que no tienen correspondencia. Seleccione la sentencia que combina ambas actuaciones.

- a) `TRUNCATE`.
- b) `ALTER`.
- c) `GRANT`.
- d) `MERGE`.

**43.** ¿Qué función Oracle obtiene la ruta de valores desde la raíz en una consulta jerárquica?

- a) `CONNECT_BY_ISCYCLE`.
- b) `DBMS_OUTPUT.PUT_LINE`.
- c) `SYS_CONNECT_BY_PATH`.
- d) `ROW_NUMBER`.

**44.** ¿Qué precisión máxima admite NUMBER(p,s) en Oracle 19c cuando se especifica p?

- a) 38 dígitos.
- b) 32 dígitos.
- c) 64 dígitos.
- d) 18 dígitos.

**45.** En Oracle 19c se buscan las filas de la primera consulta que no figuran en la segunda. Indique el operador de diferencia entre conjuntos disponible en esa versión.

- a) `INTERSECT`.
- b) `MINUS`.
- c) `UNION`.
- d) `EXCEPT`.

**46.** ¿Qué referencias identifican en el cuerpo PL/SQL de un disparador Oracle las imágenes anterior y nueva de una fila?

- a) PREVIOUS y CURRENT.
- b) OLD_ROW y NEW_ROW.
- c) deleted e inserted.
- d) :OLD y :NEW.

**47.** ¿Qué lenguaje procedimental se asocia a PostgreSQL?

- a) PL/pgSQL.
- b) Transact-SQL.
- c) PL/SQL exclusivamente.
- d) `OQL`.

**48.** ¿Qué pseudocolumna indica la profundidad en una consulta jerárquica de Oracle?

- a) `ROWNUM`.
- b) `LEVEL`.
- c) `NEXTVAL`.
- d) `ROWID`.

**49.** Un informe ordena las ventas de cada tienda por fecha e identificador. En cada fila se necesita el importe de la venta anterior de la misma tienda. Seleccione la función de ventana apropiada.

- a) `LAG`.
- b) `RANK`.
- c) `LEAD`.
- d) `NTILE`.

**50.** Justo después de un `UPDATE` en Transact-SQL se consulta el número de filas afectadas por esa instrucción. Seleccione la variable que proporciona el dato.

- a) `%FOUND`.
- b) `@@ROWCOUNT`.
- c) `TG_ARGV`.
- d) `SQL%ROWCOUNT`.

**51.** La consulta de municipios devuelve filas idénticas y solo se quiere conservar una copia de cada resultado. Para ello, en la sentencia `SELECT` se utiliza:

- a) `ALL`.
- b) `GROUPING`.
- c) `DISTINCT`.
- d) `HAVING`.

**52.** Se quiere contar cuántas filas hay en una tabla, incluidas las que tengan valores nulos en una columna concreta. Señale la expresión de agregación que obtiene ese total.

- a) SUM(columna).
- b) AVG(columna).
- c) `COUNT(*)`.
- d) COUNT(columna).

**53.** ¿Qué gestor SQL se caracteriza por su arquitectura embebida sin servidor independiente?

- a) IBM Db2.
- b) Microsoft SQL Server.
- c) SQLite.
- d) Oracle Database.

**54.** ¿Qué subprograma de DBMS_SCHEDULER permite crear un trabajo?

- a) `CREATE_JOB`.
- b) `CREATE_TASK`.
- c) `CREATE_TRIGGER`.
- d) `CREATE_EVENT`.

**55.** En Oracle se quiere obtener la posición de `-` dentro de un código, no extraer los caracteres a su alrededor. Indique la función adecuada.

- a) `TRIM`.
- b) `INSTR`.
- c) `REPLACE`.
- d) `SUBSTR`.

**56.** Un informe compara inscripciones y pagos. Debe conservar tanto las inscripciones sin pago como los pagos sin inscripción, además de las parejas coincidentes. Seleccione el tipo de reunión.

- a) `FULL OUTER JOIN`.
- b) `INNER JOIN`.
- c) RIGHT OUTER JOIN exclusivamente.
- d) LEFT OUTER JOIN exclusivamente.

**57.** ¿Qué cláusula de Oracle identifica las raíces de una consulta jerárquica?

- a) `CONNECT BY`.
- b) `GROUP BY`.
- c) `ORDER SIBLINGS BY`.
- d) `START WITH`.

**58.** Al preparar un informe se necesita el primer teléfono informado de una lista de alternativas. La función que devuelve el primer argumento no nulo es:

- a) NVL2 exclusivamente.
- b) `NULLIF`.
- c) `IS NULL`.
- d) `COALESCE`.

**59.** Tras un `FETCH` de un cursor explícito en PL/SQL, ¿qué atributo indica si se recuperó una fila?

- a) `%FOUND`.
- b) `%ISOPEN`.
- c) `%ROWCOUNT`.
- d) `%TYPE`.

**60.** En SQL se requiere convertir explícitamente una expresión a un tipo de destino. La construcción estándar que permite declararlo es:

- a) `COALESCE`.
- b) `EXTRACT`.
- c) `TRIM`.
- d) `CAST`.

**61.** ¿Qué categoría de SQL comprende CREATE, ALTER y DROP?

- a) DDL.
- b) DQL.
- c) DCL.
- d) TCL.

**62.** ¿Qué variable de sistema de MySQL controla el estado del planificador de eventos?

- a) `job_queue_processes`.
- b) `sql_mode`.
- c) `autocommit`.
- d) `event_scheduler`.

**63.** ¿Qué orden describe el ciclo habitual de un cursor explícito en PL/SQL?

- a) DECLARE, CLOSE, OPEN.
- b) OPEN, CLOSE, FETCH.
- c) OPEN, FETCH, CLOSE.
- d) FETCH, OPEN, CLOSE.

**64.** Se combinan los resultados compatibles de dos consultas y no se quiere eliminar ninguna aparición repetida. Indique el operador de conjuntos adecuado.

- a) EXCEPT sin ALL.
- b) `UNION ALL`.
- c) `INTERSECT`.
- d) `UNION`.

**65.** En una búsqueda mediante `SELECT INTO` escalar de PL/SQL no se encuentra ninguna fila. La excepción resultante es:

- a) `TOO_MANY_ROWS`.
- b) `INVALID_CURSOR`.
- c) `NO_DATA_FOUND`.
- d) VALUE_ERROR necesariamente.

**66.** ¿En qué año adoptó ANSI el primer estándar SQL?

- a) 1992.
- b) 1976.
- c) 1989.
- d) 1986.

**67.** ¿Qué función devuelve NULL cuando sus dos argumentos son iguales y, en caso contrario, el primero?

- a) `COALESCE`.
- b) `NULLIF`.
- c) `IFNULL`.
- d) `NVL`.

**68.** ¿Qué tipo SQL representa números decimales exactos con precisión y escala?

- a) `REAL`.
- b) `FLOAT`.
- c) `DECIMAL`.
- d) `DOUBLE PRECISION`.

**69.** ¿Qué intervalo admite RAISE_APPLICATION_ERROR para códigos definidos por la aplicación?

- a) De −1 a −999.
- b) De −10000 a −10999.
- c) De 20000 a 20999.
- d) De −20999 a −20000, ambos incluidos.

**70.** En PostgreSQL 17, dentro de una transacción se ejecuta `SAVEPOINT p` y luego un `INSERT`. ¿Qué instrucción deshace ese `INSERT`, conserva los cambios anteriores al punto y deja abierta la transacción?

- a) `COMMIT`.
- b) `ROLLBACK`.
- c) `RELEASE SAVEPOINT p`.
- d) `ROLLBACK TO SAVEPOINT p`.

**71.** Después de varias operaciones `FETCH` de un cursor explícito en PL/SQL se necesita saber cuántas filas se han recuperado en total hasta el momento. Indique el atributo.

- a) `%FOUND`.
- b) `%ISOPEN`.
- c) `%ROWCOUNT`.
- d) `%NOTFOUND`.

**72.** ¿Qué familia de normas internacionales define SQL?

- a) `ISO/IEC 25010`.
- b) `ISO/IEC 9075`.
- c) `ISO/IEC 19510`.
- d) `ISO/IEC 10646`.

**73.** ¿Qué función de Oracle selecciona uno de dos resultados según si el primer argumento es nulo o no?

- a) `NVL`.
- b) `NVL2`.
- c) `NULLIF`.
- d) `LENGTH`.

**74.** ¿Qué función de Oracle devuelve una subcadena a partir de una posición?

- a) `SUBSTR`.
- b) `LENGTH`.
- c) `DECODE`.
- d) `INSTR`.

**75.** Los dos primeros participantes empatan. Deben recibir ambos la posición 1 y el siguiente debe recibir la posición 2. Seleccione la función analítica que asigna esos rangos.

- a) `DENSE_RANK`.
- b) `RANK`.
- c) `LAG`.
- d) `ROW_NUMBER`.

**76.** ¿Qué granularidad admite MySQL 8.4 para disparadores DML ordinarios?

- a) Por transacción exclusivamente.
- b) Únicamente por instrucción.
- c) Por fila.
- d) Por base de datos exclusivamente.

**77.** En Oracle se quiere consultar la pseudocolumna que indica la localización de una fila, no su posición ordinal en la salida de una consulta. Seleccione la opción correcta.

- a) `ROWID`.
- b) `ROWNUM`.
- c) `ROW_NUMBER`.
- d) `LEVEL`.

**78.** ¿Qué almacena el tipo DATE de Oracle Database 19c?

- a) Fecha y hora con nanosegundos y zona.
- b) Exclusivamente hora.
- c) Exclusivamente fecha sin hora.
- d) Fecha y hora hasta segundos, sin zona horaria.

**79.** ¿Qué procedimiento del agente de SQL Server permite crear un trabajo?

- a) `sp_create_trigger`.
- b) `sp_start_agent`.
- c) `sp_add_job`.
- d) `sp_add_event`.

**80.** En un bloque PL/SQL se intenta insertar un valor ya presente en una columna con restricción de unicidad que se comprueba al ejecutar la sentencia. Identifique la excepción predefinida que señala esa infracción.

- a) `INVALID_CURSOR`.
- b) `VALUE_ERROR`.
- c) `DUP_VAL_ON_INDEX`.
- d) `NO_DATA_FOUND`.

**81.** ¿Qué técnica protege principalmente frente a inyección SQL al incorporar valores externos a una consulta?

- a) Parametrización de valores.
- b) Creación de índices únicos.
- c) Concatenación de cadenas sin validación.
- d) Uso de vistas materializadas exclusivamente.

**82.** ¿Qué palabra inicia la sección declarativa opcional de un bloque anónimo PL/SQL?

- a) `PACKAGE`.
- b) `DECLARE`.
- c) `BEGIN`.
- d) `EXCEPTION`.

**83.** Una consulta agrupa facturas por cliente. Se quieren mostrar solo los grupos cuya suma supera 1.000. Indique la cláusula que aplica esa condición a los grupos.

- a) `ON`.
- b) `ORDER BY`.
- c) `HAVING`.
- d) `WHERE`.

**84.** ¿Qué cláusula de reunión permite especificar columnas de igual nombre sin repetir su nombre cualificado en una condición ON?

- a) `WHERE`.
- b) `USING`.
- c) `HAVING`.
- d) `DISTINCT`.

**85.** Una variable PL/SQL debe adoptar el tipo de una columna de la tabla, sin declarar un registro con la fila completa. Indique el atributo que permite esa declaración.

- a) `%ROWTYPE`.
- b) `%ROWCOUNT`.
- c) `%TYPE`.
- d) `%FOUND`.

**86.** ¿Qué parte de SQL:2023 se dedica a consultas sobre grafos de propiedades?

- a) `SQL/PGQ`.
- b) `SQL/CLI`.
- c) `SQL/PSM`.
- d) `SQL/MED`.

**87.** En Oracle se quiere ofrecer un nombre alternativo para una tabla, sin que ese alias conceda privilegios por sí mismo. Seleccione el objeto adecuado.

- a) `SEQUENCE`.
- b) `PACKAGE`.
- c) `SYNONYM`.
- d) `ROLE`.

**88.** ¿Qué cláusula estándar limita el número de filas devueltas y está disponible en Oracle desde 12c?

- a) `ROWID`.
- b) TOP exclusivamente.
- c) `FETCH FIRST`.
- d) LIMIT exclusivamente.

**89.** ¿Qué reunión establece automáticamente la igualdad de las columnas de igual nombre?

- a) FULL JOIN sin condición.
- b) SELF JOIN necesariamente.
- c) `NATURAL JOIN`.
- d) `CROSS JOIN`.

**90.** ¿Qué orden separa lotes en clientes de SQL Server como SSMS y sqlcmd, sin ser una sentencia T-SQL enviada al servidor?

- a) `EXECUTE`.
- b) `COMMIT`.
- c) `GO`.
- d) `DELIMITER`.

**91.** ¿Qué función de Oracle convierte texto en un valor DATE según un formato?

- a) `TO_DATE`.
- b) TO_TIMESTAMP exclusivamente.
- c) `TO_NUMBER`.
- d) `TO_CHAR`.

**92.** En PostgreSQL 18, una restricción de unicidad debe considerar equivalentes dos valores nulos. Indique la opción que activa este comportamiento.

- a) `IS DISTINCT FROM`.
- b) `DEFAULT ON NULL`.
- c) `NULLS FIRST`.
- d) `NULLS NOT DISTINCT`.

**93.** ¿Qué extensión procedimental caracteriza a Oracle Database?

- a) Transact-SQL.
- b) PL/pgSQL.
- c) `PL/SQL`.
- d) `CQL`.

**94.** ¿Qué afirmación sobre un disparador AFTER DML ordinario es correcta?

- a) Su ejecución posterior al cambio no implica que la transacción esté confirmada.
- b) Solo puede activarse por un evento DDL.
- c) Se ejecuta necesariamente después de COMMIT.
- d) Se ejecuta siempre una única vez por transacción.

**95.** ¿Qué paquete Oracle proporciona PUT_LINE para escribir mensajes en un búfer de salida?

- a) `DBMS_OUTPUT`.
- b) `DBMS_XPLAN`.
- c) `DBMS_ASSERT`.
- d) `DBMS_SCHEDULER`.

**96.** ¿Qué edición de SQL incorporó las consultas recursivas y capacidades objeto-relacionales?

- a) `SQL:2016`.
- b) `SQL-86`.
- c) `SQL-89`.
- d) `SQL:1999`.

**97.** ¿Qué cláusula PL/SQL es una sugerencia al compilador para evitar ciertas copias de parámetros OUT e IN OUT?

- a) `AUTHID`.
- b) `CONSTANT`.
- c) `DETERMINISTIC`.
- d) `NOCOPY`.

**98.** Una consulta SQL debe generar todas las parejas posibles entre dos tablas, sin exigir coincidencia de valores. Seleccione la reunión correspondiente.

- a) NATURAL JOIN exclusivamente.
- b) `CROSS JOIN`.
- c) INNER JOIN con condición de igualdad.
- d) `LEFT JOIN`.

**99.** ¿Qué afirmación sobre BOOLEAN en Oracle Database 19c es correcta?

- a) No existe en PL/SQL.
- b) Es un tipo SQL de columna, pero no de PL/SQL.
- c) Es sinónimo de BLOB.
- d) Está disponible en PL/SQL, pero no como tipo de columna SQL.

**100.** ¿Qué directiva PL/SQL asocia una excepción declarada a un código de error Oracle?

- a) `PRAGMA AUTONOMOUS_TRANSACTION`.
- b) `PRAGMA EXCEPTION_INIT`.
- c) RAISE sin argumento.
- d) `WHEN OTHERS`.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 26 | A | 51 | C | 76 | C |
| 2 | D | 27 | B | 52 | C | 77 | A |
| 3 | C | 28 | B | 53 | C | 78 | D |
| 4 | A | 29 | B | 54 | A | 79 | C |
| 5 | A | 30 | A | 55 | B | 80 | C |
| 6 | A | 31 | C | 56 | A | 81 | A |
| 7 | D | 32 | B | 57 | D | 82 | B |
| 8 | D | 33 | D | 58 | D | 83 | C |
| 9 | B | 34 | D | 59 | A | 84 | B |
| 10 | C | 35 | B | 60 | D | 85 | C |
| 11 | D | 36 | B | 61 | A | 86 | A |
| 12 | C | 37 | B | 62 | D | 87 | C |
| 13 | C | 38 | A | 63 | C | 88 | C |
| 14 | B | 39 | A | 64 | B | 89 | C |
| 15 | B | 40 | D | 65 | C | 90 | C |
| 16 | D | 41 | A | 66 | D | 91 | A |
| 17 | A | 42 | D | 67 | B | 92 | D |
| 18 | D | 43 | C | 68 | C | 93 | C |
| 19 | D | 44 | A | 69 | D | 94 | A |
| 20 | D | 45 | B | 70 | D | 95 | A |
| 21 | B | 46 | D | 71 | C | 96 | D |
| 22 | A | 47 | A | 72 | B | 97 | D |
| 23 | C | 48 | B | 73 | B | 98 | B |
| 24 | B | 49 | A | 74 | A | 99 | D |
| 25 | C | 50 | B | 75 | A | 100 | B |
