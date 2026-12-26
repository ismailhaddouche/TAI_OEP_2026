# Anexo explicativo de tests · II.1. Informática básica. Representación y comunicación de la información: elementos constitutivos de un sistema de información. Características y funciones. Arquitectura de ordenadores. Componentes internos de los equipos microinformáticos.

[Cuestionario y solucionario](../bloque-02-tema-01.md)

## Pregunta 1 · B

U+1F600 está por encima de U+FFFF. UTF-16 lo representa con el par sustituto D83D DE00, formado por dos unidades de 16 bits. [Unicode Consortium, UTF-8 y UTF-16](https://www.unicode.org/faq/utf_bom.html) · [Bloque II, tema 1, § 2.7](../../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres).

## Pregunta 2 · B

Al dividir 173 entre 16, el cociente es 10 y el resto es 13. Esos valores se escriben A y D en hexadecimal, respectivamente. [Bloque II, tema 1, § 2.3](../../bloque-02-tecnologia-basica/tema-01.md#23-sistemas-de-numeración).

## Pregunta 3 · A

PCI-SIG especifica una tasa nominal de 128 GT/s por carril para PCIe 7.0. Las transferencias por segundo expresan la señalización física del enlace. [PCI-SIG, tasa de PCIe 7.0](https://pcisig.com/what-data-rate-pcie-70-specification) · [Bloque II, tema 1, § 8.9](../../bloque-02-tecnologia-basica/tema-01.md#89-interfaces-y-expansión-interna).

## Pregunta 4 · A

Es serie porque los bits viajan sucesivamente por la línea de datos. Es síncrona porque el emisor y el receptor comparten la referencia temporal del reloj. [Bloque II, tema 1, § 3.2](../../bloque-02-tecnologia-basica/tema-01.md#32-modalidades-de-transmisión).

## Pregunta 5 · B

La ISA define el contrato de ejecución visible para el software, incluidos registros, instrucciones, modos de direccionamiento y comportamiento. Distintas microarquitecturas pueden implementar la misma ISA. [Intel, manuales de arquitectura Intel 64 e IA-32](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html) · [Bloque II, tema 1, § 5.1](../../bloque-02-tecnologia-basica/tema-01.md#51-arquitectura-y-organización) · [Bloque II, tema 1, § 5.7](../../bloque-02-tecnologia-basica/tema-01.md#57-conjuntos-de-instrucciones-y-modos-de-direccionamiento).

## Pregunta 6 · C

El bit de signo del patrón de 8 bits vale 1. Para extenderlo a 16 bits se añaden ocho unos a la izquierda, conservando el valor −74. [Bloque II, tema 1, § 2.4](../../bloque-02-tecnologia-basica/tema-01.md#24-representación-de-números-enteros).

## Pregunta 7 · A

Cada carril PCIe 3.0 funciona a 8 GT/s. Ajustando por la codificación y convirtiendo a bytes, el enlace x4 da 4 × 8 × 128/130 ÷ 8 ≈ 3,94 GB/s por sentido, antes de otras sobrecargas. [PCI-SIG, generaciones y codificaciones PCIe](https://pcisig.com/sites/default/files/2026-01/PCI-SIG%20Cabling%20Webinar_FINAL.pdf#page=4) · [Bloque II, tema 1, § 8.9](../../bloque-02-tecnologia-basica/tema-01.md#89-interfaces-y-expansión-interna).

## Pregunta 8 · D

A 3600 MT/s con dos transferencias por ciclo, el reloj es de 1800 MHz. El CAS tarda 18 ciclos, así que 18 ÷ 1800 MHz equivale a 10 ns de latencia ideal. [Kingston, glosario de memoria](https://www.kingston.com/en/memory/kingston-glossary) · [Bloque II, tema 1, § 8.6](../../bloque-02-tecnologia-basica/tema-01.md#86-módulos-canales-y-latencias-de-memoria).

## Pregunta 9 · B

Arm y RISC-V son familias de arquitecturas de instrucciones de tradición RISC. Esa clasificación se aplica al diseño del repertorio visible para el software. [Arm, arquitecturas de CPU](https://www.arm.com/architecture/cpu) · [Bloque II, tema 1, § 5.7](../../bloque-02-tecnologia-basica/tema-01.md#57-conjuntos-de-instrucciones-y-modos-de-direccionamiento).

## Pregunta 10 · A

En correspondencia directa, el índice de línea es el resto de dividir el número de bloque entre el número de líneas. El resto de 39 entre 16 es 7. [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 11 · B

El MAR (Memory Address Register) guarda la dirección de memoria que se va a acceder. En una lectura, el dato obtenido pasa por el registro conceptual MDR. [Bloque II, tema 1, § 5.5](../../bloque-02-tecnologia-basica/tema-01.md#55-registros-del-procesador) · [Bloque II, tema 1, § 5.6](../../bloque-02-tecnologia-basica/tema-01.md#56-ciclo-de-instrucción).

## Pregunta 12 · C

ASCII usa siete bits por código y puede representar 2⁷ = 128 posiciones, con códigos de 0 a 127. [RFC 20, ASCII de 7 bits](https://datatracker.ietf.org/doc/html/rfc20) · [Bloque II, tema 1, § 2.7](../../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres).

## Pregunta 13 · C

PCIe conecta parejas de dispositivos mediante enlaces serie. Cada enlace puede combinar varios carriles para aumentar su capacidad de transferencia. [PCI-SIG, arquitectura PCI Express](https://pcisig.com/what-pci-express-pcie-architecture) · [Bloque II, tema 1, § 7.1](../../bloque-02-tecnologia-basica/tema-01.md#71-buses-y-enlaces) · [Bloque II, tema 1, § 8.9](../../bloque-02-tecnologia-basica/tema-01.md#89-interfaces-y-expansión-interna).

## Pregunta 14 · B

Un ERP integra información y procesos de áreas como finanzas, compras e inventario. La operación coordinada entre esas áreas es el objetivo de la planificación de recursos empresariales. [Bloque II, tema 1, § 4.4](../../bloque-02-tecnologia-basica/tema-01.md#44-tipos-de-sistemas-de-información).

## Pregunta 15 · C

Cambiar dos bits modifica el número de unos en cero o dos. Como su paridad se mantiene, el bit de paridad simple no detecta esa inversión simultánea. [Bloque II, tema 1, § 3.4](../../bloque-02-tecnologia-basica/tema-01.md#34-detección-y-corrección-de-errores).

## Pregunta 16 · C

Los bits a uno tienen pesos 128, 64, 16, 4 y 2. Su suma es 214. [Bloque II, tema 1, § 2.3](../../bloque-02-tecnologia-basica/tema-01.md#23-sistemas-de-numeración).

## Pregunta 17 · A

El bus de direcciones transporta el identificador de la posición que se selecciona. Para transferir el valor de esa posición se utiliza el bus de datos. [Bloque II, tema 1, § 5.2](../../bloque-02-tecnologia-basica/tema-01.md#52-arquitectura-de-von-neumann) · [Bloque II, tema 1, § 7.1](../../bloque-02-tecnologia-basica/tema-01.md#71-buses-y-enlaces).

## Pregunta 18 · D

La protección ECC a lo largo del camino protegido requiere que el módulo, el controlador y la plataforma admitan esa función. El ECC interno de un chip protege el ámbito del propio chip. [Kingston, características y compatibilidad DDR5](https://www.kingston.com/en/memory/kingston-glossary) · [Bloque II, tema 1, § 8.5](../../bloque-02-tecnologia-basica/tema-01.md#85-memorias-ram) · [Bloque II, tema 1, § 8.6](../../bloque-02-tecnologia-basica/tema-01.md#86-módulos-canales-y-latencias-de-memoria).

## Pregunta 19 · C

La localidad temporal describe la tendencia a volver a usar pronto un dato o una instrucción ya consultados. Una caché aprovecha esa reutilización conservando contenido reciente. [Bloque II, tema 1, § 6.1](../../bloque-02-tecnologia-basica/tema-01.md#61-jerarquía-de-memoria) · [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 20 · D

La EPROM clásica tiene una ventana que permite exponer el chip a luz ultravioleta para borrar su contenido. Después se puede volver a programar. [Bloque II, tema 1, § 8.7](../../bloque-02-tecnologia-basica/tema-01.md#87-memorias-no-volátiles).

## Pregunta 21 · D

El acceso directo a memoria (DMA) permite que un controlador transfiera el bloque entre el dispositivo y la memoria. La CPU configura la operación y la transferencia se realiza sin que copie cada dato. [Bloque II, tema 1, § 7.2](../../bloque-02-tecnologia-basica/tema-01.md#72-entradasalida-e-interrupciones).

## Pregunta 22 · D

Un CRC calcula un resto mediante aritmética polinómica binaria y lo adjunta a los datos. El receptor comprueba ese resto para detectar errores accidentales de transmisión. [RFC 3385, códigos CRC](https://datatracker.ietf.org/doc/html/rfc3385) · [Bloque II, tema 1, § 3.4](../../bloque-02-tecnologia-basica/tema-01.md#34-detección-y-corrección-de-errores).

## Pregunta 23 · B

M.2 describe el formato físico de la tarjeta y su conexión. NVMe especifica un protocolo de acceso a almacenamiento no volátil; una unidad M.2 puede utilizar un protocolo distinto si la ranura es compatible. [NVM Express, especificaciones NVMe](https://nvmexpress.org/specifications/) · [Bloque II, tema 1, § 8.9](../../bloque-02-tecnologia-basica/tema-01.md#89-interfaces-y-expansión-interna) · [Bloque II, tema 1, § 8.10](../../bloque-02-tecnologia-basica/tema-01.md#810-conexión-del-almacenamiento-interno).

## Pregunta 24 · B

La predicción de saltos estima por dónde continuará el programa. El procesador puede empezar a obtener instrucciones de ese camino antes de conocer el resultado del salto. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo).

## Pregunta 25 · A

Las cachés integradas suelen usar SRAM, que proporciona acceso rápido y mantiene cada bit mientras recibe alimentación sin refresco periódico. [Bloque II, tema 1, § 6.1](../../bloque-02-tecnologia-basica/tema-01.md#61-jerarquía-de-memoria) · [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 26 · A

Se agrupan los bits de tres en tres desde la derecha: 101, 110 y 011. Sus valores octales son 5, 6 y 3, por lo que el resultado es 563. [Bloque II, tema 1, § 2.3](../../bloque-02-tecnologia-basica/tema-01.md#23-sistemas-de-numeración).

## Pregunta 27 · A

El direccionamiento con base y desplazamiento calcula la dirección efectiva sumando ambos valores. En hexadecimal, 0x1000 + 0x24 = 0x1024. [Bloque II, tema 1, § 5.7](../../bloque-02-tecnologia-basica/tema-01.md#57-conjuntos-de-instrucciones-y-modos-de-direccionamiento).

## Pregunta 28 · D

IEEE 754 binary64 distribuye sus 64 bits en 1 de signo, 11 de exponente y 52 de fracción almacenada. Para los números normales se añade un bit significativo implícito. [Oracle, formatos IEEE 754](https://docs.oracle.com/cd/E77782_01/html/E77791/z4000ac019878.html) · [Bloque II, tema 1, § 2.5](../../bloque-02-tecnologia-basica/tema-01.md#25-representación-de-números-reales).

## Pregunta 29 · B

La ley de De Morgan transforma la negación de una conjunción en la disyunción de las negaciones: NOT A OR NOT B. La expresión es verdadera cuando al menos una de las dos entradas es falsa. [Bloque II, tema 1, § 2.9](../../bloque-02-tecnologia-basica/tema-01.md#29-álgebra-de-boole-y-puertas-lógicas).

## Pregunta 30 · D

Dos instrucciones por ciclo a 2 × 10⁹ ciclos por segundo producen 4 × 10⁹ instrucciones por segundo. Expresada en millones, la tasa es 4000 MIPS. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo).

## Pregunta 31 · D

`tRCD` mide el retardo entre la activación de la fila y una operación de acceso a la columna. CAS mide otro tramo, desde la orden de lectura hasta la salida de datos. [Kingston, glosario de memoria](https://www.kingston.com/en/memory/kingston-glossary) · [Bloque II, tema 1, § 8.6](../../bloque-02-tecnologia-basica/tema-01.md#86-módulos-canales-y-latencias-de-memoria).

## Pregunta 32 · C

El factor de forma Mini-ITX fija una placa cuadrada de 170 × 170 mm. El tamaño es una de las características que se deben considerar al elegir la caja. [Intel, factores de forma de placas de sobremesa](https://www.intel.com/content/www/us/en/gaming/resources/how-to-choose-a-motherboard.html) · [Bloque II, tema 1, § 8.3](../../bloque-02-tecnologia-basica/tema-01.md#83-factores-de-forma-y-compatibilidad).

## Pregunta 33 · A

Una NPU es una unidad de procesamiento orientada a las operaciones recurrentes de redes neuronales, como multiplicaciones de matrices. Puede descargar esas tareas de la CPU. [Bloque II, tema 1, § 8.4](../../bloque-02-tecnologia-basica/tema-01.md#84-procesador-y-sistemas-en-chip).

## Pregunta 34 · C

Base64 con relleno emite cuatro caracteres por cada grupo de tres octetos. Diez octetos necesitan cuatro grupos, de modo que producen 16 caracteres, incluidos los dos signos de relleno del último grupo. [RFC 4648, Base64 y base64url](https://datatracker.ietf.org/doc/html/rfc4648#section-4) · [Bloque II, tema 1, § 2.7](../../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres).

## Pregunta 35 · C

El VRM convierte y regula la alimentación recibida por la placa para entregar al procesador la tensión que necesita. Es el componente funcional implicado cuando falla esa regulación. [Bloque II, tema 1, § 8.1](../../bloque-02-tecnologia-basica/tema-01.md#81-placa-base) · [Bloque II, tema 1, § 8.11](../../bloque-02-tecnologia-basica/tema-01.md#811-fuente-de-alimentación).

## Pregunta 36 · B

101101₂ representa 45 y 11101₂ representa 29. Su suma es 74, que en binario se escribe 1001010. [Bloque II, tema 1, § 2.3](../../bloque-02-tecnologia-basica/tema-01.md#23-sistemas-de-numeración).

## Pregunta 37 · A

PCIe 4.0 opera a 16 GT/s por carril, el doble de la tasa nominal de PCIe 3.0. Para obtener el caudal de datos hay que considerar la codificación y el número de carriles. [PCI-SIG, generaciones y codificaciones PCIe](https://pcisig.com/sites/default/files/2026-01/PCI-SIG%20Cabling%20Webinar_FINAL.pdf#page=4) · [Bloque II, tema 1, § 8.9](../../bloque-02-tecnologia-basica/tema-01.md#89-interfaces-y-expansión-interna).

## Pregunta 38 · C

En un número normal binary32 se resta al campo de exponente el sesgo 127. En este caso, 130 − 127 = 3. [Oracle, formatos IEEE 754](https://docs.oracle.com/cd/E77782_01/html/E77791/z4000ac019878.html) · [Bloque II, tema 1, § 2.5](../../bloque-02-tecnologia-basica/tema-01.md#25-representación-de-números-reales).

## Pregunta 39 · B

DMI (Direct Media Interface) es el enlace que comunica la CPU con el Platform Controller Hub en las plataformas Intel que emplean ese diseño. Por él circula el tráfico de los controladores conectados al PCH. [Intel, interfaz DMI del PCH](https://cdrdv2-public.intel.com/743835/743835-004.pdf#page=219) · [Bloque II, tema 1, § 8.2](../../bloque-02-tecnologia-basica/tema-01.md#82-evolución-del-chipset).

## Pregunta 40 · B

Con 36 bits se pueden seleccionar 2³⁶ posiciones. A un byte por posición, la capacidad es 2⁶ GiB, es decir, 64 GiB. [NIST, prefijos de múltiplos binarios](https://physics.nist.gov/cuu/Units/binary.html) · [Bloque II, tema 1, § 2.2](../../bloque-02-tecnologia-basica/tema-01.md#22-unidades-de-información) · [Bloque II, tema 1, § 6.3](../../bloque-02-tecnologia-basica/tema-01.md#63-direccionamiento-y-memoria-virtual).

## Pregunta 41 · C

ISO/IEC 8859-15 incorpora el símbolo del euro. En ese juego de caracteres se asigna a la posición hexadecimal A4. [Unicode Consortium, correspondencias ISO/IEC 8859-15](https://www.unicode.org/Public/MAPPINGS/ISO8859/8859-15.TXT) · [Bloque II, tema 1, § 2.7](../../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres).

## Pregunta 42 · C

32 KiB ÷ 64 bytes por línea da 512 líneas de datos. Con cuatro líneas por conjunto, la caché contiene 128 conjuntos. [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 43 · C

En el modo inmediato, la propia instrucción contiene el valor literal del operando. El procesador lo toma del campo de la instrucción. [Bloque II, tema 1, § 5.7](../../bloque-02-tecnologia-basica/tema-01.md#57-conjuntos-de-instrucciones-y-modos-de-direccionamiento).

## Pregunta 44 · B

El thermal throttling reduce la frecuencia o la potencia del procesador para limitar su temperatura. La ventilación pasiva disipa calor sin un ventilador. [Bloque II, tema 1, § 8.12](../../bloque-02-tecnologia-basica/tema-01.md#812-refrigeración-y-protección-térmica).

## Pregunta 45 · C

El fichero contiene 24 × 8 = 192 Mbit en unidades decimales. A 96 Mbit/s, el tiempo ideal de transmisión es 192 ÷ 96 = 2 s. [Bloque II, tema 1, § 2.2](../../bloque-02-tecnologia-basica/tema-01.md#22-unidades-de-información) · [Bloque II, tema 1, § 3.3](../../bloque-02-tecnologia-basica/tema-01.md#33-velocidad-latencia-y-capacidad).

## Pregunta 46 · D

La arquitectura Harvard clásica separa la memoria de instrucciones de la de datos y usa caminos distintos para acceder a ellas. Ese diseño permite accesos simultáneos a ambas cuando la implementación lo admite. [Bloque II, tema 1, § 5.2](../../bloque-02-tecnologia-basica/tema-01.md#52-arquitectura-de-von-neumann) · [Bloque II, tema 1, § 5.3](../../bloque-02-tecnologia-basica/tema-01.md#53-arquitecturas-de-von-neumann-y-harvard).

## Pregunta 47 · A

La primera instrucción tarda cinco ciclos en recorrer las cinco etapas. A partir de ahí el pipeline ideal completa una instrucción por ciclo, así que las otras siete llevan el total a 12 ciclos. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo).

## Pregunta 48 · A

En el código Gray reflejado, dos valores consecutivos tienen distancia de Hamming uno. Por ejemplo, el paso de 011 a 010 cambia únicamente el bit menos significativo. [Bloque II, tema 1, § 2.6](../../bloque-02-tecnologia-basica/tema-01.md#26-otros-códigos-numéricos-y-orden-de-bytes).

## Pregunta 49 · D

Cada carácter ocupa diez intervalos de bit, de los que ocho corresponden a datos. El caudal útil es 1200 × 8 ÷ 10 = 960 bit/s. [Bloque II, tema 1, § 3.2](../../bloque-02-tecnologia-basica/tema-01.md#32-modalidades-de-transmisión).

## Pregunta 50 · D

Secure Boot comprueba durante el arranque si las imágenes UEFI satisfacen la política de autorización configurada. La comprobación se aplica antes de cederles la ejecución. [UEFI Forum, Secure Boot](https://uefi.org/specs/UEFI/2.11/32_Secure_Boot_and_Driver_Signing.html) · [Bloque II, tema 1, § 9](../../bloque-02-tecnologia-basica/tema-01.md#9-bios-uefi-y-secuencia-de-arranque).

## Pregunta 51 · A

SMT mantiene el estado arquitectónico de varios hilos dentro de un mismo núcleo físico. Esos hilos comparten unidades de ejecución y pueden aprovechar capacidad que quedaría ociosa. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo) · [Bloque II, tema 1, § 8.4](../../bloque-02-tecnologia-basica/tema-01.md#84-procesador-y-sistemas-en-chip).

## Pregunta 52 · C

En ocho bits, −37 se obtiene calculando 256 − 37 = 219 y representando ese valor en binario. El patrón resultante es 11011011. [Bloque II, tema 1, § 2.4](../../bloque-02-tecnologia-basica/tema-01.md#24-representación-de-números-enteros).

## Pregunta 53 · B

Las 600 millones de instrucciones a 1,5 ciclos por instrucción consumen 900 millones de ciclos. Al dividir por 3 × 10⁹ ciclos por segundo se obtienen 0,3 s. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo).

## Pregunta 54 · D

Least Recently Used (LRU) sustituye la línea cuyo último acceso es el más antiguo. La decisión utiliza la antigüedad de uso de las líneas candidatas. [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 55 · D

0,375 es 3/8 y se escribe 0,011₂. Su denominador simplificado es una potencia de dos, lo que garantiza una representación binaria finita. [Bloque II, tema 1, § 2.3](../../bloque-02-tecnologia-basica/tema-01.md#23-sistemas-de-numeración) · [Bloque II, tema 1, § 2.5](../../bloque-02-tecnologia-basica/tema-01.md#25-representación-de-números-reales).

## Pregunta 56 · C

La coherencia relaciona las copias de una misma dirección que conservan las cachés de distintos núcleos. Si un núcleo modifica el dato, el protocolo actualiza o invalida las otras copias según corresponda. [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 57 · B

La dirección selecciona un conjunto y el bloque puede almacenarse en cualquier vía de ese conjunto. Con dos vías, hay dos líneas candidatas. [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 58 · A

La pertinencia mide si la información resulta relevante para la necesidad o decisión de quien la recibe. Adaptar el informe al destinatario mejora esa adecuación. [Bloque II, tema 1, § 1.1](../../bloque-02-tecnologia-basica/tema-01.md#11-datos-información-y-tratamiento) · [Bloque II, tema 1, § 4.3](../../bloque-02-tecnologia-basica/tema-01.md#43-características-y-calidad-de-la-información).

## Pregunta 59 · B

La TLB guarda traducciones recientes de direcciones virtuales a físicas. Permite resolver accesos repetidos sin recorrer las tablas de páginas para cada referencia. [Intel, manuales de arquitectura Intel 64 e IA-32](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html) · [Bloque II, tema 1, § 6.3](../../bloque-02-tecnologia-basica/tema-01.md#63-direccionamiento-y-memoria-virtual).

## Pregunta 60 · A

El contador de programa (PC) contiene, en el modelo conceptual, la dirección que se utilizará para obtener la siguiente instrucción. Un salto puede actualizar esa dirección. [Bloque II, tema 1, § 5.5](../../bloque-02-tecnologia-basica/tema-01.md#55-registros-del-procesador) · [Bloque II, tema 1, § 5.6](../../bloque-02-tecnologia-basica/tema-01.md#56-ciclo-de-instrucción).

## Pregunta 61 · D

Un MiB tiene 2²⁰ bytes, es decir, 1 048 576 B. Tres MiB contienen 3 145 728 B. [NIST, prefijos de múltiplos binarios](https://physics.nist.gov/cuu/Units/binary.html) · [Bloque II, tema 1, § 2.2](../../bloque-02-tecnologia-basica/tema-01.md#22-unidades-de-información).

## Pregunta 62 · B

DDR transfiere datos en los dos flancos del reloj de datos. De ese modo realiza dos transferencias por ciclo de señal, frente a una en SDR. [Kingston, glosario de memoria](https://www.kingston.com/en/memory/kingston-glossary) · [Bloque II, tema 1, § 8.5](../../bloque-02-tecnologia-basica/tema-01.md#85-memorias-ram) · [Bloque II, tema 1, § 8.6](../../bloque-02-tecnologia-basica/tema-01.md#86-módulos-canales-y-latencias-de-memoria).

## Pregunta 63 · D

Hay cuatro bits por símbolo. Multiplicar 2400 símbolos/s por 4 bits/símbolo da una tasa binaria bruta de 9600 bit/s. [Bloque II, tema 1, § 3.3](../../bloque-02-tecnologia-basica/tema-01.md#33-velocidad-latencia-y-capacidad).

## Pregunta 64 · B

La parte entera 101₂ vale 5. La parte fraccionaria 0,101₂ suma 1/2 y 1/8, es decir, 0,625, por lo que el total es 5,625. [Bloque II, tema 1, § 2.3](../../bloque-02-tecnologia-basica/tema-01.md#23-sistemas-de-numeración).

## Pregunta 65 · B

MFLOPS mide millones de operaciones de coma flotante por segundo. Es una tasa de trabajo expresada en operaciones de ese tipo y por unidad de tiempo. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo).

## Pregunta 66 · A

Cada canal transfiere 8 bytes por operación, de modo que 3200 MT/s producen 25,6 GB/s. Dos canales independientes agregan un ancho de banda teórico de 51,2 GB/s. [Kingston, glosario de memoria](https://www.kingston.com/en/memory/kingston-glossary) · [Bloque II, tema 1, § 8.6](../../bloque-02-tecnologia-basica/tema-01.md#86-módulos-canales-y-latencias-de-memoria).

## Pregunta 67 · C

En la cuantificación se asigna a cada muestra de amplitud un nivel de un conjunto discreto. El muestreo se ocupa de elegir los instantes en los que se mide la señal. [Bloque II, tema 1, § 2.1](../../bloque-02-tecnologia-basica/tema-01.md#21-información-analógica-y-digital) · [Bloque II, tema 1, § 2.8](../../bloque-02-tecnologia-basica/tema-01.md#28-representación-de-imágenes-sonido-y-vídeo).

## Pregunta 68 · C

En binary32, un exponente con todos sus bits a uno y una fracción no nula codifica un NaN. Con ese mismo exponente, una fracción nula codifica un infinito. [Oracle, formatos IEEE 754](https://docs.oracle.com/cd/E77782_01/html/E77791/z4000ac019878.html) · [Bloque II, tema 1, § 2.5](../../bloque-02-tecnologia-basica/tema-01.md#25-representación-de-números-reales).

## Pregunta 69 · C

En 0xC1200000, el signo vale 1, el exponente almacenado es 130 y el significando es 1,25. El valor es −1,25 × 2³ = −10. [Oracle, formatos IEEE 754](https://docs.oracle.com/cd/E77782_01/html/E77791/z4000ac019878.html) · [Bloque II, tema 1, § 2.5](../../bloque-02-tecnologia-basica/tema-01.md#25-representación-de-números-reales).

## Pregunta 70 · C

Con polling, el procesador lee periódicamente el estado del dispositivo para comprobar si necesita atención. La frecuencia de consulta influye en la espera y en la carga de CPU. [Bloque II, tema 1, § 7.2](../../bloque-02-tecnologia-basica/tema-01.md#72-entradasalida-e-interrupciones).

## Pregunta 71 · D

El exceso a 3 se calcula para cada cifra sumándole tres antes de codificarla. Para 8, el resultado decimal es 11, que en cuatro bits es 1011. [Bloque II, tema 1, § 2.6](../../bloque-02-tecnologia-basica/tema-01.md#26-otros-códigos-numéricos-y-orden-de-bytes).

## Pregunta 72 · C

La palabra 1011011 contiene cinco unos. Al añadir un 1 se obtienen seis unos y se cumple la condición de paridad par. [Bloque II, tema 1, § 3.4](../../bloque-02-tecnologia-basica/tema-01.md#34-detección-y-corrección-de-errores).

## Pregunta 73 · B

Una distancia mínima de 3 deja separados los patrones alcanzables mediante un único error desde cada palabra válida. Por eso se puede identificar de forma inequívoca qué palabra se envió y corregir un bit. [Bloque II, tema 1, § 3.4](../../bloque-02-tecnologia-basica/tema-01.md#34-detección-y-corrección-de-errores).

## Pregunta 74 · B

SIMD significa una sola instrucción sobre múltiples datos. La misma operación se aplica en paralelo a los ocho elementos del vector. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo) · [Bloque II, tema 1, § 5.9](../../bloque-02-tecnologia-basica/tema-01.md#59-clasificación-de-flynn).

## Pregunta 75 · C

124 + 4 produce 10000000₂ en ocho bits, sin acarreo fuera de ese ancho. Como la suma con signo de dos positivos excede +127 y el patrón tiene signo negativo, hay desbordamiento. [Bloque II, tema 1, § 2.4](../../bloque-02-tecnologia-basica/tema-01.md#24-representación-de-números-enteros).

## Pregunta 76 · D

Veinte bits permiten formar 2²⁰ direcciones. Como cada una identifica un octeto, el espacio direccionable es de 2²⁰ octetos, es decir, 1 MiB. [Bloque II, tema 1, § 6.3](../../bloque-02-tecnologia-basica/tema-01.md#63-direccionamiento-y-memoria-virtual).

## Pregunta 77 · A

MIMD describe varios flujos de instrucciones que trabajan sobre varios flujos de datos. Cada uno de los cuatro núcleos del ejemplo ejecuta su propio flujo. [Bloque II, tema 1, § 5.9](../../bloque-02-tecnologia-basica/tema-01.md#59-clasificación-de-flynn).

## Pregunta 78 · A

La ALU es la unidad aritmética y lógica. Realiza operaciones como suma y resta de enteros, comparaciones y funciones booleanas sobre sus operandos. [Bloque II, tema 1, § 5.4](../../bloque-02-tecnologia-basica/tema-01.md#54-unidad-central-de-proceso).

## Pregunta 79 · A

BCD 8421 codifica cada cifra decimal por separado con cuatro bits. El 7 se escribe 0111 y el 9 se escribe 1001, por lo que 79 queda como 0111 1001. [Bloque II, tema 1, § 2.6](../../bloque-02-tecnologia-basica/tema-01.md#26-otros-códigos-numéricos-y-orden-de-bytes).

## Pregunta 80 · C

El MDR (Memory Data Register) contiene el dato que se lee de memoria o que se va a depositar en ella. La dirección del acceso la conserva el MAR. [Bloque II, tema 1, § 5.5](../../bloque-02-tecnologia-basica/tema-01.md#55-registros-del-procesador) · [Bloque II, tema 1, § 5.6](../../bloque-02-tecnologia-basica/tema-01.md#56-ciclo-de-instrucción).

## Pregunta 81 · A

8192 palabras de 32 bits contienen 8192 × 4 bytes, es decir, 32 768 bytes. Al dividir entre 1024 se obtienen 32 KiB. [Bloque II, tema 1, § 2.2](../../bloque-02-tecnologia-basica/tema-01.md#22-unidades-de-información) · [Bloque II, tema 1, § 6.3](../../bloque-02-tecnologia-basica/tema-01.md#63-direccionamiento-y-memoria-virtual).

## Pregunta 82 · C

XOR devuelve uno en las posiciones donde los bits son distintos y cero donde coinciden. Al comparar 10101100 con 11001010 resulta 01100110. [Bloque II, tema 1, § 2.9](../../bloque-02-tecnologia-basica/tema-01.md#29-álgebra-de-boole-y-puertas-lógicas).

## Pregunta 83 · B

SO-DIMM es el formato compacto de módulo de memoria que se usa habitualmente en portátiles compatibles con módulos reemplazables. Su formato físico difiere del DIMM de tamaño completo. [Kingston, características y compatibilidad DDR5](https://www.kingston.com/en/memory/kingston-glossary) · [Bloque II, tema 1, § 8.6](../../bloque-02-tecnologia-basica/tema-01.md#86-módulos-canales-y-latencias-de-memoria).

## Pregunta 84 · A

Cada canal produce 48 000 muestras por segundo de 24 bits cada una. Con dos canales, el PCM sin compresión requiere 48 000 × 24 × 2 = 2 304 000 bit/s. [Bloque II, tema 1, § 2.8](../../bloque-02-tecnologia-basica/tema-01.md#28-representación-de-imágenes-sonido-y-vídeo).

## Pregunta 85 · B

El alfabeto base64url usa el guion `-` en la posición que ocupa `+` en Base64 y el guion bajo `_` en la que ocupa `/`, para adaptar la codificación a URL y nombres de archivo. [RFC 4648, Base64 y base64url](https://datatracker.ietf.org/doc/html/rfc4648#section-4) · [Bloque II, tema 1, § 2.7](../../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres).

## Pregunta 86 · B

En complemento a dos de 12 bits, el valor mínimo es −2¹¹ y el máximo, 2¹¹ − 1. Por tanto, el intervalo va de −2048 a 2047. [Bloque II, tema 1, § 2.4](../../bloque-02-tecnologia-basica/tema-01.md#24-representación-de-números-enteros).

## Pregunta 87 · D

Una arquitectura superescalar puede emitir o ejecutar más de una operación por ciclo usando unidades funcionales distintas. Depende de que las operaciones tengan recursos y operandos disponibles. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo).

## Pregunta 88 · D

La suma binaria completa es 1 00000000₂, por lo que se produce acarreo fuera de los ocho bits. Interpretados con signo, los operandos son −2 y +2 y el resultado cero es representable. [Bloque II, tema 1, § 2.4](../../bloque-02-tecnologia-basica/tema-01.md#24-representación-de-números-enteros).

## Pregunta 89 · D

Un canal de 64 bits transfiere 8 bytes por operación. 4800 millones de transferencias por segundo multiplicadas por 8 equivalen a 38,4 GB/s teóricos. [Kingston, glosario de memoria](https://www.kingston.com/en/memory/kingston-glossary) · [Bloque II, tema 1, § 8.6](../../bloque-02-tecnologia-basica/tema-01.md#86-módulos-canales-y-latencias-de-memoria).

## Pregunta 90 · B

La segmentación o pipeline divide la ejecución en etapas. Varias instrucciones pueden ocupar etapas diferentes al mismo tiempo, como búsqueda, decodificación y ejecución. [Bloque II, tema 1, § 5.8](../../bloque-02-tecnologia-basica/tema-01.md#58-rendimiento-y-paralelismo).

## Pregunta 91 · C

El opcode es el campo que indica la operación, como sumar o cargar. Otros campos de la instrucción pueden identificar los operandos y su forma de direccionarlos. [Bloque II, tema 1, § 5.6](../../bloque-02-tecnologia-basica/tema-01.md#56-ciclo-de-instrucción) · [Bloque II, tema 1, § 5.7](../../bloque-02-tecnologia-basica/tema-01.md#57-conjuntos-de-instrucciones-y-modos-de-direccionamiento).

## Pregunta 92 · B

El criterio de Nyquist para la señal dada exige una frecuencia de muestreo superior a dos veces 6 kHz en el caso ideal. Los 16 kHz de la opción superan los 12 kHz de referencia. [Bloque II, tema 1, § 2.1](../../bloque-02-tecnologia-basica/tema-01.md#21-información-analógica-y-digital) · [Bloque II, tema 1, § 2.8](../../bloque-02-tecnologia-basica/tema-01.md#28-representación-de-imágenes-sonido-y-vídeo).

## Pregunta 93 · B

En DRAM cada celda almacena carga que se va perdiendo con el tiempo. El controlador restaura periódicamente el contenido mediante refresco. [Bloque II, tema 1, § 8.5](../../bloque-02-tecnologia-basica/tema-01.md#85-memorias-ram).

## Pregunta 94 · D

11100101₂ equivale a 229 sin signo. Al tener el bit de signo a uno y tratarse de ocho bits, se resta 256 para obtener −27. [Bloque II, tema 1, § 2.4](../../bloque-02-tecnologia-basica/tema-01.md#24-representación-de-números-enteros).

## Pregunta 95 · B

En UTF-8, `A` ocupa un byte, `ñ` ocupa dos y `€` ocupa tres. El total sin BOM ni terminador es de seis bytes. [Unicode Consortium, UTF-8 y UTF-16](https://www.unicode.org/faq/utf_bom.html) · [Bloque II, tema 1, § 2.7](../../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres).

## Pregunta 96 · D

Un fallo de TLB indica que la traducción solicitada no estaba en esa caché. Si la página está disponible y su entrada es válida, la traducción se puede obtener de las tablas de páginas. [Intel, manuales de arquitectura Intel 64 e IA-32](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html) · [Bloque II, tema 1, § 6.3](../../bloque-02-tecnologia-basica/tema-01.md#63-direccionamiento-y-memoria-virtual).

## Pregunta 97 · D

La imagen contiene 800 × 600 = 480 000 píxeles. Con 24 bits, o tres bytes, por píxel, los datos ocupan 1 440 000 B. [Bloque II, tema 1, § 2.8](../../bloque-02-tecnologia-basica/tema-01.md#28-representación-de-imágenes-sonido-y-vídeo).

## Pregunta 98 · C

La política write-through propaga cada escritura en caché al nivel inferior en el momento de la escritura. Puede usar un búfer para que el procesador no deba esperar a que finalice la transferencia. [Bloque II, tema 1, § 6.2](../../bloque-02-tecnologia-basica/tema-01.md#62-memoria-caché).

## Pregunta 99 · C

En half-duplex los dos extremos pueden transmitir y recibir, tomando turnos. Solo un sentido está activo en cada instante. [Bloque II, tema 1, § 3.2](../../bloque-02-tecnologia-basica/tema-01.md#32-modalidades-de-transmisión).

## Pregunta 100 · C

Un TPS (Transaction Processing System) registra y procesa transacciones de la actividad diaria. Los pedidos, cobros y movimientos de inventario son ejemplos de operaciones que puede atender. [Bloque II, tema 1, § 4.4](../../bloque-02-tecnologia-basica/tema-01.md#44-tipos-de-sistemas-de-información).

## Pregunta 101 · A

ARM pertenece a la familia de arquitecturas RISC, con instrucciones y modelo de ejecución propios. [Bloque II, tema 1, § 5](../../bloque-02-tecnologia-basica/tema-01.md#5-arquitectura-de-ordenadores) · [INAP · 2021-11-06 · pregunta 25](../../examenes/tai-l-2021.json).

## Pregunta 102 · B

Harvard separa memoria e interfaces de datos e instrucciones; von Neumann comparte memoria principal. [Bloque II, tema 1, § 5](../../bloque-02-tecnologia-basica/tema-01.md#5-arquitectura-de-ordenadores) · [INAP · 2021-11-06 · reserva 1](../../examenes/tai-l-2021.json).

## Pregunta 103 · B

La ALU es la unidad aritmético-lógica integrada en la CPU. [Bloque II, tema 1, § 5](../../bloque-02-tecnologia-basica/tema-01.md#5-arquitectura-de-ordenadores) · [INAP · 2023-09-17 · pregunta 24](../../examenes/tai-l-2023.json).

## Pregunta 104 · B

Flynn clasifica arquitecturas por número de flujos de instrucciones y datos: SISD, SIMD, MISD y MIMD. [Bloque II, tema 1, § 5](../../bloque-02-tecnologia-basica/tema-01.md#5-arquitectura-de-ordenadores) · [INAP · 2024-12-14 · pregunta 19](../../examenes/tai-l-2024-a.json).

## Pregunta 105 · C

El sistema hexadecimal usa 0–9 y A–F; ACCEDA contiene exclusivamente esos símbolos. [Bloque II, tema 1, § 2](../../bloque-02-tecnologia-basica/tema-01.md#2-representación-de-la-información) · [INAP · 2024-12-14 · pregunta 20](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · A

La caché L1 se encuentra dentro del núcleo, tiene baja latencia y suele ser menor que L2 y L3. [Bloque II, tema 1, § 6](../../bloque-02-tecnologia-basica/tema-01.md#6-organización-y-direccionamiento-de-la-memoria) · [INAP · 2026-05-23 · pregunta 23](../../examenes/tai-l-2026-a.json).

## Pregunta 107 · D

Los buses trasladan datos, direcciones y señales de control entre los componentes. [Bloque II, tema 1, § 7](../../bloque-02-tecnologia-basica/tema-01.md#7-buses-y-gestión-de-entradasalida) · [INAP · 2026-05-23 · pregunta 24](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · C

El IR (Instruction Register) conserva la instrucción que la unidad de control decodifica o ejecuta. [Bloque II, tema 1, § 5](../../bloque-02-tecnologia-basica/tema-01.md#5-arquitectura-de-ordenadores) · [INAP · 2026-07-24 · pregunta 21](../../examenes/tai-l-2026-extraordinario.json).
