# Test IV.1. Administración del sistema operativo y software de base. Actualización, mantenimiento y reparación del sistema operativo.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Antes de reiniciar el servidor OpenSSH, se quiere revisar su configuración global. El fichero que corresponde al servicio, no al cliente, es:

- a) `/etc/ssh/ssh_config`
- b) `~/.ssh/authorized_keys`
- c) `/etc/ssh/sshd_config`
- d) `~/.ssh/known_hosts`

**2.** En la seguridad de objetos de Windows pueden configurarse reglas para auditar accesos correctos o fallidos. ¿En cuál de estas estructuras se especifican esas reglas?

- a) GPO
- b) SID
- c) DACL
- d) SACL

**3.** Para inventariar un equipo Windows hacen falta datos de hardware, componentes y entorno de software en una misma herramienta. Seleccione el ejecutable adecuado:

- a) `regedit.exe`
- b) `resmon.exe`
- c) `msconfig.exe`
- d) `msinfo32.exe`

**4.** ¿Qué edición histórica de PowerShell basada en .NET Framework está vinculada a Windows y utiliza powershell.exe?

- a) Windows PowerShell 5.1
- b) PowerShell 7
- c) PowerShell Core 6
- d) Bash 5

**5.** En Linux, un sistema de archivos tiene espacio libre en bytes, pero se sospecha que ha agotado sus inodos. Seleccione el comando que permite comprobar su ocupación:

- a) `lsblk -f`
- b) `df -i`
- c) `du -sh`
- d) `free -h`

**6.** ¿Qué cmdlet enumera los paquetes de aplicaciones Appx o MSIX instalados para perfiles de usuario?

- a) `Get-Package`
- b) `Get-AppxPackage`
- c) `Get-AppxProvisionedPackage`
- d) `Get-WindowsFeature`

**7.** Las aplicaciones de Windows consultan una vista combinada de asociaciones de archivos y registros de clases COM. Esa vista figura en la rama:

- a) `HKEY_USERS`
- b) `HKEY_CURRENT_CONFIG`
- c) `HKEY_CLASSES_ROOT`
- d) `HKEY_LOCAL_MACHINE`

**8.** Un técnico quiere observar en Windows la evolución de los contadores de rendimiento. ¿Cuál de los siguientes complementos debe abrir?

- a) `taskschd.msc`
- b) `devmgmt.msc`
- c) `perfmon.msc`
- d) `regedit.exe`

**9.** ¿Qué núcleo utiliza iOS?

- a) FreeRTOS
- b) Linux
- c) XNU
- d) NT

**10.** Se ha diagnosticado corrupción en el almacén de componentes de la instalación de Windows en ejecución. Indique las opciones de DISM destinadas a repararlo:

- a) `/Online /Cleanup-Image /ScanHealth`
- b) `/Online /Cleanup-Image /CheckHealth`
- c) `/Online /Cleanup-Image /RestoreHealth`
- d) `/Online /Get-Drivers`

**11.** Para rotar y comprimir archivos de registro tradicionales, y aplicar una política de conservación, se utiliza:

- a) `crontab`
- b) `rsync`
- c) `logrotate`
- d) `modprobe`

**12.** ¿Qué formato de publicación Android permite generar APK adaptados a distintas configuraciones de dispositivo?

- a) AAB
- b) APK
- c) MSIX
- d) IPA

**13.** ¿Qué componente de Salt permite distribuir datos de configuración específicos a los minions autorizados?

- a) Pillar.
- b) Inventory de Ansible.
- c) Registry.
- d) Grains.

**14.** ¿Qué comando habitual cambia el directorio raíz visible de un proceso y ejecuta un programa dentro de él?

- a) `umask`
- b) `mount`
- c) `chmod`
- d) `chroot`

**15.** Un servicio está detenido. Para saber si está habilitado para iniciarse según su configuración, sin confundirlo con su estado actual, debe consultarse con:

- a) `systemctl cat`
- b) `systemctl is-enabled`
- c) `systemctl is-failed`
- d) `systemctl is-active`

**16.** Se va a comprobar la disponibilidad de nuevas versiones en los repositorios APT. Elija la orden que actualiza los índices locales sin instalar las actualizaciones:

- a) `apt upgrade`
- b) `apt update`
- c) `apt install`
- d) `apt full-upgrade`

**17.** ¿Qué comando permite editar y validar la sintaxis de la configuración principal de sudo?

- a) `chage`
- b) `visudo`
- c) `usermod`
- d) `vipw`

**18.** El administrador no quiere aprobar las actualizaciones de cada equipo por separado. De las soluciones tradicionales propuestas, identifique la que centraliza su aprobación y distribución en servidores de la organización:

- a) AD CS
- b) Windows PE
- c) WDS
- d) WSUS

**19.** ¿Qué modo de restauración de bajo nivel de dispositivos Apple se denomina Device Firmware Update?

- a) OTA
- b) ADE
- c) FRP
- d) DFU

**20.** ¿Qué utilidad convierte formatos de paquetes, por ejemplo RPM a DEB, sin garantizar compatibilidad funcional?

- a) `alien`
- b) `aptitude`
- c) `rpm`
- d) `synaptic`

**21.** Un sistema de archivos ext4 debe aprovechar el espacio ya ampliado de su dispositivo subyacente. ¿Cuál de estas herramientas permite redimensionarlo?

- a) `resize2fs`
- b) `mkfs.ext4`
- c) `e2fsck`
- d) `xfs_growfs`

**22.** Un equipo RHEL utiliza etiquetas y políticas para aplicar control obligatorio de acceso. La tecnología que proporciona ese control es:

- a) AppArmor
- b) SELinux
- c) LVM
- d) PAM

**23.** ¿Qué sistema de archivos utiliza iOS desde la migración a Apple File System?

- a) APFS
- b) HFS+
- c) ext4
- d) NTFS

**24.** Durante un pico de entrada y salida de disco se necesita saber qué procesos o hilos lo producen. Indique la utilidad más adecuada:

- a) `who`
- b) `iotop`
- c) `uptime`
- d) `free`

**25.** La ampliación corresponde a un sistema de archivos XFS que permanece montado. ¿Cuál de los comandos propuestos está destinado a esa operación?

- a) `resize2fs`
- b) `mkfs.xfs`
- c) `xfs_repair`
- d) `xfs_growfs`

**26.** ¿Qué componente de ADB se ejecuta en el dispositivo Android para atender las comunicaciones de depuración?

- a) `gradle`
- b) `adbd`
- c) `fastboot`
- d) `logcat`

**27.** ¿Qué directorio contiene habitualmente la configuración general del sistema en Linux?

- a) `/usr`
- b) `/var`
- c) `/run`
- d) `/etc`

**28.** ¿Qué siglas identifican los identificadores de seguridad de cuentas y grupos de Windows?

- a) GUID
- b) GID
- c) UID
- d) SID

**29.** ¿Qué comando ADB obtiene los registros disponibles del sistema Android?

- a) `adb logcat`
- b) `adb install`
- c) `adb devices`
- d) `adb shell pm list packages`

**30.** Entre varias ramas de una aplicación interesa escoger la mantenida durante un periodo prolongado por el proveedor. En la documentación del producto se identifica como:

- a) EOL
- b) LTS
- c) OTA
- d) RTM

**31.** ¿Qué orden APT elimina un paquete y sus archivos de configuración gestionados por el paquete?

- a) `apt autoclean`
- b) `apt clean`
- c) `apt purge`
- d) `apt remove`

**32.** ¿Qué paquete Debian recoge estadísticas de uso de paquetes y puede enviarlas de forma voluntaria?

- a) `unattended-upgrades`
- b) `popularity-contest`
- c) debconf
- d) tasksel

**33.** Para consultar con `journalctl` solo los mensajes del arranque actual, sin especificar un arranque distinto, se utiliza:

- a) `journalctl -f`
- b) `journalctl -b`
- c) `journalctl -p`
- d) `journalctl -u`

**34.** Tras modificar la configuración de OpenSSH, se quiere comprobar su validez antes de reiniciar el servicio. Seleccione la prueba que ofrece `sshd`:

- a) `sshd -D`
- b) `sshd -t`
- c) `sshd -d`
- d) `sshd -p`

**35.** ¿Qué comando consulta los estados de selección de paquetes en Debian?

- a) `apt update`
- b) `dpkg -i`
- c) `dpkg --audit`
- d) `dpkg --get-selections`

**36.** En un parque administrado de equipos Windows se quiere automatizar la rotación de contraseñas de las cuentas de administrador local. Indique la tecnología específica para esta tarea:

- a) Windows PE
- b) Windows LAPS
- c) Windows Update
- d) Windows Hello

**37.** ¿Qué modalidad de Apple permite inscribir automáticamente dispositivos de una organización en un servicio MDM?

- a) Automated Device Enrollment.
- b) DFU.
- c) TestFlight.
- d) User Enrollment.

**38.** ¿Qué comando es el cliente de línea de comandos de Windows Package Manager?

- a) `pnputil`
- b) `msiexec`
- c) `winget`
- d) `dism`

**39.** ¿Qué servicio de Apple avisa a los dispositivos gestionados para que contacten con su servidor MDM?

- a) AirDrop
- b) TestFlight
- c) iCloud Drive
- d) APNs

**40.** Tras un problema con un controlador, conviene arrancar Windows con un conjunto reducido de servicios y controladores. Esta modalidad se denomina:

- a) Inicio rápido.
- b) Suspensión híbrida.
- c) Modo seguro.
- d) Modo de auditoría de Sysprep.

**41.** ¿Qué entorno de ejecución sustituyó a Dalvik como runtime predeterminado en Android 5.0?

- a) ART
- b) AOSP
- c) HAL
- d) GMS

**42.** Para conservar un montaje y sus opciones tras reiniciar un sistema Linux, el fichero de configuración tradicional es:

- a) `/etc/passwd`
- b) `/etc/mtab`
- c) `/etc/exports`
- d) `/etc/fstab`

**43.** ¿Qué tecnología de Windows controla la elevación de privilegios administrativos de aplicaciones?

- a) WSUS
- b) EFS
- c) DFS
- d) UAC

**44.** ¿Qué estructura almacena la configuración utilizada por Windows Boot Manager?

- a) GPT
- b) WIM
- c) BCD
- d) SAM

**45.** Tras cambiar la configuración de Windows se desea revertir el estado de archivos y ajustes del sistema, sin usar el mecanismo como copia de documentos personales. La función apropiada es:

- a) BitLocker.
- b) Windows Update for Business.
- c) Restaurar sistema.
- d) Historial de archivos.

**46.** ¿Qué rama del Registro de Windows contiene la configuración específica del usuario actual?

- a) `HKEY_CURRENT_CONFIG`
- b) `HKEY_CURRENT_USER`
- c) `HKEY_LOCAL_MACHINE`
- d) `HKEY_CLASSES_ROOT`

**47.** ¿Qué entorno de Windows se destina específicamente a la recuperación y proporciona herramientas de reparación del inicio?

- a) Windows RE
- b) Windows PE
- c) Windows Admin Center
- d) Windows Terminal

**48.** ¿Qué fichero SSH contiene habitualmente las claves públicas autorizadas para autenticarse como un usuario en el servidor?

- a) `/etc/ssh/ssh_config`
- b) `~/.ssh/config`
- c) `~/.ssh/authorized_keys`
- d) `~/.ssh/known_hosts`

**49.** ¿Qué tecnología ofrece indicadores de salud de dispositivos de almacenamiento?

- a) TRIM
- b) LVM
- c) SMART
- d) GPT

**50.** En una comprobación habitual de Ansible sobre un nodo Linux se necesita confirmar tanto la conectividad como la disponibilidad de Python, sin enviar un eco ICMP. Seleccione el módulo:

- a) `ansible.builtin.ping`
- b) `ansible.builtin.copy`
- c) `ansible.builtin.file`
- d) `ansible.builtin.template`

**51.** ¿Qué extensión identifica los scripts ordinarios de PowerShell?

- a) `.ps1`
- b) `.bat`
- c) `.psm1`
- d) `.psd1`

**52.** ¿Qué estándar describe la organización de directorios en sistemas Unix y Linux?

- a) Filesystem Hierarchy Standard (FHS).
- b) POSIX ACL.
- c) System V ABI.
- d) GUID Partition Table.

**53.** Antes de capturar una instalación de Windows como imagen para otros equipos, debe generalizarse. El paso se lleva a cabo con:

- a) `PnPUtil`
- b) SFC
- c) `BCDEdit`
- d) `Sysprep`

**54.** ¿Qué herramienta utiliza habitualmente un modelo push sin agente permanente y playbooks YAML?

- a) Ansible.
- b) CFEngine.
- c) Chef.
- d) Puppet.

**55.** ¿Qué comando enumera dispositivos de bloques e información sobre sus sistemas de archivos?

- a) lspci
- b) `ps aux`
- c) `lsblk -f`
- d) lsusb

**56.** ¿Qué comando de Windows permite consultar y modificar DACL de archivos y directorios NTFS?

- a) `bcdedit`
- b) `chkdsk`
- c) `diskpart`
- d) `icacls`

**57.** Antes de escribir un filtro en PowerShell, una técnica quiere inspeccionar las propiedades y los métodos de los objetos de la canalización. ¿A qué cmdlet debe enviarlos?

- a) `Get-Help`
- b) `Get-Alias`
- c) `Get-Member`
- d) `Get-Command`

**58.** ¿Qué mecanismo UEFI comprueba la confianza de los componentes del arranque mediante firmas y claves autorizadas?

- a) BitLocker
- b) Secure Boot
- c) UAC
- d) EFS

**59.** ¿Qué herramienta está específicamente destinada a reparar archivos protegidos del sistema de Windows?

- a) SFC
- b) `BCDEdit`
- c) DiskPart
- d) `Sysprep`

**60.** ¿Qué nombre recibe en Salt la información sobre características del nodo, como sistema operativo y arquitectura?

- a) Playbooks.
- b) States.
- c) Pillar.
- d) Grains.

**61.** ¿Qué comando de Debian permite habilitar un sitio virtual de Apache HTTP Server?

- a) `a2enmod`
- b) `a2dissite`
- c) `a2ensite`
- d) `apache2ctl -M`

**62.** Al liberar espacio, un sistema de archivos puede avisar al SSD de qué bloques lógicos ya no necesita. El mecanismo que permite comunicarlo es:

- a) SMART
- b) TRIM
- c) AHCI
- d) RAID

**63.** ¿Qué mecanismo del núcleo Linux permite contabilizar y limitar recursos de grupos de procesos?

- a) inodos
- b) namespaces
- c) ACL POSIX
- d) cgroups

**64.** ¿Qué comando consulta las dependencias de bibliotecas dinámicas de un ejecutable confiable?

- a) `ldd`
- b) `stat`
- c) `lsof`
- d) `lsmod`

**65.** ¿Qué cmdlet permite consultar registros de eventos de Windows mediante la infraestructura moderna de eventos?

- a) `Get-CimSession`
- b) `Get-Process`
- c) `Get-WinEvent`
- d) `Get-ItemProperty`

**66.** El análisis de tendencias de temperatura y degradación permite intervenir antes de que falle un equipo. Señale el tipo de mantenimiento descrito:

- a) Predictivo.
- b) Correctivo.
- c) Adaptativo.
- d) Perfectivo.

**67.** En un directorio compartido, los usuarios tienen permiso de escritura, pero no se quiere que puedan borrar o renombrar libremente las entradas ajenas. El bit especial que aplica esa restricción es:

- a) Setgid.
- b) Execute bit.
- c) Sticky bit.
- d) Setuid.

**68.** ¿Qué servicio en la nube de Microsoft permite aplicar políticas de gestión de dispositivos y actualizaciones?

- a) Microsoft Intune
- b) AD CS
- c) Hyper-V Manager
- d) Windows PE

**69.** ¿Qué utilidad permite crear o reconstruir los archivos de arranque de Windows a partir de una instalación del sistema?

- a) `BCDBoot`
- b) `WinGet`
- c) SFC
- d) Regedit

**70.** ¿Qué comprobador se utiliza específicamente para sistemas ext2, ext3 y ext4?

- a) `xfs_repair`
- b) `fsck.fat`
- c) btrfs check
- d) `e2fsck`

**71.** En un mismo grupo LVM hay que trasladar extensiones ya asignadas de un volumen físico a otro. La orden de administración indicada para ese traslado es:

- a) `vgreduce`
- b) `pvcreate`
- c) `lvrename`
- d) `pvmove`

**72.** ¿Qué ejecutable corresponde a PowerShell 7?

- a) `powershell_ise`
- b) `pwsh`
- c) `cmd`
- d) `wscript`

**73.** ¿Qué herramienta de LVM muestra información detallada de los grupos de volúmenes?

- a) `vgdisplay`
- b) `fdisk`
- c) `lvdisplay`
- d) `pvdisplay`

**74.** Al detener un proceso se desea solicitar una terminación que pueda gestionar, en lugar de forzarla de inmediato. La señal habitual es:

- a) SIGTERM
- b) SIGCONT
- c) SIGSTOP
- d) SIGKILL

**75.** ¿Qué formato de imagen basado en archivos se utiliza habitualmente para distribuir imágenes de Windows?

- a) MSI
- b) WIM
- c) VHDX
- d) APK

**76.** ¿Qué tipo de ACL de Windows define permisos de acceso permitidos o denegados?

- a) GPO
- b) DACL
- c) SID
- d) SACL

**77.** ¿Qué sistema de archivos virtual de Linux proporciona información sobre procesos y parámetros del núcleo?

- a) `/home`
- b) `/media`
- c) `/proc`
- d) `/opt`

**78.** Antes de instalar un sistema operativo se necesita arrancar un entorno reducido de Windows para preparar el equipo. Seleccione el entorno de preinstalación:

- a) Windows Hello
- b) Windows Sandbox
- c) Windows PE
- d) Windows RE

**79.** ¿Qué propiedad describe una operación de configuración que puede repetirse sin producir cambios adicionales innecesarios una vez alcanzado el estado deseado?

- a) Atomicidad.
- b) Mutabilidad.
- c) Idempotencia.
- d) Concurrencia.

**80.** ¿Qué cmdlet establece una sesión remota interactiva de PowerShell?

- a) `Invoke-Command`
- b) `Enter-PSSession`
- c) `Get-PSSession`
- d) `Remove-PSSession`

**81.** ¿Qué comando consulta los eventos del subsistema Linux Audit utilizando una clave asociada a sus reglas?

- a) `augenrules --load`
- b) `ausearch -k`
- c) `journalctl -b`
- d) `auditctl -l`

**82.** ¿Cuál es el orden habitual de procesamiento de GPO en Active Directory, sin considerar excepciones de herencia o aplicación forzada?

- a) Dominio, sitio, local, unidad organizativa.
- b) Sitio, dominio, unidad organizativa, local.
- c) Local, sitio, dominio, unidad organizativa.
- d) Local, unidad organizativa, dominio, sitio.

**83.** ¿Qué comando muestra un resumen de las directivas de grupo resultantes?

- a) `gpupdate /force`
- b) `gpresult /r`
- c) `net localgroup`
- d) `whoami /all`

**84.** Se quiere previsualizar el efecto de un playbook sin aplicar sus cambios, siempre que los módulos lo permitan. La opción de `ansible-playbook` es:

- a) `--list-tasks`
- b) `--syntax-check`
- c) `--list-hosts`
- d) `--check`

**85.** ¿Qué complemento MMC abre el visor de eventos de Windows?

- a) `gpedit.msc`
- b) `eventvwr.msc`
- c) `certmgr.msc`
- d) `taskschd.msc`

**86.** ¿Qué comando permite consultar y configurar las entradas de Boot Configuration Data?

- a) bootsect
- b) msinfo32
- c) `diskpart`
- d) `bcdedit`

**87.** ¿Qué iniciativa de Android permite actualizar módulos concretos del sistema mediante mecanismos independientes de una actualización completa del sistema operativo?

- a) Project Mainline.
- b) Project Treble.
- c) Factory Reset Protection.
- d) Android Verified Boot.

**88.** ¿Qué utilidad permite administrar paquetes de controladores Plug and Play del almacén de controladores de Windows?

- a) `Robocopy`
- b) `BCDBoot`
- c) `WinGet`
- d) `PnPUtil`

**89.** Se busca el archivo protegido de Linux donde se conserva información sobre contraseñas y caducidad de cuentas locales, en lugar del archivo general de cuentas. Indique la ruta:

- a) `/etc/shadow`
- b) `/etc/fstab`
- c) `/etc/passwd`
- d) `/etc/group`

**90.** ¿Qué comando systemd enumera las unidades cuyo estado es fallido?

- a) `systemctl is-enabled`
- b) `systemctl --failed`
- c) `systemctl list-timers`
- d) `systemctl daemon-reload`

**91.** ¿Qué comando consulta las cuentas de usuario mediante las fuentes de nombres configuradas en NSS?

- a) groups
- b) `ls /home`
- c) getent passwd
- d) `cat /etc/shadow`

**92.** ¿Qué cmdlet permite consultar una cuenta de usuario de Active Directory DS mediante el módulo ActiveDirectory?

- a) `Get-Service`
- b) `Get-ADGroup`
- c) `Get-LocalUser`
- d) `Get-ADUser`

**93.** Se ha editado a mano el fichero de una unidad de systemd. Para que el gestor vuelva a leer las definiciones, la orden apropiada es:

- a) `systemctl enable`
- b) `systemctl isolate`
- c) `systemctl restart`
- d) `systemctl daemon-reload`

**94.** ¿Qué gestor de paquetes de alto nivel utiliza habitualmente RHEL 9?

- a) DNF
- b) APT
- c) Zypper
- d) Pacman

**95.** ¿Qué herramienta permite cargar módulos del núcleo considerando sus dependencias?

- a) `lsmod`
- b) `stat`
- c) `lsof`
- d) `modprobe`

**96.** ¿Qué cmdlet permite filtrar objetos de la canalización mediante una condición?

- a) `Select-String`
- b) `Export-Csv`
- c) `Format-Table`
- d) `Where-Object`

**97.** Durante el arranque de Linux todavía no está montada la raíz definitiva. El entorno temporal que permite localizarla y montarla se denomina:

- a) `initramfs`
- b) GRUB
- c) systemd journal
- d) cron

**98.** ¿Qué opción de CHKDSK solicita corregir errores lógicos de un volumen?

- a) `/scan`
- b) `/v`
- c) `/f`
- d) `/l`

**99.** ¿Qué comando permite consultar las listas de control de acceso POSIX ampliadas de un archivo?

- a) `setfacl`
- b) `getfacl`
- c) `chown`
- d) `chmod`

**100.** ¿Qué complemento MMC permite administrar discos y particiones?

- a) `services.msc`
- b) `devmgmt.msc`
- c) `diskmgmt.msc`
- d) `perfmon.msc`

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 26 | B | 51 | A | 76 | B |
| 2 | D | 27 | D | 52 | A | 77 | C |
| 3 | D | 28 | D | 53 | D | 78 | C |
| 4 | A | 29 | A | 54 | A | 79 | C |
| 5 | B | 30 | B | 55 | C | 80 | B |
| 6 | B | 31 | C | 56 | D | 81 | B |
| 7 | C | 32 | B | 57 | C | 82 | C |
| 8 | C | 33 | B | 58 | B | 83 | B |
| 9 | C | 34 | B | 59 | A | 84 | D |
| 10 | C | 35 | D | 60 | D | 85 | B |
| 11 | C | 36 | B | 61 | C | 86 | D |
| 12 | A | 37 | A | 62 | B | 87 | A |
| 13 | A | 38 | C | 63 | D | 88 | D |
| 14 | D | 39 | D | 64 | A | 89 | A |
| 15 | B | 40 | C | 65 | C | 90 | B |
| 16 | B | 41 | A | 66 | A | 91 | C |
| 17 | B | 42 | D | 67 | C | 92 | D |
| 18 | D | 43 | D | 68 | A | 93 | D |
| 19 | D | 44 | C | 69 | A | 94 | A |
| 20 | A | 45 | C | 70 | D | 95 | D |
| 21 | A | 46 | B | 71 | D | 96 | D |
| 22 | B | 47 | A | 72 | B | 97 | A |
| 23 | A | 48 | C | 73 | A | 98 | C |
| 24 | B | 49 | C | 74 | A | 99 | B |
| 25 | D | 50 | A | 75 | B | 100 | C |
