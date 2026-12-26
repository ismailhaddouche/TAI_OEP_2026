# Tema 5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes.

**Bloque II. Tecnología básica**

## 1. Bases de datos y sistemas de gestión

### 1.1. Base de datos y funciones del SGBD

Una <mark><u>base de datos</u> reúne datos relacionados para un fin</mark>, como gestionar expedientes. El <mark><u>sistema de gestión de bases de datos</u></mark> (SGBD, Database Management System o DBMS) es el <mark>software que permite definir su estructura, almacenar los datos, consultarlos y modificarlos</mark>.

| Concepto | Qué representa |
| --- | --- |
| <mark>Esquema</mark> | <mark>Describe las estructuras, tipos, relaciones y restricciones.</mark> |
| <mark>Instancia de datos</mark> | <mark>Contenido de la base en un momento determinado.</mark> |
| <mark>Metadatos</mark> | <mark>Información que describe los datos, como el tipo de una columna.</mark> |
| <mark>Motor</mark> | <mark>Procesa las peticiones, gestiona el almacenamiento y hace cumplir las garantías del SGBD.</mark> |

Varias aplicaciones pueden compartir una base de datos a través del mismo SGBD. El gestor conserva los datos entre ejecuciones, comprueba la integridad, coordina el acceso simultáneo y proporciona mecanismos de seguridad y recuperación. Por ejemplo, cada aplicación de expedientes puede tener una cuenta con permisos distintos y escribir con las mismas reglas de integridad.

### 1.2. Modelos y despliegue

<mark>El **modelo** determina cómo se representan los datos. El relacional usa tablas, el orientado a objetos conserva objetos persistentes y NoSQL reúne varios modelos, como el documental y el de grafos.</mark> Los modelos jerárquico (IBM IMS) y en red (CODASYL) son antecedentes históricos. El primero organiza los registros en árboles. El segundo admite varios enlaces navegables por registro.

| Criterio de despliegue | Modalidades |
| --- | --- |
| <mark>Cómo accede la aplicación</mark> | <mark>En un gestor embebido como SQLite, el motor se integra en la aplicación. En cliente-servidor, la aplicación envía peticiones a un proceso servidor.</mark> |
| <mark>Dónde se gestionan los datos</mark> | <mark>Un sistema centralizado concentra la gestión en una instalación principal. Un sistema distribuido utiliza varios nodos coordinados.</mark> |

### 1.3. Tecnologías por modelo

| SGBD y versión de referencia | Modelo | Rasgo distintivo |
| --- | --- | --- |
| <mark>**MySQL 8.4 LTS**</mark> | <mark>Relacional</mark> | <mark>Usa InnoDB por defecto</mark> y admite otros motores de almacenamiento como MyISAM. |
| <mark>**MariaDB 11.4**</mark> | <mark>Relacional</mark> | Gestor derivado de MySQL que también incluye el motor Aria. |
| <mark>**Microsoft SQL Server 2022 (16.x)**</mark> | <mark>Relacional</mark> | <mark>Usa Transact-SQL</mark>. Query Store conserva el historial de planes y estadísticas de ejecución. |
| <mark>**SQLite 3.50**</mark> | <mark>Relacional embebido</mark> | <mark>La aplicación usa el gestor en su propio proceso, sin servidor independiente</mark>. |
| <mark>**H2 2.5**</mark> | <mark>Relacional en Java</mark> | Admite bases en memoria, almacenamiento persistente con MVStore y acceso mediante JDBC. |
| <mark>**HSQLDB (HyperSQL)**</mark> | <mark>Relacional en Java</mark> | Motor embebible en una aplicación o ejecutable como servidor. |
| <mark>**Amazon Aurora**</mark> | <mark>Relacional gestionado</mark> | Motor de Amazon RDS con ediciones compatibles con MySQL o PostgreSQL. |
| <mark>**IBM Db2 11.5** y **Firebird 5.0**</mark> | <mark>Relacional</mark> | Gestionan tablas consultables mediante SQL. Firebird también tiene un modo embebido. |
| <mark>**PostgreSQL 17**</mark> | <mark>Objeto-relacional</mark> | Amplía SQL con tipos definidos por el usuario. Incorpora el lenguaje procedimental PL/pgSQL. |
| <mark>**Oracle Database 19c**</mark> | <mark>Relacional con extensiones objeto-relacionales</mark> | Admite tipos de objeto. Incorpora el lenguaje procedimental PL/SQL. |
| <mark>**ObjectDB 2.9**</mark> | <mark>Orientado a objetos</mark> | Persiste objetos Java y ofrece acceso mediante JPA (Java Persistence API). |
| <mark>**GemStone/S 64 Bit 3.7**</mark> | <mark>Orientado a objetos</mark> | Persiste objetos en un entorno Smalltalk. |
| <mark>**Redis Open Source 8.0**</mark> | <mark>NoSQL clave-valor</mark> | Gestiona estructuras en memoria con caducidad. La rama 8.0 integra JSON y búsqueda. |
| <mark>**MongoDB 8.0**</mark> | <mark>NoSQL documental</mark> | Agrupa documentos BSON (Binary JSON) en colecciones. Su motor por defecto es WiredTiger. |
| <mark>**Apache CouchDB 3.4**</mark> | <mark>NoSQL documental</mark> | Guarda documentos JSON y ofrece acceso mediante una API HTTP. |
| <mark>**Apache Cassandra 5.0**</mark> | <mark>NoSQL de columnas anchas</mark> | Organiza filas por clave de partición y usa <mark>CQL (Cassandra Query Language)</mark>. |
| <mark>**Apache HBase 2.5**</mark> | <mark>NoSQL de columnas anchas</mark> | Agrupa columnas en familias y distingue versiones de celda por marca temporal. |
| <mark>**Neo4j 5.26 LTS**</mark> | <mark>NoSQL de grafos</mark> | <mark>Usa Cypher para consultar patrones de nodos y relaciones con propiedades</mark>. |

<mark>**Amazon DynamoDB** y **Google Cloud Bigtable** son servicios gestionados. DynamoDB combina acceso clave-valor con datos anidados. Bigtable usa familias de columnas.</mark>

## 2. Arquitectura y componentes de los SGBD

### 2.1. Arquitectura de tres niveles

<mark>ANSI/SPARC distingue tres niveles de abstracción.</mark>

| Nivel | Qué describe |
| --- | --- |
| <mark>Externo</mark> | <mark>La parte de los datos que ve cada usuario o aplicación.</mark> |
| <mark>Conceptual</mark> | <mark>El esquema lógico global con sus relaciones y restricciones.</mark> |
| <mark>Interno o físico</mark> | <mark>La organización del almacenamiento y las estructuras de acceso.</mark> |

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
| <mark>Analizador de consultas</mark> | <mark>Comprueba sintaxis, tablas y columnas.</mark> |
| <mark>Optimizador</mark> | <mark>Elige un plan mediante estadísticas y estimaciones de coste.</mark> |
| <mark>Motor de ejecución</mark> | <mark>Ejecuta el plan y devuelve el resultado.</mark> |
| <mark>Gestor de almacenamiento</mark> | <mark>Organiza registros, páginas, ficheros e índices.</mark> |
| <mark>Gestor de búferes</mark> | <mark>Mantiene en memoria las páginas que necesita el motor.</mark> |
| <mark>Gestor de transacciones</mark> | <mark>Coordina confirmación, reversión y acceso concurrente.</mark> |
| <mark>Gestor de recuperación</mark> | <mark>Usa el registro de transacciones para recuperar un estado coherente.</mark> |
| <mark>Catálogo o diccionario de datos</mark> | <mark>Conserva los metadatos de tablas, restricciones, permisos y estadísticas.</mark> |
| <mark>Control de acceso</mark> | <mark>Comprueba los privilegios de la sesión.</mark> |

<mark>El optimizador compara planes que pueden diferir en la vía de acceso a los datos o en el orden de combinación de las tablas. El ejecutor aplica las operaciones elegidas en el plan.</mark>

| SGBD | Componente concreto | Función |
| --- | --- | --- |
| <mark>PostgreSQL 17</mark> | <mark>Planificador u optimizador (planner)</mark> | <mark>Compara vías de acceso a los datos y selecciona un plan de ejecución.</mark> |
| <mark>PostgreSQL 17</mark> | <mark>`pg_class`</mark> | <mark>Catálogo de tablas, índices, secuencias y otros objetos.</mark> |
| <mark>SQLite 3.50</mark> | <mark>VDBE (Virtual Database Engine)</mark> | <mark>Máquina virtual que ejecuta las instrucciones en que SQLite compila una consulta SQL.</mark> |
| <mark>MySQL 8.4</mark> | <mark>Buffer pool de InnoDB</mark> | <mark>Mantiene páginas de datos e índices en memoria para reducir accesos al disco.</mark> |

### 2.3. Lenguajes e interfaces

<mark><u>SQL</u> (Structured Query Language) permite definir estructuras (DDL), consultar y modificar datos (DQL y DML), gestionar privilegios (DCL) y controlar transacciones (TCL).</mark> DQL es la denominación convencional para las consultas, que también pueden incluirse en DML. La [clasificación de instrucciones SQL](../bloque-03-desarrollo-de-sistemas/tema-03.md#13-categorías-de-instrucciones) distingue estas operaciones y desarrolla su sintaxis.

**ODBC** (Open Database Connectivity) y **JDBC** (Java Database Connectivity) permiten acceder al gestor mediante un controlador. **ADO.NET** proporciona acceso a datos desde .NET. Un **pool de conexiones** reutiliza conexiones abiertas y reduce el coste de establecerlas en cada petición.

### 2.4. Instancia, conexiones y sesiones

En un despliegue cliente-servidor, la <mark>**conexión** es el canal entre el cliente y el SGBD</mark>. La <mark>**sesión** es el contexto de trabajo</mark> que el gestor mantiene para el <mark>usuario autenticado, con sus permisos y parámetros</mark>. El servidor puede atender varias sesiones a la vez.

El término <mark>**instancia de servidor** se refiere al gestor en ejecución</mark>. En <mark>**Oracle Database 19c**, la instancia reúne la **SGA** (System Global Area), memoria compartida que incluye la caché de bloques, y los procesos de fondo</mark>. <mark>**DBW** (Database Writer) escribe los bloques modificados en los archivos de datos</mark>. <mark>**LGWR** (Log Writer) escribe las entradas de recuperación en los archivos del registro redo</mark>. Una **instancia de datos** describe el contenido en un momento dado.

## 3. Sistemas de gestión de bases de datos relacionales

### 3.1. Modelo relacional

<mark>Un **SGBD relacional** organiza los datos mediante relaciones, que se representan habitualmente como tablas. Una **tupla** es una fila, un **atributo** es una columna y su **dominio** es el conjunto de valores admitidos.</mark> El **grado** cuenta los atributos y la **cardinalidad** cuenta las tuplas. En el modelo introducido por Edgar F. Codd, las tuplas son únicas y carecen de orden intrínseco.

El gestor combina datos de varias tablas al ejecutar las consultas y aplica las restricciones definidas en el esquema. El [modelo lógico relacional](../bloque-03-desarrollo-de-sistemas/tema-01.md#31-relación-tupla-atributo-esquema-e-instancia) desarrolla el diseño de las relaciones.

### 3.2. Claves e integridad

<mark>El gestor puede imponer identificadores únicos y comprobar que las referencias entre tablas sean válidas. Las [clases de claves y cómo elegirlas](../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves) se estudian en el diseño lógico.</mark>

| Regla de integridad | Qué comprueba el SGBD | Restricciones habituales |
| --- | --- | --- |
| <mark>De entidad</mark> | <mark>Cada fila se identifica de forma única mediante una clave primaria sin nulos.</mark> | <mark>`PRIMARY KEY`</mark> |
| <mark>Referencial</mark> | <mark>Una referencia con valor apunta a una clave existente.</mark> | <mark>`FOREIGN KEY`</mark> |
| <mark>De dominio</mark> | <mark>Los valores respetan el tipo y el conjunto permitido.</mark> | <mark>Tipo, `NOT NULL`, `CHECK`</mark> |

El SGBD aplica las restricciones a las escrituras de todas las aplicaciones. Por ejemplo, un `CHECK` puede impedir que se guarden importes negativos. `UNIQUE` impone unicidad, con un tratamiento de los nulos que depende del gestor.

### 3.3. Tablas y vistas

Una <mark>**tabla base** contiene datos</mark> gestionados por el motor. Una <mark><u>vista ordinaria</u> guarda una consulta</mark> y ofrece su resultado como una <mark>tabla virtual</mark>. Una <mark>**vista materializada** almacena el resultado y necesita un refresco</mark> para incorporar cambios, con el mecanismo que ofrezca el gestor.

### 3.4. Motores de almacenamiento relacionales

<mark>El **motor de almacenamiento** lee y escribe los datos de las tablas y mantiene sus índices. MySQL y MariaDB permiten elegirlo por tabla. La versión del gestor determina qué motores incorpora y qué funciones ofrecen.</mark>

| Motor | Gestor de referencia | Garantías y uso |
| --- | --- | --- |
| <mark>**InnoDB**</mark> | <mark>MySQL 8.4</mark> | <mark>Motor predeterminado. Admite transacciones, claves foráneas y bloqueos por filas.</mark> |
| <mark>**MyISAM**</mark> | <mark>MySQL 8.4</mark> | <mark>Bloquea por tablas y carece de transacciones y de claves foráneas.</mark> |
| <mark>**Aria**</mark> | <mark>MariaDB 11.4</mark> | Puede <mark>recuperar una tabla tras un fallo del servidor</mark> cuando está activado su <mark>modo de protección</mark>. Ese modo <mark>actúa por sentencia y carece de reversión de una transacción de varias sentencias</mark>. |
| <mark>**MVStore**</mark> | <mark>H2 2.5</mark> | <mark>Almacén persistente de H2. Puede conservar los datos en un archivo.</mark> |

PostgreSQL 17 llama **método de acceso a tablas** a la implementación que gestiona su almacenamiento y usa **heap** de forma predeterminada. SQLite 3.50 usa estructuras **B-tree** y su **pager** lee, almacena en caché y escribe las páginas del archivo de la base de datos.

## 4. Sistemas orientados a objetos y objeto-relacionales

### 4.1. Bases de datos orientadas a objetos

<mark>Un <u>SGBD orientado a objetos</u> (SGBDOO, Object-Oriented Database Management System u OODBMS) almacena objetos persistentes con sus atributos, colecciones y referencias.</mark> El esquema define clases o tipos y admite objetos complejos, como un expediente con sus actuaciones. Ejemplos: ObjectDB, GemStone/S y <mark>Matisse (persistencia nativa de objetos y acceso mediante SQL)</mark>. db4o constituye un ejemplo histórico.

| Concepto | Qué representa |
| --- | --- |
| <mark>Identificador de objeto (OID, Object Identifier)</mark> | <mark>El gestor lo genera para identificar de forma única al objeto. Permanece estable durante su vida y es independiente de los valores de sus atributos.</mark> |
| <mark>Estado y comportamiento</mark> | <mark>Valores de los atributos y operaciones asociadas al tipo o clase.</mark> |
| <mark>Encapsulación</mark> | <mark>Agrupa estado y comportamiento tras una interfaz.</mark> |
| <mark>Herencia y polimorfismo</mark> | <mark>Permiten especializar tipos y usar una interfaz común con comportamientos distintos.</mark> |
| <mark>Persistencia</mark> | <mark>Los objetos se conservan entre ejecuciones del programa.</mark> |
| <mark>Referencia</mark> | <mark>Vínculo a otro objeto que permite recorrer sus relaciones.</mark> |

Dos objetos con los mismos valores pueden tener OID distintos. Un empleado puede apuntar al objeto Departamento. Si cambia el nombre del departamento, su identidad permanece y la referencia sigue siendo válida.

### 4.2. Componentes y lenguajes de objetos

<mark>El **gestor de objetos** administra su identidad y acceso. El **gestor de persistencia** los guarda y recupera. El **motor de consultas** permite localizarlos por sus atributos o navegar siguiendo referencias. El gestor de transacciones coordina las modificaciones concurrentes.</mark>

<mark>En **GemStone/S 64 Bit 3.7**, el proceso **Stone** supervisa el repositorio de objetos y el proceso **Gem** atiende una sesión del cliente.</mark>

La especificación histórica **ODMG** (Object Data Management Group) distingue **ODL** (Object Definition Language) para definir tipos, **OQL** (Object Query Language) para consultarlos, **OML** (Object Manipulation Language) para manipular objetos desde un lenguaje anfitrión y **OIF** (Object Interchange Format) para intercambiarlos.

| Colección ODMG | Característica |
| --- | --- |
| <mark>Array</mark> | <mark>Orden y acceso por posición.</mark> |
| <mark>Lista (list)</mark> | <mark>Orden y posibilidad de repetir elementos.</mark> |
| <mark>Conjunto (set)</mark> | <mark>Elementos únicos, sin orden posicional obligatorio.</mark> |
| <mark>Bolsa (bag)</mark> | <mark>Admite repetidos, sin orden posicional obligatorio.</mark> |

### 4.3. Modelo objeto-relacional y ORM

| Enfoque | Característica | Ejemplo |
| --- | --- | --- |
| <mark>Gestor orientado a objetos</mark> | <mark>Persiste objetos directamente mediante identidades y referencias.</mark> | <mark>**ObjectDB**</mark> |
| <mark>Gestor objeto-relacional</mark> | <mark>Conserva las tablas y amplía el modelo relacional con tipos definidos por el usuario, colecciones o referencias.</mark> | <mark>**PostgreSQL** y **Oracle Database**</mark> |
| <mark>ORM (Object-Relational Mapping)</mark> | <mark>Capa de la aplicación que traduce entre objetos y tablas de un gestor relacional.</mark> | <mark>**Hibernate**</mark> |

<mark>El gestor de objetos conserva la identidad y las referencias como parte de su modelo de almacenamiento. Un ORM realiza la traducción en la aplicación. La [persistencia con ORM y Jakarta Persistence](../bloque-03-desarrollo-de-sistemas/tema-05.md#32-orm-y-jakarta-persistence-jpa) desarrolla el mapeo de objetos al modelo relacional.</mark>

## 5. Sistemas de gestión NoSQL

### 5.1. Familias de modelos

<mark>**NoSQL** (Not Only SQL) agrupa gestores con modelos distintos del relacional clásico. El modelo se elige según los datos y cómo se van a consultar.</mark> Un esquema flexible permite que los registros tengan distintos campos y puede incorporar validación. El soporte de transacciones y distribución depende del gestor.

| Modelo | Unidad de acceso | Uso representativo |
| --- | --- | --- |
| <mark>Clave-valor</mark> | <mark>Valor identificado por una clave.</mark> | <mark>Caché y sesiones.</mark> |
| <mark>Documental</mark> | <mark>Documento con campos, listas y datos anidados.</mark> | <mark>Catálogos y expedientes.</mark> |
| <mark>Columnas anchas</mark> | <mark>Filas organizadas por clave, particiones o familias de columnas según el producto.</mark> | <mark>Telemetría.</mark> |
| <mark>Grafos</mark> | <mark>Nodos y relaciones conectadas.</mark> | <mark>Dependencias, redes y recomendaciones.</mark> |

![Ejemplos visuales de almacenamiento clave-valor, documentos, columnas anchas y grafos usando datos ficticios.](../../recursos/imagenes/nosql-cuatro-modelos.svg)

### 5.2. Clave-valor y Redis

<mark>Cada clave identifica un valor</mark>, como una sesión o un contador. <mark>**Redis** atiende las operaciones sobre datos en memoria</mark>. Además de cadenas, puede almacenar <mark>listas ordenadas por posición, conjuntos de miembros únicos, hashes que agrupan campos por clave y conjuntos ordenados por puntuación</mark>. El gestor puede asignar una caducidad a una clave. El **TTL** (Time To Live) indica el tiempo que le queda antes de caducar.

| Mecanismo de persistencia | Qué conserva |
| --- | --- |
| <mark>RDB</mark> | <mark>Instantáneas del estado de los datos.</mark> |
| <mark>AOF (Append Only File)</mark> | <mark>Registra operaciones de escritura que el gestor puede reproducir al recuperar los datos.</mark> |

Redis Open Source 8.0 puede usar ambos mecanismos. Los [comandos de acceso y caducidad de Redis](../bloque-03-desarrollo-de-sistemas/tema-03.md#111-consultas-y-operaciones-en-gestores-nosql) permiten operar sobre esas estructuras desde un cliente.

### 5.3. Documentos y MongoDB

<mark>**MongoDB 8.0** agrupa documentos **BSON** en **colecciones**. **WiredTiger**, su motor de almacenamiento predeterminado, gestiona la caché, la compresión y el registro de recuperación.</mark> BSON admite tipos adicionales respecto a JSON. El campo `_id` identifica el documento en una colección ordinaria no fragmentada. Si se omite, normalmente se genera un ObjectId.

| Capacidad del gestor | Para qué sirve |
| --- | --- |
| <mark>Documentos anidados</mark> | <mark>Conservan juntos los campos que se suelen recuperar en una sola operación, como los datos de contacto de un usuario.</mark> |
| <mark>Referencias</mark> | <mark>Vinculan un documento con otro que puede compartirse y actualizarse por separado.</mark> |
| <mark>Validación de esquema</mark> | <mark>Permite exigir campos o tipos a las escrituras de una colección con documentos de estructura flexible.</mark> |
| <mark>Índices</mark> | <mark>Aceleran búsquedas por campos, incluidos los anidados.</mark> |
| <mark>Atomicidad y transacciones</mark> | <mark>Una escritura sobre un solo documento es atómica. Las configuraciones compatibles admiten transacciones multidocumento.</mark> |

El [lenguaje de consulta y actualización de MongoDB](../bloque-03-desarrollo-de-sistemas/tema-03.md#111-consultas-y-operaciones-en-gestores-nosql) permite filtrar documentos y seleccionar los campos que se devuelven.

### 5.4. Columnas anchas, Cassandra y HBase

<mark>En **Apache Cassandra 5.0**, un **keyspace** agrupa tablas y define su estrategia de replicación. La **clave de partición** determina dónde se guardan las filas. Las **columnas de agrupación** determinan el orden dentro de la partición.</mark> Por ejemplo, un gestor puede agrupar mediciones por centro y equipo y ordenarlas por fecha dentro de cada grupo. La [declaración de claves en CQL](../bloque-03-desarrollo-de-sistemas/tema-03.md#111-consultas-y-operaciones-en-gestores-nosql) distingue cada parte de la clave.

**Apache HBase 2.5** identifica cada fila mediante su **clave de fila** y agrupa columnas en **familias**. El **calificador** identifica una columna dentro de la familia y la **marca temporal** distingue las versiones de la celda.

Las columnas anchas describen un modelo lógico de acceso a los datos. El almacenamiento por columnas agrupa físicamente valores de un atributo para facilitar consultas analíticas.

### 5.5. Grafos, Neo4j y RDF

<mark>En un **grafo de propiedades**, los nodos representan entidades, las relaciones tienen un tipo y ambos pueden contener propiedades. **Neo4j 5.26 LTS** usa **Cypher** para consultar patrones, por ejemplo empleados que colaboran en un mismo proyecto.</mark> <mark>JanusGraph</mark> es un SGBD de grafos distribuido de código abierto.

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
| <mark>Base de datos de series temporales</mark> | <mark>**InfluxDB**</mark> | <mark>Guardar mediciones de un sensor junto con el instante en que se tomaron.</mark> |
| <mark>Motor de búsqueda y análisis</mark> | <mark>**Elasticsearch**</mark> | <mark>Buscar términos en muchos documentos mediante un índice invertido.</mark> |
| <mark>Base de datos vectorial</mark> | <mark>**Qdrant**</mark> | <mark>Encontrar documentos similares comparando sus representaciones numéricas o embeddings.</mark> |
| <mark>Gestor multimodelo</mark> | <mark>**ArangoDB**</mark> | <mark>Combinar documentos de expedientes con un grafo de relaciones entre personas y organismos.</mark> |

## 6. Transacciones, concurrencia y recuperación

### 6.1. Transacciones y propiedades ACID

<mark>Una <u>transacción</u> agrupa operaciones en una unidad de trabajo. Por ejemplo, para transferir 30 de una cuenta a otra, se realizan el cargo y el abono dentro de la misma transacción.</mark>

| Propiedad ACID | Qué garantiza | Ejemplo de la transferencia |
| --- | --- | --- |
| <mark>Atomicidad (Atomicity)</mark> | <mark>Se aplican todas las operaciones o se revierten.</mark> | El cargo y el abono se confirman juntos. |
| <mark>Consistencia (Consistency)</mark> | <mark>Una transacción correcta lleva la base de un estado válido a otro que respeta sus restricciones.</mark> | Se respeta la regla de saldo mínimo, si está definida. |
| <mark>Aislamiento (Isolation)</mark> | <mark>Limita lo que unas transacciones observan de otras durante su ejecución.</mark> | Las lecturas de otras sesiones se rigen por el nivel de aislamiento. |
| <mark>Durabilidad (Durability)</mark> | <mark>Los cambios confirmados sobreviven a los fallos cubiertos por el mecanismo de persistencia.</mark> | Si falla el proceso tras confirmar, se conserva la transferencia. |

Confirmar una transacción hace definitivos sus cambios. Revertirla deshace su trabajo pendiente. Volver a un punto de retorno deshace los cambios posteriores y deja los anteriores pendientes de confirmación. La [sintaxis de control de transacciones](../bloque-03-desarrollo-de-sistemas/tema-03.md#74-transacciones-y-propiedades-acid) se aplica según el gestor.

### 6.2. Anomalías y niveles de aislamiento

| Anomalía | Cómo se reconoce |
| --- | --- |
| <mark>Lectura sucia</mark> | <mark>Se lee un cambio que otra transacción todavía puede revertir.</mark> |
| <mark>Lectura no repetible</mark> | <mark>Se vuelve a leer la misma fila y su valor ha cambiado tras una confirmación concurrente.</mark> |
| <mark>Lectura fantasma</mark> | <mark>Al repetir un filtro, aparecen o desaparecen filas que lo satisfacen por cambios concurrentes confirmados.</mark> |
| <mark>Actualización perdida</mark> | <mark>Dos transacciones calculan desde el mismo valor y la última escritura sobrescribe la primera.</mark> |
| <mark>Anomalía de serialización</mark> | <mark>Las transacciones confirmadas producen un resultado imposible si se ejecutaran una tras otra en cualquier orden.</mark> |

| Nivel según el estándar SQL | Lectura sucia | Lectura no repetible | Fantasmas |
| --- | --- | --- | --- |
| <mark>Read Uncommitted</mark> | <mark>Puede ocurrir</mark> | <mark>Puede ocurrir</mark> | <mark>Puede ocurrir</mark> |
| <mark>Read Committed</mark> | <mark>Impedida</mark> | <mark>Puede ocurrir</mark> | <mark>Puede ocurrir</mark> |
| <mark>Repeatable Read</mark> | <mark>Impedida</mark> | <mark>Impedida</mark> | <mark>Puede ocurrir</mark> |
| <mark>Serializable</mark> | <mark>Impedida</mark> | <mark>Impedida</mark> | <mark>Impedida</mark> |

<mark>**Serializable** garantiza un resultado equivalente al de algún orden serial de las transacciones confirmadas</mark>. <mark>Puede provocar abortos que requieren reintentar la transacción</mark>. En <mark>**PostgreSQL 17**, Read Uncommitted equivale a Read Committed</mark>. <mark>Repeatable Read impide también las lecturas fantasma, aunque pueden darse otras anomalías de serialización</mark>.

### 6.3. Bloqueos, versiones y control de conflictos

<mark>En el bloqueo clásico, varios **bloqueos compartidos** pueden coexistir sobre el mismo recurso. El **bloqueo exclusivo** entra en conflicto con los compartidos y los demás exclusivos.</mark> Hay **interbloqueo** (deadlock) si T1 retiene un recurso que espera T2 y T2 retiene uno que espera T1. El gestor puede romper el ciclo abortando una transacción.

| Mecanismo | Qué hace |
| --- | --- |
| <mark>Control pesimista</mark> | <mark>Reserva acceso mediante bloqueos antes de operar.</mark> |
| <mark>Control optimista</mark> | <mark>Comprueba si hubo cambios concurrentes, por ejemplo verificando la versión del registro antes de guardarlo.</mark> |
| <mark>MVCC (Multiversion Concurrency Control)</mark> | <mark>Mantiene varias versiones para ofrecer a cada lectura una instantánea acorde con su nivel de aislamiento. Reduce la contención entre lectores y escritores.</mark> |
| <mark>Bloqueo en dos fases (2PL)</mark> | <mark>Primero adquiere bloqueos. Después de liberar el primero, deja de adquirir nuevos bloqueos.</mark> |

### 6.4. Registro y recuperación

Con <mark>**WAL** (Write-Ahead Logging), el gestor persiste primero el registro del cambio y después puede escribir la página de datos modificada</mark>. Así puede recuperar la base tras un fallo. Por ejemplo, <mark>PostgreSQL 17 mantiene los segmentos del WAL en el directorio `pg_wal` de la instancia</mark>.

| Concepto | Función |
| --- | --- |
| <mark>Diario o log</mark> | <mark>Registra información para la recuperación.</mark> |
| <mark>Redo</mark> | <mark>Reaplica cambios necesarios para reconstruir el estado confirmado.</mark> |
| <mark>Undo</mark> | <mark>Deshace efectos que deben revertirse, según el mecanismo del gestor.</mark> |
| <mark>Checkpoint</mark> | <mark>Establece un punto de referencia que limita el trabajo necesario al recuperar la base.</mark> |

## 7. Almacenamiento e índices

### 7.1. Páginas, memoria y organización física

<mark>Una **página** es una unidad que el motor transfiere entre almacenamiento y memoria. El **buffer pool** conserva páginas en memoria para reducir lecturas del almacenamiento. Una **página sucia** contiene cambios pendientes de escribir.</mark>

| Disposición | Uso habitual |
| --- | --- |
| <mark>Por filas</mark> | <mark>Guarda juntos los atributos de un registro. Favorece las operaciones que consultan o actualizan registros completos.</mark> |
| <mark>Por columnas</mark> | <mark>Guarda juntos los valores de un atributo. Favorece consultas analíticas que recorren pocas columnas de muchas filas.</mark> |

### 7.2. Tipos de índices

<mark>Un <u>índice</u> proporciona una vía de acceso por uno o varios atributos. Puede acelerar búsquedas y requiere espacio y mantenimiento al modificar datos.</mark>

| Tipo | Búsqueda característica |
| --- | --- |
| <mark>Árbol B o B+</mark> | <mark>Igualdad, intervalos y recorridos ordenados.</mark> |
| <mark>Hash</mark> | <mark>Igualdad de clave.</mark> |
| <mark>Bitmap</mark> | <mark>Usa mapas de bits para representar la pertenencia a valores o categorías.</mark> |
| <mark>Invertido</mark> | <mark>Asocia un término con los documentos o registros en los que aparece.</mark> |
| <mark>Espacial</mark> | <mark>Operaciones geométricas o de proximidad.</mark> |
| <mark>Vectorial</mark> | <mark>Similitud entre representaciones numéricas.</mark> |

Un **índice compuesto** abarca varias columnas y un **índice único** impone unicidad. Un índice **primario** se asocia a la clave u orden principal y uno **secundario** ofrece una vía alternativa. Un índice **agrupado** (clustered) determina cómo se organizan los datos en el almacenamiento. Uno **no agrupado** mantiene una estructura separada con referencias a las filas.

En un **árbol B+**, los nodos internos guían la búsqueda. Las hojas se encuentran a la misma profundidad y se enlazan en orden para facilitar el recorrido de intervalos.

![Árbol B+ simplificado con claves separadoras 20 y 40, hojas enlazadas y búsqueda del rango de 20 a 45.](../../recursos/imagenes/arbol-bplus-rangos.svg)

La proporción de filas que cumple un filtro afecta al coste de la consulta. Si la mayoría de las filas cumple la condición, al optimizador puede resultarle más barato recorrer la tabla que acceder a las filas por un índice.

### 7.3. Árboles LSM y filtro de Bloom

<mark>Un árbol **LSM** (Log-Structured Merge-tree) agrupa escrituras en memoria (Memtable) y las vuelca a ficheros ordenados (SSTables).</mark> En Cassandra 5.0, el **commit log** conserva las escrituras para recuperarlas si se pierden los cambios pendientes en la Memtable. La **compactación** fusiona SSTables y puede eliminar versiones obsoletas. Un **filtro de Bloom** ayuda a descartar ficheros cuando la clave está ausente. El filtro estándar sin borrados admite falsos positivos y descarta con certeza cuando responde que la clave está ausente.

## 8. Bases de datos distribuidas

### 8.1. Partición, replicación y escalabilidad

<mark>Una **base de datos distribuida** coordina datos en varios nodos. La <u>partición</u> divide los datos. La <u>replicación</u> mantiene copias en distintos nodos. Ambas se pueden combinar, por ejemplo, repartiendo expedientes por provincia y manteniendo dos copias de cada fragmento.</mark>

| Técnica | Qué hace |
| --- | --- |
| <mark>Partición horizontal</mark> | <mark>Reparte filas o documentos según un criterio, como la provincia. Cada fragmento conserva los mismos atributos.</mark> |
| <mark>Partición vertical</mark> | <mark>Separa grupos de atributos y conserva una clave común para reunirlos.</mark> |
| <mark>Sharding</mark> | <mark>Distribuye fragmentos horizontales entre distintos nodos.</mark> |
| <mark>Replicación</mark> | <mark>Mantiene varias copias para mejorar disponibilidad o repartir consultas de lectura.</mark> |

![Comparación con datos de ejemplo: partición horizontal por filas, vertical por columnas conservando clave y replicación de la tabla completa.](../../recursos/imagenes/particion-horizontal-vertical-replicacion.svg)

<mark>En un clúster fragmentado de **MongoDB 8.0**, `mongos` recibe las peticiones del cliente y las dirige a los fragmentos. Los servidores de configuración conservan los metadatos de distribución y los fragmentos almacenan los datos en instancias `mongod`.</mark>

El **escalado vertical** aumenta los recursos de un nodo. El **escalado horizontal** aumenta el número de nodos. La **clave de partición** influye en el reparto de datos y de carga. Una copia de seguridad conserva estados anteriores recuperables. Si se borra un dato por error, la replicación puede propagar ese borrado.

### 8.2. Topologías y confirmación de las réplicas

| Topología | Cómo organiza las escrituras |
| --- | --- |
| <mark>Líder y seguidores</mark> | <mark>El líder recibe las escrituras y los seguidores incorporan los cambios.</mark> |
| <mark>Múltiples líderes</mark> | <mark>Varios nodos reciben escrituras. El sistema gestiona los conflictos.</mark> |
| <mark>Sin líder fijo</mark> | <mark>Las operaciones se coordinan entre réplicas según el mecanismo del gestor.</mark> |

<mark>En la **replicación síncrona**, se espera la confirmación de las réplicas exigidas antes de confirmar la operación al cliente.</mark> En la **asíncrona**, se puede confirmar al cliente mientras las réplicas aún tienen cambios pendientes. Si el primario falla, una réplica que se promociona puede carecer de escrituras que el cliente ya dio por confirmadas.

### 8.3. Consistencia distribuida y teorema CAP

| Propiedad | Significado |
| --- | --- |
| <mark>C (Consistency)</mark> | <mark>Las operaciones se comportan como si existiera una sola copia y respetan el orden temporal de las operaciones completadas. Esta garantía se denomina linealizabilidad.</mark> |
| <mark>A (Availability)</mark> | <mark>Cada solicitud de lectura o escritura que recibe un nodo activo obtiene respuesta, aunque haya una partición.</mark> |
| <mark>P (Partition tolerance)</mark> | <mark>El sistema funciona aunque varios grupos de nodos pierdan la comunicación entre sí.</mark> |

<mark>Según el <u>teorema CAP</u>, durante una partición de red resulta imposible garantizar a la vez la consistencia y la disponibilidad definidas en la tabla.</mark> Por ejemplo, si se cambia el saldo en una réplica y la otra queda incomunicada, esta puede seguir respondiendo con el saldo anterior o dejar de servir esa lectura para preservar la consistencia. En ACID, **consistencia** se refiere a las restricciones de la base de datos. En CAP describe lo que observan los clientes al acceder a los datos distribuidos.

### 8.4. Consistencia eventual, BASE y cuórum

<mark>Con **consistencia eventual**, las réplicas convergen si dejan de llegar escrituras y se pueden propagar las actualizaciones pendientes. **BASE** reúne tres ideas.</mark> Basically Available da prioridad a la disponibilidad. Soft State implica que el estado puede cambiar al propagarse una actualización. <mark>Eventually Consistent describe la convergencia eventual. Un sistema puede combinar transacciones ACID con replicación de consistencia eventual.</mark>

Un <mark>**cuórum** fija cuántas réplicas deben responder</mark>. Si hay <mark>**N** réplicas fijas, se piden **R** respuestas para leer y **W** para escribir</mark>. <mark>**R + W > N** garantiza que una lectura y una escritura compartan al menos una réplica</mark>. <mark>**2 × W > N** garantiza el solapamiento entre dos escrituras</mark>. La <mark>linealizabilidad requiere garantías adicionales del protocolo</mark>.

### 8.5. Confirmación distribuida en dos fases

<mark>La **confirmación en dos fases** (2PC, Two-Phase Commit) coordina una transacción en varios nodos.</mark>

1. Preparación. El coordinador pregunta a los participantes si pueden confirmar.
2. Decisión. Si todos aceptan, ordena confirmar. Si alguno rechaza, ordena revertir.

Un fallo del coordinador puede dejar a los participantes esperando la decisión. **2PC** coordina la decisión de confirmar o revertir. **2PL** regula cuándo se adquieren y liberan bloqueos.

## 9. Seguridad y operación

### 9.1. Protección y control de acceso

| Mecanismo | Qué protege o controla |
| --- | --- |
| <mark>Autenticación</mark> | <mark>Comprueba la identidad de la cuenta que se conecta.</mark> |
| <mark>Autorización</mark> | <mark>Determina qué datos y operaciones permite esa cuenta.</mark> |
| <mark>Roles</mark> | <mark>Agrupan privilegios para asignarlos a varias cuentas.</mark> |
| <mark>Vistas</mark> | <mark>Pueden limitar las filas y columnas visibles.</mark> |
| <mark>TLS (Transport Layer Security)</mark> | <mark>Cifra la conexión entre el cliente y el gestor.</mark> |
| <mark>Cifrado en reposo</mark> | <mark>Protege datos almacenados.</mark> |
| <mark>Auditoría</mark> | <mark>Registra operaciones para su revisión.</mark> |

<mark>El **principio de mínimo privilegio** asigna a cada cuenta solo los permisos necesarios.</mark>

### 9.2. Monitorización, disponibilidad y copias

| Tarea de administración | Qué se comprueba |
| --- | --- |
| <mark>Actividad y contención</mark> | <mark>Sesiones activas, consultas en curso y esperas por bloqueos. En PostgreSQL 17, la vista `pg_stat_activity` muestra la actividad actual de sus procesos.</mark> |
| <mark>Rendimiento y capacidad</mark> | <mark>Latencia de las consultas, uso de memoria, conexiones y espacio libre. En SQL Server 2022, Query Store permite revisar si una consulta se ralentizó después de un cambio de plan.</mark> |
| <mark>Disponibilidad</mark> | <mark>Estado de las réplicas y retraso respecto al primario. Redis Sentinel puede detectar la caída del primario y coordinar la promoción de una réplica en un despliegue sin Redis Cluster.</mark> |
| <mark>Copia y restauración</mark> | <mark>La copia conserva un estado recuperable de los datos. Una prueba de restauración permite comprobar que puede utilizarse y que los datos recuperados son coherentes.</mark> |

<mark>La **conmutación por fallo** (failover) transfiere el servicio a una réplica preparada para asumirlo. El registro de transacciones ayuda a recuperar el estado tras un fallo del motor.</mark> Las copias permiten restaurar un estado anterior, por ejemplo si se pierde el almacenamiento o se propaga un borrado a las réplicas. Las [tareas de administración](../bloque-04-sistemas-y-comunicaciones/tema-02.md#11-funciones-rendimiento-y-disponibilidad) y los [procedimientos de copia y recuperación](../bloque-04-sistemas-y-comunicaciones/tema-02.md#34-backup-y-recuperación-de-bases-de-datos) se desarrollan en el tema 2 del bloque IV.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [PostgreSQL — Estadísticas y actividad del servidor](https://www.postgresql.org/docs/current/monitoring-stats.html).
- [PostgreSQL 17 — Planificación y ejecución de consultas](https://www.postgresql.org/docs/17/query-path.html).
- [PostgreSQL 17 — Catálogo pg_class](https://www.postgresql.org/docs/17/catalog-pg-class.html).
- [PostgreSQL 17 — Método de acceso a tablas](https://www.postgresql.org/docs/17/runtime-config-client.html#GUC-DEFAULT-TABLE-ACCESS-METHOD).
- [PostgreSQL 17 — Archivos WAL](https://www.postgresql.org/docs/17/wal-internals.html).
- [PostgreSQL — Gestor objeto-relacional](https://www.postgresql.org/about/).
- [PostgreSQL — PL/pgSQL](https://www.postgresql.org/docs/current/plpgsql-overview.html).
- [PostgreSQL — Definición de datos y restricciones](https://www.postgresql.org/docs/current/ddl.html).
- [PostgreSQL — Control de concurrencia y MVCC](https://www.postgresql.org/docs/current/mvcc.html).
- [PostgreSQL — Niveles de aislamiento de transacciones](https://www.postgresql.org/docs/17/transaction-iso.html).
- [PostgreSQL — Tipos de índices](https://www.postgresql.org/docs/current/indexes-types.html).
- [PostgreSQL — Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html).
- [SQLite — Arquitectura](https://www.sqlite.org/arch.html).
- [SQLite — Rama 3.50](https://www.sqlite.org/releaselog/3_50_0.html).
- [SQLite — Máquina virtual VDBE](https://www.sqlite.org/opcode.html).
- [H2 — Características y modos de funcionamiento](https://h2database.com/html/features.html).
- [H2 — Historial de versiones](https://h2database.com/html/changelog.html).
- [H2 — MVStore](https://h2database.com/html/mvstore.html).
- [Oracle Database — Instancia de base de datos](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/oracle-database-instance.html).
- [Oracle Database 19c — Arquitectura de procesos](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/process-architecture.html).
- [Oracle Database 19c — Arquitectura de memoria](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/memory-architecture.html).
- [Oracle Database — Object-Relational Developer's Guide](https://docs.oracle.com/database/121/ADOBJ/toc.htm).
- [ObjectDB — Manual](https://www.objectdb.com/java/jpa).
- [ObjectDB — Versiones](https://www.objectdb.com/download).
- [GemTalk Systems — GemStone/S](https://gemtalksystems.com/products/gs64/).
- [GemStone/S 64 Bit 3.7 — Guía de administración](https://docs.gemtalksystems.com/GemStone64/3.7.x/GS64-SysAdminGuide-3.7.pdf).
- [MongoDB — Modelado de datos](https://www.mongodb.com/docs/manual/data-modeling/).
- [MongoDB — Validación de esquema](https://www.mongodb.com/docs/manual/core/schema-validation/).
- [MongoDB — Transacciones](https://www.mongodb.com/docs/manual/core/transactions/).
- [MongoDB 8.0 — Motor WiredTiger](https://www.mongodb.com/docs/v8.0/core/wiredtiger/).
- [MongoDB 8.0 — Componentes de un clúster fragmentado](https://www.mongodb.com/docs/v8.0/core/sharded-cluster-components/).
- [Redis — Tipos de datos](https://redis.io/docs/latest/develop/data-types/).
- [Apache Cassandra — Arquitectura y técnicas de distribución](https://cassandra.apache.org/doc/latest/cassandra/architecture/overview.html).
- [Apache Cassandra — Modelo de datos](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/intro.html).
- [Apache Cassandra — Replicación y niveles de consistencia](https://cassandra.apache.org/doc/stable/cassandra/architecture/dynamo.html).
- [Apache HBase — Documentación de referencia](https://hbase.apache.org/book.html).
- [Apache HBase — Ramas y requisitos](https://hbase.apache.org/docs/configuration/basic-prerequisites/).
- [Neo4j — Conceptos de bases de datos de grafos](https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/).
- [Neo4j — Versión 5.26 LTS](https://neo4j.com/blog/developer/neo4j-v5-lts-evolution/).
- [W3C — RDF 1.1 Concepts and Abstract Syntax](https://www.w3.org/TR/rdf11-concepts/).
- [W3C — SPARQL 1.1 Overview](https://www.w3.org/TR/sparql11-overview/).
- [MongoDB — Documentos e identificadores](https://www.mongodb.com/docs/manual/core/document/).
- [Apache CouchDB — Rama 3.4](https://docs.couchdb.org/en/stable/whatsnew/3.4.html).
- [Amazon DynamoDB — Guía del desarrollador](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html).
- [Google Cloud — Bigtable](https://cloud.google.com/bigtable/docs/overview).
- [Microsoft Learn — Referencia de Transact-SQL](https://learn.microsoft.com/en-us/sql/t-sql/language-reference).
- [Microsoft — Versiones de SQL Server](https://support.microsoft.com/en-us/servicing/sql/kb321185-download-and-install-latest-updates).
- [Microsoft Learn — Supervisión del rendimiento con Query Store](https://learn.microsoft.com/en-us/sql/relational-databases/performance/monitoring-performance-by-using-the-query-store?view=sql-server-ver16).
- [IBM — Versiones de Db2](https://www.ibm.com/docs/es/db2/11.5.x?topic=database-db2-eos-dates).
- [Firebird — Rama 5.0](https://firebirdsql.org/en/firebird-5-0/).
- [MySQL — Métodos de bloqueo interno](https://dev.mysql.com/doc/refman/8.0/en/internal-locking.html).
- [MySQL — Motores de almacenamiento](https://dev.mysql.com/doc/refman/8.4/en/storage-engines.html).
- [MySQL 8.4 — Búfer de InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-buffer-pool.html).
- [MariaDB — Rama 11.4](https://mariadb.com/docs/release-notes/community-server/11.4/what-is-mariadb-114).
- [MariaDB — Motor Aria](https://mariadb.com/docs/server/server-usage/storage-engines/aria/aria-storage-engine).
- [Redis — Persistencia RDB y AOF](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).
- [Redis — Novedades de la versión 8.0](https://redis.io/docs/latest/develop/whats-new/8-0/).
- [Redis — Alta disponibilidad con Sentinel](https://redis.io/docs/latest/operate/oss_and_stack/management/sentinel/).
- [Apache Cassandra — Motor de almacenamiento](https://cassandra.apache.org/doc/stable/cassandra/architecture/storage-engine.html).
- [ODMG — Estándar de persistencia de objetos](https://www.odbms.org/odmg-standard/reading-room/odmg-2-0-a-standard-for-object-storage/).
- [InfluxData — Documentación de InfluxDB](https://docs.influxdata.com/).
- [Elastic — Documentación de Elasticsearch](https://www.elastic.co/docs/products/elasticsearch).
- [Qdrant — Arquitectura y modelo de datos](https://qdrant.tech/documentation/overview/).
- [ArangoDB — Modelos de datos](https://docs.arango.ai/arangodb/stable/concepts/data-models/).
- [MIT — Gilbert y Lynch, Perspectives on the CAP Theorem](https://dspace.mit.edu/entities/publication/dfcb6512-af44-4fc9-8e8b-1a8f28f1b53a).
- [HyperSQL: documentación oficial](https://hsqldb.org/doc/).
- [AWS: Amazon Aurora](https://docs.aws.amazon.com/es_es/AmazonRDS/latest/AuroraUserGuide/CHAP_AuroraOverview.html).
- [Matisse — Características del gestor de objetos](https://www.matisse.com/product_information/).
- [JanusGraph — Base de datos de grafos distribuida](https://janusgraph.org/).
