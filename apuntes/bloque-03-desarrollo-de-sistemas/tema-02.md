# Tema 2. Lenguajes de programación. Representación de tipos de datos. Operadores. Instrucciones condicionales. Bucles y recursividad. Procedimientos, funciones y parámetros. Vectores y registros. Estructura de un programa.

**Bloque III. Desarrollo de sistemas**

## 1. Fundamentos de la programación

### 1.1. Algoritmo, programa y lenguaje

<mark>Un <u>algoritmo</u> es una secuencia finita de instrucciones precisas que permite resolver un problema para unas entradas admisibles.</mark> Un programa es la expresión de uno o varios algoritmos en un lenguaje de programación, junto con los datos y los mecanismos necesarios para ejecutarlos. El lenguaje establece las reglas de escritura (sintaxis) y el significado de las construcciones (semántica).

La <u>forma de Backus-Naur</u> (BNF, Backus-Naur Form) expresa la sintaxis mediante reglas de una gramática. EBNF (Extended Backus-Naur Form) amplía esa notación con recursos para expresar, entre otros, elementos opcionales y repetidos.

Por ejemplo, para calcular el importe final de una compra se necesita conocer el precio y la cantidad, calcular el subtotal, aplicar el descuento si procede y mostrar el resultado. Esas operaciones pueden describirse sin elegir un lenguaje concreto.

| Concepto | Función |
| --- | --- |
| <mark>Entrada</mark> | <mark>Datos necesarios para resolver el problema.</mark> |
| <mark>Proceso</mark> | <mark>Operaciones y decisiones que transforman los datos.</mark> |
| <mark>Salida</mark> | <mark>Resultados obtenidos.</mark> |
| <mark>Precondición</mark> | <mark>Condición que debe cumplirse antes de ejecutar el algoritmo.</mark> |
| <mark>Postcondición</mark> | <mark>Condición que debe cumplir el resultado al finalizar correctamente.</mark> |

La corrección exige que el algoritmo produzca el resultado previsto para todas las entradas que satisfacen sus precondiciones y que termine cuando corresponde. Una aplicación interactiva o un servicio puede permanecer activo indefinidamente mientras ejecuta operaciones individuales que sí terminan.

### 1.2. Clasificación de los lenguajes

<mark>Los lenguajes se distinguen por el nivel de abstracción, el paradigma y el mecanismo de ejecución.</mark>

| Clasificación | Características |
| --- | --- |
| <mark>Lenguaje máquina</mark> | <mark>Instrucciones binarias de una arquitectura de procesador.</mark> |
| <mark>Ensamblador</mark> | <mark>Representación simbólica de instrucciones máquina; requiere ensamblado.</mark> |
| <mark>Alto nivel</mark> | <mark>Abstrae detalles de la máquina y facilita expresar operaciones y estructuras de datos.</mark> |

Los lenguajes también pueden clasificarse por su paradigma de programación. Un paradigma es una forma de organizar y expresar la solución de un problema.

| Paradigma | Idea principal |
| --- | --- |
| <mark>Imperativo</mark> | <mark>Describe instrucciones que modifican el estado del programa.</mark> |
| <mark>Procedimental o estructurado</mark> | <mark>Organiza las instrucciones en bloques, procedimientos y estructuras de control.</mark> |
| <mark>Orientado a objetos</mark> | <mark>Organiza comportamiento y estado mediante objetos y clases.</mark> |
| <mark>Funcional</mark> | <mark>Expresa cálculos mediante funciones y composición; favorece funciones puras e inmutabilidad.</mark> |
| <mark>Orientado a aspectos (AOP, Aspect-Oriented Programming)</mark> | <mark>Modulariza responsabilidades transversales, como la auditoría o las transacciones, sin repetirlas en cada operación.</mark> |
| <mark>Lógico</mark> | <mark>Expresa hechos y reglas para deducir respuestas.</mark> |
| <mark>Declarativo</mark> | <mark>Especifica qué resultado se desea, sin prescribir necesariamente el procedimiento de ejecución.</mark> |

Por ejemplo, Spring AOP permite aplicar una misma política de auditoría a operaciones de varias clases sin que cada método implemente el registro por separado.

Las clasificaciones se solapan. Un mismo lenguaje puede admitir varios paradigmas. Java y C# admiten, entre otros, programación imperativa y orientada a objetos; SQL es principalmente declarativo.

| Lenguaje | Característica principal |
| --- | --- |
| <mark>Fortran</mark> | <mark>Cálculo científico y numérico.</mark> |
| <mark>COBOL</mark> | <mark>Procesamiento de datos empresariales.</mark> |
| <mark>C</mark> | <mark>Programación procedimental y acceso a bajo nivel.</mark> |
| <mark>C++</mark> | <mark>Multiparadigma; POO y programación genérica mediante `template`.</mark> |
| <mark>Simula</mark> | <mark>Pionero de las clases y objetos en simulación.</mark> |
| <mark>Smalltalk, Eiffel, Ada 95</mark> | <mark>Orientación a objetos.</mark> |
| <mark>Java, C#</mark> | <mark>Multiparadigma; tipado estático y ejecución en entornos gestionados.</mark> |
| <mark>Python</mark> | <mark>Multiparadigma, tipado dinámico y bloques mediante sangría.</mark> |
| <mark>Haskell</mark> | <mark>Funcional puro; evaluación perezosa.</mark> |
| <mark>Prolog</mark> | <mark>Lógico: hechos, reglas y consultas.</mark> |
| <mark>Vala</mark> | <mark>Sistema de objetos basado en GObject.</mark> |
| <mark>Scratch</mark> | <mark>Programación visual mediante bloques.</mark> |
| <mark>Visual Basic 6.0</mark> | <mark>Clases y encapsulación, sin herencia de implementación como VB.NET.</mark> |

### 1.3. Traducción y ejecución

| Mecanismo | Función |
| --- | --- |
| <mark>Compilador</mark> | <mark>Traduce código fuente a otra representación, como código máquina o código intermedio.</mark> |
| <mark>Intérprete</mark> | <mark>Ejecuta instrucciones del programa mediante un entorno que las analiza o evalúa.</mark> |
| <mark>Ensamblador</mark> | <mark>Traduce instrucciones simbólicas de bajo nivel.</mark> |
| <mark>Enlazador</mark> | <mark>Combina módulos y resuelve referencias, cuando el modelo de ejecución lo requiere.</mark> |
| <mark>Cargador</mark> | <mark>Prepara un programa para su ejecución en memoria.</mark> |
| <mark>Compilación justo a tiempo (JIT)</mark> | <mark>Traduce código durante la ejecución para aprovechar información disponible en ese momento.</mark> |

<mark>No existe una división absoluta entre lenguajes compilados e interpretados: estas características dependen de la implementación. Una máquina virtual puede ejecutar código intermedio mediante interpretación y compilación JIT.</mark>

### 1.4. Representación de algoritmos

El <mark><u>pseudocódigo</u> describe algoritmos</mark> con construcciones estructuradas <mark>independientes de un lenguaje ejecutable</mark>. Un <mark>diagrama de flujo expresa gráficamente el orden de ejecución y las decisiones</mark>. A diferencia de un diagrama de flujo de datos (DFD), el <mark>diagrama de flujo de un algoritmo indica qué instrucción se realiza a continuación</mark>.

| Símbolo del diagrama | Significado |
| --- | --- |
| <mark>Óvalo o terminal redondeado</mark> | <mark>Inicio o fin.</mark> |
| <mark>Rectángulo</mark> | <mark>Proceso, asignación o cálculo.</mark> |
| <mark>Rombo</mark> | <mark>Decisión con salidas rotuladas.</mark> |
| <mark>Paralelogramo</mark> | <mark>Entrada o salida.</mark> |
| <mark>Rectángulo de doble borde lateral</mark> | <mark>Subproceso o llamada a una operación definida.</mark> |
| <mark>Flecha</mark> | <mark>Dirección del flujo de ejecución.</mark> |

**Algoritmo de cálculo de un importe**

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
    A(["Inicio"]) --> B[/"Leer precio y cantidad"/]
    B --> C["importe ← precio × cantidad"]
    C --> D[/"Mostrar importe"/]
    D --> E(["Fin"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,E principal;
    class B,D categoria;
    class C detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El mismo algoritmo se expresa en pseudocódigo mediante las instrucciones:

```text
ALGORITMO calcular_importe
    LEER precio, cantidad
    importe ← precio * cantidad
    ESCRIBIR importe
FIN ALGORITMO
```

Notación de pseudocódigo:

| Elemento | Convención |
| --- | --- |
| <mark>Asignación</mark> | <mark>`x ← expresión`.</mark> |
| <mark>Igualdad y desigualdad</mark> | <mark>`=`, `≠`.</mark> |
| <mark>Comparaciones</mark> | <mark>`<`, `≤`, `>`, `≥`.</mark> |
| <mark>Operadores lógicos</mark> | <mark>`NO`, `Y`, `O`.</mark> |
| <mark>División real, entera y resto</mark> | <mark>`/`, `DIV`, `MOD`.</mark> |
| <mark>Límites de PARA</mark> | <mark>Ambos extremos incluidos; paso predeterminado +1.</mark> |
| <mark>Vectores</mark> | <mark>Índices desde 0 hasta longitud menos 1.</mark> |
| <mark>Bloques</mark> | <mark>Cuatro espacios de sangría y marcador explícito de fin.</mark> |
| <mark>Resultado de función</mark> | <mark>`DEVOLVER` finaliza la función y entrega un valor.</mark> |

Las variables se inicializan antes de leerlas. DIV y MOD se aplican a enteros no negativos salvo indicación contraria. longitud y capacidad distinguen elementos utilizados y posiciones reservadas. NULO indica ausencia de referencia; REF vincula el parámetro con la variable del llamador (apartado 6.3); ERROR interrumpe el subprograma sin retorno ordinario.

### 1.5. Complejidad temporal y espacial

La <u>complejidad temporal</u> describe cómo crece el trabajo cuando aumenta el número de entradas, representado por n. <mark>La <u>complejidad espacial</u> describe cómo crece la memoria; la auxiliar cuenta solo la memoria adicional, incluida la pila de llamadas de una función recursiva. No expresan segundos ni bytes concretos.</mark>

| Crecimiento | Ejemplo |
| --- | --- |
| <mark>Constante, O(1)</mark> | <mark>Leer un elemento del vector por su índice.</mark> |
| <mark>Logarítmico, O(log n)</mark> | <mark>Buscar en un vector ordenado descartando la mitad en cada paso.</mark> |
| <mark>Lineal, O(n)</mark> | <mark>Recorrer un vector de principio a fin.</mark> |
| <mark>O(n log n)</mark> | <mark>Dividir los datos en mitades y recorrerlos en cada nivel al mezclarlos.</mark> |
| <mark>Cuadrático, O(n²)</mark> | <mark>Comparar todos los elementos de un vector con todos los de otro del mismo tamaño.</mark> |

Si recorres n elementos dos veces seguidas, haces <mark>dos recorridos de n pasos</mark>: el <mark>crecimiento sigue siendo lineal</mark>. Si <mark>dentro de cada uno de los n pasos haces otro recorrido de n pasos</mark>, el <mark>crecimiento es cuadrático</mark>. Se supone que cada paso básico cuesta lo mismo.

**O** indica hasta qué orden puede crecer el coste, **Ω** indica el límite inferior y **Θ** indica que ambos coinciden. <mark>Por ejemplo, dos recorridos consecutivos de n pasos tienen coste Θ(n); dos recorridos de n pasos anidados, Θ(n²).</mark> El peor caso es la entrada que exige más trabajo para un mismo tamaño; no es sinónimo de O. El coste amortizado se obtiene repartiendo el trabajo total entre una secuencia de operaciones; por ejemplo, muchas inserciones en un vector dinámico son rápidas aunque alguna obligue a copiar todos sus datos.

## 2. Representación de los datos

### 2.1. Variables, constantes y expresiones

Una <mark><u>variable</u></mark> es una <mark>ubicación lógica identificada por un nombre</mark> que mantiene un valor durante la ejecución. Su <mark>tipo determina el conjunto de valores y las operaciones admitidas</mark>. Una <mark>constante es un valor o identificador cuyo valor no cambia</mark> según las reglas de su declaración.

| Concepto | Ejemplo | Significado |
| --- | --- | --- |
| <mark>Identificador</mark> | <mark>`total`</mark> | <mark>Nombre de un elemento del programa.</mark> |
| <mark>Literal</mark> | <mark>`25`, `"Madrid"`</mark> | <mark>Valor escrito directamente.</mark> |
| <mark>Declaración</mark> | <mark>`ENTERO cantidad`</mark> | <mark>Establece un identificador y su tipo.</mark> |
| <mark>Inicialización</mark> | <mark>`cantidad ← 0`</mark> | <mark>Proporciona su primer valor.</mark> |
| <mark>Asignación</mark> | <mark>`cantidad ← cantidad + 1`</mark> | <mark>Evalúa la expresión y sustituye el valor anterior.</mark> |
| <mark>Constante</mark> | <mark>`CONSTANTE MAXIMO ← 100`</mark> | <mark>Valor que no se reasigna.</mark> |

La expresión cantidad + 1 utiliza el valor actual de cantidad y produce otro valor; la asignación almacena ese resultado. No se trata de una ecuación matemática: si cantidad era 4, después de la instrucción vale 5.

### 2.2. Tipos de datos básicos y estructurados

| Tipo | Valores y operaciones | Ejemplo |
| --- | --- | --- |
| <mark>Entero</mark> | <mark>Números sin parte fraccionaria.</mark> | <mark>12, −3.</mark> |
| <mark>Real o coma flotante</mark> | <mark>Aproximaciones de números reales.</mark> | <mark>3,5.</mark> |
| <mark>Decimal de precisión fija</mark> | <mark>Representación decimal con precisión y escala definidas.</mark> | <mark>Importes monetarios.</mark> |
| <mark>Booleano o lógico</mark> | <mark>Verdadero y falso.</mark> | <mark>Resultado de una comparación.</mark> |
| <mark>Carácter</mark> | <mark>Unidad textual según el lenguaje y la codificación.</mark> | <mark>A.</mark> |
| <mark>Cadena</mark> | <mark>Secuencia de elementos textuales.</mark> | <mark>Madrid.</mark> |
| <mark>Enumerado</mark> | <mark>Conjunto finito de valores identificados por nombres.</mark> | <mark>Pendiente, resuelto, archivado.</mark> |
| <mark>Vector</mark> | <mark>Colección indexada de elementos del mismo tipo.</mark> | <mark>Diez calificaciones.</mark> |
| <mark>Registro</mark> | <mark>Agrupación de campos con nombre, posiblemente de tipos diferentes.</mark> | <mark>Expediente con código, fecha y estado.</mark> |

<mark>Los tamaños de tipos como entero o carácter dependen del lenguaje y la arquitectura. Un booleano representa dos valores lógicos, pero su ocupación física no tiene por qué ser un único bit.</mark>

| Lenguaje | Tipos y declaraciones |
| --- | --- |
| <mark>Java SE 17</mark> | <mark>byte (8), short (16), int (32), long (64 bits), todos con signo; char (16 bits sin signo, unidad UTF-16); boolean; float (32), double (64).</mark> |
| <mark>Java</mark> | <mark>Integer es la clase envoltorio de int; String es un tipo de referencia; final impide reasignar una variable inicializada, no hace inmutable el objeto referenciado.</mark> |
| <mark>C11</mark> | <mark>`_Bool` es el tipo lógico; `enum` declara enumeraciones; `typedef` crea un alias de tipo. `<stdint.h>` proporciona tipos de ancho exacto cuando están disponibles, como `int32_t` con signo y `uint32_t` sin signo.</mark> |
| <mark>C#</mark> | <mark>long = System.Int64; decimal = System.Decimal (aritmética decimal de precisión finita).</mark> |
| <mark>Python</mark> | <mark>int de precisión arbitraria limitada por memoria; float, bool, str, bytes (inmutable), bytearray (mutable), tuple (inmutable), list, dict, set, frozenset (conjunto inmutable).</mark> |

En Python, `{fila["id"] for fila in filas}` recoge valores distintos. Con corchetes, la misma comprensión produce una lista. La forma `(fila["id"] for fila in filas)` devuelve un generador.

### 2.3. Representación binaria de enteros

<mark>El ancho y la interpretación determinan el rango de un entero. En ocho bits, `11111111` vale 255 sin signo y −1 en complemento a dos.</mark>

El <u>desbordamiento</u> se produce cuando el resultado matemático queda fuera del rango del tipo: 127 + 1 no cabe en un entero de ocho bits con signo. El efecto depende del lenguaje y la operación: puede haber un resultado modular, una excepción o comportamiento indefinido. No se puede deducir únicamente del ancho.

### 2.4. Representación de reales y texto

<mark>En [coma flotante](../bloque-02-tecnologia-basica/tema-01.md#25-representación-de-números-reales), la precisión es finita. Como 0,1 no tiene representación binaria exacta, comparar resultados de operaciones aproximadas puede requerir una tolerancia adecuada al problema.</mark> Cuando se necesita exactitud decimal, se utiliza un tipo decimal (por ejemplo, `BigDecimal` en Java o `decimal.Decimal` en Python) o se trabaja en unidades enteras mínimas, como céntimos.

<mark>En Java, `new BigDecimal("0.1")` representa exactamente una décima. `new BigDecimal(0.1)` recibe un `double` ya aproximado y convierte a decimal ese valor binario. En cálculos con importes recibidos como texto, conviene construir el decimal directamente a partir del texto.</mark>

La longitud de una cadena depende de si se cuentan bytes, unidades de código, puntos de código o caracteres visibles. [Codificación de caracteres](../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres) explica esas diferencias. En Java, los índices de `String.substring(inicio, fin)` cuentan unidades de código UTF-16 y el final es excluyente; en C, una cadena termina con el carácter nulo `\0`.

### 2.5. Tipado, conversiones y referencias

<mark>El tipado estático comprueba tipos antes de ejecutar el programa, mientras que el dinámico los comprueba durante la ejecución. La inferencia de tipos deduce el tipo a partir del contexto; no equivale a tipado dinámico.</mark>

Una conversión implícita se realiza según las reglas del lenguaje sin indicación explícita del programador. Una conversión explícita se solicita mediante una operación de conversión. Convertir de real a entero puede descartar parte fraccionaria; convertir un entero grande a coma flotante puede perder precisión. Los límites y las reglas de redondeo dependen del tipo y la conversión.

Los valores pueden almacenarse directamente o accederse mediante referencias. Una referencia identifica un objeto o una ubicación lógica. <mark>Un puntero representa una dirección o referencia manipulable según las reglas del lenguaje. Dos variables pueden referirse al mismo objeto; en ese caso, modificar el objeto mediante una referencia puede observarse mediante la otra.</mark>

Conversión de texto a número: Java `Integer.parseInt("42")` devuelve int y lanza NumberFormatException ante texto no válido o fuera de rango; Python `int("42")` devuelve un entero y lanza ValueError ante texto no numérico. C11 `strtol(texto, &fin, base)`, en `<stdlib.h>`, convierte a long y permite comprobar dónde termina la conversión y los errores de rango.

## 3. Operadores y expresiones

### 3.1. Operadores aritméticos y asignación

| Operación | Pseudocódigo | Ejemplo |
| --- | --- | --- |
| <mark>Suma</mark> | <mark>`+`</mark> | <mark>7 + 3 = 10</mark> |
| <mark>Resta</mark> | <mark>`-`</mark> | <mark>7 − 3 = 4</mark> |
| <mark>Multiplicación</mark> | <mark>`*`</mark> | <mark>7 * 3 = 21</mark> |
| <mark>División real</mark> | <mark>`/`</mark> | <mark>7 / 2 = 3,5</mark> |
| <mark>División entera</mark> | <mark>`DIV`</mark> | <mark>7 DIV 2 = 3</mark> |
| <mark>Resto</mark> | <mark>`MOD`</mark> | <mark>7 MOD 2 = 1</mark> |
| <mark>Negación aritmética</mark> | <mark>`-x`</mark> | <mark>−(−3) = 3</mark> |
| <mark>Asignación</mark> | <mark>`←`</mark> | <mark>x ← x + 1</mark> |

<mark>Con enteros no negativos, `7 DIV 2` da 3: caben tres grupos de dos. `7 MOD 2` da 1: es lo que sobra y siempre es menor que el divisor. No se puede dividir entre cero. Con negativos, el cociente y el resto dependen del lenguaje.</mark>

En C11, el cociente entero trunca hacia cero y el resto de un dividendo negativo puede ser negativo. La condición `n % 2 != 0` identifica un impar de cualquier signo.

En Python, una asignación múltiple evalúa las expresiones de la derecha antes de efectuar las asignaciones. Así, `a, b = b, a` intercambia los valores.

**Ejemplo de descomposición de una duración**

```text
ALGORITMO convertir_segundos
    LEER segundos
    horas ← segundos DIV 3600
    resto ← segundos MOD 3600
    minutos ← resto DIV 60
    segundos_finales ← resto MOD 60
    ESCRIBIR horas, minutos, segundos_finales
FIN ALGORITMO
```

Entrada: 3.725 segundos no negativos. El resultado es 1 hora, 2 minutos y 5 segundos: 3.600 + 120 + 5 = 3.725.

### 3.2. Operadores relacionales y lógicos

| Relacional | Significado |
| --- | --- |
| <mark>`=`</mark> | <mark>Igualdad.</mark> |
| <mark>`≠`</mark> | <mark>Desigualdad.</mark> |
| <mark>`<`, `>`</mark> | <mark>Menor y mayor estrictos.</mark> |
| <mark>`≤`, `≥`</mark> | <mark>Menor o igual y mayor o igual.</mark> |

<mark>Los operadores relacionales producen resultados booleanos. Los operadores lógicos combinan o modifican valores booleanos.</mark>

| P | Q | P Y Q | P O Q | P XOR Q |
| --- | --- | --- | --- | --- |
| <mark>F</mark> | <mark>F</mark> | <mark>F</mark> | <mark>F</mark> | <mark>F</mark> |
| <mark>F</mark> | <mark>V</mark> | <mark>F</mark> | <mark>V</mark> | <mark>V</mark> |
| <mark>V</mark> | <mark>F</mark> | <mark>F</mark> | <mark>V</mark> | <mark>V</mark> |
| <mark>V</mark> | <mark>V</mark> | <mark>V</mark> | <mark>V</mark> | <mark>F</mark> |

F significa falso y V, verdadero. NO invierte el valor lógico. La disyunción O es inclusiva; XOR es verdadera cuando los operandos tienen valores distintos. Un ejemplo de condición compuesta es edad ≥ 18 Y tiene_permiso.

Las leyes de De Morgan permiten negar condiciones compuestas:

- NO (P Y Q) equivale a (NO P) O (NO Q).
- NO (P O Q) equivale a (NO P) Y (NO Q).

Si se desea comprobar que un número está fuera del intervalo cerrado de 1 a 10, la condición es numero < 1 O numero > 10. La negación de la condición numero ≥ 1 Y numero ≤ 10 conduce al mismo resultado.

### 3.3. Precedencia, asociatividad y cortocircuito

<mark>La precedencia determina qué operadores se agrupan antes que otros. La asociatividad resuelve agrupaciones de operadores de igual precedencia. En la convención de estos ejemplos se aplica el siguiente orden, de mayor a menor prioridad.</mark>

| Prioridad | Operaciones |
| --- | --- |
| <mark>1</mark> | <mark>Paréntesis, acceso a elementos y llamadas.</mark> |
| <mark>2</mark> | <mark>Negación aritmética.</mark> |
| <mark>3</mark> | <mark>Multiplicación, división, DIV y MOD.</mark> |
| <mark>4</mark> | <mark>Suma y resta.</mark> |
| <mark>5</mark> | <mark>Comparaciones.</mark> |
| <mark>6</mark> | <mark>NO lógico.</mark> |
| <mark>7</mark> | <mark>Y.</mark> |
| <mark>8</mark> | <mark>XOR.</mark> |
| <mark>9</mark> | <mark>O.</mark> |

La asignación se expresa como instrucción independiente. Las operaciones aritméticas binarias de igual prioridad se agrupan de izquierda a derecha en este pseudocódigo. Las comparaciones se escriben explícitamente y no se encadenan.

| Expresión | Evaluación | Resultado |
| --- | --- | --- |
| 2 + 3 * 4 | 2 + 12 | 14 |
| (2 + 3) * 4 | 5 * 4 | 20 |
| 20 DIV 3 * 2 | 6 * 2 | 12 |
| 10 − 3 − 2 | (10 − 3) − 2 | 5 |
| NO (5 < 3 O 2 = 2) | NO verdadero | Falso |

<mark>En `b != 0 && a / b > 2`, si `b` vale cero, la primera condición es falsa y no se ejecuta la división. Es la <u>evaluación en cortocircuito</u>: Y se detiene ante un primer operando falso; O, ante uno verdadero.</mark>

En Java y C#, `&&` y `||` cortocircuitan; `&` y `|` con operandos booleanos evalúan ambos. En Python, `and` y `or` cortocircuitan y devuelven uno de los operandos, no necesariamente un booleano.

### 3.4. Operadores sobre bits y otros operadores

En C y C++, <mark>`++i` incrementa la variable y produce el valor nuevo; `i++` produce el valor anterior e incrementa la variable</mark>. <mark>Si `a = 10`, `b = ++a` deja ambos valores en 11</mark>; <mark>si `a = 10`, `b = a++` deja a en 11 y b en 10</mark>. No se deben combinar modificaciones no secuenciadas de una misma variable. El operador condicional `condicion ? expresion1 : expresion2` evalúa y devuelve la expresión correspondiente a la condición. C y C++ utilizan secuencias de escape como `\n` (salto de línea), `\t` (tabulación horizontal), `\v` (tabulación vertical), `\r` (retorno de carro) y `\\` (barra inversa).

Los operadores a nivel de bit actúan sobre la representación binaria de enteros. No son equivalentes a operadores lógicos sobre condiciones.

| Operación (4 bits) | Operandos | Resultado |
| --- | --- | --- |
| <mark>AND bit a bit</mark> | <mark>`1010`, `1100`</mark> | <mark>`1000`</mark> |
| <mark>OR bit a bit</mark> | <mark>`1010`, `1100`</mark> | <mark>`1110`</mark> |
| <mark>XOR bit a bit</mark> | <mark>`1010`, `1100`</mark> | <mark>`0110`</mark> |
| <mark>NOT bit a bit</mark> | <mark>`1010`</mark> | <mark>`0101`</mark> |
| <mark>Desplazamiento lógico a izquierda 1</mark> | <mark>`0011`</mark> | <mark>`0110`</mark> |
| <mark>Desplazamiento lógico a derecha 1</mark> | <mark>`1010`</mark> | <mark>`0101`</mark> |

En Java, `6 ^ 3` devuelve 5: `110` XOR `011` = `101`. El operador `^` no representa una potencia; `Math.pow(6, 3)` calcula 216,0 como valor de tipo double.

El desplazamiento lógico introduce ceros; el desplazamiento aritmético a derecha de un entero con signo suele extender el bit de signo. Los bits descartados se pierden en representaciones de tamaño fijo. Desplazar un entero positivo un bit a izquierda equivale a multiplicarlo por dos si no se desborda.

Otros operadores: asignación compuesta, concatenación y acceso a miembros. Su sintaxis depende del lenguaje.

| Operador | Significado |
| --- | --- |
| <mark>Java `>>>`</mark> | <mark>Desplazamiento a la derecha con relleno de ceros; >> conserva el signo.</mark> |
| <mark>C# `??`</mark> | <mark>Devuelve el operando izquierdo si no es null; si es null, evalúa el derecho.</mark> |
| <mark>Python `//`</mark> | <mark>División redondeada hacia menos infinito: -7 // 3 = -3. Con un operando de tipo float, 7.0 // 3 = 2.0.</mark> |
| <mark>Python `is`</mark> | <mark>Identidad de objetos; == comprueba igualdad.</mark> |
| <mark>C11 `sizeof`</mark> | <mark>Tamaño del tipo u objeto en bytes de C (no necesariamente octetos).</mark> |

## 4. Estructuras de control e instrucciones condicionales

### 4.1. Programación estructurada

<mark>La programación estructurada organiza el flujo mediante tres construcciones fundamentales: secuencia, selección e iteración. Las estructuras pueden componerse y anidarse. El orden de las instrucciones, los datos y las condiciones determinan el estado del algoritmo.</mark>

El teorema de Böhm y Jacopini permite expresar el flujo de un programa secuencial combinando esas construcciones y utilizando variables auxiliares cuando son necesarias.

### 4.2. Estructura secuencial

<mark>Una secuencia ejecuta instrucciones en el orden indicado, salvo que una operación altere el flujo. El estado de cada variable después de una instrucción sirve de entrada a las siguientes.</mark>

```text
a ← 4
b ← 9
auxiliar ← a
a ← b
b ← auxiliar
ESCRIBIR a, b
```

| Paso | a | b | auxiliar |
| --- | --- | --- | --- |
| Inicialización | 4 | 9 | Sin valor |
| auxiliar ← a | 4 | 9 | 4 |
| a ← b | 9 | 9 | 4 |
| b ← auxiliar | 9 | 4 | 4 |

La variable auxiliar conserva el primer valor mientras se sobrescribe a. Si se ejecutara únicamente a ← b y b ← a, ambos terminarían valiendo 9.

### 4.3. Selección simple y doble

<mark>Una selección simple ejecuta un bloque solamente cuando se cumple una condición. Una selección doble elige exactamente una de dos ramas.</mark>

```text
SI nota ≥ 5
    ESCRIBIR "Aprobado"
FIN SI
```

**Selección doble**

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
    A(["Inicio"]) --> B[/"Leer nota"/]
    B --> C{"¿nota ≥ 5?"}
    C -->|Sí| D[/"Mostrar aprobado"/]
    C -->|No| E[/"Mostrar suspenso"/]
    D --> F(["Fin"])
    E --> F
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,F principal;
    class C categoria;
    class B,D,E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

```text
SI nota ≥ 5
    ESCRIBIR "Aprobado"
SINO
    ESCRIBIR "Suspenso"
FIN SI
```

Los ejemplos suponen una nota válida entre 0 y 10. Para una nota de 5 se ejecuta la rama afirmativa; para 4,99 se ejecuta la negativa. En la selección simple no se emite ningún mensaje para el segundo caso.

### 4.4. Selección múltiple y condiciones anidadas

<mark>Una cadena de condiciones permite elegir entre varios casos. Las condiciones se evalúan en orden y solo se ejecuta la primera rama verdadera; la rama final SINO cubre los casos restantes.</mark>

```text
SI nota < 0 O nota > 10
    ESCRIBIR "Nota no válida"
SINO SI nota < 5
    ESCRIBIR "Suspenso"
SINO SI nota < 7
    ESCRIBIR "Aprobado"
SINO SI nota < 9
    ESCRIBIR "Notable"
SINO
    ESCRIBIR "Sobresaliente"
FIN SI
```

| Nota | Resultado |
| --- | --- |
| −1 | Nota no válida. |
| 4,9 | Suspenso. |
| 5 | Aprobado. |
| 7 | Notable. |
| 9 | Sobresaliente. |
| 11 | Nota no válida. |

La comprobación de validez precede a la clasificación. En una cadena de alternativas ordenadas no es necesario repetir el límite inferior que ya excluyeron las ramas anteriores.

La selección por casos SEGÚN permite elegir de acuerdo con el valor de una expresión discreta. El pseudocódigo del ejemplo no permite continuar automáticamente al caso siguiente.

```text
SEGÚN opcion
    CASO 1:
        ESCRIBIR "Consultar"
    CASO 2:
        ESCRIBIR "Modificar"
    CASO 0:
        ESCRIBIR "Salir"
    OTRO CASO:
        ESCRIBIR "Opción no válida"
FIN SEGÚN
```

Las condiciones anidadas aparecen cuando una decisión solo debe evaluarse dentro de otra rama. Por ejemplo, para autorizar un acceso se comprueba primero que el usuario esté autenticado y, solo entonces, que posea el permiso requerido.

**Condiciones anidadas de autenticación y autorización**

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
    A(["Inicio"]) --> B{"¿Autenticado?"}
    B -->|No| C[/"Solicitar autenticación"/]
    B -->|Sí| D{"¿Tiene permiso?"}
    D -->|Sí| E[/"Autorizar"/]
    D -->|No| F[/"Denegar"/]
    C --> G(["Fin"])
    E --> G
    F --> G
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,G principal;
    class B,D categoria;
    class C,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Dos instrucciones SI independientes pueden ejecutar ambas ramas si las dos condiciones son verdaderas. Una cadena SI–SINO SI ejecuta como máximo una. Esta diferencia importa cuando las condiciones se solapan.

<mark>En Python, pass es una instrucción vacía; permite un bloque sin operaciones. continue pasa a la siguiente iteración y break termina el bucle actual.</mark>

## 5. Bucles e iteración

### 5.1. Fundamentos de los bucles

<mark>Un <u>bucle</u> ejecuta repetidamente un bloque de instrucciones. Una ejecución de su cuerpo se denomina iteración. Para analizar un bucle se identifican el estado inicial, la condición de continuación, el cuerpo, la actualización y la condición de terminación.</mark>

| Componente | Función |
| --- | --- |
| <mark>Inicialización</mark> | <mark>Establece valores antes de la primera comprobación.</mark> |
| <mark>Condición</mark> | <mark>Decide si debe continuarse o finalizarse.</mark> |
| <mark>Cuerpo</mark> | <mark>Operaciones que se repiten.</mark> |
| <mark>Actualización</mark> | <mark>Modifica el estado para avanzar hacia la terminación.</mark> |
| <mark>Invariante</mark> | <mark>Propiedad que se mantiene al inicio de cada iteración.</mark> |

Un contador suele aumentar o disminuir en una cantidad conocida. Un acumulador agrega resultados sucesivos, como una suma o un producto. Una variable de control puede ser un contador, un indicador booleano o un dato leído.

### 5.2. Bucle MIENTRAS: comprobación previa

<mark>MIENTRAS evalúa la condición antes del cuerpo. Puede ejecutarse cero veces si la condición inicial es falsa.</mark>

**Estructura del bucle MIENTRAS**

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
    A(["Inicio"]) --> B["i ← 1; suma ← 0"]
    B --> C{"¿i ≤ 4?"}
    C -->|Sí| D["suma ← suma + i"]
    D --> E["i ← i + 1"]
    E --> C
    C -->|No| F[/"Mostrar suma"/]
    F --> G(["Fin"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,G principal;
    class C categoria;
    class B,D,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

```text
i ← 1
suma ← 0
MIENTRAS i ≤ 4
    suma ← suma + i
    i ← i + 1
FIN MIENTRAS
ESCRIBIR suma
```

| Comprobación | i al entrar | suma antes | suma después | i después |
| --- | --- | --- | --- | --- |
| Verdadera | 1 | 0 | 1 | 2 |
| Verdadera | 2 | 1 | 3 | 3 |
| Verdadera | 3 | 3 | 6 | 4 |
| Verdadera | 4 | 6 | 10 | 5 |
| Falsa | 5 | 10 | No se ejecuta | 5 |

El resultado es 10. Hay cuatro iteraciones y cinco evaluaciones de la condición. El invariante al comienzo de cada comprobación es que suma contiene la suma de los enteros de 1 a i − 1. Al terminar, i vale 5.

### 5.3. Bucle REPETIR: comprobación posterior

<mark>REPETIR ejecuta el cuerpo y después evalúa la condición de salida. Se ejecuta al menos una vez. En la convención REPETIR HASTA, una condición verdadera finaliza el bucle; no es una condición de continuación.</mark>

**Validación de una entrada**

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
    A(["Inicio"]) --> B[/"Leer opción"/]
    B --> C{"¿opción ≥ 1 Y opción ≤ 3?"}
    C -->|No| B
    C -->|Sí| D[/"Mostrar opción válida"/]
    D --> E(["Fin"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,E principal;
    class C categoria;
    class B,D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

```text
REPETIR
    LEER opcion
HASTA opcion ≥ 1 Y opcion ≤ 3
ESCRIBIR opcion
```

| Entrada | Condición de salida | Acción |
| --- | --- | --- |
| 0 | Falsa | Solicitar otra entrada. |
| 5 | Falsa | Solicitar otra entrada. |
| 2 | Verdadera | Finalizar y mostrar 2. |

El ejemplo presupone que se reciben valores y que finalmente se introduce una opción válida. Un bucle HACER–MIENTRAS de algunos lenguajes utiliza, en cambio, una condición de continuación y repite mientras sea verdadera.

En C y C++, el bucle do-while `do { ... } while (condicion);` evalúa la condición al final y repite mientras sea verdadera. Por ejemplo, `int i = 0; do { ++i; } while (i < 0);` deja i con valor 1 pese a que la condición inicial es falsa.

### 5.4. Bucle PARA: recorrido controlado

<mark>PARA permite recorrer un conjunto de valores definido por un inicio, un límite y un paso. Resulta apropiado cuando se conoce el rango de iteraciones.</mark>

```text
producto ← 1
PARA i DESDE 1 HASTA 4
    producto ← producto * i
FIN PARA
ESCRIBIR producto
```

| i | Producto antes | Producto después |
| --- | --- | --- |
| 1 | 1 | 1 |
| 2 | 1 | 2 |
| 3 | 2 | 6 |
| 4 | 6 | 24 |

El acumulador de productos se inicializa a 1, elemento neutro de la multiplicación. Inicializarlo a cero produciría siempre cero.

El pseudocódigo PARA DESDE a HASTA b PASO p representa un intervalo de iteración con límites inclusivos y paso no nulo. Con paso positivo continúa mientras i ≤ b; con paso negativo, mientras i ≥ b. Los límites se fijan al comienzo y no se modifica la variable de control dentro del cuerpo.

| Recorrido | Valores de i | Iteraciones |
| --- | --- | --- |
| 0 HASTA 4 | 0, 1, 2, 3, 4 | 5 |
| 1 HASTA 4 | 1, 2, 3, 4 | 4 |
| 2 HASTA 8 PASO 2 | 2, 4, 6, 8 | 4 |
| 5 HASTA 1 PASO −2 | 5, 3, 1 | 3 |
| 4 HASTA 1 con paso +1 | Ninguno | 0 |

Para un paso positivo p y a ≤ b, el número de iteraciones es ⌊(b − a) / p⌋ + 1. Si a > b, es cero. Un recorrido descendente se obtiene intercambiando la diferencia y usando el valor absoluto del paso.

### 5.5. Comparación y equivalencia

| Estructura | Evaluación | Mínimo de iteraciones | Uso típico |
| --- | --- | --- | --- |
| <mark>MIENTRAS</mark> | <mark>Antes del cuerpo.</mark> | <mark>0</mark> | <mark>Repetición con duración dependiente de una condición.</mark> |
| <mark>REPETIR HASTA</mark> | <mark>Después del cuerpo.</mark> | <mark>1</mark> | <mark>Lectura o validación que debe efectuarse al menos una vez.</mark> |
| <mark>PARA</mark> | <mark>Control del rango.</mark> | <mark>0</mark> | <mark>Recorrer índices o un intervalo conocido.</mark> |
| <mark>PARA CADA</mark> | <mark>Recorrido de elementos de una colección.</mark> | <mark>0</mark> | <mark>Procesar elementos sin manejar explícitamente los índices.</mark> |

<mark>Un bucle PARA de paso positivo puede expresarse como un MIENTRAS con inicialización previa, condición y actualización. En la siguiente equivalencia n es un entero no negativo cuyo valor permanece constante.</mark>

```text
PARA i DESDE 0 HASTA n - 1
    ESCRIBIR i
FIN PARA
```

```text
i ← 0
MIENTRAS i < n
    ESCRIBIR i
    i ← i + 1
FIN MIENTRAS
```

Ambos muestran los valores de 0 a n − 1. Si n vale cero, no ejecutan el cuerpo. El valor de la variable de control después del bucle puede depender de la construcción y del lenguaje; los algoritmos no dependen de él cuando utilizan PARA.

### 5.6. Contadores, acumuladores, centinelas y banderas

<mark>Un <u>centinela</u> es un valor especial que señala el final de una entrada. Una bandera es una variable lógica que indica que se ha alcanzado una condición. El centinela no debe pertenecer al conjunto de datos válidos que se quiere procesar.</mark>

**Media de notas hasta introducir −1**

```text
suma ← 0
cantidad ← 0
LEER nota
MIENTRAS nota ≠ -1
    SI nota ≥ 0 Y nota ≤ 10
        suma ← suma + nota
        cantidad ← cantidad + 1
    FIN SI
    LEER nota
FIN MIENTRAS
SI cantidad > 0
    ESCRIBIR suma / cantidad
SINO
    ESCRIBIR "Sin notas válidas"
FIN SI
```

| Dato leído | ¿Se procesa? | suma | cantidad |
| --- | --- | --- | --- |
| 8 | Sí | 8 | 1 |
| 12 | No, fuera de rango | 8 | 1 |
| 6 | Sí | 14 | 2 |
| −1 | No, centinela | 14 | 2 |

Resultado: 7. La lectura se efectúa antes de la primera comprobación y al final de cada iteración. Si el primer dato es el centinela, el contador permanece a cero y no se realiza una división inválida.

### 5.7. Bucles anidados

<mark>Un bucle interior completa sus iteraciones para cada iteración del exterior, salvo que exista una salida anticipada.</mark>

```text
PARA fila DESDE 0 HASTA 1
    PARA columna DESDE 0 HASTA 2
        ESCRIBIR fila, columna
    FIN PARA
FIN PARA
```

| Iteración exterior | Valores de columna | Pares emitidos |
| --- | --- | --- |
| fila = 0 | 0, 1, 2 | (0,0), (0,1), (0,2) |
| fila = 1 | 0, 1, 2 | (1,0), (1,1), (1,2) |

**Recorrido de filas y columnas**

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
    A(["Inicio"]) --> B["fila ← 0"]
    B --> C{"¿fila menor que 2?"}
    C -->|Sí| D["columna ← 0"]
    D --> E{"¿columna menor que 3?"}
    E -->|Sí| F[/"Mostrar fila y columna"/]
    F --> G["columna ← columna + 1"]
    G --> E
    E -->|No| H["fila ← fila + 1"]
    H --> C
    C -->|No| I(["Fin"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,I principal;
    class C,E categoria;
    class B,D,F,G,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Si se recorren n filas y m columnas de esta manera, el cuerpo interior se ejecuta n × m veces. No todos los bucles anidados tienen el mismo coste: sus límites pueden depender de la iteración exterior.

```text
PARA i DESDE 1 HASTA 4
    PARA j DESDE 1 HASTA i
        ESCRIBIR i, j
    FIN PARA
FIN PARA
```

<mark>El cuerpo interior se ejecuta 1 + 2 + 3 + 4 = 10 veces, no 16. Para n ≥ 0, la suma es n(n + 1)/2.</mark>

### 5.8. Salidas anticipadas y errores frecuentes

<mark>Algunos lenguajes permiten terminar el bucle más cercano mediante una instrucción equivalente a ROMPER (break), o saltar a la siguiente iteración mediante CONTINUAR (continue). Una instrucción DEVOLVER termina toda la función, no solo el bucle donde aparece.</mark>

| Error | Consecuencia | Corrección |
| --- | --- | --- |
| <mark>Omitir la actualización</mark> | <mark>La condición puede mantenerse verdadera indefinidamente.</mark> | <mark>Actualizar el estado en todas las ramas necesarias.</mark> |
| <mark>Usar ≤ en lugar de < al recorrer índices</mark> | <mark>Acceso al índice longitud, que está fuera del vector.</mark> | <mark>Recorrer de 0 a longitud − 1.</mark> |
| <mark>Inicializar mal un acumulador</mark> | <mark>Resultado incorrecto.</mark> | <mark>Usar el valor neutro adecuado.</mark> |
| <mark>Reiniciar el acumulador dentro del bucle</mark> | <mark>Se pierde el resultado de iteraciones anteriores.</mark> | <mark>Inicializar antes del bucle.</mark> |
| <mark>No volver a leer el centinela</mark> | <mark>Se repite el mismo dato.</mark> | <mark>Actualizar la entrada.</mark> |
| <mark>Actualizar el contador equivocado en bucles anidados</mark> | <mark>Recorrido incorrecto o no terminación.</mark> | <mark>Mantener variables de control independientes.</mark> |

**Ejemplo incorrecto**

```text
i ← 0
MIENTRAS i < 5
    ESCRIBIR i
FIN MIENTRAS
```

El valor de i permanece en cero, por lo que la condición no cambia. La corrección es añadir i ← i + 1 dentro del cuerpo después de mostrar el valor. Si se utiliza CONTINUAR en un MIENTRAS, la actualización no debe quedar accidentalmente omitida.

## 6. Procedimientos, funciones y parámetros

### 6.1. Modularidad y subprogramas

<mark>Un <u>subprograma</u> es un bloque con nombre que realiza una tarea y puede invocarse desde otras partes del programa. La modularidad separa responsabilidades, facilita reutilizar operaciones y permite probarlas de forma independiente.</mark>

En el modelo de pseudocódigo utilizado, un procedimiento realiza una acción y no entrega un valor mediante DEVOLVER; una función entrega un resultado. En lenguajes reales, la diferencia puede expresarse mediante el tipo de retorno o mediante convenciones propias.

| Elemento | Descripción |
| --- | --- |
| <mark>Declaración o definición</mark> | <mark>Especifica nombre, parámetros y comportamiento.</mark> |
| <mark>Llamada</mark> | <mark>Transfiere el control al subprograma.</mark> |
| <mark>Parámetro formal</mark> | <mark>Nombre utilizado en la definición.</mark> |
| <mark>Argumento o parámetro real</mark> | <mark>Valor, variable o expresión suministrada en la llamada.</mark> |
| <mark>Retorno</mark> | <mark>Resultado o vuelta del control al punto de llamada.</mark> |

### 6.2. Procedimientos y funciones

```text
PROCEDIMIENTO mostrar_saludo(nombre)
    ESCRIBIR "Hola", nombre
FIN PROCEDIMIENTO

FUNCIÓN cuadrado(numero)
    DEVOLVER numero * numero
FIN FUNCIÓN

ALGORITMO principal
    mostrar_saludo("Ana")
    resultado ← cuadrado(5)
    ESCRIBIR resultado
FIN ALGORITMO
```

<mark>La llamada al procedimiento muestra Hola Ana. La función devuelve 25 y la asignación guarda ese valor en resultado. Una función puede utilizarse en una expresión, por ejemplo cuadrado(3) + cuadrado(4), cuyo resultado es 25.</mark>

Una función pura produce el mismo resultado para iguales argumentos y no modifica el estado externo observable. Las funciones pueden también tener efectos secundarios; estos deben formar parte de su contrato.

En Python, al llamar a una función declarada con `async def` sin `yield` se obtiene una corrutina. `await` permite esperar su resultado. Si el cuerpo contiene `yield`, la llamada devuelve un generador asíncrono que puede recorrerse con `async for`.

En Python 3.12, `asyncio.wait_for(operacion, timeout)` solicita cancelar la operación si vence el plazo. Si la operación acepta la cancelación, `wait_for` lanza `TimeoutError`. El tiempo total puede superar el plazo mientras se completa la cancelación. Si la corrutina captura la señal de cancelación y devuelve un valor, `wait_for` devuelve ese valor.

### 6.3. Parámetros por valor y por referencia

<mark>El <u>argumento</u> es lo que aparece en la llamada; el <u>parámetro</u> es el nombre que recibe dentro del subprograma.</mark> En `incrementar_valor(a)`, `a` es el argumento y `x`, el parámetro. Se pueden usar nombres distintos porque lo que importa es si `x` recibe una copia o queda vinculado a la variable `a`.

| Mecanismo | Efecto |
| --- | --- |
| <mark>Por valor</mark> | <mark>El parámetro recibe una copia del valor del argumento. Reasignarlo no reasigna la variable del llamador.</mark> |
| <mark>Por referencia</mark> | <mark>El parámetro permite acceder a la ubicación del argumento; modificarlo puede modificar la variable original.</mark> |
| <mark>Por resultado</mark> | <mark>El valor final se transmite al argumento de salida.</mark> |
| <mark>Por valor-resultado</mark> | <mark>Se copia la entrada al comenzar y el resultado al finalizar.</mark> |

VALOR es el mecanismo predeterminado del pseudocódigo; REF vincula el parámetro con la variable original.

```text
PROCEDIMIENTO incrementar_valor(VALOR x)
    x ← x + 1
FIN PROCEDIMIENTO

PROCEDIMIENTO incrementar_ref(REF x)
    x ← x + 1
FIN PROCEDIMIENTO

a ← 5
incrementar_valor(a)
ESCRIBIR a
incrementar_ref(a)
ESCRIBIR a
```

| Momento | a del llamador | x del subprograma |
| --- | --- | --- |
| Antes de la primera llamada | 5 | No existe |
| Dentro de incrementar_valor | 5 | 6 |
| Después de retornar | 5 | No existe |
| Dentro de incrementar_ref | 6 | Referencia a a |
| Después de retornar | 6 | No existe |

<mark>La salida es 5 y 6. Pasar una referencia a un objeto por valor copia la referencia, no el objeto. Reasignar esa copia no cambia la variable original, pero modificar el objeto compartido sí puede afectar a lo observado por el llamador.</mark>

![Comparación del paso por valor y por referencia real: reasignar el parámetro cambia la variable original únicamente en el segundo caso.](../../recursos/imagenes/parametros-valor-referencia.svg)

| Lenguaje | Paso y declaración |
| --- | --- |
| <mark>Java</mark> | <mark>Siempre por valor, también al copiar una referencia a un objeto.</mark> |
| <mark>C</mark> | <mark>Por valor; un puntero permite modificar el objeto apuntado.</mark> |
| <mark>C++</mark> | <mark>Por valor o referencia mediante T&.</mark> |
| <mark>C#</mark> | <mark>ref: lectura/escritura por referencia con argumento inicializado; out: salida obligatoriamente asignada por el método, sin inicialización previa; in: referencia de solo lectura; params: número variable de argumentos (array en C# 12).</mark> |
| <mark>Python</mark> | <mark>Los parámetros reciben referencias a objetos; reasignar el parámetro no reasigna el nombre del llamador.</mark> |

### 6.4. Alcance, tiempo de vida y pila de llamadas

<mark>El alcance determina dónde puede utilizarse un identificador. El tiempo de vida determina durante cuánto tiempo existe el valor o almacenamiento asociado.</mark>

| Concepto | Significado |
| --- | --- |
| <mark>Variable local</mark> | <mark>Declarada en un bloque o subprograma y accesible según las reglas de ese ámbito.</mark> |
| <mark>Variable global</mark> | <mark>Declarada fuera de los subprogramas, con visibilidad definida por el lenguaje.</mark> |
| <mark>Sombreado</mark> | <mark>Un identificador local oculta otro homónimo de un ámbito exterior.</mark> |
| <mark>Marco de llamada</mark> | <mark>Información de una invocación: parámetros, variables locales y retorno, según la implementación.</mark> |
| <mark>Pila de llamadas</mark> | <mark>Organiza los marcos activos mediante una disciplina último en entrar, primero en salir (LIFO).</mark> |

Una variable local puede existir de nuevo con otro valor en cada llamada. Las referencias a objetos de vida más larga pueden sobrevivir al marco que las creó; la duración de la memoria depende del mecanismo de gestión utilizado.

```text
FUNCIÓN doble(x)
    temporal ← x * 2
    DEVOLVER temporal
FIN FUNCIÓN

ALGORITMO principal
    x ← 7
    y ← doble(3)
    ESCRIBIR x, y
FIN ALGORITMO
```

La salida es 7 y 6. El parámetro x de doble es local y no sustituye la variable x de principal.

En C, static en una variable local conserva su almacenamiento durante toda la ejecución; volatile exige respetar las reglas de acceso volátil, sin garantizar atomicidad ni sincronización. En Java y C#, static declara miembros de clase. Python utiliza nonlocal para reasignar nombres de un ámbito envolvente no global y global para nombres globales.

### 6.5. Diseño de contratos y descomposición de problemas

<mark>Un contrato establece entradas, precondiciones, salidas y efectos. Por ejemplo, una función que divide dos valores exige divisor distinto de cero; una función que obtiene el máximo de un vector exige que no esté vacío.</mark> La validación puede hacerse en el llamador o en el subprograma según la responsabilidad definida.

```text
FUNCIÓN es_par(numero)
    DEVOLVER numero MOD 2 = 0
FIN FUNCIÓN

FUNCIÓN maximo(a, b)
    SI a ≥ b
        DEVOLVER a
    SINO
        DEVOLVER b
    FIN SI
FIN FUNCIÓN
```

Para enteros no negativos, es_par(8) devuelve verdadero y es_par(7) falso. maximo(3, 9) devuelve 9; maximo(4, 4) devuelve 4. Cada trayectoria que termina normalmente en una función con valor de retorno debe entregar un resultado válido; una salida de error no es un resultado ordinario.

Sintaxis de subprogramas: `return` finaliza una función en C, C++, Java, C# o Python, con valor cuando procede. Python `lambda x: x * 2` crea una función anónima de una expresión; `yield` convierte una función en generadora (entrega valores y suspende la ejecución). En C++17, `template <typename T> T identidad(T x) { return x; }` parametriza una función por tipo; constexpr permite usar una función en expresiones constantes si se cumplen los requisitos. Java native declara métodos implementados en código nativo.

## 7. Recursividad

### 7.1. Concepto y condiciones de terminación

La <mark><u>recursividad</u> permite que un subprograma se invoque a sí mismo directa o indirectamente</mark> para resolver un problema mediante casos de menor tamaño. Una definición recursiva contiene un <mark>caso base que se resuelve sin nuevas llamadas y un caso recursivo que avanza hacia el caso base</mark>.

| Elemento | Función |
| --- | --- |
| <mark>Caso base</mark> | <mark>Finaliza una rama de llamadas.</mark> |
| <mark>Reducción</mark> | <mark>Transforma el problema en otro más pequeño según una medida.</mark> |
| <mark>Llamada recursiva</mark> | <mark>Resuelve el subproblema.</mark> |
| <mark>Combinación</mark> | <mark>Obtiene el resultado del problema original a partir del resultado parcial.</mark> |

La recursividad directa aparece cuando una función se llama a sí misma. En la indirecta, una función llama a otra que puede volver a llamar a la primera. La terminación requiere una medida de progreso válida en todos los caminos.

### 7.2. Factorial: descenso y retorno

<mark>Para un entero n no negativo, el factorial n! es el producto de los enteros de 1 a n; 0! = 1. La definición recursiva es n! = n × (n − 1)! cuando n > 0.</mark>

```text
FUNCIÓN factorial(n)
    SI n = 0
        DEVOLVER 1
    FIN SI
    DEVOLVER n * factorial(n - 1)
FIN FUNCIÓN
```

Precondición: n entero no negativo. El caso base es n = 0 y cada llamada reduce n en uno. La función debe utilizar un tipo con capacidad suficiente para el resultado.

**Flujo de la función factorial**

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
    A(["Llamada factorial(n)"]) --> B{"¿n = 0?"}
    B -->|Sí| C["DEVOLVER 1"]
    B -->|No| D[["factorial(n - 1)"]]
    D --> E["Multiplicar n por el retorno"]
    E --> F["DEVOLVER producto"]
    C --> G(["Retorno"])
    F --> G
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,G principal;
    class B,D categoria;
    class C,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

factorial(4) llama sucesivamente a factorial(3), factorial(2), factorial(1) y factorial(0); los retornos son 1, 1, 2, 6 y 24.

| Marco que retorna | Operación | Resultado |
| --- | --- | --- |
| factorial(0) | Caso base | 1 |
| factorial(1) | 1 × 1 | 1 |
| factorial(2) | 2 × 1 | 2 |
| factorial(3) | 3 × 2 | 6 |
| factorial(4) | 4 × 6 | 24 |

Las llamadas anteriores permanecen pendientes hasta recibir el resultado de la siguiente. En la llamada más profunda existen cinco marcos activos de factorial, sin contar el llamador externo. El resultado se calcula al volver de cada llamada.

![Descenso y retorno de factorial de 3, con cuatro llamadas y caso base factorial de cero igual a uno.](../../recursos/imagenes/factorial-pila-llamadas.svg)

<mark>Cada llamada recursiva mantiene sus parámetros, variables locales y punto de retorno en un marco de llamada de la pila. Si se acumulan demasiadas llamadas sin terminar, Java puede producir StackOverflowError y Python puede lanzar RecursionError al superar su límite de profundidad.</mark> Una condición de terminación correcta no garantiza por sí sola que la profundidad de recursión sea admisible.

### 7.3. Comparación con la versión iterativa

```text
FUNCIÓN factorial_iterativo(n)
    producto ← 1
    PARA i DESDE 1 HASTA n
        producto ← producto * i
    FIN PARA
    DEVOLVER producto
FIN FUNCIÓN
```

| Propiedad | Recursivo | Iterativo |
| --- | --- | --- |
| <mark>Control</mark> | <mark>Llamadas sucesivas.</mark> | <mark>Bucle.</mark> |
| <mark>Caso n = 0</mark> | <mark>Retorna 1 directamente.</mark> | <mark>Cero iteraciones, producto = 1.</mark> |
| <mark>Multiplicaciones</mark> | <mark>n.</mark> | <mark>n.</mark> |
| <mark>Tiempo, con operaciones de coste constante</mark> | <mark>O(n).</mark> | <mark>O(n).</mark> |
| <mark>Espacio auxiliar</mark> | <mark>O(n) por los marcos.</mark> | <mark>O(1).</mark> |

La recursividad puede ser más natural para árboles o problemas de división y conquista. <mark>No garantiza mayor eficiencia</mark>. Una <mark>recursión muy profunda puede agotar la pila</mark>. La <mark>recursión de cola sitúa la llamada como última operación</mark>; <mark>algunas implementaciones pueden optimizarla, pero esa optimización no es universal</mark>.

### 7.4. Fibonacci y recursividad múltiple

<mark>La sucesión de Fibonacci se define mediante F(0) = 0, F(1) = 1 y F(n) = F(n − 1) + F(n − 2) para n ≥ 2.</mark>

```text
FUNCIÓN fibonacci(n)
    SI n ≤ 1
        DEVOLVER n
    FIN SI
    DEVOLVER fibonacci(n - 1) + fibonacci(n - 2)
FIN FUNCIÓN
```

**Árbol de llamadas para fibonacci(4)**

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
    A["F(4)"] --> B["F(3)"]
    A --> C["F(2)"]
    B --> D["F(2)"]
    B --> E["F(1) = 1"]
    C --> F["F(1) = 1"]
    C --> G["F(0) = 0"]
    D --> H["F(1) = 1"]
    D --> I["F(0) = 0"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F,G,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

F(2) se calcula dos veces. El árbol contiene nueve llamadas, cinco de ellas casos base. La versión recursiva ingenua repite subproblemas y presenta crecimiento exponencial del número de llamadas. La memoización (memoization) guarda resultados de subproblemas ya calculados; otra solución utiliza una iteración que conserva los dos últimos términos.

```text
FUNCIÓN fibonacci_iterativo(n)
    SI n = 0
        DEVOLVER 0
    FIN SI
    anterior ← 0
    actual ← 1
    PARA i DESDE 2 HASTA n
        siguiente ← anterior + actual
        anterior ← actual
        actual ← siguiente
    FIN PARA
    DEVOLVER actual
FIN FUNCIÓN
```

| i | anterior | actual |
| --- | --- | --- |
| Inicial | 0 | 1 |
| 2 | 1 | 1 |
| 3 | 1 | 2 |
| 4 | 2 | 3 |

Resultado: F(4) = 3. Con aritmética de coste constante, el algoritmo iterativo emplea tiempo O(n) y espacio auxiliar O(1). Ambos algoritmos exigen n entero no negativo.

### 7.5. Ejemplo de reducción: máximo común divisor

<mark>El algoritmo de Euclides calcula el máximo común divisor (MCD) mediante MCD(a,b) = MCD(b,a MOD b) si b es distinto de cero; MCD(a,0) = a. Se supone a y b enteros no negativos, no ambos cero.</mark>

```text
FUNCIÓN mcd(a, b)
    SI b = 0
        DEVOLVER a
    FIN SI
    DEVOLVER mcd(b, a MOD b)
FIN FUNCIÓN
```

| Llamada | Resto | Siguiente |
| --- | --- | --- |
| mcd(48,18) | 12 | mcd(18,12) |
| mcd(18,12) | 6 | mcd(12,6) |
| mcd(12,6) | 0 | mcd(6,0) |
| mcd(6,0) | Caso base | Retorno 6 |

La segunda componente disminuye estrictamente mientras es positiva. La función termina y devuelve 6.

## 8. Vectores y matrices

### 8.1. Concepto, índices y almacenamiento

<mark>Un <u>vector</u> o array unidimensional es una colección indexada de elementos del mismo tipo. Un array tradicional tiene una longitud determinada y acceso directo a sus posiciones. Las colecciones dinámicas pueden cambiar de longitud mediante mecanismos adicionales.</mark>

**Vector de cinco enteros**

| Índice | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Valor | 8 | 3 | 11 | 3 | 6 |

La longitud es 5, el primer índice es 0 y el último es 4. El valor de v[2] es 11; v[5] no existe. El índice es una posición, no el valor almacenado. Una asignación v[2] ← 9 modifica solo el tercer elemento.

En un array contiguo de elementos de tamaño fijo s, con base de dirección B e índices desde cero, la dirección del elemento i es B + i × s. Si B = 1.000 y cada elemento ocupa 4 bytes, el índice 3 comienza en la dirección simbólica 1.012. Los arrays de referencias almacenan referencias contiguas, no necesariamente los objetos referenciados.

| Lenguaje | Vectores y acceso |
| --- | --- |
| <mark>C</mark> | <mark>Array de longitud determinada; desreferenciar fuera de sus límites produce comportamiento indefinido.</mark> |
| <mark>C++17</mark> | <mark>`std::array` (`<array>`): tamaño fijo conocido en compilación; `std::vector` (`<vector>`): tamaño dinámico; `at()` comprueba límites y lanza `std::out_of_range`.</mark> |
| <mark>Java</mark> | <mark>Arrays de longitud fija; length indica longitud. Índice negativo o ≥ length: ArrayIndexOutOfBoundsException.</mark> |
| <mark>C#</mark> | <mark>Array.Length; índice fuera de límites: IndexOutOfRangeException.</mark> |
| <mark>Python</mark> | <mark>`list`: secuencia mutable</mark>. <mark>`append` añade un elemento</mark> y <mark>`extend` añade los elementos del iterable</mark>. <mark>`enumerate` produce pares de índice y elemento</mark>. <mark>`zip` combina posiciones y, por defecto, se detiene al agotar el iterable más corto</mark>. |

En Python, `b = a[:]` crea una copia superficial de la lista `a`. Reemplazar un elemento en una lista conserva la posición correspondiente de la otra.

### 8.2. Recorrido, suma, media y extremos

```text
FUNCIÓN suma_vector(v)
    suma ← 0
    PARA i DESDE 0 HASTA longitud(v) - 1
        suma ← suma + v[i]
    FIN PARA
    DEVOLVER suma
FIN FUNCIÓN
```

<mark>Para v = [8, 3, 11, 3, 6], el recorrido produce las sumas acumuladas 8, 11, 22, 25 y 31. La media es 31 / 5 = 6,2. El vector vacío tiene suma cero, pero no tiene media definida sin una convención adicional.</mark>

```text
FUNCIÓN maximo_vector(v)
    mayor ← v[0]
    PARA i DESDE 1 HASTA longitud(v) - 1
        SI v[i] > mayor
            mayor ← v[i]
        FIN SI
    FIN PARA
    DEVOLVER mayor
FIN FUNCIÓN
```

Precondición: longitud(v) > 0. Inicializar mayor a v[0] funciona también cuando todos los elementos son negativos, a diferencia de inicializarlo a cero.

| i | Valor examinado | mayor después |
| --- | --- | --- |
| Inicial, 0 | 8 | 8 |
| 1 | 3 | 8 |
| 2 | 11 | 11 |
| 3 | 3 | 11 |
| 4 | 6 | 11 |

El resultado es 11. Para un vector de longitud n ≥ 1 se realizan n − 1 comparaciones de valores.

### 8.3. Inserción y eliminación en arrays

<mark>En un array de capacidad fija puede mantenerse una longitud lógica menor o igual que la capacidad. Insertar en una posición intermedia exige desplazar hacia la derecha los elementos posteriores, si existe espacio. Eliminar exige desplazar hacia la izquierda y reducir la longitud lógica.</mark>

| Estado | Posición 0 | 1 | 2 | 3 | 4 | Longitud lógica |
| --- | --- | --- | --- | --- | --- | --- |
| Inicial | 4 | 7 | 9 | — | — | 3 |
| Insertar 6 en 1 | 4 | 6 | 7 | 9 | — | 4 |
| Eliminar posición 2 | 4 | 6 | 9 | — | — | 3 |

Los desplazamientos de inserción se realizan desde el último elemento hacia la posición de inserción para no sobrescribir valores todavía necesarios.

```text
PROCEDIMIENTO insertar(REF v, REF n, posicion, valor)
    PARA i DESDE n HASTA posicion + 1 PASO -1
        v[i] ← v[i - 1]
    FIN PARA
    v[posicion] ← valor
    n ← n + 1
FIN PROCEDIMIENTO
```

Precondiciones: 0 ≤ posicion ≤ n, n < capacidad(v), y las primeras n posiciones contienen los datos válidos. Insertar al final no requiere desplazamientos. La inserción en el peor caso desplaza n elementos.

### 8.4. Matrices y arrays multidimensionales

<mark>Una matriz de f filas y c columnas contiene f × c elementos. Se accede mediante dos índices, fila y columna. Para la siguiente matriz de dos filas y tres columnas, m[1,2] vale 9.</mark>

| Fila / columna | 0 | 1 | 2 |
| --- | --- | --- | --- |
| 0 | 4 | 2 | 7 |
| 1 | 1 | 5 | 9 |

```text
suma ← 0
PARA fila DESDE 0 HASTA filas(m) - 1
    PARA columna DESDE 0 HASTA columnas(m) - 1
        suma ← suma + m[fila, columna]
    FIN PARA
FIN PARA
ESCRIBIR suma
```

El resultado es 28. Los elementos de una matriz rectangular pueden almacenarse contiguamente por filas o por columnas. Con índices desde cero, elementos de tamaño s y base B, la dirección de m[i,j] en orden por filas es B + (i × c + j) × s. En orden por columnas es B + (j × f + i) × s. Un array de arrays puede tener filas de distinta longitud y una organización de memoria diferente.

Para la matriz anterior, con base simbólica 1.000 y elementos de 4 bytes, m[1,2] comienza en 1.020 en ambos órdenes porque es el último elemento. Para m[0,1], la dirección es 1.004 en orden por filas y 1.008 en orden por columnas.

### 8.5. Búsqueda secuencial

<mark>La ordenación reorganiza los elementos según un criterio, sin perder ni añadir valores.</mark>

<mark>La búsqueda secuencial examina posiciones hasta encontrar el objetivo o agotar el vector. No exige orden previo.</mark>

```text
FUNCIÓN buscar(v, objetivo)
    PARA i DESDE 0 HASTA longitud(v) - 1
        SI v[i] = objetivo
            DEVOLVER i
        FIN SI
    FIN PARA
    DEVOLVER -1
FIN FUNCIÓN
```

Para v = [8, 3, 11, 3, 6], buscar(v,3) devuelve 1, no 3: devuelve la primera posición encontrada. Buscar 10 devuelve −1 después de cinco comparaciones. Para un vector vacío retorna −1 sin acceder a ninguna posición.

### 8.6. Búsqueda binaria

<mark>En este ejemplo, la búsqueda binaria exige un vector ordenado de forma ascendente. En general, el método de búsqueda debe utilizar el mismo criterio con el que se ordenó el vector.</mark> Mantiene un intervalo de índices en el que todavía puede encontrarse el objetivo y elimina aproximadamente la mitad en cada iteración.

```text
FUNCIÓN buscar_binaria(v, objetivo)
    izquierda ← 0
    derecha ← longitud(v) - 1
    MIENTRAS izquierda ≤ derecha
        medio ← izquierda + (derecha - izquierda) DIV 2
        SI v[medio] = objetivo
            DEVOLVER medio
        SINO SI v[medio] < objetivo
            izquierda ← medio + 1
        SINO
            derecha ← medio - 1
        FIN SI
    FIN MIENTRAS
    DEVOLVER -1
FIN FUNCIÓN
```

**Reducción del intervalo de búsqueda**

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
    A(["Inicio"]) --> B["izquierda ← 0; derecha ← n - 1"]
    B --> C{"¿izquierda ≤ derecha?"}
    C -->|Sí| D["Calcular medio"]
    D --> E{"¿v[medio] = objetivo?"}
    E -->|Sí| F["DEVOLVER medio"]
    E -->|No| G{"¿v[medio] menor que objetivo?"}
    G -->|Sí| H["izquierda ← medio + 1"]
    G -->|No| I["derecha ← medio - 1"]
    H --> C
    I --> C
    C -->|No| J["DEVOLVER -1"]
    F --> K(["Fin"])
    J --> K
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,K principal;
    class C,E,G categoria;
    class B,D,F,H,I,J detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Vector ordenado: [2, 5, 8, 11, 14, 17, 20]. Objetivo: 14.

| izquierda | derecha | medio | v[medio] | Decisión |
| --- | --- | --- | --- | --- |
| 0 | 6 | 3 | 11 | Continuar a derecha. |
| 4 | 6 | 5 | 17 | Continuar a izquierda. |
| 4 | 4 | 4 | 14 | Retornar 4. |

El cálculo del índice medio evita sumar directamente dos índices grandes. Si existen duplicados, el algoritmo devuelve una posición que contiene el objetivo, no necesariamente la primera. <mark>La búsqueda binaria tiene coste temporal O(log n) en el peor caso para n ≥ 2, frente a O(n) de la búsqueda secuencial.</mark>

<mark>En Java, `Arrays.binarySearch` devuelve un índice de la clave si la encuentra. Si hay varias coincidencias, puede devolver cualquiera de ellas. Si la clave falta, devuelve `-(puntoDeInsercion) - 1`.</mark> En un vector ascendente, el punto de inserción es el índice del primer elemento mayor que la clave o la longitud del vector si todos son menores. Por ejemplo, buscar 3 en `[2, 4, 6]` da `-2` porque su punto de inserción sería 1. El código de búsqueda del ejemplo usa `-1` para cualquier ausencia.

### 8.7. Elección de un algoritmo de búsqueda

| Búsqueda | Cuándo se aplica | Tiempo en el peor caso |
| --- | --- | --- |
| <mark>Secuencial</mark> | <mark>Se recorren elementos sin exigir orden.</mark> | <mark>O(n).</mark> |
| <mark>Binaria iterativa</mark> | <mark>Los datos están ordenados y se accede por índice.</mark> | <mark>O(log n).</mark> |
| <mark>Interpolación iterativa</mark> | <mark>Las claves son numéricas y están ordenadas. Estima la posición a partir del valor buscado y de los extremos del intervalo, en vez de elegir siempre el centro.</mark> | <mark>O(n).</mark> |

<mark>Con una única búsqueda en datos desordenados puede ser mejor recorrerlos que ordenarlos primero. Si las búsquedas se repiten, preparar una estructura que facilite el acceso puede compensar su coste inicial.</mark>

### 8.8. Algoritmos de ordenación

Ordenar permite organizar elementos conforme a una relación de orden. En los algoritmos siguientes, los valores se ordenan de menor a mayor. Un <mark>algoritmo estable conserva el orden relativo de los elementos con la misma clave</mark>. Una <mark>ordenación in situ reorganiza el vector original sin una copia completa de los datos</mark>; debe <mark>contabilizarse por separado la memoria de la pila cuando se utiliza recursividad</mark>.

#### 8.8.1. Ordenación por burbuja

```text
PROCEDIMIENTO burbuja(REF v)
    n ← longitud(v)
    PARA pasada DESDE 0 HASTA n - 2
        PARA j DESDE 0 HASTA n - 2 - pasada
            SI v[j] > v[j + 1]
                auxiliar ← v[j]
                v[j] ← v[j + 1]
                v[j + 1] ← auxiliar
            FIN SI
        FIN PARA
    FIN PARA
FIN PROCEDIMIENTO
```

Vector inicial: [5, 2, 4, 1].

| Momento | Vector |
| --- | --- |
| Inicial | [5, 2, 4, 1] |
| Pasada 0, comparación 0 | [2, 5, 4, 1] |
| Pasada 0, comparación 1 | [2, 4, 5, 1] |
| Pasada 0, comparación 2 | [2, 4, 1, 5] |
| Pasada 1, comparación 0 | [2, 4, 1, 5] |
| Pasada 1, comparación 1 | [2, 1, 4, 5] |
| Pasada 2, comparación 0 | [1, 2, 4, 5] |

Después de cada pasada, el mayor elemento de la parte no ordenada queda en su posición final. La versión mostrada realiza n(n − 1)/2 comparaciones, incluso si el vector ya está ordenado. La variante optimizada termina cuando una pasada completa no realiza intercambios.

#### 8.8.2. Selección e inserción

La selección busca el menor elemento de la parte todavía no ordenada y lo intercambia con su primera posición. La inserción toma el siguiente elemento y desplaza hacia la derecha los elementos mayores del prefijo ya ordenado.

```text
PROCEDIMIENTO seleccion(REF v)
    n ← longitud(v)
    PARA i DESDE 0 HASTA n - 2
        menor ← i
        PARA j DESDE i + 1 HASTA n - 1
            SI v[j] < v[menor]
                menor ← j
            FIN SI
        FIN PARA
        auxiliar ← v[i]
        v[i] ← v[menor]
        v[menor] ← auxiliar
    FIN PARA
FIN PROCEDIMIENTO

PROCEDIMIENTO insercion(REF v)
    PARA i DESDE 1 HASTA longitud(v) - 1
        valor ← v[i]
        j ← i - 1
        MIENTRAS j ≥ 0 Y v[j] > valor
            v[j + 1] ← v[j]
            j ← j - 1
        FIN MIENTRAS
        v[j + 1] ← valor
    FIN PARA
FIN PROCEDIMIENTO
```

| Estado | Selección | Inserción |
| --- | --- | --- |
| Inicial | [5, 2, 4, 1] | [5, 2, 4, 1] |
| Primera pasada | [1, 2, 4, 5] | [2, 5, 4, 1] |
| Segunda pasada | [1, 2, 4, 5] | [2, 4, 5, 1] |
| Tercera pasada | [1, 2, 4, 5] | [1, 2, 4, 5] |

Selección realiza n(n − 1)/2 comparaciones incluso sobre un vector ordenado. Inserción realiza O(n) operaciones en el mejor caso de un vector ya ordenado y O(n²) en el peor caso, por ejemplo en orden inverso. El cortocircuito de Y evita acceder a v[−1] en el pseudocódigo de inserción.

#### 8.8.3. Ordenación por mezcla y rápida

<mark>Merge sort (ordenación por mezcla) utiliza división y conquista: divide un vector en mitades, ordena recursivamente cada mitad y mezcla las dos secuencias ordenadas.</mark>

Ejemplo: [5, 2, 4, 1] → [5, 2] y [4, 1] → [2, 5] y [1, 4] → [1, 2, 4, 5].

Cada nivel de mezcla procesa n elementos y la altura de división es O(log n). En la implementación habitual con arrays, el tiempo es O(n log n) en todos los casos y el espacio auxiliar O(n). Es estable si al empatar se toma primero el elemento de la mitad izquierda.

[Quicksort](../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación) es un ejemplo de ordenación recursiva. El tamaño de las particiones determina la profundidad de las llamadas y el consumo de pila.

#### 8.8.4. Comparación de complejidades de ordenación

| Algoritmo habitual | Peor tiempo | ¿Estable? |
| --- | --- | --- |
| <mark>Burbuja, selección e inserción</mark> | <mark>O(n²)</mark> | <mark>Burbuja e inserción sí; selección no.</mark> |
| <mark>Ordenación por mezcla (merge sort)</mark> | <mark>O(n log n)</mark> | <mark>Sí.</mark> |
| <mark>Ordenación rápida (quicksort clásico)</mark> | <mark>O(n²)</mark> | <mark>No.</mark> |
| <mark>Heapsort</mark> | <mark>O(n log n)</mark> | <mark>No.</mark> |

<mark>Una ordenación es <u>estable</u> si conserva el orden original de elementos con la misma clave.</mark> Por ejemplo, si el registro A estaba antes que B y ambos tienen la misma nota, A debe seguir antes que B. Burbuja e inserción mantienen ese orden si no mueven claves iguales entre sí; mezcla debe tomar primero el elemento de la izquierda cuando hay empate. En quicksort, una partición equilibrada reduce el coste a O(n log n); un pivote que separa repetidamente un solo elemento produce el peor caso.

| Lenguaje | Operaciones de búsqueda y ordenación |
| --- | --- |
| <mark>Java</mark> | <mark>`Arrays.sort(array)` ordena el vector. `Arrays.binarySearch(array, clave)` exige que esté ordenado según el mismo criterio.</mark> |
| <mark>C++17</mark> | <mark>`<algorithm>`: `std::sort` ordena sin garantizar estabilidad; `std::stable_sort` conserva el orden relativo de equivalentes.</mark> |
| <mark>Python</mark> | <mark>sorted(iterable) devuelve una lista nueva ordenada; list.sort() modifica la lista; ambas son estables.</mark> |

## 9. Registros y estructuras de datos

### 9.1. Registro: campos, tipos y acceso

<mark>Un <u>registro</u> agrupa varios campos con nombre que describen una misma entidad o dato compuesto. Cada campo tiene su propio tipo. A diferencia del vector, cuyos elementos se identifican por índices y comparten tipo, el registro permite campos heterogéneos identificados por nombre.</mark>

```text
TIPO Expediente = REGISTRO
    codigo: CADENA
    prioridad: ENTERO
    resuelto: BOOLEANO
FIN REGISTRO

e: Expediente
e.codigo ← "E101"
e.prioridad ← 2
e.resuelto ← FALSO
```

| Campo | Tipo | Valor |
| --- | --- | --- |
| codigo | Cadena | E101 |
| prioridad | Entero | 2 |
| resuelto | Booleano | Falso |

La expresión e.prioridad accede al campo prioridad del registro e. Una asignación a ese campo no altera los demás. La disposición física de un registro puede incluir relleno por alineación y referencias; el tamaño total no siempre es la suma exacta de los tamaños de sus campos.

<mark>En C11, `struct` agrupa campos que pueden coexistir; `union` permite que distintos miembros compartan la misma zona de memoria, y `enum` declara constantes enumeradas.</mark> El operador `.` accede a campos de un `struct` y `->` a campos a través de un puntero. Ejemplo: `struct Alumno { int id; float nota; };`. C# también permite tipos struct.

### 9.2. Vectores de registros

<mark>Un vector de registros permite almacenar varios elementos con la misma estructura, por ejemplo los expedientes de un órgano.</mark>

| Índice | codigo | prioridad | resuelto |
| --- | --- | --- | --- |
| 0 | E101 | 2 | Falso |
| 1 | E102 | 1 | Verdadero |
| 2 | E103 | 3 | Falso |
| 3 | E104 | 2 | Falso |

La expresión expedientes[2].prioridad devuelve 3. Se selecciona primero el elemento del vector y después su campo.

```text
FUNCIÓN contar_pendientes(expedientes)
    cantidad ← 0
    PARA CADA e EN expedientes
        SI NO e.resuelto
            cantidad ← cantidad + 1
        FIN SI
    FIN PARA
    DEVOLVER cantidad
FIN FUNCIÓN
```

El resultado es 3. PARA CADA recorre cada elemento una vez, sin necesidad de manejar sus índices. En este ejemplo se utiliza únicamente para lectura.

### 9.3. Registros anidados y tipos abstractos de datos

<mark>Un registro puede incluir otros registros o vectores. Por ejemplo, un expediente puede contener un campo fecha con día, mes y año; la expresión `e.fecha.mes` identifica el mes del registro anidado.</mark>

Un <u>tipo abstracto de datos</u> (TAD) especifica valores, operaciones y comportamiento sin imponer su representación. Por ejemplo, una pila puede implementarse con un vector o con nodos enlazados.

Un diccionario puede implementarse mediante una tabla hash o un árbol de búsqueda. Un conjunto almacena elementos sin duplicados según el criterio de igualdad establecido; un multiconjunto admite repeticiones. Un mapa o diccionario asocia claves únicas con valores, en lugar de identificar posiciones mediante índices.

<mark>En un diccionario de Python, la indexación mediante una clave ausente lanza `KeyError`. El método `get` devuelve `None` si la clave falta y no se indica otro valor por defecto.</mark>

| Biblioteca | Colecciones |
| --- | --- |
| <mark>C++17</mark> | <mark>`std::list` (`<list>`): lista doblemente enlazada; `std::vector`: array dinámico.</mark> |
| <mark>Java</mark> | <mark>java.util: Arrays, Collections, Scanner, ArrayList, LinkedList, HashMap.</mark> |
| <mark>.NET</mark> | <mark>`System.Collections.Generic`: `List<T>`, `Dictionary<TKey,TValue>`, `Queue<T>`, `Stack<T>`.</mark> |
| <mark>Python</mark> | <mark>dict: clave-valor; collections.deque: cola de doble extremo; collections.Counter: recuento de elementos.</mark> |

### 9.4. Listas secuenciales y enlazadas

#### 9.4.1. Listas secuenciales y arrays dinámicos

Una <u>lista</u> es una colección ordenada de elementos, cuya posición puede cambiar al insertar o eliminar datos. El orden de las posiciones no implica que los valores estén ordenados por magnitud. Una lista puede admitir elementos repetidos.

<mark>Una lista secuencial basada en un array dinámico conserva sus elementos en posiciones contiguas. Se distinguen la longitud lógica (elementos utilizados) y la capacidad (posiciones reservadas). Cuando la capacidad se agota, puede reservarse un array mayor y copiar los elementos.</mark>

| Operación sobre array dinámico | Coste temporal |
| --- | --- |
| <mark>Acceso por índice</mark> | <mark>O(1).</mark> |
| <mark>Buscar un valor sin orden previo</mark> | <mark>O(n), peor caso.</mark> |
| <mark>Añadir al final</mark> | <mark>O(1) amortizado con crecimiento geométrico; O(n) si requiere copia.</mark> |
| <mark>Insertar o eliminar en posición intermedia</mark> | <mark>O(n), peor caso por desplazamientos.</mark> |

El crecimiento geométrico permite añadir al final en O(1) amortizado, aunque una ampliación aislada exige copiar los elementos.

#### 9.4.2. Lista simplemente enlazada

Una lista simplemente enlazada se compone de nodos que contienen un dato y una referencia al siguiente nodo. La cabeza identifica el primer nodo; el último contiene una referencia nula. La lista vacía tiene cabeza nula.

**Lista simplemente enlazada**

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
flowchart LR
    H["Cabeza"] --> A["8 · sig"]
    A --> B["3 · sig"]
    B --> C["6 · sig"]
    C --> N["NULO"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class H principal;
    class A,B,C categoria;
    class N detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Los nodos no tienen por qué ocupar posiciones contiguas de memoria. El acceso al elemento de índice i exige seguir i enlaces desde la cabeza. NULO indica ausencia de referencia; nuevo_nodo crea un nodo con dato y enlace siguiente inicializados.

```text
TIPO Nodo = REGISTRO
    dato: ENTERO
    siguiente: REFERENCIA A Nodo
FIN REGISTRO

PROCEDIMIENTO insertar_cabeza(REF cabeza, valor)
    nuevo ← nuevo_nodo(valor, cabeza)
    cabeza ← nuevo
FIN PROCEDIMIENTO

FUNCIÓN buscar_lista(cabeza, objetivo)
    actual ← cabeza
    MIENTRAS actual ≠ NULO
        SI actual.dato = objetivo
            DEVOLVER actual
        FIN SI
        actual ← actual.siguiente
    FIN MIENTRAS
    DEVOLVER NULO
FIN FUNCIÓN
```

Insertar 5 en cabeza de [8, 3, 6] obtiene [5, 8, 3, 6]. Solo se modifican las referencias necesarias: no se desplazan los nodos anteriores. Buscar 6 sigue sucesivamente las referencias hasta el último nodo; buscar 7 termina en NULO.

Para insertar un nodo después de otro ya localizado, primero se asigna al nuevo nodo la referencia siguiente del nodo anterior y después se enlaza el anterior con el nuevo. Alterar el orden sin conservar la referencia original puede perder el acceso al resto de la lista.

| Operación | Coste en una lista simple |
| --- | --- |
| <mark>Leer el primer nodo</mark> | <mark>O(1).</mark> |
| <mark>Acceder por índice o buscar valor</mark> | <mark>O(n), peor caso.</mark> |
| <mark>Insertar o extraer en cabeza</mark> | <mark>O(1).</mark> |
| <mark>Insertar después de un nodo conocido</mark> | <mark>O(1).</mark> |
| <mark>Eliminar un nodo con su predecesor conocido</mark> | <mark>O(1).</mark> |
| <mark>Localizar el predecesor</mark> | <mark>O(n), peor caso.</mark> |

#### 9.4.3. Listas dobles y circulares

En una lista doblemente enlazada, cada nodo contiene referencias al anterior y al siguiente. Se puede recorrer en ambos sentidos. Si ya se dispone del nodo, eliminarlo requiere modificar un número constante de enlaces, incluidos los de cabeza o cola si procede.

**Lista doblemente enlazada**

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
flowchart LR
    H["Cabeza"] --> A["8"]
    A -->|siguiente| B["3"]
    B -->|siguiente| C["6"]
    B -->|anterior| A
    C -->|anterior| B
    T["Cola"] --> C
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class H,T principal;
    class A,B,C categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El anterior de la cabeza y el siguiente de la cola son NULO. Una lista circular, simple o doble, enlaza el último nodo con el primero; en una circular doble, el anterior del primero también es el último. Si no está vacía, el recorrido debe detenerse al regresar al nodo inicial, no al encontrar una referencia nula.

| Tipo | Ventaja | Limitación |
| --- | --- | --- |
| <mark>Simple</mark> | <mark>Menor coste de almacenamiento por nodo.</mark> | <mark>No permite retroceder directamente.</mark> |
| <mark>Doble</mark> | <mark>Recorrido bidireccional y eliminación con nodo conocido.</mark> | <mark>Requiere dos enlaces por nodo.</mark> |
| <mark>Circular</mark> | <mark>Permite recorridos cíclicos.</mark> | <mark>Necesita una condición de terminación específica.</mark> |

### 9.5. Pilas: LIFO

<mark>Una <u>pila</u> (stack) sigue la disciplina LIFO (Last In, First Out): último en entrar, primero en salir. Las inserciones y extracciones se realizan por el mismo extremo, la cima o tope.</mark>

**Organización de una pila tras insertar A, B y C**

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
    P["PUSH: insertar"] --> C["C · cima"]
    C --> Q["POP: extraer"]
    C --- B["B"]
    B --- A["A · fondo"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class C principal;
    class P,Q categoria;
    class A,B detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Operación | Función |
| --- | --- |
| <mark>PUSH</mark> | <mark>Inserta en la cima.</mark> |
| <mark>POP</mark> | <mark>Extrae y devuelve el elemento de la cima.</mark> |
| <mark>PEEK o TOP</mark> | <mark>Consulta la cima sin extraerla.</mark> |
| <mark>IS_EMPTY</mark> | <mark>Comprueba si está vacía.</mark> |

| Operación | Pila de fondo a cima | Resultado |
| --- | --- | --- |
| PUSH(A) | A | — |
| PUSH(B) | A, B | — |
| PUSH(C) | A, B, C | — |
| POP | A, B | C |
| PEEK | A, B | B |
| POP | A | B |

En una pila basada en un array de capacidad fija, el índice cima vale −1 cuando está vacía. El desbordamiento aparece si se intenta insertar cuando no queda capacidad; el subdesbordamiento, si se intenta extraer de una pila vacía. La condición de error se comprueba antes de modificar la estructura.

```text
PROCEDIMIENTO apilar(REF v, REF cima, valor)
    SI cima = capacidad(v) - 1
        ERROR "Pila llena"
    FIN SI
    cima ← cima + 1
    v[cima] ← valor
FIN PROCEDIMIENTO

FUNCIÓN desapilar(REF v, REF cima)
    SI cima = -1
        ERROR "Pila vacía"
    FIN SI
    valor ← v[cima]
    cima ← cima - 1
    DEVOLVER valor
FIN FUNCIÓN
```

PUSH y POP cuestan O(1) en una pila de capacidad fija o enlazada, bajo el modelo habitual de coste constante por asignación y reserva de nodo. Con array dinámico, PUSH puede ser O(n) en una ampliación, aunque O(1) amortizado con crecimiento geométrico. Sus aplicaciones incluyen la pila de llamadas, deshacer operaciones, comprobar paréntesis y recorridos en profundidad.

### 9.6. Colas: FIFO, colas circulares y variantes

#### 9.6.1. Cola ordinaria

<mark>Una <u>cola</u> (queue) sigue la disciplina FIFO (First In, First Out): primero en entrar, primero en salir. La inserción se realiza al final y la extracción en el frente.</mark>

**Organización de una cola**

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
flowchart LR
    I["ENQUEUE: entrada"] --> C["C · final"]
    C --- B["B"]
    B --- A["A · frente"]
    A --> O["DEQUEUE: salida"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class I,O categoria;
    class B,C detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Operación | Función |
| --- | --- |
| <mark>ENQUEUE</mark> | <mark>Añade al final.</mark> |
| <mark>DEQUEUE</mark> | <mark>Extrae y devuelve el elemento del frente.</mark> |
| <mark>FRONT o PEEK</mark> | <mark>Consulta el frente sin extraer.</mark> |
| <mark>IS_EMPTY</mark> | <mark>Comprueba si está vacía.</mark> |

| Operación | Cola del frente al final | Resultado |
| --- | --- | --- |
| ENQUEUE(A) | A | — |
| ENQUEUE(B) | A, B | — |
| ENQUEUE(C) | A, B, C | — |
| DEQUEUE | B, C | A |
| FRONT | B, C | B |
| DEQUEUE | C | B |

La cola se utiliza en sistemas de espera, buffers y recorridos en anchura. En una lista enlazada con referencias a frente y final, la inserción y la extracción cuestan O(1). Si se implementa extrayendo la primera posición de un array y desplazando todo el contenido, la extracción cuesta O(n).

#### 9.6.2. Cola circular

Una cola circular sobre un array reutiliza las posiciones liberadas sin desplazar elementos. Se mantiene frente, que identifica el primer elemento, final, que identifica la siguiente posición de inserción, y cantidad, que permite distinguir lleno de vacío incluso cuando frente = final.

Sea una capacidad fija de 4 posiciones, con frente = 0, final = 0 y cantidad = 0 inicialmente. La siguiente posición se calcula mediante (índice + 1) MOD 4.

| Operación | 0 | 1 | 2 | 3 | frente | final | cantidad |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Encolar A | A | — | — | — | 0 | 1 | 1 |
| Encolar B | A | B | — | — | 0 | 2 | 2 |
| Encolar C | A | B | C | — | 0 | 3 | 3 |
| Desencolar A | — | B | C | — | 1 | 3 | 2 |
| Encolar D | — | B | C | D | 1 | 0 | 3 |
| Encolar E | E | B | C | D | 1 | 1 | 4 |

El orden lógico final es B, C, D, E, aunque E ocupe la primera posición física. Los guiones representan posiciones no válidas; no es imprescindible borrar físicamente su contenido.

```text
PROCEDIMIENTO encolar(REF q, REF final, REF cantidad, valor)
    SI cantidad = capacidad(q)
        ERROR "Cola llena"
    FIN SI
    q[final] ← valor
    final ← (final + 1) MOD capacidad(q)
    cantidad ← cantidad + 1
FIN PROCEDIMIENTO

FUNCIÓN desencolar(REF q, REF frente, REF cantidad)
    SI cantidad = 0
        ERROR "Cola vacía"
    FIN SI
    valor ← q[frente]
    frente ← (frente + 1) MOD capacidad(q)
    cantidad ← cantidad - 1
    DEVOLVER valor
FIN FUNCIÓN
```

La capacidad debe ser mayor que cero. Ambas operaciones cuestan O(1) y el almacenamiento reservado es O(capacidad).

#### 9.6.3. Deque y cola de prioridad

| Estructura | Criterio de extracción |
| --- | --- |
| <mark>Pila</mark> | <mark>LIFO, por orden inverso de inserción.</mark> |
| <mark>Cola</mark> | <mark>FIFO, por orden de inserción.</mark> |
| <mark>Deque (double-ended queue)</mark> | <mark>Permite insertar y extraer por ambos extremos.</mark> |
| <mark>Cola de prioridad</mark> | <mark>Extrae el elemento de mayor prioridad según un criterio definido.</mark> |

Una cola de prioridad no es necesariamente FIFO. El desempate entre prioridades iguales depende de su implementación. Puede construirse mediante un montículo binario (heap), con consulta del elemento prioritario O(1) e inserción y extracción O(log n) en el peor caso, sin contar posibles ampliaciones del array.

### 9.7. Árboles, búsqueda y recorridos

#### 9.7.1. Conceptos

<mark>Un <u>árbol</u> es una estructura jerárquica de nodos conectados mediante relaciones padre-hijo. Un árbol enraizado tiene un nodo raíz; cada nodo salvo la raíz tiene un único padre.</mark> Una hoja carece de hijos. Un árbol binario admite como máximo dos hijos por nodo, distinguidos como izquierdo y derecho. La profundidad de un nodo es el número de aristas desde la raíz; la altura de un árbol no vacío es la profundidad máxima.

Un árbol binario de búsqueda (ABB, Binary Search Tree o BST) organiza claves de forma que, para claves distintas, las del subárbol izquierdo son menores que la del nodo y las del derecho son mayores.

**Árbol binario de búsqueda**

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
    A["8"] -->|izq.| B["3"]
    A -->|der.| C["12"]
    B -->|izq.| D["1"]
    B -->|der.| E["5"]
    C -->|izq.| F["10"]
    C -->|der.| G["14"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

La raíz es 8; las hojas son 1, 5, 10 y 14; la altura es 2. Para buscar 10 se compara primero con 8, se avanza a la derecha hasta 12 y después a la izquierda hasta 10.

```text
FUNCIÓN buscar_arbol(raiz, objetivo)
    actual ← raiz
    MIENTRAS actual ≠ NULO
        SI objetivo = actual.clave
            DEVOLVER actual
        SINO SI objetivo < actual.clave
            actual ← actual.izquierdo
        SINO
            actual ← actual.derecho
        FIN SI
    FIN MIENTRAS
    DEVOLVER NULO
FIN FUNCIÓN
```

<mark>En un árbol de altura h, la búsqueda cuesta O(h + 1) en el peor caso.</mark> En un árbol equilibrado con n nodos es O(log n) para n ≥ 2; un árbol degenerado en cadena puede alcanzar O(n). Los árboles AVL y rojinegros mantienen altura logarítmica mediante reglas de equilibrado. Los árboles B y B+ utilizan nodos con varias claves e hijos, especialmente útiles para almacenamiento por bloques e índices de bases de datos.

#### 9.7.2. Recorridos en profundidad y anchura

| Recorrido | Orden de visita | Resultado en el árbol anterior |
| --- | --- | --- |
| <mark>Preorden</mark> | <mark>Raíz, izquierda, derecha.</mark> | <mark>8, 3, 1, 5, 12, 10, 14</mark> |
| <mark>Inorden</mark> | <mark>Izquierda, raíz, derecha.</mark> | <mark>1, 3, 5, 8, 10, 12, 14</mark> |
| <mark>Postorden</mark> | <mark>Izquierda, derecha, raíz.</mark> | <mark>1, 5, 3, 10, 14, 12, 8</mark> |
| <mark>Por niveles</mark> | <mark>Raíz y niveles de izquierda a derecha.</mark> | <mark>8, 3, 12, 1, 5, 10, 14</mark> |

El inorden de un ABB con claves distintas produce las claves en orden estrictamente ascendente. Los tres primeros son recorridos en profundidad (DFS, Depth-First Search), que pueden implementarse mediante recursividad o una pila. <mark>El recorrido por niveles es un recorrido en anchura (BFS, Breadth-First Search) y utiliza una cola FIFO.</mark>

```text
PROCEDIMIENTO inorden(nodo)
    SI nodo ≠ NULO
        inorden(nodo.izquierdo)
        ESCRIBIR nodo.clave
        inorden(nodo.derecho)
    FIN SI
FIN PROCEDIMIENTO

PROCEDIMIENTO por_niveles(raiz)
    SI raiz ≠ NULO
        q ← cola_vacía()
        ENQUEUE(q, raiz)
        MIENTRAS NO IS_EMPTY(q)
            nodo ← DEQUEUE(q)
            ESCRIBIR nodo.clave
            SI nodo.izquierdo ≠ NULO
                ENQUEUE(q, nodo.izquierdo)
            FIN SI
            SI nodo.derecho ≠ NULO
                ENQUEUE(q, nodo.derecho)
            FIN SI
        FIN MIENTRAS
    FIN SI
FIN PROCEDIMIENTO
```

Cada recorrido visita los n nodos una vez, por lo que tarda O(n). El espacio auxiliar del DFS recursivo es O(h + 1); el BFS utiliza O(w), donde w es la anchura máxima del árbol, pudiendo alcanzar O(n).

### 9.8. Grafos y algoritmos de recorrido

<mark>Un <u>grafo</u> consta de vértices y aristas que representan relaciones. Puede ser dirigido o no dirigido, ponderado o no ponderado. A diferencia de un árbol, puede contener ciclos y componentes desconectados.</mark>

**Grafo no dirigido de cinco vértices**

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
    A["A"] --- B["B"]
    A --- C["C"]
    B --- D["D"]
    C --- D
    D --- E["E"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Una matriz de adyacencia indica si dos vértices están conectados, con una fila y una columna por vértice. Una lista de adyacencia guarda junto a cada vértice solo sus vecinos.

| Vértice | Vecinos en orden alfabético |
| --- | --- |
| A | B, C |
| B | A, D |
| C | A, D |
| D | B, C, E |
| E | D |

El recorrido BFS visita primero los vértices situados a menor distancia en número de aristas. El recorrido DFS explora una rama antes de retroceder. Para evitar ciclos se marca cada vértice como visitado.

```text
PROCEDIMIENTO bfs(grafo, origen)
    visitados ← conjunto_vacío()
    q ← cola_vacía()
    añadir(visitados, origen)
    ENQUEUE(q, origen)
    MIENTRAS NO IS_EMPTY(q)
        u ← DEQUEUE(q)
        ESCRIBIR u
        PARA CADA v EN vecinos(grafo, u)
            SI v NO PERTENECE A visitados
                añadir(visitados, v)
                ENQUEUE(q, v)
            FIN SI
        FIN PARA
    FIN MIENTRAS
FIN PROCEDIMIENTO

PROCEDIMIENTO dfs(grafo, u, REF visitados)
    añadir(visitados, u)
    ESCRIBIR u
    PARA CADA v EN vecinos(grafo, u)
        SI v NO PERTENECE A visitados
            dfs(grafo, v, visitados)
        FIN SI
    FIN PARA
FIN PROCEDIMIENTO
```

En DFS se comienza con el conjunto visitados vacío. Ambos algoritmos presuponen que su vértice inicial pertenece al grafo; las operaciones de conjunto y de cola representan las operaciones del TAD correspondiente. Para el ejemplo, con vecinos en orden alfabético, BFS desde A muestra A, B, C, D, E; DFS desde A muestra A, B, D, C, E. Los órdenes pueden variar con el orden de los vecinos.

| Paso BFS | Vértice extraído | Cola después de procesarlo |
| --- | --- | --- |
| Inicial | — | A |
| 1 | A | B, C |
| 2 | B | C, D |
| 3 | C | D |
| 4 | D | E |
| 5 | E | Vacía |

Desde un origen solo se visitan los vértices a los que se puede llegar. Si se quiere recorrer todo un grafo desconectado, hay que arrancar otra búsqueda en los vértices que queden sin visitar. BFS encuentra caminos con el mínimo número de aristas; si cada conexión tiene un coste distinto, ese mínimo no garantiza el menor coste. DFS permite explorar ramas y estudiar si hay ciclos.

### 9.9. Tablas hash y búsqueda por clave

<mark>Una <u>tabla hash</u> asocia una clave con una posición mediante una función hash. Si claves diferentes producen la misma posición, ocurre una colisión. La función no garantiza que todas las claves tengan índices distintos.</mark>

Ejemplo con cinco cubetas e índice h(k) = k MOD 5. Las claves 12 y 17 tienen índice 2; la clave 8 tiene índice 3.

**Resolución de colisiones mediante encadenamiento**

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
    H["h(k) = k MOD 5"] --> A["0: vacía"]
    H --> B["1: vacía"]
    H --> C["2"]
    H --> D["3"]
    H --> E["4: vacía"]
    C --> F["12"]
    F --> G["17"]
    D --> I["8"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class H principal;
    class A,B,C,D,E categoria;
    class F,G,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

En encadenamiento separado, cada cubeta contiene una colección de las claves asignadas a ella. Buscar 17 calcula primero el índice 2 y recorre la cadena hasta encontrarlo. En direccionamiento abierto se buscan posiciones alternativas dentro del propio array, por ejemplo mediante sondeo lineal.

El factor de carga es la proporción entre elementos y cubetas. Si las claves se reparten bien y la tabla no se satura, buscar, insertar o borrar tiene coste esperado constante. Si todas las claves acaban en la misma cadena, buscar puede exigir recorrerlas todas. Al ampliar la tabla se redistribuyen las claves.

Las tablas hash son apropiadas para búsquedas exactas por clave; no proporcionan necesariamente un orden de claves ni permiten realizar eficientemente consultas por intervalo.

### 9.10. Comparación de estructuras y costes

<mark>Los costes siguientes son temporales, para n elementos, con operaciones elementales de coste constante. Salvo indicación expresa, se indica el peor caso. En las estructuras enlazadas, conocer un nodo no implica que se conozca su posición ni su predecesor.</mark>

| Estructura | Acceso o búsqueda | Inserción | Eliminación |
| --- | --- | --- | --- |
| <mark>Array no ordenado</mark> | <mark>Índice O(1); valor O(n).</mark> | <mark>Intermedia O(n).</mark> | <mark>Intermedia O(n).</mark> |
| <mark>Array dinámico</mark> | <mark>Índice O(1); valor O(n).</mark> | <mark>Final O(1) amortizado.</mark> | <mark>Final O(1), sin reducción de capacidad.</mark> |
| <mark>Lista simple</mark> | <mark>Valor o índice O(n).</mark> | <mark>Cabeza O(1).</mark> | <mark>Cabeza O(1).</mark> |
| <mark>Lista doble</mark> | <mark>Valor o índice O(n).</mark> | <mark>Con nodo conocido O(1).</mark> | <mark>Con nodo conocido O(1).</mark> |
| <mark>Pila</mark> | <mark>Cima O(1).</mark> | <mark>PUSH O(1).</mark> | <mark>POP O(1).</mark> |
| <mark>Cola circular fija</mark> | <mark>Frente O(1).</mark> | <mark>ENQUEUE O(1).</mark> | <mark>DEQUEUE O(1).</mark> |
| <mark>ABB equilibrado</mark> | <mark>Clave O(log n).</mark> | <mark>O(log n).</mark> | <mark>O(log n).</mark> |
| <mark>Montículo binario</mark> | <mark>Prioritario O(1).</mark> | <mark>O(log n).</mark> | <mark>Prioritario O(log n).</mark> |
| <mark>Tabla hash</mark> | <mark>Clave O(1) esperado; O(n) peor.</mark> | <mark>O(1) esperado; O(n) peor.</mark> | <mark>O(1) esperado; O(n) peor.</mark> |

La búsqueda de un valor arbitrario en una pila, cola o montículo no tiene necesariamente el coste de consultar su extremo o elemento prioritario. En pilas y montículos basados en arrays dinámicos deben considerarse además los costes de redimensionamiento.

## 10. Estructura de un programa y resolución de problemas

### 10.1. Organización general de un programa

<mark>Un programa estructurado distingue la definición de constantes y tipos, la declaración de datos, los subprogramas y el punto de entrada. El orden exacto depende del lenguaje y su sistema de módulos.</mark>

El programa principal coordina las operaciones. Las funciones encapsulan cálculos y los procedimientos pueden realizar operaciones como leer o mostrar datos. Las declaraciones y módulos determinan las dependencias entre partes.

**Bibliotecas estándar y gestión de memoria**

| Lenguaje / cabecera | Elementos y finalidad |
| --- | --- |
| <mark>C11 `<stdio.h>`</mark> | <mark>printf y scanf: salida y entrada formateadas.</mark> |
| <mark>C11 `<stdlib.h>`</mark> | <mark>malloc: reserva sin inicializar; calloc: reserva con bytes a cero; realloc: cambia el tamaño de un bloque; free: libera; strtol: conversión.</mark> |
| <mark>C11 `<string.h>`</mark> | <mark>strlen: longitud sin terminador nulo; strcmp: comparación lexicográfica según valores de caracteres sin signo; memcpy: copia sin solapamiento; memmove: admite solapamiento.</mark> |
| <mark>C11 `<math.h>`, `<limits.h>`</mark> | <mark>sqrt: raíz cuadrada; INT_MAX: máximo de int.</mark> |
| <mark>C++17 `<iostream>`, `<memory>`</mark> | <mark>std::cout: salida; std::unique_ptr: propiedad exclusiva con liberación automática.</mark> |
| <mark>Java</mark> | <mark>java.lang.Math: sqrt, pow; java.util.Scanner: lectura.</mark> |
| <mark>C#</mark> | <mark>System.Math.Sqrt y Pow.</mark> |

C: <mark>comprobar el resultado de malloc y realloc; ante fallo de realloc con tamaño positivo, el bloque original permanece válido</mark>. <mark>Liberar cada reserva una sola vez</mark>. C++: <mark>RAII (Resource Acquisition Is Initialization) liga la vida de recursos a objetos</mark>; los <mark>punteros inteligentes ayudan a gestionar propiedad</mark>. Java, C# y Python gestionan memoria automáticamente; los recursos externos requieren cierre o mecanismos de gestión de recursos.

En C y C++, el preprocesador actúa antes de la compilación: `#include` incorpora el contenido de otro fichero, `#define` define macros y `#if` o `#ifdef` seleccionan código según constantes o macros. En C, `getchar()` lee un carácter y devuelve un `int` para poder representar `EOF`; `putchar()` escribe un carácter. `fgets()` lee como máximo un carácter menos que el tamaño indicado y conserva el salto de línea si lo lee; `puts()` añade un salto de línea a la salida. `gets()` se eliminó en C11.

### 10.2. Caso integrado: procesamiento de calificaciones

<mark>El programa recibe un vector de registros de alumnos con identificador y nota, comprueba sus notas y calcula el número de aprobados, la media de las notas válidas y la nota máxima.</mark> Una nota es válida si pertenece al intervalo cerrado de 0 a 10. El vector puede estar vacío.

```text
TIPO Alumno = REGISTRO
    codigo: CADENA
    nota: REAL
FIN REGISTRO

FUNCIÓN nota_valida(nota)
    DEVOLVER nota ≥ 0 Y nota ≤ 10
FIN FUNCIÓN

PROCEDIMIENTO resumen(alumnos)
    suma ← 0
    validas ← 0
    aprobados ← 0
    mayor ← 0
    PARA CADA alumno EN alumnos
        SI nota_valida(alumno.nota)
            validas ← validas + 1
            suma ← suma + alumno.nota
            SI alumno.nota ≥ 5
                aprobados ← aprobados + 1
            FIN SI
            SI validas = 1 O alumno.nota > mayor
                mayor ← alumno.nota
            FIN SI
        FIN SI
    FIN PARA
    SI validas > 0
        ESCRIBIR aprobados, suma / validas, mayor
    SINO
        ESCRIBIR "Sin notas válidas"
    FIN SI
FIN PROCEDIMIENTO

ALGORITMO principal
    LEER alumnos
    resumen(alumnos)
FIN ALGORITMO
```

LEER alumnos representa la obtención de un vector de registros completo; no especifica un formato de fichero o interfaz. Se supone que las notas recibidas son valores numéricos finitos y que el tipo de suma admite el resultado.

**Procesamiento de las calificaciones**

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
    A(["Inicio"]) --> B["Inicializar acumuladores"]
    B --> C{"¿Quedan alumnos?"}
    C -->|Sí| D["Obtener siguiente alumno"]
    D --> E{"¿Nota válida?"}
    E -->|No| C
    E -->|Sí| F["Incrementar válidas y sumar nota"]
    F --> G{"¿Nota ≥ 5?"}
    G -->|Sí| H["Incrementar aprobados"]
    G -->|No| I{"¿Primera válida o mayor nota?"}
    H --> I
    I -->|Sí| J["Actualizar mayor"]
    I -->|No| C
    J --> C
    C -->|No| K{"¿Hay notas válidas?"}
    K -->|Sí| L[/"Mostrar aprobados, media y mayor"/]
    K -->|No| M[/"Mostrar sin notas válidas"/]
    L --> N(["Fin"])
    M --> N
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,N principal;
    class C,E,G,I,K categoria;
    class B,D,F,H,J,L,M detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**Datos de entrada**

| codigo | nota |
| --- | --- |
| A1 | 8 |
| A2 | 4 |
| A3 | 11 |
| A4 | 6 |
| A5 | 0 |

**Traza del estado**

| Alumno | suma | validas | aprobados | mayor |
| --- | --- | --- | --- | --- |
| Inicial | 0 | 0 | 0 | Sin resultado todavía |
| A1 | 8 | 1 | 1 | 8 |
| A2 | 12 | 2 | 1 | 8 |
| A3 (inválida) | 12 | 2 | 1 | 8 |
| A4 | 18 | 3 | 2 | 8 |
| A5 | 18 | 4 | 2 | 8 |

La salida es 2 aprobados, media 4,5 y máxima 8. Aunque mayor se inicializa a cero, solo se interpreta como resultado después de aceptar una nota válida. Si no existen notas válidas, no se calcula una media ni un máximo.

### 10.3. Corrección, pruebas y complejidad

<mark>Los errores pueden ser sintácticos (el programa no respeta la gramática), semánticos o de tipos (una construcción no tiene un significado admitido), de ejecución (por ejemplo, un índice fuera de rango) o lógicos (se ejecuta, pero el resultado es incorrecto).</mark> Las categorías pueden solaparse y su detección depende del lenguaje y su implementación.

Una traza manual sigue el valor de las variables y la rama ejecutada. Los casos de prueba deben cubrir entradas normales, límites, ausencia de datos y entradas no válidas según el contrato.

GDB permite detener un programa en un punto de interrupción e inspeccionar sus variables. AddressSanitizer instrumenta la ejecución de programas en C y C++ para detectar errores de memoria, como un acceso a un bloque dinámico después de liberarlo.

En Python, `re.fullmatch(patron, texto)` comprueba si el patrón coincide con toda la cadena. Devuelve un objeto de coincidencia si se cumple y `None` si falla.

| Caso del resumen de notas | Resultado esperado |
| --- | --- |
| Vector vacío | Sin notas válidas. |
| [−1, 11] | Sin notas válidas. |
| [0] | 0 aprobados, media 0, máxima 0. |
| [5, 10] | 2 aprobados, media 7,5, máxima 10. |
| [8, 4, 11, 6, 0] | 2 aprobados, media 4,5, máxima 8. |

La evaluación del coste del programa utiliza los criterios del apartado 1.5. El resumen de calificaciones recorre n registros una vez y utiliza un número fijo de acumuladores, por lo que tiene tiempo Θ(n) para n ≥ 1 y espacio auxiliar O(1), bajo el supuesto de operaciones de coste constante y sin contar el vector de entrada.

**Excepciones y comprobaciones**

| Lenguaje | Elemento |
| --- | --- |
| Java | throw lanza una excepción; throws declara excepciones de un método; IOException es comprobada; NullPointerException señala usos inválidos de referencias nulas. |
| C# | NullReferenceException: acceso de instancia que requiere un objeto no nulo; IndexOutOfRangeException: índice inválido de array. |
| Python | NameError: nombre no definido; KeyError: clave inexistente; ValueError: valor no válido para una operación; RecursionError: límite de recursión. |

Análisis de valores límite: probar los extremos del intervalo válido y valores inmediatamente interiores y exteriores cuando existan. Un analizador sintáctico comprueba la gramática; los errores lógicos producen resultados incorrectos pese a una ejecución normal.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [NIST: Dictionary of Algorithms and Data Structures](https://www.nist.gov/dads/).
- [GNU: manual de GDB](https://sourceware.org/gdb/current/onlinedocs/gdb.html).
- [LLVM: AddressSanitizer](https://clang.llvm.org/docs/AddressSanitizer.html).
- [ISO/IEC 14977:1996 — Notación sintáctica EBNF](https://www.iso.org/standard/26153.html).
- [Böhm y Jacopini — Flow Diagrams, Turing Machines and Languages with Only Two Formation Rules](https://www.cs.unibo.it/~martini/PP/bohm-jac.pdf).
- [Unicode Consortium: The Unicode Standard](https://www.unicode.org/standard/standard.html).
- [IEEE: Standard for Floating-Point Arithmetic, IEEE 754](https://standards.ieee.org/ieee/754/6210/).
- [Mermaid: documentación oficial de diagramas de flujo](https://mermaid.js.org/syntax/flowchart.html).
- [Scratch: portal oficial](https://scratch.mit.edu/about).
- [ISO C++: información y recursos del lenguaje](https://isocpp.org/).
- [Python — Referencia léxica](https://docs.python.org/es/3/reference/lexical_analysis.html).
- [Python — Expresiones de conjuntos y generadores](https://docs.python.org/es/3/reference/expressions.html#set-displays).
- [Oracle — Java Language Specification, Java SE 17](https://docs.oracle.com/javase/specs/jls/se17/html/index.html).
- [Oracle — API de Java SE 17](https://docs.oracle.com/en/java/javase/17/docs/api/index.html).
- [Oracle — Arrays en Java SE 17](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Arrays.html).
- [Oracle — BigDecimal en Java SE 17](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/math/BigDecimal.html).
- [Microsoft Learn — Referencia de C#](https://learn.microsoft.com/es-es/dotnet/csharp/language-reference/).
- [Python — Biblioteca estándar](https://docs.python.org/es/3/library/index.html).
- [Python 3.12 — Corrutinas y tareas asíncronas](https://docs.python.org/3.12/library/asyncio-task.html).
- [Python 3.12 — Sintaxis de expresiones regulares y fullmatch](https://docs.python.org/3.12/library/re.html#re.fullmatch).
- [Spring AOP](https://docs.spring.io/spring-framework/reference/core/aop.html).
- [ISO C11, borrador WG14 N1570](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).
