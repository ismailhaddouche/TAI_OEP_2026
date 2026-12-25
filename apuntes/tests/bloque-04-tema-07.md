# Test IV.7. El modelo TCP/IP y el modelo de referencia de interconexión de sistemas abiertos (OSI) de ISO. Protocolos TCP/IP.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Para enviar por IPv6 un paquete que necesita fragmentación en el nivel IP, señale el nodo que puede fragmentarlo.

- a) El nodo de origen.
- b) Cualquier router intermedio.
- c) El router más próximo al destino.
- d) Cualquier switch Ethernet.

**2.** ¿Qué protocolo de aplicación utiliza habitualmente TCP 853 para resolución cifrada de nombres?

- a) NTP autenticado.
- b) DNS convencional.
- c) DNS sobre TLS (DoT).
- d) DNS sobre HTTPS.

**3.** ¿Qué valor establece RFC 8200 para la MTU mínima de enlace IPv6?

- a) 576 octetos.
- b) 1280 octetos.
- c) 65535 octetos.
- d) 1500 octetos.

**4.** En un datagrama IPv4 se utiliza la longitud máxima de cabecera permitida, incluidas las opciones. Señale su tamaño en octetos:

- a) 64 octetos.
- b) 65535 octetos.
- c) 60 octetos.
- d) 40 octetos.

**5.** ¿Qué puerto TCP utiliza habitualmente BGP para establecer sus sesiones de encaminamiento?

- a) 520.
- b) 179.
- c) 89.
- d) 646.

**6.** ¿Qué mecanismo de redundancia de puerta de enlace está normalizado y utiliza el número de protocolo IP 112?

- a) RIP.
- b) LACP.
- c) HSRP.
- d) VRRP.

**7.** ¿Qué bloque IPv4 está reservado para loopback?

- a) `224.0.0.0/4`
- b) `192.0.2.0/24`
- c) `127.0.0.0/8`
- d) `0.0.0.0/8`

**8.** Varios equipos de una red comparten una dirección IPv4 externa y la traducción los distingue por identificadores de transporte, como los puertos. Esta modalidad se denomina:

- a) NAT estático uno a uno.
- b) ARP proxy.
- c) DNAT.
- d) NAPT o PAT.

**9.** ¿Qué protocolo cumple en IPv6 la función de gestionar la pertenencia a grupos multicast equivalente a IGMP?

- a) RSVP.
- b) RARP.
- c) MLD.
- d) ARP.

**10.** El campo `Window` de TCP tiene 16 bits, pero se necesita anunciar una ventana de recepción efectiva mayor. Indique la opción que lo permite:

- a) SACK.
- b) MSS.
- c) Window Scale.
- d) Urgent Pointer.

**11.** ¿Qué RFC recoge la especificación consolidada de TCP que sustituye a RFC 793?

- a) RFC 768.
- b) RFC 8200.
- c) RFC 9293.
- d) RFC 9000.

**12.** ¿Cuántas capas distingue la arquitectura de Internet descrita en RFC 1122?

- a) Cinco.
- b) Siete.
- c) Seis.
- d) Cuatro.

**13.** Al interpretar una cabecera IPv6 se necesita leer la etiqueta de flujo, que figura junto a la clase de tráfico. Indique el ancho del campo Flow Label.

- a) 20 bits.
- b) 8 bits.
- c) 16 bits.
- d) 32 bits.

**14.** Un router comunica a los hosts IPv6 los prefijos y otros parámetros de configuración de la red. El mensaje NDP empleado es:

- a) Router Advertisement.
- b) Neighbor Solicitation.
- c) Neighbor Advertisement.
- d) Router Solicitation.

**15.** ¿En qué unidades expresa IHL la longitud de la cabecera IPv4?

- a) Bits individuales.
- b) Octetos individuales.
- c) Palabras de 32 bits.
- d) Palabras de 16 bits.

**16.** Una aplicación necesita un transporte orientado a mensajes que admita múltiples flujos dentro de una asociación y también conectividad multihomed de forma nativa. Seleccione el protocolo.

- a) SCTP.
- b) TCP clásico.
- c) UDP.
- d) ICMP.

**17.** Al cerrar solo el sentido de envío de una conexión TCP, indique qué indicador debe llevar el segmento que lo notifica.

- a) FIN.
- b) PSH.
- c) URG.
- d) RST.

**18.** Al revisar el direccionamiento IPv4, se necesita identificar el bloque reservado al enlace local, no el espacio privado ordinario. Señale el prefijo:

- a) `169.254.0.0/16`
- b) `127.0.0.0/8`
- c) `100.64.0.0/10`
- d) `192.168.0.0/16`

**19.** ¿Qué número de área identifica el backbone de OSPF en una arquitectura multiárea convencional?

- a) 255.
- b) 0.
- c) 65535.
- d) 1.

**20.** ¿Qué RFC contempla el uso de prefijos IPv4 /31 en enlaces punto a punto?

- a) RFC 4632.
- b) RFC 3021.
- c) RFC 826.
- d) RFC 1918.

**21.** Un cliente va a iniciar una transferencia TFTP. El transporte y puerto habituales para su solicitud inicial son:

- a) TCP 20.
- b) UDP 21.
- c) UDP 69.
- d) TCP 69.

**22.** ¿Qué dirección multicast emplea habitualmente RIPv2?

- a) `224.0.0.6`
- b) `224.0.0.5`
- c) `224.0.0.1`
- d) `224.0.0.9`

**23.** Una aplicación abre una conexión IPv6 al mismo sistema en el que se ejecuta. Seleccione la dirección de bucle local.

- a) `::1`
- b) `fe80::1`
- c) `::`
- d) `ff02::1`

**24.** En una conexión TCP establecida, el receptor ha recibido en orden hasta el octeto de secuencia 1199 y recibe después los octetos 1400 a 1599. Todavía faltan los octetos 1200 a 1399. ¿Qué valor anuncia en el campo `Acknowledgment Number`?

- a) 1400.
- b) 1200.
- c) 1600.
- d) 1199.

**25.** ¿Qué puerto UDP utiliza RIPng?

- a) 161.
- b) 521.
- c) 520.
- d) 179.

**26.** ¿Qué recomendación de UIT-T corresponde al modelo de referencia OSI?

- a) X.25.
- b) X.500.
- c) X.200.
- d) G.711.

**27.** Se necesita identificar el bloque IPv4 reservado como espacio de direcciones compartido para operadores que emplean CGN. Seleccione el prefijo:

- a) `192.0.2.0/24`
- b) `100.64.0.0/10`
- c) `172.16.0.0/12`
- d) `169.254.0.0/16`

**28.** En el análisis de un paquete IPv4 hay que distinguir si sus datos transportan un segmento TCP o un datagrama UDP. Seleccione el campo de cabecera que identifica el protocolo encapsulado.

- a) Protocol.
- b) TTL.
- c) Header Checksum.
- d) Identification.

**29.** ¿Qué término identifica la unidad de datos entregada a una capa por su usuario?

- a) SDU.
- b) SAP.
- c) PCI.
- d) ICI.

**30.** Antes de utilizar una dirección unicast IPv6 tentativa, el equipo tiene que comprobar si ya está en uso. El procedimiento requerido se denomina:

- a) DNS64.
- b) SLAAC.
- c) PMTUD.
- d) DAD.

**31.** ¿Qué número de protocolo IP identifica a RSVP, utilizado para señalización de reservas de recursos?

- a) 46.
- b) 51.
- c) 47.
- d) 50.

**32.** Al examinar una solicitud de eco en una captura IPv6, se espera encontrar el tipo ICMPv6 `Echo Request`. Indique el valor de ese tipo:

- a) 0.
- b) 8.
- c) 129.
- d) 128.

**33.** ¿Qué capa OSI se ocupa de la sintaxis y representación de datos intercambiados entre aplicaciones?

- a) Transporte.
- b) Presentación.
- c) Sesión.
- d) Enlace.

**34.** Para diagnosticar las conexiones TCP de un servidor Linux se necesitan tanto los sockets en escucha como los que no están en escucha, con direcciones y puertos numéricos. Seleccione la utilidad que admite las opciones `-tan`.

- a) `traceroute`
- b) `dig`
- c) `ip neigh`
- d) `ss`

**35.** Un router IPv6 no puede reenviar un paquete porque supera la MTU del siguiente enlace. Indique el valor de tipo del mensaje ICMPv6 `Packet Too Big`:

- a) 4.
- b) 2.
- c) 1.
- d) 3.

**36.** ¿Qué protocolo histórico de la familia OSI proporciona un servicio de red sin conexión?

- a) CLNP.
- b) FTAM.
- c) X.500.
- d) TP0.

**37.** ¿Qué longitud fija tiene la cabecera UDP?

- a) 8 octetos.
- b) 16 octetos.
- c) 20 octetos.
- d) 40 octetos.

**38.** ¿Qué protocolo encapsula PPP sobre Ethernet?

- a) SLIP.
- b) LAPB.
- c) HDLC.
- d) PPPoE.

**39.** Entre los algoritmos propuestos, identifique el asociado al encaminamiento con EIGRP:

- a) Bellman-Ford clásico de RIP.
- b) CSMA/CA.
- c) DUAL.
- d) SPF de Dijkstra.

**40.** Un host IPv6 pregunta por la dirección de enlace de un vecino mediante Neighbor Solicitation. Si se examina el mensaje ICMPv6, ¿qué valor aparece en su campo de tipo?

- a) 136.
- b) 135.
- c) 134.
- d) 133.

**41.** ¿Qué protocolo de encaminamiento utiliza el algoritmo SPF de Dijkstra?

- a) BGP.
- b) RIP.
- c) OSPF.
- d) EIGRP.

**42.** En una arquitectura de traducción se necesita sintetizar registros AAAA para destinos que solo tienen dirección IPv4. ¿Cuál de los mecanismos propuestos realiza esa función?

- a) DNS64.
- b) 6to4.
- c) Dual stack.
- d) DNSSEC.

**43.** ¿Qué protocolo histórico permite obtener una dirección de red a partir de una dirección de enlace conocida, realizando la función inversa de ARP?

- a) NDP.
- b) ICMP.
- c) IGMP.
- d) RARP.

**44.** ¿Qué registro regional de Internet administra recursos numéricos en Europa, Oriente Medio y partes de Asia Central?

- a) ARIN.
- b) LACNIC.
- c) APNIC.
- d) RIPE NCC.

**45.** Al interpretar una cabecera base IPv6, se busca el campo que indica si lo siguiente es una extensión o el protocolo de nivel superior. Ese campo se denomina:

- a) Next Header.
- b) IHL.
- c) Protocol Number como campo separado.
- d) Fragment Offset.

**46.** ¿Qué bloque IPv4 está reservado para ejemplos y documentación en lugar de asignación pública ordinaria?

- a) `198.18.0.0/15`
- b) `10.0.0.0/8`
- c) `198.51.100.0/24`
- d) `100.64.0.0/10`

**47.** ¿Qué longitud mínima tiene una cabecera IPv4 sin opciones?

- a) 8 octetos.
- b) 40 octetos.
- c) 20 octetos.
- d) 60 octetos.

**48.** Un datagrama IPv4 de 3000 octetos sin opciones se fragmenta para un enlace con MTU de 1499 octetos. Si el primer fragmento lleva la mayor carga útil posible, ¿cuál es esa carga y qué valor tendrá Fragment Offset en el segundo?

- a) 1479 octetos y 184.
- b) 1472 octetos y 184.
- c) 1472 octetos y 1472.
- d) 1480 octetos y 185.

**49.** Un emisor necesita que los routers descarten el datagrama IPv4 si resulta demasiado grande, en vez de dividirlo. Indique el indicador que debe activar.

- a) ECN.
- b) DF.
- c) MF.
- d) SYN.

**50.** ¿Qué RFC especifica IPv6 y sustituyó a RFC 2460?

- a) RFC 9293.
- b) RFC 4632.
- c) RFC 791.
- d) RFC 8200.

**51.** ¿Qué primitiva de servicio OSI informa al solicitante del resultado de un servicio confirmado?

- a) Confirm.
- b) Indication.
- c) Request.
- d) Response.

**52.** En una red IPv6 se examinan los mensajes de descubrimiento de vecinos. ¿En cuál de los siguientes protocolos se transportan los mensajes de Neighbor Discovery?

- a) IGMP.
- b) UDP.
- c) ARP.
- d) ICMPv6.

**53.** ¿Qué tipo ICMPv6 identifica Neighbor Advertisement?

- a) 137.
- b) 135.
- c) 136.
- d) 133.

**54.** ¿Qué tipo ICMPv4 corresponde a Time Exceeded?

- a) 12.
- b) 11.
- c) 3.
- d) 8.

**55.** ¿Qué dirección multicast IPv6 identifica a todos los routers del enlace local?

- a) `ff02::fb`
- b) `ff02::2`
- c) `ff02::1`
- d) `ff05::2`

**56.** Un host IPv4 envía un paquete a una red remota a través de su puerta de enlace. En ese primer enlace, ARP resuelve:

- a) La dirección IPv4 del siguiente salto a su dirección de enlace.
- b) El nombre DNS a la dirección IPv4 remota.
- c) La dirección IPv4 final a la MAC del destinatario remoto.
- d) La dirección MAC local a una dirección IPv6.

**57.** El equipo planifica direcciones IPv6 para uso local que no se anuncian en Internet global. Seleccione el prefijo reservado al espacio ULA.

- a) `fe80::/10`
- b) `ff00::/8`
- c) `fc00::/7`
- d) `2000::/3`

**58.** En el modelo IEEE 802, el acceso al medio y el tratamiento de las tramas se asignan a la subcapa:

- a) MAC.
- b) LLC.
- c) IP.
- d) TCP.

**59.** El administrador de un router necesita instalar una ruta IPv4 que solo coincida con el destino 192.0.2.35 y no con un grupo de direcciones. Seleccione la longitud del prefijo de esa ruta.

- a) `/0`
- b) `/32`
- c) `/31`
- d) `/30`

**60.** Dos rutas instaladas coinciden con la dirección de destino y tienen distinta longitud de prefijo. Para decidir el reenvío IP se aplica el criterio de:

- a) Coincidencia de prefijo más largo.
- b) Coincidencia de prefijo más corto.
- c) Orden alfabético de interfaces.
- d) Menor métrica con independencia del prefijo.

**61.** ¿Qué RFC especifica ARP?

- a) RFC 1661.
- b) RFC 826.
- c) RFC 792.
- d) RFC 791.

**62.** ¿Qué protocolo de la familia NCP de PPP configura el funcionamiento de IPv4 sobre el enlace?

- a) CHAP.
- b) LCP.
- c) IPCP.
- d) PAP.

**63.** ¿Qué protocolo gestiona la pertenencia de hosts a grupos multicast IPv4 y permite filtrado por fuentes en su versión 3?

- a) IGMP.
- b) MLD.
- c) ARP.
- d) PIM.

**64.** El receptor TCP ha recibido bloques de datos fuera de orden y quiere informar al emisor de cuáles ha recibido. La opción apropiada es:

- a) SACK.
- b) Window Scale.
- c) Timestamp.
- d) MSS.

**65.** Se dispone de un bloque de direcciones IPv4 que debe repartirse en subredes de tamaños muy diferentes para no desperdiciar el espacio. Seleccione la técnica de subnetting que permite que tengan distintas longitudes de prefijo.

- a) NAT estático.
- b) FLSM.
- c) VLSM.
- d) ARP.

**66.** ¿Qué valor EtherType identifica IPv6 en Ethernet II?

- a) `0x0800`
- b) `0x8100`
- c) `0x86DD`
- d) `0x0806`

**67.** En un datagrama UDP ordinario, sin extensión de jumbograma, ¿qué campo indica la longitud total de cabecera y datos?

- a) Source Port.
- b) Destination Port.
- c) Length.
- d) Checksum.

**68.** Al leer una cabecera IPv4 interesa conocer el tamaño de todo el datagrama, no solo el de la propia cabecera. El campo que expresa ese tamaño es:

- a) IHL.
- b) Total Length.
- c) Fragment Offset.
- d) Identification.

**69.** Tras detectar congestión, un emisor TCP debe reducir el volumen de información que mantiene en tránsito pendiente de confirmación, aunque la capacidad anunciada por el receptor no haya disminuido. Seleccione la variable de control de congestión pertinente.

- a) `RTO`
- b) `cwnd`
- c) `MSS`
- d) `rwnd`

**70.** ¿Qué capa OSI contempla el establecimiento de puntos de sincronización del diálogo?

- a) Sesión.
- b) Presentación.
- c) Red.
- d) Física.

**71.** ¿Qué número de protocolo IP identifica a ICMPv6?

- a) 89.
- b) 1.
- c) 58.
- d) 47.

**72.** ¿Qué término designa la información de control añadida por un protocolo a una unidad de datos?

- a) SDU.
- b) ICI.
- c) SAP.
- d) PCI.

**73.** Sin sumar ninguna cabecera de extensión, el tamaño fijo de la cabecera base IPv6 es de:

- a) 40 octetos.
- b) 20 octetos.
- c) 60 octetos.
- d) 64 octetos.

**74.** ¿Qué tipo ICMPv4 corresponde a Echo Request?

- a) 0.
- b) 8.
- c) 3.
- d) 11.

**75.** ¿Qué prefijo IPv6 identifica las direcciones link-local?

- a) `fc00::/7`
- b) `ff00::/8`
- c) `fe80::/10`
- d) `2001:db8::/32`

**76.** En un bucle de encaminamiento, un datagrama IPv4 no debe circular indefinidamente. El campo que limita esa circulación es:

- a) TTL.
- b) Total Length.
- c) DSCP.
- d) IHL.

**77.** ¿Qué norma ISO/IEC define el modelo de referencia básico OSI?

- a) ISO/IEC 27001.
- b) ISO/IEC 11801.
- c) ISO/IEC 7498-1.
- d) ISO/IEC 15408.

**78.** ¿Qué valor EtherType identifica ARP en Ethernet II?

- a) `0x8100`
- b) `0x86DD`
- c) `0x0800`
- d) `0x0806`

**79.** Un host IPv6 recién conectado al enlace quiere obtener anuncios de los routers sin esperar a que estos envíen el siguiente anuncio periódico. Seleccione el mensaje NDP que puede originar el host.

- a) Redirect.
- b) Neighbor Solicitation.
- c) Router Solicitation.
- d) Router Advertisement.

**80.** En FTP se quiere seleccionar la representación binaria de datos, no la representación de texto ASCII. La orden correspondiente es:

- a) `MODE S`
- b) `STRU F`
- c) `TYPE A`
- d) `TYPE I`

**81.** ¿Qué campo TCP expresa la longitud de la cabecera en palabras de 32 bits?

- a) Sequence Number.
- b) Urgent Pointer.
- c) Window.
- d) Data Offset.

**82.** ¿Qué variable de TCP representa el intervalo de espera del temporizador antes de retransmitir el segmento más antiguo que aún no ha sido confirmado?

- a) rwnd.
- b) RTO.
- c) RTT.
- d) MSS.

**83.** ¿Qué RFC define los bloques de direcciones IPv4 privadas de uso interno?

- a) RFC 8200.
- b) RFC 3021.
- c) RFC 1918.
- d) RFC 4291.

**84.** Antes de configurar protocolos de red sobre PPP, es necesario negociar y configurar el propio enlace punto a punto. Identifique el protocolo que lo hace:

- a) ICMP.
- b) LCP.
- c) IPCP.
- d) ARP.

**85.** ¿Qué protocolo complementa RTP proporcionando información de control y calidad de la sesión multimedia?

- a) RTCP.
- b) SIP.
- c) RSVP.
- d) SDP.

**86.** ¿Qué comando FTP permite al servidor anunciar un extremo de datos para que el cliente inicie la conexión en modo pasivo clásico?

- a) PORT.
- b) RETR.
- c) PASV.
- d) TYPE.

**87.** ¿Qué clase histórica de direcciones IPv4 identifica el espacio multicast?

- a) Clase D.
- b) Clase E.
- c) Clase A.
- d) Clase B.

**88.** En una conexión TCP el receptor anuncia ventana cero. ¿Qué mecanismo permite conocer su reapertura aunque se pierda el anuncio correspondiente?

- a) Sondeo keepalive.
- b) Fast retransmit.
- c) TIME_WAIT.
- d) Sondeo de ventana cero.

**89.** Para inspeccionar la secuencia de sistemas autónomos por los que ha pasado una ruta BGP-4 se consulta el atributo:

- a) `NEXT_HOP`
- b) `MED`
- c) `LOCAL_PREF`
- d) `AS_PATH`

**90.** ¿Qué protocolo de estado de enlace se organiza en niveles 1 y 2 y no requiere encapsulación IP para sus PDU?

- a) RIPv2.
- b) BGP.
- c) OSPFv2.
- d) IS-IS.

**91.** ¿Qué puerto utiliza habitualmente ONC RPC rpcbind?

- a) 445.
- b) 2049.
- c) 111.
- d) 135.

**92.** Según la representación canónica del RFC 5952, ¿cómo debe abreviarse `2001:0DB8:0000:0000:00AA:0000:0000:0001`?

- a) `2001:db8::aa:0:0:1`
- b) `2001:db8:0:0:aa::1`
- c) `2001:0db8::00aa:0:0:1`
- d) `2001:DB8::AA:0:0:1`

**93.** ¿Qué mecanismo histórico encapsula IPv6 en UDP sobre IPv4 para atravesar determinados NAT?

- a) 6to4.
- b) Teredo.
- c) IS-IS.
- d) NAT64.

**94.** Identifique el protocolo que funciona sobre UDP, ofrece flujos fiables multiplexados e integra TLS 1.3:

- a) TCP Reno.
- b) RTP.
- c) SCTP clásico.
- d) QUIC.

**95.** Un host IPv6 recibe un Router Advertisement con un prefijo /64 apto para SLAAC, indicador A activo y tiempos de vida del prefijo positivos. El campo `Router Lifetime` vale cero. ¿Qué puede hacer el host a partir de ese anuncio?

- a) Usar el emisor como router por defecto y descartar el prefijo para SLAAC.
- b) Usar el emisor como router por defecto y formar una dirección mediante SLAAC.
- c) Descartar tanto el prefijo para SLAAC como al emisor como router por defecto.
- d) Formar una dirección mediante SLAAC sin usar al emisor como router por defecto.

**96.** ¿Qué campo de Ethernet II identifica el protocolo encapsulado?

- a) FCS.
- b) MAC de origen.
- c) EtherType.
- d) Preámbulo.

**97.** Seleccione el puerto UDP en el que recibe el cliente DHCPv6:

- a) 546.
- b) 67.
- c) 547.
- d) 68.

**98.** Al analizar un fragmento IPv4 se quiere saber si, después del fragmento actual, hay otros fragmentos del mismo datagrama. Seleccione el indicador que proporciona esa información.

- a) ECN.
- b) MF.
- c) ACK.
- d) DF.

**99.** ¿Qué número de saltos representa una ruta inalcanzable en RIP?

- a) 255.
- b) 32.
- c) 16.
- d) 15.

**100.** Seleccione la parte de un datagrama IPv4 que abarca el campo de comprobación `Header Checksum`:

- a) La carga útil del datagrama IPv4.
- b) La trama Ethernet completa.
- c) La cabecera IPv4.
- d) La cabecera y toda la carga útil.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 26 | C | 51 | A | 76 | A |
| 2 | C | 27 | B | 52 | D | 77 | C |
| 3 | B | 28 | A | 53 | C | 78 | D |
| 4 | C | 29 | A | 54 | B | 79 | C |
| 5 | B | 30 | D | 55 | B | 80 | D |
| 6 | D | 31 | A | 56 | A | 81 | D |
| 7 | C | 32 | D | 57 | C | 82 | B |
| 8 | D | 33 | B | 58 | A | 83 | C |
| 9 | C | 34 | D | 59 | B | 84 | B |
| 10 | C | 35 | B | 60 | A | 85 | A |
| 11 | C | 36 | A | 61 | B | 86 | C |
| 12 | D | 37 | A | 62 | C | 87 | A |
| 13 | A | 38 | D | 63 | A | 88 | D |
| 14 | A | 39 | C | 64 | A | 89 | D |
| 15 | C | 40 | B | 65 | C | 90 | D |
| 16 | A | 41 | C | 66 | C | 91 | C |
| 17 | A | 42 | A | 67 | C | 92 | A |
| 18 | A | 43 | D | 68 | B | 93 | B |
| 19 | B | 44 | D | 69 | B | 94 | D |
| 20 | B | 45 | A | 70 | A | 95 | D |
| 21 | C | 46 | C | 71 | C | 96 | C |
| 22 | D | 47 | C | 72 | D | 97 | A |
| 23 | A | 48 | B | 73 | A | 98 | B |
| 24 | B | 49 | B | 74 | B | 99 | C |
| 25 | B | 50 | D | 75 | C | 100 | C |
