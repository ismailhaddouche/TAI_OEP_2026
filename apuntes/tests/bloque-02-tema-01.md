# Test II.1. Informática básica. Representación y comunicación de la información: elementos constitutivos de un sistema de información. Características y funciones. Arquitectura de ordenadores. Componentes internos de los equipos microinformáticos.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** Un valor escalar Unicode U+1F600 se representa en UTF-16 mediante:

- a) Dos unidades de código de 16 bits.
- b) Tres unidades de código de 16 bits.
- c) Una unidad de código de 16 bits.
- d) Cuatro unidades de código de 16 bits.

**2.** ¿Cuál es la representación hexadecimal del número decimal 173?

- a) AD.
- b) A3.
- c) DA.
- d) B3.

**3.** Según PCI-SIG, ¿qué tasa nominal por carril corresponde a PCIe 7.0?

- a) 128 GT/s.
- b) 256 GT/s.
- c) 32 GT/s.
- d) 64 GT/s.

**4.** Se almacena 0xA1B2C3D4 en cuatro bytes en little-endian. ¿Cuál es el orden desde la dirección menor?

- a) D4 C3 B2 A1.
- b) A1 B2 C3 D4.
- c) 4D 3C 2B 1A.
- d) B2 A1 D4 C3.

**5.** Al delimitar la ISA de un procesador, señale el aspecto que se está especificando.

- a) El sistema de refrigeración de la CPU.
- b) El proceso de fabricación física de los transistores exclusivamente.
- c) La geometría mecánica de la placa base.
- d) El contrato funcional entre software y procesador, incluidos registros e instrucciones.

**6.** ¿Cómo se amplía 10110110 de 8 a 16 bits conservando su valor en complemento a dos?

- a) 1011011010110110.
- b) 1111111110110110.
- c) 1011011000000000.
- d) 0000000010110110.

**7.** Considerando únicamente la codificación 128b/130b, ¿qué rendimiento teórico aproximado por sentido ofrece un enlace PCIe 3.0 x4, antes de otras sobrecargas?

- a) 32 GB/s.
- b) 3,94 GB/s.
- c) 7,88 GB/s.
- d) 4,92 GB/s.

**8.** Una memoria DDR funciona a 3600 MT/s con CL18. ¿Cuál es la componente CAS ideal de la latencia?

- a) 18 ns.
- b) 5 ns.
- c) 10 ns.
- d) 20 ns.

**9.** Señale la afirmación correcta sobre RISC y CISC:

- a) Arm y RISC-V son ejemplos de arquitecturas de tradición RISC.
- b) Una ISA RISC no puede utilizar memoria caché.
- c) Toda arquitectura RISC ejecuta necesariamente cada instrucción en un ciclo.
- d) CISC impide el uso de segmentación.

**10.** Una caché de correspondencia directa tiene 16 líneas. ¿En qué línea se coloca el bloque 39 si se numeran desde 0 y se usa módulo 16?

- a) 3.
- b) 9.
- c) 15.
- d) 7.

**11.** Antes de leer una posición de memoria, el procesador guarda su dirección. Indique en qué registro del modelo conceptual se encuentra.

- a) IR.
- b) Acumulador.
- c) MDR.
- d) MAR.

**12.** ¿Cuántas posiciones comprende ASCII de 7 bits?

- a) 256.
- b) 255.
- c) 128.
- d) 127.

**13.** ¿Qué caracteriza a PCI Express frente al bus PCI convencional?

- a) Enlaces serie punto a punto organizados en carriles.
- b) Bus paralelo compartido de 32 bits necesariamente.
- c) Comunicación simplex en cada carril.
- d) Una frecuencia única independiente de la generación.

**14.** Una organización quiere integrar en un solo sistema sus procesos y recursos de distintas áreas. Seleccione el tipo de sistema adecuado.

- a) ERP.
- b) ISA.
- c) CRC.
- d) FPU.

**15.** ¿Cuál de estos patrones de error no detecta un mecanismo de paridad simple?

- a) La inversión de un único bit.
- b) La inversión de cinco bits.
- c) La inversión de tres bits.
- d) La inversión simultánea de dos bits.

**16.** Convierta `11010110` de binario sin signo a decimal.

- a) 222.
- b) 214.
- c) 218.
- d) 206.

**17.** ¿Qué conjunto de señales permite seleccionar una posición de memoria en el modelo clásico de buses?

- a) Bus de datos.
- b) Bus de direcciones.
- c) Bus de control exclusivamente.
- d) Bus de alimentación.

**18.** ¿Qué afirma correctamente el uso de ECC en memoria?

- a) Elimina todos los errores posibles sin limitación.
- b) La corrección interna de DDR5 garantiza por sí sola ECC de extremo a extremo.
- c) Requiere soporte del sistema para la protección de extremo a extremo correspondiente.
- d) Convierte la DRAM en memoria no volátil.

**19.** Un programa vuelve a consultar un dato que acaba de utilizar. ¿A qué principio de localidad corresponde este comportamiento?

- a) Localidad temporal.
- b) Localidad semántica.
- c) Localidad espacial.
- d) Localidad física necesariamente.

**20.** ¿Qué tipo de memoria se borra mediante radiación ultravioleta en su implementación clásica?

- a) SRAM.
- b) PROM.
- c) EEPROM.
- d) EPROM.

**21.** Un periférico debe transferir un bloque a memoria sin que la CPU copie los datos uno a uno. Indique el mecanismo que permite hacerlo.

- a) Predicción de saltos.
- b) Sondeo activo.
- c) DMA.
- d) E/S programada sin DMA.

**22.** ¿Qué mecanismo utiliza operaciones polinómicas binarias para detectar errores accidentales?

- a) UTF-16.
- b) ASCII.
- c) CRC.
- d) BCD.

**23.** ¿Qué afirmación es correcta respecto de M.2 y NVMe?

- a) Todo dispositivo M.2 utiliza exclusivamente SATA.
- b) M.2 es un formato físico y NVMe un protocolo de acceso a almacenamiento no volátil.
- c) NVMe es el nombre de un factor de forma de placa base.
- d) M.2 exige siempre NVMe.

**24.** Para reducir las esperas que provocan las instrucciones de salto se recurre a:

- a) Codificación Gray.
- b) Refresco de DRAM.
- c) Predicción de saltos.
- d) Write-through.

**25.** ¿Qué tecnología se utiliza habitualmente en las cachés integradas del procesador?

- a) NAND Flash.
- b) EPROM.
- c) DRAM convencional.
- d) SRAM.

**26.** ¿Qué número octal equivale al binario 101110011?

- a) 573.
- b) 631.
- c) 273.
- d) 563.

**27.** Un modo de direccionamiento calcula la dirección efectiva sumando 0x1000 y un desplazamiento 0x24. ¿Cuál es la dirección resultante?

- a) 0x1240.
- b) 0x0FDC.
- c) 0x10024.
- d) 0x1024.

**28.** ¿Cuántos bits corresponden a signo, exponente y fracción, respectivamente, en IEEE 754 binary64?

- a) 1, 12 y 51.
- b) 1, 10 y 53.
- c) 1, 11 y 52.
- d) 1, 8 y 55.

**29.** Aplique una ley de De Morgan a `NOT (A AND B)` y seleccione la expresión equivalente.

- a) NOT A OR NOT B.
- b) A XOR B.
- c) A OR B.
- d) NOT A AND NOT B.

**30.** Si un procesador completa una media de dos instrucciones por ciclo a 2 GHz, ¿cuál es su tasa media en MIPS?

- a) 4000.
- b) 1000.
- c) 8000.
- d) 2000.

**31.** ¿Qué parámetro de memoria indica el retardo entre la activación de fila y el acceso a columna?

- a) tRP.
- b) CL exclusivamente.
- c) tRAS.
- d) tRCD.

**32.** ¿Qué dimensiones habituales tiene una placa Mini-ITX?

- a) 305 × 244 mm.
- b) 170 × 170 mm.
- c) 305 × 305 mm.
- d) 244 × 244 mm.

**33.** Identifique el componente especializado en acelerar determinadas operaciones de redes neuronales.

- a) POST.
- b) NPU.
- c) RTC.
- d) VRM.

**34.** ¿Cuántos caracteres produce Base64 con relleno al codificar 10 octetos, sin saltos de línea?

- a) 16.
- b) 12.
- c) 20.
- d) 14.

**35.** ¿Qué componente de la placa base regula la tensión de alimentación del procesador?

- a) FPU.
- b) VRM.
- c) TLB.
- d) PCH exclusivamente.

**36.** ¿Cuál es el resultado de sumar 101101 y 11101 en binario sin limitar la longitud?

- a) 1010010.
- b) 1000010.
- c) 1001010.
- d) 1001001.

**37.** La tasa nominal de PCIe 4.0 por carril es:

- a) 32 GT/s.
- b) 64 GT/s.
- c) 8 GT/s.
- d) 16 GT/s.

**38.** ¿Cuál es el exponente real de un número normal binary32 cuyo campo de exponente contiene 130, leído como entero sin signo?

- a) −3.
- b) 130.
- c) 3.
- d) 2.

**39.** En muchas plataformas Intel modernas, ¿qué enlace conecta el procesador con el chipset PCH?

- a) SATA.
- b) DMI.
- c) FSB en todos los casos.
- d) AGP.

**40.** Un espacio de direcciones de 36 bits direccionable por bytes tiene una capacidad teórica de:

- a) 64 GiB.
- b) 4 GiB.
- c) 36 GiB.
- d) 64 TiB.

**41.** Se necesita una codificación que incluya el símbolo del euro, ausente de ISO/IEC 8859-1. Seleccione la opción que lo incorpora.

- a) BCD 8421.
- b) Código Gray.
- c) ASCII.
- d) ISO/IEC 8859-15.

**42.** Una caché de 32 KiB de datos utiliza líneas de 64 bytes y cuatro vías. ¿Cuántos conjuntos tiene?

- a) 512.
- b) 256.
- c) 128.
- d) 64.

**43.** En una instrucción que contiene directamente el valor literal de un operando, ¿qué modo de direccionamiento se utiliza?

- a) Indirecto.
- b) Directo a memoria.
- c) Relativo.
- d) Inmediato.

**44.** ¿Qué algoritmo utiliza DEFLATE junto con la codificación Huffman?

- a) LZ77.
- b) AES.
- c) RSA.
- d) CRC-32.

**45.** Un fichero de 24 MB se transmite a 96 Mbit/s. Usando unidades decimales y sin contar sobrecargas ni retardos, ¿cuánto tarda la transmisión?

- a) 24 s.
- b) 0,25 s.
- c) 8 s.
- d) 2 s.

**46.** Entre la arquitectura Harvard clásica y la von Neumann clásica, señale la diferencia que caracteriza a Harvard.

- a) Uso necesario de instrucciones CISC.
- b) Ausencia de memoria principal.
- c) Memorias y caminos de acceso separados para instrucciones y datos.
- d) Uso exclusivo de registros de coma flotante.

**47.** Una segmentación ideal de cinco etapas completa ocho instrucciones sin esperas. ¿Cuántos ciclos requiere?

- a) 13.
- b) 12.
- c) 40.
- d) 8.

**48.** ¿Qué propiedad caracteriza al código Gray reflejado?

- a) Dos valores consecutivos difieren en un bit.
- b) Cada cifra decimal ocupa dos bits.
- c) Dos valores consecutivos difieren en todos los bits.
- d) Corrige cualquier error de dos bits.

**49.** En transmisión asíncrona clásica, ¿qué elementos permiten delimitar una unidad de transmisión?

- a) Bits de inicio y parada.
- b) Una dirección física de memoria.
- c) Un registro de propósito general.
- d) Únicamente una señal de reloj compartida continua.

**50.** Un equipo tiene Secure Boot habilitado y correctamente configurado en UEFI. Indique para qué se utiliza durante el arranque.

- a) Sustituir las comprobaciones de identidad del usuario.
- b) Cifrar necesariamente todo el disco de almacenamiento.
- c) Verificar la autorización de las imágenes UEFI que intervienen en el arranque.
- d) Impedir la actualización del firmware en cualquier circunstancia.

**51.** ¿Qué tecnología permite mantener varios hilos arquitectónicos simultáneos en un núcleo físico?

- a) NTP.
- b) ECC.
- c) SMT.
- d) DMA.

**52.** ¿Cuál es la representación de −37 en complemento a dos de 8 bits?

- a) 00100101.
- b) 11011011.
- c) 10100101.
- d) 11011010.

**53.** Una CPU ejecuta 600 millones de instrucciones con CPI medio de 1,5 y frecuencia de 3 GHz. ¿Cuál es el tiempo de CPU?

- a) 0,2 s.
- b) 0,3 s.
- c) 0,45 s.
- d) 3 s.

**54.** Al sustituir una línea de caché se elige aquella cuyo último acceso fue el más antiguo. La política descrita es:

- a) LRU.
- b) LFU.
- c) Write-back.
- d) FIFO.

**55.** ¿Qué fracción decimal tiene representación binaria finita exacta?

- a) 0,2.
- b) 0,3.
- c) 0,1.
- d) 0,375.

**56.** ¿Qué finalidad tiene la coherencia de caché en un sistema multinúcleo?

- a) Eliminar todas las interrupciones de E/S.
- b) Mantener coherentes las copias de datos compartidos entre núcleos.
- c) Aumentar automáticamente la capacidad de RAM instalada.
- d) Sustituir la traducción de direcciones virtuales.

**57.** En una caché asociativa de dos vías, ¿dónde puede ubicarse un bloque de memoria?

- a) En dos conjuntos diferentes simultáneamente.
- b) En cualquier línea de toda la caché, independientemente del conjunto.
- c) En una única línea fija de su conjunto.
- d) En cualquiera de las dos líneas de su conjunto.

**58.** Un informe se adapta a las necesidades de quien lo recibe. Identifique la característica de la información que se está valorando.

- a) Pertinencia.
- b) Oportunidad.
- c) Confidencialidad.
- d) Consistencia.

**59.** ¿Qué contiene principalmente la TLB?

- a) Los datos completos de todas las páginas activas.
- b) Traducciones recientes de direcciones virtuales a físicas.
- c) Las instrucciones de la FPU.
- d) Los programas de arranque del sistema.

**60.** En el modelo conceptual del procesador, indique el registro que conserva la dirección de la siguiente instrucción.

- a) MAR.
- b) PC.
- c) MDR.
- d) IR.

**61.** ¿Cuántos bytes contiene exactamente 3 MiB?

- a) 3 145 728.
- b) 3 072 000.
- c) 3 000 000.
- d) 3 221 225.

**62.** ¿Qué diferencia caracteriza a DDR SDRAM respecto de SDR SDRAM?

- a) Transfiere datos en ambos flancos de la señal de reloj de datos.
- b) No necesita sincronización.
- c) Transfiere exclusivamente en el flanco ascendente.
- d) Es necesariamente no volátil.

**63.** Una modulación emplea 16 símbolos equiprobables codificados con 4 bits cada uno y transmite 2400 símbolos/s. ¿Cuál es su tasa binaria bruta?

- a) 38 400 bit/s.
- b) 9600 bit/s.
- c) 2400 bit/s.
- d) 4800 bit/s.

**64.** ¿Qué valor decimal representa 101,101 en base dos?

- a) 5,125.
- b) 5,75.
- c) 5,375.
- d) 5,625.

**65.** ¿Qué magnitud mide MFLOPS?

- a) Megabytes transferidos por segundo.
- b) Millones de instrucciones de cualquier tipo por ciclo.
- c) Millones de fallos de página por segundo.
- d) Millones de operaciones de coma flotante por segundo.

**66.** Dos canales independientes de 64 bits trabajan a 3200 MT/s cada uno. ¿Cuál es su ancho de banda agregado teórico?

- a) 51,2 GB/s.
- b) 12,8 GB/s.
- c) 102,4 GB/s.
- d) 25,6 GB/s.

**67.** Durante la digitalización, cada medida de amplitud se asigna a un nivel de un conjunto discreto. Identifique esa operación.

- a) Multiplexación.
- b) Muestreo.
- c) Modulación de portadora.
- d) Cuantificación.

**68.** En IEEE 754 binary32, ¿qué representa un patrón con los ocho bits del campo de exponente a uno y un campo de fracción distinto de cero?

- a) Un número subnormal.
- b) Un infinito necesariamente.
- c) Un cero con signo.
- d) NaN.

**69.** ¿Qué valor representa el patrón hexadecimal 0xC1200000 interpretado como IEEE 754 binary32?

- a) −20.
- b) −8.
- c) 10.
- d) −10.

**70.** ¿Qué técnica de E/S consiste en consultar repetidamente el estado de un dispositivo?

- a) SMT.
- b) Interrupción por evento.
- c) Polling.
- d) DMA.

**71.** Seleccione la codificación de la cifra decimal `8` en exceso a 3.

- a) 1011.
- b) 1110.
- c) 1000.
- d) 1100.

**72.** Para proteger la palabra 1011011 con un único bit de paridad par, ¿qué valor debe tener ese bit?

- a) El valor depende del orden de transmisión.
- b) No puede establecerse para una palabra de siete bits.
- c) 1.
- d) 0.

**73.** Un código Hamming con distancia mínima 3 permite garantizar la corrección de:

- a) Dos errores de bit por palabra.
- b) Tres errores de bit por palabra.
- c) Cualquier número de errores.
- d) Un error de bit por palabra codificada.

**74.** Un procesador aplica una misma instrucción a ocho elementos de un vector. ¿Qué clase de Flynn corresponde a esta operación?

- a) SISD.
- b) MIMD.
- c) SIMD.
- d) MISD.

**75.** Al sumar `01111100` y `00000100` en 8 bits, ¿hay acarreo de salida o desbordamiento en complemento a dos?

- a) Ambos indicadores.
- b) Desbordamiento con signo sin acarreo de salida.
- c) Ninguno de los dos.
- d) Acarreo de salida sin desbordamiento con signo.

**76.** Una dirección virtual de 32 bits utiliza páginas de 4 KiB. ¿Cuántos bits corresponden al número de página?

- a) 12.
- b) 20.
- c) 22.
- d) 16.

**77.** Cuatro núcleos ejecutan flujos independientes de instrucciones sobre datos diferentes. ¿Qué clasificación de Flynn describe el conjunto?

- a) MISD.
- b) SIMD.
- c) MIMD.
- d) SISD.

**78.** ¿Qué unidad realiza operaciones aritméticas y lógicas con operandos enteros?

- a) ALU.
- b) TLB.
- c) MMU.
- d) Controlador DMA.

**79.** ¿Qué representación tiene el decimal 79 en BCD 8421?

- a) 0100 1111.
- b) 0111 1001.
- c) 1001 0111.
- d) 0111 1010.

**80.** ¿Qué registro conceptual contiene los datos que se transfieren hacia o desde memoria?

- a) MAR.
- b) PC.
- c) SP.
- d) MDR.

**81.** Calcule la capacidad total de una memoria de 8192 palabras de 32 bits cada una.

- a) 256 KiB.
- b) 32 KiB.
- c) 8 KiB.
- d) 32 MiB.

**82.** ¿Qué resultado produce 10101100 XOR 11001010?

- a) 11101110.
- b) 10001000.
- c) 01100110.
- d) 00100110.

**83.** ¿Qué formato de módulo RAM compacto se utiliza habitualmente en portátiles compatibles?

- a) M.2 NVMe.
- b) SO-DIMM.
- c) ATX.
- d) RDIMM exclusivamente.

**84.** ¿Qué tasa binaria requiere audio PCM de 48 kHz, 24 bits por muestra y dos canales?

- a) 2 304 000 bit/s.
- b) 2 048 000 bit/s.
- c) 1 152 000 bit/s.
- d) 288 000 bit/s.

**85.** En la variante base64url, ¿qué símbolos sustituyen a + y /, respectivamente?

- a) Guion bajo y guion ASCII.
- b) Punto y coma.
- c) Dos puntos y punto.
- d) Guion (-) y guion bajo (_).

**86.** ¿Qué intervalo representan 12 bits en complemento a dos?

- a) −2047 a 2047.
- b) −2048 a 2047.
- c) 0 a 4095.
- d) −4096 a 4095.

**87.** En un mismo ciclo, un procesador puede ejecutar varias operaciones en distintas unidades de ejecución. Identifique la técnica que lo permite.

- a) Correspondencia directa de caché.
- b) Codificación BCD.
- c) Arquitectura superescalar.
- d) Sondeo de dispositivos.

**88.** Al sumar `11111110` y `00000010` en 8 bits, ¿hay acarreo de salida o desbordamiento en complemento a dos?

- a) Ambos indicadores.
- b) Desbordamiento con signo, sin acarreo de salida.
- c) Ninguno de los dos.
- d) Acarreo de salida, sin desbordamiento con signo.

**89.** ¿Cuál es el ancho de banda teórico de un canal de memoria de 64 bits a 4800 MT/s?

- a) 76,8 GB/s.
- b) 4,8 GB/s.
- c) 38,4 GB/s.
- d) 19,2 GB/s.

**90.** ¿Qué técnica solapa distintas etapas de ejecución de varias instrucciones?

- a) Paginación.
- b) Pipeline.
- c) DMA.
- d) Cuantificación.

**91.** ¿Qué componente de una instrucción identifica la operación a ejecutar?

- a) Bit de paridad.
- b) Desplazamiento necesariamente.
- c) Opcode.
- d) Dirección de retorno.

**92.** Una señal analógica contiene frecuencias de hasta 6 kHz. ¿Cuál de estas frecuencias de muestreo permite reconstruirla idealmente según el criterio de Nyquist?

- a) 16 kHz.
- b) 6 kHz.
- c) 10 kHz.
- d) 8 kHz.

**93.** ¿Qué memoria requiere refresco periódico de sus celdas mientras está alimentada?

- a) PROM.
- b) EEPROM.
- c) DRAM.
- d) SRAM.

**94.** Interprete el patrón `11100101` como un entero de 8 bits en complemento a dos y señale su valor.

- a) −27.
- b) −101.
- c) 229.
- d) −26.

**95.** ¿Cuántos bytes ocupan en UTF-8 los tres caracteres `A` (U+0041), `ñ` (U+00F1) y `€` (U+20AC), sin BOM ni terminador?

- a) 3.
- b) 9.
- c) 5.
- d) 6.

**96.** ¿Qué implica necesariamente un fallo de TLB?

- a) Se ha producido una interrupción de disco.
- b) La memoria física está llena.
- c) No se ha encontrado la traducción solicitada en esa caché de traducciones.
- d) La página no está presente en RAM.

**97.** En una imagen RGB de 800 × 600 píxeles y 24 bits por píxel, sin relleno ni cabeceras, ¿qué tamaño ocupan los datos?

- a) 1 920 000 B.
- b) 480 000 B.
- c) 1 440 000 B.
- d) 11 520 000 B.

**98.** Una escritura en caché también actualiza de inmediato el nivel inferior. La política de escritura es:

- a) Write-back.
- b) FIFO.
- c) Write-through.
- d) LRU.

**99.** En una comunicación que permite transmitir en ambas direcciones, pero no simultáneamente, el modo es:

- a) Full-duplex.
- b) Half-duplex.
- c) Simplex.
- d) Síncrono necesariamente.

**100.** ¿Qué tipo de sistema se orienta al registro de transacciones habituales de una organización?

- a) CRM como función exclusiva.
- b) TPS.
- c) DSS.
- d) EIS.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 26 | D | 51 | C | 76 | B |
| 2 | A | 27 | D | 52 | B | 77 | C |
| 3 | A | 28 | C | 53 | B | 78 | A |
| 4 | A | 29 | A | 54 | A | 79 | B |
| 5 | D | 30 | A | 55 | D | 80 | D |
| 6 | B | 31 | D | 56 | B | 81 | B |
| 7 | B | 32 | B | 57 | D | 82 | C |
| 8 | C | 33 | B | 58 | A | 83 | B |
| 9 | A | 34 | A | 59 | B | 84 | A |
| 10 | D | 35 | B | 60 | B | 85 | D |
| 11 | D | 36 | C | 61 | A | 86 | B |
| 12 | C | 37 | D | 62 | A | 87 | C |
| 13 | A | 38 | C | 63 | B | 88 | D |
| 14 | A | 39 | B | 64 | D | 89 | C |
| 15 | D | 40 | A | 65 | D | 90 | B |
| 16 | B | 41 | D | 66 | A | 91 | C |
| 17 | B | 42 | C | 67 | D | 92 | A |
| 18 | C | 43 | D | 68 | D | 93 | C |
| 19 | A | 44 | A | 69 | D | 94 | A |
| 20 | D | 45 | D | 70 | C | 95 | D |
| 21 | C | 46 | C | 71 | A | 96 | C |
| 22 | C | 47 | B | 72 | C | 97 | C |
| 23 | B | 48 | A | 73 | D | 98 | C |
| 24 | C | 49 | A | 74 | C | 99 | B |
| 25 | D | 50 | C | 75 | B | 100 | B |
