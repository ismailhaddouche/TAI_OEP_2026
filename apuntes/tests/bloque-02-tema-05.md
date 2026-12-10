# Test II.5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** Se necesita un motor de MySQL que admita transacciones ACID y bloqueo a nivel de fila. Seleccione el adecuado.

- a) MEMORY como motor transaccional.
- b) CSV.
- c) MyISAM.
- d) InnoDB.

**2.** Señale la afirmación INCORRECTA respecto a los sistemas NoSQL:

- a) Ningún sistema NoSQL admite transacciones ACID.
- b) Pueden ofrecer validación de esquema.
- c) Pueden admitir distribución horizontal.
- d) Existen modelos clave-valor, documentales y de grafos.

**3.** En una transferencia bancaria se confirma el cargo pero no el abono debido a un fallo. ¿Qué propiedad ACID se incumple principalmente?

- a) Independencia lógica.
- b) Durabilidad.
- c) Aislamiento.
- d) Atomicidad.

**4.** En Cassandra, indique el nombre de la estructura que contiene tablas y en la que se configura su replicación.

- a) Collection.
- b) Keyspace.
- c) Namespace XML.
- d) OID.

**5.** En SQL Server Machine Learning Services, ¿qué lenguajes se emplean para ejecutar scripts de análisis y aprendizaje automático junto a los datos?

- a) RDF y SPARQL.
- b) HTML y CSS.
- c) R y Python.
- d) CQL y Cypher.

**6.** En un árbol B+, los recorridos por intervalo se ven facilitados por:

- a) La diferente profundidad de las hojas.
- b) La ausencia de claves separadoras.
- c) El enlace habitual entre hojas ordenadas.
- d) El almacenamiento de todos los registros en la raíz.

**7.** ¿Qué índice resulta especialmente adecuado para búsquedas por intervalos y recorridos ordenados?

- a) Filtro de Bloom aislado.
- b) Árbol B+.
- c) Hash convencional.
- d) Índice invertido de términos.

**8.** ¿Dónde conserva habitualmente el SGBD la descripción de las tablas, restricciones y estadísticas?

- a) Catálogo del sistema.
- b) Registro de transacciones.
- c) Índice de una tabla de usuario.
- d) Pool de conexiones.

**9.** En una tabla SQL se desea impedir tanto las claves duplicadas como los valores nulos en los atributos que las componen. Entre las siguientes, señale la restricción que impone ambas condiciones.

- a) CHECK de una condición arbitraria.
- b) `FOREIGN KEY`.
- c) `DEFAULT`.
- d) `PRIMARY KEY`.

**10.** ¿Qué lenguaje se asocia al modelo de grafo de propiedades de Neo4j?

- a) Cypher.
- b) OQL.
- c) CQL.
- d) SPARQL como lenguaje propio principal.

**11.** Una FK no nula referencia un departamento inexistente. ¿Qué regla se incumple?

- a) Durabilidad.
- b) Independencia física.
- c) Integridad referencial.
- d) Integridad de entidad de la tabla referenciada.

**12.** En PostgreSQL 17, ¿qué comportamiento tiene Read Uncommitted?

- a) Equivale a Read Committed.
- b) Equivale a Serializable.
- c) No admite ninguna lectura concurrente.
- d) Permite lecturas sucias.

**13.** Se quiere proteger el tráfico entre un cliente y el SGBD frente a la observación no autorizada. Identifique el mecanismo adecuado, suponiendo que se configura correctamente.

- a) Índice único.
- b) Cifrado en reposo.
- c) Partición horizontal.
- d) Cifrado en tránsito mediante TLS.

**14.** Varios participantes deben confirmar o revertir de forma coordinada, con una fase de preparación seguida de otra de decisión. El protocolo descrito es:

- a) WAL.
- b) MVCC.
- c) 2PL.
- d) 2PC.

**15.** Seleccione el predicado SQL que filtra las filas en las que una columna contiene un valor nulo.

- a) `<> NULL`.
- b) `LIKE NULL`.
- c) `IS NULL`.
- d) `= NULL`.

**16.** Una tabla de empleados se distribuye entre nodos según el identificador de departamento, conservando todas las columnas en cada fragmento. ¿Qué técnica se utiliza?

- a) Partición vertical.
- b) Replicación completa.
- c) Materialización de vistas.
- d) Partición horizontal.

**17.** El SGBD compara planes posibles y elige uno mediante estimaciones de costes. Indique el componente que toma esa decisión.

- a) Gestor de recuperación.
- b) Gestor de búferes.
- c) Controlador JDBC.
- d) Optimizador.

**18.** Al evaluar si conviene añadir un índice secundario, señale la afirmación que describe el efecto sobre consultas y escrituras.

- a) Pueden acelerar consultas, pero introducen costes de mantenimiento en escrituras.
- b) Reducen el coste de las escrituras porque la estructura auxiliar la mantiene el optimizador durante las consultas.
- c) Garantizan orden de salida sin ORDER BY.
- d) Aceleran las consultas sin ocupar espacio persistente porque residen en la memoria del optimizador.

**19.** Una aplicación atiende peticiones sucesivas al mismo SGBD y utiliza un pool de conexiones. Señale la ventaja de este recurso.

- a) Garantizar por sí solo la integridad referencial.
- b) Eliminar todas las transacciones concurrentes.
- c) Sustituir el gestor de recuperación.
- d) Reutilizar conexiones y evitar establecer una nueva en cada petición.

**20.** ¿Cuál de los siguientes es el dialecto SQL característico de Microsoft SQL Server?

- a) OQL.
- b) CQL.
- c) Cypher.
- d) Transact-SQL.

**21.** Si {A,B} identifica de forma única cada fila y A también lo hace por sí solo, ¿qué puede afirmarse de {A,B}?

- a) Es superclave, pero no clave candidata.
- b) Es una clave foránea por el hecho de identificar de forma única cada fila.
- c) No es superclave.
- d) Es clave candidata por contener dos atributos.

**22.** Se necesita un índice orientado a búsquedas por igualdad que no conserve un orden útil para recorrer intervalos. Seleccione el tipo correspondiente.

- a) Hash.
- b) Índice bitmap.
- c) Índice espacial.
- d) Árbol B+.

**23.** ¿Qué constructor clásico del modelo ODMG admite duplicados sin exigir orden?

- a) Array.
- b) Set.
- c) Bag.
- d) List como colección no ordenada.

**24.** ¿Qué operación pertenece al lenguaje DDL?

- a) `GRANT`.
- b) `COMMIT`.
- c) `INSERT`.
- d) `CREATE TABLE`.

**25.** Tras un fallo se reaplican cambios registrados para reconstruir el estado confirmado. ¿Cómo se denomina esa operación de recuperación?

- a) Redo.
- b) Undo.
- c) Sharding.
- d) Vacuum como operación de reaplicación del registro.

**26.** En Redis se quiere recuperar una clasificación en la que cada miembro tenga una puntuación y pueda consultarse en ese orden. Seleccione la estructura adecuada.

- a) Sorted set.
- b) Set ordinario.
- c) Hash sin orden de puntuación.
- d) String.

**27.** ¿Qué lenguaje de consulta utiliza Apache Cassandra?

- a) CQL.
- b) OQL.
- c) Cypher.
- d) SPARQL.

**28.** En el búfer de un SGBD aparece una página marcada como sucia. Señale la descripción que corresponde a ese estado.

- a) Una página modificada pendiente de escritura al almacenamiento.
- b) Una página que el gestor ha marcado por contener datos inválidos.
- c) Una página que no tiene índice.
- d) Una página eliminada del catálogo.

**29.** En Redis, ¿qué comando establece una cadena asociada a una clave con caducidad de 60 segundos?

- a) `HGET sesion:1 activa EX 60`.
- b) `SET sesion:1 activa PX 60`.
- c) `GET sesion:1 EX 60`.
- d) `SET sesion:1 activa EX 60`.

**30.** El conjunto de valores admisibles para un atributo se denomina:

- a) Cardinalidad.
- b) Tupla.
- c) Dominio.
- d) Instancia.

**31.** Dentro de una transacción, se quiere marcar un punto al que se pueda volver sin revertir todo el trabajo previo. Indique la instrucción que establece ese punto.

- a) `GRANT`.
- b) `CREATE INDEX`.
- c) `SAVEPOINT`.
- d) `COMMIT`.

**32.** ¿Qué instrucción corresponde al control de privilegios (DCL)?

- a) `ROLLBACK`.
- b) `UPDATE`.
- c) `ALTER TABLE`.
- d) `REVOKE`.

**33.** Una transacción confirmada debe conservar sus cambios ante los fallos cubiertos por el mecanismo de persistencia. Indique la propiedad ACID a la que corresponde este requisito.

- a) Aislamiento.
- b) Consistencia.
- c) Atomicidad.
- d) Durabilidad.

**34.** Una relación contiene 120 tuplas y 7 atributos. ¿Cuáles son su cardinalidad y grado, respectivamente?

- a) 840 y 7.
- b) 120 y 7.
- c) 7 y 120.
- d) 120 y 840.

**35.** En SQL, ¿qué cláusula solicita explícitamente el orden de las filas del resultado?

- a) `DISTINCT`.
- b) `ORDER BY`.
- c) `GROUP BY`.
- d) `WHERE`.

**36.** En la arquitectura ANSI/SPARC, ¿qué nivel describe las representaciones particulares de los datos para cada usuario?

- a) Conceptual.
- b) Interno.
- c) Externo.
- d) Físico.

**37.** ¿Qué comando Redis recupera el valor de un campo de un hash?

- a) `ZRANGE`.
- b) GET como acceso a un campo de hash.
- c) `SADD`.
- d) `HGET`.

**38.** Una aplicación necesita integrar un gestor relacional sin poner en marcha un servidor de bases de datos independiente. Entre las siguientes, seleccione la opción adecuada.

- a) SQLite.
- b) Oracle Database en su arquitectura ordinaria.
- c) PostgreSQL en su arquitectura ordinaria.
- d) Microsoft SQL Server en su arquitectura ordinaria.

**39.** ¿Qué caracteriza la replicación asíncrona?

- a) El primario confirma la escritura tras recibir la confirmación de las réplicas asíncronas.
- b) El primario puede confirmar una escritura sin esperar la confirmación de las réplicas asíncronas.
- c) Impide que una réplica esté retrasada.
- d) Garantiza por sí sola linealizabilidad.

**40.** En el modelo clásico de bloqueo compartido/exclusivo, ¿qué combinación es compatible sobre el mismo recurso?

- a) Dos bloqueos compartidos.
- b) Cualquier combinación.
- c) Dos bloqueos exclusivos de transacciones diferentes.
- d) Un bloqueo compartido y uno exclusivo de otra transacción.

**41.** ¿Qué índice asocia términos con los documentos que los contienen?

- a) Invertido.
- b) Vectorial.
- c) Hash de identificadores.
- d) Espacial.

**42.** T1 bloquea A y espera B; T2 bloquea B y espera A. ¿Qué situación se produce?

- a) Lectura sucia.
- b) Consistencia eventual.
- c) Checkpoint.
- d) Interbloqueo.

**43.** Dos objetos persistentes tienen exactamente los mismos atributos. ¿Qué afirmación es correcta?

- a) Deben tener el mismo OID.
- b) Pueden tener OID diferentes.
- c) Solo pueden coexistir si son de clases distintas.
- d) Deben ocupar la misma dirección de memoria.

**44.** ¿Qué lenguaje de consulta se asocia a las especificaciones históricas ODMG?

- a) SPARQL.
- b) OQL.
- c) ODL.
- d) T-SQL.

**45.** La columna `importe` ya es `NOT NULL`. Seleccione la restricción que impide almacenar valores negativos.

- a) `DEFAULT 0`.
- b) `UNIQUE (importe)`.
- c) `CHECK (importe >= 0)`.
- d) `FOREIGN KEY (importe)`.

**46.** En una colección MongoDB, `departamento` es un documento anidado y `departamento.id` es un valor numérico escalar. ¿Qué filtro selecciona los documentos cuyo identificador de departamento es 10?

- a) `{ id: "departamento.10" }`.
- b) `{ "departamento.id": { $ne: 10 } }`.
- c) `{ "departamento.id": 10 }`.
- d) `{ departamento: 10 }`.

**47.** ¿Qué distingue al OID de una base de datos orientada a objetos?

- a) Equivale al conjunto completo de atributos del objeto.
- b) Cambia cada vez que se modifica un atributo.
- c) Lo genera el gestor con independencia de los valores de los atributos.
- d) Se obtiene a partir de la dirección de memoria física del objeto.

**48.** Al utilizar Hibernate como ORM en una aplicación, su función consiste en:

- a) Proporcionar al motor un modelo de almacenamiento de objetos en lugar de tablas.
- b) Mapear objetos de la aplicación a estructuras de persistencia relacionales.
- c) Sustituir la JVM por un motor de grafos.
- d) Mantener copias físicas de la base de datos en varios servidores.

**49.** ¿Qué modelo es especialmente apropiado para recuperar sesiones de usuario mediante un identificador conocido y caducidad?

- a) Clave-valor.
- b) Grafo de propiedades.
- c) Columnas anchas como requisito imprescindible.
- d) Jerárquico.

**50.** Se exige que el efecto de las transacciones confirmadas sea equivalente al de ejecutarlas en algún orden serial. Indique el nivel de aislamiento que ofrece esa garantía.

- a) Serializable.
- b) Read Uncommitted.
- c) Read Committed.
- d) Repeatable Read.

**51.** ¿Qué método de mongosh modifica como máximo un documento que satisfaga el filtro?

- a) `updateOne()`.
- b) `insertOne()`.
- c) `deleteMany()`.
- d) `find()`.

**52.** Una tabla tiene dos claves candidatas, DNI e id_empleado, y se elige id_empleado como primaria. ¿Qué clase de clave es DNI?

- a) Compuesta.
- b) Sustituta.
- c) Alternativa.
- d) No candidata.

**53.** Se propone almacenar en un mismo documento MongoDB los datos que la aplicación suele consultar juntos. Señale la ventaja potencial de incrustarlos.

- a) Eliminar toda redundancia entre documentos.
- b) Garantizar que cualquier modificación afecta automáticamente a todas las copias.
- c) Impedir la creación de índices secundarios.
- d) Recuperarlos juntos al leer el documento principal.

**54.** Añadir un índice sin modificar el esquema lógico ni las aplicaciones es un ejemplo de:

- a) Integridad referencial.
- b) Independencia física.
- c) Replicación síncrona.
- d) Independencia lógica.

**55.** ¿Qué caracteriza el modelo objeto-relacional?

- a) Almacena objetos mediante referencias directas después de sustituir las tablas.
- b) Exige utilizar un ORM externo.
- c) Almacena solo pares clave-valor.
- d) Amplía el modelo relacional mediante tipos complejos y otras características de objetos.

**56.** Respecto a lo que sucede en las réplicas bajo consistencia eventual, señale la afirmación correcta.

- a) Si cesan las modificaciones y se cumplen las condiciones de propagación, las réplicas convergen.
- b) La replicación garantiza que cada lectura refleje la última escritura confirmada.
- c) Las réplicas deben converger en un plazo universal de un segundo.
- d) No se permiten escrituras concurrentes.

**57.** ¿Qué afirmación es correcta respecto del modelo relacional matemático y SQL?

- a) SQL exige ordenar físicamente por la clave primaria.
- b) Una relación es un conjunto de tuplas, mientras que SQL puede admitir multiplicidades.
- c) SQL descarta las filas duplicadas al almacenarlas aunque no haya restricciones de unicidad.
- d) Las relaciones matemáticas tienen orden intrínseco.

**58.** T1 modifica una fila sin confirmar; T2 lee ese valor y T1 revierte. ¿Qué anomalía se produce?

- a) Lectura fantasma.
- b) Interbloqueo.
- c) Lectura sucia.
- d) Lectura no repetible.

**59.** ¿Qué formato de representación binaria de documentos utiliza MongoDB?

- a) CSV.
- b) RDF/XML.
- c) BSON.
- d) Parquet.

**60.** Según CAP, ante una partición de red, ¿qué garantías no pueden mantenerse simultáneamente para todas las solicitudes del modelo clásico?

- a) Linealizabilidad y disponibilidad.
- b) Atomicidad y durabilidad.
- c) Partición horizontal y vertical.
- d) Integridad referencial y autenticación.

**61.** Según las garantías mínimas del estándar SQL, ¿qué nivel evita lecturas sucias pero permite lecturas no repetibles y fantasmas?

- a) Read Committed.
- b) Read Uncommitted.
- c) Serializable.
- d) Repeatable Read.

**62.** ¿Qué técnica comprueba una versión del registro antes de confirmar una modificación para detectar cambios concurrentes?

- a) Replicación asíncrona.
- b) Control optimista de concurrencia.
- c) Partición vertical.
- d) Bloqueo pesimista.

**63.** Al comparar una vista ordinaria con una vista materializada, seleccione el enunciado que describe a la primera.

- a) Solo puede existir en gestores NoSQL.
- b) No puede representar datos de varias tablas.
- c) Define una consulta sin necesitar almacenar sus resultados de forma independiente.
- d) Conserva una copia física de los resultados para servir las consultas.

**64.** ¿Qué proyección MongoDB devuelve únicamente el campo nombre y excluye explícitamente `_id`?

- a) `{ nombre: 1 }`.
- b) `{ _id: 0, nombre: 1 }`.
- c) `{ _id: 1, nombre: 0 }`.
- d) `{ _id: 0, nombre: 0 }`.

**65.** ¿Qué componente mantiene páginas de datos en memoria para reducir accesos al almacenamiento?

- a) Analizador sintáctico.
- b) Gestor de privilegios.
- c) Gestor de búferes.
- d) Catálogo de usuarios.

**66.** En Cassandra, con `PRIMARY KEY ((centro, equipo), instante)`, ¿qué columna determina el orden de agrupación de filas dentro de la partición?

- a) `Todas por igual`.
- b) `instante`.
- c) `centro`.
- d) `equipo`.

**67.** ¿Qué nivel de la arquitectura ANSI/SPARC define el esquema lógico global?

- a) De aplicación.
- b) Externo.
- c) Conceptual.
- d) Interno.

**68.** En PostgreSQL 17, ¿qué afirmación es correcta respecto a Repeatable Read?

- a) Evita también lecturas fantasma, pero puede permitir anomalías de serialización.
- b) Tiene exactamente las mismas garantías que Serializable.
- c) Admite que una segunda lectura por el mismo predicado vea las nuevas filas que otra transacción acaba de confirmar.
- d) Permite lecturas sucias.

**69.** ¿Qué distingue la replicación de la partición?

- a) La partición exige mantener una copia completa en todos los nodos.
- b) La replicación conserva copias de datos; la partición los divide en subconjuntos.
- c) Ambas son equivalentes a una copia de seguridad.
- d) La replicación reparte una copia única de los datos entre los nodos.

**70.** ¿Qué finalidad tiene la compactación en una estructura LSM?

- a) Convertir el esquema lógico en un grafo.
- b) Fusionar ficheros ordenados y descartar versiones obsoletas cuando proceda.
- c) Eliminar todos los índices del motor.
- d) Crear restricciones referenciales entre los ficheros persistentes.

**71.** ¿Qué forma tienen las afirmaciones básicas del modelo RDF?

- a) Tabla, fila y columna.
- b) Clave, valor y TTL.
- c) Sujeto, predicado y objeto.
- d) Clase, método y OID.

**72.** T1 lee una fila, T2 la modifica y confirma, y T1 vuelve a leerla obteniendo otro valor. ¿Qué anomalía describe el supuesto?

- a) Lectura no repetible.
- b) Lectura fantasma por inserción.
- c) Lectura sucia.
- d) Actualización perdida.

**73.** Se asigna a cada expediente un identificador generado sin significado de negocio. ¿Qué tipo de clave representa?

- a) Derivada del número de identificación del solicitante.
- b) Artificial o sustituta.
- c) Natural.
- d) Foránea hacia la tabla de tipos de expediente.

**74.** ¿Qué caracteriza a MVCC?

- a) Sustituye los índices por tablas hash.
- b) Mantiene versiones de datos que permiten lecturas coherentes según el aislamiento.
- c) Elimina todos los conflictos entre escritores.
- d) Impide toda lectura concurrente con una escritura.

**75.** En Cassandra, con `PRIMARY KEY ((centro, equipo), instante)`, ¿cuál es la clave de partición?

- a) El conjunto de los tres atributos.
- b) Solo instante.
- c) Solo centro.
- d) El par centro y equipo.

**76.** ¿Qué campo identifica de forma única un documento en una colección ordinaria de MongoDB no fragmentada?

- a) `_keyspace`.
- b) `_id`.
- c) `id`.
- d) `name`.

**77.** Según las garantías mínimas del estándar SQL, ¿qué nivel evita lecturas sucias y no repetibles, pero puede permitir fantasmas?

- a) Read Committed.
- b) Read Uncommitted.
- c) Repeatable Read.
- d) Serializable.

**78.** ¿Qué tipo de índice representa mediante mapas de bits la pertenencia a valores o categorías?

- a) Hash.
- b) B+.
- c) LSM.
- d) Bitmap.

**79.** ¿Qué característica tiene una vista materializada?

- a) Es una clave candidata compuesta.
- b) Almacena resultados de una consulta que pueden requerir refresco.
- c) Garantiza actualización inmediata en todos los gestores.
- d) Carece de datos almacenados por definición.

**80.** Una vista conserva la interfaz de una aplicación después de modificar el esquema conceptual. ¿Qué objetivo se persigue?

- a) Independencia física.
- b) Independencia lógica.
- c) Partición horizontal.
- d) Durabilidad.

**81.** Con N=5 réplicas fijas y W=3, ¿cuál es el mínimo R que garantiza solapamiento entre conjuntos de lectura y escritura?

- a) 3.
- b) 2.
- c) 1.
- d) 5.

**82.** ¿Qué se entiende por desajuste objeto-relacional (impedance mismatch)?

- a) La incompatibilidad de dos claves foráneas idénticas.
- b) Las diferencias de representación entre los modelos de objetos y relacional.
- c) La falta de sincronización de relojes entre réplicas.
- d) La diferencia entre la velocidad del procesador y la RAM.

**83.** ¿Qué elementos permiten distinguir versiones de una celda en Apache HBase?

- a) OID de objetos Java.
- b) Marcas temporales asociadas a sus valores.
- c) Índices únicos SQL.
- d) Puntuaciones de conjuntos ordenados.

**84.** Una tabla contiene 10 000 filas y una condición selecciona 50. ¿Qué proporción de filas satisface la condición?

- a) 5 %.
- b) 0,5 %.
- c) 50 %.
- d) 0,05 %.

**85.** ¿Qué lenguaje histórico de ODMG se utiliza para definir tipos y clases?

- a) CQL.
- b) OQL.
- c) ODL.
- d) Cypher.

**86.** T1 ejecuta dos veces la misma consulta por intervalo y la segunda obtiene una fila adicional insertada y confirmada por T2. ¿Qué anomalía se observa?

- a) Lectura fantasma.
- b) Lectura no repetible de una misma fila.
- c) Interbloqueo.
- d) Lectura sucia.

**87.** Dos transacciones leen un saldo de 200 y calculan por separado saldos de 170 y 150. Sin protección contra actualizaciones perdidas, ambas escriben y confirman sus valores en ese orden. ¿Qué saldo queda y qué anomalía se produce?

- a) 200; interbloqueo.
- b) 170; lectura fantasma.
- c) 150; actualización perdida.
- d) 120; lectura sucia.

**88.** En Redis, la lista `lista` contiene `a`, `b` y `c`, en ese orden. Indique los elementos devueltos por `LRANGE lista 0 1`.

- a) a, b y c.
- b) Solo a.
- c) a y b.
- d) b y c.

**89.** ¿Qué práctica reduce el riesgo de inyección SQL al tratar valores aportados por usuarios?

- a) Replicar la base de datos en otro servidor.
- b) Asignar privilegios de administrador a la aplicación.
- c) Concatenar directamente las entradas en la consulta.
- d) Consultas parametrizadas correctamente utilizadas.

**90.** Con N=5 réplicas fijas, R=2 y W=3, ¿qué puede afirmarse?

- a) La suma de los cuórums basta para garantizar linealizabilidad.
- b) Se garantiza el solapamiento porque R+W=N.
- c) No se garantiza el solapamiento de lectura y escritura.
- d) Se garantiza que todas las réplicas tengan la última versión.

**91.** ¿Qué finalidad tiene un checkpoint en la recuperación de un SGBD?

- a) Sustituir todas las copias de seguridad.
- b) Crear una clave primaria para cada tabla.
- c) Eliminar la necesidad de persistir transacciones.
- d) Establecer un punto de referencia que limite parte del trabajo de recuperación.

**92.** ¿Qué comando Redis añade o actualiza un miembro de un conjunto ordenado con una puntuación?

- a) `SADD`.
- b) `LPUSH`.
- c) `HSET`.
- d) `ZADD`.

**93.** ¿Qué propiedad distingue a una clave candidata de una superclave cualquiera?

- a) Solo puede incluir atributos numéricos.
- b) Es mínima respecto a la identificación unívoca.
- c) Consta de un atributo con valores únicos.
- d) Se distingue por ser la clave que el diseñador elige como primaria.

**94.** ¿Qué principio establece Write-Ahead Logging (WAL)?

- a) Las transacciones confirmadas solo se guardan en memoria.
- b) El registro se elimina antes de confirmar la transacción.
- c) El registro necesario se hace persistente antes de escribir las páginas de datos que dependen de él.
- d) El gestor escribe las páginas modificadas antes de asegurar la persistencia del registro.

**95.** ¿Qué propiedad ACID se refiere a preservar las restricciones de integridad mediante transacciones correctas?

- a) Aislamiento.
- b) Consistencia.
- c) Durabilidad.
- d) Atomicidad.

**96.** Considere una transacción que usa bloqueo en dos fases básico (2PL). Señale la regla que debe respetar al liberar y adquirir bloqueos.

- a) Toda lectura debe ejecutarse dos veces.
- b) La transacción prepara y confirma los cambios en dos servidores.
- c) Todos los bloqueos se adquieren después de confirmar.
- d) Después de liberar un bloqueo, la transacción no adquiere otros nuevos.

**97.** ¿Qué interfaz de acceso a bases de datos está específicamente asociada a Java?

- a) CQL.
- b) ODL.
- c) JDBC.
- d) ODBC como interfaz específica de Java.

**98.** ¿Cuál de los siguientes es un sistema gestor orientado a objetos?

- a) ObjectDB.
- b) Redis.
- c) SQLite.
- d) HBase.

**99.** ¿Qué colección del modelo de objetos no admite duplicados ni exige orden posicional?

- a) Array.
- b) List.
- c) Bag.
- d) Set.

**100.** En un filtro de Bloom estándar sin borrados, ¿qué resultado es posible?

- a) Puede producir falsos negativos conforme se insertan nuevas claves.
- b) Falso negativo, pero no falso positivo.
- c) Ausencia garantizada de falsos positivos.
- d) Falso positivo, pero no falso negativo en condiciones normales.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 26 | A | 51 | A | 76 | B |
| 2 | A | 27 | A | 52 | C | 77 | C |
| 3 | D | 28 | A | 53 | D | 78 | D |
| 4 | B | 29 | D | 54 | B | 79 | B |
| 5 | C | 30 | C | 55 | D | 80 | B |
| 6 | C | 31 | C | 56 | A | 81 | A |
| 7 | B | 32 | D | 57 | B | 82 | B |
| 8 | A | 33 | D | 58 | C | 83 | B |
| 9 | D | 34 | B | 59 | C | 84 | B |
| 10 | A | 35 | B | 60 | A | 85 | C |
| 11 | C | 36 | C | 61 | A | 86 | A |
| 12 | A | 37 | D | 62 | B | 87 | C |
| 13 | D | 38 | A | 63 | C | 88 | C |
| 14 | D | 39 | B | 64 | B | 89 | D |
| 15 | C | 40 | A | 65 | C | 90 | C |
| 16 | D | 41 | A | 66 | B | 91 | D |
| 17 | D | 42 | D | 67 | C | 92 | D |
| 18 | A | 43 | B | 68 | A | 93 | B |
| 19 | D | 44 | B | 69 | B | 94 | C |
| 20 | D | 45 | C | 70 | B | 95 | B |
| 21 | A | 46 | C | 71 | C | 96 | D |
| 22 | A | 47 | C | 72 | A | 97 | C |
| 23 | C | 48 | B | 73 | B | 98 | A |
| 24 | D | 49 | A | 74 | B | 99 | D |
| 25 | A | 50 | A | 75 | D | 100 | D |
