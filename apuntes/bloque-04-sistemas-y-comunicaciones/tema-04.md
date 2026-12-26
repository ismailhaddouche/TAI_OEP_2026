# Tema 4. Administración de redes de área local. Gestión de usuarios. Gestión de dispositivos. Monitorización y control de tráfico.

**Bloque IV. Sistemas y comunicaciones**

## 1. Administración de redes de área local

### 1.1. Funciones de administración

Una <mark><u>red de área local (LAN, Local Area Network)</u> interconecta dispositivos en un ámbito limitado</mark>. Su administración abarca configuración, inventario, disponibilidad, rendimiento y seguridad.

El modelo FCAPS, procedente de la gestión de redes OSI, distingue cinco áreas:

| Área | Función |
| --- | --- |
| Fault | Detección, aislamiento y resolución de fallos. |
| Configuration | Inventario, configuración y control de cambios. |
| Accounting | Medición y atribución del uso de recursos. |
| Performance | Medición y optimización del rendimiento. |
| Security | Protección del acceso, recursos y comunicaciones. |

La gestión en banda (in-band) utiliza la red de producción. La gestión fuera de banda (out-of-band) dispone de un camino independiente. Por ejemplo, si un conmutador deja de ser accesible desde la red de usuarios, una consola en una red de gestión separada puede seguir permitiendo el diagnóstico.

### 1.2. Organización de la red

Una <mark>VLAN delimita un dominio de difusión de capa 2</mark>. En la gestión de un switch se <mark>asignan las VLAN a los puertos de acceso y se comprueba cuáles admite cada enlace troncal</mark>. El [etiquetado IEEE 802.1Q y la VLAN nativa](tema-10.md#71-vlan-ieee-8021q) explican cómo se identifican las tramas en el troncal.

IPAM (IP Address Management): gestión centralizada de direcciones.

### 1.3. Configuración IP de los equipos

| Parámetro | Función |
| --- | --- |
| Dirección IP | Identificación lógica de la interfaz. |
| Prefijo o máscara | Delimitación de la red directamente conectada. |
| Puerta de enlace | Siguiente salto para destinos sin ruta más específica. |
| Servidores DNS | Resolución de nombres. |
| Sufijo DNS | Complemento de nombres no cualificados según configuración. |

<mark>IPv6: SLAAC autoconfigura mediante anuncios de router; DHCPv6 asigna direcciones o parámetros. La puerta de enlace se aprende normalmente mediante anuncios de router.</mark>

## 2. Servicios de red

### 2.1. DHCP

<mark>DHCP (Dynamic Host Configuration Protocol) proporciona parámetros de red mediante concesiones. En IPv4 utiliza UDP 67 en servidor y UDP 68 en cliente.</mark>

**Obtención inicial de una concesión IPv4 (DORA)**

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
    A["Cliente sin dirección"] -->|DHCPDISCOVER| B["Servidor DHCP"]
    B -->|DHCPOFFER| C["Cliente"]
    C -->|DHCPREQUEST| D["Servidor seleccionado"]
    D -->|DHCPACK| E["Cliente configurado"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Concepto | Función |
| --- | --- |
| <mark>Ámbito</mark> | <mark>Conjunto de direcciones y parámetros para una subred.</mark> |
| <mark>Exclusión</mark> | <mark>Dirección o intervalo no asignable dinámicamente.</mark> |
| <mark>Reserva</mark> | <mark>Asignación asociada a una identidad de cliente.</mark> |
| <mark>Concesión</mark> | <mark>Asignación válida durante un tiempo determinado.</mark> |
| <mark>Relay</mark> | <mark>Reenvío de mensajes entre subredes y servidor. En Cisco IOS, `ip helper-address` reenvía determinadas difusiones UDP, incluido DHCP, a un servidor.</mark> |

El intercambio <mark>DORA de DHCPv4</mark> comienza cuando el cliente <mark>busca servidores (DISCOVER), recibe una oferta (OFFER), solicita la configuración elegida (REQUEST) y recibe su confirmación (ACK)</mark>. T1 marca el inicio de la renovación con el servidor original, normalmente al 50 % de la concesión. T2 marca el inicio de la revinculación con cualquier servidor disponible, normalmente al 87,5 %. DHCPNAK rechaza una solicitud; DHCPDECLINE informa de que la dirección ofrecida parece estar ocupada.

| Opción DHCPv4 | Información |
| --- | --- |
| <mark>1</mark> | <mark>Máscara de subred.</mark> |
| <mark>3</mark> | <mark>Routers.</mark> |
| <mark>6</mark> | <mark>Servidores DNS.</mark> |
| <mark>15</mark> | <mark>Nombre de dominio.</mark> |
| <mark>51</mark> | <mark>Duración de concesión.</mark> |

DHCPv6 utiliza UDP 546 en el cliente y 547 en el servidor o relay. Windows Server DHCP y Kea son implementaciones de servidor. El [filtrado de mensajes DHCP](#43-administración-de-switches) se aplica en los switches de la red.

### 2.2. DNS

<mark>DNS (Domain Name System): resolución de nombres, UDP y TCP 53; TCP no se limita a transferencias de zona.</mark>

| Elemento | Función |
| --- | --- |
| <mark>Resolver</mark> | <mark>Solicita resolución para aplicaciones.</mark> |
| <mark>Servidor recursivo</mark> | <mark>Obtiene respuestas en nombre del cliente y mantiene caché.</mark> |
| <mark>Servidor autoritativo</mark> | <mark>Responde con datos de zonas bajo su autoridad.</mark> |
| <mark>Zona primaria</mark> | <mark>Fuente editable de datos de zona según arquitectura.</mark> |
| <mark>Zona secundaria</mark> | <mark>Copia obtenida mediante transferencia.</mark> |
| <mark>Forwarder</mark> | <mark>Servidor al que se remiten consultas.</mark> |

| Registro | Función |
| --- | --- |
| <mark>A / AAAA</mark> | <mark>Dirección IPv4 / IPv6.</mark> |
| <mark>PTR</mark> | <mark>Resolución inversa.</mark> |
| <mark>CNAME</mark> | <mark>Alias.</mark> |
| <mark>NS</mark> | <mark>Servidor autoritativo.</mark> |
| <mark>SOA</mark> | <mark>Parámetros administrativos de zona.</mark> |
| <mark>SRV</mark> | <mark>Localización de servicios, fundamental en Active Directory.</mark> |
| <mark>MX</mark> | <mark>Servidores receptores de correo de un dominio y sus preferencias.</mark> |
| <mark>TXT</mark> | <mark>Información textual y políticas.</mark> |

<mark>TTL (Time To Live): tiempo de caché. AXFR: transferencia completa; IXFR: incremental.</mark>

BIND, Unbound y Windows DNS Server son productos DNS. DNSSEC autentica datos, no cifra; DoT y DoH protegen el transporte mediante TLS y HTTPS.

![Jerarquía conceptual DNS desde raíz y TLD hasta example.org y www.example.org, distinguiendo nombres de zonas.](../../recursos/imagenes/dns-jerarquia-nombres.svg)

### 2.3. Otros servicios de infraestructura

| Servicio | Aplicación administrativa |
| --- | --- |
| <mark>NTP (Network Time Protocol)</mark> | <mark>Sincronización horaria, normalmente UDP 123</mark>. El <mark>Real Instituto y Observatorio de la Armada mantiene la escala UTC(ROA)</mark>, base de la <mark>hora legal española</mark>, y ofrece sincronización mediante <mark>NTP</mark> (por ejemplo, `hora.roa.es`). |
| <mark>SMB (Server Message Block)</mark> | <mark>Compartición de archivos e impresoras, habitualmente TCP 445.</mark> |
| <mark>NFS (Network File System)</mark> | <mark>Acceso a archivos en red; NFSv4 utiliza habitualmente TCP 2049.</mark> |
| <mark>SSH (Secure Shell)</mark> | <mark>Administración remota cifrada, normalmente TCP 22.</mark> |
| <mark>IPP (Internet Printing Protocol)</mark> | <mark>Gestión e impresión en red, habitualmente TCP 631.</mark> |
| <mark>VoIP (Voice over IP)</mark> | <mark>Telefonía sobre IP; SIP (Session Initiation Protocol) establece sesiones y RTP (Real-time Transport Protocol) transporta habitualmente medios.</mark> |

<mark>Asterisk es una PBX (Private Branch Exchange) IP; SIP establece sesiones y RTP transporta medios.</mark>

NTP facilita Kerberos y correlación de registros. Los permisos de compartición y de archivos se evalúan conjuntamente.

## 3. Gestión de usuarios

### 3.1. Identidad y control de acceso

<mark>AAA: Authentication (identidad), Authorization (permisos) y Accounting (registro o contabilización).</mark>

| Elemento | Función |
| --- | --- |
| <mark>Cuenta</mark> | <mark>Identidad de usuario, equipo o servicio.</mark> |
| <mark>Grupo</mark> | <mark>Agrupación para asignación de permisos.</mark> |
| <mark>Rol</mark> | <mark>Conjunto de funciones y privilegios.</mark> |
| <mark>ACL (Access Control List)</mark> | <mark>Lista de reglas de acceso a un recurso.</mark> |
| <mark>MFA (Multi-Factor Authentication)</mark> | <mark>Autenticación mediante factores de categorías diferentes.</mark> |

RBAC: permisos por roles. ABAC: permisos por atributos. Mínimo privilegio: solo derechos necesarios.

Ciclo de identidad: alta, modificación, baja y revisión de privilegios. Separar cuentas administrativas de las ordinarias.

### 3.2. Active Directory Domain Services

<mark>AD DS (Active Directory Domain Services): directorio de dominio Windows Server; identidades, objetos, autenticación y políticas.</mark>

| Componente | Función |
| --- | --- |
| <mark>Bosque</mark> | <mark>Conjunto de dominios que comparten esquema y configuración; frontera de seguridad de AD DS.</mark> |
| <mark>Árbol</mark> | <mark>Dominios con espacio de nombres DNS contiguo.</mark> |
| <mark>Dominio</mark> | <mark>Partición administrativa y de replicación de objetos.</mark> |
| <mark>OU (Organizational Unit)</mark> | <mark>Contenedor para delegación y aplicación de políticas.</mark> |
| <mark>DC (Domain Controller)</mark> | <mark>Controlador que aloja el directorio y presta servicios de dominio.</mark> |
| <mark>Catálogo global</mark> | <mark>Búsqueda de objetos del bosque mediante atributos parciales de otros dominios.</mark> |
| <mark>Sitio</mark> | <mark>Representación de conectividad física mediante subredes.</mark> |

Cada controlador almacena su réplica del directorio en `ntds.dit`. Las relaciones de confianza permiten autenticar identidades entre dominios, y el acceso a un recurso depende de sus permisos.

**Jerarquía lógica de Active Directory**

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
    A["Bosque"] --> B["Dominio raíz"]
    A --> C["Otro dominio"]
    B --> D["OU usuarios"]
    B --> E["OU equipos"]
    D --> F["Cuentas y grupos"]
    E --> G["Equipos unidos al dominio"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>AD DS utiliza LDAP (TCP 389, LDAPS TCP 636), Kerberos (tickets, TCP/UDP 88) y DNS (localización de servicios). StartTLS protege LDAP sobre 389.</mark>

#### 3.2.1. Roles FSMO

<mark>FSMO (Flexible Single Master Operations): cinco roles, 2 por bosque y 3 por dominio.</mark>

| Ámbito | Rol | Función |
| --- | --- | --- |
| <mark>Bosque</mark> | <mark>Schema Master</mark> | <mark>Cambios del esquema.</mark> |
| <mark>Bosque</mark> | <mark>Domain Naming Master</mark> | <mark>Altas y bajas de dominios.</mark> |
| <mark>Dominio</mark> | <mark>RID Master</mark> | <mark>Distribución de bloques de identificadores relativos.</mark> |
| <mark>Dominio</mark> | <mark>PDC Emulator</mark> | <mark>Funciones de tiempo, contraseñas y compatibilidad.</mark> |
| <mark>Dominio</mark> | <mark>Infrastructure Master</mark> | <mark>Actualización de referencias entre dominios.</mark> |

Replicación ordinaria multimáster entre controladores escribibles. RODC: controlador de dominio de solo lectura.

#### 3.2.2. Grupos y políticas

Los grupos de seguridad permiten asignar permisos a sus miembros. Los de distribución se utilizan para listas de correo. Active Directory distingue grupos globales, que incorporan principalmente identidades del propio dominio, locales de dominio, a los que se asignan permisos sobre recursos de su dominio, y universales, que agrupan identidades de distintos dominios del bosque. En la estrategia AGDLP (Accounts, Global groups, Domain Local groups, Permissions), las cuentas se incorporan a grupos globales, estos a grupos locales de dominio y los permisos sobre los recursos se asignan a estos últimos.

Un objeto de directiva de grupo (GPO) contiene configuraciones de usuario y equipo. Las GPO de dominio pueden vincularse a sitios, dominios y unidades organizativas (OU). El orden ordinario de procesamiento es <mark>**LSDOU**: directiva local, sitio, dominio y unidad organizativa</mark>. <mark>Dentro de las OU se procesa antes la de nivel superior</mark>. Si dos directivas aplicables configuran el mismo parámetro de forma incompatible, <mark>normalmente prevalece la última</mark>. Los vínculos forzados y el bloqueo de herencia pueden alterar el resultado.

FGPP (Fine-Grained Password Policies) se representan mediante PSO (Password Settings Objects). Se asignan a usuarios y grupos globales de seguridad, no directamente a OU. La asignación directa a usuario prevalece sobre grupos. Entre PSO del mismo nivel, se elige el menor valor de msDS-PasswordSettingsPrecedence (en empate, menor `objectGUID`). `msDS-ResultantPSO` identifica el PSO efectivo; si no existe se aplica la política del dominio.

ADUC (`dsa.msc`): usuarios y equipos. ADAC (`dsac.exe`): centro de administración y PSO. En un DC se administran cuentas del directorio, no una SAM local independiente.

| Comando | Función |
| --- | --- |
| <mark>`gpupdate /force`</mark> | <mark>Solicitar actualización de políticas.</mark> |
| <mark>`gpresult /r`</mark> | <mark>Mostrar resultado de políticas aplicadas.</mark> |
| <mark>`dsquery` / `dsget`</mark> | <mark>Consultar objetos y atributos del directorio.</mark> |
| <mark>`dsadd` / `dsmod` / `dsmove` / `dsrm`</mark> | <mark>Crear, modificar, mover y eliminar objetos del directorio.</mark> |
| <mark>`ntdsutil`</mark> | <mark>Administrar el almacenamiento y otros componentes de AD DS.</mark> |
| <mark>`netdom query fsmo`</mark> | <mark>Consultar los titulares de los roles FSMO.</mark> |
| `Get-ADUser` / `Get-ADComputer` | Consultar usuarios y equipos con el módulo ActiveDirectory. |
| `New-ADUser` / `Set-ADUser` / `Remove-ADUser` | Crear, modificar y eliminar cuentas. |
| `Enable-ADAccount` / `Disable-ADAccount` | Habilitar o deshabilitar cuentas. |
| `Search-ADAccount` | Buscar cuentas bloqueadas, deshabilitadas o inactivas. |
| `Get-ADGroup` / `New-ADGroup` / `Add-ADGroupMember` | Consultar grupos, crearlos y añadir miembros, respectivamente. |
| `Get-ADGroupMember soporte` | Consultar miembros del grupo soporte. |
| `Get-ADOrganizationalUnit` / `New-ADOrganizationalUnit` | Consultar y crear unidades organizativas. |
| `Get-ADDomain` / `Get-ADForest` / `Get-ADDomainController` | Consultar dominios, bosques y controladores. |
| `Get-ADUserResultantPasswordPolicy -Identity` | Consulta PSO resultante del usuario. |
| `dcdiag` | Diagnóstico de controladores de dominio. |
| `repadmin /replsummary` | Resumen de replicación. |

La administración desde un equipo cliente emplea las herramientas RSAT (Remote Server Administration Tools) y permisos adecuados. `gpresult` también admite `/scope` para seleccionar usuario o equipo y `/h` o `/x` para exportar. En `gpupdate`, `/target` selecciona el ámbito y `/boot` o `/logoff` permiten reiniciar o cerrar sesión cuando sea necesario para aplicar las directivas.

Microsoft Entra ID es un servicio de identidad cloud distinto de AD DS.

### 3.3. Gestión de identidades en Linux

<mark>Linux integra identidades mediante LDAP, Kerberos, SSSD, Samba o FreeIPA.</mark>

| Componente | Función |
| --- | --- |
| <mark>NSS (Name Service Switch)</mark> | <mark>Resolución de identidades y otros nombres según fuentes configuradas.</mark> |
| <mark>PAM (Pluggable Authentication Modules)</mark> | <mark>Módulos para autenticación y gestión de sesiones.</mark> |
| <mark>SSSD</mark> | <mark>Integración y caché de identidades de servicios remotos.</mark> |
| <mark>Samba</mark> | <mark>Servicios SMB e integración con dominios; puede actuar como DC compatible con AD.</mark> |

| Comando | Función |
| --- | --- |
| `id usuario` | Identificadores y grupos. |
| `getent passwd usuario` | Consulta de identidad mediante NSS. |
| `getent group soporte` | Consulta de grupo. |
| `klist` | Consulta de tickets Kerberos. |
| `realm list` | Dominios configurados mediante realmd, si está instalado. |

### 3.4. Directorios LDAP

<mark>LDAPv3: acceso a directorios basado en X.500; codificación BER de ASN.1.</mark>

#### 3.4.1. Estructura y esquema

<mark>DIT (Directory Information Tree): árbol de entradas con atributos definidos en esquema.</mark>

| Elemento | Significado |
| --- | --- |
| <mark>DN (Distinguished Name)</mark> | <mark>Nombre distinguido que identifica una entrada en el árbol.</mark> |
| <mark>RDN (Relative Distinguished Name)</mark> | <mark>Nombre relativo respecto de la entrada superior.</mark> |
| <mark>dc (domainComponent)</mark> | <mark>Componente de dominio.</mark> |
| <mark>ou (organizationalUnitName)</mark> | <mark>Nombre de unidad organizativa.</mark> |
| <mark>cn (commonName)</mark> | <mark>Nombre común.</mark> |
| <mark>objectClass</mark> | <mark>Clases de objeto que determinan atributos obligatorios y permitidos.</mark> |

Ejemplo DN: `cn=Ana Ruiz,ou=personas,dc=example,dc=org`. Clases de objeto: abstractas, estructurales y auxiliares.

#### 3.4.2. Operaciones y búsquedas

| Operación | Función |
| --- | --- |
| <mark>Bind / Unbind</mark> | <mark>Establecer identidad de autenticación y finalizar la sesión LDAP.</mark> |
| <mark>Search</mark> | <mark>Buscar entradas y recuperar atributos.</mark> |
| <mark>Compare</mark> | <mark>Comprobar un valor de atributo.</mark> |
| <mark>Add / Delete</mark> | <mark>Crear o eliminar entradas.</mark> |
| <mark>Modify</mark> | <mark>Modificar atributos.</mark> |
| <mark>Modify DN</mark> | <mark>Renombrar o mover una entrada cuando se permite.</mark> |
| <mark>Abandon</mark> | <mark>Solicitar abandono de una operación.</mark> |
| <mark>Extended</mark> | <mark>Operaciones ampliadas, como StartTLS.</mark> |

URL: `ldap://host:port/dn?attributes?scope?filter?extensions`. Ámbitos `base` (entrada), `one` (hijos directos), `sub` (entrada y descendientes). Filtro: `(&(objectClass=person)(cn=Ana*))`.

Bind simple o SASL (Simple Authentication and Security Layer); proteger contraseñas mediante TLS.

#### 3.4.3. LDIF y herramientas

<mark>LDIF (LDAP Data Interchange Format): representación textual de entradas y cambios; campos dn, changetype, objectClass y atributos.</mark>

| Comando u opción | Función |
| --- | --- |
| <mark>`ldapsearch`</mark> | <mark>Buscar entradas.</mark> |
| <mark>`ldapadd` / `ldapmodify` / `ldapdelete`</mark> | <mark>Añadir, modificar y eliminar.</mark> |
| <mark>`-H`</mark> | <mark>URI del servidor LDAP.</mark> |
| <mark>`-ZZ`</mark> | <mark>Exige que StartTLS tenga éxito.</mark> |
| <mark>`-x`</mark> | <mark>Autenticación simple.</mark> |
| <mark>`-D` / `-W`</mark> | <mark>DN de autenticación / solicita contraseña.</mark> |
| <mark>`-b` / `-s`</mark> | <mark>Base y ámbito de búsqueda (base, one, sub).</mark> |

OpenLDAP, Apache Directory Server y Red Hat Directory Server: servidores LDAP. JNDI: acceso Java a servicios de nombres y directorio.

### 3.5. Control de acceso a la red

<mark>IEEE 802.1X: control de acceso basado en puerto; suplicante, autenticador y servidor de autenticación</mark>. <mark>EAP (Extensible Authentication Protocol) transporta métodos; RADIUS comunica autenticador y servidor</mark>.

RADIUS: UDP 1812 autenticación, 1813 contabilización. TACACS+: TCP 49, administración de equipos. NAC (Network Access Control) combina identidad, estado y política. EAP-TLS utiliza certificados.

## 4. Gestión de dispositivos

### 4.1. Inventario y configuración

<mark>Inventario: dirección, ubicación, modelo, versión, interfaces, VLAN y responsable. CMDB (Configuration Management Database): elementos de configuración y relaciones.</mark>

| Fase | Actividad |
| --- | --- |
| Alta | Identificación, versión, dirección y configuración inicial. |
| Operación | Supervisión, copias de configuración y mantenimiento. |
| Cambio | Evaluación, aprobación, prueba y plan de reversión. |
| Baja | Revocación de accesos, retirada de inventario y borrado adecuado. |

LLDP (Link Layer Discovery Protocol, IEEE 802.1AB): descubrimiento de vecinos. CDP: protocolo propietario Cisco. ARP y NDP relacionan direcciones en IPv4 e IPv6.

### 4.2. Interfaces de administración

| Interfaz | Uso |
| --- | --- |
| <mark>Consola local</mark> | <mark>Configuración inicial y recuperación.</mark> |
| <mark>SSH</mark> | <mark>Acceso remoto a consola.</mark> |
| <mark>HTTPS</mark> | <mark>Interfaz web de gestión.</mark> |
| <mark>SNMP</mark> | <mark>Consulta, notificaciones y determinadas modificaciones.</mark> |
| <mark>NETCONF</mark> | <mark>Gestión estructurada de configuración, habitualmente sobre SSH.</mark> |
| <mark>RESTCONF</mark> | <mark>Acceso HTTP a datos modelados mediante YANG.</mark> |

<mark>YANG modela datos de configuración y estado; Ansible automatiza configuraciones.</mark>

### 4.3. Administración de switches

| Función | Finalidad |
| --- | --- |
| <mark>VLAN</mark> | <mark>Segmentación lógica.</mark> |
| <mark>STP / RSTP</mark> | <mark>Prevención de bucles de capa 2 mediante Spanning Tree Protocol y Rapid STP.</mark> |
| <mark>LACP (Link Aggregation Control Protocol)</mark> | <mark>Negociación de agregación de enlaces.</mark> |
| <mark>Port security</mark> | <mark>Restricción de direcciones MAC según capacidades del equipo. Sticky incorpora MAC aprendidas a configuración en ejecución.</mark> |
| <mark>DHCP snooping</mark> | <mark>Filtra mensajes DHCP según la confianza del puerto y puede mantener una tabla de asociaciones IP–MAC obtenidas de concesiones válidas.</mark> |
| <mark>Dynamic ARP Inspection (DAI)</mark> | <mark>Verifica asociaciones IP–MAC anunciadas en mensajes ARP mediante información de confianza, como la tabla de DHCP snooping.</mark> |
| <mark>SPAN (Switched Port Analyzer)</mark> | <mark>Copia de tráfico hacia un puerto de monitorización.</mark> |

| Comando Cisco IOS | Función |
| --- | --- |
| <mark>`show interfaces status`</mark> | <mark>Estado de interfaces.</mark> |
| <mark>`show vlan brief`</mark> | <mark>VLAN y puertos.</mark> |
| <mark>`show interfaces trunk`</mark> | <mark>Troncal, VLAN nativa y VLAN permitidas.</mark> |
| <mark>`show mac address-table`</mark> | <mark>Tabla MAC.</mark> |
| <mark>`show spanning-tree`</mark> | <mark>Estado de STP.</mark> |
| <mark>`show etherchannel summary`</mark> | <mark>Grupos de agregación, estado y puertos miembros.</mark> |

Sintaxis dependiente del fabricante. Transmisión y conmutación: temas 6 y 10.

### 4.4. Gestión de puestos y periféricos

<mark>MDM (Mobile Device Management): gestión de móviles. UEM (Unified Endpoint Management): gestión unificada de distintos puestos; inventario, políticas, aplicaciones y cumplimiento.</mark>

Microsoft Intune y Configuration Manager administran puestos. <mark>Jamf Now</mark> ofrece gestión MDM de dispositivos Apple. Los servidores de impresión centralizan colas y permisos.

## 5. Monitorización de redes

### 5.1. Indicadores y métodos

<mark>La <u>monitorización</u> recoge estado, rendimiento y eventos. Activa: genera sondas; pasiva: observa tráfico o telemetría existente.</mark>

| Indicador | Significado |
| --- | --- |
| <mark>Disponibilidad</mark> | <mark>Proporción de tiempo en que el servicio cumple la condición definida.</mark> |
| <mark>Latencia</mark> | <mark>Tiempo de tránsito o respuesta.</mark> |
| <mark>RTT (Round-Trip Time)</mark> | <mark>Tiempo de ida y vuelta.</mark> |
| <mark>Jitter</mark> | <mark>Variación del retardo.</mark> |
| <mark>Throughput</mark> | <mark>Tasa efectiva de transferencia.</mark> |
| <mark>Goodput</mark> | <mark>Tasa de datos útiles, excluyendo sobrecarga y retransmisiones.</mark> |
| <mark>Pérdida</mark> | <mark>Proporción de paquetes no recibidos.</mark> |
| <mark>Utilización</mark> | <mark>Fracción de capacidad empleada.</mark> |
| <mark>Errores y descartes</mark> | <mark>Fallos de transmisión o paquetes descartados por distintas causas.</mark> |

Utilización = tasa observada / capacidad de enlace × 100.

### 5.2. SNMP

<mark>SNMP (Simple Network Management Protocol): gestor, agente, MIB (Management Information Base) y OID (Object Identifier). Puertos UDP 161 (consultas) y 162 (notificaciones).</mark>

| Operación | Función |
| --- | --- |
| <mark>GET</mark> | <mark>Obtener valores.</mark> |
| <mark>GETNEXT</mark> | <mark>Obtener siguiente objeto en orden lexicográfico.</mark> |
| <mark>GETBULK</mark> | <mark>Recuperar sucesores lexicográficos en lotes, desde SNMPv2.</mark> |
| <mark>SET</mark> | <mark>Modificar objetos escribibles.</mark> |
| <mark>TRAP</mark> | <mark>Notificación sin confirmación de aplicación.</mark> |
| <mark>INFORM</mark> | <mark>Notificación con confirmación.</mark> |

| Versión | Seguridad |
| --- | --- |
| <mark>SNMPv1</mark> | <mark>Comunidades, sin protección criptográfica propia.</mark> |
| <mark>SNMPv2c</mark> | <mark>Comunidades y mejoras de operaciones y contadores.</mark> |
| <mark>SNMPv3</mark> | <mark>Modelo de seguridad con autenticación y privacidad configurables.</mark> |

<mark>SNMPv3 USM (User-based Security Model) define tres niveles. RFC 3826: AES-128 en modo CFB para privacidad.</mark>

| Nivel USM | Autenticación e integridad | Cifrado |
| --- | --- | --- |
| <mark>noAuthNoPriv</mark> | <mark>No</mark> | <mark>No</mark> |
| <mark>authNoPriv</mark> | <mark>Sí</mark> | <mark>No</mark> |
| <mark>authPriv</mark> | <mark>Sí</mark> | <mark>Sí</mark> |

<mark>VACM (View-based Access Control Model): limita objetos y operaciones accesibles. USM protege mensajes; no determina permisos sobre objetos.</mark>

IF-MIB proporciona información de interfaces y contadores, incluidos contadores de alta capacidad.

#### 5.2.1. SMI, MIB y árbol de identificadores

SMI (Structure of Management Information): reglas de definición de objetos mediante ASN.1. MIB: módulo de definiciones, no necesariamente base física.

| Especificación | Contenido |
| --- | --- |
| <mark>RFC 1155</mark> | <mark>SMI original.</mark> |
| <mark>RFC 1156</mark> | <mark>MIB-I histórica.</mark> |
| <mark>RFC 1157</mark> | <mark>SNMPv1.</mark> |
| <mark>RFC 1213</mark> | <mark>MIB-II histórica.</mark> |
| <mark>RFC 2578</mark> | <mark>SMIv2: tipos, OBJECT-TYPE y NOTIFICATION-TYPE.</mark> |
| <mark>RFC 3416</mark> | <mark>Operaciones del protocolo SNMPv2.</mark> |

**Ramas principales del árbol OID de Internet**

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
    A["iso (1)"] --- B["org (3)"]
    B --- C["dod (6)"]
    C --- D["internet (1)"]
    D --- E["mgmt (2)"]
    D --- F["private (4)"]
    E --- G["mib-2 (1)"]
    F --- H["enterprises (1)"]
    G --- I["system (1)"]
    G --- J["interfaces (2)"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F categoria;
    class G,H,I,J detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

MIB-II: `1.3.6.1.2.1`; enterprises: `1.3.6.1.4.1`. Instancia escalar: sufijo `.0`; tablas: índices.

| Tipo SMIv2 | Función |
| --- | --- |
| <mark>Integer32</mark> | <mark>Entero con signo de 32 bits.</mark> |
| <mark>Counter32 / Counter64</mark> | <mark>Contador creciente con retorno a cero al desbordarse.</mark> |
| <mark>Gauge32</mark> | <mark>Valor no negativo que puede aumentar o disminuir.</mark> |
| <mark>TimeTicks</mark> | <mark>Tiempo en centésimas de segundo.</mark> |
| <mark>IpAddress</mark> | <mark>Dirección IPv4.</mark> |
| <mark>OCTET STRING</mark> | <mark>Secuencia de octetos.</mark> |
| <mark>OBJECT IDENTIFIER</mark> | <mark>Identificador de objeto.</mark> |
| <mark>Opaque</mark> | <mark>Encapsulación de datos por compatibilidad.</mark> |

OBJECT-TYPE: sintaxis, acceso, estado, descripción y OID. SMIv2 utiliza MAX-ACCESS y STATUS; varbind asocia OID y valor o excepción.

#### 5.2.2. Operaciones y herramientas

GETBULK recupera sucesores en lotes, no necesariamente una rama completa. REPORT: procesamiento y seguridad, especialmente SNMPv3.

AgentX (Agent Extensibility Protocol): agente principal y subagentes. Net-SNMP: `snmpd`; configuración `/etc/snmp/snmpd.conf` y opciones generales `/etc/snmp/snmp.conf`.

| Herramienta | Función |
| --- | --- |
| <mark>`snmpget`</mark> | <mark>Consulta de una instancia concreta.</mark> |
| <mark>`snmpwalk`</mark> | <mark>Recorrido de sucesores mediante GETNEXT.</mark> |
| <mark>`snmpbulkwalk`</mark> | <mark>Recorrido mediante GETBULK.</mark> |
| <mark>`snmpset`</mark> | <mark>Modificación de objetos autorizados.</mark> |
| <mark>`snmptranslate`</mark> | <mark>Traducción entre nombres simbólicos y OID numéricos.</mark> |
| <mark>`snmptrapd`</mark> | <mark>Recepción de notificaciones.</mark> |

Opciones Net-SNMP: `-v3` selecciona SNMPv3; `-l` nivel de seguridad (noAuthNoPriv, authNoPriv, authPriv); `-u` usuario; `-c` comunidad en v1/v2c. `sysUpTime.0` mide tiempo desde última reinicialización de la parte de gestión. SNMPv3 no requiere SSH.

#### 5.2.3. RMON y otros modelos de gestión

RMON1 (Remote Network Monitoring, RFC 2819): estadísticas de enlace, histórico, Alarm, hosts, matrices, filtros, captura y eventos. RMON2 (RFC 4502): protocolos de capas superiores.

| Modelo | Características |
| --- | --- |
| TMN (Telecommunications Management Network) | Arquitectura de gestión de telecomunicaciones de ITU-T. |
| CMIS / CMIP | Servicio y protocolo de gestión del modelo OSI, con operaciones sobre objetos gestionados. |
| CMOT | Adaptación histórica de servicios de gestión OSI sobre TCP/IP. |

RowStatus: permite crear/eliminar filas si la MIB lo admite.

### 5.3. Registros y telemetría

<mark>Syslog: eventos a colectores. RFC 5424: formato estructurado; UDP 514 habitual, TCP 6514 sobre TLS.</mark>

| Severidad | Nombre |
| --- | --- |
| <mark>0</mark> | <mark>Emergency</mark> |
| <mark>1</mark> | <mark>Alert</mark> |
| <mark>2</mark> | <mark>Critical</mark> |
| <mark>3</mark> | <mark>Error</mark> |
| <mark>4</mark> | <mark>Warning</mark> |
| <mark>5</mark> | <mark>Notice</mark> |
| <mark>6</mark> | <mark>Informational</mark> |
| <mark>7</mark> | <mark>Debug</mark> |

Prioridad = facility × 8 + severity.

| Tecnología | Función |
| --- | --- |
| <mark>NetFlow</mark> | <mark>Exportación de información agregada de flujos.</mark> |
| <mark>IPFIX (IP Flow Information Export)</mark> | <mark>Estándar de exportación de información de flujos IP.</mark> |
| <mark>sFlow</mark> | <mark>Muestreo de paquetes y contadores.</mark> |
| <mark>Streaming telemetry</mark> | <mark>Envío continuo o por cambios de datos de estado.</mark> |

Flujos: direcciones, puertos, protocolo, contadores y tiempos; no equivalen a captura completa.

### 5.4. Plataformas de supervisión

| Herramienta | Aplicación |
| --- | --- |
| <mark>Zabbix</mark> | <mark>Monitorización mediante agentes, SNMP y comprobaciones.</mark> |
| <mark>Nagios / Icinga</mark> | <mark>Comprobaciones y alertas de servicios. NRPE permite a Nagios ejecutar comprobaciones definidas en equipos remotos.</mark> |
| <mark>Checkmk (Check_MK)</mark> | <mark>Monitorización de infraestructura y servicios mediante agentes y otros mecanismos.</mark> |
| <mark>Nagstamon</mark> | <mark>Visualización de estados y alertas procedentes de sistemas de monitorización.</mark> |
| <mark>HP OpenView</mark> | <mark>Familia histórica de herramientas de gestión y monitorización de sistemas y redes.</mark> |
| <mark>LibreNMS / OpenNMS</mark> | <mark>Descubrimiento y supervisión de redes.</mark> |
| Cacti | Recogida y representación histórica de métricas. |
| Pandora FMS | Monitorización de infraestructura y servicios. |
| PRTG | Supervisión mediante sensores. |
| Prometheus | Recogida de métricas y reglas de alerta. |
| <mark>Datadog</mark> | Plataforma de observabilidad y seguridad que integra métricas, registros, trazas y monitorización del rendimiento de aplicaciones (APM). |
| Grafana | Visualización de datos de diversas fuentes. |

<mark>Línea base: comportamiento habitual; umbrales y correlación reducen falsas alarmas.</mark>

## 6. Control y análisis de tráfico

### 6.1. Captura y diagnóstico

<mark>Wireshark: análisis gráfico de paquetes</mark>. <mark>tcpdump: captura desde consola</mark>. <mark>SPAN/TAP: copia de tráfico</mark>. <mark>Filtro de captura: antes de almacenar</mark>; <mark>filtro de visualización: sobre paquetes capturados</mark>. <mark>Promiscuo: tramas recibidas incluso con otra MAC</mark>; <mark>monitor Wi-Fi: tramas de radio del canal</mark>.

| Comando u opción | Función |
| --- | --- |
| <mark>`tcpdump -i`</mark> | <mark>Selecciona interfaz.</mark> |
| <mark>`-nn`</mark> | <mark>Evita resolución de nombres y servicios.</mark> |
| <mark>`-c`</mark> | <mark>Limita número de paquetes.</mark> |
| <mark>`-w` / `-r`</mark> | <mark>Guarda / lee captura.</mark> |
| <mark>`host` / `port`</mark> | <mark>Filtra por equipo / puerto.</mark> |
| <mark>`ip addr show dev eth0` / `ifconfig eth0`</mark> | <mark>Consulta interfaz Linux.</mark> |
| <mark>`nagios -v`</mark> | <mark>Valida archivo de configuración Nagios.</mark> |

Wireshark: filtro de visualización `dns` identifica DNS reconocido. Capturar únicamente tráfico autorizado.

### 6.2. Calidad de servicio

<mark>QoS (Quality of Service) agrupa mecanismos para gestionar tráfico cuando existen recursos limitados.</mark>

| Mecanismo | Función |
| --- | --- |
| <mark>Clasificación</mark> | <mark>Identificar clases de tráfico.</mark> |
| <mark>Marcado</mark> | <mark>Asociar una prioridad o clase.</mark> |
| <mark>Traffic policing</mark> | <mark>Limitar tasa mediante descarte o remarcado del exceso.</mark> |
| <mark>Traffic shaping</mark> | <mark>Retardar tráfico mediante colas para ajustar tasa.</mark> |
| <mark>Scheduling</mark> | <mark>Seleccionar el orden de transmisión.</mark> |
| <mark>Gestión de congestión</mark> | <mark>Controlar ocupación de colas y descartes.</mark> |

DiffServ: DSCP de 6 bits en IP. IEEE 802.1Q: PCP de 3 bits en etiqueta VLAN.

FIFO: orden de llegada. Prioridad estricta: riesgo de inanición; ponderada: reparto de capacidad. QoS no aumenta ancho de banda físico.

### 6.3. Filtrado y limitación

<mark>ACL: permite o deniega tráfico por direcciones, protocolos y puertos; una ACL sin estado no equivale a firewall stateful.</mark>

Control de tormentas, limitación de tasa y segmentación estabilizan la red.

## 7. Diagnóstico y mantenimiento

### 7.1. Herramientas de administración

| Función | Windows | Linux |
| --- | --- | --- |
| Interfaces y direcciones | `ipconfig /all`, `Get-NetIPConfiguration` | `ip addr`, `ip link` |
| Tabla de rutas | `route print`, `Get-NetRoute` | `ip route`; `ip route get DESTINO` consulta la ruta efectiva. |
| Vecinos | `arp -a`, `Get-NetNeighbor` | `ip neigh` |
| MAC local | `getmac` | `ip link` |
| Conectividad | `ping` | `ping` |
| Camino | `tracert`, `pathping` | `traceroute`, `tracepath` |
| DNS | `nslookup`, `Resolve-DnsName` | `dig`, `resolvectl query` |
| Conexiones | `netstat -ano`, `Get-NetTCPConnection` | `ss -tuna` |
| Prueba TCP | `Test-NetConnection` | `nc -vz HOST PUERTO` |
| Rendimiento | Contadores de rendimiento | `iperf3`, `ethtool` |

<mark>iproute2 sustituye a utilidades históricas `ifconfig` y `route`</mark>. <mark>Ausencia de ICMP no prueba caída de equipo</mark>. <mark>Netcat: `-v` información detallada, `-z` prueba de conexión sin datos de aplicación</mark>.

### 7.2. Procedimiento de diagnóstico

<mark>Diagnóstico: enlace → dirección y ruta → DNS → puerto y servicio → registros. Confirmar con prueba del servicio, no solo ping.</mark>

### 7.3. Mantenimiento y continuidad

<mark>Mantenimiento: capacidad, firmware, copias de configuración, restauración, redundancia y accesos; ventana de cambio y reversión.</mark>

Incidencias: síntomas, alcance, evidencias, causa y resolución.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [RFC 2131: DHCP](https://www.rfc-editor.org/rfc/rfc2131).
- [RFC 2132: opciones DHCP](https://www.rfc-editor.org/rfc/rfc2132).
- [RFC 9915: DHCPv6](https://www.rfc-editor.org/rfc/rfc9915).
- [RFC 1034: conceptos DNS](https://www.rfc-editor.org/rfc/rfc1034).
- [RFC 1035: implementación DNS](https://www.rfc-editor.org/rfc/rfc1035).
- [RFC 4514: representación de DN](https://www.rfc-editor.org/rfc/rfc4514).
- [RFC 4516: URL LDAP](https://www.rfc-editor.org/rfc/rfc4516).
- [RFC 2849: LDIF](https://www.rfc-editor.org/rfc/rfc2849).
- [RFC 4511: LDAP](https://www.rfc-editor.org/rfc/rfc4511).
- [RFC 4120: Kerberos](https://www.rfc-editor.org/rfc/rfc4120).
- [RFC 2865: RADIUS](https://www.rfc-editor.org/rfc/rfc2865).
- [RFC 8907: TACACS+](https://www.rfc-editor.org/rfc/rfc8907).
- [RFC 2578: SMIv2](https://www.rfc-editor.org/rfc/rfc2578).
- [RFC 3416: operaciones SNMP](https://www.rfc-editor.org/rfc/rfc3416).
- [RFC 2741: AgentX](https://www.rfc-editor.org/rfc/rfc2741).
- [RFC 2819: RMON](https://www.rfc-editor.org/rfc/rfc2819).
- [RFC 4502: RMON2](https://www.rfc-editor.org/rfc/rfc4502).
- [Net-SNMP: documentación](https://www.net-snmp.org/docs/).
- [OpenLDAP: documentación](https://www.openldap.org/doc/).
- [RFC 3411: arquitectura SNMP](https://www.rfc-editor.org/rfc/rfc3411).
- [RFC 3414: seguridad USM](https://www.rfc-editor.org/rfc/rfc3414).
- [RFC 5424: syslog](https://www.rfc-editor.org/rfc/rfc5424).
- [RFC 7011: IPFIX](https://www.rfc-editor.org/rfc/rfc7011).
- [RFC 6241: NETCONF](https://www.rfc-editor.org/rfc/rfc6241).
- [RFC 8040: RESTCONF](https://www.rfc-editor.org/rfc/rfc8040).
- [RFC 2474: DiffServ](https://www.rfc-editor.org/rfc/rfc2474).
- [Microsoft: Active Directory Domain Services](https://learn.microsoft.com/windows-server/identity/ad-ds/).
- [Microsoft Learn: orden de procesamiento de GPO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing).
- [Microsoft Learn: Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser).
- [Cisco: Dynamic ARP Inspection y asociaciones de DHCP snooping](https://www.cisco.com/c/en/us/td/docs/switches/connectedgrid/cgsswitch_master/software/configuration/guide/security/Security/sec_dynarp.html).
- [Microsoft Learn — Base de datos de Active Directory](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/ad-database-offline-defragmentation).
- [Microsoft Learn — Roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles).
- [Microsoft Learn — Módulo ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/).
- [Microsoft: servicios de red Windows Server](https://learn.microsoft.com/windows-server/networking/).
- [Samba: documentación](https://www.samba.org/samba/docs/).
- [Wireshark: documentación](https://www.wireshark.org/docs/).
- [Zabbix: documentación](https://www.zabbix.com/documentation/).
- [Nagios Core: comprobación de la configuración](https://assets.nagios.com/downloads/nagioscore/docs/nagioscore/4/en/verifyconfig.html).
- [Microsoft Learn — Políticas de contraseña granulares](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies).
- [Microsoft Learn — Política resultante](https://learn.microsoft.com/powershell/module/activedirectory/get-aduserresultantpasswordpolicy).
- [Microsoft — MS-ADTS: algoritmo de msDS-ResultantPSO](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/ad735d45-ba6a-42fc-a41c-e91ced8e72d9).
- [Checkmk — Documentación](https://docs.checkmk.com/).
- [tcpdump — Manual](https://www.tcpdump.org/manpages/tcpdump.1.html).
- [Real Instituto y Observatorio de la Armada — Sección de Hora](https://armada.defensa.gob.es/ArmadaPortal/page/Portal/ArmadaEspannola/cienciaobservatorio/prefLang-es/06Hora--00Hora).
- [RFC 3826 — AES en USM](https://www.rfc-editor.org/rfc/rfc3826).
- [Datadog — Application Performance Monitoring](https://docs.datadoghq.com/tracing/).
- [Jamf Now — Gestión de dispositivos Apple](https://learn.jamf.com/r/en-US/jamf-now-documentation/About_Jamf_Now).
