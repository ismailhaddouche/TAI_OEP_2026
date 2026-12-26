# Test III.3. Lenguajes de interrogación de bases de datos. Estándar ANSI SQL. Procedimientos almacenados. Eventos y disparadores.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Dentro de SQL, `COMMIT` y `ROLLBACK` pertenecen a la siguiente categoría de instrucciones:

- a) DQL.
- b) DDL.
- c) DCL.
- d) TCL.

**2.** Un procedimiento de Oracle debe ejecutarse con los derechos de quien lo llama, en lugar de con los del propietario de la rutina. Indique la cláusula que lo declara.

- a) `WITH GRANT OPTION`.
- b) `SECURITY DEFINER`.
- c) `AUTHID CURRENT_USER`.
- d) `AUTHID DEFINER`.

**3.** Se ejecuta `SELECT c.id FROM cliente c LEFT JOIN pedido p ON p.cliente_id = c.id`. Si `p.id` es la clave primaria de `pedido`, ¿qué condición `WHERE` conserva solo los clientes sin pedidos?

- a) `p.id IS NOT NULL`.
- b) `c.id IS NULL`.
- c) `p.id = NULL`.
- d) `p.id IS NULL`.


**4.** ¿Qué edición del estándar SQL incorporó los generadores de secuencia (`CREATE SEQUENCE`)?

- a) `SQL-92`.
- b) `SQL:2011`.
- c) `SQL:2003`.
- d) `SQL-89`.

**5.** En MySQL 8.4 se prepara una tarea que ejecutará el Event Scheduler a una hora programada. La instrucción que crea la tarea es:

- a) `CREATE JOB`.
- b) `CREATE SCHEDULE`.
- c) `CREATE EVENT`.
- d) `CREATE EVENT TRIGGER`.

**6.** Se quiere comparar el precio de un artículo con los de una subconsulta no vacía, sin valores nulos. La comparación `precio > ____ (SELECT precio FROM ofertas)` debe ser cierta únicamente si supera cada precio de la subconsulta. Seleccione el operador.

- a) `SOME`.
- b) `EXISTS`.
- c) `ANY`.
- d) `ALL`.

**7.** ¿Qué servicio de Microsoft SQL Server permite programar trabajos administrativos?

- a) SQL Server Profiler.
- b) SQL Server Agent.
- c) SQL Server Integration Services como planificador nativo exclusivo.
- d) SQL Server Browser.

**8.** Se quiere definir un resultado intermedio con nombre que pueda usarse como una tabla dentro de la misma sentencia SQL. La cláusula que introduce esta expresión común de tabla es:

- a) `DECLARE`.
- b) `BEGIN`.
- c) `WITH`.
- d) `USING`.

**9.** En una consulta Oracle se necesita la fecha y hora del servidor como `DATE`, no la hora en la zona de la sesión. Seleccione la función adecuada.

- a) `SYSTIMESTAMP`.
- b) `SYSDATE`.
- c) `CURRENT_TIMESTAMP`.
- d) `CURRENT_DATE`.

**10.** Una especificación de paquete PL/SQL ya contiene las firmas de los subprogramas. La implementación se escribe en el siguiente objeto:

- a) `PACKAGE BODY`.
- b) `PACKAGE`.
- c) `TYPE BODY`.
- d) `SYNONYM`.

**11.** ¿Qué instrucción vacía una tabla conservando su definición y no admite una cláusula `WHERE` para seleccionar filas?

- a) `DROP DATABASE`.
- b) `DROP TABLE`.
- c) `TRUNCATE TABLE`.
- d) `ALTER TABLE DROP COLUMN`.

**12.** Una consulta debe devolver solo los clientes para los que una subconsulta encuentra al menos un pedido. Seleccione el operador que comprueba la existencia de esas filas.

- a) `ALL`.
- b) `BETWEEN`.
- c) `EXISTS`.
- d) `DISTINCT`.

**13.** ¿Qué parte del estándar SQL especifica los módulos almacenados persistentes?

- a) `SQL/CLI`.
- b) `SQL/XML`.
- c) `SQL/MED`.
- d) `SQL/PSM`.

**14.** ¿Cuál es el modo predeterminado de los parámetros formales PL/SQL?

- a) `IN`.
- b) `OUT`.
- c) `NOCOPY`.
- d) `IN OUT`.

**15.** ¿Qué modelo conceptual describe la activación de un disparador?

- a) Evento-condición-acción.
- b) Preparación-confirmación.
- c) Entrada-proceso-salida.
- d) Extracción-transformación-carga.

**16.** Una consulta SQL debe calcular una etiqueta distinta para varios casos definidos con `WHEN` y una alternativa `ELSE`. Indique la expresión estándar que permite hacerlo.

- a) `IF`.
- b) `SWITCH`.
- c) `CASE`.
- d) `DECODE`.

**17.** Una operación PL/SQL debe recuperar varias filas de una sola vez en una colección, evitando recorrer individualmente un cursor. ¿Qué construcción se utiliza?

- a) `FORALL`.
- b) `NOCOPY`.
- c) `BULK COLLECT`.
- d) `CONNECT BY`.

**18.** Se construye un patrón de `LIKE` para códigos con prefijo `A` y dos caracteres más. Indique el comodín que representa exactamente un carácter.

- a) Guion bajo (_).
- b) Asterisco (*).
- c) Porcentaje (%).
- d) Interrogación (?).

**19.** En MySQL se define un evento que debe ejecutarse una vez al día, no en un momento aislado. La cláusula de `CREATE EVENT` que permite un intervalo periódico es:

- a) `FOR EACH ROW`.
- b) `ON SCHEDULE AT`.
- c) `AFTER UPDATE`.
- d) `ON SCHEDULE EVERY`.

**20.** ¿Qué función de MySQL 8.4 convierte una cadena con formato especificado a un valor temporal?

- a) `MONTH`.
- b) `TO_DATE`.
- c) `DATE_FORMAT`.
- d) `STR_TO_DATE`.

**21.** Al insertar en una vista, se necesita sustituir la operación solicitada por otra sobre sus tablas base. Seleccione el tipo de disparador adecuado.

- a) `ON COMMIT`.
- b) `BEFORE`.
- c) `INSTEAD OF`.
- d) `AFTER`.

**22.** ¿Qué instrucción elimina la definición de una tabla además de sus datos?

- a) `TRUNCATE TABLE`.
- b) `DELETE FROM`.
- c) `ROLLBACK`.
- d) `DROP TABLE`.

**23.** ¿Qué protocolo coordina la confirmación de transacciones distribuidas mediante preparación y decisión?

- a) 2PC.
- b) 2PL.
- c) WAL.
- d) MVCC.

**24.** En una tabla con `id` como clave primaria y `nota` no nula, ¿cómo se ordena el resultado por nota de mayor a menor, colocando antes el identificador menor cuando hay empate?

- a) `ORDER BY nota DESC, id ASC`.
- b) `ORDER BY nota DESC, id DESC`.
- c) `ORDER BY id ASC, nota DESC`.
- d) `ORDER BY nota ASC, id ASC`.


**25.** En Oracle se quiere que un disparador DML se ejecute por cada fila afectada y no una sola vez por sentencia. La cláusula que declara ese ámbito es:

- a) `PER ROW`.
- b) `FOR EACH STATEMENT`.
- c) `FOR EACH ROW`.
- d) `ON EACH TRANSACTION`.

**26.** En Transact-SQL se desea denegar expresamente un permiso, no limitarse a retirar una concesión anterior. Seleccione la instrucción correspondiente.

- a) `REVOKE`.
- b) `DENY`.
- c) `GRANT`.
- d) `DISABLE`.

**27.** ¿Qué instrucción crea un disparador de eventos DDL en PostgreSQL 18?

- a) `CREATE PROCEDURE`.
- b) `CREATE EVENT TRIGGER`.
- c) `CREATE EVENT`.
- d) `CREATE RULE`.

**28.** La sentencia que necesita ejecutar un bloque PL/SQL se construye en tiempo de ejecución. Seleccione la instrucción prevista para SQL dinámico nativo.

- a) `CALL`.
- b) `EXECUTE IMMEDIATE`.
- c) `PREPARE TRANSACTION`.
- d) `EXEC SQL`.

**29.** ¿Qué variable especial de PostgreSQL contiene los argumentos de configuración de un disparador?

- a) `@@ROWCOUNT`.
- b) `SQLERRM`.
- c) `SQL%ROWCOUNT`.
- d) `TG_ARGV`.

**30.** Un procedimiento Oracle debe devolver una referencia a un cursor de resultados sin fijar de antemano el tipo de la fila. Seleccione el tipo predefinido adecuado.

- a) `SYS_REFCURSOR`.
- b) `ROWID`.
- c) `PLS_INTEGER`.
- d) `BINARY_DOUBLE`.

**31.** Un programa almacenado de MySQL debe emitir una condición de error cuando detecta una regla de negocio incumplida. La palabra reservada que permite indicarlo es:

- a) `RAISE_APPLICATION_ERROR`.
- b) `PRAGMA EXCEPTION_INIT`.
- c) `THROW`.
- d) `SIGNAL`.

**32.** Una columna que admite NULL debe rechazar los importes negativos, pero puede conservar NULL. ¿Cuál de las siguientes restricciones aplica la condición `importe >= 0` con esa semántica SQL?

- a) `NOT NULL`.
- b) `FOREIGN KEY`.
- c) `CHECK`.
- d) `PRIMARY KEY`.

**33.** ¿Qué operador se utiliza para la asignación de variables en PL/SQL?

- a) `=`.
- b) `:=`.
- c) `==`.
- d) `=>`.

**34.** En PL/SQL se declara un registro que debe tener la misma estructura que una fila completa de una tabla o el resultado de un cursor. Indique el atributo adecuado.

- a) `%ISOPEN`.
- b) `%TYPE`.
- c) `%NOTFOUND`.
- d) `%ROWTYPE`.

**35.** ¿Qué edición del estándar introdujo capacidades de consulta sobre JSON?

- a) `SQL:2008`.
- b) `SQL-92`.
- c) `SQL:2016`.
- d) `SQL:1999`.

**36.** Un `SELECT INTO` escalar de PL/SQL devuelve dos filas al buscar un expediente. La excepción que se produce es:

- a) `NO_DATA_FOUND`.
- b) `ZERO_DIVIDE`.
- c) `DUP_VAL_ON_INDEX`.
- d) `TOO_MANY_ROWS`.

**37.** ¿Qué paquete Oracle 19c permite definir tareas y calendarios de ejecución?

- a) `DBMS_SCHEDULER`.
- b) `DBMS_OUTPUT`.
- c) `DBMS_XPLAN`.
- d) `DBMS_ASSERT`.

**38.** ¿Qué nombres reciben en SQL Server las tablas lógicas con imágenes anterior y nueva de las filas afectadas?

- a) before y after.
- b) deleted e inserted.
- c) OLD y NEW.
- d) :OLD y :NEW.

**39.** En Oracle se quiere comparar una expresión con una lista de alternativas y tratar dos nulos como equivalentes a efectos de esa comparación. Indique la función que presenta ese comportamiento.

- a) `EXTRACT`.
- b) `INSTR`.
- c) `CAST`.
- d) `DECODE`.

**40.** ¿Qué tipo de Oracle 19c representa cadenas de longitud variable y admite semántica BYTE o CHAR?

- a) `VARCHAR2`.
- b) `CHAR`.
- c) `RAW`.
- d) `BINARY_FLOAT`.

**41.** ¿Qué tipo de retorno debe tener una función de disparador DML ordinaria en PostgreSQL?

- a) `trigger`.
- b) `void`.
- c) `event_trigger`.
- d) `boolean`.

**42.** Para sincronizar una tabla de destino con un origen, se necesita actualizar las filas que ya existen e insertar las que no tienen correspondencia. Seleccione la sentencia que combina ambas actuaciones.

- a) `GRANT`.
- b) `TRUNCATE`.
- c) `ALTER`.
- d) `MERGE`.

**43.** Una consulta jerárquica de Oracle recorre una organización y debe mostrar para cada empleado el itinerario de nombres desde el nodo raíz hasta ese empleado. Indique la función apropiada.

- a) `DBMS_OUTPUT.PUT_LINE`.
- b) `SYS_CONNECT_BY_PATH`.
- c) `CONNECT_BY_ISCYCLE`.
- d) `ROW_NUMBER`.

**44.** ¿Qué precisión máxima admite NUMBER(p,s) en Oracle 19c cuando se especifica p?

- a) 32 dígitos.
- b) 38 dígitos.
- c) 18 dígitos.
- d) 64 dígitos.

**45.** En Oracle 19c se buscan las filas de la primera consulta que no figuran en la segunda. Indique el operador de diferencia entre conjuntos disponible en esa versión.

- a) `INTERSECT`.
- b) `EXCEPT`.
- c) `UNION`.
- d) `MINUS`.

**46.** ¿Qué referencias identifican en el cuerpo PL/SQL de un disparador Oracle las imágenes anterior y nueva de una fila?

- a) PREVIOUS y CURRENT.
- b) OLD_ROW y NEW_ROW.
- c) deleted e inserted.
- d) :OLD y :NEW.

**47.** ¿Qué lenguaje procedimental se asocia a PostgreSQL?

- a) PL/pgSQL.
- b) Transact-SQL.
- c) OQL.
- d) PL/SQL.

**48.** ¿Qué pseudocolumna indica la profundidad en una consulta jerárquica de Oracle?

- a) `ROWID`.
- b) `LEVEL`.
- c) `ROWNUM`.
- d) `NEXTVAL`.

**49.** Un informe ordena las ventas de cada tienda por fecha e identificador. En cada fila se necesita el importe de la venta anterior de la misma tienda. Seleccione la función de ventana apropiada.

- a) `NTILE`.
- b) `LAG`.
- c) `LEAD`.
- d) `RANK`.

**50.** Justo después de un `UPDATE` en Transact-SQL se consulta el número de filas afectadas por esa instrucción. Seleccione la variable que proporciona el dato.

- a) `%FOUND`.
- b) `SQL%ROWCOUNT`.
- c) `@@ROWCOUNT`.
- d) `TG_ARGV`.

**51.** La consulta de municipios devuelve filas idénticas y solo se quiere conservar una copia de cada resultado. Para ello, en la sentencia `SELECT` se utiliza:

- a) `HAVING`.
- b) `ALL`.
- c) `GROUPING`.
- d) `DISTINCT`.

**52.** Una tabla de tres filas contiene los valores `7`, `NULL` y `NULL` en la columna numérica `columna`. ¿Qué expresión devuelve el número total de filas de la tabla?

- a) `COUNT(columna)`.
- b) `AVG(columna)`.
- c) `SUM(columna)`.
- d) `COUNT(*)`.

**53.** ¿Qué gestor SQL se caracteriza por su arquitectura embebida sin servidor independiente?

- a) SQLite.
- b) Microsoft SQL Server.
- c) IBM Db2.
- d) Oracle Database.

**54.** ¿Qué subprograma de DBMS_SCHEDULER permite crear un trabajo?

- a) `CREATE_TRIGGER`.
- b) `CREATE_TASK`.
- c) `CREATE_EVENT`.
- d) `CREATE_JOB`.

**55.** En Oracle se quiere obtener la posición de `-` dentro de un código, no extraer los caracteres a su alrededor. Indique la función adecuada.

- a) `TRIM`.
- b) `REPLACE`.
- c) `SUBSTR`.
- d) `INSTR`.

**56.** Un informe compara inscripciones y pagos. Debe conservar tanto las inscripciones sin pago como los pagos sin inscripción, además de las parejas coincidentes. Seleccione el tipo de reunión.

- a) `RIGHT OUTER JOIN`.
- b) `FULL OUTER JOIN`.
- c) `LEFT OUTER JOIN`.
- d) `INNER JOIN`.

**57.** ¿Qué cláusula de Oracle identifica las raíces de una consulta jerárquica?

- a) `START WITH`.
- b) `ORDER SIBLINGS BY`.
- c) `GROUP BY`.
- d) `CONNECT BY`.

**58.** Al preparar un informe se necesita el primer teléfono informado de una lista de alternativas. La función que devuelve el primer argumento no nulo es:

- a) `IS NULL`.
- b) `COALESCE`.
- c) `NVL2`.
- d) `NULLIF`.

**59.** Tras un `FETCH` de un cursor explícito en PL/SQL, ¿qué atributo indica si se recuperó una fila?

- a) `%FOUND`.
- b) `%TYPE`.
- c) `%ISOPEN`.
- d) `%ROWCOUNT`.

**60.** En SQL se requiere convertir explícitamente una expresión a un tipo de destino. La construcción estándar que permite declararlo es:

- a) `CAST`.
- b) `TRIM`.
- c) `EXTRACT`.
- d) `COALESCE`.

**61.** Un script introduce cambios en la estructura de la base mediante `CREATE`, `ALTER` y `DROP`. Esas sentencias se clasifican en la categoría siguiente:

- a) DCL.
- b) DDL.
- c) TCL.
- d) DQL.

**62.** ¿Qué variable de sistema de MySQL controla el estado del planificador de eventos?

- a) `job_queue_processes`.
- b) `sql_mode`.
- c) `autocommit`.
- d) `event_scheduler`.

**63.** ¿Qué orden describe el ciclo habitual de un cursor explícito en PL/SQL?

- a) FETCH, OPEN, CLOSE.
- b) OPEN, FETCH, CLOSE.
- c) OPEN, CLOSE, FETCH.
- d) DECLARE, CLOSE, OPEN.

**64.** Se combinan los resultados compatibles de dos consultas y no se quiere eliminar ninguna aparición repetida. Indique el operador de conjuntos adecuado.

- a) `UNION ALL`.
- b) `EXCEPT`.
- c) `UNION`.
- d) `INTERSECT`.

**65.** En una búsqueda mediante `SELECT INTO` escalar de PL/SQL no se encuentra ninguna fila. La excepción resultante es:

- a) `NO_DATA_FOUND`.
- b) `INVALID_CURSOR`.
- c) `VALUE_ERROR`.
- d) `TOO_MANY_ROWS`.

**66.** ¿En qué año adoptó ANSI el primer estándar SQL?

- a) 1989.
- b) 1986.
- c) 1992.
- d) 1976.

**67.** En una expresión SQL se desea reemplazar por NULL un valor `cantidad` cuando coincida exactamente con otro valor `sentinela`. Si no coinciden, debe conservarse `cantidad`. Seleccione la función que admite directamente los dos operandos.

- a) `IFNULL`.
- b) `NULLIF`.
- c) `COALESCE`.
- d) `NVL`.

**68.** ¿Qué tipo SQL representa números decimales exactos con precisión y escala?

- a) `FLOAT`.
- b) `REAL`.
- c) `DECIMAL`.
- d) `DOUBLE PRECISION`.

**69.** ¿Qué intervalo admite RAISE_APPLICATION_ERROR para códigos definidos por la aplicación?

- a) De −1 a −999.
- b) De −10000 a −10999.
- c) De −20999 a −20000, ambos incluidos.
- d) De 20000 a 20999.

**70.** En PostgreSQL 17, dentro de una transacción se ejecuta `SAVEPOINT p` y luego un `INSERT`. ¿Qué instrucción deshace ese `INSERT`, conserva los cambios anteriores al punto y deja abierta la transacción?

- a) `RELEASE SAVEPOINT p`.
- b) `COMMIT`.
- c) `ROLLBACK TO SAVEPOINT p`.
- d) `ROLLBACK`.

**71.** Después de varias operaciones `FETCH` de un cursor explícito en PL/SQL se necesita saber cuántas filas se han recuperado en total hasta el momento. Indique el atributo.

- a) `%ISOPEN`.
- b) `%ROWCOUNT`.
- c) `%NOTFOUND`.
- d) `%FOUND`.

**72.** ¿Qué familia de normas internacionales define SQL?

- a) `ISO/IEC 19510`.
- b) `ISO/IEC 9075`.
- c) `ISO/IEC 25010`.
- d) `ISO/IEC 10646`.

**73.** Una consulta de Oracle debe devolver la etiqueta `'informado'` si `correo` no es NULL y `'pendiente'` si es NULL. Se quiere utilizar la función de tres argumentos que acepta `correo` y ambas etiquetas. Selecciónela.

- a) `NULLIF`.
- b) `LENGTH`.
- c) `NVL`.
- d) `NVL2`.

**74.** ¿Qué función de Oracle devuelve una subcadena a partir de una posición?

- a) `LENGTH`.
- b) `INSTR`.
- c) `DECODE`.
- d) `SUBSTR`.

**75.** Los dos primeros participantes empatan. Deben recibir ambos la posición 1 y el siguiente debe recibir la posición 2. Seleccione la función analítica que asigna esos rangos.

- a) `DENSE_RANK`.
- b) `ROW_NUMBER`.
- c) `LAG`.
- d) `RANK`.

**76.** ¿Qué granularidad admite MySQL 8.4 para disparadores DML ordinarios?

- a) Por fila.
- b) Por instrucción.
- c) Por base de datos.
- d) Por transacción.

**77.** En Oracle se quiere consultar la pseudocolumna que indica la localización de una fila, no su posición ordinal en la salida de una consulta. Seleccione la opción correcta.

- a) `ROW_NUMBER`.
- b) `ROWNUM`.
- c) `LEVEL`.
- d) `ROWID`.

**78.** ¿Qué almacena el tipo DATE de Oracle Database 19c?

- a) Fecha y hora hasta segundos, sin zona horaria.
- b) Hora con zona horaria, sin componente de calendario.
- c) Fecha de calendario sin componente horario.
- d) Fecha y hora con nanosegundos y zona.

**79.** ¿Qué procedimiento del agente de SQL Server permite crear un trabajo?

- a) `sp_add_job`.
- b) `sp_add_event`.
- c) `sp_create_trigger`.
- d) `sp_start_agent`.

**80.** En un bloque PL/SQL se intenta insertar un valor ya presente en una columna con restricción de unicidad que se comprueba al ejecutar la sentencia. Identifique la excepción predefinida que señala esa infracción.

- a) `NO_DATA_FOUND`.
- b) `VALUE_ERROR`.
- c) `DUP_VAL_ON_INDEX`.
- d) `INVALID_CURSOR`.

**81.** Un formulario de búsqueda recibe un apellido que puede contener comillas. Se necesita pasar su valor al SGBD sin incorporar ese texto como parte de la sintaxis de la consulta. Señale la técnica apropiada.

- a) Concatenación de cadenas sin validación.
- b) Creación de índices únicos.
- c) Uso de vistas materializadas.
- d) Parametrización de valores.

**82.** ¿Qué palabra inicia la sección declarativa opcional de un bloque anónimo PL/SQL?

- a) `BEGIN`.
- b) `DECLARE`.
- c) `EXCEPTION`.
- d) `PACKAGE`.

**83.** Una consulta agrupa facturas por cliente. Se quieren mostrar solo los grupos cuya suma supera 1.000. Indique la cláusula que aplica esa condición a los grupos.

- a) `ORDER BY`.
- b) `ON`.
- c) `WHERE`.
- d) `HAVING`.

**84.** Las tablas A y B tienen una columna `id`. Se quiere expresar una reunión por igualdad de esa columna indicando solo su nombre y sin escribir `A.id = B.id`. Seleccione la cláusula que permite nombrar explícitamente la columna de reunión.

- a) `DISTINCT`.
- b) `HAVING`.
- c) `WHERE`.
- d) `USING`.

**85.** Una variable PL/SQL debe adoptar el tipo de una columna de la tabla, sin declarar un registro con la fila completa. Indique el atributo que permite esa declaración.

- a) `%ROWTYPE`.
- b) `%TYPE`.
- c) `%ROWCOUNT`.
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

- a) `FETCH FIRST`.
- b) `ROWID`.
- c) `LIMIT`.
- d) `TOP`.

**89.** ¿Qué reunión establece automáticamente la igualdad de las columnas de igual nombre?

- a) `CROSS JOIN`.
- b) `FULL JOIN`.
- c) `NATURAL JOIN`.
- d) `SELF JOIN`.

**90.** ¿Qué orden separa lotes en clientes de SQL Server como SSMS y sqlcmd, sin ser una sentencia T-SQL enviada al servidor?

- a) `GO`.
- b) `EXECUTE`.
- c) `DELIMITER`.
- d) `COMMIT`.

**91.** ¿Qué función de Oracle convierte texto en un valor DATE según un formato?

- a) `TO_CHAR`.
- b) `TO_TIMESTAMP`.
- c) `TO_DATE`.
- d) `TO_NUMBER`.

**92.** En PostgreSQL 18, una restricción de unicidad debe considerar equivalentes dos valores nulos. Indique la opción que activa este comportamiento.

- a) `NULLS NOT DISTINCT`.
- b) `DEFAULT ON NULL`.
- c) `NULLS FIRST`.
- d) `IS DISTINCT FROM`.

**93.** ¿Qué extensión procedimental caracteriza a Oracle Database?

- a) PL/pgSQL.
- b) CQL.
- c) PL/SQL.
- d) Transact-SQL.

**94.** ¿Qué afirmación sobre un disparador AFTER DML ordinario es correcta?

- a) Se ejecuta una vez confirmada la transacción que lo activó.
- b) Se activa por modificaciones del esquema de la base de datos.
- c) Su ejecución posterior al cambio no implica que la transacción esté confirmada.
- d) Se ejecuta una vez por transacción, en lugar de vincularse a una sentencia o fila.

**95.** ¿Qué paquete Oracle proporciona PUT_LINE para escribir mensajes en un búfer de salida?

- a) `DBMS_OUTPUT`.
- b) `DBMS_ASSERT`.
- c) `DBMS_XPLAN`.
- d) `DBMS_SCHEDULER`.

**96.** ¿Qué edición de SQL incorporó las consultas recursivas y capacidades objeto-relacionales?

- a) `SQL:2016`.
- b) `SQL:1999`.
- c) `SQL-86`.
- d) `SQL-89`.

**97.** ¿Qué cláusula PL/SQL es una sugerencia al compilador para evitar ciertas copias de parámetros OUT e IN OUT?

- a) `CONSTANT`.
- b) `DETERMINISTIC`.
- c) `AUTHID`.
- d) `NOCOPY`.

**98.** Una consulta SQL debe generar todas las parejas posibles entre dos tablas, sin exigir coincidencia de valores. Seleccione la reunión correspondiente.

- a) `INNER JOIN`.
- b) `NATURAL JOIN`.
- c) `LEFT JOIN`.
- d) `CROSS JOIN`.

**99.** ¿Qué afirmación sobre BOOLEAN en Oracle Database 19c es correcta?

- a) Es un tipo SQL de columna, pero no de PL/SQL.
- b) No existe en PL/SQL.
- c) Está disponible en PL/SQL, pero no como tipo de columna SQL.
- d) Es sinónimo de BLOB.

**100.** ¿Qué directiva PL/SQL asocia una excepción declarada a un código de error Oracle?

- a) `PRAGMA EXCEPTION_INIT`.
- b) `PRAGMA AUTONOMOUS_TRANSACTION`.
- c) `RAISE` sin argumento.
- d) `WHEN OTHERS`.

**101.** Teniendo una base de datos relacional, con una tabla "Empleados" con campos {Id, Nombre, Puesto, Salario,....}, indique cuál sería una forma válida de comenzar la creación de un Trigger en ANSI SQL, si lo que se quiere validar es un cambio de valor del campo "Salario":

- a) CREATE TRIGGER Validar_salario BEFORE UPDATE OF Salario OF TABLE Empleados
- b) CREATE NEW TRIGGER BEFORE UPDATE OF Salario ON Empleados
- c) CREATE TRIGGER Validar_salario IN Empleados BEFORE UPDATE OF Salario
- d) CREATE TRIGGER Validar_salario BEFORE UPDATE OF Salario ON Empleados

**102.** Si utilizamos el gestor de base de datos Oracle (v.10g), ¿qué podríamos hacer si dentro de una transacción de la base de datos se quiere establecer un punto de recuperación?

- a) Utilizar la sentencia SAVEPOINT y así definir un punto de salvaguarda dentro de una transacción.
- b) Utilizar la sentencia ROLLBACK y así definir un punto de salvaguarda dentro de una transacción
- c) Usar los comandos GRANT para dar permisos adecuados de administrador DBA sobre las tablas.
- d) Utilizar la sentencia RECOVERPOINT y así definir un punto de salvaguarda dentro de una transacción.

**103.** Con respecto a las sentencias del lenguaje SQL, indique la respuesta INCORRECTA:

- a) Sentencia DELETE sirve para borrar en forma sencilla distintos objetos como por ejemplo base de datos, tablas o índices.
- b) La sentencia INSERT agrega uno o más registros a una tabla en una base de datos relacional.
- c) La sentencia UPDATE modifica los valores de un conjunto de registros existentes en una tabla.
- d) La sentencia GRANT se utiliza para dar permisos a un usuario.

**104.** Señale la respuesta INCORRECTA. Los tipos más corrientes de anomalías de base de datos son:

- a) Lecturas no repetibles.
- b) Lecturas hundidas.
- c) Lecturas sucias.
- d) Lecturas fantasma.

**105.** En SQL, ¿cómo se pueden eliminar los datos en una tabla, pero no la propia definición de la tabla?

- a) DROP TABLE
- b) DELETE
- c) REMOVE
- d) ERASE

**106.** Referente al comando DROP de SQL, es correcto decir:

- a) Es un comando DCL.
- b) Puede ser ejecutado por disparadores (triggers).
- c) Se utiliza para eliminar la estructura de una tabla junto con cualquier dato almacenado en ella.
- d) Utiliza WHERE para condiciones de filtrado.

**107.** ¿A qué tipo de comandos SQL pertenece la instrucción DENY en Transact-SQL?

- a) DCL.
- b) DQL.
- c) DML.
- d) TCL.

**108.** En SQL, si se quiere restituir todas las modificaciones de datos realizadas desde el inicio de una transacción, o desde un punto de retorno, se debe usar la sentencia:

- a) SAVEPOINT
- b) DELETE
- c) ROLLBACK
- d) RETURNBACK

**109.** En una base de datos relacional existe una tabla "Departamento". Si lo que se quiere validar es un cambio antes del evento, indique cuál sería una forma válida de comenzar la creación de un Trigger en el estándar ANSI SQL:

- a) CREATE TRIGGER Validar_cambio BEFORE UPDATE OF TABLE Departamento
- b) CREATE NEW TRIGGER Validar_cambio OF Departamento BEFORE UPDATE
- c) CREATE TRIGGER Validar_cambio ON TABLE Departamento BEFORE UPDATE
- d) CREATE TRIGGER Validar_cambio BEFORE UPDATE ON Departamento

**110.** ¿Qué tipos de disparadores o triggers contempla SQL Server?

- a) DML, DMC y AFTER.
- b) DML, DDL y LOGON.
- c) DML, DDL y EXTENDS.
- d) DML, DMZ y FTL.

**111.** En relación a los niveles de aislamiento de transacción que se definen mediante ANSI SQL, indique cuál de las siguientes sentencias es correcta:

- a) La lectura repetible protege contra la lectura sucia y la lectura no repetible, pero no contra la lectura fantasma.
- b) La lectura no confirmada protege contra la lectura sucia, pero no contra la lectura no repetible, ni contra la lectura fantasma.
- c) La lectura confirmada no protege contra la lectura sucia, ni contra la lectura no repetible, ni contra la lectura fantasma.
- d) Serializable protege contra la lectura sucia y la lectura fantasma, pero no contra la lectura no repetible.

**112.** En el sistema gestor de base de datos Oracle, indique qué valor numérico devolverá la ejecución de la siguiente sentencia: SELECT INSTR('Corporate Floor','or', 3, 2) "Prueba" FROM DUAL;

- a) 2
- b) 5
- c) 13
- d) 14

**113.** ¿Cuáles son los tipos de procedimientos almacenados que se pueden usar en SQL Server?

- a) Definidos por el usuario, temporales, de sistema y extendidos.
- b) Definidos por el usuario, locales, de sistema, almacenados y extendidos.
- c) Definidos por el usuario, locales, de sistema y almacenados.
- d) Definidos por el usuario, globales, de sistema y extendidos.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 30 | A | 59 | A | 88 | A |
| 2 | C | 31 | D | 60 | A | 89 | C |
| 3 | D | 32 | C | 61 | B | 90 | A |
| 4 | C | 33 | B | 62 | D | 91 | C |
| 5 | C | 34 | D | 63 | B | 92 | A |
| 6 | D | 35 | C | 64 | A | 93 | C |
| 7 | B | 36 | D | 65 | A | 94 | C |
| 8 | C | 37 | A | 66 | B | 95 | A |
| 9 | B | 38 | B | 67 | B | 96 | B |
| 10 | A | 39 | D | 68 | C | 97 | D |
| 11 | C | 40 | A | 69 | C | 98 | D |
| 12 | C | 41 | A | 70 | C | 99 | C |
| 13 | D | 42 | D | 71 | B | 100 | A |
| 14 | A | 43 | B | 72 | B | 101 | D |
| 15 | A | 44 | B | 73 | D | 102 | A |
| 16 | C | 45 | D | 74 | D | 103 | A |
| 17 | C | 46 | D | 75 | A | 104 | B |
| 18 | A | 47 | A | 76 | A | 105 | B |
| 19 | D | 48 | B | 77 | D | 106 | C |
| 20 | D | 49 | B | 78 | A | 107 | A |
| 21 | C | 50 | C | 79 | A | 108 | C |
| 22 | D | 51 | D | 80 | C | 109 | D |
| 23 | A | 52 | D | 81 | D | 110 | B |
| 24 | A | 53 | A | 82 | B | 111 | A |
| 25 | C | 54 | D | 83 | D | 112 | D |
| 26 | B | 55 | D | 84 | D | 113 | A |
| 27 | B | 56 | B | 85 | B |  |  |
| 28 | B | 57 | A | 86 | A |  |  |
| 29 | D | 58 | B | 87 | C |  |  |
