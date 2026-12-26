# Anexo explicativo de tests · IV.7. El modelo TCP/IP y el modelo de referencia de interconexión de sistemas abiertos (OSI) de ISO. Protocolos TCP/IP.

[Cuestionario y solucionario](../bloque-04-tema-07.md)

## Pregunta 1 · A

En IPv6, solo el nodo de origen puede añadir la cabecera de fragmentación y dividir un paquete. Si un router encuentra que el paquete supera la MTU de salida, lo descarta e informa mediante ICMPv6 Packet Too Big. [RFC 8200, § 4.5](https://www.rfc-editor.org/rfc/rfc8200.html#section-4.5) · [RFC 4443, § 3.2](https://www.rfc-editor.org/rfc/rfc4443.html#section-3.2) · [Bloque IV, tema 7, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#52-cabecera-y-extensiones).

## Pregunta 2 · C

DNS sobre TLS (DoT) cifra el intercambio DNS con TLS y el servidor escucha de forma predeterminada en TCP 853. Es una modalidad de resolución distinta de DoH, que transporta DNS sobre HTTPS. [RFC 7858](https://www.rfc-editor.org/rfc/rfc7858.html) · [Bloque IV, tema 7, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#82-protocolos-y-puertos-habituales).

## Pregunta 3 · B

Un enlace apto para IPv6 debe poder transportar paquetes IPv6 de 1 280 octetos como mínimo. Si el medio admite unidades más pequeñas, la adaptación se resuelve por debajo de IPv6. [RFC 8200, § 5](https://www.rfc-editor.org/rfc/rfc8200.html#section-5) · [Bloque IV, tema 7, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#52-cabecera-y-extensiones).

## Pregunta 4 · C

El campo IHL tiene cuatro bits, por lo que su valor máximo es 15. Como cuenta palabras de 32 bits, la cabecera con todas las opciones puede medir 15 × 4 = 60 octetos. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [Bloque IV, tema 7, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#31-características-y-cabecera).

## Pregunta 5 · B

BGP-4 establece sus sesiones mediante TCP y escucha en el puerto 179. TCP proporciona un flujo fiable para los mensajes de intercambio de rutas. [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 6 · D

VRRP permite que varios routers respalden una puerta de enlace virtual compartida. Sus anuncios viajan directamente sobre IP con el identificador de protocolo 112. [RFC 9568](https://www.rfc-editor.org/rfc/rfc9568.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento) · [Bloque IV, tema 7, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#63-identificadores-de-protocolo-ip).

## Pregunta 7 · C

El bloque `127.0.0.0/8` está reservado para el bucle local IPv4, con `127.0.0.1` como dirección habitual. El tráfico dirigido a ese bloque se procesa dentro del equipo. [IANA, registro IPv4 de uso especial](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml) · [Bloque IV, tema 7, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#34-direcciones-especiales).

## Pregunta 8 · D

NAPT (Network Address Port Translation), también denominado PAT, traduce la dirección y el identificador de transporte. La asignación de puertos distintos permite devolver cada respuesta al equipo y al flujo correspondientes. [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html) · [Bloque IV, tema 7, § 4.6](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#46-nat).

## Pregunta 9 · C

MLD (Multicast Listener Discovery) permite a los routers IPv6 conocer los grupos multicast a los que están suscritos los nodos de un enlace. Sus mensajes se transportan sobre ICMPv6. [RFC 9777](https://www.rfc-editor.org/rfc/rfc9777.html) · [Bloque IV, tema 7, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#62-multicast).

## Pregunta 10 · C

Window Scale negocia un desplazamiento que permite interpretar el valor de ventana con un factor de escala. Así se anuncia una ventana de recepción mayor conservando el campo de 16 bits. [RFC 7323](https://www.rfc-editor.org/rfc/rfc7323.html) · [Bloque IV, tema 7, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#73-tcp) · [Bloque IV, tema 7, § 7.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#75-fiabilidad-flujo-y-congestión).

## Pregunta 11 · C

El RFC 9293 reúne la especificación de TCP y sustituye al RFC 793. Describe la cabecera, el establecimiento, la transferencia y el cierre de conexiones. [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) · [Bloque IV, tema 7, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#73-tcp).

## Pregunta 12 · D

La arquitectura de Internet del RFC 1122 distingue las capas de enlace, Internet, transporte y aplicación. El RFC 1122 detalla las tres capas inferiores y remite a un documento complementario para aplicación. [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html) · [Bloque IV, tema 7, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#13-modelo-tcpip).

## Pregunta 13 · A

En la cabecera base IPv6, Flow Label tiene 20 bits y Traffic Class tiene 8. La etiqueta permite identificar paquetes que pertenecen a un mismo flujo. [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) · [Bloque IV, tema 7, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#52-cabecera-y-extensiones).

## Pregunta 14 · A

Router Advertisement permite anunciar prefijos de enlace, información sobre el router predeterminado y otros parámetros de IPv6. Los hosts usan estos anuncios en la configuración del enlace. [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html) · [Bloque IV, tema 7, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#53-neighbor-discovery-y-configuración).

## Pregunta 15 · C

IHL (Internet Header Length) mide la cabecera IPv4 en palabras de 32 bits, equivalentes a cuatro octetos. Un valor de 5 indica una cabecera de 20 octetos. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [Bloque IV, tema 7, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#31-características-y-cabecera).

## Pregunta 16 · A

SCTP (Stream Control Transmission Protocol) conserva los límites de los mensajes, admite varios flujos por asociación y permite que un extremo use varias direcciones IP. Esta última capacidad se denomina multihoming. [RFC 9260](https://www.rfc-editor.org/rfc/rfc9260.html) · [Bloque IV, tema 7, § 7.6](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#76-comparación-y-otros-transportes).

## Pregunta 17 · A

FIN señala que el extremo que lo envía ha terminado de transmitir en ese sentido. El sentido contrario puede seguir llevando datos hasta que también se cierre. [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) · [Bloque IV, tema 7, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#73-tcp) · [Bloque IV, tema 7, § 7.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#74-establecimiento-y-cierre).

## Pregunta 18 · A

El bloque `169.254.0.0/16` se reserva para autoconfiguración IPv4 de enlace local. Su alcance es el enlace inmediato, mientras que los bloques privados de RFC 1918 pueden encaminarse dentro de redes privadas. [RFC 3927](https://www.rfc-editor.org/rfc/rfc3927.html) · [Bloque IV, tema 7, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#34-direcciones-especiales).

## Pregunta 19 · B

OSPF asigna el identificador `0.0.0.0` al área troncal, llamada área 0. En un diseño multiárea, este backbone proporciona el camino lógico para el intercambio de rutas entre áreas. [RFC 2328](https://www.rfc-editor.org/rfc/rfc2328.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 20 · B

El RFC 3021 permite prefijos `/31` en enlaces IPv4 punto a punto. Las dos direcciones del bloque identifican los extremos del enlace y ambas se pueden asignar. [RFC 3021](https://www.rfc-editor.org/rfc/rfc3021.html) · [Bloque IV, tema 7, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#41-máscaras-y-prefijos).

## Pregunta 21 · C

El cliente envía la solicitud inicial de TFTP al puerto UDP 69 del servidor. Después, la transferencia usa los identificadores UDP de transferencia elegidos por los participantes. [RFC 1350](https://www.rfc-editor.org/rfc/rfc1350.html) · [Bloque IV, tema 7, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#82-protocolos-y-puertos-habituales).

## Pregunta 22 · D

RIPv2 envía habitualmente sus actualizaciones multicast a `224.0.0.9` en el enlace. El grupo está reservado para routers que participan en RIPv2. [RFC 2453](https://www.rfc-editor.org/rfc/rfc2453.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 23 · A

La dirección IPv6 `::1` identifica el bucle local del equipo. Permite que una aplicación contacte con un servicio del mismo host sin enviar paquetes al enlace. [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html) · [Bloque IV, tema 7, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#51-direccionamiento).

## Pregunta 24 · B

El primer octeto pendiente es el 1200, por lo que ese es el valor del ACK acumulativo. El bloque posterior puede notificarse mediante SACK si se negoció la opción, pero no adelanta el ACK mientras siga el hueco. [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) · [RFC 2018](https://www.rfc-editor.org/rfc/rfc2018.html) · [Bloque IV, tema 7, § 7.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#75-fiabilidad-flujo-y-congestión).

## Pregunta 25 · B

RIPng usa UDP 521 para el intercambio de rutas IPv6. RIPv2 es la variante para IPv4 y usa UDP 520. [RFC 2080](https://www.rfc-editor.org/rfc/rfc2080.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 26 · C

La recomendación UIT-T X.200 define el modelo de referencia básico de interconexión de sistemas abiertos. Organiza las funciones de comunicación en siete capas. [UIT-T X.200](https://www.itu.int/rec/T-REC-X.200/en) · [Bloque IV, tema 7, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#12-modelo-osi).

## Pregunta 27 · B

El bloque `100.64.0.0/10` es espacio compartido para proveedores que despliegan traducción de direcciones a escala de operador (CGN). Es una asignación distinta de los bloques privados de RFC 1918. [RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html) · [Bloque IV, tema 7, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#34-direcciones-especiales) · [Bloque IV, tema 7, § 4.6](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#46-nat).

## Pregunta 28 · A

Protocol identifica el protocolo que recibe la carga útil del datagrama IPv4. Por ejemplo, el valor 6 indica TCP y el 17 indica UDP. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [IANA, números de protocolo IP](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml) · [Bloque IV, tema 7, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#31-características-y-cabecera) · [Bloque IV, tema 7, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#63-identificadores-de-protocolo-ip).

## Pregunta 29 · A

La SDU (Service Data Unit) es la unidad entregada al servicio de una capa. La capa construye su PDU al aplicar la información de control que corresponde al protocolo. [Bloque IV, tema 7, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#11-comunicación-por-capas).

## Pregunta 30 · D

DAD (Duplicate Address Detection) comprueba si otra interfaz del enlace está usando una dirección IPv6 tentativa antes de asignarla. Forma parte del proceso de configuración de direcciones IPv6. [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html) · [Bloque IV, tema 7, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#53-neighbor-discovery-y-configuración).

## Pregunta 31 · A

RSVP (Resource ReSerVation Protocol) usa el número de protocolo IP 46. Sus mensajes señalizan las solicitudes de reserva de recursos a lo largo de un trayecto. [RFC 2205](https://www.rfc-editor.org/rfc/rfc2205.html) · [IANA, números de protocolo IP](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml) · [Bloque IV, tema 7, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#63-identificadores-de-protocolo-ip).

## Pregunta 32 · D

El tipo 128 de ICMPv6 identifica Echo Request, la solicitud de eco. Echo Reply utiliza el tipo 129. [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443.html) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 33 · B

La capa de presentación trata la sintaxis de los datos intercambiados por las aplicaciones. Puede convertir entre una representación local y la sintaxis de transferencia acordada. [UIT-T X.200](https://www.itu.int/rec/T-REC-X.200/en) · [Bloque IV, tema 7, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#12-modelo-osi).

## Pregunta 34 · D

La utilidad `ss` muestra el estado de los sockets en Linux. En `ss -tan`, `-t` selecciona TCP, `-a` incluye sockets en escucha y sin escucha, y `-n` evita la resolución de nombres de servicio. [Manual de ss, iproute2](https://man7.org/linux/man-pages/man8/ss.8.html) · [Bloque IV, tema 7, § 9.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#92-comandos-de-diagnóstico).

## Pregunta 35 · B

ICMPv6 usa el tipo 2 para Packet Too Big. El mensaje informa de la MTU del siguiente enlace, dato que el origen utiliza para ajustar el tamaño de sus paquetes. [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443.html) · [Bloque IV, tema 7, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#52-cabecera-y-extensiones) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 36 · A

CLNP (Connectionless Network Protocol) presta el servicio de red OSI sin conexión. Envía unidades de datos de forma independiente, sin establecer previamente una conexión de capa de red. [RFC 994](https://www.rfc-editor.org/rfc/rfc994.html) · [Bloque IV, tema 7, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#12-modelo-osi).

## Pregunta 37 · A

La cabecera UDP dedica 16 bits a cada puerto, a la longitud y a la suma de comprobación. Los cuatro campos suman 64 bits, equivalentes a 8 octetos. [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html) · [Bloque IV, tema 7, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#72-udp).

## Pregunta 38 · D

PPPoE (PPP over Ethernet) permite transportar sesiones PPP en tramas Ethernet. Su fase de descubrimiento identifica el extremo con el que se establece la sesión. [RFC 2516](https://www.rfc-editor.org/rfc/rfc2516.html) · [Bloque IV, tema 7, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#21-direcciones-y-tramas).

## Pregunta 39 · C

El algoritmo DUAL (Diffusing Update Algorithm) calcula rutas y ayuda a mantener trayectos libres de bucles en EIGRP. La especificación de EIGRP lo identifica como su algoritmo de encaminamiento. [RFC 7868](https://www.rfc-editor.org/rfc/rfc7868.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 40 · B

Neighbor Solicitation corresponde al tipo 135 de ICMPv6. Entre sus funciones está solicitar la dirección de enlace de un vecino IPv6. [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html) · [Bloque IV, tema 7, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#53-neighbor-discovery-y-configuración) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 41 · C

OSPF construye una base de datos de estado de enlace y aplica el algoritmo SPF de Dijkstra para obtener el árbol de caminos de menor coste. Ese árbol sirve de base para instalar rutas. [RFC 2328](https://www.rfc-editor.org/rfc/rfc2328.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 42 · A

DNS64 sintetiza un registro AAAA a partir de un registro A cuando procede. En una arquitectura con NAT64, la dirección IPv6 resultante conduce al traductor que permite llegar al destino IPv4. [RFC 6147](https://www.rfc-editor.org/rfc/rfc6147.html) · [Bloque IV, tema 7, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#54-coexistencia-y-transición).

## Pregunta 43 · D

RARP (Reverse Address Resolution Protocol) permitía a un equipo averiguar su dirección de red a partir de su dirección de enlace. ARP resuelve en el sentido habitual de dirección IPv4 a dirección de enlace. [RFC 903](https://www.rfc-editor.org/rfc/rfc903.html) · [Bloque IV, tema 7, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#22-arp).

## Pregunta 44 · D

RIPE NCC es el registro regional de Internet que asigna recursos numéricos, como bloques IP y números de sistema autónomo, en Europa, Oriente Medio y partes de Asia Central. [RIPE NCC, servicios y ámbito](https://www.ripe.net/about-us/what-we-do/list-of-ripe-ncc-services/) · [Bloque IV, tema 7, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#44-tabla-de-rutas).

## Pregunta 45 · A

Next Header identifica el elemento que sigue a la cabecera IPv6. Puede indicar una cabecera de extensión, un protocolo de nivel superior o el valor reservado para ausencia de cabecera siguiente. [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) · [Bloque IV, tema 7, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#52-cabecera-y-extensiones).

## Pregunta 46 · C

El bloque `198.51.100.0/24` es TEST-NET-2. Se reserva para ejemplos y documentación junto a TEST-NET-1 y TEST-NET-3. [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html) · [Bloque IV, tema 7, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#34-direcciones-especiales).

## Pregunta 47 · C

La cabecera IPv4 sin opciones ocupa cinco palabras de 32 bits. Por tanto, el mínimo es 5 × 4 = 20 octetos y el campo IHL vale 5. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [Bloque IV, tema 7, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#31-características-y-cabecera).

## Pregunta 48 · B

Tras descontar los 20 octetos de cabecera quedan 1479. El mayor múltiplo de 8 que cabe es 1472, por lo que el segundo fragmento empieza en el octeto 1472 de la carga original y su Fragment Offset vale 1472 ÷ 8 = 184. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [Bloque IV, tema 7, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#32-fragmentación-y-mtu).

## Pregunta 49 · B

DF (Don't Fragment) indica que el datagrama IPv4 debe conservarse entero. Si supera la MTU de salida y requiere fragmentación, el router lo descarta y puede comunicar la condición mediante ICMP. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) · [Bloque IV, tema 7, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#32-fragmentación-y-mtu).

## Pregunta 50 · D

El RFC 8200 especifica IPv6 y sustituye al RFC 2460. Define la cabecera base, las extensiones y el comportamiento de fragmentación. [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) · [Bloque IV, tema 7, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#51-direccionamiento).

## Pregunta 51 · A

Confirm se entrega al usuario que inició el servicio confirmado y le comunica su resultado. Response es la primitiva que emite el usuario remoto al responder a la indicación. [UIT-T X.210](https://www.itu.int/rec/T-REC-X.210/en) · [Bloque IV, tema 7, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#11-comunicación-por-capas).

## Pregunta 52 · D

Neighbor Discovery utiliza mensajes ICMPv6 para descubrir routers y vecinos y gestionar información de enlace. Router Advertisement y Neighbor Solicitation son dos de sus tipos. [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html) · [Bloque IV, tema 7, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#53-neighbor-discovery-y-configuración) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 53 · C

Neighbor Advertisement es el tipo 136 de ICMPv6. Puede responder a Neighbor Solicitation o anunciar de forma espontánea un cambio de dirección de enlace. [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html) · [Bloque IV, tema 7, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#53-neighbor-discovery-y-configuración) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 54 · B

El tipo 11 de ICMPv4 identifica Time Exceeded. Sus códigos distinguen el agotamiento del TTL durante el reenvío y la expiración del tiempo de reensamblado. [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 55 · B

La dirección `ff02::2` identifica a todos los routers IPv6 del mismo enlace. El valor de ámbito `2` limita el destino multicast al enlace local. [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html) · [Bloque IV, tema 7, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#51-direccionamiento).

## Pregunta 56 · A

Al enviar a una red remota, la tabla de rutas identifica primero la puerta de enlace del siguiente salto. ARP resuelve la IPv4 de esa puerta de enlace a su dirección de enlace para construir la primera trama. [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html) · [Bloque IV, tema 7, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#22-arp) · [Bloque IV, tema 7, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#44-tabla-de-rutas).

## Pregunta 57 · C

El prefijo `fc00::/7` delimita las direcciones locales únicas (ULA) de IPv6. En el esquema de asignación local definido se usa `fd00::/8`. [RFC 4193](https://www.rfc-editor.org/rfc/rfc4193.html) · [Bloque IV, tema 7, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#51-direccionamiento).

## Pregunta 58 · A

MAC (Media Access Control) es la subcapa de enlace que regula el acceso al medio y define el tratamiento de la trama, incluidas sus direcciones MAC. LLC es la otra subcapa clásica del modelo IEEE 802. [Bloque IV, tema 7, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#21-direcciones-y-tramas).

## Pregunta 59 · B

Una ruta IPv4 `/32` fija los 32 bits de la dirección, de modo que coincide con un único destino. Por eso se denomina ruta de host. [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) · [Bloque IV, tema 7, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#41-máscaras-y-prefijos) · [Bloque IV, tema 7, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#44-tabla-de-rutas).

## Pregunta 60 · A

Cuando coinciden varias rutas instaladas, el reenvío selecciona la que fija más bits del destino. Por ejemplo, si coinciden un `/16` y un `/24`, prevalece el `/24` por ser más específico. [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632.html) · [Bloque IV, tema 7, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#44-tabla-de-rutas).

## Pregunta 61 · B

El RFC 826 especifica el mecanismo de resolución entre direcciones de protocolo y direcciones Ethernet. Su aplicación habitual resuelve una dirección IPv4 del enlace a la dirección MAC correspondiente. [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html) · [Bloque IV, tema 7, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#22-arp).

## Pregunta 62 · C

IPCP (IP Control Protocol) es el protocolo de control de red para IPv4 sobre PPP. Su negociación tiene lugar tras establecer el enlace PPP. [RFC 1332](https://www.rfc-editor.org/rfc/rfc1332.html) · [Bloque IV, tema 7, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#21-direcciones-y-tramas).

## Pregunta 63 · A

IGMP permite que los hosts comuniquen a los routers su pertenencia a grupos multicast IPv4. IGMPv3 añade la posibilidad de expresar el interés por fuentes concretas. [RFC 9776](https://www.rfc-editor.org/rfc/rfc9776.html) · [Bloque IV, tema 7, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#62-multicast).

## Pregunta 64 · A

SACK (Selective Acknowledgment) informa de intervalos de secuencia recibidos fuera de orden. El emisor puede usar esa información para concentrar la retransmisión en los datos pendientes. [RFC 2018](https://www.rfc-editor.org/rfc/rfc2018.html) · [Bloque IV, tema 7, § 7.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#75-fiabilidad-flujo-y-congestión).

## Pregunta 65 · C

VLSM (Variable Length Subnet Mask) aplica prefijos de distintas longitudes dentro de un bloque. Así se asigna a cada subred un tamaño ajustado al número de direcciones que necesita. [Bloque IV, tema 7, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#43-vlsm-y-agregación).

## Pregunta 66 · C

El valor EtherType `0x86DD` indica que la carga útil de la trama Ethernet es un paquete IPv6. ARP e IPv4 tienen valores propios. [RFC 2464](https://www.rfc-editor.org/rfc/rfc2464.html) · [Bloque IV, tema 7, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#21-direcciones-y-tramas).

## Pregunta 67 · C

El campo Length de UDP indica el tamaño total en octetos de la cabecera y la carga útil. Como la cabecera ocupa ocho octetos, 8 es el valor mínimo ordinario. [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html) · [Bloque IV, tema 7, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#72-udp).

## Pregunta 68 · B

Total Length mide en octetos el datagrama IPv4 completo, incluidos la cabecera y los datos. IHL mide solo la cabecera y usa palabras de 32 bits. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [Bloque IV, tema 7, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#31-características-y-cabecera).

## Pregunta 69 · B

La ventana de congestión `cwnd` limita en el emisor los datos sin confirmar que pueden quedar en tránsito según el estado de la red. La ventana anunciada `rwnd` impone el límite derivado de la capacidad del receptor. [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html) · [Bloque IV, tema 7, § 7.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#75-fiabilidad-flujo-y-congestión).

## Pregunta 70 · A

La capa de sesión organiza el diálogo entre entidades de presentación. Entre sus funciones se incluye fijar puntos de sincronización para coordinar o reanudar el intercambio. [UIT-T X.200](https://www.itu.int/rec/T-REC-X.200/en) · [Bloque IV, tema 7, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#12-modelo-osi).

## Pregunta 71 · C

IP identifica ICMPv6 con el número 58 en Next Header. ICMPv4 emplea el número 1 en el campo Protocol de IPv4. [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443.html) · [IANA, números de protocolo IP](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml) · [Bloque IV, tema 7, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#63-identificadores-de-protocolo-ip).

## Pregunta 72 · D

PCI (Protocol Control Information) es la información que las entidades pares intercambian para coordinar su protocolo. Puede incorporarse a la unidad de datos mediante una cabecera o un tráiler. [Bloque IV, tema 7, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#11-comunicación-por-capas).

## Pregunta 73 · A

La cabecera base IPv6 tiene longitud fija de 40 octetos. Las cabeceras de extensión, cuando existen, se encadenan después de ella. [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html) · [Bloque IV, tema 7, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#52-cabecera-y-extensiones).

## Pregunta 74 · B

ICMPv4 asigna el tipo 8 a Echo Request. La respuesta se codifica como tipo 0, Echo Reply. [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 75 · C

El bloque `fe80::/10` identifica el espacio unicast de enlace local en IPv6. Estas direcciones se usan dentro del enlace y su alcance se limita a este. [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html) · [Bloque IV, tema 7, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#51-direccionamiento).

## Pregunta 76 · A

Cada router reduce el TTL (Time to Live) de IPv4 al reenviar el datagrama. Al agotarse el valor, el datagrama se descarta, lo que limita su circulación en caso de bucle. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html) · [Bloque IV, tema 7, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#31-características-y-cabecera) · [Bloque IV, tema 7, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#61-icmp-e-icmpv6).

## Pregunta 77 · C

ISO/IEC 7498-1 especifica el modelo de referencia básico OSI. La recomendación equivalente de UIT-T es X.200. [ISO/IEC 7498-1](https://www.iso.org/standard/20269.html) · [UIT-T X.200](https://www.itu.int/rec/T-REC-X.200/en) · [Bloque IV, tema 7, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#12-modelo-osi).

## Pregunta 78 · D

Ethernet II utiliza el EtherType `0x0806` para identificar ARP. La cabecera Ethernet permite así entregar la carga al módulo de resolución de direcciones. [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html) · [Bloque IV, tema 7, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#21-direcciones-y-tramas) · [Bloque IV, tema 7, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#22-arp).

## Pregunta 79 · C

Router Solicitation permite que el host pida un Router Advertisement sin esperar al próximo anuncio periódico. El mensaje forma parte de Neighbor Discovery. [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html) · [Bloque IV, tema 7, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#53-neighbor-discovery-y-configuración).

## Pregunta 80 · D

En FTP, `TYPE I` selecciona la representación Image, que transporta los octetos de un archivo binario sin conversión de texto. `TYPE A` aplica la representación ASCII. [RFC 959](https://www.rfc-editor.org/rfc/rfc959.html) · [Bloque IV, tema 7, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#82-protocolos-y-puertos-habituales).

## Pregunta 81 · D

Data Offset expresa el tamaño de la cabecera TCP en palabras de 32 bits y señala dónde comienzan los datos. Con valor 5, la cabecera mide 20 octetos y carece de opciones. [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html) · [Bloque IV, tema 7, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#73-tcp).

## Pregunta 82 · B

RTO (Retransmission Timeout) determina el tiempo de espera del temporizador de retransmisión. Cuando expira, TCP retransmite el segmento más antiguo todavía pendiente de confirmación. [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html) · [Bloque IV, tema 7, § 7.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#75-fiabilidad-flujo-y-congestión).

## Pregunta 83 · C

El RFC 1918 reserva `10.0.0.0/8`, `172.16.0.0/12` y `192.168.0.0/16` para uso privado. Los bloques pueden reutilizarse en redes distintas sin asignación pública global. [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html) · [Bloque IV, tema 7, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#34-direcciones-especiales).

## Pregunta 84 · B

LCP (Link Control Protocol) establece, configura y comprueba el enlace PPP. Los protocolos NCP intervienen después para configurar los protocolos de red transportados. [RFC 1661](https://www.rfc-editor.org/rfc/rfc1661.html) · [Bloque IV, tema 7, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#21-direcciones-y-tramas).

## Pregunta 85 · A

RTCP (RTP Control Protocol) complementa el flujo multimedia RTP con informes de recepción, estadísticas y datos de sincronización. Esto permite conocer la calidad observada por los participantes. [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html) · [Bloque IV, tema 7, § 8.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#83-comunicación-multimedia).

## Pregunta 86 · C

Con `PASV`, el servidor publica el extremo en el que espera la conexión de datos. El cliente inicia esa conexión al extremo anunciado durante el modo pasivo clásico. [RFC 959](https://www.rfc-editor.org/rfc/rfc959.html) · [Bloque IV, tema 7, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#82-protocolos-y-puertos-habituales).

## Pregunta 87 · A

La clase D histórica abarca `224.0.0.0/4`, el espacio de destinos multicast IPv4. Sus direcciones identifican grupos de recepción. [RFC 1112](https://www.rfc-editor.org/rfc/rfc1112.html) · [Bloque IV, tema 7, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#33-direccionamiento-histórico-por-clases) · [Bloque IV, tema 7, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#62-multicast).

## Pregunta 88 · D

El sondeo de ventana cero (persistencia) obtiene el estado de la ventana aunque se pierda el anuncio de reapertura. No se usa para comprobar la inactividad de la conexión, como keepalive. [Bloque IV, tema 7, § 7.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#75-fiabilidad-flujo-y-congestión).

## Pregunta 89 · D

`AS_PATH` registra los sistemas autónomos asociados a la propagación de un anuncio BGP. Permite detectar bucles y aporta información para la selección de rutas según la política. [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 90 · D

IS-IS es un protocolo de estado de enlace con nivel 1 para encaminamiento interno al área y nivel 2 para la comunicación entre áreas. Sus PDU se transportan directamente sobre el enlace. [RFC 1195](https://www.rfc-editor.org/rfc/rfc1195.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 91 · C

En ONC RPC, `rpcbind` asocia números de programa y versión con direcciones de transporte. La asignación habitual de su servicio es el puerto 111 en TCP y UDP. [RFC 1833](https://www.rfc-editor.org/rfc/rfc1833.html) · [IANA, puertos de servicio](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) · [Bloque IV, tema 7, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#82-protocolos-y-puertos-habituales).

## Pregunta 92 · A

Las dos secuencias de ceros tienen la misma longitud. Se comprime la primera, se omiten los ceros iniciales y las letras se escriben en minúscula. [RFC 5952, apartado 4](https://www.rfc-editor.org/rfc/rfc5952.html#section-4) · [Bloque IV, tema 7, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#51-direccionamiento).

## Pregunta 93 · B

Teredo es una técnica histórica de transición que encapsula paquetes IPv6 en UDP sobre IPv4. Ese transporte permite operar a través de determinados tipos de NAT IPv4. [RFC 4380](https://www.rfc-editor.org/rfc/rfc4380.html) · [Bloque IV, tema 7, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#54-coexistencia-y-transición).

## Pregunta 94 · D

QUIC funciona sobre UDP y multiplexa flujos con entrega fiable. Integra el establecimiento de claves de TLS 1.3, que protege el intercambio y autentica los extremos según el modo usado. [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html) · [Bloque IV, tema 7, § 7.6](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#76-comparación-y-otros-transportes).

## Pregunta 95 · D

El indicador A permite usar el prefijo anunciado para SLAAC. Un `Router Lifetime` de cero excluye al emisor como router por defecto y es independiente de la validez del prefijo. [RFC 4861, apartado 4.2](https://www.rfc-editor.org/rfc/rfc4861.html#section-4.2) · [RFC 4862, apartado 5.5.3](https://www.rfc-editor.org/rfc/rfc4862.html#section-5.5.3) · [Bloque IV, tema 7, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#53-neighbor-discovery-y-configuración).

## Pregunta 96 · C

EtherType permite identificar qué protocolo contiene una trama Ethernet II. El receptor usa ese valor para entregar la carga al módulo correspondiente, como IPv4, IPv6 o ARP. [Bloque IV, tema 7, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#21-direcciones-y-tramas).

## Pregunta 97 · A

El cliente DHCPv6 recibe en UDP 546. Los servidores y agentes de retransmisión emplean UDP 547 en los intercambios que les corresponden. [RFC 9915, § 7.2](https://www.rfc-editor.org/rfc/rfc9915.html#section-7.2) · [Bloque IV, tema 7, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#81-resolución-y-configuración).

## Pregunta 98 · B

MF (More Fragments) indica que hay datos del mismo datagrama en fragmentos posteriores. El fragmento final pone MF a cero y mantiene su posición mediante Fragment Offset. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [Bloque IV, tema 7, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#32-fragmentación-y-mtu).

## Pregunta 99 · C

RIP considera inalcanzable una red cuya métrica llega a 16 saltos. El mayor valor que todavía representa una ruta utilizable es 15. [RFC 2453](https://www.rfc-editor.org/rfc/rfc2453.html) · [Bloque IV, tema 7, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#45-protocolos-de-encaminamiento).

## Pregunta 100 · C

Header Checksum cubre exclusivamente la cabecera IPv4, incluidas las opciones presentes. Cuando cambia un campo de la cabecera, como TTL, los equipos de reenvío actualizan la suma. [RFC 791](https://www.rfc-editor.org/rfc/rfc791.html) · [Bloque IV, tema 7, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#31-características-y-cabecera).

## Pregunta 101 · B

IGRP es un protocolo histórico de vector de distancia de Cisco, frente a los de estado de enlace. [Bloque IV, tema 7, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#6-protocolos-de-control-de-internet) · [INAP · 2021-11-06 · pregunta 73](../../examenes/tai-l-2021.json).

## Pregunta 102 · B

UDP no garantiza entrega ni orden ni exige confirmación; TCP sí proporciona entrega fiable y ordenada. [Bloque IV, tema 7, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#7-capa-de-transporte) · [INAP · 2021-11-06 · pregunta 80](../../examenes/tai-l-2021.json).

## Pregunta 103 · C

Las direcciones IPv6 multicast empiezan por FF, es decir, FF00::/8. [Bloque IV, tema 7, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#5-ipv6) · [INAP · 2023-09-17 · pregunta 73](../../examenes/tai-l-2023.json).

## Pregunta 104 · C

El servicio confirmado incluye solicitud, indicación, respuesta y confirmación; el no confirmado prescinde de las dos últimas. [Bloque IV, tema 7, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#1-arquitecturas-de-comunicación) · [INAP · 2023-09-17 · pregunta 74](../../examenes/tai-l-2023.json).

## Pregunta 105 · C

ARP resuelve la dirección MAC correspondiente a una IPv4 dentro del enlace local. [Bloque IV, tema 7, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#2-capa-de-acceso-a-red) · [INAP · 2024-12-14 · pregunta 58](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · B

ISO/IEC 7498-1:1994 sigue vigente y formaliza el modelo OSI de siete capas; MAC y LLC pertenecen a enlace. [ISO](https://www.iso.org/standard/20269.html) · [Bloque IV, tema 7, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#1-arquitecturas-de-comunicación) · [INAP · 2024-12-14 · pregunta 72](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · D

ICMP es un protocolo de control de la capa Internet, no un protocolo de transporte. [Bloque IV, tema 7, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#1-arquitecturas-de-comunicación) · [INAP · 2024-12-14 · pregunta 73](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · B

Con /26 los rangos son bloques de 64 direcciones: .71 está en .64–.127 y .133 en .128–.191, dos subredes distintas. [Bloque IV, tema 7, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#4-subredes-y-encaminamiento-ipv4) · [INAP · 2024-12-14 · pregunta 74](../../examenes/tai-l-2024-a.json).

## Pregunta 109 · B

La capa de presentación OSI transforma representaciones y sintaxis de datos, incluido cifrado o compresión conceptual. [Bloque IV, tema 7, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#1-arquitecturas-de-comunicación) · [INAP · 2026-05-23 · pregunta 71](../../examenes/tai-l-2026-a.json).

## Pregunta 110 · B

Para 600 subredes se necesitan 10 bits (2^10=1024, 2^9=512), por lo que /8+10=/18. [Bloque IV, tema 7, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#4-subredes-y-encaminamiento-ipv4) · [INAP · 2026-05-23 · pregunta 73](../../examenes/tai-l-2026-a.json).

## Pregunta 111 · B

Hop Limit se decrementa en cada nodo de reenvío; al agotarse el paquete se descarta. [Bloque IV, tema 7, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#5-ipv6) · [INAP · 2026-05-23 · pregunta 74](../../examenes/tai-l-2026-a.json).

## Pregunta 112 · C

SIP emplea por defecto el puerto 5060 TCP o UDP; para SIP protegido con TLS se utiliza habitualmente 5061. [Bloque IV, tema 7, § 8](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#8-protocolos-de-aplicación) · [INAP · 2026-07-24 · pregunta 72](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 113 · A

CG-NAT comparte una IPv4 pública entre múltiples abonados del proveedor, mediante traducción de direcciones y puertos. [Bloque IV, tema 7, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#3-protocolo-ipv4) · [INAP · 2026-07-24 · pregunta 73](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 114 · A

En la clasificación histórica IPv4, clase A tiene primer octeto 1–126; 2.17.39.162 pertenece a ese rango. [Bloque IV, tema 7, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#3-protocolo-ipv4) · [INAP · 2026-07-24 · pregunta 74](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 115 · D

Telnet usa por defecto TCP 23; SSH usa TCP 22 y protege la sesión mediante criptografía. [Bloque IV, tema 7, § 8](../../bloque-04-sistemas-y-comunicaciones/tema-07.md#8-protocolos-de-aplicación) · [INAP · 2026-07-24 · pregunta 75](../../examenes/tai-l-2026-extraordinario.json).
