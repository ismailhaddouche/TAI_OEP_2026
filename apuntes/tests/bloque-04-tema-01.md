# Test IV.1. Administración del sistema operativo y software de base. Actualización, mantenimiento y reparación del sistema operativo.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Antes de reiniciar el servidor OpenSSH, se quiere revisar su configuración global. El fichero que corresponde al servicio, no al cliente, es:

- a) `/etc/ssh/ssh_config`
- b) `/etc/ssh/sshd_config`
- c) `~/.ssh/known_hosts`
- d) `~/.ssh/authorized_keys`

**2.** En la seguridad de objetos de Windows pueden configurarse reglas para auditar accesos correctos o fallidos. ¿En cuál de estas estructuras se especifican esas reglas?

- a) SID
- b) GPO
- c) SACL
- d) DACL

**3.** Para inventariar un equipo Windows hacen falta datos de hardware, componentes y entorno de software en una misma herramienta. Seleccione el ejecutable adecuado:

- a) `regedit.exe`
- b) `msinfo32.exe`
- c) `resmon.exe`
- d) `msconfig.exe`

**4.** ¿Qué edición histórica de PowerShell basada en .NET Framework está vinculada a Windows y utiliza powershell.exe?

- a) PowerShell Core 6
- b) PowerShell 7
- c) Bash 5
- d) Windows PowerShell 5.1

**5.** En Linux, un sistema de archivos tiene espacio libre en bytes, pero se sospecha que ha agotado sus inodos. Seleccione el comando que permite comprobar su ocupación:

- a) `du -sh`
- b) `df -i`
- c) `lsblk -f`
- d) `free -h`

**6.** ¿Qué cmdlet enumera los paquetes de aplicaciones Appx o MSIX instalados para perfiles de usuario?

- a) `Get-AppxPackage`
- b) `Get-Package`
- c) `Get-WindowsFeature`
- d) `Get-AppxProvisionedPackage`

**7.** Las aplicaciones de Windows consultan una vista combinada de asociaciones de archivos y registros de clases COM. Esa vista figura en la rama:

- a) `HKEY_CLASSES_ROOT`
- b) `HKEY_CURRENT_CONFIG`
- c) `HKEY_USERS`
- d) `HKEY_LOCAL_MACHINE`

**8.** Un técnico quiere observar en Windows la evolución de los contadores de rendimiento. ¿Cuál de los siguientes complementos debe abrir?

- a) `regedit.exe`
- b) `devmgmt.msc`
- c) `taskschd.msc`
- d) `perfmon.msc`

**9.** Un equipo Windows sufre conflictos con aplicaciones o servicios de terceros durante el inicio. Se quiere iniciar Windows manteniendo los servicios de Microsoft y desactivando de forma selectiva los demás elementos de inicio. ¿Qué procedimiento corresponde?

- a) Modo seguro.
- b) Restaurar sistema.
- c) Arranque limpio.
- d) Restablecer este PC.

**10.** Se ha diagnosticado corrupción en el almacén de componentes de la instalación de Windows en ejecución. Indique las opciones de DISM destinadas a repararlo:

- a) `/Online /Cleanup-Image /RestoreHealth`
- b) `/Online /Cleanup-Image /CheckHealth`
- c) `/Online /Get-Drivers`
- d) `/Online /Cleanup-Image /ScanHealth`

**11.** Para rotar y comprimir archivos de registro tradicionales, y aplicar una política de conservación, se utiliza:

- a) `rsync`
- b) `modprobe`
- c) `logrotate`
- d) `crontab`

**12.** Google Play debe generar paquetes APK distintos a partir de un mismo archivo de publicación, según las características de cada dispositivo. Seleccione el formato de ese archivo.

- a) MSIX
- b) IPA
- c) AAB
- d) APK

**13.** ¿Qué componente de Salt permite distribuir datos de configuración específicos a los minions autorizados?

- a) Grains.
- b) Inventory de Ansible.
- c) Registry.
- d) Pillar.

**14.** ¿Qué comando habitual cambia el directorio raíz visible de un proceso y ejecuta un programa dentro de él?

- a) `chmod`
- b) `mount`
- c) `umask`
- d) `chroot`

**15.** Un servicio está detenido. Para saber si está habilitado para iniciarse según su configuración, sin confundirlo con su estado actual, debe consultarse con:

- a) `systemctl is-enabled`
- b) `systemctl is-active`
- c) `systemctl is-failed`
- d) `systemctl cat`

**16.** Se va a comprobar la disponibilidad de nuevas versiones en los repositorios APT. Elija la orden que actualiza los índices locales sin instalar las actualizaciones:

- a) `apt upgrade`
- b) `apt update`
- c) `apt full-upgrade`
- d) `apt install`

**17.** ¿Qué comando permite editar y validar la sintaxis de la configuración principal de sudo?

- a) `chage`
- b) `visudo`
- c) `usermod`
- d) `vipw`

**18.** El administrador no quiere aprobar las actualizaciones de cada equipo por separado. De las soluciones tradicionales propuestas, identifique la que centraliza su aprobación y distribución en servidores de la organización:

- a) WDS
- b) Windows PE
- c) AD CS
- d) WSUS

**19.** ¿Qué modo de restauración de bajo nivel de dispositivos Apple se denomina Device Firmware Update?

- a) DFU
- b) OTA
- c) FRP
- d) ADE

**20.** ¿Qué utilidad convierte formatos de paquetes, por ejemplo RPM a DEB, sin garantizar compatibilidad funcional?

- a) `synaptic`
- b) `alien`
- c) `aptitude`
- d) `rpm`

**21.** Un sistema de archivos ext4 debe aprovechar el espacio ya ampliado de su dispositivo subyacente. ¿Cuál de estas herramientas permite redimensionarlo?

- a) `xfs_growfs`
- b) `mkfs.ext4`
- c) `resize2fs`
- d) `e2fsck`

**22.** Un equipo RHEL utiliza etiquetas y políticas para aplicar control obligatorio de acceso. La tecnología que proporciona ese control es:

- a) SELinux
- b) PAM
- c) AppArmor
- d) LVM

**23.** Una organización quiere incorporar dispositivos iOS personales a la gestión corporativa con la modalidad de Apple prevista específicamente para ese uso. ¿Qué modalidad corresponde?

- a) Automated Device Enrollment.
- b) User Enrollment.
- c) Device Firmware Update.
- d) Android Zero-touch Enrollment.

**24.** Durante un pico de entrada y salida de disco se necesita saber qué procesos o hilos lo producen. Indique la utilidad más adecuada:

- a) `iotop`
- b) `free`
- c) `uptime`
- d) `who`

**25.** La ampliación corresponde a un sistema de archivos XFS que permanece montado. ¿Cuál de los comandos propuestos está destinado a esa operación?

- a) `resize2fs`
- b) `xfs_repair`
- c) `mkfs.xfs`
- d) `xfs_growfs`

**26.** ¿Qué componente de ADB se ejecuta en el dispositivo Android para atender las comunicaciones de depuración?

- a) `adbd`
- b) `gradle`
- c) `logcat`
- d) `fastboot`

**27.** Para inventariar equipos Linux de varias distribuciones, un script necesita leer los campos `ID` y `VERSION_ID` en la ruta habitual definida para identificar el sistema. ¿Qué archivo debe consultar primero?

- a) `/etc/fstab`.
- b) `/etc/hostname`.
- c) `/proc/cmdline`.
- d) `/etc/os-release`.

**28.** Una cuenta de Windows cambia de nombre, pero los permisos siguen vinculados a su identidad anterior al cambio. ¿Qué siglas identifican ese valor estable?

- a) GID
- b) SID
- c) GUID
- d) UID

**29.** ¿Qué comando ADB obtiene los registros disponibles del sistema Android?

- a) `adb shell pm list packages`
- b) `adb install`
- c) `adb devices`
- d) `adb logcat`

**30.** Entre varias ramas de una aplicación interesa escoger la mantenida durante un periodo prolongado por el proveedor. En la documentación del producto se identifica como:

- a) EOL
- b) OTA
- c) LTS
- d) RTM

**31.** En Debian se quiere desinstalar un paquete y eliminar también los archivos de configuración que gestiona ese paquete, sin limitarse a retirar sus ejecutables. Seleccione la orden de APT adecuada.

- a) `apt remove`
- b) `apt clean`
- c) `apt autoclean`
- d) `apt purge`

**32.** ¿Qué paquete Debian recoge estadísticas de uso de paquetes y puede enviarlas de forma voluntaria?

- a) `popularity-contest`
- b) `tasksel`
- c) `unattended-upgrades`
- d) `debconf`

**33.** Para consultar con `journalctl` solo los mensajes del arranque actual, sin especificar un arranque distinto, se utiliza:

- a) `journalctl -p`
- b) `journalctl -f`
- c) `journalctl -u`
- d) `journalctl -b`

**34.** Tras modificar la configuración de OpenSSH, se quiere comprobar su validez antes de reiniciar el servicio. Seleccione la prueba que ofrece `sshd`:

- a) `sshd -p`
- b) `sshd -D`
- c) `sshd -t`
- d) `sshd -d`

**35.** ¿Qué comando consulta los estados de selección de paquetes en Debian?

- a) `dpkg --audit`
- b) `dpkg --get-selections`
- c) `dpkg -i`
- d) `apt update`

**36.** En un parque administrado de equipos Windows se quiere automatizar la rotación de contraseñas de las cuentas de administrador local. Indique la tecnología específica para esta tarea:

- a) Windows PE
- b) Windows LAPS
- c) Windows Update
- d) Windows Hello

**37.** ¿Qué modalidad de Apple permite inscribir automáticamente dispositivos de una organización en un servicio MDM?

- a) Automated Device Enrollment.
- b) User Enrollment.
- c) TestFlight.
- d) DFU.

**38.** ¿Qué comando es el cliente de línea de comandos de Windows Package Manager?

- a) `msiexec`
- b) `dism`
- c) `pnputil`
- d) `winget`

**39.** ¿Qué servicio de Apple avisa a los dispositivos gestionados para que contacten con su servidor MDM?

- a) APNs
- b) iCloud Drive
- c) AirDrop
- d) TestFlight

**40.** Tras un problema con un controlador, conviene arrancar Windows con un conjunto reducido de servicios y controladores. Esta modalidad se denomina:

- a) Modo de auditoría de Sysprep.
- b) Modo seguro.
- c) Inicio rápido.
- d) Suspensión híbrida.

**41.** En un dispositivo Android de pruebas autorizado se necesita generar un informe que reúna registros y datos de diagnóstico del sistema. ¿Qué comando de ADB cubre esa tarea?

- a) `adb bugreport`.
- b) `adb logcat`.
- c) `adb devices`.
- d) `adb shell pm list packages`.

**42.** Para conservar un montaje y sus opciones tras reiniciar un sistema Linux, el fichero de configuración tradicional es:

- a) `/etc/passwd`
- b) `/etc/exports`
- c) `/etc/fstab`
- d) `/etc/mtab`

**43.** En Windows, un usuario de una cuenta administradora ejecuta una aplicación con el token filtrado habitual. Al solicitar privilegios de administración, recibe una petición de consentimiento para elevarlos. Seleccione la tecnología que regula esa elevación.

- a) DFS
- b) WSUS
- c) UAC
- d) EFS

**44.** ¿Qué estructura almacena la configuración utilizada por Windows Boot Manager?

- a) SAM
- b) BCD
- c) GPT
- d) WIM

**45.** Tras cambiar la configuración de Windows se desea revertir el estado de archivos y ajustes del sistema, sin usar el mecanismo como copia de documentos personales. La función apropiada es:

- a) BitLocker.
- b) Windows Update for Business.
- c) Historial de archivos.
- d) Restaurar sistema.

**46.** Un programa de Windows guarda preferencias distintas para cada cuenta y escribe en el Registro de la sesión con la que se está ejecutando. Seleccione la rama correspondiente.

- a) `HKEY_CURRENT_USER`
- b) `HKEY_LOCAL_MACHINE`
- c) `HKEY_CURRENT_CONFIG`
- d) `HKEY_CLASSES_ROOT`

**47.** Un equipo Windows no inicia correctamente y se necesita utilizar las herramientas de reparación sin entrar en el escritorio normal. Seleccione el entorno diseñado para esa recuperación.

- a) Windows PE
- b) Windows Admin Center
- c) Windows RE
- d) Windows Terminal

**48.** En un servidor SSH se quiere permitir que un usuario se autentique con una clave pública determinada. Seleccione el fichero habitual de la cuenta del servidor donde se incorpora esa clave pública autorizada.

- a) `~/.ssh/authorized_keys`
- b) `~/.ssh/known_hosts`
- c) `~/.ssh/config`
- d) `/etc/ssh/ssh_config`

**49.** ¿Qué tecnología ofrece indicadores de salud de dispositivos de almacenamiento?

- a) SMART
- b) GPT
- c) TRIM
- d) LVM

**50.** En una comprobación habitual de Ansible sobre un nodo Linux se necesita confirmar tanto la conectividad como la disponibilidad de Python, sin enviar un eco ICMP. Seleccione el módulo:

- a) `ansible.builtin.template`
- b) `ansible.builtin.ping`
- c) `ansible.builtin.file`
- d) `ansible.builtin.copy`

**51.** ¿Qué extensión identifica los scripts ordinarios de PowerShell?

- a) `.ps1`
- b) `.psm1`
- c) `.bat`
- d) `.psd1`

**52.** ¿Qué estándar describe la organización de directorios en sistemas Unix y Linux?

- a) POSIX ACL.
- b) Filesystem Hierarchy Standard (FHS).
- c) System V ABI.
- d) GUID Partition Table.

**53.** Antes de capturar una instalación de Windows como imagen para otros equipos, debe generalizarse. El paso se lleva a cabo con:

- a) `PnPUtil`
- b) `Sysprep`
- c) `SFC`
- d) `BCDEdit`

**54.** Un equipo quiere reproducir entornos locales de desarrollo a partir de archivos de configuración y cajas reutilizables (boxes), utilizando VirtualBox como proveedor. ¿Qué herramienta gestiona ese entorno mediante el subcomando `up`?

- a) Terraform.
- b) Puppet.
- c) Vagrant.
- d) Ansible.

**55.** En Linux se necesitan identificar los dispositivos de bloques, los tipos de sistemas de archivos y sus UUID antes de montar un volumen. Seleccione la orden adecuada.

- a) `lspci`
- b) `ps aux`
- c) `lsblk -f`
- d) `lsusb`

**56.** ¿Qué comando de Windows permite consultar y modificar DACL de archivos y directorios NTFS?

- a) `chkdsk`
- b) `icacls`
- c) `diskpart`
- d) `bcdedit`

**57.** Antes de escribir un filtro en PowerShell, una técnica quiere inspeccionar las propiedades y los métodos de los objetos de la canalización. ¿A qué cmdlet debe enviarlos?

- a) `Get-Alias`
- b) `Get-Command`
- c) `Get-Help`
- d) `Get-Member`

**58.** Tras una corrupción de archivos protegidos de Windows, se comprueba que también está dañado el almacén de componentes. ¿Qué orden de reparación corresponde?

- a) Reparar el almacén con DISM y luego comprobar los archivos protegidos con SFC.
- b) Comprobar los archivos con SFC y luego ejecutar DISM únicamente para inventariar controladores.
- c) Comprobar el volumen con CHKDSK y luego regenerar el entorno de arranque con BCDBoot.
- d) Reconstruir el almacén con BCDEdit y luego comprobar las aplicaciones con SFC.

**59.** ¿Qué herramienta está específicamente destinada a reparar archivos protegidos del sistema de Windows?

- a) `BCDEdit`
- b) `DiskPart`
- c) `Sysprep`
- d) `SFC`

**60.** ¿Qué nombre recibe en Salt la información sobre características del nodo, como sistema operativo y arquitectura?

- a) Pillar.
- b) Grains.
- c) Playbooks.
- d) States.

**61.** ¿Qué comando de Debian permite habilitar un sitio virtual de Apache HTTP Server?

- a) `a2ensite`
- b) `a2dissite`
- c) `apache2ctl -M`
- d) `a2enmod`

**62.** En Linux se necesita comunicar a la unidad los bloques que ya no están en uso en un sistema de archivos montado que admite descarte. ¿Qué utilidad realiza esa operación?

- a) `fsck`.
- b) `fstrim`.
- c) `blkid`.
- d) `lsblk`.

**63.** Tras instalar un controlador, se quiere comprobar qué módulos están cargados en el núcleo Linux, sin solicitar la carga de otro. Indique la utilidad adecuada.

- a) `modinfo`.
- b) `modprobe`.
- c) `lsmod`.
- d) `depmod`.

**64.** Antes de desplegar un ejecutable de confianza en Linux se quiere comprobar de qué bibliotecas compartidas depende. Seleccione la utilidad que permite consultarlas.

- a) `ldd`
- b) `lsmod`
- c) `stat`
- d) `lsof`

**65.** ¿Qué cmdlet permite consultar registros de eventos de Windows mediante la infraestructura moderna de eventos?

- a) `Get-WinEvent`
- b) `Get-Process`
- c) `Get-CimSession`
- d) `Get-ItemProperty`

**66.** El análisis de tendencias de temperatura y degradación permite intervenir antes de que falle un equipo. Señale el tipo de mantenimiento descrito:

- a) Adaptativo.
- b) Correctivo.
- c) Predictivo.
- d) Perfectivo.

**67.** En Linux, los miembros de dos equipos crean archivos en un directorio de grupo. El administrador quiere que los nuevos archivos pertenezcan al grupo de ese directorio aunque sus creadores tengan otro grupo principal. ¿Qué bit debe activar sobre el directorio?

- a) Setuid.
- b) Sticky bit.
- c) Setgid.
- d) Ejecución para otros.

**68.** ¿Qué servicio en la nube de Microsoft permite aplicar políticas de gestión de dispositivos y actualizaciones?

- a) AD CS
- b) Windows PE
- c) Hyper-V Manager
- d) Microsoft Intune

**69.** ¿Qué utilidad permite crear o reconstruir los archivos de arranque de Windows a partir de una instalación del sistema?

- a) `WinGet`
- b) `SFC`
- c) `Regedit`
- d) `BCDBoot`

**70.** Tras desmontar una partición ext4 se desea comprobar su sistema de archivos. Entre las utilidades propuestas, señale la específica para la familia ext.

- a) `btrfs check`
- b) `fsck.fat`
- c) `xfs_repair`
- d) `e2fsck`

**71.** En un mismo grupo LVM hay que trasladar extensiones ya asignadas de un volumen físico a otro. La orden de administración indicada para ese traslado es:

- a) `lvrename`
- b) `vgreduce`
- c) `pvcreate`
- d) `pvmove`

**72.** ¿Qué ejecutable corresponde a PowerShell 7?

- a) `cmd`
- b) `powershell_ise`
- c) `wscript`
- d) `pwsh`

**73.** ¿Qué herramienta de LVM muestra información detallada de los grupos de volúmenes?

- a) `fdisk`
- b) `pvdisplay`
- c) `lvdisplay`
- d) `vgdisplay`

**74.** Al detener un proceso se desea solicitar una terminación que pueda gestionar, en lugar de forzarla de inmediato. La señal habitual es:

- a) SIGKILL
- b) SIGCONT
- c) SIGTERM
- d) SIGSTOP

**75.** ¿Qué formato de imagen basado en archivos se utiliza habitualmente para distribuir imágenes de Windows?

- a) MSI
- b) APK
- c) WIM
- d) VHDX

**76.** Una persona accede por SMB a una carpeta de Windows. El permiso del recurso compartido autoriza lectura y modificación, pero NTFS solo le concede lectura. Sin otros permisos aplicables, ¿qué puede hacer por esa conexión?

- a) Leer y modificar los archivos.
- b) Leer los archivos, sin modificarlos.
- c) Modificar los archivos, sin leerlos.
- d) Enumerar la carpeta, sin abrir sus archivos.

**77.** Se necesita averiguar qué dispositivo está montado en `/datos` y con qué opciones efectivas, aunque el montaje se haya realizado manualmente. Seleccione el comando específico para consultar montajes activos.

- a) `blkid /datos`.
- b) `findmnt /datos`.
- c) `du -sh /datos`.
- d) `ls /datos`.

**78.** Antes de instalar un sistema operativo se necesita arrancar un entorno reducido de Windows para preparar el equipo. Seleccione el entorno de preinstalación:

- a) Windows Sandbox
- b) Windows PE
- c) Windows Hello
- d) Windows RE

**79.** Un administrador ejecuta dos veces la misma automatización de configuración y, en la segunda ejecución, no cambia nada porque el sistema ya coincide con el estado deseado. Esa propiedad se denomina:

- a) Mutabilidad.
- b) Concurrencia.
- c) Atomicidad.
- d) Idempotencia.

**80.** ¿Qué cmdlet establece una sesión remota interactiva de PowerShell?

- a) `Remove-PSSession`
- b) `Invoke-Command`
- c) `Enter-PSSession`
- d) `Get-PSSession`

**81.** ¿Qué comando consulta los eventos del subsistema Linux Audit utilizando una clave asociada a sus reglas?

- a) `augenrules --load`
- b) `journalctl -b`
- c) `ausearch -k`
- d) `auditctl -l`

**82.** Se instala un parche con éxito en el grupo piloto. Antes de ampliar el despliegue, ¿qué comprobación aporta evidencia de que los equipos siguen prestando servicio?

- a) Comprobar únicamente que el instalador devolvió un código de éxito.
- b) Verificar el número de equipos que aún no han recibido el parche.
- c) Ejecutar pruebas funcionales de las aplicaciones y los servicios afectados.
- d) Comparar la fecha de publicación con la del parche anterior.

**83.** ¿Qué comando muestra un resumen de las directivas de grupo resultantes?

- a) `gpresult /r`
- b) `gpupdate /force`
- c) `whoami /all`
- d) `net localgroup`

**84.** Se quiere previsualizar el efecto de un playbook sin aplicar sus cambios, siempre que los módulos lo permitan. La opción de `ansible-playbook` es:

- a) `--check`
- b) `--list-tasks`
- c) `--list-hosts`
- d) `--syntax-check`

**85.** ¿Qué complemento MMC abre el visor de eventos de Windows?

- a) `gpedit.msc`
- b) `certmgr.msc`
- c) `taskschd.msc`
- d) `eventvwr.msc`

**86.** ¿Qué comando permite consultar y configurar las entradas de Boot Configuration Data?

- a) `msinfo32`
- b) `diskpart`
- c) `bcdedit`
- d) `bootsect`

**87.** ¿Qué iniciativa de Android permite actualizar módulos concretos del sistema mediante mecanismos independientes de una actualización completa del sistema operativo?

- a) Factory Reset Protection.
- b) Project Treble.
- c) Android Verified Boot.
- d) Project Mainline.

**88.** ¿Qué utilidad permite administrar paquetes de controladores Plug and Play del almacén de controladores de Windows?

- a) `WinGet`
- b) `PnPUtil`
- c) `Robocopy`
- d) `BCDBoot`

**89.** Una cuenta local de Linux está bloqueada solo para la autenticación por contraseña y su hash se ha conservado. ¿Qué opción de `passwd` permite reactivar la contraseña previa?

- a) `-l`.
- b) `-S`.
- c) `-u`.
- d) `-e`.

**90.** ¿Qué comando systemd enumera las unidades cuyo estado es fallido?

- a) `systemctl --failed`
- b) `systemctl daemon-reload`
- c) `systemctl list-timers`
- d) `systemctl is-enabled`

**91.** ¿Qué comando consulta las cuentas de usuario mediante las fuentes de nombres configuradas en NSS?

- a) `ls /home`
- b) `cat /etc/shadow`
- c) `groups`
- d) `getent passwd`

**92.** Se detectan inconsistencias en un sistema de archivos XFS. Ya se ha desmontado y se quiere utilizar la herramienta específica para repararlo. ¿Cuál corresponde?

- a) `xfs_growfs`.
- b) `e2fsck`.
- c) `resize2fs`.
- d) `xfs_repair`.

**93.** Se ha editado a mano el fichero de una unidad de systemd. Para que el gestor vuelva a leer las definiciones, la orden apropiada es:

- a) `systemctl isolate`
- b) `systemctl enable`
- c) `systemctl restart`
- d) `systemctl daemon-reload`

**94.** ¿Qué gestor de paquetes de alto nivel utiliza habitualmente RHEL 9?

- a) APT
- b) Zypper
- c) Pacman
- d) DNF

**95.** ¿Qué herramienta permite cargar módulos del núcleo considerando sus dependencias?

- a) `modprobe`
- b) `lsof`
- c) `lsmod`
- d) `stat`

**96.** En Linux con el diario de systemd configurado como persistente, un equipo acaba de reiniciarse tras una incidencia. ¿Qué opción de `journalctl` selecciona el arranque inmediatamente anterior?

- a) `-b 0`.
- b) `-b -2`.
- c) `-b -1`.
- d) `-r`.

**97.** Durante el arranque de Linux todavía no está montada la raíz definitiva. El entorno temporal que permite localizarla y montarla se denomina:

- a) GRUB
- b) initramfs
- c) cron
- d) systemd journal

**98.** ¿Qué opción de CHKDSK solicita corregir errores lógicos de un volumen?

- a) `/scan`
- b) `/v`
- c) `/f`
- d) `/l`

**99.** ¿Qué comando permite consultar las listas de control de acceso POSIX ampliadas de un archivo?

- a) `chown`
- b) `setfacl`
- c) `getfacl`
- d) `chmod`

**100.** ¿Qué complemento MMC permite administrar discos y particiones?

- a) `diskmgmt.msc`
- b) `devmgmt.msc`
- c) `services.msc`
- d) `perfmon.msc`

**101.** En los sistemas Linux, si se ejecuta el comando chmod 640 para modificar los permisos de un archivo, ¿qué permisos estoy asignando?

- a) Acceso de lectura, escritura y ejecución al propietario, acceso de lectura al grupo y ningún acceso al resto de usuarios.
- b) Acceso de lectura, escritura y ejecución al propietario, acceso de lectura y escritura al grupo, y acceso de ejecución al resto de usuarios.
- c) Acceso de lectura y escritura al propietario, acceso de lectura al grupo, y ningún acceso al resto de usuarios.
- d) Acceso de lectura y escritura al propietario, acceso de ejecución al grupo, y ningún acceso al resto de usuarios.

**102.** En sistemas Debian, ¿cuál de los siguientes comandos permitiría descargar la información de los paquetes desde todas las fuentes configuradas?

- a) apt update
- b) apt upgrade
- c) apt full-upgrade
- d) apt list

**103.** ¿Qué comando se debe ejecutar para mostrar un listado de los servicios en ejecución en un ordenador con sistema operativo Windows 10?

- a) Net view services
- b) Net start process
- c) Net start
- d) Net start all

**104.** En un sistema UNIX, cuál es la respuesta INCORRECTA:

- a) El GID es el número de identificación de grupo.
- b) El UID es el número de identificación de usuario.
- c) El administrador del sistema se denomina root.
- d) El proceso init se refiere al proceso de arranque de un usuario.

**105.** El comando sfc /scannow:

- a) Examina todos los archivos de sistema protegidos y reemplaza los archivos dañados con una copia en caché.
- b) Rrepara el entorno de arranque ubicado en la partición del sistema.
- c) Muestra o establece la directiva de red de área de almacenamiento (sanSAN) para el sistema operativo.
- d) Analizar uno o varios servidores con una directiva generada por SCW.

**106.** ¿Qué formato de disco se puede usar de manera nativa tanto en sistemas operativos Windows, en volúmenes de más de 32 GB, como en macOS Tahoe?

- a) ExFAT
- b) APFS
- c) HFS+
- d) ReFS

**107.** En Linux, para ver en tiempo real el contenido de un fichero de registro a medida que crece, se puede usar el comando:

- a) tail -r
- b) tail -f
- c) tail -w
- d) tail -u

**108.** Una tarea en el Crontab de Linux con la especificación de tiempo 0 5 8 11 * se ejecutará:

- a) A las 00:05 del día 11 de agosto.
- b) A las 05:00 del día 8 de noviembre.
- c) A las 05:00 del día 11 de agosto.
- d) A las 00:05 del día 8 de noviembre.

**109.** En Linux si queremos renombrar el archivo denominado “PAGOS” con el nuevo nombre “RECIBOS”, ejecutaremos el comando:

- a) rm PAGOS RECIBOS
- b) mv PAGOS RECIBOS
- c) mv RECIBOS PAGOS
- d) rm RECIBOS PAGOS

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 29 | D | 57 | D | 85 | D |
| 2 | C | 30 | C | 58 | A | 86 | C |
| 3 | B | 31 | D | 59 | D | 87 | D |
| 4 | D | 32 | A | 60 | B | 88 | B |
| 5 | B | 33 | D | 61 | A | 89 | C |
| 6 | A | 34 | C | 62 | B | 90 | A |
| 7 | A | 35 | B | 63 | C | 91 | D |
| 8 | D | 36 | B | 64 | A | 92 | D |
| 9 | C | 37 | A | 65 | A | 93 | D |
| 10 | A | 38 | D | 66 | C | 94 | D |
| 11 | C | 39 | A | 67 | C | 95 | A |
| 12 | C | 40 | B | 68 | D | 96 | C |
| 13 | D | 41 | A | 69 | D | 97 | B |
| 14 | D | 42 | C | 70 | D | 98 | C |
| 15 | A | 43 | C | 71 | D | 99 | C |
| 16 | B | 44 | B | 72 | D | 100 | A |
| 17 | B | 45 | D | 73 | D | 101 | C |
| 18 | D | 46 | A | 74 | C | 102 | A |
| 19 | A | 47 | C | 75 | C | 103 | C |
| 20 | B | 48 | A | 76 | B | 104 | D |
| 21 | C | 49 | A | 77 | B | 105 | A |
| 22 | A | 50 | B | 78 | B | 106 | A |
| 23 | B | 51 | A | 79 | D | 107 | B |
| 24 | A | 52 | B | 80 | C | 108 | B |
| 25 | D | 53 | B | 81 | C | 109 | B |
| 26 | A | 54 | C | 82 | C |  |  |
| 27 | D | 55 | C | 83 | A |  |  |
| 28 | B | 56 | B | 84 | A |  |  |
