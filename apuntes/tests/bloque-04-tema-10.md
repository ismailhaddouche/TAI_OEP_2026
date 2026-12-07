# Test IV.10. Redes locales. Tipología. Técnicas de transmisión. Métodos de acceso. Dispositivos de interconexión.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** ¿Qué norma regula la agregación de enlaces mediante LACP, cuya referencia histórica fue 802.3ad?

- a) IEEE 802.1Q.
- b) IEEE 802.1AE.
- c) IEEE 802.1AX.
- d) IEEE 802.1X.

**2.** En una red POL hay que distribuir una señal óptica entre varias terminales, sin instalar un equipo que necesite alimentación en ese punto. El componente adecuado es:

- a) Repetidor eléctrico.
- b) Router de borde.
- c) Switch Ethernet PoE.
- d) Divisor óptico pasivo.

**3.** ¿Qué valor VID está reservado y no constituye un identificador ordinario de VLAN?

- a) 1.
- b) 1002.
- c) 4094.
- d) 4095.

**4.** ¿Cuál es el valor mínimo que identifica un EtherType en el campo Length/Type de Ethernet?

- a) 1024 (0x0400).
- b) 1536 (0x0600).
- c) 1518 (0x05EE).
- d) 1500 (0x05DC).

**5.** ¿Qué enmienda histórica introdujo Multiple Spanning Tree Protocol?

- a) IEEE 802.1ab.
- b) IEEE 802.1s.
- c) IEEE 802.1w.
- d) IEEE 802.1ax.

**6.** ¿Qué potencia máxima normalizada de referencia llega al PD de tipo 4 cuando el PSE suministra 90 W?

- a) 71,3 W.
- b) 25,5 W.
- c) 90 W.
- d) 51 W.

**7.** ¿Qué estándar histórico ISO corresponde a FDDI?

- a) ISO 11801.
- b) ISO 9314.
- c) ISO 8601.
- d) ISO 7498.

**8.** ¿Cuáles son los tres primeros octetos de la dirección MAC utilizada para mapear grupos multicast IPv4 sobre Ethernet?

- a) 00:00:5E.
- b) FF:FF:FF.
- c) 33:33.
- d) 01:00:5E.

**9.** ¿Qué alcance nominal admite un canal 40GBASE-T con cableado de categoría 8?

- a) 500 m.
- b) 185 m.
- c) 100 m.
- d) 30 m.

**10.** ¿Qué estándar introdujo los tipos 3 y 4 de PoE?

- a) IEEE 802.3at.
- b) IEEE 802.3bt.
- c) IEEE 802.3ae.
- d) IEEE 802.3af.

**11.** En el diseño jerárquico de una LAN, los equipos finales se conectan habitualmente a la capa de:

- a) Núcleo.
- b) Acceso.
- c) Distribución.
- d) Presentación.

**12.** ¿Qué prefijo MAC se utiliza para mapear grupos multicast IPv6 sobre Ethernet?

- a) 01:80:C2.
- b) 33:33.
- c) FF:FF:FF.
- d) 01:00:5E.

**13.** ¿Qué enmienda IEEE introdujo Shortest Path Bridging, que utiliza IS-IS en redes de puentes?

- a) 802.1aq.
- b) 802.1s.
- c) 802.1w.
- d) 802.1AE.

**14.** Un puente Ethernet necesita asociar direcciones MAC a puertos y contextos de filtrado. ¿Cuál de las siguientes bases de datos mantiene esas asociaciones?

- a) SAD.
- b) RIB.
- c) FDB.
- d) DNS cache.

**15.** ¿Qué arquitectura de centro de datos conecta cada switch leaf a cada switch spine?

- a) Leaf-spine.
- b) Anillo de testigo.
- c) Bus coaxial.
- d) Router-on-a-stick.

**16.** ¿Qué protocolo Cisco distribuye información de VLAN dentro de un dominio administrativo?

- a) CDP.
- b) PAgP.
- c) DTP.
- d) VTP.

**17.** Dos interfaces Ethernet compatibles ajustan automáticamente el cruce de pares al conectarse. El mecanismo que permite ese ajuste es:

- a) Auto-MDI/MDIX.
- b) LACP.
- c) STP.
- d) LLDP-MED exclusivamente.

**18.** Varios ordenadores se conectan mediante cables individuales a un mismo hub Ethernet. Señale la combinación de topología física y funcionamiento lógico que describe la instalación.

- a) Estrella física y medio compartido lógico.
- b) Malla física y enlaces lógicos independientes.
- c) Bus físico y estrella lógica.
- d) Anillo físico y malla lógica.

**19.** ¿Qué protocolo normalizado de registro dinámico de VLAN sucedió a GVRP?

- a) RSTP.
- b) MVRP.
- c) LACP.
- d) VRRP.

**20.** ¿Qué denominación técnica recibe el conector modular comúnmente denominado RJ45 en Ethernet sobre par trenzado?

- a) SC.
- b) BNC.
- c) 6P4C.
- d) 8P8C.

**21.** ¿Qué topología física conecta los terminales mediante enlaces individuales a un dispositivo central?

- a) Bus.
- b) Estrella.
- c) Anillo.
- d) Malla completa.

**22.** Para no inundar puertos innecesarios con multicast IPv6, un switch observa los mensajes de pertenencia a los grupos. Indique el mecanismo de filtrado:

- a) VTP.
- b) DTP.
- c) IGMP snooping exclusivamente.
- d) MLD snooping.

**23.** ¿Qué enmienda IEEE introdujo 1000BASE-T sobre par trenzado?

- a) 802.3z.
- b) 802.3ab.
- c) 802.3u.
- d) 802.3ba.

**24.** Una trama lleva una etiqueta de prioridad, pero no identifica explícitamente una VLAN. El valor de su campo VID es:

- a) 4095.
- b) 1.
- c) 0.
- d) 4094.

**25.** ¿Qué método de acceso se basa en consultas efectuadas por un controlador a las estaciones?

- a) Bridging.
- b) Backoff.
- c) Polling.
- d) Flooding.

**26.** Al construir una topología spanning tree, los puentes deben intercambiar unidades con información de control. Señale cuáles:

- a) ARP Reply exclusivamente.
- b) ICMP Redirect.
- c) BPDU.
- d) DHCP Offer.

**27.** ¿Qué método de acceso aleatorio transmite sin escucha previa ni división obligatoria en ranuras temporales?

- a) ALOHA puro.
- b) Token Passing.
- c) Slotted ALOHA.
- d) CSMA/CD.

**28.** Durante el diagnóstico de un puente Ethernet de Linux se quiere consultar su tabla de reenvío. ¿Cuál de las siguientes órdenes muestra esa tabla?

- a) `bridge vlan show`
- b) `bridge fdb show`
- c) `ip addr show`
- d) `ip route show`

**29.** ¿Qué TPID se utiliza habitualmente para la etiqueta de servicio externa en QinQ?

- a) `0x8100`
- b) `0x86DD`
- c) `0x88A8`
- d) `0x0800`

**30.** ¿Qué siglas identifican el equipo que suministra energía en una instalación PoE?

- a) PDU exclusivamente.
- b) PD.
- c) PHY.
- d) PSE.

**31.** ¿Qué algoritmo de espera se utiliza después de una colisión en Ethernet clásica?

- a) Asignación fija de ranuras.
- b) FIFO exclusivamente.
- c) Retroceso exponencial binario truncado.
- d) Round robin obligatorio.

**32.** Una trama llega sin etiqueta a un puerto configurado para asignarle una VLAN. El identificador de esa VLAN en la configuración del puerto se denomina:

- a) TPID.
- b) DEI.
- c) PCP.
- d) PVID.

**33.** ¿Qué velocidades se asocian a IEEE 802.3df-2024?

- a) 400 y 800 Gbit/s.
- b) 10 y 25 Gbit/s.
- c) 40 y 100 Gbit/s.
- d) 2,5 y 5 Gbit/s.

**34.** Un switch desea limitar la difusión de multicast IPv4 y para ello observa los mensajes con los que los hosts se unen a los grupos. Indique el mecanismo:

- a) ARP proxy.
- b) DHCP relay.
- c) MLD snooping exclusivamente.
- d) IGMP snooping.

**35.** El conmutador empieza a reenviar una trama antes de haberla recibido por completo. Identifique la técnica:

- a) Cut-through.
- b) Polling.
- c) Routing por estado de enlace.
- d) Store-and-forward.

**36.** ¿Cuál es el tiempo de ranura clásico de Ethernet half-duplex a 10 y 100 Mbit/s?

- a) 64 tiempos de bit.
- b) 4096 tiempos de bit.
- c) 96 tiempos de bit.
- d) 512 tiempos de bit.

**37.** ¿Cuántos octetos tiene el preámbulo Ethernet sin incluir el delimitador SFD?

- a) 8.
- b) 6.
- c) 7.
- d) 4.

**38.** ¿Qué algoritmo de detección de errores utiliza Ethernet en FCS?

- a) CRC-16 exclusivamente.
- b) HMAC.
- c) SHA-256.
- d) CRC-32.

**39.** Al interpretar una trama Ethernet, el delimitador que señala su comienzo inmediatamente después del preámbulo es:

- a) SFD.
- b) FCS.
- c) LLC.
- d) TPID.

**40.** ¿Qué topología física ofrece conexiones directas entre todos los pares de nodos?

- a) Malla completa.
- b) Estrella.
- c) Árbol.
- d) Anillo simple.

**41.** ¿Qué estándar histórico IEEE correspondía a Token Bus?

- a) 802.5.
- b) 802.3.
- c) 802.6.
- d) 802.4.

**42.** Una estudiante visita otra universidad y se conecta allí utilizando las credenciales de su institución académica de origen. El servicio de itinerancia federada es:

- a) CAPWAP.
- b) eduroam.
- c) EduVPN exclusivamente.
- d) WPS.

**43.** ¿Qué campo de la cabecera LLC identifica el punto de acceso al servicio de destino?

- a) TPID.
- b) DSAP.
- c) FCS.
- d) SSAP.

**44.** ¿Cuál es el tamaño máximo de una trama Ethernet básica sin etiqueta VLAN ni extensiones, desde la MAC destino hasta FCS?

- a) 1518 octetos.
- b) 1536 octetos.
- c) 1522 octetos.
- d) 1500 octetos.

**45.** ¿Qué temporizador clásico predeterminado de STP tiene un valor de 2 segundos?

- a) Max Age.
- b) Forward Delay.
- c) Hello Time.
- d) Aging Time de FDB.

**46.** ¿Qué enmienda IEEE introdujo las primeras especificaciones de Ethernet de 10 Gbit/s?

- a) 802.3ae.
- b) 802.3af.
- c) 802.3bs.
- d) 802.3ab.

**47.** Al clasificar estándares históricos de redes locales se necesita la referencia de IEEE para Token Ring. Señale la correcta:

- a) 802.4.
- b) 802.16.
- c) 802.6.
- d) 802.5.

**48.** ¿Qué bit del primer octeto de una MAC Ethernet distingue direcciones individuales y de grupo?

- a) DEI.
- b) I/G.
- c) PCP.
- d) U/L.

**49.** Un laboratorio revisa la norma que define la etiqueta VLAN de las tramas Ethernet. La referencia que corresponde a ese etiquetado es:

- a) IEEE 802.1AX.
- b) IEEE 802.1AB.
- c) IEEE 802.1X.
- d) IEEE 802.1Q.

**50.** ¿Qué extensión de LLC utiliza un identificador de organización y un identificador de protocolo?

- a) SNAP.
- b) NCP.
- c) LACP.
- d) STP.

**51.** En un armario de comunicaciones se necesita terminar y organizar el cableado fijo antes de conectarlo con equipos activos. El elemento adecuado es:

- a) Patch panel.
- b) Latiguillo exclusivamente.
- c) Transceptor SFP.
- d) Router.

**52.** ¿Qué estándar introdujo el tipo 2 de PoE con potencia máxima de 30 W en el PSE?

- a) IEEE 802.3az.
- b) IEEE 802.3bt.
- c) IEEE 802.3at.
- d) IEEE 802.3af.

**53.** ¿Qué estándar introdujo el tipo 1 de PoE con potencia máxima de 15,4 W en el PSE?

- a) IEEE 802.3at.
- b) IEEE 802.3ab.
- c) IEEE 802.3bt.
- d) IEEE 802.3af.

**54.** Entre las enmiendas históricas de spanning tree, señale la que introdujo Rapid Spanning Tree Protocol:

- a) IEEE 802.1s.
- b) IEEE 802.1p.
- c) IEEE 802.1aq.
- d) IEEE 802.1w.

**55.** ¿Qué tecnología aplica redes ópticas pasivas a la infraestructura LAN de un edificio?

- a) VDSL.
- b) Token Ring.
- c) POL.
- d) PLC exclusivamente.

**56.** ¿Qué estándar histórico IEEE definió DQDB para redes metropolitanas?

- a) 802.8.
- b) 802.5.
- c) 802.6.
- d) 802.2.

**57.** ¿Qué tipo histórico de servicio LLC es sin conexión y con confirmación?

- a) Tipo 2.
- b) Tipo 4.
- c) Tipo 3.
- d) Tipo 1.

**58.** En Token Ring, se quiere cablear las estaciones en estrella física sin perder el anillo lógico. El dispositivo usado tradicionalmente para ello es:

- a) CMTS.
- b) OLT.
- c) DSLAM.
- d) MAU.

**59.** ¿Qué estándar histórico IEEE correspondía a Logical Link Control?

- a) 802.4.
- b) 802.1AX.
- c) 802.6.
- d) 802.2.

**60.** ¿Tras cuántos intentos fallidos por colisión abandona la transmisión Ethernet half-duplex clásica?

- a) 16.
- b) 64.
- c) 8.
- d) 32.

**61.** ¿Qué método de acceso clásico emplea IEEE 802.11 para reducir la probabilidad de colisiones?

- a) Token Bus.
- b) CSMA/CD.
- c) CSMA/CA.
- d) DQDB.

**62.** ¿Qué longitud tiene una etiqueta VLAN IEEE 802.1Q ordinaria?

- a) 12 octetos.
- b) 2 octetos.
- c) 8 octetos.
- d) 4 octetos.

**63.** ¿Qué componente interconecta segmentos Ethernet mediante aprendizaje de direcciones MAC?

- a) Módem exclusivamente.
- b) Bridge.
- c) Servidor DNS.
- d) Repetidor.

**64.** Se exige recibir la trama Ethernet completa y poder verificar su FCS antes de reenviarla. Seleccione el método de conmutación:

- a) Cut-through.
- b) Store-and-forward.
- c) Repeating.
- d) Fragment-free exclusivamente.

**65.** ¿Qué protocolo normalizado mediante RFC 5415 facilita el control y aprovisionamiento de puntos de acceso inalámbricos?

- a) LACP.
- b) CAPWAP.
- c) SNMPv1 exclusivamente.
- d) VTP.

**66.** ¿Qué mecanismo de IEEE 802.11 representa la reserva virtual del medio?

- a) FCS.
- b) BSSID.
- c) SSID.
- d) NAV.

**67.** En una Ethernet clásica, un dispositivo repite las señales recibidas hacia sus demás puertos y todos los equipos conectados comparten un único dominio de colisión. Identifique el dispositivo:

- a) Bridge.
- b) Hub.
- c) Switch multicapa.
- d) Router.

**68.** ¿Qué estándar define las capas física y MAC utilizadas por tecnologías como Zigbee y Thread?

- a) IEEE 802.15.4.
- b) IEEE 802.3at.
- c) IEEE 802.16.
- d) IEEE 802.11r.

**69.** ¿Qué mecanismo se utiliza en Ethernet compartida half-duplex para detectar colisiones?

- a) CSMA/CD.
- b) OFDMA.
- c) CSMA/CA.
- d) LACP.

**70.** En Cisco IOS, ¿qué protección pone en estado `err-disabled` un puerto PortFast si recibe una BPDU?

- a) Port mirroring.
- b) BPDU Guard.
- c) DHCP snooping.
- d) Root Guard exclusivamente.

**71.** ¿Qué elemento se utiliza en ambos extremos de un bus Ethernet coaxial para evitar reflexiones de señal?

- a) Conmutador.
- b) Terminador de impedancia.
- c) Transceptor óptico.
- d) Repetidor obligatorio.

**72.** ¿Qué método de acceso controlado autoriza la transmisión al poseedor de un testigo?

- a) Token Passing.
- b) ALOHA.
- c) CSMA/CD.
- d) CSMA/CA.

**73.** Identifique la familia de estándares IEEE a la que pertenecen las distintas variantes de Ethernet:

- a) 802.5.
- b) 802.11.
- c) 802.3.
- d) 802.15.

**74.** ¿Qué cmdlet PowerShell permite consultar estadísticas de adaptadores de red?

- a) `Get-NetAdapterStatistics`
- b) `Get-NetRoute`
- c) `Get-NetIPConfiguration`
- d) `Get-NetNeighbor`

**75.** ¿Qué variante Ethernet óptica de 10 Gbit/s está diseñada para alcanzar 10 km en fibra monomodo compatible?

- a) 10GBASE-T.
- b) 1000BASE-LX.
- c) 10GBASE-LR.
- d) 10GBASE-SR.

**76.** ¿Cuáles son los tres estados de puerto definidos en RSTP?

- a) Discarding, learning y forwarding.
- b) Listening, learning y blocking.
- c) Root, designated y alternate.
- d) Blocking, listening y disabled exclusivamente.

**77.** ¿Qué intervalo mínimo clásico separa tramas Ethernet consecutivas?

- a) 96 tiempos de bit.
- b) 32 tiempos de bit.
- c) 512 tiempos de bit.
- d) 64 tiempos de bit.

**78.** ¿Qué familia de normas internacionales regula el cableado genérico de instalaciones de usuario?

- a) ISO/IEC 15408.
- b) ISO/IEC 7498.
- c) ISO/IEC 11801.
- d) ISO/IEC 27001.

**79.** Al evaluar la itinerancia Wi-Fi se necesita la enmienda histórica de IEEE 802.11 que facilita las transiciones rápidas entre BSS mediante Fast BSS Transition. La referencia es:

- a) 802.11p.
- b) 802.11v exclusivamente.
- c) 802.11r.
- d) 802.11k.

**80.** ¿Qué enmienda IEEE introdujo Fast Ethernet a 100 Mbit/s?

- a) 802.3ab.
- b) 802.3z.
- c) 802.3ae.
- d) 802.3u.

**81.** ¿Qué identificador distingue un BSS inalámbrico, normalmente mediante una dirección MAC?

- a) ESS.
- b) SSID.
- c) PVID.
- d) BSSID.

**82.** La enmienda de IEEE que introdujo las especificaciones de Ethernet de 40 y 100 Gbit/s es:

- a) 802.3z.
- b) 802.3ba.
- c) 802.3ae.
- d) 802.3u.

**83.** Varios puentes participan en la elección de raíz de STP. El criterio que determina el ganador es:

- a) Mayor dirección MAC exclusivamente.
- b) Mayor Bridge ID.
- c) Menor Bridge ID.
- d) Mayor velocidad de puerto exclusivamente.

**84.** ¿Qué enmienda histórica de IEEE 802.11 proporciona mecanismos de información de vecinos y mediciones radioeléctricas?

- a) 802.11r.
- b) 802.11p.
- c) 802.11ac.
- d) 802.11k.

**85.** Cuando una trama llega al switch, este aprende por qué puerto puede llegar al emisor. Para ello toma de la trama:

- a) IP de destino.
- b) MAC de origen.
- c) MAC de destino.
- d) Puerto TCP de origen.

**86.** ¿Qué rol STP identifica el puerto con el mejor camino hacia la raíz en un puente no raíz?

- a) Designated port necesariamente.
- b) Backup port.
- c) Alternate port.
- d) Root port.

**87.** Una técnica histórica de conmutación espera los primeros 64 octetos antes de reenviar, con el fin de reducir el paso de fragmentos de colisión. ¿Cómo se denomina?

- a) Fast retransmit.
- b) Fragment-free.
- c) Split horizon.
- d) Store-and-forward exclusivamente.

**88.** ¿Qué enmienda histórica IEEE 802.11 se asocia a comunicaciones vehiculares?

- a) 802.11k.
- b) 802.11n.
- c) 802.11p.
- d) 802.11r.

**89.** ¿Qué variante propietaria Cisco mantiene una instancia de spanning tree por VLAN?

- a) LLDP.
- b) PVST+.
- c) LACP.
- d) SPB.

**90.** En la documentación de un equipo de red se emplean las siglas SOHO para señalar su entorno de uso. Indique su significado:

- a) Single Operator/Home Outlet.
- b) Shared Optical Host Organization.
- c) Small Office/Home Office.
- d) System Operation Hardware Organization.

**91.** ¿Qué término identifica una red ad hoc clásica IEEE 802.11 sin punto de acceso?

- a) IBSS.
- b) VLAN.
- c) ESS.
- d) DS.

**92.** Llega una trama unicast y el switch no conoce el puerto correspondiente a su destino dentro de esa VLAN. ¿Cuál es la actuación habitual?

- a) Flooding por los puertos elegibles excepto el de entrada.
- b) Envío a todas las VLAN.
- c) Envío exclusivo a la puerta de enlace.
- d) Descarte obligatorio.

**93.** ¿Qué rendimiento máximo teórico corresponde a Slotted ALOHA bajo las hipótesis clásicas?

- a) Aproximadamente 36,8 %.
- b) 50 %.
- c) 100 %.
- d) Aproximadamente 18,4 %.

**94.** ¿Cuál es el tamaño mínimo de una trama Ethernet básica sin VLAN desde la MAC de destino hasta FCS?

- a) 72 octetos.
- b) 64 octetos.
- c) 46 octetos.
- d) 60 octetos.

**95.** Dos interfaces Ethernet compatibles deben acordar la velocidad y el dúplex del enlace. El procedimiento previsto para ello se denomina:

- a) ARP.
- b) DHCP.
- c) Autonegociación.
- d) Spanning tree.

**96.** En una LAN jerárquica, un nivel reúne enlaces de la capa de acceso y aplica políticas de red antes de alcanzar el núcleo. Ese nivel es el de:

- a) Distribución.
- b) Núcleo exclusivamente.
- c) Acceso.
- d) Física exclusivamente.

**97.** ¿Qué tipo histórico de servicio LLC es orientado a conexión y ofrece control de flujo y errores?

- a) Tipo 4.
- b) Tipo 2.
- c) Tipo 3.
- d) Tipo 1.

**98.** ¿Cuántos bits ocupa el identificador de VLAN VID?

- a) 8.
- b) 16.
- c) 12.
- d) 3.

**99.** ¿Qué conjunto de servicio se forma mediante BSS interconectados por un sistema de distribución?

- a) PAN exclusivamente.
- b) SSID.
- c) ESS.
- d) IBSS.

**100.** ¿Qué velocidad nominal ofrecía FDDI clásico?

- a) 1 Gbit/s.
- b) 16 Mbit/s.
- c) 100 Mbit/s.
- d) 10 Mbit/s.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 26 | C | 51 | A | 76 | A |
| 2 | D | 27 | A | 52 | C | 77 | A |
| 3 | D | 28 | B | 53 | D | 78 | C |
| 4 | B | 29 | C | 54 | D | 79 | C |
| 5 | B | 30 | D | 55 | C | 80 | D |
| 6 | A | 31 | C | 56 | C | 81 | D |
| 7 | B | 32 | D | 57 | C | 82 | B |
| 8 | D | 33 | A | 58 | D | 83 | C |
| 9 | D | 34 | D | 59 | D | 84 | D |
| 10 | B | 35 | A | 60 | A | 85 | B |
| 11 | B | 36 | D | 61 | C | 86 | D |
| 12 | B | 37 | C | 62 | D | 87 | B |
| 13 | A | 38 | D | 63 | B | 88 | C |
| 14 | C | 39 | A | 64 | B | 89 | B |
| 15 | A | 40 | A | 65 | B | 90 | C |
| 16 | D | 41 | D | 66 | D | 91 | A |
| 17 | A | 42 | B | 67 | B | 92 | A |
| 18 | A | 43 | B | 68 | A | 93 | A |
| 19 | B | 44 | A | 69 | A | 94 | B |
| 20 | D | 45 | C | 70 | B | 95 | C |
| 21 | B | 46 | A | 71 | B | 96 | A |
| 22 | D | 47 | D | 72 | A | 97 | B |
| 23 | B | 48 | B | 73 | C | 98 | C |
| 24 | C | 49 | D | 74 | A | 99 | C |
| 25 | C | 50 | A | 75 | C | 100 | C |
