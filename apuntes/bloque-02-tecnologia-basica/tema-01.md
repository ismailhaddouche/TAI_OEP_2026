# Tema 1. Informática básica. Representación y comunicación de la información: elementos constitutivos de un sistema de información. Características y funciones. Arquitectura de ordenadores. Componentes internos de los equipos microinformáticos.

**Bloque II. Tecnología básica**

## 1. Informática básica

<mark>La <u>informática</u> estudia el tratamiento automático de la información. Un ordenador es una máquina programable que recibe, almacena y procesa datos.</mark>

### 1.1. Datos, información y tratamiento

| Concepto | Definición |
| --- | --- |
| <mark>Dato</mark> | <mark>Representación de un hecho, valor o símbolo susceptible de tratamiento.</mark> |
| <mark>Información</mark> | <mark>Datos interpretados en un contexto que les atribuye significado.</mark> |
| <mark>Instrucción</mark> | <mark>Operación codificada que puede ejecutar un procesador.</mark> |
| <mark>Programa</mark> | <mark>Conjunto organizado de instrucciones destinado a realizar una tarea.</mark> |
| <mark>Algoritmo</mark> | <mark>Secuencia finita y definida de operaciones para resolver un problema.</mark> |

<mark>Tratamiento automático: captura, validación, transformación, almacenamiento, recuperación y comunicación de datos. La salida puede ser una nueva entrada.</mark>

### 1.2. Hardware, software y firmware

| Elemento | Función y ejemplos |
| --- | --- |
| <mark>Hardware</mark> | <mark>Componentes físicos: procesador, memoria, placa base y dispositivos.</mark> |
| <mark>Software de sistema</mark> | <mark>Sistema operativo, controladores y utilidades que gestionan recursos.</mark> |
| <mark>Software de aplicación</mark> | <mark>Programas destinados a tareas de los usuarios.</mark> |
| <mark>Software de desarrollo</mark> | <mark>Compiladores, intérpretes, depuradores y herramientas de programación.</mark> |
| <mark>Firmware</mark> | <mark>Software de bajo nivel, almacenado habitualmente en memoria no volátil, que inicializa o controla un dispositivo.</mark> |

<mark>El firmware no volátil puede actualizarse. Los controladores permiten al SO utilizar los dispositivos; no son firmware.</mark>

### 1.3. Clasificación de los sistemas de computación

| Sistema | Características |
| --- | --- |
| <mark>Superordenador</mark> | <mark>Computación de altas prestaciones, con gran capacidad de procesamiento paralelo.</mark> |
| <mark>Mainframe</mark> | <mark>Gran capacidad de E/S, transacciones, fiabilidad y concurrencia.</mark> |
| <mark>Servidor</mark> | <mark>Proporciona recursos o servicios a otros sistemas.</mark> |
| <mark>Estación de trabajo</mark> | <mark>Equipo destinado a aplicaciones profesionales de cálculo o diseño.</mark> |
| <mark>Ordenador personal (PC, Personal Computer)</mark> | <mark>Equipo de propósito general diseñado para el uso individual, como un ordenador de sobremesa (desktop) o portátil (laptop o notebook).</mark> |
| <mark>Sistema embebido</mark> | <mark>Computación integrada en un producto con una función concreta.</mark> |
| <mark>Dispositivo móvil</mark> | <mark>Equipo de uso móvil, como un teléfono inteligente o una tableta, con restricciones de energía y tamaño.</mark> |

<mark>Las categorías se solapan. Históricamente, miniordenador: equipo intermedio multiusuario; microordenador: equipo con microprocesador como CPU (p. ej., PC).</mark>

Evolución histórica de la tecnología: válvulas de vacío → transistores → circuitos integrados (CI) → microprocesadores.

## 2. Representación de la información

### 2.1. Información analógica y digital

<mark>Analógica: magnitud continua. Digital: símbolos discretos (0 y 1 en informática binaria).</mark>

![Señal continua, muestras en instantes discretos y cuantificación a cuatro niveles codificados con dos bits.](../../recursos/imagenes/digitalizacion-senal.svg)

La digitalización de una señal analógica comprende tres operaciones:

- Muestreo: medición del valor de la señal en instantes determinados.
- <mark>Cuantificación: asignación de cada muestra a un nivel discreto.</mark>
- Codificación: representación de los niveles mediante símbolos, normalmente bits.

### 2.2. Unidades de información

| Unidad | Nombre o significado | Tamaño |
| --- | --- | --- |
| <mark>Bit (b)</mark> | <mark>Binary digit (dígito binario)</mark> | <mark>1 bit: 0 o 1</mark> |
| <mark>Nibble</mark> | <mark>Semiocteto</mark> | <mark>4 bits</mark> |
| <mark>Byte (B)</mark> | <mark>Octeto</mark> | <mark>8 bits</mark> |
| <mark>Word</mark> | <mark>Palabra</mark> | <mark>Depende de la arquitectura</mark> |
| <mark>Qubit</mark> | <mark>Cúbit, unidad de información cuántica</mark> | <mark>Estado cuántico de dos niveles</mark> |

| Unidad decimal (SI) | Equivalencia | Unidad binaria (IEC) | Equivalencia |
| --- | --- | --- | --- |
| <mark>Kilobyte (kB)</mark> | <mark>10³ B</mark> | <mark>Kibibyte (KiB)</mark> | <mark>2¹⁰ B</mark> |
| <mark>Megabyte (MB)</mark> | <mark>10⁶ B</mark> | <mark>Mebibyte (MiB)</mark> | <mark>2²⁰ B</mark> |
| <mark>Gigabyte (GB)</mark> | <mark>10⁹ B</mark> | <mark>Gibibyte (GiB)</mark> | <mark>2³⁰ B</mark> |
| <mark>Terabyte (TB)</mark> | <mark>10¹² B</mark> | <mark>Tebibyte (TiB)</mark> | <mark>2⁴⁰ B</mark> |
| <mark>Petabyte (PB)</mark> | <mark>10¹⁵ B</mark> | <mark>Pebibyte (PiB)</mark> | <mark>2⁵⁰ B</mark> |
| <mark>Exabyte (EB)</mark> | <mark>10¹⁸ B</mark> | <mark>Exbibyte (EiB)</mark> | <mark>2⁶⁰ B</mark> |
| Zettabyte (ZB) | 10²¹ B | Zebibyte (ZiB) | 2⁷⁰ B |
| Yottabyte (YB) | 10²⁴ B | Yobibyte (YiB) | 2⁸⁰ B |
| Ronnabyte (RB) | 10²⁷ B | Robibyte (RiB) | 2⁹⁰ B |
| Quettabyte (QB) | 10³⁰ B | Quebibyte (QiB) | 2¹⁰⁰ B |

- <mark>SI (Sistema Internacional): cada salto multiplica por 1 000. IEC (International Electrotechnical Commission): cada salto binario multiplica por 1 024.</mark>
- <mark>1 kB = 1 000 B; 1 KiB = 1 024 B; 1 MiB = 1 048 576 B.</mark>
- Para pasar a una unidad inferior, multiplicar; a una superior, dividir.
- <mark>Ejemplo: 3 MiB = 3 × 1 024² = 3 145 728 B.</mark>
- 100 Mbit/s ÷ 8 = 12,5 MB/s. b = bit; B = byte.

Los prefijos ronna y quetta se añadieron al SI en 2022; robi y quebi se incorporaron en IEC 80000-13:2025.

### 2.3. Sistemas de numeración

<mark>En base b, cada cifra se multiplica por b elevada a su posición (0 para la unidad, aumentando hacia la izquierda).</mark>

| Sistema | Base | Dígitos |
| --- | --- | --- |
| <mark>Binario</mark> | <mark>2</mark> | <mark>0, 1</mark> |
| <mark>Octal</mark> | <mark>8</mark> | <mark>0–7</mark> |
| <mark>Decimal</mark> | <mark>10</mark> | <mark>0–9</mark> |
| <mark>Hexadecimal</mark> | <mark>16</mark> | <mark>0–9, A–F</mark> |

| Decimal | Binario | Hexadecimal |
| --- | --- | --- |
| 0 | `0000` | 0 |
| 1 | `0001` | 1 |
| 2 | `0010` | 2 |
| 3 | `0011` | 3 |
| 4 | `0100` | 4 |
| 5 | `0101` | 5 |
| 6 | `0110` | 6 |
| 7 | `0111` | 7 |
| 8 | `1000` | 8 |
| 9 | `1001` | 9 |
| 10 | `1010` | A |
| 11 | `1011` | B |
| 12 | `1100` | C |
| 13 | `1101` | D |
| 14 | `1110` | E |
| 15 | `1111` | F |

#### 2.3.1. Conversión entre bases

**De decimal a binario, octal o hexadecimal**

Divisiones sucesivas (enteros no negativos):

1. Dividir entre la base de destino (2, 8 o 16).
2. Anotar cociente entero y resto.
3. Repetir con el cociente hasta que sea 0.
4. Leer los restos de abajo arriba; en hexadecimal, 10–15 = A–F.

El cero se representa como 0 en cualquier base.

**Decimal a binario: 45₁₀**

| División | Cociente | Resto |
| --- | ---: | ---: |
| 45 ÷ 2 | 22 | 1 |
| 22 ÷ 2 | 11 | 0 |
| 11 ÷ 2 | 5 | 1 |
| 5 ÷ 2 | 2 | 1 |
| 2 ÷ 2 | 1 | 0 |
| 1 ÷ 2 | 0 | 1 |

Restos de abajo arriba: **45₁₀ = 101101₂**.

Método alternativo: descomposición en potencias de 2.

| Potencia | 2⁵ | 2⁴ | 2³ | 2² | 2¹ | 2⁰ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Valor | 32 | 16 | 8 | 4 | 2 | 1 |
| Bit | 1 | 0 | 1 | 1 | 0 | 1 |

De mayor a menor: 45 − 32 = 13; 16 no cabe; 13 − 8 = 5; 5 − 4 = 1; 2 no cabe; 1 − 1 = 0. Así, 45 = 32 + 8 + 4 + 1.

**Decimal a octal: 45₁₀**

| División | Cociente | Resto |
| --- | ---: | ---: |
| 45 ÷ 8 | 5 | 5 |
| 5 ÷ 8 | 0 | 5 |

Restos de abajo arriba: **45₁₀ = 55₈**.

**Decimal a hexadecimal: 45₁₀**

| División | Cociente | Resto |
| --- | ---: | --- |
| 45 ÷ 16 | 2 | 13 (D) |
| 2 ÷ 16 | 0 | 2 |

Restos de abajo arriba (13 = D): **45₁₀ = 2D₁₆**.

**De binario, octal o hexadecimal a decimal**

1. Numerar las posiciones desde la derecha (0, 1, 2…).
2. <mark>Multiplicar cada cifra por base^posición (A–F = 10–15).</mark>
3. Sumar los productos.

| Conversión | Desarrollo |
| --- | --- |
| <mark>Binario a decimal</mark> | 101101₂ = 1 × 2⁵ + 0 × 2⁴ + 1 × 2³ + 1 × 2² + 0 × 2¹ + 1 × 2⁰ = 32 + 8 + 4 + 1 = 45₁₀ |
| <mark>Octal a decimal</mark> | <mark>55₈ = 5 × 8¹ + 5 × 8⁰ = 40 + 5 = 45₁₀</mark> |
| <mark>Hexadecimal a decimal</mark> | <mark>2D₁₆ = 2 × 16¹ + 13 × 16⁰ = 32 + 13 = 45₁₀</mark> |

**Conversión directa entre binario, octal y hexadecimal**

8 = 2³ y 16 = 2⁴: agrupar desde la derecha, añadiendo ceros a la izquierda si hace falta.

- <mark>Binario a octal: grupos de tres bits: `101 101` → `5 5` → 55₈.</mark>
- <mark>Binario a hexadecimal: grupos de cuatro bits: `0010 1101` → `2 D` → 2D₁₆.</mark>
- Octal a binario: tres bits por cifra, incluidos ceros intermedios: 55₈ → `101 101` → 101101₂.
- <mark>Hexadecimal a binario: cuatro bits por cifra: 2D₁₆ → `0010 1101` → 101101₂.</mark>
- Octal ↔ hexadecimal: usar binario intermedio. 55₈ → `101 101` → `0010 1101` → 2D₁₆.

**Conversión de números con parte fraccionaria**

Multiplicar la fracción por la base, anotar la parte entera y repetir con la fracción restante hasta obtener 0 o la precisión deseada. Leer las cifras en orden de obtención.

Ejemplo: convertir 0,625 decimal a binario.

| Multiplicación | Cifra | Fracción restante |
| --- | ---: | ---: |
| 0,625 × 2 = 1,25 | 1 | 0,25 |
| 0,25 × 2 = 0,5 | 0 | 0,5 |
| 0,5 × 2 = 1,0 | 1 | 0 |

Resultado: **0,625₁₀ = 0,101₂**. La conversión inversa utiliza exponentes negativos a la derecha de la coma: 1 × 2⁻¹ + 0 × 2⁻² + 1 × 2⁻³ = 0,5 + 0,125 = 0,625.

Convertir ambas partes por separado: 45,625₁₀ = 101101,101₂.

Entre binario, octal y hexadecimal, agrupar desde la coma hacia los extremos; completar con ceros a la izquierda de la parte entera o a la derecha de la fracción.

0,625 decimal tiene representación binaria finita; 0,1 es periódica en binario. Esto explica errores de representación en coma flotante.

#### 2.3.2. Aritmética binaria

La <mark>suma binaria se hace de derecha a izquierda</mark>. En cada columna, incluido el acarreo que llega, se escribe <mark>**0 y se lleva 1** si el total es 2</mark>, o se escribe <mark>**1 y se lleva 1** si es 3</mark>. Con 0 o 1, se escribe ese bit y no se lleva nada.

<mark>**Ejemplo:** 0011₂ + 0011₂ = 0110₂ (3 + 3 = 6). El <u>acarreo de salida</u> es el que rebasa el bit de más a la izquierda cuando el número de bits está fijado.</mark>

### 2.4. Representación de números enteros

<mark>Con n bits hay 2ⁿ patrones</mark>. El mismo patrón puede tener valores distintos: por ejemplo, <mark>`11111111` vale 255 sin signo y −1 en complemento a dos</mark>. La <mark>longitud y la representación se deben conocer</mark> antes de interpretar el patrón.

| Representación | Cómo se lee o se obtiene un negativo | Intervalo con n bits |
| --- | --- | --- |
| <mark>Sin signo</mark> | <mark>Todos los bits contribuyen al valor; no hay negativos.</mark> | <mark>De 0 a 2ⁿ − 1.</mark> |
| <mark>Signo y magnitud</mark> | <mark>El primer bit indica el signo (1 negativo); el resto da la magnitud.</mark> | <mark>De −(2ⁿ⁻¹ − 1) a 2ⁿ⁻¹ − 1.</mark> |
| <mark>Complemento a uno (C1)</mark> | <mark>Para cambiar el signo se invierte cada bit en su posición.</mark> | <mark>De −(2ⁿ⁻¹ − 1) a 2ⁿ⁻¹ − 1.</mark> |
| <mark>Complemento a dos (C2)</mark> | <mark>Para cambiar el signo se invierten los bits y se suma 1, con el ancho fijado.</mark> | <mark>De −2ⁿ⁻¹ a 2ⁿ⁻¹ − 1.</mark> |

<mark>Con ocho bits, +5 es `00000101` en los tres formatos con signo. Para −5 se obtiene `10000101` en signo y magnitud, `11111010` en C1 y `11111011` en C2.</mark> Invertir no significa cambiar el orden de los bits. En C1 y C2, si el primer bit es 0, el patrón se lee directamente: no se invierte ni se suma 1.

Signo y magnitud y C1 tienen dos representaciones de cero. C2 solo tiene una. Con ocho bits, el patrón `10000000` representa −128 porque el primer bit pesa −128 y los demás tienen pesos positivos. El mayor positivo es `01111111` (127). Si se calcula la magnitud de −128 invirtiendo y sumando 1, el resultado se lee **sin signo**: 128.

<mark>En complemento a dos</mark>, para ampliar el ancho sin cambiar el valor <mark>se repite el bit de signo a la izquierda</mark>. <mark>La extensión sin signo añade ceros</mark>.

| Suma de 8 bits | Resultado | Interpretación |
| --- | --- | --- |
| <mark>`01111111` + `00000001`</mark> | <mark>`10000000`</mark> | <mark>127 + 1 desborda en C2; no hay acarreo de salida.</mark> |
| <mark>`11111111` + `00000001`</mark> | <mark>`00000000`</mark> | <mark>Hay acarreo de salida: 255 + 1 desborda sin signo; −1 + 1 no desborda en C2.</mark> |

<mark>En una suma sin signo, el acarreo de salida indica desbordamiento. En C2, hay desbordamiento cuando dos operandos del mismo signo producen un resultado de signo contrario.</mark>

### 2.5. Representación de números reales

<mark>En coma fija, la posición de la coma está predeterminada. En <u>coma flotante</u>, el exponente permite desplazar la coma, como en la notación científica. Los campos binarios de IEEE 754 son:</mark>

| Formato | Signo | Exponente | Fracción | Sesgo |
| --- | --- | --- | --- | --- |
| <mark>binary16 (media precisión)</mark> | <mark>1 bit</mark> | <mark>5 bits</mark> | <mark>10 bits</mark> | <mark>15</mark> |
| <mark>binary32 (simple precisión)</mark> | <mark>1 bit</mark> | <mark>8 bits</mark> | <mark>23 bits</mark> | <mark>127</mark> |
| <mark>binary64 (doble precisión)</mark> | <mark>1 bit</mark> | <mark>11 bits</mark> | <mark>52 bits</mark> | <mark>1 023</mark> |

En un valor normal, el **signo** determina si es positivo o negativo; la **fracción** se escribe detrás de un 1 implícito para formar el significando; el **exponente efectivo** es el valor del campo leído sin signo menos el sesgo. Si el exponente efectivo es positivo, la coma binaria se desplaza a la derecha; si es negativo, a la izquierda.

Por ejemplo, en binary16, `1 | 10000 | 1000000000` tiene <mark>signo negativo</mark>, <mark>exponente efectivo 16 − 15 = 1</mark> y <mark>significando 1,1₂</mark>. Al <mark>desplazar la coma un lugar a la derecha</mark> se obtiene 11₂. El <mark>valor es −3</mark>. El <mark>signo del número y el signo del exponente son independientes</mark>.

El exponente de todo ceros se reserva para ceros y subnormales; el de todo unos, para infinitos (fracción cero) y NaN (Not a Number). La regla del 1 implícito no se aplica a estos patrones. La precisión es finita: valores como 0,1 se almacenan redondeados.

### 2.6. Otros códigos numéricos y orden de bytes

| Código o concepto | Características |
| --- | --- |
| <mark>BCD (Binary-Coded Decimal)</mark> | <mark>Codifica cada cifra decimal por separado mediante cuatro bits en su forma 8421.</mark> |
| <mark>Código Gray</mark> | <mark>Dos valores consecutivos de la secuencia difieren en un solo bit; reduce la ambigüedad de las transiciones, pero no corrige errores.</mark> |
| <mark>Big-endian</mark> | <mark>Almacena el byte más significativo en la dirección de memoria más baja.</mark> |
| <mark>Little-endian</mark> | <mark>Almacena el byte menos significativo en la dirección más baja.</mark> |

<mark>El número decimal 45 se representa en BCD como `0100 0101`, mientras su representación binaria ordinaria es `0010 1101` con ocho bits.</mark>

El orden de bytes no implica invertir los bits dentro de cada byte.

Aiken (2421) y exceso a 3 también codifican cada cifra por separado. El primero utiliza los pesos 2, 4, 2 y 1 con una asignación fija; en el segundo se suma 3 a la cifra antes de escribirla en binario. Ambos son autocomplementarios: invertir los bits da el código de la cifra que falta para llegar a 9.

### 2.7. Codificación de caracteres

| Código | Características |
| --- | --- |
| <mark>ASCII (American Standard Code for Information Interchange)</mark> | <mark>Código de 7 bits con 128 posiciones, incluidos caracteres de control.</mark> |
| <mark>ISO/IEC 8859</mark> | <mark>Familia de codificaciones de un byte para distintos repertorios de caracteres.</mark> |
| <mark>EBCDIC (Extended Binary Coded Decimal Interchange Code)</mark> | <mark>Familia de códigos de 8 bits empleada en sistemas IBM.</mark> |
| <mark>Unicode</mark> | <mark>Repertorio de caracteres y puntos de código, representable mediante diversas formas de codificación.</mark> |

<mark>Unicode asigna puntos de código; UTF (Unicode Transformation Format) los representa en unidades de código.</mark>

| Forma | Unidad de código | Longitud de un valor escalar Unicode |
| --- | --- | --- |
| <mark>UTF-8</mark> | <mark>8 bits</mark> | <mark>1–4 bytes.</mark> |
| <mark>UTF-16</mark> | <mark>16 bits</mark> | <mark>2 o 4 bytes.</mark> |
| <mark>UTF-32</mark> | <mark>32 bits</mark> | <mark>4 bytes.</mark> |

<mark>UTF-8 conserva ASCII</mark>. <mark>UTF-16 usa pares de sustitutos fuera del plano multilingüe básico (BMP)</mark>. Un carácter visible puede combinar varios puntos de código.

UTF-8: U+0000–U+007F = 1 B; U+0080–U+07FF = 2 B; U+0800–U+FFFF = 3 B (excepto sustitutos); U+10000–U+10FFFF = 4 B. A (1 B) + ñ (2 B) + € (3 B) = 6 B.

BOM (Byte Order Mark): orden de bytes en UTF-16/32; firma opcional en UTF-8.

<mark>ASCII: controles 0–31 y 127</mark>; <mark>espacio e imprimibles 32–126</mark>. <mark>La paridad no pertenece a ASCII</mark>.

ISO/IEC 8859-1 (Latin-1): tildes y ñ, sin euro; 8859-15 (Latin-9) incluye €. Windows-1252 difiere de Latin-1, especialmente en 80–9F hexadecimal.

ISO/IEC 10646: UCS (Universal Coded Character Set), coordinado con Unicode. UTF son codificaciones, no repertorios independientes.

#### 2.7.1. Formatos de intercambio

Base64 (RFC 4648): 3 octetos (24 bits) → 4 símbolos de 6 bits (A–Z, a–z, 0–9, +, /). Relleno final: uno o dos `=` si faltan octetos. Longitud = 4 × ⌈n/3⌉ caracteres para n bytes (redondeo hacia arriba). Aumenta el tamaño ≈ 1/3; no cifra ni comprime. base64url sustituye + y / por - y _. Ejemplo: «TAI» → `VEFJ`.

ISO 8601: fechas y horas: `2030-04-15T09:30:00Z` (T separa fecha y hora; Z indica UTC).

### 2.8. Representación de imágenes, sonido y vídeo

| Información | Elementos de representación |
| --- | --- |
| <mark>Imagen de mapa de bits</mark> | <mark>Píxeles, dimensiones, profundidad de color y canales.</mark> |
| <mark>Imagen vectorial</mark> | <mark>Figuras geométricas, coordenadas y propiedades gráficas.</mark> |
| <mark>Sonido digital</mark> | <mark>Muestras, frecuencia de muestreo, profundidad de bits y canales.</mark> |
| <mark>Vídeo digital</mark> | <mark>Sucesión de imágenes, resolución, frecuencia de fotogramas y codificación audiovisual.</mark> |

![La misma figura representada por una cuadrícula de píxeles y por un círculo definido geométricamente.](../../recursos/imagenes/mapa-bits-vector.svg)

<mark>RGB de 24 bits: 8 bits por canal (rojo, verde, azul).</mark>

Tamaño sin compresión (B) = anchura × altura × bits por píxel / 8 (sin cabeceras ni relleno). Ejemplo: 1 024 × 768 × 24 / 8 = 2 359 296 B = 2,25 MiB.

<mark>PCM (Pulse-Code Modulation): tasa binaria = frecuencia de muestreo × bits por muestra × canales. Ejemplo: 44,1 kHz × 16 × 2 = 1 411 200 bit/s (sin cabeceras).</mark>

Teorema de muestreo: para reconstrucción ideal de una señal limitada en banda, frecuencia de muestreo superior al doble de la máxima frecuencia.

| Compresión | Características |
| --- | --- |
| <mark>Sin pérdida</mark> | <mark>Permite recuperar los datos originales exactamente.</mark> |
| <mark>Con pérdida</mark> | <mark>Descarta información según criterios perceptuales o de aproximación; la reconstrucción puede diferir del original.</mark> |

Huffman asigna códigos de longitud variable más cortos a los símbolos frecuentes, sin prefijos ambiguos. Los [algoritmos de compresión y formatos de archivo](tema-03.md#46-compresión-y-empaquetado) desarrollan DEFLATE y su uso en GZIP.

### 2.9. Álgebra de Boole y puertas lógicas

<mark>El álgebra de Boole opera con valores binarios. Las puertas lógicas implementan estas operaciones mediante circuitos.</mark>

| Operación | Resultado |
| --- | --- |
| <mark>NOT</mark> | <mark>Invierte el valor de entrada.</mark> |
| <mark>AND</mark> | <mark>Vale 1 si todas sus entradas valen 1.</mark> |
| <mark>OR</mark> | <mark>Vale 1 si al menos una entrada vale 1.</mark> |
| <mark>XOR</mark> | <mark>Para dos entradas, vale 1 si son diferentes.</mark> |
| <mark>NAND</mark> | <mark>Negación de AND.</mark> |
| <mark>NOR</mark> | <mark>Negación de OR.</mark> |
| <mark>XNOR</mark> | <mark>Para dos entradas, vale 1 si son iguales.</mark> |

| A | B | AND | OR | XOR | NAND | NOR | XNOR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <mark>0</mark> | <mark>0</mark> | <mark>0</mark> | <mark>0</mark> | <mark>0</mark> | <mark>1</mark> | <mark>1</mark> | <mark>1</mark> |
| <mark>0</mark> | <mark>1</mark> | <mark>0</mark> | <mark>1</mark> | <mark>1</mark> | <mark>1</mark> | <mark>0</mark> | <mark>0</mark> |
| <mark>1</mark> | <mark>0</mark> | <mark>0</mark> | <mark>1</mark> | <mark>1</mark> | <mark>1</mark> | <mark>0</mark> | <mark>0</mark> |
| <mark>1</mark> | <mark>1</mark> | <mark>1</mark> | <mark>1</mark> | <mark>0</mark> | <mark>0</mark> | <mark>0</mark> | <mark>1</mark> |

La negación de 0 es 1 y la negación de 1 es 0. Las leyes de De Morgan establecen que <mark>NOT(A AND B) equivale a (NOT A) OR (NOT B)</mark>, y <mark>NOT(A OR B) equivale a (NOT A) AND (NOT B)</mark>.

NAND y NOR son puertas universales: cada una permite construir las demás funciones lógicas básicas.

Los circuitos combinacionales producen salidas determinadas por las entradas actuales, como sumadores, multiplexores y decodificadores. Los circuitos secuenciales incorporan estado, como biestables, registros y contadores.

![Símbolos de las puertas AND, OR, NOT, NAND, NOR y XOR con sus expresiones booleanas.](../../recursos/imagenes/puertas-logicas-simbolos.svg)

## 3. Comunicación de la información

### 3.1. Elementos del proceso de comunicación

**Modelo funcional de comunicación**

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
    A["Fuente de información"] -->|Mensaje| B["Emisor y codificador"]
    B -->|Señal transmitida| C["Canal"]
    N["Ruido e interferencias"] -.->|Perturbación| C
    C -->|Señal recibida| D["Receptor y decodificador"]
    D -->|Mensaje recuperado| E["Destino"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class N,E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Elemento | Función |
| --- | --- |
| <mark>Emisor</mark> | <mark>Genera o adapta la información para transmitirla.</mark> |
| <mark>Mensaje</mark> | <mark>Contenido comunicado.</mark> |
| <mark>Código</mark> | <mark>Conjunto de símbolos y reglas de representación.</mark> |
| <mark>Canal</mark> | <mark>Medio físico o lógico por el que circula la señal.</mark> |
| <mark>Receptor</mark> | <mark>Recibe e interpreta la señal.</mark> |
| <mark>Protocolo</mark> | <mark>Reglas que coordinan el intercambio de información.</mark> |
| Ruido | Perturbación que puede alterar la señal. |

### 3.2. Modalidades de transmisión

| Modalidad | Características |
| --- | --- |
| <mark>Simplex</mark> | <mark>Comunicación en un único sentido.</mark> |
| <mark>Half-duplex</mark> | <mark>Comunicación en ambos sentidos, pero no simultáneamente.</mark> |
| <mark>Full-duplex</mark> | <mark>Comunicación simultánea en ambos sentidos.</mark> |
| <mark>Serie</mark> | <mark>Los bits se transmiten sucesivamente por un canal o carril.</mark> |
| <mark>Paralela</mark> | <mark>Se transmiten varios bits simultáneamente por varias líneas.</mark> |
| <mark>Síncrona</mark> | <mark>Emisor y receptor mantienen una referencia de temporización para interpretar los datos.</mark> |
| <mark>Asíncrona</mark> | <mark>La sincronización puede establecerse para cada unidad de transmisión, como mediante bits de inicio y parada.</mark> |

<mark>Criterios independientes: sentido, organización de bits y temporización (p. ej., serie full-duplex).</mark>

### 3.3. Velocidad, latencia y capacidad

| Magnitud | Significado |
| --- | --- |
| <mark>Tasa binaria</mark> | <mark>Bits transmitidos por unidad de tiempo (bit/s).</mark> |
| <mark>Tasa de símbolos</mark> | <mark>Símbolos por segundo: Bd (baudio).</mark> |
| <mark>Ancho de banda de señal</mark> | <mark>Intervalo de frecuencias utilizado, expresado en Hz.</mark> |
| <mark>Latencia</mark> | <mark>Retardo de una operación; s, ms, µs o ns.</mark> |
| <mark>Rendimiento efectivo (throughput)</mark> | <mark>Datos útiles por unidad de tiempo: bit/s o B/s.</mark> |

<mark>Un símbolo puede representar varios bits. El rendimiento efectivo solo cuenta los datos útiles, no las cabeceras ni otras sobrecargas.</mark>

Tiempo ideal (s) = tamaño (bits) / tasa (bit/s). En la práctica se añaden propagación, procesamiento y espera.

### 3.4. Detección y corrección de errores

| Mecanismo | Función |
| --- | --- |
| <mark>Bit de paridad</mark> | <mark>Añade un bit</mark> para que el <mark>número de unos sea par o impar</mark>. <mark>Detecta un número impar de inversiones</mark>, pero <mark>no localiza por sí solo los errores</mark>. |
| <mark>Suma de comprobación (checksum)</mark> | <mark>Calcula un valor de control sobre un conjunto de datos.</mark> |
| <mark>CRC (Cyclic Redundancy Check)</mark> | <mark>Utiliza un cálculo polinómico binario para detectar errores.</mark> |
| <mark>Código de Hamming</mark> | <mark>Añade redundancia estructurada para localizar y corregir determinados errores.</mark> |
| <mark>Retransmisión</mark> | <mark>Solicita o repite datos cuando se detectan pérdidas o errores.</mark> |

<mark>La detección de errores accidentales no garantiza autenticidad ni sustituye una firma digital.</mark>

- <mark>**Hamming:** dos palabras válidas difieren en al menos **3 bits** (distancia mínima 3). Si se altera un solo bit, puede localizarlo y corregirlo.</mark>
- <mark>**Hamming extendido:** añade un bit de paridad global. Si falla **1 bit**, lo corrige; si fallan **2 bits**, los detecta, pero no los corrige. Esto es SECDED (Single Error Correction, Double Error Detection).</mark>

Reed-Solomon corrige errores de símbolos, incluidos errores en ráfaga.

Hash criptográfico: resumen de longitud definida; comprueba integridad frente a una referencia fiable, no autenticidad por sí solo.

## 4. Sistemas de información

### 4.1. Concepto y elementos constitutivos

<mark>Un <u>sistema de información</u> organiza recursos tecnológicos, humanos y organizativos para obtener, tratar, almacenar y distribuir información.</mark>

| Elemento | Función |
| --- | --- |
| <mark>Personas</mark> | <mark>Usuarios, gestores, responsables y personal técnico.</mark> |
| <mark>Datos</mark> | <mark>Materia prima que se captura, organiza y transforma.</mark> |
| <mark>Procedimientos</mark> | <mark>Reglas y métodos de actuación.</mark> |
| <mark>Hardware</mark> | <mark>Infraestructura física de tratamiento y almacenamiento.</mark> |
| <mark>Software</mark> | <mark>Aplicaciones y programas que automatizan operaciones.</mark> |
| <mark>Comunicaciones</mark> | <mark>Recursos para intercambiar información entre componentes y usuarios.</mark> |

Sistema informático: parte tecnológica del sistema de información.

### 4.2. Funciones y ciclo de la información

**Funciones de un sistema de información**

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
    A[/"Entrada de datos"/] --> B["Tratamiento<br/>· Validación<br/>· Transformación"]
    B <--> D[("Almacenamiento<br/>Datos y resultados")]
    B --> C[/"Salida de información"/]
    C --> E["Usuarios y decisiones"]
    E -.->|Retroalimentación| A
    F["Control y seguridad<br/>Función transversal"] -.-> A
    F -.-> B
    F -.-> C
    F -.-> D
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>Entrada: datos internos o externos. Tratamiento: validación, ordenación y transformación. Almacenamiento: conservación. Salida: comunicación. Retroalimentación: ajuste según resultados. Control y seguridad transversales.</mark>

### 4.3. Características y calidad de la información

| Característica | Significado |
| --- | --- |
| Exactitud | Correspondencia con los hechos representados. |
| Integridad | Conservación de la información completa y sin alteraciones no autorizadas. |
| Pertinencia | Adecuación al objetivo y las necesidades del usuario. |
| Oportunidad | Disponibilidad en el momento requerido. |
| Accesibilidad | Posibilidad de obtener y utilizar la información por sus destinatarios autorizados. |
| Consistencia | Coherencia entre valores, registros y reglas de tratamiento. |
| Confidencialidad | Acceso limitado a sujetos autorizados. |

<mark>Propiedades: fiabilidad, disponibilidad (componentes y recuperación), capacidad, escalabilidad, mantenibilidad, interoperabilidad y seguridad.</mark>

### 4.4. Tipos de sistemas de información

| Tipo | Función principal |
| --- | --- |
| <mark>TPS (Transaction Processing System)</mark> | <mark>Procesamiento de operaciones y transacciones habituales.</mark> |
| <mark>MIS (Management Information System)</mark> | <mark>Información periódica para gestión y seguimiento.</mark> |
| <mark>DSS (Decision Support System)</mark> | <mark>Apoyo al análisis de alternativas y decisiones.</mark> |
| <mark>EIS/ESS (Executive Information/Support System)</mark> | <mark>Información agregada para la dirección estratégica.</mark> |
| <mark>ERP (Enterprise Resource Planning)</mark> | <mark>Integración de procesos y recursos de una organización.</mark> |
| <mark>CRM (Customer Relationship Management)</mark> | <mark>Gestión de las relaciones con clientes o usuarios.</mark> |
| <mark>BI (Business Intelligence)</mark> | <mark>Integración, análisis y presentación de datos para obtener información.</mark> |

<mark>Las categorías pueden coexistir. OLTP (Online Transaction Processing): procesamiento de transacciones operativas. OLAP (Online Analytical Processing): consultas analíticas y agregaciones, habitualmente multidimensionales.</mark>

## 5. Arquitectura de ordenadores

### 5.1. Arquitectura y organización

<mark><u>Arquitectura de ordenador</u>: organización y características funcionales. ISA (Instruction Set Architecture): interfaz software-procesador (instrucciones, registros, formatos y direccionamiento).</mark>

Microarquitectura: implementación interna de una ISA (cachés, unidades de ejecución y segmentación).

32/64 bits: tamaño habitual de registros generales y operandos, no necesariamente de instrucciones, buses o direcciones.

### 5.2. Arquitectura de von Neumann

<mark>Programa almacenado: instrucciones y datos en una misma memoria.</mark>

**Arquitectura de von Neumann: CPU, memoria y entrada/salida**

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
    subGraphTitleMargin:
      top: 6
      bottom: 24
    nodeSpacing: 14
    rankSpacing: 20
    padding: 8
    diagramPadding: 12
    useMaxWidth: true
    curve: linear
---
flowchart TD
    subgraph CPU["Unidad central de proceso (CPU)"]
        direction TB
        PC["PC<br/>Próxima instrucción"] --> MAR["MAR<br/>Dirección"]
        MDR["MDR<br/>Dato o instrucción"] --> IR["IR<br/>Instrucción actual"]
        IR --> UC["Unidad de control<br/>· Decodificación<br/>· Secuenciación"]
        MDR <--> R["Registros de datos"]
        R <--> ALU["ALU<br/>Aritmética y lógica"]
        UC -.-> ALU
        UC -.-> MAR
        UC -.-> MDR
    end
    MAR --> BA["Bus de direcciones"]
    MDR <--> BD["Bus de datos"]
    UC <-.-> BC["Bus de control"]
    BA --> M[("Memoria principal única<br/>· Instrucciones<br/>· Datos")]
    BD <--> M
    BC <-.-> M
    BA --> E["Controladores de E/S"]
    BD <--> E
    BC <-.-> E
    E <--> S["Dispositivos de E/S"]
    style CPU fill:#FFFFFF,stroke:#000000,stroke-width:1.5px,color:#C00000
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class UC principal;
    class PC,MAR,MDR,IR,R,ALU,BA,BD,BC,M,E categoria;
    class S detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Unidad | Función |
| --- | --- |
| <mark>CPU (Central Processing Unit)</mark> | <mark>Ejecuta instrucciones y coordina el tratamiento.</mark> |
| <mark>Memoria principal</mark> | <mark>Conserva instrucciones y datos de trabajo.</mark> |
| <mark>Entrada/salida (E/S)</mark> | <mark>Intercambia información con el exterior.</mark> |
| <mark>Interconexión</mark> | <mark>Comunica las unidades mediante datos, direcciones y señales de control.</mark> |

Búsqueda: PC → MAR → memoria → MDR → IR. La unidad de control decodifica y coordina; la ALU procesa operandos.

<mark>Cuello de botella de von Neumann: comunicación CPU-memoria limitada</mark>; <mark>se mitiga con cachés y mejores interconexiones</mark>.

### 5.3. Arquitecturas de von Neumann y Harvard

| Característica | Von Neumann | Harvard |
| --- | --- | --- |
| <mark>Memoria de instrucciones y datos</mark> | <mark>Compartida en el modelo clásico.</mark> | <mark>Separada.</mark> |
| <mark>Acceso a instrucciones y datos</mark> | <mark>Camino de acceso común en el modelo básico.</mark> | <mark>Caminos independientes.</mark> |
| <mark>Organización</mark> | <mark>Facilita un espacio común de almacenamiento.</mark> | <mark>Facilita accesos simultáneos independientes.</mark> |

<mark>Harvard modificada: memoria principal común y cachés de instrucciones y datos separadas.</mark>

**Comparación de las arquitecturas von Neumann y Harvard**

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
    subgraph VN["Von Neumann"]
        V["CPU"] <-->|Acceso común| M[("Memoria compartida<br/>Instrucciones y datos")]
    end
    subgraph HA["Harvard"]
        H["CPU"] <-->|Instrucciones| I[("Memoria de instrucciones")]
        H <-->|Datos| D[("Memoria de datos")]
    end
    style VN fill:#FFFFFF,stroke:#000000,color:#174A9C
    style HA fill:#FFFFFF,stroke:#000000,color:#174A9C
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class V,H principal;
    class M,I,D categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 5.4. Unidad central de proceso

| Componente | Función |
| --- | --- |
| <mark>Unidad de control (UC)</mark> | <mark>Decodifica instrucciones y coordina su ejecución mediante señales de control.</mark> |
| <mark>Unidad aritmético-lógica (ALU, Arithmetic Logic Unit)</mark> | <mark>Realiza operaciones aritméticas, lógicas y comparaciones.</mark> |
| <mark>Unidad de coma flotante (FPU, Floating-Point Unit)</mark> | <mark>Ejecuta operaciones en coma flotante.</mark> |
| <mark>Registros</mark> | <mark>Almacenamiento interno de muy pequeña capacidad y acceso rápido.</mark> |
| <mark>Unidades vectoriales</mark> | <mark>Ejecutan operaciones sobre múltiples elementos de datos.</mark> |
| <mark>Cachés</mark> | <mark>Almacenan temporalmente instrucciones y datos próximos a las unidades de ejecución.</mark> |

<mark>La unidad de control coordina las unidades de ejecución (ALU, FPU y SIMD); el banco de registros intercambia operandos y resultados con ellas y con las unidades de carga y almacenamiento.</mark>

### 5.5. Registros del procesador

| Registro conceptual | Función |
| --- | --- |
| <mark>PC (Program Counter)</mark> | <mark>Indica la dirección de la siguiente instrucción según el modelo.</mark> |
| <mark>IR (Instruction Register)</mark> | <mark>Contiene la instrucción que se está interpretando en el modelo clásico.</mark> |
| <mark>MAR (Memory Address Register)</mark> | <mark>Contiene una dirección para una operación de memoria.</mark> |
| <mark>MDR/MBR (Memory Data/Buffer Register)</mark> | <mark>Contiene datos transferidos hacia o desde memoria.</mark> |
| <mark>Acumulador</mark> | <mark>Almacena operandos o resultados en arquitecturas que lo utilizan.</mark> |
| <mark>Registros de propósito general</mark> | <mark>Conservan operandos, resultados y direcciones.</mark> |
| <mark>Registro de estado</mark> | <mark>Contiene indicadores de condiciones o control.</mark> |
| <mark>SP (Stack Pointer)</mark> | <mark>Señala la posición de la pila según la convención de la arquitectura.</mark> |

<mark>MAR, MDR e IR son registros del modelo clásico, no necesariamente accesibles al software.</mark>

<mark>Flags: cero (Z), signo (S/N), acarreo (C), desbordamiento con signo (V/OF), paridad (P). PC en x86: IP, EIP o RIP según modo.</mark>

### 5.6. Ciclo de instrucción

<mark>Ciclo: búsqueda, decodificación, ejecución y, cuando procede, acceso a memoria y escritura del resultado.</mark>

**Ciclo de instrucción simplificado**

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
    A(["Inicio del ciclo"]) --> B["Buscar instrucción<br/>PC → MAR<br/>Memoria → MDR → IR"]
    B --> C["Decodificar<br/>Unidad de control"]
    C --> D["Obtener operandos"]
    D --> E["Ejecutar operación"]
    E --> F["Guardar resultado<br/>y actualizar estado<br/>si corresponde"]
    F --> G["Determinar siguiente PC<br/>Secuencia o salto"]
    G --> B
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Un salto modifica el PC. Pipeline, predicción de saltos y ejecución fuera de orden permiten optimizar la secuencia sin alterar la semántica de la ISA.

Opcode: operación; otros campos: operandos, registros, direcciones o desplazamientos. La UC decodifica y secuencia microoperaciones. El reloj sincroniza circuitos (puede haber varios dominios).

### 5.7. Conjuntos de instrucciones y modos de direccionamiento

| Tipo | Características |
| --- | --- |
| <mark>RISC (Reduced Instruction Set Computer)</mark> | <mark>ISA orientada a instrucciones relativamente simples; suele favorecer el modelo carga/almacenamiento.</mark> |
| <mark>CISC (Complex Instruction Set Computer)</mark> | <mark>ISA con instrucciones de complejidad y formatos variados; puede permitir operaciones directamente sobre memoria.</mark> |

<mark>**RISC: Arm y RISC-V. CISC: x86 y x86-64.** Control cableado: circuitos; microprogramado: microinstrucciones. Son asociaciones históricas, no requisitos ni garantías de rendimiento.</mark>

| Modo | Operando o dirección |
| --- | --- |
| <mark>Implícito</mark> | <mark>El operando se deduce de la operación, sin especificarlo explícitamente.</mark> |
| <mark>Inmediato</mark> | <mark>El valor está incluido en la instrucción.</mark> |
| <mark>Registro</mark> | <mark>El operando se encuentra en un registro.</mark> |
| <mark>Directo</mark> | <mark>La instrucción identifica una dirección de memoria.</mark> |
| <mark>Indirecto</mark> | <mark>La dirección se obtiene a partir de un registro o posición de memoria, según la ISA.</mark> |
| <mark>Base con desplazamiento</mark> | <mark>Dirección calculada a partir de una base y un desplazamiento.</mark> |
| <mark>Relativo</mark> | <mark>Dirección calculada respecto a una referencia, como el PC.</mark> |

### 5.8. Rendimiento y paralelismo

| Magnitud | Significado |
| --- | --- |
| <mark>Hz (hercio)</mark> | <mark>Ciclos por segundo</mark> |
| <mark>kHz, MHz, GHz</mark> | <mark>10³, 10⁶, 10⁹ Hz</mark> |
| <mark>CPI (Cycles Per Instruction)</mark> | <mark>Ciclos medios por instrucción</mark> |
| <mark>IPC (Instructions Per Cycle)</mark> | <mark>Instrucciones medias por ciclo</mark> |
| <mark>Tiempo de CPU (s)</mark> | <mark>Instrucciones × CPI / frecuencia (Hz)</mark> |

| Técnica | Función |
| --- | --- |
| <mark>Segmentación (pipeline)</mark> | <mark>Solapa etapas de distintas instrucciones.</mark> |
| <mark>Superescalar</mark> | <mark>Permite utilizar varias unidades de ejecución en un mismo ciclo.</mark> |
| <mark>Ejecución fuera de orden</mark> | <mark>Reordena operaciones internas cuando las dependencias lo permiten.</mark> |
| <mark>Predicción de saltos</mark> | <mark>Anticipa el camino de ejecución para reducir esperas.</mark> |
| <mark>Multinúcleo</mark> | <mark>Incorpora varios núcleos físicos de procesamiento.</mark> |
| <mark>SMT (Simultaneous Multithreading)</mark> | <mark>Permite que un núcleo gestione simultáneamente más de un hilo de ejecución arquitectónico.</mark> |
| <mark>SIMD (Single Instruction, Multiple Data)</mark> | <mark>Aplica una instrucción a varios elementos de datos.</mark> |

<mark>Procesadores lógicos ≠ necesariamente núcleos físicos. Frecuencia y núcleos no bastan para medir rendimiento.</mark>

MIPS (Million Instructions Per Second) = frecuencia en MHz × IPC. Ejemplo: 2 GHz × 2 instrucciones/ciclo = 4 000 MIPS. FLOPS (Floating-Point Operations Per Second): operaciones de coma flotante/s; MFLOPS, GFLOPS, TFLOPS = 10⁶, 10⁹, 10¹² FLOPS. No bastan para comparar CPU.

**Solapamiento ideal de instrucciones**

| Ciclo | Instrucción 1 | Instrucción 2 | Instrucción 3 |
| --- | --- | --- | --- |
| 1 | Buscar | — | — |
| 2 | Decodificar | Buscar | — |
| 3 | Ejecutar | Decodificar | Buscar |
| 4 | Guardar | Ejecutar | Decodificar |
| 5 | — | Guardar | Ejecutar |
| 6 | — | — | Guardar |

Pipeline ideal: n instrucciones en k etapas requieren k + n − 1 ciclos. Ejemplo: 4 + 3 − 1 = 6 ciclos frente a 12 sin solapamiento. Dependencias y saltos causan esperas; mejora el rendimiento, no necesariamente la latencia individual.

### 5.9. Clasificación de Flynn

| Clase | Flujos de instrucciones | Flujos de datos |
| --- | --- | --- |
| <mark>SISD (Single Instruction, Single Data)</mark> | <mark>Uno</mark> | <mark>Uno</mark> |
| <mark>SIMD (Single Instruction, Multiple Data)</mark> | <mark>Uno</mark> | <mark>Varios</mark> |
| <mark>MISD (Multiple Instruction, Single Data)</mark> | <mark>Varios</mark> | <mark>Uno</mark> |
| <mark>MIMD (Multiple Instruction, Multiple Data)</mark> | <mark>Varios</mark> | <mark>Varios</mark> |

<mark>SISD: secuencial; SIMD: vectorial; MIMD: multinúcleo con flujos independientes; MISD: poco habitual. Un sistema puede combinar categorías.</mark>

## 6. Organización y direccionamiento de la memoria

### 6.1. Jerarquía de memoria

<mark>La <u>jerarquía de memoria</u> ordena niveles por proximidad a la CPU, capacidad, latencia y coste.</mark>

Registros → caché L1 → L2 → L3 (si existe) → RAM → SSD/HDD.

Al descender: más capacidad y latencia, menor coste por bit. Las cachés de instrucciones y datos pueden estar separadas.

<mark>Localidad temporal: reutilizar datos recientes. Localidad espacial: acceder a direcciones próximas.</mark>

### 6.2. Memoria caché

<mark>La <u>caché</u> guarda copias de bloques de datos para que el procesador no tenga que acudir a un nivel más lento en cada acceso.</mark> Una línea es la unidad de la caché que aloja un bloque. Cuando se carga una línea, también quedan disponibles los bytes próximos que pertenecen a ese mismo bloque.

| Concepto | Significado |
| --- | --- |
| <mark>Acierto (hit)</mark> | <mark>El dato solicitado está presente en la caché.</mark> |
| <mark>Fallo (miss)</mark> | <mark>Es necesario obtener el bloque desde otro nivel.</mark> |
| <mark>Correspondencia directa</mark> | <mark>Cada bloque de memoria solo puede ocupar una posición determinada.</mark> |
| <mark>Totalmente asociativa</mark> | <mark>Un bloque puede colocarse en cualquier línea.</mark> |
| <mark>Asociativa por conjuntos</mark> | <mark>Un bloque puede ocupar una de varias líneas dentro de un conjunto determinado.</mark> |

**Cálculos de caché:** <mark>número de líneas = capacidad de datos / tamaño de línea</mark>. <mark>Número de conjuntos = líneas / vías</mark>. <mark>En correspondencia directa, línea = número de bloque módulo número de líneas</mark>; <mark>en una caché por conjuntos, conjunto = bloque módulo número de conjuntos</mark>.

Ejemplo: 32 KiB de caché, líneas de 64 B y 4 vías → 32 768 / 64 = 512 líneas; 512 / 4 = 128 conjuntos. El bloque 39 en una caché directa de 16 líneas ocupa la línea 7 (resto de 39 ÷ 16).

<mark>Write-through: escritura inmediata en el nivel inferior; write-back: diferida.</mark>

Coherencia de caché: mantiene consistentes las copias de datos compartidos entre núcleos.

Línea: datos, etiqueta y bits de estado (válido, modificado). Sustitución: LRU (Least Recently Used), menos recientemente usada; FIFO (First In, First Out), primera en entrar; LFU (Least Frequently Used), menos frecuente.

Habitualmente L1 separa instrucciones y datos por núcleo; L2 privada o compartida; L3 compartida. Depende del diseño.

Lectura: consultar caché; acierto → entregar dato; fallo → obtener bloque del nivel inferior, cargar línea (sustituir si procede) y entregar dato.

![Ejemplo de ubicación del bloque 5 en una caché de cuatro líneas: correspondencia directa, totalmente asociativa y por conjuntos de dos vías.](../../recursos/imagenes/cache-correspondencias.svg)

### 6.3. Direccionamiento y memoria virtual

<mark>n bits de dirección → 2ⁿ posiciones. Si cada posición es un byte: 32 bits = 4 GiB; 64 bits = 16 EiB. La capacidad real depende de la arquitectura.</mark>

<mark>MMU (Memory Management Unit): traduce direcciones virtuales a físicas y aplica protección. TLB (Translation Lookaside Buffer): caché de traducciones de direcciones.</mark>

Memoria virtual: espacios independientes gestionados por SO y MMU. Una página es un bloque de memoria virtual; un marco es un bloque de memoria física del mismo tamaño.

**Ejemplo de capacidad y traducción de memoria**

Una memoria de 1 024 posiciones, cada una de 16 bits, necesita 10 bits para seleccionar una posición y almacena 1 024 × 2 B = 2 KiB.

Ejemplo: dirección virtual de 32 bits y páginas de 16 KiB (2¹⁴ B) → 18 bits de página y 14 de desplazamiento; 2¹⁸ páginas virtuales. RAM de 1 GiB → 2¹⁶ marcos. Fallo de página: excepción gestionada por el SO.

![Acierto y fallo de TLB, consulta de la tabla de páginas y conservación del desplazamiento al traducir la dirección virtual.](../../recursos/imagenes/tlb-aciertos-fallos-traduccion.svg)

Si la traducción no está en la TLB, se consulta la tabla de páginas. Si la traducción está disponible, se puede actualizar la TLB y continuar el acceso tras comprobar los permisos. Una página no presente o un acceso no permitido se trata mediante una excepción. La [gestión de memoria del sistema operativo](tema-04.md#24-gestión-de-memoria) desarrolla el tratamiento de los fallos de página.

<mark>**Capacidad (bytes) = número de palabras × bits por palabra / 8.** Ejemplo: 8 192 palabras de 32 bits = 8 192 × 4 B = 32 KiB.</mark>

## 7. Buses y gestión de entrada/salida

### 7.1. Buses y enlaces

<mark>Bus: comunicación entre componentes; tres grupos clásicos de señales.</mark>

| Bus | Función |
| --- | --- |
| <mark>Datos</mark> | <mark>Transfiere instrucciones y datos.</mark> |
| <mark>Direcciones</mark> | <mark>Identifica posiciones de memoria o recursos de E/S.</mark> |
| <mark>Control</mark> | <mark>Coordina operaciones de lectura, escritura, interrupción y temporización.</mark> |

Capacidad teórica: anchura × frecuencia × transferencias/ciclo. También existen enlaces serie punto a punto, distintos del bus paralelo compartido.

### 7.2. Entrada/salida e interrupciones

| Mecanismo | Funcionamiento |
| --- | --- |
| <mark>E/S programada</mark> | <mark>La CPU realiza las operaciones de E/S mediante instrucciones.</mark> |
| <mark>Sondeo (polling)</mark> | <mark>La CPU consulta periódicamente el estado del dispositivo.</mark> |
| <mark>Interrupciones</mark> | <mark>El dispositivo o controlador solicita atención al procesador al producirse un evento.</mark> |
| <mark>DMA (Direct Memory Access)</mark> | <mark>Un controlador transfiere datos entre dispositivo y memoria sin que la CPU copie individualmente cada unidad.</mark> |

<mark>DMA: CPU configura → controlador transfiere → posible interrupción final.</mark>

## 8. Componentes internos de los equipos microinformáticos

### 8.1. Placa base

<mark>La <u>placa base</u> interconecta y alimenta CPU, memoria, expansión y almacenamiento.</mark>

![Vista superior esquemática de una placa base con CPU, ranuras de RAM, PCIe, M.2, SATA, chipset, puertos de entrada/salida y alimentación.](../../recursos/imagenes/placa-base-componentes.svg)

**Interconexión típica de una placa base moderna**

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
    A["Procesador<br/>Controlador de memoria<br/>y enlaces PCIe"] <-->|Canales| R["RAM"]
    A <-->|PCIe| G["GPU o expansión"]
    A <-->|PCIe| S[("SSD NVMe")]
    A <-->|Enlace de plataforma| C["Chipset<br/>Controlador de E/S"]
    C <-->|SATA| D[("HDD o SSD SATA")]
    C <--> P["Puertos USB y otros<br/>dispositivos integrados"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class R,G,S,C categoria;
    class D,P detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Elemento | Función |
| --- | --- |
| <mark>Zócalo (socket)</mark> | <mark>Conexión física y eléctrica del procesador, cuando es reemplazable.</mark> |
| <mark>Chipset</mark> | <mark>Coordina o proporciona funciones de E/S y conectividad.</mark> |
| <mark>Ranuras DIMM</mark> | <mark>Instalación de módulos de memoria.</mark> |
| <mark>Ranuras PCIe</mark> | <mark>Conexión de tarjetas de expansión.</mark> |
| <mark>Conectores SATA y M.2</mark> | <mark>Conexión de dispositivos compatibles.</mark> |
| <mark>VRM (Voltage Regulator Module)</mark> | <mark>Conversión y regulación de tensión para los componentes.</mark> |
| <mark>Firmware y memoria no volátil</mark> | <mark>Inicialización y configuración de la plataforma.</mark> |
| <mark>Conectores de alimentación</mark> | <mark>Suministro eléctrico desde la fuente.</mark> |

### 8.2. Evolución del chipset

<mark>Northbridge (puente norte): CPU, memoria y gráficos. Southbridge (puente sur): E/S y buses lentos.</mark>

En plataformas modernas, CPU integra controlador de memoria y parte de PCIe; chipset aporta E/S adicional. Intel denomina PCH (Platform Controller Hub) a determinados chipsets.

| Interconexión de plataforma | Función |
| --- | --- |
| FSB (Front-Side Bus) | Bus clásico entre procesador y puente norte. |
| QPI (QuickPath Interconnect) | Interconexión punto a punto de determinadas plataformas Intel. |
| DMI (Direct Media Interface) | Enlace entre CPU y chipset en muchas plataformas Intel modernas; en ciertos diseños históricos conectaba componentes del chipset. |
| HyperTransport | Interconexión punto a punto utilizada en determinadas plataformas AMD y otras arquitecturas. |

**Chipsets de Intel y AMD**

| Fabricante y socket | Familias de chipsets | Ejemplos |
| --- | --- | --- |
| Intel LGA 1200 | Series 400 y 500 | H410, B460, Z490, B560, Z590 |
| Intel LGA 1700 | Series 600 y 700 | H610, B660, Z690, B760, Z790 |
| Intel LGA 1851 | Serie 800 | H810, B860, Z890 |
| AMD AM4 | Series 300, 400 y 500 | A320, B350, X370, B450, X470, A520, B550, X570 |
| AMD AM5 | Series 600 y 800 | A620, B650, X670, B840, B850, X870, X870E |

Gamas habituales: Intel H/B/Z y AMD A/B/X (básica o generalista/intermedia/avanzada). Overclocking, prestaciones y carriles PCIe dependen de CPU y chipset.

### 8.3. Factores de forma y compatibilidad

<mark>Factor de forma: dimensiones y montaje de la placa.</mark>

| Factor de forma | Dimensiones habituales |
| --- | --- |
| <mark>ATX</mark> | <mark>305 × 244 mm.</mark> |
| <mark>Micro-ATX</mark> | <mark>Derivado de ATX; hasta 244 × 244 mm.</mark> |
| <mark>Mini-ITX</mark> | <mark>170 × 170 mm.</mark> |
| <mark>BTX (Balanced Technology Extended)</mark> | <mark>Familia histórica de Intel que reorganizó la placa y sus componentes para favorecer la refrigeración.</mark> |

<mark>Compatibilidad: factor de forma, socket, chipset, firmware, generación de RAM, potencia y refrigeración. Un mismo socket no garantiza compatibilidad.</mark>

**Encapsulados y tipos de zócalos**

| Tipo | Nombre completo | Características |
| --- | --- | --- |
| <mark>LGA</mark> | <mark>Land Grid Array</mark> | <mark>Contactos planos en el procesador; contactos elásticos en el zócalo de los modelos reemplazables.</mark> |
| <mark>PGA</mark> | <mark>Pin Grid Array</mark> | <mark>Pines en el procesador que encajan en el zócalo.</mark> |
| <mark>BGA</mark> | <mark>Ball Grid Array</mark> | <mark>Bolas de soldadura; normalmente soldado a la placa, sin zócalo reemplazable.</mark> |
| <mark>ZIF</mark> | <mark>Zero Insertion Force</mark> | <mark>Zócalo con mecanismo de inserción sin fuerza significativa.</mark> |

ZIF: mecanismo de inserción. LGA/PGA/BGA: disposición de contactos.

**Zócalos representativos de sobremesa**

| Fabricante | Socket | Procesadores representativos |
| --- | --- | --- |
| Intel | LGA 775 | Pentium 4, Core 2 |
| Intel | LGA 1151 | Core de 6.ª a 9.ª generación |
| Intel | LGA 1200 | Core de 10.ª y 11.ª generación |
| Intel | LGA 1700 | Core de 12.ª, 13.ª y 14.ª generación |
| Intel | LGA 1851 | Core Ultra 200S, serie 2 |
| AMD | AM3 / AM3+ (PGA) | Phenom II / FX, según plataforma |
| AMD | AM4 (PGA) | Ryzen de sobremesa 1000 a 5000 |
| AMD | AM5 (LGA) | Ryzen 7000, 8000G y 9000 |
| AMD | sTR5 (LGA) | Ryzen Threadripper 7000 y 9000 |

AM4: DDR4; AM5: DDR5; LGA 1700: DDR4 o DDR5 según placa; LGA 1851: DDR5. Compatibilidad: chipset, CPU admitidas y BIOS/UEFI. Ejemplo: LGA 1151 series 100/200 y 300 no admiten las mismas generaciones Core.

### 8.4. Procesador y sistemas en chip

<mark>CPU moderna: núcleos, cachés, controlador de memoria e interconexión; puede integrar gráficos y aceleradores.</mark>

| Elemento | Función |
| --- | --- |
| <mark>CPU</mark> | <mark>Procesamiento general y ejecución de instrucciones.</mark> |
| <mark>GPU (Graphics Processing Unit)</mark> | <mark>Procesamiento gráfico y cálculo paralelo especializado.</mark> |
| <mark>NPU (Neural Processing Unit)</mark> | <mark>Aceleración de determinadas operaciones de redes neuronales.</mark> |
| <mark>SoC (System on Chip)</mark> | <mark>Integra múltiples funciones de un sistema en un circuito integrado.</mark> |

GPU integrada: puede compartir RAM; discreta: suele tener VRAM (Video RAM), memoria gráfica propia. SoC: integra CPU, GPU, controladores, comunicaciones y aceleradores según diseño.

APU (Accelerated Processing Unit): denominación de AMD para determinados procesadores que integran CPU y GPU.

Overclocking: aumento de frecuencia por encima de la nominal. Intel VT-x y AMD-V: extensiones de virtualización por hardware.

![Vista esquemática del encapsulado de procesador y ejemplo de distribución interna con núcleos CPU, GPU, caché y controladores.](../../recursos/imagenes/procesador-encapsulado-chip.svg)

**Familias comerciales de procesadores x86**

| Intel | AMD | Segmento habitual |
| --- | --- | --- |
| Celeron, Pentium | Athlon | Gama básica histórica |
| Core 2 Duo / Quad | Phenom / Phenom II, FX | Familias históricas |
| Core i3, i5, i7, i9 | Ryzen 3, 5, 7, 9 | Ordenadores personales |
| Core Ultra 5, 7, 9 | Ryzen AI | Familias modernas, con NPU en determinados modelos |
| Xeon | EPYC | Servidores |
| Xeon W | Ryzen Threadripper | Estaciones de trabajo |

**Generaciones y nombres en clave representativos de Intel**

| Nombre | Familia o generación representativa |
| --- | --- |
| Sandy Bridge / Ivy Bridge | Core de 2.ª / 3.ª generación |
| Haswell / Skylake | Core de 4.ª / 6.ª generación |
| Comet Lake / Rocket Lake | Core de 10.ª / 11.ª generación de sobremesa |
| Alder Lake / Raptor Lake | Core de 12.ª / 13.ª generación; Raptor Lake Refresh en 14.ª |
| Meteor Lake | Core Ultra serie 1 |
| Arrow Lake | Core Ultra 200S, entre otras variantes de la serie 2 |
| Lunar Lake | Core Ultra 200V para portátiles |

Alder Lake: arquitectura híbrida P (Performance) y E (Efficient) en muchos Core. Los nombres en clave pueden identificar plataformas, no una sola microarquitectura.

**Microarquitecturas representativas de AMD**

| Arquitectura | Familia representativa |
| --- | --- |
| Bulldozer / Piledriver | AMD FX |
| Zen / Zen+ | Ryzen 1000 / 2000 |
| Zen 2 | Ryzen 3000 |
| Zen 3 | Ryzen 5000 |
| Zen 4 | Ryzen 7000 y 8000G |
| Zen 5 | Ryzen 9000 |

Correspondencias Ryzen de sobremesa; no generalizables a portátiles ni APU.

**Distinción:** Core y Ryzen son marcas de procesadores; Zen es una microarquitectura; AM5 y LGA 1851 son zócalos; B650 y Z890 son chipsets.

### 8.5. Memorias RAM

<mark><u>RAM</u> (Random Access Memory): acceso por dirección; memoria principal habitualmente volátil.</mark>

| Tipo | Características | Uso habitual |
| --- | --- | --- |
| <mark>SRAM (Static RAM)</mark> | <mark>Conserva el estado con alimentación, sin refresco periódico de las celdas.</mark> | <mark>Caché.</mark> |
| <mark>DRAM (Dynamic RAM)</mark> | <mark>Almacena carga eléctrica y requiere refresco periódico.</mark> | <mark>Memoria principal.</mark> |
| <mark>SDRAM (Synchronous DRAM)</mark> | <mark>DRAM sincronizada con el reloj. SDR SDRAM realiza una transferencia por ciclo de datos.</mark> | <mark>Memoria síncrona.</mark> |
| <mark>DDR SDRAM (Double Data Rate SDRAM)</mark> | <mark>Realiza dos transferencias por ciclo, en ambos flancos de la señal de reloj de datos.</mark> | <mark>Memoria principal.</mark> |

**Evolución de DDR SDRAM**

| Generación | Tasa (MT/s) | Tensión nominal | DIMM / SO-DIMM (pines) | Capacidad habitual por módulo de PC |
| --- | --- | --- | --- | --- |
| <mark>DDR (DDR1)</mark> | <mark>200–400</mark> | <mark>2,5 V</mark> | 184 / 200 | 128 MB–1 GB |
| <mark>DDR2</mark> | <mark>400–1066</mark> | <mark>1,8 V</mark> | 240 / 200 | 512 MB–2 GB |
| <mark>DDR3</mark> | <mark>800–2133</mark> | <mark>1,5 V</mark> | 240 / 204 | 1–8 GB |
| <mark>DDR4</mark> | <mark>1600–3200</mark> | <mark>1,2 V</mark> | 288 / 260 | 4–32 GB |
| <mark>DDR5</mark> | <mark>3200–8800</mark> | <mark>1,1 V</mark> | 288 / 262 | 8–64 GB |

Tasas de referencia (DDR5 hasta 8800 MT/s en JESD79-5C). DDR5 habitual: 4800–6400 MT/s; 16, 24, 32, 48 o 64 GB. Capacidades orientativas de PC, no máximos; servidores pueden superarlas.

- DDR3L: variante de bajo voltaje (1,35 V).
- DDR2 y DDR3 tienen 240 pines DIMM; DDR4 y DDR5 tienen 288. No son intercambiables entre generaciones.
- DDR5 incorpora un circuito integrado de gestión de alimentación en el módulo (PMIC, Power Management Integrated Circuit), ECC interno de los chips y dos subcanales de 32 bits por DIMM convencional.
- Nomenclatura: DDR4-3200 indica 3200 MT/s; PC4-25600 indica un ancho de banda teórico de 25 600 MB/s para 64 bits de datos.

### 8.6. Módulos, canales y latencias de memoria

| Concepto | Características |
| --- | --- |
| <mark>DIMM (Dual In-line Memory Module)</mark> | <mark>Módulo habitual de equipos de sobremesa y servidores.</mark> |
| <mark>SO-DIMM (Small Outline DIMM)</mark> | <mark>Módulo compacto utilizado en numerosos portátiles y equipos pequeños.</mark> |
| <mark>LPDDR (Low Power DDR)</mark> | <mark>Familia de memoria de bajo consumo frecuente en dispositivos móviles y portátiles; puede estar soldada.</mark> |
| <mark>GDDR (Graphics Double Data Rate)</mark> | <mark>Familia de memoria orientada a alto ancho de banda para procesamiento gráfico.</mark> |
| <mark>UDIMM (Unbuffered DIMM)</mark> | <mark>Módulo sin registro intermedio de comandos y direcciones.</mark> |
| <mark>RDIMM (Registered DIMM)</mark> | <mark>Módulo registrado, habitual en servidores compatibles.</mark> |
| <mark>ECC (Error-Correcting Code)</mark> | <mark>Detección y corrección de errores de memoria con soporte del sistema.</mark> |

<mark>El controlador gestiona los canales CPU-RAM. Varios canales aumentan el ancho de banda, no necesariamente la capacidad.</mark>

<mark>**Ancho de banda (GB/s) = MT/s × bits del canal × número de canales / 8 000**, suponiendo canales iguales e independientes</mark>. <mark>MT/s mide millones de transferencias por segundo, no ciclos</mark>. Ejemplo: 3 200 MT/s × 64 bits / 8 000 = 25,6 GB/s por canal; dos canales suman 51,2 GB/s.

ECC interno de DDR5 ≠ ECC de extremo a extremo.

#### 8.6.1. Latencias de acceso

La latencia es el tiempo transcurrido entre una solicitud y la respuesta de la memoria. <mark>CL (CAS Latency) indica los ciclos entre una orden de lectura de columna y la entrega inicial de datos</mark>. <mark>tRCD mide el retardo entre la activación de fila y el acceso a columna</mark>; <mark>tRP, el tiempo de preparación antes de activar otra fila</mark>; <mark>tRAS, el tiempo mínimo que una fila permanece activa</mark>.

A igual tasa de transferencia, un CL menor implica una latencia CAS menor. En DDR, la latencia CAS ideal en nanosegundos es CL × 2 000 / MT/s. Por ejemplo, DDR-3200 CL16 tiene una latencia CAS ideal de 10 ns; la latencia total depende también del controlador y de la operación realizada.

![Siluetas de módulos DIMM y SO-DIMM con chips, contactos y muesca; no es un esquema de pines.](../../recursos/imagenes/modulos-ram-dimm-sodimm.svg)

### 8.7. Memorias no volátiles

| Tipo | Características |
| --- | --- |
| <mark>ROM (Read-Only Memory)</mark> | <mark>Memoria de solo lectura; la ROM de máscara se programa en fábrica.</mark> |
| <mark>PROM (Programmable ROM)</mark> | <mark>Programable una vez.</mark> |
| <mark>EPROM (Erasable PROM)</mark> | <mark>Borrado mediante radiación ultravioleta y reprogramación.</mark> |
| <mark>EEPROM (Electrically Erasable PROM)</mark> | <mark>Borrado y reprogramación eléctricos.</mark> |
| <mark>Flash</mark> | <mark>Memoria no volátil que realiza el borrado por bloques; utilizada en firmware y almacenamiento.</mark> |

<mark>Flash NOR: acceso aleatorio y firmware. Flash NAND: almacenamiento de alta densidad, como SSD.</mark>

NVRAM (Non-Volatile Random Access Memory): acceso aleatorio no volátil, no necesariamente con batería.

### 8.8. Almacenamiento secundario interno

<mark>Almacenamiento secundario no volátil: HDD (Hard Disk Drive), disco magnético con partes móviles; SSD (Solid-State Drive), unidad de estado sólido, habitualmente Flash NAND.</mark>

### 8.9. Interfaces y expansión interna

| Interfaz | Función |
| --- | --- |
| <mark>PCI (Peripheral Component Interconnect)</mark> | <mark>Bus paralelo de expansión histórico.</mark> |
| <mark>AGP (Accelerated Graphics Port)</mark> | <mark>Interfaz histórica para tarjetas gráficas.</mark> |
| <mark>PCIe (PCI Express)</mark> | <mark>Interconexión serie punto a punto para tarjetas y dispositivos modernos.</mark> |
| <mark>SATA (Serial ATA)</mark> | <mark>Interfaz serie utilizada principalmente por dispositivos de almacenamiento.</mark> |
| <mark>M.2</mark> | <mark>Formato físico y conector que puede transportar distintas interfaces según el dispositivo y la ranura.</mark> |

<mark>PCIe: carriles (lanes) x1, x4, x8, x16; cada uno admite ambos sentidos con pares de señales separados. Una ranura x16 puede tener menos carriles eléctricos.</mark>

GT/s: transferencias por segundo (miles de millones). Rendimiento útil: generación, carriles, codificación y sobrecarga.

| Generación PCIe | Tasa nominal por carril |
| --- | --- |
| 1.0 | 2,5 GT/s. |
| 2.0 | 5 GT/s. |
| 3.0 | 8 GT/s. |
| 4.0 | 16 GT/s. |
| 5.0 | 32 GT/s. |
| 6.0 | 64 GT/s. |
| 7.0 | 128 GT/s. |

PCIe 1.x–2.x: codificación 8b/10b (8 bits en 10); 3.0–5.0: 128b/130b (128 bits en 130); 6.0–7.0: PAM4 (Pulse Amplitude Modulation de cuatro niveles, 2 bits por símbolo) y corrección de errores. Ejemplo PCIe 3.0 x4: 8 × 4 × 128/130 / 8 ≈ 3,94 GB/s por sentido (sin otras sobrecargas). PCIe 7.0 x16: 256 GB/s nominales por sentido, 512 GB/s bidireccionales.

### 8.10. Conexión del almacenamiento interno

<mark>NVMe (Non-Volatile Memory Express): protocolo para memoria no volátil, normalmente sobre PCIe en PC. M.2 es formato físico, no protocolo; puede admitir SATA o PCIe.</mark>

### 8.11. Fuente de alimentación

<mark>PSU (Power Supply Unit): convierte corriente alterna (CA) en corriente continua (CC) para los componentes.</mark>

| Conector habitual | Destino |
| --- | --- |
| ATX de 24 contactos | Alimentación principal de la placa base. |
| ATX12V/EPS12V de 4 u 8 contactos, según diseño | Alimentación del regulador del procesador. |
| PCIe auxiliar | Alimentación adicional de tarjetas gráficas compatibles. |
| SATA de alimentación | Alimentación de dispositivos SATA. |

Potencia: W (vatio). Eficiencia = potencia suministrada / potencia absorbida. 80 PLUS certifica eficiencia, no calidad global.

### 8.12. Refrigeración y protección térmica

| Elemento | Función |
| --- | --- |
| Disipador | Transfiere calor desde el componente a una superficie de intercambio. |
| Pasta o material térmico | Reduce la resistencia térmica de contacto. |
| Ventilador | Favorece la circulación de aire. |
| Tubos de calor | Transportan calor mediante cambios de fase de un fluido interno. |
| Refrigeración líquida | Transfiere calor mediante un circuito de líquido, bloque y radiador. |

<mark>Thermal throttling: reducción automática de frecuencia o potencia para limitar la temperatura.</mark>

TDP (Thermal Design Power): referencia térmica del fabricante, no necesariamente consumo máximo.

## 9. BIOS, UEFI y secuencia de arranque

<mark>Firmware: inicialización y arranque. BIOS (Basic Input/Output System): modelo tradicional; UEFI (Unified Extensible Firmware Interface): interfaces modernas de arranque.</mark>

**Secuencia simplificada de arranque del equipo**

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
    A(["Encendido o reinicio"]) --> B["Firmware BIOS o UEFI"]
    B --> C["Inicializar hardware<br/>y realizar POST"]
    C --> D{"¿Inicialización correcta?"}
    D -->|No| F(["Diagnóstico o recuperación"])
    D -->|Sí| E["Seleccionar opción de arranque"]
    E --> I{"¿Cargador disponible<br/>y autorizado si procede?"}
    I -->|No| F
    I -->|Sí| G["Ejecutar cargador del sistema"]
    G --> H(["Inicio del sistema operativo"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,I,G categoria;
    class F,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

POST (Power-On Self-Test): comprobaciones iniciales. El firmware selecciona y ejecuta el programa de arranque.

| Concepto | Función |
| --- | --- |
| <mark>BIOS tradicional</mark> | <mark>Inicialización y servicios de arranque propios del modelo histórico de PC.</mark> |
| <mark>UEFI</mark> | <mark>Entorno de firmware con interfaces y servicios estandarizados de arranque.</mark> |
| <mark>ESP (EFI System Partition)</mark> | <mark>Partición de sistema que almacena programas de arranque UEFI en configuraciones habituales.</mark> |
| <mark>Secure Boot</mark> | <mark>Verifica la autorización de ejecutables del proceso de arranque conforme a claves y políticas del firmware.</mark> |
| <mark>TPM (Trusted Platform Module)</mark> | <mark>Componente o función de seguridad para proteger claves y realizar operaciones y mediciones criptográficas.</mark> |
| <mark>RTC (Real-Time Clock)</mark> | <mark>Reloj de tiempo real del equipo.</mark> |

UEFI suele asociarse a GPT (GUID Partition Table); BIOS a MBR (Master Boot Record). Firmware ≠ esquema de particiones. UEFI no requiere interfaz gráfica.

CMOS (Complementary Metal-Oxide-Semiconductor): tecnología de circuitos de bajo consumo, utilizada históricamente en la RAM de configuración del BIOS. Pila: mantiene RTC y, en BIOS clásico, dicha RAM. Firmware moderno: configuración no volátil; la pila no alimenta el firmware.

<mark>Secure Boot: autoriza código de arranque; arranque medido: registra mediciones, habitualmente en TPM.</mark>

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [IETF — RFC 4648: codificaciones Base16, Base32 y Base64](https://datatracker.ietf.org/doc/rfc4648/).
- [NIST — Glosario de sistemas de información](https://csrc.nist.gov/glossary/term/information_system).
- [UNESCO — Tesauro: microordenador, ordenador personal y PC](https://vocabularies.unesco.org/unesco/es/page/concept6123).
- [NIST — Prefijos para múltiplos binarios](https://physics.nist.gov/cuu/Units/binary.html).
- [Kingston — Glosario de memorias DDR y características por generación](https://www.kingston.com/en/memory/kingston-glossary).
- [Centon — Comparación de generaciones DDR, velocidades, capacidades y pines](https://www.centon.com/pages/ddr-memory).
- [JEDEC JESD79-5C:2024 — DDR5 SDRAM, referencia del estándar](https://shop.standards.ie/en-ie/standards/jedec-jesd79-5c-2024-1356679_saig_jedec_jedec_3389315/).
- [IEC 80000-13:2025 — Magnitudes y unidades de tecnología de la información](https://standards.iteh.ai/catalog/standards/iec/63c75a31-3a19-4be0-a91d-e2f1899748c1/iec-80000-13-2025).
- [IETF — RFC 20, ASCII format for network interchange](https://datatracker.ietf.org/doc/html/rfc20).
- [Unicode Consortium — Introducción técnica al estándar Unicode](https://unicode.org/standard/principles.html).
- [Unicode Consortium — UTF-8, UTF-16, UTF-32 y BOM](https://www.unicode.org/faq/utf_bom.html).
- [Oracle — Numerical Computation Guide: formatos IEEE 754](https://docs.oracle.com/cd/E77782_01/html/E77791/z4000ac019878.html).
- [Computer History Museum — Concepto de programa almacenado](https://www.computerhistory.org/timeline/1945/).
- [Intel — Manuales de arquitectura Intel 64 e IA-32](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html).
- [Intel — Guía de encapsulados de procesadores de sobremesa](https://www.intel.com/content/www/us/en/support/articles/000005670/processors.html).
- [Intel — Compatibilidad de procesadores Core de 12.ª, 13.ª y 14.ª generación](https://www.intel.com/content/www/us/en/support/articles/000092149/processors/intel-core-processors.html).
- [Intel — Compatibilidad de Core Ultra de sobremesa serie 2](https://www.intel.com/content/www/us/en/support/articles/000099798/processors.html).
- [Intel — Generaciones y nombres en clave de procesadores Core de sobremesa](https://www.intel.com/content/www/us/en/support/articles/000099655/processors.html).
- [AMD — Chipsets AM4](https://www.amd.com/es/products/processors/chipsets/am4.html).
- [AMD — Chipsets AM5](https://www.amd.com/es/products/processors/chipsets/am5.html).
- [AMD — Arquitectura Zen](https://www.amd.com/es/technologies/zen-core.html).
- [AMD — Ryzen Threadripper serie 9000](https://www.amd.com/es/partner/browse-by-resource/partner-insights-articles/ryzen-threadripper-9000-series-processors.html).
- [Arm — Arquitecturas de CPU](https://www.arm.com/architecture/cpu).
- [RISC-V International — Especificaciones de arquitectura](https://docs.riscv.org/reference/home/).
- [PCI-SIG — Especificación base de PCI Express](https://pcisig.com/specification-overview/pci-express-base).
- [PCI-SIG — Preguntas frecuentes sobre PCI Express 6.0 y PAM4](https://pcisig.com/faq?field_category_value%5B%5D=pci_express_6.0&keys=PAM4).
- [IBM — Diferencias entre OLAP y OLTP](https://www.ibm.com/es-es/think/topics/olap-vs-oltp).
- [Kingston — Parámetros de latencia de memoria](https://www.kingston.com/unitedkingdom/es/support/technical/products/gaming-memory).
- [PCI-SIG — Arquitectura PCI Express](https://pcisig.com/what-pci-express-pcie-architecture).
- [NVM Express — Especificaciones NVMe](https://nvmexpress.org/specifications/).
- [UEFI Forum — Especificaciones de firmware](https://uefi.org/specifications).
- [UEFI Forum — Preguntas frecuentes sobre UEFI y Secure Boot](https://uefi.org/faq).
- [ISO — ISO 8601-1:2019, representación de fechas y horas](https://www.iso.org/standard/70907.html).
- [PCI-SIG — Especificación PCI Express 6.0](https://pcisig.com/pci-express-6.0-specification).
- [PCI-SIG — Características de PCI Express 7.0](https://pcisig.com/what-data-rate-pcie-70-specification).
- [Intel: presentación de BTX](https://www.intel.com/pressroom/archive/releases/2004/20041115comp_a.htm).
