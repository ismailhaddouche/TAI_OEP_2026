# Anexo explicativo de tests · IV.2. Administración de bases de datos. Sistemas de almacenamiento y su virtualización. Políticas, sistemas y procedimientos de backup y su recuperación. Backup de sistemas físicos y virtuales. Virtualización de sistemas y virtualización de puestos de usuario.

[Cuestionario y solucionario](../bloque-04-tema-02.md)

## Pregunta 1 · A

OVA reúne en un solo archivo el descriptor OVF y sus ficheros asociados, como los discos virtuales. El paquete se puede transportar e importar como una unidad. [DMTF, especificación OVF](https://www.dmtf.org/sites/default/files/standards/documents/DSP0243_2.1.0.pdf#page=13) · [Bloque IV, tema 2, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#52-recursos-formatos-y-redes).

## Pregunta 2 · B

DAS significa Direct-Attached Storage. El equipo se conecta directamente al dispositivo de almacenamiento mediante una interfaz local o un enlace dedicado. [Bloque IV, tema 2, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#21-modalidades-de-almacenamiento).

## Pregunta 3 · C

MariaDB diseñó Aria como alternativa a MyISAM con mecanismos para recuperar la consistencia después de un fallo. Su objetivo se distingue del de un motor de transacciones SQL completo. [MariaDB, motor Aria](https://mariadb.com/docs/server/server-usage/storage-engines/aria/aria-storage-engine) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 4 · B

Un hot site es un emplazamiento alternativo equipado con sistemas listos para asumir el servicio. Requiere menos preparación técnica para la reanudación que un emplazamiento sin infraestructura operativa. [NIST SP 800-34 Rev. 1, planificación de contingencias](https://csrc.nist.gov/pubs/sp/800/34/r1/final) · [Bloque IV, tema 2, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#33-medios-herramientas-y-continuidad).

## Pregunta 5 · C

La deduplicación identifica fragmentos de contenido idéntico. Conserva una sola instancia de cada fragmento y mantiene referencias para reconstruir las copias que lo comparten. [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento) · [Bloque IV, tema 2, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#32-consistencia-protección-y-retención).

## Pregunta 6 · D

`ANALYZE` recoge estadísticas sobre el contenido de las tablas de PostgreSQL. El planificador las utiliza para estimar la selectividad y escoger planes de ejecución. [PostgreSQL 18, ANALYZE](https://www.postgresql.org/docs/18/sql-analyze.html) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql).

## Pregunta 7 · C

Always On Availability Groups administra réplicas de un conjunto de bases de datos de usuario. La conmutación de la réplica se puede gestionar a nivel del grupo de disponibilidad. [Microsoft Learn, grupos de disponibilidad](https://learn.microsoft.com/en-us/sql/database-engine/availability-groups/windows/overview-of-always-on-availability-groups-sql-server) · [Bloque IV, tema 2, § 1.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#15-sql-server-y-comparación-de-motores).

## Pregunta 8 · D

Con `STARTUP NOMOUNT` Oracle inicia la instancia, reserva memoria y activa procesos de fondo. En esa etapa todavía no se monta la base de datos. [Oracle 19c, inicio y parada](https://docs.oracle.com/en/database/oracle/oracle-database/19/admin/starting-up-and-shutting-down.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 9 · C

Una copia completa sintética se construye en el repositorio a partir de copias ya almacenadas. Su contenido representa una copia completa para restaurar sin tener que volver a leer todo el origen. [Veeam, copias completas sintéticas](https://helpcenter.veeam.com/docs/vbr/userguide/synthetic_full_backup.html) · [Bloque IV, tema 2, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#31-objetivos-y-tipos-de-copia) · [Bloque IV, tema 2, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#33-medios-herramientas-y-continuidad).

## Pregunta 10 · D

Bare-metal recovery restaura un sistema completo en hardware o almacenamiento sin un sistema operativo previamente funcional. Puede incluir la estructura de disco, el entorno de arranque y el sistema. [Microsoft Learn, recuperación bare-metal](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/wbadmin-start-sysrecovery) · [Bloque IV, tema 2, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#33-medios-herramientas-y-continuidad) · [Bloque IV, tema 2, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#41-copias-de-sistemas-físicos).

## Pregunta 11 · B

Un switchover es un intercambio planificado entre el sistema principal y su réplica. Se coordina mientras ambos están disponibles para intervenir con una interrupción controlada. [Oracle 19c, transiciones de rol en Data Guard](https://docs.oracle.com/en/database/oracle/oracle-database/19/sbydb/managing-oracle-data-guard-role-transitions.html) · [Bloque IV, tema 2, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#11-funciones-rendimiento-y-disponibilidad) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 12 · C

El tablespace contiene segmentos. Cada segmento se compone de extensiones y cada extensión agrupa bloques de datos. [Oracle 19c, estructuras lógicas de almacenamiento](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/logical-storage-structures.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 13 · D

`VACUUM FULL` reescribe la tabla en un archivo nuevo y más compacto y puede devolver espacio al sistema de archivos. Durante la operación necesita un bloqueo exclusivo de la tabla. [PostgreSQL 18, VACUUM](https://www.postgresql.org/docs/18/sql-vacuum.html) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql).

## Pregunta 14 · A

iSCSI transporta órdenes SCSI a través de TCP/IP. El host iniciador puede acceder a las unidades lógicas del destino como almacenamiento de bloques. [RFC 7143, iSCSI](https://www.rfc-editor.org/rfc/rfc7143) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 15 · B

El plan de recuperación ante desastres (DRP) organiza la recuperación de los sistemas tecnológicos. Establece prioridades, responsables y procedimientos para restablecerlos. [NIST SP 800-34 Rev. 1, planificación de contingencias](https://csrc.nist.gov/pubs/sp/800/34/r1/final) · [Bloque IV, tema 2, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#33-medios-herramientas-y-continuidad).

## Pregunta 16 · B

`SHOW PROCESSLIST` muestra hilos o sesiones de MySQL y datos como su estado y operación. La información visible depende de los privilegios de la cuenta que la consulta. [MySQL 8.4, SHOW PROCESSLIST](https://dev.mysql.com/doc/refman/8.4/en/show-processlist.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 17 · D

El tiering coloca datos en niveles de almacenamiento con diferentes costes y prestaciones. Los datos de acceso frecuente pueden mantenerse en el nivel rápido, mientras los menos consultados se sitúan en medios económicos. [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 18 · B

InnoDB es el motor predeterminado de MySQL 8.4. Admite transacciones y restricciones de clave foránea. [MySQL 8.4, introducción a InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-introduction.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 19 · A

En modo `ARCHIVELOG`, Oracle conserva copias archivadas de los registros redo que va completando. Con una copia de datos y los registros correspondientes se puede recuperar más allá de los redo que sigan en línea. [Oracle 19c, registros redo archivados](https://docs.oracle.com/en/database/oracle/oracle-database/19/admin/managing-archived-redo-log-files.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 20 · C

LTO es una familia de cintas magnéticas orientada a copias y archivo. Para alcanzar una posición de datos, la unidad desplaza el soporte de manera secuencial. [LTO Program, generaciones LTO](https://www.lto.org/technology/) · [Bloque IV, tema 2, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#21-modalidades-de-almacenamiento) · [Bloque IV, tema 2, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#33-medios-herramientas-y-continuidad).

## Pregunta 21 · A

VDI aloja escritorios de usuario en máquinas virtuales centralizadas. El dispositivo cliente presenta la sesión mientras su ejecución tiene lugar en el centro de datos. [Microsoft Azure, infraestructura VDI](https://azure.microsoft.com/en-us/resources/cloud-computing-dictionary/what-is-virtual-desktop-infrastructure-vdi) · [Bloque IV, tema 2, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#55-virtualización-de-puestos-de-usuario).

## Pregunta 22 · B

`pg_basebackup` toma una copia base física del clúster PostgreSQL en ejecución. Se puede combinar con WAL para restauración o usar como punto de partida de una réplica física. [PostgreSQL 18, pg_basebackup](https://www.postgresql.org/docs/18/app-pgbasebackup.html) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql) · [Bloque IV, tema 2, § 3.4.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#341-postgresql).

## Pregunta 23 · A

El ballooning emplea un controlador dentro del invitado para reservar páginas según la demanda del hipervisor. Este puede reutilizar la memoria física asociada y devolverla al invitado cuando disminuye esa demanda. [Red Hat, memoria y ballooning de máquinas virtuales](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/configuring_and_managing_virtualization/optimizing-virtual-machine-performance-in-rhel_configuring-and-managing-virtualization) · [Bloque IV, tema 2, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#52-recursos-formatos-y-redes).

## Pregunta 24 · D

vCenter Server concentra la gestión de hosts ESXi, clústeres y máquinas virtuales de vSphere. Ofrece un inventario y un punto común de administración. [VMware, vCenter Server](https://www.vmware.com/products/vcenter-server) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 25 · D

RTO es el objetivo de tiempo de recuperación. Fija el plazo objetivo para recuperar el servicio; no es una media de recuperación (MTTR) ni el máximo tolerable de interrupción (MTD/MTPD). [NIST SP 800-34 Rev. 1, planificación de contingencias](https://csrc.nist.gov/pubs/sp/800/34/r1/final) · [Bloque IV, tema 2, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#31-objetivos-y-tipos-de-copia).

## Pregunta 26 · C

Volume Shadow Copy Service coordina al solicitante de la copia, a los escritores que preparan sus aplicaciones y al proveedor que crea la instantánea del volumen. [Microsoft Learn, Volume Shadow Copy Service](https://learn.microsoft.com/en-us/windows-server/storage/file-server/volume-shadow-copy-service) · [Bloque IV, tema 2, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#32-consistencia-protección-y-retención) · [Bloque IV, tema 2, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#42-copias-de-máquinas-virtuales).

## Pregunta 27 · D

RADOS Gateway (RGW) presenta una interfaz de almacenamiento de objetos de Ceph. Entre sus API admite operaciones compatibles con Amazon S3. [Ceph, Object Gateway](https://docs.ceph.com/en/latest/radosgw/) · [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 28 · C

`virsh` es un cliente de terminal de libvirt. Permite consultar los dominios o máquinas virtuales visibles para la conexión de administración elegida. [libvirt, manual de virsh](https://libvirt.org/manpages/virsh.html) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 29 · B

La IOMMU traduce y delimita las direcciones de memoria accesibles mediante DMA desde el dispositivo. Así se puede aislar su acceso cuando se asigna a una máquina virtual. [Linux Kernel, VFIO e IOMMU](https://docs.kernel.org/driver-api/vfio.html) · [Bloque IV, tema 2, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#52-recursos-formatos-y-redes).

## Pregunta 30 · D

Ceph utiliza RADOS como almacén distribuido de objetos. Sobre esa base ofrece interfaces de bloques, archivos y objetos. [Ceph, arquitectura de almacenamiento](https://docs.ceph.com/en/latest/architecture/) · [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 31 · A

Changed Block Tracking (CBT) registra qué bloques de un disco virtual se modifican. Las herramientas de copia pueden consultar esos cambios para seleccionar los bloques de una copia incremental. [Broadcom, seguimiento de bloques modificados](https://knowledge.broadcom.com/external/article/320557/) · [Bloque IV, tema 2, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#42-copias-de-máquinas-virtuales).

## Pregunta 32 · A

Point-in-time recovery (PITR) restaura primero una copia base. Después reproduce los registros de cambios hasta el punto de recuperación elegido. [PostgreSQL 18, archivado continuo y PITR](https://www.postgresql.org/docs/18/continuous-archiving.html) · [Bloque IV, tema 2, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#31-objetivos-y-tipos-de-copia) · [Bloque IV, tema 2, § 3.4.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#341-postgresql).

## Pregunta 33 · D

En modo bridge, la interfaz virtual se une a un puente de red que conecta con la red externa. El invitado puede aparecer en esa red como un equipo con dirección propia. [Oracle, manual de VirtualBox](https://www.virtualbox.org/manual/) · [Bloque IV, tema 2, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#52-recursos-formatos-y-redes).

## Pregunta 34 · A

NAS ofrece a clientes de red almacenamiento a nivel de archivos. Protocolos como SMB o NFS les permiten abrir ficheros y recorrer directorios compartidos. [Bloque IV, tema 2, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#21-modalidades-de-almacenamiento).

## Pregunta 35 · D

Los procesos ARCn de Oracle copian el contenido de los grupos de redo en línea que deben archivarse. Generan los registros redo archivados que pueden usarse en recuperación. [Oracle 19c, arquitectura de procesos](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/process-architecture.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 36 · D

El multipathing presenta varias rutas de un host a una unidad de almacenamiento como un acceso coordinado. Puede mantener la conectividad al fallar una ruta y, según la política, distribuir operaciones entre las restantes. [Red Hat, Device Mapper Multipath](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/configuring_device_mapper_multipath/) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes) · [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 37 · A

DBWn, Database Writer, escribe en los archivos de datos bloques modificados que estaban en la caché de la instancia Oracle. [Oracle 19c, arquitectura de procesos](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/process-architecture.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 38 · B

SQL Server usa `model` como plantilla al crear nuevas bases de datos. Sus opciones y objetos de base se trasladan al nuevo entorno según las reglas del motor. [Microsoft Learn, base de datos model](https://learn.microsoft.com/en-us/sql/relational-databases/databases/model-database) · [Bloque IV, tema 2, § 1.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#15-sql-server-y-comparación-de-motores).

## Pregunta 39 · C

NVMe over Fabrics lleva el acceso NVMe a subsistemas remotos sobre una red de almacenamiento. Puede utilizar transportes como TCP, RDMA o Fibre Channel. [NVM Express, NVMe over Fabrics](https://nvmexpress.org/specifications/) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 40 · C

Con `COPY_ONLY`, la copia completa del martes sirve para restaurar el estado de ese día y deja la del domingo como base de la diferencial del miércoles. [Microsoft Learn, copias COPY_ONLY](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/copy-only-backups-sql-server) · [Bloque IV, tema 2, § 3.4.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#343-mysql-mariadb-y-sql-server).

## Pregunta 41 · A

La Program Global Area (PGA) es la región de memoria privada de un proceso de Oracle. Contiene datos de ejecución que pertenecen a ese proceso. [Oracle 19c, arquitectura de memoria](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/memory-architecture.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 42 · D

QCOW2 permite que un archivo de disco virtual crezca a medida que se escriben datos. También admite instantáneas internas que conservan estados del disco dentro del mismo archivo. [QEMU, formatos de imágenes de disco](https://www.qemu.org/docs/master/system/images.html) · [Bloque IV, tema 2, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#52-recursos-formatos-y-redes).

## Pregunta 43 · C

Intel VT-x proporciona extensiones del procesador para la ejecución de máquinas virtuales. La asistencia para traducir y aislar DMA corresponde a la virtualización de entrada y salida. [Intel, tecnología de virtualización](https://www.intel.com/content/www/us/en/virtualization/virtualization-technology/intel-virtualization-technology.html) · [Bloque IV, tema 2, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#51-hipervisores-y-técnicas) · [Bloque IV, tema 2, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#52-recursos-formatos-y-redes).

## Pregunta 44 · C

`NORECOVERY` deja la base de datos en estado de restauración y permite aplicar más copias después. La fase final de recuperación es la que la vuelve a abrir para su uso. [Microsoft Learn, argumentos de RESTORE](https://learn.microsoft.com/en-us/sql/t-sql/statements/restore-statements-arguments-transact-sql) · [Bloque IV, tema 2, § 3.4.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#343-mysql-mariadb-y-sql-server).

## Pregunta 45 · B

`myisamchk` comprueba y repara tablas MyISAM trabajando con sus ficheros. La operación debe coordinarse con el servidor para evitar accesos concurrentes a esas tablas. [MySQL 8.4, myisamchk](https://dev.mysql.com/doc/refman/8.4/en/myisamchk.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 46 · A

`pg_hba.conf` recoge las reglas de autenticación de PostgreSQL para conexiones entrantes. Las reglas distinguen aspectos como origen, base de datos, usuario y método de autenticación. [PostgreSQL 18, pg_hba.conf](https://www.postgresql.org/docs/18/auth-pg-hba-conf.html) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql).

## Pregunta 47 · B

`pg_dumpall` genera un script SQL con todas las bases de datos del clúster. Incluye objetos globales como roles y definiciones de espacios de tablas. [PostgreSQL 18, pg_dumpall](https://www.postgresql.org/docs/18/app-pg-dumpall.html) · [Bloque IV, tema 2, § 3.4.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#341-postgresql).

## Pregunta 48 · C

WAL exige que el registro correspondiente se haga persistente antes de escribir en disco una página de datos modificada. Así se pueden rehacer los cambios necesarios después de un fallo. [PostgreSQL 18, WAL](https://www.postgresql.org/docs/18/wal-intro.html) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql) · [Bloque IV, tema 2, § 3.4.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#341-postgresql).

## Pregunta 49 · B

Con `COMPRESSION=METADATA_ONLY`, Oracle Data Pump comprime los metadatos de la exportación. Los datos de las tablas quedan fuera de esa compresión. [Oracle 19c, Data Pump Export](https://docs.oracle.com/en/database/oracle/oracle-database/19/sutil/oracle-data-pump-export-utility.html) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 50 · B

La System Global Area (SGA) incluye estructuras que comparten los procesos de una instancia. Entre ellas están la caché de bloques de datos y el búfer redo. [Oracle 19c, arquitectura de memoria](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/memory-architecture.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 51 · B

`mysqldumpslow` agrupa y resume entradas del registro de consultas lentas de MySQL. Permite localizar patrones de sentencias recurrentes y analizar su coste. [MySQL 8.4, mysqldumpslow](https://dev.mysql.com/doc/refman/8.4/en/mysqldumpslow.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 52 · B

Storage Spaces agrupa unidades físicas en un pool. Sobre esa capacidad, Windows puede crear discos virtuales con distintos esquemas de distribución y resiliencia. [Microsoft Learn, Storage Spaces](https://learn.microsoft.com/en-us/windows-server/storage/storage-spaces/overview) · [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 53 · D

La copia del miércoles acumula todos los cambios desde la completa del domingo. Esa referencia fija a la última completa es la característica de una copia diferencial. [Bloque IV, tema 2, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#31-objetivos-y-tipos-de-copia).

## Pregunta 54 · B

`msdb` guarda información operativa de SQL Server. Incluye la configuración de trabajos y alertas de SQL Server Agent y el historial de ejecución de los trabajos. [Microsoft Learn, base de datos msdb](https://learn.microsoft.com/en-us/sql/relational-databases/databases/msdb-database) · [Bloque IV, tema 2, § 1.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#15-sql-server-y-comparación-de-motores).

## Pregunta 55 · A

El connection broker relaciona al usuario con el escritorio o la sesión que le corresponde. También puede reenviarlo a una sesión previa cuando se reconecta. [Microsoft Learn, funciones de Remote Desktop Services](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/rds-roles) · [Bloque IV, tema 2, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#55-virtualización-de-puestos-de-usuario).

## Pregunta 56 · D

`mysqladmin` es una utilidad administrativa de consola. Su operación `version` consulta información de versión y estado del servidor MySQL autorizado al que se conecta. [MySQL 8.4, mysqladmin](https://dev.mysql.com/doc/refman/8.4/en/mysqladmin.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 57 · D

Kernel-based Virtual Machine (KVM) aporta virtualización asistida por hardware al núcleo Linux. QEMU puede usarla para ejecutar el código del invitado y proporcionar los dispositivos virtuales. [Linux Kernel, documentación de KVM](https://docs.kernel.org/virt/kvm/index.html) · [Bloque IV, tema 2, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#51-hipervisores-y-técnicas) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 58 · D

Un destino iSCSI escucha habitualmente en el puerto TCP 3260. El iniciador establece la conexión con ese punto de acceso para comunicarse con el destino. [IANA, registro iSCSI de puertos](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=iscsi) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 59 · B

ESXi es el hipervisor de VMware que se instala directamente sobre el hardware del host. Esa ejecución sobre el equipo físico lo sitúa en el tipo 1. [Broadcom, documentación de VMware vSphere](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere.html) · [Bloque IV, tema 2, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#51-hipervisores-y-técnicas) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 60 · C

RADOS Block Device (RBD) proporciona dispositivos virtuales de bloques sobre Ceph. Se utiliza, entre otros casos, para alojar discos virtuales de máquinas. [Ceph, dispositivos de bloques RBD](https://docs.ceph.com/en/latest/rbd/) · [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 61 · C

`SELECT VERSION()` se ejecuta en el servidor al que está conectada la sesión y devuelve su versión. Por eso identifica la instancia que responde y no el binario cliente. [MySQL 8.4, función VERSION](https://dev.mysql.com/doc/refman/8.4/en/information-functions.html#function_version) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 62 · B

IQN significa iSCSI Qualified Name. Es un formato de nombre que identifica entidades iSCSI como iniciadores o destinos con independencia de sus direcciones de red. [RFC 7143, iSCSI](https://www.rfc-editor.org/rfc/rfc7143) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 63 · A

RPO es el objetivo de punto de recuperación. Expresa el intervalo de datos recientes que se admite perder, medido hacia atrás desde el incidente. MTTR y MTBF son medias observadas y RTO fija un tiempo objetivo de recuperación. [NIST SP 800-34 Rev. 1, planificación de contingencias](https://csrc.nist.gov/pubs/sp/800/34/r1/final) · [Bloque IV, tema 2, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#31-objetivos-y-tipos-de-copia).

## Pregunta 64 · A

vMotion traslada la ejecución de una máquina virtual entre hosts compatibles. Coordina el traspaso de su estado para que la máquina pueda seguir en funcionamiento durante el traslado. [VMware, vSphere vMotion](https://blogs.vmware.com/cloud-foundation/2019/07/09/the-vmotion-process-under-the-hood/) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 65 · A

LUN masking decide qué unidades lógicas puede ver cada iniciador. Es un control de presentación del almacenamiento que se configura en el destino o en la cabina. [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 66 · D

FCIP lleva tramas Fibre Channel por TCP/IP para unir redes Fibre Channel. FCoE utiliza Ethernet e iSCSI transporta comandos SCSI sobre TCP/IP. [IETF, RFC 3821](https://www.rfc-editor.org/rfc/rfc3821.html) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 67 · A

virtio define interfaces para dispositivos paravirtualizados, como discos y adaptadores de red. Un controlador en el invitado coopera con el hipervisor para prestar el servicio. [OASIS, especificación virtio 1.2](https://docs.oasis-open.org/virtio/virtio/v1.2/virtio-v1.2.html) · [Bloque IV, tema 2, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#51-hipervisores-y-técnicas) · [Bloque IV, tema 2, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#52-recursos-formatos-y-redes).

## Pregunta 68 · C

El cero de la regla 3-2-1-1-0 indica el objetivo de cero errores en las comprobaciones de recuperabilidad. Verificar las copias y realizar restauraciones de prueba permite detectar problemas antes de necesitarlas. [Veeam, estrategias de copia y recuperación](https://www.veeam.com/blog/data-backup-recovery.html) · [Bloque IV, tema 2, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#32-consistencia-protección-y-retención) · [Bloque IV, tema 2, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#42-copias-de-máquinas-virtuales).

## Pregunta 69 · D

Veeam Backup & Replication ofrece copia y recuperación de máquinas virtuales. También integra la protección de sistemas físicos mediante agentes gestionados. [Veeam, Backup & Replication](https://helpcenter.veeam.com/docs/vbr/userguide/overview.html) · [Bloque IV, tema 2, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#33-medios-herramientas-y-continuidad) · [Bloque IV, tema 2, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#41-copias-de-sistemas-físicos) · [Bloque IV, tema 2, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#42-copias-de-máquinas-virtuales).

## Pregunta 70 · A

En la paravirtualización, el invitado usa interfaces adaptadas para comunicarse con el hipervisor. Esta cooperación puede reducir la sobrecarga de algunas operaciones, como la E/S. [Bloque IV, tema 2, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#51-hipervisores-y-técnicas).

## Pregunta 71 · D

La tabla de sistema `mysql.user` contiene registros de cuentas MySQL. El par formado por el nombre de usuario y el host identifica la cuenta a la que corresponden. [MySQL 8.4, tablas de sistema para cuentas](https://dev.mysql.com/doc/refman/8.4/en/grant-tables.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 72 · C

`V$VERSION` es una vista dinámica de Oracle Database que informa de la versión del servidor. En Oracle 19c incluye los datos de identificación y versión en sus columnas de tipo banner. [Oracle 19c, V$VERSION](https://docs.oracle.com/en/database/oracle/oracle-database/19/refrn/V-VERSION.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 73 · A

Oracle VirtualBox funciona como una aplicación sobre un sistema anfitrión instalado. Se clasifica como hipervisor alojado o de tipo 2. [Oracle, manual de VirtualBox](https://www.virtualbox.org/manual/) · [Bloque IV, tema 2, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#51-hipervisores-y-técnicas) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 74 · A

`pg_ident.conf` permite definir mapeos entre identidades externas y roles de PostgreSQL. Esos mapeos se aplican cuando la regla de autenticación correspondiente los referencia. [PostgreSQL 18, mapas de nombres de usuario](https://www.postgresql.org/docs/18/auth-username-maps.html) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql).

## Pregunta 75 · A

SCSI `UNMAP` comunica al dispositivo que ciertos bloques lógicos ya no se necesitan. Un sistema con aprovisionamiento fino puede aprovechar esa información para recuperar espacio físico. [Microsoft Learn, emisión de UNMAP](https://learn.microsoft.com/en-us/windows-hardware/drivers/storage/thin-provisioning) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes) · [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 76 · D

LGWR escribe las entradas acumuladas en el redo log buffer en los registros redo en línea. Es el proceso de escritura de redo de la instancia Oracle. [Oracle 19c, arquitectura de procesos](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/process-architecture.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 77 · C

`FLASHBACK_SCN` indica el número de cambio del sistema que Data Pump utiliza como referencia temporal de Flashback Query. Fija el punto consistente del que se leen los datos exportados. [Oracle 19c, Data Pump Export](https://docs.oracle.com/en/database/oracle/oracle-database/19/sutil/oracle-data-pump-export-utility.html) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 78 · A

Una copia crash-consistent refleja los datos persistidos como después de un apagado brusco. Al arrancar desde ella, las aplicaciones pueden necesitar sus mecanismos de recuperación para restablecer la coherencia interna. [Veeam, copias crash-consistent](https://helpcenter.veeam.com/docs/vbr/userguide/crash_consistent_backup.html) · [Bloque IV, tema 2, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#32-consistencia-protección-y-retención) · [Bloque IV, tema 2, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#42-copias-de-máquinas-virtuales).

## Pregunta 79 · A

`multipath -ll` muestra los dispositivos multipath, sus grupos de rutas y el estado de cada camino. La salida permite comprobar qué rutas de acceso reconoce el host. [Red Hat, Device Mapper Multipath](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/configuring_device_mapper_multipath/) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 80 · D

El motor MyISAM de MySQL utiliza `.MYD` para el fichero de datos y `.MYI` para el de índices. [MySQL 8.4, archivos de tabla](https://dev.mysql.com/doc/refman/8.4/en/create-table-files.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 81 · B

`pg_isready` prueba el estado de conexión de un servidor PostgreSQL. Distingue mediante su resultado si acepta, rechaza temporalmente o no responde a las conexiones. [PostgreSQL 18, pg_isready](https://www.postgresql.org/docs/18/app-pg-isready.html) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql).

## Pregunta 82 · D

En VDI no persistente, el escritorio vuelve a una imagen base tras el uso según la política del servicio. Los perfiles o datos que se gestionen fuera del disco local pueden conservarse entre sesiones. [Bloque IV, tema 2, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#55-virtualización-de-puestos-de-usuario).

## Pregunta 83 · B

GFS significa abuelo, padre e hijo. La retención clasifica los puntos de recuperación en generaciones de distinta frecuencia, habitualmente mensual, semanal y diaria. [Veeam, retención GFS](https://helpcenter.veeam.com/docs/vbr/userguide/gfs_retention_policy.html) · [Bloque IV, tema 2, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#32-consistencia-protección-y-retención).

## Pregunta 84 · B

Fencing aísla a un nodo que ha perdido su pertenencia al clúster. Su finalidad es impedirle acceder a los recursos compartidos mientras otro nodo presta el servicio. [Red Hat, configuración de fencing en clústeres](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/configuring_and_managing_high_availability_clusters/assembly_configuring-fencing-configuring-and-managing-high-availability-clusters) · [Bloque IV, tema 2, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#11-funciones-rendimiento-y-disponibilidad) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 85 · D

NDB es el motor de almacenamiento distribuido de MySQL NDB Cluster. Los nodos de datos almacenan y coordinan las partes de las tablas que emplean ese motor. [MySQL 8.4, NDB Cluster](https://dev.mysql.com/doc/refman/8.4/en/mysql-cluster.html) · [Bloque IV, tema 2, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#13-mysql-y-mariadb).

## Pregunta 86 · B

Thin provisioning presenta a un volumen una capacidad lógica y asigna espacio físico a medida que se escriben datos. Su funcionamiento exige vigilar la capacidad real disponible en el pool. [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento).

## Pregunta 87 · B

Citrix utiliza ICA para la comunicación de la sesión remota. HDX agrupa tecnologías de Citrix que optimizan aspectos de la presentación y la experiencia del usuario. [Citrix, tecnología HDX](https://docs.citrix.com/us/en/citrix-virtual-apps-desktops/2511/technical-overview/hdx.html) · [Bloque IV, tema 2, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#55-virtualización-de-puestos-de-usuario).

## Pregunta 88 · B

`--single-transaction` hace que `mysqldump` utilice una instantánea transaccional para las tablas que la admiten, como InnoDB. La consistencia de las tablas no transaccionales queda fuera de esa garantía. [MySQL 8.4, mysqldump](https://dev.mysql.com/doc/refman/8.4/en/mysqldump.html) · [Bloque IV, tema 2, § 3.4.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#343-mysql-mariadb-y-sql-server).

## Pregunta 89 · B

Un air gap separa una copia del acceso ordinario de los sistemas protegidos. Esa separación reduce la posibilidad de que un incidente que alcance la producción afecte también a la copia. [CISA, guía de protección frente a ransomware](https://www.cisa.gov/stopransomware/ransomware-guide) · [Bloque IV, tema 2, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#32-consistencia-protección-y-retención).

## Pregunta 90 · D

World Wide Port Name (WWPN) identifica un puerto en una red Fibre Channel. El nombre del puerto se distingue de la identificación de la unidad lógica a la que da acceso. [SNIA, diccionario de almacenamiento](https://www.snia.org/education/online-dictionary) · [Bloque IV, tema 2, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#22-protocolos-y-componentes).

## Pregunta 91 · D

Proxmox VE integra máquinas virtuales KVM y contenedores LXC. Su interfaz web permite gestionar nodos, recursos y huéspedes desde la misma plataforma. [Proxmox VE, documentación](https://pve.proxmox.com/pve-docs/) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración) · [Bloque IV, tema 2, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#54-máquinas-virtuales-contenedores-y-orquestación).

## Pregunta 92 · D

`expdp` es el cliente de línea de comandos de Oracle Data Pump Export. Genera exportaciones lógicas de datos y metadatos según el alcance elegido. [Oracle 19c, Data Pump Export](https://docs.oracle.com/en/database/oracle/oracle-database/19/sutil/oracle-data-pump-export-utility.html) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 93 · A

Oracle Real Application Clusters (RAC) coordina varias instancias que acceden a una base de datos compartida. Cada instancia tiene sus propios procesos y memoria sobre los datos comunes. [Oracle 19c, introducción a RAC](https://docs.oracle.com/en/database/oracle/oracle-database/19/racad/introduction-to-oracle-rac.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database).

## Pregunta 94 · A

En SQL Server, `.ldf` es la extensión habitual de un fichero de registro de transacciones. El registro conserva la información necesaria para operaciones de recuperación. [Microsoft Learn, archivos de base de datos](https://learn.microsoft.com/en-us/sql/relational-databases/databases/database-files-and-filegroups) · [Bloque IV, tema 2, § 1.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#15-sql-server-y-comparación-de-motores).

## Pregunta 95 · C

FSLogix puede guardar el perfil de usuario en un contenedor VHD o VHDX alojado en almacenamiento compatible. El contenedor se vincula a la sesión para conservar el estado del perfil. [Microsoft Learn, contenedores de perfil con FSLogix](https://learn.microsoft.com/en-us/fslogix/concepts-profile-container) · [Bloque IV, tema 2, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#55-virtualización-de-puestos-de-usuario).

## Pregunta 96 · D

En `BULK_LOGGED`, basta con que una copia del registro contenga cambios de registro mínimo para que no se pueda detener la restauración dentro de esa copia. Puede recuperarse hasta su final aplicándola completa. [Microsoft Learn, restauración y recuperación en SQL Server](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/restore-and-recovery-overview-sql-server) · [Bloque IV, tema 2, § 3.4.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#343-mysql-mariadb-y-sql-server).

## Pregunta 97 · B

`pg_stat_activity` presenta información sobre los procesos del servidor PostgreSQL, incluidas las conexiones y su actividad. La visibilidad de determinados detalles depende de los permisos de consulta. [PostgreSQL 18, estadísticas de actividad](https://www.postgresql.org/docs/18/monitoring-stats.html#MONITORING-PG-STAT-ACTIVITY-VIEW) · [Bloque IV, tema 2, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#14-postgresql).

## Pregunta 98 · A

Una infraestructura hiperconvergente (HCI) combina cómputo y almacenamiento definido por software en los nodos de un clúster. La capacidad local de esos nodos puede gestionarse como almacenamiento compartido. SDS identifica la capa de gestión y vSAN es un producto, no el nombre de la arquitectura. [Bloque IV, tema 2, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#23-virtualización-y-optimización-del-almacenamiento) · [Bloque IV, tema 2, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#53-plataformas-clúster-y-migración).

## Pregunta 99 · B

Recovery Manager (RMAN) es la herramienta de Oracle para administrar copias físicas y realizar restauración y recuperación de bases de datos. Mantiene información sobre las copias que puede utilizar. [Oracle 19c, copias y recuperación con RMAN](https://docs.oracle.com/en/database/oracle/oracle-database/19/bradv/) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 100 · D

Data Guard mantiene bases standby a partir de los cambios redo de la base principal. Permite una conmutación planificada o por fallo según la configuración y el estado de las réplicas. [Oracle 19c, conceptos de Data Guard](https://docs.oracle.com/en/database/oracle/oracle-database/19/sbydb/introduction-to-oracle-data-guard-concepts.html) · [Bloque IV, tema 2, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#12-oracle-database) · [Bloque IV, tema 2, § 3.4.2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#342-oracle).

## Pregunta 101 · B

Thin provisioning asigna capacidad física bajo demanda en lugar de reservarla por adelantado. [Bloque IV, tema 2, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#2-sistemas-de-almacenamiento-y-su-virtualización) · [INAP · 2021-11-06 · pregunta 60](../../examenes/tai-l-2021.json).

## Pregunta 102 · B

La virtualización puede consolidar máquinas virtuales y reducir la necesidad de hardware dedicado; no exige por definición incrementar la inversión. [Bloque IV, tema 2, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#5-virtualización-de-sistemas-y-virtualización-de-puestos-de-usuario) · [INAP · 2023-09-17 · pregunta 63](../../examenes/tai-l-2023.json).

## Pregunta 103 · B

La copia diferencial contiene los cambios acumulados desde la última completa; la incremental, desde la última copia aplicable. [Bloque IV, tema 2, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#3-políticas-sistemas-y-procedimientos-de-backup-y-su-recuperación) · [INAP · 2023-09-17 · pregunta 64](../../examenes/tai-l-2023.json).

## Pregunta 104 · A

La regla 3-2-1 requiere tres copias (incluida la original), dos medios y una copia fuera de la ubicación principal. [Bloque IV, tema 2, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#3-políticas-sistemas-y-procedimientos-de-backup-y-su-recuperación) · [INAP · 2024-12-14 · pregunta 60](../../examenes/tai-l-2024-a.json).

## Pregunta 105 · C

NAS comparte archivos mediante protocolos como NFS o SMB; SAN proporciona almacenamiento a nivel de bloques. [Bloque IV, tema 2, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#2-sistemas-de-almacenamiento-y-su-virtualización) · [INAP · 2024-12-14 · pregunta 61](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · C

Una estrategia de copias admite distintos soportes y ubicaciones para reducir fallos correlacionados. [Bloque IV, tema 2, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#3-políticas-sistemas-y-procedimientos-de-backup-y-su-recuperación) · [INAP · 2024-12-14 · pregunta 62](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · D

Un snapshot captura el estado en un instante, a menudo dependiente del almacenamiento base; una copia independiente tiene finalidad de recuperación. [Bloque IV, tema 2, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#3-políticas-sistemas-y-procedimientos-de-backup-y-su-recuperación) · [INAP · 2026-05-23 · pregunta 63](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · A

El hipervisor nativo ejecuta máquinas virtuales sobre el hardware sin sistema operativo anfitrión convencional. [Bloque IV, tema 2, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#5-virtualización-de-sistemas-y-virtualización-de-puestos-de-usuario) · [INAP · 2026-07-24 · pregunta 59](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 109 · A

NAS presta almacenamiento compartido a nivel de ficheros a través de la red, frente a SAN a nivel de bloques. [Bloque IV, tema 2, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#2-sistemas-de-almacenamiento-y-su-virtualización) · [INAP · 2026-07-24 · pregunta 60](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 110 · C

VMware ESXi es un hipervisor de tipo 1 o bare-metal. [Bloque IV, tema 2, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#5-virtualización-de-sistemas-y-virtualización-de-puestos-de-usuario) · [INAP · 2026-07-24 · pregunta 61](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 111 · A

VDI centraliza escritorios virtuales en infraestructura remota y los presenta al usuario mediante acceso remoto. [Bloque IV, tema 2, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#5-virtualización-de-sistemas-y-virtualización-de-puestos-de-usuario) · [INAP · 2026-07-24 · pregunta 62](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 112 · B

En el catálogo de recuperación Oracle 11g, LIST SCRIPT NAMES lista scripts almacenados locales y globales disponibles. [Bloque IV, tema 2, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-02.md#34-backup-y-recuperación-de-bases-de-datos) · [Fuente oficial](https://docs.oracle.com/cd/E25178_01/backup.1111/e10642/rcmcatdb.htm) · [INAP · 2026-07-24 · pregunta 63](../../examenes/tai-l-2026-extraordinario.json).
