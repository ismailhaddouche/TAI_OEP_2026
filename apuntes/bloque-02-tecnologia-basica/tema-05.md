# Tema 5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes.

**Bloque II. Tecnología básica**

## 1. Bases de datos y sistemas de gestión

### 1.1. Concepto y componentes

Una <u>base de datos</u> reúne datos relacionados y los organiza para un fin, como gestionar expedientes. El <u>sistema de gestión de bases de datos</u> (SGBD, Database Management System o DBMS) es el software que permite definirlos, almacenarlos, consultarlos y modificarlos.

| Concepto | Qué representa |
| --- | --- |
| Esquema | Describe las estructuras, tipos, relaciones y restricciones. |
| Instancia de datos | Contenido de la base en un momento determinado. |
| Metadatos | Información que describe los datos, como el tipo de una columna. |
| Aplicación | Usa el SGBD para ofrecer funciones como registrar o consultar expedientes. |

El SGBD permite que varias aplicaciones compartan los datos. Mantiene su persistencia entre ejecuciones, comprueba las restricciones de integridad, coordina el acceso simultáneo, controla los permisos y facilita la recuperación tras fallos.

### 1.2. Modelos y despliegue

El **modelo** determina cómo se representan los datos. El relacional usa tablas, el orientado a objetos conserva objetos persistentes y NoSQL reúne varios modelos, como el documental y el de grafos. Los modelos jerárquico (IBM IMS) y en red (CODASYL) son antecedentes históricos. El primero organiza los registros en árboles. El segundo admite varios enlaces navegables por registro.

| Criterio de despliegue | Modalidades |
| --- | --- |
| Cómo accede la aplicación | En un gestor embebido como SQLite, el motor se integra en la aplicación. En cliente-servidor, la aplicación envía peticiones a un proceso servidor. |
| Dónde se gestionan los datos | Un sistema centralizado concentra la gestión en una instalación principal. Un sistema distribuido utiliza varios nodos coordinados. |

### 1.3. Tecnologías por modelo

| Tecnología | Modelo | Rasgo distintivo |
| --- | --- | --- |
| **MySQL** y **MariaDB** | Relacional | Gestores emparentados. MySQL admite motores de almacenamiento como InnoDB y MyISAM. |
| **Microsoft SQL Server** | Relacional | Su dialecto es Transact-SQL (T-SQL). |
| **SQLite** | Relacional embebido | La aplicación usa el motor en su propio proceso, sin servidor independiente. |
| **H2** | Relacional en Java | Admite bases en memoria y acceso mediante JDBC. |
| **IBM Db2** y **Firebird** | Relacional | Gestores de tablas consultables mediante SQL. |
| **PostgreSQL** | Objeto-relacional | Amplía SQL con tipos definidos por el usuario. Su lenguaje procedimental propio es PL/pgSQL. |
| **Oracle Database** | Relacional con extensiones objeto-relacionales | Admite tipos de objeto. Su lenguaje procedimental es PL/SQL. |
| **ObjectDB** | Orientado a objetos | Persiste objetos Java y ofrece acceso mediante JPA (Java Persistence API). |
| **GemStone/S** | Orientado a objetos | Persiste objetos en un entorno Smalltalk. |
| **Redis** | NoSQL clave-valor | Admite valores como listas y conjuntos ordenados, y permite fijar su caducidad. |
| **Amazon DynamoDB** | NoSQL clave-valor y documental | Servicio gestionado que permite recuperar elementos por clave y almacenar atributos anidados. |
| **MongoDB** | NoSQL documental | Agrupa documentos BSON (Binary JSON) en colecciones. |
| **Apache CouchDB** | NoSQL documental | Guarda documentos JSON y ofrece acceso mediante una API HTTP. |
| **Apache Cassandra** | NoSQL de columnas anchas | Organiza filas por clave de partición y usa CQL (Cassandra Query Language). |
| **Apache HBase** y **Bigtable** | NoSQL de columnas anchas | Agrupan columnas en familias. |
| **Neo4j** | NoSQL de grafos | Usa Cypher para consultar patrones de nodos y relaciones con propiedades. |

## 2. Arquitectura y componentes de los SGBD

### 2.1. Arquitectura de tres niveles

ANSI/SPARC distingue tres niveles de abstracción.

| Nivel | Qué describe |
| --- | --- |
| Externo | La parte de los datos que ve cada usuario o aplicación. |
| Conceptual | El esquema lógico global con sus relaciones y restricciones. |
| Interno o físico | La organización del almacenamiento y las estructuras de acceso. |

**Niveles de abstracción de una base de datos**

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  flowchart:
    htmlLabels: false
    nodeSpacing: 14
    rankSpacing: 20
    padding: 8
    diagramPadding: 12
    useMaxWidth: true
    curve: linear
---
flowchart TD
    A["Nivel externo"] --> B["Vista de personal"]
    A --> C["Vista de gestión"]
    B --> D["Nivel conceptual"]
    C --> D
    D --> E["Nivel interno"]
    E --> F[("Páginas, ficheros e índices")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

- **Independencia física.** Se puede cambiar el nivel interno, por ejemplo al añadir un índice, sin cambiar el esquema conceptual.
- **Independencia lógica.** Se puede cambiar el esquema conceptual manteniendo las vistas o interfaces externas, por ejemplo al reorganizar unas tablas y conservar una vista compatible.

### 2.2. Procesamiento de consultas y gestión de datos

| Componente | Función |
| --- | --- |
| Analizador de consultas | Comprueba sintaxis, tablas y columnas. |
| Optimizador | Elige un plan mediante estadísticas y estimaciones de coste. |
| Motor de ejecución | Ejecuta el plan y devuelve el resultado. |
| Gestor de almacenamiento | Organiza registros, páginas, ficheros e índices. |
| Gestor de búferes | Mantiene en memoria las páginas que necesita el motor. |
| Gestor de transacciones | Coordina confirmación, reversión y acceso concurrente. |
| Gestor de recuperación | Usa el registro de transacciones para recuperar un estado coherente. |
| Catálogo o diccionario de datos | Conserva los metadatos de tablas, restricciones, permisos y estadísticas. |
| Control de acceso | Comprueba los privilegios de la sesión. |

El plan indica cómo obtener el resultado. Por ejemplo, el optimizador puede elegir entre recorrer la tabla o consultar un índice si el filtro selecciona pocas filas.

### 2.3. Lenguajes e interfaces

<u>SQL</u> (Structured Query Language) permite definir, consultar y modificar datos relacionales. La [clasificación de sentencias y la sintaxis](../bloque-03-desarrollo-de-sistemas/tema-03.md) se desarrollan en el tema 3 del bloque III.

| Categoría | Finalidad | Sentencias |
| --- | --- | --- |
| DDL (Data Definition Language) | Definir estructuras. | `CREATE`, `ALTER`, `DROP` |
| DML (Data Manipulation Language) | Modificar datos. | `INSERT`, `UPDATE`, `DELETE` |
| DQL (Data Query Language) | Consultar datos. | `SELECT` |
| DCL (Data Control Language) | Gestionar privilegios. | `GRANT`, `REVOKE` |
| TCL (Transaction Control Language) | Controlar transacciones. | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

En clasificaciones amplias, DML también incluye `SELECT`. **ODBC** (Open Database Connectivity) y **JDBC** (Java Database Connectivity) permiten acceder al gestor mediante un controlador. **ADO.NET** proporciona acceso a datos desde .NET. Un **pool de conexiones** reutiliza conexiones abiertas y reduce el coste de establecerlas en cada petición.

## 3. Sistemas de gestión de bases de datos relacionales

### 3.1. Modelo relacional

El modelo de Edgar F. Codd representa los datos mediante <u>relaciones</u>. Una relación es un conjunto de tuplas con la misma estructura y se representa habitualmente como una tabla.

| Concepto | Significado |
| --- | --- |
| Tupla | Una fila de la relación. |
| Atributo | Una columna identificada por un nombre. |
| Dominio | Conjunto de valores admitidos por un atributo. |
| Grado | Número de atributos. |
| Cardinalidad | Número de tuplas. |

En el modelo matemático, cada tupla es única. En SQL pueden aparecer filas duplicadas y se solicita un orden explícito con `ORDER BY`. El modelo lógico, la normalización y las [reglas de Codd](../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd) se desarrollan en el tema 1 del bloque III.

### 3.2. Claves e integridad

| Clave | Qué la caracteriza |
| --- | --- |
| Superclave | Atributo o conjunto de atributos que identifica de manera única una tupla. |
| Candidata | Superclave mínima. Cada atributo es necesario para identificar la tupla. |
| Primaria (PK, primary key) | Candidata elegida como identificador principal. |
| Alternativa | Candidata que queda como otra opción de identificación. |
| Compuesta | Clave formada por más de un atributo. |
| Foránea (FK, foreign key) | Referencia una clave admitida de otra tabla o de la misma. |
| Natural | Tiene significado en el ámbito de los datos. |
| Artificial o sustituta | Se genera como identificador, como un número correlativo de empleado. |

Si `empleado.departamento_id` referencia `departamento.id`, varios empleados pueden pertenecer al mismo departamento. Si la pertenencia es obligatoria, el atributo también se declara `NOT NULL`.

| Regla de integridad | Qué protege | Restricciones habituales |
| --- | --- | --- |
| De entidad | Cada fila se identifica de forma única mediante una clave primaria sin nulos. | `PRIMARY KEY` |
| Referencial | Una referencia con valor debe apuntar a una clave existente. | `FOREIGN KEY` |
| De dominio | Los valores respetan el tipo y el conjunto permitido. | Tipo, `NOT NULL`, `CHECK` |

`UNIQUE` impone unicidad. El tratamiento de los nulos depende del gestor. `NULL` indica un valor desconocido o ausente. Se comprueba con `IS NULL` o `IS NOT NULL`. En una columna `importe` que ya es `NOT NULL`, `CHECK (importe >= 0)` impide guardar importes negativos.

### 3.3. Tablas y vistas

Una **tabla base** contiene datos gestionados por el motor. Una <u>vista ordinaria</u> guarda una consulta y ofrece su resultado como una tabla virtual. Una **vista materializada** almacena el resultado y necesita un refresco para incorporar cambios, con el mecanismo que ofrezca el gestor.

### 3.4. Motores de MySQL y Machine Learning Services de SQL Server

En MySQL, **InnoDB** admite transacciones, claves foráneas y bloqueo de filas. **MyISAM** usa bloqueo de tablas y carece de soporte transaccional y de claves foráneas.

**SQL Server Machine Learning Services** permite ejecutar scripts de **R y Python** con los datos del gestor. **RevoScaleR** y **revoscalepy** ofrecen análisis escalable para R y Python, respectivamente. Algunos entornos de R incluyen **MicrosoftML** para modelos de aprendizaje automático y **sqlrutils** para integrar scripts de R en procedimientos almacenados.

Las [herramientas de administración y copia](../bloque-04-sistemas-y-comunicaciones/tema-02.md) se desarrollan en el tema 2 del bloque IV.

## 4. Sistemas orientados a objetos y objeto-relacionales

### 4.1. Bases de datos orientadas a objetos

Un <u>SGBD orientado a objetos</u> (SGBDOO, Object-Oriented Database Management System u OODBMS) almacena objetos persistentes con sus atributos, colecciones y referencias. El esquema define clases o tipos y admite objetos complejos, como un expediente con sus actuaciones. A gestores como ObjectDB y GemStone/S se suma db4o como ejemplo histórico.

| Concepto | Qué representa |
| --- | --- |
| Identificador de objeto (OID, Object Identifier) | El gestor lo genera para identificar de forma única al objeto. Permanece estable durante su vida y es independiente de los valores de sus atributos. |
| Estado y comportamiento | Valores de los atributos y operaciones asociadas al tipo o clase. |
| Encapsulación | Agrupa estado y comportamiento tras una interfaz. |
| Herencia y polimorfismo | Permiten especializar tipos y usar una interfaz común con comportamientos distintos. |
| Persistencia | Los objetos se conservan entre ejecuciones del programa. |
| Referencia | Vínculo a otro objeto que permite recorrer sus relaciones. |

Dos objetos con los mismos valores pueden tener OID distintos. Un empleado puede apuntar al objeto Departamento. Si cambia el nombre del departamento, su identidad permanece y la referencia sigue siendo válida.

### 4.2. Componentes y lenguajes de objetos

El **gestor de objetos** administra su identidad y acceso. El **gestor de persistencia** los guarda y recupera. El **motor de consultas** permite localizarlos por sus atributos o navegar siguiendo referencias. El gestor de transacciones coordina las modificaciones concurrentes.

La especificación histórica **ODMG** (Object Data Management Group) distingue **ODL** (Object Definition Language) para definir tipos, **OQL** (Object Query Language) para consultarlos, **OML** (Object Manipulation Language) para manipular objetos desde un lenguaje anfitrión y **OIF** (Object Interchange Format) para intercambiarlos.

| Colección ODMG | Característica |
| --- | --- |
| Array | Orden y acceso por posición. |
| Lista (list) | Orden y posibilidad de repetir elementos. |
| Conjunto (set) | Elementos únicos, sin orden posicional obligatorio. |
| Bolsa (bag) | Admite repetidos, sin orden posicional obligatorio. |

### 4.3. Modelo objeto-relacional y ORM

| Enfoque | Característica | Ejemplo |
| --- | --- | --- |
| Gestor orientado a objetos | Persiste objetos directamente mediante identidades y referencias. | **ObjectDB** |
| Gestor objeto-relacional | Conserva las tablas y amplía el modelo relacional con tipos definidos por el usuario, colecciones o referencias. | **PostgreSQL** y **Oracle Database** |
| ORM (Object-Relational Mapping) | Capa de la aplicación que traduce entre objetos y tablas de un gestor relacional. | **Hibernate** |

El **desajuste objeto-relacional** (impedance mismatch) aparece porque un programa usa objetos, referencias y herencia, mientras la base relacional usa filas y claves. Un ORM realiza esa traducción. Los gestores de objetos se aplican a modelos complejos, por ejemplo, en ingeniería y simulación.

## 5. Sistemas de gestión NoSQL

### 5.1. Familias de modelos

**NoSQL** (Not Only SQL) agrupa gestores con modelos distintos del relacional clásico. El modelo se elige según los datos y cómo se van a consultar. Un esquema flexible permite que los registros tengan distintos campos y puede incorporar validación. El soporte de transacciones y distribución depende del gestor.

| Modelo | Unidad de acceso | Uso representativo |
| --- | --- | --- |
| Clave-valor | Valor identificado por una clave. | Caché y sesiones. |
| Documental | Documento con campos, listas y datos anidados. | Catálogos y expedientes. |
| Columnas anchas | Filas organizadas por clave, particiones o familias de columnas según el producto. | Telemetría. |
| Grafos | Nodos y relaciones conectadas. | Dependencias, redes y recomendaciones. |

![Ejemplos visuales de almacenamiento clave-valor, documentos, columnas anchas y grafos usando datos ficticios.](../../recursos/imagenes/nosql-cuatro-modelos.svg)

### 5.2. Clave-valor y Redis

Cada clave identifica un valor, como una sesión o un contador. **Redis** admite valores de distintos tipos y un tiempo de vida (**TTL**, Time To Live). En `SET`, `EX` expresa el vencimiento relativo en segundos y `PX` en milisegundos. `SET sesion:42 activa EX 60` y la forma anterior `SETEX sesion:42 60 activa` guardan una cadena que caduca en 60 segundos. La opción `NX` condiciona la escritura a que la clave esté ausente. `TTL` consulta el tiempo restante y `EXPIRE` establece o modifica la caducidad de una clave existente.

| Tipo de valor | Operaciones |
| --- | --- |
| Cadena | `SET` guarda un valor y `GET` lo recupera. |
| Lista | `LPUSH` inserta al principio y `LRANGE` lee un intervalo desde el índice cero, con ambos extremos incluidos. |
| Conjunto | `SADD` añade elementos y `SMEMBERS` devuelve sus miembros. |
| Hash | Agrupa campos bajo una clave. `HSET` escribe un campo y `HGET` lo lee. |
| Conjunto ordenado (sorted set) | Cada miembro tiene una puntuación. `ZADD` añade o actualiza miembros y `ZRANGE` consulta el orden. |

Redis puede persistir datos con **RDB** (instantáneas) o **AOF** (Append Only File, registro de escrituras). Puede usar ambos mecanismos.

### 5.3. Documentos y MongoDB

Los documentos se agrupan en **colecciones**. Se pueden **incrustar** datos para recuperarlos juntos, como el departamento dentro de un empleado. Si varios documentos comparten información que cambia con frecuencia, se pueden guardar **referencias** a un documento común y actualizarlo por separado.

MongoDB representa los documentos en **BSON**, que admite tipos adicionales respecto a JSON. El campo `_id` identifica el documento en una colección ordinaria no fragmentada. Si se omite, normalmente se genera un ObjectId. Una escritura sobre un solo documento es atómica. MongoDB admite transacciones multidocumento en configuraciones compatibles.

| Operación en mongosh | Función |
| --- | --- |
| `insertOne()` | Inserta un documento. |
| `find()` | Consulta mediante filtro y proyección. |
| `updateOne()` | Actualiza como máximo un documento que cumple el filtro. |
| `deleteOne()` / `deleteMany()` | Elimina uno o varios documentos que cumplen el filtro. |
| `createIndex()` | Crea un índice. |

Ejemplo en mongosh. La colección `empleados` contiene a Ana y Luis con `departamento.id` igual a 10, y a Marta con `departamento.id` igual a 20. El filtro elige los dos primeros documentos y la proyección devuelve solo sus nombres.

```javascript
db.empleados.find(
    { "departamento.id": 10 },
    { _id: 0, nombre: 1 }
)
```

El operador `$elemMatch` exige que un mismo elemento de un array cumpla todas las condiciones indicadas. Por ejemplo, puede seleccionar documentos que tengan una revisión del tipo requerido y con la puntuación mínima, ambas en la misma revisión.

### 5.4. Columnas anchas, Cassandra y HBase

En **Apache Cassandra**, un **keyspace** agrupa tablas y define su estrategia de replicación. En la declaración CQL `PRIMARY KEY ((centro, equipo), instante)`, la **clave de partición** compuesta `(centro, equipo)` determina dónde se guardan las filas y la **columna de agrupación** `instante` establece su orden dentro de cada partición.

**Apache HBase** identifica cada fila mediante su **clave de fila** y agrupa columnas en **familias**. El **calificador** identifica una columna dentro de la familia y la **marca temporal** distingue las versiones de la celda.

Las columnas anchas describen un modelo lógico de acceso a los datos. El almacenamiento por columnas agrupa físicamente valores de un atributo para facilitar consultas analíticas.

### 5.5. Grafos, Neo4j y RDF

En un **grafo de propiedades**, los nodos representan entidades, las relaciones tienen un tipo y ambos pueden contener propiedades. **Neo4j** usa **Cypher** para consultar patrones, por ejemplo empleados que colaboran en un mismo proyecto.

**Ejemplo de relaciones en un grafo de propiedades**

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  flowchart:
    htmlLabels: false
    nodeSpacing: 14
    rankSpacing: 20
    padding: 8
    diagramPadding: 12
    useMaxWidth: true
    curve: linear
---
flowchart TD
    A["Empleado: Ana"] -->|PERTENECE_A| B["Departamento: Informática"]
    C["Empleado: Luis"] -->|PERTENECE_A| B
    A -->|COLABORA_EN| D["Proyecto: Portal"]
    C -->|COLABORA_EN| D
    D -->|RESPONSABLE| E["Unidad: Servicios"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class B principal;
    class A,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**RDF** (Resource Description Framework) representa hechos como tripletas **sujeto, predicado y objeto**. Por ejemplo, «Ana, pertenece a, Informática». **SPARQL** permite consultar grafos RDF.

### 5.6. Gestores especializados y multimodelo

| Tipo | Tecnología | Ejemplo de uso |
| --- | --- | --- |
| Base de datos de series temporales | **InfluxDB** | Guardar mediciones de un sensor junto con el instante en que se tomaron. |
| Motor de búsqueda y análisis | **Elasticsearch** | Buscar términos en muchos documentos mediante un índice invertido. |
| Base de datos vectorial | **Qdrant** | Encontrar documentos similares comparando sus representaciones numéricas o embeddings. |
| Gestor multimodelo | **ArangoDB** | Combinar documentos de expedientes con un grafo de relaciones entre personas y organismos. |

## 6. Transacciones, concurrencia y recuperación

### 6.1. Transacciones y propiedades ACID

Una <u>transacción</u> agrupa operaciones en una unidad de trabajo. Por ejemplo, para transferir 30 de una cuenta a otra, se realizan el cargo y el abono dentro de la misma transacción.

| Propiedad ACID | Qué garantiza | Ejemplo de la transferencia |
| --- | --- | --- |
| Atomicidad (Atomicity) | Se aplican todas las operaciones o se revierten. | El cargo y el abono se confirman juntos. |
| Consistencia (Consistency) | Una transacción correcta lleva la base de un estado válido a otro que respeta sus restricciones. | Se respeta la regla de saldo mínimo, si está definida. |
| Aislamiento (Isolation) | Limita lo que unas transacciones observan de otras durante su ejecución. | Las lecturas de otras sesiones se rigen por el nivel de aislamiento. |
| Durabilidad (Durability) | Los cambios confirmados sobreviven a los fallos cubiertos por el mecanismo de persistencia. | Si falla el proceso tras confirmar, se conserva la transferencia. |

`COMMIT` confirma la transacción y `ROLLBACK` la revierte. `SAVEPOINT` establece un punto al que se puede volver con `ROLLBACK TO SAVEPOINT` para deshacer solo los cambios posteriores y continuar la transacción.

### 6.2. Anomalías y niveles de aislamiento

| Anomalía | Cómo se reconoce |
| --- | --- |
| Lectura sucia | Se lee un cambio que otra transacción todavía puede revertir. |
| Lectura no repetible | Se vuelve a leer la misma fila y su valor ha cambiado tras una confirmación concurrente. |
| Lectura fantasma | Al repetir un filtro, aparecen o desaparecen filas que lo satisfacen por cambios concurrentes confirmados. |
| Actualización perdida | Dos transacciones calculan desde el mismo valor y la última escritura sobrescribe la primera. |
| Anomalía de serialización | Las transacciones confirmadas producen un resultado imposible si se ejecutaran una tras otra en cualquier orden. |

Por ejemplo, dos transacciones leen un saldo de 100 y retiran 10 y 20. Si ambas calculan por separado y escriben 90 y luego 80, el saldo queda en 80. Se ha perdido la retirada de 10.

| Nivel según el estándar SQL | Lectura sucia | Lectura no repetible | Fantasmas |
| --- | --- | --- | --- |
| Read Uncommitted | Puede ocurrir | Puede ocurrir | Puede ocurrir |
| Read Committed | Impedida | Puede ocurrir | Puede ocurrir |
| Repeatable Read | Impedida | Impedida | Puede ocurrir |
| Serializable | Impedida | Impedida | Impedida |

**Serializable** garantiza un resultado equivalente al de algún orden serial de las transacciones confirmadas. Puede provocar abortos que requieren reintentar la transacción. En **PostgreSQL 17**, Read Uncommitted equivale a Read Committed. Repeatable Read impide también las lecturas fantasma, aunque pueden darse otras anomalías de serialización.

### 6.3. Bloqueos, versiones y control de conflictos

En el bloqueo clásico, varios **bloqueos compartidos** pueden coexistir sobre el mismo recurso. El **bloqueo exclusivo** entra en conflicto con los compartidos y los demás exclusivos. Hay **interbloqueo** (deadlock) si T1 retiene un recurso que espera T2 y T2 retiene uno que espera T1. El gestor puede romper el ciclo abortando una transacción.

| Mecanismo | Qué hace |
| --- | --- |
| Control pesimista | Reserva acceso mediante bloqueos antes de operar. |
| Control optimista | Comprueba si hubo cambios concurrentes, por ejemplo verificando la versión del registro antes de guardarlo. |
| MVCC (Multiversion Concurrency Control) | Mantiene varias versiones para ofrecer a cada lectura una instantánea acorde con su nivel de aislamiento. Reduce la contención entre lectores y escritores. |
| Bloqueo en dos fases (2PL) | Primero adquiere bloqueos. Después de liberar el primero, deja de adquirir nuevos bloqueos. |

### 6.4. Registro y recuperación

Con **WAL** (Write-Ahead Logging), el gestor persiste primero el registro del cambio y después puede escribir la página de datos modificada. Así puede recuperar la base tras un fallo.

| Concepto | Función |
| --- | --- |
| Diario o log | Registra información para la recuperación. |
| Redo | Reaplica cambios necesarios para reconstruir el estado confirmado. |
| Undo | Deshace efectos que deben revertirse, según el mecanismo del gestor. |
| Checkpoint | Establece un punto de referencia que limita el trabajo necesario al recuperar la base. |

## 7. Almacenamiento e índices

### 7.1. Páginas, memoria y organización física

Una **página** es una unidad que el motor transfiere entre almacenamiento y memoria. El **buffer pool** conserva páginas en memoria para reducir lecturas del almacenamiento. Una **página sucia** contiene cambios pendientes de escribir.

| Disposición | Uso habitual |
| --- | --- |
| Por filas | Guarda juntos los atributos de un registro. Favorece las operaciones que consultan o actualizan registros completos. |
| Por columnas | Guarda juntos los valores de un atributo. Favorece consultas analíticas que recorren pocas columnas de muchas filas. |

### 7.2. Tipos de índices

Un <u>índice</u> proporciona una vía de acceso por uno o varios atributos. Puede acelerar búsquedas y requiere espacio y mantenimiento al modificar datos.

| Tipo | Búsqueda característica |
| --- | --- |
| Árbol B o B+ | Igualdad, intervalos y recorridos ordenados. |
| Hash | Igualdad de clave. |
| Bitmap | Usa mapas de bits para representar la pertenencia a valores o categorías. |
| Invertido | Asocia un término con los documentos o registros en los que aparece. |
| Espacial | Operaciones geométricas o de proximidad. |
| Vectorial | Similitud entre representaciones numéricas. |

Un **índice compuesto** abarca varias columnas y un **índice único** impone unicidad. Un índice **primario** se asocia a la clave u orden principal y uno **secundario** ofrece una vía alternativa. Un índice **agrupado** (clustered) determina cómo se organizan los datos en el almacenamiento. Uno **no agrupado** mantiene una estructura separada con referencias a las filas.

En un **árbol B+**, los nodos internos guían la búsqueda. Las hojas se encuentran a la misma profundidad y se enlazan en orden para facilitar el recorrido de intervalos.

![Árbol B+ simplificado con claves separadoras 20 y 40, hojas enlazadas y búsqueda del rango de 20 a 45.](../../recursos/imagenes/arbol-bplus-rangos.svg)

La **selectividad** de una condición es la proporción de filas que la cumplen. Si selecciona 50 filas de 10 000, la proporción es `50 / 10 000 = 0,005`, es decir, **0,5 %**. Seleccionar pocas filas suele favorecer un índice.

### 7.3. Árboles LSM y filtro de Bloom

Un árbol **LSM** (Log-Structured Merge-tree) agrupa escrituras en memoria (Memtable) y las vuelca a ficheros ordenados (SSTables). La **compactación** fusiona ficheros y puede eliminar versiones obsoletas. Un **filtro de Bloom** ayuda a descartar ficheros cuando la clave está ausente. El filtro estándar sin borrados admite falsos positivos y descarta con certeza cuando responde que la clave está ausente.

## 8. Bases de datos distribuidas

### 8.1. Partición, replicación y escalabilidad

Una **base de datos distribuida** coordina datos en varios nodos. La <u>partición</u> divide los datos. La <u>replicación</u> mantiene copias en distintos nodos. Ambas se pueden combinar, por ejemplo, repartiendo expedientes por provincia y manteniendo dos copias de cada fragmento.

| Técnica | Qué hace |
| --- | --- |
| Partición horizontal | Reparte filas o documentos según un criterio, como la provincia. Cada fragmento conserva los mismos atributos. |
| Partición vertical | Separa grupos de atributos y conserva una clave común para reunirlos. |
| Sharding | Distribuye fragmentos horizontales entre distintos nodos. |
| Replicación | Mantiene varias copias para mejorar disponibilidad o repartir consultas de lectura. |

![Comparación con datos de ejemplo: partición horizontal por filas, vertical por columnas conservando clave y replicación de la tabla completa.](../../recursos/imagenes/particion-horizontal-vertical-replicacion.svg)

El **escalado vertical** aumenta los recursos de un nodo. El **escalado horizontal** aumenta el número de nodos. La **clave de partición** influye en el reparto de datos y de carga. Una copia de seguridad conserva estados anteriores recuperables. Si se borra un dato por error, la replicación puede propagar ese borrado.

### 8.2. Topologías y confirmación de las réplicas

| Topología | Cómo organiza las escrituras |
| --- | --- |
| Líder y seguidores | El líder recibe las escrituras y los seguidores incorporan los cambios. |
| Múltiples líderes | Varios nodos reciben escrituras. El sistema gestiona los conflictos. |
| Sin líder fijo | Las operaciones se coordinan entre réplicas según el mecanismo del gestor. |

En la **replicación síncrona**, se espera la confirmación de las réplicas exigidas antes de confirmar la operación al cliente. En la **asíncrona**, se puede confirmar al cliente mientras las réplicas aún tienen cambios pendientes. Si el primario falla, una réplica que se promociona puede carecer de escrituras que el cliente ya dio por confirmadas.

### 8.3. Consistencia distribuida y teorema CAP

| Propiedad | Significado |
| --- | --- |
| C (Consistency) | Las operaciones se comportan como si existiera una sola copia y respetan el orden temporal de las operaciones completadas. Esta garantía se denomina linealizabilidad. |
| A (Availability) | Cada solicitud de lectura o escritura que recibe un nodo activo obtiene respuesta, aunque haya una partición. |
| P (Partition tolerance) | El sistema funciona aunque varios grupos de nodos pierdan la comunicación entre sí. |

Según el <u>teorema CAP</u>, durante una partición de red resulta imposible garantizar a la vez la consistencia y la disponibilidad definidas en la tabla. Por ejemplo, si se cambia el saldo en una réplica y la otra queda incomunicada, esta puede seguir respondiendo con el saldo anterior o dejar de servir esa lectura para preservar la consistencia. En ACID, **consistencia** se refiere a las restricciones de la base de datos. En CAP describe lo que observan los clientes al acceder a los datos distribuidos.

### 8.4. Consistencia eventual, BASE y cuórum

Con **consistencia eventual**, las réplicas convergen si dejan de llegar escrituras y se pueden propagar las actualizaciones pendientes. **BASE** reúne tres ideas. Basically Available da prioridad a la disponibilidad. Soft State implica que el estado puede cambiar al propagarse una actualización. Eventually Consistent describe la convergencia eventual. Un sistema puede combinar transacciones ACID con replicación de consistencia eventual.

Un **cuórum** fija cuántas réplicas deben responder. Si hay **N** réplicas fijas, se piden **R** respuestas para leer y **W** para escribir. **R + W > N** garantiza que una lectura y una escritura compartan al menos una réplica. Con N = 5 y W = 3, hacen falta al menos R = 3. Con R = 2, los dos grupos podrían ser disjuntos. La linealizabilidad requiere garantías adicionales del protocolo.

### 8.5. Confirmación distribuida en dos fases

La **confirmación en dos fases** (2PC, Two-Phase Commit) coordina una transacción en varios nodos.

1. Preparación. El coordinador pregunta a los participantes si pueden confirmar.
2. Decisión. Si todos aceptan, ordena confirmar. Si alguno rechaza, ordena revertir.

Un fallo del coordinador puede dejar a los participantes esperando la decisión. **2PC** coordina la decisión de confirmar o revertir. **2PL** regula cuándo se adquieren y liberan bloqueos.

## 9. Seguridad y acceso

| Mecanismo | Qué protege o controla |
| --- | --- |
| Autenticación | Comprueba la identidad de la cuenta que se conecta. |
| Autorización | Determina qué datos y operaciones permite esa cuenta. |
| Roles | Agrupan privilegios para asignarlos a varias cuentas. |
| Vistas | Pueden limitar las filas y columnas visibles. |
| TLS (Transport Layer Security) | Cifra la conexión entre el cliente y el gestor. |
| Cifrado en reposo | Protege datos almacenados. |
| Auditoría | Registra operaciones para su revisión. |

El **principio de mínimo privilegio** asigna a cada cuenta solo los permisos necesarios. Las **consultas parametrizadas** separan la sentencia SQL de los valores aportados por el usuario y reducen el riesgo de inyección SQL.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [PostgreSQL — Tutorial SQL](https://www.postgresql.org/docs/current/tutorial-sql.html).
- [PostgreSQL — Gestor objeto-relacional](https://www.postgresql.org/about/).
- [PostgreSQL — PL/pgSQL](https://www.postgresql.org/docs/current/plpgsql-overview.html).
- [PostgreSQL — Definición de datos y restricciones](https://www.postgresql.org/docs/current/ddl.html).
- [PostgreSQL — Control de concurrencia y MVCC](https://www.postgresql.org/docs/current/mvcc.html).
- [PostgreSQL — Niveles de aislamiento de transacciones](https://www.postgresql.org/docs/17/transaction-iso.html).
- [PostgreSQL — Tipos de índices](https://www.postgresql.org/docs/current/indexes-types.html).
- [PostgreSQL — Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html).
- [SQLite — Arquitectura](https://www.sqlite.org/arch.html).
- [H2 — Características y modos de funcionamiento](https://h2database.com/html/features.html).
- [Oracle Database — Object-Relational Developer's Guide](https://docs.oracle.com/database/121/ADOBJ/toc.htm).
- [ObjectDB — Manual](https://www.objectdb.com/java/jpa).
- [GemTalk Systems — GemStone/S](https://gemtalksystems.com/products/gs64/).
- [MongoDB — Modelado de datos](https://www.mongodb.com/docs/manual/data-modeling/).
- [MongoDB — Transacciones](https://www.mongodb.com/docs/manual/core/transactions/).
- [Redis — Tipos de datos](https://redis.io/docs/latest/develop/data-types/).
- [Apache Cassandra — Arquitectura y técnicas de distribución](https://cassandra.apache.org/doc/latest/cassandra/architecture/overview.html).
- [Apache Cassandra — Modelo de datos](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/intro.html).
- [Apache Cassandra — Replicación y niveles de consistencia](https://cassandra.apache.org/doc/stable/cassandra/architecture/dynamo.html).
- [Apache HBase — Documentación de referencia](https://hbase.apache.org/book.html).
- [Neo4j — Conceptos de bases de datos de grafos](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/).
- [W3C — RDF 1.1 Concepts and Abstract Syntax](https://www.w3.org/TR/rdf11-concepts/).
- [W3C — SPARQL 1.1 Overview](https://www.w3.org/TR/sparql11-overview/).
- [MongoDB — Documentos e identificadores](https://www.mongodb.com/docs/manual/core/document/).
- [MongoDB — Consultas mediante find](https://www.mongodb.com/docs/manual/reference/method/db.collection.find/).
- [MongoDB — Operador de consulta $elemMatch](https://www.mongodb.com/docs/manual/reference/operator/query/elemmatch/).
- [Redis — Referencia de comandos](https://redis.io/docs/latest/commands/).
- [Apache CouchDB — Documentación](https://docs.couchdb.org/en/stable/).
- [Amazon DynamoDB — Guía del desarrollador](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html).
- [Google Cloud — Bigtable](https://cloud.google.com/bigtable/docs/overview).
- [Microsoft Learn: SQL Server Machine Learning Services](https://learn.microsoft.com/es-es/sql/machine-learning/sql-server-machine-learning-services).
- [Microsoft Learn — Referencia de Transact-SQL](https://learn.microsoft.com/en-us/sql/t-sql/language-reference).
- [Microsoft Learn — Paquetes R de Machine Learning Services](https://learn.microsoft.com/en-us/sql/machine-learning/package-management/r-package-information).
- [MySQL — Métodos de bloqueo interno](https://dev.mysql.com/doc/refman/8.0/en/internal-locking.html).
- [MySQL — Motores de almacenamiento](https://dev.mysql.com/doc/refman/8.4/en/storage-engines.html).
- [Redis — Persistencia RDB y AOF](https://redis.io/docs/latest/management/persistence/).
- [Apache Cassandra — Motor de almacenamiento](https://cassandra.apache.org/doc/latest/cassandra/architecture/storage-engine.html).
- [ODMG — Estándar de persistencia de objetos](https://www.odbms.org/odmg-standard/reading-room/odmg-2-0-a-standard-for-object-storage/).
- [InfluxData — Documentación de InfluxDB](https://docs.influxdata.com/).
- [Elastic — Documentación de Elasticsearch](https://www.elastic.co/docs/products/elasticsearch).
- [Qdrant — Arquitectura y modelo de datos](https://qdrant.tech/documentation/overview/).
- [ArangoDB — Modelos de datos](https://docs.arango.ai/arangodb/stable/concepts/data-models/).
- [MIT — Gilbert y Lynch, Perspectives on the CAP Theorem](https://dspace.mit.edu/entities/publication/dfcb6512-af44-4fc9-8e8b-1a8f28f1b53a).
