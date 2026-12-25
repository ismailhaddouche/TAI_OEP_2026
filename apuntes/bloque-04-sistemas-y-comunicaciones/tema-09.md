# Tema 9. Seguridad y protección en redes de comunicaciones. Seguridad perimetral. Acceso remoto seguro a redes. Redes privadas virtuales (VPN). Seguridad en el puesto del usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Seguridad de las redes de comunicaciones

### 1.1. Objetivos y principios

<mark>La <u>seguridad de red</u> protege comunicaciones, dispositivos y servicios: confidencialidad, integridad, disponibilidad, autenticidad y trazabilidad.</mark>

Defensa en profundidad: controles complementarios. Mínimo privilegio: limita permisos. Segmentación: reduce alcance del incidente.

| Control | Ejemplos |
| --- | --- |
| Preventivo | Cortafuegos, autenticación, cifrado, segmentación. |
| Detectivo | IDS, registros, monitorización de tráfico. |
| Correctivo | Aislamiento, recuperación, revocación de credenciales. |

### 1.2. Amenazas específicas de red

<mark>Eavesdropping: escucha no autorizada</mark>. <mark>MAC spoofing: suplantación de dirección MAC</mark>. <mark>DNS sinkholing: resolución de dominios maliciosos a destinos controlados para bloquear o detectar tráfico</mark>.

| Amenaza | Descripción | Protección |
| --- | --- | --- |
| <mark>Escucha pasiva</mark> | <mark>Captura no autorizada de comunicaciones.</mark> | <mark>Cifrado y control de acceso.</mark> |
| <mark>Spoofing</mark> | <mark>Suplantación de direcciones o identidades.</mark> | <mark>Validación de origen y autenticación.</mark> |
| <mark>MitM (Man-in-the-Middle)</mark> | <mark>Interposición entre interlocutores.</mark> | <mark>Autenticación criptográfica de extremos.</mark> |
| <mark>ARP poisoning</mark> | <mark>Manipulación de asociaciones IPv4-MAC.</mark> | <mark>[Dynamic ARP Inspection](tema-04.md#43-administración-de-switches).</mark> |
| <mark>DHCP spoofing</mark> | <mark>Servidor DHCP no autorizado.</mark> | <mark>[DHCP snooping](tema-04.md#43-administración-de-switches).</mark> |
| <mark>DNS poisoning</mark> | <mark>Alteración de respuestas o caché DNS.</mark> | <mark>DNSSEC y protección del resolvedor.</mark> |
| <mark>DoS / DDoS</mark> | <mark>Agotamiento de recursos desde uno o varios orígenes.</mark> | <mark>Limitación, filtrado y mitigación distribuida.</mark> |
| <mark>Secuestro de sesión</mark> | <mark>Uso indebido de identificadores de sesión.</mark> | <mark>TLS, gestión segura de tokens y sesiones.</mark> |
| <mark>Movimiento lateral</mark> | <mark>Propagación desde un equipo comprometido.</mark> | <mark>Segmentación, mínimo privilegio y EDR.</mark> |
| <mark>Secuestro BGP</mark> | <mark>Anuncios de rutas no autorizados.</mark> | <mark>Filtrado y validación de origen RPKI.</mark> |

RPKI (Resource Public Key Infrastructure): valida origen de prefijos mediante ROA (Route Origin Authorization), que autoriza un AS a originar un prefijo. ROV (Route Origin Validation): clasifica anuncios como válidos, inválidos o no encontrados según los datos disponibles. No valida todo AS_PATH.

CVE: vulnerabilidad identificada; CWE: tipo de debilidad; día cero: no se define por publicación de CVE.

### 1.3. Protección por capas

| Capa | Mecanismos |
| --- | --- |
| <mark>Acceso</mark> | <mark>IEEE 802.1X, MACsec, protección de puertos.</mark> |
| <mark>Red</mark> | <mark>ACL, IPsec, filtrado antispoofing.</mark> |
| <mark>Transporte y aplicación</mark> | <mark>TLS, SSH, proxies y WAF.</mark> |
| <mark>Gestión</mark> | <mark>SSH, SNMPv3, autenticación multifactor y redes de administración.</mark> |

<mark>MACsec (IEEE 802.1AE): integridad y autenticidad de tramas Ethernet; con cifrado, confidencialidad de las tramas protegidas. IPsec: paquetes IP. TLS: comunicaciones de aplicaciones.</mark>

| Escenario | Mecanismo y alcance |
| --- | --- |
| <mark>Proteger un enlace Ethernet entre equipos compatibles</mark> | <mark>MACsec, en la capa de enlace.</mark> |
| <mark>Interconectar dos redes mediante una VPN de capa IP</mark> | <mark>IPsec en modo túnel, con pasarelas y políticas adecuadas.</mark> |
| <mark>Proteger el intercambio de un navegador con un servidor web</mark> | <mark>HTTPS mediante TLS.</mark> |
| <mark>Acceso remoto a una consola de administración</mark> | <mark>SSH con autenticación y verificación de identidad del servidor.</mark> |

Las protecciones pueden combinarse; cada una termina en sus respectivos extremos.

## 2. Seguridad perimetral

### 2.1. Arquitectura y zonas de seguridad

<mark>Perímetro: puntos de comunicación entre zonas de distinta confianza. DMZ (Demilitarized Zone): aloja servicios publicados con acceso restringido a la red interna.</mark>

**Arquitectura perimetral segmentada**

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
    A["Internet"] --> B["Cortafuegos perimetral"]
    B --> C["DMZ"]
    B --> D["Red interna"]
    C --> E["Proxy inverso y servicios públicos"]
    D --> F["Usuarios"]
    D --> G["Servidores internos"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class B principal;
    class C,D categoria;
    class A,E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

La DMZ requiere filtrado; no es una zona sin protección.

Portal cautivo: restringe acceso hasta interacción del usuario. CAPPORT (RFC 8952): arquitectura de portales cautivos; no cifra enlace ni sustituye 802.1X/TLS.

#### 2.1.1. Arquitecturas clásicas de referencia

| Arquitectura | Organización |
| --- | --- |
| <mark>Screening router</mark> | <mark>Router con filtrado entre red externa e interna.</mark> |
| <mark>Screened host</mark> | <mark>Router de filtrado y host bastión accesible mediante reglas específicas.</mark> |
| <mark>Dual-homed host</mark> | <mark>Bastión con dos interfaces; en su configuración clásica no reenvía paquetes directamente y actúa como intermediario.</mark> |
| <mark>Screened subnet</mark> | <mark>Subred perimetral o DMZ separada de la red interna y externa mediante políticas de filtrado.</mark> |

NAT/PAT: opcionales, no requisitos de DMZ.

![Dos disposiciones de DMZ: cortafuegos de tres interfaces y dos cortafuegos con DMZ intermedia.](../../recursos/imagenes/dmz-cortafuegos-arquitecturas.svg)

### 2.2. Cortafuegos

<mark>Un <u>cortafuegos</u> (firewall) aplica políticas de comunicación entre redes o equipos.</mark>

| Tipo | Características |
| --- | --- |
| <mark>Filtrado de paquetes</mark> | <mark>Examina direcciones, protocolos y puertos.</mark> |
| <mark>Stateful inspection</mark> | <mark>Mantiene información del estado de conexiones.</mark> |
| <mark>Circuit-level gateway</mark> | <mark>Intermedia conexiones y controla su establecimiento sin inspección completa de la aplicación.</mark> |
| <mark>Proxy de aplicación</mark> | <mark>Intermedia comunicaciones de aplicación.</mark> |
| <mark>NGFW (Next-Generation Firewall)</mark> | <mark>Integra identificación de aplicaciones y funciones avanzadas según producto.</mark> |
| <mark>UTM (Unified Threat Management)</mark> | <mark>Integra funciones como cortafuegos, antimalware e IPS en una solución.</mark> |
| <mark>WAF (Web Application Firewall)</mark> | <mark>Inspecciona tráfico HTTP y protege aplicaciones web frente a determinados ataques.</mark> |
| <mark>Cortafuegos de host</mark> | <mark>Controla comunicaciones de un equipo concreto.</mark> |

ACL (Access Control List): reglas según origen, destino, protocolo, puerto, interfaz, dirección y estado. Orden dependiente de plataforma.

En una política de primer resultado se aplica la primera regla coincidente. Denegación predeterminada: bloquear lo no autorizado. NAT no sustituye al cortafuegos.

#### 2.2.1. Filtrado en Linux

Netfilter: infraestructura del núcleo Linux. Conntrack: seguimiento de conexiones. nftables: sistema moderno; `nft`: herramienta. iptables: interfaz histórica, puede usar backend nftables. firewalld y UFW (Uncomplicated Firewall): administración simplificada.

| Herramienta | Función |
| --- | --- |
| <mark>`nft list ruleset`</mark> | <mark>Consultar reglas nftables.</mark> |
| <mark>`iptables -S`</mark> | <mark>Muestra especificaciones de reglas (tabla filter por defecto).</mark> |
| <mark>`iptables -L -n -v`</mark> | <mark>Lista reglas, direcciones numéricas y contadores detallados.</mark> |
| <mark>`iptables --flush` / `-F`</mark> | <mark>Vacía reglas de cadena o tabla indicada; no cambia política predeterminada.</mark> |
| <mark>`iptables-save` / `iptables-restore`</mark> | <mark>Exporta / restaura reglas.</mark> |
| <mark>`nft list tables`</mark> | <mark>Enumera tablas nftables.</mark> |
| <mark>`firewall-cmd --list-all`</mark> | <mark>Consultar configuración de la zona predeterminada de firewalld.</mark> |
| <mark>`firewall-cmd --zone=public --list-services`</mark> | <mark>Mostrar servicios habilitados en la zona public en ejecución.</mark> |
| <mark>`firewall-cmd --zone=public --list-ports`</mark> | <mark>Mostrar puertos abiertos explícitamente en esa zona.</mark> |
| <mark>`firewall-cmd --permanent --zone=public --list-all`</mark> | <mark>Consultar configuración persistente; puede diferir de la activa.</mark> |
| <mark>`ufw status verbose`</mark> | <mark>Estado y reglas UFW.</mark> |
| <mark>`ufw status numbered`</mark> | <mark>Reglas numeradas.</mark> |

Opciones firewalld: `--permanent` selecciona configuración persistente; sin ella, normalmente configuración en ejecución. `--reload` carga la persistente; `--add-rich-rule` añade regla enriquecida; `--list-rich-rules` las consulta.

`net.ipv4.conf.all.rp_filter`: validación inversa IPv4. 0 desactivado; 1 estricto (mejor ruta inversa por interfaz receptora); 2 flexible (origen alcanzable por alguna interfaz). `ip_forward`: reenvío, no validación inversa.

Windows: `netsh advfirewall` administra cortafuegos. `set allprofiles state on` activa todos los perfiles; `currentprofile` limita al actual; `firewall add rule` crea regla; `firewall show rule` consulta. PowerShell: `Get-NetFirewallProfile`, `Get-NetFirewallRule`, `New-NetFirewallRule`.

### 2.3. Proxies y protección de aplicaciones

El <u>proxy directo</u> actúa delante de los clientes: por ejemplo, tramita la salida a Internet de los equipos de una oficina. El <mark><u>proxy inverso</u> actúa delante de los servidores</mark>: <mark>recibe peticiones al portal publicado y las envía al servidor que corresponda</mark>. La diferencia es a quién representa el intermediario.

<mark>Squid es un ejemplo de proxy directo</mark>; <mark>Nginx y HAProxy pueden actuar como proxies inversos</mark>; <mark>Varnish se orienta a caché HTTP</mark>. <mark>ModSecurity es un motor WAF</mark> que puede utilizar reglas <mark>OWASP Core Rule Set</mark>.

| Elemento | Función |
| --- | --- |
| <mark>Proxy directo</mark> | <mark>Intermedia accesos de clientes a servicios externos.</mark> |
| <mark>Proxy inverso</mark> | <mark>Intermedia accesos a servidores publicados.</mark> |
| <mark>SWG (Secure Web Gateway)</mark> | <mark>Aplica políticas de navegación y filtrado web.</mark> |
| <mark>Bastión</mark> | <mark>Equipo endurecido para acceso controlado a otros sistemas.</mark> |
| <mark>Pasarela de correo</mark> | <mark>Filtra correo y adjuntos según políticas.</mark> |

Inspección TLS intermediaria: exige confianza específica, autorización y controles de privacidad.

### 2.4. IDS e IPS

<mark>IDS (Intrusion Detection System): detecta y alerta. IPS (Intrusion Prevention System): puede bloquear tráfico en línea.</mark>

| Clasificación | Características |
| --- | --- |
| <mark>NIDS / NIPS</mark> | <mark>Analiza comunicaciones de red.</mark> |
| <mark>HIDS / HIPS</mark> | <mark>Analiza actividad de un equipo.</mark> |
| <mark>Firmas</mark> | <mark>Identifica patrones conocidos.</mark> |
| <mark>Detección de anomalías</mark> | <mark>Detecta desviaciones de comportamiento esperado.</mark> |
| <mark>Análisis de protocolo</mark> | <mark>Identifica incumplimientos o usos sospechosos.</mark> |

<mark>Snort/Suricata: detección y prevención. Zeek: monitorización y análisis de red. Falso positivo: actividad legítima marcada como maliciosa; falso negativo: amenaza no detectada.</mark>

WIDS/WIPS: detección/prevención inalámbrica. NBA: análisis de comportamiento de red. OSSEC: HIDS; Tripwire/Samhain: integridad; Sagan: registros; Fail2ban: respuestas según registros. Bro: nombre histórico de Zeek.

Honeypot: recurso señuelo; honeynet: red de señuelos aislada y monitorizada.

![IDS pasivo recibe copia del tráfico y genera alerta, mientras el IPS está en el trayecto y puede bloquearlo.](../../recursos/imagenes/ids-ips-posicion.svg)

### 2.5. Segmentación y control de acceso

<mark>VLAN: dominio de difusión separado; VRF (Virtual Routing and Forwarding): tablas de rutas separadas. Microsegmentación: políticas por carga o servicio. VLAN no cifra.</mark>

NAC (Network Access Control): acceso por identidad y estado de dispositivo. IEEE 802.1X: suplicante, autenticador, servidor de autenticación (habitualmente RADIUS). EAP-TLS: certificados y autenticación mutua.

WPA3-Personal: SAE (Simultaneous Authentication of Equals); WPA3-Enterprise: 802.1X. WPA2: AES-CCMP según requisitos. WEP/TKIP: obsoletos. PMF (Protected Management Frames, IEEE 802.11w): protege determinadas tramas de gestión; obligatorio en WPA3.

KRACK (Key Reinstallation Attacks, 2017): reinstalación de claves en WPA/WPA2; actualizar clientes y AP.

WPS (Wi-Fi Protected Setup): incorporación por PIN, PBC (botón) u otros métodos según equipo; no cifra. Desactivar especialmente por riesgos del PIN.

## 3. Acceso remoto seguro

### 3.1. Requisitos y arquitectura

<mark>Acceso remoto: autenticar usuario y dispositivo cuando proceda, cifrar, limitar privilegios y registrar actividad.</mark>

La [autenticación multifactor](../bloque-01-organizacion-del-estado-y-administracion-electronica/tema-09.md#32-factores-y-niveles-de-autenticación) combina factores de categorías distintas. Con WebAuthn, la credencial se vincula al servicio para el que se registró. Esa vinculación protege la autenticación si el usuario llega a un sitio que intenta hacerse pasar por el portal de acceso remoto.

### 3.2. Tecnologías de acceso remoto

| Tecnología | Uso |
| --- | --- |
| <mark>SSH</mark> | <mark>Administración remota y túneles protegidos.</mark> |
| <mark>RDP mediante pasarela</mark> | <mark>Escritorios remotos sin exposición directa general del servicio.</mark> |
| <mark>VPN</mark> | <mark>Conectividad protegida entre equipos o redes.</mark> |
| <mark>ZTNA (Zero Trust Network Access)</mark> | <mark>Acceso contextual a aplicaciones o recursos autorizados.</mark> |
| <mark>Bastión / jump server</mark> | <mark>Punto controlado de administración.</mark> |
| <mark>VDI</mark> | <mark>Ejecución centralizada de escritorios virtuales.</mark> |

<mark>SSH: claves de host autentican servidor; claves públicas pueden autenticar usuario. SFTP sobre SSH, no FTPS.</mark>

#### 3.2.1. Autenticación y servicios AAA

<mark>AAA: autenticación, autorización y contabilización.</mark>

| Tecnología | Función |
| --- | --- |
| RADIUS | AAA de red/VPN; UDP 1812 autenticación, 1813 contabilización. |
| RadSec | RADIUS sobre TLS; TCP 2083 habitual. |
| TACACS+ | Administración de dispositivos, TCP 49, separación AAA; RFC 8907. |
| Diameter | Marco AAA extensible, utilizado en telecomunicaciones. |
| Kerberos | Autenticación mediante tickets; no constituye por sí solo un sistema AAA completo. |

PPP: PAP (Password Authentication Protocol) sin protección criptográfica propia; CHAP (Challenge Handshake Authentication Protocol), desafío/respuesta. EAP (Extensible Authentication Protocol, RFC 3748): marco de métodos; EAP-TLS usa certificados.

### 3.3. Confianza cero

<mark>Zero Trust (NIST SP 800-207): sin confianza implícita por ubicación o propiedad del equipo</mark>. <mark>Acceso por identidad, dispositivo, recurso, contexto y política; mínimo privilegio y reevaluación</mark>.

| Componente | Función |
| --- | --- |
| <mark>Policy Engine (PE)</mark> | <mark>Decide conceder, denegar o revocar acceso.</mark> |
| <mark>Policy Administrator (PA)</mark> | <mark>Establece o cierra la ruta de comunicación según decisión.</mark> |
| <mark>Policy Enforcement Point (PEP)</mark> | <mark>Aplica decisiones y controla conexiones al recurso.</mark> |
| <mark>Policy Decision Point (PDP)</mark> | <mark>Función de decisión integrada por PE y PA.</mark> |

NIST SP 800-207A aplica estos principios a aplicaciones cloud-native y multicloud mediante identidades de aplicaciones y servicios.

ZTNA: acceso contextual a aplicaciones autorizadas, sin conectividad IP general a toda la red interna.

| Tecnología | Función |
| --- | --- |
| <mark>SASE (Secure Access Service Edge)</mark> | <mark>Conectividad WAN (habitualmente SD-WAN) y seguridad distribuida.</mark> |
| <mark>SSE (Security Service Edge)</mark> | <mark>Seguridad de acceso: SWG, CASB y ZTNA, sin componente WAN propio de SASE.</mark> |
| <mark>CASB (Cloud Access Security Broker)</mark> | <mark>Intermediario de seguridad para servicios cloud; visibilidad y políticas de acceso y datos.</mark> |
| <mark>SD-WAN (Software-Defined WAN)</mark> | <mark>Gestión y selección centralizada de caminos WAN mediante software.</mark> |
| <mark>FWaaS (Firewall as a Service)</mark> | <mark>Funciones de cortafuegos prestadas como servicio.</mark> |

## 4. Redes privadas virtuales

### 4.1. Concepto y modalidades

Una <mark><u>VPN</u> (Virtual Private Network) crea conectividad lógica privada</mark> sobre infraestructura compartida. <mark>VPN criptográfica: autenticación y cifrado</mark>. VPN de operador (RFC 4026): <mark>L2VPN ofrece servicio de enlace</mark>; <mark>L3VPN, encaminamiento IP separado</mark> (por ejemplo MPLS). <mark>Aislamiento no garantiza cifrado</mark>.

| Modalidad | Extremos |
| --- | --- |
| <mark>Acceso remoto</mark> | <mark>Equipo de usuario y pasarela.</mark> |
| <mark>Site-to-site</mark> | <mark>Pasarelas de dos redes.</mark> |
| <mark>Host-to-host</mark> | <mark>Dos equipos finales.</mark> |

### 4.2. Túneles y encaminamiento

<mark>Encapsulación: paquete dentro de otro; no implica cifrado. GRE (Generic Routing Encapsulation, protocolo IP 47): túnel multiprotocolo sin cifrado propio.</mark>

| Modalidad | Características |
| --- | --- |
| <mark>Full tunnel</mark> | <mark>Encaminamiento general del tráfico por la VPN según configuración.</mark> |
| <mark>Split tunnel</mark> | <mark>Solo determinados destinos atraviesan la VPN.</mark> |
| <mark>VPN basada en políticas</mark> | <mark>Selección de tráfico mediante políticas y selectores.</mark> |
| <mark>VPN basada en rutas</mark> | <mark>Encaminamiento mediante interfaces lógicas o mecanismos equivalentes.</mark> |

Full tunnel: controles centralizados, mayor carga. Split tunnel: reduce carga, riesgo de fugas DNS y acceso simultáneo a redes. Encapsulación: reduce MTU efectiva (PMTUD/MSS).

![Comparación de full tunnel, donde el acceso general pasa por VPN corporativa, y split tunnel, donde solo determinados destinos usan la VPN.](../../recursos/imagenes/vpn-full-split-tunnel.svg)

## 5. IPsec

### 5.1. Arquitectura

<mark>IPsec (Internet Protocol Security): protege tráfico IP. Arquitectura: RFC 4301.</mark>

| Protocolo | Número IP | Función |
| --- | ---: | --- |
| <mark>AH (Authentication Header)</mark> | <mark>51</mark> | <mark>Integridad sin conexión, autenticación del origen y protección antirrepetición opcional; no cifra.</mark> |
| <mark>ESP (Encapsulating Security Payload)</mark> | <mark>50</mark> | <mark>Confidencialidad, integridad y autenticación del origen, según configuración; admite protección antirrepetición.</mark> |

AH (RFC 4302): protege campos IP inmutables o predecibles; incompatible con NAT ordinario que los modifique. ESP (RFC 4303): opción habitual con cifrado autenticado.

IPv6 no cifra automáticamente por admitir IPsec.

#### 5.1.1. Campos de AH y ESP

| Campo | AH | ESP |
| --- | --- | --- |
| <mark>Next Header</mark> | <mark>Campo de 8 bits en cabecera AH.</mark> | <mark>Campo de 8 bits en tráiler ESP.</mark> |
| <mark>Payload Length / Reserved</mark> | <mark>En cabecera AH.</mark> | <mark>No.</mark> |
| <mark>SPI</mark> | <mark>Sí.</mark> | <mark>Sí.</mark> |
| <mark>Sequence Number</mark> | <mark>Sí.</mark> | <mark>Sí.</mark> |
| <mark>Payload Data</mark> | <mark>Carga posterior a AH.</mark> | <mark>Dentro de ESP.</mark> |
| <mark>Padding / Pad Length</mark> | <mark>No como tráiler ESP.</mark> | <mark>Sí.</mark> |
| <mark>ICV (Integrity Check Value)</mark> | <mark>Sí.</mark> | <mark>Según algoritmo y configuración.</mark> |

AH autentica carga y campos IP inmutables o predecibles; TTL mutable. ESP: AES-GCM para cifrado autenticado; 3DES heredado.

### 5.2. Modos transporte y túnel

<mark><u>Modo transporte</u>: protege principalmente carga IP original. Modo túnel: encapsula paquete IP original completo.</mark>

| Modo | Estructura simplificada con ESP |
| --- | --- |
| <mark>Transporte</mark> | <mark>Cabecera IP original · ESP · carga protegida · datos finales ESP.</mark> |
| <mark>Túnel</mark> | <mark>Nueva cabecera IP · ESP · paquete IP original protegido · datos finales ESP.</mark> |

ESP no cifra cabecera IP externa; modo túnel puede ocultar direcciones internas.

![Comparación de ESP en transporte, con IP original externo, y túnel, con nueva cabecera IP y paquete original protegido; representación simplificada.](../../recursos/imagenes/ipsec-esp-transporte-tunel.svg)

### 5.3. Asociaciones de seguridad

<mark>SA (Security Association): parámetros de protección. Las SA de AH/ESP son unidireccionales; comunicación bidireccional requiere ambas direcciones.</mark>

| Elemento | Función |
| --- | --- |
| <mark>SPI (Security Parameters Index)</mark> | <mark>Identificador utilizado para localizar la SA junto con los parámetros pertinentes.</mark> |
| <mark>SPD (Security Policy Database)</mark> | <mark>Políticas de descarte, paso sin protección o protección IPsec.</mark> |
| <mark>SAD (Security Association Database)</mark> | <mark>Parámetros de asociaciones activas.</mark> |
| <mark>PAD (Peer Authorization Database)</mark> | <mark>Información de autorización de interlocutores.</mark> |

Ventana antirrepetición: detecta duplicados sin exigir orden estricto; habilitable por SA. ESP admite integridad sin cifrado; antirrepetición requiere integridad.

### 5.4. IKE

<mark>IKE (Internet Key Exchange): negocia asociaciones y claves. IKEv2: RFC 7296. IKEv1: deprecado por RFC 9395.</mark>

**Establecimiento simplificado IKEv2**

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
    A["Inicio IKE_SA_INIT"] --> B["Negociación y Diffie-Hellman"]
    B --> C["IKE_AUTH"]
    C --> D["Autenticación y primera CHILD_SA"]
    D --> E["Tráfico IPsec protegido"]
    E --> F["CREATE_CHILD_SA cuando procede"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Intercambio IKEv2 | Función |
| --- | --- |
| <mark>IKE_SA_INIT</mark> | <mark>Negocia algoritmos, intercambia contribuciones DH y nonces.</mark> |
| <mark>IKE_AUTH</mark> | <mark>Autentica extremos y normalmente crea primera CHILD_SA.</mark> |
| <mark>CREATE_CHILD_SA</mark> | <mark>Crea o renueva asociaciones.</mark> |
| <mark>INFORMATIONAL</mark> | <mark>Notifica, elimina asociaciones y comprueba actividad.</mark> |

<mark>IKE: UDP 500; NAT Traversal (NAT-T): UDP 4500, encapsulación ESP en UDP (RFC 3948). Autenticación: certificados, PSK o EAP según configuración.</mark>

#### 5.4.1. Evolución de IKE

IKEv1 histórico: ISAKMP, Oakley y SKEME; fase 1 Main Mode/Aggressive Mode (SA IKE), fase 2 Quick Mode (SA IPsec). IKEv2 no utiliza esa división.

IKEv2 admite extensiones para combinar intercambios de claves clásicos y poscuánticos (RFC 9370) o incorporar claves precompartidas (RFC 8784 y RFC 9867). La protección efectiva depende de los algoritmos y extensiones negociados.

## 6. Otras tecnologías VPN

### 6.1. Comparación de protocolos

| Tecnología | Características |
| --- | --- |
| <mark>PPTP</mark> | <mark>Protocolo histórico basado en GRE y control TCP 1723; inseguro para despliegues modernos.</mark> |
| <mark>L2F (Layer 2 Forwarding)</mark> | <mark>Tecnología histórica de tunelización PPP sin cifrado propio.</mark> |
| <mark>L2TP</mark> | <mark>Túnel de capa 2, UDP 1701; no cifra por sí mismo.</mark> |
| <mark>L2TP/IPsec</mark> | <mark>Combina túnel L2TP y protección IPsec.</mark> |
| <mark>SSTP</mark> | <mark>Encapsula PPP sobre HTTPS, normalmente TCP 443.</mark> |
| <mark>OpenVPN</mark> | <mark>Utiliza TLS para el canal de control y protección criptográfica del canal de datos; admite UDP o TCP.</mark> |
| <mark>WireGuard</mark> | <mark>Túnel IP sobre UDP, basado en claves públicas y conjunto criptográfico definido.</mark> |
| <mark>IKEv2/IPsec</mark> | <mark>Negociación IKEv2 y protección de paquetes IPsec.</mark> |

<mark>SoftEther VPN es software multiprotocolo</mark>. <mark>Su servidor admite el protocolo propio y, entre otros, OpenVPN, SSTP y L2TP/IPsec</mark>; <mark>no todos esos protocolos ofrecen las mismas propiedades</mark>.

OpenVPN: puerto 1194 habitual, configurable. WireGuard: UDP 51820 habitual, no obligatorio.

PPTP (RFC 2637): MPPE histórico, inseguro. L2TP (Layer 2 Tunneling Protocol): combina ideas PPTP/L2F; requiere protección adicional. SSTP: TLS; SSH: túneles de puertos.

### 6.2. VPN basadas en TLS

<mark>VPN TLS: portal web de aplicaciones o túnel con cliente. SSL VPN es denominación comercial; SSL obsoleto no debe utilizarse.</mark>

OpenVPN: TUN (paquetes IP, capa 3), TAP (tramas Ethernet, capa 2). WireGuard: capa IP; no incorpora MFA de usuario ni gestión centralizada de políticas.

### 6.3. Administración de VPN

<mark>Administración VPN: inventario, claves, revocación, algoritmos, rutas, DNS, actualización y monitorización.</mark>

| Incidencia | Comprobación |
| --- | --- |
| <mark>No se establece túnel</mark> | <mark>Conectividad, puertos, identidad y propuestas criptográficas.</mark> |
| <mark>Túnel activo sin acceso</mark> | <mark>Rutas, selectores, ACL y redes solapadas.</mark> |
| <mark>Fallos con paquetes grandes</mark> | <mark>MTU, fragmentación y PMTUD.</mark> |
| <mark>Resolución incorrecta</mark> | <mark>Configuración DNS y dominios de búsqueda.</mark> |
| <mark>Desconexiones</mark> | <mark>Temporizadores, renovación de SA, movilidad y NAT.</mark> |

| Comando | Función |
| --- | --- |
| `wg show` | Consulta interfaces y pares WireGuard, último handshake y transferencias. |
| `wg-quick up` / `wg-quick down` | Activa o desactiva interfaz configurada. |
| `ip xfrm state` / `ip xfrm policy` | Consulta asociaciones y políticas IPsec Linux. |
| `swanctl --list-sas` | Lista asociaciones IKE/CHILD de strongSwan. |
| `openvpn --version` | Consulta versión y capacidades. |
| `Get-VpnConnection` | Consulta perfiles VPN Windows. |
| `Get-NetIPsecMainModeSA` / `Get-NetIPsecQuickModeSA` | Consulta asociaciones IPsec Windows. |

## 7. Seguridad en el puesto del usuario

### 7.1. Endurecimiento del equipo

<mark>Hardening: configuración segura y eliminación de funciones innecesarias.</mark>

| Área | Medidas |
| --- | --- |
| <mark>Sistema operativo</mark> | <mark>Actualizaciones, arranque seguro y servicios mínimos.</mark> |
| <mark>Identidad</mark> | <mark>Cuentas sin privilegios administrativos ordinarios, MFA y bloqueo de sesión.</mark> |
| <mark>Aplicaciones</mark> | <mark>Control de ejecución y actualización.</mark> |
| <mark>Datos</mark> | <mark>Cifrado de disco, copias de seguridad y clasificación.</mark> |
| <mark>Red</mark> | <mark>Cortafuegos local, acceso controlado y desactivación de interfaces innecesarias.</mark> |
| <mark>Periféricos</mark> | <mark>Políticas de dispositivos extraíbles y control de puertos.</mark> |

Secure Boot: verifica componentes de arranque según política de firmas. TPM (Trusted Platform Module): protege claves y realiza mediciones. Cifrado de disco: datos en reposo, no sesión comprometida.

### 7.2. Protección y respuesta en endpoints

| Tecnología | Función |
| --- | --- |
| <mark>Antivirus / antimalware</mark> | <mark>Detecta y bloquea software malicioso.</mark> |
| <mark>EPP (Endpoint Protection Platform)</mark> | <mark>Integra controles preventivos de puesto.</mark> |
| <mark>EDR (Endpoint Detection and Response)</mark> | <mark>Recoge telemetría, detecta actividad y facilita investigación y respuesta.</mark> |
| <mark>XDR (Extended Detection and Response)</mark> | <mark>Correlaciona señales de varios dominios de seguridad.</mark> |
| <mark>NDR (Network Detection and Response)</mark> | <mark>Detección y respuesta basada en telemetría de red.</mark> |
| <mark>MDR (Managed Detection and Response)</mark> | <mark>Servicio gestionado de detección y respuesta.</mark> |
| <mark>DLP (Data Loss Prevention)</mark> | <mark>Controla transferencias de información según políticas.</mark> |
| <mark>MDM / UEM</mark> | <mark>Gestiona dispositivos móviles y otros endpoints.</mark> |

<mark>Microsoft Defender for Endpoint: EDR, investigación y aislamiento según configuración. Coordinar aislamiento con respuesta a incidentes.</mark>

### 7.3. Seguridad del navegador y correo

<mark>Navegador y extensiones actualizados; permisos mínimos, verificación de destinos, filtrado de descargas y adjuntos; formación frente a phishing.</mark>

### 7.4. Gestión de dispositivos y teletrabajo

<mark>BYOD (Bring Your Own Device): equipo personal bajo política</mark>. <mark>COPE (Corporate-Owned, Personally Enabled): equipo corporativo con uso personal autorizado</mark>. <mark>CYOD (Choose Your Own Device): elección entre equipos aprobados</mark>. <mark>COBO (Corporate-Owned, Business Only): corporativo solo profesional</mark>.

MDM/UEM: perfiles de trabajo, separación de datos, cifrado, cumplimiento y borrado selectivo según plataforma. Pérdida: revocar sesiones/credenciales, bloquear o borrar conforme a política.

| Herramienta / comando | Función |
| --- | --- |
| <mark>`Get-MpComputerStatus`</mark> | <mark>Estado de Microsoft Defender Antivirus.</mark> |
| <mark>`Get-MpThreatDetection`</mark> | <mark>Detecciones registradas.</mark> |
| <mark>`Get-BitLockerVolume` / `manage-bde -status`</mark> | <mark>Estado de cifrado BitLocker.</mark> |
| <mark>`auditctl -l`</mark> | <mark>Lista reglas de auditoría Linux.</mark> |
| <mark>`journalctl`</mark> | <mark>Consulta registros de systemd.</mark> |

## 8. Monitorización y respuesta a incidentes de red

### 8.1. Telemetría y herramientas

Las fuentes de telemetría incluyen <mark>cortafuegos, VPN, DNS, sistemas de autenticación y puestos de usuario</mark>. Para investigar tráfico anómalo, se pueden relacionar las horas de autenticación de la VPN con los destinos y volúmenes observados en los [registros y datos de flujo](tema-04.md#53-registros-y-telemetría).

| Herramienta | Uso |
| --- | --- |
| Wireshark / tcpdump | Captura y análisis autorizado de paquetes. |
| Nmap | Inventario y comprobación autorizada de servicios. |
| Windows Defender Firewall | Cortafuegos de host en Windows. |

Un SIEM puede generar una alerta al relacionar eventos de acceso y comunicaciones de distintas fuentes. Puede utilizarse un SOAR para coordinar la revisión de la alerta y las medidas aprobadas. La [gestión de incidentes de ciberseguridad](tema-05.md#93-incidentes-de-ciberseguridad) distingue las funciones de ambos sistemas.

### 8.2. Respuesta a incidentes

Durante la <mark>contención de un incidente de red</mark>, se pueden <mark>aislar equipos afectados, bloquear determinados flujos y revocar credenciales comprometidas</mark>. <mark>Se preservan las evidencias disponibles y se registran las medidas adoptadas</mark>. Estas actuaciones forman parte del [ciclo de respuesta a incidentes](tema-05.md#93-incidentes-de-ciberseguridad).

AGE: ENS (Real Decreto 311/2022) y procedimientos CCN-CERT según régimen aplicable.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Real Decreto 311/2022, Esquema Nacional de Seguridad](https://www.boe.es/eli/es/rd/2022/05/03/311).
- [CCN-CERT](https://www.ccn-cert.cni.es/).
- [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final).
- [NIST SP 800-41 Rev. 1: Firewalls and Firewall Policy](https://csrc.nist.gov/pubs/sp/800/41/r1/final).
- [NIST SP 800-77 Rev. 1: IPsec VPNs](https://csrc.nist.gov/pubs/sp/800/77/r1/final).
- [RFC 4301: arquitectura IPsec](https://www.rfc-editor.org/rfc/rfc4301).
- [RFC 4302: AH](https://www.rfc-editor.org/rfc/rfc4302).
- [RFC 4303: ESP](https://www.rfc-editor.org/rfc/rfc4303).
- [RFC 7296: IKEv2](https://www.rfc-editor.org/rfc/rfc7296).
- [RFC 9395: deprecación IKEv1](https://www.rfc-editor.org/rfc/rfc9395).
- [RFC 3948: encapsulación UDP de ESP](https://www.rfc-editor.org/rfc/rfc3948).
- [RFC 2784: GRE](https://www.rfc-editor.org/rfc/rfc2784).
- [RFC 2865: RADIUS](https://www.rfc-editor.org/rfc/rfc2865).
- [RFC 3748: EAP](https://www.rfc-editor.org/rfc/rfc3748).
- [RFC 8907: TACACS+](https://www.rfc-editor.org/rfc/rfc8907).
- [RFC 2409: IKE histórico](https://www.rfc-editor.org/rfc/rfc2409).
- [Netfilter](https://www.netfilter.org/).
- [OWASP Core Rule Set](https://coreruleset.org/).
- [RFC 2661: L2TP](https://www.rfc-editor.org/rfc/rfc2661).
- [RFC 4251: arquitectura SSH](https://www.rfc-editor.org/rfc/rfc4251).
- [WireGuard: documentación](https://www.wireguard.com/).
- [OpenVPN: documentación](https://openvpn.net/community-docs/).
- [Suricata: documentación](https://docs.suricata.io/).
- [Zeek: documentación](https://docs.zeek.org/).
- [RFC 8952: Captive Portal Architecture](https://datatracker.ietf.org/doc/html/rfc8952).
- [CERT/CC: aviso VU#228519 sobre KRACK](https://kb.cert.org/vuls/id/228519).
- [INCIBE: configuración segura del router y WPS](https://www.incibe.es/sites/default/files/docs/guia_router/osi-guia-tu-router-tu-castillo.pdf).
- [Netfilter: documentación de iptables y nftables](https://www.netfilter.org/documentation/).
- [firewalld — firewall-cmd](https://firewalld.org/documentation/man-pages/firewall-cmd.html).
- [firewalld — Rich Language](https://firewalld.org/documentation/man-pages/firewalld.richlanguage.html).
- [RFC 2637 — PPTP](https://www.rfc-editor.org/rfc/rfc2637).
- [Linux kernel — IP sysctl](https://docs.kernel.org/networking/ip-sysctl.html).
- [RFC 4026 — Provider Provisioned VPN Terminology](https://www.rfc-editor.org/rfc/rfc4026).
- [NIST SP 800-207A: Zero Trust para aplicaciones cloud-native](https://csrc.nist.gov/pubs/sp/800/207/A/final).
- [RFC 9370: múltiples intercambios de claves en IKEv2](https://www.rfc-editor.org/rfc/rfc9370).
- [RFC 8784: claves precompartidas poscuánticas en IKEv2](https://www.rfc-editor.org/rfc/rfc8784).
- [RFC 9867: claves precompartidas poscuánticas en intercambios IKEv2](https://www.rfc-editor.org/rfc/rfc9867).
- [SoftEther VPN Project: especificaciones](https://www.softether.org/spec).
