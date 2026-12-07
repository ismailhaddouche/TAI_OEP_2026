# Tema 2. Periféricos: conectividad y administración. Elementos de impresión. Elementos de almacenamiento. Elementos de visualización y digitalización. Elementos de videoconferencia.

**Bloque II. Tecnología básica**

## 1. Periféricos

### 1.1. Concepto y clasificación

Un <u>periférico</u> permite intercambiar información, almacenarla o comunicarse con otros sistemas. Su clasificación depende de su función, no de su ubicación dentro o fuera del equipo.

| Tipo | Función | Ejemplos |
| --- | --- | --- |
| Entrada | Introducir datos e instrucciones. | Teclado, ratón, micrófono, escáner. |
| Salida | Presentar información procesada. | Monitor, impresora, altavoz. |
| Entrada/salida | Recibir y proporcionar información. | Pantalla táctil, dispositivo multifunción. |
| Almacenamiento | Leer o conservar información. | HDD, SSD, memoria USB, unidad óptica. |
| Comunicación | Intercambiar datos con otros equipos. | Adaptador de red, módem. |

Un dispositivo puede pertenecer a varias categorías.

### 1.2. Periféricos de entrada y salida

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

HID (Human Interface Device): clase USB de dispositivos de interacción, utilizada también en perfiles Bluetooth.

## 2. Conectividad de los periféricos

### 2.1. Interfaces, conectores y protocolos

<u>Interfaz</u>: características de comunicación. Conector: unión física. Protocolo: reglas de intercambio. Un mismo conector puede admitir varias interfaces y prestaciones.

| Interfaz | Características |
| --- | --- |
| RS-232 | Comunicación serie tradicional; habitual en terminales y equipos industriales. |
| Puerto paralelo (LPT) | Interfaz histórica de impresoras, basada en varias líneas de datos. |
| PS/2 | Interfaz serie con conector mini-DIN de seis contactos, empleada tradicionalmente para teclado y ratón. |
| USB | Bus serie de propósito general para datos y alimentación. |
| IEEE 1394 (FireWire) | Interfaz serie utilizada en equipos audiovisuales y almacenamiento de generaciones anteriores. |
| Thunderbolt | Interfaz de alta velocidad que integra transporte de datos y vídeo según la generación. |
| Ethernet | Conectividad de red cableada, frecuente en impresoras y almacenamiento compartido. |
| Bluetooth y Wi-Fi | Comunicación inalámbrica de corto alcance o mediante redes locales. |

Hot plug (conexión en caliente): conectar o desconectar sin apagar, con soporte de interfaz, dispositivo y sistema. No garantiza transferencias sin pérdida.

### 2.2. USB

<u>USB</u> (Universal Serial Bus): estrella jerárquica controlada por el host, con concentrador raíz y hubs intermedios.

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

| Clase USB | Función habitual |
| --- | --- |
| HID | Teclados, ratones y otros dispositivos de interacción. |
| Mass Storage | Unidades de almacenamiento con acceso a bloques. |
| Printer | Dispositivos de impresión. |
| Audio / Video | Dispositivos de sonido y captura de vídeo, respectivamente. |

Un dispositivo compuesto puede presentar varias interfaces de clases distintas.

#### 2.2.1. Generaciones y velocidades

| Especificación o modo | Tasa nominal máxima |
| --- | --- |
| USB 1.x Low-Speed | 1,5 Mbit/s. |
| USB 1.x Full-Speed | 12 Mbit/s. |
| USB 2.0 High-Speed | 480 Mbit/s. |
| USB 3.2 Gen 1 | 5 Gbit/s. |
| USB 3.2 Gen 2 | 10 Gbit/s. |
| USB 3.2 Gen 2×2 | 20 Gbit/s. |
| USB4 | Hasta 20 o 40 Gbit/s, según implementación. |
| USB4 Version 2.0 | Hasta 80 Gbit/s en modo simétrico. |

USB4 Version 2.0: modo asimétrico opcional 120/40 Gbit/s. Tasas nominales ≠ rendimiento útil. USB-IF emplea nombres comerciales como USB 5Gbps y USB 40Gbps.

USB 3.0 = USB 3.1 Gen 1 = USB 3.2 Gen 1 (5 Gbit/s). USB 3.1 Gen 2: 10 Gbit/s. Modo negociado según cable y extremos.

#### 2.2.2. Conectores y alimentación

| Conector | Uso habitual |
| --- | --- |
| USB Type-A | Conexión tradicional en el host o concentrador. |
| USB Type-B | Dispositivos como impresoras y escáneres. |
| Mini-USB y Micro-USB | Equipos portátiles de generaciones anteriores. |
| USB Type-C | Conector reversible para datos y alimentación; puede admitir otros protocolos. |

Lightning: conector reversible propietario de Apple para datos y carga, anterior a USB-C en iPhone (desde iPhone 15). No es intercambiable con USB-C. Type-C no garantiza USB4, vídeo ni potencia concreta.

| Denominación | Aspecto que identifica |
| --- | --- |
| USB Type-C | Forma del conector y características de conexión. |
| USB 2.0, USB 3.2, USB4 | Especificaciones de transferencia de datos. |
| USB Power Delivery (USB PD) | Negociación de potencia eléctrica entre equipos compatibles. |
| DisplayPort Alt Mode | Transporte de vídeo DisplayPort mediante un conector compatible. |
| Thunderbolt | Tecnología de conexión que integra datos y vídeo, según generación. |

Ejemplo: un cable Type-C USB 2.0 limita la conexión a ese modo aunque los extremos admitan USB4. Potencia, datos y vídeo dependen de puerto, cable y dispositivo.

Alimentación convencional de periférico configurado: USB 2.0, 500 mA a 5 V; USB 3.0, 900 mA a 5 V. No son máximos universales de carga.

USB PD (Power Delivery): negociación de tensión y corriente. SPR (Standard Power Range): hasta 100 W; EPR (Extended Power Range), desde USB PD 3.1: hasta 240 W con equipos y cables compatibles. Quick Charge es otra familia de carga rápida, con posible interoperabilidad. Longitud de cable según velocidad y características eléctricas.

![Siluetas frontales de conectores USB-A, USB-B, USB-C y Micro-USB B para distinguir su forma física.](../../recursos/imagenes/conectores-usb-formas.svg)

#### 2.2.3. Tipos de transferencia

| Tipo | Aplicación |
| --- | --- |
| Control | Configuración, enumeración y órdenes de control. |
| Bulk | Grandes volúmenes de datos sin reserva temporal; almacenamiento e impresión. |
| Interrupt | Transferencias periódicas de pequeña cantidad; teclado y ratón. |
| Isochronous | Flujos sensibles al tiempo, como audio y vídeo; sin garantía de retransmisión de cada error. |

Interrupt USB: transacciones programadas por el host, no interrupción hardware directa a la CPU.

#### 2.2.4. USB OTG y roles de los dispositivos

USB OTG (On-The-Go): permite a equipos como teléfonos actuar como host. USB-C permite negociar roles de datos y alimentación, que son independientes.

### 2.3. Thunderbolt y FireWire

Thunderbolt: enlace serie de datos y vídeo (PCIe y DisplayPort); permite bases de expansión y encadenamiento de dispositivos compatibles.

| Generación | Conector | Tasa nominal máxima |
| --- | --- | --- |
| Thunderbolt 1 | Mini DisplayPort | 10 Gbit/s por canal. |
| Thunderbolt 2 | Mini DisplayPort | 20 Gbit/s. |
| Thunderbolt 3 | USB Type-C | 40 Gbit/s. |
| Thunderbolt 4 | USB Type-C | 40 Gbit/s. |
| Thunderbolt 5 | USB Type-C | 80 Gbit/s por sentido; hasta 120 Gbit/s en un sentido con Bandwidth Boost. |

Thunderbolt 4 exige prestaciones mínimas superiores a Thunderbolt 3; Thunderbolt 5 se basa en USB4 Version 2.0. Requiere puerto y cable compatibles. HDMI y Ethernet pueden ofrecerse mediante adaptadores, no como protocolos nativos Thunderbolt.

FireWire (IEEE 1394): interfaz histórica con comunicación entre dispositivos y transferencias isócronas audiovisuales; 1394a hasta 400 Mbit/s, 1394b hasta 800 Mbit/s en modos habituales.

### 2.4. Bluetooth, Wi-Fi y otras conexiones inalámbricas

| Tecnología | Características |
| --- | --- |
| Bluetooth Classic (BR/EDR) | Comunicaciones de corto alcance, audio y perfiles de datos. |
| Bluetooth Low Energy (LE) | Comunicaciones optimizadas para bajo consumo y diferentes topologías; admite perfiles de interacción y audio compatibles. |
| Wi-Fi | Conexión mediante redes inalámbricas locales basadas en IEEE 802.11. |
| Wi-Fi Direct | Comunicación directa entre dispositivos compatibles sin un punto de acceso externo convencional. |
| NFC (Near Field Communication) | Comunicación a muy corta distancia, identificación y establecimiento de intercambios. |
| Infrarrojos | Comunicación óptica de corto alcance, generalmente condicionada por la alineación. |

Bluetooth: 2,4 GHz. Emparejamiento: relación entre dispositivos. Los perfiles y servicios dependen de la compatibilidad, no solo de la versión.

Ethernet y Wi-Fi son medios de acceso; no protocolos de impresión.

## 3. Administración de periféricos

### 3.1. Detección, instalación y controladores

<u>Controlador de dispositivo</u> (driver): software que permite al SO comunicarse con el hardware; integrado, de fabricante o de clase normalizada.

Conexión → identificación → controlador compatible (instalar si falta) → asignación de recursos y configuración → prueba de funcionamiento. Sin controlador compatible o con fallo persistente, el dispositivo puede no quedar operativo.

Plug and Play (PnP): detección, configuración y asignación automática de recursos; no garantiza controlador ni todas las funciones.

| Tarea | Actuación |
| --- | --- |
| Inventario | Identificar tipo, fabricante, modelo, conexión y estado. |
| Instalación | Incorporar un controlador compatible y autorizado cuando sea necesario. |
| Configuración | Seleccionar parámetros de funcionamiento y permisos. |
| Diagnóstico | Comprobar conexión, alimentación, registros y estado del dispositivo. |
| Mantenimiento | Aplicar actualizaciones autorizadas y conservar la configuración necesaria. |
| Retirada | Liberar recursos y desconectar de forma segura. |

En Linux, los drivers pueden integrarse en el núcleo o cargarse como módulos.

| Herramienta | Función |
| --- | --- |
| `devmgmt.msc` (Windows) | Administrador de dispositivos. |
| `lsusb` (Linux) | Información sobre dispositivos USB. |
| `lspci` (Linux) | Información sobre dispositivos PCI y PCIe. |
| `dmesg` (Linux) | Consulta de mensajes del núcleo, según los permisos del usuario. |

Diagnóstico: conexión y alimentación → detección → controlador → recursos y permisos → aplicación y registros.

Retirada segura: completar escrituras pendientes de caché y desmontar el volumen.

### 3.2. Controlador físico e interacción con la CPU

Controlador físico: circuitos de comunicación. Driver: software que los utiliza. Registros del controlador:

| Registro | Función |
| --- | --- |
| Datos | Transfiere información entre el dispositivo y el sistema. |
| Estado | Indica disponibilidad, errores y otras condiciones. |
| Control | Recibe órdenes de configuración y operación. |

MMIO (Memory-Mapped I/O) asigna los registros del dispositivo a direcciones de memoria. La E/S por puertos utiliza un espacio de direcciones separado, con instrucciones IN y OUT en x86.

IRQ (Interrupt Request): aviso al procesador. PIC (Programmable Interrupt Controller): controlador clásico; APIC (Advanced Programmable Interrupt Controller): controlador avanzado. MSI (Message Signaled Interrupts) y MSI-X (MSI Extended): señalización de interrupciones mediante mensajes en PCIe. El vector selecciona la ISR (Interrupt Service Routine), rutina del núcleo o driver, no el driver completo.

**Atención de una interrupción de dispositivo**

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
    A["Evento del periférico"] --> B["Controlador físico"]
    B -->|"IRQ o MSI"| C["Mecanismo de interrupciones"]
    C --> D["CPU acepta interrupción<br/>Conserva contexto necesario"]
    D --> E["Seleccionar vector<br/>y ejecutar ISR"]
    E --> F["Atender evento<br/>y reconocer interrupción"]
    F --> G["Restaurar contexto<br/>o planificar otra tarea"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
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
| Caching | Conserva copias de información para acelerar accesos posteriores. |
| Buffering | Utiliza memoria intermedia para compensar diferencias de velocidad o tamaño entre productores y consumidores. |
| Spooling | Almacena trabajos pendientes para organizarlos y atenderlos mediante un recurso compartido. |

Spooling: cola de trabajos, posiblemente persistente. Un buffer no es necesariamente caché ni cola.

## 4. Elementos de impresión

### 4.1. Impresoras y tecnologías de impresión

Una <u>impresora</u> transforma información digital en una representación física.

| Tecnología | Funcionamiento |
| --- | --- |
| Matricial | Agujas impactan sobre una cinta entintada y forman puntos. |
| Margarita | Un elemento con caracteres golpea una cinta; tecnología histórica. |
| Inyección de tinta | Expulsa gotas microscópicas de tinta sobre el soporte. |
| Láser y LED | Forman una imagen electrostática, transfieren tóner y lo fijan al papel. |
| Térmica directa | El calor oscurece un soporte termosensible. |
| Transferencia térmica | El calor transfiere material desde una cinta al soporte. |
| Sublimación térmica | Transfiere colorante mediante calor; frecuente en impresión fotográfica. |

Impacto: formularios autocopiativos. No impacto: sin golpe directo. Inyección: cabezales térmicos o piezoeléctricos. LED: matriz de emisores, en lugar de barrido láser.

Plotter: planos y gráficos de gran formato (instrumento de dibujo tradicional o impresión moderna). Impresión 3D: fabricación aditiva desde un modelo digital.

#### 4.1.1. Impresión 3D

FDM (Fused Deposition Modeling) y FFF (Fused Filament Fabrication): extrusión termoplástica (PLA, ABS, TPU). STL: superficies trianguladas; 3MF: datos adicionales de fabricación; VRML: escenas 3D. Slicer: divide en capas y genera instrucciones (G-code). SLA (estereolitografía): solidifica resina con luz; SLS (sinterizado selectivo por láser): une polvo.

### 4.2. Funcionamiento de una impresora láser

Electrofotografía: la exposición a la luz modifica la carga del fotoconductor; el tóner forma la imagen y se transfiere al papel.

![Vista esquemática del tambor fotoconductor, carga, exposición láser, tóner, transferencia al papel y fijación mediante fusor.](../../recursos/imagenes/impresora-laser-mecanismo.svg)

Carga → exposición (imagen electrostática latente) → revelado con tóner → transferencia al papel → fijación mediante fusor. Limpieza del fotoconductor antes de repetir el ciclo.

Fusor: fija tóner al papel mediante calor y presión. Limpieza del fotoconductor: prepara otro ciclo. Cartucho, tambor y fusor son distintos; algunos diseños integran cartucho y tambor.

### 4.3. Características y consumibles

| Magnitud | Significado |
| --- | --- |
| DPI (dots per inch) | Puntos de impresión por pulgada; resolución del dispositivo. |
| PPM (pages per minute) | Páginas impresas por minuto, según condiciones de medida. |
| CPS (characters per second) | Caracteres por segundo, habitual en impresoras matriciales. |
| CPM (characters per minute) | Caracteres por minuto, utilizado en algunos equipos de caracteres. |
| LPM (lines per minute) | Líneas por minuto, utilizado en impresoras de línea. |
| Tiempo de primera página | Tiempo transcurrido hasta obtener la primera hoja. |
| Dúplex | Impresión por ambas caras, automática o manual. |
| Ciclo de trabajo | Volumen de impresión de referencia especificado por el fabricante. |

Coste/página: consumibles, rendimiento, cobertura, mantenimiento y soporte. PPM no determina todo el tiempo de impresión.

CMYK (cian, magenta, amarillo, negro): síntesis sustractiva de impresión. RGB: aditiva en monitores. Perfiles de color: reducen diferencias entre captura, visualización e impresión.

### 4.4. Lenguajes de impresión y gestión de trabajos

PDL (Page Description Language): PostScript (Adobe) y determinadas versiones de PCL (HP). PDF: ISO 32000; OpenXPS: ECMA-388. DVI (DeVice Independent): salida de TeX, distinta de la interfaz de vídeo DVI.

| Lenguaje o formato | Función |
| --- | --- |
| PCL (Printer Command Language) | Familia de lenguajes de control y descripción de impresión. |
| PostScript | Lenguaje de descripción de páginas, independiente en gran medida del dispositivo. |
| PDF | Formato de documento que algunos dispositivos y servicios pueden procesar directamente. |
| XPS | Formato de representación de páginas utilizado en determinados entornos Windows. |
| Raster | Representación de la página como matriz de píxeles para el dispositivo. |

<u>Spooler</u>: gestiona la cola sin bloquear la aplicación. Rasterización: convierte la descripción de página en imagen de impresión (cliente, servidor o impresora).

Aplicación → sistema de impresión → cola/spooler → controlador o filtros (PDL o raster) → transporte USB/red → impresora; retorno de estado al sistema de impresión.

Cola: trabajos y estados; cancelar no detiene siempre páginas ya almacenadas. Servidor de impresión: centraliza colas, permisos y acceso.

### 4.5. Impresión local y en red

| Protocolo o mecanismo | Función |
| --- | --- |
| USB | Conexión local con el equipo que administra el trabajo. |
| IPP (Internet Printing Protocol) | Protocolo de impresión sobre HTTP; permite enviar y consultar trabajos y capacidades. Puerto habitual 631. |
| IPPS | Uso de IPP mediante transporte protegido con TLS. |
| LPR/LPD | Modelo tradicional de envío y recepción de trabajos; puerto habitual TCP 515. |
| RAW/JetDirect | Envío directo de datos al dispositivo, habitualmente TCP 9100. |
| SMB | Compartición de impresoras y acceso a servicios de impresión en redes compatibles. |

IPP Everywhere: impresión interoperable sin drivers específicos. Descubrimiento: DNS-SD (DNS Service Discovery), mDNS (multicast DNS). SNMP (Simple Network Management Protocol): estados, contadores y alertas, no transporte de documentos.

Windows: servicio de cola de impresión. Unix/Linux: CUPS (Common UNIX Printing System), basado en IPP. Administración: permisos, colas, atascos, errores, consumibles y protección de trabajos.

## 5. Elementos de almacenamiento

### 5.1. Conceptos y clasificación

<u>Almacenamiento secundario</u>: conservación persistente de datos; se clasifica por soporte, lectura/escritura, capacidad y acceso.

| Soporte | Tecnología | Acceso |
| --- | --- | --- |
| HDD | Magnética, platos giratorios. | Directo por bloques. |
| SSD | Electrónica, normalmente flash NAND. | Directo por bloques. |
| Unidad USB y tarjeta SD | Memoria flash. | Directo por bloques. |
| Disco óptico | Lectura y escritura mediante láser. | Directo, según formato. |
| Cinta magnética | Grabación sobre cinta. | Principalmente secuencial. |

Acceso directo: localizar bloques sin recorrer los anteriores; no implica latencia uniforme.

| Magnitud | Significado |
| --- | --- |
| Capacidad | Cantidad de información almacenable. |
| Latencia | Tiempo de respuesta de una operación. |
| Rendimiento secuencial | Datos transferidos por segundo en posiciones consecutivas. |
| IOPS | Operaciones de entrada/salida por segundo. |
| Resistencia de escritura | Cantidad de escrituras soportada según las condiciones especificadas. |

Rendimiento según operación, bloque, profundidad de cola y tecnología.

### 5.2. Discos duros magnéticos (HDD)

HDD (Hard Disk Drive): platos magnéticos, motor, cabezales de lectura/escritura y actuador.

![Vista superior de un HDD: plato, pistas concéntricas, sector, eje, cabezal, brazo y actuador.](../../recursos/imagenes/disco-duro-anatomia.svg)

Controlador electrónico: dirige motor y actuador, gestiona lectura/escritura y presenta bloques lógicos LBA al host.

- Pista: circunferencia de grabación situada en una superficie.
- Sector: unidad física de almacenamiento en una pista.
- Cilindro: conjunto de pistas situadas a un mismo radio en las superficies del disco, según la geometría clásica.
- Bloque lógico: unidad direccionable que presenta el dispositivo al sistema.

Clúster: unidad de asignación del sistema de archivos (uno o varios sectores). CHS (Cylinder-Head-Sector): cilindro, cabezal, sector. LBA (Logical Block Addressing): bloques lineales, sin exponer geometría física.

512e: sector físico 4 096 B, lógico 512 B. 4Kn: ambos de 4 096 B. La mala alineación puede exigir operaciones adicionales.

Acceso HDD: búsqueda + latencia rotacional + transferencia + retardos del controlador. Latencia rotacional media ideal (s) = 30 / rpm; a 7 200 rpm ≈ 4,17 ms.

| Técnica | Características |
| --- | --- |
| CMR | Grabación magnética convencional con pistas no solapadas. |
| SMR | Pistas parcialmente solapadas para aumentar densidad; determinadas reescrituras pueden exigir reorganización. |

S.M.A.R.T. (Self-Monitoring, Analysis and Reporting Technology): diagnóstico de la unidad; atributos y umbrales específicos, sin predecir todos los fallos.

### 5.3. Unidades de estado sólido (SSD)

SSD (Solid-State Drive): sin partes móviles; normalmente NAND, controlador y circuitos auxiliares. NAND: escritura por páginas, borrado por bloques de páginas.

| Tipo de celda | Bits por celda | Característica general |
| --- | --- | --- |
| SLC | 1 | Mayor margen de niveles de tensión. |
| MLC | 2, en el uso comercial habitual. | Mayor densidad que SLC. |
| TLC | 3 | Aumenta la capacidad por celda. |
| QLC | 4 | Mayor densidad por celda. |

n bits/celda requieren 2ⁿ estados; resistencia, velocidad y fiabilidad dependen también del diseño, controlador y uso.

El controlador traduce bloques lógicos del host, gestiona NAND y aplica corrección de errores.

Cuando el sistema vuelve a escribir en una misma dirección lógica, el SSD puede colocar los datos en otra página física. La capa de traducción (FTL, Flash Translation Layer) mantiene esa correspondencia. El equilibrado de desgaste (wear leveling) reparte los ciclos de borrado; la recogida de basura (garbage collection) mueve las páginas que siguen siendo válidas y borra bloques para recuperar espacio.

TRIM en ATA y la desasignación en NVMe informan al SSD de qué bloques lógicos ya no se necesitan; no implican un borrado físico inmediato. El sobreaprovisionamiento reserva capacidad para tareas internas.

TBW (Terabytes Written): volumen de escritura. DWPD (Drive Writes Per Day): escrituras completas de la unidad por día durante un periodo. Dependen de garantía, carga y especificaciones.

| Característica | HDD | SSD |
| --- | --- | --- |
| Latencia de acceso | Condicionada por la mecánica. | Generalmente menor. |
| Rendimiento aleatorio | Limitado por búsqueda y giro. | Generalmente superior. |
| Resistencia a golpes en funcionamiento | Sensible a impactos mecánicos. | Sin cabezales ni platos móviles. |
| Desgaste | Componentes mecánicos y electrónicos. | Ciclos de escritura y borrado, entre otros factores. |

![SSD con controlador y chips NAND; ampliación de un bloque de borrado dividido en páginas de escritura.](../../recursos/imagenes/ssd-nand-paginas.svg)

### 5.4. Soportes ópticos, cintas y memorias extraíbles

#### 5.4.1. Discos ópticos

| Formato | Capacidad nominal habitual | Características |
| --- | --- | --- |
| CD | 650 o 700 MB. | Disco óptico de primera generación de uso general. |
| DVD | 4,7 GB en una capa; 8,5 GB en doble capa, una cara. | Mayor densidad que CD. |
| Blu-ray | 25 GB en una capa; 50 GB en doble capa. | Láser de menor longitud de onda. |
| BDXL | 100 o 128 GB según número de capas y tipo. | Variante de mayor capacidad. |

ROM: solo lectura; R: una grabación; RW/RE: regrabables. DVD-R y DVD+R son estándares distintos; compatibilidad según soporte y lector.

| Formato lógico | Aplicación |
| --- | --- |
| ISO 9660 (ECMA-119) | Organización de volúmenes y archivos de CD-ROM. |
| Joliet | Extensión que permite nombres de archivo largos y caracteres Unicode. |
| Rock Ridge | Extensiones para atributos y nombres propios de sistemas Unix. |
| UDF (Universal Disk Format) | Formato de sistema de archivos utilizado en diversos soportes ópticos. |
| El Torito | Especificación de arranque desde CD-ROM compatible. |

HVD (Holographic Versatile Disc): almacenamiento holográfico experimental, distinto de Blu-ray.

#### 5.4.2. Cintas magnéticas

LTO (Linear Tape-Open): cintas de acceso secuencial para archivo y copias. Capacidad nativa ≠ comprimida, dependiente de los datos.

| Generación LTO | Capacidad nativa | Capacidad nominal comprimida |
| --- | ---: | ---: |
| LTO-3 | 400 GB | 800 GB |
| LTO-4 | 800 GB | 1,6 TB |
| LTO-5 | 1,5 TB | 3 TB |
| LTO-6 | 2,5 TB | 6,25 TB |

Compresión nominal: LTO-3–5, 2:1; LTO-6, 2,5:1. Valores históricos, no garantizados ni reglas de compatibilidad.

Bibliotecas: selección robotizada de cartuchos. Los cartuchos extraídos permiten conservación desconectada.

#### 5.4.3. Memorias flash extraíbles

USB y tarjetas: flash y controlador. Capacidad SD independiente del tamaño físico (SD/microSD) y clase de velocidad.

| Tipo | Intervalo de capacidad |
| --- | --- |
| SD (SDSC) | Hasta 2 GB. |
| SDHC | Más de 2 GB hasta 32 GB. |
| SDXC | Más de 32 GB hasta 2 TB. |
| SDUC | Más de 2 TB hasta 128 TB. |

Escritura secuencial mínima (MB/s): C2/4/6/10 = 2/4/6/10; U1/U3 = 10/30; V6/10/30/60/90 = 6/10/30/60/90. A1/A2: rendimiento de aplicaciones, incluidas operaciones aleatorias.

| Clase | Lectura aleatoria mínima | Escritura aleatoria mínima | Escritura secuencial mínima |
| --- | --- | --- | --- |
| A1 | 1 500 IOPS | 500 IOPS | 10 MB/s |
| A2 | 4 000 IOPS | 2 000 IOPS | 10 MB/s |

Valores según estándar; A2 requiere soporte del host. Compatibilidad: capacidad, interfaz, sistema de archivos y lector.

### 5.5. Interfaces y protocolos de almacenamiento

| Interfaz | Características |
| --- | --- |
| PATA/IDE | Interfaz paralela ATA histórica. |
| SCSI | Familia de comandos e interfaces, con implementaciones paralelas históricas. |
| SATA | Interfaz serie ATA para unidades HDD y SSD. |
| SAS (Serial Attached SCSI) | Interconexión serie basada en comandos SCSI; frecuente en servidores. |
| PCIe/NVMe | Acceso a memoria no volátil mediante PCIe y protocolo NVMe, entre otros transportes. |
| USB | Conexión de unidades externas y lectores. |

SATA de 1,5, 3 y 6 Gbit/s permite tasas nominales de datos de 150, 300 y 600 MB/s respectivamente, tras la codificación 8b/10b y antes de otras sobrecargas. AHCI (Advanced Host Controller Interface) define una interfaz de programación del controlador SATA.

NVMe (Non-Volatile Memory Express): acceso eficiente a memoria no volátil, múltiples colas; normalmente PCIe en PC. NVMe over Fabrics: transportes de red. Rendimiento según generación, carriles, dispositivo y carga.

M.2: formato físico, no protocolo; SATA o PCIe/NVMe según módulo y ranura. 2280 = 22 × 80 mm. Compatibilidad: formato, llaves, interfaz y protocolo.

SAS: enlaces punto a punto y expansores; generaciones de 3, 6 y 12 Gbit/s; 24G SAS (SAS-4): señalización de 22,5 Gbit/s. SCSI paralelo estrecho/ancho: 8/16 identificadores incluido controlador, no límite de SAS.

USB: BOT (Bulk-Only Transport), transporte tradicional de órdenes; UAS/UASP (USB Attached SCSI/Protocol), varias órdenes pendientes y menor sobrecarga con soporte de unidad, adaptador y sistema. No define generación ni velocidad USB.

mSATA: SATA en módulos compactos. U.2: conexión SSD PCIe/NVMe de servidor; hot plug según plataforma. M.2 NVMe suele usar hasta cuatro carriles PCIe, no exigidos por NVMe.

### 5.6. Administración de unidades, particiones y volúmenes

Organización lógica: particiones, volúmenes y sistemas de archivos.

Dispositivo → tabla MBR/GPT → particiones → sistemas de archivos → directorios y archivos.

Volúmenes lógicos, RAID y gestores pueden combinar espacios de varios dispositivos.

| Esquema | Características |
| --- | --- |
| MBR | Cuatro entradas de partición primaria; una puede corresponder a una partición extendida con particiones lógicas. |
| GPT | Identificadores GUID, tablas primaria y de respaldo y comprobaciones de integridad. |

MBR: 32 bits × sectores lógicos de 512 B → 2 TiB direccionables. GPT: mayor espacio y número de particiones según implementación.

Sistemas de archivos: FAT32/exFAT en extraíbles, NTFS en Windows, ext4 en Linux, APFS en Apple. Selección según compatibilidad, tamaño, permisos e integridad.

Formateo: crea estructuras de archivos, no garantiza borrado seguro. Montaje: hace accesible el volumen.

| Herramienta | Función |
| --- | --- |
| `diskmgmt.msc` (Windows) | Administración gráfica de discos, particiones y volúmenes. |
| `diskpart` (Windows) | Administración de almacenamiento mediante comandos. |
| `lsblk` (Linux) | Información de dispositivos de bloques. |
| `df` (Linux) | Espacio utilizado y disponible en sistemas de archivos montados. |
| `mount` y `umount` (Linux) | Montaje y desmontaje de sistemas de archivos. |

Inicialización, eliminación de particiones y formateo pueden destruir datos; requieren identificar dispositivo, permisos y copias.

### 5.7. Almacenamiento local y compartido

| Arquitectura | Características |
| --- | --- |
| DAS (Direct Attached Storage) | Almacenamiento conectado directamente a un equipo. |
| NAS (Network Attached Storage) | Servicio de almacenamiento accesible mediante archivos a través de la red. |
| SAN (Storage Area Network) | Infraestructura de almacenamiento que habitualmente proporciona acceso por bloques a los servidores. |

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

SMB/NFS: archivos compartidos. iSCSI: comandos SCSI sobre TCP/IP. Fibre Channel: interconexión SAN.

### 5.8. Conservación, disponibilidad y diagnóstico

Administración: capacidad, temperatura, errores, estado y rendimiento; S.M.A.R.T. y registros. Ausencia de alertas ≠ integridad garantizada.

Snapshot: estado puntual, posiblemente dependiente del origen. Backup: datos recuperables con política de retención y restauración, distinto de RAID.

Protección: cifrado, permisos, retirada y eliminación seguras frente a pérdida, acceso y deterioro.

## 6. Sistemas RAID

<u>RAID</u> (Redundant Array of Independent Disks): agrupación lógica de discos para rendimiento, tolerancia a fallos o ambos; por software o controlador dedicado.

| Mecanismo | Función |
| --- | --- |
| Distribución (striping) | Reparte datos entre unidades para permitir accesos paralelos. |
| Duplicación (mirroring) | Conserva copias de los bloques en varias unidades. |
| Paridad | Almacena información redundante calculada a partir de los datos para reconstruir bloques perdidos. |

### 6.1. Niveles de uso habitual

Para n discos de igual capacidad útil individual C, las capacidades teóricas de las configuraciones convencionales son las siguientes, sin contar metadatos ni reservas.

| Nivel | Organización | Discos mínimos |
| --- | --- | --- |
| RAID 0 | Distribución de bloques sin redundancia. | 2 |
| RAID 1 | Espejo de los datos. | 2 |
| RAID 5 | Bloques y paridad simple distribuida. | 3 |
| RAID 6 | Bloques y doble paridad distribuida. | 4 |
| RAID 10 (1+0) | Distribución sobre pares de discos en espejo. | 4 |

| Nivel | Capacidad | Fallos tolerados |
| --- | --- | --- |
| RAID 0 | n × C | Ninguno. |
| RAID 1 | C | Hasta n − 1 en un espejo de n copias. |
| RAID 5 | (n − 1) × C | Un disco. |
| RAID 6 | (n − 2) × C | Dos discos. |
| RAID 10 | n × C / 2 | Un disco por pareja; dos en una misma pareja provocan pérdida del conjunto. |

RAID 10 convencional: número par de discos en parejas. Tolerancia supuesta con unidades restantes íntegras.

**RAID 0: distribución sin redundancia**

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

**RAID 1: duplicación de bloques**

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

A–D: bandas de datos. P: paridad; Q: segunda paridad independiente. Bloques ordenados por banda en cada disco.

**RAID 5: paridad distribuida entre tres discos**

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

**RAID 6: doble paridad distribuida entre cuatro discos**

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

**RAID 10: distribución de bloques sobre dos espejos**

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
    A["RAID 10<br/>Distribución (RAID 0)"]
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

### 6.2. Niveles históricos y anidados

RAID 2–4: históricos. RAID 0+1 y 10: niveles anidados distintos.

| Nivel | Distribución | Redundancia y capacidad |
| --- | --- | --- |
| RAID 2 | Bits y discos de código Hamming. | Según número de discos de datos y control. |
| RAID 3 | Bytes y disco de paridad dedicado. | Un fallo; (n − 1) × C. |
| RAID 4 | Bloques y disco de paridad dedicado. | Un fallo; (n − 1) × C. |
| RAID 0+1 | Espejo de conjuntos distribuidos. | n × C / 2 en dos conjuntos equivalentes. |

RAID 2/3: acceso coordinado. RAID 4: bloques independientes; la paridad dedicada puede limitar escrituras. RAID 5: paridad distribuida. RAID 6: dos paridades independientes, no duplicadas.

**RAID 4: bloques y disco de paridad dedicado**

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

**RAID 0+1: espejo de dos conjuntos distribuidos**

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

RAID 0+1: un fallo puede inutilizar todo un subconjunto distribuido. RAID 10: espejos independientes, fallos simultáneos en distintas parejas. Tolerancia según organización y estado.

### 6.3. Capacidad, paridad y JBOD

Discos desiguales: C suele ser la menor capacidad. Ejemplo: 120 y 320 GB → RAID 0: 240 GB; RAID 1: 120 GB. Espejo de n copias: C; RAID 10 por parejas: n × C / 2.

Con cuatro discos de 2 TB de igual capacidad, se obtienen las siguientes capacidades útiles teóricas:

| Nivel | Capacidad |
| --- | --- |
| RAID 0 | 8 TB |
| RAID 1 (cuatro copias) | 2 TB |
| RAID 5 | 6 TB |
| RAID 6 | 4 TB |
| RAID 10 | 4 TB |

Igual capacidad en este ejemplo; RAID 6 tolera cualesquiera dos fallos, RAID 10 dos en parejas distintas.

En RAID 5, la paridad de dos bloques puede calcularse mediante XOR (OR exclusivo). Si A1 = `1010` y A2 = `1100`, P(A) = `0110`. Al perder A2, se recupera como A1 XOR P(A) = `1100`.

JBOD (Just a Bunch of Disks): discos independientes o concatenados. Ejemplo: 120 + 320 = 440 GB sin redundancia. Un fallo puede inutilizar datos o todo el volumen.

### 6.4. Reconstrucción y disponibilidad

Estado degradado: servicio tras fallo dentro de la tolerancia. Hot spare: reserva incorporable para reconstruir desde espejo o paridad; no implica copia previa ni mayor capacidad útil. Reconstrucción: consume recursos y puede reducir protección. RAID no sustituye al backup frente a borrado, corrupción, ransomware o pérdida de todas las unidades.

## 7. Elementos de visualización

### 7.1. Características de las pantallas

Pantalla: representación visual de señales de imagen. Píxel: unidad espacial, habitualmente con subpíxeles de color.

| Magnitud | Significado |
| --- | --- |
| Resolución | Cantidad de píxeles horizontales y verticales. |
| Tamaño | Longitud de la diagonal, habitualmente en pulgadas. |
| Relación de aspecto | Proporción entre anchura y altura. |
| Densidad (PPI) | Píxeles por pulgada. |
| Frecuencia de refresco | Veces por segundo que se actualiza la imagen de pantalla, en Hz. |
| Tiempo de respuesta | Tiempo de transición de los píxeles, normalmente en ms. |
| Luminancia | Intensidad luminosa por superficie, en cd/m². |
| Contraste | Relación entre niveles de luminancia claros y oscuros en condiciones definidas. |

PPI = √(anchura² + altura²) / diagonal en pulgadas (dimensiones en píxeles). Ejemplo: 1 920 × 1 080, 24 pulgadas ≈ 91,8 PPI. Igual resolución no implica igual densidad.

Refresco (Hz) ≠ FPS de la aplicación. Tiempo de respuesta del píxel ≠ latencia total de entrada.

### 7.2. Resoluciones y representación del color

| Denominación habitual | Resolución en píxeles |
| --- | --- |
| VGA | 640 × 480. |
| SVGA | 800 × 600. |
| XGA | 1 024 × 768. |
| HD (720p) | 1 280 × 720. |
| Full HD (1080p) | 1 920 × 1 080. |
| DCI 2K | 2 048 × 1 080. |
| QHD | 2 560 × 1 440. |
| UHD 4K | 3 840 × 2 160. |
| UHD 8K | 7 680 × 4 320. |

UHD 4K ≠ DCI 4K (4 096 × 2 160). Las denominaciones comerciales pueden variar en relación de aspecto.

Profundidad: bits por canal o píxel. True Color: RGB 24 bits (8/canal), 2²⁴ = 16 777 216 colores. Deep Color: 30 bits (10/canal, 2³⁰) o 36 bits (12/canal). Mayor profundidad ≠ mayor brillo.

HDR (High Dynamic Range): mayor rango de luminancia; requiere contenido, procesamiento, interfaz y pantalla compatibles. No depende solo de profundidad ni espacio de color.

Progresivo (p): todas las líneas; entrelazado (i): campos alternos pares/impares. Ejemplo: 1080p y 1080i. CRT raster: recorrido de líneas; vectorial histórico: trazos directos.

### 7.3. Tecnologías de visualización

| Tecnología | Principio |
| --- | --- |
| CRT (Cathode Ray Tube) | Haz de electrones que excita una superficie de fósforo. |
| LCD (Liquid Crystal Display) | Cristales líquidos modulan la luz de una fuente de iluminación. |
| OLED (Organic Light-Emitting Diode) | Los elementos emisores orgánicos generan su propia luz. |
| Plasma | Celdas de gas excitado generan radiación que activa fósforos. |
| MicroLED | Diodos emisores microscópicos, autoemisivos. |
| Tinta electrónica | Partículas pigmentadas u otros mecanismos de visualización reflectiva; útil para imágenes estáticas. |

LCD: retroiluminación LED o Mini LED (zonas menores, no autoemisivo). QLED comercial: normalmente LCD retroiluminado con puntos cuánticos.

| Panel LCD | Característica general |
| --- | --- |
| TN (Twisted Nematic) | Transiciones rápidas en numerosos modelos; ángulos de visión más limitados. |
| IPS (In-Plane Switching) | Buenos ángulos de visión y consistencia de color. |
| VA (Vertical Alignment) | Contraste nativo frecuentemente superior al de TN e IPS. |

Propiedades según diseño. OLED: negros profundos, posible retención/desgaste diferencial. Proyectores: LCD, DLP (Digital Light Processing) y otros; luminancia según luz, tamaño y entorno.

![Capas conceptuales de LCD con retroiluminación y OLED con píxeles emisivos.](../../recursos/imagenes/pantallas-lcd-oled.svg)

### 7.4. Interfaces de vídeo

| Interfaz | Características |
| --- | --- |
| VGA | Señal de vídeo analógica. |
| DVI | Interfaz digital (DVI-D), analógica (DVI-A) o combinada (DVI-I). |
| HDMI | Transporte digital de vídeo y audio; prestaciones según versión y modo. |
| DisplayPort | Interfaz digital de vídeo y audio; admite funciones según versión, como transmisión múltiple. |
| USB Type-C | Puede transportar vídeo mediante DisplayPort Alternate Mode u otras modalidades compatibles. |
| Thunderbolt | Puede transportar vídeo y datos a través de interfaces compatibles. |

EDID (Extended Display Identification Data): comunica características y modos admitidos. Caudal necesario según resolución, frecuencia, color y compresión.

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

### 7.5. Configuración y pantallas táctiles

Configuración: resolución nativa, refresco, orientación, escala, perfiles de color y multimonitor. Duplicación: mismo contenido; extensión: amplía escritorio.

Las pantallas táctiles integran un dispositivo de salida con un sistema de captura de posición.

| Tecnología | Funcionamiento |
| --- | --- |
| Resistiva | Detecta el contacto entre capas conductoras al aplicar presión. |
| Capacitiva | Detecta alteraciones del campo eléctrico; puede admitir multitáctil. |
| Infrarroja | Detecta la interrupción de haces luminosos. |
| Lápiz digital activo | Interactúa con un digitalizador compatible y puede detectar presión e inclinación. |

Calibración, accesibilidad y brillo según usuario y entorno. Captura táctil independiente de la tecnología de imagen.

## 8. Elementos de digitalización

### 8.1. Escáneres y captura de documentos

<u>Escáner</u>: convierte información física en imagen digital mediante iluminación, sensor y conversión analógico-digital.

Captura: iluminación y óptica → sensor CCD/CIS → conversión analógico-digital → procesamiento (orientación y contraste) → imagen TIFF/PNG/JPEG o documento PDF. OCR opcional: texto reconocido o capa de texto.

| Tipo | Características |
| --- | --- |
| Plano | Original situado sobre una superficie de cristal. |
| De alimentación de hojas | Transporta automáticamente documentos a través del mecanismo de captura. |
| De mano o portátil | Captura mediante desplazamiento del dispositivo o del documento. |
| De tambor | Tecnología especializada de alta calidad basada en un tambor giratorio. |
| De película | Diseñado para negativos y transparencias. |
| Multifunción | Integra escaneado, impresión y, según modelo, otras funciones. |

ADF (Automatic Document Feeder): alimentador automático para lotes. Dúplex: ambas caras por inversión o sensores separados.

![Corte esquemático de un escáner plano con original, cristal, iluminación, trayectoria óptica, sensor, conversión ADC y carro móvil.](../../recursos/imagenes/escaner-plano-captura.svg)

Escáner cenital o planetario: captura superior de libros y originales frágiles, sin alimentador; puede incorporar cuna y cristal con control de presión.

### 8.2. Sensores y parámetros de digitalización

| Sensor | Características |
| --- | --- |
| CCD (Charge-Coupled Device) | Convierte la luz en carga eléctrica y utiliza una cadena de lectura; en escáneres suele asociarse a un sistema óptico. |
| CIS (Contact Image Sensor) | Sensor próximo al original, con óptica e iluminación compactas. |
| CMOS | Sensor semiconductor de captura utilizado ampliamente en cámaras y otros dispositivos de imagen. |

| Parámetro | Significado |
| --- | --- |
| Resolución óptica | Muestras físicas capturadas por pulgada; determina el detalle real de captura. |
| Resolución interpolada | Aumento mediante cálculo de muestras; no recupera detalle óptico no capturado. |
| Profundidad de bits | Número de bits utilizados para representar cada muestra o canal. |
| Velocidad de captura | Páginas o imágenes por minuto, según modo y condiciones. |
| Rango dinámico | Diferencias de luminosidad que el dispositivo puede registrar. |

DPI: resolución de captura; PPI: densidad de píxeles. Resolución según tamaño, detalle y finalidad.

| Modo de captura | Profundidad habitual | Valores representables |
| --- | --- | --- |
| Bitonal | 1 bit por píxel | Dos niveles (blanco y negro). |
| Escala de grises | 8 bits por píxel | 256 niveles de gris. |
| RGB (color) | 24 bits por píxel | 16 777 216 combinaciones. |

Tamaño ideal (B) = ancho × alto (píxeles) × bits/píxel / 8. Ejemplo: 8 × 10 pulgadas a 300 ppp → 2 400 × 3 000 píxeles; RGB 24 bits: 21 600 000 B (21,6 MB); grises 8 bits: 7 200 000 B (7,2 MB), sin metadatos ni relleno. Duplicar ppp en ambos ejes cuadruplica píxeles y tamaño a igual profundidad.

### 8.3. Formatos, tratamiento y reconocimiento

TIFF (según compresión) y PNG: sin pérdidas; JPEG: fotografía; PDF: documentos paginados; PDF/A: conservación.

Tratamiento: recorte, rotación, corrección de inclinación, ruido y contraste. Formato y compresión según calidad necesaria.

OCR (Optical Character Recognition): caracteres → texto procesable o capa textual. ICR (Intelligent Character Recognition): ciertas escrituras manuscritas. OMR (Optical Mark Recognition): marcas en formularios. Requieren comprobar posibles errores.

Digitalizar un documento no basta para que la imagen obtenida tenga la condición de copia auténtica administrativa.

### 8.4. Conectividad y administración de escáneres

| Interfaz o arquitectura | Función |
| --- | --- |
| TWAIN | Estándar de comunicación entre aplicaciones y dispositivos de adquisición de imágenes. |
| WIA (Windows Image Acquisition) | Arquitectura de adquisición de imágenes de Windows. |
| ISIS (Image and Scanner Interface Specification) | Interfaz para adquisición de imágenes, utilizada en digitalización documental. |
| SANE (Scanner Access Now Easy) | Interfaz de acceso a dispositivos de digitalización en sistemas Unix y compatibles. |
| Escaneado en red | Adquisición a través de servicios y protocolos compatibles, como eSCL. |

Administración: detección, drivers, perfiles, resolución, formato, destino y calidad. En multifunción, compatibilidad de impresión ≠ escaneado.

### 8.5. Otros dispositivos de captura

| Dispositivo | Función |
| --- | --- |
| Cámara digital y webcam | Capturan imágenes y vídeo mediante sensores. |
| Lector de códigos de barras | Interpreta códigos lineales o bidimensionales compatibles. |
| Lector de tarjetas | Lee información codificada en tarjetas magnéticas, chips o memorias. |
| Lector RFID | Intercambia información por radiofrecuencia con etiquetas compatibles. |
| Sensor biométrico | Captura rasgos físicos o de comportamiento para su tratamiento. |
| Digitalizador de audio | Convierte señales de audio analógicas en muestras digitales. |

QR: matriz bidimensional y corrección de errores. RFID: no exige visión directa de etiqueta; NFC: campo cercano. El tratamiento de datos biométricos debe respetar las garantías de protección de datos aplicables a su finalidad.

## 9. Elementos de videoconferencia

### 9.1. Componentes y funcionamiento

<u>Videoconferencia</u>: comunicación audiovisual interactiva en tiempo real mediante captura, procesamiento, red y reproducción.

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

USB: UVC (USB Video Class) y UAC (USB Audio Class). Salas: HDMI, IP y dispositivos integrados. AEC (cancelación de eco acústico): reduce retorno del sonido al micrófono, no ruido ambiental.

### 9.2. Arquitectura y protocolos

| Arquitectura | Funcionamiento |
| --- | --- |
| Punto a punto | Intercambio directo entre dos terminales. |
| Malla | Cada participante intercambia flujos con los demás; escala peor al aumentar participantes. |
| MCU (Multipoint Control Unit) | Mezcla o compone flujos multimedia en una unidad central. |
| SFU (Selective Forwarding Unit) | Reenvía selectivamente flujos, normalmente sin componerlos. |

| Tecnología | Función |
| --- | --- |
| SIP | Señalización de sesiones multimedia. |
| SDP | Describe características de los flujos negociados, incluidas direcciones y puertos de medios. |
| RTP / RTCP | Transporte multimedia en tiempo real y control asociado. |
| SRTP | Protección criptográfica de flujos RTP. |
| WebRTC | Conjunto de tecnologías para comunicación multimedia en tiempo real en navegadores y aplicaciones. |
| ICE / STUN / TURN | Facilitan conectividad y atravesar NAT; TURN puede retransmitir tráfico. |
| H.323 | Familia de recomendaciones ITU-T para comunicaciones multimedia sobre redes de paquetes. |

Códecs de audio: Opus, G.711; vídeo: H.264/AVC, VP8, VP9, AV1 según soporte. Códec ≠ señalización.

### 9.3. Calidad, conectividad y administración

| Parámetro | Efecto |
| --- | --- |
| Resolución y fotogramas por segundo | Determinan detalle y fluidez del vídeo. |
| Bitrate | Tasa de datos; depende del códec, contenido y calidad elegida. |
| Latencia | Retardo que afecta a la interacción. |
| Jitter | Variación del retardo de paquetes. |
| Pérdida de paquetes | Puede degradar audio y vídeo. |
| Ancho de banda | Limita la capacidad de transmisión de flujos simultáneos. |

Calidad y bitrate adaptables a la red. Búfer de jitter: compensa variaciones de llegada, añade retardo. Resolución de cámara ≠ resolución garantizada de sesión.

Configuración: cámara, micrófono, altavoces, permisos, actualizaciones y conectividad. Seguridad: autenticación, acceso a reuniones, enlaces, cifrado en tránsito y permisos de grabación/pantalla. Cifrado extremo a extremo ≠ cliente-servidor; mezcla/grabación según arquitectura.

## 10. Función y conexión de los periféricos

![Mosaico de conceptos clave de periféricos, conectividad, administración, impresión, almacenamiento, RAID, visualización, digitalización y videoconferencia.](../../recursos/imagenes/resumen-visual-bloque-02-tema-02.svg)

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [USB Implementers Forum — USB 3.2](https://www.usb.org/usb-32-0).
- [USB Implementers Forum — USB4](https://usb.org/usb4).
- [USB Implementers Forum — USB Power Delivery](https://usb.org/usb-charger-pd).
- [USB Implementers Forum — Clases USB](https://usb.org/defined-class-codes).
- [USB Implementers Forum — Requisitos de conformidad y alimentación](https://compliance.usb.org/index.asp?UpdateFile=Policies).
- [Microsoft Learn — USB en Windows y protocolos de almacenamiento](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-faq--introductory-level).
- [Bluetooth SIG — Visión general de la tecnología Bluetooth](https://www.bluetooth.com/learn-about-Bluetooth/tech-overview/).
- [Printer Working Group — IPP Everywhere](https://www.pwg.org/ipp/everywhere.html).
- [Printer Working Group — Internet Printing Protocol](https://www.pwg.org/ipp/).
- [OpenPrinting — CUPS](https://openprinting.github.io/cups/).
- [Microsoft Learn — Monitor de puerto estándar TCP/IP](https://learn.microsoft.com/es-es/troubleshoot/windows-server/printing/standard-port-monitor-for-tcpip).
- [NVM Express — Especificaciones NVMe](https://nvmexpress.org/specifications/).
- [SD Association — Clases de capacidad](https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/).
- [SD Association — Clases de velocidad de grabación](https://www.sdcard.org/consumers/about-sd-memory-card-choices/speed-class-standards-for-video-recording/).
- [SD Association — Clases de rendimiento de aplicaciones](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/).
- [Microsoft Learn — Esquemas de partición GPT y MBR](https://learn.microsoft.com/es-es/windows-server/storage/disk-management/change-disk-partition-scheme).
- [Microsoft Learn — Discos básicos y dinámicos](https://learn.microsoft.com/en-us/windows/win32/fileio/basic-and-dynamic-disks).
- [IBM — Resumen de niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary).
- [HDMI Licensing Administrator — Especificaciones HDMI](https://www.hdmi.org/spec/).
- [VESA — Display Compression Codecs](https://vesa.org/VESA%20Display%20Compression%20Codecs/).
- [TWAIN Working Group — Especificación TWAIN](https://twain.org/specification/).
- [Microsoft Learn — Windows Image Acquisition](https://learn.microsoft.com/es-es/windows-hardware/drivers/image/windows-image-acquisition-drivers).
- [SANE Project — Scanner Access Now Easy](http://www.sane-project.org/).
- [Intel — Tecnología Thunderbolt](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/overview.html).
- [ECMA International — ECMA-119, estructura de volúmenes y archivos de CD-ROM](https://ecma-international.org/publications-and-standards/standards/ecma-119/).
- [IBM — Capacidades de conjuntos RAID](https://www.ibm.com/docs/P9ESS/p9ebj/diskarraycapacities.htm).
- [HDMI Licensing Administrator — HDMI 2.2](https://www.hdmi.org/spec/hdmi2).
- [VESA — DisplayPort 2.1](https://vesa.org/featured-articles/vesa-releases-displayport-2-1-specification/).
- [Library of Congress — Directrices para digitalización de conservación](https://www.loc.gov/preservation/resources/rt/guide/guid_dig.html).
- [IETF — RFC 3550, RTP](https://datatracker.ietf.org/doc/html/rfc3550).
- [IETF — RFC 3261, SIP](https://datatracker.ietf.org/doc/html/rfc3261).
- [W3C — WebRTC](https://www.w3.org/TR/webrtc/).
- [ITU-T — H.323](https://www.itu.int/rec/T-REC-H.323).
- [BOE: convenio de digitalización de fondos del Archivo General de Indias, requisitos técnicos](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-23804).
- [LTO Program — Technology](https://www.lto.org/technology/).
