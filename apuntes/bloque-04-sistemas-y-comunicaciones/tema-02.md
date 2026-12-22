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
| ACID | Atomicidad, consistencia, aislamiento y durabilidad. |
| WAL (Write-Ahead Logging) | Escritura anticipada del registro antes de las páginas de datos correspondientes. |
| REDO / UNDO | Reaplicar cambios / revertir cambios no confirmados, según motor. |
| Checkpoint | Punto de referencia de recuperación; no es backup. |
| MVCC (Multi-Version Concurrency Control) | Concurrencia mediante versiones de datos. |
| Deadlock | Espera circular; puede abortarse una transacción. |
| Índice | Acelera accesos, con coste de espacio y mantenimiento. |
| Latencia / throughput | Tiempo por operación / operaciones por unidad de tiempo. |
| IOPS | Operaciones de entrada/salida por segundo. |

La <u>replicación</u> mantiene copias de los datos en otros nodos. La replicación física reproduce estructuras o cambios del almacenamiento; la lógica transmite modificaciones de datos u objetos según el motor. La replicación síncrona espera las confirmaciones configuradas antes de confirmar una escritura; la asíncrona permite que las réplicas se actualicen con retraso. En una arquitectura primario-réplica, el nodo principal recibe las escrituras; en una multiprimaria pueden escribir varios nodos. La replicación no sustituye a una copia de seguridad: también puede propagar borrados o modificaciones incorrectas.

| Alta disponibilidad | Función |
| --- | --- |
| Failover | Conmutación ante fallo. |
| Switchover | Conmutación planificada. |
| Failback | Retorno controlado. |
| Split-brain | Nodos actúan como primario de forma incompatible. |
| Quorum | Determina mayoría o votos necesarios. |
| Fencing | Impide acceso indebido de un nodo aislado a recursos compartidos. |

### 1.2. Oracle Database

Instancia: memoria y procesos. Base física: archivos de datos, archivos de control y redo logs en línea. CDB (Container Database) contiene raíz, plantilla y PDB (Pluggable Database). Esquema: objetos de un usuario.

| Memoria o proceso | Función |
| --- | --- |
| SGA (System Global Area) | Memoria compartida: caché de bloques, shared pool, redo log buffer. |
| PGA (Program Global Area) | Memoria privada asociada a un proceso. |
| Listener | Recibe solicitudes de conexión. |
| DBWn | Escribe bloques modificados en archivos de datos. |
| LGWR | Escribe redo log buffer en registros redo en línea. |
| CKPT | Coordina checkpoints y actualiza información de control. |
| ARCn | Archiva registros redo. |
| SMON | Recuperación de instancia. |
| PMON | Supervisión y limpieza de procesos. |

En Oracle, la jerarquía lógica de almacenamiento es **tablespace, segmento, extensión y bloque**, de mayor a menor. Un tablespace agrupa estructuras lógicas y se apoya en archivos de datos o archivos temporales. Un segmento almacena los datos de una estructura, como una tabla o índice, y ocupa una o varias extensiones. Cada extensión es un conjunto de bloques de datos. SYSTEM y SYSAUX alojan estructuras del sistema; TEMP se utiliza en operaciones temporales y UNDO conserva información necesaria para la reversión y la consistencia de lectura.

| Elemento | Función |
| --- | --- |
| SQL*Plus / SQL Developer | Cliente SQL / entorno gráfico. |
| `SELECT * FROM V$VERSION;` | Consulta la versión mediante la vista dinámica. |
| `CREATE TABLESPACE` / `DATAFILE` | Crea espacio lógico y especifica archivo de datos. |
| `AUTOEXTEND ON` / `MAXSIZE` | Habilita crecimiento automático y fija límite. |
| `CREATE SESSION` | Privilegio para conectarse. |
| `STARTUP NOMOUNT` | Inicia instancia sin montar base. |
| `STARTUP MOUNT` | Monta base sin abrirla. |
| `STARTUP OPEN` | Abre base para uso ordinario. |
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
| InnoDB | Predeterminado en MySQL 8.4; transacciones, claves foráneas, bloqueo de filas. |
| MyISAM | No transaccional; bloqueo de tabla; archivos MYD (datos) y MYI (índices). |
| Aria | MariaDB, recuperación ante fallos; alternativa a MyISAM. |
| MEMORY | Datos en memoria; volátiles al reiniciar. |
| NDB | Motor distribuido de MySQL NDB Cluster. |
| CSV | Datos en archivos CSV. |
| Spider / ColumnStore | Distribución / análisis en MariaDB. |

La cuenta MySQL se identifica por usuario y host; `mysql.user` contiene información de cuentas. `SHOW PROCESSLIST` consulta sesiones o hilos en ejecución. `SELECT VERSION()` consulta la versión del servidor; `mysql --version`, la del cliente. `ENGINE` selecciona motor. El binary log registra eventos y el relay log de la réplica recibe eventos del origen.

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

Clúster → bases de datos → esquemas → objetos. Los roles con `LOGIN` pueden conectarse; `CREATEDB`, `CREATEROLE` y `SUPERUSER` son atributos administrativos. RLS (Row-Level Security) controla acceso por filas. Utiliza WAL y MVCC.

| Archivo | Función |
| --- | --- |
| `postgresql.conf` | Parámetros del servidor. |
| `pg_hba.conf` | Reglas de autenticación de clientes; primera coincidente. |
| `pg_ident.conf` | Correspondencia de identidades externas y roles. |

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

Logins: identidad de instancia; usuarios: identidad de base. SSMS (SQL Server Management Studio) es el entorno administrativo. SQL Server Agent automatiza trabajos. Query Store conserva información de consultas; DMV (Dynamic Management Views) permite monitorización. Always On Availability Groups proporciona alta disponibilidad mediante réplicas de grupos de bases.

| Elemento | Función |
| --- | --- |
| MDF / NDF | Archivo primario / archivos secundarios de datos. |
| LDF | Registro de transacciones. |
| Filegroup | Agrupación lógica de archivos de datos. |
| master | Información de instancia. |
| model | Plantilla para nuevas bases. |
| msdb | Tareas, historial de SQL Server Agent y administración. |
| tempdb | Objetos temporales y estructuras internas. |

| SGBD | Puerto TCP habitual | Lenguaje |
| --- | --- | --- |
| Oracle | 1521 | PL/SQL |
| MySQL / MariaDB | 3306 | SQL de rutinas propio |
| PostgreSQL | 5432 | PL/pgSQL |
| SQL Server | 1433 | Transact-SQL (T-SQL) |
| MongoDB | 27017 | MQL (MongoDB Query Language) |

Los puertos son configurables. MongoDB: mongosh y Compass para administración.

## 2. Sistemas de almacenamiento y su virtualización

### 2.1. Modalidades de almacenamiento

| Sistema | Acceso |
| --- | --- |
| DAS (Direct Attached Storage) | Conexión directa al equipo; bloques. |
| NAS (Network Attached Storage) | Archivos por red; NFS o SMB. |
| SAN (Storage Area Network) | Bloques mediante red de almacenamiento. |

![Conexión directa DAS, NAS por red de archivos y SAN por red de almacenamiento de bloques.](../../recursos/imagenes/almacenamiento-das-nas-san.svg)

El almacenamiento de objetos guarda datos con un identificador y metadatos. Amazon S3 ofrece este tipo de almacenamiento.

### 2.2. Protocolos y componentes

| Tecnología | Función |
| --- | --- |
| SATA / SAS | Interfaces de almacenamiento local. |
| NVMe | Protocolo para almacenamiento no volátil, normalmente PCIe en local. |
| FC (Fibre Channel) | Transporte de almacenamiento, habitualmente FCP para SCSI. |
| iSCSI | Transporta comandos SCSI sobre TCP/IP; puerto TCP 3260. |
| FCoE | Encapsula tramas Fibre Channel sobre Ethernet. |
| FCIP | Encapsula tramas Fibre Channel en TCP/IP para enlazar redes Fibre Channel. |
| iFCP | Interconecta dispositivos Fibre Channel mediante pasarelas que transportan sus sesiones por TCP/IP. |
| NVMe-oF (NVMe over Fabrics) | Acceso remoto a NVMe mediante red. |
| NFS / SMB | Acceso a archivos por red. |
| HBA (Host Bus Adapter) | Adaptador del host a la infraestructura. |
| LUN (Logical Unit Number) | Identifica unidad lógica SCSI. |
| WWPN (World Wide Port Name) | Identifica puerto Fibre Channel. |
| IQN (iSCSI Qualified Name) | Nombre cualificado de entidades iSCSI. |
| Zoning | Limita comunicación entre miembros de una red FC. |
| LUN masking | Controla unidades lógicas visibles para iniciadores. |
| Multipathing | Varios caminos host-almacenamiento; redundancia y posible balanceo. |

`multipath -ll` muestra topología y estado de caminos de Device Mapper Multipath en Linux. Una SAN no requiere necesariamente Fibre Channel.

### 2.3. Virtualización y optimización del almacenamiento

La <u>virtualización del almacenamiento</u> abstrae los dispositivos físicos y presenta recursos lógicos. El <u>almacenamiento definido por software</u> (SDS, Software-Defined Storage) gestiona esa capacidad y sus políticas mediante una capa de software separada del hardware. VMware vSAN es un producto SDS; HCI es la arquitectura que integra cómputo y almacenamiento en los mismos nodos.

| Técnica | Función |
| --- | --- |
| Thin provisioning | Asigna capacidad física conforme se usa; puede sobreasignar. |
| Thick provisioning | Reserva capacidad según política. |
| Tiering | Sitúa o mueve datos entre niveles por coste o rendimiento. |
| Deduplicación | Evita almacenar fragmentos idénticos. |
| Compresión | Reduce espacio mediante codificación. |
| Snapshot | Estado en un instante, puede depender del origen. |
| Clon | Copia utilizable, completa o vinculada según implementación. |
| TRIM / UNMAP | Comunica bloques liberados; UNMAP corresponde a SCSI. |

| Tecnología | Función |
| --- | --- |
| LVM (Logical Volume Manager) | PV → VG → LV en Linux. |
| Storage Spaces | Agrupa unidades y crea discos virtuales en Windows. |
| Ceph | Almacenamiento distribuido sobre RADOS (Reliable Autonomic Distributed Object Store). |
| RBD (RADOS Block Device) | Interfaz de bloques Ceph. |
| CephFS | Sistema de archivos distribuido Ceph. |
| RGW (RADOS Gateway) | Objetos mediante API compatible con S3. |
| CI (Converged Infrastructure) | Integra cómputo, red y almacenamiento prevalidado. |
| HCI (Hyper-Converged Infrastructure) | Cómputo y almacenamiento definido por software en nodos de clúster. |

## 3. Políticas, sistemas y procedimientos de backup y su recuperación

### 3.1. Objetivos y tipos de copia

Una <u>copia de seguridad</u> (backup) conserva información recuperable frente a pérdida, corrupción o indisponibilidad. Restaurar recupera datos; recuperar servicio incluye dependencias y comprobación.

| Concepto | Significado |
| --- | --- |
| RPO (Recovery Point Objective) | Pérdida máxima admisible de datos, expresada en tiempo. |
| RTO (Recovery Time Objective) | Tiempo objetivo para restablecer servicio. |
| Retención | Tiempo de conservación de versiones. |
| Ventana de backup | Intervalo disponible para realizar copias. |

| Indicador | Qué mide |
| --- | --- |
| MTTF (Mean Time to Failure) | Tiempo medio hasta el fallo, habitual para elementos no reparables. |
| MTBF (Mean Time Between Failures) | Tiempo medio entre fallos de un elemento reparable. |
| MTTR (Mean Time to Repair o Mean Time to Recovery) | Tiempo medio de reparación o de recuperación, según la definición usada. No es el objetivo RTO. |
| MTD (Maximum Tolerable Downtime) / MTPD (Maximum Tolerable Period of Disruption) | Tiempo máximo tolerable de inactividad o periodo máximo tolerable de interrupción, respectivamente. Ambos expresan un límite de impacto, no un objetivo de recuperación. |

| Tipo | Datos copiados | Restauración |
| --- | --- | --- |
| Completa | Todo el conjunto. | Última completa. |
| Incremental | Cambios desde la copia de referencia inmediatamente anterior. | Completa y cadena de incrementales necesaria. |
| Diferencial | Cambios desde última completa. | Completa y última diferencial. |
| Completa sintética | Construida en repositorio con copias existentes. | Sintética y cambios posteriores necesarios. |

![Cuatro días de copias completas, incrementales y diferenciales y dependencias de restauración.](../../recursos/imagenes/copias-completa-incremental-diferencial.svg)

### 3.2. Consistencia, protección y retención

Una copia física o lógica indica **qué se copia**. Una copia en frío o en caliente indica **si la aplicación sigue en ejecución** durante la captura. La consistencia describe **qué estado se puede recuperar**. Para capturar una instantánea coherente con una aplicación en ejecución, se coordina la captura con ella.

| Modalidad | Característica |
| --- | --- |
| Lógica | Exporta objetos y datos interpretados por la aplicación. |
| Física | Copia archivos, bloques o imágenes. |
| En frío | Aplicación detenida o datos fuera de servicio. |
| En caliente | Aplicación operativa; requiere mecanismos de consistencia. |
| Crash-consistent | Estado equivalente al de una interrupción brusca. |
| Application-consistent | Coordinada con la aplicación. |
| VSS (Volume Shadow Copy Service) | Windows; coordina solicitantes, escritores y proveedores para instantáneas de volúmenes. |

La política fija alcance, frecuencia, retención, ubicación, cifrado, responsables, alertas, verificación y eliminación segura.

- 3-2-1: tres copias contando original, dos tipos de soporte, una copia fuera del emplazamiento.
- 3-2-1-1-0: añade una copia aislada, offline o inmutable y objetivo de cero errores tras la verificación de las copias.
- GFS (Grandfather-Father-Son): retención abuelo-padre-hijo, normalmente mensual, semanal y diaria.

| Control | Función |
| --- | --- |
| Inmutabilidad | Impide modificar o borrar durante retención. |
| Air gap | Separa copia de sistemas accesibles ordinariamente. |
| Cifrado | Protege confidencialidad. |
| Catálogo | Registra versiones, medios y dependencias. |
| Verificación | Comprueba integridad y restauración. |

RAID aporta redundancia frente a determinados fallos de disco según el nivel. Una copia de seguridad permite restaurar una versión anterior, por ejemplo, tras un borrado accidental.

### 3.3. Medios, herramientas y continuidad

| Medio | Característica |
| --- | --- |
| Disco | Acceso aleatorio; restauración rápida según sistema. |
| LTO (Linear Tape-Open) | Cinta magnética de acceso secuencial; archivo y backup. |
| Biblioteca de cintas | Automatiza carga y catalogación. |
| Almacenamiento de objetos | Escalable; retención e inmutabilidad según servicio. |

Veeam Backup & Replication, Bacula, Bareos, Commvault, Backup Exec y Data Protector son soluciones de backup. `rsync` sincroniza archivos; no equivale por sí mismo a una copia con historial. Procedimiento: inventario → selección → captura consistente → transferencia → verificación → registro y retención.

BCP (Business Continuity Plan): continuidad de actividades. DRP (Disaster Recovery Plan): recuperación tecnológica tras desastre.

| Emplazamiento | Preparación |
| --- | --- |
| Cold site | Infraestructura básica; requiere preparación. |
| Warm site | Recursos parcialmente preparados. |
| Hot site | Recursos operativos o listos para conmutación rápida. |

### 3.4. Backup y recuperación de bases de datos

PITR (Point-in-Time Recovery) recupera hasta un instante objetivo mediante copia base y registros necesarios: WAL en PostgreSQL, binary log en MySQL/MariaDB, redo archivado en Oracle y registro de transacciones en SQL Server.

| SGBD | Herramientas |
| --- | --- |
| PostgreSQL | `pg_dump`, `pg_dumpall`, `pg_restore`, `pg_basebackup`. |
| MySQL / MariaDB | `mysqldump`, `mariadb-dump`, MariaDB Backup. |
| Oracle | Data Pump y RMAN. |
| SQL Server | `BACKUP DATABASE`, `BACKUP LOG`, `RESTORE`. |
| MongoDB | `mongodump`, `mongorestore`. |

#### 3.4.1. PostgreSQL

| Utilidad | Función |
| --- | --- |
| `pg_dump` | Copia lógica de una base. |
| `pg_dumpall` | Todas las bases y objetos globales en script SQL. |
| `psql` | Restaura volcados SQL de texto. |
| `pg_restore` | Restaura formatos personalizado, tar o directorio. |
| `pg_basebackup` | Copia física de clúster en ejecución. |
| `pg_dump -Fc` | Exporta en formato personalizado. |
| `pg_dump -f` | Especifica archivo de salida. |
| `pg_restore --list` | Lista el catálogo del archivo de copia. |
| `pg_restore -d` | Restaura en la base indicada. |

Una copia lógica por sí sola no permite PITR mediante WAL.

#### 3.4.2. Oracle

| Elemento | Función |
| --- | --- |
| `expdp` / `impdp` | Exportación e importación lógica Data Pump. |
| `DIRECTORY` | Objeto que referencia directorio del servidor. |
| `DUMPFILE` / `LOGFILE` | Nombre del archivo de volcado / registro de operación. |
| `FULL`, `SCHEMAS`, `TABLES` | Alcance de exportación. |
| `FLASHBACK_SCN` / `FLASHBACK_TIME` | Exportación mediante Flashback Query referida a SCN o instante, respectivamente. |
| `COMPRESSION` | `NONE`, `METADATA_ONLY` (solo metadatos), `DATA_ONLY`, `ALL`; según licencia. |
| RMAN (Recovery Manager) | Copias físicas, restauración y recuperación. |
| `BACKUP DATABASE` / `BACKUP TABLESPACE` | Copia de base completa / de espacios de tablas mediante RMAN. |
| `RESTORE` / `RECOVER` | Recupera archivos / aplica registros. |
| ARCHIVELOG | Conserva redo archivado; facilita recuperación más allá de redo en línea. |
| NOARCHIVELOG | No archiva redo de forma ordinaria. |

#### 3.4.3. MySQL, MariaDB y SQL Server

`mysqldump --single-transaction` facilita exportación consistente de tablas InnoDB; no garantiza consistencia de motores no transaccionales. `--no-data` exporta estructuras; `--databases` selecciona bases y `--all-databases` todas las bases. `mysqldump -u` selecciona usuario y `-p` solicita contraseña si no se proporciona. El cliente `mysql` importa un volcado SQL. MariaDB Backup realiza copias físicas.

| SQL Server | Función |
| --- | --- |
| Modelo simple | Admite copias completas o diferenciales. Carece de copias del registro y de recuperación a un instante intermedio. |
| Modelo completo | Permite recuperar hasta un instante cubierto por una cadena de copias del registro disponible. |
| Bulk-logged | Si una copia del registro incluye cambios de registro mínimo, solo se puede aplicar esa copia entera. Un objetivo dentro del intervalo de esa copia queda fuera del alcance de la recuperación puntual. |
| COPY_ONLY | En una copia completa, conserva la base diferencial anterior. En una copia del registro, conserva la secuencia de copias ordinarias del registro. |
| NORECOVERY | Deja base sin abrir para aplicar más copias. |
| RECOVERY | Finaliza recuperación y abre base. |

## 4. Backup de sistemas físicos y virtuales

### 4.1. Copias de sistemas físicos

| Concepto | Función |
| --- | --- |
| Copia de archivos | Recuperación selectiva. |
| Copia de imagen | Copia de bloques o volúmenes; recuperación integral. |
| Bare-metal recovery | Restauración completa sobre hardware sin instalación previa funcional. |

### 4.2. Copias de máquinas virtuales

| Concepto | Función |
| --- | --- |
| Agente invitado | Copia desde el sistema operativo de una VM. |
| Backup de hipervisor | Copia de discos y metadatos mediante interfaces de virtualización. |
| CBT (Changed Block Tracking) | Identifica bloques modificados de discos virtuales. |
| Instant recovery | Arranque desde repositorio o mecanismo equivalente. |

Según la herramienta, una copia de la VM permite recuperar la máquina completa, un disco, archivos o aplicaciones concretas. Para restaurar la máquina completa se necesitan sus discos y su configuración. Una instantánea puede servir como punto de captura para generar después una copia independiente. Los discos excluidos o el almacenamiento externo pueden requerir copias separadas.

## 5. Virtualización de sistemas y virtualización de puestos de usuario

### 5.1. Hipervisores y técnicas

La <u>virtualización</u> permite presentar recursos físicos como recursos lógicos. Una **máquina virtual** (VM, Virtual Machine) recibe procesadores, memoria y dispositivos virtuales, y arranca su propio sistema operativo **invitado**. El **hipervisor** o VMM (Virtual Machine Monitor) gestiona su ejecución y el acceso al equipo **anfitrión**.

| Tipo | Característica | Ejemplos |
| --- | --- | --- |
| Tipo 1 (bare metal) | Sobre hardware; puede tener entorno de gestión. | ESXi, Hyper-V, Xen, KVM. |
| Tipo 2 (hosted) | Sobre SO anfitrión. | Oracle VirtualBox, VMware Workstation. |

![Hipervisor tipo 1 directamente sobre hardware y tipo 2 sobre un sistema operativo anfitrión.](../../recursos/imagenes/hipervisores-tipo-1-2.svg)

Por ejemplo, **VirtualBox** permite instalar y arrancar Debian en una máquina virtual desde un equipo que ya ejecuta Windows. Windows es el anfitrión, Debian es el invitado y VirtualBox es el hipervisor de tipo 2.

| Técnica | Función |
| --- | --- |
| Virtualización completa | Invitado sin modificaciones específicas. |
| Paravirtualización | Invitado coopera mediante interfaces adaptadas. |
| Asistencia hardware | Intel VT-x, AMD-V. |
| EPT / NPT | Asistencia a traducción de memoria de invitados. |
| IOMMU | Control DMA y asignación directa de dispositivos. |
| virtio | Controladores paravirtualizados KVM/QEMU. |
| Emulación | Reproduce otra arquitectura o dispositivo mediante software. |

KVM (Kernel-based Virtual Machine) integra virtualización en núcleo Linux; QEMU complementa emulación y dispositivos; libvirt administra virtualización. Hyper-V utiliza partición raíz de administración.

### 5.2. Recursos, formatos y redes

| Concepto | Función |
| --- | --- |
| vCPU | Procesador virtual. |
| Ballooning | Controlador invitado solicita o libera páginas según instrucciones del hipervisor. |
| Overcommit | Asignación virtual superior a recursos físicos. |
| NUMA | Acceso no uniforme a memoria. |
| Plantilla | Imagen base para nuevas VM. |
| Snapshot / clon | Estado puntual / copia utilizable. |

| Formato | Uso |
| --- | --- |
| VMDK | Discos VMware. |
| VHD / VHDX | Discos Hyper-V. |
| QCOW2 | Discos QEMU; asignación dinámica y snapshots internos. |
| RAW | Bloques sin formato de imagen complejo. |
| VDI | Formato de disco VirtualBox. |
| OVF (Open Virtualization Format) | Descriptor y archivos de appliance virtual. |
| OVA (Open Virtual Appliance) | Empaqueta OVF y archivos asociados en un archivo. |

| Red virtual | Función |
| --- | --- |
| Bridge | Puente a red externa. |
| NAT | Traducción de direcciones. |
| Host-only | Comunicación con anfitrión e invitados del segmento. |
| Interna | Comunicación entre invitados aislados. |
| VLAN | Segmentación lógica de red. |

### 5.3. Plataformas, clúster y migración

| Plataforma | Herramientas |
| --- | --- |
| VMware vSphere | ESXi: hipervisor; vCenter Server: gestión centralizada. |
| Microsoft Hyper-V | Hyper-V Manager, Failover Clustering y PowerShell. |
| KVM/QEMU | libvirt y `virsh`. |
| Proxmox VE | KVM, contenedores LXC, clúster y gestión web. |
| VirtualBox | Gestor gráfico y `VBoxManage`. |

| Comando | Función |
| --- | --- |
| `virsh list --all` | Enumera máquinas activas e inactivas de libvirt. |
| `virsh dominfo` | Consulta información de una máquina. |
| `Get-VM` | Enumera máquinas Hyper-V. |
| `Get-VMHardDiskDrive -VMName` | Consulta discos virtuales asociados a la VM indicada. |

| Operación | Función |
| --- | --- |
| Migración en frío | Traslado de VM detenida. |
| Migración en vivo | Traslado de VM en ejecución; vMotion (VMware), Live Migration (Hyper-V). |
| Migración de almacenamiento | Traslado de discos virtuales. |
| HA (High Availability) | Recupera o reinicia cargas tras fallo. |
| Balanceo | Distribuye cargas. |
| Fault tolerance | Ejecución redundante según plataforma. |

### 5.4. Máquinas virtuales, contenedores y orquestación

En la **virtualización a nivel de sistema operativo**, un **contenedor** ejecuta una aplicación y sus dependencias en un entorno aislado que comparte el núcleo del sistema que lo ejecuta. Una **imagen de contenedor** es el paquete a partir del cual se crean contenedores. Por ejemplo, una imagen de Nginx incluye el servidor web y los archivos que necesita para arrancar.

| Tecnología o concepto | Qué hace |
| --- | --- |
| **VirtualBox** | Crea y ejecuta máquinas virtuales con su propio sistema operativo invitado. |
| **Docker Engine** | Construye imágenes y ejecuta contenedores a partir de ellas. |
| **Docker Compose** | Define y ejecuta juntos varios servicios de una aplicación, como un servidor web y una base de datos. |
| **Podman** | Permite gestionar imágenes, contenedores y grupos de contenedores llamados pods. |
| **Kubernetes** (K8s) | Orquesta aplicaciones en un clúster: asigna Pods a nodos y mantiene el estado declarado, como el número de réplicas. |
| **Pod de Kubernetes** | Unidad mínima de despliegue. Agrupa uno o más contenedores que se ejecutan juntos en el mismo nodo, comparten la red del Pod y pueden compartir volúmenes. |
| **containerd** y **CRI-O** | Entornos de ejecución que arrancan los contenedores de los Pods en cada nodo. |

Una web se puede probar con **Docker** ejecutando un contenedor desde su imagen. Para desplegar tres copias en **Kubernetes**, un **Deployment** puede mantener tres Pods, cada uno con un contenedor de la web. Si desaparece un Pod, el controlador crea otro para recuperar el número deseado.

Los nodos pueden ser equipos físicos o máquinas virtuales. Un mismo nodo puede alojar varios Pods. Un clúster con **containerd** puede ejecutar imágenes construidas con Docker cuando son compatibles con la plataforma del nodo. La [administración de contenedores y la arquitectura de Kubernetes](tema-03.md) se desarrollan en el tema 3 del bloque IV.

### 5.5. Virtualización de puestos de usuario

| Modelo | Característica |
| --- | --- |
| VDI (Virtual Desktop Infrastructure) | Escritorios centralizados en VM. |
| VDI persistente | Conserva estado según política. |
| VDI no persistente | Recrea escritorio desde imagen base. |
| RDS (Remote Desktop Services) | Sesiones compartidas de SO servidor; también escritorios según arquitectura. |
| Aplicación publicada | Acceso remoto a aplicación sin escritorio completo. |
| DaaS (Desktop as a Service) | Escritorio gestionado como servicio. |

El connection broker selecciona y asigna escritorios o sesiones; el gateway facilita acceso externo controlado. FSLogix conserva perfiles en contenedores; los clientes ligeros delegan procesamiento al servidor. Boot storm y login storm son picos por arranques e inicios de sesión simultáneos.

| Protocolo | Plataforma |
| --- | --- |
| RDP (Remote Desktop Protocol) | Microsoft y compatibles. |
| ICA / HDX | Citrix. |
| Blast Extreme | Horizon. |
| PCoIP | Presentación remota en plataformas compatibles. |
| SPICE | Acceso gráfico a VM. |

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
