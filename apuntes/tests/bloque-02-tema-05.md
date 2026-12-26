# Test II.5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** En MySQL 8.4 se necesita un motor que admita transacciones ACID y bloqueos por filas. ¿Cuál cumple ambos requisitos?

- a) MEMORY.
- b) MyISAM.
- c) InnoDB.
- d) CSV.

**2.** Señale la afirmación INCORRECTA respecto a los sistemas NoSQL:

- a) Pueden ofrecer validación de esquema.
- b) Pueden admitir distribución horizontal.
- c) Existen modelos clave-valor, documentales y de grafos.
- d) Ningún sistema NoSQL admite transacciones ACID.

**3.** El cargo y el abono de una transferencia bancaria forman una sola transacción. Tras un fallo solo queda aplicado el cargo. ¿Qué propiedad ACID se incumple principalmente?

- a) Atomicidad.
- b) Aislamiento.
- c) Independencia lógica.
- d) Durabilidad.

**4.** En Cassandra, indique el nombre de la estructura que contiene tablas y en la que se configura su replicación.

- a) OID.
- b) Keyspace.
- c) Namespace XML.
- d) Collection.

**5.** Dos tablas de MySQL 8.4 se consultan con SQL, pero solo una permite revertir cambios y validar claves foráneas. ¿Qué diferencia del gestor explica ese comportamiento?

- a) El controlador empleado para abrir la conexión.
- b) La versión del dialecto SQL asignada a cada tabla.
- c) El tipo de vista utilizado para leer la tabla.
- d) El motor de almacenamiento que utiliza cada tabla.

**6.** Señale la afirmación INCORRECTA sobre un árbol B+ usado como índice.

- a) El recorrido ordenado de un intervalo exige volver a la raíz después de cada clave.
- b) Las claves separadoras de los nodos internos orientan la búsqueda.
- c) Las hojas se encuentran a la misma profundidad.
- d) Las hojas se suelen enlazar para facilitar el recorrido secuencial.

**7.** Se consultan con frecuencia los registros cuyas fechas están entre dos límites y se muestran en ese orden. Entre los índices propuestos, seleccione el que se ajusta a ambas operaciones.

- a) Árbol B+.
- b) Filtro de Bloom aislado.
- c) Hash convencional.
- d) Índice invertido de términos.

**8.** ¿Dónde conserva habitualmente el SGBD la descripción de las tablas, restricciones y estadísticas?

- a) Catálogo del sistema.
- b) Pool de conexiones.
- c) Índice de una tabla de usuario.
- d) Registro de transacciones.

**9.** En una tabla SQL se desea impedir tanto las claves duplicadas como los valores nulos en los atributos que las componen. Entre las siguientes, señale la restricción que impone ambas condiciones.

- a) `FOREIGN KEY`.
- b) `PRIMARY KEY`.
- c) `CHECK`.
- d) `DEFAULT`.

**10.** ¿Qué lenguaje se asocia al modelo de grafo de propiedades de Neo4j?

- a) CQL.
- b) Cypher.
- c) SPARQL como lenguaje propio principal.
- d) OQL.

**11.** Una FK no nula referencia un departamento inexistente. ¿Qué regla se incumple?

- a) Integridad de entidad de la tabla referenciada.
- b) Integridad referencial.
- c) Durabilidad.
- d) Independencia física.

**12.** En PostgreSQL 17, ¿qué comportamiento tiene Read Uncommitted?

- a) No admite ninguna lectura concurrente.
- b) Permite lecturas sucias.
- c) Equivale a Read Committed.
- d) Equivale a Serializable.

**13.** Se quiere proteger el tráfico entre un cliente y el SGBD frente a la observación no autorizada. Identifique el mecanismo adecuado, suponiendo que se configura correctamente.

- a) Cifrado en reposo.
- b) Índice único.
- c) Cifrado en tránsito mediante TLS.
- d) Partición horizontal.

**14.** Varios participantes deben confirmar o revertir de forma coordinada, con una fase de preparación seguida de otra de decisión. El protocolo descrito es:

- a) MVCC.
- b) 2PL.
- c) WAL.
- d) 2PC.

**15.** Una escritura de MongoDB modifica varios campos de un mismo documento. Aunque la colección contenga otros documentos, ¿qué garantía corresponde a esa escritura individual?

- a) Cada campo se confirma en una transacción independiente.
- b) Se bloquean todos los documentos hasta que se confirme el cambio.
- c) Se requiere una transacción multidocumento para modificar dos campos.
- d) El cambio de los campos del documento es atómico.

**16.** Una tabla de empleados se distribuye entre nodos según el identificador de departamento, conservando todas las columnas en cada fragmento. ¿Qué técnica se utiliza?

- a) Replicación completa.
- b) Partición horizontal.
- c) Partición vertical.
- d) Materialización de vistas.

**17.** ¿Qué tarea NO corresponde al optimizador de consultas de un SGBD relacional?

- a) Considerar el empleo de un índice para acceder a las filas.
- b) Estimar el coste de los planes candidatos.
- c) Asignar privilegios de acceso a los roles de base de datos.
- d) Evaluar posibles órdenes de reunión de tablas.

**18.** Respecto a un índice secundario, señale la afirmación INCORRECTA.

- a) Puede acelerar las consultas que usan su clave de búsqueda.
- b) Requiere espacio adicional para almacenar la estructura.
- c) Una escritura que afecta al índice puede aumentar su coste de mantenimiento.
- d) Su mantenimiento solo es necesario cuando se usa para consultar.

**19.** Una aplicación atiende peticiones sucesivas al mismo SGBD y utiliza un pool de conexiones. Señale la ventaja de este recurso.

- a) Reutilizar conexiones y evitar establecer una nueva en cada petición.
- b) Garantizar la integridad referencial de las operaciones que reutilizan una conexión.
- c) Sustituir el gestor de recuperación.
- d) Eliminar todas las transacciones concurrentes.

**20.** En Oracle Database 19c, ¿qué término designa las estructuras de memoria y los procesos que gestionan los archivos de la base de datos?

- a) Esquema de usuario.
- b) Instancia de base de datos.
- c) Sesión de usuario.
- d) Catálogo del sistema.

**21.** Dos aplicaciones escriben sobre la misma base de expedientes. ¿Qué elemento debe comprobar las reglas del esquema para todas las escrituras y coordinar el acceso concurrente?

- a) El controlador que carga cada aplicación.
- b) El catálogo que describe las tablas.
- c) El motor del sistema gestor.
- d) La interfaz que muestra los expedientes.

**22.** Se necesita un índice orientado a búsquedas por igualdad que no conserve un orden útil para recorrer intervalos. Seleccione el tipo correspondiente.

- a) Índice espacial.
- b) Hash.
- c) Árbol B+.
- d) Índice bitmap.

**23.** Un atributo de un objeto conserva varias etiquetas: una misma etiqueta puede aparecer repetida y no existe posición significativa. Seleccione el constructor de colección clásico del modelo ODMG que admite ambas condiciones.

- a) Set.
- b) Array.
- c) Bag.
- d) List como colección no ordenada.

**24.** ¿Qué componente de SQLite 3.50 ejecuta el código generado al compilar una consulta SQL?

- a) El analizador sintáctico.
- b) El gestor de páginas (pager).
- c) El módulo B-tree.
- d) La máquina virtual VDBE.

**25.** Tras un fallo se reaplican cambios registrados para reconstruir el estado confirmado. ¿Cómo se denomina esa operación de recuperación?

- a) Redo.
- b) Vacuum como operación de reaplicación del registro.
- c) Sharding.
- d) Undo.

**26.** En Redis se quiere recuperar una clasificación en la que cada miembro tenga una puntuación y pueda consultarse en ese orden. Seleccione la estructura adecuada.

- a) Hash sin orden de puntuación.
- b) Conjunto ordenado (sorted set).
- c) String.
- d) Set ordinario.

**27.** ¿Qué lenguaje de consulta utiliza Apache Cassandra?

- a) CQL.
- b) Cypher.
- c) SPARQL.
- d) OQL.

**28.** En el búfer de un SGBD aparece una página marcada como sucia. Señale la descripción que corresponde a ese estado.

- a) Una página modificada pendiente de escritura al almacenamiento.
- b) Una página eliminada del catálogo.
- c) Una página que el gestor ha marcado por contener datos inválidos.
- d) Una página que no tiene índice.

**29.** Se quiere que Redis elimine automáticamente una sesión temporal al terminar su tiempo de validez. ¿Qué capacidad del gestor permite conseguirlo?

- a) Limitar el estado de cada sesión a una cadena.
- b) Asignar una caducidad a la clave de la sesión.
- c) Persistir la sesión en una instantánea del servidor.
- d) Replicar la sesión en otro nodo.

**30.** Una colección de MongoDB admite campos opcionales, pero las nuevas escrituras deben incluir un código de expediente entero. ¿Qué capacidad del gestor permite aplicar la regla?

- a) Una vista que devuelva solo documentos con código entero.
- b) Un índice sobre el código del expediente.
- c) Un validador de esquema para la colección.
- d) Una réplica secundaria que reciba las escrituras.

**31.** Un proceso de facturación tiene tres pasos dentro de la misma transacción. Antes del último se establece un punto de retorno. Si ese último paso falla y se revierte hasta el punto, ¿qué ocurre con los dos primeros?

- a) Sus cambios permanecen en la transacción, pendientes de confirmación.
- b) Sus cambios se confirman automáticamente al volver al punto.
- c) Sus cambios se descartan con los del último paso.
- d) Sus cambios pasan a una transacción nueva ya confirmada.

**32.** Varias cuentas de una aplicación necesitan los mismos permisos de lectura. Se quiere poder retirar un permiso a todo el grupo con una sola modificación. ¿Qué mecanismo del SGBD se ajusta al caso?

- a) Asignar el mismo privilegio directamente a cada cuenta.
- b) Dar a todas las cuentas la propiedad de las tablas consultadas.
- c) Crear una copia independiente de la tabla para cada cuenta.
- d) Asignar privilegios a un rol y asociar las cuentas a ese rol.

**33.** Una transacción confirmada debe conservar sus cambios ante los fallos cubiertos por el mecanismo de persistencia. Indique la propiedad ACID a la que corresponde este requisito.

- a) Consistencia.
- b) Durabilidad.
- c) Aislamiento.
- d) Atomicidad.

**34.** Una relación contiene 120 tuplas y 7 atributos. ¿Cuáles son su cardinalidad y grado, respectivamente?

- a) 7 y 120.
- b) 840 y 7.
- c) 120 y 840.
- d) 120 y 7.

**35.** Hay una copia de lectura de la tabla de centros en cada sede. Una modificación en el servidor principal se transmite a las demás sedes para conservar esas copias. ¿Qué técnica utiliza el gestor?

- a) Partición horizontal.
- b) Partición vertical.
- c) Replicación.
- d) Normalización.

**36.** Muchos documentos de MongoDB comparten un dato que se modifica con frecuencia. Se quiere actualizarlo en un solo lugar. ¿Cómo deberían representarlo los documentos que lo usan?

- a) Mediante una copia incrustada en cada documento.
- b) Mediante un valor predeterminado en cada documento.
- c) Mediante un índice de texto sobre las copias del dato.
- d) Mediante una referencia al documento común.

**37.** En un SGBD cliente-servidor, ¿qué término identifica el contexto mantenido para un usuario autenticado, con sus permisos y parámetros de trabajo?

- a) Instancia.
- b) Conexión.
- c) Transacción.
- d) Sesión.

**38.** Un equipo busca tres motores: (1) un motor relacional en Java con modos embebido y servidor; (2) un motor SQL embebido que accede directamente a un archivo sin servidor independiente; (3) un motor relacional gestionado de AWS con ediciones compatibles con MySQL o PostgreSQL. Indique, respectivamente, los productos.

- a) PostgreSQL, HSQLDB y Amazon Aurora.
- b) SQLite, HSQLDB y Amazon Aurora.
- c) HSQLDB, SQLite y Amazon Aurora.
- d) HSQLDB, Amazon Aurora y SQLite.

**39.** En una base de datos con un primario y réplicas asíncronas, señale la afirmación INCORRECTA.

- a) Una réplica puede mostrar una versión anterior a la del primario.
- b) La confirmación del primario depende de que todas las réplicas apliquen la escritura.
- c) Una promoción tras un fallo puede dejar fuera escrituras aún pendientes de replicar.
- d) El retraso entre la escritura y su aplicación en la réplica puede variar.

**40.** En el modelo clásico de bloqueo compartido/exclusivo, ¿qué combinación es compatible sobre el mismo recurso?

- a) Un bloqueo compartido y uno exclusivo de otra transacción.
- b) Dos bloqueos exclusivos de transacciones diferentes.
- c) Dos bloqueos compartidos.
- d) Cualquier combinación.

**41.** ¿Qué índice asocia términos con los documentos que los contienen?

- a) Invertido.
- b) Espacial.
- c) Hash de identificadores.
- d) Vectorial.

**42.** T1 bloquea A y espera B; T2 bloquea B y espera A. ¿Qué situación se produce?

- a) Lectura sucia.
- b) Checkpoint.
- c) Consistencia eventual.
- d) Interbloqueo.

**43.** Dos objetos persistentes tienen exactamente los mismos atributos. ¿Qué afirmación es correcta?

- a) Pueden tener OID diferentes.
- b) Deben ocupar la misma dirección de memoria.
- c) Pueden coexistir bajo el mismo identificador si son de clases distintas.
- d) Deben tener el mismo OID.

**44.** ¿Qué lenguaje de consulta se asocia a las especificaciones históricas ODMG?

- a) ODL.
- b) OQL.
- c) SPARQL.
- d) T-SQL.

**45.** ¿Qué mecanismo del SGBD permite rechazar importes incompatibles con una regla de la tabla aunque dos aplicaciones distintas escriban en ella?

- a) Una validación de formulario en la aplicación principal.
- b) Un índice no único sobre el importe.
- c) Un valor predeterminado para el importe.
- d) Una restricción de comprobación en la tabla.

**46.** Tras un borrado accidental, el cambio ya se ha propagado a todas las réplicas. ¿Qué recurso permite volver a una versión anterior recuperable?

- a) Una réplica asíncrona que ya aplicó el borrado.
- b) El aumento del número de réplicas activas.
- c) Una copia de seguridad capaz de restaurar un estado anterior al borrado.
- d) La promoción a primario de una réplica actualizada.

**47.** En GemStone/S 64 Bit 3.7, ¿qué proceso supervisa el repositorio de objetos?

- a) Gem.
- b) Stone.
- c) LGWR.
- d) DBW.

**48.** Al utilizar Hibernate como ORM en una aplicación, su función consiste en:

- a) Sustituir la JVM por un motor de grafos.
- b) Mapear objetos de la aplicación a estructuras de persistencia relacionales.
- c) Mantener copias físicas de la base de datos en varios servidores.
- d) Proporcionar al motor un modelo de almacenamiento de objetos en lugar de tablas.

**49.** ¿Qué modelo es especialmente apropiado para recuperar sesiones de usuario mediante un identificador conocido y caducidad?

- a) Clave-valor.
- b) Grafo de propiedades.
- c) Columnas anchas como requisito imprescindible.
- d) Jerárquico.

**50.** Se exige que el efecto de las transacciones confirmadas sea equivalente al de ejecutarlas en algún orden serial. Indique el nivel de aislamiento que ofrece esa garantía.

- a) Read Committed.
- b) Read Uncommitted.
- c) Repeatable Read.
- d) Serializable.

**51.** En PostgreSQL 17 se investiga una consulta que parece estar bloqueada. ¿Dónde conviene comprobar qué sesiones están activas y qué esperas tienen?

- a) En la definición de las claves primarias.
- b) En la configuración de retención de copias.
- c) En las estadísticas de distribución de los valores de una columna.
- d) En una vista de actividad del servidor, como pg_stat_activity.

**52.** Un SGBD orientado a objetos necesita guardar y recuperar instancias cuando se cierra y vuelve a iniciar la aplicación. ¿Qué componente cumple esa función?

- a) El gestor de identidad de objetos.
- b) El analizador de consultas.
- c) El gestor de bloqueos.
- d) El gestor de persistencia.

**53.** Las copias de seguridad del SGBD se completan sin errores. ¿Qué comprobación permite saber si los datos de una copia se pueden recuperar y quedan coherentes?

- a) Restaurar la copia en un entorno de prueba y verificar los datos restaurados.
- b) Comparar el tamaño de la copia con el espacio libre del servidor.
- c) Consultar si el primario y su réplica tienen la misma configuración.
- d) Comprobar si existe un checkpoint posterior a la última copia.

**54.** Añadir un índice sin modificar el esquema lógico ni las aplicaciones es un ejemplo de:

- a) Independencia física.
- b) Replicación síncrona.
- c) Independencia lógica.
- d) Integridad referencial.

**55.** ¿Qué caracteriza el modelo objeto-relacional?

- a) Almacena objetos mediante referencias directas después de sustituir las tablas.
- b) Amplía el modelo relacional mediante tipos complejos y otras características de objetos.
- c) Exige utilizar un ORM externo.
- d) Almacena pares clave-valor como unidad básica en sustitución de las tablas.

**56.** Respecto a lo que sucede en las réplicas bajo consistencia eventual, señale la afirmación correcta.

- a) Las réplicas deben converger en un plazo universal de un segundo.
- b) La replicación garantiza que cada lectura refleje la última escritura confirmada.
- c) Si cesan las modificaciones y se cumplen las condiciones de propagación, las réplicas convergen.
- d) No se permiten escrituras concurrentes.

**57.** ¿Qué propiedad NO es propia de una relación en el modelo relacional matemático?

- a) Las tuplas forman un conjunto.
- b) Las tuplas tienen un orden intrínseco definido por la clave primaria.
- c) Cada atributo se asocia a un dominio.
- d) El grado indica cuántos atributos tiene la relación.

**58.** T1 modifica una fila sin confirmar; T2 lee ese valor y T1 revierte. ¿Qué anomalía se produce?

- a) Lectura fantasma.
- b) Interbloqueo.
- c) Lectura sucia.
- d) Lectura no repetible.

**59.** ¿Qué formato de representación binaria de documentos utiliza MongoDB?

- a) RDF/XML.
- b) CSV.
- c) BSON.
- d) Parquet.

**60.** Según CAP, ante una partición de red, ¿qué garantías no pueden mantenerse simultáneamente para todas las solicitudes del modelo clásico?

- a) Atomicidad y durabilidad.
- b) Integridad referencial y autenticación.
- c) Linealizabilidad y disponibilidad.
- d) Partición horizontal y vertical.

**61.** Según las garantías mínimas del estándar SQL, ¿qué nivel evita lecturas sucias pero permite lecturas no repetibles y fantasmas?

- a) Read Uncommitted.
- b) Repeatable Read.
- c) Serializable.
- d) Read Committed.

**62.** ¿Qué técnica comprueba una versión del registro antes de confirmar una modificación para detectar cambios concurrentes?

- a) Bloqueo pesimista.
- b) Control optimista de concurrencia.
- c) Replicación asíncrona.
- d) Partición vertical.

**63.** ¿Qué afirmación NO describe una vista ordinaria de SQL?

- a) Almacena por separado las filas que obtiene y las incorpora mediante refresco.
- b) Ofrece una tabla virtual a partir de una consulta.
- c) Puede exponer solo una parte de las columnas de la tabla de origen.
- d) Puede reunir datos procedentes de varias tablas de origen.

**64.** La política de seguridad exige registrar qué cuenta modificó permisos y cuándo lo hizo. ¿Qué mecanismo del gestor cubre esa necesidad?

- a) Cifrado en reposo.
- b) Auditoría.
- c) Autenticación.
- d) Autorización.

**65.** ¿Qué componente mantiene páginas de datos en memoria para reducir accesos al almacenamiento?

- a) Gestor de privilegios.
- b) Catálogo de usuarios.
- c) Analizador sintáctico.
- d) Gestor de búferes.

**66.** En Cassandra, las mediciones de un equipo ya están agrupadas en una misma partición. ¿Qué elemento puede ordenar esas filas por la fecha de la medición?

- a) Una columna de agrupación.
- b) La estrategia de replicación del keyspace.
- c) Una copia adicional de la partición.
- d) El nivel de consistencia.

**67.** ¿Qué nivel de la arquitectura ANSI/SPARC define el esquema lógico global?

- a) Externo.
- b) De aplicación.
- c) Interno.
- d) Conceptual.

**68.** En PostgreSQL 17, ¿qué afirmación es correcta respecto a Repeatable Read?

- a) Tiene exactamente las mismas garantías que Serializable.
- b) Permite lecturas sucias.
- c) Evita también lecturas fantasma, pero puede permitir anomalías de serialización.
- d) Admite que una segunda lectura por el mismo predicado vea las nuevas filas que otra transacción acaba de confirmar.

**69.** Sobre la partición y la replicación en un SGBD distribuido, señale la afirmación INCORRECTA.

- a) La partición horizontal reparte filas entre fragmentos.
- b) La partición vertical separa grupos de columnas.
- c) La replicación exige que cada réplica guarde un subconjunto distinto.
- d) Un fragmento puede tener copias en varios nodos.

**70.** ¿Qué finalidad tiene la compactación en una estructura LSM?

- a) Convertir el esquema lógico en un grafo.
- b) Fusionar ficheros ordenados y descartar versiones obsoletas cuando proceda.
- c) Eliminar todos los índices del motor.
- d) Crear restricciones referenciales entre los ficheros persistentes.

**71.** ¿Qué forma tienen las afirmaciones básicas del modelo RDF?

- a) Tabla, fila y columna.
- b) Sujeto, predicado y objeto.
- c) Clase, método y OID.
- d) Clave, valor y TTL.

**72.** T1 lee una fila, T2 la modifica y confirma, y T1 vuelve a leerla obteniendo otro valor. ¿Qué anomalía describe el supuesto?

- a) Lectura fantasma por inserción.
- b) Lectura sucia.
- c) Actualización perdida.
- d) Lectura no repetible.

**73.** Tras reiniciar Redis 8.0 se reconstruye el estado de los datos reproduciendo las operaciones que quedaron registradas. ¿Qué mecanismo de persistencia registra esas operaciones?

- a) RDB.
- b) TTL.
- c) AOF.
- d) Redis Sentinel.

**74.** ¿Qué caracteriza a MVCC?

- a) Mantiene versiones de los datos para dar lecturas coherentes según el aislamiento.
- b) Mantiene un bloqueo de lectura global mientras cada escritor confirma sus cambios.
- c) Mantiene una sola versión que solo puede leerse si no hay ninguna escritura activa.
- d) Mantiene una copia de respaldo completa por cada transacción de escritura.

**75.** Un clúster de Cassandra reparte las mediciones de distintos equipos entre sus nodos. ¿Qué elemento de la tabla determina a qué partición va cada fila?

- a) La clave de partición.
- b) La primera columna de agrupación.
- c) El factor de replicación.
- d) El nombre del keyspace.

**76.** En una colección ordinaria de MongoDB no fragmentada se importan documentos con un campo `_id` explícito. ¿Qué operación NO puede completarse en esa colección?

- a) Insertar un documento con el mismo `_id` que otro ya presente.
- b) Insertar un documento con un `_id` que aún no está presente.
- c) Consultar un documento mediante su `_id`.
- d) Modificar un campo ordinario de un documento identificado por su `_id`.

**77.** Se repite una consulta por intervalo y aparece una fila nueva tras una inserción concurrente confirmada. La configuración ya protege frente a lecturas sucias y no repetibles. ¿Qué nivel mínimo del estándar SQL ofrece esas garantías y admite esa lectura fantasma?

- a) Read Committed.
- b) Read Uncommitted.
- c) Serializable.
- d) Repeatable Read.

**78.** ¿Qué tipo de índice representa mediante mapas de bits la pertenencia a valores o categorías?

- a) B+.
- b) Bitmap.
- c) LSM.
- d) Hash.

**79.** ¿Qué afirmación NO describe el funcionamiento de una vista materializada?

- a) Recalcula la consulta base en cada lectura de la vista.
- b) Puede mostrar datos anteriores a los de sus tablas base.
- c) Conserva el resultado de una consulta como estructura persistente.
- d) Puede incorporar cambios de las tablas base mediante un refresco.

**80.** Una vista conserva la interfaz de una aplicación después de modificar el esquema conceptual. ¿Qué objetivo se persigue?

- a) Independencia lógica.
- b) Partición horizontal.
- c) Durabilidad.
- d) Independencia física.

**81.** ¿Qué contrapartida puede tener exigir confirmación síncrona de una réplica antes de responder al cliente?

- a) Evita que el gestor tenga que registrar las escrituras.
- b) Impide que el líder procese nuevas transacciones.
- c) Reduce por sí sola el tiempo de respuesta de cada escritura.
- d) El tiempo de confirmación puede aumentar si la réplica o la red se ralentizan.

**82.** ¿Qué motor de almacenamiento utiliza MongoDB 8.0 de forma predeterminada para gestionar sus documentos e índices?

- a) InnoDB.
- b) WiredTiger.
- c) Aria.
- d) MVStore.

**83.** ¿Qué elementos permiten distinguir versiones de una celda en Apache HBase?

- a) Índices únicos SQL.
- b) Marcas temporales asociadas a sus valores.
- c) Puntuaciones de conjuntos ordenados.
- d) OID de objetos Java.

**84.** Después de que una consulta se ralentizara en SQL Server 2022, se quiere comparar su plan anterior con el actual y revisar las estadísticas de ejecución. ¿Qué funcionalidad conserva esa información?

- a) El catálogo de tablas del sistema.
- b) Query Store.
- c) El búfer de páginas de datos.
- d) El registro de transacciones.

**85.** ¿Qué lenguaje histórico de ODMG se utiliza para definir tipos y clases?

- a) ODL.
- b) OQL.
- c) CQL.
- d) Cypher.

**86.** En un clúster fragmentado de MongoDB 8.0, ¿qué componente recibe la consulta del cliente y decide a qué fragmentos enviarla?

- a) `mongos`.
- b) El servidor de configuración.
- c) El proceso `mongod` de un fragmento.
- d) WiredTiger.

**87.** Dos sesiones calculan un nuevo saldo a partir del mismo valor inicial. Ambas confirman y solo la segunda modificación queda reflejada. ¿Cómo se denomina esta anomalía?

- a) Lectura sucia.
- b) Lectura no repetible.
- c) Lectura fantasma.
- d) Actualización perdida.

**88.** En Redis se quiere almacenar la configuración de cada usuario bajo una sola clave y consultar sus campos individualmente por nombre. ¿Qué tipo de valor se ajusta al requisito?

- a) Hash.
- b) Lista.
- c) Conjunto.
- d) Conjunto ordenado.

**89.** Una aplicación necesita un SGBD documental cuya interfaz nativa de acceso a documentos JSON sea una API HTTP. ¿Cuál de los productos propuestos corresponde a ese modelo?

- a) Apache Cassandra.
- b) Redis.
- c) GemStone/S.
- d) Apache CouchDB.

**90.** En un conjunto fijo de N réplicas, una lectura exige R respuestas y una escritura exige W. ¿Qué condición asegura que ambos conjuntos de réplicas tengan al menos un miembro en común?

- a) R + W = N.
- b) R + W > N.
- c) R = W.
- d) 2 × W > N, con independencia de R.

**91.** ¿Qué finalidad tiene un checkpoint en la recuperación de un SGBD?

- a) Marcar todas las transacciones en curso como confirmadas antes de un fallo.
- b) Fijar un punto de referencia que reduzca el trabajo de recuperación.
- c) Eliminar el historial del registro y repetir todas las operaciones al reiniciar.
- d) Crear un volcado completo que sustituya a la última copia de seguridad.

**92.** En un despliegue con Redis Sentinel, una réplica se promociona para asumir el servicio tras un fallo del primario. ¿Qué operación ha coordinado Sentinel?

- a) Refresco de una vista materializada.
- b) Reparto horizontal de los datos.
- c) Conmutación por fallo.
- d) Recuperación a un punto en el tiempo.

**93.** En un motor que organiza el almacenamiento mediante un árbol LSM, ¿qué estructura recibe las escrituras en memoria antes de volcarlas a ficheros ordenados?

- a) La SSTable.
- b) El filtro de Bloom.
- c) La Memtable.
- d) El catálogo del motor.

**94.** ¿Qué secuencia de escritura es incompatible con Write-Ahead Logging (WAL)?

- a) Escribir una página modificada antes de asegurar la persistencia de su registro.
- b) Antes de vaciar el búfer de datos, persistir los registros de los cambios pendientes.
- c) Confirmar con los cambios en el registro persistente aunque las páginas sigan en el búfer.
- d) Escribir páginas en distinto orden al del registro si este ya es persistente.

**95.** ¿Qué propiedad ACID se refiere a preservar las restricciones de integridad mediante transacciones correctas?

- a) Atomicidad.
- b) Consistencia.
- c) Aislamiento.
- d) Durabilidad.

**96.** Considere una transacción que usa bloqueo en dos fases básico (2PL). Señale la regla que debe respetar al liberar y adquirir bloqueos.

- a) Después de liberar un bloqueo, la transacción no adquiere otros nuevos.
- b) Todos los bloqueos se adquieren después de confirmar.
- c) La transacción prepara y confirma los cambios en dos servidores.
- d) Toda lectura debe ejecutarse dos veces.

**97.** ¿Qué interfaz de acceso a bases de datos está específicamente asociada a Java?

- a) ODBC como interfaz específica de Java.
- b) ODL.
- c) CQL.
- d) JDBC.

**98.** ¿Cuál de los siguientes es un sistema gestor orientado a objetos?

- a) Redis.
- b) SQLite.
- c) HBase.
- d) ObjectDB.

**99.** ¿Qué colección del modelo de objetos no admite duplicados ni exige orden posicional?

- a) Set.
- b) List.
- c) Bag.
- d) Array.

**100.** En un filtro de Bloom estándar sin borrados ni errores de funcionamiento, ¿qué resultado NO puede ocurrir?

- a) Un positivo para un elemento que se había insertado.
- b) Un negativo para un elemento que no se había insertado.
- c) Un negativo para un elemento que se había insertado.
- d) Un positivo para un elemento que no se había insertado.

**101.** ¿Cuál de las siguientes opciones NO se corresponde con una de las 12 Reglas de Codd?

- a) Regla de la no subversión. Si el sistema ofrece una interfaz de acceso a bajo nivel, dicho acceso no se podrá usar para subvertir el sistema (por ejemplo para sortear restricciones de integridad o seguridad).
- b) Tratamiento sistemático de valores nulos. El sistema debe permitir que haya campos nulos. Se debe disponer de una representación de valores desconocidos y no aplicables diferente de los valores normales.
- c) Dependencia de la distribución. Que la base de datos se almacene o gestione de forma distribuida en varios servidores afecta al uso de la misma y a la programación de las aplicaciones de usuario.
- d) Catálogo dinámico en línea basado en el modelo relacional. El sistema debe soportar un catálogo en línea, el catálogo relacional, que da acceso a la estructura de la base de datos y que debe ser accesible a los usuarios autorizados.

**102.** Las bases de datos relacionales ofrecen propiedades ACID. Dicho acrónimo se refiere a:

- a) Atomicidad, Consistencia, Aislamiento y Durabilidad.
- b) Atomicidad, Coherencia, Integridad y Distribución.
- c) Disponibilidad, Coherencia, Intensidad y Durabilidad.
- d) Atomicidad, Consistencia, Aislamiento y Disponibilidad.

**103.** Entre las características obligatorias de un sistema gestor de bases de datos orientadas a objetos, NO se encuentra:

- a) Debe permitir construir objetos complejos.
- b) El conjunto de tipos de datos debe ser fijo, consiguiendo así mayor eficiencia en las búsquedas.
- c) Todos los objetos deben tener un identificador que sea independiente de los valores de sus atributos.
- d) El esquema de una BDOO incluye únicamente un conjunto de clases (o de tipos).

**104.** ¿Cuál de los siguientes es un Sistema de Gestión de Bases de Datos Orientadas a Objetos (SGDBOO)?

- a) Cézanne.
- b) Picasso.
- c) Matisse.
- d) Rembrandt.

**105.** ¿Qué es el lenguaje OQL en el contexto de las bases de datos orientadas a objetos?

- a) OQL no es un lenguaje en el contexto de las bases de datos orientadas a objetos.
- b) Un lenguaje de definición de datos.
- c) Un lenguaje de consulta de datos.
- d) Un lenguaje de manipulación de datos.

**106.** ¿Cuál de las siguientes bases de datos utiliza Cypher como lenguaje de consulta de información?

- a) MongoDB.
- b) CouchDB.
- c) Cassandra.
- d) Neo4j.

**107.** En el contexto de las bases de datos orientadas a objetos, ¿cuál de los siguientes NO es considerado un constructor de tipo de colección?

- a) Columna.
- b) Array.
- c) Bolsa.
- d) Lista.

**108.** En el contexto de las bases de datos orientadas a objetos, y en relación con el identificador de objeto único (OID), ¿cuál de las siguientes opciones es correcta?

- a) Es visible para el usuario externo.
- b) Puede depender de atributos del objeto.
- c) Está generado por el sistema.
- d) Está almacenado en el programa de aplicación que declara el objeto.

**109.** Indique cuál de las siguientes opciones se corresponde con tipos de bases de datos NoSQL:

- a) Sistemáticos y documentales.
- b) Clave-valor y sistemáticos.
- c) Documentales y clave-valor.
- d) Grafos y metodológicas.

**110.** De las siguientes afirmaciones sobre bases de datos relacionales, indique cuál de ellas es INCORRECTA:

- a) Se llama clave primaria o clave principal a un campo o a una combinación de campos que identifica de forma única a cada fila de una tabla.
- b) Un dominio es el conjunto válido de valores que puede tomar un atributo.
- c) Una superclave es cualquier conjunto de atributos que identifica unívocamente a cada tupla de una relación.
- d) Las bases de datos relacionales utilizan un método simple de clave-valor para almacenar datos.

**111.** Señale cuál de las siguientes es una base datos orientada a grafos:

- a) DynamoDB.
- b) CouchDB.
- c) JanusGraph.
- d) HBase.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 29 | B | 57 | B | 85 | A |
| 2 | D | 30 | C | 58 | C | 86 | A |
| 3 | A | 31 | A | 59 | C | 87 | D |
| 4 | B | 32 | D | 60 | C | 88 | A |
| 5 | D | 33 | B | 61 | D | 89 | D |
| 6 | A | 34 | D | 62 | B | 90 | B |
| 7 | A | 35 | C | 63 | A | 91 | B |
| 8 | A | 36 | D | 64 | B | 92 | C |
| 9 | B | 37 | D | 65 | D | 93 | C |
| 10 | B | 38 | C | 66 | A | 94 | A |
| 11 | B | 39 | B | 67 | D | 95 | B |
| 12 | C | 40 | C | 68 | C | 96 | A |
| 13 | C | 41 | A | 69 | C | 97 | D |
| 14 | D | 42 | D | 70 | B | 98 | D |
| 15 | D | 43 | A | 71 | B | 99 | A |
| 16 | B | 44 | B | 72 | D | 100 | C |
| 17 | C | 45 | D | 73 | C | 101 | C |
| 18 | D | 46 | C | 74 | A | 102 | A |
| 19 | A | 47 | B | 75 | A | 103 | B |
| 20 | B | 48 | B | 76 | A | 104 | C |
| 21 | C | 49 | A | 77 | D | 105 | C |
| 22 | B | 50 | D | 78 | B | 106 | D |
| 23 | C | 51 | D | 79 | A | 107 | A |
| 24 | D | 52 | D | 80 | A | 108 | C |
| 25 | A | 53 | A | 81 | D | 109 | C |
| 26 | B | 54 | A | 82 | B | 110 | D |
| 27 | A | 55 | B | 83 | B | 111 | C |
| 28 | A | 56 | C | 84 | B |  |  |
