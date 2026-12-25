# Tema 10. Redes locales. Tipología. Técnicas de transmisión. Métodos de acceso. Dispositivos de interconexión.

**Bloque IV. Sistemas y comunicaciones**

## 1. Redes de área local

<mark>SOHO (Small Office/Home Office): oficina pequeña o doméstica, con Ethernet/Wi-Fi, router, cortafuegos y DHCP; no es una topología.</mark>

### 1.1. Concepto y características

<mark>Una <u>red de área local</u> (LAN, Local Area Network) interconecta dispositivos en un ámbito limitado. WLAN (Wireless LAN): red local inalámbrica.</mark>

| Elemento | Función |
| --- | --- |
| NIC (Network Interface Card) | Interfaz de conexión del equipo. |
| Medio | Transporte de señales por cobre, fibra o radio. |
| Switch | Interconexión de segmentos Ethernet. |
| Punto de acceso | Conexión de estaciones inalámbricas a una infraestructura de red. |
| Router | Comunicación entre redes IP. |

| Clasificación por ámbito | Alcance orientativo |
| --- | --- |
| PAN (Personal Area Network) | Entorno personal. |
| LAN | Edificio o recinto local. |
| MAN (Metropolitan Area Network) | Área metropolitana. |
| WAN (Wide Area Network) | Ámbitos geográficos extensos. |

Sin límites universales de distancia o velocidad. Enlace punto a punto: dos extremos; medio compartido: varias estaciones. Ethernet conmutada conserva difusión dentro de cada VLAN.

### 1.2. Topologías físicas y lógicas

<mark>Topología física: disposición de enlaces. Lógica: circulación de información. Pueden diferir.</mark>

| Topología | Características |
| --- | --- |
| <mark>Punto a punto</mark> | <mark>Enlace directo dedicado entre dos nodos.</mark> |
| <mark>Bus</mark> | <mark>Medio compartido; fallo troncal afecta al segmento. Terminador de impedancia en ambos extremos del coaxial evita reflexiones.</mark> |
| <mark>Estrella</mark> | <mark>Enlaces individuales hacia un dispositivo central.</mark> |
| <mark>Árbol</mark> | <mark>Estrellas o ramas conectadas jerárquicamente (estrella extendida).</mark> |
| <mark>Anillo</mark> | <mark>Cada nodo conecta con otros dos formando un circuito cerrado.</mark> |
| <mark>Doble anillo</mark> | <mark>Dos anillos concéntricos que aportan redundancia frente a fallos (como en FDDI).</mark> |
| <mark>Malla</mark> | <mark>Caminos redundantes; malla completa conecta cada par de nodos (`n(n - 1)/2` enlaces) y malla parcial solo algunos pares.</mark> |
| <mark>Híbrida</mark> | <mark>Combinación de distintas topologías (por ejemplo, estrella y bus).</mark> |

Una red Ethernet con hub puede presentar una estrella física, pero todos sus equipos comparten el medio lógico y el dominio de colisión. Un switch establece enlaces independientes por puerto; en funcionamiento full-duplex no hay colisiones en esos enlaces. Los indicadores LED suelen informar del estado del enlace, actividad o velocidad, según el fabricante.

![Ocho topologías físicas esquemáticas: punto a punto, bus, estrella, árbol, anillo, doble anillo, malla completa e híbrida.](../../recursos/imagenes/topologias-fisicas-red.svg)

POL (Passive Optical LAN o POLAN) aplica una red óptica pasiva (PON) a la red local de un edificio. Una OLT (Optical Line Terminal) central transmite por fibra hasta un divisor óptico pasivo, que distribuye la señal hacia las unidades o terminales ópticos ONU/ONT. El divisor no necesita alimentación eléctrica; los equipos de los extremos sí.

### 1.3. Arquitectura jerárquica

<mark>Acceso: terminales. Distribución: agrega acceso y aplica políticas. Núcleo: transporte de alta capacidad. Leaf-spine: cada leaf conecta con cada spine.</mark>

## 2. Normalización IEEE 802

### 2.1. Familia de estándares

| Estándar | Ámbito |
| --- | --- |
| <mark>IEEE 802.1</mark> | <mark>Arquitectura, puentes, VLAN, control de acceso y gestión.</mark> |
| <mark>IEEE 802.2</mark> | <mark>LLC, estándar histórico retirado.</mark> |
| <mark>IEEE 802.3</mark> | <mark>Ethernet.</mark> |
| <mark>IEEE 802.4</mark> | <mark>Token Bus, histórico.</mark> |
| <mark>IEEE 802.5</mark> | <mark>Token Ring, histórico.</mark> |
| <mark>IEEE 802.6</mark> | <mark>DQDB (Distributed Queue Dual Bus), redes metropolitanas históricas.</mark> |
| <mark>IEEE 802.8</mark> | <mark>Grupo asesor histórico sobre fibra óptica; no es el estándar FDDI.</mark> |
| <mark>IEEE 802.11</mark> | <mark>Redes locales inalámbricas.</mark> |
| <mark>IEEE 802.15</mark> | <mark>WPAN; 802.15.1: Bluetooth histórico; IEEE 802.15.4: PHY/MAC de bajo consumo (Zigbee, Thread).</mark> |
| <mark>IEEE 802.16</mark> | <mark>Acceso inalámbrico de banda ancha, asociado a WiMAX.</mark> |

### 2.2. Subcapas LLC y MAC

<mark>IEEE 802: LLC (Logical Link Control), interfaz y servicios a protocolos superiores; MAC (Medium Access Control), direccionamiento, tramas y acceso al medio.</mark>

| Servicio LLC histórico | Características |
| --- | --- |
| <mark>Tipo 1</mark> | <mark>Sin conexión y sin confirmación.</mark> |
| <mark>Tipo 2</mark> | <mark>Orientado a conexión, con control de flujo y errores.</mark> |
| <mark>Tipo 3</mark> | <mark>Sin conexión y con confirmación.</mark> |

LLC: DSAP (Destination Service Access Point), SSAP (Source Service Access Point), Control. SNAP (Subnetwork Access Protocol): identificador de organización y de protocolo.

## 3. Técnicas de transmisión

### 3.1. Medios y modos

<mark>Medios LAN: par trenzado, fibra y radio.</mark>

| Técnica | Características |
| --- | --- |
| Banda base | Transmisión mediante señales codificadas en el medio sin trasladarlas necesariamente a una portadora de radiofrecuencia. |
| Banda ancha | Utilización de bandas de frecuencia y técnicas de modulación. |
| Simplex | Transmisión en un único sentido. |
| Half-duplex | Transmisión en ambos sentidos, no simultánea. |
| Full-duplex | Transmisión simultánea en ambos sentidos. |

### 3.2. Cableado estructurado

<mark>Cableado estructurado: enlaces horizontales y troncales, armarios, paneles de parcheo y tomas. Normas ISO/IEC 11801 y ANSI/TIA-568.</mark>

<mark>BASE-T convencional: canal 100 m, enlace permanente 90 m más latiguillos; depende de categoría y variante.</mark>

| Elemento | Función |
| --- | --- |
| <mark>Patch panel</mark> | <mark>Terminación y organización del cableado fijo.</mark> |
| <mark>Latiguillo</mark> | <mark>Conexión flexible entre tomas, paneles y equipos.</mark> |
| <mark>Conector 8P8C</mark> | <mark>Conector modular denominado habitualmente RJ45.</mark> |
| <mark>Transceptor SFP/SFP+/QSFP</mark> | <mark>Interfaz modular según velocidad y medio compatibles.</mark> |

Auto-MDI/MDIX: adapta cruce de pares. Autonegociación: acuerda velocidad y dúplex.

![Canal Ethernet de cableado estructurado con switch, latiguillos, panel de parcheo, enlace permanente, toma y equipo.](../../recursos/imagenes/cableado-estructurado-canal.svg)

### 3.3. Alimentación por Ethernet

<mark>PoE (Power over Ethernet): alimentación eléctrica por cable Ethernet</mark>. <mark>PSE (Power Sourcing Equipment): suministra; PD (Powered Device): recibe</mark>. <mark>PoE activo normalizado detecta y clasifica el PD; pasivo suministra tensión sin esa negociación</mark>.

| Norma de origen | Tipo | Potencia máxima PSE | Potencia disponible PD |
| --- | --- | ---: | ---: |
| <mark>IEEE 802.3af</mark> | <mark>1</mark> | <mark>15,4 W</mark> | <mark>12,95 W</mark> |
| <mark>IEEE 802.3at</mark> | <mark>2</mark> | <mark>30 W</mark> | <mark>25,5 W</mark> |
| <mark>IEEE 802.3bt</mark> | <mark>3</mark> | <mark>60 W</mark> | <mark>51 W</mark> |
| <mark>802.3bt</mark> | <mark>4</mark> | <mark>90 W</mark> | <mark>71,3 W</mark> |

Presupuesto PoE: potencia total disponible del switch y por puerto.

## 4. Métodos de acceso al medio

### 4.1. Clasificación

| Método | Principio |
| --- | --- |
| <mark>ALOHA puro</mark> | <mark>Transmisión sin escucha previa; retransmisión ante fallo.</mark> |
| <mark>Slotted ALOHA</mark> | <mark>Transmisión en intervalos sincronizados.</mark> |
| <mark>CSMA</mark> | <mark>Escucha del medio antes de transmitir.</mark> |
| <mark>CSMA/CD</mark> | <mark>Detección de colisiones en medio compartido.</mark> |
| <mark>CSMA/CA</mark> | <mark>Reducción de probabilidad de colisiones.</mark> |
| <mark>Paso de testigo (Token Passing)</mark> | <mark>Transmisión autorizada por posesión de un testigo.</mark> |
| <mark>Sondeo (polling)</mark> | <mark>Coordinación mediante consultas de una entidad controladora.</mark> |
| <mark>Reserva</mark> | <mark>Asignación anticipada de oportunidades de transmisión.</mark> |
| <mark>Canalización</mark> | <mark>División de recursos temporales, frecuenciales o de código.</mark> |

<mark>ALOHA puro: máximo teórico 1/(2e), aproximadamente 18,4 %; Slotted ALOHA: 1/e, aproximadamente 36,8 % bajo hipótesis clásicas.</mark>

Acceso aleatorio: ALOHA/CSMA; controlado: reserva, sondeo, testigo; canalización: FDMA, TDMA, CDMA, OFDMA.

| Canalización | Recurso compartido |
| --- | --- |
| <mark>FDMA (Frequency Division Multiple Access)</mark> | <mark>Bandas de frecuencia.</mark> |
| <mark>TDMA (Time Division Multiple Access)</mark> | <mark>Intervalos temporales.</mark> |
| <mark>CDMA (Code Division Multiple Access)</mark> | <mark>Códigos de separación de señales.</mark> |
| <mark>OFDMA (Orthogonal Frequency Division Multiple Access)</mark> | <mark>Grupos de subportadoras ortogonales y recursos temporales.</mark> |

### 4.2. CSMA/CD

<mark>CSMA/CD (Carrier Sense Multiple Access with Collision Detection): Ethernet half-duplex compartida; no se usa en full-duplex.</mark>

**Procedimiento de acceso al medio mediante CSMA/CD**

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
    A["Trama pendiente"] --> B{"¿Medio libre?"}
    B -->|No| B
    B -->|Sí| C["Transmitir y escuchar"]
    C --> D{"¿Colisión?"}
    D -->|No| E["Transmisión completada"]
    D -->|Sí| F["Señal de interferencia y espera aleatoria"]
    F --> G{"¿Límite de intentos alcanzado?"}
    G -->|No| B
    G -->|Sí| H["Notificar fallo"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,F,G categoria;
    class E,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Retroceso exponencial binario truncado tras colisión. Slot time a 10/100 Mbit/s: 512 tiempos de bit. Abandono tras 16 intentos fallidos. Gigabit half-duplex histórico: extensión de portadora.

### 4.3. CSMA/CA

<mark>CSMA/CA (Carrier Sense Multiple Access with Collision Avoidance): IEEE 802.11; escucha, intervalos entre tramas, espera aleatoria y ACK cuando procede.</mark>

<mark>RTS/CTS (Request to Send/Clear to Send): reducen problema del terminal oculto</mark> (estaciones que no se oyen entre sí). <mark>NAV (Network Allocation Vector): reserva virtual del medio</mark>.

DCF (Distributed Coordination Function): acceso distribuido clásico mediante contienda. PCF (Point Coordination Function): mecanismo histórico opcional, con un coordinador en el punto de acceso que sondea a las estaciones durante un periodo sin contienda. EDCA diferencia categorías de tráfico. OFDMA asigna recursos a varias estaciones.

### 4.4. Paso de testigo y tecnologías históricas

<mark>Token Ring (IEEE 802.5): testigo, anillo lógico, estrella física con MAU (Multistation Access Unit)</mark>; 4/16 Mbit/s habituales. <mark>Token Bus (IEEE 802.4): anillo lógico sobre bus físico</mark>.

FDDI (Fiber Distributed Data Interface): ANSI X3T9.5 e ISO 9314, doble anillo de fibra, Token Passing, 100 Mbit/s; recuperación ante fallos. Tecnologías históricas desplazadas por Ethernet.

## 5. Ethernet

### 5.1. Variantes y velocidades

| Variante | Velocidad | Medio habitual | Alcance típico máximo |
| --- | ---: | --- | --- |
| <mark>10BASE5</mark> | <mark>10 Mbit/s</mark> | <mark>Coaxial grueso</mark> | <mark>500 m por segmento</mark> |
| <mark>10BASE2</mark> | <mark>10 Mbit/s</mark> | <mark>Coaxial fino</mark> | <mark>185 m por segmento</mark> |
| <mark>10BASE-T</mark> | <mark>10 Mbit/s</mark> | <mark>Par trenzado</mark> | <mark>100 m</mark> |
| <mark>100BASE-TX</mark> | <mark>100 Mbit/s</mark> | <mark>Par trenzado</mark> | <mark>100 m</mark> |
| <mark>100BASE-FX</mark> | <mark>100 Mbit/s</mark> | <mark>Fibra multimodo</mark> | <mark>Hasta 2 km en full-duplex</mark> |
| <mark>1000BASE-T</mark> | <mark>1 Gbit/s</mark> | <mark>Par trenzado</mark> | <mark>100 m</mark> |
| <mark>2.5GBASE-T</mark> | <mark>2,5 Gbit/s</mark> | <mark>Par trenzado</mark> | <mark>100 m</mark> |
| <mark>5GBASE-T</mark> | <mark>5 Gbit/s</mark> | <mark>Par trenzado</mark> | <mark>100 m en cableado adecuado</mark> |
| <mark>10GBASE-T</mark> | <mark>10 Gbit/s</mark> | <mark>Cat 6A</mark> | <mark>100 m</mark> |
| <mark>25GBASE-T / 40GBASE-T</mark> | <mark>25 / 40 Gbit/s</mark> | <mark>Cat 8</mark> | <mark>30 m</mark> |
| <mark>1000BASE-SX</mark> | <mark>1 Gbit/s</mark> | <mark>Fibra multimodo</mark> | <mark>Según fibra, hasta 550 m</mark> |
| <mark>1000BASE-LX</mark> | <mark>1 Gbit/s</mark> | <mark>Fibra monomodo</mark> | <mark>5 km</mark> |
| <mark>10GBASE-SR</mark> | <mark>10 Gbit/s</mark> | <mark>Fibra multimodo</mark> | <mark>300 m OM3; 400 m OM4</mark> |
| <mark>10GBASE-LR</mark> | <mark>10 Gbit/s</mark> | <mark>Fibra monomodo</mark> | <mark>10 km</mark> |

<mark>Ethernet: también 25, 40, 50, 100, 200, 400 y 800 Gbit/s. Alcance según medio y estándar.</mark>

10BASE-T: 10 Mbit/s, banda base, par trenzado. SR/LR: alcance corto/largo. Manchester: Ethernet clásica de 10 Mbit/s.

| Enmienda IEEE histórica | Tecnología |
| --- | --- |
| 802.3u | Fast Ethernet (100 Mbit/s). |
| 802.3z | Gigabit Ethernet 1000BASE-X. |
| 802.3ab | 1000BASE-T. |
| 802.3ae | Ethernet de 10 Gbit/s. |
| 802.3ba | Ethernet de 40 y 100 Gbit/s. |
| 802.3bs | Ethernet de 200 y 400 Gbit/s. |
| 802.3df-2024 | Ethernet de 400 y 800 Gbit/s. |

Enmiendas integradas en revisiones de IEEE 802.3.

### 5.2. Trama Ethernet

| Campo | Longitud |
| --- | ---: |
| <mark>Preámbulo</mark> | <mark>7 octetos</mark> |
| <mark>SFD (Start Frame Delimiter)</mark> | <mark>1 octeto</mark> |
| <mark>MAC destino</mark> | <mark>6 octetos</mark> |
| <mark>MAC origen</mark> | <mark>6 octetos</mark> |
| <mark>Longitud / EtherType</mark> | <mark>2 octetos</mark> |
| <mark>Datos y relleno</mark> | <mark>46–1500 octetos en trama básica sin etiqueta</mark> |
| <mark>FCS (Frame Check Sequence)</mark> | <mark>4 octetos</mark> |

<mark>Trama básica (MAC destino a FCS): 64 octetos mínimo, 1518 octetos máximo</mark>; <mark>no incluye preámbulo, SFD ni intervalo</mark>. <mark>VLAN añade 4 octetos (1522 máximo habitual)</mark>. <mark>Jumbo frames: MTU 9000 habitual según implementación</mark>. <mark>Runt: inferior al mínimo</mark>.

Length/Type: hasta 1500, longitud; desde 1536 (0x0600), EtherType. FCS: CRC-32, no autenticación. Intervalo mínimo entre tramas: 96 tiempos de bit.

Ethernet II (DIX): EtherType; IEEE 802.3 con longitud: LLC/SNAP. IPv4 0x0800, ARP 0x0806, IPv6 0x86DD.

![Campos y tamaños de una trama Ethernet básica sin VLAN, distinguiendo preámbulo y SFD de la trama MAC.](../../recursos/imagenes/ethernet-trama-campos.svg)

### 5.3. Direccionamiento MAC

<mark>MAC: 48 bits. I/G: individual/grupo; U/L: universal/local. Broadcast: FF:FF:FF:FF:FF:FF.</mark>

I/G es el bit menos significativo del primer octeto y U/L es el siguiente. <mark>La MAC de un grupo multicast IPv4 se forma con `01:00:5E`, un bit a cero y los 23 bits inferiores de la dirección del grupo.</mark> El rango resultante va de `01:00:5E:00:00:00` a `01:00:5E:7F:FF:FF`. En IPv6 se antepone `33:33` a los 32 bits inferiores de la dirección del grupo.

IEEE asigna bloques de identificadores universales; no toda MAC contiene un OUI de fabricante de 24 bits.

## 6. Conmutación e interconexión

### 6.1. Dispositivos

| Dispositivo | Capa habitual | Función |
| --- | --- | --- |
| <mark>Repetidor</mark> | <mark>Física</mark> | <mark>Regenera señales.</mark> |
| <mark>Hub</mark> | <mark>Física</mark> | <mark>Repite señales hacia otros puertos; medio compartido.</mark> |
| <mark>Bridge</mark> | <mark>Enlace</mark> | <mark>Filtra y reenvía tramas entre segmentos.</mark> |
| <mark>Switch</mark> | <mark>Enlace</mark> | <mark>Puente multipuerto con aprendizaje MAC.</mark> |
| <mark>Router</mark> | <mark>Red</mark> | <mark>Encaminamiento entre redes.</mark> |
| <mark>Brouter (bridge-router)</mark> | <mark>Enlace y red</mark> | <mark>Dispositivo histórico que enruta protocolos compatibles y actúa como puente para otros.</mark> |
| <mark>Switch multicapa</mark> | <mark>Enlace y red</mark> | <mark>Conmutación Ethernet y encaminamiento IP.</mark> |
| <mark>Gateway</mark> | <mark>Variable</mark> | <mark>Intermediación o traducción según contexto; una puerta de enlace IP es un router.</mark> |
| <mark>Cortafuegos</mark> | <mark>Variable</mark> | <mark>Aplica políticas de comunicación entre zonas.</mark> |
| <mark>Proxy</mark> | <mark>Aplicación habitualmente</mark> | <mark>Intermedia conexiones de clientes o servidores.</mark> |
| <mark>Punto de acceso</mark> | <mark>Enlace</mark> | <mark>Interconexión de estaciones WLAN con sistema de distribución.</mark> |

<mark>Dominio de colisión: medio compartido; hub/repetidor lo extiende, switch/bridge separa segmentos. Full-duplex sin colisiones ordinarias. Dominio de difusión: una VLAN; router delimita dominios.</mark>

Ejemplo: cuatro equipos en cuatro puertos, dos VLAN → cuatro segmentos separados y dos dominios de difusión. Comunicación entre VLAN: encaminamiento.

### 6.2. Aprendizaje y reenvío

La <mark>FDB (Filtering Database en IEEE 802.1Q, Forwarding Database en Linux)</mark> <mark>asocia direcciones MAC a puertos</mark> en un contexto de filtrado. El conmutador <mark>aprende a partir de la MAC de origen</mark> y <mark>decide el reenvío según la MAC de destino</mark>.

<mark>Destino conocido: puerto correspondiente</mark>; <mark>si coincide con entrada, filtra</mark>. <mark>Unicast desconocido/broadcast: flooding</mark> por los puertos elegibles <mark>excepto el de entrada, dentro de VLAN</mark>. <mark>IGMP snooping (IPv4) y MLD snooping (IPv6) limitan multicast</mark>. Entradas dinámicas caducan.

### 6.3. Técnicas de conmutación

| Técnica | Funcionamiento |
| --- | --- |
| <mark>Store-and-forward</mark> | <mark>Recibe la trama completa y puede verificar FCS antes de reenviar.</mark> |
| <mark>Cut-through</mark> | <mark>Inicia reenvío antes de recibir la trama completa.</mark> |
| <mark>Fragment-free</mark> | <mark>Variante histórica que espera los primeros 64 octetos antes de reenviar.</mark> |

<mark>Capacidad de conmutación (bit/s) y tasa de reenvío (paquetes/s) son magnitudes distintas.</mark>

## 7. VLAN y agregación de enlaces

### 7.1. VLAN IEEE 802.1Q

<mark>Una <u>VLAN</u> (Virtual Local Area Network) separa dominios de difusión lógicos sobre infraestructura compartida. Dos equipos conectados al mismo conmutador pueden estar en VLAN distintas.</mark> Una difusión de uno no llega a la VLAN del otro; para intercambiar tráfico IP entre ellas hace falta encaminamiento de capa 3.

<mark>Access: normalmente una VLAN sin etiqueta. Trunk: varias VLAN etiquetadas; puede transportar VLAN nativa sin etiqueta según configuración. Nativa no equivale a administración.</mark>

| Campo de etiqueta | Bits | Función |
| --- | ---: | --- |
| <mark>TPID</mark> | <mark>16</mark> | <mark>Identifica el protocolo de etiqueta; normalmente 0x8100.</mark> |
| <mark>PCP</mark> | <mark>3</mark> | <mark>Prioridad de tráfico, valores 0–7.</mark> |
| <mark>DEI</mark> | <mark>1</mark> | <mark>Indicador de elegibilidad de descarte.</mark> |
| <mark>VID</mark> | <mark>12</mark> | <mark>Identificador de VLAN cuando vale de 1 a 4094.</mark> |

La etiqueta IEEE 802.1Q ocupa 4 octetos. Con VID 0, la etiqueta indica la prioridad sin identificar una VLAN. El VID 4095 está reservado por IEEE. Algunos equipos Cisco reservan además los valores 1002 a 1005 para VLAN históricas de FDDI y Token Ring. QinQ apila etiquetas y emplea habitualmente 0x88A8 como TPID exterior.

Una <mark>VLAN puede asignarse de forma estática o dinámica</mark>. Un terminal compatible puede etiquetar tramas. El <mark>PVID (Port VLAN Identifier) es la VLAN que el puerto asigna al admitir tramas sin etiqueta o con etiqueta de prioridad y VID 0</mark>.

| Protocolo | Función |
| --- | --- |
| <mark>VTP (VLAN Trunking Protocol)</mark> | <mark>Protocolo propietario Cisco para distribuir información de VLAN dentro de un dominio.</mark> |
| <mark>GVRP (GARP VLAN Registration Protocol)</mark> | <mark>Registro dinámico histórico de VLAN.</mark> |
| <mark>MVRP (Multiple VLAN Registration Protocol)</mark> | <mark>Registro dinámico de VLAN basado en MRP, sucesor de GVRP.</mark> |

VTP no sustituye 802.1Q ni asigna puertos. Modos servidor, cliente y transparente según versión. VLAN 1 predeterminada en muchos Cisco, no universal.

| Comando Cisco IOS | Función |
| --- | --- |
| <mark>`vlan 10` / `name USUARIOS`</mark> | <mark>Crea/selecciona VLAN y asigna nombre.</mark> |
| <mark>`interface GigabitEthernet0/1`</mark> | <mark>Selecciona interfaz.</mark> |
| <mark>`switchport mode access`</mark> | <mark>Configura puerto de acceso.</mark> |
| <mark>`switchport access vlan 10`</mark> | <mark>Asigna VLAN de acceso.</mark> |
| <mark>`switchport mode trunk`</mark> | <mark>Configura troncal.</mark> |
| <mark>`switchport trunk allowed vlan 10,20`</mark> | <mark>Limita VLAN permitidas.</mark> |
| <mark>`show vlan brief`</mark> | <mark>Consulta VLAN y puertos.</mark> |
| <mark>`show interfaces trunk`</mark> | <mark>Consulta troncales.</mark> |
| <mark>`show interfaces GigabitEthernet0/2 switchport`</mark> | <mark>Consulta modo y VLAN del puerto.</mark> |
| <mark>`show vtp status`</mark> | <mark>Consulta estado VTP.</mark> |
| <mark>`show mac address-table`</mark> | <mark>Consulta tabla MAC.</mark> |
| <mark>`show spanning-tree`</mark> | <mark>Consulta STP.</mark> |
| <mark>`show etherchannel summary`</mark> | <mark>Consulta agregación.</mark> |

Sintaxis según plataforma. VLAN nativa coherente en ambos extremos.

![Dos switches enlazados por troncal que transporta VLAN 10 y 20; cuatro hosts conectados por puertos de acceso.](../../recursos/imagenes/vlan-acceso-troncal.svg)

### 7.2. Encaminamiento entre VLAN

<mark>Inter-VLAN: router o switch capa 3. Router-on-a-stick: subinterfaces en troncal. SVI (Switched Virtual Interface): interfaz lógica de capa 3 de una VLAN.</mark>

VLAN no sustituye ACL ni firewall.

### 7.3. Agregación de enlaces

<mark>IEEE 802.1AX (histórico 802.3ad): agregación de enlaces. LACP (Link Aggregation Control Protocol) negocia un grupo lógico LAG.</mark>

Distribución por hash; un flujo normalmente usa un enlace, varios flujos aprovechan agregado. EtherChannel: Cisco; PAgP: protocolo propietario.

## 8. Prevención de bucles y redundancia

### 8.1. Spanning Tree Protocol

<mark>STP (Spanning Tree Protocol): topología lógica sin bucles de capa 2. Bucles: tormentas broadcast, duplicados e inestabilidad MAC.</mark>

**Enlaces redundantes con un puerto en estado de descarte**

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
    A["Puente raíz"] --- B["Switch B"]
    A --- C["Switch C"]
    B -.-|Puerto de C bloqueado| C
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>BPDU (Bridge Protocol Data Unit): información entre puentes</mark>. <mark>STP clásico: configuración y TCN (Topology Change Notification)</mark>; RSTP: indicadores de cambio. <mark>Raíz: menor Bridge ID (prioridad y MAC, con extensión de sistema)</mark>. Coste e identificadores seleccionan puertos.

| Rol clásico | Función |
| --- | --- |
| <mark>Root port</mark> | <mark>Mejor camino hacia raíz en un puente no raíz.</mark> |
| <mark>Designated port</mark> | <mark>Puerto elegido para reenviar en un segmento.</mark> |
| <mark>Puerto no designado</mark> | <mark>Permanece bloqueado para evitar bucles.</mark> |

<mark>STP clásico: blocking, listening, learning, forwarding, disabled</mark>. Temporizadores: <mark>Hello Time 2 s, Max Age 20 s, Forward Delay 15 s</mark>.

### 8.2. RSTP y MSTP

| Protocolo | Características |
| --- | --- |
| <mark>STP</mark> | <mark>IEEE 802.1D histórico; convergencia clásica.</mark> |
| <mark>RSTP</mark> | <mark>IEEE 802.1w histórico; transición rápida mediante roles y acuerdos.</mark> |
| <mark>MSTP</mark> | <mark>IEEE 802.1s histórico; agrupa VLAN en instancias de árbol.</mark> |
| <mark>PVST+ / Rapid PVST+</mark> | <mark>Variantes de Cisco con instancia por VLAN.</mark> |

<mark>IEEE 802.1Q integra STP/RSTP/MSTP. RSTP: discarding, learning y forwarding; roles root, designated, alternate y backup. Edge: normalmente terminal, transición rápida a forwarding.</mark>

BPDU Guard: protege puertos edge ante BPDU. Root Guard: impide que un puerto permita una raíz no prevista. Loop Guard: evita transición indebida a forwarding por pérdida de BPDU.

### 8.3. Shortest Path Bridging

<mark>SPB (Shortest Path Bridging, IEEE 802.1aq): IS-IS para caminos de menor coste entre puentes; alternativa a STP, no variante.</mark>

## 9. Redes locales inalámbricas

### 9.1. Arquitectura IEEE 802.11

| Concepto | Función |
| --- | --- |
| <mark>STA</mark> | <mark>Estación inalámbrica.</mark> |
| <mark>AP</mark> | <mark>Punto de acceso.</mark> |
| <mark>BSS</mark> | <mark>Conjunto básico de servicio.</mark> |
| <mark>BSSID</mark> | <mark>Identificador de un BSS, normalmente dirección MAC.</mark> |
| <mark>SSID</mark> | <mark>Nombre lógico de la red inalámbrica.</mark> |
| <mark>ESS</mark> | <mark>Conjunto extendido de servicio formado por BSS interconectados.</mark> |
| <mark>DS</mark> | <mark>Sistema de distribución.</mark> |
| <mark>IBSS</mark> | <mark>Red ad hoc clásica sin AP.</mark> |

**Arquitectura de una red inalámbrica con sistema de distribución**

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
    A["Sistema de distribución"]
    A --- B["AP 1"]
    A --- C["AP 2"]
    B --- D["Estación 1"]
    B --- E["Estación 2"]
    C --- F["Estación 3"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>Roaming: cambio de BSS</mark>. <mark>802.11k: vecinos y mediciones; 802.11v: gestión de transición; 802.11r: Fast BSS Transition</mark>. <mark>eduroam: itinerancia académica federada con credenciales de origen (802.1X/EAP/RADIUS)</mark>. 802.11p: comunicaciones vehiculares históricas.

### 9.2. Planificación y administración

<mark>Wi-Fi: 2,4/5/6 GHz según regulación. Canales 1, 6 y 11 de 20 MHz: planificación habitual en 2,4 GHz, no universal.</mark>

Planificación: interferencia, capacidad, densidad, potencia y ubicación de AP. Controlador WLAN: configuración central. CAPWAP (RFC 5415): control y aprovisionamiento de AP.

## 10. Diagnóstico de redes locales

### 10.1. Comprobaciones por nivel

| Síntoma | Comprobación |
| --- | --- |
| <mark>Sin enlace</mark> | <mark>Cableado, transceptor, alimentación, estado de interfaz.</mark> |
| <mark>Errores FCS</mark> | <mark>Medio físico, interferencia y configuración de enlace.</mark> |
| <mark>Velocidad inesperada</mark> | <mark>Autonegociación y capacidades de extremos.</mark> |
| <mark>Sin acceso dentro de VLAN</mark> | <mark>Tabla MAC, VLAN, estado STP y filtrado.</mark> |
| <mark>Sin acceso entre VLAN</mark> | <mark>SVI, rutas, puerta de enlace y ACL.</mark> |
| <mark>Inestabilidad de MAC</mark> | <mark>Bucles, enlaces redundantes o cambios de ubicación.</mark> |
| <mark>WLAN lenta</mark> | <mark>Ocupación de canal, interferencia, señal y capacidad.</mark> |

<mark>DHCPv4: UDP 67 servidor/68 cliente; asignación manual, automática permanente o dinámica. DORA: Discover, Offer, Request, ACK.</mark>

### 10.2. Herramientas

| Comando | Función |
| --- | --- |
| `ip -br link` | Estado resumido de interfaces Linux. |
| `ethtool eth0` | Velocidad, dúplex y enlace. |
| `ethtool -S eth0` | Estadísticas del adaptador. |
| `bridge link` | Puertos del puente. |
| `bridge fdb show` | Tabla de reenvío MAC. |
| `bridge vlan show` | VLAN de puertos del puente. |
| `Get-NetAdapter` | Adaptadores Windows. |
| `Get-NetAdapterStatistics` | Estadísticas de adaptadores. |
| `Get-NetIPConfiguration` | Configuración IP. |

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [IEEE 802 LAN/MAN Standards Committee](https://www.ieee802.org/).
- [IEEE 802.1, incluidos los estándares de Shortest Path Bridging](https://1.ieee802.org/).
- [IEEE 802.3 Ethernet](https://www.ieee802.org/3/).
- [IEEE 802.11 Wireless LAN](https://www.ieee802.org/11/).
- [IEEE 802.1Q: Bridges and Bridged Networks](https://1.ieee802.org/bridges/).
- [RFC 4363: PVID y clasificación de tramas de entrada](https://www.rfc-editor.org/rfc/rfc4363.html).
- [Cisco: configuración y rangos de VLAN en Catalyst 1000](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst1000/software/releases/15_2_7_e/configuration_guides/vlan/b_1527e_vlan_c1000_cg/configuring_vlan.pdf).
- [IEEE Registration Authority](https://standards.ieee.org/products-programs/regauth/).
- [Ethernet Alliance](https://ethernetalliance.org/).
- [Wi-Fi Alliance](https://www.wi-fi.org/).
- [RFC 2131: DHCP](https://www.rfc-editor.org/rfc/rfc2131).
- [RFC 1112: multicast IPv4](https://www.rfc-editor.org/rfc/rfc1112).
- [RFC 2464: IPv6 sobre Ethernet](https://www.rfc-editor.org/rfc/rfc2464).
- [RFC 5415: CAPWAP](https://www.rfc-editor.org/rfc/rfc5415).
- [RFC 4541: IGMP y MLD snooping](https://www.rfc-editor.org/rfc/rfc4541).
- [Linux kernel: Ethernet bridging](https://docs.kernel.org/networking/bridge.html).
- [iproute2: manual de bridge(8)](https://man7.org/linux/man-pages/man8/bridge.8.html).
- [Microsoft Learn: Get-NetAdapter](https://learn.microsoft.com/powershell/module/netadapter/get-netadapter).
- [Nokia: redes locales ópticas pasivas](https://www.nokia.com/networks/solutions/optical-lan-pol-for-industrial-sites/).
- [UIT-T: redes de acceso de banda ancha e interiores](https://www.itu.int/epublications/es/publication/itu-t-gstp-bain-2025-03-broadband-access-and-in-premises-networks).
- [Ubiquiti: alimentación PoE normalizada y pasiva](https://help.ui.com/hc/en-us/articles/115000263008-PoE-Availability-and-Modes).
- [NIST: glosario de ciberseguridad, SOHO](https://csrc.nist.gov/glossary/term/small_office_home_office).
- [eduroam — Servicio de movilidad académica](https://www.eduroam.es/inicio).
- [IEEE 802: acceso DCF y PCF](https://www.ieee802.org/minutes/nov2001/MinutesFri11162001.pdf#page=56).
