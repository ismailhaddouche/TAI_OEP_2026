# Test IV.2. Administración de bases de datos. Sistemas de almacenamiento y su virtualización. Políticas, sistemas y procedimientos de backup y su recuperación. Backup de sistemas físicos y virtuales. Virtualización de sistemas y virtualización de puestos de usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Al exportar una máquina virtual, el descriptor OVF y sus archivos asociados se quieren distribuir en un único fichero. El formato habitual es:

- a) VMDK
- b) VHDX
- c) OVA
- d) VDI

**2.** ¿Qué modalidad de almacenamiento conecta dispositivos directamente a un equipo sin requerir una red de almacenamiento?

- a) SDS exclusivamente
- b) DAS
- c) SAN
- d) NAS

**3.** ¿Qué motor de almacenamiento de MariaDB incorpora mecanismos de recuperación y se diseñó como alternativa a MyISAM?

- a) NDB
- b) CSV
- c) Aria
- d) MEMORY

**4.** El plan de continuidad prevé un emplazamiento alternativo plenamente equipado, con sistemas ya operativos y listo para reanudar el servicio con una preparación mínima. Indique la modalidad descrita:

- a) Hot site.
- b) Cold site.
- c) Dark site.
- d) Warm site.

**5.** Dos copias contienen fragmentos idénticos. En vez de volver a guardar cada fragmento, se conserva una sola instancia y se referencia desde ambas copias. Este tratamiento se denomina:

- a) Deduplicación
- b) Compresión necesariamente sin coincidencias
- c) Multipathing
- d) Cifrado

**6.** Tras cargar una gran cantidad de filas en PostgreSQL, se quieren actualizar las estadísticas que consulta el planificador. La instrucción correspondiente es:

- a) ANALYZE
- b) CLUSTER
- c) REINDEX
- d) CHECKPOINT

**7.** Entre las tecnologías de SQL Server, señale la orientada a mantener réplicas de un grupo de bases de datos para alta disponibilidad:

- a) Query Store
- b) Failover Cluster Instances exclusivamente
- c) Database Mail
- d) Always On Availability Groups

**8.** En Oracle se quiere iniciar solo la instancia, sin montar la base de datos. Para `STARTUP` corresponde la modalidad:

- a) OPEN
- b) NOMOUNT
- c) MOUNT
- d) RESTRICT

**9.** El repositorio reúne copias existentes y construye una nueva copia completa sin releer todo el origen. Esta operación genera una copia:

- a) Diferencial.
- b) Incremental exclusivamente.
- c) En frío necesariamente.
- d) Completa sintética.

**10.** ¿Qué término designa la restauración de un sistema completo sobre hardware sin una instalación previa funcional?

- a) Bare-metal recovery.
- b) Live migration.
- c) File-level recovery.
- d) Thin provisioning.

**11.** ¿Qué término identifica la conmutación planificada entre nodos de una arquitectura de alta disponibilidad?

- a) Failover no planificado.
- b) Switchover.
- c) Split-brain.
- d) Failback exclusivamente.

**12.** ¿Cuál es el orden jerárquico lógico del almacenamiento Oracle de mayor a menor nivel?

- a) Segmento, tablespace, bloque y extensión.
- b) Tablespace, extensión, segmento y bloque.
- c) Bloque, extensión, tablespace y segmento.
- d) Tablespace, segmento, extensión y bloque.

**13.** El objetivo en PostgreSQL es reescribir una tabla para reducir su tamaño físico, aun a costa de un bloqueo más restrictivo. ¿Cuál es la variante adecuada?

- a) `VACUUM FREEZE`
- b) `VACUUM ANALYZE ordinario`
- c) `VACUUM FULL`
- d) `VACUUM VERBOSE ordinario`

**14.** ¿Qué protocolo transporta comandos SCSI sobre TCP/IP?

- a) NFS
- b) FCoE
- c) iSCSI
- d) SAS

**15.** ¿Qué plan contempla el restablecimiento tecnológico de sistemas tras un desastre?

- a) SLA
- b) CMDB
- c) DRP
- d) BCP como plan general de continuidad exclusivamente

**16.** Durante un diagnóstico en MySQL se necesitan las sesiones o los hilos en ejecución, con el alcance que permitan los privilegios de la cuenta. Señale la instrucción:

- a) `SHOW GRANTS`
- b) `SHOW TABLE STATUS`
- c) `SHOW PROCESSLIST`
- d) `SHOW ENGINES`

**17.** Una política de almacenamiento sitúa los datos de acceso frecuente en medios de mayor rendimiento y los menos usados en dispositivos más económicos. ¿Cómo se denomina esa técnica?

- a) Tiering
- b) Multipathing
- c) Zoning
- d) Fencing

**18.** ¿Qué motor de almacenamiento es el predeterminado en MySQL 8.4 y admite transacciones y claves foráneas?

- a) CSV
- b) InnoDB
- c) MEMORY
- d) MyISAM

**19.** En Oracle se quiere conservar redo archivado para recuperar más allá de lo que permitan los registros redo en línea. El modo requerido es:

- a) ARCHIVELOG
- b) NOARCHIVELOG
- c) NOMOUNT
- d) READ ONLY

**20.** ¿Qué tecnología de cinta magnética utiliza acceso secuencial y se emplea habitualmente para copias y archivo?

- a) LTO
- b) SATA SSD
- c) NVMe
- d) UFS

**21.** ¿Qué modelo proporciona escritorios centralizados mediante máquinas virtuales de usuario?

- a) PaaS exclusivamente
- b) VDI
- c) DAS
- d) NAS

**22.** Un equipo necesita obtener de PostgreSQL una copia física de un clúster en ejecución, no una exportación lógica. Debe utilizar:

- a) `pg_dumpall`
- b) `pg_basebackup`
- c) `pg_restore`
- d) `pg_dump`

**23.** ¿Qué mecanismo permite recuperar memoria del invitado mediante un controlador que solicita o libera páginas según instrucciones del hipervisor?

- a) Deduplicación de disco.
- b) Ballooning.
- c) Switchover.
- d) Zoning.

**24.** ¿Qué producto proporciona administración centralizada de hosts ESXi y máquinas virtuales en VMware vSphere?

- a) VMware Tools
- b) vMotion
- c) VMware Workstation
- d) vCenter Server

**25.** El plan de recuperación establece el plazo para volver a poner un servicio en funcionamiento tras una interrupción. ¿Con qué objetivo se identifica ese plazo?

- a) MTBF
- b) RPO
- c) IOPS
- d) RTO

**26.** Para crear una instantánea del volumen en Windows se coordinan el solicitante, los escritores de aplicaciones y el proveedor. El servicio que lleva a cabo la coordinación es:

- a) WSUS
- b) WDS
- c) VSS
- d) DFS

**27.** ¿Qué interfaz Ceph ofrece acceso a objetos mediante APIs compatibles con S3?

- a) RGW
- b) RBD
- c) CRUSH
- d) CephFS

**28.** ¿Qué herramienta de línea de comandos permite administrar máquinas virtuales mediante libvirt?

- a) `esxcli`
- b) `Get-VM exclusivamente`
- c) `virsh`
- d) `VBoxManage`

**29.** Se asigna directamente una tarjeta física a una máquina virtual y se necesita controlar los accesos DMA que genera. Entre los mecanismos propuestos, el pertinente es:

- a) NUMA
- b) IOMMU
- c) TPM
- d) MMU exclusivamente para CPU

**30.** ¿Qué sistema de almacenamiento distribuido tiene como base un almacén de objetos denominado RADOS?

- a) ZFS exclusivamente
- b) Ceph
- c) LVM
- d) NTFS

**31.** ¿Qué tecnología identifica bloques modificados de discos virtuales para facilitar copias incrementales eficientes?

- a) CBT
- b) NUMA
- c) VLAN
- d) IOMMU

**32.** A partir de una copia base y los registros correspondientes se quiere recuperar la base de datos hasta un instante concreto. El procedimiento se denomina:

- a) CBT
- b) RAC
- c) PITR
- d) VSS

**33.** ¿Qué modalidad de red virtual conecta al invitado a una red externa mediante un puente?

- a) NAT exclusivamente
- b) Host-only
- c) Red interna aislada
- d) Bridge

**34.** ¿Qué modalidad de almacenamiento ofrece acceso a archivos a través de una red?

- a) SAN como acceso a bloques
- b) DAS
- c) HBA
- d) NAS

**35.** ¿Qué proceso de Oracle archiva los registros redo cuando está configurado el archivado?

- a) LGWR
- b) ARCn
- c) RECO
- d) DBWn

**36.** Se desea disponer de varias rutas de un host al almacenamiento para mantener el acceso si falla una de ellas y, si procede, repartir la carga. Seleccione el mecanismo:

- a) Compression
- b) Multipathing
- c) Tiering
- d) Snapshot

**37.** ¿Qué proceso de Oracle escribe los bloques modificados de la caché en archivos de datos?

- a) DBWn
- b) ARCn
- c) CKPT
- d) LGWR

**38.** ¿Qué base de datos de sistema de SQL Server sirve como plantilla para crear nuevas bases?

- a) model
- b) master
- c) msdb
- d) tempdb

**39.** ¿Qué tecnología proporciona acceso remoto a dispositivos o subsistemas NVMe a través de una red de almacenamiento?

- a) SMB
- b) NVMe-oF
- c) SATA
- d) NFS

**40.** En SQL Server se necesita una copia completa que no altere la base de las copias diferenciales ordinarias. Indique la opción que lo permite:

- a) CHECKSUM
- b) COPY_ONLY
- c) NORECOVERY
- d) DIFFERENTIAL

**41.** ¿Qué área de memoria privada está asociada a un proceso Oracle?

- a) SGA
- b) Redo Log Buffer
- c) Shared Pool
- d) PGA

**42.** ¿Qué formato de disco virtual de QEMU admite asignación dinámica y snapshots internos?

- a) OVA
- b) OVF
- c) QCOW2
- d) RAW

**43.** ¿Qué extensión Intel facilita la virtualización asistida por hardware de CPU?

- a) AES-NI
- b) VT-d exclusivamente
- c) AVX
- d) VT-x

**44.** En SQL Server aún quedan copias por aplicar a una base que se está restaurando. Para mantenerla sin abrir entre restauraciones, la opción de `RESTORE` es:

- a) REPLACE
- b) CHECKSUM
- c) RECOVERY
- d) NORECOVERY

**45.** ¿Qué utilidad se orienta a la comprobación y reparación de tablas MyISAM?

- a) `myisamchk`
- b) `mysqlimport`
- c) `mysqlshow`
- d) `mysqladmin`

**46.** ¿Qué archivo PostgreSQL define reglas de autenticación de conexiones de clientes?

- a) `pg_ident.conf`
- b) `pg_hba.conf`
- c) postgresql.auto.conf exclusivamente
- d) `pg_service.conf`

**47.** Para exportar todas las bases de un clúster PostgreSQL y sus objetos globales en un único script SQL se emplea:

- a) `pg_restore`
- b) `pg_basebackup`
- c) `pg_dump exclusivamente`
- d) `pg_dumpall`

**48.** ¿Qué propiedad de WAL exige registrar los cambios necesarios antes de escribir las páginas de datos correspondientes?

- a) Replicación síncrona necesariamente.
- b) Confirmación en dos fases necesariamente.
- c) Escritura directa sin registro.
- d) Escritura anticipada del registro.

**49.** ¿Qué valor de COMPRESSION en Oracle Data Pump Export limita la compresión a los metadatos?

- a) ALL
- b) NONE
- c) DATA_ONLY
- d) METADATA_ONLY

**50.** ¿Qué área de memoria de Oracle comparte estructuras entre los procesos de una instancia?

- a) UGA exclusivamente
- b) PGA
- c) TEMP
- d) SGA

**51.** ¿Qué utilidad resume las entradas del registro de consultas lentas de MySQL?

- a) `mysqlimport`
- b) `mysqldumpslow`
- c) `mysqlshow`
- d) `mysqlcheck`

**52.** ¿Qué tecnología Windows permite agrupar unidades físicas y crear discos virtuales sobre ellas?

- a) EFS
- b) Storage Spaces
- c) BitLocker
- d) DFS Namespace

**53.** El domingo se hace una copia completa y el miércoles se guardan todos los cambios desde la copia del domingo, con independencia de las copias intermedias. La copia del miércoles es:

- a) Completa.
- b) Diferencial.
- c) Incremental tradicional.
- d) Completa sintética.

**54.** ¿Qué base de datos de sistema de SQL Server almacena, entre otros elementos, el historial de trabajos de SQL Server Agent?

- a) msdb
- b) model
- c) tempdb
- d) master

**55.** En una infraestructura VDI se necesita un componente que determine qué escritorio o sesión recibe cada usuario. Seleccione el componente:

- a) Switch físico.
- b) Servidor DNS exclusivamente.
- c) Connection broker.
- d) Hipervisor exclusivamente.

**56.** ¿Qué utilidad MySQL de consola realiza operaciones administrativas y permite consultar información mediante la orden version?

- a) `mysqladmin`
- b) `mysqldumpslow`
- c) `mysqlimport`
- d) `myisamchk`

**57.** ¿Qué tecnología incorpora funciones de virtualización al núcleo Linux y suele utilizarse con QEMU?

- a) SELinux
- b) LVM
- c) GRUB
- d) KVM

**58.** ¿Qué puerto TCP utiliza habitualmente un destino iSCSI para conexiones de iniciadores?

- a) 2049
- b) 9418
- c) 3260
- d) 445

**59.** ¿Qué producto VMware se clasifica como hipervisor de tipo 1?

- a) Player
- b) Workstation
- c) ESXi
- d) Fusion

**60.** ¿Qué interfaz Ceph ofrece dispositivos de almacenamiento de bloques?

- a) CephFS
- b) RBD
- c) MDS
- d) RGW

**61.** Al diagnosticar una instalación MySQL interesa conocer la versión del servidor al que ya está conectado el cliente, no la versión del propio ejecutable cliente. La consulta adecuada es:

- a) `SELECT VERSION()`
- b) `SHOW DATABASES`
- c) `mysql --version`
- d) `SHOW ENGINES`

**62.** ¿Qué formato de nombre identifica entidades iSCSI mediante una denominación cualificada?

- a) VLAN ID
- b) GUID de partición
- c) IQN
- d) WWPN

**63.** El plan fija cuánto historial de datos, expresado en tiempo, se admite perder tras un incidente. El indicador asociado a ese límite es:

- a) MTTR
- b) MTBF
- c) RPO
- d) RTO

**64.** Se necesita trasladar una máquina virtual en ejecución entre dos hosts compatibles de VMware, sin limitar el traslado a su almacenamiento. Señale la tecnología:

- a) Fault Tolerance exclusivamente
- b) vSphere HA exclusivamente
- c) vMotion
- d) Storage vMotion exclusivamente

**65.** Un destino SCSI ofrece varias unidades lógicas, pero cada iniciador solo debe ver las que tiene autorizadas. Indique el mecanismo de presentación selectiva:

- a) Deduplicación
- b) Zoning exclusivamente
- c) Thin provisioning
- d) LUN masking

**66.** ¿Qué tecnología encapsula tramas Fibre Channel sobre Ethernet?

- a) SMB
- b) iSCSI
- c) FCoE
- d) NFS

**67.** ¿Qué familia de controladores paravirtualizados se utiliza habitualmente en máquinas KVM/QEMU?

- a) VGA exclusivamente
- b) IDE exclusivamente
- c) virtio
- d) AHCI exclusivamente

**68.** La estrategia de copias 3-2-1-1-0 termina con un cero. Señale el requisito operativo al que se refiere esa cifra:

- a) Objetivo de cero errores tras la verificación de las copias.
- b) Cero copias externas.
- c) Cero tiempo de recuperación garantizado.
- d) Cero soportes físicos.

**69.** ¿Qué solución de software está orientada a copia y recuperación de sistemas físicos y máquinas virtuales?

- a) SonarQube.
- b) Wireshark.
- c) Apache JMeter.
- d) Veeam Backup & Replication.

**70.** ¿Qué técnica de virtualización utiliza interfaces adaptadas mediante las cuales el invitado coopera con el hipervisor?

- a) Virtualización de almacenamiento.
- b) Emulación completa exclusivamente.
- c) Paravirtualización.
- d) Contenedorización necesariamente.

**71.** ¿Qué tabla del esquema mysql contiene información de cuentas, identificadas por usuario y host?

- a) `mysql.columns_priv`
- b) `mysql.user`
- c) `mysql.db`
- d) `mysql.tables_priv`

**72.** ¿Qué vista dinámica de Oracle Database 19c proporciona información sobre la versión del servidor?

- a) `V$DATAFILE`
- b) `V$VERSION`
- c) `V$LOG`
- d) `V$SESSION`

**73.** Una persona necesita ejecutar máquinas virtuales sobre un sistema anfitrión ya instalado. Entre los productos propuestos, ¿cuál se clasifica como hipervisor alojado de tipo 2?

- a) Xen.
- b) Oracle VirtualBox.
- c) VMware ESXi.
- d) Microsoft Hyper-V.

**74.** ¿Qué archivo PostgreSQL permite establecer correspondencias entre nombres de usuario externos y roles de base de datos?

- a) `pg_ident.conf`
- b) `postgresql.conf`
- c) `pgpass.conf`
- d) `pg_hba.conf`

**75.** ¿Qué comando SCSI comunica al almacenamiento que ciertos bloques lógicos ya no son necesarios?

- a) UNMAP
- b) INQUIRY
- c) TEST UNIT READY
- d) READ CAPACITY

**76.** ¿Qué proceso de Oracle escribe el contenido del redo log buffer en los registros redo en línea?

- a) DBWn
- b) SMON
- c) LGWR
- d) PMON

**77.** ¿Qué parámetro de Oracle Data Pump Export permite especificar un número de cambio del sistema para una exportación basada en Flashback Query?

- a) FLASHBACK_SCN
- b) PARALLEL
- c) FLASHBACK_TIME
- d) COMPRESSION

**78.** La copia refleja un estado equivalente al que quedaría tras un apagado brusco, sin afirmar que se hayan coordinado las aplicaciones. ¿Cómo se califica?

- a) Bare-metal necesariamente.
- b) Copia lógica necesariamente.
- c) Crash-consistent.
- d) Application-consistent necesariamente.

**79.** ¿Qué comando de Linux permite consultar la topología y el estado de los caminos gestionados por Device Mapper Multipath?

- a) `multipath -ll`
- b) lsusb
- c) vgcreate
- d) mdadm --create

**80.** ¿Qué motor de MySQL emplea tradicionalmente archivos MYD y MYI para datos e índices?

- a) MyISAM
- b) InnoDB
- c) NDB
- d) MEMORY

**81.** ¿Qué herramienta PostgreSQL comprueba el estado de aceptación de conexiones del servidor?

- a) `pg_isready`
- b) `vacuumdb`
- c) `pg_ctl exclusivamente`
- d) `reindexdb`

**82.** Al cerrar sesión en el escritorio virtual se descartan los cambios locales no cubiertos por la política de persistencia y el entorno se recrea a partir de una imagen base. La modalidad descrita es:

- a) VDI persistente.
- b) Estación de trabajo autónoma.
- c) VDI no persistente.
- d) Escritorio físico local.

**83.** ¿Qué esquema de retención organiza copias en generaciones conocidas como abuelo, padre e hijo?

- a) PITR
- b) FIFO exclusivamente
- c) CBT
- d) GFS

**84.** Un nodo aislado no debe seguir accediendo a los recursos compartidos del clúster. El mecanismo que lo impide se denomina:

- a) Snapshot.
- b) Tiering.
- c) Fencing.
- d) Deduplicación.

**85.** ¿Qué motor distribuido se utiliza en MySQL NDB Cluster?

- a) CSV
- b) Aria
- c) NDB
- d) MyISAM

**86.** ¿Qué técnica asigna capacidad física a un volumen conforme aumenta su utilización?

- a) Mirroring exclusivamente
- b) LUN masking
- c) Thick provisioning
- d) Thin provisioning

**87.** ¿Qué tecnología se asocia a los protocolos de presentación remota ICA y HDX?

- a) Citrix
- b) RDP exclusivamente
- c) Blast Extreme
- d) SPICE

**88.** ¿Qué opción de mysqldump facilita una exportación consistente de tablas InnoDB mediante una transacción, sin garantizar la misma consistencia para motores no transaccionales?

- a) `--single-transaction`
- b) --quick exclusivamente
- c) `--all-databases`
- d) `--no-data`

**89.** ¿Qué concepto designa la separación de una copia de los sistemas accesibles ordinariamente para reducir la exposición a incidentes?

- a) Thin provisioning.
- b) Air gap.
- c) Hot migration.
- d) Cache aside.

**90.** En un inventario Fibre Channel hay que identificar un puerto, sin confundir su nombre con el de la unidad lógica asociada. Seleccione el identificador de puerto:

- a) LUN
- b) WWPN
- c) IQN
- d) SSID

**91.** ¿Qué plataforma de virtualización incorpora KVM y contenedores LXC, junto con gestión web integrada?

- a) VirtualBox
- b) VMware Workstation
- c) Proxmox VE
- d) Hyper-V Manager

**92.** ¿Qué utilidad Oracle Database 19c realiza exportaciones lógicas mediante Data Pump?

- a) `expdp`
- b) `impdp`
- c) `sqlldr`
- d) `rman`

**93.** ¿Qué tecnología permite que varias instancias Oracle accedan a una base de datos compartida?

- a) Flashback Query
- b) RMAN
- c) Data Pump
- d) RAC

**94.** ¿Qué extensión de archivo convencional identifica el registro de transacciones de SQL Server?

- a) NDF
- b) BAK
- c) MDF
- d) LDF

**95.** ¿Qué tecnología de Microsoft permite conservar perfiles de usuarios en contenedores de perfil en entornos de escritorios compatibles?

- a) WSUS
- b) WDS
- c) Windows LAPS
- d) FSLogix

**96.** Una copia contiene solo los cambios acumulados desde la copia de referencia inmediatamente anterior de la misma cadena. En el esquema tradicional se trata de una copia:

- a) Diferencial.
- b) Incremental.
- c) Completa sintética.
- d) Completa.

**97.** ¿Qué vista PostgreSQL proporciona información sobre la actividad de las sesiones del servidor?

- a) `pg_namespace`
- b) `pg_attribute`
- c) `pg_class`
- d) `pg_stat_activity`

**98.** ¿Qué concepto identifica una infraestructura que integra cómputo y almacenamiento definido por software en los nodos de un clúster?

- a) FC
- b) NAS exclusivamente
- c) DAS
- d) HCI

**99.** ¿Qué herramienta de Oracle administra copias físicas, restauración y recuperación de bases de datos?

- a) SQL Developer exclusivamente
- b) RMAN
- c) Data Pump exclusivamente
- d) SQL*Loader

**100.** ¿Qué tecnología Oracle mantiene bases de datos standby para protección y disponibilidad?

- a) SQL*Loader
- b) Data Pump
- c) Exadata exclusivamente
- d) Data Guard

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 26 | C | 51 | B | 76 | C |
| 2 | B | 27 | A | 52 | B | 77 | A |
| 3 | C | 28 | C | 53 | B | 78 | C |
| 4 | A | 29 | B | 54 | A | 79 | A |
| 5 | A | 30 | B | 55 | C | 80 | A |
| 6 | A | 31 | A | 56 | A | 81 | A |
| 7 | D | 32 | C | 57 | D | 82 | C |
| 8 | B | 33 | D | 58 | C | 83 | D |
| 9 | D | 34 | D | 59 | C | 84 | C |
| 10 | A | 35 | B | 60 | B | 85 | C |
| 11 | B | 36 | B | 61 | A | 86 | D |
| 12 | D | 37 | A | 62 | C | 87 | A |
| 13 | C | 38 | A | 63 | C | 88 | A |
| 14 | C | 39 | B | 64 | C | 89 | B |
| 15 | C | 40 | B | 65 | D | 90 | B |
| 16 | C | 41 | D | 66 | C | 91 | C |
| 17 | A | 42 | C | 67 | C | 92 | A |
| 18 | B | 43 | D | 68 | A | 93 | D |
| 19 | A | 44 | D | 69 | D | 94 | D |
| 20 | A | 45 | A | 70 | C | 95 | D |
| 21 | B | 46 | B | 71 | B | 96 | B |
| 22 | B | 47 | D | 72 | B | 97 | D |
| 23 | B | 48 | D | 73 | B | 98 | D |
| 24 | D | 49 | D | 74 | A | 99 | B |
| 25 | D | 50 | D | 75 | A | 100 | D |
