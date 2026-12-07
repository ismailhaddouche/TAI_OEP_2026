# Test II.4. Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** ¿Qué combinación corresponde a la arquitectura y al sistema de archivos de iOS moderno?

- a) Windows NT y NTFS.
- b) XNU y APFS.
- c) Linux y ext4.
- d) Darwin y FAT32 exclusivamente.

**2.** Con páginas de 4 KiB y direcciones virtuales de 32 bits, ¿cuántos bits identifican el desplazamiento?

- a) 10.
- b) 20.
- c) 16.
- d) 12.

**3.** En un programa concurrente se sospecha que existe una condición de carrera. Señale el comportamiento que la caracteriza.

- a) El resultado depende del orden temporal de accesos concurrentes no coordinados.
- b) El sistema sustituye una página de memoria por otra.
- c) Todos los hilos quedan bloqueados necesariamente para siempre.
- d) Se ejecuta exclusivamente un proceso sin recursos compartidos.

**4.** Para diagnosticar la conectividad de un equipo Windows, se necesita ver la configuración IP detallada de sus adaptadores. Indique el comando adecuado.

- a) `ipconfig /all`.
- b) `ipconfig /flushdns`.
- c) `hostname`.
- d) `net use`.

**5.** Tres procesos A, B y C llegan simultáneamente y requieren 6, 2 y 4 unidades de CPU. Si FCFS los atiende en ese orden sin sobrecarga, ¿cuál es su espera media?

- a) 6 unidades.
- b) 12 unidades.
- c) 14/3 unidades.
- d) 4 unidades.

**6.** Seleccione el archivo de Windows en el que se almacena la información necesaria para reanudar el sistema tras hibernar.

- a) `ntds.dit`.
- b) `pagefile.sys`.
- c) `hiberfil.sys`.
- d) `boot.ini`.

**7.** Un script de PowerShell debe filtrar una colección por el valor de una propiedad de sus objetos. El cmdlet adecuado es:

- a) `Format-Table`.
- b) `Where-Object`.
- c) Select-Object exclusivamente como selección de propiedades.
- d) `Out-File`.

**8.** Un disco externo se utilizará para intercambiar archivos de más de 4 GiB entre Windows y macOS. Seleccione el formato con soporte nativo habitual de lectura y escritura en ambos sistemas.

- a) ext2.
- b) FAT32.
- c) exFAT.
- d) NTFS en cualquier configuración.

**9.** Un segmento tiene dirección base 8000 y longitud de 600 bytes. Si los desplazamientos válidos empiezan en cero, ¿qué ocurre al intentar acceder al desplazamiento 600?

- a) El acceso es inválido: el último desplazamiento válido es 599.
- b) Dirección física 600 válida.
- c) Dirección física 8600 válida.
- d) Dirección física 8000 válida.

**10.** En los estados de hilo documentados de Windows NT, ¿qué significa Standby?

- a) Ejecutándose ya en un procesador.
- b) Finalizado y pendiente de recogida por el padre.
- c) Seleccionado como próximo hilo para un procesador.
- d) En espera de una operación de E/S necesariamente.

**11.** ¿Qué cmdlet se prefiere para consultar instancias CIM en sustitución del uso histórico de WMIC?

- a) `Get-CimInstance`.
- b) `Get-ChildItem`.
- c) `Get-Content`.
- d) `Get-Acl`.

**12.** En un planificador por prioridades, algunas tareas de baja prioridad esperan indefinidamente. Identifique la técnica con la que se puede mitigar ese problema.

- a) Envejecimiento (aging).
- b) Paginación por demanda exclusivamente.
- c) Fragmentación interna.
- d) Exclusión mutua.

**13.** ¿Qué estructura de NTFS contiene registros de archivos y directorios?

- a) `$Bitmap`.
- b) `$MFT`.
- c) `$Secure`.
- d) `$LogFile`.

**14.** En comparación con un núcleo monolítico clásico, señale la afirmación que describe un micronúcleo.

- a) Ejecuta necesariamente todos los controladores en modo privilegiado.
- b) Desplaza diversos servicios a procesos separados del núcleo.
- c) No admite comunicación entre procesos.
- d) Carece de mecanismos de planificación.

**15.** Al comparar el modo de ejecución de Linux en WSL 1 y WSL 2, señale la afirmación correcta.

- a) WSL 2 ejecuta un núcleo Linux en una máquina virtual ligera.
- b) WSL 2 traduce únicamente llamadas al sistema sin núcleo Linux.
- c) WSL 1 ejecuta un núcleo Linux en una máquina virtual ligera.
- d) Ambos requieren siempre arranque dual.

**16.** ¿Qué proceso está asociado a los servicios de seguridad local y autenticación de Windows?

- a) `smss.exe`.
- b) `csrss.exe exclusivamente`.
- c) `lsass.exe`.
- d) `explorer.exe`.

**17.** ¿Qué sistema virtual expone información sobre procesos en Linux?

- a) SquashFS.
- b) procfs.
- c) NFS.
- d) ext4.

**18.** ¿Qué comando ADB copia un archivo desde un dispositivo autorizado al ordenador?

- a) `adb devices`.
- b) `adb install`.
- c) `adb push`.
- d) `adb pull`.

**19.** ¿Qué comando añade al usuario ana al grupo suplementario soporte sin eliminar las pertenencias suplementarias existentes, si ambos existen?

- a) `usermod -aG soporte ana`.
- b) `groupadd ana soporte`.
- c) `useradd -g soporte ana`.
- d) `usermod -G soporte ana`.

**20.** Tras una llamada exitosa a `fork()` en Unix, ¿qué valor recibe el proceso hijo?

- a) `0`.
- b) `−1`.
- c) `El PID del padre`.
- d) `Su propio PID`.

**21.** En un directorio escribible por varios usuarios se quiere restringir quién puede borrar o renombrar las entradas. Indique el bit especial adecuado.

- a) Bit de lectura del propietario.
- b) SGID exclusivamente.
- c) SUID.
- d) Sticky bit.

**22.** ¿Qué archivo contiene la base de datos de Active Directory Domain Services en un controlador de dominio?

- a) `NTUSER.DAT`.
- b) `SAM`.
- c) `ntds.dit`.
- d) `pagefile.sys`.

**23.** ¿Qué archivo contiene los hashes de contraseñas de cuentas locales en sistemas Linux con shadow?

- a) `/etc/group`.
- b) `/etc/hosts`.
- c) `/etc/shadow`.
- d) `/etc/passwd`.

**24.** Señale la situación que corresponde a la inanición de una tarea en un sistema multitarea.

- a) Todas las tareas deben estar necesariamente bloqueadas.
- b) La tarea se ejecuta sin interrupciones hasta terminar.
- c) Puede esperar indefinidamente aunque otras tareas continúen progresando.
- d) El proceso ya ha terminado y su padre no lo ha recogido.

**25.** En el problema productor-consumidor, un búfer vacío de capacidad 10 utiliza semáforos empty, full y mutex. ¿Cuáles son sus valores iniciales habituales?

- a) 10, 0 y 1.
- b) 1, 0 y 10.
- c) 0, 10 y 1.
- d) 10, 10 y 0.

**26.** ¿Qué cmdlet consulta los servicios de Windows?

- a) `Get-Item`.
- b) `Get-EventLog exclusivamente`.
- c) `Get-Process`.
- d) `Get-Service`.

**27.** ¿Qué arquitectura de núcleo utiliza Linux?

- a) Micronúcleo puro.
- b) Arquitectura DOS de 16 bits.
- c) Monolítica modular.
- d) Núcleo exclusivamente de espacio de usuario.

**28.** En Linux, se crea un directorio solicitando `0777` con `umask 0022`. Su directorio padre no tiene bit setgid ni ACL predeterminadas. ¿Qué modo resulta?

- a) `0755`.
- b) `0775`.
- c) `0644`.
- d) `0777`.

**29.** ¿Cuál de los siguientes sistemas pertenece a la familia histórica de Windows basada en MS-DOS?

- a) Windows 7.
- b) Windows 98.
- c) Windows 2000.
- d) Windows XP.

**30.** Exprese los permisos `rwxr-x---` en notación octal.

- a) `755`.
- b) `760`.
- c) `750`.
- d) `740`.

**31.** ¿Qué archivo de un APK declara componentes y permisos de la aplicación?

- a) `lib/ como archivo único`.
- b) `AndroidManifest.xml`.
- c) `resources.arsc`.
- d) `classes.dex`.

**32.** En NRU, ¿qué clase de página se prefiere sustituir si están presentes todas las clases?

- a) R=1, M=1.
- b) R=0, M=0.
- c) R=1, M=0.
- d) R=0, M=1.

**33.** Señale la diferencia habitual entre la tubería de PowerShell y la de CMD.

- a) Transporta exclusivamente bytes de archivos binarios.
- b) Solo admite salida de error.
- c) Puede transportar objetos con propiedades y métodos entre cmdlets.
- d) No permite encadenar comandos.

**34.** Con tres marcos vacíos y la secuencia de referencias 1, 2, 3, 1, 4, 2, ¿cuántos fallos de página produce FIFO?

- a) 6.
- b) 5.
- c) 3.
- d) 4.

**35.** Un archivo de 9000 bytes ocupa clústeres de 4096 bytes, sin compresión ni otras optimizaciones. ¿Cuánto espacio asignado queda sin utilizar?

- a) 3096 bytes.
- b) 8192 bytes.
- c) 3288 bytes.
- d) 3192 bytes.

**36.** Un proceso ya ha terminado y su padre todavía no ha recogido su estado de salida. Seleccione el código de estado principal que mostraría `ps`.

- a) `S`.
- b) `Z`.
- c) `D`.
- d) `T`.

**37.** En Windows x64, ¿qué directorio contiene normalmente componentes de sistema de 32 bits?

- a) `ProgramData`.
- b) `SysWOW64`.
- c) `System32`.
- d) `WinSxS exclusivamente`.

**38.** Un planificador Round Robin reduce en exceso el quantum. Indique el efecto habitual de ese cambio.

- a) Convierte la planificación en SJF.
- b) Impide la ejecución de tareas interactivas.
- c) Elimina todos los cambios de contexto.
- d) Aumenta la frecuencia de cambios de contexto.

**39.** En Linux, ¿qué valor nice corresponde habitualmente a la prioridad relativa más favorable de las siguientes para tareas normales?

- a) −20.
- b) 10.
- c) 0.
- d) 19.

**40.** ¿Qué expresión GNU find busca únicamente archivos regulares cuyo nombre termina en .log desde el directorio actual?

- a) `find . -type f -name '.log'`.
- b) `find . -type f -name '*.log'`.
- c) `find . -name '*.log' -type l`.
- d) `find . -type d -name '*.log'`.

**41.** En el modelo clásico, un proceso preparado se encuentra:

- a) Finalizado y pendiente de recogida.
- b) A la espera de que termine una operación de E/S necesariamente.
- c) A la espera de que se le asigne CPU.
- d) Ejecutándose obligatoriamente.

**42.** Se necesita en Linux un sistema de archivos con copy-on-write, subvolúmenes e instantáneas. Seleccione el que ofrece estas características.

- a) FAT16.
- b) procfs.
- c) Btrfs.
- d) ext2.

**43.** ¿Cuál es el tamaño máximo de un archivo FAT32?

- a) 4 GiB − 1 byte.
- b) 32 GiB.
- c) 4 GiB exactos.
- d) 2 GiB − 1 byte.

**44.** Se ejecuta `kill` con un PID válido, sin especificar ninguna señal. De forma predeterminada se envía:

- a) `SIGINT`.
- b) `SIGTERM`.
- c) `SIGSTOP`.
- d) `SIGKILL`.

**45.** En un sistema Debian, ¿qué comando actualiza los índices de paquetes sin actualizar por sí mismo todos los paquetes instalados?

- a) `apt update`.
- b) `rpm -qa`.
- c) `dpkg -i`.
- d) `apt upgrade`.

**46.** ¿Qué componente ejecuta habitualmente código DEX en versiones modernas de Android?

- a) Dalvik como entorno actual obligatorio.
- b) Binder.
- c) XNU.
- d) ART.

**47.** Al analizar la memoria de un sistema, indique cuál de los fenómenos descritos constituye thrashing.

- a) Exceso de paginación que reduce el progreso útil de los procesos.
- b) El agotamiento de los identificadores de usuarios.
- c) La ejecución simultánea de instrucciones vectoriales.
- d) El almacenamiento duplicado de archivos mediante enlaces duros.

**48.** Si una página virtual se asigna al marco físico 12 y el desplazamiento es 200, con páginas de 4096 bytes, ¿qué dirección física resulta?

- a) 49152.
- b) 49352.
- c) 12200.
- d) 49552.

**49.** ¿Qué archivo contiene las declaraciones de sistemas de archivos y opciones de montaje?

- a) `/etc/nsswitch.conf`.
- b) `/etc/fstab`.
- c) `/etc/hosts`.
- d) `/etc/login.defs`.

**50.** Con tres marcos vacíos y la secuencia 1, 2, 3, 1, 4, 2, ¿cuántos fallos de página produce LRU?

- a) 4.
- b) 3.
- c) 5.
- d) 6.

**51.** ¿Qué comando GNU tar lista el contenido de un archivo TAR comprimido con GZIP indicando explícitamente la opción de descompresión GZIP, sin extraerlo?

- a) `tar -xzf copia.tar.gz`.
- b) `tar -tzf copia.tar.gz`.
- c) `tar -tvf copia.tar`.
- d) `tar -czf copia.tar.gz`.

**52.** ¿Qué estándar define interfaces de sistemas operativos orientadas a la portabilidad de aplicaciones Unix?

- a) SICRES.
- b) NTFS.
- c) UEFI.
- d) POSIX.

**53.** En Linux, se cambia el propietario de un archivo con `chown` sin leer ni modificar su contenido. ¿Qué marca temporal del inodo registra el cambio de estado?

- a) `mtime`.
- b) `atime`.
- c) `ctime`.
- d) `btime`.

**54.** ¿Qué archivo contiene la identificación específica de Red Hat Enterprise Linux y distribuciones compatibles?

- a) `/etc/resolv.conf`.
- b) `/etc/fstab`.
- c) `/etc/redhat-release`.
- d) `/proc/version`.

**55.** En el modelo clásico, el PCB mantiene información de control sobre cada proceso. Señale cuál se conserva en ese bloque.

- a) Solo el contenido de su memoria caché.
- b) Estado, identificador y contexto de ejecución, entre otros datos.
- c) Únicamente su código fuente.
- d) Exclusivamente los permisos de sus archivos.

**56.** ¿Qué mecanismo materializa la decisión del planificador mediante el cambio de contexto y la transferencia del control?

- a) Sistema de archivos virtual.
- b) Cargador de arranque.
- c) Controlador de DMA.
- d) Dispatcher.

**57.** Se requiere cifrar un volumen completo en un equipo Windows con una configuración compatible. Identifique el mecanismo adecuado.

- a) EFS exclusivamente.
- b) AppLocker.
- c) BitLocker.
- d) UAC.

**58.** Dos enlaces duros apuntan al mismo archivo. Se elimina uno mediante unlink y no existen otras operaciones. ¿Qué sucede?

- a) El otro nombre continúa permitiendo acceder al archivo.
- b) Se elimina necesariamente el contenido y ambos nombres.
- c) El otro enlace pasa a ser simbólico.
- d) El sistema crea obligatoriamente una copia del archivo.

**59.** ¿Qué caracteriza la multitarea preventiva?

- a) Las tareas solo se ejecutan por lotes.
- b) El sistema operativo puede retirar el procesador a una tarea en ejecución.
- c) Cada proceso requiere un procesador físico exclusivo.
- d) Cada tarea debe ceder voluntariamente la CPU.

**60.** En la organización de un sistema de archivos, un extent se describe como:

- a) Una cadena de nombres de usuario.
- b) Una copia del directorio raíz exclusivamente.
- c) Una tabla de procesos bloqueados.
- d) Un rango de bloques consecutivos identificado mediante inicio y longitud.

**61.** ¿Qué comando permite consultar los procesos en ejecución desde CMD?

- a) `tasklist`.
- b) `taskkill`.
- c) `net share`.
- d) `sc stop`.

**62.** ¿Qué mecanismo de Android facilita la comunicación entre procesos?

- a) Binder.
- b) UIKit.
- c) GPO.
- d) APFS.

**63.** Para tres procesos disponibles inicialmente de duración 6, 2 y 4 unidades, ¿cuál es la espera media con SJF no preventivo, sin sobrecarga?

- a) 14/3 unidades.
- b) 4 unidades.
- c) 2 unidades.
- d) 8/3 unidades.

**64.** Un programa que se ejecuta en modo usuario necesita solicitar un servicio privilegiado al núcleo. Indique el mecanismo que permite hacerlo.

- a) Acceso directo a cualquier registro privilegiado.
- b) Montaje de un sistema de archivos exclusivamente.
- c) Llamada al sistema.
- d) Cambio de extensión del ejecutable.

**65.** ¿Qué orden systemd configura el inicio automático de una unidad con las dependencias de instalación pertinentes, sin iniciarla por sí sola?

- a) `systemctl status ejemplo.service`.
- b) `systemctl start ejemplo.service`.
- c) `systemctl reload ejemplo.service`.
- d) `systemctl enable ejemplo.service`.

**66.** En un crontab de usuario, ¿cuándo se ejecuta una tarea con la expresión 30 8 * * 1-5?

- a) A las 08:30 de lunes a viernes.
- b) Cada 30 minutos entre las 08:00 y las 08:59.
- c) A las 08:30 los cinco primeros días del mes.
- d) A las 08:30 de sábado a miércoles.

**67.** Un programa solicita modo 0666 para un archivo nuevo con umask 0027, sin ACL predeterminadas. ¿Qué modo resulta?

- a) `0647`.
- b) `0640`.
- c) `0750`.
- d) `0639`.

**68.** Compare un mutex con un semáforo contador en el modelo clásico. Señale la afirmación correcta.

- a) El mutex representa varias unidades de un recurso y el semáforo reserva una única unidad.
- b) El mutex permite que una tarea distinta de la que lo adquirió lo libere; el semáforo exige un propietario.
- c) Los dos almacenan una cuenta de recursos disponibles, pero el semáforo no permite esperar.
- d) El mutex impone exclusión mutua con reglas de propiedad; el semáforo puede representar varias unidades de un recurso.

**69.** ¿Qué comando permite consultar las listas de control de acceso de archivos NTFS desde la consola?

- a) `netstat`.
- b) `tasklist`.
- c) `icacls`.
- d) `ipconfig`.

**70.** Varios hilos pertenecen al mismo proceso. De los recursos siguientes, indique el que es propio de cada hilo en el modelo habitual.

- a) El espacio completo de direcciones virtuales del proceso.
- b) La tabla de archivos abiertos del proceso necesariamente independiente.
- c) Su pila de ejecución.
- d) El código ejecutable necesariamente duplicado.

**71.** ¿Qué algoritmo de reemplazo puede presentar la anomalía de Belady en su modelo clásico?

- a) Óptimo.
- b) Ninguno de los anteriores.
- c) FIFO.
- d) LRU.

**72.** ¿Qué componente de Windows NT abstrae diferencias del hardware?

- a) SAM.
- b) MFT.
- c) BCD.
- d) HAL.

**73.** ¿Qué raíz del Registro de Windows contiene la configuración del usuario actual?

- a) `HKEY_CURRENT_CONFIG`.
- b) `HKEY_CLASSES_ROOT`.
- c) `HKEY_LOCAL_MACHINE`.
- d) `HKEY_CURRENT_USER`.

**74.** El sistema necesita determinar qué clústeres de un volumen NTFS están asignados y cuáles están libres. Identifique la estructura que contiene esa información.

- a) `$Secure`.
- b) `$LogFile`.
- c) `$MFTMirr`.
- d) `$Bitmap`.

**75.** ¿Qué lista de control de acceso de Windows especifica las entradas de concesión y denegación de permisos?

- a) SACL.
- b) DACL.
- c) SID.
- d) BCD.

**76.** ¿Qué variable de entorno de CMD identifica el directorio del perfil del usuario?

- a) `%SystemDrive%`.
- b) `%USERPROFILE%`.
- c) `%SystemRoot%`.
- d) `%PATH%`.

**77.** ¿Qué comando muestra la ocupación de inodos de los sistemas de archivos montados?

- a) `du -sh`.
- b) `df -i`.
- c) `lsusb`.
- d) `free -h`.

**78.** La empresa proporciona el dispositivo móvil, pero permite que el trabajador lo utilice también para fines personales. El modelo de gestión es:

- a) COPE.
- b) BYOD.
- c) COBO.
- d) CYOD.

**79.** ¿Qué característica distingue a un sistema de tiempo real duro?

- a) Los plazos son recomendaciones sin consecuencias funcionales.
- b) Todas las tareas se ejecutan por orden de llegada.
- c) La velocidad media de CPU debe superar un umbral fijo.
- d) El incumplimiento de un plazo temporal constituye un fallo del sistema.

**80.** ¿Cuál es el orden correcto de las capas de LVM desde el almacenamiento físico hasta los volúmenes lógicos?

- a) LV, PV, VG.
- b) PV, LV, VG.
- c) PV, VG, LV.
- d) VG, LV, PV.

**81.** ¿Qué orden permite consultar el diario del arranque actual para la unidad ejemplo.service?

- a) `systemctl enable ejemplo.service`.
- b) `dmesg -u ejemplo.service`.
- c) `crontab -l ejemplo.service`.
- d) `journalctl -b -u ejemplo.service`.

**82.** ¿Qué comando GNU grep selecciona líneas que contienen literalmente ERROR, sin distinguir mayúsculas de minúsculas?

- a) `grep -n ERROR registro.log`.
- b) `grep -c ERROR registro.log`.
- c) `grep -v ERROR registro.log`.
- d) `grep -Fi ERROR registro.log`.

**83.** ¿Cuál es la finalidad principal del journaling de un sistema de archivos?

- a) Cifrar automáticamente todos los datos.
- b) Facilitar la recuperación de consistencia después de un fallo.
- c) Garantizar una copia de seguridad independiente de todos los archivos.
- d) Evitar cualquier pérdida de escrituras pendientes.

**84.** Seleccione la estructura que actúa como caché de traducciones recientes de direcciones virtuales a físicas.

- a) GPT.
- b) PCB.
- c) MFT.
- d) TLB.

**85.** A y B llegan en t=0 con ráfagas de 5 y 3 unidades, respectivamente. Round Robin usa quantum 2, cola inicial A,B y coste de cambio nulo. ¿Cuándo termina B?

- a) En t=5.
- b) En t=7.
- c) En t=8.
- d) En t=6.

**86.** ¿Qué tipo de valor del Registro contiene una secuencia de cadenas?

- a) `REG_DWORD`.
- b) `REG_SZ`.
- c) `REG_MULTI_SZ`.
- d) `REG_QWORD`.

**87.** Hay memoria libre repartida en huecos separados entre regiones ocupadas. Indique cómo se denomina esta clase de fragmentación.

- a) Externa.
- b) Lógica por inodos.
- c) Interna.
- d) De instrucciones.

**88.** ¿Cuál de las siguientes NO es una de las cuatro condiciones necesarias clásicas de Coffman para que pueda producirse un interbloqueo?

- a) Planificación Round Robin.
- b) Exclusión mutua.
- c) Espera circular.
- d) Retención y espera.

**89.** ¿Qué herramienta permite desarrollar partes nativas de aplicaciones Android en C y C++?

- a) Xcode.
- b) SwiftUI.
- c) Android NDK.
- d) ADB exclusivamente.

**90.** ¿Qué directorio Linux contiene habitualmente la configuración específica del equipo?

- a) `/proc`.
- b) `/etc`.
- c) `/home`.
- d) `/dev`.

**91.** ¿Qué sistema incorporó journaling a la familia ext respecto de ext2?

- a) ext3.
- b) UFS.
- c) FAT32.
- d) F2FS.

**92.** ¿Qué código principal de ps representa tanto una tarea en ejecución como una lista para ejecutar?

- a) `R`.
- b) `D`.
- c) `S`.
- d) `I`.

**93.** ¿Qué rol FSMO de Active Directory tiene ámbito de bosque y permite modificar el esquema?

- a) Infrastructure Master.
- b) RID Master.
- c) PDC Emulator.
- d) Schema Master.

**94.** ¿Qué componente almacena la configuración moderna de arranque de Windows?

- a) `SAM`.
- b) `boot.ini en todas las versiones modernas`.
- c) `NTUSER.DAT`.
- d) `BCD`.

**95.** ¿Cuál es el orden general de procesamiento de GPO, sin excepciones de herencia o precedencia?

- a) OU, dominio, sitio, local.
- b) Local, sitio, dominio, OU.
- c) Sitio, OU, local, dominio.
- d) Dominio, local, OU, sitio.

**96.** ¿Qué comando consulta las ACL de un archivo en Linux cuando está instalada la utilidad correspondiente?

- a) `getfacl`.
- b) `getent`.
- c) `umask`.
- d) `chgrp`.

**97.** ¿Qué proceso de Windows implementa el administrador de control de servicios?

- a) `lsass.exe`.
- b) `explorer.exe`.
- c) `winlogon.exe`.
- d) `services.exe`.

**98.** Con páginas de 4096 bytes, ¿qué número de página y desplazamiento corresponden a la dirección virtual decimal 16400?

- a) 16 y 4.
- b) 3 y 16.
- c) 4 y 400.
- d) 4 y 16.

**99.** ¿Qué comando CMD muestra también los archivos ocultos de un directorio?

- a) `dir /a`.
- b) `dir /o`.
- c) `dir /s`.
- d) `dir /b`.

**100.** Para examinar los eventos de aplicaciones, sistema y seguridad de un equipo Windows, seleccione la consola correspondiente.

- a) `taskschd.msc`.
- b) `diskmgmt.msc`.
- c) `devmgmt.msc`.
- d) `eventvwr.msc`.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 26 | D | 51 | B | 76 | B |
| 2 | D | 27 | C | 52 | D | 77 | B |
| 3 | A | 28 | A | 53 | C | 78 | A |
| 4 | A | 29 | B | 54 | C | 79 | D |
| 5 | C | 30 | C | 55 | B | 80 | C |
| 6 | C | 31 | B | 56 | D | 81 | D |
| 7 | B | 32 | B | 57 | C | 82 | D |
| 8 | C | 33 | C | 58 | A | 83 | B |
| 9 | A | 34 | D | 59 | B | 84 | D |
| 10 | C | 35 | C | 60 | D | 85 | B |
| 11 | A | 36 | B | 61 | A | 86 | C |
| 12 | A | 37 | B | 62 | A | 87 | A |
| 13 | B | 38 | D | 63 | D | 88 | A |
| 14 | B | 39 | A | 64 | C | 89 | C |
| 15 | A | 40 | B | 65 | D | 90 | B |
| 16 | C | 41 | C | 66 | A | 91 | A |
| 17 | B | 42 | C | 67 | B | 92 | A |
| 18 | D | 43 | A | 68 | D | 93 | D |
| 19 | A | 44 | B | 69 | C | 94 | D |
| 20 | A | 45 | A | 70 | C | 95 | B |
| 21 | D | 46 | D | 71 | C | 96 | A |
| 22 | C | 47 | A | 72 | D | 97 | D |
| 23 | C | 48 | B | 73 | D | 98 | D |
| 24 | C | 49 | B | 74 | D | 99 | A |
| 25 | A | 50 | C | 75 | B | 100 | D |
