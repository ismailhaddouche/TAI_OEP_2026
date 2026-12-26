# Tema 2. Administración de bases de datos. Sistemas de almacenamiento y su virtualización. Políticas, sistemas y procedimientos de backup y su recuperación. Backup de sistemas físicos y virtuales. Virtualización de sistemas y virtualización de puestos de usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Administración de bases de datos

### 1.1. Funciones, rendimiento y disponibilidad

El <u>administrador de bases de datos</u> (DBA, Database Administrator) gestiona instalación, configuración, seguridad, permisos, rendimiento, disponibilidad, copias y recuperación.

| Concepto | Función |
| --- | --- |
| Instancia | Procesos y memoria que ejecutan el motor. |
| Archivos de datos | Persistencia de tablas e índices. |
| Registro transaccional | Recuperación de cambios. |
| Catálogo | Metadatos de objetos y permisos. |
| Tablespace | Unidad lógica de almacenamiento, según motor. |
| Autenticación / autorización | Identidad / operaciones permitidas. |
| Roles | Agrupan privilegios; mínimo privilegio. |
| Auditoría | Registra operaciones y accesos. |
| TLS / cifrado en reposo | Protege comunicaciones / datos almacenados. |

| Concepto | Significado |
| --- | --- |
| <mark>ACID</mark> | <mark>Atomicidad, consistencia, aislamiento y durabilidad.</mark> |
| <mark>WAL (Write-Ahead Logging)</mark> | <mark>Escritura anticipada del registro antes de las páginas de datos correspondientes.</mark> |
| <mark>REDO / UNDO</mark> | <mark>Reaplicar cambios / revertir cambios no confirmados, según motor.</mark> |
| <mark>Checkpoint</mark> | <mark>Punto de referencia de recuperación; no es backup.</mark> |
| <mark>MVCC (Multi-Version Concurrency Control)</mark> | <mark>Concurrencia mediante versiones de datos.</mark> |
| <mark>Deadlock</mark> | <mark>Espera circular; puede abortarse una transacción.</mark> |
| Índice | Acelera accesos, con coste de espacio y mantenimiento. |
| Latencia / throughput | Tiempo por operación / operaciones por unidad de tiempo. |
| IOPS | Operaciones de entrada/salida por segundo. |

<mark>La <u>replicación</u> mantiene copias de los datos en otros nodos. La replicación física reproduce estructuras o cambios del almacenamiento; la lógica transmite modificaciones de datos u objetos según el motor.</mark> <mark>La replicación síncrona espera las confirmaciones configuradas antes de confirmar una escritura; la asíncrona permite que las réplicas se actualicen con retraso</mark>. En una arquitectura primario-réplica, el nodo principal recibe las escrituras; en una multiprimaria pueden escribir varios nodos. <mark>La replicación no sustituye a una copia de seguridad: también puede propagar borrados o modificaciones incorrectas</mark>.

| Alta disponibilidad | Función |
| --- | --- |
| <mark>Failover</mark> | <mark>Conmutación ante fallo.</mark> |
| <mark>Switchover</mark> | <mark>Conmutación planificada.</mark> |
| <mark>Failback</mark> | <mark>Retorno controlado.</mark> |
| <mark>Split-brain</mark> | <mark>Nodos actúan como primario de forma incompatible.</mark> |
| <mark>Quorum</mark> | <mark>Determina mayoría o votos necesarios.</mark> |
| <mark>Fencing</mark> | <mark>Impide acceso indebido de un nodo aislado a recursos compartidos.</mark> |

### 1.2. Oracle Database

<mark>Instancia: memoria y procesos. Base física: archivos de datos, archivos de control y redo logs en línea. CDB (Container Database) contiene raíz, plantilla y PDB (Pluggable Database). Esquema: objetos de un usuario.</mark>

| Memoria o proceso | Función |
| --- | --- |
| <mark>SGA (System Global Area)</mark> | <mark>Memoria compartida: caché de bloques, shared pool, redo log buffer.</mark> |
| <mark>PGA (Program Global Area)</mark> | <mark>Memoria privada asociada a un proceso.</mark> |
| <mark>Listener</mark> | <mark>Recibe solicitudes de conexión.</mark> |
| <mark>DBWn</mark> | <mark>Escribe bloques modificados en archivos de datos.</mark> |
| <mark>LGWR</mark> | <mark>Escribe redo log buffer en registros redo en línea.</mark> |
| <mark>CKPT</mark> | <mark>Coordina checkpoints y actualiza información de control.</mark> |
| <mark>ARCn</mark> | <mark>Archiva registros redo.</mark> |
| <mark>SMON</mark> | <mark>Recuperación de instancia.</mark> |
| <mark>PMON</mark> | <mark>Supervisión y limpieza de procesos.</mark> |

<mark>En Oracle, la jerarquía lógica de almacenamiento es **tablespace, segmento, extensión y bloque**, de mayor a menor.</mark> Un tablespace agrupa estructuras lógicas y se apoya en archivos de datos o archivos temporales. Un segmento almacena los datos de una estructura, como una tabla o índice, y ocupa una o varias extensiones. Cada extensión es un conjunto de bloques de datos. SYSTEM y SYSAUX alojan estructuras del sistema; TEMP se utiliza en operaciones temporales y UNDO conserva información necesaria para la reversión y la consistencia de lectura.

| Elemento | Función |
| --- | --- |
| SQL*Plus / SQL Developer | Cliente SQL / entorno gráfico. |
| `SELECT * FROM V$VERSION;` | Consulta la versión mediante la vista dinámica. |
| `CREATE TABLESPACE` / `DATAFILE` | Crea espacio lógico y especifica archivo de datos. |
| `AUTOEXTEND ON` / `MAXSIZE` | Habilita crecimiento automático y fija límite. |
| `CREATE SESSION` | Privilegio para conectarse. |
| <mark>`STARTUP NOMOUNT`</mark> | <mark>Inicia instancia sin montar base.</mark> |
| <mark>`STARTUP MOUNT`</mark> | <mark>Monta base sin abrirla.</mark> |
| <mark>`STARTUP OPEN`</mark> | <mark>Abre base para uso ordinario.</mark> |
| `SHUTDOWN NORMAL` | Espera desconexión de sesiones. |
| `SHUTDOWN TRANSACTIONAL` | Espera transacciones activas. |
| `SHUTDOWN IMMEDIATE` | Finaliza sesiones y revierte transacciones pendientes. |
| `SHUTDOWN ABORT` | Detención abrupta; requiere recuperación de instancia. |
| RAC (Real Application Clusters) | Varias instancias acceden a una base compartida. |
| Data Guard | Mantiene bases standby. |
| Exadata | Plataforma optimizada para Oracle. |
| Enterprise Manager | Administración y monitorización. |

### 1.3. MySQL y MariaDB

| Motor | Características |
| --- | --- |
| <mark>InnoDB</mark> | <mark>Predeterminado en MySQL 8.4; transacciones, claves foráneas, bloqueo de filas.</mark> |
| <mark>MyISAM</mark> | <mark>No transaccional; bloqueo de tabla; archivos MYD (datos) y MYI (índices).</mark> |
| <mark>Aria</mark> | <mark>MariaDB, recuperación ante fallos; alternativa a MyISAM.</mark> |
| <mark>MEMORY</mark> | <mark>Datos en memoria; volátiles al reiniciar.</mark> |
| <mark>NDB</mark> | <mark>Motor distribuido de MySQL NDB Cluster.</mark> |
| CSV | Datos en archivos CSV. |
| Spider / ColumnStore | Distribución / análisis en MariaDB. |

La <mark>cuenta MySQL se identifica por usuario y host</mark>; <mark>`mysql.user` contiene información de cuentas</mark>. <mark>`SHOW PROCESSLIST` consulta sesiones o hilos en ejecución</mark>. <mark>`SELECT VERSION()` consulta la versión del servidor</mark>; <mark>`mysql --version`, la del cliente</mark>. <mark>`ENGINE` selecciona motor</mark>. El binary log registra eventos y el relay log de la réplica recibe eventos del origen.

| Utilidad | Función |
| --- | --- |
| `mysql` / `mariadb` | Cliente de consola. |
| `mysqladmin version` | Consulta información del servidor y cliente. |
| `SELECT User, Host FROM mysql.user;` | Enumera cuentas definidas y hosts asociados. |
| `mysqlcheck` | Comprobación y mantenimiento según motor. |
| `myisamchk` | Comprobación y reparación de MyISAM. |
| `mysqlimport` | Importa archivos de datos. |
| `mysqlshow` | Información de bases, tablas y columnas. |
| `mysqldumpslow` | Resume registro de consultas lentas. |
| `mysql_secure_installation` | Endurecimiento inicial de MySQL. |
| `mariadb-secure-installation` | Equivalente en MariaDB. |
| MySQL Workbench / Performance Schema | Administración gráfica / instrumentación. |

`my.cnf`: configuración habitual en Linux; `port`, `bind-address`, `max_connections` y `datadir` son parámetros. MySQL 8 utiliza diccionario de datos transaccional; `.frm` es histórico.

### 1.4. PostgreSQL

<mark>Clúster → bases de datos → esquemas → objetos</mark>. Los <mark>roles con `LOGIN` pueden conectarse; `CREATEDB`, `CREATEROLE` y `SUPERUSER` son atributos administrativos</mark>. <mark>RLS (Row-Level Security) controla acceso por filas</mark>. <mark>Utiliza WAL y MVCC</mark>.

| Archivo | Función |
| --- | --- |
| <mark>`postgresql.conf`</mark> | <mark>Parámetros del servidor.</mark> |
| <mark>`pg_hba.conf`</mark> | <mark>Reglas de autenticación de clientes; primera coincidente.</mark> |
| <mark>`pg_ident.conf`</mark> | <mark>Correspondencia de identidades externas y roles.</mark> |

| Herramienta | Función |
| --- | --- |
| `psql` / pgAdmin | Cliente SQL / administración gráfica. |
| `pg_ctl` | Control del servidor. |
| `createdb`, `dropdb` | Crear y eliminar bases. |
| `createuser`, `dropuser` | Crear y eliminar roles. |
| `VACUUM` | Recupera espacio reutilizable de versiones obsoletas. |
| `VACUUM FULL` | Reescribe tabla para reducir tamaño físico; bloqueo más restrictivo. |
| `ANALYZE` | Actualiza estadísticas del planificador. |
| `EXPLAIN` | Muestra plan estimado. |
| `EXPLAIN ANALYZE` | Ejecuta y mide plan real. |
| `vacuumdb` / `reindexdb` | Mantenimiento / reconstrucción de índices. |
| `pg_isready` | Comprueba aceptación de conexiones. |
| `pg_stat_activity` | Vista de actividad de sesiones. |

### 1.5. SQL Server y comparación de motores

<mark>Logins: identidad de instancia; usuarios: identidad de base. SSMS (SQL Server Management Studio) es el entorno administrativo.</mark> SQL Server Agent automatiza trabajos. Query Store conserva información de consultas; DMV (Dynamic Management Views) permite monitorización. Always On Availability Groups proporciona alta disponibilidad mediante réplicas de grupos de bases.

| Elemento | Función |
| --- | --- |
| <mark>MDF / NDF</mark> | <mark>Archivo primario / archivos secundarios de datos.</mark> |
| <mark>LDF</mark> | <mark>Registro de transacciones.</mark> |
| <mark>Filegroup</mark> | <mark>Agrupación lógica de archivos de datos.</mark> |
| <mark>master</mark> | <mark>Información de instancia.</mark> |
| <mark>model</mark> | <mark>Plantilla para nuevas bases.</mark> |
| <mark>msdb</mark> | <mark>Tareas, historial de SQL Server Agent y administración.</mark> |
| <mark>tempdb</mark> | <mark>Objetos temporales y estructuras internas.</mark> |

| SGBD | Puerto TCP habitual | Lenguaje |
| --- | --- | --- |
| <mark>Oracle</mark> | <mark>1521</mark> | <mark>PL/SQL</mark> |
| <mark>MySQL / MariaDB</mark> | <mark>3306</mark> | <mark>SQL de rutinas propio</mark> |
| <mark>PostgreSQL</mark> | <mark>5432</mark> | <mark>PL/pgSQL</mark> |
| <mark>SQL Server</mark> | <mark>1433</mark> | <mark>Transact-SQL (T-SQL)</mark> |
| <mark>MongoDB</mark> | <mark>27017</mark> | <mark>MQL (MongoDB Query Language)</mark> |

Los puertos son configurables. MongoDB: mongosh y Compass para administración.

## 2. Sistemas de almacenamiento y su virtualización

### 2.1. Modalidades de almacenamiento

| Sistema | Acceso |
| --- | --- |
| <mark>DAS (Direct Attached Storage)</mark> | <mark>Conexión directa al equipo; bloques.</mark> |
| <mark>NAS (Network Attached Storage)</mark> | <mark>Archivos por red; NFS o SMB.</mark> |
| <mark>SAN (Storage Area Network)</mark> | <mark>Bloques mediante red de almacenamiento.</mark> |

![Conexión directa DAS, NAS por red de archivos y SAN por red de almacenamiento de bloques.](../../recursos/imagenes/almacenamiento-das-nas-san.svg)

<mark>El almacenamiento de objetos guarda datos con un identificador y metadatos. Amazon S3 ofrece este tipo de almacenamiento.</mark>

### 2.2. Protocolos y componentes

| Tecnología | Función |
| --- | --- |
| <mark>SATA / SAS</mark> | <mark>Interfaces de almacenamiento local.</mark> |
| <mark>NVMe</mark> | <mark>Protocolo para almacenamiento no volátil, normalmente PCIe en local.</mark> |
| <mark>FC (Fibre Channel)</mark> | <mark>Transporte de almacenamiento, habitualmente FCP para SCSI.</mark> |
| <mark>iSCSI</mark> | <mark>Transporta comandos SCSI sobre TCP/IP; puerto TCP 3260.</mark> |
| <mark>FCoE</mark> | <mark>Encapsula tramas Fibre Channel sobre Ethernet.</mark> |
| <mark>FCIP</mark> | <mark>Encapsula tramas Fibre Channel en TCP/IP para enlazar redes Fibre Channel.</mark> |
| <mark>iFCP</mark> | <mark>Interconecta dispositivos Fibre Channel mediante pasarelas que transportan sus sesiones por TCP/IP.</mark> |
| <mark>NVMe-oF (NVMe over Fabrics)</mark> | <mark>Acceso remoto a NVMe mediante red.</mark> |
| <mark>NFS / SMB</mark> | <mark>Acceso a archivos por red.</mark> |
| <mark>HBA (Host Bus Adapter)</mark> | <mark>Adaptador del host a la infraestructura.</mark> |
| <mark>LUN (Logical Unit Number)</mark> | <mark>Identifica unidad lógica SCSI.</mark> |
| WWPN (World Wide Port Name) | Identifica puerto Fibre Channel. |
| IQN (iSCSI Qualified Name) | Nombre cualificado de entidades iSCSI. |
| Zoning | Limita comunicación entre miembros de una red FC. |
| LUN masking | Controla unidades lógicas visibles para iniciadores. |
| Multipathing | Varios caminos host-almacenamiento; redundancia y posible balanceo. |

<mark>`multipath -ll` muestra topología y estado de caminos de Device Mapper Multipath en Linux. Una SAN no requiere necesariamente Fibre Channel.</mark>

### 2.3. Virtualización y optimización del almacenamiento

La <mark><u>virtualización del almacenamiento</u> abstrae los dispositivos físicos y presenta recursos lógicos</mark>. El <mark><u>almacenamiento definido por software</u></mark> (SDS, Software-Defined Storage) gestiona esa capacidad y sus políticas mediante una <mark>capa de software separada del hardware</mark>. <mark>VMware vSAN es un producto SDS</mark>; <mark>HCI es la arquitectura que integra cómputo y almacenamiento en los mismos nodos</mark>.

| Técnica | Función |
| --- | --- |
| <mark>Thin provisioning</mark> | <mark>Asigna capacidad física conforme se usa; puede sobreasignar.</mark> |
| <mark>Thick provisioning</mark> | <mark>Reserva capacidad según política.</mark> |
| <mark>Tiering</mark> | <mark>Sitúa o mueve datos entre niveles por coste o rendimiento.</mark> |
| <mark>Deduplicación</mark> | <mark>Evita almacenar fragmentos idénticos.</mark> |
| <mark>Compresión</mark> | <mark>Reduce espacio mediante codificación.</mark> |
| <mark>Snapshot</mark> | <mark>Estado en un instante, puede depender del origen.</mark> |
| <mark>Clon</mark> | <mark>Copia utilizable, completa o vinculada según implementación.</mark> |
| <mark>TRIM / UNMAP</mark> | <mark>Comunica bloques liberados; UNMAP corresponde a SCSI.</mark> |

| Tecnología | Función |
| --- | --- |
| <mark>LVM (Logical Volume Manager)</mark> | <mark>PV → VG → LV en Linux.</mark> |
| <mark>Storage Spaces</mark> | <mark>Agrupa unidades y crea discos virtuales en Windows.</mark> |
| <mark>Ceph</mark> | <mark>Almacenamiento distribuido sobre RADOS (Reliable Autonomic Distributed Object Store).</mark> |
| <mark>RBD (RADOS Block Device)</mark> | <mark>Interfaz de bloques Ceph.</mark> |
| <mark>CephFS</mark> | <mark>Sistema de archivos distribuido Ceph.</mark> |
| <mark>RGW (RADOS Gateway)</mark> | <mark>Objetos mediante API compatible con S3.</mark> |
| <mark>CI (Converged Infrastructure)</mark> | <mark>Integra cómputo, red y almacenamiento prevalidado.</mark> |
| <mark>HCI (Hyper-Converged Infrastructure)</mark> | <mark>Cómputo y almacenamiento definido por software en nodos de clúster.</mark> |

## 3. Políticas, sistemas y procedimientos de backup y su recuperación

### 3.1. Objetivos y tipos de copia

<mark>Una <u>copia de seguridad</u> (backup) conserva información recuperable frente a pérdida, corrupción o indisponibilidad. Restaurar recupera datos; recuperar servicio incluye dependencias y comprobación.</mark>

| Concepto | Significado |
| --- | --- |
| <mark>RPO (Recovery Point Objective)</mark> | <mark>Pérdida máxima admisible de datos, expresada en tiempo.</mark> |
| <mark>RTO (Recovery Time Objective)</mark> | <mark>Tiempo objetivo para restablecer servicio.</mark> |
| <mark>Retención</mark> | <mark>Tiempo de conservación de versiones.</mark> |
| <mark>Ventana de backup</mark> | <mark>Intervalo disponible para realizar copias.</mark> |

| Indicador | Qué mide |
| --- | --- |
| <mark>MTTF (Mean Time to Failure)</mark> | <mark>Tiempo medio hasta el fallo, habitual para elementos no reparables.</mark> |
| <mark>MTBF (Mean Time Between Failures)</mark> | <mark>Tiempo medio entre fallos de un elemento reparable.</mark> |
| <mark>MTTR (Mean Time to Repair o Mean Time to Recovery)</mark> | <mark>Tiempo medio de reparación o de recuperación, según la definición usada. No es el objetivo RTO.</mark> |
| <mark>MTD (Maximum Tolerable Downtime) / MTPD (Maximum Tolerable Period of Disruption)</mark> | <mark>Tiempo máximo tolerable de inactividad o periodo máximo tolerable de interrupción, respectivamente. Ambos expresan un límite de impacto, no un objetivo de recuperación.</mark> |

| Tipo | Datos copiados | Restauración |
| --- | --- | --- |
| <mark>Completa</mark> | <mark>Todo el conjunto.</mark> | <mark>Última completa.</mark> |
| <mark>Incremental</mark> | <mark>Cambios desde la copia de referencia inmediatamente anterior.</mark> | <mark>Completa y cadena de incrementales necesaria.</mark> |
| <mark>Diferencial</mark> | <mark>Cambios desde última completa.</mark> | <mark>Completa y última diferencial.</mark> |
| <mark>Completa sintética</mark> | <mark>Construida en repositorio con copias existentes.</mark> | <mark>Sintética y cambios posteriores necesarios.</mark> |

![Cuatro días de copias completas, incrementales y diferenciales y dependencias de restauración.](../../recursos/imagenes/copias-completa-incremental-diferencial.svg)

### 3.2. Consistencia, protección y retención

Una <mark>copia física o lógica indica **qué se copia**</mark>. Una <mark>copia en frío o en caliente indica **si la aplicación sigue en ejecución**</mark> durante la captura. La <mark>consistencia describe **qué estado se puede recuperar**</mark>. Para capturar una instantánea coherente con una aplicación en ejecución, se coordina la captura con ella.

| Modalidad | Característica |
| --- | --- |
| <mark>Lógica</mark> | <mark>Exporta objetos y datos interpretados por la aplicación.</mark> |
| <mark>Física</mark> | <mark>Copia archivos, bloques o imágenes.</mark> |
| <mark>En frío</mark> | <mark>Aplicación detenida o datos fuera de servicio.</mark> |
| <mark>En caliente</mark> | <mark>Aplicación operativa; requiere mecanismos de consistencia.</mark> |
| <mark>Crash-consistent</mark> | <mark>Estado equivalente al de una interrupción brusca.</mark> |
| <mark>Application-consistent</mark> | <mark>Coordinada con la aplicación.</mark> |
| <mark>VSS (Volume Shadow Copy Service)</mark> | <mark>Windows; coordina solicitantes, escritores y proveedores para instantáneas de volúmenes.</mark> |

La política fija alcance, frecuencia, retención, ubicación, cifrado, responsables, alertas, verificación y eliminación segura.

- 3-2-1: tres copias contando original, dos tipos de soporte, una copia fuera del emplazamiento.
- 3-2-1-1-0: añade una copia aislada, offline o inmutable y objetivo de cero errores tras la verificación de las copias.
- GFS (Grandfather-Father-Son): retención abuelo-padre-hijo, normalmente mensual, semanal y diaria.

| Control | Función |
| --- | --- |
| <mark>Inmutabilidad</mark> | <mark>Impide modificar o borrar durante retención.</mark> |
| <mark>Air gap</mark> | <mark>Separa copia de sistemas accesibles ordinariamente.</mark> |
| <mark>Cifrado</mark> | <mark>Protege confidencialidad.</mark> |
| <mark>Catálogo</mark> | <mark>Registra versiones, medios y dependencias.</mark> |
| <mark>Verificación</mark> | <mark>Comprueba integridad y restauración.</mark> |

RAID aporta redundancia frente a determinados fallos de disco según el nivel. Una copia de seguridad permite restaurar una versión anterior, por ejemplo, tras un borrado accidental.

### 3.3. Medios, herramientas y continuidad

| Medio | Característica |
| --- | --- |
| Disco | Acceso aleatorio; restauración rápida según sistema. |
| LTO (Linear Tape-Open) | Cinta magnética de acceso secuencial; archivo y backup. |
| Biblioteca de cintas | Automatiza carga y catalogación. |
| Almacenamiento de objetos | Escalable; retención e inmutabilidad según servicio. |

<mark>Veeam Backup & Replication, Bacula, Bareos, Commvault, Backup Exec y Data Protector son soluciones de backup</mark>. <mark>`rsync` sincroniza archivos; no equivale por sí mismo a una copia con historial</mark>. Procedimiento: <mark>inventario → selección → captura consistente → transferencia → verificación → registro y retención</mark>.

BCP (Business Continuity Plan): continuidad de actividades. DRP (Disaster Recovery Plan): recuperación tecnológica tras desastre.

| Emplazamiento | Preparación |
| --- | --- |
| <mark>Cold site</mark> | <mark>Infraestructura básica; requiere preparación.</mark> |
| <mark>Warm site</mark> | <mark>Recursos parcialmente preparados.</mark> |
| <mark>Hot site</mark> | <mark>Recursos operativos o listos para conmutación rápida.</mark> |

### 3.4. Backup y recuperación de bases de datos

<mark>PITR (Point-in-Time Recovery) recupera hasta un instante objetivo mediante copia base y registros necesarios: WAL en PostgreSQL, binary log en MySQL/MariaDB, redo archivado en Oracle y registro de transacciones en SQL Server.</mark>

| SGBD | Herramientas |
| --- | --- |
| <mark>PostgreSQL</mark> | <mark>`pg_dump`, `pg_dumpall`, `pg_restore`, `pg_basebackup`.</mark> |
| <mark>MySQL / MariaDB</mark> | <mark>`mysqldump`, `mariadb-dump`, MariaDB Backup.</mark> |
| <mark>Oracle</mark> | <mark>Data Pump y RMAN.</mark> |
| <mark>SQL Server</mark> | <mark>`BACKUP DATABASE`, `BACKUP LOG`, `RESTORE`.</mark> |
| <mark>MongoDB</mark> | <mark>`mongodump`, `mongorestore`.</mark> |

#### 3.4.1. PostgreSQL

| Utilidad | Función |
| --- | --- |
| <mark>`pg_dump`</mark> | <mark>Copia lógica de una base.</mark> |
| <mark>`pg_dumpall`</mark> | <mark>Todas las bases y objetos globales en script SQL.</mark> |
| <mark>`psql`</mark> | <mark>Restaura volcados SQL de texto.</mark> |
| <mark>`pg_restore`</mark> | <mark>Restaura formatos personalizado, tar o directorio.</mark> |
| <mark>`pg_basebackup`</mark> | <mark>Copia física de clúster en ejecución.</mark> |
| `pg_dump -Fc` | Exporta en formato personalizado. |
| `pg_dump -f` | Especifica archivo de salida. |
| `pg_restore --list` | Lista el catálogo del archivo de copia. |
| `pg_restore -d` | Restaura en la base indicada. |

Una copia lógica por sí sola no permite PITR mediante WAL.

#### 3.4.2. Oracle

| Elemento | Función |
| --- | --- |
| <mark>`expdp` / `impdp`</mark> | <mark>Exportación e importación lógica Data Pump.</mark> |
| `DIRECTORY` | Objeto que referencia directorio del servidor. |
| `DUMPFILE` / `LOGFILE` | Nombre del archivo de volcado / registro de operación. |
| `FULL`, `SCHEMAS`, `TABLES` | Alcance de exportación. |
| `FLASHBACK_SCN` / `FLASHBACK_TIME` | Exportación mediante Flashback Query referida a SCN o instante, respectivamente. |
| `COMPRESSION` | `NONE`, `METADATA_ONLY` (solo metadatos), `DATA_ONLY`, `ALL`; según licencia. |
| <mark>RMAN (Recovery Manager)</mark> | <mark>Copias físicas, restauración y recuperación.</mark> |
| `BACKUP DATABASE` / `BACKUP TABLESPACE` | Copia de base completa / de espacios de tablas mediante RMAN. |
| `RESTORE` / `RECOVER` | Recupera archivos / aplica registros. |
| `LIST SCRIPT NAMES` (RMAN con catálogo de recuperación) | Lista los scripts locales y globales disponibles para la base de datos objetivo. `LIST GLOBAL SCRIPT NAMES` lista los globales. |
| ARCHIVELOG | Conserva redo archivado; facilita recuperación más allá de redo en línea. |
| NOARCHIVELOG | No archiva redo de forma ordinaria. |

#### 3.4.3. MySQL, MariaDB y SQL Server

`mysqldump --single-transaction` facilita exportación consistente de tablas InnoDB; no garantiza consistencia de motores no transaccionales. `--no-data` exporta estructuras; `--databases` selecciona bases y `--all-databases` todas las bases. `mysqldump -u` selecciona usuario y `-p` solicita contraseña si no se proporciona. El cliente `mysql` importa un volcado SQL. MariaDB Backup realiza copias físicas.

| SQL Server | Función |
| --- | --- |
| <mark>Modelo simple</mark> | <mark>Admite copias completas o diferenciales. Carece de copias del registro y de recuperación a un instante intermedio.</mark> |
| <mark>Modelo completo</mark> | <mark>Permite recuperar hasta un instante cubierto por una cadena de copias del registro disponible.</mark> |
| <mark>Bulk-logged</mark> | Si una <mark>copia del registro incluye cambios de registro mínimo, solo se puede aplicar esa copia entera</mark>. Un <mark>objetivo dentro del intervalo de esa copia queda fuera del alcance de la recuperación puntual</mark>. |
| <mark>COPY_ONLY</mark> | <mark>En una copia completa, conserva la base diferencial anterior. En una copia del registro, conserva la secuencia de copias ordinarias del registro.</mark> |
| <mark>NORECOVERY</mark> | <mark>Deja base sin abrir para aplicar más copias.</mark> |
| <mark>RECOVERY</mark> | <mark>Finaliza recuperación y abre base.</mark> |

## 4. Backup de sistemas físicos y virtuales

### 4.1. Copias de sistemas físicos

| Concepto | Función |
| --- | --- |
| <mark>Copia de archivos</mark> | <mark>Recuperación selectiva.</mark> |
| <mark>Copia de imagen</mark> | <mark>Copia de bloques o volúmenes; recuperación integral.</mark> |
| <mark>Bare-metal recovery</mark> | <mark>Restauración completa sobre hardware sin instalación previa funcional.</mark> |

### 4.2. Copias de máquinas virtuales

| Concepto | Función |
| --- | --- |
| <mark>Agente invitado</mark> | <mark>Copia desde el sistema operativo de una VM.</mark> |
| <mark>Backup de hipervisor</mark> | <mark>Copia de discos y metadatos mediante interfaces de virtualización.</mark> |
| <mark>CBT (Changed Block Tracking)</mark> | <mark>Identifica bloques modificados de discos virtuales.</mark> |
| <mark>Instant recovery</mark> | <mark>Arranque desde repositorio o mecanismo equivalente.</mark> |

<mark>Según la herramienta, una copia de la VM permite recuperar la máquina completa, un disco, archivos o aplicaciones concretas.</mark> Para restaurar la máquina completa se necesitan sus discos y su configuración. Una instantánea puede servir como punto de captura para generar después una copia independiente. Los discos excluidos o el almacenamiento externo pueden requerir copias separadas.

## 5. Virtualización de sistemas y virtualización de puestos de usuario

### 5.1. Hipervisores y técnicas

La <mark><u>virtualización</u> permite presentar recursos físicos como recursos lógicos</mark>. Una <mark>**máquina virtual** (VM, Virtual Machine) recibe procesadores, memoria y dispositivos virtuales</mark>, y <mark>arranca su propio sistema operativo **invitado**</mark>. El <mark>**hipervisor** o VMM (Virtual Machine Monitor) gestiona su ejecución y el acceso al equipo **anfitrión**</mark>.

| Tipo | Característica | Ejemplos |
| --- | --- | --- |
| <mark>Tipo 1 (bare metal)</mark> | <mark>Sobre hardware; puede tener entorno de gestión.</mark> | <mark>ESXi, Hyper-V, Xen, KVM.</mark> |
| <mark>Tipo 2 (hosted)</mark> | <mark>Sobre SO anfitrión.</mark> | <mark>Oracle VirtualBox, VMware Workstation.</mark> |

![Hipervisor tipo 1 directamente sobre hardware y tipo 2 sobre un sistema operativo anfitrión.](../../recursos/imagenes/hipervisores-tipo-1-2.svg)

Por ejemplo, **VirtualBox** permite instalar y arrancar Debian en una máquina virtual desde un equipo que ya ejecuta Windows. Windows es el anfitrión, Debian es el invitado y VirtualBox es el hipervisor de tipo 2.

| Técnica | Función |
| --- | --- |
| <mark>Virtualización completa</mark> | <mark>Invitado sin modificaciones específicas.</mark> |
| <mark>Paravirtualización</mark> | <mark>Invitado coopera mediante interfaces adaptadas.</mark> |
| <mark>Asistencia hardware</mark> | <mark>Intel VT-x, AMD-V.</mark> |
| <mark>EPT / NPT</mark> | <mark>Asistencia a traducción de memoria de invitados.</mark> |
| <mark>IOMMU</mark> | <mark>Control DMA y asignación directa de dispositivos.</mark> |
| <mark>virtio</mark> | <mark>Controladores paravirtualizados KVM/QEMU.</mark> |
| <mark>Emulación</mark> | <mark>Reproduce otra arquitectura o dispositivo mediante software.</mark> |

KVM (Kernel-based Virtual Machine) integra virtualización en núcleo Linux; QEMU complementa emulación y dispositivos; libvirt administra virtualización. Hyper-V utiliza partición raíz de administración.

### 5.2. Recursos, formatos y redes

| Concepto | Función |
| --- | --- |
| <mark>vCPU</mark> | <mark>Procesador virtual.</mark> |
| <mark>Ballooning</mark> | <mark>Controlador invitado solicita o libera páginas según instrucciones del hipervisor.</mark> |
| <mark>Overcommit</mark> | <mark>Asignación virtual superior a recursos físicos.</mark> |
| <mark>NUMA</mark> | <mark>Acceso no uniforme a memoria.</mark> |
| <mark>Plantilla</mark> | <mark>Imagen base para nuevas VM.</mark> |
| <mark>Snapshot / clon</mark> | <mark>Estado puntual / copia utilizable.</mark> |

| Formato | Uso |
| --- | --- |
| <mark>VMDK</mark> | <mark>Discos VMware.</mark> |
| <mark>VHD / VHDX</mark> | <mark>Discos Hyper-V.</mark> |
| <mark>QCOW2</mark> | <mark>Discos QEMU; asignación dinámica y snapshots internos.</mark> |
| <mark>RAW</mark> | <mark>Bloques sin formato de imagen complejo.</mark> |
| <mark>VDI</mark> | <mark>Formato de disco VirtualBox.</mark> |
| <mark>OVF (Open Virtualization Format)</mark> | <mark>Descriptor y archivos de appliance virtual.</mark> |
| <mark>OVA (Open Virtual Appliance)</mark> | <mark>Empaqueta OVF y archivos asociados en un archivo.</mark> |

| Red virtual | Función |
| --- | --- |
| <mark>Bridge</mark> | <mark>Puente a red externa.</mark> |
| <mark>NAT</mark> | <mark>Traducción de direcciones.</mark> |
| <mark>Host-only</mark> | <mark>Comunicación con anfitrión e invitados del segmento.</mark> |
| <mark>Interna</mark> | <mark>Comunicación entre invitados aislados.</mark> |
| <mark>VLAN</mark> | <mark>Segmentación lógica de red.</mark> |

### 5.3. Plataformas, clúster y migración

| Plataforma | Herramientas |
| --- | --- |
| <mark>VMware vSphere</mark> | <mark>ESXi: hipervisor; vCenter Server: gestión centralizada.</mark> |
| <mark>Microsoft Hyper-V</mark> | <mark>Hyper-V Manager, Failover Clustering y PowerShell.</mark> |
| <mark>KVM/QEMU</mark> | <mark>libvirt y `virsh`.</mark> |
| <mark>Proxmox VE</mark> | <mark>KVM, contenedores LXC, clúster y gestión web.</mark> |
| <mark>VirtualBox</mark> | <mark>Gestor gráfico y `VBoxManage`.</mark> |

| Comando | Función |
| --- | --- |
| `virsh list --all` | Enumera máquinas activas e inactivas de libvirt. |
| `virsh dominfo` | Consulta información de una máquina. |
| `Get-VM` | Enumera máquinas Hyper-V. |
| `Get-VMHardDiskDrive -VMName` | Consulta discos virtuales asociados a la VM indicada. |

| Operación | Función |
| --- | --- |
| <mark>Migración en frío</mark> | <mark>Traslado de VM detenida.</mark> |
| <mark>Migración en vivo</mark> | <mark>Traslado de VM en ejecución; vMotion (VMware), Live Migration (Hyper-V).</mark> |
| <mark>Migración de almacenamiento</mark> | <mark>Traslado de discos virtuales.</mark> |
| <mark>HA (High Availability)</mark> | <mark>Recupera o reinicia cargas tras fallo.</mark> |
| <mark>Balanceo</mark> | <mark>Distribuye cargas.</mark> |
| <mark>Fault tolerance</mark> | <mark>Ejecución redundante según plataforma.</mark> |

### 5.4. Máquinas virtuales, contenedores y orquestación

<mark>En la **virtualización a nivel de sistema operativo**, un **contenedor** ejecuta una aplicación y sus dependencias en un entorno aislado que comparte el núcleo del sistema que lo ejecuta.</mark> Una **imagen de contenedor** es el paquete a partir del cual se crean contenedores. Por ejemplo, una imagen de Nginx incluye el servidor web y los archivos que necesita para arrancar.

| Tecnología o concepto | Qué hace |
| --- | --- |
| <mark>**VirtualBox**</mark> | <mark>Crea y ejecuta máquinas virtuales con su propio sistema operativo invitado.</mark> |
| <mark>**Docker Engine**</mark> | <mark>Construye imágenes y ejecuta contenedores a partir de ellas.</mark> |
| <mark>**Docker Compose**</mark> | <mark>Define y ejecuta juntos varios servicios de una aplicación, como un servidor web y una base de datos.</mark> |
| <mark>**Podman**</mark> | <mark>Permite gestionar imágenes, contenedores y grupos de contenedores llamados pods.</mark> |
| <mark>**Kubernetes** (K8s)</mark> | <mark>Orquesta aplicaciones en un clúster: asigna Pods a nodos y mantiene el estado declarado, como el número de réplicas.</mark> |
| <mark>**Pod de Kubernetes**</mark> | <mark>Unidad mínima de despliegue</mark>. Agrupa <mark>uno o más contenedores</mark> que se ejecutan juntos en el <mark>mismo nodo</mark>, <mark>comparten la red del Pod</mark> y <mark>pueden compartir volúmenes</mark>. |
| <mark>**containerd** y **CRI-O**</mark> | <mark>Entornos de ejecución que arrancan los contenedores de los Pods en cada nodo.</mark> |

Una web se puede probar con **Docker** ejecutando un contenedor desde su imagen. Para desplegar tres copias en **Kubernetes**, un **Deployment** puede mantener tres Pods, cada uno con un contenedor de la web. Si desaparece un Pod, el controlador crea otro para recuperar el número deseado.

Los nodos pueden ser equipos físicos o máquinas virtuales. Un mismo nodo puede alojar varios Pods. Un clúster con **containerd** puede ejecutar imágenes construidas con Docker cuando son compatibles con la plataforma del nodo. La [administración de contenedores y la arquitectura de Kubernetes](tema-03.md) se desarrollan en el tema 3 del bloque IV.

### 5.5. Virtualización de puestos de usuario

| Modelo | Característica |
| --- | --- |
| <mark>VDI (Virtual Desktop Infrastructure)</mark> | <mark>Escritorios centralizados en VM.</mark> |
| <mark>VDI persistente</mark> | <mark>Conserva estado según política.</mark> |
| <mark>VDI no persistente</mark> | <mark>Recrea escritorio desde imagen base.</mark> |
| <mark>RDS (Remote Desktop Services)</mark> | <mark>Sesiones compartidas de SO servidor; también escritorios según arquitectura.</mark> |
| <mark>Aplicación publicada</mark> | <mark>Acceso remoto a aplicación sin escritorio completo.</mark> |
| <mark>DaaS (Desktop as a Service)</mark> | <mark>Escritorio gestionado como servicio.</mark> |

El <mark>connection broker selecciona y asigna escritorios o sesiones; el gateway facilita acceso externo controlado</mark>. <mark>FSLogix conserva perfiles en contenedores</mark>; los <mark>clientes ligeros delegan procesamiento al servidor</mark>. <mark>Boot storm y login storm son picos por arranques e inicios de sesión simultáneos</mark>.

| Protocolo | Plataforma |
| --- | --- |
| <mark>RDP (Remote Desktop Protocol)</mark> | <mark>Microsoft y compatibles.</mark> |
| <mark>ICA / HDX</mark> | <mark>Citrix.</mark> |
| <mark>Blast Extreme</mark> | <mark>Horizon.</mark> |
| <mark>PCoIP</mark> | <mark>Presentación remota en plataformas compatibles.</mark> |
| <mark>SPICE</mark> | <mark>Acceso gráfico a VM.</mark> |

Ventajas: gestión centralizada, aprovisionamiento y acceso multidispositivo. Limitaciones: dependencia de red, latencia, recursos centrales y licencias.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Oracle Database: conceptos y arquitectura](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/).
- [Oracle Database: Backup and Recovery User's Guide](https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/).
- [MariaDB: documentación](https://mariadb.com/docs/).
- [PostgreSQL: documentación](https://www.postgresql.org/docs/).
- [MySQL: documentación](https://dev.mysql.com/doc/).
- [Microsoft Learn: SQL Server](https://learn.microsoft.com/sql/).
- [Microsoft Learn: restauración y recuperación en SQL Server](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/restore-and-recovery-overview-sql-server).
- [Microsoft Learn: copias de seguridad COPY_ONLY en SQL Server](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/copy-only-backups-sql-server).
- [Oracle Database: documentación](https://docs.oracle.com/en/database/).
- [MongoDB: documentación](https://www.mongodb.com/docs/).
- [SNIA: diccionario de almacenamiento](https://www.snia.org/education/online-dictionary).
- [NVM Express: especificaciones](https://nvmexpress.org/specifications/).
- [Ceph: documentación](https://docs.ceph.com/).
- [Microsoft Learn: Volume Shadow Copy Service](https://learn.microsoft.com/windows-server/storage/file-server/volume-shadow-copy-service).
- [NIST SP 800-34 Rev. 1: planificación de contingencias](https://csrc.nist.gov/pubs/sp/800/34/r1/final).
- [CISA: guía StopRansomware](https://www.cisa.gov/stopransomware/ransomware-guide).
- [Veeam: documentación](https://helpcenter.veeam.com/).
- [Microsoft Learn: Hyper-V](https://learn.microsoft.com/windows-server/virtualization/hyper-v/).
- [Broadcom: documentación técnica](https://techdocs.broadcom.com/).
- [QEMU: documentación](https://www.qemu.org/docs/master/).
- [libvirt: documentación](https://libvirt.org/docs.html).
- [Proxmox VE: documentación](https://pve.proxmox.com/pve-docs/).
- [VirtualBox: manual](https://www.virtualbox.org/manual/).
- [Docker: contenedores e imágenes](https://docs.docker.com/get-started/docker-overview/).
- [Docker: Docker Compose](https://docs.docker.com/compose/).
- [Podman: documentación](https://podman.io/docs).
- [Kubernetes: Pods](https://kubernetes.io/docs/concepts/workloads/pods/).
- [Kubernetes: Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/).
- [Kubernetes: entornos de ejecución de contenedores](https://kubernetes.io/docs/setup/production-environment/container-runtimes/).
- [Microsoft Learn: Remote Desktop Services](https://learn.microsoft.com/windows-server/remote/remote-desktop-services/).
- [Microsoft Learn: Azure Virtual Desktop](https://learn.microsoft.com/azure/virtual-desktop/).
- [Citrix: documentación](https://docs.citrix.com/).
- [MySQL 8.4: tablas de privilegios](https://dev.mysql.com/doc/refman/8.4/en/grant-tables.html).
- [Microsoft Learn: arquitecturas de almacenamiento de clústeres](https://learn.microsoft.com/en-us/windows-server/failover-clustering/storage-architectures).
- [Oracle Database 19c: Data Pump Export](https://docs.oracle.com/en/database/oracle/oracle-database/19/sutil/oracle-data-pump-export-utility.html).
- [MySQL 8.4: mysqladmin](https://dev.mysql.com/doc/refman/8.4/en/mysqladmin.html).
- [MariaDB: mariadb-secure-installation](https://mariadb.com/docs/server/clients-and-utilities/deployment-tools/mariadb-secure-installation).
- [Oracle Database 19c — V$VERSION](https://docs.oracle.com/en/database/oracle/oracle-database/19/refrn/V-VERSION.html).
- [IBM: almacenamiento definido por software](https://www.ibm.com/es-es/think/topics/software-defined-storage).
- [IBM: tiempo medio hasta el fallo](https://www.ibm.com/think/topics/mttf).
- [NIST: tiempo máximo tolerable de inactividad](https://csrc.nist.gov/glossary/term/maximum_tolerable_downtime).
- [IETF: FCIP, RFC 3821](https://www.rfc-editor.org/rfc/rfc3821.html).
- [IETF: iFCP, RFC 4172](https://www.rfc-editor.org/rfc/rfc4172.html).
- [Oracle Database — Scripts almacenados en el catálogo RMAN](https://docs.oracle.com/cd/E25178_01/backup.1111/e10642/rcmcatdb.htm).
