# Test IV.2. Administración de bases de datos. Sistemas de almacenamiento y su virtualización. Políticas, sistemas y procedimientos de backup y su recuperación. Backup de sistemas físicos y virtuales. Virtualización de sistemas y virtualización de puestos de usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Al exportar una máquina virtual, el descriptor OVF y sus archivos asociados se quieren distribuir en un único fichero. El formato habitual es:

- a) OVA
- b) VDI
- c) VHDX
- d) VMDK

**2.** ¿Qué modalidad de almacenamiento conecta dispositivos directamente a un equipo sin requerir una red de almacenamiento?

- a) NAS
- b) DAS
- c) SAN
- d) SDS

**3.** ¿Qué motor de almacenamiento de MariaDB incorpora mecanismos de recuperación y se diseñó como alternativa a MyISAM?

- a) MEMORY
- b) CSV
- c) Aria
- d) NDB

**4.** El plan de continuidad prevé un emplazamiento alternativo plenamente equipado, con sistemas ya operativos y listo para reanudar el servicio con una preparación mínima. Indique la modalidad descrita:

- a) Warm site.
- b) Hot site.
- c) Cold site.
- d) Dark site.

**5.** Dos copias contienen fragmentos idénticos. En vez de volver a guardar cada fragmento, se conserva una sola instancia y se referencia desde ambas copias. Este tratamiento se denomina:

- a) Compresión por reducción del tamaño de cada fragmento
- b) Multipathing
- c) Deduplicación
- d) Cifrado

**6.** Tras cargar una gran cantidad de filas en PostgreSQL, se quieren actualizar las estadísticas que consulta el planificador. La instrucción correspondiente es:

- a) CHECKPOINT
- b) CLUSTER
- c) REINDEX
- d) ANALYZE

**7.** Entre las tecnologías de SQL Server, señale la orientada a mantener réplicas de un grupo de bases de datos para alta disponibilidad:

- a) Database Mail
- b) Failover Cluster Instances
- c) Always On Availability Groups
- d) Query Store

**8.** En Oracle se quiere iniciar solo la instancia, sin montar la base de datos. Para `STARTUP` corresponde la modalidad:

- a) MOUNT
- b) OPEN
- c) RESTRICT
- d) NOMOUNT

**9.** El repositorio reúne copias existentes y construye una nueva copia completa sin releer todo el origen. Esta operación genera una copia:

- a) En frío.
- b) Diferencial.
- c) Completa sintética.
- d) Incremental.

**10.** Tras perder el disco de un servidor se instala otro vacío y se debe recuperar el sistema completo, sin instalar previamente un sistema operativo funcional. Identifique el tipo de restauración.

- a) File-level recovery.
- b) Live migration.
- c) Thin provisioning.
- d) Bare-metal recovery.

**11.** El equipo va a cambiar el nodo que presta servicio para realizar un mantenimiento previsto. Ambos nodos están operativos. Indique el término que designa esa conmutación.

- a) Split-brain.
- b) Switchover.
- c) Failover no planificado.
- d) Failback.

**12.** ¿Cuál es el orden jerárquico lógico del almacenamiento Oracle de mayor a menor nivel?

- a) Bloque, extensión, tablespace y segmento.
- b) Segmento, tablespace, bloque y extensión.
- c) Tablespace, segmento, extensión y bloque.
- d) Tablespace, extensión, segmento y bloque.

**13.** El objetivo en PostgreSQL es reescribir una tabla para reducir su tamaño físico, aun a costa de un bloqueo más restrictivo. ¿Cuál es la variante adecuada?

- a) `VACUUM FREEZE`
- b) `VACUUM ANALYZE ordinario`
- c) `VACUUM VERBOSE ordinario`
- d) `VACUUM FULL`

**14.** ¿Qué protocolo transporta comandos SCSI sobre TCP/IP?

- a) iSCSI
- b) NFS
- c) FCoE
- d) SAS

**15.** ¿Qué plan tiene como finalidad específica recuperar los sistemas tecnológicos después de un desastre?

- a) BCP
- b) DRP
- c) SLA
- d) CMDB

**16.** Durante un diagnóstico en MySQL se necesitan las sesiones o los hilos en ejecución, con el alcance que permitan los privilegios de la cuenta. Señale la instrucción:

- a) `SHOW TABLE STATUS`
- b) `SHOW PROCESSLIST`
- c) `SHOW ENGINES`
- d) `SHOW GRANTS`

**17.** Una política de almacenamiento sitúa los datos de acceso frecuente en medios de mayor rendimiento y los menos usados en dispositivos más económicos. ¿Cómo se denomina esa técnica?

- a) Multipathing
- b) Zoning
- c) Fencing
- d) Tiering

**18.** ¿Qué motor de almacenamiento es el predeterminado en MySQL 8.4 y admite transacciones y claves foráneas?

- a) MyISAM
- b) InnoDB
- c) MEMORY
- d) CSV

**19.** En Oracle se quiere conservar redo archivado para recuperar más allá de lo que permitan los registros redo en línea. El modo requerido es:

- a) ARCHIVELOG
- b) NOARCHIVELOG
- c) READ ONLY
- d) NOMOUNT

**20.** Un archivo de larga duración utiliza un medio que debe recorrerse en orden hasta alcanzar los datos. Entre las tecnologías propuestas, seleccione la familia de cinta empleada para ese fin.

- a) NVMe
- b) SATA SSD
- c) LTO
- d) UFS

**21.** ¿Qué modelo proporciona escritorios centralizados mediante máquinas virtuales de usuario?

- a) VDI
- b) NAS
- c) DAS
- d) PaaS

**22.** Un equipo necesita obtener de PostgreSQL una copia física de un clúster en ejecución, no una exportación lógica. Debe utilizar:

- a) `pg_restore`
- b) `pg_basebackup`
- c) `pg_dump`
- d) `pg_dumpall`

**23.** Un hipervisor necesita redistribuir parte de la memoria asignada a sus invitados. Un controlador dentro del invitado reserva o libera páginas según instrucciones del hipervisor. Identifique la técnica utilizada.

- a) Ballooning.
- b) Zoning.
- c) Deduplicación de disco.
- d) Switchover.

**24.** ¿Qué producto proporciona administración centralizada de hosts ESXi y máquinas virtuales en VMware vSphere?

- a) VMware Workstation
- b) VMware Tools
- c) vMotion
- d) vCenter Server

**25.** El plan de recuperación establece el plazo para volver a poner un servicio en funcionamiento tras una interrupción. ¿Con qué objetivo se identifica ese plazo?

- a) MTTR
- b) RPO
- c) MTD
- d) RTO

**26.** Para crear una instantánea del volumen en Windows se coordinan el solicitante, los escritores de aplicaciones y el proveedor. El servicio que lleva a cabo la coordinación es:

- a) WSUS
- b) WDS
- c) VSS
- d) DFS

**27.** ¿Qué interfaz Ceph ofrece acceso a objetos mediante APIs compatibles con S3?

- a) RBD
- b) CephFS
- c) CRUSH
- d) RGW

**28.** En un servidor con libvirt, se necesita consultar las máquinas virtuales desde una terminal. Identifique el cliente de línea de comandos adecuado.

- a) `VBoxManage`
- b) `esxcli`
- c) `virsh`
- d) `Get-VM`

**29.** Se asigna directamente una tarjeta física a una máquina virtual y se necesita controlar los accesos DMA que genera. Entre los mecanismos propuestos, el pertinente es:

- a) TPM
- b) IOMMU
- c) NUMA
- d) MMU para las referencias a memoria del procesador

**30.** ¿Qué sistema de almacenamiento distribuido tiene como base un almacén de objetos denominado RADOS?

- a) ZFS
- b) NTFS
- c) LVM
- d) Ceph

**31.** ¿Qué tecnología identifica bloques modificados de discos virtuales para facilitar copias incrementales eficientes?

- a) CBT
- b) IOMMU
- c) VLAN
- d) NUMA

**32.** A partir de una copia base y los registros correspondientes se quiere recuperar la base de datos hasta un instante concreto. El procedimiento se denomina:

- a) PITR
- b) RAC
- c) VSS
- d) CBT

**33.** ¿Qué modalidad de red virtual conecta al invitado a una red externa mediante un puente?

- a) Host-only
- b) Red interna aislada
- c) NAT
- d) Bridge

**34.** ¿Qué modalidad de almacenamiento ofrece acceso a archivos a través de una red?

- a) NAS
- b) DAS
- c) HBA
- d) SAN como acceso a bloques

**35.** En Oracle se habilita el archivado de redo. Cuando un grupo de los registros en línea debe archivarse, ¿qué proceso se ocupa de ello?

- a) DBWn
- b) LGWR
- c) RECO
- d) ARCn

**36.** Se desea disponer de varias rutas de un host al almacenamiento para mantener el acceso si falla una de ellas y, si procede, repartir la carga. Seleccione el mecanismo:

- a) Compression
- b) Tiering
- c) Snapshot
- d) Multipathing

**37.** ¿Qué proceso de Oracle escribe los bloques modificados de la caché en archivos de datos?

- a) DBWn
- b) ARCn
- c) CKPT
- d) LGWR

**38.** En SQL Server se crea una nueva base de datos de usuario y se quiere que herede determinados objetos y opciones predeterminados de la base de sistema utilizada como plantilla. Seleccione esa base de sistema.

- a) msdb
- b) model
- c) master
- d) tempdb

**39.** ¿Qué tecnología proporciona acceso remoto a dispositivos o subsistemas NVMe a través de una red de almacenamiento?

- a) SMB
- b) SATA
- c) NVMe-oF
- d) NFS

**40.** En SQL Server, la copia completa del domingo es la base de las diferenciales. El martes se hará otra copia completa para pruebas. ¿Qué opción permite que la diferencial del miércoles siga dependiendo de la copia del domingo?

- a) CHECKSUM
- b) DIFFERENTIAL
- c) COPY_ONLY
- d) NORECOVERY

**41.** ¿Qué área de memoria privada está asociada a un proceso Oracle?

- a) PGA
- b) Redo Log Buffer
- c) SGA
- d) Shared Pool

**42.** ¿Qué formato de disco virtual de QEMU admite asignación dinámica y snapshots internos?

- a) RAW
- b) OVF
- c) OVA
- d) QCOW2

**43.** Un hipervisor necesita asistencia del procesador Intel para ejecutar código de la máquina virtual. Seleccione la extensión correspondiente a la virtualización de CPU.

- a) VT-d
- b) AVX
- c) VT-x
- d) AES-NI

**44.** En SQL Server aún quedan copias por aplicar a una base que se está restaurando. Para mantenerla sin abrir entre restauraciones, la opción de `RESTORE` es:

- a) CHECKSUM
- b) REPLACE
- c) NORECOVERY
- d) RECOVERY

**45.** ¿Qué utilidad se orienta a la comprobación y reparación de tablas MyISAM?

- a) `mysqladmin`
- b) `myisamchk`
- c) `mysqlshow`
- d) `mysqlimport`

**46.** Un servidor PostgreSQL rechaza conexiones de un determinado origen antes de validar la contraseña. El administrador quiere revisar las reglas que determinan los clientes admitidos y el método de autenticación. Seleccione el fichero pertinente.

- a) `pg_hba.conf`
- b) `pg_service.conf`
- c) `postgresql.auto.conf`
- d) `pg_ident.conf`

**47.** Para exportar todas las bases de un clúster PostgreSQL y sus objetos globales en un único script SQL se emplea:

- a) `pg_basebackup`
- b) `pg_dumpall`
- c) `pg_dump`
- d) `pg_restore`

**48.** ¿Qué propiedad de WAL exige registrar los cambios necesarios antes de escribir las páginas de datos correspondientes?

- a) Confirmación en dos fases.
- b) Replicación síncrona.
- c) Escritura anticipada del registro.
- d) Escritura directa sin registro.

**49.** ¿Qué valor de COMPRESSION en Oracle Data Pump Export limita la compresión a los metadatos?

- a) NONE
- b) METADATA_ONLY
- c) ALL
- d) DATA_ONLY

**50.** ¿Qué área de memoria de Oracle comparte estructuras entre los procesos de una instancia?

- a) UGA
- b) SGA
- c) PGA
- d) TEMP

**51.** ¿Qué utilidad resume las entradas del registro de consultas lentas de MySQL?

- a) `mysqlcheck`
- b) `mysqldumpslow`
- c) `mysqlimport`
- d) `mysqlshow`

**52.** ¿Qué tecnología Windows permite agrupar unidades físicas y crear discos virtuales sobre ellas?

- a) BitLocker
- b) Storage Spaces
- c) EFS
- d) DFS Namespace

**53.** El domingo se hace una copia completa y el miércoles se guardan todos los cambios desde la copia del domingo, con independencia de las copias intermedias. La copia del miércoles es:

- a) Incremental tradicional.
- b) Completa sintética.
- c) Completa.
- d) Diferencial.

**54.** ¿Qué base de datos de sistema de SQL Server almacena, entre otros elementos, el historial de trabajos de SQL Server Agent?

- a) model
- b) msdb
- c) master
- d) tempdb

**55.** En una infraestructura VDI se necesita un componente que determine qué escritorio o sesión recibe cada usuario. Seleccione el componente:

- a) Connection broker.
- b) Hipervisor.
- c) Servidor DNS.
- d) Switch físico.

**56.** ¿Qué utilidad MySQL de consola realiza operaciones administrativas y permite consultar información mediante la orden version?

- a) `mysqlimport`
- b) `mysqldumpslow`
- c) `myisamchk`
- d) `mysqladmin`

**57.** ¿Qué tecnología incorpora funciones de virtualización al núcleo Linux y suele utilizarse con QEMU?

- a) SELinux
- b) LVM
- c) GRUB
- d) KVM

**58.** Un servidor se conecta por TCP a un destino iSCSI para acceder a bloques. Indique el puerto habitual en el que escucha el destino.

- a) 9418
- b) 2049
- c) 445
- d) 3260

**59.** ¿Qué producto VMware se clasifica como hipervisor de tipo 1?

- a) Workstation
- b) ESXi
- c) Player
- d) Fusion

**60.** ¿Qué interfaz Ceph ofrece dispositivos de almacenamiento de bloques?

- a) RGW
- b) CephFS
- c) RBD
- d) MDS

**61.** Al diagnosticar una instalación MySQL interesa conocer la versión del servidor al que ya está conectado el cliente, no la versión del propio ejecutable cliente. La consulta adecuada es:

- a) `SHOW ENGINES`
- b) `mysql --version`
- c) `SELECT VERSION()`
- d) `SHOW DATABASES`

**62.** ¿Qué formato de nombre identifica entidades iSCSI mediante una denominación cualificada?

- a) GUID de partición
- b) IQN
- c) VLAN ID
- d) WWPN

**63.** El plan fija cuánto historial de datos, expresado en tiempo, se admite perder tras un incidente. El indicador asociado a ese límite es:

- a) RPO
- b) MTTR
- c) RTO
- d) MTBF

**64.** Se necesita trasladar una máquina virtual en ejecución entre dos hosts compatibles de VMware, sin limitar el traslado a su almacenamiento. Señale la tecnología:

- a) vMotion
- b) Fault Tolerance
- c) Storage vMotion
- d) vSphere HA

**65.** Un destino SCSI ofrece varias unidades lógicas, pero cada iniciador solo debe ver las que tiene autorizadas. Indique el mecanismo de presentación selectiva:

- a) LUN masking
- b) Thin provisioning
- c) Zoning
- d) Deduplicación

**66.** Se quieren enlazar redes Fibre Channel encapsulando sus tramas en TCP/IP, sin convertirlas en comandos SCSI transportados directamente sobre IP. ¿Qué protocolo permite tunelizar las tramas?

- a) FCoE
- b) iSCSI
- c) SMB
- d) FCIP

**67.** ¿Qué familia de controladores paravirtualizados se utiliza habitualmente en máquinas KVM/QEMU?

- a) virtio
- b) IDE
- c) VGA
- d) AHCI

**68.** La estrategia de copias 3-2-1-1-0 termina con un cero. Señale el requisito operativo al que se refiere esa cifra:

- a) Cero copias externas.
- b) Cero soportes físicos.
- c) Objetivo de cero errores tras la verificación de las copias.
- d) Cero tiempo de recuperación garantizado.

**69.** ¿Qué solución de software está orientada a copia y recuperación de sistemas físicos y máquinas virtuales?

- a) Wireshark.
- b) Apache JMeter.
- c) SonarQube.
- d) Veeam Backup & Replication.

**70.** ¿Qué técnica de virtualización utiliza interfaces adaptadas mediante las cuales el invitado coopera con el hipervisor?

- a) Paravirtualización.
- b) Virtualización de almacenamiento.
- c) Emulación completa.
- d) Contenedorización.

**71.** ¿Qué tabla del esquema mysql contiene información de cuentas, identificadas por usuario y host?

- a) `mysql.tables_priv`
- b) `mysql.columns_priv`
- c) `mysql.db`
- d) `mysql.user`

**72.** ¿Qué vista dinámica de Oracle Database 19c proporciona información sobre la versión del servidor?

- a) `V$LOG`
- b) `V$SESSION`
- c) `V$VERSION`
- d) `V$DATAFILE`

**73.** Una persona necesita ejecutar máquinas virtuales sobre un sistema anfitrión ya instalado. Entre los productos propuestos, ¿cuál se clasifica como hipervisor alojado de tipo 2?

- a) Oracle VirtualBox.
- b) Xen.
- c) VMware ESXi.
- d) Microsoft Hyper-V.

**74.** ¿Qué archivo PostgreSQL permite establecer correspondencias entre nombres de usuario externos y roles de base de datos?

- a) `pg_ident.conf`
- b) `pg_hba.conf`
- c) `pgpass.conf`
- d) `postgresql.conf`

**75.** ¿Qué comando SCSI comunica al almacenamiento que ciertos bloques lógicos ya no son necesarios?

- a) UNMAP
- b) INQUIRY
- c) READ CAPACITY
- d) TEST UNIT READY

**76.** ¿Qué proceso de Oracle escribe el contenido del redo log buffer en los registros redo en línea?

- a) DBWn
- b) PMON
- c) SMON
- d) LGWR

**77.** ¿Qué parámetro de Oracle Data Pump Export permite especificar un número de cambio del sistema para una exportación basada en Flashback Query?

- a) FLASHBACK_TIME
- b) PARALLEL
- c) FLASHBACK_SCN
- d) COMPRESSION

**78.** La copia refleja el estado que quedaría tras un apagado brusco. ¿Cómo se califica respecto a su consistencia?

- a) Crash-consistent.
- b) Application-consistent.
- c) Copia lógica.
- d) Bare-metal.

**79.** ¿Qué comando de Linux permite consultar la topología y el estado de los caminos gestionados por Device Mapper Multipath?

- a) `multipath -ll`
- b) `vgcreate`
- c) `mdadm --create`
- d) `lsusb`

**80.** ¿Qué motor de MySQL emplea tradicionalmente archivos MYD y MYI para datos e índices?

- a) NDB
- b) InnoDB
- c) MEMORY
- d) MyISAM

**81.** Una tarea automática debe comprobar si un servidor PostgreSQL acepta conexiones antes de iniciar una aplicación, sin ejecutar una consulta de negocio. Seleccione la herramienta apropiada.

- a) `reindexdb`
- b) `pg_isready`
- c) `pg_ctl`
- d) `vacuumdb`

**82.** Al cerrar sesión en el escritorio virtual se descartan los cambios locales no cubiertos por la política de persistencia y el entorno se recrea a partir de una imagen base. La modalidad descrita es:

- a) Escritorio físico local.
- b) VDI persistente.
- c) Estación de trabajo autónoma.
- d) VDI no persistente.

**83.** ¿Qué esquema de retención organiza copias en generaciones conocidas como abuelo, padre e hijo?

- a) FIFO
- b) GFS
- c) PITR
- d) CBT

**84.** Un nodo aislado no debe seguir accediendo a los recursos compartidos del clúster. El mecanismo que lo impide se denomina:

- a) Tiering.
- b) Fencing.
- c) Snapshot.
- d) Deduplicación.

**85.** ¿Qué motor distribuido se utiliza en MySQL NDB Cluster?

- a) MyISAM
- b) CSV
- c) Aria
- d) NDB

**86.** Se ofrece a cada máquina virtual un volumen lógico de gran capacidad, aunque solo se reserva capacidad física conforme se va utilizando. Identifique la técnica de aprovisionamiento.

- a) Thick provisioning
- b) Thin provisioning
- c) Mirroring
- d) LUN masking

**87.** ¿Qué tecnología se asocia a los protocolos de presentación remota ICA y HDX?

- a) RDP
- b) Citrix
- c) SPICE
- d) Blast Extreme

**88.** Un administrador debe exportar con mysqldump un conjunto de tablas InnoDB que pueden seguir recibiendo escrituras. Seleccione la opción que proporciona una lectura consistente de esas tablas mediante una transacción, sin extender la garantía a motores no transaccionales.

- a) `--no-data`
- b) `--single-transaction`
- c) `--all-databases`
- d) `--quick`

**89.** ¿Qué concepto designa la separación de una copia de los sistemas accesibles ordinariamente para reducir la exposición a incidentes?

- a) Cache aside.
- b) Air gap.
- c) Thin provisioning.
- d) Hot migration.

**90.** En un inventario Fibre Channel hay que identificar un puerto, sin confundir su nombre con el de la unidad lógica asociada. Seleccione el identificador de puerto:

- a) LUN
- b) IQN
- c) SSID
- d) WWPN

**91.** ¿Qué plataforma de virtualización incorpora KVM y contenedores LXC, junto con gestión web integrada?

- a) VMware Workstation
- b) VirtualBox
- c) Hyper-V Manager
- d) Proxmox VE

**92.** ¿Qué utilidad Oracle Database 19c realiza exportaciones lógicas mediante Data Pump?

- a) `sqlldr`
- b) `rman`
- c) `impdp`
- d) `expdp`

**93.** ¿Qué tecnología permite que varias instancias Oracle accedan a una base de datos compartida?

- a) RAC
- b) Flashback Query
- c) Data Pump
- d) RMAN

**94.** ¿Qué extensión de archivo convencional identifica el registro de transacciones de SQL Server?

- a) LDF
- b) NDF
- c) MDF
- d) BAK

**95.** ¿Qué tecnología de Microsoft permite conservar perfiles de usuarios en contenedores de perfil en entornos de escritorios compatibles?

- a) WSUS
- b) WDS
- c) FSLogix
- d) Windows LAPS

**96.** En SQL Server con el modelo `BULK_LOGGED`, una copia del registro cubre de 10:00 a 11:00 y contiene cambios de registro mínimo. La copia base y el resto de la cadena están disponibles. ¿Hasta dónde puede recuperarse usando esa copia?

- a) Hasta cualquier instante del intervalo, igual que con una copia sin cambios de registro mínimo.
- b) Hasta las 10:30, siempre que los cambios de registro mínimo hayan empezado después.
- c) Solo hasta la hora en que se produjo el primer cambio de registro mínimo.
- d) Hasta el final de esa copia del registro, aplicándola entera.

**97.** ¿Qué vista PostgreSQL proporciona información sobre la actividad de las sesiones del servidor?

- a) `pg_namespace`
- b) `pg_stat_activity`
- c) `pg_class`
- d) `pg_attribute`

**98.** ¿Qué concepto identifica una infraestructura que integra cómputo y almacenamiento definido por software en los nodos de un clúster?

- a) HCI
- b) DAS
- c) NAS
- d) FC

**99.** ¿Qué herramienta de Oracle administra copias físicas, restauración y recuperación de bases de datos?

- a) Data Pump
- b) RMAN
- c) SQL Developer
- d) SQL*Loader

**100.** ¿Qué tecnología Oracle mantiene bases de datos standby para protección y disponibilidad?

- a) SQL*Loader
- b) Data Pump
- c) Exadata
- d) Data Guard

**101.** En el contexto de la administración del almacenamiento, ¿qué es el “Thin Provisioning”?

- a) Es un mecanismo de despliegue de discos en red para clientes ligeros.
- b) Es método de virtualización de almacenamiento que permite que el espacio se asigne de forma justa y puntual.
- c) Es una tecnología que permite agregar discos físicos en caliente a las cabinas de la SAN de forma ligera.
- d) Es un método por el que se asigna todo el espacio virtualizado disponible y se va a reduciendo (shrinking) a medida que el cliente lo descarta.

**102.** Respecto a la virtualización de máquinas, indique la opción FALSA:

- a) Facilita el despliegue de entornos.
- b) Requiere aumentar la inversión en hardware específico para la virtualización.
- c) Posibilita la ejecución de varios sistemas operativos en una única máquina física.
- d) Permite un aprovechamiento mayor de la capacidad del hardware.

**103.** Una copia de seguridad (backup) diferencial:

- a) Realiza una copia fiel de los datos, lo que implica que un archivo eliminado en el origen, también se eliminará en la copia de seguridad.
- b) Partiendo de una copia de backup completa, realiza una copia de todos los datos modificados desde que se hizo ese backup completo.
- c) Realiza una copia sólo de los datos modificados desde el último backup (sea completo o incremental).
- d) Realiza una copia integral de los datos, copiando todos los contenidos de los sistemas a mantener.

**104.** La regla 3-2-1 de las copias de seguridad consiste en:

- a) Conservar 3 copias de los datos, en 2 medios diferentes con 1 copia almacenada en un lugar externo a la organización.
- b) Conservar 3 copias de los datos, en 2 medios iguales con 1 copia almacenada en un lugar externo a la organización.
- c) Conservar 3 copias de los datos, en 2 medios iguales con 1 copia almacenada en un lugar interno a la organización.
- d) Conservar 3 copias de los datos, en 2 medios diferentes con 1 copia almacenada en un lugar interno a la organización.

**105.** Señale la respuesta correcta referente a los sistemas de almacenamiento SAN y NAS:

- a) SAN es más económico y fácil de configurar.
- b) SAN es el acrónimo de Storage Attached Network.
- c) NAS es un dispositivo de almacenamiento compartido basado en archivos.
- d) NAS es el acrónimo de Network Area Storage.

**106.** Sobre las copias de seguridad, señale la respuesta correcta:

- a) Los backups utilizan poca capacidad de almacenamiento.
- b) Los backups son manuales, los snapshots son programables.
- c) Los backups pueden almacenarse en localizaciones y medios distintos.
- d) Los backups son una representación instantánea del estado de un sistema en un momento específico.

**107.** En sistemas de almacenamiento virtualizado, ¿cuál de las siguientes es una diferencia entre un snapshot y una copia de seguridad?

- a) El snapshot garantiza la conservación permanente de los datos de un sistema, mientras que la copia de seguridad es temporal.
- b) El snapshot sustituye completamente a la copia de seguridad cuando existe redundancia en el almacenamiento.
- c) El snapshot replica los datos en un sistema independiente, mientras que la copia de seguridad se mantiene en el mismo sistema.
- d) Un snapshot es una captura del estado completo de un sistema o conjunto de datos en un momento específico, mientras que un backup consiste en crear una réplica exacta de los datos originales con el propósito de restaurarlos en caso de pérdida, daño o error.

**108.** En virtualización de sistemas, ¿qué caracteriza a un hipervisor de tipo 1?

- a) Se ejecuta directamente sobre el hardware físico y permite ejecutar sistemas operativos invitados.
- b) Se ejecuta como una aplicación dentro de un sistema operativo anfitrión.
- c) Se utiliza exclusivamente para virtualizar periféricos de impresión.
- d) Es una herramienta destinada exclusivamente a realizar copias de seguridad.

**109.** ¿En qué arquitectura de almacenamiento se permite que varios usuarios y dispositivos en la red de área local accedan a los datos desde un área de almacenamiento centralizada en la red?

- a) Arquitectura NAS.
- b) Arquitectura SAN.
- c) Arquitectura DAS.
- d) Arquitectura de Disco Interno.

**110.** ¿Cuál de las siguientes opciones es un ejemplo de hipervisor de tipo 1?

- a) VirtualBox.
- b) VMware Workstation.
- c) VMware ESXi.
- d) Parallels Desktop.

**111.** Señale la respuesta correcta en el ámbito de la infraestructura de escritorio virtual (VDI):

- a) VDI es el alojamiento de entornos de escritorio en un servidor central.
- b) En VDI persistente el cliente final puede estar conectado al mismo escritorio cada vez o a uno aleatorio del grupo.
- c) En VDI no persistente cada vez que un usuario accede al entorno VDI, se conecta al mismo escritorio con todos sus cambios retenidos en la imagen del sistema operativo virtual, incluso después de reiniciar la conexión.
- d) No es necesario que los clientes finales estén constantemente conectados al servidor para que puedan mantener el acceso a los escritorios virtualizados.

**112.** En Oracle 11g, ¿cuál es el comando de RMAN para listar los scripts globales y locales disponibles para ejecutar?

- a) RMAN> list script;
- b) RMAN> list script names;
- c) RMAN> list;
- d) RMAN> list global script names;

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 29 | B | 57 | D | 85 | D |
| 2 | B | 30 | D | 58 | D | 86 | B |
| 3 | C | 31 | A | 59 | B | 87 | B |
| 4 | B | 32 | A | 60 | C | 88 | B |
| 5 | C | 33 | D | 61 | C | 89 | B |
| 6 | D | 34 | A | 62 | B | 90 | D |
| 7 | C | 35 | D | 63 | A | 91 | D |
| 8 | D | 36 | D | 64 | A | 92 | D |
| 9 | C | 37 | A | 65 | A | 93 | A |
| 10 | D | 38 | B | 66 | D | 94 | A |
| 11 | B | 39 | C | 67 | A | 95 | C |
| 12 | C | 40 | C | 68 | C | 96 | D |
| 13 | D | 41 | A | 69 | D | 97 | B |
| 14 | A | 42 | D | 70 | A | 98 | A |
| 15 | B | 43 | C | 71 | D | 99 | B |
| 16 | B | 44 | C | 72 | C | 100 | D |
| 17 | D | 45 | B | 73 | A | 101 | B |
| 18 | B | 46 | A | 74 | A | 102 | B |
| 19 | A | 47 | B | 75 | A | 103 | B |
| 20 | C | 48 | C | 76 | D | 104 | A |
| 21 | A | 49 | B | 77 | C | 105 | C |
| 22 | B | 50 | B | 78 | A | 106 | C |
| 23 | A | 51 | B | 79 | A | 107 | D |
| 24 | D | 52 | B | 80 | D | 108 | A |
| 25 | D | 53 | D | 81 | B | 109 | A |
| 26 | C | 54 | B | 82 | D | 110 | C |
| 27 | D | 55 | A | 83 | B | 111 | A |
| 28 | C | 56 | D | 84 | B | 112 | B |
