# Tema 6. Comunicaciones. Medios de transmisión. Modos de comunicación. Equipos terminales y equipos de interconexión y conmutación. Redes de comunicaciones. Redes de conmutación y redes de difusión. Comunicaciones móviles e inalámbricas.

**Bloque IV. Sistemas y comunicaciones**

## 1. Fundamentos de las comunicaciones

### 1.1. Sistema de comunicación

<mark>La <u>comunicación de datos</u> transfiere información entre entidades mediante señales y protocolos.</mark>

Emisor → transmisor → canal → receptor → destinatario. El transmisor adapta la señal; el receptor recupera información. Protocolo: reglas de intercambio.

### 1.2. Señales y magnitudes

| Concepto | Significado |
| --- | --- |
| <mark>Señal analógica</mark> | <mark>Magnitud que varía de forma continua.</mark> |
| <mark>Señal digital</mark> | <mark>Representación mediante estados discretos.</mark> |
| <mark>Amplitud</mark> | <mark>Magnitud de la señal.</mark> |
| <mark>Frecuencia</mark> | <mark>Número de ciclos por segundo, en hercios (Hz).</mark> |
| <mark>Periodo</mark> | <mark>Tiempo de un ciclo: T = 1/f.</mark> |
| <mark>Fase</mark> | <mark>Posición relativa dentro del ciclo.</mark> |
| <mark>Longitud de onda</mark> | <mark>Distancia recorrida durante un periodo: λ = v/f.</mark> |
| <mark>Ancho de banda</mark> | <mark>Intervalo de frecuencias disponible, en Hz; en redes también se usa informalmente para capacidad en bit/s.</mark> |

La <mark>tasa binaria cuenta bits por segundo</mark>; la <mark>tasa de símbolos cuenta símbolos por segundo y se mide en baudios (Bd)</mark>. Si hay <mark>cuatro estados posibles, cada símbolo puede representar dos bits</mark>: 1 000 Bd equivalen entonces a 2 000 bit/s brutos. En general, si hay M estados y M es potencia de dos, los bits por símbolo son log₂ M.

### 1.3. Capacidad y calidad del canal

La <mark>atenuación reduce la potencia de la señal</mark>; la <mark>distorsión modifica su forma</mark>; el <mark>ruido añade perturbaciones</mark>. La <mark>diafonía es interferencia entre canales</mark>. La <mark>relación señal/ruido (SNR) compara las potencias de señal y ruido</mark> y puede expresarse en decibelios (dB).

| Límite teórico | Cuándo se aplica | De qué depende |
| --- | --- | --- |
| <mark>Nyquist</mark> | <mark>Canal ideal sin ruido.</mark> | <mark>Ancho de banda y número de estados de señal.</mark> |
| <mark>Shannon-Hartley</mark> | <mark>Canal con ruido blanco gaussiano.</mark> | <mark>Ancho de banda y relación señal/ruido.</mark> |

La tasa física no equivale al rendimiento útil: también se transmiten cabeceras y datos de control. El retardo total reúne procesamiento, espera en cola, tiempo de transmisión y tiempo de propagación. La tasa de error de bit (BER) es la proporción de bits recibidos erróneamente.

## 2. Medios de transmisión

### 2.1. Clasificación

<mark>Guiados: par trenzado, coaxial y fibra. No guiados: propagación electromagnética por el espacio.</mark>

### 2.2. Par trenzado

<mark>Trenzado: reduce interferencias. NEXT: diafonía en extremo próximo; FEXT: extremo lejano; PSNEXT: suma de contribuciones de otros pares; alien crosstalk: diafonía de cables adyacentes.</mark>

| Categoría | Frecuencia especificada | Aplicación habitual |
| --- | --- | --- |
| <mark>Cat 5e</mark> | <mark>100 MHz</mark> | <mark>1000BASE-T hasta 100 m de canal.</mark> |
| <mark>Cat 6</mark> | <mark>250 MHz</mark> | <mark>1000BASE-T; 10GBASE-T a distancias reducidas según instalación.</mark> |
| <mark>Cat 6A</mark> | <mark>500 MHz</mark> | <mark>Clase EA; 10GBASE-T hasta 100 m.</mark> |
| <mark>Cat 7 / 7A (ISO/IEC)</mark> | <mark>600 / 1 000 MHz</mark> | <mark>Canales de clase F / FA, respectivamente.</mark> |
| <mark>Cat 8 / 8.1 / 8.2</mark> | <mark>2000 MHz</mark> | <mark>25/40GBASE-T hasta 30 m.</mark> |

8P8C: conector denominado habitualmente RJ45. Canal convencional de 100 m: enlace permanente de hasta 90 m más latiguillos.

ISO/IEC 11801: clases D, E, EA, F, FA, I y II, asociadas a Cat 5e, 6, 6A, 7, 7A, 8.1 y 8.2, respectivamente. Cat 7/7A no pertenecen a ANSI/TIA. Pantalla y categoría son distintas.

| Designación | Pantalla global | Pantalla de pares |
| --- | --- | --- |
| <mark>U/UTP</mark> | <mark>Ninguna</mark> | <mark>Ninguna</mark> |
| <mark>F/UTP</mark> | <mark>Lámina</mark> | <mark>Ninguna</mark> |
| <mark>U/FTP</mark> | <mark>Ninguna</mark> | <mark>Lámina</mark> |
| <mark>S/FTP</mark> | <mark>Malla</mark> | <mark>Lámina</mark> |

![Vista transversal esquemática de cable de cuatro pares y vista longitudinal de dos conductores trenzados.](../../recursos/imagenes/cable-par-trenzado-corte.svg)

### 2.3. Cable coaxial

<mark>Coaxial: conductor central, dieléctrico, pantalla y cubierta</mark>. Impedancia típica: <mark>50 Ω en radio, 75 Ω en televisión</mark>. <mark>DOCSIS: datos sobre redes híbridas de fibra y coaxial (HFC)</mark>.

Ethernet coaxial histórico: 10BASE5 (Thick Ethernet, 500 m) y 10BASE2 (Thin Ethernet, 185 m), ambos a 10 Mbit/s.

![Corte de cable coaxial con conductor central, dieléctrico, pantalla y cubierta.](../../recursos/imagenes/coaxial-corte-transversal.svg)

### 2.4. Fibra óptica

<mark>Fibra: núcleo y revestimiento de menor índice de refracción; baja atenuación, alta capacidad e inmunidad electromagnética.</mark>

| Característica | Monomodo | Multimodo |
| --- | --- | --- |
| <mark>Núcleo típico</mark> | <mark>Aproximadamente 9 µm.</mark> | <mark>50 o 62,5 µm.</mark> |
| <mark>Propagación</mark> | <mark>Un modo espacial principal.</mark> | <mark>Múltiples modos.</mark> |
| <mark>Aplicación</mark> | <mark>Larga distancia y enlaces de alta capacidad.</mark> | <mark>Enlaces de corta distancia, edificios y CPD.</mark> |
| <mark>Familias de cableado</mark> | <mark>OS1, OS2.</mark> | <mark>OM1, OM2, OM3, OM4 y OM5.</mark> |
| <mark>Longitudes de onda habituales</mark> | <mark>1310 y 1550 nm.</mark> | <mark>850 y 1300 nm, según aplicación.</mark> |

Dispersión modal, cromática y de polarización limitan transmisión. Conectores LC, SC y MPO (varias fibras). Transceptores SFP, SFP+, QSFP: compatibilidad con fibra, velocidad y longitud de onda.

Multimodo: índice escalonado o gradual; el gradual reduce dispersión modal. Emisores LED o VCSEL. Monomodo no significa una única longitud de onda: WDM permite varias.

| Ventana óptica | Longitud de onda orientativa |
| --- | --- |
| Primera | 850 nm |
| Segunda (banda O) | 1310 nm |
| Tercera (banda C) | 1550 nm |

Pico de agua: absorción por grupos OH. ST y FC: conectores históricos; UPC: pulido no angulado; APC: contacto angulado. GBIC: transceptor anterior a SFP.

![Comparación esquemática de núcleo estrecho y un modo de propagación frente a núcleo mayor y varios modos en fibra óptica.](../../recursos/imagenes/fibra-monomodo-multimodo.svg)

POF (Plastic Optical Fiber): fibra de polímeros ópticos, núcleo generalmente grande y mayor atenuación; enlaces cortos.

### 2.5. Medios no guiados

| Medio | Características |
| --- | --- |
| Radio | Cobertura variable; puede atravesar obstáculos según frecuencia y entorno. |
| Microondas terrestres | Enlaces frecuentemente direccionales y con visibilidad radioeléctrica. |
| Satélite | Cobertura extensa; retardo dependiente de órbita y recorrido. |
| Infrarrojos | Alcance habitualmente corto y sensibilidad a obstáculos. |
| Comunicación óptica en espacio libre | Haz luminoso direccional, sensible a alineación y condiciones atmosféricas. |

<mark>Propagación: reflexión, refracción, difracción, dispersión y multitrayecto. Zona de Fresnel: región elipsoidal relevante en enlaces direccionales.</mark>

## 3. Modos y técnicas de comunicación

### 3.1. Sentido de transmisión

| Modo | Sentido | Ejemplo |
| --- | --- | --- |
| <mark>Simplex</mark> | <mark>Unidireccional.</mark> | <mark>Radiodifusión.</mark> |
| <mark>Half duplex (semidúplex)</mark> | <mark>Ambos sentidos, no simultáneos.</mark> | <mark>Walkie-talkie.</mark> |
| <mark>Full duplex (dúplex completo)</mark> | <mark>Ambos sentidos simultáneos.</mark> | <mark>Ethernet conmutada moderna.</mark> |

<mark>FDD separa sentidos por frecuencia; TDD, por intervalos temporales.</mark>

### 3.2. Transmisión serie, paralela y sincronización

| Modalidad | Característica |
| --- | --- |
| <mark>Serie</mark> | <mark>Bits transmitidos sucesivamente por cada canal serie.</mark> |
| <mark>Paralela</mark> | <mark>Varios bits transmitidos simultáneamente por líneas distintas.</mark> |
| <mark>Asíncrona</mark> | <mark>Unidades delimitadas mediante mecanismos como bits de inicio y parada.</mark> |
| <mark>Síncrona</mark> | <mark>Temporización compartida o recuperada de la señal.</mark> |
| <mark>Isócrona</mark> | <mark>Transferencia con requisitos temporales regulares.</mark> |

<mark>La transmisión serie puede utilizar varios carriles; la sincronización no exige reloj independiente.</mark>

### 3.3. Codificación y modulación

<mark>Codificación de línea: bits a símbolos físicos. Codificación de bloques: grupos de bits a palabras de código. Modulación: modifica la portadora.</mark>

| Técnica | Parámetro modificado |
| --- | --- |
| <mark>AM / ASK</mark> | <mark>Amplitud; ASK utiliza estados discretos.</mark> |
| <mark>FM / FSK</mark> | <mark>Frecuencia; FSK utiliza estados discretos.</mark> |
| <mark>PM / PSK</mark> | <mark>Fase; PSK utiliza estados discretos.</mark> |
| <mark>QAM (Quadrature Amplitude Modulation)</mark> | <mark>Componentes en cuadratura, equivalentes a combinaciones de amplitud y fase.</mark> |
| <mark>OFDM (Orthogonal Frequency Division Multiplexing)</mark> | <mark>Múltiples subportadoras ortogonales moduladas.</mark> |

BPSK: 2 estados (1 bit/símbolo); QPSK: 4 (2 bits); 64-QAM: 64 (6 bits).

<mark>PCM (Pulse Code Modulation): muestreo, cuantificación y codificación. Muestreo ideal: frecuencia superior a 2f máxima. G.711: 8 000 muestras/s × 8 bits = 64 kbit/s.</mark>

Aliasing: confusión de frecuencias por muestreo insuficiente; filtro antialias.

| Código de línea o bloque | Característica |
| --- | --- |
| Unipolar NRZ (Non-Return-to-Zero) | Nivel nulo y nivel de una polaridad. |
| NRZ-L / NRZ-I | Información representada por nivel o transición, respectivamente. |
| RZ (Return-to-Zero) | Retorno a cero dentro del intervalo de bit. |
| Manchester | Transición central en cada bit; facilita recuperación de reloj. |
| Manchester diferencial | Transición central y codificación mediante presencia o ausencia de transición inicial. |
| AMI (Alternate Mark Inversion) | Ceros sin pulso y unos con polaridad alterna. |
| MLT-3 | Tres niveles; utilizado en 100BASE-TX. |
| 4B/5B, 8b/10b, 128b/130b | Codificación de bloques con sobrecarga y propiedades dependientes del código. |

4B/5B: cuatro bits en cinco; eficiencia 80 %. No garantiza corrección de errores.

### 3.4. Multiplexación y acceso múltiple

<mark>La <u>multiplexación</u> comparte medio entre señales; acceso múltiple, entre usuarios.</mark>

| Técnica | Recurso separado |
| --- | --- |
| <mark>FDM / FDMA (Frequency Division Multiplexing / Multiple Access)</mark> | <mark>Frecuencias.</mark> |
| <mark>TDM / TDMA (Time Division Multiplexing / Multiple Access)</mark> | <mark>Intervalos de tiempo.</mark> |
| <mark>WDM (Wavelength Division Multiplexing)</mark> | <mark>Longitudes de onda ópticas; CWDM y DWDM son variantes.</mark> |
| <mark>CDM / CDMA (Code Division Multiplexing / Multiple Access)</mark> | <mark>Códigos.</mark> |
| <mark>SDM / SDMA (Space Division Multiplexing / Multiple Access)</mark> | <mark>Recursos espaciales.</mark> |
| <mark>OFDMA (Orthogonal Frequency Division Multiple Access)</mark> | <mark>Grupos de subportadoras y recursos temporales asignados a usuarios.</mark> |

![Multiplexación TDM por turnos temporales y FDM por bandas de frecuencia separadas.](../../recursos/imagenes/multiplexacion-tdm-fdm.svg)

### 3.5. Detección y corrección de errores

| Técnica | Función |
| --- | --- |
| <mark>Paridad</mark> | <mark>Detecta determinados errores, incluidos números impares de bits alterados.</mark> |
| <mark>CRC (Cyclic Redundancy Check)</mark> | <mark>Detecta errores mediante operaciones polinómicas.</mark> |
| <mark>Código Hamming</mark> | <mark>Permite corrección de errores según distancia del código.</mark> |
| <mark>FEC (Forward Error Correction)</mark> | <mark>Añade redundancia para corregir errores sin retransmisión.</mark> |
| <mark>ARQ (Automatic Repeat reQuest)</mark> | <mark>Solicita o provoca retransmisión cuando procede.</mark> |

<mark>CRC no autentica criptográficamente. HARQ combina FEC y retransmisiones ARQ.</mark>

## 4. Equipos terminales e interconexión

### 4.1. Equipos terminales

<mark>ETD o DTE (Data Terminal Equipment): origina o consume datos. ETCD o DCE (Data Circuit-terminating Equipment): adapta al circuito.</mark>

| Equipo | Función |
| --- | --- |
| Tarjeta de red (NIC) | Interfaz física y lógica con la red. |
| Módem | Modulación y demodulación o adaptación al medio de acceso. |
| ONT (Optical Network Terminal) | Terminación óptica de abonado en redes PON. |
| Terminal móvil | Acceso radio y servicios de usuario. |
| CPE (Customer Premises Equipment) | Equipo instalado en dependencias del abonado. |

### 4.2. Equipos de interconexión

| Equipo | Función habitual | Nivel OSI orientativo |
| --- | --- | --- |
| <mark>Repetidor</mark> | <mark>Regeneración de señales digitales dentro de sus límites de recepción.</mark> | <mark>1</mark> |
| <mark>Hub</mark> | <mark>Repetidor multipuerto.</mark> | <mark>1</mark> |
| <mark>Bridge</mark> | <mark>Filtrado y reenvío de tramas.</mark> | <mark>2</mark> |
| <mark>Switch</mark> | <mark>Conmutación de tramas; existen equipos multicapa.</mark> | <mark>2 o superior</mark> |
| <mark>Router</mark> | <mark>Encaminamiento de paquetes entre redes.</mark> | <mark>3</mark> |
| <mark>Punto de acceso</mark> | <mark>Conexión de estaciones inalámbricas con una red de distribución.</mark> | <mark>Principalmente 2</mark> |
| <mark>Gateway</mark> | <mark>Interconexión o traducción entre sistemas; significado dependiente del contexto.</mark> | <mark>Variable</mark> |

Un <mark>amplificador incrementa la potencia de la señal y del ruido</mark>. Un <mark>repetidor regenera los símbolos</mark>. Los [equipos de interconexión de redes locales](tema-10.md#61-dispositivos) distinguen el medio compartido del concentrador, la conmutación por direcciones MAC y el encaminamiento entre redes.

## 5. Redes de comunicaciones

### 5.1. Clasificación por alcance

| Red | Alcance habitual |
| --- | --- |
| <mark>PAN (Personal Area Network)</mark> | <mark>Entorno personal.</mark> |
| <mark>LAN (Local Area Network)</mark> | <mark>Área local.</mark> |
| <mark>CAN (Campus Area Network)</mark> | <mark>Conjunto de edificios o campus.</mark> |
| <mark>MAN (Metropolitan Area Network)</mark> | <mark>Área metropolitana.</mark> |
| <mark>WAN (Wide Area Network)</mark> | <mark>Áreas geográficas extensas.</mark> |

<mark>WLAN: LAN inalámbrica; WPAN: red personal inalámbrica; WWAN: red extensa inalámbrica. Sin distancias universales.</mark>

### 5.2. Topologías y destinatarios

<mark>La topología física describe cómo se conectan los equipos. La topología lógica describe cómo circulan los datos por esas conexiones.</mark>

| Comunicación | Destinatarios |
| --- | --- |
| <mark>Unicast</mark> | <mark>Un destinatario.</mark> |
| <mark>Broadcast</mark> | <mark>Todos los integrantes del dominio de difusión correspondiente.</mark> |
| <mark>Multicast</mark> | <mark>Grupo de destinatarios interesados.</mark> |
| <mark>Anycast</mark> | <mark>Una instancia de un conjunto, seleccionada por encaminamiento.</mark> |

IPv6 no utiliza broadcast IP; emplea multicast para funciones equivalentes.

### 5.3. Redes de conmutación y difusión

| Técnica | Características |
| --- | --- |
| <mark>Circuitos</mark> | <mark>Establecimiento previo de circuito con recursos asignados; ejemplo clásico: telefonía conmutada.</mark> |
| <mark>Mensajes</mark> | <mark>Almacenamiento y reenvío del mensaje completo en nodos intermedios.</mark> |
| <mark>Paquetes</mark> | <mark>División de información en unidades reenviadas por la red.</mark> |
| <mark>Datagramas</mark> | <mark>Paquetes tratados independientemente; ejemplo: IP.</mark> |
| <mark>Circuitos virtuales</mark> | <mark>Camino lógico establecido con identificadores de conexión; ejemplo histórico: X.25 o Frame Relay.</mark> |
| <mark>Difusión</mark> | <mark>Transmisión sobre un medio o dominio compartido accesible a múltiples receptores.</mark> |

<mark>Paquetes: almacenamiento y reenvío o reenvío anticipado. Multiplexación estadística: comparte capacidad según demanda; puede generar colas. Una red conmutada también puede transportar difusión.</mark>

#### 5.3.1. X.25, Frame Relay y ATM

| Tecnología | Características |
| --- | --- |
| <mark>X.25</mark> | <mark>Circuitos virtuales y control de errores; LAPB en enlace.</mark> |
| <mark>Frame Relay</mark> | <mark>Tramas variables; LAPF, identificadores DLCI (Data Link Connection Identifier) de significado local y CIR (Committed Information Rate).</mark> |
| <mark>ATM (Asynchronous Transfer Mode)</mark> | <mark>Celdas fijas de 53 octetos (5 de cabecera y 48 de carga); identificadores VPI y VCI (Virtual Path Identifier y Virtual Channel Identifier).</mark> |

PVC: circuito virtual permanente; SVC: establecido bajo demanda. ATM: UNI (usuario-red), NNI (entre nodos). Frame Relay: FECN (congestión en avance), BECN (sentido inverso), DE (elegible para descarte). CIR: tasa comprometida, no retardo fijo.

#### 5.3.2. MPLS

<mark>MPLS (Multiprotocol Label Switching, RFC 3031): reenvío por etiquetas</mark>. <mark>LER: clasifica y añade/retira etiquetas; LSR: conmuta etiquetas; LSP: camino lógico</mark>; <mark>FEC (Forwarding Equivalence Class): paquetes con tratamiento equivalente</mark>.

| Campo de entrada de pila MPLS | Bits |
| --- | --- |
| Etiqueta | 20 |
| TC (Traffic Class) | 3 |
| S (Bottom of Stack) | 1 |
| TTL (Time To Live) | 8 |

LDP (Label Distribution Protocol): UDP 646 descubrimiento, TCP 646 sesiones. VPN MPLS no implica cifrado.

### 5.4. Redes de acceso y transporte

| Tecnología | Características |
| --- | --- |
| <mark>RTB / PSTN</mark> | <mark>Red telefónica básica de conmutación de circuitos, histórica.</mark> |
| <mark>RDSI / ISDN</mark> | <mark>Red digital de servicios integrados; acceso básico 2B+D, con canales B de 64 kbit/s y D de 16 kbit/s.</mark> |
| <mark>xDSL</mark> | <mark>Acceso por par de cobre; ADSL es asimétrico y VDSL ofrece mayor capacidad a distancias reducidas.</mark> |
| <mark>HFC / DOCSIS</mark> | <mark>Acceso mediante fibra y coaxial.</mark> |
| <mark>FTTx</mark> | <mark>Fibra hasta distintos puntos; FTTH llega al hogar.</mark> |
| <mark>PON</mark> | <mark>Red óptica pasiva con divisores sin alimentación eléctrica en la distribución.</mark> |
| <mark>SDH / SONET</mark> | <mark>Transporte óptico síncrono, tecnologías consolidadas de generaciones anteriores.</mark> |
| <mark>OTN</mark> | <mark>Red de transporte óptico con mecanismos de multiplexación y gestión.</mark> |

**Arquitectura de acceso FTTH mediante PON**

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
    A["Red del operador"] --> B["OLT"]
    B --> C["Fibra de distribución"]
    C --> D["Divisor óptico pasivo"]
    D --> E["ONT abonado 1"]
    D --> F["ONT abonado 2"]
    D --> G["ONT abonado 3"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>OLT (Optical Line Terminal): cabecera PON; ONT: abonado; splitter: divisor pasivo. GPON (G.984): 2,488/1,244 Gbit/s descendente/ascendente. XGS-PON (G.9807.1): 10 Gbit/s simétricos nominales. Capacidad compartida.</mark>

RDSI: básico 2B+D (144 kbit/s útiles); primario europeo 30B+D sobre E1 (2,048 Mbit/s), D de 64 kbit/s. LAPD: señalización canal D. HDLC y PPP: protocolos de enlace.

## 6. Comunicaciones móviles

### 6.1. Arquitectura celular

<mark>Red celular: celdas con estaciones base y reutilización de recursos radio.</mark>

**Arquitectura de una red celular**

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
    A["Terminal móvil"] --> B["Estación base"]
    B --> C["Red de acceso radio"]
    C --> D["Núcleo de red"]
    D --> E["Internet y servicios"]
    D --> F["Autenticación y movilidad"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Handover: transferencia entre celdas o accesos. Roaming: uso de red visitada. SIM/USIM: identidad y autenticación; eSIM: perfiles en eUICC.

Trunking: radiotelefonía de grupos; paging: radiomensajería unidireccional. Macro, micro, pico y femtoceldas. Hard handover: rompe antes de conectar; soft: enlaces simultáneos; vertical: cambia tecnología.

| Identificador | Función |
| --- | --- |
| <mark>IMEI</mark> | <mark>Identificación del equipo móvil.</mark> |
| <mark>IMSI</mark> | <mark>Identificación internacional del abonado móvil.</mark> |
| <mark>ICCID</mark> | <mark>Identificación de la tarjeta o perfil correspondiente.</mark> |
| <mark>APN</mark> | <mark>Identificación de red de datos en arquitecturas anteriores a 5G; DNN es el concepto correspondiente en 5GC.</mark> |

### 6.2. Generaciones móviles

| Generación | Tecnologías | Características |
| --- | --- | --- |
| <mark>1G</mark> | <mark>AMPS, TACS</mark> | <mark>Voz analógica.</mark> |
| <mark>2G</mark> | <mark>GSM, IS-95</mark> | <mark>Voz digital y mensajería.</mark> |
| <mark>2.5G / 2.75G</mark> | <mark>GPRS, EDGE</mark> | <mark>Datos por paquetes sobre evolución GSM.</mark> |
| <mark>3G</mark> | <mark>UMTS, CDMA2000</mark> | <mark>Datos móviles de mayor capacidad.</mark> |
| <mark>3.5G</mark> | <mark>HSPA, HSPA+</mark> | <mark>Evolución de acceso de datos UMTS.</mark> |
| <mark>4G</mark> | <mark>LTE, LTE-Advanced</mark> | <mark>Acceso de banda ancha y núcleo de paquetes.</mark> |
| <mark>5G</mark> | <mark>NR (New Radio) y 5G Core</mark> | <mark>Banda ancha, comunicaciones masivas y servicios con requisitos exigentes de latencia y fiabilidad.</mark> |

<mark>LTE: OFDMA descendente y SC-FDMA ascendente clásico. VoLTE: voz mediante IMS (IP Multimedia Subsystem). NR: OFDM flexible.</mark>

GSM: FDMA y TDMA; BSS = BTS (estación base) + BSC (controlador); núcleo MSC (conmutación), HLR (registro abonados), VLR (visitantes), AuC (autenticación), EIR (equipos). GPRS: SGSN y GGSN (paquetes y conexión externa). UMTS: UTRAN, Node B, RNC y W-CDMA.

IMT-2020: objetivos de pico descendente 20 Gbit/s y densidad de hasta un millón de dispositivos/km² en escenarios definidos, no garantías individuales.

### 6.3. Arquitecturas 4G y 5G

| Elemento | 4G LTE | 5G |
| --- | --- | --- |
| <mark>Acceso radio</mark> | <mark>eNodeB / E-UTRAN</mark> | <mark>gNodeB (estación base NR) / NG-RAN</mark> |
| <mark>Núcleo</mark> | <mark>EPC (Evolved Packet Core)</mark> | <mark>5GC (5G Core)</mark> |
| <mark>Movilidad y control</mark> | <mark>MME</mark> | <mark>AMF</mark> |
| <mark>Gestión de sesión</mark> | <mark>Funciones del EPC</mark> | <mark>SMF</mark> |
| <mark>Plano de usuario</mark> | <mark>S-GW y P-GW</mark> | <mark>UPF</mark> |

<mark>NSA (Non-Standalone): NR con infraestructura LTE/EPC en el despliegue inicial típico</mark>. <mark>Standalone (SA): NR y núcleo 5GC</mark>. <mark>Network slicing: redes lógicas diferenciadas sobre infraestructura compartida</mark>.

| Escenario IMT-2020 | Finalidad |
| --- | --- |
| <mark>eMBB (enhanced Mobile Broadband)</mark> | <mark>Banda ancha móvil mejorada.</mark> |
| <mark>URLLC (Ultra-Reliable Low-Latency Communications)</mark> | <mark>Comunicaciones de alta fiabilidad y baja latencia.</mark> |
| <mark>mMTC (massive Machine-Type Communications)</mark> | <mark>Comunicaciones masivas entre máquinas.</mark> |

MIMO (Multiple Input Multiple Output) utiliza varias antenas para mejorar capacidad o fiabilidad. Massive MIMO emplea un número elevado de antenas. Beamforming concentra la señal radioeléctrica en determinadas direcciones. 5G-Advanced: 3GPP Release 18. IMT-2030: marco de desarrollo de 6G.

## 7. Comunicaciones inalámbricas

### 7.1. Wi-Fi

<mark>Wi-Fi: WLAN IEEE 802.11. SSID: identificador de red; BSSID: identificador del conjunto básico de servicio, normalmente MAC.</mark>

| Generación comercial | IEEE | Bandas habituales |
| --- | --- | --- |
| <mark>Wi-Fi 4</mark> | <mark>802.11n</mark> | <mark>2,4 y 5 GHz.</mark> |
| <mark>Wi-Fi 5</mark> | <mark>802.11ac</mark> | <mark>5 GHz.</mark> |
| <mark>Wi-Fi 6</mark> | <mark>802.11ax</mark> | <mark>2,4 y 5 GHz.</mark> |
| <mark>Wi-Fi 6E</mark> | <mark>802.11ax</mark> | <mark>Extensión a 6 GHz.</mark> |
| <mark>Wi-Fi 7</mark> | <mark>802.11be</mark> | <mark>2,4, 5 y 6 GHz según regulación.</mark> |

FHSS (Frequency Hopping Spread Spectrum) expande el espectro cambiando de canal según una secuencia común al emisor y al receptor. DSSS (Direct Sequence Spread Spectrum) distribuye cada símbolo mediante una secuencia de chips más rápida. Ambas técnicas aparecieron en variantes históricas de IEEE 802.11; no identifican a todas las generaciones de Wi-Fi.

Wi-Fi: CSMA/CA. Wi-Fi 6: OFDMA; Wi-Fi 7: MLO (Multi-Link Operation) y hasta 320 MHz donde se autorice. WPA2 y WPA3 protegen el acceso inalámbrico; WEP está obsoleto.

| Estándar | Tasa máxima teórica de capa física (PHY) |
| --- | --- |
| 802.11a / g | 54 Mbit/s |
| 802.11b | 11 Mbit/s |
| 802.11n | 600 Mbit/s |
| 802.11ac | 6,9 Gbit/s |
| 802.11ax | 9,6 Gbit/s |
| 802.11be | 46 Gbit/s |

Tasas PHY teóricas, no de aplicación. 1024-QAM: 10 bits/símbolo; 4096-QAM: 12. MU-MIMO: varios usuarios; BSS Coloring: distingue redes superpuestas; Target Wake Time (TWT): actividad/reposo negociado.

Infraestructura: mediante AP; ad hoc (IBSS): sin AP; Wi-Fi Direct: conexión entre dispositivos; mesh: enlaces entre nodos. IEEE 802.11bn (Wi-Fi 8): desarrollo orientado a fiabilidad.

### 7.2. Redes personales e Internet de las cosas

| Tecnología | Características |
| --- | --- |
| <mark>Bluetooth Classic</mark> | <mark>Banda de 2,4 GHz; audio y conexiones personales, hasta 3 Mbit/s brutos con EDR.</mark> |
| <mark>Bluetooth LE</mark> | <mark>Bajo consumo, sensores y servicios personales</mark>; <mark>modos de radio de 1 o 2 Mbit/s y modos codificados de menor tasa</mark>. Bluetooth 7.0 añade modos HDT de mayor tasa. <mark>Bluetooth Mesh se basa en LE</mark>. |
| <mark>NFC (Near Field Communication)</mark> | <mark>13,56 MHz; comunicación a muy corta distancia.</mark> |
| <mark>RFID (Radio Frequency Identification)</mark> | <mark>Identificación por radio mediante etiquetas y lectores; distintas bandas y modalidades.</mark> |
| <mark>Zigbee</mark> | <mark>Redes de bajo consumo sobre IEEE 802.15.4, con soporte de malla.</mark> |
| <mark>Thread</mark> | <mark>Redes IPv6 de bajo consumo sobre IEEE 802.15.4.</mark> |
| <mark>Z-Wave</mark> | <mark>Automatización de bajo consumo en bandas sub-GHz regionales.</mark> |
| <mark>UWB (Ultra-Wideband)</mark> | <mark>Banda muy ancha y medición precisa de distancias en aplicaciones compatibles.</mark> |

<mark>Classic: piconet (dispositivos sincronizados con central); scatternet (piconets interconectadas), distinta de Bluetooth Mesh.</mark>

Bluetooth LE: 40 canales en 2,4 GHz; publicidad tradicional en 37, 38 y 39. Desde Bluetooth 5.0, publicidad extendida puede usar 37 canales secundarios.

Matter: interoperabilidad de aplicaciones IoT sobre Thread, Wi-Fi o Ethernet, no tecnología radio independiente.

### 7.3. Redes de largo alcance y satélite

| Tecnología | Aplicación |
| --- | --- |
| LoRaWAN | Red LPWAN de bajo consumo sobre modulación LoRa. |
| Sigfox | Conectividad de mensajes pequeños y bajo consumo, según cobertura. |
| NB-IoT | Conectividad celular de banda estrecha para IoT. |
| LTE-M | Conectividad celular IoT con soporte de movilidad y mayor capacidad relativa. |
| WiMAX | Acceso inalámbrico basado en IEEE 802.16, de importancia histórica. |
| IEEE 802.15.7 | Comunicaciones ópticas inalámbricas de corto alcance; incluye enlaces mediante luz visible. |
| oneM2M | Iniciativa de estandarización de la capa de servicios común para comunicaciones M2M e IoT. |

<mark>LPWAN: largo alcance y bajo consumo, baja capacidad</mark>. Satélite: <mark>LEO (baja), MEO (media), GEO (geoestacionaria, 35 786 km); LEO reduce retardo frente a GEO</mark>. <mark>NTN (Non-Terrestrial Networks): acceso mediante plataformas no terrestres</mark>.

### 7.4. Comparación y selección

| Necesidad | Tecnología orientativa |
| --- | --- |
| Audio y periféricos personales | Bluetooth. |
| Identificación o pago de proximidad | NFC. |
| Red local de alta capacidad | Wi-Fi. |
| Sensores domésticos de bajo consumo | Thread o Zigbee. |
| Sensores dispersos con mensajes pequeños | LPWAN. |
| Movilidad de área extensa | Redes celulares. |
| Cobertura remota sin infraestructura terrestre | Satélite, según servicio. |

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [RFC 3031: arquitectura MPLS](https://www.rfc-editor.org/rfc/rfc3031).
- [RFC 3032: codificación de etiquetas MPLS](https://www.rfc-editor.org/rfc/rfc3032).
- [RFC 5036: LDP](https://www.rfc-editor.org/rfc/rfc5036).
- [ITU-R M.2410: requisitos IMT-2020](https://www.itu.int/pub/R-REP-M.2410).

- [ITU-T: recomendaciones](https://www.itu.int/rec/T-REC/en).
- [ITU-R: recomendaciones](https://www.itu.int/rec/R-REC/en).
- [IEEE 802](https://www.ieee802.org/).
- [IEEE 802.3 Ethernet](https://www.ieee802.org/3/).
- [IEEE 802.11 WLAN](https://www.ieee802.org/11/).
- [3GPP: especificaciones](https://www.3gpp.org/specifications-technologies).
- [ITU: IMT-2030](https://www.itu.int/imt2030).
- [Wi-Fi Alliance](https://www.wi-fi.org/).
- [Bluetooth SIG](https://www.bluetooth.com/).
- [NFC Forum](https://nfc-forum.org/).
- [Thread Group](https://www.threadgroup.org/).
- [Connectivity Standards Alliance](https://csa-iot.org/).
- [LoRa Alliance](https://lora-alliance.org/).
- [CableLabs: DOCSIS](https://www.cablelabs.com/technologies/docsis).
- [ITU-T G.984: GPON](https://www.itu.int/rec/T-REC-G.984/en).
- [ITU-T G.9807.1: XGS-PON](https://www.itu.int/rec/T-REC-G.9807.1/en).
- [IEEE Technology Navigator: fibra óptica plástica](https://technav.ieee.org/topic/plastic-optical-fiber/).
- [Bluetooth SIG — Bluetooth Low Energy Primer](https://www.bluetooth.com/bluetooth-le-primer/).
- [Bluetooth SIG — Bluetooth Core 7.0 y High Data Throughput](https://www.bluetooth.com/bluetooth-core-7-0-feature-overview/).
- [IEEE 802.15.7](https://standards.ieee.org/ieee/802.15.7/6820/).
- [oneM2M](https://www.onem2m.org/).
- [IEEE 802: técnicas históricas 802.11 FHSS y DSSS](https://www.ieee802.org/16/human/docs/80216hp-00_08.pdf#page=43).
