# Test II.5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** Se necesita un motor de MySQL que admita transacciones ACID y bloqueo a nivel de fila. Seleccione el adecuado.

- a) MEMORY como motor transaccional.
- b) MyISAM.
- c) InnoDB.
- d) CSV.

**2.** Señale la afirmación INCORRECTA respecto a los sistemas NoSQL:

- a) Pueden ofrecer validación de esquema.
- b) Pueden admitir distribución horizontal.
- c) Existen modelos clave-valor, documentales y de grafos.
- d) Ningún sistema NoSQL admite transacciones ACID.

**3.** En una transferencia bancaria se confirma el cargo pero no el abono debido a un fallo. ¿Qué propiedad ACID se incumple principalmente?

- a) Atomicidad.
- b) Aislamiento.
- c) Independencia lógica.
- d) Durabilidad.

**4.** En Cassandra, indique el nombre de la estructura que contiene tablas y en la que se configura su replicación.

- a) OID.
- b) Keyspace.
- c) Namespace XML.
- d) Collection.

**5.** En SQL Server Machine Learning Services, ¿qué lenguajes se emplean para ejecutar scripts de análisis y aprendizaje automático junto a los datos?

- a) CQL y Cypher.
- b) HTML y CSS.
- c) RDF y SPARQL.
- d) R y Python.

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

**20.** ¿Cuál de los siguientes es el dialecto SQL característico de Microsoft SQL Server?

- a) Transact-SQL.
- b) Cypher.
- c) OQL.
- d) CQL.

**21.** Si {A,B} identifica de forma única cada fila y A también lo hace por sí solo, ¿qué puede afirmarse de {A,B}?

- a) Es clave candidata por contener dos atributos.
- b) No es superclave.
- c) Es superclave, pero no clave candidata.
- d) Es una clave foránea por el hecho de identificar de forma única cada fila.

**22.** Se necesita un índice orientado a búsquedas por igualdad que no conserve un orden útil para recorrer intervalos. Seleccione el tipo correspondiente.

- a) Índice espacial.
- b) Hash.
- c) Árbol B+.
- d) Índice bitmap.

**23.** ¿Qué constructor clásico del modelo ODMG admite duplicados sin exigir orden?

- a) Set.
- b) Array.
- c) Bag.
- d) List como colección no ordenada.

**24.** Un SGBD revisa si la tabla y las columnas citadas en una consulta existen antes de elegir el plan de ejecución. ¿Qué componente realiza esa comprobación?

- a) El optimizador de consultas.
- b) El motor de ejecución.
- c) El gestor de búferes.
- d) El analizador de consultas.

**25.** Tras un fallo se reaplican cambios registrados para reconstruir el estado confirmado. ¿Cómo se denomina esa operación de recuperación?

- a) Redo.
- b) Vacuum como operación de reaplicación del registro.
- c) Sharding.
- d) Undo.

**26.** En Redis se quiere recuperar una clasificación en la que cada miembro tenga una puntuación y pueda consultarse en ese orden. Seleccione la estructura adecuada.

- a) Hash sin orden de puntuación.
- b) Sorted set.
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

**29.** En Redis, ¿qué comando guarda la cadena con un tiempo de vida de 60 milisegundos?

- a) `SET sesion:1 activa PX 60000`.
- b) `SET sesion:1 activa PX 60`.
- c) `SETEX sesion:1 60 activa`.
- d) `SET sesion:1 activa EX 60`.

**30.** En una colección ordinaria de MongoDB se ejecuta `updateOne({ codigo: "A1" }, { $set: { estado: "activo" } }, { upsert: true })`. Ningún documento cumple el filtro y la operación finaliza sin errores. ¿Qué resultado se obtiene?

- a) La colección queda como estaba.
- b) Se inserta un documento con `codigo: "A1"` y sin campo `estado`.
- c) Se inserta un documento con `codigo: "A1"` y `estado: "activo"`.
- d) Se inserta un documento con `estado: "activo"` y sin campo `codigo`.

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

**37.** ¿Qué comando Redis recupera el valor de un campo de un hash?

- a) `GET`.
- b) `SADD`.
- c) `ZRANGE`.
- d) `HGET`.

**38.** Una aplicación necesita integrar un gestor relacional sin poner en marcha un servidor de bases de datos independiente. Entre las siguientes, seleccione la opción adecuada.

- a) Oracle Database en su arquitectura ordinaria.
- b) PostgreSQL en su arquitectura ordinaria.
- c) SQLite.
- d) Microsoft SQL Server en su arquitectura ordinaria.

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

**46.** En una colección MongoDB, `departamento` es un documento anidado y `departamento.id` es un valor numérico escalar. ¿Qué filtro selecciona los documentos cuyo identificador de departamento es 10?

- a) `{ "departamento.id": 10 }`.
- b) `{ id: "departamento.10" }`.
- c) `{ departamento: 10 }`.
- d) `{ "departamento.id": { $ne: 10 } }`.

**47.** ¿Qué distingue al OID de una base de datos orientada a objetos?

- a) Se obtiene a partir de la dirección de memoria física del objeto.
- b) Lo genera el gestor con independencia de los valores de los atributos.
- c) Equivale al conjunto completo de atributos del objeto.
- d) Cambia cada vez que se modifica un atributo.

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

**51.** ¿Qué método de mongosh modifica como máximo un documento que satisfaga el filtro?

- a) `updateOne()`.
- b) `find()`.
- c) `insertOne()`.
- d) `deleteMany()`.

**52.** Un SGBD orientado a objetos necesita guardar y recuperar instancias cuando se cierra y vuelve a iniciar la aplicación. ¿Qué componente cumple esa función?

- a) El gestor de identidad de objetos.
- b) El analizador de consultas.
- c) El gestor de bloqueos.
- d) El gestor de persistencia.

**53.** Una aplicación MongoDB incrusta los datos de contacto en los documentos de sus usuarios. ¿Qué efecto NO se obtiene por el mero hecho de incrustar esos datos?

- a) Propagar una modificación a las copias guardadas en otros documentos.
- b) Leer los datos de contacto y del usuario en la misma operación.
- c) Modificar varios campos de contacto del mismo documento de forma atómica.
- d) Representar datos de contacto con campos y documentos anidados.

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

**64.** ¿Qué proyección MongoDB devuelve únicamente el campo nombre y excluye explícitamente `_id`?

- a) `{ _id: 0, nombre: 1 }`.
- b) `{ nombre: 1 }`.
- c) `{ _id: 0, nombre: 0 }`.
- d) `{ _id: 1, nombre: 0 }`.

**65.** ¿Qué componente mantiene páginas de datos en memoria para reducir accesos al almacenamiento?

- a) Gestor de privilegios.
- b) Catálogo de usuarios.
- c) Analizador sintáctico.
- d) Gestor de búferes.

**66.** En Cassandra, con `PRIMARY KEY ((centro, equipo), instante)`, ¿qué columna determina el orden de agrupación de filas dentro de la partición?

- a) `instante`.
- b) `equipo`.
- c) `Todas por igual`.
- d) `centro`.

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

**73.** Una instancia Redis debe restaurar los datos reproduciendo operaciones de escritura registradas desde su inicio o desde la reescritura del archivo. ¿Qué mecanismo de persistencia utiliza?

- a) RDB.
- b) TTL.
- c) AOF.
- d) LRU.

**74.** ¿Qué caracteriza a MVCC?

- a) Mantiene versiones de los datos para dar lecturas coherentes según el aislamiento.
- b) Mantiene un bloqueo de lectura global mientras cada escritor confirma sus cambios.
- c) Mantiene una sola versión que solo puede leerse si no hay ninguna escritura activa.
- d) Mantiene una copia de respaldo completa por cada transacción de escritura.

**75.** En Cassandra, con `PRIMARY KEY ((centro, equipo), instante)`, ¿cuál es la clave de partición?

- a) El par centro y equipo.
- b) El conjunto de los tres atributos.
- c) instante.
- d) centro.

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

**81.** Con N=5 réplicas fijas y W=3, ¿cuál es el mínimo R que garantiza solapamiento entre conjuntos de lectura y escritura?

- a) 3.
- b) 5.
- c) 1.
- d) 2.

**82.** ¿Qué se entiende por desajuste objeto-relacional (impedance mismatch)?

- a) La falta de sincronización de relojes entre réplicas.
- b) Las diferencias de representación entre los modelos de objetos y relacional.
- c) La diferencia entre la velocidad del procesador y la RAM.
- d) La incompatibilidad de dos claves foráneas idénticas.

**83.** ¿Qué elementos permiten distinguir versiones de una celda en Apache HBase?

- a) Índices únicos SQL.
- b) Marcas temporales asociadas a sus valores.
- c) Puntuaciones de conjuntos ordenados.
- d) OID de objetos Java.

**84.** Una tabla contiene 10 000 filas y una condición selecciona 50. ¿Qué proporción de filas satisface la condición?

- a) 5 %.
- b) 0,5 %.
- c) 0,05 %.
- d) 50 %.

**85.** ¿Qué lenguaje histórico de ODMG se utiliza para definir tipos y clases?

- a) ODL.
- b) OQL.
- c) CQL.
- d) Cypher.

**86.** T1 ejecuta dos veces la misma consulta por intervalo y la segunda obtiene una fila adicional insertada y confirmada por T2. ¿Qué anomalía se observa?

- a) Lectura fantasma.
- b) Lectura no repetible de una misma fila.
- c) Lectura sucia.
- d) Interbloqueo.

**87.** Dos transacciones leen un saldo de 200 y calculan por separado saldos de 170 y 150. Sin protección contra actualizaciones perdidas, ambas escriben y confirman sus valores en ese orden. ¿Qué saldo queda y qué anomalía se produce?

- a) 120; lectura sucia.
- b) 170; lectura fantasma.
- c) 200; interbloqueo.
- d) 150; actualización perdida.

**88.** En Redis, la lista `lista` contiene `a`, `b` y `c`, en ese orden. Indique los elementos devueltos por `LRANGE lista 0 1`.

- a) `a` y `b`.
- b) `b` y `c`.
- c) `a`, `b` y `c`.
- d) `a`.

**89.** Una aplicación necesita un SGBD documental que almacene documentos JSON y exponga una API HTTP para operar sobre ellos. ¿Cuál de los productos propuestos corresponde a ese modelo?

- a) Apache Cassandra.
- b) Redis.
- c) GemStone/S.
- d) Apache CouchDB.

**90.** Con cinco réplicas fijas se exige confirmación de tres para cada escritura y de una para cada lectura. ¿Qué solapamiento queda garantizado por esos tamaños?

- a) Lectura y escritura comparten réplica; dos escrituras pueden ser disjuntas.
- b) Dos escrituras comparten réplica; lectura y escritura pueden ser disjuntas.
- c) Tanto dos escrituras como una lectura y una escritura comparten réplica.
- d) Los conjuntos de confirmación pueden ser disjuntos en ambos casos.

**91.** ¿Qué finalidad tiene un checkpoint en la recuperación de un SGBD?

- a) Marcar todas las transacciones en curso como confirmadas antes de un fallo.
- b) Fijar un punto de referencia que reduzca el trabajo de recuperación.
- c) Eliminar el historial del registro y repetir todas las operaciones al reiniciar.
- d) Crear un volcado completo que sustituya a la última copia de seguridad.

**92.** ¿Qué comando Redis añade o actualiza un miembro de un conjunto ordenado con una puntuación?

- a) `LPUSH`.
- b) `SADD`.
- c) `ZADD`.
- d) `HSET`.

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

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 26 | B | 51 | A | 76 | A |
| 2 | D | 27 | A | 52 | D | 77 | D |
| 3 | A | 28 | A | 53 | A | 78 | B |
| 4 | B | 29 | B | 54 | A | 79 | A |
| 5 | D | 30 | C | 55 | B | 80 | A |
| 6 | A | 31 | A | 56 | C | 81 | A |
| 7 | A | 32 | D | 57 | B | 82 | B |
| 8 | A | 33 | B | 58 | C | 83 | B |
| 9 | B | 34 | D | 59 | C | 84 | B |
| 10 | B | 35 | C | 60 | C | 85 | A |
| 11 | B | 36 | D | 61 | D | 86 | A |
| 12 | C | 37 | D | 62 | B | 87 | D |
| 13 | C | 38 | C | 63 | A | 88 | A |
| 14 | D | 39 | B | 64 | A | 89 | D |
| 15 | D | 40 | C | 65 | D | 90 | B |
| 16 | B | 41 | A | 66 | A | 91 | B |
| 17 | C | 42 | D | 67 | D | 92 | C |
| 18 | D | 43 | A | 68 | C | 93 | C |
| 19 | A | 44 | B | 69 | C | 94 | A |
| 20 | A | 45 | D | 70 | B | 95 | B |
| 21 | C | 46 | A | 71 | B | 96 | A |
| 22 | B | 47 | B | 72 | D | 97 | D |
| 23 | C | 48 | B | 73 | C | 98 | D |
| 24 | D | 49 | A | 74 | A | 99 | A |
| 25 | A | 50 | D | 75 | A | 100 | C |
