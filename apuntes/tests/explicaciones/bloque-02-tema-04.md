# Anexo explicativo de tests · II.4. Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.

[Cuestionario y solucionario](../bloque-02-tema-04.md)

## Pregunta 1 · C

iOS usa XNU como núcleo y APFS como sistema de archivos en las versiones modernas. XNU forma parte de Darwin, la base del sistema operativo de Apple. [Apple, código fuente y descripción de XNU](https://github.com/apple-oss-distributions/xnu) · [Bloque II, tema 4, § 7.3](../../bloque-02-tecnologia-basica/tema-04.md#73-ios-y-ipados).

## Pregunta 2 · A

Una página de 4 KiB contiene 4096 = 2¹² bytes. Se necesitan doce bits para elegir un byte dentro de ella; los restantes identifican la página virtual. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 3 · A

En una condición de carrera, el resultado depende de cómo se intercalan accesos concurrentes que necesitan coordinación. La sincronización establece qué operaciones pueden solaparse con seguridad. [Bloque II, tema 4, § 2.3.2](../../bloque-02-tecnologia-basica/tema-04.md#232-sincronización-y-espera-por-recursos).

## Pregunta 4 · C

`CreateProcess` crea un proceso para el ejecutable indicado junto con su hilo principal. [Microsoft Learn, funciones de procesos e hilos](https://learn.microsoft.com/en-us/windows/win32/procthread/process-and-thread-functions) · [Bloque II, tema 4, § 4.2.2](../../bloque-02-tecnologia-basica/tema-04.md#422-creación-de-procesos-y-memoria-en-windows).

## Pregunta 5 · C

En FCFS, A comienza de inmediato, B espera 6 unidades y C espera las 6 de A más las 2 de B. La espera media es (0 + 6 + 8) ÷ 3 = 14/3 unidades. [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 6 · A

`hiberfil.sys` guarda la información que Windows utiliza para reanudar el sistema desde la hibernación. Windows lo sitúa en la raíz de la unidad donde está instalado. [Microsoft Learn, archivo de hibernación](https://learn.microsoft.com/en-us/troubleshoot/windows-client/setup-upgrade-and-drivers/disable-and-re-enable-hibernation) · [Bloque II, tema 4, § 4.2](../../bloque-02-tecnologia-basica/tema-04.md#42-arranque-procesos-y-servicios).

## Pregunta 7 · B

`Measure-Object` calcula medidas sobre los objetos recibidos y proporciona el recuento en `Count`. La representación de esos objetos en pantalla puede ocupar un número distinto de líneas. [Microsoft Learn, Measure-Object](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/measure-object) · [Bloque II, tema 4, § 4.8.3](../../bloque-02-tecnologia-basica/tema-04.md#483-sintaxis-y-automatización).

## Pregunta 8 · C

exFAT tiene soporte habitual de lectura y escritura tanto en Windows como en macOS. Admite ficheros mayores de 4 GiB, que es el requisito del intercambio planteado. [Apple, formatos compatibles en Utilidad de Discos](https://support.apple.com/guide/disk-utility/file-system-formats-dsku19ed921c/mac) · [Bloque II, tema 4, § 4.4.1](../../bloque-02-tecnologia-basica/tema-04.md#441-fat-y-exfat).

## Pregunta 9 · D

Una longitud de 600 bytes admite desplazamientos de 0 a 599. El desplazamiento 600 rebasa el límite del segmento y la comprobación de límites impide el acceso. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 10 · A

En el modelo de planificación de Windows, Standby identifica al hilo seleccionado para ejecutarse a continuación en un procesador. El hilo está a la espera de que se realice la transferencia de control. [Microsoft Learn, estados de Win32_Thread](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-thread) · [Bloque II, tema 4, § 4.2.1](../../bloque-02-tecnologia-basica/tema-04.md#421-estados-y-planificación-de-hilos-en-windows-nt).

## Pregunta 11 · A

`Get-CimInstance` consulta instancias del modelo CIM desde PowerShell. Es el equivalente recomendado para muchas consultas que antes se realizaban con la utilidad WMIC. [Microsoft Learn, Get-CimInstance](https://learn.microsoft.com/en-us/powershell/module/cimcmdlets/get-ciminstance) · [Bloque II, tema 4, § 4.8.2](../../bloque-02-tecnologia-basica/tema-04.md#482-administración-del-sistema).

## Pregunta 12 · A

El envejecimiento aumenta progresivamente la prioridad efectiva de una tarea en función de su espera. Así se reduce el riesgo de que quede postergada indefinidamente. [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 13 · B

La Master File Table, identificada como `$MFT`, contiene registros y atributos de archivos y directorios de un volumen NTFS. [Microsoft Learn, tabla maestra de archivos](https://learn.microsoft.com/en-us/windows/win32/fileio/master-file-table) · [Bloque II, tema 4, § 4.4.2](../../bloque-02-tecnologia-basica/tema-04.md#442-ntfs).

## Pregunta 14 · B

Un micronúcleo mantiene un conjunto básico de funciones, como planificación, memoria básica y comunicación. Otros servicios se organizan en procesos separados que se comunican con el núcleo. [Bloque II, tema 4, § 1.4](../../bloque-02-tecnologia-basica/tema-04.md#14-arquitecturas-del-núcleo).

## Pregunta 15 · C

WSL 2 ejecuta un núcleo Linux real en una máquina virtual ligera gestionada por Windows. WSL 1 implementa la compatibilidad traduciendo llamadas del sistema. [Microsoft Learn, comparación de WSL 1 y WSL 2](https://learn.microsoft.com/en-us/windows/wsl/compare-versions) · [Bloque II, tema 4, § 4.1](../../bloque-02-tecnologia-basica/tema-04.md#41-evolución-y-arquitectura) · [Bloque II, tema 4, § 6](../../bloque-02-tecnologia-basica/tema-04.md#6-comparación-de-windows-y-unixlinux).

## Pregunta 16 · B

`lsass.exe` ejecuta el servicio del subsistema de autoridad de seguridad local. Está asociado a la autenticación y a la aplicación de la política de seguridad de Windows. [Microsoft Learn, autenticación de Windows](https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/credentials-processes-in-windows-authentication) · [Bloque II, tema 4, § 4.2](../../bloque-02-tecnologia-basica/tema-04.md#42-arranque-procesos-y-servicios) · [Bloque II, tema 4, § 4.5](../../bloque-02-tecnologia-basica/tema-04.md#45-registro-usuarios-y-seguridad).

## Pregunta 17 · B

procfs ofrece una vista virtual del estado del sistema y de sus procesos. Cuando está montado en `/proc`, Linux expone información de cada proceso a través de entradas correspondientes a su PID. [Linux Kernel, sistema de archivos procfs](https://docs.kernel.org/filesystems/proc.html) · [Bloque II, tema 4, § 5.5.4](../../bloque-02-tecnologia-basica/tema-04.md#554-sistemas-virtuales-remotos-y-especiales) · [Bloque II, tema 4, § 5.3](../../bloque-02-tecnologia-basica/tema-04.md#53-jerarquía-de-directorios).

## Pregunta 18 · A

`adb pull` transfiere un fichero desde el dispositivo Android autorizado al ordenador. La dirección inversa, del ordenador al dispositivo, se realiza con `adb push`. [Android Developers, Android Debug Bridge](https://developer.android.com/tools/adb#copyfiles) · [Bloque II, tema 4, § 7.2](../../bloque-02-tecnologia-basica/tema-04.md#72-android).

## Pregunta 19 · B

En `usermod -aG soporte ana`, `-G` indica el grupo suplementario y `-a` lo añade a las pertenencias existentes del usuario. [Manual de usermod](https://man7.org/linux/man-pages/man8/usermod.8.html) · [Bloque II, tema 4, § 5.8.3](../../bloque-02-tecnologia-basica/tema-04.md#583-permisos-y-administración-de-cuentas).

## Pregunta 20 · B

Tras una llamada correcta a `fork()`, el proceso hijo recibe 0 y el padre recibe el PID del hijo. Cada proceso puede distinguir con ese valor qué rama de ejecución sigue. [POSIX, fork](https://pubs.opengroup.org/onlinepubs/9799919799/functions/fork.html) · [Bloque II, tema 4, § 5.1.1](../../bloque-02-tecnologia-basica/tema-04.md#511-creación-de-procesos-y-memoria-en-unix-y-linux).

## Pregunta 21 · A

El sticky bit de un directorio escribible restringe el borrado y renombrado de entradas. Pueden efectuarlo, con los permisos pertinentes, el propietario del archivo, el propietario del directorio o un usuario privilegiado. [GNU Coreutils, modos de directorio](https://www.gnu.org/software/coreutils/manual/html_node/Mode-Structure.html) · [Bloque II, tema 4, § 5.7.3](../../bloque-02-tecnologia-basica/tema-04.md#573-permisos-especiales-umask-y-acl).

## Pregunta 22 · D

El hive `SAM` almacena información de cuentas locales. `SYSTEM` se destina a configuración del sistema y `NTUSER.DAT` respalda gran parte de la configuración de un perfil de usuario. [Microsoft Learn, archivos del Registro](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry-hives) · [Bloque II, tema 4, § 4.5](../../bloque-02-tecnologia-basica/tema-04.md#45-registro-usuarios-y-seguridad).

## Pregunta 23 · C

`/etc/shadow` conserva información de contraseñas de cuentas locales, incluidos sus hashes cuando corresponde y datos de caducidad. Su acceso está restringido a usuarios autorizados. [Manual de shadow](https://man7.org/linux/man-pages/man5/shadow.5.html) · [Bloque II, tema 4, § 5.4](../../bloque-02-tecnologia-basica/tema-04.md#54-archivos-de-configuración-fundamentales) · [Bloque II, tema 4, § 5.7](../../bloque-02-tecnologia-basica/tema-04.md#57-usuarios-grupos-y-permisos).

## Pregunta 24 · B

La inanición ocurre cuando una tarea sigue esperando indefinidamente mientras otras continúan obteniendo procesador o recursos. Puede producirse incluso si el sistema en su conjunto sigue avanzando. [Bloque II, tema 4, § 2.3.2](../../bloque-02-tecnologia-basica/tema-04.md#232-sincronización-y-espera-por-recursos).

## Pregunta 25 · D

El sistema operativo asigna a ambos procesos acceso a la misma región de memoria. Cada uno puede leer los bytes de esa región desde su propio espacio de direcciones. [Bloque II, tema 4, § 2.3.1](../../bloque-02-tecnologia-basica/tema-04.md#231-concurrencia-y-comunicación-entre-procesos).

## Pregunta 26 · B

`Get-Service` devuelve objetos de servicio de Windows. Se pueden consultar sus propiedades de nombre, estado y nombre para mostrar, entre otras. [Microsoft Learn, Get-Service](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-service) · [Bloque II, tema 4, § 4.8.2](../../bloque-02-tecnologia-basica/tema-04.md#482-administración-del-sistema).

## Pregunta 27 · D

Linux utiliza un núcleo monolítico modular. Los módulos que se cargan amplían la funcionalidad ejecutándose en el espacio del núcleo. [Bloque II, tema 4, § 1.4](../../bloque-02-tecnologia-basica/tema-04.md#14-arquitecturas-del-núcleo) · [Bloque II, tema 4, § 5.1](../../bloque-02-tecnologia-basica/tema-04.md#51-origen-familias-y-arquitectura).

## Pregunta 28 · D

La máscara 0022 elimina el permiso de escritura para el grupo y para otros. Al aplicarla al modo solicitado 0777 se obtiene 0755, dadas las condiciones del enunciado. [Manual de umask](https://man7.org/linux/man-pages/man2/umask.2.html) · [Bloque II, tema 4, § 5.7.3](../../bloque-02-tecnologia-basica/tema-04.md#573-permisos-especiales-umask-y-acl).

## Pregunta 29 · C

Windows 98 pertenece a la rama Windows 9x, de origen MS-DOS. La familia Windows NT siguió una línea de arquitectura separada. [Bloque II, tema 4, § 4.1](../../bloque-02-tecnologia-basica/tema-04.md#41-evolución-y-arquitectura).

## Pregunta 30 · C

Los permisos de lectura, escritura y ejecución valen 4, 2 y 1. Propietario `rwx` suma 7, grupo `r-x` suma 5 y otros `---` valen 0: el modo es 750. [Bloque II, tema 4, § 5.7.2](../../bloque-02-tecnologia-basica/tema-04.md#572-permisos-ordinarios).

## Pregunta 31 · B

`AndroidManifest.xml` declara los componentes de una aplicación Android y, entre otros elementos, los permisos que solicita. Android consulta ese manifiesto para instalarla y gestionar sus componentes. [Android Developers, manifiesto de aplicación](https://developer.android.com/guide/topics/manifest/manifest-intro) · [Bloque II, tema 4, § 7.2](../../bloque-02-tecnologia-basica/tema-04.md#72-android).

## Pregunta 32 · C

NRU agrupa páginas por sus bits de referencia y modificación. Si la clase R=0, M=0 está disponible, se prefiere una página que no se ha referenciado en el periodo y que no necesita escritura previa. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 33 · D

La tubería de PowerShell permite transferir objetos estructurados entre cmdlets y filtrar por sus propiedades. La tubería habitual de CMD encadena flujos de texto. [Microsoft Learn, tuberías de PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipelines) · [Bloque II, tema 4, § 4.8.3](../../bloque-02-tecnologia-basica/tema-04.md#483-sintaxis-y-automatización) · [Bloque II, tema 4, § 4.7.5](../../bloque-02-tecnologia-basica/tema-04.md#475-variables-operadores-y-redirecciones).

## Pregunta 34 · B

Las referencias 1, 2 y 3 llenan los tres marcos con tres fallos. El siguiente 1 es un acierto. Al llegar 4, FIFO sustituye a 1 y suma el cuarto fallo; el 2 todavía está en memoria. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 35 · D

El archivo necesita tres clústeres y recibe 3 × 4096 = 12 288 bytes de espacio. Al restar los 9000 bytes de contenido quedan 3288 bytes asignados sin utilizar. [Bloque II, tema 4, § 3.1](../../bloque-02-tecnologia-basica/tema-04.md#31-organización-lógica-y-física) · [Bloque II, tema 4, § 4.4](../../bloque-02-tecnologia-basica/tema-04.md#44-sistemas-de-archivos-de-windows).

## Pregunta 36 · A

El código `Z` de `ps` identifica un proceso zombi. Ya ha terminado y queda una entrada para conservar su estado de salida hasta que el padre lo recoja. [Manual de ps, códigos de estado](https://man7.org/linux/man-pages/man1/ps.1.html) · [Bloque II, tema 4, § 5.8.6](../../bloque-02-tecnologia-basica/tema-04.md#586-procesos-memoria-y-rendimiento).

## Pregunta 37 · C

En Windows x64, `SysWOW64` aloja normalmente los componentes del sistema de 32 bits. WOW64 proporciona la compatibilidad necesaria para ejecutar aplicaciones de ese ancho. [Microsoft Learn, WOW64 y redirección de archivos](https://learn.microsoft.com/en-us/windows/win32/winprog64/file-system-redirector) · [Bloque II, tema 4, § 4.3](../../bloque-02-tecnologia-basica/tema-04.md#43-directorios-y-rutas-de-windows) · [Bloque II, tema 4, § 6](../../bloque-02-tecnologia-basica/tema-04.md#6-comparación-de-windows-y-unixlinux).

## Pregunta 38 · B

Con Round Robin, las tareas que todavía tienen trabajo vuelven a la cola al agotar su quantum. Un quantum demasiado pequeño aumenta las transferencias de CPU y el coste de los cambios de contexto. [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 39 · D

Para tareas normales en Linux, un valor nice menor se traduce en una prioridad relativa más favorable. −20 es el extremo que más favorece al proceso dentro de ese intervalo. [Manual de nice en Linux](https://man7.org/linux/man-pages/man2/nice.2.html) · [Bloque II, tema 4, § 5.8.6](../../bloque-02-tecnologia-basica/tema-04.md#586-procesos-memoria-y-rendimiento).

## Pregunta 40 · D

`find . -type f -name '*.log'` recorre desde el directorio actual. Selecciona solo archivos regulares cuyos nombres coinciden con el patrón; las comillas reservan la evaluación del patrón a `find`. [GNU Findutils, manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html) · [Bloque II, tema 4, § 5.8.1](../../bloque-02-tecnologia-basica/tema-04.md#581-navegación-archivos-y-directorios).

## Pregunta 41 · C

Un proceso preparado dispone de lo necesario para ejecutarse y espera CPU. Pasa a ejecución cuando el planificador lo selecciona y se le transfiere el control del procesador. [Bloque II, tema 4, § 2.1](../../bloque-02-tecnologia-basica/tema-04.md#21-procesos-e-hilos) · [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 42 · B

Btrfs es un sistema de archivos Linux que utiliza copy-on-write. Proporciona subvolúmenes e instantáneas basados en las capacidades de ese diseño. [Btrfs, características documentadas](https://btrfs.readthedocs.io/en/latest/Introduction.html) · [Bloque II, tema 4, § 5.5.3](../../bloque-02-tecnologia-basica/tema-04.md#553-otros-sistemas-locales).

## Pregunta 43 · D

El campo de tamaño de archivo en FAT32 admite como máximo 2³² − 1 bytes. Ese límite equivale a 4 GiB menos un byte. [Microsoft Learn, comparación de sistemas de archivos](https://learn.microsoft.com/en-us/windows/win32/fileio/filesystem-functionality-comparison) · [Bloque II, tema 4, § 4.4.1](../../bloque-02-tecnologia-basica/tema-04.md#441-fat-y-exfat).

## Pregunta 44 · A

Cuando `kill` se invoca sin indicar una señal, envía `SIGTERM`. Es una solicitud de terminación que el proceso puede gestionar según su configuración. [Manual de kill](https://man7.org/linux/man-pages/man1/kill.1.html) · [Bloque II, tema 4, § 5.8.6](../../bloque-02-tecnologia-basica/tema-04.md#586-procesos-memoria-y-rendimiento).

## Pregunta 45 · D

APT trabaja con repositorios y resuelve dependencias. `dpkg` realiza las operaciones de bajo nivel sobre los paquetes DEB del sistema. [Bloque II, tema 4, § 5.8.7](../../bloque-02-tecnologia-basica/tema-04.md#587-servicios-registros-y-paquetes).

## Pregunta 46 · C

ART (Android Runtime) ejecuta código de las aplicaciones en formato DEX en Android moderno. Su implementación combina distintos mecanismos de compilación y ejecución. [Android Open Source Project, runtime ART](https://source.android.com/docs/core/runtime) · [Bloque II, tema 4, § 7.2](../../bloque-02-tecnologia-basica/tema-04.md#72-android).

## Pregunta 47 · B

El thrashing aparece cuando una carga de trabajo provoca tantos fallos de página que el sistema emplea gran parte del tiempo en mover páginas. Queda así menos tiempo de CPU para el trabajo útil. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 48 · C

La base física del marco 12 es 12 × 4096 = 49 152. Al sumar el desplazamiento de 200 bytes se obtiene la dirección física 49 352. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 49 · C

El UUID está asociado al sistema de archivos. Los nombres de dispositivo pueden cambiar y el tipo de sistema de archivos puede coincidir en varias unidades. [Bloque II, tema 4, § 5.6](../../bloque-02-tecnologia-basica/tema-04.md#56-dispositivos-particiones-y-montaje).

## Pregunta 50 · B

NFU estima la frecuencia de acceso contando los intervalos en que el bit de referencia estuvo activo. LFU contabiliza referencias, mientras que LRU se basa en el momento del último uso. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 51 · B

En `tar -tzf copia.tar.gz`, `-t` lista las entradas, `-z` indica GZIP y `-f` introduce el nombre del archivo. Es una consulta del contenido del paquete. [GNU, manual de TAR](https://www.gnu.org/software/tar/manual/) · [Bloque II, tema 4, § 5.8.5](../../bloque-02-tecnologia-basica/tema-04.md#585-compresión-y-copias).

## Pregunta 52 · D

POSIX normaliza interfaces, utilidades y comportamientos de sistemas operativos de la tradición Unix con el fin de facilitar la portabilidad de aplicaciones. [The Open Group, especificación POSIX](https://pubs.opengroup.org/onlinepubs/9799919799/) · [Bloque II, tema 4, § 5.1](../../bloque-02-tecnologia-basica/tema-04.md#51-origen-familias-y-arquitectura).

## Pregunta 53 · A

`ctime` registra cambios en los metadatos del inodo, como la propiedad o los permisos. `chown` cambia la propiedad aunque los bytes del archivo se mantengan. [Manual de inode](https://man7.org/linux/man-pages/man7/inode.7.html) · [Bloque II, tema 4, § 5.5.1](../../bloque-02-tecnologia-basica/tema-04.md#551-vfs-inodos-y-tipos-de-archivos).

## Pregunta 54 · B

La sección Memoria del Monitor de Actividad muestra la presión de memoria, la memoria comprimida y el espacio de intercambio que utiliza macOS. [Apple, uso de memoria en el Monitor de Actividad](https://support.apple.com/es-es/guide/activity-monitor/-actmntr1004/mac) · [Bloque II, tema 4, § 5.1](../../bloque-02-tecnologia-basica/tema-04.md#51-origen-familias-y-arquitectura).

## Pregunta 55 · B

El bloque de control de proceso (PCB) conserva datos como el identificador, el estado y el contexto de ejecución. El núcleo usa esa información para gestionar y reanudar el proceso. [Bloque II, tema 4, § 2.1](../../bloque-02-tecnologia-basica/tema-04.md#21-procesos-e-hilos).

## Pregunta 56 · C

El planificador selecciona el proceso o hilo. El dispatcher aplica esa decisión guardando el contexto anterior, cargando el seleccionado y transfiriéndole el control. [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 57 · D

BitLocker cifra volúmenes de Windows para proteger los datos almacenados. En un volumen del sistema puede integrarse con mecanismos de validación del arranque como el TPM. [Microsoft Learn, BitLocker](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/) · [Bloque II, tema 4, § 4.4.2](../../bloque-02-tecnologia-basica/tema-04.md#442-ntfs) · [Bloque II, tema 4, § 4.5](../../bloque-02-tecnologia-basica/tema-04.md#45-registro-usuarios-y-seguridad).

## Pregunta 58 · A

Cada enlace duro es un nombre que referencia el mismo inodo. `unlink` elimina uno de esos nombres y el otro sigue dando acceso al contenido. [POSIX, unlink](https://pubs.opengroup.org/onlinepubs/9799919799/functions/unlink.html) · [Bloque II, tema 4, § 3.3](../../bloque-02-tecnologia-basica/tema-04.md#33-rutas-enlaces-y-acceso) · [Bloque II, tema 4, § 5.5.1](../../bloque-02-tecnologia-basica/tema-04.md#551-vfs-inodos-y-tipos-de-archivos).

## Pregunta 59 · C

La multitarea preventiva permite al sistema interrumpir una tarea en ejecución, por ejemplo, al agotarse su turno, y ceder la CPU a otra tarea preparada. [Bloque II, tema 4, § 1.2](../../bloque-02-tecnologia-basica/tema-04.md#12-clasificación) · [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 60 · A

Un extent describe una región de bloques consecutivos mediante su inicio y su longitud. Una sola entrada puede representar así varios bloques del archivo. [Linux Kernel, extents en ext4](https://docs.kernel.org/filesystems/ext4/ifork.html#extent-tree) · [Bloque II, tema 4, § 3.2](../../bloque-02-tecnologia-basica/tema-04.md#32-asignación-espacio-libre-y-recuperación) · [Bloque II, tema 4, § 5.5](../../bloque-02-tecnologia-basica/tema-04.md#55-sistemas-de-archivos-unix-y-linux).

## Pregunta 61 · C

`tasklist` lista los procesos en ejecución desde la consola de Windows. Su salida habitual incluye el nombre de imagen y el PID. [Microsoft Learn, tasklist](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist) · [Bloque II, tema 4, § 4.7.3](../../bloque-02-tecnologia-basica/tema-04.md#473-procesos-servicios-y-sistema).

## Pregunta 62 · C

Binder es un mecanismo de comunicación entre procesos de Android. Permite que aplicaciones y servicios intercambien peticiones mediante interfaces definidas. [Android Open Source Project, Binder](https://source.android.com/docs/core/architecture/ipc/binder-overview) · [Bloque II, tema 4, § 7.2](../../bloque-02-tecnologia-basica/tema-04.md#72-android).

## Pregunta 63 · C

SJF no preventivo ejecuta las ráfagas en el orden 2, 4 y 6. Los tiempos de espera son 0, 2 y 6, así que la media es 8/3 unidades. [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 64 · D

Una llamada al sistema cruza la interfaz controlada entre modo usuario y núcleo. El núcleo comprueba la petición y, si procede, ejecuta el servicio protegido. [Bloque II, tema 4, § 1.3](../../bloque-02-tecnologia-basica/tema-04.md#13-elementos-constitutivos) · [Bloque II, tema 4, § 1.4](../../bloque-02-tecnologia-basica/tema-04.md#14-arquitecturas-del-núcleo).

## Pregunta 65 · C

`systemctl enable ejemplo.service` crea los enlaces de instalación que incorporan la unidad al arranque previsto. Para arrancarla en esa misma operación se puede añadir `--now`. [systemd, manual de systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [Bloque II, tema 4, § 5.8.7](../../bloque-02-tecnologia-basica/tema-04.md#587-servicios-registros-y-paquetes).

## Pregunta 66 · C

Los campos se leen como minuto 30, hora 8, cualquier día de mes, cualquier mes y días de semana del 1 al 5. La ejecución es a las 08:30 de lunes a viernes. [Manual de crontab](https://man7.org/linux/man-pages/man5/crontab.5.html) · [Bloque II, tema 4, § 5.8.7](../../bloque-02-tecnologia-basica/tema-04.md#587-servicios-registros-y-paquetes).

## Pregunta 67 · C

Linux hereda la ACL predeterminada del directorio y prescinde de la umask. El modo solicitado 0666 retira los permisos de ejecución de la ACL heredada. Quedan `rw-r-----`, es decir, 0640. [Manual de umask](https://man7.org/linux/man-pages/man2/umask.2.html) · [Bloque II, tema 4, § 5.7.3](../../bloque-02-tecnologia-basica/tema-04.md#573-permisos-especiales-umask-y-acl).

## Pregunta 68 · A

Un mutex controla la entrada exclusiva y asocia la liberación a reglas de propiedad. Un semáforo contador tiene un número de permisos y puede representar varias unidades disponibles de un recurso. [Bloque II, tema 4, § 2.3.2](../../bloque-02-tecnologia-basica/tema-04.md#232-sincronización-y-espera-por-recursos).

## Pregunta 69 · A

Las entradas heredadas de una lista de acceso proceden de contenedores superiores. La herencia se aplica según las reglas de propagación de las entradas. [Bloque II, tema 4, § 4.4.2](../../bloque-02-tecnologia-basica/tema-04.md#442-ntfs) · [Bloque II, tema 4, § 4.5](../../bloque-02-tecnologia-basica/tema-04.md#45-registro-usuarios-y-seguridad).

## Pregunta 70 · C

Cada hilo mantiene su propia pila de ejecución, además de su contexto de CPU. Los hilos de un mismo proceso comparten recursos como el espacio de direcciones. [Bloque II, tema 4, § 2.1](../../bloque-02-tecnologia-basica/tema-04.md#21-procesos-e-hilos).

## Pregunta 71 · A

Con FIFO, aumentar el número de marcos puede aumentar los fallos para determinadas secuencias de acceso. Ese comportamiento se denomina anomalía de Belady. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 72 · A

La Hardware Abstraction Layer (HAL) oculta a otras partes del núcleo de Windows ciertas diferencias entre plataformas, como detalles de interrupciones y dispositivos de bajo nivel. [Microsoft Learn, componentes del modo kernel](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/windows-kernel-mode-components) · [Bloque II, tema 4, § 1.4](../../bloque-02-tecnologia-basica/tema-04.md#14-arquitecturas-del-núcleo) · [Bloque II, tema 4, § 4.1](../../bloque-02-tecnologia-basica/tema-04.md#41-evolución-y-arquitectura).

## Pregunta 73 · A

Los valores del Registro guardan datos de configuración. Las claves y subclaves sirven para organizarlos jerárquicamente. [Bloque II, tema 4, § 4.5](../../bloque-02-tecnologia-basica/tema-04.md#45-registro-usuarios-y-seguridad).

## Pregunta 74 · D

El metarchivo `$Bitmap` representa la ocupación de los clústeres del volumen NTFS. Su mapa de bits distingue el espacio asignado del que se puede utilizar para nuevas asignaciones. [Microsoft Learn, metarchivos reservados de NTFS](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-fscc/b04c3bd0-79dc-4e58-b8ed-74f19fc2ea0a) · [Bloque II, tema 4, § 4.4.2](../../bloque-02-tecnologia-basica/tema-04.md#442-ntfs).

## Pregunta 75 · B

La DACL contiene entradas de control de acceso que conceden o deniegan permisos sobre un objeto a usuarios o grupos. El sistema las usa al decidir si concede el acceso solicitado. [Microsoft Learn, ACL y DACL](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control-lists) · [Bloque II, tema 4, § 4.5](../../bloque-02-tecnologia-basica/tema-04.md#45-registro-usuarios-y-seguridad).

## Pregunta 76 · D

Cuando persiste la presión de memoria en iOS o iPadOS, el sistema puede terminar aplicaciones para recuperar memoria. El informe jetsam registra las circunstancias de esa terminación. [Apple Developer, informes jetsam](https://developer.apple.com/documentation/xcode/identifying-high-memory-use-with-jetsam-event-reports) · [Bloque II, tema 4, § 7.3](../../bloque-02-tecnologia-basica/tema-04.md#73-ios-y-ipados).

## Pregunta 77 · B

El superbloque contiene parámetros globales del sistema de archivos. Los inodos describen objetos individuales y las entradas de directorio relacionan nombres con ellos. [Documentación del núcleo Linux, superbloque ext4](https://docs.kernel.org/filesystems/ext4/super.html) · [Bloque II, tema 4, § 5.5.2](../../bloque-02-tecnologia-basica/tema-04.md#552-familia-ext).

## Pregunta 78 · A

Los volúmenes de un contenedor APFS comparten su capacidad disponible. Un volumen puede crecer utilizando espacio libre del mismo contenedor. [Apple, formatos de sistemas de archivos](https://support.apple.com/guide/disk-utility/file-system-formats-dsku19ed921c/mac) · [Bloque II, tema 4, § 7.3](../../bloque-02-tecnologia-basica/tema-04.md#73-ios-y-ipados).

## Pregunta 79 · A

En tiempo real duro, cumplir el plazo es una condición de corrección de la tarea. Si la respuesta se produce tarde, el sistema ha fallado en el requisito temporal aunque su contenido sea correcto. [Bloque II, tema 4, § 1.2](../../bloque-02-tecnologia-basica/tema-04.md#12-clasificación).

## Pregunta 80 · C

SquashFS permite empaquetar un sistema de archivos comprimido de solo lectura. Se utiliza habitualmente en imágenes de distribución. [Bloque II, tema 4, § 5.5.3](../../bloque-02-tecnologia-basica/tema-04.md#553-otros-sistemas-locales).

## Pregunta 81 · D

El objetivo `multi-user.target` representa el funcionamiento multiusuario sin requerir el inicio gráfico. `graphical.target` añade el entorno gráfico. [Bloque II, tema 4, § 5.2](../../bloque-02-tecnologia-basica/tema-04.md#52-arranque-y-servicios).

## Pregunta 82 · D

`grep -Fi ERROR registro.log` usa `-F` para buscar la cadena como texto literal y `-i` para ignorar la diferencia entre mayúsculas y minúsculas. [GNU, manual de grep](https://www.gnu.org/software/grep/manual/grep.html) · [Bloque II, tema 4, § 5.8.2](../../bloque-02-tecnologia-basica/tema-04.md#582-texto-búsqueda-y-filtrado).

## Pregunta 83 · B

El journaling registra operaciones previstas en un diario. Tras una interrupción, el sistema de archivos puede usar ese registro para recuperar una estructura coherente. [Bloque II, tema 4, § 3.2](../../bloque-02-tecnologia-basica/tema-04.md#32-asignación-espacio-libre-y-recuperación) · [Bloque II, tema 4, § 5.5.2](../../bloque-02-tecnologia-basica/tema-04.md#552-familia-ext).

## Pregunta 84 · D

El acceso provoca un fallo de página. El sistema operativo carga la página válida y actualiza la traducción antes de reanudar el acceso. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 85 · D

A ejecuta de 0 a 2, B de 2 a 4 y A de 4 a 6. En su segundo turno, B necesita una unidad más, por lo que acaba en t = 7. [Bloque II, tema 4, § 2.2](../../bloque-02-tecnologia-basica/tema-04.md#22-planificación-del-procesador).

## Pregunta 86 · A

`pagefile.sys` respalda determinadas páginas modificadas y su capacidad contribuye al límite de memoria comprometida en Windows. [Microsoft Learn, archivo de paginación](https://learn.microsoft.com/en-us/windows/client-management/introduction-page-file) · [Bloque II, tema 4, § 4.2.2](../../bloque-02-tecnologia-basica/tema-04.md#422-creación-de-procesos-y-memoria-en-windows).

## Pregunta 87 · A

La fragmentación externa distribuye el espacio libre en huecos separados. Puede existir suficiente memoria libre total y aun así faltar una zona continua del tamaño requerido. [Bloque II, tema 4, § 2.4](../../bloque-02-tecnologia-basica/tema-04.md#24-gestión-de-memoria).

## Pregunta 88 · A

Si todas las solicitudes avanzan en el mismo orden, la cadena de espera siempre apunta a recursos de orden superior. Así resulta imposible cerrar un ciclo de espera. [Bloque II, tema 4, § 2.3.2](../../bloque-02-tecnologia-basica/tema-04.md#232-sincronización-y-espera-por-recursos).

## Pregunta 89 · C

Con el cifrado basado en archivos, los datos pueden estar protegidos por claves diferentes. Los datos protegidos por credenciales siguen inaccesibles hasta el desbloqueo del usuario. [Android Open Source Project, cifrado basado en archivos](https://source.android.com/docs/security/features/encryption/file-based) · [Bloque II, tema 4, § 7.2](../../bloque-02-tecnologia-basica/tema-04.md#72-android).

## Pregunta 90 · C

Android clasifica los procesos según la importancia de sus componentes. Los procesos en caché pueden finalizarse para liberar memoria que necesitan aplicaciones activas. [Android Developers, procesos y ciclo de vida de aplicaciones](https://developer.android.com/guide/components/activities/process-lifecycle) · [Bloque II, tema 4, § 7.2](../../bloque-02-tecnologia-basica/tema-04.md#72-android).

## Pregunta 91 · C

ext3 evolucionó a partir de ext2 añadiendo un diario de cambios. El diario facilita recuperar la consistencia del sistema de archivos tras una interrupción. [Linux Kernel, ext3](https://docs.kernel.org/filesystems/ext3.html) · [Bloque II, tema 4, § 5.5.2](../../bloque-02-tecnologia-basica/tema-04.md#552-familia-ext).

## Pregunta 92 · D

El código principal `R` de `ps` aplica a tareas que se están ejecutando o que están listas para ejecutarse en una CPU disponible. [Manual de ps, códigos de estado](https://man7.org/linux/man-pages/man1/ps.1.html) · [Bloque II, tema 4, § 5.8.6](../../bloque-02-tecnologia-basica/tema-04.md#586-procesos-memoria-y-rendimiento).

## Pregunta 93 · C

`execve()` sustituye la imagen del proceso que hizo la llamada y mantiene su PID. La creación de un proceso hijo corresponde a una operación como `fork()`. [Manual de Linux, execve](https://man7.org/linux/man-pages/man2/execve.2.html) · [Bloque II, tema 4, § 5.1.1](../../bloque-02-tecnologia-basica/tema-04.md#511-creación-de-procesos-y-memoria-en-unix-y-linux).

## Pregunta 94 · B

Windows Boot Manager transfiere el control al cargador de la instalación elegida. `winload` carga el núcleo y los controladores de inicio aplicables. [Bloque II, tema 4, § 4.2](../../bloque-02-tecnologia-basica/tema-04.md#42-arranque-procesos-y-servicios).

## Pregunta 95 · D

Por defecto, Android asigna un UID Linux propio a cada aplicación. El núcleo usa esa identidad y los permisos de los archivos para hacer cumplir el aislamiento. [Android Open Source Project, aislamiento de aplicaciones](https://source.android.com/docs/security/app-sandbox) · [Bloque II, tema 4, § 7.2](../../bloque-02-tecnologia-basica/tema-04.md#72-android).

## Pregunta 96 · B

Los permisos efectivos de una entrada de usuario nominal están limitados por la máscara ACL. En este caso, la intersección conserva solo la lectura. [Bloque II, tema 4, § 5.7.3](../../bloque-02-tecnologia-basica/tema-04.md#573-permisos-especiales-umask-y-acl).

## Pregunta 97 · A

`services.exe` ejecuta el Administrador de control de servicios. Este administra la configuración y las operaciones del ciclo de vida de los servicios de Windows. [Microsoft Learn, Administrador de control de servicios](https://learn.microsoft.com/en-us/windows/win32/services/service-control-manager) · [Bloque II, tema 4, § 4.2](../../bloque-02-tecnologia-basica/tema-04.md#42-arranque-procesos-y-servicios).

## Pregunta 98 · B

Las tareas progresan en intervalos solapados porque el planificador alterna sus turnos. El núcleo ejecuta una tarea cada vez. [Bloque II, tema 4, § 2.3.1](../../bloque-02-tecnologia-basica/tema-04.md#231-concurrencia-y-comunicación-entre-procesos).

## Pregunta 99 · A

`dir /a` muestra entradas con todos los atributos, incluidas las ocultas y las de sistema. Se pueden añadir atributos al modificador para seleccionar categorías concretas. [Microsoft Learn, dir](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/dir) · [Bloque II, tema 4, § 4.7.1](../../bloque-02-tecnologia-basica/tema-04.md#471-archivos-y-directorios).

## Pregunta 100 · D

El procesamiento por lotes agrupa trabajos para ejecutarlos sin diálogo continuo con el usuario. La interacción se concentra en el envío del trabajo y la consulta de resultados. [Bloque II, tema 4, § 1.2](../../bloque-02-tecnologia-basica/tema-04.md#12-clasificación).

## Pregunta 101 · B

BYOD permite que el usuario utilice dispositivos de su propiedad con políticas de gestión y seguridad de la organización. [Bloque II, tema 4, § 7](../../bloque-02-tecnologia-basica/tema-04.md#7-sistemas-operativos-para-dispositivos-móviles) · [INAP · 2021-11-06 · pregunta 76](../../examenes/tai-l-2021.json).

## Pregunta 102 · C

Windows no puede cargar directamente una DLL de distinta arquitectura, pero RPC permite comunicación entre procesos de 32 y 64 bits, locales o remotos. [Bloque II, tema 4, § 4](../../bloque-02-tecnologia-basica/tema-04.md#4-sistemas-windows) · [INAP · 2023-09-17 · pregunta 32](../../examenes/tai-l-2023.json).

## Pregunta 103 · C

El kernel es el núcleo del sistema operativo, responsable de recursos y procesos; no el núcleo físico de la CPU. [Bloque II, tema 4, § 1](../../bloque-02-tecnologia-basica/tema-04.md#1-sistemas-operativos) · [INAP · 2023-09-17 · pregunta 61](../../examenes/tai-l-2023.json).

## Pregunta 104 · B

PenPoint OS es un sistema operativo histórico independiente, no una capa de personalización de Android. [Bloque II, tema 4, § 7](../../bloque-02-tecnologia-basica/tema-04.md#7-sistemas-operativos-para-dispositivos-móviles) · [INAP · 2023-09-17 · reserva 2](../../examenes/tai-l-2023.json).

## Pregunta 105 · B

El kernel gestiona los recursos del sistema: CPU, memoria, procesos y dispositivos. [Bloque II, tema 4, § 1](../../bloque-02-tecnologia-basica/tema-04.md#1-sistemas-operativos) · [INAP · 2024-12-14 · pregunta 26](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · D

Android NDK permite usar código nativo C/C++ y reutilizar bibliotecas nativas existentes. [Bloque II, tema 4, § 7](../../bloque-02-tecnologia-basica/tema-04.md#7-sistemas-operativos-para-dispositivos-móviles) · [INAP · 2024-12-14 · pregunta 27](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · D

Los hilos comparten espacio de direcciones de un proceso y permiten ejecutar tareas concurrentes. [Bloque II, tema 4, § 2](../../bloque-02-tecnologia-basica/tema-04.md#2-gestión-de-recursos) · [INAP · 2024-12-14 · pregunta 55](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · C

Android se construye sobre el kernel Linux, aunque incorpora su propia arquitectura de servicios y ejecución. [Bloque II, tema 4, § 7](../../bloque-02-tecnologia-basica/tema-04.md#7-sistemas-operativos-para-dispositivos-móviles) · [INAP · 2026-05-23 · pregunta 31](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · A

El sandbox aísla los recursos de cada app en iOS; el acceso entre aplicaciones necesita mecanismos autorizados. [Bloque II, tema 4, § 7](../../bloque-02-tecnologia-basica/tema-04.md#7-sistemas-operativos-para-dispositivos-móviles) · [INAP · 2026-05-23 · pregunta 32](../../examenes/tai-l-2026-a.json).

## Pregunta 110 · D

Round Robin asigna un quantum a cada proceso listo y rota los procesos cuando se agota. [Bloque II, tema 4, § 2](../../bloque-02-tecnologia-basica/tema-04.md#2-gestión-de-recursos) · [INAP · 2026-07-24 · pregunta 25](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 111 · B

/etc contiene archivos de configuración de sistema y aplicaciones en Unix/Linux. [Bloque II, tema 4, § 5](../../bloque-02-tecnologia-basica/tema-04.md#5-sistemas-unix-y-linux) · [INAP · 2026-07-24 · pregunta 29](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 112 · C

Android distingue interfaces HAL Wi-Fi de proveedor, supplicant y hostapd; la de hostapd gestiona el punto de acceso. [Android Open Source Project](https://source.android.com/docs/core/connect/wifi-hal) · [Bloque II, tema 4, § 7](../../bloque-02-tecnologia-basica/tema-04.md#7-sistemas-operativos-para-dispositivos-móviles) · [INAP · 2026-07-24 · pregunta 31](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 113 · D

El PCB guarda información del proceso: estado, identificador, contador de programa, registros y planificación. [Bloque II, tema 4, § 2](../../bloque-02-tecnologia-basica/tema-04.md#2-gestión-de-recursos) · [INAP · 2026-07-24 · pregunta 32](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 114 · A

Los archivos .dex contienen bytecode Dalvik/Android, empaquetado habitualmente dentro de APK o AAB. [Bloque II, tema 4, § 7](../../bloque-02-tecnologia-basica/tema-04.md#7-sistemas-operativos-para-dispositivos-móviles) · [INAP · 2026-07-24 · reserva 1](../../examenes/tai-l-2026-extraordinario.json).
