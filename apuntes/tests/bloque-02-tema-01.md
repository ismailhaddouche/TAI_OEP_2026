# Test II.1. Informática básica. Representación y comunicación de la información: elementos constitutivos de un sistema de información. Características y funciones. Arquitectura de ordenadores. Componentes internos de los equipos microinformáticos.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** Un valor escalar Unicode U+1F600 se representa en UTF-16 mediante:

- a) Una unidad de código de 16 bits.
- b) Dos unidades de código de 16 bits.
- c) Cuatro unidades de código de 16 bits.
- d) Tres unidades de código de 16 bits.

**2.** ¿Cuál es la representación hexadecimal del número decimal 173?

- a) A3.
- b) AD.
- c) B3.
- d) DA.

**3.** Según PCI-SIG, ¿qué tasa nominal por carril corresponde a PCIe 7.0?

- a) 128 GT/s.
- b) 256 GT/s.
- c) 64 GT/s.
- d) 32 GT/s.

**4.** Un enlace envía un bit detrás de otro por una línea de datos y usa una línea de reloj común para indicar cuándo leerlos. ¿Cómo se clasifica la transmisión?

- a) Serie y síncrona.
- b) Serie y asíncrona.
- c) Paralela y síncrona.
- d) Paralela y asíncrona.

**5.** Al delimitar la ISA de un procesador, señale el aspecto que se está especificando.

- a) La tecnología de fabricación, el tamaño de los transistores y su disposición física.
- b) El repertorio de instrucciones y los registros que el procesador expone al software.
- c) Las dimensiones del encapsulado y los requisitos de refrigeración del chip.
- d) La profundidad del cauce y el número de unidades de ejecución de un modelo concreto.

**6.** ¿Cómo se amplía 10110110 de 8 a 16 bits conservando su valor en complemento a dos?

- a) 1011011000000000.
- b) 1011011010110110.
- c) 1111111110110110.
- d) 0000000010110110.

**7.** Considerando únicamente la codificación 128b/130b, ¿qué rendimiento teórico aproximado por sentido ofrece un enlace PCIe 3.0 x4, antes de otras sobrecargas?

- a) 3,94 GB/s.
- b) 7,88 GB/s.
- c) 4,92 GB/s.
- d) 32 GB/s.

**8.** Una memoria DDR funciona a 3600 MT/s con CL18. ¿Cuál es la componente CAS ideal de la latencia?

- a) 5 ns.
- b) 18 ns.
- c) 20 ns.
- d) 10 ns.

**9.** Señale la afirmación correcta sobre RISC y CISC:

- a) CISC impide el uso de segmentación.
- b) Arm y RISC-V son ejemplos de arquitecturas de tradición RISC.
- c) El conjunto de instrucciones RISC fija la ejecución en un ciclo por instrucción.
- d) Una ISA RISC no puede utilizar memoria caché.

**10.** Una caché de correspondencia directa tiene 16 líneas. ¿En qué línea se coloca el bloque 39 si se numeran desde 0 y se usa módulo 16?

- a) 7.
- b) 9.
- c) 15.
- d) 3.

**11.** Antes de leer una posición de memoria, el procesador guarda su dirección. Indique en qué registro del modelo conceptual se encuentra.

- a) IR.
- b) MAR.
- c) MDR.
- d) Acumulador.

**12.** ¿Cuántas posiciones comprende ASCII de 7 bits?

- a) 256.
- b) 255.
- c) 128.
- d) 127.

**13.** ¿Qué caracteriza a PCI Express frente al bus PCI convencional?

- a) Comunicación simplex en cada carril.
- b) Una frecuencia única independiente de la generación.
- c) Enlaces serie punto a punto organizados en carriles.
- d) Bus paralelo compartido de 32 bits.

**14.** Una organización quiere integrar en un solo sistema sus procesos y recursos de distintas áreas. Seleccione el tipo de sistema adecuado.

- a) FPU.
- b) ERP.
- c) ISA.
- d) CRC.

**15.** ¿Cuál de estos patrones de error no detecta un mecanismo de paridad simple?

- a) La inversión de cinco bits.
- b) La inversión de tres bits.
- c) La inversión simultánea de dos bits.
- d) La inversión de un único bit.

**16.** Convierta `11010110` de binario sin signo a decimal.

- a) 218.
- b) 222.
- c) 214.
- d) 206.

**17.** Para efectuar una lectura de memoria, la CPU coloca en las líneas correspondientes la posición que desea consultar. Identifique el conjunto de líneas que transporta esa información, antes de recibir los datos.

- a) Bus de direcciones.
- b) Bus de control.
- c) Bus de alimentación.
- d) Bus de datos.

**18.** ¿Qué afirma correctamente el uso de ECC en memoria?

- a) Convierte la DRAM en memoria no volátil.
- b) La corrección interna de DDR5 garantiza por sí sola ECC de extremo a extremo.
- c) Elimina todos los errores posibles sin limitación.
- d) Requiere soporte del sistema para la protección de extremo a extremo correspondiente.

**19.** Un programa vuelve a consultar un dato que acaba de utilizar. ¿A qué principio de localidad corresponde este comportamiento?

- a) Localidad semántica.
- b) Localidad física.
- c) Localidad temporal.
- d) Localidad espacial.

**20.** ¿Qué tipo de memoria se borra mediante radiación ultravioleta en su implementación clásica?

- a) EEPROM.
- b) SRAM.
- c) PROM.
- d) EPROM.

**21.** Un periférico debe transferir un bloque a memoria sin que la CPU copie los datos uno a uno. Indique el mecanismo que permite hacerlo.

- a) Predicción de saltos.
- b) E/S programada sin DMA.
- c) Sondeo activo.
- d) DMA.

**22.** ¿Qué mecanismo utiliza operaciones polinómicas binarias para detectar errores accidentales?

- a) BCD.
- b) ASCII.
- c) UTF-16.
- d) CRC.

**23.** ¿Qué afirmación es correcta respecto de M.2 y NVMe?

- a) M.2 es la denominación del conector definido por el protocolo NVMe.
- b) M.2 es un formato físico y NVMe un protocolo de acceso a almacenamiento no volátil.
- c) M.2 designa una variante del protocolo SATA.
- d) NVMe es el nombre de un factor de forma de placa base.

**24.** Para reducir las esperas que provocan las instrucciones de salto se recurre a:

- a) Write-through.
- b) Predicción de saltos.
- c) Codificación Gray.
- d) Refresco de DRAM.

**25.** ¿Qué tecnología se utiliza habitualmente en las cachés integradas del procesador?

- a) SRAM.
- b) NAND Flash.
- c) EPROM.
- d) DRAM convencional.

**26.** ¿Qué número octal equivale al binario 101110011?

- a) 563.
- b) 631.
- c) 573.
- d) 273.

**27.** Un modo de direccionamiento calcula la dirección efectiva sumando 0x1000 y un desplazamiento 0x24. ¿Cuál es la dirección resultante?

- a) 0x1024.
- b) 0x1240.
- c) 0x10024.
- d) 0x0FDC.

**28.** ¿Cuántos bits corresponden a signo, exponente y fracción, respectivamente, en IEEE 754 binary64?

- a) 1, 10 y 53.
- b) 1, 8 y 55.
- c) 1, 12 y 51.
- d) 1, 11 y 52.

**29.** Aplique una ley de De Morgan a `NOT (A AND B)` y seleccione la expresión equivalente.

- a) A XOR B.
- b) NOT A OR NOT B.
- c) NOT A AND NOT B.
- d) A OR B.

**30.** Si un procesador completa una media de dos instrucciones por ciclo a 2 GHz, ¿cuál es su tasa media en MIPS?

- a) 2000.
- b) 1000.
- c) 8000.
- d) 4000.

**31.** ¿Qué parámetro de memoria indica el retardo entre la activación de fila y el acceso a columna?

- a) CL.
- b) tRP.
- c) tRAS.
- d) tRCD.

**32.** ¿Qué dimensiones habituales tiene una placa Mini-ITX?

- a) 244 × 244 mm.
- b) 305 × 244 mm.
- c) 170 × 170 mm.
- d) 305 × 305 mm.

**33.** Identifique el componente especializado en acelerar determinadas operaciones de redes neuronales.

- a) NPU.
- b) POST.
- c) VRM.
- d) RTC.

**34.** ¿Cuántos caracteres produce Base64 con relleno al codificar 10 octetos, sin saltos de línea?

- a) 12.
- b) 20.
- c) 16.
- d) 14.

**35.** Si la fuente entrega tensión a la placa pero falla su regulación para el procesador, el componente de la placa que debe revisarse es el siguiente:

- a) FPU.
- b) PCH.
- c) VRM.
- d) TLB.

**36.** ¿Cuál es el resultado de sumar 101101 y 11101 en binario sin limitar la longitud?

- a) 1010010.
- b) 1001010.
- c) 1001001.
- d) 1000010.

**37.** La tasa nominal de PCIe 4.0 por carril es:

- a) 16 GT/s.
- b) 8 GT/s.
- c) 32 GT/s.
- d) 64 GT/s.

**38.** ¿Cuál es el exponente real de un número normal binary32 cuyo campo de exponente contiene 130, leído como entero sin signo?

- a) −3.
- b) 130.
- c) 3.
- d) 2.

**39.** En muchas plataformas Intel modernas, ¿qué enlace conecta el procesador con el chipset PCH?

- a) AGP.
- b) DMI.
- c) SATA.
- d) FSB.

**40.** Un espacio de direcciones de 36 bits direccionable por bytes tiene una capacidad teórica de:

- a) 64 TiB.
- b) 64 GiB.
- c) 36 GiB.
- d) 4 GiB.

**41.** Se necesita una codificación que incluya el símbolo del euro, ausente de ISO/IEC 8859-1. Seleccione la opción que lo incorpora.

- a) Código Gray.
- b) BCD 8421.
- c) ISO/IEC 8859-15.
- d) ASCII.

**42.** Una caché de 32 KiB de datos utiliza líneas de 64 bytes y cuatro vías. ¿Cuántos conjuntos tiene?

- a) 512.
- b) 256.
- c) 128.
- d) 64.

**43.** En una instrucción que contiene directamente el valor literal de un operando, ¿qué modo de direccionamiento se utiliza?

- a) Directo a memoria.
- b) Relativo.
- c) Inmediato.
- d) Indirecto.

**44.** Un equipo reduce automáticamente la frecuencia del procesador al superar el umbral térmico. ¿Cómo se denomina este mecanismo de protección?

- a) Turbo boost.
- b) Thermal throttling.
- c) Overclocking.
- d) Ventilación pasiva.

**45.** Un fichero de 24 MB se transmite a 96 Mbit/s. Usando unidades decimales y sin contar sobrecargas ni retardos, ¿cuánto tarda la transmisión?

- a) 8 s.
- b) 0,25 s.
- c) 2 s.
- d) 24 s.

**46.** Entre la arquitectura Harvard clásica y la von Neumann clásica, señale la diferencia que caracteriza a Harvard.

- a) Uso necesario de instrucciones CISC.
- b) Ausencia de memoria principal.
- c) Uso exclusivo de registros de coma flotante.
- d) Memorias y caminos de acceso separados para instrucciones y datos.

**47.** Una segmentación ideal de cinco etapas completa ocho instrucciones sin esperas. ¿Cuántos ciclos requiere?

- a) 12.
- b) 40.
- c) 13.
- d) 8.

**48.** ¿Qué propiedad caracteriza al código Gray reflejado?

- a) Dos valores consecutivos difieren en un bit.
- b) Cada cifra decimal ocupa dos bits.
- c) Dos valores consecutivos difieren en todos los bits.
- d) Corrige cualquier error de dos bits.

**49.** Un enlace serie asíncrono transmite 1200 bit/s sin pausas. Cada carácter ocupa un bit de inicio, ocho de datos y uno de parada. ¿Cuántos bits de datos de usuario se transmiten por segundo?

- a) 1200 bit/s.
- b) 120 bit/s.
- c) 1040 bit/s.
- d) 960 bit/s.

**50.** Un equipo tiene Secure Boot habilitado y correctamente configurado en UEFI. Indique para qué se utiliza durante el arranque.

- a) Cifrar el disco de arranque antes de cargar el sistema operativo.
- b) Sustituir las comprobaciones de identidad del usuario.
- c) Impedir la actualización del firmware en cualquier circunstancia.
- d) Verificar la autorización de las imágenes UEFI que intervienen en el arranque.

**51.** ¿Qué tecnología permite mantener varios hilos arquitectónicos simultáneos en un núcleo físico?

- a) SMT.
- b) ECC.
- c) NTP.
- d) DMA.

**52.** ¿Cuál es la representación de −37 en complemento a dos de 8 bits?

- a) 00100101.
- b) 10100101.
- c) 11011011.
- d) 11011010.

**53.** Una CPU ejecuta 600 millones de instrucciones con CPI medio de 1,5 y frecuencia de 3 GHz. ¿Cuál es el tiempo de CPU?

- a) 0,2 s.
- b) 0,3 s.
- c) 0,45 s.
- d) 3 s.

**54.** Al sustituir una línea de caché se elige aquella cuyo último acceso fue el más antiguo. La política descrita es:

- a) LFU.
- b) Write-back.
- c) FIFO.
- d) LRU.

**55.** ¿Qué fracción decimal tiene representación binaria finita exacta?

- a) 0,3.
- b) 0,2.
- c) 0,1.
- d) 0,375.

**56.** Dos núcleos almacenan en sus cachés privadas una copia de un dato compartido y uno de ellos lo modifica. Indique la finalidad de la coherencia de caché en este escenario.

- a) Aumentar la capacidad de RAM instalada.
- b) Eliminar todas las interrupciones de E/S.
- c) Mantener coherentes las copias de datos compartidos entre núcleos.
- d) Sustituir la traducción de direcciones virtuales.

**57.** En una caché asociativa de dos vías, ¿dónde puede ubicarse un bloque de memoria?

- a) En dos conjuntos diferentes simultáneamente.
- b) En cualquiera de las dos líneas de su conjunto.
- c) En cualquier línea de toda la caché, independientemente del conjunto.
- d) En una única línea fija de su conjunto.

**58.** Un informe se adapta a las necesidades de quien lo recibe. Identifique la característica de la información que se está valorando.

- a) Pertinencia.
- b) Confidencialidad.
- c) Consistencia.
- d) Oportunidad.

**59.** ¿Qué contiene principalmente la TLB?

- a) Los programas de arranque del sistema.
- b) Traducciones recientes de direcciones virtuales a físicas.
- c) Los datos completos de todas las páginas activas.
- d) Las instrucciones de la FPU.

**60.** En el modelo conceptual del procesador, indique el registro que conserva la dirección de la siguiente instrucción.

- a) PC.
- b) MDR.
- c) MAR.
- d) IR.

**61.** ¿Cuántos bytes contiene exactamente 3 MiB?

- a) 3 072 000.
- b) 3 221 225.
- c) 3 000 000.
- d) 3 145 728.

**62.** ¿Qué diferencia caracteriza a DDR SDRAM respecto de SDR SDRAM?

- a) Conserva los datos cuando se interrumpe la alimentación.
- b) Transfiere datos en ambos flancos de la señal de reloj de datos.
- c) Transfiere una vez por periodo, en el flanco ascendente.
- d) No necesita sincronización.

**63.** Una modulación emplea 16 símbolos equiprobables codificados con 4 bits cada uno y transmite 2400 símbolos/s. ¿Cuál es su tasa binaria bruta?

- a) 38 400 bit/s.
- b) 2400 bit/s.
- c) 4800 bit/s.
- d) 9600 bit/s.

**64.** ¿Qué valor decimal representa 101,101 en base dos?

- a) 5,375.
- b) 5,625.
- c) 5,75.
- d) 5,125.

**65.** ¿Qué magnitud mide MFLOPS?

- a) Megabytes transferidos por segundo.
- b) Millones de operaciones de coma flotante por segundo.
- c) Millones de instrucciones de cualquier tipo por ciclo.
- d) Millones de fallos de página por segundo.

**66.** Dos canales independientes de 64 bits trabajan a 3200 MT/s cada uno. ¿Cuál es su ancho de banda agregado teórico?

- a) 51,2 GB/s.
- b) 102,4 GB/s.
- c) 25,6 GB/s.
- d) 12,8 GB/s.

**67.** Durante la digitalización, cada medida de amplitud se asigna a un nivel de un conjunto discreto. Identifique esa operación.

- a) Modulación de portadora.
- b) Multiplexación.
- c) Cuantificación.
- d) Muestreo.

**68.** En IEEE 754 binary32, ¿qué representa un patrón con los ocho bits del campo de exponente a uno y un campo de fracción distinto de cero?

- a) Un cero con signo.
- b) Un infinito.
- c) NaN.
- d) Un número subnormal.

**69.** ¿Qué valor representa el patrón hexadecimal 0xC1200000 interpretado como IEEE 754 binary32?

- a) −20.
- b) −8.
- c) −10.
- d) 10.

**70.** Una rutina de E/S recorre un bucle y comprueba el registro de estado del dispositivo hasta que queda listo, sin esperar una interrupción. Se está utilizando:

- a) Interrupción por evento.
- b) SMT.
- c) Polling.
- d) DMA.

**71.** Seleccione la codificación de la cifra decimal `8` en exceso a 3.

- a) 1100.
- b) 1000.
- c) 1110.
- d) 1011.

**72.** Para proteger la palabra 1011011 con un único bit de paridad par, ¿qué valor debe tener ese bit?

- a) El valor depende del orden de transmisión.
- b) No puede establecerse para una palabra de siete bits.
- c) 1.
- d) 0.

**73.** Un código Hamming con distancia mínima 3 permite garantizar la corrección de:

- a) Tres errores de bit por palabra.
- b) Un error de bit por palabra codificada.
- c) Dos errores de bit por palabra.
- d) Cualquier número de errores.

**74.** Un procesador aplica una misma instrucción a ocho elementos de un vector. ¿Qué clase de Flynn corresponde a esta operación?

- a) MIMD.
- b) SIMD.
- c) SISD.
- d) MISD.

**75.** Al sumar `01111100` y `00000100` en 8 bits, ¿hay acarreo de salida o desbordamiento en complemento a dos?

- a) Ninguno de los dos.
- b) Acarreo de salida sin desbordamiento con signo.
- c) Desbordamiento con signo sin acarreo de salida.
- d) Ambos indicadores.

**76.** Un procesador puede emitir direcciones físicas de 20 bits y cada dirección identifica un octeto. ¿Qué capacidad total de espacio de direcciones puede representar?

- a) 20 KiB.
- b) 512 KiB.
- c) 2 MiB.
- d) 1 MiB.

**77.** Cuatro núcleos ejecutan flujos independientes de instrucciones sobre datos diferentes. ¿Qué clasificación de Flynn describe el conjunto?

- a) MIMD.
- b) SIMD.
- c) SISD.
- d) MISD.

**78.** ¿Qué unidad realiza operaciones aritméticas y lógicas con operandos enteros?

- a) ALU.
- b) Controlador DMA.
- c) TLB.
- d) MMU.

**79.** ¿Qué representación tiene el decimal 79 en BCD 8421?

- a) 0111 1001.
- b) 0111 1010.
- c) 0100 1111.
- d) 1001 0111.

**80.** ¿Qué registro conceptual contiene los datos que se transfieren hacia o desde memoria?

- a) MAR.
- b) SP.
- c) MDR.
- d) PC.

**81.** Calcule la capacidad total de una memoria de 8192 palabras de 32 bits cada una.

- a) 32 KiB.
- b) 32 MiB.
- c) 256 KiB.
- d) 8 KiB.

**82.** ¿Qué resultado produce 10101100 XOR 11001010?

- a) 11101110.
- b) 10001000.
- c) 01100110.
- d) 00100110.

**83.** ¿Qué formato de módulo RAM compacto se utiliza habitualmente en portátiles compatibles?

- a) M.2 NVMe.
- b) SO-DIMM.
- c) ATX.
- d) RDIMM.

**84.** ¿Qué tasa binaria requiere audio PCM de 48 kHz, 24 bits por muestra y dos canales?

- a) 2 304 000 bit/s.
- b) 2 048 000 bit/s.
- c) 1 152 000 bit/s.
- d) 288 000 bit/s.

**85.** En la variante base64url, ¿qué símbolos sustituyen a + y /, respectivamente?

- a) Dos puntos y punto.
- b) Guion (-) y guion bajo (_).
- c) Guion bajo y guion ASCII.
- d) Punto y coma.

**86.** ¿Qué intervalo representan 12 bits en complemento a dos?

- a) −4096 a 4095.
- b) −2048 a 2047.
- c) 0 a 4095.
- d) −2047 a 2047.

**87.** En un mismo ciclo, un procesador puede ejecutar varias operaciones en distintas unidades de ejecución. Identifique la técnica que lo permite.

- a) Correspondencia directa de caché.
- b) Sondeo de dispositivos.
- c) Codificación BCD.
- d) Arquitectura superescalar.

**88.** Un registro de ocho bits contiene `11111110`. Se le suma `00000010` y la salida se guarda en el mismo ancho. Determine por separado el acarreo y el desbordamiento en complemento a dos.

- a) Desbordamiento con signo, sin acarreo de salida.
- b) Ninguno de los dos.
- c) Ambos indicadores.
- d) Acarreo de salida, sin desbordamiento con signo.

**89.** ¿Cuál es el ancho de banda teórico de un canal de memoria de 64 bits a 4800 MT/s?

- a) 4,8 GB/s.
- b) 76,8 GB/s.
- c) 19,2 GB/s.
- d) 38,4 GB/s.

**90.** ¿Qué técnica solapa distintas etapas de ejecución de varias instrucciones?

- a) DMA.
- b) Pipeline.
- c) Paginación.
- d) Cuantificación.

**91.** ¿Qué componente de una instrucción identifica la operación a ejecutar?

- a) Bit de paridad.
- b) Dirección de retorno.
- c) Opcode.
- d) Desplazamiento.

**92.** Una señal analógica contiene frecuencias de hasta 6 kHz. ¿Cuál de estas frecuencias de muestreo permite reconstruirla idealmente según el criterio de Nyquist?

- a) 10 kHz.
- b) 16 kHz.
- c) 6 kHz.
- d) 8 kHz.

**93.** ¿Qué memoria requiere refresco periódico de sus celdas mientras está alimentada?

- a) SRAM.
- b) DRAM.
- c) PROM.
- d) EEPROM.

**94.** Interprete el patrón `11100101` como un entero de 8 bits en complemento a dos y señale su valor.

- a) −101.
- b) 229.
- c) −26.
- d) −27.

**95.** ¿Cuántos bytes ocupan en UTF-8 los tres caracteres `A` (U+0041), `ñ` (U+00F1) y `€` (U+20AC), sin BOM ni terminador?

- a) 5.
- b) 6.
- c) 3.
- d) 9.

**96.** Al traducir una dirección virtual, el procesador no encuentra una entrada coincidente en la TLB. De esa ausencia, ¿cuál de las siguientes conclusiones se deduce necesariamente?

- a) La traducción apunta a una página que reside en el almacenamiento secundario.
- b) La traducción apunta a un marco físico que está reservado al núcleo.
- c) El acceso ha agotado las entradas disponibles en la tabla de páginas.
- d) La traducción solicitada no estaba en la caché de traducciones.

**97.** En una imagen RGB de 800 × 600 píxeles y 24 bits por píxel, sin relleno ni cabeceras, ¿qué tamaño ocupan los datos?

- a) 11 520 000 B.
- b) 480 000 B.
- c) 1 920 000 B.
- d) 1 440 000 B.

**98.** Una escritura en caché también actualiza de inmediato el nivel inferior. La política de escritura es:

- a) LRU.
- b) FIFO.
- c) Write-through.
- d) Write-back.

**99.** En una comunicación que permite transmitir en ambas direcciones, pero no simultáneamente, el modo es:

- a) Simplex.
- b) Síncrono.
- c) Half-duplex.
- d) Full-duplex.

**100.** ¿Qué tipo de sistema se orienta al registro de transacciones habituales de una organización?

- a) EIS.
- b) DSS.
- c) TPS.
- d) CRM como función exclusiva.

**101.** ¿Qué es la arquitectura ARM?

- a) Una arquitectura avanzada para microprocesadores RISC.
- b) Una arquitectura para computación en la nube, basada en el intercambio asíncrono de información entre nodos usando agentes autónomos.
- c) Una arquitectura de almacenamiento de información basada en redes de comunicaciones de fibra óptica.
- d) Una arquitectura de computación cuántica.

**102.** La arquitectura de ordenadores Harvard:

- a) Tiene un único espacio de memoria para datos e instrucciones.
- b) Tiene dos espacios de memoria separados, uno para datos y otro para instrucciones.
- c) Es un tipo de arquitectura Von Neumann.
- d) Tiene tres espacios de memoria separados, uno para datos, otro para instrucciones y otro para la memoria no volátil.

**103.** La ALU es una parte de:

- a) La memoria.
- b) La CPU.
- c) El bus de operaciones.
- d) El multiplexor de entrada.

**104.** ¿Qué es la taxonomía de Flynn?

- a) Una clasificación de patrones de diseño para objetos de software, centrados en su creación, relación e interacción.
- b) Una clasificación para las computadoras con arquitectura paralela atendiendo al flujo de datos e instrucciones en un sistema.
- c) Una clasificación que pretende clarificar los diferentes tipos de tecnologías, técnicas y mecanismos que abarca el concepto abstracto de “Inteligencia Artificial”.
- d) Una clasificación de los tipos de controladores (drivers) JDBC.

**105.** Indique, de las siguientes palabras, cuál indica además un número hexadecimal válido:

- a) EBOCA
- b) BECADAS
- c) ACCEDA
- d) CEGADA

**106.** ¿Qué nivel de caché está integrado físicamente dentro del núcleo del procesador, es el más rápido y tiene la menor capacidad de almacenamiento?

- a) Caché L1.
- b) Caché L2.
- c) Caché L3.
- d) Caché L4.

**107.** En relación con los componentes de un ordenador, ¿cuál es la función principal del bus del sistema?

- a) Ejecutar las instrucciones del sistema almacenadas en memoria.
- b) Suministrar energía eléctrica del sistema a todos los componentes del ordenador.
- c) Almacenar de forma permanente el sistema operativo y los datos del usuario.
- d) Transferir datos, direcciones y señales de control entre la CPU, la memoria y los periféricos.

**108.** ¿Cuál es la función del registro de instrucción dentro de la unidad de control?

- a) Almacenar la dirección de memoria de la siguiente instrucción a ejecutar.
- b) Obtener la dirección de memoria de la instrucción actual.
- c) Almacenar la instrucción que está siendo ejecutada.
- d) Obtener la dirección de memoria de la instrucción previamente leída.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 28 | D | 55 | D | 82 | C |
| 2 | B | 29 | B | 56 | C | 83 | B |
| 3 | A | 30 | D | 57 | B | 84 | A |
| 4 | A | 31 | D | 58 | A | 85 | B |
| 5 | B | 32 | C | 59 | B | 86 | B |
| 6 | C | 33 | A | 60 | A | 87 | D |
| 7 | A | 34 | C | 61 | D | 88 | D |
| 8 | D | 35 | C | 62 | B | 89 | D |
| 9 | B | 36 | B | 63 | D | 90 | B |
| 10 | A | 37 | A | 64 | B | 91 | C |
| 11 | B | 38 | C | 65 | B | 92 | B |
| 12 | C | 39 | B | 66 | A | 93 | B |
| 13 | C | 40 | B | 67 | C | 94 | D |
| 14 | B | 41 | C | 68 | C | 95 | B |
| 15 | C | 42 | C | 69 | C | 96 | D |
| 16 | C | 43 | C | 70 | C | 97 | D |
| 17 | A | 44 | B | 71 | D | 98 | C |
| 18 | D | 45 | C | 72 | C | 99 | C |
| 19 | C | 46 | D | 73 | B | 100 | C |
| 20 | D | 47 | A | 74 | B | 101 | A |
| 21 | D | 48 | A | 75 | C | 102 | B |
| 22 | D | 49 | D | 76 | D | 103 | B |
| 23 | B | 50 | D | 77 | A | 104 | B |
| 24 | B | 51 | A | 78 | A | 105 | C |
| 25 | A | 52 | C | 79 | A | 106 | A |
| 26 | A | 53 | B | 80 | C | 107 | D |
| 27 | A | 54 | D | 81 | A | 108 | C |
