# Anexo explicativo de tests · II.5. Sistemas de gestión de bases de datos

[Cuestionario y solucionario](../bloque-02-tema-05.md)

## Pregunta 1 · C

InnoDB admite transacciones, claves foráneas y bloqueos a nivel de fila. MyISAM trabaja con bloqueos de tabla y carece de soporte transaccional. [Bloque II, tema 5, § 3.4](../../bloque-02-tecnologia-basica/tema-05.md#34-motores-de-mysql-y-machine-learning-services-de-sql-server).

## Pregunta 2 · D

Los sistemas NoSQL abarcan distintos modelos y sus garantías dependen del gestor. MongoDB admite transacciones multidocumento en configuraciones compatibles. [Bloque II, tema 5, § 5.1](../../bloque-02-tecnologia-basica/tema-05.md#51-familias-de-modelos) y [§ 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 3 · A

Cargo y abono forman una unidad de trabajo. La atomicidad exige que la transferencia confirme ambos cambios o revierta ambos. [Bloque II, tema 5, § 6.1](../../bloque-02-tecnologia-basica/tema-05.md#61-transacciones-y-propiedades-acid).

## Pregunta 4 · B

El keyspace agrupa las tablas de Cassandra y determina su estrategia de replicación. [Bloque II, tema 5, § 5.4](../../bloque-02-tecnologia-basica/tema-05.md#54-columnas-anchas-cassandra-y-hbase).

## Pregunta 5 · D

SQL Server Machine Learning Services permite ejecutar scripts de R y Python junto a los datos que gestiona el servidor. [Bloque II, tema 5, § 3.4](../../bloque-02-tecnologia-basica/tema-05.md#34-motores-de-mysql-y-machine-learning-services-de-sql-server).

## Pregunta 6 · A

La búsqueda inicial desciende por las claves separadoras hasta la primera hoja. Los enlaces entre hojas permiten recorrer el intervalo desde ese punto. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 7 · A

Las hojas de un B+ mantienen las claves ordenadas y permiten recorrer consecutivamente las que están entre los dos extremos del intervalo. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 8 · A

El catálogo guarda metadatos sobre objetos como tablas y restricciones, además de estadísticas que puede consultar el optimizador. [Bloque II, tema 5, § 2.2](../../bloque-02-tecnologia-basica/tema-05.md#22-procesamiento-de-consultas-y-gestión-de-datos).

## Pregunta 9 · B

Una clave primaria exige valores no nulos en todos sus atributos y unicidad de la combinación completa. [Bloque II, tema 5, § 3.2](../../bloque-02-tecnologia-basica/tema-05.md#32-claves-e-integridad).

## Pregunta 10 · B

Cypher expresa patrones de nodos, relaciones y propiedades en Neo4j. [Bloque II, tema 5, § 5.5](../../bloque-02-tecnologia-basica/tema-05.md#55-grafos-neo4j-y-rdf).

## Pregunta 11 · B

La clave foránea con valor debe apuntar a una clave que exista en la relación referenciada. [Bloque II, tema 5, § 3.2](../../bloque-02-tecnologia-basica/tema-05.md#32-claves-e-integridad).

## Pregunta 12 · C

PostgreSQL 17 trata Read Uncommitted como Read Committed. Respecto de otras transacciones, una consulta ordinaria ve los datos confirmados cuando comienza esa sentencia. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 13 · C

TLS protege la confidencialidad de los datos durante el transporte. La configuración y la validación del certificado condicionan la protección del canal. [Bloque II, tema 5, § 9](../../bloque-02-tecnologia-basica/tema-05.md#9-seguridad-y-acceso).

## Pregunta 14 · D

En 2PC, el coordinador solicita primero que los participantes se preparen. Después comunica la decisión de confirmar o revertir la transacción distribuida. [Bloque II, tema 5, § 8.5](../../bloque-02-tecnologia-basica/tema-05.md#85-confirmación-distribuida-en-dos-fases).

## Pregunta 15 · D

MongoDB garantiza la atomicidad a nivel de un solo documento. Las garantías que abarcan varios documentos requieren otros mecanismos. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 16 · B

Cada fragmento conserva la estructura de la tabla y recibe un grupo de sus filas según el departamento. [Bloque II, tema 5, § 8.1](../../bloque-02-tecnologia-basica/tema-05.md#81-partición-replicación-y-escalabilidad).

## Pregunta 17 · C

El optimizador estima el coste de planes de ejecución, incluidas las opciones de acceso y de reunión. Los privilegios regulan las operaciones que un rol puede realizar sobre la base de datos. [Bloque II, tema 5, § 2.2](../../bloque-02-tecnologia-basica/tema-05.md#22-procesamiento-de-consultas-y-gestión-de-datos) y [§ 9](../../bloque-02-tecnologia-basica/tema-05.md#9-seguridad-y-acceso).

## Pregunta 18 · D

El motor actualiza el índice cuando una escritura afecta a su contenido. Mantenerlo implica coste aunque el optimizador descarte ese índice en las lecturas. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 19 · A

El pool mantiene conexiones reutilizables que la aplicación toma y devuelve. Así reduce el coste de negociar y abrir una conexión por petición. [Bloque II, tema 5, § 2.3](../../bloque-02-tecnologia-basica/tema-05.md#23-lenguajes-e-interfaces).

## Pregunta 20 · A

Transact-SQL es el dialecto de Microsoft SQL Server. Añade construcciones y extensiones al SQL común. [Bloque II, tema 5, § 1.3](../../bloque-02-tecnologia-basica/tema-05.md#13-tecnologías-por-modelo).

## Pregunta 21 · C

El conjunto de atributos identifica de forma unívoca y, por tanto, es superclave. Como se puede quitar B sin perder esa propiedad, el conjunto carece de minimalidad. [Bloque II, tema 5, § 3.2](../../bloque-02-tecnologia-basica/tema-05.md#32-claves-e-integridad).

## Pregunta 22 · B

Un índice hash localiza claves por su valor de dispersión. Su organización favorece la igualdad y carece del orden de claves que necesita un recorrido por intervalos. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 23 · C

Un Bag es una colección sin orden posicional que admite ocurrencias repetidas del mismo valor. [Bloque II, tema 5, § 4.2](../../bloque-02-tecnologia-basica/tema-05.md#42-componentes-y-lenguajes-de-objetos).

## Pregunta 24 · D

El análisis de la consulta comprueba su estructura y resuelve referencias a objetos del esquema. La selección del plan corresponde al optimizador. [Bloque II, tema 5, § 2.2](../../bloque-02-tecnologia-basica/tema-05.md#22-procesamiento-de-consultas-y-gestión-de-datos).

## Pregunta 25 · A

Redo vuelve a aplicar cambios ya registrados que aún deben reflejarse en las páginas de datos para recuperar el estado correspondiente. [Bloque II, tema 5, § 6.4](../../bloque-02-tecnologia-basica/tema-05.md#64-registro-y-recuperación).

## Pregunta 26 · B

Cada miembro de un conjunto ordenado de Redis lleva una puntuación. La puntuación determina el orden de recuperación de los miembros. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 27 · A

CQL es Cassandra Query Language, el lenguaje de consulta que expone Apache Cassandra. [Bloque II, tema 5, § 5.4](../../bloque-02-tecnologia-basica/tema-05.md#54-columnas-anchas-cassandra-y-hbase).

## Pregunta 28 · A

Una página sucia contiene cambios en memoria que todavía deben volcarse al almacenamiento. [Bloque II, tema 5, § 7.1](../../bloque-02-tecnologia-basica/tema-05.md#71-páginas-memoria-y-organización-física).

## Pregunta 29 · B

`PX 60` fija 60 milisegundos. Los otros tres comandos fijan 60 segundos, que equivalen a 60 000 milisegundos. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 30 · C

Al no encontrar coincidencias, `upsert: true` hace que MongoDB inserte un documento. La igualdad del filtro aporta `codigo: "A1"` y `$set` añade `estado: "activo"`. [MongoDB, updateOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateone/) · [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 31 · A

Un punto de retorno permite revertir parte de una transacción sin confirmar ni deshacer los cambios hechos antes de él. [Bloque II, tema 5, § 6.1](../../bloque-02-tecnologia-basica/tema-05.md#61-transacciones-y-propiedades-acid).

## Pregunta 32 · D

Un rol agrupa privilegios reutilizables. Los cambios en las concesiones del rol afectan a las cuentas que lo tienen, según las reglas del gestor. [Bloque II, tema 5, § 9](../../bloque-02-tecnologia-basica/tema-05.md#9-seguridad-y-acceso).

## Pregunta 33 · B

La durabilidad preserva los efectos de una transacción confirmada ante los fallos cubiertos por el sistema. [Bloque II, tema 5, § 6.1](../../bloque-02-tecnologia-basica/tema-05.md#61-transacciones-y-propiedades-acid).

## Pregunta 34 · D

La cardinalidad cuenta las tuplas y el grado cuenta los atributos. La relación descrita tiene cardinalidad 120 y grado 7. [Bloque II, tema 5, § 3.1](../../bloque-02-tecnologia-basica/tema-05.md#31-modelo-relacional).

## Pregunta 35 · C

La replicación mantiene copias de los mismos datos en varios nodos. La partición reparte filas o atributos en fragmentos distintos. [Bloque II, tema 5, § 8.1](../../bloque-02-tecnologia-basica/tema-05.md#81-partición-replicación-y-escalabilidad).

## Pregunta 36 · D

Las referencias permiten que varios documentos remitan a un único documento común. Incrustar copias puede facilitar la lectura conjunta, pero obliga a mantener todas las copias al cambiar el dato. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 37 · D

El comando `HGET` recibe la clave del hash y el nombre del campo, y recupera su valor. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 38 · C

SQLite integra el motor en el proceso de la aplicación. La aplicación accede a la base sin instalar un servidor separado. [Bloque II, tema 5, § 1.2](../../bloque-02-tecnologia-basica/tema-05.md#12-modelos-y-despliegue).

## Pregunta 39 · B

En replicación asíncrona, el primario puede confirmar al cliente mientras las réplicas todavía tienen cambios pendientes. Una réplica promocionada tras un fallo puede carecer de esos cambios. [Bloque II, tema 5, § 8.2](../../bloque-02-tecnologia-basica/tema-05.md#82-topologías-y-confirmación-de-las-réplicas).

## Pregunta 40 · C

Dos transacciones pueden conservar bloqueos compartidos sobre el mismo recurso. El bloqueo exclusivo requiere que no haya bloqueos incompatibles de otras transacciones. [Bloque II, tema 5, § 6.3](../../bloque-02-tecnologia-basica/tema-05.md#63-bloqueos-versiones-y-control-de-conflictos).

## Pregunta 41 · A

Un índice invertido mantiene para cada término la lista de documentos o registros en los que aparece. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 42 · D

Cada transacción espera un recurso retenido por la otra y ninguna puede continuar. Ese ciclo de espera es un interbloqueo. [Bloque II, tema 5, § 6.3](../../bloque-02-tecnologia-basica/tema-05.md#63-bloqueos-versiones-y-control-de-conflictos).

## Pregunta 43 · A

El identificador de objeto distingue la identidad persistente de los valores de sus atributos. Por eso dos objetos con el mismo estado pueden tener OID distintos. [Bloque II, tema 5, § 4.1](../../bloque-02-tecnologia-basica/tema-05.md#41-bases-de-datos-orientadas-a-objetos).

## Pregunta 44 · B

OQL, Object Query Language, es el lenguaje histórico de consulta del modelo ODMG. [Bloque II, tema 5, § 4.2](../../bloque-02-tecnologia-basica/tema-05.md#42-componentes-y-lenguajes-de-objetos).

## Pregunta 45 · D

La restricción de comprobación se evalúa en el SGBD con independencia de la aplicación que escribe. El índice y el valor predeterminado cumplen otras funciones. [Bloque II, tema 5, § 3.2](../../bloque-02-tecnologia-basica/tema-05.md#32-claves-e-integridad).

## Pregunta 46 · A

En un filtro de MongoDB, la ruta con puntos `"departamento.id"` identifica el campo `id` del documento anidado `departamento`. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 47 · B

El OID representa la identidad persistente que asigna el gestor y permanece independiente del contenido de los atributos. [Bloque II, tema 5, § 4.1](../../bloque-02-tecnologia-basica/tema-05.md#41-bases-de-datos-orientadas-a-objetos).

## Pregunta 48 · B

Hibernate asocia clases y objetos con tablas y filas y traduce operaciones de persistencia a operaciones sobre la base relacional. [Bloque II, tema 5, § 4.3](../../bloque-02-tecnologia-basica/tema-05.md#43-modelo-objeto-relacional-y-orm).

## Pregunta 49 · A

Un almacén clave-valor recupera la sesión directamente por su identificador. Un tiempo de vida permite caducar ese valor. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 50 · D

Serializable exige que el efecto de las transacciones confirmadas sea compatible con algún orden de ejecución en serie. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 51 · A

El método `updateOne()` actualiza como máximo un documento que satisfaga el filtro. Para actualizar todos los que coincidan se usa `updateMany()`. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 52 · D

El gestor de persistencia se encarga de conservar los objetos entre ejecuciones y recuperarlos cuando la aplicación los necesita. [Bloque II, tema 5, § 4.2](../../bloque-02-tecnologia-basica/tema-05.md#42-componentes-y-lenguajes-de-objetos).

## Pregunta 53 · A

Incrustar los datos permite recuperarlos con el documento principal y modificar sus campos en una escritura atómica. Las copias del mismo dato en otros documentos requieren actualizaciones propias. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 54 · A

El índice pertenece a la organización interna. El esquema lógico y las interfaces de los usuarios pueden conservarse tras añadirlo. [Bloque II, tema 5, § 2.1](../../bloque-02-tecnologia-basica/tema-05.md#21-arquitectura-de-tres-niveles).

## Pregunta 55 · B

Un gestor objeto-relacional conserva el modelo de tablas y añade, por ejemplo, tipos definidos por el usuario o tipos estructurados. [Bloque II, tema 5, § 4.3](../../bloque-02-tecnologia-basica/tema-05.md#43-modelo-objeto-relacional-y-orm).

## Pregunta 56 · C

Con las escrituras detenidas y posibilidad de propagar los cambios pendientes, las réplicas terminan por converger. [Bloque II, tema 5, § 8.4](../../bloque-02-tecnologia-basica/tema-05.md#84-consistencia-eventual-base-y-cuórum).

## Pregunta 57 · B

Una relación es un conjunto de tuplas sin orden intrínseco. La clave primaria aporta identificación, mientras que el dominio delimita los valores de un atributo y el grado cuenta los atributos. [Bloque II, tema 5, § 3.1](../../bloque-02-tecnologia-basica/tema-05.md#31-modelo-relacional) y [§ 3.2](../../bloque-02-tecnologia-basica/tema-05.md#32-claves-e-integridad).

## Pregunta 58 · C

T2 leyó un cambio que T1 aún no había confirmado. El valor observado puede desaparecer cuando T1 revierte, como ocurre en este caso. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 59 · C

BSON es la representación binaria de documentos que usa MongoDB. Incluye tipos adicionales a los de JSON. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 60 · C

Durante la partición, una réplica aislada no puede garantizar a la vez la visión linealizable de todos los cambios y la disponibilidad para todas las solicitudes. [Bloque II, tema 5, § 8.3](../../bloque-02-tecnologia-basica/tema-05.md#83-consistencia-distribuida-y-teorema-cap).

## Pregunta 61 · D

En la clasificación del estándar, Read Committed descarta lecturas sucias. Entre sentencias puede aparecer una modificación de una fila o un nuevo resultado que cumpla el predicado. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 62 · B

El control optimista comprueba que la versión original del registro sigue vigente antes de aceptar la modificación. [Bloque II, tema 5, § 6.3](../../bloque-02-tecnologia-basica/tema-05.md#63-bloqueos-versiones-y-control-de-conflictos).

## Pregunta 63 · A

La vista ordinaria define una tabla virtual a partir de una consulta. La vista materializada almacena el resultado y necesita un mecanismo de refresco. [Bloque II, tema 5, § 3.3](../../bloque-02-tecnologia-basica/tema-05.md#33-tablas-y-vistas).

## Pregunta 64 · A

La proyección incluye `nombre` con valor 1 y excluye explícitamente `_id` con valor 0. De otro modo, el identificador se devolvería también en una proyección inclusiva. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 65 · D

El gestor de búferes conserva páginas en memoria y evita solicitar al almacenamiento cada página que el motor reutiliza. [Bloque II, tema 5, § 2.2](../../bloque-02-tecnologia-basica/tema-05.md#22-procesamiento-de-consultas-y-gestión-de-datos).

## Pregunta 66 · A

En esa declaración, `instante` es la columna de agrupación. Determina el orden de las filas dentro de cada partición. [Bloque II, tema 5, § 5.4](../../bloque-02-tecnologia-basica/tema-05.md#54-columnas-anchas-cassandra-y-hbase).

## Pregunta 67 · D

El esquema conceptual describe globalmente la estructura lógica de la base. Se sitúa entre los esquemas externos y la organización interna. [Bloque II, tema 5, § 2.1](../../bloque-02-tecnologia-basica/tema-05.md#21-arquitectura-de-tres-niveles).

## Pregunta 68 · C

En PostgreSQL 17, Repeatable Read mantiene la vista de los datos de la transacción e impide lecturas fantasma. Todavía pueden producirse anomalías de serialización. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 69 · C

La partición divide filas o columnas entre fragmentos. La replicación conserva copias del mismo conjunto de datos o fragmento en distintos nodos. [Bloque II, tema 5, § 8.1](../../bloque-02-tecnologia-basica/tema-05.md#81-partición-replicación-y-escalabilidad).

## Pregunta 70 · B

La compactación de un árbol LSM combina SSTables ordenadas y puede eliminar versiones que ya no se necesitan. [Bloque II, tema 5, § 7.3](../../bloque-02-tecnologia-basica/tema-05.md#73-árboles-lsm-y-filtro-de-bloom).

## Pregunta 71 · B

Una afirmación RDF se representa como una tripleta de sujeto, predicado y objeto. El predicado expresa la relación entre el sujeto y el objeto. [Bloque II, tema 5, § 5.5](../../bloque-02-tecnologia-basica/tema-05.md#55-grafos-neo4j-y-rdf).

## Pregunta 72 · D

T1 lee dos veces la misma fila y obtiene valores distintos por una actualización confirmada entre lecturas. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 73 · C

AOF registra operaciones que Redis puede reproducir al cargar los datos. RDB guarda instantáneas y TTL y LRU están relacionados con caducidad y expulsión. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 74 · A

MVCC mantiene versiones para que cada operación pueda leer las que correspondan a su instantánea y a su nivel de aislamiento. [Bloque II, tema 5, § 6.3](../../bloque-02-tecnologia-basica/tema-05.md#63-bloqueos-versiones-y-control-de-conflictos).

## Pregunta 75 · A

Los paréntesis internos encierran la clave de partición compuesta `(centro, equipo)`. Cassandra usa ambos valores para identificar la partición. [Bloque II, tema 5, § 5.4](../../bloque-02-tecnologia-basica/tema-05.md#54-columnas-anchas-cassandra-y-hbase).

## Pregunta 76 · A

En una colección ordinaria no fragmentada, el campo `_id` identifica un documento de forma única. Una segunda inserción con el mismo valor vulnera esa unicidad. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 77 · D

Según las garantías mínimas del estándar, Repeatable Read evita lecturas sucias y no repetibles. La aparición de una fila nueva al repetir un intervalo sigue siendo posible en esa clasificación. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 78 · B

Un índice bitmap usa mapas de bits para expresar qué filas pertenecen a los valores o categorías indexados. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 79 · A

Una vista materializada conserva filas calculadas, que pueden quedar desactualizadas hasta que se refresquen. La lectura puede reutilizar esos resultados persistidos. [Bloque II, tema 5, § 3.3](../../bloque-02-tecnologia-basica/tema-05.md#33-tablas-y-vistas).

## Pregunta 80 · A

La independencia lógica permite modificar el esquema conceptual y conservar las interfaces externas, por ejemplo mediante una vista estable. [Bloque II, tema 5, § 2.1](../../bloque-02-tecnologia-basica/tema-05.md#21-arquitectura-de-tres-niveles).

## Pregunta 81 · A

Para garantizar que los conjuntos de lectura y escritura compartan alguna réplica se exige `R + W > N`. Con `W = 3` y `N = 5`, el mínimo es `R = 3`. [Bloque II, tema 5, § 8.4](../../bloque-02-tecnologia-basica/tema-05.md#84-consistencia-eventual-base-y-cuórum).

## Pregunta 82 · B

El modelo de objetos usa referencias, identidad y herencia, mientras que el relacional organiza valores en filas y claves. El ORM traduce entre esas representaciones. [Bloque II, tema 5, § 4.3](../../bloque-02-tecnologia-basica/tema-05.md#43-modelo-objeto-relacional-y-orm).

## Pregunta 83 · B

Las versiones de una celda HBase comparten su identificador de fila, familia y calificador. La marca temporal distingue la versión concreta. [Bloque II, tema 5, § 5.4](../../bloque-02-tecnologia-basica/tema-05.md#54-columnas-anchas-cassandra-y-hbase).

## Pregunta 84 · B

La selectividad es la fracción de filas que cumplen la condición. Aquí `50 / 10000 = 0,005`, que equivale al 0,5 %. [Bloque II, tema 5, § 7.2](../../bloque-02-tecnologia-basica/tema-05.md#72-tipos-de-índices).

## Pregunta 85 · A

ODL, Object Definition Language, define los tipos, clases y relaciones del modelo de objetos de ODMG. [Bloque II, tema 5, § 4.2](../../bloque-02-tecnologia-basica/tema-05.md#42-componentes-y-lenguajes-de-objetos).

## Pregunta 86 · A

El conjunto de filas que cumple la consulta cambia por una inserción concurrente confirmada. La nueva fila constituye una lectura fantasma. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 87 · D

Ambas transacciones calcularon sobre 200. La escritura de 150 sustituye a la de 170 sin incorporar su reducción de 30, que se pierde. [Bloque II, tema 5, § 6.2](../../bloque-02-tecnologia-basica/tema-05.md#62-anomalías-y-niveles-de-aislamiento).

## Pregunta 88 · A

Redis numera la lista desde cero y `LRANGE` incluye el índice final. Los índices 0 y 1 devuelven `a` y `b`. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 89 · D

Apache CouchDB es un gestor documental que almacena documentos JSON y proporciona una interfaz HTTP. Cassandra, Redis y GemStone/S siguen modelos distintos. [Bloque II, tema 5, § 1.3](../../bloque-02-tecnologia-basica/tema-05.md#13-tecnologías-por-modelo).

## Pregunta 90 · B

Si las escrituras se confirman en tres réplicas y se leen las otras dos, ambos conjuntos son disjuntos. Su suma iguala el total disponible y el solapamiento queda sin garantizar. [Bloque II, tema 5, § 8.4](../../bloque-02-tecnologia-basica/tema-05.md#84-consistencia-eventual-base-y-cuórum).

## Pregunta 91 · B

Un checkpoint establece una referencia de recuperación que permite acotar qué parte del registro debe tratarse después de un fallo. [Bloque II, tema 5, § 6.4](../../bloque-02-tecnologia-basica/tema-05.md#64-registro-y-recuperación).

## Pregunta 92 · C

El comando `ZADD` asigna una puntuación a un miembro nuevo o actualiza la puntuación del que ya existe en el conjunto ordenado. [Bloque II, tema 5, § 5.2](../../bloque-02-tecnologia-basica/tema-05.md#52-clave-valor-y-redis).

## Pregunta 93 · C

Una Memtable agrupa en memoria las escrituras antes de su volcado. Las SSTables son los ficheros ordenados que resultan de ese proceso. [Bloque II, tema 5, § 7.3](../../bloque-02-tecnologia-basica/tema-05.md#73-árboles-lsm-y-filtro-de-bloom).

## Pregunta 94 · A

El registro del cambio debe quedar persistente antes de que se escriba la página de datos modificada. El orden permite reconstruir los cambios a partir del registro si se produce un fallo. [Bloque II, tema 5, § 6.4](../../bloque-02-tecnologia-basica/tema-05.md#64-registro-y-recuperación).

## Pregunta 95 · B

La consistencia exige que una transacción correcta preserve las restricciones que definen un estado válido de la base. [Bloque II, tema 5, § 6.1](../../bloque-02-tecnologia-basica/tema-05.md#61-transacciones-y-propiedades-acid).

## Pregunta 96 · A

En el 2PL básico, durante la primera fase se obtienen bloqueos. Liberar el primero inicia la fase decreciente, en la que solo pueden liberarse más. [Bloque II, tema 5, § 6.3](../../bloque-02-tecnologia-basica/tema-05.md#63-bloqueos-versiones-y-control-de-conflictos).

## Pregunta 97 · D

JDBC es la interfaz de Java para conectarse a un SGBD mediante controladores y ejecutar operaciones sobre él. [Bloque II, tema 5, § 2.3](../../bloque-02-tecnologia-basica/tema-05.md#23-lenguajes-e-interfaces).

## Pregunta 98 · D

ObjectDB conserva objetos Java como unidades persistentes y ofrece acceso mediante JPA. [Bloque II, tema 5, § 1.3](../../bloque-02-tecnologia-basica/tema-05.md#13-tecnologías-por-modelo).

## Pregunta 99 · A

Set representa una colección sin duplicados y sin orden posicional en el modelo clásico de objetos. [Bloque II, tema 5, § 4.2](../../bloque-02-tecnologia-basica/tema-05.md#42-componentes-y-lenguajes-de-objetos).

## Pregunta 100 · C

La inserción activa las posiciones que se consultarán al comprobar ese elemento. En el filtro estándar sin borrados, esas posiciones permanecen activas. Un elemento ausente sí puede compartirlas con elementos insertados y producir un falso positivo. [Bloque II, tema 5, § 7.3](../../bloque-02-tecnologia-basica/tema-05.md#73-árboles-lsm-y-filtro-de-bloom).
