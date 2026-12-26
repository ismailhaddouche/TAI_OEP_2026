# Anexo explicativo de tests · IV.10. Redes locales. Tipología. Técnicas de transmisión. Métodos de acceso. Dispositivos de interconexión.

[Cuestionario y solucionario](../bloque-04-tema-10.md)

## Pregunta 1 · D

IEEE 802.1AX especifica la agregación de enlaces e incluye LACP para coordinarla entre equipos. IEEE 802.3ad fue la referencia histórica de la agregación en Ethernet. [IEEE 802.1AX, agregación de enlaces](https://1.ieee802.org/tsn/802-1ax-rev/) · [Bloque IV, tema 10, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#73-agregación-de-enlaces).

## Pregunta 2 · C

En una red óptica pasiva, un divisor reparte la potencia de una señal entre varias ramas. Es un componente óptico pasivo y puede distribuir la señal hacia varias terminales sin alimentación eléctrica local. [Nokia, redes locales ópticas pasivas](https://www.nokia.com/networks/solutions/optical-lan-pol-for-industrial-sites/) · [Bloque IV, tema 10, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#12-topologías-físicas-y-lógicas).

## Pregunta 3 · D

IEEE 802.1Q reserva el VID 4095 y admite identificadores de VLAN del 1 al 4094. La reserva de 1002 a 1005 para FDDI y Token Ring corresponde a determinadas plataformas Cisco. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Cisco, rangos de VLAN](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst1000/software/releases/15_2_7_e/configuration_guides/vlan/b_1527e_vlan_c1000_cg/configuring_vlan.pdf) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 4 · D

En el campo Length/Type de Ethernet, un valor desde 1536 o `0x0600` identifica un EtherType. Los valores de hasta 1500 representan la longitud del campo de datos. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet).

## Pregunta 5 · D

IEEE 802.1s introdujo MSTP (Multiple Spanning Tree Protocol), que permite agrupar VLAN en instancias de árbol. El mecanismo quedó integrado después en IEEE 802.1Q. [IEEE 802.1s, referencia histórica](https://www.ieee802.org/1/pages/802.1s.html) · [Bloque IV, tema 10, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#82-rstp-y-mstp).

## Pregunta 6 · A

Para PoE de tipo 4, la referencia de 90 W corresponde al equipo suministrador (PSE). En el extremo alimentado (PD) se toman 71,3 W como referencia, considerando las pérdidas admitidas en el cableado. [Ethernet Alliance, tipos y potencia PoE](https://ethernetalliance.org/wp-content/uploads/2020/02/EthernetAlliance_Gen2PoECertProgram_techbrief-FINAL-19DEC19.pdf#page=3) · [Bloque IV, tema 10, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#33-alimentación-por-ethernet).

## Pregunta 7 · C

La familia ISO 9314 corresponde a FDDI (Fiber Distributed Data Interface). Define aspectos de una red de fibra con acceso por testigo y una topología de doble anillo. [ISO 9314-1, referencia histórica](https://www.iso.org/standard/16973.html) · [Bloque IV, tema 10, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#44-paso-de-testigo-y-tecnologías-históricas).

## Pregunta 8 · C

En Ethernet, la MAC de un grupo multicast IPv4 empieza con `01:00:5E`, seguido de un bit a cero y los 23 bits inferiores de la dirección del grupo. Varios grupos IPv4 pueden compartir la misma MAC. [RFC 1112](https://www.rfc-editor.org/rfc/rfc1112.html) · [Bloque IV, tema 10, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#53-direccionamiento-mac).

## Pregunta 9 · D

40GBASE-T se diseñó para enlaces sobre par trenzado de categoría 8 de hasta 30 m de canal. La longitud comprende el cableado y los latiguillos del canal conforme a la especificación. [IEEE 802.3bq](https://standards.ieee.org/ieee/802.3bq/6227/) · [Bloque IV, tema 10, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#32-cableado-estructurado) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 10 · A

IEEE 802.3bt introdujo los tipos 3 y 4 de PoE y el suministro de mayor potencia mediante los cuatro pares del cable. Los tipos anteriores se introdujeron mediante IEEE 802.3af y 802.3at. [IEEE 802.3bt](https://standards.ieee.org/ieee/802.3/7071/) · [Ethernet Alliance, tipos y potencia PoE](https://ethernetalliance.org/wp-content/uploads/2020/02/EthernetAlliance_Gen2PoECertProgram_techbrief-FINAL-19DEC19.pdf#page=3) · [Bloque IV, tema 10, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#33-alimentación-por-ethernet).

## Pregunta 11 · B

La capa de acceso conecta a los dispositivos finales, como ordenadores y teléfonos IP. Los enlaces ascendentes llevan su tráfico hacia la capa de distribución. [Bloque IV, tema 10, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#13-arquitectura-jerárquica).

## Pregunta 12 · C

La dirección Ethernet de un grupo multicast IPv6 se forma anteponiendo `33:33` a los 32 bits inferiores de la dirección IPv6 de destino. El procedimiento se define para la transmisión de IPv6 sobre Ethernet. [RFC 2464](https://www.rfc-editor.org/rfc/rfc2464.html) · [Bloque IV, tema 10, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#53-direccionamiento-mac).

## Pregunta 13 · A

IEEE 802.1aq introdujo Shortest Path Bridging (SPB). Esta técnica emplea IS-IS en redes de puentes para calcular caminos de menor coste y aprovechar rutas entre nodos. [IEEE 802.1aq, Shortest Path Bridging](https://www.ieee802.org/1/pages/802.1aq.html) · [Bloque IV, tema 10, § 8.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#83-shortest-path-bridging).

## Pregunta 14 · C

La FDB (Filtering Database) vincula direcciones MAC con puertos y contextos de filtrado. El puente utiliza esas asociaciones para decidir por dónde reenviar las tramas. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#62-aprendizaje-y-reenvío).

## Pregunta 15 · D

En la topología leaf-spine, cada switch leaf tiene un enlace a cada spine. Los leaf conectan los equipos y los spine proporcionan caminos entre los leaf. [Bloque IV, tema 10, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#13-arquitectura-jerárquica).

## Pregunta 16 · B

VTP (VLAN Trunking Protocol) es un protocolo de Cisco para distribuir información de VLAN entre switches de un mismo dominio administrativo. [Cisco, VLAN Trunking Protocol](https://www.cisco.com/c/en/us/support/docs/lan-switching/vtp/10558-21.html) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 17 · B

Auto-MDI/MDIX ajusta automáticamente la correspondencia entre los pares de transmisión y recepción. Así, dos interfaces compatibles pueden enlazarse sin requerir un tipo concreto de cruce en el latiguillo. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#32-cableado-estructurado).

## Pregunta 18 · B

Los cables individuales hacia el hub forman una estrella física. El hub repite señales a los demás puertos y hace que los equipos compartan lógicamente el medio y el dominio de colisión. [Bloque IV, tema 10, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#12-topologías-físicas-y-lógicas) · [Bloque IV, tema 10, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#61-dispositivos).

## Pregunta 19 · C

MVRP (Multiple VLAN Registration Protocol) registra dinámicamente información de pertenencia a VLAN entre puentes. Se basa en MRP y sucedió al mecanismo histórico GVRP. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 20 · C

8P8C significa ocho posiciones y ocho contactos. Es la configuración del conector modular que suele denominarse RJ45 en el cableado Ethernet. [Bloque IV, tema 10, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#32-cableado-estructurado).

## Pregunta 21 · D

Una topología en estrella conecta cada terminal mediante un enlace propio hacia un nodo central. La descripción se refiere al trazado físico de los enlaces. [Bloque IV, tema 10, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#12-topologías-físicas-y-lógicas).

## Pregunta 22 · B

Un switch con MLD snooping observa los mensajes de pertenencia a grupos multicast IPv6. Con esa información restringe el reenvío a los puertos interesados y a los que correspondan a routers multicast. [RFC 4541](https://www.rfc-editor.org/rfc/rfc4541.html) · [Bloque IV, tema 10, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#62-aprendizaje-y-reenvío).

## Pregunta 23 · A

IEEE 802.3ab introdujo 1000BASE-T, la variante Gigabit Ethernet sobre los cuatro pares del cableado de cobre de par trenzado. [IEEE 802.3ab, 1000BASE-T](https://standards.ieee.org/wp-content/uploads/import/documents/interpretations/802.3ab-1999_interp.pdf) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 24 · A

El VID 0 identifica una trama etiquetada para indicar prioridad sin especificar una VLAN. El dispositivo aplica a la trama la clasificación de entrada que corresponda al puerto. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 25 · B

En polling, un controlador consulta a las estaciones para concederles la oportunidad de transmitir. El turno depende de la consulta y evita que todas deban competir a la vez por el medio. [Bloque IV, tema 10, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#41-clasificación).

## Pregunta 26 · A

Las BPDU (Bridge Protocol Data Units) intercambian información de control entre puentes que ejecutan spanning tree. Entre otros datos, anuncian la raíz conocida y el coste del camino hacia ella. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#81-spanning-tree-protocol).

## Pregunta 27 · C

En ALOHA puro, una estación transmite cuando tiene datos, sin escuchar antes el medio ni esperar a una ranura. La división del tiempo en ranuras caracteriza a Slotted ALOHA. [Bloque IV, tema 10, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#41-clasificación).

## Pregunta 28 · B

`bridge fdb show` consulta la base de datos de reenvío de los puentes Linux. Las entradas permiten relacionar una dirección MAC con el puerto asociado y, cuando se aplica, con una VLAN. [Manual de bridge, iproute2](https://man7.org/linux/man-pages/man8/bridge.8.html) · [Bloque IV, tema 10, § 10.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#102-herramientas).

## Pregunta 29 · D

En QinQ, el TPID `0x88A8` identifica habitualmente la etiqueta exterior de servicio (S-tag). La trama conserva dentro la etiqueta del cliente cuando está presente. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 30 · C

PSE (Power Sourcing Equipment) designa el equipo que suministra energía mediante Ethernet, por ejemplo un switch PoE. El PD (Powered Device) es el dispositivo que la recibe. [Ethernet Alliance, tipos y potencia PoE](https://ethernetalliance.org/wp-content/uploads/2020/02/EthernetAlliance_Gen2PoECertProgram_techbrief-FINAL-19DEC19.pdf#page=3) · [Bloque IV, tema 10, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#33-alimentación-por-ethernet).

## Pregunta 31 · B

El retroceso exponencial binario truncado elige al azar una espera expresada en tiempos de ranura. El intervalo de elección crece con las colisiones sucesivas hasta alcanzar el límite previsto. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#42-csmacd).

## Pregunta 32 · C

El puerto utiliza el PVID 20 para clasificar tanto la trama sin etiqueta como la trama con VID 0. En la segunda, PCP 5 expresa prioridad, no pertenencia a la VLAN 5. [RFC 4363, PVID y clasificación de entrada](https://www.rfc-editor.org/rfc/rfc4363.html) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 33 · A

IEEE 802.3df-2024 incorpora especificaciones para Ethernet de 400 y 800 Gbit/s. Define capas físicas y parámetros de gestión para ambas velocidades, además de parámetros MAC para 800 Gbit/s. [IEEE 802.3df-2024](https://standards.ieee.org/ieee/802.3df/11107/) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 34 · D

IGMP snooping permite a un switch observar los mensajes de pertenencia a grupos multicast IPv4. El reenvío se concentra en los puertos que corresponden al grupo y a los routers multicast. [RFC 4541](https://www.rfc-editor.org/rfc/rfc4541.html) · [Bloque IV, tema 10, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#62-aprendizaje-y-reenvío).

## Pregunta 35 · D

Cut-through comienza el reenvío tras leer la información inicial necesaria para elegir la salida. Reduce la espera inicial y puede reenviar parte de una trama antes de disponer del FCS para verificarla. [Bloque IV, tema 10, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#63-técnicas-de-conmutación).

## Pregunta 36 · C

El tiempo de ranura clásico de Ethernet a 10 y 100 Mbit/s en half-duplex es de 512 tiempos de bit. Equivale al tiempo de transmisión de 64 octetos y se relaciona con la detección de colisiones. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#42-csmacd).

## Pregunta 37 · C

El preámbulo Ethernet consta de siete octetos que permiten sincronizar al receptor. A continuación se transmite el SFD, que añade un octeto independiente. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet).

## Pregunta 38 · B

El FCS (Frame Check Sequence) de Ethernet contiene el resultado de CRC-32. El receptor comprueba ese valor para detectar errores de transmisión en la trama. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet).

## Pregunta 39 · A

El SFD (Start Frame Delimiter) es el octeto que va después del preámbulo. Señala que a continuación comienza la trama con la dirección MAC de destino. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet).

## Pregunta 40 · A

En una malla completa, cada nodo tiene un enlace directo con cada uno de los demás. El número de enlaces crece al multiplicarse las parejas posibles de nodos. [Bloque IV, tema 10, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#12-topologías-físicas-y-lógicas).

## Pregunta 41 · B

IEEE 802.4 fue el estándar histórico de Token Bus. Empleaba un medio en bus y un orden lógico de paso de testigo para conceder el turno de transmisión. [Bloque IV, tema 10, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#21-familia-de-estándares) · [Bloque IV, tema 10, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#44-paso-de-testigo-y-tecnologías-históricas).

## Pregunta 42 · B

eduroam es un servicio federado de itinerancia académica. La persona visitante accede a la red de la institución participante con credenciales de su institución de origen. [eduroam España, servicio de movilidad](https://www.eduroam.es/inicio) · [Bloque IV, tema 10, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#91-arquitectura-ieee-80211).

## Pregunta 43 · A

DSAP (Destination Service Access Point) identifica el punto de acceso al servicio de destino en la cabecera LLC. SSAP identifica el correspondiente punto de origen. [ISO/IEC 8802-2, Logical Link Control](https://www.iso.org/standard/30174.html) · [Bloque IV, tema 10, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#22-subcapas-llc-y-mac).

## Pregunta 44 · D

La trama Ethernet básica sin etiqueta suma 14 octetos de cabecera MAC, hasta 1 500 de datos y 4 de FCS. El total máximo, desde la dirección de destino hasta FCS, es 1 518 octetos. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet).

## Pregunta 45 · A

En STP clásico, Hello Time es el intervalo de referencia de 2 segundos entre anuncios que origina el puente raíz. Max Age y Forward Delay son temporizadores distintos. [Cisco, temporizadores de spanning tree](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol/19120-122.pdf#page=3) · [Bloque IV, tema 10, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#81-spanning-tree-protocol).

## Pregunta 46 · D

IEEE 802.3ae fue la primera enmienda que especificó Ethernet de 10 Gbit/s. Incluyó variantes ópticas como 10GBASE-SR y 10GBASE-LR. [IEEE, grupo de trabajo 802.3ae](https://www.ieee802.org/3/ae/) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 47 · C

IEEE 802.5 identificaba Token Ring. Las estaciones compartían el anillo lógico y transmitían al recibir el testigo. [Bloque IV, tema 10, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#21-familia-de-estándares) · [Bloque IV, tema 10, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#44-paso-de-testigo-y-tecnologías-históricas).

## Pregunta 48 · C

I/G (Individual/Group) es el bit menos significativo del primer octeto de una dirección MAC Ethernet. Su valor 0 identifica una dirección individual y 1 identifica una dirección de grupo. [IEEE Registration Authority](https://standards.ieee.org/products-programs/regauth/) · [Bloque IV, tema 10, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#53-direccionamiento-mac).

## Pregunta 49 · C

IEEE 802.1Q define la etiqueta de VLAN que puede insertarse en una trama Ethernet. Sus campos permiten indicar la identificación de VLAN y la prioridad de la trama. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 50 · B

SNAP amplía el encabezado LLC para identificar un protocolo mediante un identificador de organización y un identificador de protocolo. Permite discriminar protocolos adicionales sobre el mismo enlace. [RFC 1042](https://www.rfc-editor.org/rfc/rfc1042.html) · [Bloque IV, tema 10, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#22-subcapas-llc-y-mac).

## Pregunta 51 · D

Un patch panel o panel de parcheo termina y ordena los cables fijos del edificio. Los latiguillos conectan sus puertos a equipos activos, como los switches. [Bloque IV, tema 10, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#32-cableado-estructurado).

## Pregunta 52 · B

IEEE 802.3at introdujo PoE de tipo 2, que admite hasta 30 W en el PSE de referencia. La potencia disponible en el extremo alimentado es menor por las pérdidas contempladas en el enlace. [Ethernet Alliance, tipos y potencia PoE](https://ethernetalliance.org/wp-content/uploads/2020/02/EthernetAlliance_Gen2PoECertProgram_techbrief-FINAL-19DEC19.pdf#page=3) · [Bloque IV, tema 10, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#33-alimentación-por-ethernet).

## Pregunta 53 · B

IEEE 802.3af introdujo PoE de tipo 1. Para este tipo, 15,4 W es la potencia máxima de referencia del equipo que suministra energía. [Ethernet Alliance, tipos y potencia PoE](https://ethernetalliance.org/wp-content/uploads/2020/02/EthernetAlliance_Gen2PoECertProgram_techbrief-FINAL-19DEC19.pdf#page=3) · [Bloque IV, tema 10, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#33-alimentación-por-ethernet).

## Pregunta 54 · A

IEEE 802.1w introdujo RSTP (Rapid Spanning Tree Protocol). Su objetivo es reducir el tiempo de convergencia del árbol cuando cambia la topología. [IEEE 802.1w, referencia histórica](https://www.ieee802.org/1/pages/802.1w.html) · [Bloque IV, tema 10, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#82-rstp-y-mstp).

## Pregunta 55 · B

POL (Passive Optical LAN) utiliza tecnología de red óptica pasiva para distribuir conectividad dentro de un edificio o campus. Los divisores pasivos reparten la señal hacia las terminales de usuario. [Nokia, redes locales ópticas pasivas](https://www.nokia.com/networks/solutions/optical-lan-pol-for-industrial-sites/) · [Bloque IV, tema 10, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#12-topologías-físicas-y-lógicas).

## Pregunta 56 · A

IEEE 802.6 definió DQDB (Distributed Queue Dual Bus) para redes metropolitanas. La arquitectura utilizaba dos buses unidireccionales y un mecanismo de cola distribuida. [Bloque IV, tema 10, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#21-familia-de-estándares).

## Pregunta 57 · C

LLC tipo 3 ofrece un servicio sin conexión con confirmación. LLC tipo 1 es también sin conexión y prescinde de esas confirmaciones. [ISO/IEC 8802-2, Logical Link Control](https://www.iso.org/standard/30174.html) · [Bloque IV, tema 10, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#22-subcapas-llc-y-mac).

## Pregunta 58 · C

En Token Ring, la MAU (Multistation Access Unit) reúne los cables de las estaciones en una estrella física. Sus conexiones internas mantienen el recorrido en anillo lógico del testigo. [Bloque IV, tema 10, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#44-paso-de-testigo-y-tecnologías-históricas).

## Pregunta 59 · C

IEEE 802.2 fue el estándar histórico de LLC (Logical Link Control). Definía la subcapa de enlace que proporciona servicios de comunicación lógica por encima de MAC. [ISO/IEC 8802-2, Logical Link Control](https://www.iso.org/standard/30174.html) · [Bloque IV, tema 10, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#21-familia-de-estándares) · [Bloque IV, tema 10, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#22-subcapas-llc-y-mac).

## Pregunta 60 · D

En Ethernet half-duplex clásica, el transmisor abandona la trama cuando alcanza el límite de 16 intentos fallidos por colisión. Antes aplica el retroceso para espaciar los reintentos. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#42-csmacd).

## Pregunta 61 · B

CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance) comprueba el medio y utiliza un tiempo de espera que reduce la probabilidad de transmisiones simultáneas. Es el método clásico de acceso distribuido de IEEE 802.11. [IEEE, grupo 802.11](https://www.ieee802.org/11/) · [Bloque IV, tema 10, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#43-csmaca).

## Pregunta 62 · A

Una etiqueta IEEE 802.1Q añade cuatro octetos. Dos corresponden a TPID y los otros dos contienen la información de prioridad, descarte e identificador de VLAN. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 63 · B

Un bridge o puente enlaza segmentos Ethernet en capa 2. Aprende direcciones MAC de origen y usa su base de reenvío para dirigir tramas hacia el segmento apropiado. [Bloque IV, tema 10, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#61-dispositivos) · [Bloque IV, tema 10, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#62-aprendizaje-y-reenvío).

## Pregunta 64 · C

Store-and-forward espera a recibir la trama completa antes de decidir el reenvío. Así puede comprobar el FCS y descartar una trama que haya llegado con errores. [Bloque IV, tema 10, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#63-técnicas-de-conmutación).

## Pregunta 65 · B

CAPWAP (Control and Provisioning of Wireless Access Points) permite que un controlador gestione y aprovisione puntos de acceso inalámbricos. El RFC 5415 especifica el protocolo base. [RFC 5415](https://www.rfc-editor.org/rfc/rfc5415.html) · [Bloque IV, tema 10, § 9.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#92-planificación-y-administración).

## Pregunta 66 · B

NAV (Network Allocation Vector) es el temporizador con el que una estación representa que el medio estará reservado durante un intervalo anunciado. Complementa la detección física de portadora en IEEE 802.11. [IEEE, grupo 802.11](https://www.ieee802.org/11/) · [Bloque IV, tema 10, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#43-csmaca).

## Pregunta 67 · A

Un hub actúa como repetidor multipuerto y replica señales físicas. Todos los equipos conectados comparten el dominio de colisión porque el hub no separa sus segmentos lógicos. [Bloque IV, tema 10, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#61-dispositivos).

## Pregunta 68 · B

IEEE 802.15.4 define capas física y MAC para redes inalámbricas de baja tasa de datos. Zigbee y Thread construyen sus funciones de red sobre esas capas. [IEEE 802.15.4](https://www.ieee802.org/15/pub/TG4.html) · [Bloque IV, tema 10, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#21-familia-de-estándares).

## Pregunta 69 · C

CSMA/CD (Carrier Sense Multiple Access with Collision Detection) escucha el medio y detecta colisiones durante la transmisión en una Ethernet compartida half-duplex. Tras una colisión aplica un tiempo de espera antes de volver a intentar transmitir. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#42-csmacd).

## Pregunta 70 · B

BPDU Guard protege puertos de acceso PortFast frente a BPDUs inesperadas. En Cisco IOS, al recibir una BPDU con esta protección habilitada, el puerto pasa a `err-disabled`. [Cisco, PortFast y BPDU Guard](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol/10586-65.html) · [Bloque IV, tema 10, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#82-rstp-y-mstp).

## Pregunta 71 · A

El bus coaxial se termina en ambos extremos con un elemento que adapta la impedancia. La adaptación absorbe la señal al final del cable y limita las reflexiones. [Bloque IV, tema 10, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#12-topologías-físicas-y-lógicas).

## Pregunta 72 · B

Token Passing entrega la autorización para transmitir a la estación que posee el testigo. Al cederlo, otra estación puede obtener el turno de uso del medio. [Bloque IV, tema 10, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#41-clasificación) · [Bloque IV, tema 10, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#44-paso-de-testigo-y-tecnologías-históricas).

## Pregunta 73 · B

IEEE 802.3 es la familia de normas Ethernet. Las distintas variantes conservan un marco común de enlace y especifican capas físicas para medios y velocidades diferentes. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#21-familia-de-estándares) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 74 · C

`Get-NetAdapterStatistics` devuelve contadores del adaptador de red, como tráfico, errores y descartes. Es el cmdlet destinado a consultar estadísticas del adaptador. [Microsoft Learn, Get-NetAdapterStatistics](https://learn.microsoft.com/en-us/powershell/module/netadapter/get-netadapterstatistics) · [Bloque IV, tema 10, § 10.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#102-herramientas).

## Pregunta 75 · C

10GBASE-LR transporta Ethernet de 10 Gbit/s sobre fibra monomodo con un alcance nominal de hasta 10 km. Su alcance la distingue de variantes ópticas de corto alcance como 10GBASE-SR. [IEEE, grupo de trabajo 802.3ae](https://www.ieee802.org/3/ae/) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 76 · C

RSTP usa los estados discarding, learning y forwarding. En learning aprende direcciones MAC y en forwarding también reenvía tramas de datos. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#82-rstp-y-mstp).

## Pregunta 77 · D

El intervalo mínimo clásico entre tramas Ethernet es de 96 tiempos de bit. Equivale al tiempo que ocuparía transmitir 12 octetos a la velocidad del enlace. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet).

## Pregunta 78 · B

ISO/IEC 11801 es la familia de normas de cableado genérico para instalaciones de usuario. Incluye requisitos generales y partes específicas para distintos tipos de emplazamiento, como oficinas y CPD. [ISO/IEC 11801-1, cableado genérico](https://www.iso.org/standard/66182.html) · [Bloque IV, tema 10, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#32-cableado-estructurado).

## Pregunta 79 · D

La enmienda histórica IEEE 802.11r introdujo Fast BSS Transition. Permite reducir el tiempo de transición entre puntos de acceso compatibles durante la itinerancia. [IEEE 802.11r, Fast BSS Transition](https://standards.ieee.org/ieee/802.11r/3954/) · [Bloque IV, tema 10, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#91-arquitectura-ieee-80211).

## Pregunta 80 · A

IEEE 802.3u introdujo las especificaciones de Fast Ethernet de 100 Mbit/s. Incluyó variantes como 100BASE-TX sobre par trenzado. [IEEE 802.3u, Fast Ethernet](https://standards.ieee.org/ieee/802.3u/1079/) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 81 · B

El BSSID (Basic Service Set Identifier) identifica un BSS concreto y normalmente se representa con una dirección MAC. Varios puntos de acceso de una misma red pueden compartir el SSID y tener BSSID distintos. [IEEE, grupo 802.11](https://www.ieee802.org/11/) · [Bloque IV, tema 10, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#91-arquitectura-ieee-80211).

## Pregunta 82 · A

IEEE 802.3ba introdujo las primeras especificaciones de Ethernet para 40 y 100 Gbit/s. Las velocidades se definieron con parámetros de enlace y variantes físicas adaptadas a sus medios. [IEEE, grupo de trabajo 802.3ba](https://www.ieee802.org/3/ba/) · [Bloque IV, tema 10, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#51-variantes-y-velocidades).

## Pregunta 83 · D

Se elige como puente raíz el equipo con menor Bridge ID. El identificador combina prioridad, extensión de sistema cuando se usa y dirección MAC. Entre puentes de la misma instancia con la misma prioridad gana la MAC menor. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#81-spanning-tree-protocol).

## Pregunta 84 · B

IEEE 802.11k incorporó mecanismos de medición de recursos radioeléctricos. Los informes de vecinos pueden ayudar a una estación a identificar puntos de acceso candidatos. [IEEE 802.11k, medición de recursos radio](https://standards.ieee.org/ieee/802.11k/3951/) · [Bloque IV, tema 10, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#91-arquitectura-ieee-80211).

## Pregunta 85 · D

El switch aprende la MAC de origen al recibir una trama y la asocia con el puerto de entrada en la FDB. Luego puede utilizar esa entrada cuando otra trama tenga esa MAC como destino. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#62-aprendizaje-y-reenvío).

## Pregunta 86 · D

En un puente no raíz, el root port es el puerto seleccionado para el mejor camino hacia la raíz. La selección considera el coste y los criterios de desempate del protocolo. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#81-spanning-tree-protocol).

## Pregunta 87 · A

PCF coordina el acceso por sondeo desde un punto coordinador. DCF emplea contienda distribuida. [Bloque IV, tema 10, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#43-csmaca).

## Pregunta 88 · C

IEEE 802.11p fue la enmienda histórica orientada a comunicaciones inalámbricas en entornos vehiculares. Adaptó el acceso radio para intercambios entre vehículos y con infraestructura vial. [IEEE 802.11p, entornos vehiculares](https://standards.ieee.org/ieee/802.11p/3953/) · [Bloque IV, tema 10, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#91-arquitectura-ieee-80211).

## Pregunta 89 · B

PVST+ es la variante de Cisco que mantiene una instancia de spanning tree por VLAN. Las VLAN pueden elegir puentes raíz y topologías lógicas distintos. [Cisco, tipos de spanning tree por VLAN](https://www.cisco.com/c/en/us/td/docs/iosxr/cisco8000/l2vpn/l2vpn-config-cisco8000/multiple-spanning-tree-protocol-w/per-vlan-rapid-spanning-tree.html) · [Bloque IV, tema 10, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#82-rstp-y-mstp).

## Pregunta 90 · B

SOHO significa Small Office/Home Office. Identifica el entorno de una oficina pequeña o doméstica al que se orienta el equipo de red. [NIST, glosario de ciberseguridad](https://csrc.nist.gov/glossary/term/small_office_home_office) · [Bloque IV, tema 10, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#1-redes-de-área-local).

## Pregunta 91 · C

IBSS (Independent Basic Service Set) identifica la modalidad ad hoc clásica de IEEE 802.11. Las estaciones se comunican directamente sin un punto de acceso de infraestructura. [IEEE, grupo 802.11](https://www.ieee802.org/11/) · [Bloque IV, tema 10, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#91-arquitectura-ieee-80211).

## Pregunta 92 · A

Si la MAC de destino unicast es desconocida, el switch inunda la trama por los puertos elegibles de la misma VLAN, excluido el de entrada. La inundación se limita a ese dominio de capa 2. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#62-aprendizaje-y-reenvío) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 93 · A

En las hipótesis clásicas de Slotted ALOHA, el rendimiento máximo es 1/e. Equivale aproximadamente a 0,368 transmisiones exitosas por ranura, es decir, un 36,8 % de ranuras útiles. [Bloque IV, tema 10, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#41-clasificación).

## Pregunta 94 · B

Los 14 octetos de cabecera MAC y los cuatro de FCS dejan 46 octetos mínimos para datos y relleno. Con 37 octetos de datos faltan nueve. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#52-trama-ethernet).

## Pregunta 95 · B

La autonegociación permite que las interfaces Ethernet anuncien sus capacidades y elijan un modo común. Entre los parámetros que pueden acordar están la velocidad y el dúplex. [IEEE 802.3, estándar Ethernet](https://standards.ieee.org/ieee/802.3/10422/) · [Bloque IV, tema 10, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#32-cableado-estructurado).

## Pregunta 96 · A

La capa de distribución agrega los switches de acceso y aplica políticas de red entre segmentos. El núcleo proporciona el transporte de alta capacidad entre los bloques conectados. [Bloque IV, tema 10, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#13-arquitectura-jerárquica).

## Pregunta 97 · C

LLC tipo 2 ofrece un servicio orientado a conexión. Mantiene el estado del enlace lógico para apoyar el control de flujo y el tratamiento de errores. [ISO/IEC 8802-2, Logical Link Control](https://www.iso.org/standard/30174.html) · [Bloque IV, tema 10, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#22-subcapas-llc-y-mac).

## Pregunta 98 · B

El VID de IEEE 802.1Q ocupa 12 bits. De los 4 096 valores representables, 0 se reserva para prioridad y 4 095 queda reservado, con 1–4 094 como identificadores ordinarios. [IEEE 802.1Q, redes de puentes](https://1.ieee802.org/bridges/) · [Bloque IV, tema 10, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#71-vlan-ieee-8021q).

## Pregunta 99 · C

Un ESS (Extended Service Set) agrupa BSS de infraestructura conectados mediante un sistema de distribución. Los puntos de acceso pueden compartir un SSID y presentar la red como un mismo conjunto de servicio. [IEEE, grupo 802.11](https://www.ieee802.org/11/) · [Bloque IV, tema 10, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#91-arquitectura-ieee-80211).

## Pregunta 100 · D

FDDI clásico ofrece una velocidad nominal de 100 Mbit/s. Utiliza paso de testigo y un doble anillo, cuyo segundo recorrido facilita la recuperación ante fallos. [Bloque IV, tema 10, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#44-paso-de-testigo-y-tecnologías-históricas).

## Pregunta 101 · B

CSMA/CD es acceso múltiple con escucha de portadora y detección de colisiones, usado en Ethernet compartida semidúplex. [Bloque IV, tema 10, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#4-métodos-de-acceso-al-medio) · [INAP · 2023-09-17 · pregunta 79](../../examenes/tai-l-2023.json).

## Pregunta 102 · C

SOHO identifica entornos de pequeña oficina u oficina en casa. [Bloque IV, tema 10, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#1-redes-de-área-local) · [INAP · 2023-09-17 · reserva 1](../../examenes/tai-l-2023.json).

## Pregunta 103 · A

En una estrella todos los nodos se conectan individualmente a un equipo central. [Bloque IV, tema 10, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#1-redes-de-área-local) · [INAP · 2024-12-14 · pregunta 59](../../examenes/tai-l-2024-a.json).

## Pregunta 104 · D

IEEE 802.3bt es posterior a 802.3at; por eso afirmar que 802.3at es el último PoE activo es erróneo. [Bloque IV, tema 10, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#2-normalización-ieee-802) · [INAP · 2024-12-14 · pregunta 65](../../examenes/tai-l-2024-a.json).

## Pregunta 105 · A

RSTP se desarrolló como IEEE 802.1w y quedó integrado en estándares de puentes posteriores. [Bloque IV, tema 10, § 8](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#8-prevención-de-bucles-y-redundancia) · [INAP · 2024-12-14 · reserva 3](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · B

La terminación adapta la impedancia en los extremos del bus y evita reflexiones eléctricas. [Bloque IV, tema 10, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#1-redes-de-área-local) · [INAP · 2026-05-23 · pregunta 79](../../examenes/tai-l-2026-a.json).

## Pregunta 107 · C

PCP es un campo de tres bits del etiquetado 802.1Q y permite ocho valores de prioridad. [Bloque IV, tema 10, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#7-vlan-y-agregación-de-enlaces) · [INAP · 2026-05-23 · pregunta 80](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · B

IEEE 802.3 define Ethernet, incluidos sus mecanismos de acceso al medio y variantes físicas. [Bloque IV, tema 10, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-10.md#2-normalización-ieee-802) · [INAP · 2026-07-24 · pregunta 78](../../examenes/tai-l-2026-extraordinario.json).
