# Tema 1. Administración del sistema operativo y software de base. Actualización, mantenimiento y reparación del sistema operativo.

**Bloque IV. Sistemas y comunicaciones**

## 1. Administración y software de base

<mark>La <u>administración del sistema operativo</u> comprende instalación, configuración, gestión de usuarios, recursos y servicios, seguridad, actualización y recuperación. El mínimo privilegio limita las autorizaciones a las necesarias.</mark>

| Componente | Función |
| --- | --- |
| Firmware | Inicializa y controla el hardware. |
| Cargador | Localiza y carga el sistema operativo. |
| Núcleo | Gestiona recursos y protección. |
| Controladores | Comunican sistema y dispositivos. |
| Shell | Interpreta órdenes. |
| Bibliotecas y runtimes | Servicios reutilizables y entornos de ejecución. |
| Servicios y utilidades | Funciones y herramientas de administración. |

## 2. Administración de Windows

### 2.1. Arranque, instalación y despliegue

Arranque habitual: <mark>UEFI → Windows Boot Manager → cargador de Windows → núcleo y controladores → servicios e inicio de sesión</mark>. Para arrancar Windows en modo UEFI (Unified Extensible Firmware Interface), el <mark>disco del sistema debe usar GPT</mark> (GUID Partition Table). <mark>BIOS y MBR</mark> (Master Boot Record) son tecnologías anteriores.

| Tecnología | Función |
| --- | --- |
| <mark>BCD (Boot Configuration Data)</mark> | <mark>Configuración del arranque.</mark> |
| <mark>Secure Boot</mark> | <mark>Verifica firmas y confianza de los componentes del arranque.</mark> |
| <mark>TPM (Trusted Platform Module)</mark> | <mark>Protección de claves y mediciones de arranque.</mark> |
| <mark>Windows PE (Preinstallation Environment)</mark> | <mark>Preparación e instalación de equipos.</mark> |
| <mark>Windows RE (Recovery Environment)</mark> | <mark>Recuperación y reparación.</mark> |
| <mark>WIM (Windows Imaging Format)</mark> | <mark>Imagen de Windows basada en archivos.</mark> |
| <mark>Windows ADK (Assessment and Deployment Kit)</mark> | <mark>Herramientas de evaluación y despliegue.</mark> |
| <mark>Sysprep</mark> | <mark>Generaliza una instalación antes de capturarla.</mark> |
| <mark>DISM (Deployment Image Servicing and Management)</mark> | <mark>Mantenimiento de imágenes y almacén de componentes.</mark> |

### 2.2. Herramientas administrativas

MMC (Microsoft Management Console) aloja complementos administrativos.

| Herramienta | Función |
| --- | --- |
| <mark>`compmgmt.msc`</mark> | <mark>Administración de equipos.</mark> |
| <mark>`devmgmt.msc`</mark> | <mark>Administrador de dispositivos.</mark> |
| <mark>`diskmgmt.msc`</mark> | <mark>Discos y particiones.</mark> |
| <mark>`services.msc`</mark> | <mark>Servicios.</mark> |
| <mark>`eventvwr.msc`</mark> | <mark>Visor de eventos.</mark> |
| `taskschd.msc` | Programador de tareas. |
| `perfmon.msc` | Monitor de rendimiento y contadores. |
| `resmon.exe` | Monitor de recursos. |
| `msconfig.exe` | Configuración de arranque. |
| <mark>`regedit.exe`</mark> | <mark>Editor del Registro.</mark> |
| <mark>`gpedit.msc`</mark> | <mark>Directivas locales, según edición.</mark> |
| <mark>`msinfo32.exe`</mark> | <mark>Información de hardware y software.</mark> |
| Administrador de tareas | Procesos, rendimiento e inicio. |
| Windows Admin Center | Administración web. |
| Server Manager | Roles y características de Windows Server. |

### 2.3. Identidad, permisos y Registro

| Concepto | Función |
| --- | --- |
| <mark>AD DS (Active Directory Domain Services)</mark> | <mark>Identidad y recursos de dominio.</mark> |
| <mark>Microsoft Entra ID</mark> | <mark>Identidades en la nube.</mark> |
| <mark>SID (Security Identifier)</mark> | <mark>Identificador de cuentas y grupos.</mark> |
| <mark>UAC (User Account Control)</mark> | <mark>Control de elevación de privilegios.</mark> |
| <mark>GPO (Group Policy Object)</mark> | <mark>Directivas de usuario y equipo.</mark> |
| <mark>Windows LAPS (Local Administrator Password Solution)</mark> | <mark>Gestión y rotación de contraseñas de administrador local.</mark> |
| <mark>DACL (Discretionary Access Control List)</mark> | <mark>Permite o deniega acceso.</mark> |
| <mark>SACL (System Access Control List)</mark> | <mark>Entre otros usos, auditoría de acceso.</mark> |

Para diagnosticar una diferencia entre la configuración prevista y la efectiva, se consultan las directivas aplicadas al equipo con las herramientas del apartado 2.4. El [procesamiento de directivas del dominio](tema-04.md#322-grupos-y-políticas) determina cómo se resuelven los conflictos.

NTFS admite listas de control de acceso (ACL), cuotas, compresión y EFS (Encrypting File System), cifrado de archivos. FAT32 y exFAT no tienen ACL de NTFS. BitLocker cifra volúmenes. Microsoft Defender Antivirus protege frente a malware y Firewall de Windows filtra tráfico. <mark>Por SMB se aplican los permisos del recurso compartido y de NTFS.</mark>

El <u>Registro</u> almacena la configuración en claves y valores.

| Rama | Contenido |
| --- | --- |
| <mark>`HKEY_LOCAL_MACHINE` (HKLM)</mark> | <mark>Configuración del equipo.</mark> |
| <mark>`HKEY_CURRENT_USER` (HKCU)</mark> | <mark>Usuario actual.</mark> |
| <mark>`HKEY_USERS` (HKU)</mark> | <mark>Perfiles cargados.</mark> |
| <mark>`HKEY_CLASSES_ROOT` (HKCR)</mark> | <mark>Asociaciones de archivos y clases COM.</mark> |
| <mark>`HKEY_CURRENT_CONFIG` (HKCC)</mark> | <mark>Perfil de hardware actual.</mark> |

| Ruta | Contenido |
| --- | --- |
| `C:\Windows\System32` | Componentes y utilidades del sistema. |
| `C:\Program Files` | Aplicaciones. |
| `C:\ProgramData` | Datos compartidos de aplicaciones. |
| `C:\Users` | Perfiles. |
| `%TEMP%` | Directorio temporal. |

### 2.4. CMD y PowerShell

<mark>CMD interpreta órdenes y scripts `.bat`. PowerShell trabaja con objetos, cmdlets verbo-sustantivo y canalizaciones; utiliza scripts `.ps1` y variables con `$`.</mark>

- <mark>Windows PowerShell 5.1: .NET Framework, Windows, `powershell.exe`, PowerShell ISE.</mark>
- <mark>PowerShell 7: .NET, multiplataforma, `pwsh`.</mark>

| CMD | Función |
| --- | --- |
| <mark>`dir`, `cd`, `copy`, `type`</mark> | <mark>Listar, cambiar de directorio, copiar y mostrar texto.</mark> |
| <mark>`whoami /all`</mark> | <mark>Identidad, grupos y privilegios.</mark> |
| <mark>`net user`, `net localgroup`</mark> | <mark>Usuarios y grupos locales.</mark> |
| <mark>`gpresult /r`</mark> | <mark>Resumen de directivas aplicadas.</mark> |
| <mark>`gpupdate /force`</mark> | <mark>Reaplica todas las directivas.</mark> |
| <mark>`icacls`</mark> | <mark>Consulta y modificación de DACL NTFS.</mark> |
| <mark>`ipconfig /all`</mark> | <mark>Configuración de red.</mark> |
| <mark>`tasklist`, `taskkill`</mark> | <mark>Listar y finalizar procesos.</mark> |

| PowerShell | Función |
| --- | --- |
| <mark>`Get-Command`, `Get-Help`</mark> | <mark>Descubrir comandos y consultar ayuda.</mark> |
| <mark>`Get-Member`</mark> | <mark>Propiedades y métodos de objetos.</mark> |
| <mark>`Where-Object`</mark> | <mark>Filtrar objetos.</mark> |
| <mark>`Select-Object`, `Sort-Object`</mark> | <mark>Seleccionar y ordenar.</mark> |
| <mark>`ForEach-Object`</mark> | <mark>Procesar cada objeto.</mark> |
| `Format-Table`, `Format-List`, `Export-Csv` | Presentación tabular, en lista y exportación. |
| `Get-Module`, `Import-Module`, `Get-Alias` | Consultar módulos, importarlos y consultar alias. |
| <mark>`Get-ChildItem`, `Set-Location`</mark> | <mark>Listar y cambiar de directorio.</mark> |
| <mark>`Copy-Item`, `Get-Content`</mark> | <mark>Copiar y leer contenido.</mark> |
| <mark>`Get-Acl`</mark> | <mark>Consultar ACL.</mark> |
| `Get-Process`, `Get-Service` | Consultar procesos y servicios. |
| `Start-Service`, `Stop-Service`, `Restart-Service` | Cambiar estado del servicio. |
| `Get-CimInstance Win32_OperatingSystem` | Consultar información del sistema operativo. |
| `Get-NetIPConfiguration` | Consultar configuración IP. |
| `Get-WinEvent` | Consultar eventos. |
| `Get-ScheduledTask` | Consultar tareas programadas. |
| `Get-AppxPackage` | Consultar paquetes Appx/MSIX instalados para perfiles; `-AllUsers` incluye todos los usuarios con permisos. |
| `Enter-PSSession` | Sesión remota interactiva. |
| `Invoke-Command` | Ejecutar órdenes remotas. |

PowerShell Remoting utiliza WinRM (WS-Management) o SSH según configuración. Service Control Manager gestiona servicios; el tipo de inicio (automático, manual, deshabilitado) no equivale al estado (en ejecución, detenido).

### 2.5. Software y controladores

| Elemento | Función |
| --- | --- |
| <mark>MSI</mark> | <mark>Paquete Windows Installer (`msiexec`).</mark> |
| <mark>MSIX</mark> | <mark>Empaquetado de aplicaciones.</mark> |
| <mark>EXE</mark> | <mark>Ejecutable, puede ser instalador.</mark> |
| <mark>`winget`</mark> | <mark>Cliente de Windows Package Manager.</mark> |
| <mark>`pnputil`</mark> | <mark>Gestiona paquetes de controladores Plug and Play.</mark> |

## 3. Administración de Linux

### 3.1. Arranque y directorios

Arranque típico: <mark>firmware → GRUB u otro cargador → núcleo e initramfs → sistema raíz → systemd (PID 1) → servicios y sesión</mark>. <mark>Initramfs permite localizar y montar el sistema raíz</mark>; <mark>systemd, SysV init y OpenRC son sistemas de inicio</mark>.

El Filesystem Hierarchy Standard (FHS) describe la organización de directorios.

| Ruta | Función |
| --- | --- |
| <mark>`/`</mark> | <mark>Raíz.</mark> |
| <mark>`/etc`</mark> | <mark>Configuración.</mark> |
| <mark>`/home`, `/root`</mark> | <mark>Directorios personales de usuarios y root.</mark> |
| <mark>`/usr`, `/bin`, `/sbin`</mark> | <mark>Programas, bibliotecas y utilidades.</mark> |
| <mark>`/var`</mark> | <mark>Datos variables, registros y colas.</mark> |
| <mark>`/tmp`, `/run`</mark> | <mark>Temporales y datos volátiles de ejecución.</mark> |
| <mark>`/boot`</mark> | <mark>Arranque.</mark> |
| <mark>`/dev`</mark> | <mark>Dispositivos.</mark> |
| <mark>`/proc`</mark> | <mark>Consulta del estado de procesos y parámetros del núcleo mediante [procfs](../bloque-02-tecnologia-basica/tema-04.md#554-sistemas-virtuales-remotos-y-especiales).</mark> |
| <mark>`/sys`</mark> | <mark>Dispositivos y subsistemas del núcleo.</mark> |
| `/opt` | Software adicional. |
| <mark>`/mnt`, `/media`</mark> | <mark>Puntos de montaje.</mark> |
| `/etc/os-release`, `/etc/redhat-release` | Identificación de distribución; segundo específico de la familia Red Hat. |

### 3.2. Usuarios y permisos

<mark>UID (User Identifier) y GID (Group Identifier) identifican usuarios y grupos. Root tiene UID 0. `sudo` ejecuta operaciones autorizadas con otra identidad.</mark>

| Archivo | Contenido |
| --- | --- |
| <mark>`/etc/passwd`</mark> | <mark>Cuentas locales.</mark> |
| <mark>`/etc/shadow`</mark> | <mark>Contraseñas protegidas y caducidad.</mark> |
| <mark>`/etc/group`</mark> | <mark>Grupos locales.</mark> |
| <mark>`/etc/sudoers`</mark> | <mark>Política de sudo; `visudo` edita y valida su sintaxis.</mark> |

Permisos del propietario, grupo y otros: lectura (r = 4), escritura (w = 2), ejecución (x = 1). Ejemplos: `755` = rwx/r-x/r-x; `644` = rw-/r--/r--; `600` = rw-/---/---. En directorios, x permite atravesar la ruta.

| Concepto | Función |
| --- | --- |
| <mark>Setuid / setgid</mark> | <mark>Modifican identidad efectiva en ejecutables; setgid en directorios favorece herencia de grupo.</mark> |
| <mark>Sticky bit</mark> | <mark>Restringe borrado o renombrado de entradas en directorios compartidos.</mark> |
| <mark>Umask</mark> | <mark>Elimina bits de los permisos solicitados.</mark> |
| <mark>ACL</mark> | <mark>Permisos adicionales.</mark> |
| <mark>SELinux</mark> | <mark>Control obligatorio mediante etiquetas y políticas; habitual en RHEL.</mark> |
| <mark>AppArmor</mark> | <mark>Control obligatorio mediante perfiles.</mark> |
| <mark>PAM (Pluggable Authentication Modules)</mark> | <mark>Módulos de autenticación y otros controles de sesión.</mark> |

| Comando | Función |
| --- | --- |
| <mark>`id`, `groups`</mark> | <mark>Identidad y grupos.</mark> |
| <mark>`getent passwd`</mark> | <mark>Consulta de cuentas según fuentes NSS.</mark> |
| <mark>`useradd`, `usermod`, `userdel`</mark> | <mark>Crear, modificar, eliminar usuarios.</mark> |
| <mark>`passwd`, `chage`</mark> | <mark>Contraseña y caducidad.</mark> |
| <mark>`ls -l`, `chmod`, `chown`, `chgrp`</mark> | <mark>Consultar permisos; modificar permisos, propietario y grupo.</mark> |
| <mark>`getfacl`, `setfacl`</mark> | <mark>Consultar y modificar ACL.</mark> |

### 3.3. Procesos, servicios y registros

| Comando | Función |
| --- | --- |
| <mark>`ps aux`, `top`</mark> | <mark>Procesos y supervisión.</mark> |
| <mark>`free -h`, `uptime`</mark> | <mark>Memoria; tiempo de actividad y carga.</mark> |
| <mark>`iotop`</mark> | <mark>E/S por procesos o hilos.</mark> |
| <mark>`kill`, `nice`, `renice`</mark> | <mark>Señales y prioridad de planificación.</mark> |
| <mark>`dmesg`</mark> | <mark>Mensajes del núcleo.</mark> |
| <mark>`lsmod`, `modprobe`</mark> | <mark>Listar módulos; cargar considerando dependencias.</mark> |
| <mark>`uname -r`</mark> | <mark>Versión del núcleo en ejecución.</mark> |
| <mark>`lsof`, `ldd`</mark> | <mark>Archivos abiertos; dependencias dinámicas de ejecutables confiables.</mark> |
| `stat` | Metadatos de archivos. |
| `watch -d` | Ejecutar periódicamente y destacar cambios. |
| `which`, `command -v` | Localizar comandos; el segundo también identifica funciones y órdenes internas. |
| `who -r`, `runlevel` | Nivel de ejecución en sistemas compatibles con SysV. |
| `ulimit` | Límites del shell. |

<mark>SIGTERM solicita terminación ordenada; SIGKILL fuerza terminación. Un zombi ha terminado y su padre no ha recogido su estado. Cgroups contabiliza y limita recursos de grupos de procesos.</mark>

| Systemd | Función |
| --- | --- |
| <mark>`systemctl status`</mark> | <mark>Consultar estado.</mark> |
| <mark>`systemctl start`, `stop`, `restart`</mark> | <mark>Iniciar, detener y reiniciar.</mark> |
| <mark>`systemctl enable`, `disable`</mark> | <mark>Habilitar y deshabilitar inicio futuro.</mark> |
| <mark>`systemctl enable --now`</mark> | <mark>Habilita e inicia la unidad</mark> |
| <mark>`systemctl is-active`</mark> | <mark>Consultar actividad.</mark> |
| <mark>`systemctl is-enabled`</mark> | <mark>Consultar habilitación.</mark> |
| <mark>`systemctl --failed`</mark> | <mark>Unidades fallidas.</mark> |
| `systemctl daemon-reload` | Releer definiciones de unidades, no reiniciar servicios. |
| `journalctl -b` | Registros del arranque actual. |
| `journalctl -u` | Registros de una unidad. |

Cron y systemd timers programan tareas; `logrotate` rota, comprime y conserva registros. Linux Audit registra eventos según reglas: `auditd` los almacena habitualmente en `/var/log/audit/audit.log`; `/etc/audit/rules.d/` contiene reglas persistentes; `augenrules --load` las carga y `ausearch -k` busca por clave. `/var/log/auth.log` puede registrar autenticaciones en Debian.

### 3.4. Discos y sistemas de archivos

| Elemento | Función |
| --- | --- |
| <mark>`lsblk -f`</mark> | <mark>Dispositivos de bloques y sistemas de archivos.</mark> |
| <mark>`df -h`, `df -i`</mark> | <mark>Espacio e inodos de sistemas montados.</mark> |
| <mark>`du -sh`</mark> | <mark>Espacio ocupado por un directorio.</mark> |
| <mark>`fdisk -l`</mark> | <mark>Tablas de particiones.</mark> |
| <mark>`findmnt`, `mount`, `umount`</mark> | <mark>Consultar, montar y desmontar.</mark> |
| <mark>`blkid`</mark> | <mark>Tipo e identificadores de sistemas de archivos.</mark> |
| <mark>`/etc/fstab`</mark> | <mark>Montajes persistentes.</mark> |
| `/etc/mtab` | Información de montajes activos. |
| `dd` | Copia por bloques; `bs`: tamaño; `count`: número de bloques. |

<mark>LVM (Logical Volume Manager) separa el almacenamiento físico de los volúmenes utilizados por el sistema operativo.</mark> Los volúmenes físicos (PV, Physical Volume) aportan espacio a un grupo de volúmenes (VG, Volume Group). De este espacio se crean volúmenes lógicos (LV, Logical Volume), sobre los que se pueden crear sistemas de archivos. Esta organización facilita ampliar o reorganizar el almacenamiento.

| Comando | Función |
| --- | --- |
| <mark>`pvcreate`, `pvdisplay`</mark> | <mark>Crear y consultar PV.</mark> |
| <mark>`vgcreate`, `vgdisplay`</mark> | <mark>Crear y consultar VG.</mark> |
| <mark>`pvs`, `vgs`, `lvs`</mark> | <mark>Listados de PV, VG y LV.</mark> |
| <mark>`lvdisplay -m`</mark> | <mark>Mapeo de extensiones de un LV.</mark> |
| <mark>`lvcreate`, `lvdisplay`</mark> | <mark>Crear y consultar LV.</mark> |
| `pvmove` | Mover extensiones físicas (PE) entre PV del mismo VG. |
| `vgextend`, `vgreduce` | Añadir o retirar PV de un VG. |
| <mark>`lvextend`</mark> | <mark>Ampliar LV; `-r` también ajusta el sistema de archivos compatible.</mark> |
| <mark>`resize2fs`</mark> | <mark>Cambiar el tamaño de ext2/ext3/ext4. Para reducirlo hay que desmontar el sistema de archivos.</mark> |
| <mark>`xfs_growfs`</mark> | <mark>Ampliar XFS montado.</mark> |

Ampliar LV y sistema de archivos son operaciones distintas. `mkfs` crea un sistema de archivos; no lo amplía. RAID, LVM y sistemas de archivos son capas diferentes.

### 3.5. Paquetes y repositorios

| Familia | Formato | Gestor |
| --- | --- | --- |
| <mark>Debian, Ubuntu</mark> | <mark>DEB</mark> | <mark>APT / dpkg</mark> |
| <mark>Fedora, RHEL 9</mark> | <mark>RPM</mark> | <mark>DNF / rpm</mark> |
| <mark>openSUSE</mark> | <mark>RPM</mark> | <mark>Zypper</mark> |
| <mark>Arch Linux</mark> | <mark>Tar comprimido</mark> | <mark>Pacman</mark> |

<mark>APT y DNF resuelven dependencias; dpkg y rpm gestionan paquetes individuales. YUM es el gestor histórico de Red Hat. Aptitude y Synaptic son interfaces de APT.</mark>

| Comando | Función |
| --- | --- |
| <mark>`apt update`</mark> | <mark>Actualiza índices, no instala actualizaciones.</mark> |
| <mark>`apt upgrade`, `dnf upgrade`</mark> | <mark>Actualiza paquetes.</mark> |
| <mark>`apt full-upgrade`</mark> | <mark>Actualiza pudiendo eliminar paquetes.</mark> |
| <mark>`apt list --upgradable`</mark> | <mark>Lista actualizaciones disponibles.</mark> |
| <mark>`apt install`, `dnf install`</mark> | <mark>Instala.</mark> |
| <mark>`apt remove`</mark> | <mark>Elimina paquete; normalmente conserva configuración.</mark> |
| <mark>`apt purge`</mark> | <mark>Elimina paquete y su configuración gestionada.</mark> |
| <mark>`apt search`, `apt show`</mark> | <mark>Busca y muestra información.</mark> |
| `dnf search`, `dnf info` | Busca y muestra información en DNF. |
| `dnf remove` | Elimina paquetes. |
| `apt-cache search`, `apt-cache show` | Búsqueda y metadatos de paquetes APT. |
| `dpkg-query -W` | Consulta paquetes registrados. |
| `dpkg --get-selections` | Estados de selección de paquetes. |
| `dpkg -i` | Instala paquete DEB local. |
| `dpkg --audit` | Comprueba inconsistencias. |
| `rpm -q` | Consulta paquete instalado. |
| `alien` | Convierte formatos; no garantiza compatibilidad. |

Repositorios APT: `/etc/apt/sources.list` y `/etc/apt/sources.list.d/`; índices en `/var/lib/apt/lists/` y caché en `/var/cache/apt/archives/`; repositorios RPM: `/etc/yum.repos.d/`. <mark>Popularity-contest (paquete `popularity-contest`) recoge estadísticas de uso de paquetes Debian; el envío es voluntario.</mark> Snap, Flatpak y AppImage son formatos o mecanismos de distribución de aplicaciones.

### 3.6. Red y servicios

<mark>SSH (Secure Shell), normalmente TCP 22, permite administración cifrada. La clave de host identifica al servidor; la cuenta se autentica por separado.</mark>

| Archivo | Función |
| --- | --- |
| <mark>`/etc/ssh/sshd_config`</mark> | <mark>Configuración del servidor SSH.</mark> |
| <mark>`/etc/ssh/ssh_config`</mark> | <mark>Configuración global del cliente.</mark> |
| <mark>`~/.ssh/config`</mark> | <mark>Configuración del cliente por usuario.</mark> |
| <mark>`~/.ssh/authorized_keys`</mark> | <mark>Claves públicas autorizadas para la cuenta.</mark> |
| <mark>`~/.ssh/known_hosts`</mark> | <mark>Identidades de servidores conocidos.</mark> |

| Comando | Función |
| --- | --- |
| <mark>`ssh`, `scp`, `sftp`</mark> | <mark>Acceso remoto y transferencia segura.</mark> |
| <mark>`ssh-keygen`, `ssh-copy-id`</mark> | <mark>Generar claves e instalar clave pública autorizada.</mark> |
| <mark>`ssh-agent`, `ssh-add`</mark> | <mark>Gestionar claves mediante agente.</mark> |
| <mark>`ssh-keyscan`</mark> | <mark>Recoge claves públicas de host; no verifica autenticidad.</mark> |
| <mark>`sshd -t`</mark> | <mark>Valida configuración del servidor.</mark> |
| <mark>`ip addr`, `ip route`, `ss -tuln`</mark> | <mark>Direcciones, rutas y sockets en escucha.</mark> |
| <mark>`nmcli`</mark> | <mark>Administración de NetworkManager.</mark> |
| `a2ensite`, `a2dissite` | Habilitar y deshabilitar sitios Apache (Debian). |
| `a2enmod`, `a2dismod` | Habilitar y deshabilitar módulos Apache. |
| `apache2ctl -t`, `apache2ctl -M` | Validar configuración y listar módulos. |
| `systemctl reload apache2` | Recargar configuración válida. |
| `getent hosts` | Resolver nombres mediante fuentes configuradas. |

Apache: `/etc/apache2/apache2.conf` (Debian) o `/etc/httpd/conf/httpd.conf` (RHEL); `VirtualHost` permite varios sitios. `/etc/resolv.conf` configura el resolvedor DNS. NetworkManager, Netplan y systemd-networkd gestionan red según distribución. `/etc/ntp.conf` corresponde al NTP clásico; `chronyc tracking` consulta seguimiento y `chronyc sources` fuentes de chrony. `ntpdc -c loopinfo` consultaba variables del bucle de control del servicio ntpd clásico.

## 4. Administración de sistemas móviles

### 4.1. iOS

| Concepto | Función |
| --- | --- |
| <mark>XNU</mark> | <mark>Núcleo de iOS.</mark> |
| <mark>[APFS (Apple File System)](../bloque-02-tecnologia-basica/tema-04.md#73-ios-y-ipados)</mark> | <mark>Sistema de archivos de iOS.</mark> |
| <mark>Secure Enclave</mark> | <mark>Protección de material criptográfico.</mark> |
| <mark>App Store / TestFlight</mark> | <mark>Distribución ordinaria / pruebas beta.</mark> |
| <mark>MDM (Mobile Device Management)</mark> | <mark>Gestión de dispositivos, perfiles y aplicaciones.</mark> |
| <mark>Apple Business Manager</mark> | <mark>Asignación de dispositivos y aplicaciones.</mark> |
| APNs (Apple Push Notification service) | Avisa al dispositivo para contactar con MDM. |
| User Enrollment | Inscripción orientada a dispositivos personales. |
| Device Enrollment | Inscripción del dispositivo. |
| Automated Device Enrollment | Inscripción automática de dispositivos corporativos. |
| DFU (Device Firmware Update) | Modo de restauración de bajo nivel. |

<mark>Finder (macOS), Apple Devices (Windows) e iTunes en entornos antiguos permiten actualizar, respaldar y restaurar</mark>. El <mark>modo de recuperación permite intentar actualizar conservando datos o restaurar, con posible borrado</mark>. El acceso a root no es ordinario.

### 4.2. Android

| Concepto | Función |
| --- | --- |
| <mark>AOSP (Android Open Source Project)</mark> | <mark>Base abierta sobre núcleo Linux.</mark> |
| <mark>GMS (Google Mobile Services)</mark> | <mark>Servicios de Google en dispositivos compatibles.</mark> |
| <mark>HAL (Hardware Abstraction Layer)</mark> | <mark>Abstracción del hardware.</mark> |
| <mark>APK (Android Package)</mark> | <mark>Paquete instalable.</mark> |
| <mark>AAB (Android App Bundle)</mark> | <mark>Formato de publicación que genera APK adaptados.</mark> |
| <mark>SELinux / sandbox</mark> | <mark>Control obligatorio y aislamiento.</mark> |
| <mark>Scoped storage</mark> | <mark>Restringe el almacenamiento compartido.</mark> |
| <mark>Android Verified Boot</mark> | <mark>Verifica integridad del arranque.</mark> |
| Project Treble | Separa framework y componentes del fabricante. |
| Project Mainline | Actualiza módulos sin actualizar todo el sistema. |
| FRP (Factory Reset Protection) | Puede exigir cuenta anterior tras restablecer. |

<mark>ADB (Android Debug Bridge): cliente, servidor y daemon `adbd` en el dispositivo. Fastboot comunica con modos de arranque compatibles.</mark>

| Comando | Función |
| --- | --- |
| <mark>`adb devices`</mark> | <mark>Lista dispositivos y autorización.</mark> |
| <mark>`adb shell`</mark> | <mark>Shell remota.</mark> |
| `adb shell getprop ro.build.version.release` | Consulta versión declarada de Android. |
| <mark>`adb logcat`</mark> | <mark>Registros.</mark> |
| `adb bugreport` | Informe de diagnóstico. |
| `adb shell pm list packages` | Lista paquetes accesibles. |
| <mark>`adb install`</mark> | <mark>Instala APK autorizado.</mark> |

<mark>Android Enterprise utiliza EMM (Enterprise Mobility Management): perfil de trabajo, dispositivo totalmente gestionado o dedicado. Managed Google Play distribuye aplicaciones gestionadas; Zero-touch enrollment automatiza inscripción. Google Play Protect analiza aplicaciones cuando está disponible.</mark>

## 5. Actualización, mantenimiento y automatización

### 5.1. Actualizaciones y mantenimiento

| Concepto | Función |
| --- | --- |
| <mark>Parche</mark> | <mark>Corrige un defecto o vulnerabilidad.</mark> |
| <mark>Actualización de calidad</mark> | <mark>Seguridad, estabilidad y fiabilidad.</mark> |
| <mark>Actualización de características</mark> | <mark>Nuevas funciones.</mark> |
| <mark>Upgrade</mark> | <mark>Migración a versión superior.</mark> |
| <mark>Rollback</mark> | <mark>Reversión a estado anterior.</mark> |
| <mark>LTS (Long-Term Support)</mark> | <mark>Soporte prolongado.</mark> |
| <mark>EOL (End of Life)</mark> | <mark>Fin de vida.</mark> |
| <mark>OTA (Over-the-Air)</mark> | <mark>Actualización inalámbrica.</mark> |

El <mark>inventario indica qué equipos y versiones están afectados</mark>. Antes de desplegar una actualización se <mark>comprueba su compatibilidad y se prepara la copia o reversión</mark> que corresponda. Se <mark>prueba en un grupo piloto</mark>, se extiende el despliegue y se <mark>verifica que tanto la actualización como los servicios funcionan</mark>. Que el instalador termine no demuestra que las aplicaciones sigan operativas.

| Tecnología | Función |
| --- | --- |
| Windows Update | Actualizaciones acumulativas y de características. |
| WSUS (Windows Server Update Services) | Aprobación y distribución centralizada; tecnología tradicional en desuso para nuevo desarrollo. |
| Microsoft Intune | Gestión de dispositivos y actualizaciones en la nube. |
| Windows Update for Business | Políticas de actualización. |
| Configuration Manager | Gestión centralizada de aplicaciones y actualizaciones. |
| APT / DNF | Actualizaciones Linux. |
| Live patching | Determinados parches del núcleo sin reinicio. |
| Actualización A/B | Prepara versión alternativa mientras funciona la anterior. |

| Mantenimiento | Función |
| --- | --- |
| <mark>Preventivo</mark> | <mark>Evitar fallos: parches, limpieza, copias.</mark> |
| <mark>Predictivo</mark> | <mark>Anticipar fallos mediante tendencias e indicadores.</mark> |
| <mark>Correctivo</mark> | <mark>Reparar fallos.</mark> |
| <mark>Adaptativo</mark> | <mark>Ajustar ante cambios del entorno.</mark> |
| <mark>Perfectivo</mark> | <mark>Mejorar rendimiento y operatividad.</mark> |

<mark>SMART aporta indicadores para el mantenimiento predictivo de las unidades</mark>. En Linux, <mark>`fstrim` comunica los bloques libres de un sistema de archivos montado a un dispositivo que admite descarte</mark>. La [gestión interna de las unidades SSD](../bloque-02-tecnologia-basica/tema-02.md#63-unidades-de-estado-sólido-ssd) explica esta operación.

### 5.2. Automatización de sistemas

<mark>IaC (Infrastructure as Code) describe infraestructura mediante archivos versionables. CCA (Continuous Configuration Automation) automatiza configuraciones. DevOps integra desarrollo y operaciones.</mark>

| Concepto | Significado |
| --- | --- |
| <mark>Declarativo / imperativo</mark> | <mark>Estado deseado / secuencia de operaciones.</mark> |
| <mark>Push / pull</mark> | <mark>Controlador inicia / nodo solicita configuración.</mark> |
| <mark>Idempotencia</mark> | <mark>Repetir mantiene el estado deseado sin cambios innecesarios.</mark> |
| <mark>Drift</mark> | <mark>Desviación de la configuración prevista.</mark> |

| Herramienta | Modelo |
| --- | --- |
| <mark>Ansible</mark> | <mark>Push sin agente permanente; inventario, módulos y playbooks YAML.</mark> |
| <mark>Puppet / Chef / CFEngine</mark> | <mark>Agentes y convergencia hacia políticas.</mark> |
| <mark>Salt (SaltStack)</mark> | <mark>Master/minions; también Salt SSH sin agente.</mark> |
| <mark>Terraform</mark> | <mark>Aprovisionamiento declarativo de infraestructura.</mark> |
| <mark>StackStorm</mark> | <mark>Automatización orientada a eventos.</mark> |

<mark>Vagrant crea entornos reproducibles descritos en un `Vagrantfile`</mark>. <mark>`vagrant up` prepara e inicia el entorno a través de un proveedor como VirtualBox</mark>, que aporta la virtualización. <mark>Terraform aprovisiona infraestructura; Ansible puede configurar el sistema invitado</mark>. <mark>Vagrant no es un hipervisor</mark>.

Ansible: SSH para Linux y WinRM o PSRP para Windows. `ansible.builtin.ping` comprueba conectividad y disponibilidad de Python en nodos Linux; no usa ICMP. `ansible-playbook --check` simula cambios compatibles; `--syntax-check` valida sintaxis. Inventario habitual: `/etc/ansible/hosts`. `ansible.cfg` configura opciones y `group_vars/` contiene variables de grupo. Estados habituales: `present`, `absent` y `latest`.

| Ansible | Función |
| --- | --- |
| <mark>`ansible -m ping`</mark> | <mark>Ejecuta el módulo de comprobación en los hosts indicados.</mark> |
| <mark>`ansible -a`</mark> | <mark>Ejecuta una orden puntual mediante el módulo de comandos predeterminado.</mark> |
| <mark>`ansible-playbook`</mark> | <mark>Ejecuta un playbook.</mark> |

Salt: grains describe características del nodo; Pillar distribuye datos de configuración específicos; states describe estado deseado. Puertos tradicionales TCP 4505 y 4506; configuración en `/etc/salt/master` y `/etc/salt/minion`; estados normalmente en `/srv/salt`.

| Salt | Función |
| --- | --- |
| `salt-key -L` | Lista claves de minions. |
| `test.ping` | Comprueba respuesta del minion. |
| `disk.usage` | Consulta uso de discos. |
| `grains.items` | Consulta características del nodo. |
| `state.apply` / `test=True` | Aplica estados / modo de prueba cuando se admite. |
| `salt-call --local` | Ejecuta funciones en modo local con argumentos adecuados. |

## 6. Diagnóstico y reparación

**Flujo de diagnóstico y reparación**

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  flowchart:
    htmlLabels: false
    nodeSpacing: 14
    rankSpacing: 20
    padding: 8
    diagramPadding: 12
    useMaxWidth: true
    curve: linear
---
flowchart TD
    A(["Detectar incidencia"]) --> B["Recoger síntomas y registros"]
    B --> C["Delimitar causa y alcance"]
    C --> D["Proteger datos y evidencias"]
    D --> E["Aplicar reparación autorizada"]
    E --> F{"¿Funcionamiento correcto?"}
    F -->|No| G["Reevaluar o escalar"]
    G --> C
    F -->|Sí| H(["Documentar y cerrar"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F categoria;
    class G,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 6.1. Windows

| Herramienta | Función |
| --- | --- |
| <mark>SFC (`sfc /scannow`)</mark> | <mark>Comprueba y repara archivos protegidos del sistema.</mark> |
| <mark>`DISM /Online /Cleanup-Image /CheckHealth`</mark> | <mark>Consulta si hay corrupción registrada.</mark> |
| <mark>`DISM /Online /Cleanup-Image /ScanHealth`</mark> | <mark>Examina almacén de componentes.</mark> |
| <mark>`DISM /Online /Cleanup-Image /RestoreHealth`</mark> | <mark>Repara almacén de componentes.</mark> |
| <mark>`chkdsk /scan`</mark> | <mark>Comprobación en línea de NTFS compatible.</mark> |
| <mark>`chkdsk /f`</mark> | <mark>Corrige errores lógicos del volumen.</mark> |
| <mark>`chkdsk /r`</mark> | <mark>Localiza sectores defectuosos y recupera información legible.</mark> |
| <mark>`bcdedit`</mark> | <mark>Consulta y modifica BCD.</mark> |
| `bcdboot` (BCDBoot) | Crea o reconstruye archivos de arranque. |
| Modo seguro | Controladores y servicios mínimos. |
| Arranque limpio | Aísla conflictos de software. |
| Restaurar sistema | Revierte archivos y configuración del sistema mediante puntos de restauración, no documentos personales. |
| Restablecer el PC | Reinstala Windows; opción de conservar archivos personales o eliminarlos. |

<mark>Si el almacén de componentes está dañado: DISM antes de SFC. CHKDSK no repara físicamente el disco. Windows RE proporciona herramientas de recuperación.</mark>

### 6.2. Linux y móviles

| Herramienta | Función |
| --- | --- |
| <mark>`fsck`</mark> | <mark>Coordina comprobadores de sistemas de archivos.</mark> |
| <mark>`e2fsck`</mark> | <mark>Comprueba ext2, ext3 y ext4.</mark> |
| <mark>`xfs_repair`</mark> | <mark>Repara XFS.</mark> |
| <mark>Live / `chroot`</mark> | <mark>Arranque independiente / cambio de raíz visible del proceso.</mark> |
| <mark>GRUB / rescue / emergency</mark> | <mark>Opciones de recuperación de arranque.</mark> |
| <mark>`systemctl status` y `journalctl -u`</mark> | <mark>Diagnóstico de servicios.</mark> |

Las <mark>herramientas de reparación pueden exigir desmontar el volumen</mark>. En <mark>iOS, recuperación o DFU; en Android, modo seguro (desactiva aplicaciones de terceros en muchos equipos), recovery o restablecimiento de fábrica</mark>. <mark>Este último elimina datos del usuario</mark>.

### 6.3. Copias y continuidad

<mark>Copia de seguridad: versión independiente recuperable. Instantánea: estado en un instante, puede depender del almacenamiento original. Sincronización: propaga cambios, incluidos borrados.</mark>

RPO (Recovery Point Objective): pérdida máxima admisible de datos expresada en tiempo. RTO (Recovery Time Objective): tiempo objetivo de recuperación.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Microsoft Learn: Windows](https://learn.microsoft.com/windows/).
- [Microsoft Learn: Windows Server](https://learn.microsoft.com/windows-server/).
- [Microsoft Learn: comandos de Windows](https://learn.microsoft.com/windows-server/administration/windows-commands/windows-commands).
- [Microsoft Learn: PowerShell](https://learn.microsoft.com/powershell/).
- [Microsoft Learn: Windows deployment](https://learn.microsoft.com/windows/deployment/).
- [Microsoft Learn: Windows Update](https://learn.microsoft.com/windows/deployment/update/).
- [Microsoft Learn: DISM](https://learn.microsoft.com/windows-hardware/manufacture/desktop/what-is-dism).
- [Microsoft Learn: Intune](https://learn.microsoft.com/intune/).
- [Debian: documentación](https://www.debian.org/doc/).
- [Ubuntu Server: documentación](https://documentation.ubuntu.com/server/).
- [Red Hat: documentación](https://docs.redhat.com/).
- [Linux kernel: documentación](https://docs.kernel.org/).
- [systemd: manuales](https://www.freedesktop.org/software/systemd/man/latest/).
- [Linux Foundation: Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html).
- [Apple: seguridad de las plataformas](https://support.apple.com/guide/security/welcome/web).
- [Apple: implementación de plataformas](https://support.apple.com/guide/deployment/welcome/web).
- [Apple: manual de usuario del iPhone](https://support.apple.com/guide/iphone/welcome/ios).
- [Android Open Source Project: documentación](https://source.android.com/docs).
- [Android Developers: Android Debug Bridge](https://developer.android.com/tools/adb).
- [Android Enterprise: documentación](https://developers.google.com/android/work).
- [Android: ayuda oficial](https://support.google.com/android/).
- [OpenSSH: manuales](https://www.openssh.com/manual.html).
- [Apache HTTP Server: documentación](https://httpd.apache.org/docs/2.4/).
- [Ansible: documentación](https://docs.ansible.com/).
- [Salt: documentación](https://docs.saltproject.io/).
- [Terraform: documentación](https://developer.hashicorp.com/terraform/docs).
- [Linux man-pages: fsck(8)](https://man7.org/linux/man-pages/man8/fsck.8.html).
- [Linux man-pages: fstrim(8)](https://man7.org/linux/man-pages/man8/fstrim.8.html).
- [Microsoft Learn: Windows LAPS](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview).
- [Microsoft Learn: Get-AppxPackage](https://learn.microsoft.com/en-us/powershell/module/appx/get-appxpackage).
- [Debian: manual de apt-get](https://manpages.debian.org/stable/apt/apt-get.8.en.html).
- [GNU Coreutils: dd](https://www.gnu.org/software/coreutils/manual/html_node/dd-invocation.html).
- [Debian: popularity-contest](https://popcon.debian.org/).
- [Red Hat — Auditing the system](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html/security_hardening/auditing-the-system_security-hardening).
- [HashiCorp: introducción a Vagrant](https://developer.hashicorp.com/vagrant/intro).
