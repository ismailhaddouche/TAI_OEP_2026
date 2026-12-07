# Test IV.7. El modelo TCP/IP y el modelo de referencia de interconexión de sistemas abiertos (OSI) de ISO. Protocolos TCP/IP.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Para enviar por IPv6 un paquete que necesita fragmentación en el nivel IP, señale el nodo que puede fragmentarlo.

- a) El nodo de origen.
- b) Únicamente el router de destino.
- c) Cualquier router intermedio.
- d) Cualquier switch Ethernet.

**2.** ¿Qué protocolo de aplicación utiliza habitualmente TCP 853 para resolución cifrada de nombres?

- a) NTP autenticado.
- b) DNS sobre TLS (DoT).
- c) DNS convencional.
- d) DNS sobre HTTPS exclusivamente.

**3.** ¿Qué valor establece RFC 8200 para la MTU mínima de enlace IPv6?

- a) 1280 octetos.
- b) 65535 octetos.
- c) 576 octetos.
- d) 1500 octetos.

**4.** En un datagrama IPv4 se utiliza la longitud máxima de cabecera permitida, incluidas las opciones. Señale su tamaño en octetos:

- a) 64 octetos.
- b) 65535 octetos.
- c) 40 octetos.
- d) 60 octetos.

**5.** ¿Qué puerto TCP utiliza habitualmente BGP para establecer sus sesiones de encaminamiento?

- a) 520.
- b) 89.
- c) 179.
- d) 646.

**6.** ¿Qué mecanismo de redundancia de puerta de enlace está normalizado y utiliza el número de protocolo IP 112?

- a) HSRP.
- b) VRRP.
- c) LACP.
- d) RIP.

**7.** ¿Qué bloque IPv4 está reservado para loopback?

- a) `224.0.0.0/4`
- b) `0.0.0.0/8`
- c) `192.0.2.0/24`
- d) `127.0.0.0/8`

**8.** Varios equipos de una red comparten una dirección IPv4 externa y la traducción los distingue por identificadores de transporte, como los puertos. Esta modalidad se denomina:

- a) ARP proxy.
- b) NAT estático uno a uno exclusivamente.
- c) NAPT o PAT.
- d) DNAT exclusivamente.

**9.** ¿Qué protocolo cumple en IPv6 la función de gestionar la pertenencia a grupos multicast equivalente a IGMP?

- a) ARP.
- b) MLD.
- c) RSVP.
- d) RARP.

**10.** El campo `Window` de TCP tiene 16 bits, pero se necesita anunciar una ventana de recepción efectiva mayor. Indique la opción que lo permite:

- a) SACK.
- b) Window Scale.
- c) Urgent Pointer.
- d) MSS.

**11.** ¿Qué RFC recoge la especificación consolidada de TCP que sustituye a RFC 793?

- a) RFC 768.
- b) RFC 9000.
- c) RFC 9293.
- d) RFC 8200.

**12.** ¿Cuántas capas distingue la arquitectura de Internet descrita en RFC 1122?

- a) Seis.
- b) Cinco.
- c) Siete.
- d) Cuatro.

**13.** ¿Qué longitud tiene el campo Flow Label de IPv6?

- a) 20 bits.
- b) 8 bits.
- c) 32 bits.
- d) 16 bits.

**14.** Un router comunica a los hosts IPv6 los prefijos y otros parámetros de configuración de la red. El mensaje NDP empleado es:

- a) Neighbor Solicitation exclusivamente.
- b) Router Solicitation.
- c) Router Advertisement.
- d) Neighbor Advertisement exclusivamente.

**15.** ¿En qué unidades expresa IHL la longitud de la cabecera IPv4?

- a) Palabras de 32 bits.
- b) Palabras de 16 bits.
- c) Bits individuales.
- d) Octetos individuales.

**16.** ¿Qué protocolo de transporte proporciona mensajes, múltiples flujos y multihoming de forma nativa?

- a) UDP exclusivamente.
- b) ICMP.
- c) SCTP.
- d) TCP clásico.

**17.** Al cerrar solo el sentido de envío de una conexión TCP, indique qué indicador debe llevar el segmento que lo notifica.

- a) PSH.
- b) FIN.
- c) URG.
- d) RST.

**18.** Al revisar el direccionamiento IPv4, se necesita identificar el bloque reservado al enlace local, no el espacio privado ordinario. Señale el prefijo:

- a) `100.64.0.0/10`
- b) `127.0.0.0/8`
- c) `192.168.0.0/16`
- d) `169.254.0.0/16`

**19.** ¿Qué número de área identifica el backbone de OSPF en una arquitectura multiárea convencional?

- a) 255.
- b) 1.
- c) 0.
- d) 65535.

**20.** ¿Qué RFC contempla el uso de prefijos IPv4 /31 en enlaces punto a punto?

- a) RFC 4632.
- b) RFC 826.
- c) RFC 3021.
- d) RFC 1918.

**21.** Un cliente va a iniciar una transferencia TFTP. El transporte y puerto habituales para su solicitud inicial son:

- a) TCP 69.
- b) UDP 69.
- c) TCP 20.
- d) UDP 21.

**22.** ¿Qué dirección multicast emplea habitualmente RIPv2?

- a) `224.0.0.5`
- b) `224.0.0.1`
- c) `224.0.0.6`
- d) `224.0.0.9`

**23.** ¿Qué dirección IPv6 representa loopback?

- a) `::1`
- b) `::`
- c) `ff02::1`
- d) `fe80::1`

**24.** En un segmento TCP con `ACK` válido, el campo `Acknowledgment Number` indica:

- a) El siguiente número de secuencia esperado.
- b) El número del último segmento recibido necesariamente.
- c) El número del puerto de destino.
- d) El total de segmentos transmitidos.

**25.** ¿Qué puerto UDP utiliza RIPng?

- a) 161.
- b) 521.
- c) 179.
- d) 520.

**26.** ¿Qué recomendación de UIT-T corresponde al modelo de referencia OSI?

- a) X.500.
- b) X.25.
- c) G.711.
- d) X.200.

**27.** Se necesita identificar el bloque IPv4 reservado como espacio de direcciones compartido para operadores que emplean CGN. Seleccione el prefijo:

- a) `169.254.0.0/16`
- b) `172.16.0.0/12`
- c) `100.64.0.0/10`
- d) `192.0.2.0/24`

**28.** ¿Qué campo de la cabecera IPv4 identifica el protocolo encapsulado de nivel superior?

- a) Identification.
- b) TTL.
- c) Header Checksum.
- d) Protocol.

**29.** ¿Qué término identifica la unidad de datos entregada a una capa por su usuario?

- a) PCI.
- b) SAP.
- c) SDU.
- d) ICI.

**30.** Antes de utilizar una dirección unicast IPv6 tentativa, el equipo tiene que comprobar si ya está en uso. El procedimiento requerido se denomina:

- a) DNS64.
- b) PMTUD.
- c) DAD.
- d) SLAAC exclusivamente.

**31.** ¿Qué número de protocolo IP identifica a RSVP, utilizado para señalización de reservas de recursos?

- a) 46.
- b) 51.
- c) 47.
- d) 50.

**32.** Al examinar una solicitud de eco en una captura IPv6, se espera encontrar el tipo ICMPv6 `Echo Request`. Indique el valor de ese tipo:

- a) 8.
- b) 128.
- c) 129.
- d) 0.

**33.** ¿Qué capa OSI se ocupa de la sintaxis y representación de datos intercambiados entre aplicaciones?

- a) Sesión.
- b) Presentación.
- c) Enlace.
- d) Transporte.

**34.** ¿Qué utilidad de Linux muestra sockets TCP, incluidos los que están a la escucha, con direcciones y puertos numéricos al usar `-tan`?

- a) `dig`
- b) `ss`
- c) `traceroute`
- d) `ip neigh`

**35.** Un router IPv6 no puede reenviar un paquete porque supera la MTU del siguiente enlace. Indique el valor de tipo del mensaje ICMPv6 `Packet Too Big`:

- a) 3.
- b) 2.
- c) 1.
- d) 4.

**36.** ¿Qué protocolo histórico de la familia OSI proporciona un servicio de red sin conexión?

- a) TP0.
- b) FTAM.
- c) X.500.
- d) CLNP.

**37.** ¿Qué longitud fija tiene la cabecera UDP?

- a) 8 octetos.
- b) 16 octetos.
- c) 20 octetos.
- d) 40 octetos.

**38.** ¿Qué protocolo encapsula PPP sobre Ethernet?

- a) SLIP.
- b) HDLC exclusivamente.
- c) PPPoE.
- d) LAPB.

**39.** Entre los algoritmos propuestos, identifique el asociado al encaminamiento con EIGRP:

- a) CSMA/CA.
- b) DUAL.
- c) Bellman-Ford clásico de RIP exclusivamente.
- d) SPF de Dijkstra.

**40.** ¿Qué tipo ICMPv6 identifica Neighbor Solicitation?

- a) 136.
- b) 134.
- c) 133.
- d) 135.

**41.** ¿Qué protocolo de encaminamiento utiliza el algoritmo SPF de Dijkstra?

- a) RIP.
- b) BGP.
- c) EIGRP.
- d) OSPF.

**42.** En una arquitectura de traducción se necesita sintetizar registros AAAA para destinos que solo tienen dirección IPv4. ¿Cuál de los mecanismos propuestos realiza esa función?

- a) 6to4.
- b) DNSSEC.
- c) Dual stack exclusivamente.
- d) DNS64.

**43.** ¿Qué protocolo histórico permite obtener una dirección de red a partir de una dirección de enlace conocida, realizando la función inversa de ARP?

- a) RARP.
- b) IGMP.
- c) ICMP.
- d) NDP.

**44.** ¿Qué registro regional de Internet administra recursos numéricos en Europa, Oriente Medio y partes de Asia Central?

- a) ARIN.
- b) RIPE NCC.
- c) LACNIC.
- d) APNIC.

**45.** Al interpretar una cabecera base IPv6, se busca el campo que indica si lo siguiente es una extensión o el protocolo de nivel superior. Ese campo se denomina:

- a) Next Header.
- b) Fragment Offset.
- c) Protocol Number como campo separado.
- d) IHL.

**46.** ¿Qué bloque IPv4 está reservado para ejemplos y documentación en lugar de asignación pública ordinaria?

- a) `198.18.0.0/15`
- b) `10.0.0.0/8`
- c) `100.64.0.0/10`
- d) `198.51.100.0/24`

**47.** ¿Qué longitud mínima tiene una cabecera IPv4 sin opciones?

- a) 8 octetos.
- b) 40 octetos.
- c) 20 octetos.
- d) 60 octetos.

**48.** ¿En qué unidades se expresa el campo Fragment Offset de IPv4?

- a) Palabras de 32 bits.
- b) Octetos individuales.
- c) Bloques de 16 octetos.
- d) Bloques de 8 octetos.

**49.** ¿Qué indicador IPv4 impide la fragmentación del datagrama por routers?

- a) SYN.
- b) ECN.
- c) DF.
- d) MF.

**50.** ¿Qué RFC especifica IPv6 y sustituyó a RFC 2460?

- a) RFC 4632.
- b) RFC 8200.
- c) RFC 9293.
- d) RFC 791.

**51.** ¿Qué primitiva de servicio OSI informa al solicitante del resultado de un servicio confirmado?

- a) Response.
- b) Request.
- c) Indication.
- d) Confirm.

**52.** En una red IPv6 se examinan los mensajes de descubrimiento de vecinos. ¿En cuál de los siguientes protocolos se transportan los mensajes de Neighbor Discovery?

- a) ICMPv6.
- b) IGMP.
- c) ARP.
- d) UDP exclusivamente.

**53.** ¿Qué tipo ICMPv6 identifica Neighbor Advertisement?

- a) 133.
- b) 136.
- c) 135.
- d) 137.

**54.** ¿Qué tipo ICMPv4 corresponde a Time Exceeded?

- a) 12.
- b) 8.
- c) 11.
- d) 3.

**55.** ¿Qué dirección multicast IPv6 identifica a todos los routers del enlace local?

- a) `ff02::2`
- b) `ff02::1`
- c) `ff02::fb`
- d) `ff05::2`

**56.** Un host IPv4 envía un paquete a una red remota a través de su puerta de enlace. En ese primer enlace, ARP resuelve:

- a) La dirección IPv4 final a la MAC del destinatario remoto.
- b) La dirección IPv4 del siguiente salto a su dirección de enlace.
- c) El nombre DNS a la dirección IPv4 remota.
- d) La dirección MAC local a una dirección IPv6.

**57.** ¿Qué prefijo IPv6 identifica las direcciones Unique Local Address (ULA)?

- a) `fc00::/7`
- b) `fe80::/10`
- c) `2000::/3`
- d) `ff00::/8`

**58.** En el modelo IEEE 802, el acceso al medio y el tratamiento de las tramas se asignan a la subcapa:

- a) TCP.
- b) MAC.
- c) LLC exclusivamente.
- d) IP.

**59.** ¿Qué prefijo IPv4 identifica una ruta específica de host en una tabla de encaminamiento?

- a) `/0`
- b) `/30`
- c) `/32`
- d) `/31`

**60.** Dos rutas instaladas coinciden con la dirección de destino y tienen distinta longitud de prefijo. Para decidir el reenvío IP se aplica el criterio de:

- a) Coincidencia de prefijo más corto.
- b) Coincidencia de prefijo más largo.
- c) Menor métrica con independencia del prefijo.
- d) Orden alfabético de interfaces.

**61.** ¿Qué RFC especifica ARP?

- a) RFC 1661.
- b) RFC 791.
- c) RFC 792.
- d) RFC 826.

**62.** ¿Qué protocolo de la familia NCP de PPP configura el funcionamiento de IPv4 sobre el enlace?

- a) LCP.
- b) CHAP.
- c) PAP.
- d) IPCP.

**63.** ¿Qué protocolo gestiona la pertenencia de hosts a grupos multicast IPv4 y permite filtrado por fuentes en su versión 3?

- a) MLD.
- b) ARP.
- c) PIM exclusivamente.
- d) IGMP.

**64.** El receptor TCP ha recibido bloques de datos fuera de orden y quiere informar al emisor de cuáles ha recibido. La opción apropiada es:

- a) Window Scale exclusivamente.
- b) MSS.
- c) Timestamp exclusivamente.
- d) SACK.

**65.** ¿Qué técnica permite utilizar máscaras de distinta longitud dentro de un bloque de direcciones?

- a) ARP.
- b) NAT estático.
- c) VLSM.
- d) FLSM.

**66.** ¿Qué valor EtherType identifica IPv6 en Ethernet II?

- a) `0x86DD`
- b) `0x0806`
- c) `0x0800`
- d) `0x8100`

**67.** En un datagrama UDP ordinario, sin extensión de jumbograma, ¿qué campo indica la longitud total de cabecera y datos?

- a) Checksum.
- b) Destination Port.
- c) Length.
- d) Source Port.

**68.** Al leer una cabecera IPv4 interesa conocer el tamaño de todo el datagrama, no solo el de la propia cabecera. El campo que expresa ese tamaño es:

- a) Fragment Offset.
- b) Total Length.
- c) IHL.
- d) Identification.

**69.** ¿Qué variable limita los datos pendientes de confirmación en función de las condiciones de congestión de la red?

- a) RTO
- b) `cwnd`
- c) MSS
- d) `rwnd`

**70.** ¿Qué capa OSI contempla el establecimiento de puntos de sincronización del diálogo?

- a) Red.
- b) Sesión.
- c) Física.
- d) Presentación.

**71.** ¿Qué número de protocolo IP identifica a ICMPv6?

- a) 58.
- b) 47.
- c) 1.
- d) 89.

**72.** ¿Qué término designa la información de control añadida por un protocolo a una unidad de datos?

- a) SDU.
- b) SAP.
- c) PCI.
- d) ICI exclusivamente.

**73.** Sin sumar ninguna cabecera de extensión, el tamaño fijo de la cabecera base IPv6 es de:

- a) 40 octetos.
- b) 64 octetos.
- c) 60 octetos.
- d) 20 octetos.

**74.** ¿Qué tipo ICMPv4 corresponde a Echo Request?

- a) 11.
- b) 3.
- c) 8.
- d) 0.

**75.** ¿Qué prefijo IPv6 identifica las direcciones link-local?

- a) `ff00::/8`
- b) `fc00::/7`
- c) 2001:db8::/32
- d) `fe80::/10`

**76.** En un bucle de encaminamiento, un datagrama IPv4 no debe circular indefinidamente. El campo que limita esa circulación es:

- a) TTL.
- b) IHL.
- c) DSCP.
- d) Total Length.

**77.** ¿Qué norma ISO/IEC define el modelo de referencia básico OSI?

- a) ISO/IEC 11801.
- b) ISO/IEC 15408.
- c) ISO/IEC 27001.
- d) ISO/IEC 7498-1.

**78.** ¿Qué valor EtherType identifica ARP en Ethernet II?

- a) `0x0806`
- b) `0x86DD`
- c) `0x8100`
- d) `0x0800`

**79.** ¿Qué mensaje NDP permite que un host solicite anuncios de routers?

- a) Redirect.
- b) Router Solicitation.
- c) Router Advertisement.
- d) Neighbor Solicitation exclusivamente.

**80.** En FTP se quiere seleccionar la representación binaria de datos, no la representación de texto ASCII. La orden correspondiente es:

- a) `STRU F`
- b) `TYPE A`
- c) `MODE S`
- d) `TYPE I`

**81.** ¿Qué campo TCP expresa la longitud de la cabecera en palabras de 32 bits?

- a) Data Offset.
- b) Urgent Pointer.
- c) Window.
- d) Sequence Number.

**82.** ¿Qué variable de TCP representa el intervalo de espera del temporizador antes de retransmitir el segmento más antiguo que aún no ha sido confirmado?

- a) rwnd.
- b) MSS.
- c) RTT exclusivamente.
- d) RTO.

**83.** ¿Qué RFC define los bloques de direcciones IPv4 privadas de uso interno?

- a) RFC 4291.
- b) RFC 8200.
- c) RFC 1918.
- d) RFC 3021.

**84.** Antes de configurar protocolos de red sobre PPP, es necesario negociar y configurar el propio enlace punto a punto. Identifique el protocolo que lo hace:

- a) IPCP.
- b) ICMP.
- c) LCP.
- d) ARP.

**85.** ¿Qué protocolo complementa RTP proporcionando información de control y calidad de la sesión multimedia?

- a) RTCP.
- b) RSVP.
- c) SDP exclusivamente.
- d) SIP exclusivamente.

**86.** ¿Qué comando FTP permite al servidor anunciar un extremo de datos para que el cliente inicie la conexión en modo pasivo clásico?

- a) PORT.
- b) PASV.
- c) TYPE.
- d) RETR.

**87.** ¿Qué clase histórica de direcciones IPv4 identifica el espacio multicast?

- a) Clase D.
- b) Clase E.
- c) Clase B.
- d) Clase A.

**88.** ¿Qué protocolo histórico OSI se orienta a la transferencia, acceso y gestión de archivos?

- a) FTAM.
- b) CLNP.
- c) X.400.
- d) CMIP.

**89.** Para inspeccionar la secuencia de sistemas autónomos por los que ha pasado una ruta BGP-4 se consulta el atributo:

- a) `LOCAL_PREF`
- b) `NEXT_HOP`
- c) `AS_PATH`
- d) MED

**90.** ¿Qué protocolo de estado de enlace se organiza en niveles 1 y 2 y no requiere encapsulación IP para sus PDU?

- a) RIPv2.
- b) BGP.
- c) IS-IS.
- d) OSPFv2.

**91.** ¿Qué puerto utiliza habitualmente ONC RPC rpcbind?

- a) 2049.
- b) 111.
- c) 135.
- d) 445.

**92.** ¿Cuántos bits contiene una dirección IPv6?

- a) 48.
- b) 64.
- c) 32.
- d) 128.

**93.** ¿Qué mecanismo histórico encapsula IPv6 en UDP sobre IPv4 para atravesar determinados NAT?

- a) NAT64.
- b) Teredo.
- c) IS-IS.
- d) 6to4.

**94.** Identifique el protocolo que funciona sobre UDP, ofrece flujos fiables multiplexados e integra TLS 1.3:

- a) TCP Reno.
- b) SCTP clásico.
- c) RTP exclusivamente.
- d) QUIC.

**95.** ¿Qué mecanismo permite configurar direcciones IPv6 autónomamente a partir de información anunciada por routers?

- a) NAT64.
- b) ARP.
- c) DHCPv4.
- d) SLAAC.

**96.** ¿Qué campo de Ethernet II identifica el protocolo encapsulado?

- a) EtherType.
- b) MAC de origen.
- c) FCS.
- d) Preámbulo.

**97.** Seleccione el puerto UDP en el que recibe el cliente DHCPv6:

- a) 68.
- b) 547.
- c) 546.
- d) 67.

**98.** ¿Qué indicador IPv4 señala la existencia de fragmentos posteriores al actual?

- a) MF.
- b) ACK.
- c) ECN.
- d) DF.

**99.** ¿Qué número de saltos representa una ruta inalcanzable en RIP?

- a) 255.
- b) 32.
- c) 16.
- d) 15.

**100.** Seleccione la parte de un datagrama IPv4 que abarca el campo de comprobación `Header Checksum`:

- a) Únicamente la cabecera IPv4.
- b) La trama Ethernet completa.
- c) La cabecera y toda la carga útil.
- d) Solo la carga útil.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 26 | D | 51 | D | 76 | A |
| 2 | B | 27 | C | 52 | A | 77 | D |
| 3 | A | 28 | D | 53 | B | 78 | A |
| 4 | D | 29 | C | 54 | C | 79 | B |
| 5 | C | 30 | C | 55 | A | 80 | D |
| 6 | B | 31 | A | 56 | B | 81 | A |
| 7 | D | 32 | B | 57 | A | 82 | D |
| 8 | C | 33 | B | 58 | B | 83 | C |
| 9 | B | 34 | B | 59 | C | 84 | C |
| 10 | B | 35 | B | 60 | B | 85 | A |
| 11 | C | 36 | D | 61 | D | 86 | B |
| 12 | D | 37 | A | 62 | D | 87 | A |
| 13 | A | 38 | C | 63 | D | 88 | A |
| 14 | C | 39 | B | 64 | D | 89 | C |
| 15 | A | 40 | D | 65 | C | 90 | C |
| 16 | C | 41 | D | 66 | A | 91 | B |
| 17 | B | 42 | D | 67 | C | 92 | D |
| 18 | D | 43 | A | 68 | B | 93 | B |
| 19 | C | 44 | B | 69 | B | 94 | D |
| 20 | C | 45 | A | 70 | B | 95 | D |
| 21 | B | 46 | D | 71 | A | 96 | A |
| 22 | D | 47 | C | 72 | C | 97 | C |
| 23 | A | 48 | D | 73 | A | 98 | A |
| 24 | A | 49 | C | 74 | C | 99 | C |
| 25 | B | 50 | B | 75 | D | 100 | A |
