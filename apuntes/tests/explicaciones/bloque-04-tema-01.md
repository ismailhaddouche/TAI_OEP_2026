# Anexo explicativo de tests · IV.1. Administración del sistema operativo y software de base. Actualización, mantenimiento y reparación del sistema operativo.

[Cuestionario y solucionario](../bloque-04-tema-01.md)

## Pregunta 1 · B

`/etc/ssh/sshd_config` contiene la configuración general del demonio OpenSSH. El archivo `ssh_config` corresponde a las opciones del cliente. [OpenSSH, sshd_config](https://man.openbsd.org/sshd_config.5) · [Bloque IV, tema 1, § 3.6](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#36-red-y-servicios).

## Pregunta 2 · C

La SACL de un objeto define qué intentos de acceso, correctos o fallidos, deben auditarse conforme a la política activa. La DACL se ocupa de conceder o denegar permisos. [Microsoft Learn, listas de control de acceso](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control-lists) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro).

## Pregunta 3 · B

`msinfo32.exe` abre Información del sistema. Reúne datos de hardware, componentes y entorno de software en una vista que se puede usar para inventario. [Microsoft Learn, msinfo32](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/msinfo32) · [Bloque IV, tema 1, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#22-herramientas-administrativas) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 4 · D

Windows PowerShell 5.1 es la edición basada en .NET Framework y distribuida con Windows. Se inicia con `powershell.exe`. [Microsoft Learn, Windows PowerShell](https://learn.microsoft.com/en-us/powershell/scripting/windows-powershell/install/installing-windows-powershell) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 5 · B

`df -i` informa del uso de inodos y de cuántos quedan disponibles en los sistemas de archivos montados. Un sistema puede agotar sus inodos aunque todavía tenga capacidad en bytes. [GNU Coreutils, df](https://www.gnu.org/software/coreutils/manual/html_node/df-invocation.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos) · [Bloque IV, tema 1, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#62-linux-y-móviles).

## Pregunta 6 · A

`Get-AppxPackage` enumera los paquetes de aplicaciones instalados en el perfil consultado. El alcance se puede ampliar dentro de los permisos de la cuenta que ejecuta la consulta. [Microsoft Learn, Get-AppxPackage](https://learn.microsoft.com/en-us/powershell/module/appx/get-appxpackage) · [Bloque IV, tema 1, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#25-software-y-controladores).

## Pregunta 7 · A

`HKEY_CLASSES_ROOT` es la vista combinada de los registros de clases de equipo y del usuario. Incluye asociaciones de archivos y datos de registro de clases COM. [Microsoft Learn, HKEY_CLASSES_ROOT](https://learn.microsoft.com/en-us/windows/win32/sysinfo/hkey-classes-root-key) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro).

## Pregunta 8 · D

`perfmon.msc` abre el Monitor de rendimiento, donde se pueden seleccionar contadores y seguir su evolución en el tiempo. [Microsoft Learn, perfmon](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/perfmon) · [Bloque IV, tema 1, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#22-herramientas-administrativas) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 9 · C

El arranque limpio permite aislar conflictos reduciendo servicios ajenos a Microsoft y aplicaciones de inicio. El modo seguro carga un conjunto reducido de servicios y controladores. [Microsoft Support, arranque limpio](https://support.microsoft.com/en-us/topic/how-to-perform-a-clean-boot-in-windows-da2f9573-6eec-00ad-2f8a-a97a1807f3dd) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 10 · A

En DISM, `/Online` señala el Windows en ejecución. `/Cleanup-Image /RestoreHealth` comprueba y repara su almacén de componentes. [Microsoft Learn, reparación de una imagen de Windows](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/repair-a-windows-image) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 11 · C

`logrotate` rota archivos de registro tradicionales según políticas de tiempo o tamaño. También puede comprimir las rotaciones y eliminar las que excedan la retención definida. [Manual de logrotate](https://man7.org/linux/man-pages/man8/logrotate.8.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 12 · C

El Android App Bundle (`.aab`) es el artefacto de publicación. Google Play lo utiliza para generar los APK que necesita cada dispositivo según su configuración. [Android Developers, Android App Bundle](https://developer.android.com/guide/app-bundle) · [Bloque IV, tema 1, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#42-android).

## Pregunta 13 · D

Salt distribuye mediante Pillar datos de configuración dirigidos a los minions que deben recibirlos. Esto permite entregar valores diferentes según el nodo o su función. [Salt, datos Pillar](https://docs.saltproject.io/en/latest/topics/tutorials/pillar.html) · [Bloque IV, tema 1, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#52-automatización-de-sistemas).

## Pregunta 14 · D

`chroot` ejecuta un programa con un directorio raíz distinto. Se utiliza, por ejemplo, para operar sobre otra instalación de Linux ya montada durante su reparación. [GNU Coreutils, chroot](https://www.gnu.org/software/coreutils/manual/html_node/chroot-invocation.html) · [Bloque IV, tema 1, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#31-arranque-y-directorios) · [Bloque IV, tema 1, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#62-linux-y-móviles).

## Pregunta 15 · A

`systemctl is-enabled` consulta la habilitación de la unidad según sus enlaces y reglas de instalación. El estado actual de ejecución se consulta con `is-active`. [systemd, manual de systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 16 · B

`apt update` descarga los índices de paquetes de las fuentes configuradas. La instalación de las versiones disponibles corresponde a una operación posterior. [Debian, manual de apt](https://manpages.debian.org/stable/apt/apt.8.en.html) · [Bloque IV, tema 1, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#35-paquetes-y-repositorios) · [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 17 · B

`visudo` coordina la edición de la política de sudo y comprueba su sintaxis antes de guardar. Así reduce el riesgo de dejar inoperativa la administración autorizada. [Manual de visudo](https://man7.org/linux/man-pages/man8/visudo.8.html) · [Bloque IV, tema 1, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#32-usuarios-y-permisos).

## Pregunta 18 · D

WSUS centraliza la sincronización, aprobación y distribución de actualizaciones de Microsoft. Es la solución tradicional instalada en servidores de la organización. [Microsoft Learn, WSUS](https://learn.microsoft.com/en-us/windows-server/administration/windows-server-update-services/get-started/windows-server-update-services-wsus) · [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 19 · A

DFU significa Device Firmware Update. Identifica un modo de bajo nivel empleado para la restauración de firmware en dispositivos Apple. [Apple, modos de recuperación y DFU](https://support.apple.com/en-ie/guide/security/sece49ec4098/web) · [Bloque IV, tema 1, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#41-ios).

## Pregunta 20 · B

`alien` convierte paquetes entre formatos como RPM y DEB. La conversión del paquete no adapta automáticamente sus dependencias ni las expectativas del programa a la distribución de destino. [Debian, manual de alien](https://manpages.debian.org/testing/alien/alien.1p.en.html) · [Bloque IV, tema 1, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#35-paquetes-y-repositorios).

## Pregunta 21 · C

`resize2fs` ajusta el tamaño de sistemas de archivos ext2, ext3 y ext4. En el caso planteado, el dispositivo subyacente ya se ha ampliado y el ajuste permite utilizar el espacio disponible. [Manual de resize2fs](https://man7.org/linux/man-pages/man8/resize2fs.8.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 22 · A

SELinux aplica control obligatorio de acceso mediante políticas y etiquetas de seguridad. En modo de aplicación activa, las políticas determinan qué operaciones permite el sistema sobre cada objeto. [Red Hat, uso de SELinux en RHEL 9](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/using_selinux/) · [Bloque IV, tema 1, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#32-usuarios-y-permisos).

## Pregunta 23 · B

User Enrollment está orientado a dispositivos personales en programas BYOD. Automated Device Enrollment se utiliza para dispositivos propiedad de la organización. [Apple, User Enrollment](https://support.apple.com/guide/deployment/user-enrollment-and-device-management-dep23db2037d/web) · [Bloque IV, tema 1, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#41-ios).

## Pregunta 24 · A

`iotop` muestra actividad de entrada y salida de disco por procesos o hilos. Permite distinguir qué tareas explican un pico de operaciones de almacenamiento. [Debian, manual de iotop](https://manpages.debian.org/stable/iotop/iotop.8.en.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros) · [Bloque IV, tema 1, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#62-linux-y-móviles).

## Pregunta 25 · D

`xfs_growfs` amplía un sistema de archivos XFS que está montado. Utiliza el espacio adicional que ya ofrece el dispositivo de bloques. [Manual de xfs_growfs](https://man7.org/linux/man-pages/man8/xfs_growfs.8.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 26 · A

`adbd` es el demonio de ADB que corre en el dispositivo. Atiende las comunicaciones de depuración procedentes del servidor ADB del ordenador autorizado. [Android Developers, Android Debug Bridge](https://developer.android.com/tools/adb) · [Bloque IV, tema 1, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#42-android).

## Pregunta 27 · D

`/etc/os-release` identifica el sistema instalado mediante campos normalizados. La configuración de montajes, el nombre del equipo y los parámetros del núcleo se consultan en otros archivos. [systemd, os-release](https://www.freedesktop.org/software/systemd/man/latest/os-release.html) · [Bloque IV, tema 1, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#31-arranque-y-directorios).

## Pregunta 28 · B

Windows identifica a las cuentas mediante un Security Identifier (SID). Los permisos se asocian a ese identificador, que se conserva cuando solo se cambia el nombre de la cuenta. [Microsoft Learn, identificadores de seguridad](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro).

## Pregunta 29 · D

`adb logcat` muestra los mensajes de los búferes de registro de Android accesibles desde la sesión autorizada. Puede utilizarse para diagnosticar el comportamiento de una aplicación o servicio. [Android Developers, Logcat en línea de comandos](https://developer.android.com/tools/logcat) · [Bloque IV, tema 1, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#42-android) · [Bloque IV, tema 1, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#62-linux-y-móviles).

## Pregunta 30 · C

LTS significa soporte a largo plazo. Identifica una rama cuyo calendario de mantenimiento y actualizaciones se extiende durante el periodo indicado por el proveedor. [Bloque IV, tema 1, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#1-administración-y-software-de-base) · [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 31 · D

`apt purge` desinstala el paquete y elimina los archivos de configuración gestionados como parte de su instalación. Los datos del usuario se gestionan por separado. [Debian, manual de apt](https://manpages.debian.org/stable/apt/apt.8.en.html) · [Bloque IV, tema 1, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#35-paquetes-y-repositorios).

## Pregunta 32 · A

`popularity-contest` es el paquete Debian que recoge estadísticas de uso de paquetes. La participación y el envío de esos datos son voluntarios. [Debian, Popularity Contest](https://popcon.debian.org/) · [Bloque IV, tema 1, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#35-paquetes-y-repositorios).

## Pregunta 33 · D

`journalctl -b` limita el diario a los mensajes asociados al arranque actual cuando se omite un identificador o desplazamiento de arranque. [systemd, manual de journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 34 · C

`sshd -t` comprueba la validez de la configuración y las claves de host requeridas. Permite detectar errores de configuración antes de reiniciar el servicio. [OpenSSH, sshd](https://man.openbsd.org/sshd.8) · [Bloque IV, tema 1, § 3.6](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#36-red-y-servicios).

## Pregunta 35 · B

`dpkg --get-selections` muestra las selecciones de paquetes conocidas por `dpkg`, como conservar, instalar o desinstalar. Son estados solicitados al gestor de paquetes. [Debian, manual de dpkg](https://manpages.debian.org/stable/dpkg/dpkg.1.en.html) · [Bloque IV, tema 1, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#35-paquetes-y-repositorios).

## Pregunta 36 · B

Windows LAPS administra y rota contraseñas de las cuentas de administrador local de los equipos gestionados. La organización controla dónde se guarda la contraseña y quién puede consultarla. [Microsoft Learn, Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro).

## Pregunta 37 · A

Automated Device Enrollment permite vincular dispositivos de una organización a su servicio MDM durante la configuración inicial. El usuario sigue el proceso de alta definido por la organización. [Apple, inscripción automatizada de dispositivos](https://support.apple.com/guide/deployment/automated-device-enrollment-and-mdm-dep73069dd57/web) · [Bloque IV, tema 1, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#41-ios).

## Pregunta 38 · D

`winget` es el cliente de línea de comandos de Windows Package Manager. Permite buscar, instalar y actualizar paquetes procedentes de sus orígenes configurados. [Microsoft Learn, cliente WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget/) · [Bloque IV, tema 1, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#25-software-y-controladores).

## Pregunta 39 · A

El servicio de gestión utiliza Apple Push Notification service (APNs) para indicar al dispositivo que contacte con él. El dispositivo consulta después las órdenes pendientes directamente en su servicio MDM. [Apple, uso de APNs para gestión de dispositivos](https://support.apple.com/guide/deployment/configure-devices-to-work-with-apns-dep2de55389a/web) · [Bloque IV, tema 1, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#41-ios).

## Pregunta 40 · B

El modo seguro inicia Windows con un conjunto limitado de controladores y servicios. Permite comprobar si el problema se relaciona con componentes que se cargan durante el arranque normal. [Microsoft Support, configuración de inicio de Windows](https://support.microsoft.com/windows/windows-startup-settings-1af6ec8c-4d4a-4b23-adb7-e76eef0b847f) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 41 · A

`adb bugreport` reúne datos de diagnóstico en un informe. `adb logcat` se centra en consultar los registros disponibles. [Android Developers, informes de errores](https://developer.android.com/studio/debug/bug-report) · [Bloque IV, tema 1, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#42-android).

## Pregunta 42 · C

`/etc/fstab` registra qué sistemas de archivos se deben montar, dónde se montan y con qué opciones. Estas declaraciones permiten aplicar la configuración en arranques sucesivos. [Manual de fstab](https://man7.org/linux/man-pages/man5/fstab.5.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 43 · C

User Account Control (UAC) administra cuándo una aplicación solicita ejecutar con un token elevado. Según la cuenta y la política, la elevación puede requerir consentimiento o credenciales. [Microsoft Learn, control de cuentas de usuario](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro).

## Pregunta 44 · B

Boot Configuration Data (BCD) almacena las entradas y opciones que usa Windows Boot Manager para seleccionar y cargar la instalación correspondiente. [Microsoft Learn, opciones de arranque BCD](https://learn.microsoft.com/en-us/windows-hardware/drivers/devtest/bcd-boot-options-reference) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue).

## Pregunta 45 · D

Restaurar sistema puede volver a un punto anterior para archivos de sistema, configuración y Registro. Su finalidad es recuperar el estado operativo de Windows. [Microsoft Support, Restaurar sistema](https://support.microsoft.com/windows/system-restore-a5ae3ed9-07c4-fd56-45ee-096777ecd14e) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows) · [Bloque IV, tema 1, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#63-copias-y-continuidad).

## Pregunta 46 · A

`HKEY_CURRENT_USER` presenta la configuración del usuario bajo cuyo contexto se ejecuta la aplicación. Permite mantener preferencias distintas para cada cuenta. [Microsoft Learn, claves predefinidas del Registro](https://learn.microsoft.com/en-us/windows/win32/sysinfo/predefined-keys) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro).

## Pregunta 47 · C

Windows Recovery Environment (Windows RE) es el entorno de recuperación de Windows. Incluye, entre otras herramientas, la reparación de inicio. [Microsoft Learn, Windows Recovery Environment](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/windows-recovery-environment--windows-re--technical-reference) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 48 · A

`~/.ssh/authorized_keys` recoge habitualmente las claves públicas aceptadas para autenticar a la cuenta correspondiente. El servidor aplica además las condiciones definidas en su configuración. [OpenSSH, sshd](https://man.openbsd.org/sshd.8) · [Bloque IV, tema 1, § 3.6](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#36-red-y-servicios).

## Pregunta 49 · A

SMART permite consultar indicadores de funcionamiento y resultados de autopruebas de unidades compatibles. Esos datos ayudan a evaluar su estado y planificar el mantenimiento. [smartmontools, S.M.A.R.T.](https://www.smartmontools.org/) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos) · [Bloque IV, tema 1, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#62-linux-y-móviles).

## Pregunta 50 · B

`ansible.builtin.ping` verifica que Ansible puede comunicarse con el nodo y ejecutar un módulo Python. Cuando la prueba es satisfactoria devuelve `pong`. [Ansible, módulo ansible.builtin.ping](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/ping_module.html) · [Bloque IV, tema 1, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#52-automatización-de-sistemas).

## Pregunta 51 · A

`.ps1` es la extensión habitual de un fichero de script de PowerShell. El archivo contiene instrucciones que interpreta el motor de PowerShell. [Microsoft Learn, scripts de PowerShell](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_scripts) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 52 · B

Filesystem Hierarchy Standard define la finalidad de directorios como `/etc`, `/usr` y `/var`. Ayuda a mantener una organización común en sistemas de la familia Unix y Linux. [Filesystem Hierarchy Standard, /etc](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/ch03s07.html) · [Bloque IV, tema 1, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#31-arranque-y-directorios).

## Pregunta 53 · B

Sysprep prepara una instalación de Windows para la captura y reutilización como imagen. La generalización elimina información específica de la instancia que se va a distribuir. [Microsoft Learn, generalización de imágenes con Sysprep](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/sysprep--generalize--a-windows-installation) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue).

## Pregunta 54 · C

Vagrant describe y levanta entornos reproducibles mediante un `Vagrantfile`. VirtualBox aporta la virtualización y Ansible puede configurar el invitado. [HashiCorp, introducción a Vagrant](https://developer.hashicorp.com/vagrant/intro) · [Bloque IV, tema 1, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#52-automatización-de-sistemas).

## Pregunta 55 · C

`lsblk -f` enumera los dispositivos de bloques y añade datos sobre sus sistemas de archivos, como el tipo, la etiqueta y el UUID. [Manual de lsblk](https://man7.org/linux/man-pages/man8/lsblk.8.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 56 · B

`icacls` permite mostrar o administrar las listas de control de acceso de archivos y directorios de Windows. Sus opciones actúan sobre la DACL en la ruta indicada. [Microsoft Learn, icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 57 · D

`Get-Member` muestra el tipo y los miembros de los objetos que recibe, incluidas sus propiedades y métodos. Sirve para identificar qué propiedades utilizar al construir un filtro. [Microsoft Learn, Get-Member](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-member) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 58 · A

Cuando la fuente de reparación de SFC está dañada, primero se repara el almacén de componentes con DISM. Después, SFC puede verificar y reparar los archivos protegidos. [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 59 · D

System File Checker (SFC) comprueba archivos protegidos de Windows y trata de restaurar los que detecta dañados o ausentes. Su objeto de comprobación son los archivos del sistema. [Microsoft Learn, System File Checker](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/sfc) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 60 · B

Salt llama Grains a los datos que describen al minion, como arquitectura, sistema operativo o versión. Esos atributos se pueden usar para seleccionar nodos y adaptar la configuración. [Salt, Grains](https://docs.saltproject.io/en/latest/topics/grains/) · [Bloque IV, tema 1, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#52-automatización-de-sistemas).

## Pregunta 61 · A

`a2ensite` habilita un sitio definido en la instalación de Apache de Debian. Crea el enlace en el directorio de sitios habilitados para que Apache aplique la configuración cuando la relea. [Debian, manual de a2ensite](https://manpages.debian.org/stable/apache2/a2ensite.8.en.html) · [Bloque IV, tema 1, § 3.6](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#36-red-y-servicios).

## Pregunta 62 · B

`fstrim` solicita el descarte de bloques libres en un sistema de archivos montado. Las otras utilidades comprueban estructuras o consultan información de los dispositivos. [Manual de Linux, fstrim](https://man7.org/linux/man-pages/man8/fstrim.8.html) · [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 63 · C

`lsmod` muestra los módulos actualmente cargados. `modinfo` describe módulos, `modprobe` los administra y `depmod` genera información de dependencias. [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 64 · A

`ldd` muestra las dependencias de bibliotecas compartidas de un ejecutable o una biblioteca. La herramienta se emplea sobre binarios de confianza. [Manual de ldd](https://man7.org/linux/man-pages/man1/ldd.1.html) · [Bloque IV, tema 1, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#1-administración-y-software-de-base) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 65 · A

`Get-WinEvent` consulta registros y proveedores de eventos de Windows. Devuelve objetos que permiten revisar los campos y filtrar los eventos de interés. [Microsoft Learn, Get-WinEvent](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.diagnostics/get-winevent) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 66 · C

El mantenimiento predictivo analiza medidas y tendencias del estado del equipo para anticipar una intervención. La temperatura y los signos de degradación aportan evidencias para decidir cuándo actuar. [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 67 · C

El bit setgid en un directorio Linux hace que las nuevas entradas hereden su grupo. Los permisos de acceso de cada entrada se determinan por los modos y las ACL aplicables. [Bloque IV, tema 1, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#32-usuarios-y-permisos).

## Pregunta 68 · D

Microsoft Intune administra dispositivos desde un servicio en la nube. Permite asignarles políticas y configurar el despliegue de actualizaciones en los equipos compatibles. [Microsoft Learn, Microsoft Intune](https://learn.microsoft.com/en-us/intune/intune-service/fundamentals/what-is-intune) · [Bloque IV, tema 1, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#41-ios) · [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 69 · D

BCDBoot usa una instalación de Windows como origen para copiar los archivos necesarios del entorno de arranque y crear o reparar su almacén BCD. [Microsoft Learn, BCDBoot](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/bcdboot-command-line-options-techref-di) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 70 · D

`e2fsck` verifica sistemas de archivos ext2, ext3 y ext4. Para una reparación ordinaria se trabaja con el sistema de archivos desmontado, como en el caso planteado. [Manual de e2fsck](https://man7.org/linux/man-pages/man8/e2fsck.8.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos) · [Bloque IV, tema 1, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#62-linux-y-móviles).

## Pregunta 71 · D

`pvmove` mueve extensiones físicas asignadas entre volúmenes físicos del mismo grupo LVM. Los volúmenes lógicos mantienen sus referencias mientras se reorganiza el almacenamiento. [Manual de pvmove](https://man7.org/linux/man-pages/man8/pvmove.8.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 72 · D

`pwsh` es el ejecutable de la rama moderna de PowerShell, incluida PowerShell 7. Windows PowerShell 5.1 utiliza `powershell.exe`. [Microsoft Learn, ejecutable pwsh](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pwsh) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 73 · D

`vgdisplay` muestra los grupos de volúmenes LVM y datos como su tamaño, extensiones y espacio disponible. [Manual de vgdisplay](https://man7.org/linux/man-pages/man8/vgdisplay.8.html) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 74 · C

SIGTERM solicita al proceso que termine de forma ordenada. Si dispone de un manejador, puede realizar tareas de cierre antes de salir. [Manual de signal](https://man7.org/linux/man-pages/man7/signal.7.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 75 · C

WIM (Windows Imaging Format) es un formato de imagen basado en archivos. Se utiliza para capturar, mantener y desplegar imágenes de Windows. [Microsoft Learn, formatos de imagen de Windows](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/wim-vs-ffu-image-file-formats) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue).

## Pregunta 76 · B

En el acceso por SMB deben autorizar la operación tanto los permisos del recurso compartido como los de NTFS. En el caso planteado, ambos permiten leer y solo el recurso compartido permite modificar. [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro).

## Pregunta 77 · B

`findmnt` consulta los montajes efectivos y puede mostrar su origen y opciones. La configuración de `fstab` por sí sola no acredita qué hay montado actualmente. [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 78 · B

Windows PE es un entorno reducido que se puede arrancar antes de la instalación principal. Se utiliza para preparar equipos, capturar imágenes y desplegar Windows. [Microsoft Learn, Windows PE](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/winpe-intro) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue).

## Pregunta 79 · D

Una operación idempotente logra el estado deseado y, al repetirse sobre ese mismo estado, lo conserva. Esta propiedad facilita volver a ejecutar una configuración sin introducir cambios adicionales. [Bloque IV, tema 1, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#52-automatización-de-sistemas).

## Pregunta 80 · C

`Enter-PSSession` inicia una sesión interactiva de PowerShell con un equipo remoto autorizado. Las órdenes introducidas dentro de esa sesión se ejecutan en el equipo remoto. [Microsoft Learn, Enter-PSSession](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/enter-pssession) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 81 · C

`ausearch -k` consulta los registros de Linux Audit buscando la clave indicada. La clave procede de las reglas de auditoría y facilita agrupar los eventos que generan. [Red Hat, auditoría del sistema en RHEL 9](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/security_hardening/auditing-the-system_security-hardening) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 82 · C

Las pruebas posteriores comprueban que los servicios y aplicaciones siguen funcionando tras la actualización. El resultado del instalador acredita la instalación, pero no la continuidad del servicio. [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 83 · A

`gpresult /r` muestra un resumen del conjunto resultante de directivas aplicadas al usuario o al equipo. Ayuda a contrastar la configuración efectiva con las GPO previstas. [Microsoft Learn, gpresult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) · [Bloque IV, tema 1, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#23-identidad-permisos-y-registro) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 84 · A

`--check` activa el modo de comprobación de Ansible. Los módulos que lo admiten informan de los cambios que aplicarían sin modificar el nodo. [Ansible, modos check y diff](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_checkmode.html) · [Bloque IV, tema 1, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#52-automatización-de-sistemas).

## Pregunta 85 · D

`eventvwr.msc` abre el complemento Visor de eventos. Desde el visor se pueden consultar los registros de aplicación, sistema y seguridad para los que se tenga acceso. [Microsoft Learn, registro de eventos de Windows](https://learn.microsoft.com/en-us/windows/win32/wes/windows-event-log) · [Bloque IV, tema 1, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#22-herramientas-administrativas) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 86 · C

`bcdedit` consulta y modifica entradas y parámetros de Boot Configuration Data. Es la herramienta de consola para examinar o administrar la configuración del cargador de Windows. [Microsoft Learn, BCDEdit](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bcdedit) · [Bloque IV, tema 1, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#21-arranque-instalación-y-despliegue) · [Bloque IV, tema 1, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#24-cmd-y-powershell).

## Pregunta 87 · D

Project Mainline separa componentes concretos de Android en módulos actualizables. Permite distribuir actualizaciones de esos módulos sin esperar a una actualización íntegra del sistema. [Android Open Source Project, Mainline](https://source.android.com/docs/core/ota/modular-system) · [Bloque IV, tema 1, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#42-android) · [Bloque IV, tema 1, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#51-actualizaciones-y-mantenimiento).

## Pregunta 88 · B

PnPUtil administra paquetes de controladores Plug and Play del almacén de Windows. Permite examinar y gestionar los paquetes disponibles para los dispositivos. [Microsoft Learn, sintaxis de PnPUtil](https://learn.microsoft.com/en-us/windows-hardware/drivers/devtest/pnputil-command-syntax) · [Bloque IV, tema 1, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#25-software-y-controladores).

## Pregunta 89 · C

La opción `-u` desbloquea la contraseña de la cuenta eliminando la marca añadida por el bloqueo. `-l` bloquea, `-S` muestra el estado y `-e` fuerza la caducidad. [Bloque IV, tema 1, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#32-usuarios-y-permisos).

## Pregunta 90 · A

`systemctl --failed` muestra las unidades que están en estado fallido. Proporciona un primer listado desde el que seleccionar qué servicios u otras unidades necesitan diagnóstico. [systemd, manual de systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 91 · D

`getent passwd` consulta la base de cuentas a través de NSS. Incluye los resultados de las fuentes que estén configuradas para esa base, además de las cuentas locales cuando proceda. [Manual de getent](https://man7.org/linux/man-pages/man1/getent.1.html) · [Bloque IV, tema 1, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#32-usuarios-y-permisos).

## Pregunta 92 · D

`xfs_repair` repara sistemas de archivos XFS. `xfs_growfs` amplía su capacidad y las otras utilidades se emplean con sistemas de la familia ext. [Bloque IV, tema 1, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#62-linux-y-móviles).

## Pregunta 93 · D

`systemctl daemon-reload` hace que el gestor de systemd vuelva a leer las definiciones de unidades y sus dependencias. Se aplica al gestor después de editar un archivo de unidad. [systemd, manual de systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 94 · D

DNF es el gestor de alto nivel utilizado habitualmente en RHEL 9. Resuelve dependencias y obtiene paquetes RPM de los repositorios configurados. [Red Hat, gestión de software con DNF](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/managing_software_with_the_dnf_tool/) · [Bloque IV, tema 1, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#35-paquetes-y-repositorios).

## Pregunta 95 · A

`modprobe` solicita la carga de un módulo del núcleo y resuelve las dependencias conocidas de ese módulo. Así se pueden incorporar los componentes auxiliares requeridos. [Manual de modprobe](https://man7.org/linux/man-pages/man8/modprobe.8.html) · [Bloque IV, tema 1, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#31-arranque-y-directorios) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 96 · C

El desplazamiento `-1` selecciona el arranque anterior entre los conservados. El valor cero selecciona el actual y `-r` cambia el orden de presentación. [Manual de systemd, journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html) · [Bloque IV, tema 1, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#33-procesos-servicios-y-registros).

## Pregunta 97 · B

El initramfs proporciona un entorno inicial en memoria durante el arranque de Linux. Desde él se cargan los componentes necesarios para localizar y montar la raíz definitiva. [Linux Kernel, initramfs](https://docs.kernel.org/filesystems/ramfs-rootfs-initramfs.html) · [Bloque IV, tema 1, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#31-arranque-y-directorios).

## Pregunta 98 · C

La opción `/f` de CHKDSK solicita que se corrijan errores lógicos del volumen. Para poder reparar, Windows necesita acceso exclusivo al sistema de archivos. [Microsoft Learn, chkdsk](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/chkdsk) · [Bloque IV, tema 1, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#61-windows).

## Pregunta 99 · C

`getfacl` muestra las ACL POSIX ampliadas aplicadas a un archivo o directorio. Su salida incluye, cuando existan, las entradas específicas de usuarios y grupos. [Manual de getfacl](https://man7.org/linux/man-pages/man1/getfacl.1.html) · [Bloque IV, tema 1, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#32-usuarios-y-permisos).

## Pregunta 100 · A

`diskmgmt.msc` abre Administración de discos. El complemento muestra los discos, las particiones y los volúmenes y permite gestionar su configuración. [Microsoft Learn, Administración de discos](https://learn.microsoft.com/en-us/windows-server/storage/disk-management/overview-of-disk-management) · [Bloque IV, tema 1, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#22-herramientas-administrativas) · [Bloque IV, tema 1, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos).

## Pregunta 101 · C

En octal 6=lectura y escritura, 4=lectura y 0=ningún permiso; se aplican sucesivamente a propietario, grupo y otros. [Bloque IV, tema 1, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#3-administración-de-linux) · [INAP · 2021-11-06 · pregunta 32](../../examenes/tai-l-2021.json).

## Pregunta 102 · A

apt update refresca los índices de paquetes disponibles; apt upgrade instala actualizaciones. [Bloque IV, tema 1, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#5-actualización-mantenimiento-y-automatización) · [INAP · 2021-11-06 · pregunta 59](../../examenes/tai-l-2021.json).

## Pregunta 103 · C

net start sin parámetros enumera los servicios arrancados en Windows. [Bloque IV, tema 1, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#2-administración-de-windows) · [INAP · 2021-11-06 · pregunta 64](../../examenes/tai-l-2021.json).

## Pregunta 104 · D

init se relaciona con la inicialización del sistema y servicios, no con el arranque de un usuario. [Bloque IV, tema 1, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#3-administración-de-linux) · [INAP · 2023-09-17 · pregunta 62](../../examenes/tai-l-2023.json).

## Pregunta 105 · A

sfc /scannow verifica y repara archivos protegidos de Windows mediante System File Checker. [Bloque IV, tema 1, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#6-diagnóstico-y-reparación) · [INAP · 2024-12-14 · pregunta 56](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · A

exFAT admite volúmenes grandes y se usa de forma nativa en Windows y macOS; APFS es propio de Apple. [Bloque IV, tema 1, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#2-administración-de-windows) · [INAP · 2026-05-23 · pregunta 59](../../examenes/tai-l-2026-a.json).

## Pregunta 107 · B

tail -f muestra el final de un archivo y sigue las líneas nuevas conforme se añaden. [Bloque IV, tema 1, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#3-administración-de-linux) · [INAP · 2026-05-23 · pregunta 60](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · B

Los campos cron son minuto, hora, día del mes, mes y día de semana. 0 5 8 11 * especifica 5:00 el 8 de noviembre. [Bloque IV, tema 1, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#5-actualización-mantenimiento-y-automatización) · [INAP · 2026-05-23 · pregunta 61](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · B

El comando mv origen destino mueve o renombra un archivo; no hay que copiar y borrar por separado. [Bloque IV, tema 1, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-01.md#3-administración-de-linux) · [INAP · 2026-07-24 · pregunta 30](../../examenes/tai-l-2026-extraordinario.json).
