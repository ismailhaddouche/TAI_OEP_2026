# Tema 2. Periféricos: conectividad y administración. Elementos de impresión. Elementos de almacenamiento. Elementos de visualización y digitalización. Elementos de videoconferencia.

**Bloque II. Tecnología básica**

## 1. Periféricos

### 1.1. Concepto y clasificación

<mark>Un <u>periférico</u> permite intercambiar información, almacenarla o comunicarse con otros sistemas. Su clasificación depende de su función, no de su ubicación dentro o fuera del equipo.</mark>

| Tipo | Función | Ejemplos |
| --- | --- | --- |
| <mark>Entrada</mark> | <mark>Introducir datos e instrucciones.</mark> | <mark>Teclado, ratón, micrófono, escáner.</mark> |
| <mark>Salida</mark> | <mark>Presentar información procesada.</mark> | <mark>Monitor, impresora, altavoz.</mark> |
| <mark>Entrada/salida</mark> | <mark>Recibir y proporcionar información.</mark> | <mark>Pantalla táctil, dispositivo multifunción.</mark> |
| <mark>Almacenamiento</mark> | <mark>Leer o conservar información.</mark> | <mark>HDD, SSD, memoria USB, unidad óptica.</mark> |
| <mark>Comunicación</mark> | <mark>Intercambiar datos con otros equipos.</mark> | <mark>Adaptador de red, módem.</mark> |

Un dispositivo puede pertenecer a varias categorías.

### 1.2. Principales periféricos de entrada y salida

| Dispositivo | Características |
| --- | --- |
| Teclado | Introduce caracteres y órdenes; puede utilizar mecanismos de membrana o interruptores mecánicos. |
| Ratón | Detecta desplazamientos relativos y acciones sobre botones. |
| Trackball | Desplaza el puntero mediante una bola manejada por el usuario. |
| Touchpad | Detecta movimientos y gestos sobre una superficie sensible. |
| Tableta digitalizadora | Registra posición del lápiz y, según el modelo, presión e inclinación. |
| Micrófono | Convierte ondas sonoras en señales eléctricas susceptibles de digitalización. |
| Cámara | Captura imágenes mediante un sensor fotosensible. |
| Altavoz | Convierte señales eléctricas en sonido. |

<mark>QWERTY, QWERTZ, AZERTY y Dvorak son distribuciones de teclado. QWERTZ intercambia las posiciones de Y y Z respecto a QWERTY; AZERTY comienza por A y Z en lugar de Q y W.</mark> La distribución determina la asignación de caracteres a las teclas; no determina el mecanismo físico de pulsación.

## 2. Conectividad de los periféricos

### 2.1. Interfaces, conectores y protocolos

Una impresora de red puede usar <mark>Ethernet como interfaz de red</mark>, un <mark>conector RJ‑45</mark> para enchufar el cable e <mark>IPP como protocolo</mark> para recibir y gestionar trabajos de impresión. Cada denominación describe un aspecto distinto de la conexión.

#### 2.1.1. Interfaces de conexión

Una <u>interfaz de conexión</u> define cómo se enlazan dos equipos o componentes y qué señales pueden intercambiar. Las interfaces cableadas pueden transmitir en serie, como SATA, o en paralelo, como el puerto LPT. Las interfaces inalámbricas, como Bluetooth o Wi-Fi, utilizan ondas de radio.

| Uso | Interfaces y ejemplos |
| --- | --- |
| <mark>Periféricos de propósito general</mark> | <mark>[USB (apartado 2.2)](#22-usb).</mark> |
| <mark>Bases de expansión y equipos audiovisuales</mark> | <mark>Thunderbolt transporta datos y vídeo a alta velocidad. FireWire (IEEE 1394) se empleó en cámaras, interfaces de audio y discos externos.</mark> |
| <mark>Monitores y proyectores</mark> | <mark>HDMI y DisplayPort transportan vídeo y audio digitales. VGA transmite vídeo analógico. DVI admite señal digital, analógica o ambas, según la variante.</mark> |
| <mark>Almacenamiento</mark> | <mark>SATA conecta HDD y SSD. SAS es habitual en servidores. PCI Express (PCIe) se utiliza, entre otros usos, para conectar SSD NVMe.</mark> |
| <mark>Red cableada</mark> | <mark>Ethernet conecta a la red impresoras y equipos de almacenamiento compartido. 100BASE-TX y 1000BASE-T funcionan sobre par trenzado y ofrecen 100 Mbit/s y 1 Gbit/s respectivamente.</mark> |
| <mark>Conexión inalámbrica</mark> | <mark>Bluetooth conecta periféricos cercanos, como ratones o auriculares. Wi-Fi conecta equipos como impresoras a una red local inalámbrica.</mark> |
| Puertos históricos | RS-232 es una interfaz serie utilizada en terminales y equipos industriales. El puerto paralelo LPT se usaba sobre todo para impresoras y PS/2 para teclados y ratones. |

La generación de una interfaz influye en la velocidad y las funciones disponibles. HDMI 1.4, 2.0 y 2.1, y DisplayPort 1.2, 1.4 y 2.1 identifican versiones de interfaces audiovisuales. Las velocidades se desarrollan en [2.3](#23-thunderbolt-y-firewire) y [8.4](#84-interfaces-de-vídeo).

La <u>conexión en caliente</u> (hot plug) permite conectar o desconectar un dispositivo sin apagar el equipo cuando la interfaz, el dispositivo y el sistema lo admiten. Una desconexión durante una transferencia puede interrumpirla y causar pérdida de datos.

#### 2.1.2. Conectores físicos

<mark>Un <u>conector</u> es la pieza física que permite acoplar un cable o un módulo a un puerto o una ranura. Su tipo identifica la forma y la disposición de los contactos.</mark>

| Familia | Tipos y usos habituales |
| --- | --- |
| <mark>HDMI</mark> | <mark>Tipo A de tamaño estándar para monitores y televisores, tipo C (Mini HDMI) y tipo D (Micro HDMI) para dispositivos compactos.</mark> |
| <mark>DisplayPort</mark> | <mark>DisplayPort estándar y Mini DisplayPort. Se usan para conectar monitores y otros equipos de vídeo.</mark> |
| <mark>DVI y VGA</mark> | <mark>DVI-D lleva señal digital, DVI-A analógica y DVI-I incluye ambas. DVI-D y DVI-I pueden tener enlace digital simple o doble. VGA usa habitualmente DE-15 de 15 contactos.</mark> |
| <mark>Thunderbolt y FireWire</mark> | <mark>Thunderbolt 1 y 2 usan el conector Mini DisplayPort, y desde Thunderbolt 3 se usa USB Type-C. FireWire 400 emplea conectores de 4 o 6 contactos y FireWire 800, de 9.</mark> |
| <mark>Ethernet sobre par trenzado</mark> | <mark>Conector modular de ocho posiciones y ocho contactos (8P8C), denominado habitualmente RJ‑45.</mark> |
| <mark>Almacenamiento interno</mark> | <mark>SATA estándar dispone de 7 contactos para datos y 15 para alimentación</mark>. <mark>M.2 es un formato de módulo y conector</mark> que <mark>admite SATA o PCIe según el módulo y la ranura</mark>. |
| Puertos históricos | PS/2 utiliza mini-DIN de 6 contactos. Son habituales el DE-9 para RS-232 en PC, el DB-25 en el puerto paralelo del PC y el Centronics de 36 contactos en la impresora. |
| Lightning | Conector reversible propietario de Apple para datos y carga, con una forma distinta de USB Type-C. Apple adoptó USB Type-C en el iPhone 15. |

Las formas de los conectores de vídeo se ilustran en [8.4](#84-interfaces-de-vídeo).

#### 2.1.3. Protocolos de comunicación

Un <mark><u>protocolo</u> define cómo se comunican dos equipos</mark>: <mark>qué mensajes intercambian, en qué orden y qué significan</mark>. <mark>No identifica la forma del conector</mark>. Por ejemplo, IPP puede funcionar sobre una red Ethernet o Wi-Fi.

| Función | Protocolos y uso |
| --- | --- |
| <mark>Impresión en red</mark> | <mark>**IPP** envía, consulta y cancela trabajos</mark>; IPP 1.1 sirve de base a las versiones 2.x. <mark>**LPR/LPD** envía trabajos a una cola remota</mark>; <mark>**RAW/JetDirect** los envía directamente a la impresora, normalmente por TCP 9100</mark>. |
| <mark>Supervisión en red</mark> | <mark>**SNMP** consulta el estado y los contadores de dispositivos, como impresoras, y permite recibir avisos.</mark> |
| <mark>Escaneado en red</mark> | <mark>**eSCL** permite a un cliente solicitar un escaneo y recibir la imagen.</mark> |
| <mark>Acceso a SSD</mark> | <mark>**NVMe** define las órdenes que usa un equipo para acceder a la unidad; en un PC se utiliza habitualmente sobre PCIe.</mark> |
| <mark>Almacenamiento por USB</mark> | <mark>**BOT** y **UAS (UASP)** transportan órdenes de almacenamiento por USB; UAS admite varias órdenes pendientes.</mark> |
| <mark>Almacenamiento en red</mark> | <mark>**iSCSI** transporta comandos SCSI sobre TCP/IP para acceder a bloques. **SMB** y **NFS** permiten acceder a archivos compartidos.</mark> |
| <mark>Videoconferencia</mark> | <mark>**SIP** establece y finaliza sesiones; **RTP** transporta audio y vídeo en tiempo real; **RTCP** informa sobre la recepción.</mark> |

### 2.2. USB

<mark><u>USB</u> (Universal Serial Bus) es un bus serie de propósito general que permite intercambiar datos y suministrar alimentación a periféricos como teclados, impresoras, escáneres y unidades externas.</mark>

#### 2.2.1. Conectores y compatibilidad

| Tipo | Forma y uso habitual |
| --- | --- |
| <mark>USB Type-A</mark> | <mark>Rectangular. Habitual en ordenadores y concentradores.</mark> |
| <mark>USB Type-B</mark> | <mark>Casi cuadrado. Habitual en impresoras y escáneres.</mark> |
| <mark>USB Mini-B y Micro-B</mark> | <mark>Formatos reducidos de generaciones anteriores. Se usaban en dispositivos portátiles.</mark> |
| <mark>USB Type-C</mark> | <mark>Compacto y reversible. Se usa en ordenadores y periféricos.</mark> |

Las vistas frontales permiten reconocer por el contorno de cada puerto qué clavija encaja y cómo orientarla.

![Siluetas frontales de conectores USB-A, USB-B, USB-C y Micro-USB B para distinguir su forma física.](../../recursos/imagenes/conectores-usb-formas.svg)

<mark>USB Type-C identifica la forma del conector</mark>. <mark>USB 2.0, USB 3.2 y USB4 identifican especificaciones del enlace</mark>. La velocidad de datos, la potencia y la salida de vídeo <mark>dependen de la compatibilidad del puerto, el cable y el dispositivo</mark>. Por ejemplo, un cable USB Type-C limitado a USB 2.0 restringe la transferencia a los modos de esa especificación aunque ambos equipos admitan USB4. Para conectar un monitor mediante DisplayPort Alt Mode, el puerto de salida y el cable deben admitir ese modo. La longitud admisible del cable depende de la velocidad y de sus características eléctricas.

#### 2.2.2. Topología, enumeración y clases

<mark>USB se organiza en estrella jerárquica. El equipo anfitrión (host) controla la comunicación con los periféricos a través del concentrador raíz y, si los hay, de concentradores intermedios.</mark>

En el esquema, el teclado y la unidad de almacenamiento se conectan al concentrador raíz, mientras que el ratón y el escáner se conectan a través de un concentrador externo.

**Topología USB en estrella jerárquica**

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
    A["Equipo anfitrión (host)<br/>Controlador USB"] <--> B["Concentrador raíz"]
    B <-->|"Puerto USB"| C["Teclado<br/>Clase HID"]
    B <-->|"Puerto USB"| D["Hub externo"]
    B <-->|"Puerto USB"| E[("Unidad de almacenamiento")]
    D <--> F["Ratón<br/>Clase HID"]
    D <--> G["Escáner"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,D categoria;
    class C,E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Enumeración USB: el host detecta, lee descriptores, asigna dirección y selecciona configuración. VID (Vendor ID): fabricante; PID (Product ID): producto. Las clases estándar admiten controladores genéricos.

<mark>La clase <u>HID</u> (Human Interface Device) de USB define cómo intercambian datos con el equipo periféricos como teclados y ratones. Un teclado USB de clase HID es un periférico de entrada y comunica las pulsaciones mediante informes normalizados.</mark>

| Clase USB | Función habitual |
| --- | --- |
| <mark>HID</mark> | <mark>Teclados, ratones y otros dispositivos de interacción.</mark> |
| <mark>Mass Storage</mark> | <mark>Unidades de almacenamiento con acceso a bloques.</mark> |
| <mark>Printer</mark> | <mark>Dispositivos de impresión.</mark> |
| <mark>Audio / Video</mark> | <mark>Dispositivos de sonido y captura de vídeo, respectivamente.</mark> |

Un dispositivo compuesto puede presentar varias interfaces de clases distintas.

Los modos de transporte de órdenes de la clase Mass Storage se explican con el almacenamiento en [6.5](#65-interfaces-y-protocolos-de-almacenamiento).

#### 2.2.3. Generaciones y velocidades

| Especificación o modo | Tasa nominal máxima |
| --- | --- |
| <mark>USB 1.x Low-Speed</mark> | <mark>1,5 Mbit/s.</mark> |
| <mark>USB 1.x Full-Speed</mark> | <mark>12 Mbit/s.</mark> |
| <mark>USB 2.0 High-Speed</mark> | <mark>480 Mbit/s.</mark> |
| <mark>USB 3.2 Gen 1</mark> | <mark>5 Gbit/s.</mark> |
| <mark>USB 3.2 Gen 2</mark> | <mark>10 Gbit/s.</mark> |
| <mark>USB 3.2 Gen 2×2</mark> | <mark>20 Gbit/s.</mark> |
| <mark>USB4</mark> | <mark>Hasta 20 o 40 Gbit/s, según implementación.</mark> |
| <mark>USB4 Version 2.0</mark> | <mark>Hasta 80 Gbit/s en modo simétrico.</mark> |

<mark>USB4 Version 2.0: modo asimétrico opcional 120/40 Gbit/s. Tasas nominales ≠ rendimiento útil. USB-IF emplea nombres comerciales como USB 5Gbps y USB 40Gbps.</mark>

<mark>USB 3.0 = USB 3.1 Gen 1 = USB 3.2 Gen 1 (5 Gbit/s). USB 3.1 Gen 2: 10 Gbit/s. Modo negociado según cable y extremos.</mark>

#### 2.2.4. Tipos de transferencia

| Tipo | Aplicación |
| --- | --- |
| <mark>Control</mark> | <mark>Configuración, enumeración y órdenes de control.</mark> |
| <mark>Bulk</mark> | <mark>Grandes volúmenes de datos sin reserva temporal; almacenamiento e impresión.</mark> |
| <mark>Interrupt</mark> | <mark>Transferencias periódicas de pequeña cantidad; teclado y ratón.</mark> |
| <mark>Isochronous</mark> | <mark>Flujos sensibles al tiempo, como audio y vídeo; sin garantía de retransmisión de cada error.</mark> |

Interrupt USB: transacciones programadas por el host, no interrupción hardware directa a la CPU.

#### 2.2.5. Alimentación por USB

Alimentación convencional de periférico configurado: USB 2.0, 500 mA a 5 V; USB 3.0, 900 mA a 5 V. No son máximos universales de carga.

USB Power Delivery (USB PD) negocia tensión y corriente. SPR (Standard Power Range) llega hasta 100 W. EPR (Extended Power Range), introducido en USB PD 3.1, llega hasta 240 W con equipos y cables compatibles. Quick Charge es otra familia de carga rápida, con posible interoperabilidad.

#### 2.2.6. USB OTG y roles de los dispositivos

USB OTG (On-The-Go): permite a equipos como teléfonos actuar como host. USB-C permite negociar roles de datos y alimentación, que son independientes.

### 2.3. Thunderbolt y FireWire

<mark>Thunderbolt: enlace serie de datos y vídeo (PCIe y DisplayPort); permite bases de expansión y encadenamiento de dispositivos compatibles.</mark>

| Generación | Conector | Tasa nominal máxima |
| --- | --- | --- |
| <mark>Thunderbolt 1</mark> | <mark>Mini DisplayPort</mark> | <mark>10 Gbit/s por canal.</mark> |
| <mark>Thunderbolt 2</mark> | <mark>Mini DisplayPort</mark> | <mark>20 Gbit/s.</mark> |
| <mark>Thunderbolt 3</mark> | <mark>USB Type-C</mark> | <mark>40 Gbit/s.</mark> |
| <mark>Thunderbolt 4</mark> | <mark>USB Type-C</mark> | <mark>40 Gbit/s.</mark> |
| <mark>Thunderbolt 5</mark> | <mark>USB Type-C</mark> | <mark>80 Gbit/s por sentido; hasta 120 Gbit/s en un sentido con Bandwidth Boost.</mark> |

Thunderbolt 4 exige prestaciones mínimas superiores a Thunderbolt 3; Thunderbolt 5 se basa en USB4 Version 2.0. Requiere puerto y cable compatibles. HDMI y Ethernet pueden ofrecerse mediante adaptadores, no como protocolos nativos Thunderbolt.

FireWire (IEEE 1394): interfaz histórica con comunicación entre dispositivos y transferencias isócronas audiovisuales; 1394a hasta 400 Mbit/s, 1394b hasta 800 Mbit/s en modos habituales.

### 2.4. Bluetooth, Wi-Fi y otras conexiones inalámbricas

#### 2.4.1. Bluetooth

<mark><u>Bluetooth</u> opera en la banda de 2,4 GHz. Bluetooth Classic (BR/EDR) es habitual en audio y conexiones de corto alcance. Bluetooth Low Energy (LE) está diseñado para reducir el consumo y se utiliza en sensores, periféricos de interacción y aplicaciones de audio compatibles.</mark>

| Versión | Característica principal |
| --- | --- |
| 1.x | Bluetooth clásico con tasa bruta básica (BR) de 1 Mbit/s. La versión 1.2 incorporó el salto de frecuencia adaptativo para evitar canales con interferencias. |
| 2.0 + EDR y 2.1 + EDR | EDR (Enhanced Data Rate) elevó la tasa bruta hasta 3 Mbit/s. La versión 2.1 incorporó Secure Simple Pairing (SSP) para simplificar el emparejamiento. |
| 3.0 + HS | El modo de alta velocidad (High Speed) permitía utilizar un enlace IEEE 802.11 para transferir datos entre equipos compatibles. |
| <mark>4.0</mark> | <mark>Introdujo Bluetooth LE, con un modo de radio de 1 Mbit/s y funcionamiento optimizado para bajo consumo.</mark> |
| 4.1 | Amplió las posibilidades de conexión y los roles que pueden desempeñar los dispositivos LE. |
| 4.2 | Amplió la longitud de los paquetes de datos LE e introdujo mejoras de privacidad y emparejamiento seguro. |
| <mark>5.0</mark> | <mark>Añadió a LE el modo de 2 Mbit/s, el modo codificado de mayor alcance y menor velocidad, y los anuncios extendidos para el descubrimiento y la difusión.</mark> |
| 5.1 | Añadió la detección de dirección mediante el ángulo de llegada (AoA) o de salida (AoD) de la señal. |
| <mark>5.2</mark> | <mark>Introdujo canales isócronos en LE, que permiten transportar audio sincronizado y sirven de base para LE Audio.</mark> |
| 5.3 | Mejoró la clasificación de canales y la adaptación de la conexión LE a distintos niveles de actividad. |
| 5.4 | Incorporó anuncios periódicos con respuestas (PAwR, Periodic Advertising with Responses) y datos de anuncio cifrados. |
| <mark>6.0</mark> | <mark>Introdujo Channel Sounding para estimar la distancia entre dispositivos compatibles.</mark> |
| 6.1 | Introdujo intervalos aleatorios de renovación de las direcciones privadas resolubles (RPA) para mejorar la privacidad. |
| 6.2 | Redujo el intervalo mínimo de conexión LE, lo que permite responder antes en ratones, teclados y otros periféricos compatibles. |
| 6.3 | Mejoró la precisión de las mediciones de distancia mediante Channel Sounding. |
| <mark>7.0</mark> | <mark>Introdujo HDT (High Data Throughput) en LE, con una tasa de hasta 7,5 Mbit/s en la capa física de dispositivos compatibles.</mark> |

El emparejamiento establece una relación entre los dispositivos. Para utilizar una función, ambos deben admitir el modo y el perfil correspondientes. Por ejemplo, los teclados y ratones compatibles se comunican mediante el perfil HID en Bluetooth Classic o el perfil HID over GATT (HOGP) en Bluetooth LE.

#### 2.4.2. Wi-Fi

<mark><u>Wi-Fi</u> permite conectar equipos a una red de área local inalámbrica basada en la familia de estándares IEEE 802.11. La generación indica las funciones de la conexión y las bandas que pueden utilizar los equipos compatibles.</mark>

| Generación | Estándar IEEE | Bandas | Característica principal |
| --- | --- | --- | --- |
| <mark>Histórica</mark> | <mark>802.11a</mark> | <mark>5 GHz</mark> | <mark>Hasta 54 Mbit/s de tasa física.</mark> |
| <mark>Histórica</mark> | <mark>802.11b</mark> | <mark>2,4 GHz</mark> | <mark>Hasta 11 Mbit/s de tasa física.</mark> |
| <mark>Histórica</mark> | <mark>802.11g</mark> | <mark>2,4 GHz</mark> | <mark>Elevó la tasa física en 2,4 GHz hasta 54 Mbit/s.</mark> |
| <mark>Wi-Fi 4</mark> | <mark>802.11n</mark> | <mark>2,4 y 5 GHz</mark> | <mark>Usa varias antenas mediante MIMO (Multiple Input Multiple Output) y admite canales de hasta 40 MHz.</mark> |
| <mark>Wi-Fi 5</mark> | <mark>802.11ac</mark> | <mark>5 GHz</mark> | <mark>Admite canales de hasta 160 MHz y MIMO multiusuario (MU-MIMO) en sentido descendente con equipos compatibles.</mark> |
| <mark>Wi-Fi 6</mark> | <mark>802.11ax</mark> | <mark>2,4 y 5 GHz</mark> | <mark>Utiliza OFDMA (acceso múltiple por división ortogonal de frecuencias) para repartir el canal entre varios equipos.</mark> |
| <mark>Wi-Fi 6E</mark> | <mark>802.11ax</mark> | <mark>Añade 6 GHz</mark> | <mark>Extiende Wi-Fi 6 a la banda de 6 GHz, con más espectro disponible donde la regulación lo permite.</mark> |
| <mark>Wi-Fi 7</mark> | <mark>802.11be</mark> | <mark>2,4, 5 y 6 GHz</mark> | <mark>Admite MLO (Multi-Link Operation) para usar varios enlaces y canales de hasta 320 MHz en 6 GHz donde se autoricen.</mark> |

La conexión utiliza una banda y unas funciones compatibles con ambos extremos. IEEE 802.11bn (Wi-Fi 8) está en fase de borrador y se orienta a mejorar la fiabilidad y reducir la latencia. Las tasas físicas máximas y los modos de red se desarrollan en el [Bloque IV, tema 6, apartado 7.1](../bloque-04-sistemas-y-comunicaciones/tema-06.md#71-wi-fi).

<mark>Wi-Fi Direct permite la comunicación directa entre dispositivos compatibles sin un punto de acceso externo convencional.</mark>

#### 2.4.3. Otras conexiones inalámbricas

| Tecnología | Características |
| --- | --- |
| <mark>NFC (Near Field Communication)</mark> | <mark>Comunicación a muy corta distancia, identificación y establecimiento de intercambios.</mark> |
| <mark>Infrarrojos</mark> | <mark>Comunicación óptica de corto alcance, generalmente condicionada por la alineación.</mark> |

## 3. Administración de periféricos

### 3.1. Detección, instalación y controladores

<mark><u>Controlador de dispositivo</u> (driver): software que permite al SO comunicarse con el hardware; integrado, de fabricante o de clase normalizada.</mark>

Conexión → identificación → controlador compatible (instalar si falta) → asignación de recursos y configuración → prueba de funcionamiento. Sin controlador compatible o con fallo persistente, el dispositivo puede no quedar operativo.

<mark>Plug and Play (PnP): detección, configuración y asignación automática de recursos; no garantiza controlador ni todas las funciones.</mark>

| Tarea | Actuación |
| --- | --- |
| Inventario | Identificar tipo, fabricante, modelo, conexión y estado. |
| Instalación | Incorporar un controlador compatible y autorizado cuando sea necesario. |
| Configuración | Seleccionar parámetros de funcionamiento y permisos. |
| Diagnóstico | Comprobar conexión, alimentación, registros y estado del dispositivo. |
| Mantenimiento | Aplicar actualizaciones autorizadas y conservar la configuración necesaria. |
| Retirada | Liberar recursos y desconectar de forma segura. |

Diagnóstico: conexión y alimentación → detección → controlador → recursos y permisos → aplicación y registros.

Retirada segura: completar escrituras pendientes de caché y desmontar el volumen.

#### 3.1.1. Herramientas de administración de hardware y periféricos

| Sistema | Herramienta | Función |
| --- | --- | --- |
| <mark>Windows</mark> | <mark>Administrador de dispositivos (`devmgmt.msc`)</mark> | <mark>Muestra los dispositivos detectados, su estado y el controlador asociado. Permite administrar dispositivos y controladores.</mark> |
| <mark>Windows</mark> | <mark>Información del sistema (`msinfo32`)</mark> | <mark>Reúne datos del hardware, los componentes del sistema y el entorno de software.</mark> |
| <mark>Windows</mark> | <mark>`pnputil /enum-devices`</mark> | <mark>Enumera los dispositivos Plug and Play. La opción `/connected` filtra los conectados.</mark> |
| <mark>Windows</mark> | <mark>Visor de eventos (`eventvwr.msc`)</mark> | <mark>Consulta los registros de Windows, incluido el registro Sistema para investigar avisos y errores.</mark> |
| macOS | Información del Sistema y `system_profiler` | Generan un informe de hardware y software, desde la aplicación gráfica o desde Terminal. El informe incluye hardware instalado y conectado. |
| macOS | Consola | Permite consultar y filtrar los mensajes de registro, incluidos errores y eventos del sistema. |
| macOS | Utilidad de Discos | Muestra las unidades y sus volúmenes. Primera Ayuda permite comprobar la estructura del almacenamiento y reparar ciertos errores. |
| macOS | Diagnóstico Apple | Ejecuta pruebas para identificar problemas en componentes internos del Mac. |
| <mark>Linux</mark> | <mark>`lsusb`</mark> | <mark>Enumera dispositivos USB detectados.</mark> |
| <mark>Linux</mark> | <mark>`lspci`</mark> | <mark>Enumera dispositivos PCI y PCIe.</mark> |
| <mark>Linux</mark> | <mark>`lsmod`</mark> | <mark>Lista los módulos del núcleo cargados en ese momento.</mark> |
| <mark>Linux</mark> | <mark>`dmesg`</mark> | <mark>Muestra mensajes del núcleo, según los permisos del usuario.</mark> |

En Linux, los controladores pueden integrarse en el núcleo o cargarse como módulos. `lsmod` permite comprobar los controladores cargados como módulos.

### 3.2. Controlador físico e interacción con la CPU

<mark>Controlador físico: circuitos de comunicación. Driver: software que los utiliza. Registros del controlador:</mark>

| Registro | Función |
| --- | --- |
| <mark>Datos</mark> | <mark>Transfiere información entre el dispositivo y el sistema.</mark> |
| <mark>Estado</mark> | <mark>Indica disponibilidad, errores y otras condiciones.</mark> |
| <mark>Control</mark> | <mark>Recibe órdenes de configuración y operación.</mark> |

MMIO (Memory-Mapped I/O) asigna los registros del dispositivo a direcciones de memoria. La E/S por puertos utiliza un espacio de direcciones separado, con instrucciones IN y OUT en x86.

IRQ (Interrupt Request): aviso al procesador. PIC (Programmable Interrupt Controller): controlador clásico; APIC (Advanced Programmable Interrupt Controller): controlador avanzado. MSI (Message Signaled Interrupts) y MSI-X (MSI Extended): señalización de interrupciones mediante mensajes en PCIe. <mark>El vector selecciona la ISR (Interrupt Service Routine), rutina del núcleo o driver, no el driver completo.</mark>

**Atención de una interrupción de dispositivo**

```mermaid
---
config:
  theme: base
  htmlLabels: false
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
  block:
    padding: 16
---
block
    columns 3
    A["Evento del periférico"] B["Controlador físico<br/>IRQ o MSI"] C["Mecanismo de<br/>interrupciones"]
    space:2 D["CPU acepta la interrupción<br/>y guarda el contexto"]
    space:2 E["Selecciona el vector<br/>y ejecuta la ISR"]
    space:2 F["Atiende el evento<br/>y reconoce la interrupción"]
    space:2 G["Restaura el contexto<br/>o planifica otra tarea"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F,G detalle;
    style A color:#C00000,font-weight:bold,stroke-width:1.5px;
    style B color:#174A9C,font-weight:bold;
    style C color:#174A9C,font-weight:bold;
    style D color:#174A9C,font-weight:bold;
    style E color:#174A9C,font-weight:bold;
```

Las excepciones están asociadas a la ejecución de una instrucción, por ejemplo, una división por cero. Las interrupciones externas se originan fuera de ese flujo de instrucciones. Las interrupciones de software pueden solicitar servicios al sistema operativo.

**Transferencia mediante acceso directo a memoria (DMA)**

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
    A["CPU y driver"] -.->|"Configuran transferencia"| B["Controlador DMA<br/>o dispositivo con DMA"]
    C["Periférico"] <-->|"Datos"| B
    B <-->|"Datos"| D[("Memoria principal<br/>Búfer de transferencia")]
    B -.->|"Aviso de finalización"| A
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B categoria;
    class C,D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

La CPU configura DMA y coordina protección y coherencia. Una interrupción puede notificar el final.

### 3.3. Caching, buffering y spooling

| Técnica | Finalidad |
| --- | --- |
| <mark>Caching</mark> | <mark>Conserva copias de información para acelerar accesos posteriores.</mark> |
| <mark>Buffering</mark> | <mark>Utiliza memoria intermedia para compensar diferencias de velocidad o tamaño entre productores y consumidores.</mark> |
| <mark>Spooling</mark> | <mark>Almacena trabajos pendientes para organizarlos y atenderlos mediante un recurso compartido.</mark> |

<mark>Spooling: cola de trabajos, posiblemente persistente. Un buffer no es necesariamente caché ni cola.</mark>

## 4. Elementos de impresión

### 4.1. Impresoras y tecnologías de impresión

<mark>Una <u>impresora</u> transforma información digital en una representación física.</mark>

| Tecnología | Funcionamiento |
| --- | --- |
| <mark>Matricial</mark> | <mark>Agujas impactan sobre una cinta entintada y forman puntos.</mark> |
| <mark>Margarita</mark> | <mark>Un elemento con caracteres golpea una cinta; tecnología histórica.</mark> |
| <mark>Inyección de tinta</mark> | <mark>Expulsa gotas microscópicas de tinta sobre el soporte.</mark> |
| <mark>Láser y LED</mark> | <mark>Forman una imagen electrostática, transfieren tóner y lo fijan al papel.</mark> |
| <mark>Térmica directa</mark> | <mark>El calor oscurece un soporte termosensible.</mark> |
| <mark>Transferencia térmica</mark> | <mark>El calor transfiere material desde una cinta al soporte.</mark> |
| <mark>Sublimación térmica</mark> | <mark>Transfiere colorante mediante calor; frecuente en impresión fotográfica.</mark> |

<mark>Impacto: formularios autocopiativos. No impacto: sin golpe directo. Inyección: cabezales térmicos o piezoeléctricos. LED: matriz de emisores, en lugar de barrido láser.</mark>

Plotter: planos y gráficos de gran formato (instrumento de dibujo tradicional o impresión moderna). Impresión 3D: fabricación aditiva desde un modelo digital.

#### 4.1.1. Impresión 3D

FDM (Fused Deposition Modeling) y FFF (Fused Filament Fabrication): extrusión termoplástica (PLA, ABS, TPU). STL: superficies trianguladas; 3MF: datos adicionales de fabricación; VRML: escenas 3D. Slicer: divide en capas y genera instrucciones (G-code). SLA (estereolitografía): solidifica resina con luz; SLS (sinterizado selectivo por láser): une polvo.

### 4.2. Funcionamiento de una impresora láser

<mark>Electrofotografía: la exposición a la luz modifica la carga del fotoconductor; el tóner forma la imagen y se transfiere al papel.</mark>

![Vista esquemática del tambor fotoconductor, carga, exposición láser, tóner, transferencia al papel y fijación mediante fusor.](../../recursos/imagenes/impresora-laser-mecanismo.svg)

<mark>Carga → exposición (imagen electrostática latente) → revelado con tóner → transferencia al papel → fijación mediante fusor. Limpieza del fotoconductor antes de repetir el ciclo.</mark>

Fusor: fija tóner al papel mediante calor y presión. Limpieza del fotoconductor: prepara otro ciclo. Cartucho, tambor y fusor son distintos; algunos diseños integran cartucho y tambor.

### 4.3. Características y consumibles

| Magnitud | Significado |
| --- | --- |
| <mark>DPI (dots per inch)</mark> | <mark>Puntos de impresión por pulgada; resolución del dispositivo.</mark> |
| <mark>PPM (pages per minute)</mark> | <mark>Páginas impresas por minuto, según condiciones de medida.</mark> |
| <mark>CPS (characters per second)</mark> | <mark>Caracteres por segundo, habitual en impresoras matriciales.</mark> |
| <mark>CPM (characters per minute)</mark> | <mark>Caracteres por minuto, utilizado en algunos equipos de caracteres.</mark> |
| <mark>LPM (lines per minute)</mark> | <mark>Líneas por minuto, utilizado en impresoras de línea.</mark> |
| Tiempo de primera página | Tiempo transcurrido hasta obtener la primera hoja. |
| <mark>Dúplex</mark> | <mark>Impresión por ambas caras, automática o manual.</mark> |
| Ciclo de trabajo | Volumen de impresión de referencia especificado por el fabricante. |

<mark>Coste/página: consumibles, rendimiento, cobertura, mantenimiento y soporte. PPM no determina todo el tiempo de impresión.</mark>

CMYK (cian, magenta, amarillo, negro): síntesis sustractiva de impresión. RGB: aditiva en monitores. Perfiles de color: reducen diferencias entre captura, visualización e impresión.

### 4.4. Lenguajes de impresión y gestión de trabajos

<mark>PDL (Page Description Language): PostScript (Adobe) y determinadas versiones de PCL (HP). PDF: ISO 32000; OpenXPS: ECMA-388. DVI (DeVice Independent): salida de TeX, distinta de la interfaz de vídeo DVI.</mark>

| Lenguaje o formato | Función |
| --- | --- |
| <mark>PCL (Printer Command Language)</mark> | <mark>Familia de lenguajes de control y descripción de impresión.</mark> |
| <mark>PostScript</mark> | <mark>Lenguaje de descripción de páginas, independiente en gran medida del dispositivo.</mark> |
| <mark>PDF</mark> | <mark>Formato de documento que algunos dispositivos y servicios pueden procesar directamente.</mark> |
| <mark>XPS</mark> | <mark>Formato de representación de páginas utilizado en determinados entornos Windows.</mark> |
| <mark>Raster</mark> | <mark>Representación de la página como matriz de píxeles para el dispositivo.</mark> |

<u>Spooler</u>: gestiona la cola sin bloquear la aplicación. Rasterización: convierte la descripción de página en imagen de impresión (cliente, servidor o impresora).

Aplicación → sistema de impresión → cola/spooler → controlador o filtros (PDL o raster) → transporte USB/red → impresora; retorno de estado al sistema de impresión.

Cola: trabajos y estados; cancelar no detiene siempre páginas ya almacenadas. Servidor de impresión: centraliza colas, permisos y acceso.

### 4.5. Impresión local y en red

| Protocolo o mecanismo | Función |
| --- | --- |
| <mark>USB</mark> | <mark>Conexión local con el equipo que administra el trabajo.</mark> |
| <mark>IPP (Internet Printing Protocol)</mark> | <mark>Protocolo de impresión sobre HTTP; permite enviar y consultar trabajos y capacidades. Puerto habitual 631.</mark> |
| <mark>IPPS</mark> | <mark>Uso de IPP mediante transporte protegido con TLS.</mark> |
| <mark>LPR/LPD</mark> | <mark>Modelo tradicional de envío y recepción de trabajos; puerto habitual TCP 515.</mark> |
| <mark>RAW/JetDirect</mark> | <mark>Envío directo de datos al dispositivo, habitualmente TCP 9100.</mark> |
| <mark>SMB</mark> | <mark>Compartición de impresoras y acceso a servicios de impresión en redes compatibles.</mark> |

<mark>IPP Everywhere: impresión interoperable sin drivers específicos. Descubrimiento: DNS-SD (DNS Service Discovery), mDNS (multicast DNS). SNMP (Simple Network Management Protocol): estados, contadores y alertas, no transporte de documentos.</mark>

Windows: servicio de cola de impresión. Unix/Linux: CUPS (Common UNIX Printing System), basado en IPP. Administración: permisos, colas, atascos, errores, consumibles y protección de trabajos.

## 5. Elementos de digitalización

### 5.1. Escáneres y captura de documentos

<mark><u>Escáner</u>: convierte información física en imagen digital mediante iluminación, sensor y conversión analógico-digital.</mark>

Captura: iluminación y óptica → sensor CCD/CIS → conversión analógico-digital → procesamiento (orientación y contraste) → imagen TIFF/PNG/JPEG o documento PDF. OCR opcional: texto reconocido o capa de texto.

| Tipo | Características |
| --- | --- |
| <mark>Plano</mark> | <mark>Original situado sobre una superficie de cristal.</mark> |
| <mark>De alimentación de hojas</mark> | <mark>Transporta automáticamente documentos a través del mecanismo de captura.</mark> |
| <mark>De mano o portátil</mark> | <mark>Captura mediante desplazamiento del dispositivo o del documento.</mark> |
| De tambor | Tecnología especializada de alta calidad basada en un tambor giratorio. |
| De película | Diseñado para negativos y transparencias. |
| <mark>Multifunción</mark> | <mark>Integra escaneado, impresión y, según modelo, otras funciones.</mark> |

<mark>ADF (Automatic Document Feeder): alimentador automático para lotes. Dúplex: ambas caras por inversión o sensores separados.</mark>

![Corte esquemático de un escáner plano con original, cristal, iluminación, trayectoria óptica, sensor, conversión ADC y carro móvil.](../../recursos/imagenes/escaner-plano-captura.svg)

<mark>Escáner cenital o planetario: captura superior de libros y originales frágiles, sin alimentador; puede incorporar cuna y cristal con control de presión.</mark>

### 5.2. Sensores y parámetros de digitalización

| Sensor | Características |
| --- | --- |
| <mark>CCD (Charge-Coupled Device)</mark> | <mark>Convierte la luz en carga eléctrica y utiliza una cadena de lectura; en escáneres suele asociarse a un sistema óptico.</mark> |
| <mark>CIS (Contact Image Sensor)</mark> | <mark>Sensor próximo al original, con óptica e iluminación compactas.</mark> |
| <mark>CMOS</mark> | <mark>Sensor semiconductor de captura utilizado ampliamente en cámaras y otros dispositivos de imagen.</mark> |

| Parámetro | Significado |
| --- | --- |
| <mark>Resolución óptica</mark> | <mark>Muestras físicas capturadas por pulgada; determina el detalle real de captura.</mark> |
| <mark>Resolución interpolada</mark> | <mark>Aumento mediante cálculo de muestras; no recupera detalle óptico no capturado.</mark> |
| <mark>Profundidad de bits</mark> | <mark>Número de bits utilizados para representar cada muestra o canal.</mark> |
| <mark>Velocidad de captura</mark> | <mark>Páginas o imágenes por minuto, según modo y condiciones.</mark> |
| <mark>Rango dinámico</mark> | <mark>Diferencias de luminosidad que el dispositivo puede registrar.</mark> |

<mark>DPI: resolución de captura; PPI: densidad de píxeles. Resolución según tamaño, detalle y finalidad.</mark>

| Modo de captura | Profundidad habitual | Valores representables |
| --- | --- | --- |
| <mark>Bitonal</mark> | <mark>1 bit por píxel</mark> | <mark>Dos niveles (blanco y negro).</mark> |
| <mark>Escala de grises</mark> | <mark>8 bits por píxel</mark> | <mark>256 niveles de gris.</mark> |
| <mark>RGB (color)</mark> | <mark>24 bits por píxel</mark> | <mark>16 777 216 combinaciones.</mark> |

<mark>Tamaño ideal (B) = ancho × alto (píxeles) × bits/píxel / 8</mark>. Ejemplo: 8 × 10 pulgadas a 300 ppp → 2 400 × 3 000 píxeles; RGB 24 bits: 21 600 000 B (21,6 MB); grises 8 bits: 7 200 000 B (7,2 MB), sin metadatos ni relleno. <mark>Duplicar ppp en ambos ejes cuadruplica píxeles y tamaño a igual profundidad</mark>.

### 5.3. Formatos, tratamiento y reconocimiento

<mark>TIFF (según compresión) y PNG: sin pérdidas; JPEG: fotografía; PDF: documentos paginados; PDF/A: conservación.</mark>

Tratamiento: recorte, rotación, corrección de inclinación, ruido y contraste. Formato y compresión según calidad necesaria.

OCR (Optical Character Recognition): caracteres → texto procesable o capa textual. ICR (Intelligent Character Recognition): ciertas escrituras manuscritas. OMR (Optical Mark Recognition): marcas en formularios. Requieren comprobar posibles errores.

Digitalizar un documento no basta para que la imagen obtenida tenga la condición de copia auténtica administrativa.

### 5.4. Conectividad y administración de escáneres

| Interfaz o arquitectura | Función |
| --- | --- |
| <mark>TWAIN</mark> | <mark>Estándar de comunicación entre aplicaciones y dispositivos de adquisición de imágenes.</mark> |
| <mark>WIA (Windows Image Acquisition)</mark> | <mark>Arquitectura de adquisición de imágenes de Windows.</mark> |
| <mark>ISIS (Image and Scanner Interface Specification)</mark> | <mark>Interfaz para adquisición de imágenes, utilizada en digitalización documental.</mark> |
| <mark>SANE (Scanner Access Now Easy)</mark> | <mark>Interfaz de acceso a dispositivos de digitalización en sistemas Unix y compatibles.</mark> |
| <mark>Escaneado en red</mark> | <mark>Adquisición a través de servicios y protocolos compatibles, como eSCL.</mark> |

<mark>Administración: detección, drivers, perfiles, resolución, formato, destino y calidad. En multifunción, compatibilidad de impresión ≠ escaneado.</mark>

### 5.5. Otros dispositivos de captura

| Dispositivo | Función |
| --- | --- |
| Cámara digital y webcam | Capturan imágenes y vídeo mediante sensores. |
| Lector de códigos de barras | Interpreta códigos lineales o bidimensionales compatibles. |
| Lector de tarjetas | Lee información codificada en tarjetas magnéticas, chips o memorias. |
| Lector RFID | Intercambia información por radiofrecuencia con etiquetas compatibles. |
| Sensor biométrico | Captura rasgos físicos o de comportamiento para su tratamiento. |
| Digitalizador de audio | Convierte señales de audio analógicas en muestras digitales. |

<mark>QR: matriz bidimensional y corrección de errores. RFID: no exige visión directa de etiqueta; NFC: campo cercano. El tratamiento de datos biométricos debe respetar las garantías de protección de datos aplicables a su finalidad.</mark>

## 6. Elementos de almacenamiento

### 6.1. Conceptos y clasificación

<mark><u>Almacenamiento secundario</u>: conservación persistente de datos; se clasifica por soporte, lectura/escritura, capacidad y acceso.</mark>

| Soporte | Tecnología | Acceso |
| --- | --- | --- |
| <mark>HDD</mark> | <mark>Magnética, platos giratorios.</mark> | <mark>Directo por bloques.</mark> |
| <mark>SSD</mark> | <mark>Electrónica, normalmente flash NAND.</mark> | <mark>Directo por bloques.</mark> |
| <mark>Unidad USB y tarjeta SD</mark> | <mark>Memoria flash.</mark> | <mark>Directo por bloques.</mark> |
| <mark>Disco óptico</mark> | <mark>Lectura y escritura mediante láser.</mark> | <mark>Directo, según formato.</mark> |
| <mark>Cinta magnética</mark> | <mark>Grabación sobre cinta.</mark> | <mark>Principalmente secuencial.</mark> |

Acceso directo: localizar bloques sin recorrer los anteriores; no implica latencia uniforme.

| Magnitud | Significado |
| --- | --- |
| <mark>Capacidad</mark> | <mark>Cantidad de información almacenable.</mark> |
| <mark>Latencia</mark> | <mark>Tiempo de respuesta de una operación.</mark> |
| <mark>Rendimiento secuencial</mark> | <mark>Datos transferidos por segundo en posiciones consecutivas.</mark> |
| <mark>IOPS</mark> | <mark>Operaciones de entrada/salida por segundo.</mark> |
| <mark>Resistencia de escritura</mark> | <mark>Cantidad de escrituras soportada según las condiciones especificadas.</mark> |

Rendimiento según operación, bloque, profundidad de cola y tecnología.

### 6.2. Discos duros magnéticos (HDD)

<mark>HDD (Hard Disk Drive): platos magnéticos, motor, cabezales de lectura/escritura y actuador.</mark>

![Vista superior de un HDD: plato, pistas concéntricas, sector, eje, cabezal, brazo y actuador.](../../recursos/imagenes/disco-duro-anatomia.svg)

Controlador electrónico: dirige motor y actuador, gestiona lectura/escritura y presenta bloques lógicos LBA al host.

- Pista: circunferencia de grabación situada en una superficie.
- Sector: unidad física de almacenamiento en una pista.
- <mark>Cilindro: conjunto de pistas situadas a un mismo radio en las superficies del disco, según la geometría clásica.</mark>
- Bloque lógico: unidad direccionable que presenta el dispositivo al sistema.

Clúster: unidad de asignación del sistema de archivos (uno o varios sectores). CHS (Cylinder-Head-Sector): cilindro, cabezal, sector. LBA (Logical Block Addressing): bloques lineales, sin exponer geometría física.

512e: sector físico 4 096 B, lógico 512 B. 4Kn: ambos de 4 096 B. La mala alineación puede exigir operaciones adicionales.

<mark>Acceso HDD: búsqueda + latencia rotacional + transferencia + retardos del controlador. Latencia rotacional media ideal (s) = 30 / rpm; a 7 200 rpm ≈ 4,17 ms.</mark>

| Técnica | Características |
| --- | --- |
| <mark>CMR</mark> | <mark>Grabación magnética convencional con pistas no solapadas.</mark> |
| <mark>SMR</mark> | <mark>Pistas parcialmente solapadas para aumentar densidad; determinadas reescrituras pueden exigir reorganización.</mark> |

S.M.A.R.T. (Self-Monitoring, Analysis and Reporting Technology): diagnóstico de la unidad; atributos y umbrales específicos, sin predecir todos los fallos.

### 6.3. Unidades de estado sólido (SSD)

<mark>SSD (Solid-State Drive): sin partes móviles; normalmente NAND, controlador y circuitos auxiliares. NAND: escritura por páginas, borrado por bloques de páginas.</mark>

| Tipo de celda | Bits por celda | Característica general |
| --- | --- | --- |
| <mark>SLC</mark> | <mark>1</mark> | <mark>Mayor margen de niveles de tensión.</mark> |
| <mark>MLC</mark> | <mark>2, en el uso comercial habitual.</mark> | <mark>Mayor densidad que SLC.</mark> |
| <mark>TLC</mark> | <mark>3</mark> | <mark>Aumenta la capacidad por celda.</mark> |
| <mark>QLC</mark> | <mark>4</mark> | <mark>Mayor densidad por celda.</mark> |

n bits/celda requieren 2ⁿ estados; resistencia, velocidad y fiabilidad dependen también del diseño, controlador y uso.

El controlador traduce bloques lógicos del host, gestiona NAND y aplica corrección de errores.

Cuando el sistema vuelve a escribir en una misma dirección lógica, el SSD puede colocar los datos en otra página física. La capa de traducción (FTL, Flash Translation Layer) mantiene esa correspondencia. El equilibrado de desgaste (wear leveling) reparte los ciclos de borrado; la recogida de basura (garbage collection) mueve las páginas que siguen siendo válidas y borra bloques para recuperar espacio.

<mark>TRIM en ATA y la desasignación en NVMe informan al SSD de qué bloques lógicos ya no se necesitan; no implican un borrado físico inmediato. El sobreaprovisionamiento reserva capacidad para tareas internas.</mark>

TBW (Terabytes Written): volumen de escritura. DWPD (Drive Writes Per Day): escrituras completas de la unidad por día durante un periodo. Dependen de garantía, carga y especificaciones.

| Característica | HDD | SSD |
| --- | --- | --- |
| <mark>Latencia de acceso</mark> | <mark>Condicionada por la mecánica.</mark> | <mark>Generalmente menor.</mark> |
| <mark>Rendimiento aleatorio</mark> | <mark>Limitado por búsqueda y giro.</mark> | <mark>Generalmente superior.</mark> |
| <mark>Resistencia a golpes en funcionamiento</mark> | <mark>Sensible a impactos mecánicos.</mark> | <mark>Sin cabezales ni platos móviles.</mark> |
| <mark>Desgaste</mark> | <mark>Componentes mecánicos y electrónicos.</mark> | <mark>Ciclos de escritura y borrado, entre otros factores.</mark> |

![SSD con controlador y chips NAND; ampliación de un bloque de borrado dividido en páginas de escritura.](../../recursos/imagenes/ssd-nand-paginas.svg)

### 6.4. Soportes ópticos, cintas y memorias extraíbles

#### 6.4.1. Discos ópticos

| Formato | Capacidad nominal habitual | Características |
| --- | --- | --- |
| <mark>CD</mark> | <mark>650 o 700 MB.</mark> | <mark>Disco óptico de primera generación de uso general.</mark> |
| <mark>DVD</mark> | <mark>4,7 GB en una capa; 8,5 GB en doble capa, una cara.</mark> | <mark>Mayor densidad que CD.</mark> |
| <mark>Blu-ray</mark> | <mark>25 GB en una capa; 50 GB en doble capa.</mark> | <mark>Láser de menor longitud de onda.</mark> |
| <mark>BDXL</mark> | <mark>100 o 128 GB según número de capas y tipo.</mark> | <mark>Variante de mayor capacidad.</mark> |

ROM: solo lectura; R: una grabación; RW/RE: regrabables. DVD-R y DVD+R son estándares distintos; compatibilidad según soporte y lector.

| Formato lógico | Aplicación |
| --- | --- |
| <mark>ISO 9660 (ECMA-119)</mark> | <mark>Organización de volúmenes y archivos de CD-ROM.</mark> |
| Joliet | Extensión que permite nombres de archivo largos y caracteres Unicode. |
| Rock Ridge | Extensiones para atributos y nombres propios de sistemas Unix. |
| <mark>UDF (Universal Disk Format)</mark> | <mark>Formato de sistema de archivos utilizado en diversos soportes ópticos.</mark> |
| <mark>El Torito</mark> | <mark>Especificación de arranque desde CD-ROM compatible.</mark> |

HVD (Holographic Versatile Disc): almacenamiento holográfico experimental, distinto de Blu-ray.

#### 6.4.2. Cintas magnéticas

LTO (Linear Tape-Open): cintas de acceso secuencial para archivo y copias. Capacidad nativa ≠ comprimida, dependiente de los datos.

| Generación LTO | Capacidad nativa | Capacidad nominal comprimida |
| --- | ---: | ---: |
| LTO-3 | 400 GB | 800 GB |
| LTO-4 | 800 GB | 1,6 TB |
| LTO-5 | 1,5 TB | 3 TB |
| LTO-6 | 2,5 TB | 6,25 TB |

Compresión nominal: LTO-3–5, 2:1; LTO-6, 2,5:1. Valores históricos, no garantizados ni reglas de compatibilidad.

Bibliotecas: selección robotizada de cartuchos. Los cartuchos extraídos permiten conservación desconectada.

#### 6.4.3. Memorias flash extraíbles

USB y tarjetas: flash y controlador. Capacidad SD independiente del tamaño físico (SD/microSD) y clase de velocidad.

| Tipo | Intervalo de capacidad |
| --- | --- |
| <mark>SD (SDSC)</mark> | <mark>Hasta 2 GB.</mark> |
| <mark>SDHC</mark> | <mark>Más de 2 GB hasta 32 GB.</mark> |
| <mark>SDXC</mark> | <mark>Más de 32 GB hasta 2 TB.</mark> |
| <mark>SDUC</mark> | <mark>Más de 2 TB hasta 128 TB.</mark> |

Escritura secuencial mínima (MB/s): C2/4/6/10 = 2/4/6/10; U1/U3 = 10/30; V6/10/30/60/90 = 6/10/30/60/90. A1/A2: rendimiento de aplicaciones, incluidas operaciones aleatorias.

| Clase | Lectura aleatoria mínima | Escritura aleatoria mínima | Escritura secuencial mínima |
| --- | --- | --- | --- |
| A1 | 1 500 IOPS | 500 IOPS | 10 MB/s |
| A2 | 4 000 IOPS | 2 000 IOPS | 10 MB/s |

Valores según estándar; A2 requiere soporte del host. Compatibilidad: capacidad, interfaz, sistema de archivos y lector.

### 6.5. Interfaces y protocolos de almacenamiento

| Interfaz | Características |
| --- | --- |
| <mark>PATA/IDE</mark> | <mark>Interfaz paralela ATA histórica.</mark> |
| <mark>SCSI</mark> | <mark>Familia de comandos e interfaces, con implementaciones paralelas históricas.</mark> |
| <mark>SATA</mark> | <mark>Interfaz serie ATA para unidades HDD y SSD.</mark> |
| <mark>SAS (Serial Attached SCSI)</mark> | <mark>Interconexión serie basada en comandos SCSI; frecuente en servidores.</mark> |
| <mark>PCIe</mark> | <mark>Enlace utilizado habitualmente por los SSD NVMe en PC.</mark> |
| <mark>USB</mark> | <mark>Conexión de unidades externas y lectores.</mark> |

<mark>SATA de 1,5, 3 y 6 Gbit/s permite tasas nominales de datos de 150, 300 y 600 MB/s respectivamente, tras la codificación 8b/10b y antes de otras sobrecargas. AHCI (Advanced Host Controller Interface) define una interfaz de programación del controlador SATA.</mark>

NVMe (Non-Volatile Memory Express): acceso eficiente a memoria no volátil, múltiples colas; normalmente PCIe en PC. NVMe over Fabrics: transportes de red. Rendimiento según generación, carriles, dispositivo y carga.

M.2: formato físico, no protocolo; SATA o PCIe/NVMe según módulo y ranura. 2280 = 22 × 80 mm. Compatibilidad: formato, llaves, interfaz y protocolo.

SAS: enlaces punto a punto y expansores; generaciones de 3, 6 y 12 Gbit/s; 24G SAS (SAS-4): señalización de 22,5 Gbit/s. SCSI paralelo estrecho/ancho: 8/16 identificadores incluido controlador, no límite de SAS.

<mark>USB: BOT (Bulk-Only Transport), transporte tradicional de órdenes; UAS/UASP (USB Attached SCSI/Protocol), varias órdenes pendientes y menor sobrecarga con soporte de unidad, adaptador y sistema. No define generación ni velocidad USB.</mark>

mSATA: SATA en módulos compactos. U.2: conexión SSD PCIe/NVMe de servidor; hot plug según plataforma. M.2 NVMe suele usar hasta cuatro carriles PCIe, no exigidos por NVMe.

### 6.6. Administración de unidades, particiones y volúmenes

<mark>Organización lógica: particiones, volúmenes y sistemas de archivos.</mark>

Dispositivo → tabla MBR/GPT → particiones → sistemas de archivos → directorios y archivos.

Volúmenes lógicos, RAID y gestores pueden combinar espacios de varios dispositivos.

| Esquema | Características |
| --- | --- |
| <mark>MBR</mark> | <mark>Cuatro entradas de partición primaria; una puede corresponder a una partición extendida con particiones lógicas.</mark> |
| <mark>GPT</mark> | <mark>Identificadores GUID, tablas primaria y de respaldo y comprobaciones de integridad.</mark> |

<mark>MBR: 32 bits × sectores lógicos de 512 B → 2 TiB direccionables. GPT: mayor espacio y número de particiones según implementación.</mark>

Sistemas de archivos: FAT32/exFAT en extraíbles, NTFS en Windows, ext4 en Linux, APFS en Apple. Selección según compatibilidad, tamaño, permisos e integridad.

Formateo: crea estructuras de archivos, no garantiza borrado seguro. Montaje: hace accesible el volumen.

| Herramienta | Función |
| --- | --- |
| <mark>`diskmgmt.msc` (Windows)</mark> | <mark>Administración gráfica de discos, particiones y volúmenes.</mark> |
| <mark>`diskpart` (Windows)</mark> | <mark>Administración de almacenamiento mediante comandos.</mark> |
| <mark>`df` (Linux)</mark> | <mark>Espacio utilizado y disponible en sistemas de archivos montados.</mark> |
| <mark>`mount` y `umount` (Linux)</mark> | <mark>Montaje y desmontaje de sistemas de archivos.</mark> |

En Linux, la [consulta y administración de discos](../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos) permite identificar el dispositivo y comprobar su sistema de archivos. Inicialización, eliminación de particiones y formateo pueden destruir datos; requieren identificar dispositivo, permisos y copias.

### 6.7. Almacenamiento local y compartido

| Arquitectura | Características |
| --- | --- |
| <mark>DAS (Direct Attached Storage)</mark> | <mark>Almacenamiento conectado directamente a un equipo.</mark> |
| <mark>NAS (Network Attached Storage)</mark> | <mark>Servicio de almacenamiento accesible mediante archivos a través de la red.</mark> |
| <mark>SAN (Storage Area Network)</mark> | <mark>Infraestructura de almacenamiento que habitualmente proporciona acceso por bloques a los servidores.</mark> |

**Acceso directo, por archivos y por bloques**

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
    A["Equipo o servidor"] --- B["DAS<br/>Conexión directa"]
    A --- C["NAS<br/>Acceso por archivos"]
    A --- D["SAN<br/>Acceso por bloques"]
    B <-->|"SATA, SAS, USB o PCIe"| E[("Unidad local")]
    C <-->|"SMB o NFS"| F["Servidor NAS"]
    F --- I[("Unidades de almacenamiento")]
    D <-->|"FC o iSCSI"| G[("Almacenamiento compartido<br/>Volúmenes de bloques")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,F categoria;
    class E,G,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>SMB/NFS: archivos compartidos. iSCSI: comandos SCSI sobre TCP/IP. Fibre Channel: interconexión SAN.</mark>

### 6.8. Conservación, disponibilidad y diagnóstico

<mark>Administración: capacidad, temperatura, errores, estado y rendimiento; S.M.A.R.T. y registros. Ausencia de alertas ≠ integridad garantizada.</mark>

Snapshot: estado puntual, posiblemente dependiente del origen. Backup: datos recuperables con política de retención y restauración, distinto de RAID.

Protección: cifrado, permisos, retirada y eliminación seguras frente a pérdida, acceso y deterioro.

## 7. Sistemas RAID

<mark>Una matriz <u>RAID</u> (Redundant Array of Independent Disks) agrupa varios discos físicos en una unidad lógica.</mark> Puede gestionarla el sistema operativo por software o una controladora dedicada. Cada nivel determina cómo se reparten los datos y qué averías admite el conjunto. La <u>redundancia</u> permite recuperar bloques perdidos gracias a copias de los datos o a información de paridad.

Un <u>bloque</u> es un fragmento de datos. Una <u>banda</u> reúne los bloques que ocupan la misma posición relativa en distintos discos. Cada fila de bloques de los esquemas de reparto representa una banda.

En las fórmulas, **n** es el número de discos activos y **C** es la capacidad de cada disco si todos son iguales. Con tamaños distintos, las configuraciones convencionales suelen usar la capacidad del disco más pequeño como C. La capacidad útil teórica excluye metadatos y discos de reserva.

### 7.1. RAID 0 y RAID 1

- <mark>**RAID 0 (reparto por bandas).**</mark> Divide los datos en bloques y los <mark>reparte entre los discos (*striping*)</mark>, que pueden leer o escribir en paralelo. <mark>Cada bloque se guarda una sola vez</mark>. Requiere <mark>**2 discos** como mínimo</mark> y <mark>**cualquier fallo de disco** deja inaccesible el conjunto</mark>. La capacidad útil es <mark>**n × C**</mark>.
- <mark>**RAID 1 (espejo).**</mark> Escribe los <mark>mismos bloques en todos los discos del espejo (*mirroring*)</mark>. Requiere <mark>**2 discos** como mínimo</mark> y admite <mark>**hasta n − 1 fallos** si cada disco contiene una copia completa</mark>. La <mark>capacidad útil es **C**</mark>.

<mark>Con dos discos de 2 TB, RAID 0 ofrece **4 TB** porque ambos guardan bloques distintos. RAID 1 ofrece **2 TB** porque ambos guardan los mismos bloques.</mark>

**RAID 0. Reparto de cuatro bloques entre dos discos**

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
    A["RAID 0<br/>Distribución sin redundancia"]
    subgraph S1 ["Disco 1"]
        D1[("Unidad 1")]
        D1 ~~~ B1_1["A1"]
        B1_1 ~~~ B1_2["A3"]
    end
    A --> D1
    style S1 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S2 ["Disco 2"]
        D2[("Unidad 2")]
        D2 ~~~ B2_1["A2"]
        B2_1 ~~~ B2_2["A4"]
    end
    A --> D2
    style S2 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class D1,D2 categoria;
    class B1_1,B1_2,B2_1,B2_2 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**RAID 1. Dos discos con los mismos bloques**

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
    A["RAID 1<br/>Espejo de los mismos datos"]
    subgraph S1 ["Disco 1"]
        D1[("Unidad 1")]
        D1 ~~~ B1_1["A1"]
        B1_1 ~~~ B1_2["A2"]
        B1_2 ~~~ B1_3["A3"]
        B1_3 ~~~ B1_4["A4"]
    end
    A --> D1
    style S1 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S2 ["Disco 2"]
        D2[("Unidad 2")]
        D2 ~~~ B2_1["A1"]
        B2_1 ~~~ B2_2["A2"]
        B2_2 ~~~ B2_3["A3"]
        B2_3 ~~~ B2_4["A4"]
    end
    A --> D2
    style S2 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class D1,D2 categoria;
    class B1_1,B1_2,B1_3,B1_4,B2_1,B2_2,B2_3,B2_4 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 7.2. RAID 2 y RAID 3

Estos niveles históricos reparten la información en unidades pequeñas. Los discos de datos trabajan de forma coordinada para atender cada operación de lectura o escritura.

- <mark>**RAID 2 (reparto por bits).** Distribuye los bits entre los discos de datos y usa discos de control con códigos de Hamming para detectar y corregir errores.</mark> El número de discos de control depende del código empleado. La capacidad útil se obtiene sumando el espacio aprovechable de los discos de datos.
- <mark>**RAID 3 (reparto por bytes).**</mark> Distribuye los bytes entre los discos de datos y guarda en un <mark>**disco dedicado** la <u>paridad</u></mark>, información calculada a partir de los datos que permite reconstruir lo que se pierde. <mark>Requiere **3 discos** como mínimo y tolera **1 fallo de disco**</mark>. La <mark>capacidad útil es **(n − 1) × C**</mark>.

En el ejemplo de RAID 2, cuatro bits de datos (d1 a d4) y tres bits de control Hamming (h1 a h3) forman una banda. Cada disco guarda un bit de esa banda.

**RAID 2. Reparto de bits de datos y de control**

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
    A["RAID 2"]
    subgraph S ["Una banda"]
        direction TB
        subgraph DATA ["Discos de datos"]
            direction LR
            D1[("Disco 1<br/>Bit d1")] ~~~ D2[("Disco 2<br/>Bit d2")]
            D2 ~~~ D3[("Disco 3<br/>Bit d3")]
            D3 ~~~ D4[("Disco 4<br/>Bit d4")]
        end
        subgraph ECC ["Discos de control Hamming"]
            direction LR
            D5[("Disco 5<br/>Bit h1")] ~~~ D6[("Disco 6<br/>Bit h2")]
            D6 ~~~ D7[("Disco 7<br/>Bit h3")]
        end
        DATA ~~~ ECC
    end
    A --- S
    style S fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    style DATA fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    style ECC fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class D1,D2,D3,D4,D5,D6,D7 detalle;
    linkStyle 6 stroke:#000000,stroke-width:1px;
```

En el ejemplo de RAID 3, A1 y A2 son los bytes de datos de la primera banda y P(A) es su byte de paridad. B1, B2 y P(B) forman la segunda banda.

**RAID 3. Reparto por bytes y disco de paridad dedicado**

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
    A["RAID 3<br/>Reparto por bytes"]
    A --- D1[("Disco 1<br/>Datos")]
    A --- D2[("Disco 2<br/>Datos")]
    A --- D3[("Disco 3<br/>Paridad")]
    D1 ~~~ B1_1["A1"]
    B1_1 ~~~ B1_2["B1"]
    D2 ~~~ B2_1["A2"]
    B2_1 ~~~ B2_2["B2"]
    D3 ~~~ B3_1["P(A)"]
    B3_1 ~~~ B3_2["P(B)"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class D1,D2,D3,B3_1,B3_2 categoria;
    class B1_1,B1_2,B2_1,B2_2 detalle;
    linkStyle 0,1,2 stroke:#000000,stroke-width:1px;
```

### 7.3. RAID 4, RAID 5 y RAID 6

<mark>Estos niveles reparten los datos por bloques. En un conjunto sano, se pueden leer bloques situados en discos distintos de forma independiente.</mark>

- <mark>**RAID 4 (paridad dedicada).** Todos los bloques de paridad se guardan en **un mismo disco**</mark>. Actualizar siempre esa unidad <mark>puede limitar el rendimiento de escritura</mark>. <mark>Requiere **3 discos** como mínimo y tolera **1 fallo de disco**</mark>. La <mark>capacidad útil es **(n − 1) × C**</mark>.
- <mark>**RAID 5 (paridad distribuida).**</mark> Cada banda contiene <mark>**un bloque de paridad** y su posición cambia de disco entre bandas</mark>. En total, la paridad ocupa el equivalente a un disco. Requiere <mark>**3 discos** como mínimo</mark> y tolera <mark>**1 fallo de disco**</mark>. La capacidad útil es <mark>**(n − 1) × C**</mark>.
- <mark>**RAID 6 (doble paridad distribuida).**</mark> Cada banda contiene <mark>**dos bloques de paridad**</mark>, representados como P y Q. Se calculan de forma distinta y se reparten entre los discos. Requiere <mark>**4 discos** como mínimo</mark> y tolera <mark>**2 fallos de disco cualesquiera**</mark>. La capacidad útil es <mark>**(n − 2) × C**</mark>.

<mark>Con cuatro discos de 2 TB, RAID 4 y RAID 5 ofrecen **6 TB**, ya que reservan el equivalente a un disco para la paridad. RAID 6 ofrece **4 TB**, porque reserva el equivalente a dos.</mark>

**RAID 4. Paridad guardada siempre en el mismo disco**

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
    A["RAID 4<br/>Paridad dedicada"]
    subgraph S1 ["Disco 1"]
        D1[("Unidad 1")]
        D1 ~~~ B1_1["A1"]
        B1_1 ~~~ B1_2["B1"]
        B1_2 ~~~ B1_3["C1"]
    end
    A --> D1
    style S1 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S2 ["Disco 2"]
        D2[("Unidad 2")]
        D2 ~~~ B2_1["A2"]
        B2_1 ~~~ B2_2["B2"]
        B2_2 ~~~ B2_3["C2"]
    end
    A --> D2
    style S2 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S3 ["Disco de paridad"]
        D3[("Unidad 3")]
        D3 ~~~ B3_1["P(A)"]
        B3_1 ~~~ B3_2["P(B)"]
        B3_2 ~~~ B3_3["P(C)"]
    end
    A --> D3
    style S3 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class D1,D2,D3,B3_1,B3_2,B3_3 categoria;
    class B1_1,B1_2,B1_3,B2_1,B2_2,B2_3 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**RAID 5. Posición de la paridad en tres bandas sucesivas**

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
    A["RAID 5<br/>Una paridad por banda"]
    subgraph S1 ["Disco 1"]
        D1[("Unidad 1")]
        D1 ~~~ B1_1["A1"]
        B1_1 ~~~ B1_2["B1"]
        B1_2 ~~~ B1_3["P(C)"]
    end
    A --> D1
    style S1 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S2 ["Disco 2"]
        D2[("Unidad 2")]
        D2 ~~~ B2_1["A2"]
        B2_1 ~~~ B2_2["P(B)"]
        B2_2 ~~~ B2_3["C1"]
    end
    A --> D2
    style S2 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S3 ["Disco 3"]
        D3[("Unidad 3")]
        D3 ~~~ B3_1["P(A)"]
        B3_1 ~~~ B3_2["B2"]
        B3_2 ~~~ B3_3["C2"]
    end
    A --> D3
    style S3 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class D1,B1_3,D2,B2_2,D3,B3_1 categoria;
    class B1_1,B1_2,B2_1,B2_3,B3_2,B3_3 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

En la primera banda de RAID 5, los discos tienen A1, A2 y su paridad P(A). La operación XOR (OR exclusivo) da 0 si los bits comparados son iguales y 1 si son distintos. Por ejemplo, si A1 es `1010` y A2 es `1100`, se obtiene `1010 XOR 1100 = 0110`. Si falla el disco que guarda A2, se reconstruye con A1 y P(A) mediante `1010 XOR 0110 = 1100`.

**RAID 6. Dos bloques de paridad por banda**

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
    A["RAID 6<br/>Dos paridades por banda"]
    subgraph S1 ["Disco 1"]
        D1[("Unidad 1")]
        D1 ~~~ B1_1["A1"]
        B1_1 ~~~ B1_2["B1"]
        B1_2 ~~~ B1_3["P(C)"]
        B1_3 ~~~ B1_4["Q(D)"]
    end
    A --> D1
    style S1 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S2 ["Disco 2"]
        D2[("Unidad 2")]
        D2 ~~~ B2_1["A2"]
        B2_1 ~~~ B2_2["P(B)"]
        B2_2 ~~~ B2_3["Q(C)"]
        B2_3 ~~~ B2_4["D1"]
    end
    A --> D2
    style S2 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S3 ["Disco 3"]
        D3[("Unidad 3")]
        D3 ~~~ B3_1["P(A)"]
        B3_1 ~~~ B3_2["Q(B)"]
        B3_2 ~~~ B3_3["C1"]
        B3_3 ~~~ B3_4["D2"]
    end
    A --> D3
    style S3 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S4 ["Disco 4"]
        D4[("Unidad 4")]
        D4 ~~~ B4_1["Q(A)"]
        B4_1 ~~~ B4_2["B2"]
        B4_2 ~~~ B4_3["C2"]
        B4_3 ~~~ B4_4["P(D)"]
    end
    A --> D4
    style S4 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class D1,B1_3,B1_4,D2,B2_2,B2_3,D3,B3_1,B3_2,D4,B4_1,B4_4 categoria;
    class B1_1,B1_2,B2_1,B2_4,B3_3,B3_4,B4_2,B4_3 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 7.4. RAID anidados (RAID 0+1 y RAID 1+0)

Estos niveles <mark>combinan el reparto de RAID 0 con el espejo de RAID 1</mark>. En las configuraciones convencionales de dos grupos equivalentes o de parejas, requieren <mark>**un mínimo de 4 discos**, usan un número par de discos</mark> y tienen una <mark>capacidad útil de **n × C / 2**</mark>.

- <mark>**RAID 0+1 (espejo de conjuntos con reparto).**</mark> Primero se forman <mark>dos grupos RAID 0</mark>. Después, <mark>un grupo guarda una copia completa del otro</mark>. El <mark>fallo de un disco deja inservible su grupo</mark>. El conjunto sigue funcionando <mark>mientras el otro grupo permanezca íntegro</mark>.
- <mark>**RAID 1+0 (RAID 10, reparto entre espejos).**</mark> Primero se forman <mark>parejas RAID 1</mark>. Después, <mark>los bloques se reparten entre las parejas</mark>. El conjunto puede perder <mark>**un disco por pareja**</mark>. <mark>Si pierde ambos discos de una misma pareja, se queda sin los bloques de ese espejo</mark>.

Con los discos 1 y 2 en el primer grupo y los discos 3 y 4 en el segundo, el fallo de los discos **1 y 3** deja inutilizables los dos grupos de RAID 0+1. En RAID 1+0, ese mismo fallo deja operativo un disco de cada pareja y el conjunto sigue funcionando. Si fallan los discos **1 y 2**, RAID 1+0 pierde una pareja completa.

**RAID 0+1. Espejo de dos grupos RAID 0**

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
    A["RAID 0+1<br/>Duplicación (RAID 1)"]
    A -->|"Copia completa"| G1["Conjunto 1<br/>RAID 0"]
    A -->|"Copia completa"| G2["Conjunto 2<br/>RAID 0"]
    subgraph S1 ["Disco 1"]
        D1[("Unidad 1")]
        D1 ~~~ B1_1["A1"]
        B1_1 ~~~ B1_2["A3"]
    end
    G1 --> D1
    style S1 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S2 ["Disco 2"]
        D2[("Unidad 2")]
        D2 ~~~ B2_1["A2"]
        B2_1 ~~~ B2_2["A4"]
    end
    G1 --> D2
    style S2 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S3 ["Disco 3"]
        D3[("Unidad 3")]
        D3 ~~~ B3_1["A1"]
        B3_1 ~~~ B3_2["A3"]
    end
    G2 --> D3
    style S3 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S4 ["Disco 4"]
        D4[("Unidad 4")]
        D4 ~~~ B4_1["A2"]
        B4_1 ~~~ B4_2["A4"]
    end
    G2 --> D4
    style S4 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class G1,G2,D1,D2,D3,D4 categoria;
    class B1_1,B1_2,B2_1,B2_2,B3_1,B3_2,B4_1,B4_2 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**RAID 1+0. Reparto entre dos espejos RAID 1**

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
    A["RAID 1+0<br/>Distribución (RAID 0)"]
    A -->|"A1, A3"| G1["Espejo 1<br/>RAID 1"]
    A -->|"A2, A4"| G2["Espejo 2<br/>RAID 1"]
    subgraph S1 ["Disco 1"]
        D1[("Unidad 1")]
        D1 ~~~ B1_1["A1"]
        B1_1 ~~~ B1_2["A3"]
    end
    G1 --> D1
    style S1 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S2 ["Disco 2"]
        D2[("Unidad 2")]
        D2 ~~~ B2_1["A1"]
        B2_1 ~~~ B2_2["A3"]
    end
    G1 --> D2
    style S2 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S3 ["Disco 3"]
        D3[("Unidad 3")]
        D3 ~~~ B3_1["A2"]
        B3_1 ~~~ B3_2["A4"]
    end
    G2 --> D3
    style S3 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    subgraph S4 ["Disco 4"]
        D4[("Unidad 4")]
        D4 ~~~ B4_1["A2"]
        B4_1 ~~~ B4_2["A4"]
    end
    G2 --> D4
    style S4 fill:#FFFFFF,stroke:#000000,stroke-width:1px,color:#174A9C;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class G1,G2,D1,D2,D3,D4 categoria;
    class B1_1,B1_2,B2_1,B2_2,B3_1,B3_2,B4_1,B4_2 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 7.5. Discos independientes y concatenados (JBOD)

<mark><u>JBOD</u> (Just a Bunch of Disks) puede designar discos que el sistema ve por separado o un volumen que concatena sus capacidades</mark>, colocando el espacio de un disco a continuación del de otro. En ambos casos se utiliza la <mark>capacidad completa, sin duplicación ni paridad</mark>.

Al concatenar discos de 120 y 320 GB, se obtiene un volumen de **440 GB**. Con esos mismos discos, RAID 0 convencional ofrece **240 GB** y RAID 1 ofrece **120 GB**. La avería de un disco puede dejar inaccesible todo el volumen concatenado. Si los discos se presentan por separado, la avería afecta a la unidad que falla.

### 7.6. Reconstrucción tras el fallo de un disco

<mark>Un RAID funciona en <u>estado degradado</u> si sigue prestando servicio después de perder uno o más discos dentro de la tolerancia del nivel. Si dispone de un <u>disco de reserva</u> (hot spare), puede incorporarlo automáticamente en lugar del disco averiado.</mark> El disco de reserva aporta espacio para reconstruir los bloques perdidos a partir del espejo o de la paridad cuando se produce el fallo. Mientras está en reserva, queda fuera de la capacidad útil.

La reconstrucción consume recursos y el conjunto tiene menos margen frente a nuevos fallos hasta completarla. La redundancia mantiene el servicio ante determinadas averías. Una copia de seguridad permite recuperar archivos borrados, corrompidos o cifrados por ransomware, o recuperar los datos si se pierde todo el conjunto.

## 8. Elementos de visualización

### 8.1. Características de las pantallas

<mark>Pantalla: representación visual de señales de imagen. Píxel: unidad espacial, habitualmente con subpíxeles de color.</mark>

| Magnitud | Significado |
| --- | --- |
| <mark>Resolución</mark> | <mark>Cantidad de píxeles horizontales y verticales.</mark> |
| <mark>Tamaño</mark> | <mark>Longitud de la diagonal, habitualmente en pulgadas.</mark> |
| <mark>Relación de aspecto</mark> | <mark>Proporción entre anchura y altura.</mark> |
| <mark>Densidad (PPI)</mark> | <mark>Píxeles por pulgada.</mark> |
| <mark>Frecuencia de refresco</mark> | <mark>Veces por segundo que se actualiza la imagen de pantalla, en Hz.</mark> |
| <mark>Tiempo de respuesta</mark> | <mark>Tiempo de transición de los píxeles, normalmente en ms.</mark> |
| Luminancia | Intensidad luminosa por superficie, en cd/m². |
| Contraste | Relación entre niveles de luminancia claros y oscuros en condiciones definidas. |

<mark>PPI = √(anchura² + altura²) / diagonal en pulgadas (dimensiones en píxeles). Ejemplo: 1 920 × 1 080, 24 pulgadas ≈ 91,8 PPI. Igual resolución no implica igual densidad.</mark>

Refresco (Hz) ≠ FPS de la aplicación. Tiempo de respuesta del píxel ≠ latencia total de entrada.

### 8.2. Resoluciones y representación del color

| Denominación habitual | Resolución en píxeles |
| --- | --- |
| VGA | 640 × 480. |
| SVGA | 800 × 600. |
| XGA | 1 024 × 768. |
| <mark>HD (720p)</mark> | <mark>1 280 × 720.</mark> |
| <mark>Full HD (1080p)</mark> | <mark>1 920 × 1 080.</mark> |
| <mark>DCI 2K</mark> | <mark>2 048 × 1 080.</mark> |
| <mark>QHD</mark> | <mark>2 560 × 1 440.</mark> |
| <mark>UHD 4K</mark> | <mark>3 840 × 2 160.</mark> |
| <mark>UHD 8K</mark> | <mark>7 680 × 4 320.</mark> |

<mark>UHD 4K ≠ DCI 4K (4 096 × 2 160). Las denominaciones comerciales pueden variar en relación de aspecto.</mark>

Profundidad: bits por canal o píxel. True Color: RGB 24 bits (8/canal), 2²⁴ = 16 777 216 colores. Deep Color: 30 bits (10/canal, 2³⁰) o 36 bits (12/canal). Mayor profundidad ≠ mayor brillo.

<u>CIELAB</u> es un espacio de color independiente del dispositivo. Representa la claridad y dos componentes cromáticas. Sirve de referencia para comparar colores entre captura, pantalla e impresión.

HDR (High Dynamic Range): mayor rango de luminancia; requiere contenido, procesamiento, interfaz y pantalla compatibles. No depende solo de profundidad ni espacio de color.

Progresivo (p): todas las líneas; entrelazado (i): campos alternos pares/impares. Ejemplo: 1080p y 1080i. CRT raster: recorrido de líneas; vectorial histórico: trazos directos.

### 8.3. Tecnologías de visualización

| Tecnología | Principio |
| --- | --- |
| <mark>CRT (Cathode Ray Tube)</mark> | <mark>Haz de electrones que excita una superficie de fósforo.</mark> |
| <mark>LCD (Liquid Crystal Display)</mark> | <mark>Cristales líquidos modulan la luz de una fuente de iluminación.</mark> |
| <mark>OLED (Organic Light-Emitting Diode)</mark> | <mark>Los elementos emisores orgánicos generan su propia luz.</mark> |
| <mark>Plasma</mark> | <mark>Celdas de gas excitado generan radiación que activa fósforos.</mark> |
| <mark>MicroLED</mark> | <mark>Diodos emisores microscópicos, autoemisivos.</mark> |
| <mark>Tinta electrónica</mark> | <mark>Partículas pigmentadas u otros mecanismos de visualización reflectiva; útil para imágenes estáticas.</mark> |

<mark>LCD: retroiluminación LED o Mini LED (zonas menores, no autoemisivo). QLED comercial: normalmente LCD retroiluminado con puntos cuánticos.</mark>

| Panel LCD | Característica general |
| --- | --- |
| <mark>TN (Twisted Nematic)</mark> | <mark>Transiciones rápidas en numerosos modelos; ángulos de visión más limitados.</mark> |
| <mark>IPS (In-Plane Switching)</mark> | <mark>Buenos ángulos de visión y consistencia de color.</mark> |
| <mark>VA (Vertical Alignment)</mark> | <mark>Contraste nativo frecuentemente superior al de TN e IPS.</mark> |

Propiedades según diseño. OLED: negros profundos, posible retención/desgaste diferencial. Proyectores: LCD, DLP (Digital Light Processing) y otros; luminancia según luz, tamaño y entorno.

![Capas conceptuales de LCD con retroiluminación y OLED con píxeles emisivos.](../../recursos/imagenes/pantallas-lcd-oled.svg)

### 8.4. Interfaces de vídeo

| Interfaz o modo | Características |
| --- | --- |
| <mark>VGA</mark> | <mark>Señal de vídeo analógica.</mark> |
| <mark>DVI</mark> | <mark>Interfaz digital (DVI-D), analógica (DVI-A) o combinada (DVI-I).</mark> |
| <mark>HDMI</mark> | <mark>Transporte digital de vídeo y audio; prestaciones según versión y modo.</mark> |
| <mark>DisplayPort</mark> | <mark>Interfaz digital de vídeo y audio. MST (Multi-Stream Transport) permite usar una salida para varias pantallas mediante un concentrador o una conexión en cadena, con equipos compatibles.</mark> |
| <mark>DisplayPort Alternate Mode</mark> | <mark>Permite transmitir DisplayPort por un conector USB Type-C compatible con ese modo.</mark> |
| <mark>Thunderbolt</mark> | <mark>Puede transportar vídeo y datos a través de interfaces compatibles.</mark> |

<mark>EDID (Extended Display Identification Data): comunica características y modos admitidos. Caudal necesario según resolución, frecuencia, color y compresión.</mark>

DSC (Display Stream Compression): compresión visualmente sin pérdida según especificación. Refresco variable: adapta Hz a fotogramas con soporte de ambos extremos.

| Interfaz o generación | Tasa nominal máxima del enlace |
| --- | --- |
| HDMI 1.4 | 10,2 Gbit/s. |
| HDMI 2.0 | 18 Gbit/s. |
| HDMI 2.1 | 48 Gbit/s. |
| HDMI 2.2 | 96 Gbit/s. |
| DisplayPort 1.2 (HBR2) | 21,6 Gbit/s en cuatro carriles. |
| DisplayPort 1.4 (HBR3) | 32,4 Gbit/s en cuatro carriles. |
| DisplayPort 2.0/2.1 (UHBR20) | 80 Gbit/s en cuatro carriles. |

Tasas nominales, no caudal útil. HDMI 2.2: hasta 12K a 120 Hz y 16K a 60 Hz según condiciones. Modos según fuente, pantalla, cable, profundidad de color, submuestreo y compresión.

![Formas de VGA, DVI-D de doble enlace, HDMI tipo A y DisplayPort, vistas frontales esquemáticas.](../../recursos/imagenes/conectores-video-formas.svg)

### 8.5. Configuración y pantallas táctiles

<mark>Configuración: resolución nativa, refresco, orientación, escala, perfiles de color y multimonitor. Duplicación: mismo contenido; extensión: amplía escritorio.</mark>

Las pantallas táctiles integran un dispositivo de salida con un sistema de captura de posición.

| Tecnología | Funcionamiento |
| --- | --- |
| <mark>Resistiva</mark> | <mark>Detecta el contacto entre capas conductoras al aplicar presión.</mark> |
| <mark>Capacitiva</mark> | <mark>Detecta alteraciones del campo eléctrico; puede admitir multitáctil.</mark> |
| <mark>Infrarroja</mark> | <mark>Detecta la interrupción de haces luminosos.</mark> |
| <mark>Lápiz digital activo</mark> | <mark>Interactúa con un digitalizador compatible y puede detectar presión e inclinación.</mark> |

Calibración, accesibilidad y brillo según usuario y entorno. Captura táctil independiente de la tecnología de imagen.

## 9. Elementos de videoconferencia

### 9.1. Componentes y funcionamiento

<mark><u>Videoconferencia</u>: comunicación audiovisual interactiva en tiempo real mediante captura, procesamiento, red y reproducción.</mark>

| Elemento | Función |
| --- | --- |
| Webcam o cámara PTZ (Pan, Tilt, Zoom) | Captura vídeo; PTZ permite orientar y ampliar la imagen. |
| Micrófono individual o array de micrófonos | Captura voz; un array permite técnicas de direccionamiento acústico. |
| Altavoces o auriculares | Reproducen el sonido recibido. |
| Pantalla o proyector | Presenta el vídeo y el contenido compartido. |
| Códec de audio y vídeo | Codifica y decodifica los flujos, normalmente con compresión. |
| Terminal de sala o aplicación cliente | Gestiona sesión, dispositivos, codificación y recepción. |
| Red y servicio de conferencia | Interconectan participantes y gestionan la distribución de flujos. |

**Flujo audiovisual de una videoconferencia**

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
    A["Cámara y micrófono"] --> B["Terminal emisor<br/>Captura y codificación"]
    B --> C["Red y servicio<br/>Transporte multimedia"]
    C --> D["Terminal receptor<br/>Decodificación"]
    D --> E["Pantalla y altavoces"]
    F["Señalización y control"] -.-> B
    F -.-> D
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,F categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>USB: UVC (USB Video Class) y UAC (USB Audio Class). Salas: HDMI, IP y dispositivos integrados. AEC (cancelación de eco acústico): reduce retorno del sonido al micrófono, no ruido ambiental.</mark>

### 9.2. Arquitectura y protocolos

| Arquitectura | Funcionamiento |
| --- | --- |
| <mark>Punto a punto</mark> | <mark>Intercambio directo entre dos terminales.</mark> |
| <mark>Malla</mark> | <mark>Cada participante intercambia flujos con los demás; escala peor al aumentar participantes.</mark> |
| <mark>MCU (Multipoint Control Unit)</mark> | <mark>Mezcla o compone flujos multimedia en una unidad central.</mark> |
| <mark>SFU (Selective Forwarding Unit)</mark> | <mark>Reenvía selectivamente flujos, normalmente sin componerlos.</mark> |

| Tecnología | Función |
| --- | --- |
| <mark>SIP</mark> | <mark>Señalización de sesiones multimedia.</mark> |
| <mark>SDP</mark> | <mark>Describe características de los flujos negociados, incluidas direcciones y puertos de medios.</mark> |
| <mark>RTP / RTCP</mark> | <mark>Transporte multimedia en tiempo real y control asociado.</mark> |
| <mark>SRTP</mark> | <mark>Protección criptográfica de flujos RTP.</mark> |
| <mark>WebRTC</mark> | <mark>Conjunto de tecnologías para comunicación multimedia en tiempo real en navegadores y aplicaciones.</mark> |
| <mark>ICE / STUN / TURN</mark> | <mark>Facilitan conectividad y atravesar NAT; TURN puede retransmitir tráfico.</mark> |
| <mark>H.323</mark> | <mark>Familia de recomendaciones ITU-T para comunicaciones multimedia sobre redes de paquetes.</mark> |

<mark>Códecs de audio: Opus, G.711; vídeo: H.264/AVC, VP8, VP9, AV1 según soporte. Códec ≠ señalización.</mark>

### 9.3. Calidad, conectividad y administración

| Parámetro | Efecto |
| --- | --- |
| <mark>Resolución y fotogramas por segundo</mark> | <mark>Determinan detalle y fluidez del vídeo.</mark> |
| <mark>Bitrate</mark> | <mark>Tasa de datos; depende del códec, contenido y calidad elegida.</mark> |
| <mark>Latencia</mark> | <mark>Retardo que afecta a la interacción.</mark> |
| <mark>Jitter</mark> | <mark>Variación del retardo de paquetes.</mark> |
| <mark>Pérdida de paquetes</mark> | <mark>Puede degradar audio y vídeo.</mark> |
| <mark>Ancho de banda</mark> | <mark>Limita la capacidad de transmisión de flujos simultáneos.</mark> |

<mark>Calidad y bitrate adaptables a la red. Búfer de jitter: compensa variaciones de llegada, añade retardo. Resolución de cámara ≠ resolución garantizada de sesión.</mark>

Configuración: cámara, micrófono, altavoces, permisos, actualizaciones y conectividad. Seguridad: autenticación, acceso a reuniones, enlaces, cifrado en tránsito y permisos de grabación/pantalla. Cifrado extremo a extremo ≠ cliente-servidor; mezcla/grabación según arquitectura.

## Fuentes normativas y oficiales

- [Mopria Alliance — Especificación eSCL](https://mopria.org/specifications).
- [IETF — RFC 7143, iSCSI](https://datatracker.ietf.org/doc/html/rfc7143).
- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [USB Implementers Forum — USB 3.2](https://www.usb.org/usb-32-0).
- [USB Implementers Forum — USB4](https://usb.org/usb4).
- [USB Implementers Forum — USB Power Delivery](https://usb.org/usb-charger-pd).
- [USB Implementers Forum — Clases USB](https://usb.org/defined-class-codes).
- [USB Implementers Forum — Cables y conectores USB](https://usb.org/cable_connector).
- [USB Implementers Forum — Especificaciones HID](https://www.usb.org/hid).
- [USB Implementers Forum — Requisitos de conformidad y alimentación](https://compliance.usb.org/index.asp?UpdateFile=Policies).
- [Microsoft Learn — USB en Windows y protocolos de almacenamiento](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-faq--introductory-level).
- [Microsoft Learn — Inventario de dispositivos y controladores en Windows](https://learn.microsoft.com/es-es/windows-hardware/drivers/driversecurity/create-a-driver-inventory).
- [Microsoft Learn — Sintaxis de PnPUtil](https://learn.microsoft.com/es-es/windows-hardware/drivers/devtest/pnputil-command-syntax).
- [Microsoft Learn — Consulta de registros en el Visor de eventos](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/chkdsk#viewing-chkdsk-logs).
- [Linux Kernel — Kbuild y módulos integrados](https://docs.kernel.org/kbuild/kbuild.html#modules-builtin).
- [kmod — Manual de lsmod](https://man7.org/linux/man-pages/man8/lsmod.8.html).
- [Bluetooth SIG — Visión general de la tecnología Bluetooth](https://www.bluetooth.com/learn-about-Bluetooth/tech-overview/).
- [Bluetooth SIG — Historial de cambios de la especificación Bluetooth Core](https://www.bluetooth.com/wp-content/uploads/Files/Specification/HTML/Core_v7.0/out/en/architecture,-change-history,-and-conventions/core-specification-change-history.html).
- [Bluetooth SIG — Bluetooth Core 7.0 y High Data Throughput](https://www.bluetooth.com/bluetooth-core-7-0-feature-overview/).
- [Bluetooth SIG — Human Interface Device Profile](https://www.bluetooth.com/specifications/specs/human-interface-device-profile-1-0/).
- [Bluetooth SIG — HID over GATT Profile](https://www.bluetooth.com/specifications/specs/hid-over-gatt-profile-hogp/).
- [Cisco — Estándares IEEE 802.11 y bandas de Wi-Fi](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/technical-reference/wireless-rf-reference-guide.html).
- [Wi-Fi Alliance — Wi-Fi 6E y la banda de 6 GHz](https://www.globenewswire.com/news-release/2020/01/03/1965987/0/en/Wi-Fi-Alliance-brings-Wi-Fi-6-into-6-GHz.html).
- [Wi-Fi Alliance — Funciones de Wi-Fi CERTIFIED 7](https://www.globenewswire.com/news-release/2024/01/08/2805409/0/en/wi-fi-alliance-introduces-wi-fi-certified-7.html).
- [IEEE 802.11 — Proyecto P802.11bn de alta fiabilidad](https://www.ieee802.org/11/PARs/P802.11bn_PAR.pdf).
- [Apple — Conectores de iPhone 14 y iPhone 15](https://www.apple.com/es/iphone/compare/?modelList=iphone-15%2Ciphone-15-pro%2Ciphone-14).
- [Apple — Conectores FireWire](https://help.apple.com/logicpro/mac/9.1.6/en/logicpro/usermanual/chapter_2_section_2.html).
- [Apple — Información del Sistema del Mac](https://support.apple.com/es-es/guide/mac-help/syspr35536/mac).
- [macOS — Manual de system_profiler](https://manp.gs/mac/8/system_profiler).
- [Apple — Mensajes de registro en Consola](https://support.apple.com/es-es/guide/console/cnsl1012/mac).
- [Apple — Primera Ayuda en Utilidad de Discos](https://support.apple.com/es-es/102611).
- [Apple — Diagnóstico Apple](https://support.apple.com/es-es/102550).
- [Epson — Conexiones de impresoras por puerto paralelo y USB](https://files.support.epson.com/htmldocs/sc87__/sc87__ug6/notes.htm).
- [Printer Working Group — IPP Everywhere](https://www.pwg.org/ipp/everywhere.html).
- [Printer Working Group — Internet Printing Protocol](https://www.pwg.org/ipp/).
- [Printer Working Group — Internet Printing Protocol/2.x](https://ftp.pwg.org/pub/pwg/standards/std-ippbase23-20241108-5100.12.pdf).
- [OpenPrinting — CUPS](https://openprinting.github.io/cups/).
- [Microsoft Learn — Monitor de puerto estándar TCP/IP](https://learn.microsoft.com/es-es/troubleshoot/windows-server/printing/standard-port-monitor-for-tcpip).
- [NVM Express — Especificaciones NVMe](https://nvmexpress.org/specifications/).
- [Serial ATA International Organization — Especificación SATA, revisión 3.3](https://sata-io.org/system/files/specifications/SerialATA_Revision_3_3_Gold.pdf).
- [SD Association — Clases de capacidad](https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/).
- [SD Association — Clases de velocidad de grabación](https://www.sdcard.org/consumers/about-sd-memory-card-choices/speed-class-standards-for-video-recording/).
- [SD Association — Clases de rendimiento de aplicaciones](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/).
- [Microsoft Learn — Esquemas de partición GPT y MBR](https://learn.microsoft.com/es-es/windows-server/storage/disk-management/change-disk-partition-scheme).
- [Microsoft Learn — Discos básicos y dinámicos](https://learn.microsoft.com/en-us/windows/win32/fileio/basic-and-dynamic-disks).
- [IBM — Resumen de niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary).
- [Oracle Linux — Niveles de RAID por software](https://docs.oracle.com/en/operating-systems/oracle-linux/10/stordev/stordev-SoftwareRAIDLevels.html).
- [Universidad de California en Berkeley — A Case for Redundant Arrays of Inexpensive Disks (RAID)](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/CSD-87-391.html).
- [HDMI Licensing Administrator — Especificaciones HDMI](https://www.hdmi.org/spec/).
- [HDMI Licensing Administrator — Tipos de conector HDMI](https://www.hdmi.org/spec/passive).
- [VESA — Conectores DisplayPort y DisplayPort por USB Type-C](https://www.displayport.org/how-to-choose-a-displayport-cable-and-not-get-a-bad-one/).
- [Dell — Variantes de DVI](https://www.dell.com/en-us/shopping/dvi-adapters).
- [VESA — Display Compression Codecs](https://vesa.org/VESA%20Display%20Compression%20Codecs/).
- [TWAIN Working Group — Especificación TWAIN](https://twain.org/specification/).
- [Microsoft Learn — Windows Image Acquisition](https://learn.microsoft.com/es-es/windows-hardware/drivers/image/windows-image-acquisition-drivers).
- [SANE Project — Scanner Access Now Easy](http://www.sane-project.org/).
- [Intel — Tecnología Thunderbolt](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/overview.html).
- [ECMA International — ECMA-119, estructura de volúmenes y archivos de CD-ROM](https://ecma-international.org/publications-and-standards/standards/ecma-119/).
- [IBM — Capacidades de conjuntos RAID](https://www.ibm.com/docs/P9ESS/p9ebj/diskarraycapacities.htm).
- [HDMI Licensing Administrator — HDMI 2.2](https://www.hdmi.org/spec/hdmi2).
- [VESA — DisplayPort 2.1](https://vesa.org/featured-articles/vesa-releases-displayport-2-1-specification/).
- [VESA — Multi-Stream Transport en DisplayPort](https://www.vesa.org/wp-content/uploads/2010/12/DisplayPort-DevCon-Presentation-DP-1.2-Dec-2010-rev-2b.pdf#page=14).
- [CIE — Espacio de color CIELAB, ISO/CIE 11664-4:2019](https://www.cie.co.at/publications/colorimetry-part-4-cie-1976-lab-colour-space-1).
- [Library of Congress — Directrices para digitalización de conservación](https://www.loc.gov/preservation/resources/rt/guide/guid_dig.html).
- [IETF — RFC 3550, RTP](https://datatracker.ietf.org/doc/html/rfc3550).
- [IETF — RFC 3261, SIP](https://datatracker.ietf.org/doc/html/rfc3261).
- [W3C — WebRTC](https://www.w3.org/TR/webrtc/).
- [ITU-T — H.323](https://www.itu.int/rec/T-REC-H.323).
- [BOE: convenio de digitalización de fondos del Archivo General de Indias, requisitos técnicos](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-23804).
- [LTO Program — Technology](https://www.lto.org/technology/).
