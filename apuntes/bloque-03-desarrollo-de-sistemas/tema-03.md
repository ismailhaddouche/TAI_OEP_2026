# Tema 3. Lenguajes de interrogación de bases de datos. Estándar ANSI SQL. Procedimientos almacenados. Eventos y disparadores.

**Bloque III. Desarrollo de sistemas**

## 1. Lenguajes de interrogación y estándar SQL

### 1.1. Consulta de bases de datos

Un lenguaje de interrogación permite solicitar información almacenada en una base de datos. En un sistema relacional, las consultas trabajan con tablas y expresiones que producen resultados tabulares.

<mark>El <u>lenguaje SQL</u> (Structured Query Language) es principalmente declarativo: una consulta describe qué datos se necesitan, mientras que el sistema gestor de bases de datos (SGBD) decide cómo obtenerlos.</mark> SQL suele clasificarse como lenguaje de cuarta generación (4GL) por su elevado nivel de abstracción y su carácter declarativo. No se limita a consultar: permite definir estructuras, modificar datos, administrar permisos y controlar transacciones. Las extensiones procedimentales incorporan variables, decisiones y bucles.

| Lenguaje o mecanismo | Características |
| --- | --- |
| <mark>Álgebra relacional</mark> | <mark>Operaciones formales sobre relaciones; expresa transformaciones como selección, proyección y reunión.</mark> |
| <mark>Cálculo relacional</mark> | <mark>Expresa las propiedades que deben satisfacer los resultados.</mark> |
| <mark>SQL</mark> | <mark>Lenguaje declarativo de uso general en SGBD relacionales.</mark> |
| <mark>QBE (Query by Example)</mark> | <mark>Interrogación mediante plantillas o ejemplos visuales.</mark> |
| <mark>Extensiones procedimentales de SQL</mark> | <mark>Incorporan control de flujo y programación de rutinas en el servidor.</mark> |

SQL trabaja habitualmente con multiconjuntos de filas: los duplicados pueden mantenerse, a diferencia de las relaciones matemáticas clásicas. No se garantiza el orden de las filas sin una ordenación explícita.

#### 1.1.1. Consultas y operaciones en gestores NoSQL

Los gestores NoSQL usan interfaces de consulta adaptadas a sus modelos. En [MongoDB, Redis y Cassandra](../bloque-02-tecnologia-basica/tema-05.md#5-sistemas-de-gestión-nosql) se almacenan, respectivamente, documentos, valores asociados a claves y filas organizadas por particiones.

En **MongoDB**, el método `find()` recibe un filtro y una proyección. La ruta `"departamento.id"` selecciona un campo anidado. En el ejemplo se recupera solo el nombre de los empleados del departamento 10 y se excluye el identificador `_id`.

```javascript
db.empleados.find(
    { "departamento.id": 10 },
    { _id: 0, nombre: 1 }
)
```

El operador `$elemMatch` exige que un único elemento de un array cumpla todas las condiciones. Por ejemplo, para filtrar un expediente con una revisión de tipo TEC y al menos ocho puntos, ambas condiciones deben cumplirse en la misma revisión. `updateOne()` modifica como máximo un documento que coincida con el filtro. Si no encuentra ninguno, la opción `{ upsert: true }` permite insertar uno. Con `$set`, el documento insertado incorpora las condiciones de igualdad del filtro y los valores de la actualización.

`insertOne()` añade un documento y `deleteOne()` o `deleteMany()` eliminan uno o varios que cumplan un filtro. `createIndex()` permite crear un índice sobre los campos que se consultan con frecuencia.

En **Redis**, `SET sesion:42 activa NX EX 60` asigna el valor y la caducidad solo si la clave está ausente. `EX` indica segundos y `PX` indica milisegundos. `TTL` consulta el tiempo restante y `EXPIRE` fija una caducidad en segundos a una clave que ya existe.

| Tipo de valor de Redis | Comandos de acceso |
| --- | --- |
| <mark>Cadena</mark> | <mark>`SET` y `GET` escriben y recuperan el valor.</mark> |
| <mark>Lista</mark> | <mark>`LPUSH` inserta al principio y `LRANGE` lee posiciones desde cero, con ambos extremos incluidos.</mark> |
| <mark>Conjunto</mark> | <mark>`SADD` añade miembros y `SMEMBERS` devuelve todos sus miembros.</mark> |
| <mark>Hash</mark> | <mark>`HSET` escribe un campo y `HGET` lo lee.</mark> |
| <mark>Conjunto ordenado</mark> | <mark>`ZADD` añade un miembro o actualiza su puntuación y `ZRANGE` recupera miembros según el intervalo pedido.</mark> |

En **Cassandra**, `PRIMARY KEY ((centro, equipo), instante)` declara en CQL una clave de partición compuesta por `centro` y `equipo`. La columna de agrupación `instante` ordena las filas dentro de cada partición. En **Neo4j**, Cypher consulta patrones de nodos y relaciones. SPARQL consulta grafos RDF.

### 1.2. ANSI SQL e ISO/IEC 9075

<mark>ANSI (American National Standards Institute) adoptó el estándar SQL en 1986</mark>; posteriormente se publicó como norma internacional ISO. La familia <mark>ISO/IEC 9075</mark> define el lenguaje SQL y sus distintas partes. La edición <mark>SQL:2023</mark> incluye la parte 2, SQL/Foundation (ISO/IEC 9075-2:2023).

| Edición | Evolución destacada |
| --- | --- |
| <mark>SQL-86 y SQL-89</mark> | <mark>Primeras especificaciones y evolución de las restricciones de integridad.</mark> |
| <mark>SQL-92</mark> | <mark>Ampliación de tipos, consultas, reuniones e integridad. Sus niveles de conformidad, de menor a mayor cobertura, son Entry, Intermediate y Full.</mark> |
| <mark>SQL:1999</mark> | <mark>Consultas recursivas, tipos y capacidades objeto-relacionales, ampliación de rutinas y disparadores.</mark> |
| <mark>SQL:2003</mark> | <mark>Funciones de ventana, secuencias y SQL/XML.</mark> |
| <mark>SQL:2006</mark> | <mark>Ampliaciones de la integración XML.</mark> |
| <mark>SQL:2008</mark> | <mark>Incorpora, entre otras instrucciones, `TRUNCATE TABLE`.</mark> |
| <mark>SQL:2011</mark> | <mark>Capacidades temporales y otras ampliaciones.</mark> |
| <mark>SQL:2016</mark> | <mark>Entre otras novedades, soporte de consultas y operaciones sobre JSON.</mark> |
| <mark>SQL:2023</mark> | <mark>Evolución de SQL/JSON y consultas sobre grafos de propiedades mediante SQL/PGQ.</mark> |

| Parte de la familia | Finalidad |
| --- | --- |
| <mark>SQL/Framework</mark> | <mark>Marco general y organización del estándar.</mark> |
| <mark>SQL/Foundation</mark> | <mark>Estructuras de datos, expresiones y operaciones fundamentales.</mark> |
| <mark>SQL/CLI</mark> | <mark>Interfaz de llamada al lenguaje.</mark> |
| <mark>SQL/PSM</mark> | <mark>Módulos almacenados persistentes y programación procedimental.</mark> |
| <mark>SQL/MED</mark> | <mark>Gestión de datos externos.</mark> |
| <mark>SQL/XML</mark> | <mark>Integración de SQL y XML.</mark> |
| <mark>SQL/PGQ</mark> | <mark>Consultas sobre grafos de propiedades.</mark> |

Una edición del estándar no implica que todos los SGBD implementen todas sus características. PostgreSQL, MySQL, Oracle Database y Microsoft SQL Server tienen dialectos propios. Por ejemplo, el concepto de limitar filas existe en todos ellos, pero las formas FETCH FIRST, LIMIT y TOP no son intercambiables universalmente.

Oracle Database 19c utiliza PL/SQL (Procedural Language/SQL) como extensión procedimental. PostgreSQL 18, MySQL 8.4 y SQL Server Transact-SQL (T-SQL) presentan particularidades de sintaxis y comportamiento. El código específico de un dialecto no es directamente intercambiable entre motores.

### 1.3. Categorías de instrucciones

| Categoría | Finalidad |
| --- | --- |
| <mark>DDL (Data Definition Language)</mark> | <mark>Definir estructuras: CREATE, ALTER, DROP, TRUNCATE.</mark> |
| <mark>DML (Data Manipulation Language)</mark> | <mark>Consultar y modificar datos: SELECT, INSERT, UPDATE, DELETE, MERGE.</mark> |
| <mark>DQL (Data Query Language)</mark> | <mark>Clasificación convencional de SELECT como consulta.</mark> |
| <mark>DCL (Data Control Language)</mark> | <mark>Privilegios: GRANT, REVOKE; DENY en Transact-SQL.</mark> |
| <mark>TCL (Transaction Control Language)</mark> | <mark>Transacciones: COMMIT, ROLLBACK, SAVEPOINT, SET TRANSACTION.</mark> |

<mark>DQL es una clasificación convencional, no una división universal del estándar. TRUNCATE suele clasificarse como DDL, aunque su comportamiento transaccional depende del motor.</mark>

### 1.4. Sintaxis, identificadores y literales

Las <mark>palabras reservadas generalmente no distinguen mayúsculas y minúsculas</mark>; se escriben habitualmente en mayúsculas por convención. Los identificadores no delimitados siguen las reglas del motor; el estándar utiliza <mark>comillas dobles para identificadores delimitados</mark> y <mark>comillas simples para literales de texto</mark>.

| Elemento | Ejemplo |
| --- | --- |
| <mark>Identificador</mark> | <mark>`nombre_alumno`</mark> |
| <mark>Identificador delimitado</mark> | <mark>`"Nombre completo"`</mark> |
| <mark>Cadena</mark> | <mark>`'Madrid'`</mark> |
| <mark>Comilla dentro de cadena</mark> | <mark>`'O''Brien'`</mark> |
| <mark>Número decimal</mark> | <mark>`7.50`</mark> |
| <mark>Fecha estándar</mark> | <mark>`DATE '2026-03-01'`</mark> |
| <mark>Comentario de línea</mark> | <mark>`-- comentario`</mark> |
| <mark>Comentario de bloque</mark> | <mark>`/* comentario */`</mark> |

El punto separa componentes de nombres cualificados, como esquema.tabla o alias.columna. El punto y coma termina instrucciones en los clientes que utilizan esa convención. No debe confundirse una cadena con un identificador.

### 1.5. Principales gestores relacionales

| Producto | Características |
| --- | --- |
| <mark>Oracle Database</mark> | <mark>SGBD cliente-servidor; extensión PL/SQL.</mark> |
| <mark>Microsoft SQL Server</mark> | <mark>SGBD cliente-servidor; extensión Transact-SQL.</mark> |
| <mark>PostgreSQL</mark> | <mark>SGBD objeto-relacional de código abierto; PL/pgSQL.</mark> |
| <mark>MySQL y MariaDB</mark> | <mark>SGBD relacionados históricamente, con evolución y dialectos propios.</mark> |
| <mark>IBM Db2, Informix y SAP MaxDB</mark> | <mark>Otros gestores relacionales cliente-servidor.</mark> |
| <mark>SQLite</mark> | <mark>Motor SQL embebido como biblioteca en el proceso de la aplicación, sin servidor independiente.</mark> |

<mark>SQLite proporciona transacciones ACID, bases en fichero o memoria y ejecución embebida, habitual en aplicaciones móviles (por ejemplo, Android). No incorpora un servidor de base de datos independiente.</mark>

## 2. Esquema de trabajo y definición de datos

### 2.1. Base de datos de ejemplo

<mark>El sistema de formación incluye un alumno sin matrícula, un curso sin alumnos y un centro sin alumnos. Hay consultas que deben conservar esas filas aunque no tengan correspondencia en otra tabla.</mark>

**Esquema lógico de formación**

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
    C["CENTRO<br/>PK: id_centro"] -->|1 a muchos| A["ALUMNO<br/>PK: id_alumno<br/>FK: id_centro"]
    A -->|1 a muchos| M["MATRICULA<br/>PK y FK: id_alumno, id_curso<br/>nota"]
    K["CURSO<br/>PK: id_curso"] -->|1 a muchos| M
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class M principal;
    class A,K,C categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Un alumno puede matricularse en varios cursos y un curso admite varios alumnos: es una [relación N∶M](tema-01.md#44-transformación-de-una-relación-muchos-a-muchos-nm). Se lleva a SQL mediante `matricula`: cada fila enlaza un alumno y un curso, y guarda la nota. La PK compuesta impide repetir el mismo par; cada identificador es también una FK. Un alumno sin matrícula existe en `alumno`, no en `matricula`. En cambio, cada alumno pertenece a un centro, así que la FK `id_centro` va directamente en `alumno`.

### 2.2. Tipos y restricciones

#### 2.2.1. Tipos SQL y restricciones de integridad

| Tipo SQL | Finalidad |
| --- | --- |
| <mark>SMALLINT, INTEGER, BIGINT</mark> | <mark>Enteros de distintos rangos.</mark> |
| <mark>DECIMAL(p,s), NUMERIC(p,s)</mark> | <mark>Números exactos; p es precisión total y s escala.</mark> |
| <mark>REAL, DOUBLE PRECISION</mark> | <mark>Números aproximados.</mark> |
| <mark>CHAR(n), VARCHAR(n)</mark> | <mark>Texto de longitud fija o variable.</mark> |
| <mark>DATE, TIME, TIMESTAMP</mark> | <mark>Fecha, hora y fecha con hora.</mark> |
| <mark>INTERVAL</mark> | <mark>Duración o intervalo temporal; soporte y sintaxis variables.</mark> |
| <mark>BOOLEAN</mark> | <mark>Valores lógicos; no todos los motores lo exponen del mismo modo.</mark> |
| <mark>BLOB, CLOB</mark> | <mark>Objetos grandes binarios o textuales; tipos concretos dependientes del motor.</mark> |

DECIMAL(4,2), equivalente a NUMBER(4,2) en Oracle, admite hasta dos dígitos enteros y dos fraccionarios. La restricción de rango de las notas se establece por separado. DEFAULT establece un valor predeterminado, no una restricción de integridad propiamente dicha. Las claves candidatas pertenecen al modelo lógico y se materializan mediante restricciones adecuadas. Las restricciones pueden declararse junto a una columna o como restricciones de tabla; esta última forma permite expresar claves compuestas. Ambas formas admiten nombres mediante `CONSTRAINT`, según las reglas del motor.

| Restricción | Efecto |
| --- | --- |
| <mark>PRIMARY KEY</mark> | <mark>Identifica filas, garantiza unicidad y ausencia de nulos.</mark> |
| <mark>UNIQUE</mark> | <mark>Impide duplicados de la combinación, con tratamiento de nulos dependiente del motor.</mark> |
| <mark>NOT NULL</mark> | <mark>Exige un valor no nulo.</mark> |
| <mark>FOREIGN KEY</mark> | <mark>Referencia una clave válida de la tabla objetivo.</mark> |
| <mark>CHECK</mark> | <mark>Rechaza condiciones falsas; una condición desconocida no se rechaza por CHECK por sí sola.</mark> |
| <mark>DEFAULT</mark> | <mark>Valor utilizado cuando se omite la columna o se solicita DEFAULT; no sustituye un NULL explícito salvo modalidades específicas como DEFAULT ON NULL.</mark> |

En Oracle 19c una restricción UNIQUE de una sola columna admite varios NULL. En una clave UNIQUE compuesta se admiten varias filas con todas sus columnas nulas; dos combinaciones parcialmente nulas con los mismos valores no nulos y nulos en las mismas posiciones infringen la unicidad. <mark>Una FK compuesta con algún componente nulo no exige correspondencia con la tabla referenciada; se utiliza NOT NULL en todos sus componentes cuando la referencia es obligatoria.</mark> Una restricción UNIQUE no equivale necesariamente a una clave candidata: debe garantizarse también NOT NULL cuando se pretende identificar todas las filas. <mark>PostgreSQL admite por defecto varios nulos en una columna UNIQUE y ofrece NULLS NOT DISTINCT; MySQL también admite varios.</mark> SQL Server, en una restricción única de una sola columna nullable, admite normalmente un único NULL. No debe generalizarse esa última regla a todos los gestores.

#### 2.2.2. Tipos de datos de Oracle 19c

| Tipo | Significado |
| --- | --- |
| <mark>NUMBER(p,s)</mark> | <mark>Número decimal; precisión máxima de 38 dígitos cuando se especifica p.</mark> |
| <mark>VARCHAR2(n BYTE o CHAR)</mark> | <mark>Texto variable; longitud medida en bytes o caracteres.</mark> |
| <mark>CHAR(n)</mark> | <mark>Texto de longitud fija, con relleno.</mark> |
| <mark>DATE</mark> | <mark>Fecha y hora hasta segundos, sin zona horaria.</mark> |
| <mark>TIMESTAMP</mark> | <mark>Fecha y hora con fracciones de segundo.</mark> |
| <mark>TIMESTAMP WITH TIME ZONE</mark> | <mark>Incluye información de zona horaria.</mark> |
| <mark>BINARY_FLOAT, BINARY_DOUBLE</mark> | <mark>Coma flotante binaria.</mark> |
| <mark>RAW, BLOB</mark> | <mark>Datos binarios.</mark> |
| <mark>CLOB, NCLOB</mark> | <mark>Objetos grandes de texto.</mark> |

<mark>Oracle 19c admite BOOLEAN en PL/SQL, pero no como tipo de columna SQL; se puede representar un indicador mediante NUMBER(1) con CHECK o CHAR.</mark> No debe confundirse DATE de Oracle con un tipo que almacena exclusivamente la fecha. VARCHAR2 es el tipo de texto variable recomendado en Oracle. El tamaño máximo depende de MAX_STRING_SIZE y del contexto SQL o PL/SQL.

### 2.3. Creación de tablas y carga inicial

<mark>En MySQL, `DROP DATABASE IF EXISTS nombre` elimina la base de datos y sus objetos si existe; IF EXISTS evita el error por ausencia.</mark> Es una operación destructiva distinta de DROP TABLE y requiere privilegios; no debe aplicarse a datos reales sin autorización y copia de seguridad.

Los siguientes bloques están escritos para un esquema vacío de Oracle Database 19c, con permisos de creación de objetos y autocommit desactivado. Los ejemplos de PL/SQL utilizan la barra aislada de SQL*Plus, SQLcl o un cliente compatible en modo script. Los datos son ficticios. Ejecútese la creación y carga inicial una sola vez. Las consultas de los apartados 3 a 6 y 12 parten de este estado; las pruebas de modificación de matrícula terminan con ROLLBACK. Las tablas auxiliares y rutinas se crean cuando se presentan y se conservan para los ejemplos que las reutilizan. Los bloques administrativos requieren permisos adicionales. Los ejemplos de otros SGBD se ejecutan por separado.

```sql
CREATE TABLE centro (
    id_centro VARCHAR2(10) PRIMARY KEY,
    nombre_centro VARCHAR2(100) NOT NULL
);

CREATE TABLE curso (
    id_curso VARCHAR2(10) PRIMARY KEY,
    nombre_curso VARCHAR2(100) NOT NULL
);

CREATE TABLE alumno (
    id_alumno VARCHAR2(10) PRIMARY KEY,
    nombre_alumno VARCHAR2(100) NOT NULL,
    id_centro VARCHAR2(10) NOT NULL,
    email VARCHAR2(100),
    FOREIGN KEY (id_centro) REFERENCES centro (id_centro)
);

CREATE TABLE matricula (
    id_alumno VARCHAR2(10) NOT NULL,
    id_curso VARCHAR2(10) NOT NULL,
    nota NUMBER(4, 2) NOT NULL CHECK (nota BETWEEN 0 AND 10),
    PRIMARY KEY (id_alumno, id_curso),
    FOREIGN KEY (id_alumno) REFERENCES alumno (id_alumno),
    FOREIGN KEY (id_curso) REFERENCES curso (id_curso)
);
```

```sql
INSERT ALL
    INTO centro VALUES ('F1', 'Norte')
    INTO centro VALUES ('F2', 'Sur')
    INTO centro VALUES ('F3', 'Este')
SELECT 1 FROM dual;

INSERT ALL
    INTO curso VALUES ('C1', 'Bases de datos')
    INTO curso VALUES ('C2', 'Programación')
    INTO curso VALUES ('C3', 'Redes')
SELECT 1 FROM dual;

INSERT ALL
    INTO alumno VALUES ('A1', 'Ana', 'F1', 'a1@example.org')
    INTO alumno VALUES ('A2', 'Luis', 'F1', NULL)
    INTO alumno VALUES ('A3', 'Eva', 'F2', 'a3@example.org')
    INTO alumno VALUES ('A4', 'Pablo', 'F2', NULL)
SELECT 1 FROM dual;

INSERT ALL
    INTO matricula VALUES ('A1', 'C1', 8)
    INTO matricula VALUES ('A1', 'C2', 7)
    INTO matricula VALUES ('A2', 'C1', 9)
    INTO matricula VALUES ('A3', 'C2', 6)
SELECT 1 FROM dual;

COMMIT;
```

**Tablas centro y curso**

| id_centro | nombre_centro |
| --- | --- |
| F1 | Norte |
| F2 | Sur |
| F3 | Este |

| id_curso | nombre_curso |
| --- | --- |
| C1 | Bases de datos |
| C2 | Programación |
| C3 | Redes |

**Tabla alumno**

| id_alumno | nombre_alumno | id_centro | email |
| --- | --- | --- | --- |
| A1 | Ana | F1 | a1@example.org |
| A2 | Luis | F1 | NULL |
| A3 | Eva | F2 | a3@example.org |
| A4 | Pablo | F2 | NULL |

**Tabla matricula**

| id_alumno | id_curso | nota |
| --- | --- | --- |
| A1 | C1 | 8 |
| A1 | C2 | 7 |
| A2 | C1 | 9 |
| A3 | C2 | 6 |

### 2.4. Modificación y eliminación de estructuras

<mark>Modificación y borrado de la tabla independiente practica_ddl (Oracle 19c).</mark>

```sql
CREATE TABLE practica_ddl (
    id INTEGER PRIMARY KEY,
    descripcion VARCHAR2(100)
);

ALTER TABLE practica_ddl ADD (prioridad NUMBER(10) DEFAULT 0);
ALTER TABLE practica_ddl ADD CONSTRAINT chk_prioridad
    CHECK (prioridad >= 0);

ALTER TABLE practica_ddl DROP COLUMN descripcion;
DROP TABLE practica_ddl;
```

ALTER TABLE añade, cambia o elimina columnas y restricciones. La sintaxis depende del dialecto. Las dependencias pueden impedir DROP; Oracle admite `DROP TABLE ... CASCADE CONSTRAINTS` para eliminar también las restricciones referenciales que apuntan a la tabla.

### 2.5. Objetos de esquema, secuencias e identidades

En Oracle, <mark>cada usuario posee un esquema del mismo nombre</mark>, que agrupa sus objetos. <mark>CREATE SCHEMA en Oracle no crea un usuario ni un espacio de nombres independiente</mark> como en PostgreSQL; permite <mark>agrupar determinadas creaciones y concesiones en un esquema existente</mark>.

| Objeto | Finalidad |
| --- | --- |
| <mark>TABLE, VIEW</mark> | <mark>Datos tabulares y consultas almacenadas.</mark> |
| <mark>INDEX</mark> | <mark>Estructura de acceso.</mark> |
| <mark>SEQUENCE</mark> | <mark>Generador numérico independiente.</mark> |
| <mark>TYPE</mark> | <mark>Tipo definido por el usuario.</mark> |
| <mark>SYNONYM</mark> | <mark>Nombre alternativo de un objeto; no concede permisos.</mark> |
| <mark>PROCEDURE, FUNCTION, PACKAGE</mark> | <mark>Unidades de programación almacenadas.</mark> |
| <mark>TRIGGER</mark> | <mark>Acción automática asociada a un evento.</mark> |
| <mark>ROLE</mark> | <mark>Conjunto de privilegios; objeto de seguridad.</mark> |

DOMAIN es un objeto de restricción reutilizable del estándar, soportado por PostgreSQL, pero no por Oracle 19c mediante CREATE DOMAIN. En Oracle 19c se utilizan tipos y restricciones de columna o tabla según la necesidad.

**Secuencia y tabla de práctica en Oracle 19c**

```sql
CREATE SEQUENCE seq_revision
    START WITH 1 INCREMENT BY 1 NOCYCLE;

CREATE TABLE revision (
    id NUMBER(19) DEFAULT seq_revision.NEXTVAL,
    codigo VARCHAR2(20) NOT NULL,
    nota NUMBER(4, 2) NOT NULL,
    CONSTRAINT pk_revision PRIMARY KEY (id),
    CONSTRAINT uq_revision_codigo UNIQUE (codigo),
    CONSTRAINT chk_revision_nota CHECK (nota BETWEEN 0 AND 10)
);

INSERT INTO revision (codigo, nota) VALUES ('R1', 8);
INSERT INTO revision (codigo, nota) VALUES ('R2', 7);

SELECT id, codigo, nota FROM revision ORDER BY id;
SELECT seq_revision.CURRVAL FROM dual;

COMMIT;
```

Si la secuencia es nueva y no tiene otros consumidores, se obtienen los identificadores 1 y 2; CURRVAL devuelve 2 en esa sesión. <mark>NEXTVAL avanza la secuencia y CURRVAL devuelve el último valor obtenido por la sesión; requiere una llamada previa a NEXTVAL en ella.</mark> Una secuencia no garantiza ausencia de huecos ni se revierte con ROLLBACK. CACHE reserva valores para mejorar el rendimiento; NOCYCLE evita reiniciar al alcanzar el límite.

Una alternativa desde Oracle 12c es una columna de identidad, por ejemplo `id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY`. BY DEFAULT permite proporcionar valores explícitos; BY DEFAULT ON NULL genera valor también si se proporciona NULL. Las identidades y secuencias no reemplazan las restricciones de unicidad. PostgreSQL utiliza nextval y SQL Server NEXT VALUE FOR.

### 2.6. Modificación de columnas y acciones referenciales

<mark>Modificación de columnas de revision en Oracle 19c.</mark>

```sql
ALTER TABLE revision ADD (prioridad NUMBER(5));
UPDATE revision SET prioridad = 0;
COMMIT;

ALTER TABLE revision MODIFY (prioridad DEFAULT 0);
ALTER TABLE revision MODIFY (prioridad NOT NULL);
ALTER TABLE revision MODIFY (prioridad NUMBER(10));

ALTER TABLE revision ADD CONSTRAINT chk_revision_prioridad
    CHECK (prioridad >= 0);
```

Oracle utiliza MODIFY para cambiar tipo, valor predeterminado y obligatoriedad. PostgreSQL utiliza ALTER COLUMN con SET DATA TYPE, SET DEFAULT o SET NOT NULL. DEFAULT no modifica por sí mismo las filas existentes. Las DDL de Oracle producen COMMIT implícito antes de una DDL sintácticamente válida y después de su ejecución correcta.

| Acción referencial | Efecto |
| --- | --- |
| <mark>NO ACTION / RESTRICT</mark> | <mark>Impiden infringir una referencia; difieren en el momento de comprobación según el motor.</mark> |
| <mark>CASCADE</mark> | <mark>Propaga el borrado o la modificación de una clave en motores que lo admiten.</mark> |
| <mark>SET NULL</mark> | <mark>Asigna NULL a columnas dependientes que lo permitan.</mark> |
| <mark>SET DEFAULT</mark> | <mark>Asigna el valor predeterminado, que debe satisfacer la referencia.</mark> |

<mark>Oracle 19c permite ON DELETE CASCADE y ON DELETE SET NULL</mark>; <mark>si no se especifica una acción, impide borrar la fila padre referenciada</mark>. <mark>No admite ON UPDATE CASCADE ni ON DELETE SET DEFAULT</mark>. En el esquema de formación las referencias no incluyen borrado en cascada.

## 3. Consultas SELECT, expresiones y filtros

### 3.1. Estructura y orden de procesamiento

<mark>SELECT determina las expresiones y columnas del resultado; FROM identifica las tablas o fuentes de datos. WHERE filtra filas antes de agruparlas con GROUP BY. HAVING filtra los grupos obtenidos y ORDER BY ordena el resultado.</mark> Por ejemplo, WHERE puede seleccionar las matrículas de un curso y HAVING conservar únicamente los grupos con más de diez matrículas.

**Orden lógico simplificado de una consulta**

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
    A["FROM y JOIN"] --> B["WHERE: filtrar filas"]
    B --> C["GROUP BY: agrupar"]
    C --> D["HAVING: filtrar grupos"]
    D --> E["Funciones de ventana"]
    E --> F["SELECT: construir resultado"]
    F --> G["DISTINCT: eliminar duplicados"]
    G --> H["ORDER BY: ordenar"]
    H --> I["OFFSET y FETCH: limitar"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,I principal;
    class B,C,D,E,F categoria;
    class G,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El orden lógico no equivale al plan físico del optimizador. FROM y WHERE se resuelven antes de SELECT; por ello, los alias de SELECT no suelen estar disponibles en WHERE.

```sql
SELECT id_alumno, nombre_alumno AS nombre
FROM alumno
WHERE id_centro = 'F1'
ORDER BY id_alumno;
```

| id_alumno | nombre |
| --- | --- |
| A1 | Ana |
| A2 | Luis |

SELECT * recupera todas las columnas de las fuentes. En código de aplicación conviene especificar las columnas necesarias. AS introduce un alias de columna; no cambia su nombre físico. Oracle 19c admite AS opcionalmente para alias de columna, pero no para alias de tabla (FROM alumno a).

### 3.2. Duplicados y ordenación

```sql
SELECT DISTINCT id_centro
FROM alumno
ORDER BY id_centro;
```

<mark>Resultado: F1, F2. Sin DISTINCT, la consulta devolvería cuatro filas. DISTINCT actúa sobre la combinación completa de expresiones seleccionadas, no exclusivamente sobre la primera columna.</mark>

```sql
SELECT id_alumno, id_curso, nota
FROM matricula
ORDER BY nota DESC, id_alumno ASC, id_curso ASC
FETCH FIRST 2 ROWS ONLY;
```

| id_alumno | id_curso | nota |
| --- | --- | --- |
| A2 | C1 | 9 |
| A1 | C1 | 8 |

ASC indica ascendente y DESC descendente. Para obtener resultados reproducibles en paginación debe establecerse una ordenación total, incluyendo claves de desempate. <mark>OFFSET omite filas; FETCH FIRST o FETCH NEXT limita la cantidad. PostgreSQL y MySQL también ofrecen LIMIT; SQL Server utiliza TOP o OFFSET/FETCH según el caso.</mark> Oracle y PostgreSQL ordenan por defecto los nulos al final en ASC y al principio en DESC; `NULLS FIRST` y `NULLS LAST` permiten indicarlo expresamente. MySQL 8.4 y SQL Server consideran los nulos menores que los valores no nulos en una ordenación ascendente. Una alternativa portable para situar nulos al final es `ORDER BY CASE WHEN nota IS NULL THEN 1 ELSE 0 END, nota ASC`.

### 3.3. Predicados y operadores

| Predicado | Significado |
| --- | --- |
| <mark>`=`, `<>`, `<`, `<=`, `>`, `>=`</mark> | <mark>Comparaciones; `<>` es desigualdad estándar.</mark> |
| <mark>BETWEEN a AND b</mark> | <mark>Intervalo inclusivo.</mark> |
| <mark>IN (valores)</mark> | <mark>Coincidencia con alguno de los valores.</mark> |
| <mark>LIKE patrón</mark> | <mark>Comparación mediante patrón de caracteres.</mark> |
| <mark>IS NULL / IS NOT NULL</mark> | <mark>Comprobación de ausencia o presencia de valor.</mark> |
| <mark>AND, OR, NOT</mark> | <mark>Combinación lógica de predicados.</mark> |
| <mark>EXISTS</mark> | <mark>Existencia de filas en una subconsulta.</mark> |

```sql
SELECT id_alumno, id_curso, nota
FROM matricula
WHERE nota BETWEEN 7 AND 9
  AND id_curso IN ('C1', 'C2')
ORDER BY id_alumno, id_curso;
```

<mark>Se obtienen A1-C1 (8), A1-C2 (7) y A2-C1 (9). BETWEEN incluye ambos extremos.</mark> NOT tiene mayor precedencia que AND, y AND mayor que OR; se recomienda utilizar paréntesis en expresiones compuestas. No debe suponerse un orden físico fijo de evaluación de predicados ni que AND garantice cortocircuito como en un lenguaje procedimental.

<mark>En LIKE, % representa cero o más caracteres y _ exactamente uno. ESCAPE permite especificar un carácter de escape para buscar esos símbolos literalmente.</mark> Por ejemplo, nombre_alumno LIKE 'A%' encuentra Ana. La distinción entre mayúsculas, minúsculas y acentos depende de la intercalación y el motor. LIKE no es una expresión regular.

### 3.4. NULL y lógica ternaria

<mark>NULL no equivale a cero. En SQL estándar una cadena vacía es distinta de NULL; Oracle 19c trata las cadenas de caracteres de longitud cero como NULL. En comparaciones ordinarias, una comparación con NULL produce UNKNOWN (desconocido). WHERE conserva únicamente las filas cuyo predicado es TRUE.</mark>

| P | NOT P |
| --- | --- |
| <mark>TRUE</mark> | <mark>FALSE</mark> |
| <mark>FALSE</mark> | <mark>TRUE</mark> |
| <mark>UNKNOWN</mark> | <mark>UNKNOWN</mark> |

| P | Q | P AND Q | P OR Q |
| --- | --- | --- | --- |
| <mark>TRUE</mark> | <mark>TRUE</mark> | <mark>TRUE</mark> | <mark>TRUE</mark> |
| <mark>TRUE</mark> | <mark>FALSE</mark> | <mark>FALSE</mark> | <mark>TRUE</mark> |
| <mark>TRUE</mark> | <mark>UNKNOWN</mark> | <mark>UNKNOWN</mark> | <mark>TRUE</mark> |
| <mark>FALSE</mark> | <mark>TRUE</mark> | <mark>FALSE</mark> | <mark>TRUE</mark> |
| <mark>FALSE</mark> | <mark>FALSE</mark> | <mark>FALSE</mark> | <mark>FALSE</mark> |
| <mark>FALSE</mark> | <mark>UNKNOWN</mark> | <mark>FALSE</mark> | <mark>UNKNOWN</mark> |
| <mark>UNKNOWN</mark> | <mark>TRUE</mark> | <mark>UNKNOWN</mark> | <mark>TRUE</mark> |
| <mark>UNKNOWN</mark> | <mark>FALSE</mark> | <mark>FALSE</mark> | <mark>UNKNOWN</mark> |
| <mark>UNKNOWN</mark> | <mark>UNKNOWN</mark> | <mark>UNKNOWN</mark> | <mark>UNKNOWN</mark> |

```sql
SELECT id_alumno
FROM alumno
WHERE email IS NULL
ORDER BY id_alumno;
```

Resultado: A2 y A4. La expresión email = NULL no devuelve esas filas, porque el resultado de la comparación es desconocido. La expresión email <> NULL tampoco es una comprobación de no nulidad.

<mark>COALESCE devuelve el primer argumento no nulo; NULLIF(a,b) devuelve NULL si a = b y, en otro caso, a. Por ejemplo:</mark>

```sql
SELECT id_alumno,
       COALESCE(email, 'Sin correo') AS correo
FROM alumno
ORDER BY id_alumno;
```

El resultado muestra Sin correo para A2 y A4, sin modificar los valores almacenados.

### 3.5. Funciones escalares y CASE

<mark>En MySQL, `DATE_FORMAT(fecha, formato)` genera una cadena con el formato indicado; `STR_TO_DATE(cadena, formato)` realiza la conversión inversa conforme al tipo de componentes del formato. `MONTH(fecha)` devuelve el mes numérico.</mark> Por ejemplo, `DATE_FORMAT(CURRENT_DATE, '%d/%m/%Y')` presenta la fecha actual como día, mes y año; `%m` representa el mes numérico, `%M` su nombre completo, `%d` el día del mes y `%Y` el año de cuatro cifras. El nombre del mes depende de la configuración regional. `STR_TO_DATE('25/03/2026', '%d/%m/%Y')` representa la fecha 25 de marzo de 2026.

Una función escalar produce un valor por evaluación. No debe confundirse con una función de agregación que resume varias filas.

| Familia | Ejemplos |
| --- | --- |
| <mark>Numéricas</mark> | <mark>ABS, ROUND, MOD.</mark> |
| <mark>Texto</mark> | <mark>UPPER, LOWER, CHAR_LENGTH, SUBSTRING, TRIM (formas estándar; Oracle usa LENGTH y SUBSTR).</mark> |
| <mark>Conversión</mark> | <mark>CAST.</mark> |
| <mark>Temporales</mark> | <mark>CURRENT_DATE, CURRENT_TIMESTAMP, EXTRACT.</mark> |
| <mark>Nulos</mark> | <mark>COALESCE, NULLIF.</mark> |
| <mark>Condicional</mark> | <mark>CASE.</mark> |

Los nombres y firmas no son uniformes en todos los motores. CAST(expresión AS tipo) es la forma estándar de conversión explícita.

```sql
SELECT id_alumno, id_curso, nota,
       CASE
           WHEN nota >= 9 THEN 'Sobresaliente'
           WHEN nota >= 7 THEN 'Notable'
           WHEN nota >= 5 THEN 'Aprobado'
           ELSE 'Suspenso'
       END AS calificacion
FROM matricula
ORDER BY id_alumno, id_curso;
```

| id_alumno | id_curso | nota | calificacion |
| --- | --- | --- | --- |
| A1 | C1 | 8 | Notable |
| A1 | C2 | 7 | Notable |
| A2 | C1 | 9 | Sobresaliente |
| A3 | C2 | 6 | Aprobado |

CASE en una consulta es una expresión que devuelve un valor, no una instrucción de control de flujo. La forma simple compara una expresión con valores WHEN; la forma buscada evalúa condiciones WHEN. Si ninguna coincide y no hay ELSE, el resultado es NULL.

### 3.6. Funciones específicas de Oracle

| Función | Ejemplo Oracle | Resultado |
| --- | --- | --- |
| <mark>NVL</mark> | <mark>NVL(NULL, 0)</mark> | <mark>0</mark> |
| <mark>NVL2</mark> | <mark>NVL2(NULL, 'Sí', 'No')</mark> | <mark>No</mark> |
| <mark>DECODE</mark> | <mark>DECODE('A', 'A', 1, 0)</mark> | <mark>1</mark> |
| <mark>SUBSTR</mark> | <mark>SUBSTR('Oracle', 2, 3)</mark> | <mark>rac</mark> |
| <mark>INSTR</mark> | <mark>`INSTR('Oracle', 'a')`</mark> | <mark>3</mark> |
| <mark>LENGTH</mark> | <mark>LENGTH('Oracle')</mark> | <mark>6</mark> |
| <mark>TRUNC</mark> | <mark>TRUNC(7.89, 1)</mark> | <mark>7,8</mark> |
| <mark>TO_NUMBER</mark> | <mark>TO_NUMBER('123')</mark> | <mark>123</mark> |

<mark>`INSTR(cadena, subcadena, posición, aparición)` devuelve la posición de inicio de la aparición indicada, contando desde 1, o 0 si no la encuentra.</mark> Por defecto se busca desde la primera posición y se devuelve la primera aparición. Por ejemplo, `INSTR('Corporate Floor', 'or', 3, 2)` devuelve 14: la búsqueda desde la tercera posición encuentra coincidencias en las posiciones 5 y 14. Una posición negativa inicia la búsqueda desde el final y recorre la cadena hacia atrás.

<mark>DUAL es una tabla auxiliar de Oracle que permite evaluar expresiones sin consultar una tabla de negocio. NVL recibe dos argumentos; NVL2 distingue valor nulo de no nulo; COALESCE admite varios argumentos y es estándar.</mark> DECODE compara valores con alternativas y trata dos nulos como equivalentes; CASE es más general y portable. NVL puede realizar conversiones implícitas: deben controlarse los tipos.

```sql
SELECT NVL(email, 'Sin correo') AS correo,
       NVL2(email, 'Disponible', 'Ausente') AS estado
FROM alumno
ORDER BY id_alumno;
```

A2 y A4 muestran Sin correo y Ausente; A1 y A3 muestran su correo y Disponible.

**Fechas, conversiones y formato**

```sql
SELECT TO_CHAR(DATE '2026-01-15', 'DD/MM/YYYY') AS fecha,
       TO_CHAR(ADD_MONTHS(DATE '2026-01-15', 2),
               'DD/MM/YYYY') AS dos_meses,
       TO_DATE('15/01/2026', 'DD/MM/YYYY') AS fecha_convertida
FROM dual;
```

Con calendario gregoriano (NLS_CALENDAR), los dos primeros valores son 15/01/2026 y 15/03/2026. El tercero es un DATE cuya visualización depende de la configuración del cliente. TO_CHAR formatea, TO_DATE convierte texto a fecha y TO_TIMESTAMP convierte texto a marca temporal. <mark>SYSDATE devuelve la fecha y hora del servidor como DATE; SYSTIMESTAMP incluye fracciones y zona; CURRENT_DATE utiliza la zona horaria de sesión.</mark> TRUNC(fecha) devuelve la fecha a medianoche. Sumar 1 a un DATE añade un día. ADD_MONTHS suma meses; MONTHS_BETWEEN calcula una diferencia en meses con reglas específicas de Oracle. Conviene usar formatos explícitos para evitar depender de NLS_DATE_FORMAT.

### 3.7. Pseudocolumnas y limitación de filas

<mark>ROWNUM asigna números según el orden en que se seleccionan filas en un bloque de consulta. No equivale a ROW_NUMBER, que es una función analítica.</mark>

```sql
SELECT id_alumno, id_curso, nota
FROM (
    SELECT id_alumno, id_curso, nota
    FROM matricula
    ORDER BY nota DESC, id_alumno, id_curso
)
WHERE ROWNUM <= 2
ORDER BY nota DESC, id_alumno, id_curso;
```

Se obtienen A2-C1 con 9 y A1-C1 con 8. Si se filtra ROWNUM antes de ordenar en el mismo bloque, no se garantiza recuperar las dos mejores notas. Una condición ROWNUM > 1 en un bloque simple no devuelve filas. Desde Oracle 12c se puede emplear FETCH FIRST como en 3.2.

ROWID representa la localización de una fila en una tabla ordinaria; no es una clave de negocio permanente y puede cambiar con determinadas operaciones. LEVEL indica la profundidad de una consulta jerárquica (apartado 6.7).

## 4. Consultas sobre varias tablas

### 4.1. CROSS JOIN y producto cartesiano

<mark>Un <u>JOIN</u> (reunión) combina filas de dos fuentes sin modificarlas. `CROSS JOIN` no busca coincidencias: genera todas las parejas posibles (n × m si las fuentes tienen n y m filas).</mark>

```sql
SELECT a.id_alumno, c.id_curso
FROM alumno a
CROSS JOIN curso c;
```

Con cuatro alumnos y tres cursos, se obtienen doce parejas, aunque solo cuatro son matrículas reales.

### 4.2. INNER JOIN

<mark>INNER JOIN conserva las parejas que satisfacen ON.</mark>

```sql
SELECT a.nombre_alumno, c.nombre_curso, m.nota
FROM matricula m
JOIN alumno a ON a.id_alumno = m.id_alumno
JOIN curso c ON c.id_curso = m.id_curso
ORDER BY m.id_alumno, m.id_curso;
```

| nombre_alumno | nombre_curso | nota |
| --- | --- | --- |
| Ana | Bases de datos | 8 |
| Ana | Programación | 7 |
| Luis | Bases de datos | 9 |
| Eva | Programación | 6 |

No se obtiene Pablo ni Redes porque no tienen matrícula. La correspondencia entre claves explica la multiplicidad del resultado; Ana aparece dos veces. JOIN sin especificación de tipo equivale aquí a INNER JOIN.

### 4.3. LEFT JOIN, RIGHT JOIN y FULL OUTER JOIN

<mark>`LEFT JOIN` conserva todas las filas de la fuente izquierda. Por ejemplo, al partir de `alumno` y unir `matricula`, se obtiene una fila por matrícula coincidente. Si un alumno no tiene ninguna, se conserva su fila y SQL completa las columnas de `matricula` con `NULL`.</mark>

```sql
SELECT a.id_alumno, m.id_curso, m.nota
FROM alumno a
LEFT JOIN matricula m ON m.id_alumno = a.id_alumno
ORDER BY a.id_alumno, m.id_curso;
```

| id_alumno | id_curso | nota |
| --- | --- | --- |
| A1 | C1 | 8 |
| A1 | C2 | 7 |
| A2 | C1 | 9 |
| A3 | C2 | 6 |
| A4 | NULL | NULL |

<mark>A1 aparece dos veces porque tiene dos matrículas</mark>. <mark>A4 aparece una vez sin curso ni nota</mark>: <mark>esos nulos los genera el `JOIN`</mark>, no proceden de una matrícula guardada. Un <mark>`INNER JOIN` omitiría A4</mark>.

**Representación gráfica de los tipos de JOIN**

![Tipos de JOIN: INNER, LEFT, RIGHT, FULL y CROSS](../../recursos/ejemplos/sql-joins.svg)

Si A contiene los identificadores 1 y 2, y B contiene 2 y 3 (todos únicos y no nulos), al unirlos por igualdad se obtiene:

| Unión | Pares de identificadores (A.id, B.id) |
| --- | --- |
| <mark>`INNER JOIN`</mark> | <mark>(2, 2)</mark> |
| <mark>`LEFT JOIN`</mark> | <mark>(1, NULL), (2, 2)</mark> |
| <mark>`RIGHT JOIN`</mark> | <mark>(2, 2), (NULL, 3)</mark> |
| <mark>`FULL OUTER JOIN`</mark> | <mark>(1, NULL), (2, 2), (NULL, 3)</mark> |

<mark>`RIGHT JOIN` equivale a intercambiar las fuentes y usar `LEFT JOIN`</mark>. <mark>MySQL 8.4 no ofrece `FULL OUTER JOIN` nativo</mark>. Una reunión combina columnas de filas emparejadas; <mark>`UNION` reúne filas de resultados compatibles</mark>. <mark>Sin `ORDER BY`, no se garantiza el orden</mark>.

### 4.4. Diferencia entre ON y WHERE en OUTER JOIN

<mark>Supóngase que se desean todos los alumnos, pero solo las matrículas del curso C1.</mark>

```sql
SELECT a.id_alumno, m.id_curso
FROM alumno a
LEFT JOIN matricula m
    ON m.id_alumno = a.id_alumno
   AND m.id_curso = 'C1'
ORDER BY a.id_alumno;
```

| id_alumno | id_curso |
| --- | --- |
| A1 | C1 |
| A2 | C1 |
| A3 | NULL |
| A4 | NULL |

El filtro en `ON` deja a A3 sin coincidencia porque solo tiene matrícula en C2; a A4 tampoco le encuentra pareja. Ambos se conservan con `NULL`. Si el filtro `m.id_curso = 'C1'` se coloca en `WHERE`, se aplica después de la unión: elimina tanto la fila de A3 en C2 como la fila de A4 con `NULL`. Solo quedan A1 y A2.

### 4.5. OUTER JOIN y WHERE IS NULL

<mark>Un OUTER JOIN genera valores NULL en las columnas de la tabla que no aporta una fila coincidente.</mark> Para localizar esas filas, se comprueba mediante IS NULL una columna que no pueda ser nula en la tabla de origen, normalmente su clave primaria. Se utilizan los mismos datos A y B del apartado 4.3, suponiendo que ambos identificadores son no nulos.

**Representación gráfica de las reuniones externas con WHERE IS NULL**

![LEFT, RIGHT y FULL JOIN filtrados mediante IS NULL](../../recursos/ejemplos/sql-joins-is-null.svg)

| Tipo de JOIN | Filtro posterior a ON | Filas resultantes (A.id, B.id) |
| --- | --- | --- |
| <mark>LEFT JOIN</mark> | <mark>`WHERE b.id IS NULL`</mark> | <mark>(1, NULL)</mark> |
| <mark>RIGHT JOIN</mark> | <mark>`WHERE a.id IS NULL`</mark> | <mark>(NULL, 3)</mark> |
| <mark>FULL OUTER JOIN</mark> | <mark>`WHERE a.id IS NULL OR b.id IS NULL`</mark> | <mark>(1, NULL), (NULL, 3)</mark> |

En Oracle 19c se puede reproducir el ejemplo sin crear tablas adicionales, mediante dos expresiones comunes de tabla.

```sql
WITH a AS (
    SELECT 1 AS id FROM dual
    UNION ALL
    SELECT 2 FROM dual
),
b AS (
    SELECT 2 AS id FROM dual
    UNION ALL
    SELECT 3 FROM dual
)
SELECT a.id AS id_a, b.id AS id_b
FROM a
FULL OUTER JOIN b ON a.id = b.id
WHERE a.id IS NULL OR b.id IS NULL
ORDER BY COALESCE(a.id, b.id);
```

| id_a | id_b |
| --- | --- |
| 1 | NULL |
| NULL | 3 |

<mark>FULL OUTER JOIN con el filtro IS NULL identifica filas sin pareja de ambos lados. COALESCE(a.id, b.id) conserva el identificador disponible; seleccionar solo a.id devuelve NULL para las filas exclusivas de B.</mark>

En INNER JOIN con igualdad sobre estos identificadores, un filtro WHERE b.id IS NULL no devuelve filas, porque solo se conservan las parejas que satisfacen la igualdad. CROSS JOIN no genera nulos por falta de correspondencia, ya que no comprueba ninguna condición de reunión. Sin embargo, IS NULL sí puede utilizarse en INNER JOIN y CROSS JOIN para filtrar columnas que contengan nulos en los datos originales. Para consultar las filas de A sin pareja, también puede emplearse NOT EXISTS (apartado 6.2).

### 4.6. USING, NATURAL JOIN y SELF JOIN

<mark>USING (columna) permite un JOIN por igualdad cuando las fuentes tienen una columna con el mismo nombre.</mark> En Oracle, la columna indicada en USING se selecciona sin el prefijo de tabla. NATURAL JOIN utiliza todas las columnas homónimas; añadir una columna a una tabla puede cambiar inesperadamente la condición, por lo que es preferible una condición explícita.

Un SELF JOIN (autorreunión) utiliza la misma tabla con alias distintos. Para hallar parejas de alumnos del mismo centro, evitando la repetición simétrica y la coincidencia consigo mismo:

```sql
SELECT a1.id_alumno AS primero, a2.id_alumno AS segundo
FROM alumno a1
JOIN alumno a2
    ON a1.id_centro = a2.id_centro
   AND a1.id_alumno < a2.id_alumno
ORDER BY primero, segundo;
```

Resultado: A1-A2 y A3-A4.

## 5. Agrupaciones, agregaciones y operaciones de conjuntos

### 5.1. Funciones de agregación

| Función | Resultado |
| --- | --- |
| <mark>COUNT(*)</mark> | <mark>Número de filas.</mark> |
| <mark>COUNT(expresión)</mark> | <mark>Número de valores no nulos.</mark> |
| <mark>COUNT(DISTINCT expresión)</mark> | <mark>Número de valores distintos no nulos.</mark> |
| <mark>SUM</mark> | <mark>Suma de valores no nulos.</mark> |
| <mark>AVG</mark> | <mark>Media de valores no nulos.</mark> |
| <mark>MIN, MAX</mark> | <mark>Extremos de valores no nulos.</mark> |

```sql
SELECT COUNT(*) AS filas, COUNT(email) AS con_correo,
       COUNT(DISTINCT id_centro) AS centros
FROM alumno;
```

| filas | con_correo | centros |
| --- | --- | --- |
| 4 | 2 | 2 |

<mark>Sin `GROUP BY`, una entrada vacía produce una fila con los recuentos a cero y `SUM`, `AVG`, `MIN` y `MAX` a `NULL`</mark>. <mark>Si la entrada contiene tres filas y todas tienen `email` a `NULL`, `COUNT(*)` devuelve 3 y `COUNT(email)` devuelve 0</mark>. <mark>`AVG` divide por el número de valores no nulos y devuelve `NULL` cuando todos son nulos</mark>. Con `GROUP BY` ordinario, una entrada vacía produce cero grupos. Las extensiones de agrupación pueden generar un total general.

### 5.2. GROUP BY y HAVING

```sql
SELECT id_curso, COUNT(*) AS cantidad,
       AVG(nota) AS media
FROM matricula
GROUP BY id_curso
HAVING COUNT(*) >= 2
ORDER BY id_curso;
```

| id_curso | cantidad | media |
| --- | --- | --- |
| C1 | 2 | 8,5 |
| C2 | 2 | 6,5 |

<mark>WHERE elimina filas antes de agrupar; HAVING elimina grupos. La regla portable es seleccionar columnas agrupadas o expresiones agregadas. Algunos gestores admiten otras columnas si existe dependencia funcional demostrable.</mark>

Si WHERE nota >= 7 se aplicara antes, C2 conservaría una sola fila y no superaría HAVING. Para filtrar grupos por agregados del mismo nivel se utiliza `HAVING`.

`GROUPING SETS` calcula agregados para varios conjuntos de agrupación en una consulta. `ROLLUP(mes, unidad_id)` agrupa por mes y unidad, por mes y por el conjunto vacío, que da el total general. El orden de las columnas determina los subtotales. `CUBE` añade todas las combinaciones, incluido en este ejemplo el subtotal por unidad. El soporte varía entre gestores.

### 5.3. Agrupar incluyendo filas sin correspondencia

```sql
SELECT c.id_curso, COUNT(m.id_alumno) AS matriculas,
       AVG(m.nota) AS media
FROM curso c
LEFT JOIN matricula m ON m.id_curso = c.id_curso
GROUP BY c.id_curso
ORDER BY c.id_curso;
```

| id_curso | matriculas | media |
| --- | --- | --- |
| C1 | 2 | 8,5 |
| C2 | 2 | 6,5 |
| C3 | 0 | NULL |

<mark>Para C3, COUNT(*) devolvería 1 debido a la fila completada con nulos. COUNT(m.id_alumno) devuelve cero porque ese identificador solo es no nulo cuando hay una matrícula real.</mark>

### 5.4. Operaciones de conjuntos

<mark>UNION, INTERSECT y EXCEPT (MINUS en Oracle 19c) combinan resultados con igual número de columnas y tipos compatibles. Las columnas se corresponden por posición, no por nombre.</mark>

| Operación | Resultado habitual |
| --- | --- |
| <mark>UNION</mark> | <mark>Filas de ambas consultas sin duplicados.</mark> |
| <mark>UNION ALL</mark> | <mark>Filas de ambas, conservando multiplicidades.</mark> |
| <mark>INTERSECT</mark> | <mark>Filas comunes, sin duplicados.</mark> |
| <mark>EXCEPT / MINUS</mark> | <mark>Filas de la primera que no aparecen en la segunda, sin duplicados.</mark> |

Los modificadores ALL de INTERSECT y EXCEPT conservan multiplicidades según las reglas de multiconjuntos cuando están soportados. Oracle 19c utiliza MINUS para diferencia en lugar de EXCEPT, y no admite INTERSECT ALL ni MINUS ALL. El ORDER BY final se aplica al resultado compuesto.

```sql
SELECT id_alumno FROM matricula WHERE id_curso = 'C1'
INTERSECT
SELECT id_alumno FROM matricula WHERE id_curso = 'C2'
ORDER BY id_alumno;
```

Resultado: A1. UNION daría A1, A2 y A3; UNION ALL devolvería cuatro filas, dos de ellas A1. MINUS en Oracle (EXCEPT en otros dialectos), con C1 como primera consulta y C2 como segunda, devolvería A2.

## 6. Subconsultas, CTE y funciones de ventana

### 6.1. Subconsultas escalares y de varias filas

<mark>Una <u>subconsulta</u> es una consulta dentro de otra. Una subconsulta escalar devuelve una sola columna: si da una fila, se toma su valor; si no da ninguna, se toma `NULL`; si da varias, Oracle devuelve ORA-01427.</mark> Con `GROUP BY` puede haber una fila agregada por grupo.

```sql
SELECT id_alumno, id_curso, nota
FROM matricula
WHERE nota > (SELECT AVG(nota) FROM matricula)
ORDER BY id_alumno, id_curso;
```

La media global es (8 + 7 + 9 + 6)/4 = 7,5. Se obtienen A1-C1 y A2-C1.

```sql
SELECT id_alumno, nombre_alumno
FROM alumno
WHERE id_alumno IN (
    SELECT id_alumno
    FROM matricula
    WHERE id_curso = 'C1'
)
ORDER BY id_alumno;
```

Resultado: Ana y Luis. `IN` comprueba pertenencia. `x > ANY` (también `SOME`) exige superar al menos un valor; `x > ALL`, superarlos todos. Si la subconsulta está vacía, `ANY` es falso y `ALL`, verdadero. Los nulos pueden dar `UNKNOWN`.

### 6.2. Subconsultas correlacionadas y EXISTS

<mark>Una subconsulta correlacionada hace referencia a columnas del nivel exterior. Conceptualmente se evalúa con los valores de cada fila exterior, aunque el optimizador puede transformarla.</mark>

```sql
SELECT a.id_alumno, a.nombre_alumno
FROM alumno a
WHERE EXISTS (
    SELECT 1
    FROM matricula m
    WHERE m.id_alumno = a.id_alumno
)
ORDER BY a.id_alumno;
```

Resultado: A1, A2 y A3. EXISTS comprueba si la subconsulta contiene al menos una fila; no importa el valor seleccionado. A diferencia de JOIN, esta condición no multiplica las filas exteriores por el número de coincidencias.

**Alumnos sin matrícula**

```sql
SELECT a.id_alumno, a.nombre_alumno
FROM alumno a
WHERE NOT EXISTS (
    SELECT 1
    FROM matricula m
    WHERE m.id_alumno = a.id_alumno
);
```

Resultado: A4. NOT EXISTS suele ser una forma clara de expresar ausencia de correspondencia.

### 6.3. NOT IN y el problema de los nulos

<mark>Si una lista contiene NULL, la expresión 2 NOT IN (1, NULL) equivale a comprobar 2 <> 1 AND 2 <> NULL, cuyo resultado es UNKNOWN. Por ello, un NOT IN con una subconsulta nullable puede eliminar filas inesperadamente.</mark> Se puede utilizar NOT EXISTS con la correlación apropiada o excluir explícitamente los valores nulos si esa es la semántica buscada.

### 6.4. Consultas universales: división relacional

Para seleccionar los alumnos matriculados en todos los cursos, se expresa que no existe un curso en el que el alumno no esté matriculado.

```sql
SELECT a.id_alumno
FROM alumno a
WHERE NOT EXISTS (
    SELECT 1
    FROM curso c
    WHERE NOT EXISTS (
        SELECT 1
        FROM matricula m
        WHERE m.id_alumno = a.id_alumno
          AND m.id_curso = c.id_curso
    )
);
```

<mark>En la base de ejemplo no se devuelve ninguna fila, pues C3 no tiene matrículas. Si el universo de cursos estuviera vacío, todos los alumnos satisfarían la condición universal. Este comportamiento se denomina verdad vacía. No equivale a consultar alumnos matriculados en cualquiera de los cursos.</mark>

### 6.5. Tablas derivadas y expresiones comunes de tabla

<mark>Una tabla derivada es una subconsulta en FROM. Una expresión común de tabla (CTE, Common Table Expression) se define mediante WITH y facilita descomponer consultas complejas.</mark>

```sql
WITH medias AS (
    SELECT id_curso, AVG(nota) AS media
    FROM matricula
    GROUP BY id_curso
)
SELECT c.nombre_curso, m.media
FROM medias m
JOIN curso c ON c.id_curso = m.id_curso
WHERE m.media >= 7;
```

Resultado: Bases de datos, media 8,5. Una CTE tiene el alcance de la instrucción; no es una tabla permanente ni implica necesariamente materialización.

Una CTE recursiva incluye un término inicial y otro recursivo que genera nuevas filas a partir del resultado anterior.

```sql
WITH numeros(n) AS (
    SELECT 1 FROM dual
    UNION ALL
    SELECT n + 1 FROM numeros WHERE n < 4
)
SELECT n FROM numeros ORDER BY n;
```

Resultado: 1, 2, 3 y 4. La condición n < 4 limita la generación. En consultas jerárquicas deben controlarse ciclos, duplicados y condiciones de terminación. Oracle y SQL Server utilizan WITH sin la palabra RECURSIVE; PostgreSQL y MySQL requieren WITH RECURSIVE para esta clase de CTE.

### 6.6. Funciones de ventana

<mark>Una función de ventana calcula un valor utilizando un conjunto de filas relacionado con cada fila actual sin reducir necesariamente el número de filas. OVER especifica la ventana; PARTITION BY separa grupos y ORDER BY define su orden interno.</mark>

```sql
SELECT id_alumno, id_curso, nota,
       AVG(nota) OVER (PARTITION BY id_curso) AS media_curso,
       RANK() OVER (
           PARTITION BY id_curso ORDER BY nota DESC
       ) AS posicion
FROM matricula
ORDER BY id_curso, posicion;
```

| id_alumno | id_curso | nota | media_curso | posicion |
| --- | --- | --- | --- | --- |
| A2 | C1 | 9 | 8,5 | 1 |
| A1 | C1 | 8 | 8,5 | 2 |
| A1 | C2 | 7 | 6,5 | 1 |
| A3 | C2 | 6 | 6,5 | 2 |

| Función | Comportamiento |
| --- | --- |
| <mark>ROW_NUMBER</mark> | <mark>Numera filas consecutivamente; necesita desempate para un orden determinista.</mark> |
| <mark>RANK</mark> | <mark>Empates con mismo rango y saltos posteriores.</mark> |
| <mark>DENSE_RANK</mark> | <mark>Empates con mismo rango sin saltos.</mark> |
| <mark>LAG / LEAD</mark> | <mark>Accede a valores de filas anteriores o posteriores dentro de la ventana.</mark> |
| <mark>SUM / AVG OVER</mark> | <mark>Agrega sobre la ventana sin colapsar sus filas.</mark> |

Para valores ordenados 10, 10, 8, ROW_NUMBER produce 1, 2, 3, RANK produce 1, 1, 3 y DENSE_RANK produce 1, 1, 2. Las cláusulas ROWS y RANGE delimitan marcos dentro de la partición; ROWS cuenta posiciones físicas en el orden de la ventana, RANGE considera valores de ordenación y pares equivalentes según el marco. Un acumulado puede expresarse con ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW. Para filtrar rangos se utiliza una subconsulta o CTE, ya que WHERE se resuelve antes de la ventana.

### 6.7. Consultas jerárquicas en Oracle

<mark>Oracle dispone de START WITH y CONNECT BY PRIOR para recorrer jerarquías padre-hijo. Se utiliza una tabla independiente.</mark>

```sql
CREATE TABLE unidad (
    id NUMBER PRIMARY KEY,
    nombre VARCHAR2(40) NOT NULL,
    id_padre NUMBER REFERENCES unidad (id)
);

INSERT INTO unidad VALUES (1, 'Dirección', NULL);
INSERT INTO unidad VALUES (2, 'Formación', 1);
INSERT INTO unidad VALUES (3, 'Sistemas', 1);
INSERT INTO unidad VALUES (4, 'Cursos', 2);
COMMIT;

SELECT LEVEL AS nivel, id, nombre
FROM unidad
START WITH id_padre IS NULL
CONNECT BY PRIOR id = id_padre
ORDER SIBLINGS BY id;
```

| nivel | id | nombre |
| --- | --- | --- |
| 1 | 1 | Dirección |
| 2 | 2 | Formación |
| 3 | 4 | Cursos |
| 2 | 3 | Sistemas |

START WITH identifica las raíces; PRIOR id referencia el identificador de la fila padre en este recorrido. CONNECT BY relaciona su identificador con id_padre de los hijos. ORDER SIBLINGS BY ordena hermanos sin destruir la jerarquía. NOCYCLE permite recorrer datos con ciclos según las reglas de Oracle; CONNECT_BY_ISCYCLE identifica ciclos con esa opción. SYS_CONNECT_BY_PATH construye rutas. Una alternativa portable cuando el motor la soporta es una CTE recursiva.

## 7. Manipulación de datos y transacciones

### 7.1. INSERT, UPDATE y DELETE

<mark>INSERT añade filas; UPDATE modifica filas existentes; DELETE elimina filas. En UPDATE y DELETE, omitir WHERE afecta a todas las filas de la tabla objetivo.</mark> Los siguientes ejemplos Oracle se ejecutan con autocommit desactivado, en una sesión sin cambios pendientes. La primera modificación inicia implícitamente una transacción que finalmente se revierte.

```sql
INSERT INTO matricula (id_alumno, id_curso, nota)
VALUES ('A4', 'C3', 5);

UPDATE matricula
SET nota = nota + 1
WHERE id_alumno = 'A4' AND id_curso = 'C3';

SELECT nota FROM matricula
WHERE id_alumno = 'A4' AND id_curso = 'C3';

DELETE FROM matricula
WHERE id_alumno = 'A4' AND id_curso = 'C3';

ROLLBACK;
```

La consulta intermedia devuelve 6. INSERT también puede recibir el resultado de SELECT si sus columnas son compatibles con el destino. UPDATE puede utilizar expresiones calculadas y subconsultas. Las restricciones se mantienen durante las modificaciones según las reglas de comprobación del SGBD.

### 7.2. MERGE y operaciones de inserción o actualización

<mark>`MERGE` compara una fuente con una tabla destino y permite aplicar acciones diferentes según la correspondencia entre filas</mark>. <mark>Las acciones admitidas dependen del SGBD</mark>. <mark>En Oracle 19c, `DELETE WHERE` dentro de la rama de actualización solo puede borrar filas que el propio `MERGE` ha actualizado y evalúa sus valores nuevos</mark>. En PostgreSQL 17, `DELETE` puede ser una acción independiente de una rama.

El ejemplo Oracle utiliza una fuente definida mediante dos consultas a `DUAL`.

```sql
MERGE INTO matricula m
USING (
    SELECT 'A4' id_alumno, 'C3' id_curso, 5 nota FROM dual
    UNION ALL
    SELECT 'A1', 'C1', 9 FROM dual
) s
ON (m.id_alumno = s.id_alumno AND m.id_curso = s.id_curso)
WHEN MATCHED THEN
    UPDATE SET nota = s.nota
WHEN NOT MATCHED THEN
    INSERT (id_alumno, id_curso, nota)
    VALUES (s.id_alumno, s.id_curso, s.nota);

ROLLBACK;
```

Se actualizaría A1-C1 a 9 y se insertaría A4-C3 con 5. Debe evitarse que varias filas de la fuente intenten modificar la misma fila destino. En Oracle no pueden actualizarse las columnas utilizadas en la condición ON de MERGE. MERGE y los mecanismos de upsert no son necesariamente equivalentes en concurrencia. PostgreSQL ofrece INSERT ... ON CONFLICT y MySQL INSERT ... ON DUPLICATE KEY UPDATE como extensiones propias.

### 7.3. Diferencias entre DELETE, TRUNCATE y DROP

| Instrucción | Filas | Estructura | WHERE |
| --- | --- | --- | --- |
| <mark>DELETE</mark> | <mark>Elimina las seleccionadas o todas.</mark> | <mark>Conservada.</mark> | <mark>Sí.</mark> |
| <mark>TRUNCATE</mark> | <mark>Vacía la tabla o conjunto especificado.</mark> | <mark>Conservada.</mark> | <mark>No.</mark> |
| <mark>DROP TABLE</mark> | <mark>Elimina la tabla y sus datos.</mark> | <mark>Eliminada.</mark> | <mark>No.</mark> |

<mark>TRUNCATE evita normalmente el borrado fila a fila. Conserva la definición de tabla e índices, pero vacía sus datos.</mark> Puede estar limitado por FK, reiniciar identidades y activar disparadores específicos según el motor. Se registran las operaciones necesarias para la recuperación; no equivale a ausencia de registro.

| Motor | TRUNCATE y transacciones | Particularidad |
| --- | --- | --- |
| <mark>PostgreSQL</mark> | <mark>Puede revertirse dentro de una transacción.</mark> | <mark>Admite disparadores ON TRUNCATE y opciones RESTART IDENTITY o CONTINUE IDENTITY.</mark> |
| <mark>MySQL 8.4</mark> | <mark>Produce confirmación implícita; no se deshace con ROLLBACK.</mark> | <mark>Exige privilegio DROP, reinicia AUTO_INCREMENT y no activa disparadores DELETE.</mark> |
| <mark>Oracle Database</mark> | <mark>No admite ROLLBACK de TRUNCATE de una tabla ordinaria.</mark> | <mark>Conserva la definición de la tabla e índices, eliminando sus datos.</mark> |

No debe confundirse la atomicidad de determinadas operaciones DDL frente a fallos con la capacidad de revertirlas desde una transacción de usuario.

### 7.4. Transacciones y propiedades ACID

<mark>Una <u>transacción</u> agrupa operaciones en una unidad lógica de trabajo, con garantías de atomicidad, consistencia, aislamiento y durabilidad (ACID). Las instrucciones de control de transacciones permiten aplicar estas garantías desde SQL.</mark>

En Oracle la transacción se inicia implícitamente con las operaciones pertinentes o mediante SET TRANSACTION; START TRANSACTION o BEGIN se emplean en otros motores. <mark>COMMIT confirma; ROLLBACK revierte; SAVEPOINT marca un punto de recuperación parcial. El modo autocommit confirma automáticamente instrucciones individuales, salvo que exista una transacción explícita o una configuración diferente.</mark>

```sql
UPDATE matricula SET nota = 9
WHERE id_alumno = 'A1' AND id_curso = 'C1';

SAVEPOINT cambio_parcial;
UPDATE matricula SET nota = 10
WHERE id_alumno = 'A2' AND id_curso = 'C1';

ROLLBACK TO cambio_parcial;

SELECT id_alumno, nota FROM matricula
WHERE id_curso = 'C1' ORDER BY id_alumno;

ROLLBACK;
```

La consulta intermedia devuelve A1 con 9 y A2 con 9. El primer cambio se conserva dentro de la transacción tras revertir al punto de recuperación. El ROLLBACK final restablece los datos iniciales. ROLLBACK TO conserva el punto indicado y elimina los puntos posteriores. COMMIT y ROLLBACK completo eliminan todos los puntos de salvaguarda.

**Configuración de una transacción en Oracle**

```sql
SET TRANSACTION READ ONLY;

SELECT COUNT(*) FROM matricula;

COMMIT;
```

La consulta devuelve 4 en el estado inicial. SET TRANSACTION establece características de la transacción actual, como aislamiento o modo de acceso READ ONLY o READ WRITE. <mark>Debe configurarse antes de las consultas cuando lo exijan las reglas del gestor. En Oracle no se inicia una transacción con BEGIN: BEGIN abre un bloque PL/SQL.</mark> SET TRANSACTION debe ser la primera instrucción de la transacción; también se puede utilizar SET TRANSACTION ISOLATION LEVEL SERIALIZABLE. Oracle no dispone de RELEASE SAVEPOINT como instrucción SQL. PostgreSQL admite BEGIN, START TRANSACTION y RELEASE SAVEPOINT; esta última elimina el punto indicado y los posteriores sin revertir los cambios.

### 7.5. Concurrencia y niveles de aislamiento

<mark>La lectura sucia, la lectura no repetible, la lectura fantasma, la actualización perdida y las anomalías de serialización son fenómenos de concurrencia. Las garantías concretas dependen del motor y de su configuración.</mark>

Oracle 19c ofrece READ COMMITTED (predeterminado) y SERIALIZABLE, además de transacciones READ ONLY. Utiliza consistencia de lectura por sentencia en READ COMMITTED y por transacción en SERIALIZABLE; un conflicto de actualización puede causar ORA-08177 y requerir reintento. No ofrece READ UNCOMMITTED ni REPEATABLE READ como niveles seleccionables. En PostgreSQL, READ UNCOMMITTED se comporta como READ COMMITTED y REPEATABLE READ también impide lecturas fantasma, pero puede admitir anomalías de serialización. La ejecución serializable puede abortar una transacción que deberá reintentarse completa.

Los bloqueos y el control multiversión (MVCC, Multi-Version Concurrency Control) son técnicas de concurrencia. READ COMMITTED es también el aislamiento predeterminado de PostgreSQL y SQL Server; InnoDB de MySQL utiliza por defecto REPEATABLE READ. Estas configuraciones pueden cambiar. En el modelo estándar, SERIALIZABLE exige un resultado equivalente a algún orden serial, sin obligar a ejecutar físicamente una transacción cada vez.

En Oracle, el nivel denominado SERIALIZABLE utiliza una instantánea de transacción y detección de conflictos de escritura; la protección de invariantes entre varias filas puede requerir restricciones o bloqueos explícitos. Los bloqueos pueden aplicarse a filas, tablas u otros recursos según el motor, y no son exclusivos de SERIALIZABLE. Un interbloqueo (deadlock) ocurre cuando varias transacciones esperan recursos que mantienen las demás. El SGBD puede detectar el ciclo y resolverlo mediante un error. En Oracle un interbloqueo puede revertir la sentencia afectada (ORA-00060), sin revertir necesariamente toda la transacción. Mantener transacciones cortas, acceder a recursos en orden consistente y gestionar reintentos reduce problemas.

#### 7.5.1. Trazas de anomalías de concurrencia

Los ejemplos describen dos sesiones sobre una misma base de datos. Cada caso comienza con los datos iniciales y supone un nivel de aislamiento que permite el fenómeno.

| Paso | Sesión 1: lectura no repetible | Sesión 2 |
| --- | --- | --- |
| 1 | Lee nota de A1-C1: 8. | — |
| 2 | — | Cambia la nota a 9 y confirma. |
| 3 | Vuelve a leer A1-C1: 9. | — |

| Paso | Sesión 1: lectura fantasma | Sesión 2 |
| --- | --- | --- |
| 1 | Cuenta matrículas de C3: 0. | — |
| 2 | — | Inserta A4-C3 y confirma. |
| 3 | Repite el recuento de C3: 1. | — |

La lectura no repetible se refiere a cambios sobre filas ya observadas; la lectura fantasma, al conjunto de filas que satisface una condición. Una lectura sucia se produciría si la primera sesión observara los cambios de la segunda antes de su confirmación.

### 7.6. Transacciones locales y distribuidas

<mark>Transacción local: un recurso transaccional. <u>Transacción distribuida</u>: varios recursos coordinados para confirmar o revertir conjuntamente.</mark>

<mark>El protocolo de confirmación en dos fases (2PC, Two-Phase Commit) utiliza un coordinador:</mark>

**Protocolo de confirmación en dos fases (2PC)**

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
    A["Coordinador"] --> B["Fase 1: solicitar preparación"]
    B --> C["Participante A: voto"]
    B --> D["Participante B: voto"]
    C --> E{"¿Todos preparados?"}
    D --> E
    E -->|Sí| F["Fase 2: ordenar COMMIT"]
    E -->|No| G["Fase 2: ordenar ROLLBACK"]
    F --> H["Confirmación de participantes"]
    G --> I["Reversión de participantes"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,E,F,G categoria;
    class C,D,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Preparación: cada participante vota si puede confirmar. Decisión: COMMIT si todos están preparados; ROLLBACK en caso contrario. Si falla el coordinador, los participantes preparados pueden quedar pendientes de la decisión.

Monitores de transacciones: IBM CICS y Oracle Tuxedo. JTA (Java Transaction API, actualmente Jakarta Transactions) permite gestionar transacciones en servidores de aplicaciones. XA (X/Open XA) define una interfaz entre coordinadores y recursos transaccionales.

Oracle coordina transacciones distribuidas, por ejemplo mediante enlaces de base de datos (database links), con el protocolo de dos fases cuando corresponde. PostgreSQL dispone de PREPARE TRANSACTION, COMMIT PREPARED y ROLLBACK PREPARED para coordinadores externos, si se configura la capacidad de transacciones preparadas. No debe confundirse PREPARE TRANSACTION con PREPARE de una consulta parametrizada.

### 7.7. Registro de transacciones y operaciones masivas

<mark>Registro de transacciones: recuperación y durabilidad. Oracle: redo para recuperar cambios; undo para revertirlos y mantener consistencia de lectura. PostgreSQL: WAL (Write-Ahead Logging). Agotar espacio puede impedir nuevas operaciones, según el gestor y su configuración.</mark>

Procesar por lotes reduce el tamaño de las transacciones y la duración de bloqueos. Confirmar cada lote permite resultados parciales: se pierde atomicidad global y se necesitan criterios estables de reanudación. LIMIT, TOP y ROWID tienen sintaxis y disponibilidad propias de cada motor.

## 8. Vistas, índices, permisos y acceso desde aplicaciones

### 8.1. Vistas

<mark>Una <u>vista</u> es una consulta almacenada que se utiliza como fuente de datos. Una vista ordinaria no guarda normalmente una copia independiente del resultado.</mark>

```sql
CREATE VIEW v_matriculas AS
SELECT a.id_alumno, a.nombre_alumno, c.nombre_curso, m.nota
FROM matricula m
JOIN alumno a ON a.id_alumno = m.id_alumno
JOIN curso c ON c.id_curso = m.id_curso;

SELECT nombre_alumno, nombre_curso
FROM v_matriculas
WHERE nota >= 8
ORDER BY nombre_alumno;
```

Resultado: Ana y Luis, ambos en Bases de datos. No todas las vistas son actualizables; agrupaciones, DISTINCT y reuniones pueden impedir actualizaciones directas. WITH CHECK OPTION en vistas actualizables impide modificaciones que dejen filas fuera de su condición, con detalles dependientes del motor.

Una vista materializada conserva resultados físicamente y requiere actualización o refresco. Mejora ciertas consultas a costa de almacenamiento y posibles datos desactualizados.

### 8.2. Índices y optimización en Oracle

<mark>Un índice puede reducir el coste de acceso a los datos. Oracle utiliza habitualmente índices B-tree, adecuados para igualdad y rangos. También dispone de índices bitmap (útiles en ciertos entornos analíticos, no apropiados para toda carga concurrente), índices basados en funciones e índices compuestos.</mark>

```sql
CREATE INDEX idx_matricula_curso ON matricula (id_curso);

EXPLAIN PLAN FOR
SELECT id_alumno, nota
FROM matricula
WHERE id_curso = 'C1';

SELECT * FROM TABLE(DBMS_XPLAN.DISPLAY);
```

EXPLAIN PLAN FOR registra un plan estimado para sentencias como SELECT, INSERT, UPDATE, DELETE y MERGE; no se utiliza para DROP TABLE. DBMS_XPLAN.DISPLAY lo presenta. DBMS_XPLAN.DISPLAY_CURSOR permite consultar el plan de un cursor ejecutado, con estadísticas reales si se han recopilado y se dispone de permisos. En tablas pequeñas se puede preferir TABLE ACCESS FULL a INDEX RANGE SCAN. El optimizador usa estadísticas y estima costes; no garantiza un plan concreto. Los índices ocupan espacio y aumentan el coste de escritura.

Un índice compuesto suele ser especialmente útil por su prefijo inicial; el optimizador puede aplicar otras técnicas. No se garantiza un orden sin ORDER BY. Oracle no crea automáticamente índices para todas las claves foráneas. Un índice basado en funciones puede facilitar condiciones como UPPER(nombre_alumno).

En PostgreSQL, `EXPLAIN` muestra el plan estimado. `EXPLAIN (FORMAT JSON)` devuelve el plan en JSON con las estimaciones de coste activadas por defecto. `COSTS FALSE` omite esas estimaciones. `EXPLAIN ANALYZE` ejecuta la instrucción y aporta medidas reales.

### 8.3. Privilegios y roles en Oracle

Se distinguen <mark>privilegios de sistema (por ejemplo CREATE SESSION, CREATE TABLE, CREATE PROCEDURE) y privilegios sobre objetos (SELECT, INSERT, UPDATE, DELETE, REFERENCES, EXECUTE)</mark>. Los <mark>roles agrupan privilegios</mark>. <mark>GRANT concede y REVOKE retira</mark>; debe aplicarse <mark>mínimo privilegio</mark>. <mark>En Transact-SQL, `DENY` deniega explícitamente un permiso y, como regla general, prevalece sobre una concesión obtenida por pertenencia a roles</mark>; existen <mark>excepciones documentadas, como determinados permisos de columna y propietarios de objetos</mark>.

En Oracle Database, `CREATE USER nombre IDENTIFIED BY contraseña` crea una cuenta autenticada mediante contraseña. En una base de datos conectable (PDB), un administrador autorizado puede crear un usuario local y concederle separadamente el privilegio de conexión `CREATE SESSION`. El identificador `contraseña` representa una credencial individual segura que debe sustituirse antes de ejecutar la sentencia; la creación de la cuenta no otorga automáticamente el permiso de iniciar sesión.

Ejemplo de administración independiente, por un usuario autorizado a crear roles y conceder permisos sobre sus objetos:

```sql
CREATE ROLE lector_formacion;
GRANT SELECT ON alumno TO lector_formacion;
GRANT SELECT ON curso TO lector_formacion;
GRANT SELECT ON centro TO lector_formacion;
GRANT SELECT ON matricula TO lector_formacion;
REVOKE SELECT ON alumno FROM lector_formacion;

GRANT UPDATE (nota) ON matricula TO lector_formacion;
GRANT SELECT ON seq_revision TO lector_formacion;
```

SELECT sobre una secuencia Oracle permite utilizar NEXTVAL y CURRVAL. Oracle permite restringir determinados privilegios como UPDATE, INSERT y REFERENCES a columnas; para limitar SELECT a columnas, puede concederse acceso a una vista que exponga solo esas columnas. PostgreSQL admite GRANT SELECT por columnas y USAGE sobre esquemas y secuencias.

En MySQL 8.4, `RENAME USER 'lector'@'localhost' TO 'consulta'@'localhost';` cambia el nombre de una cuenta existente conservando sus privilegios. Requiere autorización administrativa y que la cuenta destino no exista; pueden existir restricciones por objetos que identifiquen la cuenta anterior como DEFINER. En PostgreSQL la operación análoga se expresa mediante `ALTER ROLE lector RENAME TO consulta`; no es sintaxis universal.

WITH GRANT OPTION permite delegar privilegios de objeto a usuarios cuando proceda; WITH ADMIN OPTION se utiliza para roles y privilegios de sistema. Los privilegios sobre objetos no se obtienen automáticamente por conocer su nombre o mediante un sinónimo. Para compilar unidades PL/SQL con derechos del definidor, los permisos necesarios sobre objetos ajenos deben concederse directamente, no depender únicamente de roles.

### 8.4. SQL estático, dinámico y parametrizado

<mark>SQL estático tiene estructura conocida previamente. SQL dinámico construye o selecciona instrucciones durante la ejecución. Los parámetros separan valores de código y ayudan a impedir inyección SQL.</mark>

**Variable de enlace en un cliente Oracle compatible con SQL*Plus**

```sql
VARIABLE p_id VARCHAR2(10)
EXEC :p_id := 'A1';

SELECT id_alumno, nombre_alumno
FROM alumno
WHERE id_alumno = :p_id;
```

VARIABLE y EXEC son órdenes del cliente; :p_id es una variable de enlace. Devuelve A1 y Ana. Los controladores de aplicaciones definen su propia sintaxis de parámetros.

## 9. Procedimientos y funciones almacenadas

### 9.1. Concepto, finalidad y diferencias

<mark>Una <u>rutina almacenada</u> es un objeto de base de datos que contiene lógica reutilizable ejecutada en el servidor. Los procedimientos y las funciones pueden recibir parámetros, consultar datos y realizar operaciones permitidas por su dialecto.</mark>

| Elemento | Procedimiento | Función |
| --- | --- | --- |
| <mark>Finalidad habitual</mark> | <mark>Ejecutar una operación o flujo de trabajo.</mark> | <mark>Obtener un valor o conjunto de valores.</mark> |
| <mark>Invocación</mark> | <mark>CALL en SQL estándar, PostgreSQL y MySQL; EXEC en SQL Server.</mark> | <mark>En expresiones o fuentes de consulta cuando el motor lo permite.</mark> |
| <mark>Retorno</mark> | <mark>Parámetros de salida, conjuntos de resultados u otros mecanismos del motor.</mark> | <mark>Tipo de retorno declarado.</mark> |
| <mark>Efectos y transacciones</mark> | <mark>Dependen del contexto y del motor.</mark> | <mark>Pueden estar más restringidos por el lenguaje y el contexto.</mark> |

No es correcto afirmar que una función nunca puede modificar datos en ningún SGBD o que todos los procedimientos pueden ejecutar COMMIT en cualquier contexto. Las reglas concretas dependen del motor.

### 9.2. Fundamentos de PL/SQL

<mark>PL/SQL (Procedural Language/SQL) es la extensión procedimental de Oracle. Integra SQL con variables, estructuras de control, excepciones y subprogramas. SQL/PSM define un modelo normalizado de módulos almacenados, pero PL/SQL tiene su propia sintaxis.</mark>

#### 9.2.1. Bloques, declaraciones y asignaciones

<mark>Un bloque anónimo se ejecuta sin crear una rutina almacenada. DECLARE introduce las declaraciones opcionales, BEGIN inicia la parte ejecutable, EXCEPTION permite tratar errores y END cierra el bloque.</mark> En una rutina con AS o IS las declaraciones se sitúan después de esa palabra, sin DECLARE adicional. El punto y coma de END; cierra el bloque; la barra aislada ordena al cliente ejecutar el bloque almacenado en su búfer.

```sql
SET SERVEROUTPUT ON

DECLARE
    v_nota matricula.nota%TYPE := 8;
    v_fila alumno%ROWTYPE;
BEGIN
    SELECT * INTO v_fila
    FROM alumno
    WHERE id_alumno = 'A1';

    v_nota := v_nota + 1;
    DBMS_OUTPUT.PUT_LINE(v_fila.nombre_alumno);
    DBMS_OUTPUT.PUT_LINE(v_nota);
END;
/
```

<mark>La salida es Ana y 9. %TYPE adopta el tipo de una columna o variable; %ROWTYPE define un registro con los campos de una fila o cursor.</mark> No heredan necesariamente todas las restricciones de la columna, como NOT NULL. La asignación usa := y la comparación de igualdad usa =. SET SERVEROUTPUT ON habilita la visualización en clientes compatibles; DBMS_OUTPUT no es una instrucción SQL ni una salida de consulta.

<mark>Los parámetros y variables pueden declararse con NUMBER, VARCHAR2, DATE, BOOLEAN y PLS_INTEGER, entre otros. CONSTANT impide reasignar el valor. En Oracle 19c, BOOLEAN es propio de PL/SQL y no puede utilizarse directamente como tipo de columna SQL.</mark>

#### 9.2.2. Condicionales y bucles

| Construcción PL/SQL | Comportamiento |
| --- | --- |
| <mark>IF ... THEN ... ELSIF ... ELSE ... END IF</mark> | <mark>Selección de ramas.</mark> |
| <mark>CASE ... WHEN ... THEN ... END CASE</mark> | <mark>Instrucción de selección.</mark> |
| <mark>LOOP ... EXIT WHEN ... END LOOP</mark> | <mark>Repetición con salida explícita.</mark> |
| <mark>WHILE ... LOOP ... END LOOP</mark> | <mark>Comprueba antes de repetir.</mark> |
| <mark>FOR i IN a..b LOOP ... END LOOP</mark> | <mark>Recorre límites enteros inclusivos.</mark> |
| <mark>FOR i IN REVERSE a..b LOOP ... END LOOP</mark> | <mark>Recorre el intervalo de b a a.</mark> |
| <mark>CONTINUE</mark> | <mark>Pasa a la siguiente iteración.</mark> |

```sql
DECLARE
    v_suma NUMBER := 0;
BEGIN
    FOR i IN 1..4 LOOP
        v_suma := v_suma + i;
    END LOOP;

    IF v_suma >= 10 THEN
        DBMS_OUTPUT.PUT_LINE('Umbral alcanzado');
    ELSE
        DBMS_OUTPUT.PUT_LINE('Umbral no alcanzado');
    END IF;
END;
/
```

La suma vale 10 y se muestra Umbral alcanzado. La variable de un FOR numérico es local al bucle y se declara implícitamente. El FOR no permite modificar directamente ese índice.

#### 9.2.3. Modos de parámetros

| Modo Oracle | Función |
| --- | --- |
| <mark>IN</mark> | <mark>Entrada; modo predeterminado.</mark> |
| <mark>OUT</mark> | <mark>Devuelve información al llamador.</mark> |
| <mark>IN OUT</mark> | <mark>Recibe un valor y permite devolverlo modificado.</mark> |

<mark>Los argumentos OUT e IN OUT requieren variables adecuadas en la llamada. NOCOPY es una sugerencia al compilador para evitar ciertas copias de parámetros OUT e IN OUT; puede tener efectos observables si se produce una excepción.</mark> No equivale a garantizar paso por referencia en todos los casos. Los parámetros pueden asociarse por posición o por nombre mediante =>.

#### 9.2.4. SQL dinámico nativo en PL/SQL

```sql
DECLARE
    v_id alumno.id_alumno%TYPE := 'A1';
    v_nombre alumno.nombre_alumno%TYPE;
BEGIN
    EXECUTE IMMEDIATE
        'SELECT nombre_alumno FROM alumno WHERE id_alumno = :id'
        INTO v_nombre USING v_id;
    DBMS_OUTPUT.PUT_LINE(v_nombre);
END;
/
```

Con la salida del cliente habilitada se muestra Ana. EXECUTE IMMEDIATE ejecuta SQL dinámico; INTO recoge el resultado y USING suministra valores de enlace. No se deben concatenar entradas externas en SQL. Los parámetros no representan nombres arbitrarios de objetos; los identificadores dinámicos exigen validación y mecanismos específicos, como DBMS_ASSERT cuando proceda.

### 9.3. Procedimientos almacenados en Oracle

<mark>Se define una operación que valida la nota y comprueba la existencia de la matrícula. CREATE OR REPLACE permite sustituir la definición de una rutina existente.</mark>

```sql
CREATE OR REPLACE PROCEDURE cambiar_nota(
    p_alumno IN matricula.id_alumno%TYPE,
    p_curso IN matricula.id_curso%TYPE,
    p_nota IN NUMBER
) AS
BEGIN
    IF p_nota IS NULL OR p_nota < 0 OR p_nota > 10 THEN
        RAISE_APPLICATION_ERROR(-20001, 'Nota no válida');
    END IF;

    UPDATE matricula
    SET nota = p_nota
    WHERE id_alumno = p_alumno AND id_curso = p_curso;

    IF SQL%ROWCOUNT = 0 THEN
        RAISE_APPLICATION_ERROR(-20002, 'Matrícula inexistente');
    END IF;
END;
/
```

```sql
BEGIN
    cambiar_nota(
        p_alumno => 'A1',
        p_curso => 'C1',
        p_nota => 9
    );
END;
/

SELECT nota FROM matricula
WHERE id_alumno = 'A1' AND id_curso = 'C1';

ROLLBACK;
```

La consulta devuelve 9; ROLLBACK devuelve la nota a 8. SQL%ROWCOUNT indica las filas afectadas por la instrucción SQL implícita más reciente. Los códigos de RAISE_APPLICATION_ERROR están entre -20000 y -20999. CALL también puede invocar procedimientos desde SQL; EXEC es una orden abreviada de clientes como SQL*Plus.

La rutina no ejecuta COMMIT: el llamador conserva el control de la unidad de trabajo. Un procedimiento Oracle puede ejecutar control transaccional en contextos permitidos, pero hacerlo afecta a la transacción del llamador. Las funciones llamadas desde SQL tienen restricciones adicionales de efectos y control transaccional.

**Ejemplo de parámetro de salida**

```sql
CREATE OR REPLACE PROCEDURE contar_matriculas(
    p_alumno IN matricula.id_alumno%TYPE,
    p_total OUT NUMBER
) AS
BEGIN
    SELECT COUNT(*) INTO p_total
    FROM matricula
    WHERE id_alumno = p_alumno;
END;
/

DECLARE
    v_total NUMBER;
BEGIN
    contar_matriculas('A1', v_total);
    DBMS_OUTPUT.PUT_LINE(v_total);
END;
/
```

Muestra 2. COUNT devuelve una fila incluso cuando no hay matrículas, en cuyo caso p_total recibe cero.

### 9.4. Funciones almacenadas en Oracle

```sql
CREATE OR REPLACE FUNCTION media_alumno(
    p_alumno IN matricula.id_alumno%TYPE
) RETURN NUMBER AS
    v_media NUMBER;
BEGIN
    SELECT AVG(nota) INTO v_media
    FROM matricula
    WHERE id_alumno = p_alumno;

    RETURN v_media;
END;
/

SELECT id_alumno, media_alumno(id_alumno) AS media
FROM alumno
ORDER BY id_alumno;
```

| id_alumno | media |
| --- | --- |
| A1 | 7,5 |
| A2 | 9 |
| A3 | 6 |
| A4 | NULL |

<mark>En PL/SQL una función declara RETURN seguido del tipo y devuelve el resultado mediante RETURN expresión. Un procedimiento no declara ese tipo de retorno, aunque puede proporcionar datos por parámetros OUT.</mark> Una función llamada desde una consulta debe cumplir las restricciones de Oracle sobre efectos secundarios; no debe confirmar la transacción del llamador. DETERMINISTIC es una declaración que exige resultados iguales para iguales argumentos; no debe aplicarse a media_alumno, que depende del estado de la tabla.

### 9.5. Cursores y excepciones en PL/SQL

#### 9.5.1. Cursores implícitos y SELECT INTO

<mark>Oracle gestiona un cursor implícito al ejecutar instrucciones SQL directamente desde PL/SQL. SELECT INTO escalar, sin BULK COLLECT, espera exactamente una fila; si no existe, produce NO_DATA_FOUND, y si hay más de una, TOO_MANY_ROWS.</mark> Una consulta agregada sin GROUP BY normalmente devuelve una fila aunque no haya datos coincidentes.

| Atributo | Significado |
| --- | --- |
| <mark>SQL%FOUND</mark> | <mark>La última instrucción relevante afectó o recuperó filas.</mark> |
| <mark>SQL%NOTFOUND</mark> | <mark>No afectó o recuperó filas.</mark> |
| <mark>SQL%ROWCOUNT</mark> | <mark>Número de filas afectadas o recuperadas.</mark> |
| <mark>SQL%ISOPEN</mark> | <mark>Siempre FALSE para el cursor SQL implícito.</mark> |

<mark>Deben consultarse los atributos antes de que otra instrucción SQL cambie su valor. SELECT INTO con cero o varias filas se trata mediante excepciones, no comprobando posteriormente SQL%NOTFOUND.</mark>

#### 9.5.2. Cursores explícitos

Un <mark>cursor explícito permite recorrer el resultado de una consulta fila a fila</mark>. <mark>CURSOR declara la consulta; OPEN abre el cursor y prepara el conjunto de resultados; FETCH recupera la fila siguiente en variables y CLOSE libera los recursos</mark>. En PL/SQL, un <mark>bucle FOR sobre un cursor puede gestionar automáticamente la apertura, la recuperación de filas y el cierre</mark>.

**Ciclo de vida de un cursor**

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
    A(["Inicio"]) --> B["Declarar y abrir cursor"]
    B --> C["FETCH: obtener fila"]
    C --> D{"¿Hay fila?"}
    D -->|Sí| E["Procesar fila"]
    E --> C
    D -->|No| F["Cerrar cursor"]
    F --> G(["Fin"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,G principal;
    class D categoria;
    class B,C,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

```sql
DECLARE
    CURSOR cur_notas IS
        SELECT id_alumno, id_curso, nota
        FROM matricula
        ORDER BY id_alumno, id_curso;
    fila cur_notas%ROWTYPE;
BEGIN
    OPEN cur_notas;
    LOOP
        FETCH cur_notas INTO fila;
        EXIT WHEN cur_notas%NOTFOUND;
        DBMS_OUTPUT.PUT_LINE(
            fila.id_alumno || ' ' || fila.id_curso
        );
    END LOOP;
    CLOSE cur_notas;
END;
/
```

Se muestran A1 C1, A1 C2, A2 C1 y A3 C2. La comprobación de %NOTFOUND debe efectuarse después de FETCH y antes de procesar la fila.

| Atributo de cursor explícito | Significado |
| --- | --- |
| <mark>cur_notas%ISOPEN</mark> | <mark>Indica si está abierto.</mark> |
| <mark>cur_notas%FOUND</mark> | <mark>El último FETCH recuperó una fila.</mark> |
| <mark>cur_notas%NOTFOUND</mark> | <mark>El último FETCH no recuperó una fila.</mark> |
| <mark>cur_notas%ROWCOUNT</mark> | <mark>Número de filas recuperadas hasta el momento.</mark> |

<mark>Antes del primer FETCH, %FOUND y %NOTFOUND son NULL y %ROWCOUNT vale cero en un cursor abierto. Tras cerrarlo, solo %ISOPEN puede consultarse sin provocar INVALID_CURSOR.</mark>

#### 9.5.3. Cursor FOR LOOP y cursores parametrizados

```sql
DECLARE
    CURSOR cur_curso(p_curso VARCHAR2) IS
        SELECT id_alumno, nota
        FROM matricula
        WHERE id_curso = p_curso
        ORDER BY id_alumno;
BEGIN
    FOR fila IN cur_curso('C1') LOOP
        DBMS_OUTPUT.PUT_LINE(fila.id_alumno || ': ' || fila.nota);
    END LOOP;
END;
/
```

Muestra A1: 8 y A2: 9. El FOR abre, recupera y cierra automáticamente el cursor; el registro fila se declara implícitamente. También puede recorrerse directamente una consulta con FOR fila IN (SELECT ...). SYS_REFCURSOR es un tipo flexible de variable cursor. <mark>BULK COLLECT recupera varias filas en colecciones; FORALL ejecuta DML por lotes. FETCH ... BULK COLLECT INTO ...</mark> LIMIT n limita las filas recuperadas en cada lote. JDBC ResultSet y ADO.NET DataReader recorren resultados sin garantizar un cursor de servidor.

#### 9.5.4. Excepciones

```sql
DECLARE
    v_nombre alumno.nombre_alumno%TYPE;
BEGIN
    SELECT nombre_alumno INTO v_nombre
    FROM alumno
    WHERE id_alumno = 'A9';

    DBMS_OUTPUT.PUT_LINE(v_nombre);
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE('Alumno inexistente');
    WHEN TOO_MANY_ROWS THEN
        DBMS_OUTPUT.PUT_LINE('Resultado no único');
END;
/
```

Se muestra Alumno inexistente. Los manejadores de excepciones transfieren el control a la sección EXCEPTION; no continúan automáticamente en la instrucción posterior al fallo. Si no hay manejador adecuado, el error se propaga al bloque envolvente o al cliente.

| Excepción predefinida | Causa |
| --- | --- |
| <mark>NO_DATA_FOUND</mark> | <mark>SELECT INTO sin filas, entre otros casos.</mark> |
| <mark>TOO_MANY_ROWS</mark> | <mark>SELECT INTO de una fila obtiene varias.</mark> |
| <mark>DUP_VAL_ON_INDEX</mark> | <mark>Infracción de unicidad.</mark> |
| <mark>ZERO_DIVIDE</mark> | <mark>División por cero.</mark> |
| <mark>VALUE_ERROR</mark> | <mark>Error de conversión, tamaño u otro valor PL/SQL.</mark> |
| <mark>INVALID_CURSOR</mark> | <mark>Operación no válida sobre un cursor.</mark> |

<mark>Se pueden declarar excepciones propias y lanzarlas mediante RAISE. PRAGMA EXCEPTION_INIT asocia una excepción declarada con un código Oracle.</mark> SQLCODE y SQLERRM proporcionan información del error dentro del manejador. WHEN OTHERS captura las restantes excepciones; no debe ocultar fallos sin tratarlos. RAISE sin argumento dentro del manejador vuelve a propagar el error. Un error no implica necesariamente la reversión de todos los cambios previos del llamador: la atomicidad de la sentencia y el control de transacciones deben distinguirse.

### 9.6. Paquetes PL/SQL

<mark>Un paquete agrupa subprogramas, tipos, constantes y otros elementos relacionados. PACKAGE declara la interfaz pública; PACKAGE BODY contiene las implementaciones y puede definir elementos privados. Se accede mediante nombre_paquete.nombre_subprograma.</mark>

```sql
CREATE OR REPLACE PACKAGE pkg_formacion AS
    PROCEDURE actualizar_nota(
        p_alumno IN VARCHAR2,
        p_curso IN VARCHAR2,
        p_nota IN NUMBER
    );
    FUNCTION media(p_alumno IN VARCHAR2) RETURN NUMBER;
END pkg_formacion;
/

CREATE OR REPLACE PACKAGE BODY pkg_formacion AS
    PROCEDURE actualizar_nota(
        p_alumno IN VARCHAR2,
        p_curso IN VARCHAR2,
        p_nota IN NUMBER
    ) AS
    BEGIN
        cambiar_nota(p_alumno, p_curso, p_nota);
    END actualizar_nota;

    FUNCTION media(p_alumno IN VARCHAR2) RETURN NUMBER AS
    BEGIN
        RETURN media_alumno(p_alumno);
    END media;
END pkg_formacion;
/

SELECT pkg_formacion.media('A1') AS media FROM dual;
```

Resultado: 7,5. El ejemplo reutiliza las rutinas anteriores. El cuerpo puede cambiar sin alterar la interfaz pública; los paquetes admiten sobrecarga de subprogramas con firmas distinguibles y pueden mantener estado de sesión. No equivalen a esquemas ni a clases orientadas a objetos.

### 9.7. Comparación de dialectos

**MySQL 8.4: procedimiento equivalente simplificado**

```sql
DELIMITER //

CREATE PROCEDURE cambiar_nota_mysql(
    IN p_alumno VARCHAR(10),
    IN p_curso VARCHAR(10),
    IN p_nota DECIMAL(4, 2)
)
BEGIN
    IF p_nota IS NULL OR p_nota NOT BETWEEN 0 AND 10 THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Nota no válida';
    END IF;
    UPDATE matricula SET nota = p_nota
    WHERE id_alumno = p_alumno AND id_curso = p_curso;
END //

DELIMITER ;

CALL cambiar_nota_mysql('A1', 'C1', 9);
```

<mark>DELIMITER es una orden del cliente mysql, no una sentencia del servidor. El procedimiento valida la nota, pero no comprueba si existe la matrícula; requiere el esquema equivalente en MySQL.</mark>

**SQL Server: T-SQL**

```sql
CREATE PROCEDURE dbo.cambiar_nota
    @alumno VARCHAR(10),
    @curso VARCHAR(10),
    @nota DECIMAL(4, 2)
AS
BEGIN
    IF @nota IS NULL OR @nota < 0 OR @nota > 10
        THROW 50001, 'Nota no válida', 1;

    UPDATE dbo.matricula SET nota = @nota
    WHERE id_alumno = @alumno AND id_curso = @curso;
END;
GO

EXEC dbo.cambiar_nota 'A1', 'C1', 9;
```

GO separa lotes en clientes como sqlcmd y SSMS, no es una instrucción T-SQL del servidor. La tabla de ejemplo debe existir en el esquema dbo.

**PostgreSQL 18: PL/pgSQL, variante simplificada**

```sql
CREATE PROCEDURE cambiar_nota_pg(
    IN p_alumno VARCHAR,
    IN p_curso VARCHAR,
    IN p_nota NUMERIC
)
LANGUAGE plpgsql
AS $$
BEGIN
    IF p_nota IS NULL OR p_nota NOT BETWEEN 0 AND 10 THEN
        RAISE EXCEPTION 'Nota no válida';
    END IF;
    UPDATE matricula SET nota = p_nota
    WHERE id_alumno = p_alumno AND id_curso = p_curso;
END;
$$;

CALL cambiar_nota_pg('A1', 'C1', 9);
```

| Motor | Parámetros de entrada/salida | Filas afectadas y errores |
| --- | --- | --- |
| <mark>Oracle</mark> | <mark>IN OUT</mark> | <mark>SQL%ROWCOUNT; RAISE_APPLICATION_ERROR.</mark> |
| <mark>PostgreSQL</mark> | <mark>INOUT</mark> | <mark>FOUND indica si se afectaron filas; RAISE EXCEPTION.</mark> |
| <mark>MySQL</mark> | <mark>INOUT</mark> | <mark>ROW_COUNT(); SIGNAL y manejadores.</mark> |
| <mark>SQL Server</mark> | <mark>@parámetro OUTPUT</mark> | <mark>@@ROWCOUNT; THROW y TRY...CATCH.</mark> |

Cada rutina requiere el esquema de su motor. Las variantes no comprueban la ausencia de matrícula.

### 9.8. Seguridad, rendimiento y mantenimiento

<mark>Las rutinas pueden reducir viajes entre aplicación y base de datos, centralizar lógica y limitar el acceso directo a las tablas.</mark> No garantizan automáticamente mayor rendimiento: influyen el plan de ejecución, los datos y la cantidad de operaciones. También introducen dependencia del dialecto y pueden dificultar pruebas, versionado y depuración.

Debe distinguirse la ejecución con permisos del invocador y con permisos del definidor. Oracle utiliza AUTHID DEFINER (predeterminado) o AUTHID CURRENT_USER. PostgreSQL y MySQL ofrecen mecanismos equivalentes con sintaxis propia, como SECURITY DEFINER o SQL SECURITY DEFINER. Una rutina privilegiada debe validar sus entradas, controlar la resolución de objetos y conceder EXECUTE únicamente a los roles autorizados. No se debe utilizar para eludir controles de integridad.

## 10. Disparadores

### 10.1. Concepto y mecanismo evento-condición-acción

<mark>Un <u>disparador</u> (trigger) es un objeto que ejecuta automáticamente una acción al producirse un evento definido. No requiere una llamada explícita desde la aplicación. Se utiliza para auditoría, validaciones especiales y mantenimiento de datos derivados cuando una restricción declarativa no es suficiente.</mark>

**Modelo evento-condición-acción**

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
    A["Evento: INSERT, UPDATE o DELETE"] --> B{"¿Condición aplicable?"}
    B -->|Sí| C["Ejecutar acción del disparador"]
    B -->|No| D["Continuar operación"]
    C --> D
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B categoria;
    class C,D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Dimensión | Posibilidades |
| --- | --- |
| <mark>Evento</mark> | <mark>Inserción, modificación, borrado; otros eventos según el motor.</mark> |
| <mark>Momento</mark> | <mark>BEFORE, AFTER, INSTEAD OF.</mark> |
| <mark>Granularidad</mark> | <mark>Por fila o por instrucción, cuando esté disponible.</mark> |
| <mark>Condición</mark> | <mark>Predicado WHEN o validación dentro del cuerpo.</mark> |
| <mark>Acción</mark> | <mark>Rutina que consulta, valida o modifica datos conforme a las restricciones del producto.</mark> |

### 10.2. BEFORE, AFTER e INSTEAD OF

<mark>BEFORE se ejecuta antes de realizar el cambio de la fila o instrucción según el tipo de disparador.</mark> Puede validar o ajustar valores en los motores que lo permiten. AFTER se activa después del cambio correspondiente; no significa después del COMMIT. <mark>INSTEAD OF ejecuta una acción en lugar de la operación original, especialmente en vistas.</mark>

**Momento de ejecución de los disparadores DML**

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
    A["Operación DML"] --> B["BEFORE: validar o adaptar"]
    B --> C["Realizar cambio"]
    C --> D["AFTER: acciones derivadas"]
    D --> E["Confirmación o reversión de la transacción"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,D categoria;
    class C,E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El esquema simplifica un DML ordinario con disparadores BEFORE y AFTER. El orden detallado de restricciones, acciones referenciales y disparadores depende del motor y del tipo de disparador. INSTEAD OF constituye una alternativa a la operación original, no un paso adicional obligatorio.

### 10.3. Nivel de fila y nivel de instrucción

<mark>Si una instrucción UPDATE modifica 100 filas, un disparador por fila se activa normalmente 100 veces; uno por instrucción, una vez aunque no se modifique ninguna fila.</mark> En Oracle, FOR EACH ROW indica nivel de fila; si se omite, el disparador DML ordinario es de instrucción. Oracle no utiliza la cláusula FOR EACH STATEMENT.

| Evento por fila | OLD (anterior) | NEW (nuevo) |
| --- | --- | --- |
| <mark>INSERT</mark> | <mark>No disponible como fila anterior.</mark> | <mark>Disponible.</mark> |
| <mark>UPDATE</mark> | <mark>Disponible.</mark> | <mark>Disponible.</mark> |
| <mark>DELETE</mark> | <mark>Disponible.</mark> | <mark>No disponible como fila nueva.</mark> |

PostgreSQL y MySQL utilizan OLD y NEW en disparadores por fila. Oracle utiliza :OLD y :NEW en PL/SQL. SQL Server utiliza las tablas lógicas deleted e inserted, que contienen todas las filas afectadas, no una única fila.

### 10.4. Auditoría de notas en Oracle

<mark>Se registra cada modificación efectiva de una nota. El historial no referencia mediante FK a la matrícula, para poder conservarlo si esta se elimina.</mark>

```sql
CREATE TABLE historial_nota (
    id_historial NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    id_alumno VARCHAR2(10) NOT NULL,
    id_curso VARCHAR2(10) NOT NULL,
    nota_anterior NUMBER(4, 2) NOT NULL,
    nota_nueva NUMBER(4, 2) NOT NULL,
    momento TIMESTAMP WITH TIME ZONE NOT NULL
);

CREATE OR REPLACE TRIGGER trg_historial_nota
AFTER UPDATE OF nota ON matricula
FOR EACH ROW
WHEN (OLD.nota <> NEW.nota)
BEGIN
    INSERT INTO historial_nota (
        id_alumno, id_curso, nota_anterior, nota_nueva, momento
    )
    VALUES (
        :OLD.id_alumno, :OLD.id_curso, :OLD.nota, :NEW.nota,
        SYSTIMESTAMP
    );
END;
/
```

```sql
BEGIN
    cambiar_nota('A1', 'C1', 9);
END;
/

SELECT id_alumno, id_curso, nota_anterior, nota_nueva
FROM historial_nota
ORDER BY id_historial;

ROLLBACK;
```

Se obtiene A1, C1, 8, 9 si el historial estaba vacío. ROLLBACK revierte tanto el cambio como su historial; la identidad puede dejar huecos. AFTER no significa después del COMMIT.

<mark>En Oracle se omiten los dos puntos en OLD y NEW dentro de WHEN, pero se utilizan :OLD y :NEW dentro del cuerpo PL/SQL.</mark> El predicado <> es suficiente porque nota es NOT NULL. En columnas anulables se deben comprobar también las transiciones entre NULL y valores no nulos. INSERTING, UPDATING y DELETING permiten distinguir el evento dentro de un disparador que responde a varios tipos de DML. UPDATE OF indica las columnas incluidas en la instrucción, no que sus valores necesariamente cambien.

### 10.5. Disparadores BEFORE e INSTEAD OF

#### 10.5.1. Normalización antes de guardar

```sql
CREATE TABLE etiqueta (
    id NUMBER PRIMARY KEY,
    texto VARCHAR2(100) NOT NULL
);

CREATE OR REPLACE TRIGGER trg_etiqueta
BEFORE INSERT OR UPDATE ON etiqueta
FOR EACH ROW
BEGIN
    :NEW.texto := TRIM(:NEW.texto);
END;
/

INSERT INTO etiqueta VALUES (1, '  Formación  ');
SELECT texto FROM etiqueta WHERE id = 1;
COMMIT;
```

<mark>Resultado: Formación. BEFORE por fila permite asignar a :NEW en inserciones y actualizaciones. AFTER no permite cambiar :NEW. Si el texto solo contiene espacios, TRIM produce una cadena vacía que Oracle trata como NULL y NOT NULL rechaza.</mark> No se usa CHECK (texto <> '') porque en Oracle la comparación con cadena vacía se transforma en una comparación con NULL.

#### 10.5.2. INSTEAD OF sobre una vista

```sql
CREATE VIEW v_etiqueta AS
SELECT id, UPPER(texto) AS texto
FROM etiqueta;

CREATE OR REPLACE TRIGGER trg_v_etiqueta
INSTEAD OF INSERT ON v_etiqueta
FOR EACH ROW
BEGIN
    INSERT INTO etiqueta (id, texto)
    VALUES (:NEW.id, :NEW.texto);
END;
/

INSERT INTO v_etiqueta VALUES (2, 'Redes');
SELECT texto FROM v_etiqueta WHERE id = 2;
ROLLBACK;
```

La consulta devuelve REDES. El disparador inserta en la tabla base en lugar de ejecutar la inserción ordinaria sobre la vista con expresión calculada. Este ejemplo no habilita automáticamente UPDATE ni DELETE de la vista.

### 10.6. Comparación de disparadores por motor

| Característica | PostgreSQL | MySQL 8.4 | Oracle | SQL Server |
| --- | --- | --- | --- | --- |
| BEFORE / AFTER DML | Sí | Sí | Sí | AFTER, no BEFORE DML |
| INSTEAD OF | Vistas, por fila | No | Vistas según tipo | Tablas y vistas según restricciones |
| Granularidad DML | Fila e instrucción | Fila | Fila e instrucción | Instrucción |
| Valores de cambio | OLD, NEW | OLD, NEW | :OLD, :NEW | deleted, inserted |
| DDL | Event triggers específicos | No como trigger DML | Disparadores de sistema/DDL | DDL triggers |

<mark>En SQL Server, una actualización masiva debe tratar las tablas inserted y deleted como conjuntos. Supuesto: identificadores de matrícula inmutables y tabla histórica en SQL Server con las columnas indicadas y un valor predeterminado para la fecha.</mark>

```sql
CREATE TRIGGER dbo.trg_historial
ON dbo.matricula
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO dbo.historial_nota (
        id_alumno, id_curso, nota_anterior, nota_nueva
    )
    SELECT d.id_alumno, d.id_curso, d.nota, i.nota
    FROM deleted d
    JOIN inserted i
        ON i.id_alumno = d.id_alumno
       AND i.id_curso = d.id_curso
    WHERE d.nota <> i.nota;
END;
GO
```

La consulta registra todas las filas con cambios. La nota es NOT NULL en el modelo, por lo que <> es suficiente. La asociación entre imágenes anterior y nueva se realiza por clave estable, no por una posición arbitraria.

### 10.7. Riesgos y criterios de uso

<mark>Los disparadores no se invocan mediante CALL con parámetros IN y OUT como procedimientos ordinarios: reciben el contexto del evento.</mark> PostgreSQL permite argumentos de configuración en CREATE TRIGGER, consultables mediante TG_ARGV, aunque la función de disparador se declara sin parámetros formales. No se debe iniciar, confirmar ni revertir independientemente la transacción ordinaria del cambio desde su cuerpo. Existen particularidades de los motores, como las transacciones autónomas de Oracle, que no constituyen el comportamiento general de un trigger.

Los disparadores pueden encadenarse o provocar recursión si sus acciones modifican otras tablas con disparadores. Deben evitarse ciclos no controlados y depender de órdenes de ejecución que no estén garantizados. Un fallo en la acción puede impedir la operación original; en motores transaccionales las modificaciones se confirman o revierten conjuntamente según sus reglas.

En Oracle, un disparador DML simple por fila no puede normalmente consultar ni modificar la tabla que está siendo modificada (tabla mutante, error ORA-04091). <mark>Un disparador compuesto (COMPOUND TRIGGER) puede compartir estado entre BEFORE STATEMENT, BEFORE EACH ROW, AFTER EACH ROW y AFTER STATEMENT, y diferir determinadas operaciones hasta terminar la instrucción.</mark> No es una solución automática para todos los problemas de concurrencia. PRAGMA AUTONOMOUS_TRANSACTION crea una transacción independiente, cuyo COMMIT no se revierte con el cambio original; no debe utilizarse para auditorías que requieran atomicidad conjunta.

Las restricciones declarativas PRIMARY KEY, FOREIGN KEY, UNIQUE y CHECK son preferibles cuando expresan directamente la regla. Un disparador que consulta otras filas para impedir una infracción concurrente requiere considerar aislamiento y bloqueo; comprobar una condición no garantiza por sí solo su cumplimiento bajo concurrencia.

## 11. Eventos y programación de tareas

### 11.1. Diferencia entre evento, disparador y tarea programada

<mark>La palabra evento puede referirse al hecho que activa un disparador, a una operación DDL o del sistema, o a una tarea temporal programada. No debe confundirse una tarea periódica con una reacción inmediata a cambios de filas.</mark>

| Objeto | Activación | Ejemplo |
| --- | --- | --- |
| <mark>Procedimiento</mark> | <mark>Invocación explícita.</mark> | <mark>Cambiar una nota.</mark> |
| <mark>Disparador DML</mark> | <mark>Operación sobre datos.</mark> | <mark>Registrar cambios de nota.</mark> |
| <mark>Disparador DDL o de sistema</mark> | <mark>Evento del gestor soportado.</mark> | <mark>Registrar creación de objetos.</mark> |
| <mark>Evento programado</mark> | <mark>Calendario o intervalo temporal.</mark> | <mark>Generar un resumen cada día.</mark> |

### 11.2. Oracle DBMS_SCHEDULER

<mark>Oracle no emplea CREATE EVENT para programar tareas. El paquete DBMS_SCHEDULER permite definir trabajos (jobs), programas y calendarios.</mark> Un trabajo puede ejecutar un bloque PL/SQL o un procedimiento almacenado, entre otros tipos de acción. Se necesita el privilegio CREATE JOB para crear trabajos en el esquema propio.

**Ejemplo de trabajo diario, inicialmente deshabilitado**

```sql
CREATE TABLE control_tarea (
    id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    momento TIMESTAMP WITH TIME ZONE NOT NULL
);

CREATE OR REPLACE PROCEDURE registrar_ejecucion AS
BEGIN
    INSERT INTO control_tarea (momento) VALUES (SYSTIMESTAMP);
    COMMIT;
END;
/

BEGIN
    DBMS_SCHEDULER.CREATE_JOB(
        job_name        => 'JOB_CONTROL_DIARIO',
        job_type        => 'STORED_PROCEDURE',
        job_action      => 'REGISTRAR_EJECUCION',
        start_date      => SYSTIMESTAMP,
        repeat_interval => 'FREQ=DAILY;BYHOUR=2;BYMINUTE=0;BYSECOND=0',
        enabled         => FALSE,
        auto_drop       => FALSE
    );
END;
/
```

FREQ=DAILY y BYHOUR=2 definen una ejecución diaria a las 02:00, según la zona del calendario. Una zona regional permite seguir la hora civil ante cambios estacionales. enabled => FALSE deja el trabajo inactivo; ENABLE lo habilita, DISABLE lo deshabilita y DROP_JOB lo elimina. El procedimiento constituye una transacción independiente.

```sql
SELECT job_name, enabled, state
FROM user_scheduler_jobs
WHERE job_name = 'JOB_CONTROL_DIARIO';
```

USER_SCHEDULER_JOBS consulta trabajos; USER_SCHEDULER_JOB_RUN_DETAILS, su historial de ejecución. DBMS_JOB es el mecanismo histórico; DBMS_SCHEDULER, el recomendado para nuevos trabajos.

### 11.3. Disparadores DDL y eventos del sistema en Oracle

<mark>Oracle puede activar disparadores asociados a operaciones como CREATE, ALTER o DROP, así como eventos de sistema (LOGON, LOGOFF, STARTUP o SHUTDOWN según alcance y permisos). No son tareas periódicas.</mark>

```sql
CREATE TABLE historial_ddl (
    evento VARCHAR2(30),
    objeto VARCHAR2(128),
    momento TIMESTAMP WITH TIME ZONE
);

CREATE OR REPLACE TRIGGER trg_ddl_esquema
AFTER CREATE ON SCHEMA
BEGIN
    INSERT INTO historial_ddl
    VALUES (ORA_SYSEVENT, ORA_DICT_OBJ_NAME, SYSTIMESTAMP);
END;
/

CREATE TABLE prueba_ddl (id NUMBER);

SELECT evento, objeto FROM historial_ddl
WHERE objeto = 'PRUEBA_DDL';

DROP TRIGGER trg_ddl_esquema;
DROP TABLE prueba_ddl;
```

Ejemplo independiente en el propio esquema de prácticas, con permisos suficientes. Se espera un registro CREATE para PRUEBA_DDL. ORA_SYSEVENT y ORA_DICT_OBJ_NAME exponen información del evento y objeto. Los disparadores a nivel de base de datos requieren privilegios adicionales. Deben diseñarse con especial cuidado porque pueden afectar a operaciones de administración.

### 11.4. MySQL Event Scheduler

<mark>MySQL 8.4 dispone de un planificador interno (Event Scheduler). CREATE EVENT define una tarea ejecutada una vez mediante AT o periódicamente mediante EVERY. No forma parte del SQL portable universal.</mark>

Ejemplo independiente en MySQL 8.4, sobre una base distinta de la utilizada para Oracle, con una tabla de control que recibe una marca de ejecución cada día:

```sql
CREATE TABLE control_tarea (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    momento TIMESTAMP NOT NULL
);

CREATE EVENT ev_control_diario
ON SCHEDULE EVERY 1 DAY
STARTS CURRENT_TIMESTAMP + INTERVAL 1 DAY
DO
    INSERT INTO control_tarea (momento)
    VALUES (CURRENT_TIMESTAMP);
```

El ejemplo necesita el privilegio EVENT y un planificador activo. El gestor no tiene que estar ejecutando una consulta del usuario en el momento de activación. La tarea está definida en el servidor y su ejecución depende de configuración, disponibilidad y permisos.

```sql
SHOW VARIABLES LIKE 'event_scheduler';
SHOW EVENTS;

ALTER EVENT ev_control_diario DISABLE;
ALTER EVENT ev_control_diario ENABLE;

DROP EVENT ev_control_diario;
```

Son operaciones de consulta y mantenimiento de ese evento de práctica. Activar globalmente el planificador requiere autorización administrativa; no se presupone que el usuario ordinario disponga de ella. ON COMPLETION PRESERVE permite conservar eventos de una sola ejecución después de expirar. La gestión de zonas horarias y el solapamiento de ejecuciones deben considerarse al diseñar periodicidades.

### 11.5. Comparación de planificadores

| SGBD | Programación temporal | Otros eventos |
| --- | --- | --- |
| <mark>MySQL</mark> | <mark>Event Scheduler y CREATE EVENT.</mark> | <mark>Disparadores DML.</mark> |
| <mark>PostgreSQL</mark> | <mark>Planificador externo o extensión instalada como pg_cron.</mark> | <mark>CREATE EVENT TRIGGER para eventos específicos del servidor.</mark> |
| <mark>Oracle Database</mark> | <mark>DBMS_SCHEDULER y trabajos (jobs).</mark> | <mark>Disparadores DDL y del sistema.</mark> |
| <mark>SQL Server</mark> | <mark>SQL Server Agent, según edición y entorno.</mark> | <mark>Disparadores DDL y de inicio de sesión.</mark> |

<mark>PostgreSQL CREATE EVENT TRIGGER no programa una fecha ni una periodicidad. Se vincula a eventos específicos, por ejemplo ddl_command_start o ddl_command_end. Requiere privilegios adecuados; en PostgreSQL la creación de event triggers está reservada a superusuarios.</mark>

SQL Server Agent organiza trabajos, pasos y calendarios; su disponibilidad depende de la edición y el entorno. En la base msdb: `sp_add_job` crea un trabajo, `sp_add_jobstep` añade pasos, `sp_add_jobschedule` define su programación y `sp_add_jobserver` asigna la instancia de ejecución.

### 11.6. Diseño fiable de tareas

<mark>Una tarea periódica requiere frecuencia, permisos, control de errores y de ejecuciones solapadas. Idempotencia: repetirla no añade efectos incorrectos; un resumen diario con fecha única evita duplicados al reintentar. Las eliminaciones automáticas requieren criterios de conservación y recuperación.</mark>

## 12. Caso práctico integrado de interrogación

### 12.1. Requisitos y traducción a SQL

<mark>Se desea elaborar un informe de centros que incluya todos los centros, incluso los vacíos, el número de alumnos, el número de matrículas y la media de notas de sus matrículas.</mark>

```sql
SELECT c.id_centro, c.nombre_centro,
       COUNT(DISTINCT a.id_alumno) AS alumnos,
       COUNT(m.id_curso) AS matriculas,
       AVG(m.nota) AS media
FROM centro c
LEFT JOIN alumno a ON a.id_centro = c.id_centro
LEFT JOIN matricula m ON m.id_alumno = a.id_alumno
GROUP BY c.id_centro, c.nombre_centro
ORDER BY c.id_centro;
```

| id_centro | nombre_centro | alumnos | matriculas | media |
| --- | --- | --- | --- | --- |
| F1 | Norte | 2 | 3 | 8 |
| F2 | Sur | 2 | 1 | 6 |
| F3 | Este | 0 | 0 | NULL |

La media de F1 es (8 + 7 + 9)/3 = 8. COUNT(DISTINCT a.id_alumno) impide contar a Ana dos veces por sus dos matrículas. Se cuentan matrículas mediante una columna no nula de la tabla dependiente. Los dos LEFT JOIN conservan F3 y los alumnos sin matrícula. El resultado no confunde media de matrículas con media de medias individuales.

### 12.2. Mejor nota de cada curso con empates

```sql
WITH clasificacion AS (
    SELECT id_curso, id_alumno, nota,
           DENSE_RANK() OVER (
               PARTITION BY id_curso ORDER BY nota DESC
           ) AS rango
    FROM matricula
)
SELECT id_curso, id_alumno, nota
FROM clasificacion
WHERE rango = 1
ORDER BY id_curso, id_alumno;
```

| id_curso | id_alumno | nota |
| --- | --- | --- |
| C1 | A2 | 9 |
| C2 | A1 | 7 |

<mark>Se conserva cualquier empate en la nota máxima. C3 no aparece porque carece de matrículas. Se podría obtener también mediante una subconsulta correlacionada con MAX. ROW_NUMBER con desempate seleccionaría una sola fila por curso, lo que resolvería un requisito distinto.</mark>

### 12.3. Comprobaciones de resultados

| Requisito | Construcción adecuada |
| --- | --- |
| <mark>Conservar centros o alumnos sin coincidencia</mark> | <mark>LEFT JOIN desde la entidad que debe conservarse.</mark> |
| <mark>Contar entidades sin duplicarlas por sus dependientes</mark> | <mark>COUNT(DISTINCT clave).</mark> |
| <mark>Encontrar alumnos sin matrícula</mark> | <mark>NOT EXISTS correlacionado.</mark> |
| <mark>Filtrar grupos por número de filas</mark> | <mark>HAVING.</mark> |
| <mark>Seleccionar las mejores notas incluyendo empates</mark> | <mark>RANK o DENSE_RANK en una CTE y filtro exterior.</mark> |
| <mark>Actualizar una nota con validación explícita</mark> | <mark>Procedimiento y restricciones.</mark> |
| <mark>Registrar cambios automáticamente</mark> | <mark>Disparador AFTER UPDATE.</mark> |
| <mark>Ejecutar un control periódico</mark> | <mark>Planificador de tareas.</mark> |

El diseño de consultas debe partir de la <mark>unidad que representa cada fila del resultado</mark>. Una <mark>reunión puede multiplicar filas; una agregación puede reducirlas; una función de ventana puede conservarlas</mark>. La combinación correcta depende del significado solicitado, no solo de que la instrucción sea sintácticamente válida.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [ISO/IEC 9075-2:2023, SQL/Foundation](https://www.iso.org/standard/76584.html).
- [NIST — FIPS PUB 127-2, adopción del estándar ANSI SQL-92](https://nvlpubs.nist.gov/nistpubs/Legacy/FIPS/fipspub127-2.pdf).
- [Oracle Database 19c: TRUNCATE TABLE](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/TRUNCATE-TABLE.html).
- [Oracle Database 19c: DBMS_XPLAN](https://docs.oracle.com/en/database/oracle/oracle-database/19/arpls/DBMS_XPLAN.html).
- [Oracle Database 19c: SQL Language Reference](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/).
- [Oracle Database 19c: PL/SQL Language Reference](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/).
- [Oracle Database 19c: SELECT](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/SELECT.html).
- [Oracle Database 19c: Joins](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Joins.html).
- [Oracle Database 19c: subconsultas escalares](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/Scalar-Subquery-Expressions.html).
- [Oracle Database 19c: ROWNUM](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/ROWNUM-Pseudocolumn.html).
- [Oracle Database 19c: concurrencia y consistencia](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/data-concurrency-and-consistency.html).
- [Oracle Database 19c: disparadores DML](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/dml-triggers.html).
- [Oracle Database 19c: DBMS_SCHEDULER](https://docs.oracle.com/en/database/oracle/oracle-database/19/arpls/DBMS_SCHEDULER.html).
- [Oracle Database 19c: restricciones de integridad](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/constraint.html).
- [Oracle Database 19c: MERGE](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/MERGE.html).
- [PostgreSQL 18: lenguaje SQL](https://www.postgresql.org/docs/18/sql.html).
- [PostgreSQL 17: MERGE](https://www.postgresql.org/docs/17/sql-merge.html).
- [PostgreSQL 17: opciones de EXPLAIN](https://www.postgresql.org/docs/17/sql-explain.html).
- [PostgreSQL 18: expresiones de tabla](https://www.postgresql.org/docs/18/queries-table-expressions.html).
- [PostgreSQL 18: CREATE PROCEDURE](https://www.postgresql.org/docs/18/sql-createprocedure.html).
- [PostgreSQL 18: funciones de disparador](https://www.postgresql.org/docs/18/plpgsql-trigger.html).
- [PostgreSQL 18: CREATE EVENT TRIGGER](https://www.postgresql.org/docs/18/sql-createeventtrigger.html).
- [PostgreSQL 18: CREATE SEQUENCE](https://www.postgresql.org/docs/18/sql-createsequence.html).
- [PostgreSQL 18: SET TRANSACTION](https://www.postgresql.org/docs/18/sql-set-transaction.html).
- [PostgreSQL 18: RELEASE SAVEPOINT](https://www.postgresql.org/docs/18/sql-release-savepoint.html).
- [PostgreSQL 18: PREPARE TRANSACTION](https://www.postgresql.org/docs/18/sql-prepare-transaction.html).
- [PostgreSQL 18: TRUNCATE](https://www.postgresql.org/docs/18/sql-truncate.html).
- [MySQL 8.4: objetos almacenados](https://dev.mysql.com/doc/refman/8.4/en/stored-objects.html).
- [MySQL 8.4: CREATE EVENT](https://dev.mysql.com/doc/refman/8.4/en/create-event.html).
- [MySQL 8.4: TRUNCATE TABLE](https://dev.mysql.com/doc/refman/8.4/en/truncate-table.html).
- [Microsoft Learn: CREATE PROCEDURE (Transact-SQL)](https://learn.microsoft.com/es-es/sql/t-sql/statements/create-procedure-transact-sql).
- [Microsoft Learn: CREATE TRIGGER (Transact-SQL)](https://learn.microsoft.com/es-es/sql/t-sql/statements/create-trigger-transact-sql).
- [Microsoft Learn: procedimientos de SQL Server Agent](https://learn.microsoft.com/en-us/sql/relational-databases/system-stored-procedures/sql-server-agent-stored-procedures-transact-sql).
- [SQLite: características del motor embebido](https://www.sqlite.org/about.html).
- [MySQL 8.4: funciones de fecha y hora](https://dev.mysql.com/doc/refman/8.4/en/date-and-time-functions.html).
- [MySQL 8.4: subconsultas con ALL](https://dev.mysql.com/doc/refman/8.4/en/all-subqueries.html).
- [MySQL 8.4: DROP DATABASE](https://dev.mysql.com/doc/refman/8.4/en/drop-database.html).
- [Microsoft Learn — DENY (Transact-SQL)](https://learn.microsoft.com/en-us/sql/t-sql/statements/deny-transact-sql).
- [Oracle Database 19c — CREATE USER](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/CREATE-USER.html).
- [MySQL 8.4 — RENAME USER](https://dev.mysql.com/doc/refman/8.4/en/rename-user.html).
- [Microsoft Learn: sp_add_job (Transact-SQL)](https://learn.microsoft.com/es-es/sql/relational-databases/system-stored-procedures/sp-add-job-transact-sql).
- [Oracle Database 19c: Bulk SQL and Bulk Binding](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/bulk-sql-and-bulk-binding.html).
- [MongoDB — Consultas mediante find](https://www.mongodb.com/docs/manual/reference/method/db.collection.find/).
- [MongoDB — Actualización de un documento y opción upsert](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateone/).
- [MongoDB — Operador de consulta $elemMatch](https://www.mongodb.com/docs/manual/reference/operator/query/elemmatch/).
- [Redis — Referencia de comandos](https://redis.io/docs/latest/commands/).
- [Apache Cassandra — Definición de datos en CQL](https://cassandra.apache.org/doc/latest/cassandra/developing/cql/ddl.html).
- [Oracle Database 19c — Función INSTR](https://docs.oracle.com/en/database/oracle/oracle-database/19/sqlrf/INSTR.html).
