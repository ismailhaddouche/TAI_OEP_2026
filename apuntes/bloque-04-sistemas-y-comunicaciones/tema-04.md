# Tema 4. Administración de redes de área local. Gestión de usuarios. Gestión de dispositivos. Monitorización y control de tráfico.

**Bloque IV. Sistemas y comunicaciones**

## 1. Administración de redes de área local

### 1.1. Funciones de administración

Una <u>red de área local (LAN, Local Area Network)</u> interconecta dispositivos en un ámbito limitado. Su administración abarca configuración, inventario, disponibilidad, rendimiento y seguridad.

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

Una VLAN delimita un dominio de difusión de capa 2. En la gestión de un switch se asignan las VLAN a los puertos de acceso y se comprueba cuáles admite cada enlace troncal. El [etiquetado IEEE 802.1Q y la VLAN nativa](tema-10.md#71-vlan-ieee-8021q) explican cómo se identifican las tramas en el troncal.

IPAM (IP Address Management): gestión centralizada de direcciones.

### 1.3. Configuración IP de los equipos

| Parámetro | Función |
| --- | --- |
| Dirección IP | Identificación lógica de la interfaz. |
| Prefijo o máscara | Delimitación de la red directamente conectada. |
| Puerta de enlace | Siguiente salto para destinos sin ruta más específica. |
| Servidores DNS | Resolución de nombres. |
| Sufijo DNS | Complemento de nombres no cualificados según configuración. |

IPv6: SLAAC autoconfigura mediante anuncios de router; DHCPv6 asigna direcciones o parámetros. La puerta de enlace se aprende normalmente mediante anuncios de router.

## 2. Servicios de red

### 2.1. DHCP

DHCP (Dynamic Host Configuration Protocol) proporciona parámetros de red mediante concesiones. En IPv4 utiliza UDP 67 en servidor y UDP 68 en cliente.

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
| Ámbito | Conjunto de direcciones y parámetros para una subred. |
| Exclusión | Dirección o intervalo no asignable dinámicamente. |
| Reserva | Asignación asociada a una identidad de cliente. |
| Concesión | Asignación válida durante un tiempo determinado. |
| Relay | Reenvío de mensajes entre subredes y servidor. En Cisco IOS, `ip helper-address` reenvía determinadas difusiones UDP, incluido DHCP, a un servidor. |

El intercambio DORA de DHCPv4 comienza cuando el cliente busca servidores (DISCOVER), recibe una oferta (OFFER), solicita la configuración elegida (REQUEST) y recibe su confirmación (ACK). T1 marca el inicio de la renovación con el servidor original, normalmente al 50 % de la concesión. T2 marca el inicio de la revinculación con cualquier servidor disponible, normalmente al 87,5 %. DHCPNAK rechaza una solicitud; DHCPDECLINE informa de que la dirección ofrecida parece estar ocupada.

| Opción DHCPv4 | Información |
| --- | --- |
| 1 | Máscara de subred. |
| 3 | Routers. |
| 6 | Servidores DNS. |
| 15 | Nombre de dominio. |
| 51 | Duración de concesión. |

DHCPv6 utiliza UDP 546 en el cliente y 547 en el servidor o relay. Windows Server DHCP y Kea son implementaciones de servidor. El [filtrado de mensajes DHCP](#43-administración-de-switches) se aplica en los switches de la red.

### 2.2. DNS

DNS (Domain Name System): resolución de nombres, UDP y TCP 53; TCP no se limita a transferencias de zona.

| Elemento | Función |
| --- | --- |
| Resolver | Solicita resolución para aplicaciones. |
| Servidor recursivo | Obtiene respuestas en nombre del cliente y mantiene caché. |
| Servidor autoritativo | Responde con datos de zonas bajo su autoridad. |
| Zona primaria | Fuente editable de datos de zona según arquitectura. |
| Zona secundaria | Copia obtenida mediante transferencia. |
| Forwarder | Servidor al que se remiten consultas. |

| Registro | Función |
| --- | --- |
| A / AAAA | Dirección IPv4 / IPv6. |
| PTR | Resolución inversa. |
| CNAME | Alias. |
| NS | Servidor autoritativo. |
| SOA | Parámetros administrativos de zona. |
| SRV | Localización de servicios, fundamental en Active Directory. |
| MX | Servidores receptores de correo de un dominio y sus preferencias. |
| TXT | Información textual y políticas. |

TTL (Time To Live): tiempo de caché. AXFR: transferencia completa; IXFR: incremental.

BIND, Unbound y Windows DNS Server son productos DNS. DNSSEC autentica datos, no cifra; DoT y DoH protegen el transporte mediante TLS y HTTPS.

![Jerarquía conceptual DNS desde raíz y TLD hasta example.org y www.example.org, distinguiendo nombres de zonas.](../../recursos/imagenes/dns-jerarquia-nombres.svg)

### 2.3. Otros servicios de infraestructura

| Servicio | Aplicación administrativa |
| --- | --- |
| NTP (Network Time Protocol) | Sincronización horaria, normalmente UDP 123. El Real Instituto y Observatorio de la Armada mantiene la escala UTC(ROA), base de la hora legal española, y ofrece sincronización mediante NTP (por ejemplo, `hora.roa.es`). |
| SMB (Server Message Block) | Compartición de archivos e impresoras, habitualmente TCP 445. |
| NFS (Network File System) | Acceso a archivos en red; NFSv4 utiliza habitualmente TCP 2049. |
| SSH (Secure Shell) | Administración remota cifrada, normalmente TCP 22. |
| IPP (Internet Printing Protocol) | Gestión e impresión en red, habitualmente TCP 631. |
| VoIP (Voice over IP) | Telefonía sobre IP; SIP (Session Initiation Protocol) establece sesiones y RTP (Real-time Transport Protocol) transporta habitualmente medios. |

Asterisk es una PBX (Private Branch Exchange) IP; SIP establece sesiones y RTP transporta medios.

NTP facilita Kerberos y correlación de registros. Los permisos de compartición y de archivos se evalúan conjuntamente.

## 3. Gestión de usuarios

### 3.1. Identidad y control de acceso

AAA: Authentication (identidad), Authorization (permisos) y Accounting (registro o contabilización).

| Elemento | Función |
| --- | --- |
| Cuenta | Identidad de usuario, equipo o servicio. |
| Grupo | Agrupación para asignación de permisos. |
| Rol | Conjunto de funciones y privilegios. |
| ACL (Access Control List) | Lista de reglas de acceso a un recurso. |
| MFA (Multi-Factor Authentication) | Autenticación mediante factores de categorías diferentes. |

RBAC: permisos por roles. ABAC: permisos por atributos. Mínimo privilegio: solo derechos necesarios.

Ciclo de identidad: alta, modificación, baja y revisión de privilegios. Separar cuentas administrativas de las ordinarias.

### 3.2. Active Directory Domain Services

AD DS (Active Directory Domain Services): directorio de dominio Windows Server; identidades, objetos, autenticación y políticas.

| Componente | Función |
| --- | --- |
| Bosque | Conjunto de dominios que comparten esquema y configuración; frontera de seguridad de AD DS. |
| Árbol | Dominios con espacio de nombres DNS contiguo. |
| Dominio | Partición administrativa y de replicación de objetos. |
| OU (Organizational Unit) | Contenedor para delegación y aplicación de políticas. |
| DC (Domain Controller) | Controlador que aloja el directorio y presta servicios de dominio. |
| Catálogo global | Búsqueda de objetos del bosque mediante atributos parciales de otros dominios. |
| Sitio | Representación de conectividad física mediante subredes. |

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

AD DS utiliza LDAP (TCP 389, LDAPS TCP 636), Kerberos (tickets, TCP/UDP 88) y DNS (localización de servicios). StartTLS protege LDAP sobre 389.

#### 3.2.1. Roles FSMO

FSMO (Flexible Single Master Operations): cinco roles, 2 por bosque y 3 por dominio.

| Ámbito | Rol | Función |
| --- | --- | --- |
| Bosque | Schema Master | Cambios del esquema. |
| Bosque | Domain Naming Master | Altas y bajas de dominios. |
| Dominio | RID Master | Distribución de bloques de identificadores relativos. |
| Dominio | PDC Emulator | Funciones de tiempo, contraseñas y compatibilidad. |
| Dominio | Infrastructure Master | Actualización de referencias entre dominios. |

Replicación ordinaria multimáster entre controladores escribibles. RODC: controlador de dominio de solo lectura.

#### 3.2.2. Grupos y políticas

Los grupos de seguridad permiten asignar permisos a sus miembros. Los de distribución se utilizan para listas de correo. Active Directory distingue grupos globales, que incorporan principalmente identidades del propio dominio, locales de dominio, a los que se asignan permisos sobre recursos de su dominio, y universales, que agrupan identidades de distintos dominios del bosque. En la estrategia AGDLP (Accounts, Global groups, Domain Local groups, Permissions), las cuentas se incorporan a grupos globales, estos a grupos locales de dominio y los permisos sobre los recursos se asignan a estos últimos.

Un objeto de directiva de grupo (GPO) contiene configuraciones de usuario y equipo. Las GPO de dominio pueden vincularse a sitios, dominios y unidades organizativas (OU). El orden ordinario de procesamiento es **LSDOU**: directiva local, sitio, dominio y unidad organizativa. Dentro de las OU se procesa antes la de nivel superior. Si dos directivas aplicables configuran el mismo parámetro de forma incompatible, normalmente prevalece la última. Los vínculos forzados y el bloqueo de herencia pueden alterar el resultado.

FGPP (Fine-Grained Password Policies) se representan mediante PSO (Password Settings Objects). Se asignan a usuarios y grupos globales de seguridad, no directamente a OU. La asignación directa a usuario prevalece sobre grupos. Entre PSO del mismo nivel, se elige el menor valor de msDS-PasswordSettingsPrecedence (en empate, menor `objectGUID`). `msDS-ResultantPSO` identifica el PSO efectivo; si no existe se aplica la política del dominio.

ADUC (`dsa.msc`): usuarios y equipos. ADAC (`dsac.exe`): centro de administración y PSO. En un DC se administran cuentas del directorio, no una SAM local independiente.

| Comando | Función |
| --- | --- |
| `gpupdate /force` | Solicitar actualización de políticas. |
| `gpresult /r` | Mostrar resultado de políticas aplicadas. |
| `dsquery` / `dsget` | Consultar objetos y atributos del directorio. |
| `dsadd` / `dsmod` / `dsmove` / `dsrm` | Crear, modificar, mover y eliminar objetos del directorio. |
| `ntdsutil` | Administrar el almacenamiento y otros componentes de AD DS. |
| `netdom query fsmo` | Consultar los titulares de los roles FSMO. |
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

Linux integra identidades mediante LDAP, Kerberos, SSSD, Samba o FreeIPA.

| Componente | Función |
| --- | --- |
| NSS (Name Service Switch) | Resolución de identidades y otros nombres según fuentes configuradas. |
| PAM (Pluggable Authentication Modules) | Módulos para autenticación y gestión de sesiones. |
| SSSD | Integración y caché de identidades de servicios remotos. |
| Samba | Servicios SMB e integración con dominios; puede actuar como DC compatible con AD. |

| Comando | Función |
| --- | --- |
| `id usuario` | Identificadores y grupos. |
| `getent passwd usuario` | Consulta de identidad mediante NSS. |
| `getent group soporte` | Consulta de grupo. |
| `klist` | Consulta de tickets Kerberos. |
| `realm list` | Dominios configurados mediante realmd, si está instalado. |

### 3.4. Directorios LDAP

LDAPv3: acceso a directorios basado en X.500; codificación BER de ASN.1.

#### 3.4.1. Estructura y esquema

DIT (Directory Information Tree): árbol de entradas con atributos definidos en esquema.

| Elemento | Significado |
| --- | --- |
| DN (Distinguished Name) | Nombre distinguido que identifica una entrada en el árbol. |
| RDN (Relative Distinguished Name) | Nombre relativo respecto de la entrada superior. |
| dc (domainComponent) | Componente de dominio. |
| ou (organizationalUnitName) | Nombre de unidad organizativa. |
| cn (commonName) | Nombre común. |
| objectClass | Clases de objeto que determinan atributos obligatorios y permitidos. |

Ejemplo DN: `cn=Ana Ruiz,ou=personas,dc=example,dc=org`. Clases de objeto: abstractas, estructurales y auxiliares.

#### 3.4.2. Operaciones y búsquedas

| Operación | Función |
| --- | --- |
| Bind / Unbind | Establecer identidad de autenticación y finalizar la sesión LDAP. |
| Search | Buscar entradas y recuperar atributos. |
| Compare | Comprobar un valor de atributo. |
| Add / Delete | Crear o eliminar entradas. |
| Modify | Modificar atributos. |
| Modify DN | Renombrar o mover una entrada cuando se permite. |
| Abandon | Solicitar abandono de una operación. |
| Extended | Operaciones ampliadas, como StartTLS. |

URL: `ldap://host:port/dn?attributes?scope?filter?extensions`. Ámbitos `base` (entrada), `one` (hijos directos), `sub` (entrada y descendientes). Filtro: `(&(objectClass=person)(cn=Ana*))`.

Bind simple o SASL (Simple Authentication and Security Layer); proteger contraseñas mediante TLS.

#### 3.4.3. LDIF y herramientas

LDIF (LDAP Data Interchange Format): representación textual de entradas y cambios; campos dn, changetype, objectClass y atributos.

| Comando u opción | Función |
| --- | --- |
| `ldapsearch` | Buscar entradas. |
| `ldapadd` / `ldapmodify` / `ldapdelete` | Añadir, modificar y eliminar. |
| `-H` | URI del servidor LDAP. |
| `-ZZ` | Exige que StartTLS tenga éxito. |
| `-x` | Autenticación simple. |
| `-D` / `-W` | DN de autenticación / solicita contraseña. |
| `-b` / `-s` | Base y ámbito de búsqueda (base, one, sub). |

OpenLDAP, Apache Directory Server y Red Hat Directory Server: servidores LDAP. JNDI: acceso Java a servicios de nombres y directorio.

### 3.5. Control de acceso a la red

IEEE 802.1X: control de acceso basado en puerto; suplicante, autenticador y servidor de autenticación. EAP (Extensible Authentication Protocol) transporta métodos; RADIUS comunica autenticador y servidor.

RADIUS: UDP 1812 autenticación, 1813 contabilización. TACACS+: TCP 49, administración de equipos. NAC (Network Access Control) combina identidad, estado y política. EAP-TLS utiliza certificados.

## 4. Gestión de dispositivos

### 4.1. Inventario y configuración

Inventario: dirección, ubicación, modelo, versión, interfaces, VLAN y responsable. CMDB (Configuration Management Database): elementos de configuración y relaciones.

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
| Consola local | Configuración inicial y recuperación. |
| SSH | Acceso remoto a consola. |
| HTTPS | Interfaz web de gestión. |
| SNMP | Consulta, notificaciones y determinadas modificaciones. |
| NETCONF | Gestión estructurada de configuración, habitualmente sobre SSH. |
| RESTCONF | Acceso HTTP a datos modelados mediante YANG. |

YANG modela datos de configuración y estado; Ansible automatiza configuraciones.

### 4.3. Administración de switches

| Función | Finalidad |
| --- | --- |
| VLAN | Segmentación lógica. |
| STP / RSTP | Prevención de bucles de capa 2 mediante Spanning Tree Protocol y Rapid STP. |
| LACP (Link Aggregation Control Protocol) | Negociación de agregación de enlaces. |
| Port security | Restricción de direcciones MAC según capacidades del equipo. Sticky incorpora MAC aprendidas a configuración en ejecución. |
| DHCP snooping | Filtra mensajes DHCP según la confianza del puerto y puede mantener una tabla de asociaciones IP–MAC obtenidas de concesiones válidas. |
| Dynamic ARP Inspection (DAI) | Verifica asociaciones IP–MAC anunciadas en mensajes ARP mediante información de confianza, como la tabla de DHCP snooping. |
| SPAN (Switched Port Analyzer) | Copia de tráfico hacia un puerto de monitorización. |

| Comando Cisco IOS | Función |
| --- | --- |
| `show interfaces status` | Estado de interfaces. |
| `show vlan brief` | VLAN y puertos. |
| `show interfaces trunk` | Troncal, VLAN nativa y VLAN permitidas. |
| `show mac address-table` | Tabla MAC. |
| `show spanning-tree` | Estado de STP. |
| `show etherchannel summary` | Grupos de agregación, estado y puertos miembros. |

Sintaxis dependiente del fabricante. Transmisión y conmutación: temas 6 y 10.

### 4.4. Gestión de puestos y periféricos

MDM (Mobile Device Management): gestión de móviles. UEM (Unified Endpoint Management): gestión unificada de distintos puestos; inventario, políticas, aplicaciones y cumplimiento.

Microsoft Intune y Configuration Manager administran puestos; servidores de impresión centralizan colas y permisos.

## 5. Monitorización de redes

### 5.1. Indicadores y métodos

La <u>monitorización</u> recoge estado, rendimiento y eventos. Activa: genera sondas; pasiva: observa tráfico o telemetría existente.

| Indicador | Significado |
| --- | --- |
| Disponibilidad | Proporción de tiempo en que el servicio cumple la condición definida. |
| Latencia | Tiempo de tránsito o respuesta. |
| RTT (Round-Trip Time) | Tiempo de ida y vuelta. |
| Jitter | Variación del retardo. |
| Throughput | Tasa efectiva de transferencia. |
| Goodput | Tasa de datos útiles, excluyendo sobrecarga y retransmisiones. |
| Pérdida | Proporción de paquetes no recibidos. |
| Utilización | Fracción de capacidad empleada. |
| Errores y descartes | Fallos de transmisión o paquetes descartados por distintas causas. |

Utilización = tasa observada / capacidad de enlace × 100.

### 5.2. SNMP

SNMP (Simple Network Management Protocol): gestor, agente, MIB (Management Information Base) y OID (Object Identifier). Puertos UDP 161 (consultas) y 162 (notificaciones).

| Operación | Función |
| --- | --- |
| GET | Obtener valores. |
| GETNEXT | Obtener siguiente objeto en orden lexicográfico. |
| GETBULK | Recuperar sucesores lexicográficos en lotes, desde SNMPv2. |
| SET | Modificar objetos escribibles. |
| TRAP | Notificación sin confirmación de aplicación. |
| INFORM | Notificación con confirmación. |

| Versión | Seguridad |
| --- | --- |
| SNMPv1 | Comunidades, sin protección criptográfica propia. |
| SNMPv2c | Comunidades y mejoras de operaciones y contadores. |
| SNMPv3 | Modelo de seguridad con autenticación y privacidad configurables. |

SNMPv3 USM (User-based Security Model) define tres niveles. RFC 3826: AES-128 en modo CFB para privacidad.

| Nivel USM | Autenticación e integridad | Cifrado |
| --- | --- | --- |
| noAuthNoPriv | No | No |
| authNoPriv | Sí | No |
| authPriv | Sí | Sí |

VACM (View-based Access Control Model): limita objetos y operaciones accesibles. USM protege mensajes; no determina permisos sobre objetos.

IF-MIB proporciona información de interfaces y contadores, incluidos contadores de alta capacidad.

#### 5.2.1. SMI, MIB y árbol de identificadores

SMI (Structure of Management Information): reglas de definición de objetos mediante ASN.1. MIB: módulo de definiciones, no necesariamente base física.

| Especificación | Contenido |
| --- | --- |
| RFC 1155 | SMI original. |
| RFC 1156 | MIB-I histórica. |
| RFC 1157 | SNMPv1. |
| RFC 1213 | MIB-II histórica. |
| RFC 2578 | SMIv2: tipos, OBJECT-TYPE y NOTIFICATION-TYPE. |
| RFC 3416 | Operaciones del protocolo SNMPv2. |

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
| Integer32 | Entero con signo de 32 bits. |
| Counter32 / Counter64 | Contador creciente con retorno a cero al desbordarse. |
| Gauge32 | Valor no negativo que puede aumentar o disminuir. |
| TimeTicks | Tiempo en centésimas de segundo. |
| IpAddress | Dirección IPv4. |
| OCTET STRING | Secuencia de octetos. |
| OBJECT IDENTIFIER | Identificador de objeto. |
| Opaque | Encapsulación de datos por compatibilidad. |

OBJECT-TYPE: sintaxis, acceso, estado, descripción y OID. SMIv2 utiliza MAX-ACCESS y STATUS; varbind asocia OID y valor o excepción.

#### 5.2.2. Operaciones y herramientas

GETBULK recupera sucesores en lotes, no necesariamente una rama completa. REPORT: procesamiento y seguridad, especialmente SNMPv3.

AgentX (Agent Extensibility Protocol): agente principal y subagentes. Net-SNMP: `snmpd`; configuración `/etc/snmp/snmpd.conf` y opciones generales `/etc/snmp/snmp.conf`.

| Herramienta | Función |
| --- | --- |
| `snmpget` | Consulta de una instancia concreta. |
| `snmpwalk` | Recorrido de sucesores mediante GETNEXT. |
| `snmpbulkwalk` | Recorrido mediante GETBULK. |
| `snmpset` | Modificación de objetos autorizados. |
| `snmptranslate` | Traducción entre nombres simbólicos y OID numéricos. |
| `snmptrapd` | Recepción de notificaciones. |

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

Syslog: eventos a colectores. RFC 5424: formato estructurado; UDP 514 habitual, TCP 6514 sobre TLS.

| Severidad | Nombre |
| --- | --- |
| 0 | Emergency |
| 1 | Alert |
| 2 | Critical |
| 3 | Error |
| 4 | Warning |
| 5 | Notice |
| 6 | Informational |
| 7 | Debug |

Prioridad = facility × 8 + severity.

| Tecnología | Función |
| --- | --- |
| NetFlow | Exportación de información agregada de flujos. |
| IPFIX (IP Flow Information Export) | Estándar de exportación de información de flujos IP. |
| sFlow | Muestreo de paquetes y contadores. |
| Streaming telemetry | Envío continuo o por cambios de datos de estado. |

Flujos: direcciones, puertos, protocolo, contadores y tiempos; no equivalen a captura completa.

### 5.4. Plataformas de supervisión

| Herramienta | Aplicación |
| --- | --- |
| Zabbix | Monitorización mediante agentes, SNMP y comprobaciones. |
| Nagios / Icinga | Comprobaciones y alertas de servicios. NRPE permite a Nagios ejecutar comprobaciones definidas en equipos remotos. |
| Checkmk (Check_MK) | Monitorización de infraestructura y servicios mediante agentes y otros mecanismos. |
| Nagstamon | Visualización de estados y alertas procedentes de sistemas de monitorización. |
| HP OpenView | Familia histórica de herramientas de gestión y monitorización de sistemas y redes. |
| LibreNMS / OpenNMS | Descubrimiento y supervisión de redes. |
| Cacti | Recogida y representación histórica de métricas. |
| Pandora FMS | Monitorización de infraestructura y servicios. |
| PRTG | Supervisión mediante sensores. |
| Prometheus | Recogida de métricas y reglas de alerta. |
| Grafana | Visualización de datos de diversas fuentes. |

Línea base: comportamiento habitual; umbrales y correlación reducen falsas alarmas.

## 6. Control y análisis de tráfico

### 6.1. Captura y diagnóstico

Wireshark: análisis gráfico de paquetes. tcpdump: captura desde consola. SPAN/TAP: copia de tráfico. Filtro de captura: antes de almacenar; filtro de visualización: sobre paquetes capturados. Promiscuo: tramas recibidas incluso con otra MAC; monitor Wi-Fi: tramas de radio del canal.

| Comando u opción | Función |
| --- | --- |
| `tcpdump -i` | Selecciona interfaz. |
| `-nn` | Evita resolución de nombres y servicios. |
| `-c` | Limita número de paquetes. |
| `-w` / `-r` | Guarda / lee captura. |
| `host` / `port` | Filtra por equipo / puerto. |
| `ip addr show dev eth0` / `ifconfig eth0` | Consulta interfaz Linux. |
| `nagios -v` | Valida archivo de configuración Nagios. |

Wireshark: filtro de visualización `dns` identifica DNS reconocido. Capturar únicamente tráfico autorizado.

### 6.2. Calidad de servicio

QoS (Quality of Service) agrupa mecanismos para gestionar tráfico cuando existen recursos limitados.

| Mecanismo | Función |
| --- | --- |
| Clasificación | Identificar clases de tráfico. |
| Marcado | Asociar una prioridad o clase. |
| Traffic policing | Limitar tasa mediante descarte o remarcado del exceso. |
| Traffic shaping | Retardar tráfico mediante colas para ajustar tasa. |
| Scheduling | Seleccionar el orden de transmisión. |
| Gestión de congestión | Controlar ocupación de colas y descartes. |

DiffServ: DSCP de 6 bits en IP. IEEE 802.1Q: PCP de 3 bits en etiqueta VLAN.

FIFO: orden de llegada. Prioridad estricta: riesgo de inanición; ponderada: reparto de capacidad. QoS no aumenta ancho de banda físico.

### 6.3. Filtrado y limitación

ACL: permite o deniega tráfico por direcciones, protocolos y puertos; una ACL sin estado no equivale a firewall stateful.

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

iproute2 sustituye a utilidades históricas `ifconfig` y `route`. Ausencia de ICMP no prueba caída de equipo. Netcat: `-v` información detallada, `-z` prueba de conexión sin datos de aplicación.

### 7.2. Procedimiento de diagnóstico

Diagnóstico: enlace → dirección y ruta → DNS → puerto y servicio → registros. Confirmar con prueba del servicio, no solo ping.

### 7.3. Mantenimiento y continuidad

Mantenimiento: capacidad, firmware, copias de configuración, restauración, redundancia y accesos; ventana de cambio y reversión.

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
