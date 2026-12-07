# Tema 5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes.

**Bloque II. Tecnología básica**

## 1. Bases de datos y sistemas de gestión

### 1.1. Concepto y finalidad

Una <u>base de datos</u> es un conjunto organizado de datos relacionados para una finalidad. El <u>sistema de gestión de bases de datos</u> (SGBD o DBMS, Database Management System) permite definir, almacenar, consultar, modificar y proteger esos datos.

| Elemento | Función |
| --- | --- |
| Base de datos | Datos y estructuras persistentes. |
| SGBD | Gestión, acceso, integridad y recuperación de los datos. |
| Aplicación | Implementación de funciones y reglas de negocio utilizando el SGBD. |
| Esquema | Descripción de estructuras, tipos, relaciones y restricciones. |
| Instancia de datos | Contenido de la base de datos en un momento determinado. |
| Metadatos | Información que describe los datos y sus estructuras. |

Sistema de bases de datos: SGBD, bases de datos, aplicaciones, usuarios, hardware y procedimientos. Un fichero aislado no implica gestión mediante SGBD.

### 1.2. Características y objetivos

| Característica | Finalidad |
| --- | --- |
| Persistencia | Conservar la información más allá de la ejecución de la aplicación. |
| Independencia de datos | Reducir la dependencia entre aplicaciones y organización del almacenamiento. |
| Integridad | Mantener reglas y restricciones aplicables a los datos. |
| Acceso concurrente | Coordinar el trabajo de múltiples usuarios y procesos. |
| Seguridad | Identificar, autenticar y autorizar accesos. |
| Recuperación | Restablecer un estado coherente tras errores y fallos. |
| Gestión de redundancia | Evitar duplicaciones innecesarias o controlar las intencionadas. |
| Eficiencia | Optimizar el acceso y el uso de recursos. |

Ficheros tradicionales: estructuras, formatos y accesos propios de cada aplicación. SGBD: centraliza funciones y facilita compartir datos, con costes de instalación, administración y recursos.

### 1.3. Clasificación de los SGBD

Clasificación según modelo lógico, distribución, ubicación de ejecución o carga de trabajo; criterios combinables.

| Modelo lógico | Organización característica |
| --- | --- |
| Jerárquico | Árbol de registros y relaciones padre-hijo. |
| En red | Registros conectados mediante relaciones navegables. |
| Relacional | Relaciones representadas mediante tablas. |
| Orientado a objetos | Objetos persistentes con identidad y referencias. |
| Objeto-relacional | Modelo relacional ampliado con tipos complejos y características de objetos. |
| NoSQL | Familia de modelos no limitados a la estructura relacional clásica. |
| Multimodelo | Admite varios modelos lógicos dentro de un mismo sistema. |

Jerárquico (IBM IMS) y en red (modelo CODASYL, Conference on Data Systems Languages): antecedentes históricos. NoSQL: varios modelos, no implica ausencia de SQL, esquemas ni transacciones.

Según su carga de trabajo, los gestores pueden orientarse a transacciones operativas (OLTP) o al análisis de datos (OLAP).

## 2. Arquitectura y componentes de los SGBD

### 2.1. Arquitectura de tres niveles

La arquitectura ANSI/SPARC distingue tres niveles de abstracción de datos.

| Nivel | Descripción |
| --- | --- |
| Externo | Representaciones parciales adaptadas a usuarios o aplicaciones. |
| Conceptual | Descripción lógica global de la base de datos y sus restricciones. |
| Interno | Organización física de los datos, estructuras de acceso y almacenamiento. |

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

<u>Independencia física</u>: modificar estructuras internas (p. ej., añadir índice) sin cambiar el esquema lógico. <u>Independencia lógica</u>: modificar esquema conceptual manteniendo interfaces externas compatibles (p. ej., vistas). Interfaces incompatibles pueden exigir cambios en aplicaciones.

### 2.2. Componentes internos

| Componente | Función principal |
| --- | --- |
| Analizador de consultas | Comprueba sintaxis y referencias a objetos del esquema. |
| Optimizador | Selecciona un plan de ejecución mediante reglas y estimaciones de costes. |
| Motor de ejecución | Ejecuta las operaciones del plan. |
| Gestor de almacenamiento | Organiza páginas, registros, ficheros e índices. |
| Gestor de búferes | Mantiene páginas de datos en memoria y coordina su lectura y escritura. |
| Gestor de transacciones | Coordina el inicio, confirmación y reversión de operaciones. |
| Control de concurrencia | Regula el acceso simultáneo a los datos. |
| Gestor de recuperación | Utiliza mecanismos de registro y restauración para conservar la coherencia. |
| Catálogo (diccionario de datos) | Almacena metadatos, restricciones, permisos y estadísticas. |
| Control de acceso | Comprueba la autorización de las operaciones solicitadas. |

**Arquitectura funcional simplificada**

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
    A["Usuarios y aplicaciones"] --> B["Procesador de consultas"]
    B --> C["Analizador y optimizador"]
    C --> D["Motor de ejecución"]
    D --> E["Gestor de transacciones"]
    E --> F["Gestor de almacenamiento"]
    F --> G[("Datos e índices")]
    F --> H[("Registro de recuperación")]
    C --> I[("Catálogo y estadísticas")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F categoria;
    class G,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Componentes lógicos, no necesariamente procesos separados. Autorización e integridad según implementación. Optimización: cardinalidad, distribución de valores e índices disponibles.

### 2.3. Procesamiento de consultas

Etapas de una consulta declarativa:

1. Recepción de la solicitud y comprobación de la sesión.
2. Análisis sintáctico y semántico: identificación de tablas, atributos, tipos y permisos.
3. Transformación en una representación lógica.
4. Optimización: comparación de alternativas de acceso y combinación de datos.
5. Ejecución del plan mediante el motor y las estructuras de almacenamiento.
6. Entrega del resultado o del estado de la operación.

Plan: recorrido completo, índice, ordenación y algoritmos de reunión. Coste según filas estimadas y otros factores; un índice no siempre mejora el acceso secuencial.

### 2.4. Lenguajes e interfaces

<u>SQL</u> (Structured Query Language, lenguaje de consulta estructurado): definición y manipulación relacional. NoSQL: API, lenguajes propios o interfaces compatibles con SQL.

| Categoría habitual | Finalidad | Operaciones representativas |
| --- | --- | --- |
| DDL (Data Definition Language) | Definición de estructuras. | `CREATE`, `ALTER`, `DROP` |
| DML (Data Manipulation Language) | Manipulación de datos. | `INSERT`, `UPDATE`, `DELETE` |
| DQL (Data Query Language) | Consulta de datos. | `SELECT` |
| DCL (Data Control Language) | Control de privilegios. | `GRANT`, `REVOKE` |
| TCL (Transaction Control Language) | Control de transacciones. | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

DQL y TCL: categorías de uso frecuente, según documentación; `SELECT` también pertenece a DML en sentido amplio.

ODBC (Open Database Connectivity) y JDBC (Java Database Connectivity): interfaces de acceso mediante controladores que adaptan llamadas al protocolo y operaciones del gestor. ADO.NET: acceso a datos en .NET. Pool de conexiones: reutiliza conexiones y controla concurrencia.

### 2.5. Arquitecturas de despliegue

| Arquitectura | Características |
| --- | --- |
| Embebida | Motor integrado en la aplicación; puede acceder directamente a un fichero de base de datos. |
| Cliente/servidor | Un servidor gestiona los datos y los clientes envían solicitudes mediante una interfaz o protocolo. |
| Centralizada | Una instalación principal concentra la gestión de los datos. |
| Distribuida | Los datos o servicios se reparten entre distintos nodos coordinados. |
| Gestionada en la nube | El servicio proporciona infraestructura y parte de la operación según el contrato. |

Embebido: SQLite. Cliente/servidor: PostgreSQL, MySQL, MariaDB, Oracle Database y Microsoft SQL Server; en un equipo o infraestructura distribuida.

## 3. Sistemas de gestión de bases de datos relacionales

SQL Server Machine Learning Services: ejecución de Python y R junto a datos relacionales para análisis y aprendizaje automático. Desde SQL Server 2022, entornos de ejecución instalados por separado.

| Paquete | Finalidad |
| --- | --- |
| RevoScaleR | Funciones R de transformación, análisis y modelado escalables, con contextos de ejecución remotos. |
| revoscalepy | Funciones de análisis escalable para Python. |
| MicrosoftML | Algoritmos adicionales de aprendizaje automático para R en versiones históricas compatibles. |
| sqlrutils | Integración de scripts R en procedimientos almacenados en versiones históricas compatibles. |

La disponibilidad de estos paquetes depende de la versión de SQL Server y del entorno R o Python instalado.

### 3.1. Modelo relacional

Modelo relacional (Edgar F. Codd, 1970): relaciones definidas sobre dominios. Una <u>relación</u> matemática es un conjunto de tuplas sin orden inherente; las tablas son su representación habitual.

| Término | Significado |
| --- | --- |
| Relación | Conjunto de tuplas con una estructura común. |
| Atributo | Propiedad identificada por un nombre y asociada a un dominio. |
| Tupla | Conjunto de valores correspondiente a una ocurrencia. |
| Dominio | Conjunto de valores admisibles para un atributo. |
| Grado | Número de atributos de una relación. |
| Cardinalidad | Número de tuplas de una relación en un estado dado. |

SQL admite duplicados si no hay restricciones que los impidan; las consultas pueden producir multiplicidades. Sin orden garantizado por disposición física: solicitarlo con `ORDER BY`.

Las [reglas de Codd](../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd) describen las propiedades de un gestor relacional. Entre ellas están representar la información como valores en tablas, consultar los metadatos mediante el mismo lenguaje y separar la organización física de la vista lógica de los datos.

### 3.2. Claves y restricciones

| Tipo de clave | Características |
| --- | --- |
| Superclave | Conjunto de atributos que identifica de manera única una tupla. |
| Clave candidata | Superclave mínima: ninguno de sus atributos puede eliminarse manteniendo la identificación. |
| Clave primaria (PK) | Clave candidata elegida como identificador principal. |
| Clave alternativa | Clave candidata no elegida como primaria. |
| Clave compuesta | Clave integrada por más de un atributo. |
| Clave foránea (FK) | Atributo o conjunto de atributos que referencia una clave admisible de otra relación o de la misma. |
| Clave natural | Identificador con significado en el dominio de aplicación. |
| Clave artificial o sustituta | Identificador generado sin depender de un atributo de negocio. |

Por ejemplo, `empleado.departamento_id` referencia `departamento.id`. Varios empleados pueden compartir departamento. Si la pertenencia es obligatoria, la clave foránea no admite nulos; no puede contener una referencia a un departamento inexistente.

<u>Integridad de entidad</u>: PK única y no nula. Referencial: referencias no nulas satisfacen la relación declarada. Dominio: tipo y restricciones de valores. Reglas de negocio: restricciones adicionales.

| Restricción SQL | Finalidad |
| --- | --- |
| `PRIMARY KEY` | Identidad única y no nula. |
| `FOREIGN KEY` | Integridad referencial. |
| `UNIQUE` | Unicidad según las reglas del gestor respecto a valores nulos. |
| `NOT NULL` | Prohibición del valor nulo. |
| `CHECK` | Condición que debe satisfacer el dato según la semántica SQL. |

`NULL`: valor desconocido o no aplicable, distinto de 0, cadena vacía y falso. Comparaciones ordinarias pueden dar desconocido; comprobar con `IS NULL` / `IS NOT NULL`.

### 3.3. Tablas, vistas y relaciones entre datos

Tabla base: datos gestionados. <u>Vista</u> ordinaria: consulta, sin almacenar necesariamente resultados propios. Materializada: almacena resultado y requiere actualización o refresco según gestor.

Los gestores aplican las restricciones y permiten consultar datos de varias tablas.

### 3.4. Características de los gestores relacionales

- Esquema explícito de tablas, tipos y restricciones.
- Operaciones declarativas de consulta y transformación.
- Mecanismos de integridad y control de transacciones.
- Separación entre representación lógica y almacenamiento físico.
- Posibilidad de combinar datos mediante operaciones relacionales.
- Administración de privilegios, vistas y mecanismos de acceso.

Usos: expedientes, nóminas, inventarios, contabilidad; estructuras definidas y relaciones coherentes. Normalización: reduce redundancias y anomalías; desnormalización controlada según carga.

| Gestor | Característica representativa |
| --- | --- |
| PostgreSQL | SGBD objeto-relacional con tipos extensibles. |
| MySQL | SGBD relacional con motores de almacenamiento: InnoDB (ACID, bloqueo de filas, FK); MyISAM (sin transacciones ni FK, bloqueo de tablas). |
| MariaDB | SGBD relacional derivado históricamente de MySQL. |
| Oracle Database | SGBD relacional con capacidades objeto-relacionales y otras extensiones. |
| Microsoft SQL Server | SGBD relacional con dialecto Transact-SQL. |
| SQLite | Motor relacional embebido, sin servidor independiente obligatorio. |
| IBM Db2 / Informix | Gestores relacionales de IBM. |
| Firebird | SGBD relacional de código abierto. |

Las extensiones de SQL, los tipos, la gestión de concurrencia y los niveles de aislamiento disponibles dependen de cada producto y versión.

**Herramientas de administración de gestores relacionales**

| Gestor | Comando o herramienta | Finalidad |
| --- | --- | --- |
| PostgreSQL | `psql -h servidor -U usuario -d bd` | Conexión mediante cliente de consola; `\l` lista bases de datos y `\dt` tablas. |
| PostgreSQL | `pg_ctl status -D directorio` | Estado de una instancia; `start`, `stop` y `restart` gestionan el servidor. |
| PostgreSQL | `pg_dump -Fc bd` / `pg_restore -d bd copia.dump` | Exportación lógica en formato personalizado y restauración del archivo correspondiente. |
| PostgreSQL | `VACUUM` / `ANALYZE` | Recuperación de espacio reutilizable y actualización de estadísticas del optimizador, respectivamente. |
| MySQL / MariaDB | `mysql -h servidor -u usuario -p` / `mariadb` | Cliente de consola; `SHOW DATABASES`, `SHOW TABLES`, `SHOW PROCESSLIST`: bases, tablas y sesiones. |
| MySQL / MariaDB | `mysqladmin` / `mariadb-admin` | Administración del servidor: `ping`, `status`, entre otras operaciones. |
| MySQL / MariaDB | `mysqldump` / `mariadb-dump` | Exportación lógica; `--databases` selecciona bases de datos, `--single-transaction` permite una instantánea coherente para tablas transaccionales bajo las condiciones aplicables. |
| Oracle | SQL*Plus (`sqlplus`) | Cliente de comandos SQL y PL/SQL. |
| Oracle | RMAN (Recovery Manager) | Copia, restauración y recuperación física; `BACKUP`, `RESTORE`, `RECOVER`. |
| Oracle | `expdp` / `impdp` | Oracle Data Pump: exportación e importación lógica; `DIRECTORY`, `DUMPFILE`, `SCHEMAS`. |
| SQL Server | `sqlcmd -S servidor -d bd -E` | Cliente de consola; `-E` usa autenticación integrada cuando es compatible. |
| SQL Server | `BACKUP DATABASE` / `RESTORE DATABASE` | Copia y restauración de bases de datos mediante T-SQL. |
| SQL Server | `DBCC CHECKDB` | Comprobación de integridad lógica y física. |
| SQLite | `sqlite3 bd.db` | Cliente de consola; `.tables`, `.schema` y `.backup archivo` consultan tablas, esquema y realizan una copia. |
| IBM Db2 | `db2` | Procesador de línea de comandos (CLP); `LIST DATABASE DIRECTORY` consulta el catálogo local de bases. |
| Firebird | `isql` / `gbak` | Cliente SQL y herramienta de copia/restauración. |

Las operaciones de modificación, parada, copia y restauración requieren los privilegios y condiciones de cada gestor.

## 4. Transacciones, integridad y concurrencia

### 4.1. Transacciones y propiedades ACID

Una <u>transacción</u> es una unidad lógica de trabajo de una o varias operaciones, con las garantías de su modelo transaccional.

| Propiedad ACID | Significado |
| --- | --- |
| Atomicidad (Atomicity) | Las operaciones de la transacción se aplican como una unidad o se revierten. |
| Consistencia (Consistency) | Una transacción correcta transforma un estado válido en otro válido respecto a las restricciones. |
| Aislamiento (Isolation) | Controla los efectos de la ejecución concurrente según las garantías ofrecidas. |
| Durabilidad (Durability) | Los cambios confirmados sobreviven a los fallos cubiertos por la configuración de persistencia. |

Consistencia ACID ≠ consistencia inmediata entre réplicas; no valida reglas de negocio mal definidas.

| Situación | Propiedad principal |
| --- | --- |
| Una transferencia modifica dos cuentas o no modifica ninguna. | Atomicidad. |
| Una transferencia conserva las restricciones de saldo definidas. | Consistencia. |
| Dos transferencias concurrentes no producen anomalías incompatibles con el aislamiento configurado. | Aislamiento. |
| Una transferencia confirmada permanece recuperable tras un fallo cubierto por la configuración del gestor. | Durabilidad. |

Durabilidad: no cubre pérdida de todos los soportes sin copias recuperables.

Inicio → operaciones → COMMIT (confirmación) o ROLLBACK (reversión).

Un error puede exigir revertir una operación o toda la transacción según gestor. `SAVEPOINT` marca un punto de la transacción; `ROLLBACK TO SAVEPOINT` revierte los cambios posteriores, sin terminarla.

### 4.2. Ejemplo de transferencia

Transferencia de 30 unidades: cargo y abono en una única transacción.

| Estado | Cuenta A | Cuenta B | Total |
| --- | --- | --- | --- |
| Inicial | 100 | 50 | 150 |
| Confirmación | 70 | 80 | 150 |
| Reversión | 100 | 50 | 150 |

Si falla una operación, revertir la transferencia. Coordinar comprobación de saldo y modificación para evitar gastos concurrentes de los mismos recursos.

### 4.3. Anomalías de concurrencia

| Anomalía | Descripción |
| --- | --- |
| Lectura sucia (dirty read) | Una transacción lee cambios de otra todavía no confirmados. |
| Lectura no repetible | Dos lecturas de una misma fila devuelven valores diferentes tras una modificación concurrente confirmada. |
| Lectura fantasma | Una consulta repetida por una condición obtiene un conjunto diferente de filas debido a operaciones concurrentes. |
| Actualización perdida | Un cambio sobrescribe otro sin incorporar su efecto. |
| Anomalía de serialización | El resultado concurrente no equivale a ningún orden serial de las transacciones. |

La lectura no repetible se aprecia al volver a leer una fila concreta: el importe de una factura cambia de 100 a 120. La lectura fantasma se aprecia al repetir un filtro: aparece una factura nueva en el listado de las pendientes. En ambos ejemplos otra transacción ha confirmado el cambio entre las dos lecturas.

En una actualización perdida, dos procesos leen un saldo de 100. Uno calcula un nuevo saldo de 90 y otro, de 80. Si ambos escriben sus resultados y el segundo sobrescribe al primero, quedan 80 en vez de 70. Se evita con mecanismos como la sincronización, la detección de conflictos o una actualización atómica apropiada.

### 4.4. Niveles de aislamiento

Garantías mínimas del estándar SQL; cada implementación puede ofrecer garantías superiores.

| Nivel | Lectura sucia | Lectura no repetible | Fantasmas |
| --- | --- | --- | --- |
| Read Uncommitted | Puede ocurrir | Puede ocurrir | Puede ocurrir |
| Read Committed | No | Puede ocurrir | Puede ocurrir |
| Repeatable Read | No | No | Puede ocurrir |
| Serializable | No | No | No |

Serializable: efecto equivalente a alguna ejecución serial de transacciones confirmadas; posibles abortos y reintentos. Repeatable Read no garantiza serialización. PostgreSQL: Read Uncommitted equivale a Read Committed; Repeatable Read evita fantasmas, pero admite otras anomalías de serialización.

### 4.5. Bloqueos, versiones y control de conflictos

<u>Bloqueo</u>: limita acceso concurrente a filas, páginas, tablas u otros recursos. Compartido: lecturas compatibles; exclusivo: impide accesos incompatibles.

| Mecanismo | Característica |
| --- | --- |
| Bloqueo pesimista | Reserva recursos o excluye operaciones incompatibles antes de realizar cambios. |
| Control optimista | Comprueba conflictos, normalmente mediante una versión o validación antes de confirmar. |
| MVCC (Multiversion Concurrency Control) | Mantiene versiones de datos para que las lecturas utilicen una visión coherente según el nivel de aislamiento. |
| Bloqueo en dos fases (2PL) | En su forma básica, separa una fase de adquisición de bloqueos y otra de liberación sin nuevas adquisiciones. |

MVCC reduce contención entre lectores y escritores, no elimina bloqueos ni conflictos. Libera versiones innecesarias; un conflicto puede exigir abortar.

<u>Interbloqueo</u> (deadlock): espera circular. T1 retiene A y espera B; T2 retiene B y espera A. El gestor puede detectar el ciclo y abortar una transacción; orden coherente de adquisición reduce interbloqueos.

### 4.6. Registro y recuperación

WAL (Write-Ahead Logging): persistir la información de registro necesaria antes de escribir las páginas de datos correspondientes.

| Concepto | Función |
| --- | --- |
| Log o diario | Registra cambios y eventos necesarios para recuperación. |
| Undo | Revierte los efectos que no deben conservarse, cuando el mecanismo lo requiere. |
| Redo | Reaplica cambios necesarios para reconstruir el estado confirmado. |
| Checkpoint | Establece un punto de referencia que limita parte del trabajo de recuperación. |

Undo, redo y checkpoints según motor. Registro de transacciones ≠ copia de seguridad.

## 5. Almacenamiento e índices

### 5.1. Organización física

Almacenamiento paginado: registros en páginas o bloques de tamaño determinado. Búfer en memoria: reduce E/S. Página sucia: modificada y pendiente de escritura.

| Estructura | Función |
| --- | --- |
| Registro | Representación física de una unidad de datos. |
| Página | Unidad habitual de gestión de almacenamiento y caché. |
| Fichero o segmento | Conjunto de páginas asignadas a estructuras del gestor. |
| Tablespace | Agrupación lógica de almacenamiento, cuando existe en el producto. |
| Buffer pool | Región de memoria que conserva páginas utilizadas. |

Esquema lógico ≠ orden físico. Almacenamiento por filas o columnas.

| Organización | Ventaja habitual | Uso representativo |
| --- | --- | --- |
| Por filas | Recuperar o modificar varios atributos de un registro. | Operaciones transaccionales. |
| Por columnas | Leer pocos atributos de muchas filas y favorecer la compresión de valores similares. | Consultas analíticas. |

Columnar analítico: técnica física; NoSQL de columnas anchas: modelo lógico.

### 5.2. Índices y estructuras de acceso

<u>Índice</u>: estructura auxiliar de acceso por uno o varios atributos. Consume espacio y puede encarecer inserciones, modificaciones y eliminaciones.

| Tipo de índice | Utilidad |
| --- | --- |
| Árbol B/B+ | Búsqueda por igualdad, intervalos y acceso ordenado. |
| Hash | Búsqueda por igualdad de claves; no proporciona un orden útil para rangos. |
| Bitmap | Representación mediante mapas de bits; puede ser útil en determinadas cargas analíticas. |
| Invertido | Relaciona términos o elementos con los documentos o registros que los contienen. |
| Espacial | Acelera búsquedas geométricas o de proximidad según el método. |
| Vectorial | Facilita búsquedas por similitud de representaciones numéricas. |

Tipos y garantías según producto. Índice único: impone unicidad según gestor; ordinario: no implica restricción de integridad.

| Clasificación | Característica |
| --- | --- |
| Primario | Asociado a la clave u orden principal, según el convenio. |
| Secundario | Acceso alternativo por otros atributos; puede haber varios. |
| Agrupado (clustered) | Los datos se organizan por la clave del índice; un orden de agrupación principal por tabla. |
| No agrupado (nonclustered) | Estructura separada con referencias a filas. |

PostgreSQL: B-tree (igualdad y rangos), Hash (igualdad), GiST (Generalized Search Tree, búsquedas extensibles, p. ej., espaciales), SP-GiST (Space-Partitioned GiST, partición del espacio), GIN (Generalized Inverted Index, arrays, JSONB y texto), BRIN (Block Range Index, resúmenes de rangos de bloques).

### 5.3. Árbol B+ y acceso por rangos

Árbol B+: búsqueda equilibrada multivía. Nodos internos: claves separadoras; hojas: datos o referencias, normalmente enlazadas para recorridos ordenados.

Búsqueda de 40 con separadores 30 y 60: elegir la hoja del intervalo 30 ≤ clave < 60. Rango 40–70: localizar inicio y seguir hojas sucesivas.

Índice compuesto: varias columnas; utilidad según orden de atributos, condiciones y método. <u>Selectividad</u>: proporción de filas que satisfacen una condición; pocas filas suelen favorecer el índice, según distribución y localización.

![Árbol B+ simplificado con claves separadoras 20 y 40, hojas enlazadas y búsqueda del rango de 20 a 45.](../../recursos/imagenes/arbol-bplus-rangos.svg)

### 5.4. Almacenamiento basado en registros y árboles LSM

Un árbol LSM (Log-Structured Merge-tree) agrupa escrituras en memoria y después las traslada a ficheros persistentes ordenados. La estructura en memoria se denomina Memtable y los ficheros ordenados, SSTables. La compactación fusiona esos ficheros y elimina versiones obsoletas cuando procede. Un filtro de Bloom permite descartar ficheros que no contienen una clave; puede producir falsos positivos, pero no falsos negativos en condiciones normales.

Los árboles B+ facilitan las búsquedas ordenadas y por rangos. Los LSM favorecen cargas con numerosas escrituras. Ambos son estructuras internas de almacenamiento, no modelos lógicos de bases de datos.

## 6. Sistemas orientados a objetos y objeto-relacionales

### 6.1. Bases de datos orientadas a objetos

<u>SGBD orientado a objetos</u> (SGBDOO u OODBMS, Object-Oriented Database Management System): objetos persistentes, relaciones y estructuras complejas sin descomposición obligatoria en tablas.

| Concepto | Función |
| --- | --- |
| Identidad de objeto (OID) | Identificador generado por el sistema, independiente del estado e inmutable durante la vida del objeto; distingue objetos incluso con los mismos valores. |
| Estado | Valores de sus atributos. |
| Comportamiento | Operaciones o métodos asociados al tipo o clase, según el sistema. |
| Encapsulación | Agrupación del estado y comportamiento mediante interfaces definidas. |
| Herencia | Especialización y reutilización de características de tipos. |
| Polimorfismo | Utilización de interfaces comunes con comportamientos especializados. |
| Referencias | Vínculos entre objetos persistentes. |
| Persistencia | Conservación de objetos más allá de la ejecución del programa. |

Objeto: estructuras anidadas, colecciones y referencias. Valores iguales no implican identidad igual. OID ≠ dirección de memoria; persiste entre ejecuciones. Colecciones ODMG:

| Constructor | Características |
| --- | --- |
| Array | Colección ordenada con acceso por posición. |
| Lista (list) | Secuencia ordenada que admite repeticiones. |
| Conjunto (set) | Colección sin duplicados y sin orden posicional obligatorio. |
| Bolsa (bag) | Colección que admite duplicados sin exigir orden. |

Una columna del modelo relacional no es un constructor de colecciones del modelo de objetos. Las extensiones objeto-relacionales pueden incorporar tipos de colección.

### 6.2. Componentes y acceso a objetos persistentes

| Componente | Función |
| --- | --- |
| Gestor de objetos | Administra creación, identificación y acceso a objetos persistentes. |
| Esquema de tipos y clases | Describe atributos, relaciones y reglas aplicables. |
| Gestor de persistencia | Coordina la representación en almacenamiento y su recuperación. |
| Motor de consultas | Localiza objetos mediante criterios o recorridos de referencias. |
| Gestor de transacciones | Coordina modificaciones y concurrencia. |

Acceso navegacional (seguir referencias) o declarativo. ODMG (Object Data Management Group): especificaciones históricas no universales; ODL (Object Definition Language, definición de objetos), OQL (Object Query Language, consultas), OML (Object Manipulation Language, manipulación mediante lenguajes anfitriones), OIF (Object Interchange Format, intercambio de objetos).

Departamento: OID, nombre y referencias a empleados con sus propios OID y atributos. Cambiar nombre del departamento no exige cambiar referencias.

### 6.3. Modelo objeto-relacional y persistencia mediante ORM

<u>SGBD objeto-relacional</u> (ORDBMS, Object-Relational Database Management System): modelo relacional ampliado con tipos de usuario, colecciones y referencias. PostgreSQL y Oracle Database ofrecen extensiones distintas.

| Enfoque | Representación persistente |
| --- | --- |
| Relacional | Filas, atributos y claves. |
| Orientado a objetos | Objetos con identidad y referencias. |
| Objeto-relacional | Relaciones con extensiones para tipos y estructuras complejas. |
| ORM (Object-Relational Mapping) | Mapea objetos de una aplicación a estructuras de una base de datos relacional. |

ORM (p. ej., Hibernate): capa de persistencia que traduce operaciones y relaciones de objetos a estructuras relacionales; no convierte el gestor en SGBDOO.

Desajuste objeto-relacional (impedance mismatch): diferencias en identidad, relaciones, herencia, navegación y tipos. ORM facilita desarrollo, pero puede generar consultas ineficientes.

### 6.4. Ventajas, limitaciones y aplicaciones

SGBDOO: ingeniería, simulación y determinados sistemas de información geográfica; estructuras complejas y menos transformaciones entre aplicación y persistencia.

Limitaciones posibles: interoperabilidad, interfaces específicas, menor disponibilidad de herramientas y personal; según carga y producto. Ejemplos: ObjectDB, GemStone/S; históricos: Matisse (acceso SQL), db4o, ObjectStore, Versant.

## 7. Sistemas de gestión NoSQL

### 7.1. Concepto y características generales

NoSQL (Not Only SQL): modelos distintos del relacional clásico, frecuentemente orientados a distribución, estructuras variables o accesos especializados.

- Esquemas que pueden ser flexibles o específicos del modelo.
- Acceso adaptado a documentos, claves, columnas anchas o grafos.
- Posibilidad de partición y replicación en múltiples nodos.
- Modelado orientado a los patrones de acceso en muchos productos.
- Diferentes garantías de consistencia y transacciones según el gestor.

No todos los sistemas NoSQL son distribuidos ni todos renuncian a las transacciones ACID. Un esquema flexible no significa ausencia de estructura, validación o restricciones.

| Ventaja potencial | Limitación o coste asociado |
| --- | --- |
| Estructuras adaptadas a una aplicación y evolución flexible del esquema. | Las aplicaciones deben gestionar la evolución de los datos y sus reglas de validación. |
| Distribución y escalado horizontal. | Coordinación entre nodos, latencia de red y posibles conflictos. |
| Acceso eficiente según patrones de consulta concretos. | Las consultas ajenas a esos patrones pueden resultar costosas. |
| Agregación de datos relacionados. | Posible duplicación y necesidad de mantener coherencia entre agregados. |
| Interfaces especializadas. | Menor portabilidad entre productos y dependencia de sus API o lenguajes. |

Agregado: datos relacionados tratados como unidad (expediente con actuaciones); habitual en documentos y clave-valor. Atomicidad y transacciones entre agregados según gestor.

![Ejemplos visuales de almacenamiento clave-valor, documentos, columnas anchas y grafos usando datos ficticios.](../../recursos/imagenes/nosql-cuatro-modelos.svg)

### 7.2. Bases de datos clave-valor

<u>Clave-valor</u>: clave única en su ámbito, asociada a un valor; recuperar, crear, modificar o eliminar por clave.

| Clave | Valor |
| --- | --- |
| empleado:101 | Ana |
| empleado:102 | Luis |
| empleado:103 | Marta |

Valor: bytes o estructura gestionada. Redis: cadenas, hashes, listas, conjuntos y conjuntos ordenados. Posibles TTL (Time To Live, caducidad), persistencia y operaciones atómicas.

Redis: persistencia RDB (instantáneas de datos) y AOF (Append Only File, registro de escrituras); pueden combinarse. `SET clave valor EX 60`: caducidad de 60 segundos.

Usos: caché, sesiones, contadores, búsquedas directas. Consultas complejas por otros atributos: índices o mecanismos adicionales.

**Tipos de datos y operaciones en Redis**

| Tipo | Operaciones representativas |
| --- | --- |
| Cadena (string) | `SET`, `GET` |
| Conjunto (set) | `SADD`, `SMEMBERS` |
| Lista (list) | `LPUSH` inserta por la izquierda; `LRANGE clave inicio fin` recupera un intervalo de índices desde cero, ambos extremos inclusivos. |
| Hash | `HSET`, `HGET`, `HMGET`, `HGETALL` |
| Conjunto ordenado (sorted set) | `ZADD`, `ZRANGE` |

Ejemplo ilustrativo en redis-cli, con claves de práctica inicialmente inexistentes:

```text
SET ejemplo:empleado:101 Ana
GET ejemplo:empleado:101
HSET ejemplo:departamento:10 nombre Informatica
HGET ejemplo:departamento:10 nombre
```

Lecturas: `Ana` e `Informatica`. Hash Redis: campos bajo una clave, distinto de un índice hash. Conjunto ordenado: miembros con puntuaciones, p. ej., clasificaciones.

| Administración de Redis | Finalidad |
| --- | --- |
| `redis-cli -h servidor -p 6379` | Cliente de consola; selección de host y puerto. |
| `PING` / `INFO` | Comprobación de respuesta y estadísticas del servidor. |
| `DBSIZE` / `SCAN` | Número de claves de la base seleccionada y recorrido incremental de claves. |
| `TTL` / `EXPIRE clave segundos` | Consultar y establecer caducidad. |
| `SAVE` / `BGSAVE` | Generar instantánea RDB de forma síncrona o en segundo plano. |
| `BGREWRITEAOF` | Reescritura del AOF en segundo plano. |

### 7.3. Bases de datos documentales

<u>Base de datos documental</u>: documentos con campos, valores, anidamiento y colecciones; agrupados habitualmente en colecciones, estructura variable sujeta a validación.

**Documento JSON ilustrativo**

```json
{
    "id": 101,
    "nombre": "Ana",
    "departamento": {
        "id": 10,
        "nombre": "Informática"
    },
    "proyectos": ["Portal", "Inventario"]
}
```

JSON representa datos, no consulta ni necesariamente almacenamiento físico. MongoDB: BSON (Binary JSON), representación binaria con tipos adicionales; otros gestores admiten JSON u otros formatos.

Incrustación: recuperación conjunta, posible redundancia (nombre de departamento en empleados). Referencias: documentos separados. MongoDB: atomicidad por documento y transacciones multidocumento en configuraciones compatibles.

| Característica | Aplicación |
| --- | --- |
| Campos variables | Catálogos con atributos diferentes por producto. |
| Estructuras anidadas | Expedientes con datos agrupados. |
| Índices sobre campos | Consultas por atributos internos. |
| Validación de esquema | Control de tipos, campos y condiciones cuando se configura. |

**Operaciones documentales en MongoDB**

MongoDB: `_id` identifica documento; ObjectId generado habitualmente si falta. Colecciones ordinarias: índice único sobre `_id` por defecto; otros índices según consultas y restricciones.

| Operación en mongosh | Finalidad |
| --- | --- |
| `insertOne()` | Inserción de un documento. |
| `find()` | Consulta mediante filtro y proyección. |
| `updateOne()` | Modificación de un documento que satisface el filtro. |
| `deleteOne()` / `deleteMany()` | Eliminación de uno o varios documentos que satisfacen el filtro. |
| `createIndex()` | Creación de un índice. |

Consulta mongosh sobre `empleados` (101, 102 y 103 del apartado 3.2), con departamento anidado:

```javascript
db.empleados.find(
    { "departamento.id": 10 },
    { _id: 0, nombre: 1 }
).sort({ nombre: 1 }).limit(5)
```

Filtro: departamento 10; proyección: nombre, sin `_id`; orden por nombre, máximo cinco resultados. Resultado: Ana y Luis. `id` de aplicación y `_id` de MongoDB pueden ser campos distintos.

Inserción: creación implícita de colección ordinaria si no existe; validación, opciones e índices pueden exigir definición explícita.

| Administración de MongoDB | Finalidad |
| --- | --- |
| `mongosh` | Cliente interactivo; `show dbs`, `use bd`, `show collections`: bases visibles, selección de base y colecciones. |
| `db.stats()` / `db.serverStatus()` | Estadísticas de la base y del servidor. |
| `db.createCollection()` / `db.empleados.getIndexes()` | Creación explícita de colección y consulta de índices. |
| `mongodump --db bd --out carpeta` | Copia lógica en BSON mediante MongoDB Database Tools. |
| `mongorestore carpeta` | Restauración lógica desde el directorio de copia. |
| `mongostat` / `mongotop` | Estadísticas de actividad y tiempo dedicado a lecturas y escrituras por colección. |

### 7.4. Bases de datos de columnas anchas

<u>Columnas anchas</u> (wide-column stores): claves de fila/partición y agrupamientos de columnas según producto. Grandes volúmenes distribuidos y consultas previstas.

Cassandra: PK = clave de partición (ubicación lógica) + columnas de agrupación opcionales (clustering columns, orden dentro de partición). CQL (Cassandra Query Language): sintaxis similar a SQL, distinta semántica. En `PRIMARY KEY ((centro, equipo), instante)`, `(centro, equipo)` es la clave de partición compuesta e `instante` la columna de agrupación.

Ejemplo conceptual de una tabla de eventos por dispositivo:

| dispositivo_id (partición) | instante (agrupación) | estado |
| --- | --- | --- |
| 10 | 09:00 | activo |
| 10 | 09:05 | activo |
| 20 | 09:00 | inactivo |

Un instante identifica un evento por dispositivo. Consulta por dispositivo: eventos de su partición. Evitar particiones excesivas y concentración de carga.

HBase: claves de fila y familias de columnas, distintas de las columnas de agrupación de Cassandra.

| Concepto | Función en sistemas de columnas anchas |
| --- | --- |
| Keyspace (Cassandra) | Espacio de nombres que agrupa tablas y define opciones de replicación. |
| Clave de partición (Cassandra) | Determina el reparto de los datos entre nodos. |
| Columnas de agrupación (Cassandra) | Determinan el orden de las filas dentro de una partición. |
| Clave de fila (HBase) | Identifica la fila y permite organizar el acceso por intervalos de claves. |
| Familia de columnas (HBase) | Agrupa columnas relacionadas a efectos de configuración y almacenamiento. |
| Calificador y marca temporal (HBase) | Identifican una columna dentro de la familia y distinguen versiones de su valor. |

HBase: calificadores variables por fila. Cassandra: columnas declaradas en CQL; familias de columnas (denominación histórica) ≠ familias de HBase. Ambos pueden utilizar LSM.

| Administración de Cassandra y HBase | Finalidad |
| --- | --- |
| `cqlsh servidor 9042` | Cliente CQL de Cassandra; `DESCRIBE KEYSPACES`, `DESCRIBE TABLES` y `USE`: consulta y selección del esquema. |
| `CREATE KEYSPACE` | Crea un espacio de nombres con estrategia y parámetros de replicación. |
| `nodetool status` / `nodetool info` | Estado del clúster e información del nodo. |
| `nodetool repair` | Reparación antientropía para reconciliar réplicas. |
| `nodetool snapshot` | Instantánea de SSTables del nodo. |
| `hbase shell` | Consola de HBase; `list`, `describe` y `status`: tablas, esquema y estado. |
| `scan` / `get` (HBase) | Recorrido de filas y lectura de una fila por clave. |

### 7.5. Bases de datos de grafos

<u>Base de datos de grafos</u>: entidades y conexiones. Grafo de propiedades: nodos y relaciones con atributos; relaciones tipadas entre nodos.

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

Aristas: relaciones de dominio. Recorrido desde Ana: departamento y colaboradores del proyecto. Usos: redes, dependencias, relaciones complejas y recomendaciones.

Neo4j: grafo de propiedades, Cypher. `cypher-shell`: cliente de consola; `MATCH` recupera patrones, `CREATE` crea nodos o relaciones y `SHOW INDEXES` consulta índices. `neo4j-admin database dump` / `load`: exportación y carga de una base según versión y condiciones del producto. RDF (Resource Description Framework): tripletas sujeto-predicado-objeto, grafos de conocimiento, consultas SPARQL; modelo distinto.

**Algoritmos de análisis de grafos**

| Algoritmo | Finalidad |
| --- | --- |
| PageRank | Estimación de la importancia de los nodos a partir de sus relaciones y de la importancia de los nodos que enlazan con ellos. |
| Dijkstra | Cálculo de caminos de coste mínimo con pesos no negativos. |
| A* | Búsqueda de caminos guiada por una estimación heurística del coste restante. |
| Componentes fuertemente conexas | Identificación de grupos de nodos mutuamente alcanzables en un grafo dirigido; Tarjan es uno de los algoritmos posibles. |

Estos algoritmos se aplican, por ejemplo, al análisis de dependencias, rutas o redes de relaciones. La biblioteca Graph Data Science de Neo4j ofrece implementaciones de análisis de grafos.

### 7.6. Sistemas especializados y multimodelo

| Tipo | Características y aplicaciones |
| --- | --- |
| Series temporales | Optimización para datos asociados a instantes: métricas, sensores y monitorización. |
| Motores de búsqueda | Recuperación de información mediante estructuras como índices invertidos. |
| Bases de datos vectoriales | Almacenamiento y búsqueda por similitud de vectores. |
| Multimodelo | Integración de varios modelos de datos en un mismo motor. |

Bases vectoriales: embeddings y búsqueda por similitud coseno, distancia euclídea u otras métricas. ANN (Approximate Nearest Neighbor): búsqueda aproximada de vecinos, eficiencia a cambio de exhaustividad. También en gestores relacionales y documentales.

La búsqueda por similitud puede recuperar fragmentos pertinentes y aportarlos al contexto de un modelo generativo, como en la generación aumentada por recuperación (RAG).

## 8. Bases de datos distribuidas

### 8.1. Partición y replicación

Base distribuida: datos o servicios coordinados en varios nodos. <u>Partición</u>: divide datos en subconjuntos. <u>Replicación</u>: copias de un subconjunto en distintos nodos.

| Técnica | Finalidad |
| --- | --- |
| Partición horizontal | Distribuir filas, documentos u otras unidades de datos según una clave o criterio. |
| Partición vertical | Separar grupos de atributos conservando la relación entre ellos. |
| Sharding | Distribuir fragmentos de datos entre nodos o servidores. |
| Replicación | Mejorar disponibilidad, tolerancia a determinados fallos o capacidad de lectura. |

**Partición horizontal y replicación**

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
    A["Conjunto de datos"] --> B["Partición por clave"]
    B --> C["Fragmento A"]
    B --> D["Fragmento B"]
    C --> E[("Réplica A1")]
    C --> F[("Réplica A2")]
    D --> G[("Réplica B1")]
    D --> H[("Réplica B2")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F,G,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Técnicas complementarias. Réplica ≠ backup: errores pueden propagarse. Backup: estados recuperables separados de los cambios ordinarios.

Clave de partición: repartir datos y carga, evitar puntos calientes (hotspots). Hash: dispersión de claves; rangos: facilitan consultas ordenadas, según datos y consultas.

![Comparación con datos de ejemplo: partición horizontal por filas, vertical por columnas conservando clave y replicación de la tabla completa.](../../recursos/imagenes/particion-horizontal-vertical-replicacion.svg)

### 8.2. Topologías de replicación y escalabilidad

| Topología | Característica |
| --- | --- |
| Líder y seguidores | Un nodo coordina las escrituras y otros mantienen copias. |
| Múltiples líderes | Varios nodos aceptan escrituras y deben gestionar conflictos. |
| Sin líder fijo | Los clientes o nodos coordinadores operan sobre varias réplicas según el mecanismo del sistema. |

Replicación síncrona: esperar confirmación de réplicas exigidas. Asíncrona: confirmar antes de que todas reciban la operación. Garantías según configuración.

Escalado vertical: más recursos por nodo; horizontal: más nodos, coordinación de distribución, comunicaciones y fallos parciales. Ambos en SQL y NoSQL.

### 8.3. Consistencia distribuida y teorema CAP

<u>Teorema CAP</u>: ante una partición de red no se pueden garantizar a la vez linealizabilidad y disponibilidad para todas las solicitudes a nodos no fallidos.

| Propiedad | Significado |
| --- | --- |
| C (Consistency) | Las operaciones se comportan como sobre una única copia coherente, conforme a la linealizabilidad. |
| A (Availability) | Toda solicitud recibida por un nodo no fallido obtiene respuesta conforme al modelo de disponibilidad del teorema. |
| P (Partition tolerance) | El sistema continúa bajo el supuesto de que pueden perderse mensajes entre grupos de nodos. |

CAP no es elección libre de dos de tres: durante una partición, consistencia puede exigir rechazar operaciones; disponibilidad puede permitir resultados anteriores a la última escritura.

Ejemplo: dos réplicas aisladas con igual saldo; una recibe una modificación. Priorizar consistencia: impedir operación incompatible en otra réplica. Priorizar disponibilidad: permitir respuesta con saldo anterior. Recuperación de red: reconciliación.

Garantías por operación, no por etiqueta relacional o NoSQL.

### 8.4. Consistencia eventual, BASE y cuórum

<u>Consistencia eventual</u>: sin nuevas modificaciones y bajo condiciones de propagación, las réplicas convergen; sin plazo máximo intrínseco.

BASE: enfoques con garantías de consistencia relajadas.

| Componente BASE | Significado |
| --- | --- |
| Basically Available | Prioridad a mantener el servicio disponible. |
| Soft State | El estado observado puede cambiar por propagación de actualizaciones. |
| Eventually Consistent | Convergencia eventual bajo las condiciones correspondientes. |

BASE: no estándar transaccional ni requisito NoSQL. ACID y BASE pueden coexistir: transacciones y replicación eventualmente consistente.

<u>Cuórum</u>: número de réplicas que deben responder para aceptar una lectura o escritura. Por ejemplo, si hay tres réplicas y se exigen dos respuestas tanto al leer como al escribir, ambos grupos comparten al menos una réplica. El solapamiento por sí solo no garantiza consistencia fuerte.

### 8.5. Transacciones distribuidas

Confirmación distribuida en dos fases (2PC, Two-Phase Commit): coordinador y participantes.

1. Fase de preparación: el coordinador consulta si cada participante puede confirmar la operación.
2. Fase de decisión: si se reúnen las condiciones de confirmación, comunica la confirmación; en caso contrario, comunica la reversión.

2PC: decisión atómica, posible bloqueo ante fallos; no equivale a consenso tolerante a todos los fallos. 2PL: concurrencia; 2PC: confirmación distribuida. Paxos y Raft: algoritmos de consenso distribuido; Raft emplea elección de líder y replicación de registro.

## 9. Seguridad, acceso y elección de sistemas gestores

### 9.1. Mecanismos de protección

| Mecanismo | Función |
| --- | --- |
| Autenticación | Comprueba la identidad de usuarios o aplicaciones. |
| Autorización | Determina las operaciones que pueden realizarse sobre los objetos. |
| Roles | Agrupan privilegios para facilitar la asignación de permisos. |
| Vistas y restricciones de acceso | Limitan los datos visibles o accesibles. |
| Cifrado en tránsito | Protege comunicaciones entre aplicaciones y gestores mediante TLS (Transport Layer Security), entre otros mecanismos. |
| Cifrado en reposo | Protege datos almacenados bajo las condiciones del mecanismo. |
| Auditoría | Registra operaciones relevantes para revisión y trazabilidad. |

Mínimo privilegio: solo operaciones necesarias.

| Administración de acceso mediante SQL | Finalidad |
| --- | --- |
| `CREATE DATABASE` | Crea una base de datos en gestores que admiten esta instrucción. |
| `CREATE USER` / `ALTER USER` | Creación y modificación de cuentas según el dialecto. |
| `CREATE ROLE` | Define un rol o identidad de autorización según gestor. |
| `GRANT SELECT ON empleado TO lector` | Concede permiso de lectura sobre el objeto empleado. |
| `REVOKE SELECT ON empleado FROM lector` | Retira ese privilegio concedido; pueden existir otros permisos efectivos. |

Sintaxis y ámbito de usuarios, roles y privilegios según gestor. SQL Server distingue `LOGIN` de servidor y `USER` de base de datos; PostgreSQL gestiona identidades mediante roles.

Consultas parametrizadas: separar SQL y valores, reducir inyección. También en NoSQL: validar entradas y construir consultas de forma segura.

La seguridad y la protección de datos se aplican al sistema completo, incluidos registros, réplicas y copias.

### 9.2. Comparación de los modelos

| Modelo | Organización | Acceso característico | Aplicación representativa |
| --- | --- | --- | --- |
| Relacional | Tablas y claves | Consultas declarativas y combinaciones | Expedientes y contabilidad |
| Orientado a objetos | Objetos persistentes | Navegación y consultas de objetos | Modelos complejos de ingeniería |
| Objeto-relacional | Tablas y tipos complejos | SQL y extensiones | Aplicaciones con datos complejos |
| Clave-valor | Pares clave-valor | Búsqueda por clave | Caché y sesiones |
| Documental | Documentos | Consulta por campos | Catálogos y documentos |
| Columnas anchas | Particiones y columnas | Consulta por clave de partición | Telemetría distribuida |
| Grafos | Nodos y relaciones | Recorridos y patrones | Redes y dependencias |

Elección: estructura, relaciones, operaciones, volumen, concurrencia, latencia, transacciones, seguridad, coste y herramientas. Persistencia políglota: combinar gestores según requisitos; aumenta coordinación y administración.

### 9.3. Sistemas gestores y tecnologías representativas

| Sistema | Modelo principal o característico |
| --- | --- |
| PostgreSQL | Relacional y objeto-relacional |
| SQLite | Relacional embebido |
| ObjectDB | Orientado a objetos |
| MongoDB | Documental |
| Redis | Clave-valor y estructuras de datos |
| Apache Cassandra | Columnas anchas |
| Apache HBase | Columnas anchas |
| Neo4j | Grafo de propiedades |

Las características concretas, licencias, límites, capacidades y extensiones deben comprobarse en la documentación del producto. La clasificación describe su modelo representativo, no el conjunto completo de funciones.

Otros gestores: CouchDB y RavenDB (documentales), Bigtable (columnas anchas), DynamoDB (clave-valor y documental), Riak KV (clave-valor), OrientDB y ArangoDB (multimodelo documental y grafos). XML nativo: eXist-db. Los modelos XML y de objetos son enfoques especializados.

## 10. Modelos, almacenamiento y transacciones en los SGBD

![Mosaico de fundamentos, gestores, transacciones, índices, objetos, NoSQL, administración y bases de datos distribuidas.](../../recursos/imagenes/resumen-visual-bloque-02-tema-05.svg)

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [PostgreSQL — Tutorial SQL](https://www.postgresql.org/docs/current/tutorial-sql.html).
- [PostgreSQL — Definición de datos y restricciones](https://www.postgresql.org/docs/current/ddl.html).
- [PostgreSQL — Control de concurrencia y MVCC](https://www.postgresql.org/docs/current/mvcc.html).
- [PostgreSQL — Niveles de aislamiento de transacciones](https://www.postgresql.org/docs/current/transaction-iso.html).
- [PostgreSQL — Tipos de índices](https://www.postgresql.org/docs/current/indexes-types.html).
- [PostgreSQL — Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html).
- [SQLite — Arquitectura](https://www.sqlite.org/arch.html).
- [Oracle Database — Object-Relational Developer's Guide](https://docs.oracle.com/database/121/ADOBJ/toc.htm).
- [ObjectDB — Manual](https://www.objectdb.com/java/jpa).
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
- [Redis — Referencia de comandos](https://redis.io/docs/latest/commands/).
- [Neo4j — Algoritmos de Graph Data Science](https://neo4j.com/docs/graph-data-science/current/algorithms/).
- [Apache CouchDB — Documentación](https://docs.couchdb.org/en/stable/).
- [Amazon DynamoDB — Guía del desarrollador](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html).
- [Google Cloud — Bigtable](https://cloud.google.com/bigtable/docs/overview).
- [Microsoft Learn: SQL Server Machine Learning Services](https://learn.microsoft.com/es-es/sql/machine-learning/sql-server-machine-learning-services).
- [Microsoft Learn — Paquetes R de Machine Learning Services](https://learn.microsoft.com/en-us/sql/machine-learning/package-management/r-package-information).
- [MySQL — Métodos de bloqueo interno](https://dev.mysql.com/doc/refman/8.0/en/internal-locking.html).
- [Redis — Persistencia RDB y AOF](https://redis.io/docs/latest/management/persistence/).
- [Apache Cassandra — Motor de almacenamiento](https://cassandra.apache.org/doc/latest/cassandra/architecture/storage-engine.html).
- [ODMG — Estándar de persistencia de objetos](https://www.odbms.org/odmg-standard/reading-room/odmg-2-0-a-standard-for-object-storage/).
- [Raft — Algoritmo de consenso](https://raft.github.io/).
- [PostgreSQL — Aplicaciones cliente y servidor](https://www.postgresql.org/docs/current/reference-client.html).
- [MySQL — Programas cliente](https://dev.mysql.com/doc/refman/8.4/en/client-programs.html).
- [Oracle — Utilidades de base de datos](https://docs.oracle.com/en/database/oracle/oracle-database/19/sutil/).
- [Microsoft Learn — Herramienta sqlcmd](https://learn.microsoft.com/es-es/sql/tools/sqlcmd/sqlcmd-utility).
- [MongoDB — Database Tools](https://www.mongodb.com/docs/database-tools/).
- [Apache Cassandra — Nodetool](https://cassandra.apache.org/doc/latest/cassandra/managing/tools/nodetool/nodetool.html).
- [Neo4j — Operations Manual](https://neo4j.com/docs/operations-manual/current/).
- [SQLite — Cliente de línea de comandos](https://www.sqlite.org/cli.html).
