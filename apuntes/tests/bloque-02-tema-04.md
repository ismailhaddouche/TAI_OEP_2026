# Test II.4. Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** ¿Qué combinación corresponde a la arquitectura y al sistema de archivos de iOS moderno?

- a) Windows NT y NTFS.
- b) Darwin y FAT32.
- c) XNU y APFS.
- d) Linux y ext4.

**2.** Con páginas de 4 KiB y direcciones virtuales de 32 bits, ¿cuántos bits identifican el desplazamiento?

- a) 12.
- b) 10.
- c) 20.
- d) 16.

**3.** Dos hilos acceden al mismo recurso mutable. ¿Qué comportamiento indica una condición de carrera?

- a) El resultado depende del orden temporal de accesos concurrentes no coordinados.
- b) Dos hilos mantienen recursos y esperan circularmente los que retiene el otro.
- c) Cada proceso trabaja con una copia privada y el resultado es independiente del orden.
- d) El sistema sustituye una página de memoria por otra.

**4.** Una aplicación de Windows necesita iniciar otro ejecutable como un proceso independiente. ¿Qué función de Win32 crea el nuevo proceso y su hilo principal?

- a) `OpenProcess`.
- b) `CreateThread`.
- c) `CreateProcess`.
- d) `GetCurrentProcessId`.

**5.** Tres procesos A, B y C llegan simultáneamente y requieren 6, 2 y 4 unidades de CPU. Si FCFS los atiende en ese orden sin sobrecarga, ¿cuál es su espera media?

- a) 4 unidades.
- b) 6 unidades.
- c) 14/3 unidades.
- d) 12 unidades.

**6.** Seleccione el archivo de Windows en el que se almacena la información necesaria para reanudar el sistema tras hibernar.

- a) `hiberfil.sys`.
- b) `swapfile.sys`.
- c) `MEMORY.DMP`.
- d) `pagefile.sys`.

**7.** En PowerShell se envía por la tubería una colección de objetos para contar sus elementos. ¿Qué cmdlet proporciona ese recuento en su propiedad `Count`?

- a) `Select-Object`.
- b) `Measure-Object`.
- c) `Get-Member`.
- d) `Format-Table`.

**8.** Un disco externo se utilizará para intercambiar archivos de más de 4 GiB entre Windows y macOS. Seleccione el formato con soporte nativo habitual de lectura y escritura en ambos sistemas.

- a) FAT32.
- b) ext2.
- c) exFAT.
- d) NTFS.

**9.** Un segmento tiene dirección base 8000 y longitud de 600 bytes. Si los desplazamientos válidos empiezan en cero, ¿qué ocurre al intentar acceder al desplazamiento 600?

- a) El acceso es válido y se obtiene la dirección 8600.
- b) El acceso es válido y se obtiene la dirección 600.
- c) El acceso es válido y se obtiene la dirección 8000.
- d) El acceso rebasa el límite del segmento.

**10.** En los estados de hilo documentados de Windows NT, ¿qué significa Standby?

- a) Seleccionado como próximo hilo para un procesador.
- b) Ejecutándose ya en un procesador.
- c) En espera de una operación de E/S.
- d) Finalizado y pendiente de recogida por el padre.

**11.** ¿Qué cmdlet se prefiere para consultar instancias CIM en sustitución del uso histórico de WMIC?

- a) `Get-CimInstance`.
- b) `Get-Content`.
- c) `Get-Acl`.
- d) `Get-ChildItem`.

**12.** En un planificador por prioridades, algunas tareas de baja prioridad esperan indefinidamente. Identifique la técnica con la que se puede mitigar ese problema.

- a) Envejecimiento (aging).
- b) Paginación por demanda.
- c) Exclusión mutua.
- d) Fragmentación interna.

**13.** ¿Qué estructura de NTFS contiene registros de archivos y directorios?

- a) `$Secure`.
- b) `$MFT`.
- c) `$LogFile`.
- d) `$Bitmap`.

**14.** En comparación con un núcleo monolítico clásico, señale la afirmación que describe un micronúcleo.

- a) No admite comunicación entre procesos.
- b) Desplaza diversos servicios a procesos separados del núcleo.
- c) Carece de mecanismos de planificación.
- d) Ejecuta los controladores y los servicios principales dentro del núcleo en modo privilegiado.

**15.** Al comparar el modo de ejecución de Linux en WSL 1 y WSL 2, señale la afirmación correcta.

- a) WSL 1 ejecuta un núcleo Linux en una máquina virtual ligera.
- b) Ambos arrancan Linux en una partición separada mediante arranque dual.
- c) WSL 2 ejecuta un núcleo Linux en una máquina virtual ligera.
- d) WSL 2 traduce llamadas al sistema en Windows en lugar de arrancar un núcleo Linux.

**16.** ¿Qué proceso está asociado a los servicios de seguridad local y autenticación de Windows?

- a) `smss.exe`.
- b) `lsass.exe`.
- c) `explorer.exe`.
- d) `csrss.exe`.

**17.** ¿Qué sistema virtual expone información sobre procesos en Linux?

- a) SquashFS.
- b) procfs.
- c) ext4.
- d) NFS.

**18.** ¿Qué comando ADB copia un archivo desde un dispositivo autorizado al ordenador?

- a) `adb pull`.
- b) `adb devices`.
- c) `adb install`.
- d) `adb push`.

**19.** En Linux la cuenta `ana` ya pertenece a otros grupos suplementarios; se desea añadirla al grupo existente `soporte` conservando esas pertenencias. Seleccione la orden adecuada.

- a) `usermod -G soporte ana`.
- b) `usermod -aG soporte ana`.
- c) `useradd -g soporte ana`.
- d) `groupadd ana soporte`.

**20.** Tras una llamada exitosa a `fork()` en Unix, ¿qué valor recibe el proceso hijo?

- a) `Su propio PID`.
- b) `0`.
- c) `El PID del padre`.
- d) `−1`.

**21.** En Unix/Linux, en un directorio escribible por varios usuarios se quiere restringir quién puede borrar o renombrar las entradas. Indique el bit especial adecuado.

- a) Sticky bit.
- b) Bit de lectura del propietario.
- c) SUID.
- d) SGID.

**22.** En Windows se comparan los archivos que respaldan distintas ramas del Registro. ¿Cuál contiene la información de las cuentas locales?

- a) `SYSTEM`.
- b) `NTUSER.DAT`.
- c) `SOFTWARE`.
- d) `SAM`.

**23.** ¿Qué archivo contiene los hashes de contraseñas de cuentas locales en sistemas Linux con shadow?

- a) `/etc/passwd`.
- b) `/etc/group`.
- c) `/etc/shadow`.
- d) `/etc/hosts`.

**24.** Señale la situación que corresponde a la inanición de una tarea en un sistema multitarea.

- a) La tarea se ejecuta sin interrupciones hasta terminar.
- b) Puede esperar indefinidamente aunque otras tareas continúen progresando.
- c) El proceso ya ha terminado y su padre no lo ha recogido.
- d) Las tareas relevantes forman un ciclo de espera y dejan de avanzar.

**25.** Un proceso produce una imagen y otro necesita acceder directamente a los mismos bytes desde su propio espacio de direcciones. ¿Qué mecanismo de comunicación entre procesos permite ese acceso?

- a) Una cola de mensajes.
- b) Una tubería.
- c) Un socket local.
- d) Una región de memoria compartida.

**26.** ¿Qué cmdlet consulta los servicios de Windows?

- a) `Get-Item`.
- b) `Get-Service`.
- c) `Get-EventLog`.
- d) `Get-Process`.

**27.** ¿Qué arquitectura de núcleo utiliza Linux?

- a) Núcleo híbrido.
- b) Monolítica sin soporte de módulos.
- c) Micronúcleo.
- d) Monolítica modular.

**28.** En Linux, se crea un directorio solicitando `0777` con `umask 0022`. Su directorio padre no tiene bit setgid ni ACL predeterminadas. ¿Qué modo resulta?

- a) `0644`.
- b) `0775`.
- c) `0777`.
- d) `0755`.

**29.** ¿Cuál de los siguientes sistemas pertenece a la familia histórica de Windows basada en MS-DOS?

- a) Windows 7.
- b) Windows 2000.
- c) Windows 98.
- d) Windows XP.

**30.** Exprese los permisos `rwxr-x---` en notación octal.

- a) `740`.
- b) `755`.
- c) `750`.
- d) `760`.

**31.** ¿Qué archivo de un APK declara componentes y permisos de la aplicación?

- a) `classes.dex`.
- b) `AndroidManifest.xml`.
- c) `resources.arsc`.
- d) `classes2.dex`.

**32.** En NRU, ¿qué clase de página se prefiere sustituir si están presentes todas las clases?

- a) R=1, M=0.
- b) R=0, M=1.
- c) R=0, M=0.
- d) R=1, M=1.

**33.** Señale la diferencia habitual entre la tubería de PowerShell y la de CMD.

- a) No permite encadenar comandos.
- b) Transporta errores y deja la salida normal fuera de la tubería.
- c) Intercambia bloques de bytes mediante archivos binarios intermedios.
- d) Puede transportar objetos con propiedades y métodos entre cmdlets.

**34.** Con tres marcos vacíos y la secuencia de referencias 1, 2, 3, 1, 4, 2, ¿cuántos fallos de página produce FIFO?

- a) 6.
- b) 4.
- c) 5.
- d) 3.

**35.** Un archivo de 9000 bytes ocupa clústeres de 4096 bytes, sin compresión ni otras optimizaciones. ¿Cuánto espacio asignado queda sin utilizar?

- a) 3192 bytes.
- b) 3096 bytes.
- c) 8192 bytes.
- d) 3288 bytes.

**36.** En Linux, un proceso ya ha terminado y su padre todavía no ha recogido su estado de salida. Seleccione el código de estado principal que mostraría `ps`.

- a) `Z`.
- b) `D`.
- c) `S`.
- d) `T`.

**37.** En Windows x64, ¿qué directorio contiene normalmente componentes de sistema de 32 bits?

- a) `ProgramData`.
- b) `WinSxS`.
- c) `SysWOW64`.
- d) `System32`.

**38.** Un planificador Round Robin reduce en exceso el quantum. Indique el efecto habitual de ese cambio.

- a) Convierte la planificación en SJF.
- b) Aumenta la frecuencia de cambios de contexto.
- c) Impide la ejecución de tareas interactivas.
- d) Elimina todos los cambios de contexto.

**39.** En Linux, ¿qué valor nice corresponde habitualmente a la prioridad relativa más favorable de las siguientes para tareas normales?

- a) 19.
- b) 0.
- c) 10.
- d) −20.

**40.** ¿Qué expresión GNU find busca únicamente archivos regulares cuyo nombre termina en .log desde el directorio actual?

- a) `find . -name '*.log' -type l`.
- b) `find . -type f -name '.log'`.
- c) `find . -type d -name '*.log'`.
- d) `find . -type f -name '*.log'`.

**41.** Un proceso está en la cola de listos. ¿Qué debe suceder para que pase de preparado a ejecución?

- a) Que otro proceso le envíe una señal de finalización.
- b) Que concluya una operación de entrada o salida que lo mantiene bloqueado.
- c) Que el planificador le asigne tiempo de CPU.
- d) Que termine la recogida de sus recursos.

**42.** Se necesita en Linux un sistema de archivos con copy-on-write, subvolúmenes e instantáneas. Seleccione el que ofrece estas características.

- a) ext2.
- b) Btrfs.
- c) FAT16.
- d) procfs.

**43.** ¿Cuál es el tamaño máximo de un archivo FAT32?

- a) 2 GiB − 1 byte.
- b) 32 GiB.
- c) 4 GiB exactos.
- d) 4 GiB − 1 byte.

**44.** Se ejecuta `kill` con un PID válido, sin especificar ninguna señal. De forma predeterminada se envía:

- a) `SIGTERM`.
- b) `SIGSTOP`.
- c) `SIGKILL`.
- d) `SIGINT`.

**45.** En un sistema Linux basado en paquetes DEB, ¿qué diferencia a APT de `dpkg` al instalar software desde un repositorio?

- a) APT registra archivos instalados, mientras que `dpkg` gestiona los repositorios remotos.
- b) APT administra paquetes RPM y `dpkg` administra paquetes DEB.
- c) `dpkg` descarga las dependencias y APT instala solamente los archivos ya descargados.
- d) APT puede localizar y descargar del repositorio las dependencias necesarias.

**46.** ¿Qué componente ejecuta habitualmente código DEX en versiones modernas de Android?

- a) XNU.
- b) Dalvik.
- c) ART.
- d) Binder.

**47.** Al analizar la memoria de un sistema, indique cuál de los fenómenos descritos constituye thrashing.

- a) El almacenamiento duplicado de archivos mediante enlaces duros.
- b) Exceso de paginación que reduce el progreso útil de los procesos.
- c) El agotamiento de los identificadores de usuarios.
- d) La ejecución simultánea de instrucciones vectoriales.

**48.** Si una página virtual se asigna al marco físico 12 y el desplazamiento es 200, con páginas de 4096 bytes, ¿qué dirección física resulta?

- a) 49152.
- b) 12200.
- c) 49352.
- d) 49552.

**49.** Después de volver a conectar una unidad, Linux le asigna otro nombre en `/dev`. ¿Qué identificador permite seguir refiriéndose al mismo sistema de archivos sin depender del nuevo nombre?

- a) El nombre de dispositivo de bloques original.
- b) El número de la partición dentro de la unidad.
- c) El UUID del sistema de archivos.
- d) El tipo de sistema de archivos.

**50.** Un sistema operativo inspecciona el bit de referencia de cada página a intervalos, incrementa un contador si detecta actividad y expulsa la página con el contador más bajo. ¿Qué política aplica?

- a) LRU.
- b) NFU.
- c) FIFO.
- d) LFU, con recuento individual de accesos.

**51.** ¿Qué comando GNU tar lista el contenido de un archivo TAR comprimido con GZIP indicando explícitamente la opción de descompresión GZIP, sin extraerlo?

- a) `tar -czf copia.tar.gz`.
- b) `tar -tzf copia.tar.gz`.
- c) `tar -xzf copia.tar.gz`.
- d) `tar -tvf copia.tar`.

**52.** ¿Qué estándar define interfaces de sistemas operativos orientadas a la portabilidad de aplicaciones Unix?

- a) UEFI.
- b) SICRES.
- c) NTFS.
- d) POSIX.

**53.** En Linux, se cambia el propietario de un archivo con `chown` sin leer ni modificar su contenido. ¿Qué marca temporal del inodo registra el cambio de estado?

- a) `ctime`.
- b) `mtime`.
- c) `atime`.
- d) `btime`.

**54.** En macOS se necesita consultar la presión de memoria, la cantidad de memoria comprimida y el espacio de intercambio utilizado. ¿Qué herramienta reúne esos indicadores?

- a) Utilidad de Discos.
- b) Monitor de Actividad.
- c) Información del Sistema.
- d) Consola.

**55.** En el modelo clásico, el PCB mantiene información de control sobre cada proceso. Señale cuál se conserva en ese bloque.

- a) El contenido de la memoria caché ocupada por el proceso.
- b) Estado, identificador y contexto de ejecución, entre otros datos.
- c) La lista de permisos de acceso de los archivos del directorio de trabajo.
- d) El código fuente del ejecutable.

**56.** ¿Qué mecanismo materializa la decisión del planificador mediante el cambio de contexto y la transferencia del control?

- a) Cargador de arranque.
- b) Sistema de archivos virtual.
- c) Dispatcher.
- d) Controlador de DMA.

**57.** Se requiere cifrar un volumen completo en un equipo Windows con una configuración compatible. Identifique el mecanismo adecuado.

- a) AppLocker.
- b) UAC.
- c) EFS.
- d) BitLocker.

**58.** Dos enlaces duros apuntan al mismo archivo. Se elimina uno mediante unlink y no existen otras operaciones. ¿Qué sucede?

- a) El otro nombre continúa permitiendo acceder al archivo.
- b) Se crea una copia independiente del contenido para conservar el segundo enlace.
- c) La llamada elimina el contenido y ambos nombres.
- d) El otro enlace pasa a ser simbólico.

**59.** Una tarea de baja prioridad está ejecutándose cuando otra de mayor prioridad pasa al estado listo. Señale la característica de una política de multitarea preventiva que permite atender a esta última sin esperar a una cesión voluntaria.

- a) Cada tarea debe ceder voluntariamente la CPU.
- b) Cada proceso requiere un procesador físico exclusivo.
- c) El sistema operativo puede retirar el procesador a una tarea en ejecución.
- d) Las tareas se ejecutan por lotes y el usuario no interactúa con ellas.

**60.** En la organización de un sistema de archivos, un extent se describe como:

- a) Un rango de bloques contiguos descrito por inicio y longitud.
- b) Un mapa que registra individualmente todos los bloques libres.
- c) Una entrada de directorio que asocia un nombre a su inodo.
- d) Una cadena que enlaza cada bloque de un archivo con el siguiente.

**61.** ¿Qué comando permite consultar los procesos en ejecución desde CMD?

- a) `sc stop`.
- b) `taskkill`.
- c) `tasklist`.
- d) `net share`.

**62.** ¿Qué mecanismo de Android facilita la comunicación entre procesos?

- a) ART.
- b) Dalvik.
- c) Binder.
- d) HAL.

**63.** Para tres procesos disponibles inicialmente de duración 6, 2 y 4 unidades, ¿cuál es la espera media con SJF no preventivo, sin sobrecarga?

- a) 4 unidades.
- b) 2 unidades.
- c) 8/3 unidades.
- d) 14/3 unidades.

**64.** Un programa que se ejecuta en modo usuario necesita solicitar un servicio privilegiado al núcleo. Indique el mecanismo que permite hacerlo.

- a) Cambio de extensión del ejecutable.
- b) Montaje de un sistema de archivos.
- c) Acceso directo a cualquier registro privilegiado.
- d) Llamada al sistema.

**65.** La unidad ejemplo.service no debe arrancarse ahora, pero sí quedar habilitada para futuros arranques conforme a sus dependencias de instalación de systemd. Seleccione la orden apropiada.

- a) `systemctl status ejemplo.service`.
- b) `systemctl start ejemplo.service`.
- c) `systemctl enable ejemplo.service`.
- d) `systemctl reload ejemplo.service`.

**66.** En un crontab de usuario, ¿cuándo se ejecuta una tarea con la expresión 30 8 * * 1-5?

- a) Cada 30 minutos entre las 08:00 y las 08:59.
- b) A las 08:30 de sábado a miércoles.
- c) A las 08:30 de lunes a viernes.
- d) A las 08:30 los cinco primeros días del mes.

**67.** En Linux, un proceso con umask 0077 crea un archivo solicitando modo 0666. El directorio padre tiene una ACL predeterminada con permisos `rwx` para el propietario, `r-x` para el grupo y `---` para otros, sin entradas adicionales. ¿Qué modo recibe el archivo?

- a) `0600`.
- b) `0650`.
- c) `0640`.
- d) `0660`.

**68.** Compare un mutex con un semáforo contador en el modelo clásico. Señale la afirmación correcta.

- a) El mutex impone exclusión mutua con reglas de propiedad; el semáforo puede representar varias unidades de un recurso.
- b) El mutex representa varias unidades de un recurso y el semáforo reserva una única unidad.
- c) El mutex permite que una tarea distinta de la que lo adquirió lo libere; el semáforo exige un propietario.
- d) Los dos almacenan una cuenta de recursos disponibles, pero el semáforo no permite esperar.

**69.** Una carpeta de NTFS tiene habilitada la herencia de permisos. ¿De dónde procede una entrada marcada como heredada en la lista de acceso de un archivo de esa carpeta?

- a) De la configuración de permisos de una carpeta superior.
- b) Del identificador de seguridad del usuario que creó el archivo.
- c) De la configuración de compresión del volumen.
- d) De los atributos que el archivo copió de su nombre original.

**70.** Varios hilos pertenecen al mismo proceso. De los recursos siguientes, indique el que es propio de cada hilo en el modelo habitual.

- a) El espacio completo de direcciones virtuales del proceso.
- b) Su propia tabla de descriptores de archivos abiertos.
- c) Su pila de ejecución.
- d) Su propia copia del código ejecutable del proceso.

**71.** ¿Qué algoritmo de reemplazo puede presentar la anomalía de Belady en su modelo clásico?

- a) FIFO.
- b) Óptimo.
- c) Ninguno de los anteriores.
- d) LRU.

**72.** ¿Qué componente de Windows NT abstrae diferencias del hardware?

- a) HAL.
- b) SAM.
- c) MFT.
- d) BCD.

**73.** Cuando una aplicación guarda preferencias del usuario en el Registro de Windows, ¿qué elemento almacena el dato asociado a un nombre dentro de una clave?

- a) Un valor.
- b) Una rama raíz.
- c) Una subclave.
- d) Un subárbol cargado.

**74.** El sistema necesita determinar qué clústeres de un volumen NTFS están asignados y cuáles están libres. Identifique la estructura que contiene esa información.

- a) `$MFTMirr`.
- b) `$Secure`.
- c) `$LogFile`.
- d) `$Bitmap`.

**75.** ¿Qué lista de control de acceso de Windows especifica las entradas de concesión y denegación de permisos?

- a) SID.
- b) DACL.
- c) SACL.
- d) BCD.

**76.** Tras el cierre de una aplicación de iOS, el sistema genera un informe jetsam. ¿Qué situación explica ese informe?

- a) El sistema rechazó el ejecutable al comprobar su firma.
- b) La aplicación falló al atender una excepción de entrada/salida.
- c) El sistema interrumpió la aplicación al perderse su conexión de red.
- d) El sistema terminó la aplicación para recuperar memoria.

**77.** ¿Qué estructura guarda información global de un sistema de archivos de la familia ext, como su tamaño y el tamaño de bloque?

- a) Un inodo de archivo.
- b) El superbloque.
- c) Una entrada de directorio.
- d) Un bloque de datos de usuario.

**78.** Un contenedor APFS aloja dos volúmenes ordinarios sin reservas ni cuotas. Uno crece mientras el otro apenas se utiliza. ¿De dónde procede normalmente el espacio adicional?

- a) Del espacio libre común del contenedor.
- b) De una partición fija asignada al primer volumen.
- c) De una reserva exclusiva asignada al segundo volumen.
- d) De un segundo contenedor creado al montar el volumen.

**79.** ¿Qué característica distingue a un sistema de tiempo real duro?

- a) El incumplimiento de un plazo temporal constituye un fallo del sistema.
- b) La velocidad media de CPU debe superar un umbral fijo.
- c) Los plazos son recomendaciones sin consecuencias funcionales.
- d) Todas las tareas se ejecutan por orden de llegada.

**80.** Se prepara una imagen de Linux que debe montar un sistema de archivos local comprimido y de solo lectura. ¿Qué formato se usa habitualmente para este fin?

- a) XFS.
- b) F2FS.
- c) SquashFS.
- d) JFS.

**81.** En un sistema con systemd se quiere alcanzar un estado multiusuario que no requiera iniciar un entorno gráfico. ¿Qué objetivo corresponde a ese estado?

- a) `graphical.target`.
- b) `rescue.target`.
- c) `reboot.target`.
- d) `multi-user.target`.

**82.** ¿Qué comando GNU grep selecciona líneas que contienen literalmente ERROR, sin distinguir mayúsculas de minúsculas?

- a) `grep -c ERROR registro.log`.
- b) `grep -n ERROR registro.log`.
- c) `grep -v ERROR registro.log`.
- d) `grep -Fi ERROR registro.log`.

**83.** ¿Cuál es la finalidad principal del journaling de un sistema de archivos?

- a) Garantizar una copia de seguridad independiente de todos los archivos.
- b) Facilitar la recuperación de consistencia después de un fallo.
- c) Cifrar los datos de las particiones administradas por el sistema.
- d) Evitar cualquier pérdida de escrituras pendientes.

**84.** En paginación por demanda, un proceso accede a una página válida que reside en el almacenamiento y todavía no está cargada en RAM. ¿Qué debe hacer el sistema operativo para que continúe el acceso?

- a) Invalidar la dirección del proceso y terminarlo.
- b) Reemplazar la dirección lógica por el número de sector del dispositivo.
- c) Marcar la página como presente sin cambiar el contenido de la RAM.
- d) Cargar la página en un marco y actualizar la tabla de páginas.

**85.** A y B llegan en t=0 con ráfagas de 5 y 3 unidades, respectivamente. Round Robin usa quantum 2, cola inicial A,B y coste de cambio nulo. ¿Cuándo termina B?

- a) En t=6.
- b) En t=8.
- c) En t=5.
- d) En t=7.

**86.** ¿Qué archivo puede utilizar Windows para respaldar páginas modificadas y ampliar el límite de memoria comprometida del sistema?

- a) `pagefile.sys`.
- b) `hiberfil.sys`.
- c) `MEMORY.DMP`.
- d) `BCD`.

**87.** Hay memoria libre repartida en huecos separados entre regiones ocupadas. Indique cómo se denomina esta clase de fragmentación.

- a) Externa.
- b) De instrucciones.
- c) Lógica por inodos.
- d) Interna.

**88.** El sistema impone un orden global para adquirir recursos. Una tarea que ya tiene un recurso solo puede solicitar otros de orden superior. ¿Qué condición de Coffman elimina esta regla?

- a) Espera circular.
- b) Retención y espera.
- c) Exclusión mutua.
- d) Ausencia de expropiación.

**89.** En un dispositivo Android, ¿qué proporciona el cifrado basado en archivos cuando se configura la protección ligada a las credenciales del usuario?

- a) Que el almacenamiento de cada usuario se monte como un sistema de archivos de solo lectura.
- b) Que el aislamiento entre aplicaciones dependa de la extensión de sus archivos.
- c) Que ciertos datos permanezcan inaccesibles hasta que el usuario desbloquee el dispositivo.
- d) Que las aplicaciones compartan la misma clave para acceder a la memoria privada.

**90.** Android necesita liberar memoria para una aplicación activa. ¿Qué proceso es, en condiciones normales, el primer candidato de los siguientes a ser finalizado?

- a) El que ejecuta la actividad que recibe la interacción del usuario.
- b) El que mantiene un servicio de primer plano activo.
- c) El que permanece en caché sin componentes activos.
- d) El que aloja una actividad visible que no recibe la interacción.

**91.** ¿Qué sistema incorporó journaling a la familia ext respecto de ext2?

- a) F2FS.
- b) FAT32.
- c) ext3.
- d) UFS.

**92.** En Linux, ¿qué código principal de `ps` representa tanto una tarea en ejecución como una lista para ejecutar?

- a) `S`.
- b) `D`.
- c) `I`.
- d) `R`.

**93.** Un proceso Linux con PID 432 ejecuta correctamente `execve()` para iniciar otro programa. ¿Qué sucede con el proceso que hizo la llamada?

- a) Conserva el PID 432 y ejecuta el nuevo programa en un hijo.
- b) Recibe otro PID y continúa ejecutando el código original.
- c) Conserva el PID 432 y sustituye su imagen por la del nuevo programa.
- d) Recibe otro PID y deja un hijo con el código original.

**94.** En el arranque de Windows, ¿qué componente carga el núcleo y los controladores necesarios para iniciar la instalación seleccionada por el gestor de arranque?

- a) El almacén de configuración BCD.
- b) El cargador de Windows (`winload`).
- c) El administrador de control de servicios.
- d) El administrador de sesiones de Windows.

**95.** En Android, ¿qué base utiliza el núcleo para separar de forma predeterminada los archivos privados de dos aplicaciones instaladas que no comparten identidad?

- a) Perfiles SELinux creados a partir de la lista de permisos en tiempo de ejecución.
- b) Identidades de usuario Linux distintas para cada actividad de una aplicación.
- c) Identidades asignadas a cada biblioteca cargada por las aplicaciones.
- d) Identidades de usuario Linux distintas para cada aplicación.

**96.** En Linux, un usuario que no es el dueño de un archivo coincide con una entrada ACL nominal. Si la entrada concede lectura y escritura, pero la máscara permite solo lectura, ¿qué permisos efectivos obtiene por esa entrada?

- a) Lectura y escritura.
- b) Solo lectura.
- c) Solo escritura.
- d) Ningún permiso.

**97.** ¿Qué proceso de Windows implementa el administrador de control de servicios?

- a) `services.exe`.
- b) `lsass.exe`.
- c) `winlogon.exe`.
- d) `explorer.exe`.

**98.** Un procesador con un solo núcleo alterna dos tareas mediante cambios de contexto. Ambas progresan antes de que termine la otra. ¿Qué describe ese comportamiento?

- a) Procesamiento secuencial de tareas completas.
- b) Concurrencia por alternancia de tareas.
- c) Multiprocesamiento simétrico.
- d) Ejecución paralela en varios núcleos.

**99.** ¿Qué comando CMD muestra también los archivos ocultos de un directorio?

- a) `dir /a`.
- b) `dir /s`.
- c) `dir /b`.
- d) `dir /o`.

**100.** En un sistema de procesamiento por lotes, ¿cómo se ejecutan normalmente los trabajos una vez enviados?

- a) Cada trabajo requiere que un operador confirme interactivamente sus pasos.
- b) Cada trabajo debe atenderse en una sesión de diálogo hasta que termina.
- c) El sistema ejecuta cada instrucción tras recibirla de una terminal remota.
- d) Se ejecutan de forma no interactiva y sus resultados se recogen después.

**101.** ¿Qué modalidad de gestión de dispositivos móviles se basa en permitir al usuario usar su propio dispositivo personal para tareas profesionales o educativas?

- a) COPE
- b) BYOD
- c) COBO
- d) CYOD

**102.** Sobre la compatibilidad de procesos y bibliotecas en Windows de 64 bits, cuál de las siguientes afirmaciones NO es correcta:

- a) En Windows de 64 bits, un proceso de 64 bits no puede cargar una biblioteca de vínculos dinámicos (DLL) de 32 bits.
- b) En Windows de 64 bits, un proceso de 32 bits no puede cargar un archivo DLL de 64 bits.
- c) En Windows de 64 bits se admiten llamadas a procedimientos remotos (RPC) entre procesos de 64 y 32 bits solo en el mismo equipo.
- d) En Windows de 64 bits se admiten llamadas a procedimientos remotos (RPC) entre procesos de 64 y 32 bits tanto en el mismo equipo como entre equipos distintos.

**103.** Señale la respuesta INCORRECTA sobre el kernel de un Sistema Operativo:

- a) Controla todas las funciones importantes del hardware.
- b) Se encarga del procesamiento paralelo de tareas (multitasking).
- c) Es el núcleo del procesador.
- d) Recibe peticiones de servicio de los procesos y los comunica con el hardware.

**104.** Dentro de los dispositivos Android, es posible encontrar un gran número de capas de personalización. Señale cuál NO es una de ellas:

- a) MIUI
- b) PenPoint OS
- c) One UI
- d) OriginOS

**105.** ¿Cuál es la función del kernel en un sistema operativo Unix/Linux?

- a) Gestionar la interfaz gráfica.
- b) Controlar los procesos, la memoria y la administración de dispositivos.
- c) Proveer servicios de red como TCP/IP.
- d) Facilitar la comunicación entre usuarios a través de terminales.

**106.** Señale la respuesta INCORRECTA. Android NDK:

- a) Es un conjunto de herramientas que permiten implementar partes de las aplicaciones de Android mediante C y C++.
- b) Genera librerías binarias para cada arquitectura de procesador que se pueden invocar desde Java por medio de JNI (Java Native Interface).
- c) Se recomienda su uso con aplicaciones intensivas a nivel computacional, como juegos o simulaciones físicas.
- d) No permite la reutilización de código, no pudiendo usar bibliotecas de otros desarrolladores.

**107.** ¿Cuál de los siguientes conceptos permite que un proceso ejecute múltiples tareas de manera simultánea o concurrente en un sistema operativo?

- a) Segmentación.
- b) Paginación.
- c) Prepaging.
- d) Hilos.

**108.** ¿Cuál es el kernel sobre el que se basa Android?

- a) Mach Kernel.
- b) Windows NT Kernel.
- c) Kernel de Linux.
- d) Microkernel L4.

**109.** En el contexto de iOS, ¿cómo se denomina la técnica que garantiza que las aplicaciones solo accedan a sus propios recursos y datos, mejorando la seguridad del sistema?

- a) Sandboxing.
- b) Jailbreaking.
- c) Sideloading.
- d) Hypervisioning.

**110.** ¿Cuál de los siguientes algoritmos de planificación de CPU asigna un quantum de tiempo de CPU a cada proceso?

- a) FCFS.
- b) SJF.
- c) Por prioridades.
- d) Round Robin.

**111.** En un sistema Linux, el directorio /etc contiene:

- a) Los ficheros y directorios del usuario.
- b) Los ficheros de configuración del sistema.
- c) Los directorios de los usuarios.
- d) Los ficheros binarios ejecutables esenciales del sistema.

**112.** El framework de Wi-Fi en Android 14 y superior tiene tres HAL de Wi-Fi. Señale cuál es uno de ellos:

- a) HAL de Supervisor.
- b) HAL de Comunicación.
- c) HAL de Hostapd.
- d) HAL de Wi-Fi.

**113.** Dentro de los elementos constitutivos de un sistema operativo, ¿cómo se denomina a la estructura de datos que contiene información sobre un proceso?

- a) Tabla de páginas.
- b) Vector de interrupciones.
- c) Descriptor de segmento.
- d) Bloque de control de proceso.

**114.** En el sistema operativo Android, ¿qué extensión tienen los archivos ejecutables Dalvik?

- a) .dex
- b) .apk
- c) .dvk
- d) .dxk

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 30 | C | 59 | C | 88 | A |
| 2 | A | 31 | B | 60 | A | 89 | C |
| 3 | A | 32 | C | 61 | C | 90 | C |
| 4 | C | 33 | D | 62 | C | 91 | C |
| 5 | C | 34 | B | 63 | C | 92 | D |
| 6 | A | 35 | D | 64 | D | 93 | C |
| 7 | B | 36 | A | 65 | C | 94 | B |
| 8 | C | 37 | C | 66 | C | 95 | D |
| 9 | D | 38 | B | 67 | C | 96 | B |
| 10 | A | 39 | D | 68 | A | 97 | A |
| 11 | A | 40 | D | 69 | A | 98 | B |
| 12 | A | 41 | C | 70 | C | 99 | A |
| 13 | B | 42 | B | 71 | A | 100 | D |
| 14 | B | 43 | D | 72 | A | 101 | B |
| 15 | C | 44 | A | 73 | A | 102 | C |
| 16 | B | 45 | D | 74 | D | 103 | C |
| 17 | B | 46 | C | 75 | B | 104 | B |
| 18 | A | 47 | B | 76 | D | 105 | B |
| 19 | B | 48 | C | 77 | B | 106 | D |
| 20 | B | 49 | C | 78 | A | 107 | D |
| 21 | A | 50 | B | 79 | A | 108 | C |
| 22 | D | 51 | B | 80 | C | 109 | A |
| 23 | C | 52 | D | 81 | D | 110 | D |
| 24 | B | 53 | A | 82 | D | 111 | B |
| 25 | D | 54 | B | 83 | B | 112 | C |
| 26 | B | 55 | B | 84 | D | 113 | D |
| 27 | D | 56 | C | 85 | D | 114 | A |
| 28 | D | 57 | D | 86 | A |  |  |
| 29 | C | 58 | A | 87 | A |  |  |
