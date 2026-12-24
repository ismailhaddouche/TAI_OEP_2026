# Tema 7. El modelo TCP/IP y el modelo de referencia de interconexión de sistemas abiertos (OSI) de ISO. Protocolos TCP/IP.

**Bloque IV. Sistemas y comunicaciones**

## 1. Arquitecturas de comunicación

### 1.1. Comunicación por capas

<mark>Una <u>arquitectura de protocolos</u> organiza la comunicación en capas. Cada capa ofrece servicios a la superior y usa los de la inferior. Protocolo: reglas entre entidades pares. Interfaz: acceso a servicios.</mark>

<mark>SDU (Service Data Unit): unidad entregada por el usuario a una capa. PDU (Protocol Data Unit): unidad intercambiada entre entidades pares.</mark>

| Concepto | Significado |
| --- | --- |
| <mark>SAP (Service Access Point)</mark> | <mark>Punto de acceso a los servicios de una capa.</mark> |
| <mark>PCI (Protocol Control Information)</mark> | <mark>Información de control incorporada por el protocolo.</mark> |
| <mark>ICI (Interface Control Information)</mark> | <mark>Información de control intercambiada localmente en la interfaz.</mark> |
| <mark>IDU (Interface Data Unit)</mark> | <mark>Unidad intercambiada a través de la interfaz, que incluye información de control y datos de interfaz.</mark> |

<mark>En el caso sencillo, la capa recibe una SDU y añade la información de control de su protocolo (PCI) para formar la PDU.</mark> Por ejemplo, TCP recibe datos de una aplicación y les añade una cabecera para formar un segmento. El segmento TCP completo se entrega a IP como datos para la capa siguiente. La información de control de interfaz (ICI) es local y no se transmite necesariamente.

Primitivas OSI: Request (solicita), Indication (notifica al usuario remoto), Response (responde), Confirm (informa al solicitante del resultado). Servicio confirmado: las cuatro; no confirmado: Request e Indication.

| Capa OSI | Denominación habitual de la PDU |
| --- | --- |
| Aplicación, presentación y sesión | Datos; formalmente APDU, PPDU y SPDU en sus protocolos respectivos. |
| Transporte | TPDU; segmento TCP o datagrama UDP según protocolo. |
| Red | Paquete o NPDU. |
| Enlace | Trama. |
| Física | Bits o símbolos transmitidos. |

### 1.2. Modelo OSI

<mark>El modelo OSI (Open Systems Interconnection), normalizado por ISO/IEC 7498-1 y la recomendación UIT-T X.200, es un modelo de referencia de siete capas.</mark>

| Capa | Función | Ejemplos orientativos |
| --- | --- | --- |
| 7. Aplicación | Servicios de comunicación para aplicaciones. | HTTP, SMTP, DNS. |
| 6. Presentación | Representación, transformación y sintaxis de datos. | ASN.1, codificación de caracteres. |
| 5. Sesión | Organización del diálogo y sincronización. | Gestión de sesiones y puntos de recuperación. |
| 4. Transporte | Comunicación extremo a extremo, multiplexación y fiabilidad según protocolo. | TCP, UDP. |
| 3. Red | Direccionamiento lógico y encaminamiento. | IP, ICMP. |
| 2. Enlace | Transferencia de tramas sobre un enlace. | Ethernet MAC, PPP. |
| 1. Física | Transmisión de señales y bits. | Interfaces eléctricas, ópticas y radio. |

Sesión y presentación se integran funcionalmente en aplicación de TCP/IP. Los ejemplos no son necesariamente protocolos OSI.

Protocolos OSI históricos: FTAM (transferencia, acceso y gestión de archivos), X.400 (mensajería), X.500 (directorios), CMIP (gestión), CLNP (red sin conexión) y TP0–TP4 (transporte).

### 1.3. Modelo TCP/IP

<mark>RFC 1122: cuatro capas (aplicación, transporte, Internet y enlace). Modelo didáctico de cinco: separa enlace y física.</mark>

**Correspondencia funcional entre modelos**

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
    A["Modelo OSI"] --- B["Modelo TCP/IP"]
    C["Aplicación"] --- J["Aplicación"]
    D["Presentación"] --- J
    E["Sesión"] --- J
    F["Transporte"] --- K["Transporte"]
    G["Red"] --- L["Internet"]
    H["Enlace"] --- M["Acceso a red"]
    I["Física"] --- M
    A --- C
    B --- J
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,B principal;
    class J,K,L,M categoria;
    class C,D,E,F,G,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Correspondencia aproximada; TLS opera entre aplicación y transporte fiable.

### 1.4. Encapsulación

<mark>En recepción se realiza la desencapsulación: cada capa interpreta y retira la información de control correspondiente.</mark> Un router reenvía el paquete IP dentro de una nueva trama de enlace, con las direcciones de enlace correspondientes al siguiente salto. En el encaminamiento ordinario mantiene las direcciones IP de origen y destino, salvo mecanismos como NAT, y reduce el TTL (IPv4) o Hop Limit (IPv6).

![Encapsulación conceptual de datos con cabeceras de transporte, IP y Ethernet, más el FCS de la trama.](../../recursos/imagenes/encapsulacion-cabeceras.svg)

## 2. Capa de acceso a red

### 2.1. Direcciones y tramas

<mark>MAC Ethernet: 48 bits; individual o de grupo, universal o local. Difusión: `ff:ff:ff:ff:ff:ff`.</mark>

| Campo Ethernet II | Longitud |
| --- | --- |
| MAC destino | 6 octetos |
| MAC origen | 6 octetos |
| EtherType | 2 octetos |
| Datos y relleno | 46–1500 octetos sin etiqueta VLAN |
| FCS | 4 octetos |

Ethernet II sin VLAN: 64–1518 octetos desde MAC destino hasta FCS, sin preámbulo ni delimitador. EtherType: IPv4 `0x0800`, ARP `0x0806`, IPv6 `0x86DD`. IEEE 802.1Q añade 4 octetos.

IEEE 802: LLC (Logical Link Control), interfaz lógica; MAC (Medium Access Control), acceso al medio y tramas. STP/RSTP/MSTP evitan bucles.

| Protocolo | Función |
| --- | --- |
| SLIP (Serial Line Internet Protocol) | Encapsulación histórica de IP sobre enlaces serie. |
| PPP (Point-to-Point Protocol) | Encapsulación multiprotocolo sobre enlaces punto a punto. |
| LCP (Link Control Protocol) | Establecimiento y configuración del enlace PPP. |
| NCP (Network Control Protocol) | Familia de protocolos para configurar protocolos de red sobre PPP; IPCP configura IPv4. |
| PAP / CHAP | Mecanismos de autenticación PPP; PAP no protege por sí mismo las credenciales. |
| PPPoE | Transporte de PPP sobre Ethernet. |

### 2.2. ARP

<mark>ARP (Address Resolution Protocol, RFC 826) resuelve la dirección IPv4 del siguiente salto a su dirección de enlace.</mark>

Si la dirección IPv4 de destino pertenece a una red directamente conectada, ARP obtiene la dirección MAC del propio destino. Si pertenece a una red remota, ARP obtiene la dirección MAC del siguiente router, no la del equipo final. La solicitud ARP suele difundirse a toda la red local (broadcast) y la respuesta suele enviarse al solicitante (unicast). El ARP gratuito permite anunciar la propia dirección o comprobar conflictos, según el mensaje utilizado. ARP no autentica sus mensajes; Dynamic ARP Inspection ayuda a evitar asociaciones fraudulentas.

RARP: resolución inversa de enlace a dirección de red; histórico, sustituido por BOOTP/DHCP. IPv6 utiliza NDP, no ARP.

## 3. Protocolo IPv4

### 3.1. Características y cabecera

<mark>IP: datagramas sin conexión, de mejor esfuerzo; no garantiza entrega ni orden. IPv4: 32 bits (RFC 791).</mark>

| Campo | Bits | Función |
| --- | --- | --- |
| Version | 4 | Valor 4. |
| <mark>IHL</mark> | <mark>4</mark> | <mark>Longitud de cabecera en palabras de 32 bits.</mark> |
| DSCP / ECN | 6 / 2 | Clase de tráfico y notificación explícita de congestión. |
| Total Length | 16 | Longitud total del datagrama en octetos. |
| Identification | 16 | Identificación para fragmentación. |
| Flags | 3 | Reservado, DF y MF. |
| Fragment Offset | 13 | Posición del fragmento en unidades de 8 octetos. |
| TTL | 8 | Límite de saltos efectivo. |
| Protocol | 8 | Protocolo superior. |
| Header Checksum | 16 | Comprobación de cabecera. |
| Source / Destination | 32 cada uno | Direcciones IPv4. |
| Options y Padding | Variable | Opciones y alineación. |

<mark>IPv4: cabecera mínima de 20 octetos y máxima de 60 octetos; datagrama máximo 65 535 octetos. Header Checksum protege únicamente la cabecera IPv4.</mark>

![Cabecera IPv4 mínima de 20 bytes representada proporcionalmente en filas de 32 bits, con opciones no incluidas.](../../recursos/imagenes/ipv4-cabecera-bits.svg)

### 3.2. Fragmentación y MTU

<mark>MTU (Maximum Transmission Unit): máximo tamaño de paquete IP admitido por el enlace sin fragmentación; Ethernet habitual: 1500 octetos.</mark>

<mark>En IPv4, el origen o un router puede fragmentar el datagrama si DF (Don't Fragment) lo permite.</mark> MF (More Fragments) indica fragmentos posteriores. El destino reensambla los fragmentos. La carga útil de cada fragmento salvo el último ocupa un múltiplo de 8 octetos. Para calcular la carga máxima de un fragmento no final, se resta su cabecera a la MTU y se redondea hacia abajo al múltiplo de 8 más próximo. Fragment Offset indica el desplazamiento desde el comienzo de la carga original, dividido entre 8.

Ejemplo: datagrama IPv4 de 4000 octetos, cabecera de 20 octetos sin opciones y MTU de 1500. La carga original es de 3980 octetos; cada fragmento no final puede llevar 1480 octetos.

| Fragmento | Carga | Longitud total | Offset | MF |
| --- | --- | --- | --- | --- |
| 1 | 1480 | 1500 | 0 | 1 |
| 2 | 1480 | 1500 | 185 | 1 |
| 3 | 1020 | 1040 | 370 | 0 |

![Fragmentación IPv4 de datagrama de 4000 octetos con MTU 1500, cargas 1480, 1480 y 1020, offsets 0, 185, 370 y MF 1, 1, 0.](../../recursos/imagenes/ipv4-fragmentacion-mtu.svg)

PMTUD (Path MTU Discovery) descubre la MTU de la ruta. El método clásico usa ICMP «Fragmentation Needed» en IPv4 y «Packet Too Big» en IPv6. MSS (Maximum Segment Size): límite de datos TCP, no del paquete.

Con MTU 1500 y cabeceras mínimas: MSS habitual IPv4 = 1460; IPv6 = 1440 octetos. Las opciones o extensiones reducen la carga efectiva.

### 3.3. Direccionamiento histórico por clases

| Clase | Primer octeto | Prefijo histórico | Uso |
| --- | --- | --- | --- |
| A | 1–126 | /8 | Unicast histórico. |
| B | 128–191 | /16 | Unicast histórico. |
| C | 192–223 | /24 | Unicast histórico. |
| D | 224–239 | /4 | Multicast. |
| E | 240–255 | /4 | Reservado, con excepciones especiales. |

<mark>Patrones iniciales A/B/C/D/E: 0, 10, 110, 1110, 1111. Clase D: multicast. CIDR (Classless Inter-Domain Routing) sustituye clases; no inferir máscara del primer octeto.</mark>

### 3.4. Direcciones especiales

| Bloque | Uso |
| --- | --- |
| 10.0.0.0/8 | Privado RFC 1918. |
| 172.16.0.0/12 | Privado RFC 1918. |
| 192.168.0.0/16 | Privado RFC 1918. |
| 100.64.0.0/10 | Espacio compartido para operadores, CGN. |
| 127.0.0.0/8 | Loopback. |
| 169.254.0.0/16 | Link-local. |
| 0.0.0.0 | Dirección no especificada, según contexto. |
| 255.255.255.255 | Difusión limitada. |
| 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 | Documentación. |

<mark>Los bloques privados no se encaminan globalmente. IP pública no implica accesibilidad.</mark>

## 4. Subredes y encaminamiento IPv4

### 4.1. Máscaras y prefijos

<mark>CIDR /n: n bits de red (unos consecutivos en máscara). Red = dirección AND máscara.</mark>

| Prefijo | Máscara | Direcciones | Hosts convencionales |
| --- | --- | --- | --- |
| /16 | 255.255.0.0 | 65 536 | 65 534 |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |
| <mark>/31</mark> | <mark>255.255.255.254</mark> | <mark>2</mark> | <mark>2 en enlace punto a punto RFC 3021</mark> |
| <mark>/32</mark> | <mark>255.255.255.255</mark> | <mark>1</mark> | <mark>Ruta de host</mark> |

Para una subred convencional con h bits de host existen 2^h direcciones y 2^h − 2 asignables, excluyendo la dirección de red y la de difusión. En un enlace punto a punto con /31, las dos direcciones se asignan a los extremos, incluido el extremo cuyo bit de host vale 0. Un prefijo /32 identifica una sola dirección.

Wildcard inversa = 255 menos cada octeto de máscara; /26: 0.0.0.63. Algunas ACL permiten wildcard no contigua.

![Dirección de documentación 192.0.2.130/26 descompuesta en 26 bits de red y seis de host, con red, difusión y rango de hosts.](../../recursos/imagenes/cidr-red-host.svg)

### 4.2. Ejemplo de cálculo

<mark>Dirección: 192.168.10.77/26. El tamaño de bloque es 64, por lo que el último octeto pertenece al intervalo 64–127.</mark>

| Resultado | Valor |
| --- | --- |
| Máscara | 255.255.255.192 |
| Red | 192.168.10.64 |
| Primer host | 192.168.10.65 |
| Último host | 192.168.10.126 |
| Broadcast | 192.168.10.127 |
| <mark>Hosts convencionales</mark> | <mark>62</mark> |

**División en subredes de tamaño fijo (FLSM)**

FLSM (Fixed Length Subnet Mask) utiliza el mismo prefijo para todas las subredes. Al ampliar un prefijo /p a /q se obtienen 2^(q − p) subredes, incluyendo la primera y la última.

![División de 192.168.10.0/24 en cuatro subredes /26, bits de subred, direcciones de red, hosts y broadcast.](../../recursos/imagenes/subnetting-flsm-bloques.svg)

Ejemplo FLSM: /16 → /26 = 1024 subredes de 62 hosts convencionales.

### 4.3. VLSM y agregación

<mark>VLSM (Variable Length Subnet Mask): máscaras distintas dentro de un bloque, alineadas y sin solapamiento. Asignar primero las subredes mayores.</mark>

Ejemplo: dividir 192.168.20.0/24 para redes de 100, 50 y 20 hosts.

| Necesidad | Subred | Rango asignable | Broadcast |
| --- | --- | --- | --- |
| 100 hosts | 192.168.20.0/25 | .1–.126 | .127 |
| 50 hosts | 192.168.20.128/26 | .129–.190 | .191 |
| 20 hosts | 192.168.20.192/27 | .193–.222 | .223 |

Libre: 192.168.20.224/27. Agregación: prefijos contiguos y alineados; 192.168.20.0/24 y 192.168.21.0/24 → 192.168.20.0/23.

![Distribución proporcional del bloque 192.168.20.0/24 en subredes /25, /26, /27 y un /27 libre; rangos y capacidades coinciden con el ejemplo.](../../recursos/imagenes/vlsm-bloques-alineados.svg)

### 4.4. Tabla de rutas

<mark>Ruta: prefijo destino, siguiente salto/interfaz y atributos. Coincidencia de prefijo más largo (Longest Prefix Match). Ruta por defecto: IPv4 0.0.0.0/0; IPv6 ::/0.</mark>

| Prefijo de una tabla de ejemplo | Siguiente salto |
| --- | --- |
| `0.0.0.0/0` | Router A |
| `192.0.2.0/24` | Router B |
| `192.0.2.128/25` | Router C |

Para `192.0.2.150`, router C (/25); para `192.0.2.40`, B (/24); para `198.51.100.8`, A (/0). La métrica no vence al prefijo más específico entre rutas instaladas.

A igual prefijo: preferencia y métrica; ECMP (Equal-Cost Multipath). Distancia administrativa: criterio dependiente del fabricante.

Rutas conectadas, estáticas o dinámicas. IANA coordina recursos numéricos; cinco RIR (Regional Internet Registries) asignan por región.

| RIR | Región |
| --- | --- |
| AFRINIC | África. |
| APNIC | Asia-Pacífico. |
| ARIN | Estados Unidos, Canadá y parte del Caribe. |
| LACNIC | América Latina y parte del Caribe. |
| RIPE NCC | Europa, Oriente Medio y partes de Asia Central. |

### 4.5. Protocolos de encaminamiento

<mark>MPLS: reenvío por etiquetas; LER (borde), LSR (conmutación), LSP (camino), FEC (clase de equivalencia). No cifra por sí mismo.</mark>

| Protocolo | Tipo | Características |
| --- | --- | --- |
| <mark>RIP v2</mark> | <mark>Vector distancia</mark> | <mark>Métrica de saltos; máximo útil 15, 16 indica inalcanzable; UDP 520.</mark> |
| <mark>OSPF</mark> | <mark>Estado de enlace</mark> | <mark>Algoritmo SPF de Dijkstra, áreas; protocolo IP 89.</mark> |
| <mark>IS-IS</mark> | <mark>Estado de enlace</mark> | <mark>Niveles 1 y 2; directamente sobre enlace, sin encapsulación IP.</mark> |
| <mark>EIGRP</mark> | <mark>Vector distancia avanzado</mark> | <mark>Algoritmo DUAL; protocolo IP 88.</mark> |
| <mark>BGP-4</mark> | <mark>Vector de caminos</mark> | <mark>Políticas y atributos como AS_PATH; TCP 179.</mark> |

IGP: dentro de AS (sistema autónomo); BGP: eBGP entre AS, iBGP dentro de AS. OSPF: backbone área 0; RIPng UDP 521; OSPFv3 admite IPv6.

RIPv1: broadcast, sin máscara. RIPv2: CIDR/VLSM, multicast `224.0.0.9`. OSPFv2: `224.0.0.5` y `224.0.0.6`. Estado de enlace: topología; vector distancia: alcanzabilidad y métricas de vecinos. IGRP y EGP: históricos; EIGRP RFC 7868 informativo.

VRRP (Virtual Router Redundancy Protocol, protocolo IP 112) proporciona redundancia de puerta de enlace; HSRP es una alternativa originada por Cisco. No son protocolos de cálculo de rutas.

RIP: hold-down limita temporalmente anuncios alternativos sobre ruta inalcanzable; split horizon no anuncia por interfaz de aprendizaje; poison reverse anuncia de vuelta con métrica infinita; triggered updates envía cambios sin esperar actualización periódica.

### 4.6. NAT

<mark>NAT (Network Address Translation): modifica direcciones. NAPT o PAT: también puertos. Masquerading: SNAT con dirección de interfaz de salida, útil si cambia.</mark>

| Modalidad | Función |
| --- | --- |
| NAT estático | Correspondencia fija entre direcciones. |
| NAT dinámico | Asignación desde un conjunto de direcciones. |
| NAPT / PAT | Compartición de dirección mediante traducción de puertos. |
| DNAT | Traducción de destino, por ejemplo publicación de servicios. |
| SNAT | Traducción de origen. |
| CGNAT | Traducción a escala de operador. |

NAT no equivale a firewall ni cifra.

![Ejemplo de traducción de puertos PAT de dos equipos privados con el mismo puerto de origen a una dirección pública de documentación y dos puertos distintos.](../../recursos/imagenes/pat-traduccion-puertos.svg)

## 5. IPv6

### 5.1. Direccionamiento

<mark>El RFC 8200 especifica IPv6 y sustituye al RFC 2460. Una dirección IPv6 tiene 128 bits y se escribe como ocho grupos de 16 bits en hexadecimal.</mark> El RFC 4291 permite omitir ceros iniciales de cada grupo y usar `::` una sola vez. La representación canónica del RFC 5952 escribe las letras en minúscula y omite los ceros iniciales. Usa `::` para la secuencia más larga de al menos dos grupos nulos consecutivos. Si hay empate, comprime la primera secuencia.

Ejemplo: `2001:0db8:0000:0000:0000:0000:0000:0025` se representa como `2001:db8::25`.

| Prefijo o dirección | Uso |
| --- | --- |
| <mark>::/128</mark> | <mark>No especificada.</mark> |
| <mark>::1/128</mark> | <mark>Loopback.</mark> |
| <mark>2000::/3</mark> | <mark>Espacio principal de asignación unicast global.</mark> |
| <mark>fe80::/10</mark> | <mark>Link-local.</mark> |
| <mark>fc00::/7</mark> | <mark>Unique Local Address; fd00::/8 para asignación local.</mark> |
| <mark>ff00::/8</mark> | <mark>Multicast.</mark> |
| <mark>2001:db8::/32</mark> | <mark>Documentación.</mark> |
| <mark>3fff::/20</mark> | <mark>Prefijo adicional para documentación (RFC 9637).</mark> |

IPv6: unicast, multicast y anycast; sin broadcast. /64 habitual para SLAAC; /127 en enlaces punto a punto.

| Multicast IPv6 | Destinatarios |
| --- | --- |
| <mark>ff02::1</mark> | <mark>Todos los nodos del enlace.</mark> |
| <mark>ff02::2</mark> | <mark>Todos los routers del enlace.</mark> |
| <mark>ff02::1:ff00:0/104</mark> | <mark>Grupo solicited-node, completado con los 24 bits inferiores de la dirección correspondiente.</mark> |

ULA local: fd00::/8, identificador global 40 bits, subred 16 e interfaz 64. fec0::/10 (site-local): obsoleto.

Un /48 permite 65 536 subredes /64.

### 5.2. Cabecera y extensiones

| Campo | Bits |
| --- | --- |
| Version | 4 |
| Traffic Class | 8 |
| Flow Label | 20 |
| Payload Length | 16 |
| Next Header | 8 |
| Hop Limit | 8 |
| Source Address | 128 |
| Destination Address | 128 |

<mark>Cabecera IPv6: 40 octetos, sin checksum ni campos de fragmentación. Next Header encadena extensiones (Hop-by-Hop, Routing, Fragment, Destination Options, AH, ESP) o identifica protocolo superior.</mark>

<mark>Solo el nodo de origen fragmenta IPv6 mediante cabecera Fragment; routers no fragmentan. MTU mínima: 1280 octetos. ICMPv6 Packet Too Big facilita PMTUD.</mark>

![Cabecera IPv6 base de 40 octetos con campos iniciales en palabras de 32 bits y dos direcciones de 128 bits agrupadas.](../../recursos/imagenes/ipv6-cabecera-bits.svg)

### 5.3. Neighbor Discovery y configuración

<mark>NDP (Neighbor Discovery Protocol): ICMPv6 para vecinos, routers, direcciones de enlace y alcanzabilidad.</mark>

| Mensaje | Tipo ICMPv6 | Función |
| --- | --- | --- |
| Router Solicitation | 133 | Solicitar anuncios de router. |
| Router Advertisement | 134 | Anunciar parámetros y prefijos. |
| Neighbor Solicitation | 135 | Resolver vecinos o comprobar direcciones. |
| Neighbor Advertisement | 136 | Anunciar información de vecino. |
| Redirect | 137 | Indicar un siguiente salto mejor. |

SLAAC (Stateless Address Autoconfiguration) forma direcciones a partir de un prefijo apto para autoconfiguración que el router anuncia con el indicador A activado. DAD comprueba si una dirección unicast tentativa ya se usa en el enlace. DHCPv6 proporciona direcciones o parámetros. Para aprender un router por defecto mediante NDP, el host utiliza el campo `Router Lifetime` del anuncio. <mark>Un valor cero excluye al emisor como router por defecto, aunque el anuncio puede seguir proporcionando prefijos válidos.</mark>

Identificador de interfaz: estable opaco, temporal de privacidad o EUI-64 modificado histórico (inserta ff:fe en MAC e invierte bit universal/local). No es obligatorio derivarlo de MAC.

### 5.4. Coexistencia y transición

| Técnica | Función |
| --- | --- |
| Dual stack | Funcionamiento simultáneo de IPv4 e IPv6. |
| Túnel | Encapsulación de un protocolo sobre otro. |
| NAT64 / DNS64 | Acceso de clientes IPv6 a servicios IPv4 mediante traducción y síntesis DNS. |
| 464XLAT | Traducción combinada para aplicaciones IPv4 sobre redes IPv6. |

<mark>6to4: IPv6 sobre IPv4 (protocolo IP 41), prefijo 2002::/16. Teredo: IPv6 en UDP/IPv4 para atravesar determinados NAT. Ambos históricos. IPv6 no garantiza cifrado.</mark>

IPv4-mapped (`::ffff:192.0.2.10`): representación en determinadas API IPv6, no traducción por sí sola.

## 6. Protocolos de control de Internet

### 6.1. ICMP e ICMPv6

<mark>ICMP (Internet Control Message Protocol): errores y condiciones de red; no usa puertos TCP/UDP.</mark>

| Mensaje | ICMPv4 | ICMPv6 |
| --- | --- | --- |
| Echo Request | 8 | 128 |
| <mark>Echo Reply</mark> | <mark>0</mark> | <mark>129</mark> |
| Destination Unreachable | 3 | 1 |
| Time Exceeded | 11 | 3 |
| Parameter Problem | 12 | 4 |
| Packet Too Big | Tipo 3, código 4 para fragmentación necesaria | 2 |

<mark>Ping: Echo Request/Reply; traceroute: expiración TTL/Hop Limit, sondas UDP/ICMP/TCP según herramienta. El descubrimiento por sondeos de la capa de paquetización puede funcionar sin recibir esos mensajes ICMP (RFC 8899).</mark>

### 6.2. Multicast

<mark>IGMP: pertenencia multicast IPv4; IGMPv3 filtra por fuentes. MLD (Multicast Listener Discovery): equivalente IPv6 sobre ICMPv6. PIM: encaminamiento multicast.</mark>

### 6.3. Identificadores de protocolo IP

| Protocolo | Número |
| --- | --- |
| ICMP | 1 |
| IGMP | 2 |
| TCP | 6 |
| UDP | 17 |
| IPv6 encapsulado | 41 |
| RSVP | 46 |
| GRE | 47 |
| ESP | 50 |
| AH | 51 |
| ICMPv6 | 58 |
| EIGRP | 88 |
| OSPF | 89 |
| VRRP | 112 |
| SCTP | 132 |

<mark>Los números de protocolo identifican el contenido IP y son independientes de los números de puerto.</mark>

RSVP (RFC 2205, protocolo IP 46): señalización de reservas de recursos (IntServ), no transporta datos ni garantiza admisión.

## 7. Capa de transporte

### 7.1. Puertos y sockets

<mark>Puertos TCP/UDP: 16 bits. IANA: sistema 0–1023, usuario 1024–49151, dinámicos/privados 49152–65535. Rango efímero depende del SO.</mark>

Flujo: IP y puerto origen, IP y puerto destino, protocolo (5-tupla). Socket: abstracción de comunicación del SO.

### 7.2. UDP

<mark>UDP (RFC 768): datagramas sin conexión ni garantías propias de entrega u orden.</mark>

| Campo | Bits |
| --- | --- |
| Source Port | 16 |
| Destination Port | 16 |
| Length | 16 |
| Checksum | 16 |

<mark>UDP: cabecera de 8 octetos. `Length` incluye cabecera y datos, salvo en jumbogramas UDP que superan 65 535 octetos, donde vale 0 (RFC 2675). Checksum opcional en IPv4, generalmente obligatorio en IPv6 (excepciones normativas).</mark>

![Cabecera UDP de ocho octetos, cuatro campos de 16 bits.](../../recursos/imagenes/udp-cabecera-bits.svg)

### 7.3. TCP

<mark>TCP keepalive: sondeos opcionales de conexión inactiva; distinto de HTTP keep-alive.</mark>

<mark>TCP (Transmission Control Protocol, RFC 9293, sustituye RFC 793): flujo de octetos fiable, ordenado, bidireccional y orientado a conexión; no conserva fronteras de mensajes.</mark>

| Campo | Bits | Función |
| --- | --- | --- |
| Source / Destination Port | 16 cada uno | Multiplexación. |
| Sequence Number | 32 | Posición de datos en el flujo. |
| Acknowledgment Number | 32 | El siguiente número de secuencia esperado. |
| <mark>Data Offset</mark> | <mark>4</mark> | <mark>Longitud de cabecera en palabras de 32 bits.</mark> |
| Reserved y flags | 12 en conjunto | Bits reservados e indicadores de control. |
| Window | 16 | Ventana de recepción anunciada. |
| Checksum | 16 | Comprobación de cabecera y datos con pseudocabecera. |
| Urgent Pointer | 16 | Información urgente cuando procede. |
| Options y Padding | Variable | MSS, Window Scale, SACK, timestamps, etc. |

La cabecera mide entre 20 y 60 octetos.

| Indicador TCP | Significado |
| --- | --- |
| SYN | Sincronización de números de secuencia. |
| ACK | Campo de confirmación válido. |
| FIN | El emisor no enviará más datos en ese sentido. |
| RST | Reinicio o rechazo de conexión. |
| PSH | Solicitud de entrega pronta de datos a la aplicación. |
| URG | Campo Urgent Pointer significativo. |
| ECE / CWR | Señalización de congestión explícita (ECN). |

La opción MSS anuncia el máximo de datos TCP que el receptor admite por segmento. Su cálculo parte de la MTU y descuenta las cabeceras fijas de IP y TCP. Con MTU de 1500 octetos, son 1460 octetos en IPv4 y 1440 en IPv6. Al enviar un segmento, las opciones o extensiones presentes reducen la carga útil efectiva (RFC 6691). Window Scale amplía ventana de recepción mediante factor negociado.

![Cabecera TCP mínima de 20 octetos, campos y tamaños proporcionales por palabra de 32 bits.](../../recursos/imagenes/tcp-cabecera-bits.svg)

### 7.4. Establecimiento y cierre

**Establecimiento TCP mediante saludo de tres pasos**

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
    A["Cliente: SYN, seq = x"] --> B["Servidor: SYN + ACK, seq = y, ack = x + 1"]
    B --> C["Cliente: ACK, ack = y + 1"]
    C --> D["Conexión establecida"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>SYN y FIN consumen un número de secuencia. Cierre ordenado por sentido con FIN/ACK (habitualmente cuatro segmentos); RST aborta; TIME_WAIT trata segmentos retrasados y retransmisiones de cierre.</mark>

### 7.5. Fiabilidad, flujo y congestión

| Mecanismo | Función |
| --- | --- |
| Números de secuencia y ACK | Orden y confirmación de datos. |
| RTO (Retransmission Timeout) | Retransmisión tras expiración del temporizador. |
| Persistencia (sondeo de ventana cero) | Cuando el receptor anuncia ventana cero, el emisor realiza sondeos periódicos para conocer si se ha reabierto. Así evita quedar bloqueado si se pierde el anuncio de reapertura. No es keepalive. |
| <mark>SACK (Selective Acknowledgment)</mark> | <mark>Informa de bloques recibidos fuera de orden.</mark> |
| Ventana de recepción (rwnd) | Control de flujo para no saturar al receptor. |
| <mark>Ventana de congestión (cwnd)</mark> | <mark>Limita datos pendientes según condiciones de red.</mark> |
| Slow start | Incremento inicial rápido de ventana de congestión. |
| Congestion avoidance | Ajuste de ventana para limitar congestión. |
| Fast retransmit / recovery | Recuperación ante indicios de pérdida sin esperar necesariamente al RTO. |

<mark>Límite de envío: ventanas rwnd y cwnd. Algoritmos de congestión: Reno, CUBIC, BBR.</mark>

<mark>El ACK acumulativo indica el primer número de secuencia que falta y confirma los octetos anteriores recibidos de forma contigua. Si llegan datos posteriores a un hueco, SACK permite informar de esos bloques sin adelantar el ACK acumulativo.</mark> Una ventana anunciada de cero indica que temporalmente el receptor no admite más datos ordinarios.

### 7.6. Comparación y otros transportes

| Característica | TCP | UDP |
| --- | --- | --- |
| Servicio | Flujo de octetos. | Datagramas. |
| Conexión | Sí. | No en el protocolo. |
| Orden y retransmisión | Incorporados. | No incorporados. |
| <mark>Cabecera mínima</mark> | <mark>20 octetos.</mark> | <mark>8 octetos.</mark> |
| Ejemplos | SSH, SMTP, HTTP/1.1 y HTTP/2. | DNS habitual, DHCP, RTP, QUIC. |

<mark>SCTP: mensajes, múltiples flujos y multihoming. QUIC (RFC 9000): sobre UDP, TLS 1.3, congestión y flujos fiables multiplexados; base de HTTP/3.</mark>

## 8. Protocolos de aplicación

### 8.1. Resolución y configuración

<mark>DNS: resolución y registros distribuidos; UDP/TCP 53, TCP no solo para transferencias. DHCP: configuración de red; DHCPv6 UDP 546 cliente y 547 servidor.</mark>

### 8.2. Protocolos y puertos habituales

| Protocolo | Transporte y puerto | Función |
| --- | --- | --- |
| FTP | TCP 21 control; TCP 20 datos en modo activo clásico | Transferencia de archivos. |
| SSH / SFTP | TCP 22 | Administración y transferencia segura. |
| Telnet | TCP 23 | Terminal remoto sin protección criptográfica propia. |
| SMTP | TCP 25, 587, 465 | Transferencia y envío de correo. |
| DNS | UDP/TCP 53 | Resolución de nombres y otros registros. |
| DHCPv4 | UDP 67/68 | Configuración automática. |
| TFTP | UDP 69 para solicitud inicial | Transferencia sencilla de archivos. |
| HTTP | TCP 80 | Servicios web. |
| Kerberos | UDP/TCP 88 | Autenticación. |
| POP3 | TCP 110/995 | Acceso a correo. |
| <mark>NTP</mark> | <mark>UDP 123</mark> | <mark>Sincronización temporal.</mark> |
| IMAP | TCP 143/993 | Acceso a correo. |
| SNMP | UDP 161/162 habitualmente | Gestión y notificaciones. |
| LDAP | TCP 389/636 | Directorios. |
| <mark>HTTPS</mark> | <mark>TCP 443; UDP 443 para HTTP/3 habitual</mark> | <mark>Web protegida.</mark> |
| SMB | TCP 445 | Compartición de recursos. |
| Syslog | UDP 514; TCP 6514 con TLS | Registro de eventos. |
| SIP | UDP/TCP 5060; TLS 5061 habitual | Señalización multimedia. |
| DHCPv6 | UDP 546/547 | Configuración IPv6. |
| RDP | TCP/UDP 3389 habitualmente | Escritorio remoto. |
| <mark>DNS sobre TLS (DoT)</mark> | <mark>TCP 853</mark> | <mark>Resolución DNS cifrada.</mark> |
| FTPS implícito | TCP 990 control, 989 datos activo convencional | Transferencia FTP protegida mediante TLS. |
| NNTP / NNTPS | TCP 119 / 563 | Distribución de noticias. |
| ONC RPC rpcbind | TCP/UDP 111 | Localización de servicios RPC. |
| NFS | 2049; TCP habitual en NFSv4 | Acceso a sistemas de archivos. |
| NetBIOS sobre TCP/IP | UDP 137/138 y TCP 139 | Servicios de nombres, datagramas y sesiones. |
| IPP / LPD | TCP 631 / 515 | Impresión en red. |
| rsync en modo daemon | TCP 873 | Sincronización de archivos. |
| MySQL / PostgreSQL | TCP 3306 / 5432 | Acceso a bases de datos. |
| SQL Server / Oracle Listener | TCP 1433 / 1521 | Acceso a bases de datos. |

<mark>Puertos: convenciones, no prueba de aplicación. TFTP usa otros identificadores de transferencia tras solicitud inicial.</mark>

RPC: familia de invocación remota, sin puerto universal. ONC RPC usa XDR y sirve de base a NFS. CIFS: denominación histórica relacionada con SMB1.

<mark>FTP activo: cliente indica extremo de datos (PORT/EPRT), servidor inicia conexión. Pasivo: servidor anuncia extremo (PASV/EPSV), cliente inicia control y datos.</mark>

FTP (RFC 959): `TYPE A` ASCII (conversión de texto), `TYPE I` imagen/binario (preserva octetos). FTP no cifra; FTPS añade TLS; SFTP usa SSH.

### 8.3. Comunicación multimedia

<mark>RTP: multimedia con secuencia y marcas temporales, sin garantía de entrega. RTCP: control y calidad; SIP: establece/modifica/termina sesiones; SDP: describe parámetros; SRTP: protección de RTP.</mark>

## 9. Diagnóstico integrado

### 9.1. Análisis por capas

| Nivel | Comprobación |
| --- | --- |
| Física | Enlace, señal, cableado. |
| Enlace | VLAN, MAC, vecinos y errores de trama. |
| <mark>Internet</mark> | <mark>Dirección, prefijo, puerta de enlace, rutas e ICMP.</mark> |
| Transporte | Puertos, establecimiento TCP, pérdidas y retransmisiones. |
| Aplicación | DNS, respuesta del servicio, autenticación y configuración. |

### 9.2. Comandos de diagnóstico

| Función | Linux | Windows |
| --- | --- | --- |
| Direcciones | `ip addr` | `Get-NetIPConfiguration` |
| Rutas | `ip route` / `ip -6 route` | `Get-NetRoute` |
| Vecinos | `ip neigh` | `Get-NetNeighbor` / `arp -a` |
| TCP | `ss -tan` | `Get-NetTCPConnection` / `netstat -ano` |
| DNS | `dig` | `Resolve-DnsName` / `nslookup` |
| Conectividad | `ping` / `traceroute` | `ping` / `tracert` |
| Puerto TCP | `nc -vz` | `Test-NetConnection -Port` |

<mark>`ss -tan`: TCP, todos los estados, sin resolución de nombres ni servicios. Una conexión TCP correcta no garantiza TLS ni aplicación. Wireshark: filtros `arp`, `icmpv6`, `tcp.flags.syn == 1` y `dns` (capturas autorizadas).</mark>

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [UIT-T X.200: modelo OSI](https://www.itu.int/rec/T-REC-X.200/en).
- [RFC 1122: requisitos de hosts de Internet](https://www.rfc-editor.org/rfc/rfc1122).
- [RFC 1661: PPP](https://www.rfc-editor.org/rfc/rfc1661).
- [RFC 1878: máscaras IPv4](https://www.rfc-editor.org/rfc/rfc1878).
- [RFC 4193: ULA IPv6](https://www.rfc-editor.org/rfc/rfc4193).
- [RFC 7217: identificadores IPv6 estables](https://www.rfc-editor.org/rfc/rfc7217).
- [RFC 7323: extensiones TCP](https://www.rfc-editor.org/rfc/rfc7323).
- [RFC 7868: EIGRP](https://www.rfc-editor.org/rfc/rfc7868).
- [RFC 959: FTP](https://www.rfc-editor.org/rfc/rfc959).
- [RFC 826: ARP](https://www.rfc-editor.org/rfc/rfc826).
- [RFC 791: IPv4](https://www.rfc-editor.org/rfc/rfc791).
- [RFC 4632: CIDR](https://www.rfc-editor.org/rfc/rfc4632).
- [RFC 1918: direcciones privadas](https://www.rfc-editor.org/rfc/rfc1918).
- [RFC 3021: prefijos /31](https://www.rfc-editor.org/rfc/rfc3021).
- [RFC 8200: IPv6](https://www.rfc-editor.org/rfc/rfc8200).
- [RFC 4291: direccionamiento IPv6](https://www.rfc-editor.org/rfc/rfc4291).
- [RFC 9637: ampliación del espacio IPv6 para documentación](https://www.rfc-editor.org/rfc/rfc9637.html).
- [RFC 5952: representación textual IPv6](https://www.rfc-editor.org/rfc/rfc5952).
- [RFC 4861: Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861).
- [RFC 4862: SLAAC](https://www.rfc-editor.org/rfc/rfc4862).
- [RFC 4443: ICMPv6](https://www.rfc-editor.org/rfc/rfc4443).
- [RFC 792: ICMP](https://www.rfc-editor.org/rfc/rfc792).
- [RFC 768: UDP](https://www.rfc-editor.org/rfc/rfc768).
- [RFC 6691: cálculo de MSS en TCP](https://www.rfc-editor.org/rfc/rfc6691).
- [RFC 9293: TCP](https://www.rfc-editor.org/rfc/rfc9293).
- [RFC 9000: QUIC](https://www.rfc-editor.org/rfc/rfc9000).
- [RFC 4271: BGP-4](https://www.rfc-editor.org/rfc/rfc4271).
- [RFC 2328: OSPFv2](https://www.rfc-editor.org/rfc/rfc2328).
- [IANA: números de protocolo](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml).
- [IANA: puertos de servicio](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml).
- [IANA: direcciones IPv4 especiales](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml).
- [Cisco: temporizadores RIP](https://docs.manage.security.cisco.com/cdfmc/c_rip_timers.html).
- [RFC 2205: Resource ReSerVation Protocol](https://www.rfc-editor.org/rfc/rfc2205).
- [RFC 3031: arquitectura MPLS](https://www.rfc-editor.org/rfc/rfc3031).
- [Netfilter: NAT en nftables](https://wiki.nftables.org/wiki-nftables/index.php/Performing_Network_Address_Translation_(NAT)).
