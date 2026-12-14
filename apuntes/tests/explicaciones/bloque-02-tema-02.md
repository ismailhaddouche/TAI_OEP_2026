# Anexo explicativo de tests · II.2. Periféricos: conectividad y administración. Elementos de impresión. Elementos de almacenamiento. Elementos de visualización y digitalización. Elementos de videoconferencia.

[Cuestionario y solucionario](../bloque-02-tema-02.md)

## Pregunta 1 · C

RAID 4 distribuye bloques de datos entre varios discos y guarda la paridad de cada banda en un disco dedicado. En RAID 5 se distribuyen también los bloques de paridad. [IBM, niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary) · [Bloque II, tema 2, § 6.3](../../bloque-02-tecnologia-basica/tema-02.md#63-raid-4-raid-5-y-raid-6).

## Pregunta 2 · D

USB Power Delivery 3.1 amplía la potencia hasta 240 W en el rango EPR. El máximo combina 48 V y 5 A con equipos y cable compatibles. [USB-IF, USB Power Delivery](https://usb.org/usb-charger-pd) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 3 · D

Los tres discos contienen la misma información en un RAID 1 de tres copias. Por eso la capacidad útil es la de un miembro, 4 TB, aunque se hayan instalado 12 TB brutos. [IBM, niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary) · [Bloque II, tema 2, § 6.1](../../bloque-02-tecnologia-basica/tema-02.md#61-raid-0-y-raid-1).

## Pregunta 4 · B

UHD 4K de consumo corresponde a 3840 píxeles de anchura por 2160 de altura. Es el doble de la resolución Full HD en cada eje. [ITU-R BT.2020, sistemas UHDTV](https://www.itu.int/rec/R-REC-BT.2020) · [Bloque II, tema 2, § 7.2](../../bloque-02-tecnologia-basica/tema-02.md#72-resoluciones-y-representación-del-color).

## Pregunta 5 · A

TURN permite obtener una dirección de retransmisión en un servidor intermedio. WebRTC puede usar esa ruta cuando los participantes no consiguen establecer una conexión directa. [RFC 8656, TURN](https://datatracker.ietf.org/doc/html/rfc8656) · [Bloque II, tema 2, § 9.2](../../bloque-02-tecnologia-basica/tema-02.md#92-arquitectura-y-protocolos) · [Bloque II, tema 2, § 9.3](../../bloque-02-tecnologia-basica/tema-02.md#93-calidad-conectividad-y-administración).

## Pregunta 6 · A

CMYK identifica cian, magenta, amarillo y negro. La impresión de proceso combina esas tintas sobre un soporte mediante mezcla sustractiva. [Bloque II, tema 2, § 4.3](../../bloque-02-tecnologia-basica/tema-02.md#43-características-y-consumibles) · [Bloque II, tema 2, § 7.2](../../bloque-02-tecnologia-basica/tema-02.md#72-resoluciones-y-representación-del-color).

## Pregunta 7 · B

A 200 ppp se obtienen 8 × 200 = 1600 píxeles de ancho y 10 × 200 = 2000 de alto. Como cada píxel gris de 8 bits ocupa un byte, el tamaño ideal es 3 200 000 B. [Bloque II, tema 2, § 8.2](../../bloque-02-tecnologia-basica/tema-02.md#82-sensores-y-parámetros-de-digitalización).

## Pregunta 8 · A

En su implementación convencional, VGA transmite por el cable señales de vídeo RGB analógicas y las señales de sincronización necesarias para mostrar la imagen. [Bloque II, tema 2, § 7.4](../../bloque-02-tecnologia-basica/tema-02.md#74-interfaces-de-vídeo).

## Pregunta 9 · B

RAID 0 reparte los datos entre los discos sin reservar espacio para copia ni paridad. Con tres discos iguales de 2 TB, la capacidad teórica es 3 × 2 = 6 TB. [IBM, niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary) · [Bloque II, tema 2, § 6.1](../../bloque-02-tecnologia-basica/tema-02.md#61-raid-0-y-raid-1).

## Pregunta 10 · A

`lsusb` enumera los dispositivos USB que Linux ha detectado. Los datos de identificación de la salida permiten localizar el periférico conectado. [Manual de lsusb](https://man7.org/linux/man-pages/man8/lsusb.8.html) · [Bloque II, tema 2, § 3.1](../../bloque-02-tecnologia-basica/tema-02.md#31-detección-instalación-y-controladores).

## Pregunta 11 · A

UDF (Universal Disk Format) es un sistema de archivos especificado para soportes ópticos y usado ampliamente en DVD y Blu-ray. [Library of Congress, formatos de imagen de disco óptico](https://www.loc.gov/preservation/digital/formats/fdd/fdd000348.shtml) · [Bloque II, tema 2, § 5.4](../../bloque-02-tecnologia-basica/tema-02.md#54-soportes-ópticos-cintas-y-memorias-extraíbles).

## Pregunta 12 · D

Con 32 bits de direccionamiento se numeran 2³² sectores. A 512 B por sector, se abarcan 2⁴¹ bytes, equivalentes a 2 TiB. [Microsoft Learn, capacidad máxima de los discos MBR](https://learn.microsoft.com/en-us/troubleshoot/windows-server/backup-and-storage/support-for-hard-disks-exceeding-2-tb) · [Bloque II, tema 2, § 5.6](../../bloque-02-tecnologia-basica/tema-02.md#56-administración-de-unidades-particiones-y-volúmenes).

## Pregunta 13 · D

La clase Application Performance Class A2 exige como mínimo 4000 IOPS de lectura aleatoria y 2000 IOPS de escritura aleatoria en las condiciones de la norma. [SD Association, Application Performance Class](https://www.sdcard.org/developers/sd-standard-overview/application-performance-class/) · [Bloque II, tema 2, § 5.4](../../bloque-02-tecnologia-basica/tema-02.md#54-soportes-ópticos-cintas-y-memorias-extraíbles).

## Pregunta 14 · B

Cada canal tiene 2¹⁰ niveles. Al combinar de forma independiente rojo, verde y azul, se obtienen 2¹⁰ × 2¹⁰ × 2¹⁰ = 2³⁰ combinaciones. [Bloque II, tema 2, § 7.2](../../bloque-02-tecnologia-basica/tema-02.md#72-resoluciones-y-representación-del-color).

## Pregunta 15 · D

La impresora matricial marca el papel por el impacto de sus agujas. La presión atraviesa las hojas de un formulario autocopiativo y permite obtener varias copias en la misma pasada. [Bloque II, tema 2, § 4.1](../../bloque-02-tecnologia-basica/tema-02.md#41-impresoras-y-tecnologías-de-impresión).

## Pregunta 16 · B

Con 8b/10b, solo 8 de cada 10 bits transmitidos corresponden a datos. 6 × 8/10 = 4,8 Gbit/s, o 600 MB/s, antes de descontar otras sobrecargas. [Kingston, tasas SATA y PCIe](https://www.kingston.com/en/ssd/ssd-faq) · [Bloque II, tema 2, § 5.5](../../bloque-02-tecnologia-basica/tema-02.md#55-interfaces-y-protocolos-de-almacenamiento).

## Pregunta 17 · D

SRTP amplía RTP con protección criptográfica para contenidos multimedia en tiempo real. Puede proporcionar confidencialidad, autenticación e integridad de los paquetes y protección contra repetición. [RFC 3711, SRTP](https://datatracker.ietf.org/doc/html/rfc3711) · [Bloque II, tema 2, § 9.2](../../bloque-02-tecnologia-basica/tema-02.md#92-arquitectura-y-protocolos).

## Pregunta 18 · B

USB conecta dispositivos mediante concentradores en una estrella jerárquica. El host está en la raíz y cada concentrador puede abrir nuevas ramas. [USB-IF, especificación USB 2.0](https://www.usb.org/document-library/usb-20-specification) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 19 · C

HDMI 2.2 eleva el ancho de banda bruto nominal máximo a 96 Gbit/s. El caudal útil de vídeo depende del modo y de la codificación utilizada. [HDMI Licensing Administrator, HDMI 2.2](https://www.hdmi.org/spec/hdmi2) · [Bloque II, tema 2, § 7.4](../../bloque-02-tecnologia-basica/tema-02.md#74-interfaces-de-vídeo).

## Pregunta 20 · D

La clase USB HID (Human Interface Device) normaliza periféricos de interacción como ratones y teclados. Facilita que el sistema operativo utilice un controlador de clase genérico. [USB-IF, códigos de clase USB](https://usb.org/defined-class-codes) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb) · [Bloque II, tema 2, § 3.1](../../bloque-02-tecnologia-basica/tema-02.md#31-detección-instalación-y-controladores).

## Pregunta 21 · B

NVMe define órdenes y colas de envío y finalización para acceder al almacenamiento no volátil. La posibilidad de usar múltiples colas ayuda a aprovechar el paralelismo del dispositivo. [NVM Express, especificaciones NVMe](https://nvmexpress.org/specifications/) · [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-unidades-de-estado-sólido-ssd) · [Bloque II, tema 2, § 5.5](../../bloque-02-tecnologia-basica/tema-02.md#55-interfaces-y-protocolos-de-almacenamiento).

## Pregunta 22 · D

PostScript es el lenguaje de descripción de páginas desarrollado por Adobe para representar texto, gráficos e imágenes que un intérprete transforma en la salida de impresión. [Adobe, lenguaje PostScript](https://www.adobe.com/products/postscript.html) · [Bloque II, tema 2, § 4.4](../../bloque-02-tecnologia-basica/tema-02.md#44-lenguajes-de-impresión-y-gestión-de-trabajos).

## Pregunta 23 · A

El buffering almacena datos temporalmente mientras se transfieren. El productor y el consumidor pueden seguir funcionando a ritmos distintos mientras el búfer tenga capacidad disponible. [Bloque II, tema 2, § 3.3](../../bloque-02-tecnologia-basica/tema-02.md#33-caching-buffering-y-spooling).

## Pregunta 24 · D

En RAID 10 convencional, los ocho discos forman cuatro pares en espejo. Cada par aporta 1 TB de datos distintos, por lo que la capacidad útil total es 4 TB. [Oracle Linux, niveles RAID](https://docs.oracle.com/en/operating-systems/oracle-linux/10/stordev/stordev-SoftwareRAIDLevels.html) · [Bloque II, tema 2, § 6.4](../../bloque-02-tecnologia-basica/tema-02.md#64-raid-anidados-raid-01-y-raid-10).

## Pregunta 25 · D

IPP, Internet Printing Protocol, tiene asignado el puerto TCP 631. Permite enviar trabajos y consultar su estado mediante el mismo protocolo de impresión. [IANA, registro IPP del puerto 631](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml?search=ipp) · [Bloque II, tema 2, § 4.5](../../bloque-02-tecnologia-basica/tema-02.md#45-impresión-local-y-en-red).

## Pregunta 26 · B

Un slicer divide el modelo tridimensional en capas. Después calcula las trayectorias y genera las instrucciones de fabricación que interpreta la impresora. [Prusa, PrusaSlicer](https://www.prusa3d.com/p/prusaslicer/) · [Bloque II, tema 2, § 4.1](../../bloque-02-tecnologia-basica/tema-02.md#41-impresoras-y-tecnologías-de-impresión).

## Pregunta 27 · A

PTZ significa Pan, Tilt y Zoom. Son respectivamente el giro horizontal, la inclinación vertical y el cambio de aumento de la cámara. [Bloque II, tema 2, § 9.1](../../bloque-02-tecnologia-basica/tema-02.md#91-componentes-y-funcionamiento).

## Pregunta 28 · B

ADF se refiere al alimentador automático de documentos. Introduce consecutivamente las hojas de un lote para escanearlas sin tener que colocarlas una por una. [Bloque II, tema 2, § 8.1](../../bloque-02-tecnologia-basica/tema-02.md#81-escáneres-y-captura-de-documentos).

## Pregunta 29 · C

S.M.A.R.T. proporciona información de autovigilancia y diagnóstico de una unidad. Los atributos y los resultados de autopruebas ayudan a supervisar su estado. [smartmontools, S.M.A.R.T. y diagnóstico](https://www.smartmontools.org/) · [Bloque II, tema 2, § 5.8](../../bloque-02-tecnologia-basica/tema-02.md#58-conservación-disponibilidad-y-diagnóstico).

## Pregunta 30 · D

Cuatro bits ofrecen 2⁴ combinaciones. Una celda NAND QLC necesita distinguir idealmente 16 estados de tensión umbral para representar esas combinaciones. [Micron, tecnología NAND QLC](https://www.micron.com/products/storage/nand-flash/qlc-nand) · [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-unidades-de-estado-sólido-ssd).

## Pregunta 31 · C

El RAW de impresión por TCP usa habitualmente el puerto 9100, asociado a JetDirect. En este modo se envía al dispositivo el flujo de impresión ya preparado. [Microsoft Learn, monitor de puerto estándar TCP/IP](https://learn.microsoft.com/es-es/troubleshoot/windows-server/printing/standard-port-monitor-for-tcpip) · [Bloque II, tema 2, § 4.5](../../bloque-02-tecnologia-basica/tema-02.md#45-impresión-local-y-en-red).

## Pregunta 32 · A

La paridad de RAID 5 se calcula con XOR entre los bloques de la banda. En el ejemplo, 1010 XOR 0111 = 1101. [Bloque II, tema 2, § 6.3](../../bloque-02-tecnologia-basica/tema-02.md#63-raid-4-raid-5-y-raid-6).

## Pregunta 33 · A

UAS, o UASP, transporta comandos SCSI sobre USB y puede mantener varias órdenes pendientes. Ese encolamiento reduce la serialización que caracteriza al transporte Bulk-Only. [Microsoft Learn, protocolos de almacenamiento USB](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-faq--introductory-level) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb) · [Bloque II, tema 2, § 5.5](../../bloque-02-tecnologia-basica/tema-02.md#55-interfaces-y-protocolos-de-almacenamiento).

## Pregunta 34 · B

Thunderbolt 5 admite hasta 80 Gbit/s en cada sentido en funcionamiento simétrico. Bandwidth Boost puede asignar más capacidad al sentido que lleva el vídeo y reducir la del inverso. [Intel, Thunderbolt 5](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/overview.html) · [Bloque II, tema 2, § 2.3](../../bloque-02-tecnologia-basica/tema-02.md#23-thunderbolt-y-firewire).

## Pregunta 35 · A

La potencia se obtiene multiplicando tensión por intensidad. A 5 V y 500 mA, es 5 × 0,5 = 2,5 W. [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 36 · C

La diagonal de la imagen mide √(1600² + 1200²) = 2000 píxeles. Al dividir por las 20 pulgadas de diagonal se obtienen 100 PPI. [Bloque II, tema 2, § 7.1](../../bloque-02-tecnologia-basica/tema-02.md#71-características-de-las-pantallas) · [Bloque II, tema 2, § 7.2](../../bloque-02-tecnologia-basica/tema-02.md#72-resoluciones-y-representación-del-color).

## Pregunta 37 · D

USB On-The-Go permite que un dispositivo compatible asuma el papel de host para gestionar otro periférico, como una memoria USB o un teclado. [USB-IF, USB On-The-Go](https://www.usb.org/usb-on-the-go) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 38 · A

Joliet añade a ISO 9660 nombres de fichero más largos y codificación Unicode UCS-2. La extensión utiliza un descriptor de volumen suplementario. [Microsoft, sistema de archivos Joliet](https://learn.microsoft.com/en-us/windows/win32/imapi/disc-formats#joliet) · [Bloque II, tema 2, § 5.4](../../bloque-02-tecnologia-basica/tema-02.md#54-soportes-ópticos-cintas-y-memorias-extraíbles).

## Pregunta 39 · A

A 30 páginas por minuto, imprimir 75 páginas requiere 75 ÷ 30 = 2,5 minutos. Eso equivale a 150 segundos. [Bloque II, tema 2, § 4.3](../../bloque-02-tecnologia-basica/tema-02.md#43-características-y-consumibles).

## Pregunta 40 · A

Un NAS presenta archivos y directorios compartidos a los clientes. SMB y NFS son dos protocolos habituales para acceder a ellos a través de la red. [Bloque II, tema 2, § 5.7](../../bloque-02-tecnologia-basica/tema-02.md#57-almacenamiento-local-y-compartido).

## Pregunta 41 · C

Shingled Magnetic Recording (SMR) escribe pistas magnéticas parcialmente solapadas para aumentar la densidad. Reescribir una pista puede obligar a reorganizar una zona más amplia. [Seagate, grabación magnética SMR](https://www.seagate.com/files/www-content/solutions-content/it-professionals/_shared/docs/smr-requires-new-data-management-usenix-login-feldman-gibson.pdf#page=2) · [Bloque II, tema 2, § 5.2](../../bloque-02-tecnologia-basica/tema-02.md#52-discos-duros-magnéticos-hdd).

## Pregunta 42 · A

El búfer de jitter retiene paquetes brevemente para reproducirlos a intervalos más regulares. Cuanto más margen se utiliza para absorber retrasos, mayor puede ser la latencia añadida. [Bloque II, tema 2, § 9.3](../../bloque-02-tecnologia-basica/tema-02.md#93-calidad-conectividad-y-administración).

## Pregunta 43 · C

`dmesg` muestra los mensajes del búfer de registro del núcleo de Linux, si se dispone de los permisos correspondientes. Puede mostrar detecciones y errores de dispositivos. [Manual de dmesg](https://man7.org/linux/man-pages/man1/dmesg.1.html) · [Bloque II, tema 2, § 3.1](../../bloque-02-tecnologia-basica/tema-02.md#31-detección-instalación-y-controladores).

## Pregunta 44 · D

Bulk es la transferencia habitual para el almacenamiento masivo USB. Se orienta a mover bloques de datos de forma fiable aprovechando el ancho de banda que va quedando disponible. [USB-IF, especificación USB 2.0](https://www.usb.org/document-library/usb-20-specification) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 45 · D

USB4 Version 2.0 admite 80 Gbit/s en cada sentido en modo simétrico. La capacidad opcional de 120 Gbit/s en un solo sentido corresponde a un modo asimétrico. [USB-IF, USB4](https://www.usb.org/usb4) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 46 · D

Las solicitudes de enumeración y configuración se envían mediante transferencias de control. El canal de control predeterminado del periférico se establece sobre el endpoint 0. [USB-IF, especificación USB 2.0](https://www.usb.org/document-library/usb-20-specification) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 47 · D

IEEE 1394 es el estándar de la interfaz conocida comercialmente como FireWire. Se utilizó, entre otras aplicaciones, para conectar cámaras digitales y almacenamiento externo. [IEEE 1394, interfaz serie de alta velocidad](https://standards.ieee.org/ieee/1394/4377/) · [Bloque II, tema 2, § 2.3](../../bloque-02-tecnologia-basica/tema-02.md#23-thunderbolt-y-firewire).

## Pregunta 48 · B

Windows Image Acquisition (WIA) es la arquitectura de Windows para adquirir imágenes de escáneres y otros dispositivos compatibles. Ofrece una interfaz común a aplicaciones y controladores. [Microsoft Learn, Windows Image Acquisition](https://learn.microsoft.com/es-es/windows-hardware/drivers/image/windows-image-acquisition-drivers) · [Bloque II, tema 2, § 8.4](../../bloque-02-tecnologia-basica/tema-02.md#84-conectividad-y-administración-de-escáneres).

## Pregunta 49 · A

En una pantalla OLED, cada elemento orgánico emite luz cuando recibe corriente. La emisión a nivel de píxel permite apagar individualmente las zonas negras. [Bloque II, tema 2, § 7.3](../../bloque-02-tecnologia-basica/tema-02.md#73-tecnologías-de-visualización).

## Pregunta 50 · A

High-Speed es el modo nominal de 480 Mbit/s de USB 2.0. El caudal útil que recibe una aplicación depende de la transferencia y de la sobrecarga del protocolo. [USB-IF, especificación USB 2.0](https://www.usb.org/document-library/usb-20-specification) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 51 · C

Un cartucho LTO-6 tiene capacidad nativa de 2,5 TB. La capacidad con compresión depende de cuánto puedan reducirse los datos grabados. [LTO Program, generaciones LTO](https://www.lto.org/technology/) · [Bloque II, tema 2, § 5.4](../../bloque-02-tecnologia-basica/tema-02.md#54-soportes-ópticos-cintas-y-memorias-extraíbles).

## Pregunta 52 · B

TRIM informa al SSD de qué bloques lógicos han dejado de contener datos necesarios para el sistema operativo. La unidad puede aprovechar esa información al gestionar el borrado y la reutilización del espacio. [Microsoft Learn, TRIM y notificaciones de borrado](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/fsutil-behavior) · [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-unidades-de-estado-sólido-ssd).

## Pregunta 53 · A

En RAID 5, una unidad de capacidad equivalente se destina a paridad repartida. Con cinco miembros de 3 TB, la capacidad útil es (5 − 1) × 3 = 12 TB. [IBM, niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary) · [Bloque II, tema 2, § 6.3](../../bloque-02-tecnologia-basica/tema-02.md#63-raid-4-raid-5-y-raid-6).

## Pregunta 54 · D

1 DWPD equivale a escribir una capacidad completa del dispositivo cada día. En cinco años, 2 TB × 1 × 365 × 5 equivalen a 3650 TB de escritura. [Micron, resistencia de SSD](https://www.micron.com/content/dam/micron/global/public/products/white-paper/5210-ssd-vs-hdd-endurance-white-paper.pdf#page=2) · [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-unidades-de-estado-sólido-ssd).

## Pregunta 55 · C

GPT conserva estructuras primarias y de respaldo en el disco. Sus cabeceras incluyen comprobaciones CRC para detectar daños en la cabecera y en las entradas de partición. [UEFI Forum, esquema de partición GPT](https://uefi.org/specs/UEFI/2.11/05_GUID_Partition_Table_Format.html) · [Bloque II, tema 2, § 5.6](../../bloque-02-tecnologia-basica/tema-02.md#56-administración-de-unidades-particiones-y-volúmenes).

## Pregunta 56 · B

`lsblk` enumera dispositivos de bloques y permite ver su organización, por ejemplo, qué particiones cuelgan de cada disco. [Manual de lsblk](https://man7.org/linux/man-pages/man8/lsblk.8.html) · [Bloque II, tema 2, § 3.1](../../bloque-02-tecnologia-basica/tema-02.md#31-detección-instalación-y-controladores) · [Bloque II, tema 2, § 5.6](../../bloque-02-tecnologia-basica/tema-02.md#56-administración-de-unidades-particiones-y-volúmenes).

## Pregunta 57 · C

OMR (Optical Mark Recognition) detecta marcas hechas en posiciones previstas. Un ejemplo es la lectura de las casillas señaladas en una hoja de examen. [Bloque II, tema 2, § 8.3](../../bloque-02-tecnologia-basica/tema-02.md#83-formatos-tratamiento-y-reconocimiento).

## Pregunta 58 · A

En el formato M.2, 2280 indica 22 mm de anchura y 80 mm de longitud. Esas cifras identifican las dimensiones físicas de la tarjeta. [Kingston, dimensiones y compatibilidad de SSD M.2](https://www.kingston.com/en/ssd/ssd-faq) · [Bloque II, tema 2, § 5.5](../../bloque-02-tecnologia-basica/tema-02.md#55-interfaces-y-protocolos-de-almacenamiento).

## Pregunta 59 · C

USB 3.2 Gen 2×2 combina dos carriles de 10 Gbit/s. Su tasa nominal agregada es 20 Gbit/s. [USB-IF, especificación USB 3.2](https://www.usb.org/usb-32-0) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 60 · C

Durante la enumeración USB, el host asigna la dirección del nuevo dispositivo. La comunicación inicial utiliza la dirección predeterminada hasta que la asignación entra en vigor. [USB-IF, especificación USB 2.0](https://www.usb.org/document-library/usb-20-specification) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 61 · D

En la geometría clásica, un cilindro reúne las pistas situadas a la misma distancia del eje en las distintas superficies. Las cabezas pueden acceder a esas pistas sin desplazar el brazo a otro radio. [Bloque II, tema 2, § 5.2](../../bloque-02-tecnologia-basica/tema-02.md#52-discos-duros-magnéticos-hdd).

## Pregunta 62 · C

La transferencia isócrona ofrece intervalos regulares para flujos sensibles al tiempo, como audio. Da prioridad a la continuidad temporal frente a la retransmisión de cada error. [USB-IF, especificación USB 2.0](https://www.usb.org/document-library/usb-20-specification) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb).

## Pregunta 63 · D

El garbage collection consolida páginas válidas en otras ubicaciones. Así libera bloques que pueden borrarse y reutilizarse como espacio disponible. [Kingston, gestión de datos en SSD](https://www.kingston.com/es/ssd/ssd-faq) · [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-unidades-de-estado-sólido-ssd).

## Pregunta 64 · D

El wear leveling distribuye ciclos de escritura y borrado entre los bloques físicos. Su objetivo es evitar que el uso repetido de las mismas zonas acorte la vida útil del dispositivo. [Kingston, gestión de datos en SSD](https://www.kingston.com/es/ssd/ssd-faq) · [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-unidades-de-estado-sólido-ssd).

## Pregunta 65 · D

Wi-Fi Direct permite a dispositivos compatibles formar un grupo para comunicarse entre sí. Uno de ellos coordina el grupo, sin requerir un punto de acceso externo convencional. [Microsoft Learn, Wi-Fi Direct](https://learn.microsoft.com/en-us/windows/win32/nativewifi/about-the-wi-fi-direct-api) · [Bloque II, tema 2, § 2.4](../../bloque-02-tecnologia-basica/tema-02.md#24-bluetooth-wi-fi-y-otras-conexiones-inalámbricas).

## Pregunta 66 · B

Con E/S mapeada en memoria (MMIO), se asignan direcciones del espacio de memoria a registros del dispositivo. La CPU accede a ellos mediante operaciones de lectura y escritura sobre esas direcciones. [Bloque II, tema 2, § 3.2](../../bloque-02-tecnologia-basica/tema-02.md#32-controlador-físico-e-interacción-con-la-cpu).

## Pregunta 67 · A

EDID permite a la pantalla comunicar a la fuente sus modos de imagen admitidos, como resoluciones y frecuencias. La fuente utiliza esos datos para elegir una señal compatible. [Microsoft Learn, información EDID de monitores](https://learn.microsoft.com/en-us/windows-hardware/drivers/display/overriding-monitor-edids) · [Bloque II, tema 2, § 7.4](../../bloque-02-tecnologia-basica/tema-02.md#74-interfaces-de-vídeo) · [Bloque II, tema 2, § 7.5](../../bloque-02-tecnologia-basica/tema-02.md#75-configuración-y-pantallas-táctiles).

## Pregunta 68 · D

Logical Block Addressing (LBA) numera de forma lineal los bloques visibles para el host. La unidad se encarga de traducir esa numeración a su organización física. [Bloque II, tema 2, § 5.2](../../bloque-02-tecnologia-basica/tema-02.md#52-discos-duros-magnéticos-hdd) · [Bloque II, tema 2, § 5.6](../../bloque-02-tecnologia-basica/tema-02.md#56-administración-de-unidades-particiones-y-volúmenes).

## Pregunta 69 · C

Si fallan los discos 1 y 3 se pierde un miembro de cada espejo. Los discos 2 y 4 conservan las copias necesarias para que ambos pares mantengan sus datos. [Oracle Linux, niveles RAID](https://docs.oracle.com/en/operating-systems/oracle-linux/10/stordev/stordev-SoftwareRAIDLevels.html) · [Bloque II, tema 2, § 6.4](../../bloque-02-tecnologia-basica/tema-02.md#64-raid-anidados-raid-01-y-raid-10) · [Bloque II, tema 2, § 6.6](../../bloque-02-tecnologia-basica/tema-02.md#66-reconstrucción-tras-el-fallo-de-un-disco).

## Pregunta 70 · B

La estereolitografía (SLA) dirige un láser sobre una resina líquida fotosensible para curar selectivamente cada capa. Las capas solidificadas forman la pieza. [Formlabs, estereolitografía](https://formlabs.com/es/blog/que-es-la-estereolitografia/) · [Bloque II, tema 2, § 4.1](../../bloque-02-tecnologia-basica/tema-02.md#41-impresoras-y-tecnologías-de-impresión).

## Pregunta 71 · B

iSCSI transporta comandos SCSI sobre TCP/IP. El iniciador accede a las unidades lógicas remotas como almacenamiento de bloques. [RFC 7143, iSCSI](https://datatracker.ietf.org/doc/html/rfc7143) · [Bloque II, tema 2, § 5.7](../../bloque-02-tecnologia-basica/tema-02.md#57-almacenamiento-local-y-compartido).

## Pregunta 72 · B

CUPS administra colas, impresoras y trabajos en sistemas Unix y Linux. Utiliza IPP para comunicarse con clientes y servicios de impresión. [OpenPrinting, CUPS](https://openprinting.github.io/cups/) · [Bloque II, tema 2, § 4.5](../../bloque-02-tecnologia-basica/tema-02.md#45-impresión-local-y-en-red).

## Pregunta 73 · A

Al pasar de 300 a 600 ppp se duplica la cantidad de píxeles de cada eje para el mismo original. El total se multiplica por dos en cada eje y, con los mismos bytes por píxel, el tamaño se cuadruplica. [Bloque II, tema 2, § 8.2](../../bloque-02-tecnologia-basica/tema-02.md#82-sensores-y-parámetros-de-digitalización).

## Pregunta 74 · B

En 1080i, la imagen de 1080 líneas activas se transmite en dos campos. Cada campo contiene líneas alternas que se intercalan con las del otro. [ITU-R BT.709, parámetros de HDTV](https://www.itu.int/rec/R-REC-BT.709) · [Bloque II, tema 2, § 7.2](../../bloque-02-tecnologia-basica/tema-02.md#72-resoluciones-y-representación-del-color) · [Bloque II, tema 2, § 7.4](../../bloque-02-tecnologia-basica/tema-02.md#74-interfaces-de-vídeo).

## Pregunta 75 · B

MSI y MSI-X permiten que un dispositivo PCIe señalice interrupciones mediante mensajes. El dispositivo notifica el evento con una escritura que el sistema interpreta como solicitud de interrupción. [Linux Kernel, interrupciones MSI y MSI-X](https://docs.kernel.org/PCI/msi-howto.html) · [Bloque II, tema 2, § 3.2](../../bloque-02-tecnologia-basica/tema-02.md#32-controlador-físico-e-interacción-con-la-cpu).

## Pregunta 76 · A

USB Type-C define el conector. El soporte de USB4 y de salida de vídeo depende de los protocolos y modos que implemente el puerto, por lo que esas funciones se deben comprobar por separado. [USB-IF, USB Type-C](https://www.usb.org/usb-type-cr-cable-and-connector-specification) · [Bloque II, tema 2, § 2.1](../../bloque-02-tecnologia-basica/tema-02.md#21-interfaces-conectores-y-protocolos) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb) · [Bloque II, tema 2, § 7.4](../../bloque-02-tecnologia-basica/tema-02.md#74-interfaces-de-vídeo).

## Pregunta 77 · A

El miembro menor limita a 2 TB el espacio utilizado en cada disco. Con tres miembros en RAID 5, quedan (3 − 1) × 2 = 4 TB útiles después de dedicar una capacidad equivalente a la paridad. [IBM, niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary) · [Bloque II, tema 2, § 6.3](../../bloque-02-tecnologia-basica/tema-02.md#63-raid-4-raid-5-y-raid-6).

## Pregunta 78 · D

Una MCU recibe los flujos multimedia, combina audio o compone vídeo y distribuye el resultado. La mezcla central distingue su actuación de un reenvío selectivo. [Bloque II, tema 2, § 9.2](../../bloque-02-tecnologia-basica/tema-02.md#92-arquitectura-y-protocolos).

## Pregunta 79 · C

SNMP permite consultar contadores y estados de una impresora de red y recibir avisos. Se utiliza para gestión y monitorización mediante los objetos de su MIB. [RFC 3805, Printer MIB](https://datatracker.ietf.org/doc/html/rfc3805) · [Bloque II, tema 2, § 4.5](../../bloque-02-tecnologia-basica/tema-02.md#45-impresión-local-y-en-red).

## Pregunta 80 · C

V60 identifica una clase de velocidad de vídeo que garantiza al menos 60 MB/s de escritura secuencial en las condiciones de la norma. La cifra se refiere a escritura sostenida. [SD Association, Video Speed Class](https://www.sdcard.org/consumers/about-sd-memory-card-choices/speed-class-standards-for-video-recording/) · [Bloque II, tema 2, § 5.4](../../bloque-02-tecnologia-basica/tema-02.md#54-soportes-ópticos-cintas-y-memorias-extraíbles).

## Pregunta 81 · D

6000 rpm equivalen a 100 revoluciones por segundo. Una vuelta tarda 10 ms y la espera rotacional ideal media es media vuelta, 5 ms. [Bloque II, tema 2, § 5.2](../../bloque-02-tecnologia-basica/tema-02.md#52-discos-duros-magnéticos-hdd).

## Pregunta 82 · B

ISR (Interrupt Service Routine) es la rutina de servicio de interrupción. Se ejecuta al atender un aviso del dispositivo y realiza las operaciones necesarias para reconocerlo o gestionarlo. [Bloque II, tema 2, § 3.2](../../bloque-02-tecnologia-basica/tema-02.md#32-controlador-físico-e-interacción-con-la-cpu).

## Pregunta 83 · B

La impresión térmica directa aplica calor sobre un soporte termosensible para oscurecerlo localmente. La transferencia térmica utiliza, en cambio, una cinta que deposita material sobre el soporte. [Bloque II, tema 2, § 4.1](../../bloque-02-tecnologia-basica/tema-02.md#41-impresoras-y-tecnologías-de-impresión).

## Pregunta 84 · C

SDXC comprende capacidades superiores a 32 GB y hasta 2 TB. Una tarjeta de 128 GB pertenece a ese intervalo. [SD Association, clases de capacidad](https://www.sdcard.org/developers/sd-standard-overview/capacity-sd-sdhc-sdxc-sduc/) · [Bloque II, tema 2, § 5.4](../../bloque-02-tecnologia-basica/tema-02.md#54-soportes-ópticos-cintas-y-memorias-extraíbles).

## Pregunta 85 · A

Con A XOR B = P se recupera B calculando A XOR P, porque aplicar XOR dos veces con A cancela su contribución. 1100 XOR 1010 = 0110. [Bloque II, tema 2, § 6.3](../../bloque-02-tecnologia-basica/tema-02.md#63-raid-4-raid-5-y-raid-6) · [Bloque II, tema 2, § 6.6](../../bloque-02-tecnologia-basica/tema-02.md#66-reconstrucción-tras-el-fallo-de-un-disco).

## Pregunta 86 · D

Un hot spare es una unidad de reserva disponible para incorporarse al conjunto tras el fallo de un miembro activo. La reconstrucción utiliza los datos de las unidades supervivientes. [Linux Kernel, administrador de discos MD](https://docs.kernel.org/admin-guide/md.html) · [Bloque II, tema 2, § 6.6](../../bloque-02-tecnologia-basica/tema-02.md#66-reconstrucción-tras-el-fallo-de-un-disco).

## Pregunta 87 · A

RAID 3 distribuye los datos a nivel de bytes y concentra la paridad en un disco dedicado. RAID 4 se diferencia en que usa franjas por bloques. [IBM Redbooks, RAID 3 y RAID 4](https://www.redbooks.ibm.com/redpapers/pdfs/redp5234.pdf#page=21) · [Bloque II, tema 2, § 6.2](../../bloque-02-tecnologia-basica/tema-02.md#62-raid-2-y-raid-3).

## Pregunta 88 · A

RAID 6 dedica una capacidad equivalente a dos miembros a la doble paridad. Seis discos de 2 TB proporcionan (6 − 2) × 2 = 8 TB útiles teóricos. [IBM, niveles RAID](https://www.ibm.com/docs/en/power10/9786-42H?topic=overview-raid-level-summary) · [Bloque II, tema 2, § 6.3](../../bloque-02-tecnologia-basica/tema-02.md#63-raid-4-raid-5-y-raid-6).

## Pregunta 89 · B

El spooling guarda trabajos en una cola para atenderlos de forma diferida. Así, la aplicación puede seguir ejecutándose mientras la impresora procesa los trabajos en orden. [Bloque II, tema 2, § 3.3](../../bloque-02-tecnologia-basica/tema-02.md#33-caching-buffering-y-spooling) · [Bloque II, tema 2, § 4.4](../../bloque-02-tecnologia-basica/tema-02.md#44-lenguajes-de-impresión-y-gestión-de-trabajos).

## Pregunta 90 · A

El escáner cenital captura páginas desde arriba. Permite tratar libros encuadernados y materiales frágiles apoyados sobre una base que limita la apertura y la presión. [Library of Congress, directrices de digitalización](https://www.loc.gov/preservation/resources/rt/guide/guid_dig.html) · [Bloque II, tema 2, § 8.1](../../bloque-02-tecnologia-basica/tema-02.md#81-escáneres-y-captura-de-documentos).

## Pregunta 91 · C

Una impresora LED usa una matriz de diodos para exponer el fotoconductor. Esa etapa forma la imagen electrostática que después se revela con tóner. [Bloque II, tema 2, § 4.1](../../bloque-02-tecnologia-basica/tema-02.md#41-impresoras-y-tecnologías-de-impresión) · [Bloque II, tema 2, § 4.2](../../bloque-02-tecnologia-basica/tema-02.md#42-funcionamiento-de-una-impresora-láser).

## Pregunta 92 · B

`devmgmt.msc` abre el complemento Administrador de dispositivos de la consola de Microsoft. Desde allí se pueden consultar los dispositivos y sus controladores. [Microsoft Learn, Administrador de dispositivos](https://learn.microsoft.com/en-us/windows-hardware/drivers/install/using-device-manager) · [Bloque II, tema 2, § 3.1](../../bloque-02-tecnologia-basica/tema-02.md#31-detección-instalación-y-controladores).

## Pregunta 93 · A

CPS significa caracteres por segundo. Es una unidad habitual para la velocidad de impresoras matriciales cuyo rendimiento se mide línea a línea. [Bloque II, tema 2, § 4.3](../../bloque-02-tecnologia-basica/tema-02.md#43-características-y-consumibles).

## Pregunta 94 · D

Bluetooth utiliza la banda ISM de 2,4 GHz. Dentro de esa banda, sus modos distribuyen la comunicación entre distintos canales. [Bluetooth SIG, banda de operación](https://www.bluetooth.com/learn-about-bluetooth/key-attributes/reliability/) · [Bloque II, tema 2, § 2.4](../../bloque-02-tecnologia-basica/tema-02.md#24-bluetooth-wi-fi-y-otras-conexiones-inalámbricas).

## Pregunta 95 · A

El VID identifica al proveedor USB y el PID identifica el producto dentro de la asignación de ese proveedor. El host puede leer ambos durante la enumeración. [USB-IF, especificación USB 2.0](https://www.usb.org/document-library/usb-20-specification) · [Bloque II, tema 2, § 2.2](../../bloque-02-tecnologia-basica/tema-02.md#22-usb) · [Bloque II, tema 2, § 3.1](../../bloque-02-tecnologia-basica/tema-02.md#31-detección-instalación-y-controladores).

## Pregunta 96 · A

Un DVD de una cara y doble capa ofrece una capacidad nominal habitual de 8,5 GB. Las dos capas permiten almacenar más información en la misma cara. [Ecma, DVD de solo lectura de 120 mm](https://ecma-international.org/publications-and-standards/standards/ecma-267/) · [Bloque II, tema 2, § 5.4](../../bloque-02-tecnologia-basica/tema-02.md#54-soportes-ópticos-cintas-y-memorias-extraíbles).

## Pregunta 97 · C

SIP señaliza el establecimiento, la modificación y la finalización de sesiones multimedia. Una vez negociada la sesión, el medio puede transportarse mediante RTP o SRTP. [RFC 3261, SIP](https://datatracker.ietf.org/doc/html/rfc3261) · [Bloque II, tema 2, § 9.2](../../bloque-02-tecnologia-basica/tema-02.md#92-arquitectura-y-protocolos).

## Pregunta 98 · B

El fusor aplica calor y presión para fijar el tóner depositado sobre el papel. Esta etapa se realiza después de que el tóner se haya transferido desde el fotoconductor. [Bloque II, tema 2, § 4.2](../../bloque-02-tecnologia-basica/tema-02.md#42-funcionamiento-de-una-impresora-láser).

## Pregunta 99 · D

Un disco 512e escribe en sectores físicos de 4096 B y presenta sectores lógicos de 512 B al sistema. La letra «e» indica esa emulación. [Seagate, tamaño de sectores lógicos y físicos](https://www.seagate.com/es/es/support/kb/how-to-change-sector-size-on-sata-or-sas-drives-using-seachest/) · [Bloque II, tema 2, § 5.2](../../bloque-02-tecnologia-basica/tema-02.md#52-discos-duros-magnéticos-hdd) · [Bloque II, tema 2, § 5.6](../../bloque-02-tecnologia-basica/tema-02.md#56-administración-de-unidades-particiones-y-volúmenes).

## Pregunta 100 · B

La Flash Translation Layer, o FTL, mantiene el mapeo entre las direcciones lógicas y las ubicaciones físicas en la memoria NAND. Permite que la unidad reorganice datos sin cambiar las direcciones visibles para el sistema. [Kingston, gestión de datos en SSD](https://www.kingston.com/es/ssd/ssd-faq) · [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-unidades-de-estado-sólido-ssd).
