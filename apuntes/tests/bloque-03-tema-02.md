# Test III.2. Lenguajes de programación. Representación de tipos de datos. Operadores. Instrucciones condicionales. Bucles y recursividad. Procedimientos, funciones y parámetros. Vectores y registros. Estructura de un programa.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Un vector de registros se ordena por prioridad en C++17. Los registros de la misma prioridad deben conservar su posición relativa inicial. Seleccione el algoritmo adecuado.

- a) `std::partition`
- b) `std::stable_sort`
- c) `std::sort`
- d) `std::reverse`

**2.** En C#, `nombre` es una cadena que puede ser nula. Complete `nombre ____ "sin nombre"` para obtener el literal solo cuando la variable sea nula.

- a) `!!`
- b) `?:`
- c) `?.`
- d) `??`

**3.** En Java se quiere provocar explícitamente una excepción en el cuerpo de un método cuando un argumento no es válido. Señale la palabra reservada que ejecuta ese lanzamiento.

- a) `throw`
- b) `catch`
- c) `finally`
- d) `throws`

**4.** Una aplicación Java necesita operar con importes decimales usando precisión arbitraria y escala. La clase adecuada es:

- a) `BigInteger`
- b) `Double`
- c) `Float`
- d) `BigDecimal`

**5.** En C11 se desea que `contador_t` sea únicamente otro nombre para un tipo existente, no una variable. La declaración del alias se realiza con:

- a) `typedef`
- b) `static`
- c) `extern`
- d) `auto`

**6.** En C11 se va a reservar un bloque dinámico cuyos bytes se rellenarán más adelante. Seleccione la función que no inicializa el contenido del bloque.

- a) `memset`
- b) `free`
- c) `calloc`
- d) `malloc`

**7.** ¿Qué lenguaje fue pionero en incorporar clases y objetos para simulación?

- a) Fortran 77
- b) Simula
- c) SQL
- d) Bash

**8.** ¿Cuántos bits tiene el tipo primitivo long de Java SE 17?

- a) 16
- b) 128
- c) 64
- d) 32

**9.** Una validación acepta enteros desde 1 hasta 100. Un test prueba los valores 0, 1, 2, 99, 100 y 101. Indique la técnica aplicada.

- a) Análisis de mutaciones
- b) Prueba de carga
- c) Prueba de recuperación
- d) Análisis de valores límite

**10.** Dos unidades se han compilado en archivos objeto separados. Una contiene una llamada a una función definida en la otra. La herramienta que combina los módulos y resuelve ese símbolo externo es:

- a) Depurador
- b) Ensamblador
- c) Enlazador
- d) Cargador

**11.** Una función de C calcula un total y debe terminar en ese punto entregándolo a quien la invocó. Seleccione la instrucción aplicable.

- a) `break`
- b) `switch`
- c) `continue`
- d) `return`

**12.** En un editor, la primera acción que se debe deshacer es la última que se ejecutó. De las estructuras propuestas, seleccione la que sigue ese orden.

- a) Tabla hash
- b) Árbol de búsqueda
- c) Pila
- d) Cola FIFO

**13.** Un método de C# debe devolver al llamador un valor adicional a través de un parámetro. El argumento se declara pero no se inicializa antes de la llamada. Indique el modificador apropiado.

- a) `in`
- b) `params`
- c) `ref`
- d) `out`

**14.** ¿En qué cabecera de C11 se declara printf?

- a) `<stdio.h>`
- b) `<stdarg.h>`
- c) `<stdlib.h>`
- d) `<string.h>`

**15.** El algoritmo divide una secuencia en subsecuencias, ordena cada una y después fusiona las partes ordenadas. Indique el método de ordenación.

- a) Selección directa
- b) Merge sort
- c) Heapsort
- d) Quicksort

**16.** ¿En qué cabecera de C11 se declaran los tipos enteros de ancho exacto cuando están disponibles, como int32_t?

- a) `<limits.h>`
- b) `<float.h>`
- c) `<stddef.h>`
- d) `<stdint.h>`

**17.** En Python, la presencia en el cuerpo de una función de la siguiente palabra reservada hace que sea una función generadora:

- a) `raise`
- b) `return`
- c) `assert`
- d) `yield`

**18.** Se desea impedir que se reasigne en Java una variable ya inicializada. El modificador que se aplica a la variable es:

- a) `static`
- b) `volatile`
- c) `final`
- d) `transient`

**19.** ¿Qué palabra reservada de Java introduce la declaración de excepciones de un método?

- a) `assert`
- b) `catch`
- c) `throws`
- d) `throw`

**20.** Un programa de Python necesita hacer cálculos decimales con precisión configurable, sin recurrir al tipo de coma flotante binario. Indique el módulo de la biblioteca estándar apropiado.

- a) `math`
- b) `numbers`
- c) `fractions`
- d) `decimal`

**21.** ¿Qué método de java.lang.Integer convierte una cadena decimal válida en un int primitivo?

- a) `parseInt`
- b) `decodeInt`
- c) `toString`
- d) `valueOf`

**22.** ¿Qué excepción comprobada se asocia a numerosos fallos de entrada y salida en Java?

- a) `IOException`
- b) `NullPointerException`
- c) `NumberFormatException`
- d) `ArithmeticException`

**23.** ¿Qué palabra reservada de C# designa el tipo System.Int64?

- a) `long`
- b) `int`
- c) `short`
- d) `nint`

**24.** Un programa Python recibe una secuencia de octetos y necesita modificar sus elementos por índice. Señale el tipo incorporado que lo permite.

- a) `bytearray`
- b) `tuple`
- c) `bytes`
- d) `str`

**25.** En C11 se declara una variable local cuyo almacenamiento debe durar toda la ejecución, sin ampliar su ámbito al resto del programa. La palabra reservada que lo permite es:

- a) `static`
- b) `inline`
- c) `register`
- d) `auto`

**26.** ¿Qué excepción produce en Java el acceso a un índice negativo de un array no nulo?

- a) `ArrayStoreException`
- b) `ArrayIndexOutOfBoundsException`
- c) `NegativeArraySizeException`
- d) `IllegalArgumentException`

**27.** En Java se desplaza a la derecha un entero y se necesita rellenar con ceros las posiciones que se liberan, incluso si es negativo. Para ello se utiliza:

- a) `<<`
- b) `>>`
- c) `>>>`
- d) `^`

**28.** En Python, `nueva_linea` es una lista que se quiere añadir como un único elemento al final de la lista `datos`, sin incorporar sus elementos uno a uno. Seleccione el método.

- a) `insertAll`
- b) `add`
- c) `extend`
- d) `append`

**29.** ¿Qué función de C11 permite convertir texto a entero largo e identificar dónde termina la conversión?

- a) `strlen`
- b) `strtol`
- c) `sprintf`
- d) `atoi`

**30.** En Python 3.12 se quiere pasar a otra función una operación de una sola expresión sin asociarle un nombre. Seleccione la palabra reservada que permite construirla.

- a) `pass`
- b) `yield`
- c) `def`
- d) `lambda`

**31.** ¿En qué cabecera de C11 se declara sqrt?

- a) `<float.h>`
- b) `<complex.h>`
- c) `<stdlib.h>`
- d) `<math.h>`

**32.** ¿Qué método de java.util.Arrays busca un elemento mediante búsqueda binaria en un array ordenado?

- a) `searchSorted`
- b) `indexOf`
- c) `find`
- d) `binarySearch`

**33.** Un programa C++17 necesita un contenedor estándar de tamaño fijo, conocido en compilación, para veinte elementos. Indique el tipo que ofrece esa estructura.

- a) `std::array`
- b) `std::deque`
- c) `std::vector`
- d) `std::list`

**34.** ¿Qué algoritmo de ordenación utiliza un pivote para dividir el conjunto de elementos?

- a) Burbuja
- b) Inserción directa
- c) Quicksort
- d) Merge sort

**35.** En C++17 se necesita almacenar enteros en un contenedor estándar de tamaño dinámico, con acceso aleatorio y almacenamiento contiguo. Indique la cabecera que lo declara.

- a) `<vector>`
- b) `<array>`
- c) `<iterator>`
- d) `<list>`

**36.** ¿Qué función de C11 compara lexicográficamente dos cadenas terminadas en nulo?

- a) `strcat`
- b) `strncpy`
- c) `strcmp`
- d) `strchr`

**37.** Un programa C11 desplaza varios bytes dentro de un mismo búfer; las regiones de origen y destino pueden solaparse. Seleccione la función de copia adecuada.

- a) `strcat`
- b) `memcpy`
- c) `memmove`
- d) `strcpy`

**38.** Dentro de un bucle en C, Java o Python se quiere descartar un elemento y saltar a la siguiente iteración, sin finalizar el bucle. La instrucción correspondiente es:

- a) `continue`
- b) `goto`
- c) `break`
- d) `return`

**39.** ¿Qué algoritmo de búsqueda estima la posición del objetivo según los valores de los extremos de un vector numérico ordenado?

- a) Binaria convencional
- b) Por salto
- c) Secuencial
- d) Interpolación

**40.** En Python se necesita conservar una colección de elementos distintos, sin permitir adiciones ni eliminaciones. El tipo incorporado adecuado es:

- a) `dict`
- b) `list`
- c) `frozenset`
- d) `set`

**41.** ¿Qué palabra reservada permite asignar a una variable del ámbito envolvente de una función, excluyendo el global?

- a) `extern`
- b) `nonlocal`
- c) `local`
- d) `global`

**42.** ¿Qué lenguaje se diseñó inicialmente para aplicaciones científicas y cálculo numérico?

- a) Fortran
- b) COBOL
- c) Smalltalk
- d) Prolog

**43.** ¿Qué palabra reservada de Java permite declarar un método implementado mediante código nativo?

- a) `strictfp`
- b) `native`
- c) `transient`
- d) `abstract`

**44.** En C11, ¿qué calificador se usa para un objeto cuyo valor puede cambiar por causas ajenas al flujo normal del programa, como un registro de un periférico?

- a) `register`
- b) `volatile`
- c) `restrict`
- d) `const`

**45.** ¿Qué palabra reservada de C11 declara un tipo con varios campos que ocupan almacenamiento separado, sin superponerse entre sí?

- a) `typedef`
- b) `struct`
- c) `union`
- d) `enum`

**46.** ¿Qué contenedor de C++17 ofrece iteradores bidireccionales e inserción o borrado de un elemento en tiempo constante en una posición ya localizada?

- a) `std::array`
- b) `std::forward_list`
- c) `std::list`
- d) `std::vector`

**47.** Al dividir el entero −5 por 2 en Python se quiere obtener −3, aplicando el redondeo hacia menos infinito. Seleccione el operador requerido.

- a) `**`
- b) `%`
- c) `/`
- d) `//`

**48.** No basta con que dos objetos de Python tengan el mismo valor: hay que comprobar si ambas referencias señalan al mismo objeto. Indique el operador apropiado.

- a) `!=`
- b) `in`
- c) `is`
- d) `==`

**49.** En un programa C11, el terminador nulo ocupa espacio pero queda fuera de la longitud lógica de la cadena. Indique la función que calcula esa longitud.

- a) `sizeof`
- b) `strlen`
- c) `strcpy`
- d) `strcmp`

**50.** ¿Qué cabecera de C++17 declara std::sort?

- a) `<functional>`
- b) `<iterator>`
- c) `<numeric>`
- d) `<algorithm>`

**51.** ¿Qué palabra reservada de C11 permite definir miembros que comparten almacenamiento?

- a) `struct`
- b) `enum`
- c) `union`
- d) `extern`

**52.** ¿Qué método de java.util.Arrays ordena un array conforme al orden indicado?

- a) `arrange`
- b) `order`
- c) `sorted`
- d) `sort`

**53.** En una ejecución de Python se supera el límite de profundidad de llamadas recursivas. La excepción que indica esa situación es:

- a) `MemoryError`
- b) `RecursionError`
- c) `OverflowError`
- d) `StackOverflowError`

**54.** ¿Cómo clasifica C11 el acceso fuera de los límites de un array mediante desreferenciación?

- a) Excepción IndexError obligatoria
- b) Conversión modular del índice
- c) Resultado nulo garantizado
- d) Comportamiento indefinido

**55.** ¿Cuál de estos tipos no es primitivo en Java?

- a) `boolean`
- b) `double`
- c) `int`
- d) `Integer`

**56.** En Python, `datos` es una lista numérica. Se busca una función incorporada que devuelva otra lista ordenada sin modificar `datos`. Seleccione la opción correcta.

- a) `sorted`
- b) `sort`
- c) `reverse`
- d) `order`

**57.** ¿Qué lenguaje se orientó históricamente al procesamiento de datos empresariales?

- a) COBOL
- b) Fortran
- c) Ada
- d) Lisp

**58.** ¿Qué lenguaje se asocia tradicionalmente con la programación lógica mediante hechos y reglas?

- a) Prolog
- b) Haskell
- c) COBOL
- d) Fortran

**59.** En C# un método debe leer el valor de una variable del invocador y poder escribir en ella. La variable debe llegar inicializada. ¿Cómo se declara el parámetro?

- a) `params`
- b) `in`
- c) `ref`
- d) `out`

**60.** Para obtener en C11 el tamaño que ocupa un tipo u objeto, expresado en bytes de C, se utiliza el operador:

- a) `length`
- b) `size`
- c) `sizeof`
- d) `typeof`

**61.** ¿Qué palabra reservada declara un miembro de clase en lugar de un miembro de instancia?

- a) `final`
- b) `synchronized`
- c) `native`
- d) `static`

**62.** Una función recursiva vuelve a recibir argumentos para los que ya calculó el resultado. Se guardan esas soluciones para no resolver de nuevo el mismo subproblema. Esta técnica se denomina:

- a) Enlace estático
- b) Sombreado
- c) Memoización
- d) Sondeo lineal

**63.** ¿Qué paquete de Java contiene Arrays, Collections y Scanner?

- a) `java.nio.file`
- b) `java.lang`
- c) `java.util`
- d) `java.io`

**64.** ¿Qué cabecera de C++17 declara std::cout?

- a) `<iomanip>`
- b) `<iostream>`
- c) `<sstream>`
- d) `<fstream>`

**65.** ¿Qué método de java.lang.String obtiene una subcadena?

- a) `slice`
- b) `subSequenceOf`
- c) `substring`
- d) `substr`

**66.** Un programa supera la compilación, se ejecuta y termina normalmente, pero aplica una fórmula equivocada y devuelve un resultado incorrecto. Clasifique el error.

- a) Sintáctico
- b) Léxico
- c) De enlace
- d) Lógico

**67.** ¿Qué palabra reservada de C++17 permite parametrizar clases y funciones por tipos?

- a) `namespace`
- b) `using`
- c) `template`
- d) `typedef`

**68.** ¿Qué excepción lanza std::vector::at de C++17 al recibir un índice fuera de sus límites?

- a) `std::bad_alloc`
- b) `std::bad_cast`
- c) `std::out_of_range`
- d) `std::overflow_error`

**69.** ¿Qué lenguaje de programación visual por bloques se utiliza especialmente en educación?

- a) Scratch
- b) Simula
- c) Eiffel
- d) Vala

**70.** ¿Qué excepción de .NET se produce al acceder a un miembro de instancia mediante una referencia nula, cuando el acceso exige el objeto?

- a) `InvalidCastException`
- b) `ArgumentNullException`
- c) `IndexOutOfRangeException`
- d) `NullReferenceException`

**71.** En Python se deja pendiente el cuerpo de una función, pero debe seguir siendo válido sin ejecutar ninguna acción. Indique la instrucción que sirve como marcador.

- a) `pass`
- b) `continue`
- c) `skip`
- d) `break`

**72.** ¿Qué tipo de C11 representa valores booleanos sin incluir cabeceras?

- a) `boolean`
- b) `_Bool`
- c) `bool`
- d) `Boolean`

**73.** ¿Qué cabecera de C11 define la macro INT_MAX?

- a) `<limits.h>`
- b) `<stdint.h>`
- c) `<math.h>`
- d) `<float.h>`

**74.** Un programa Python recibe por separado nombres y puntuaciones en el mismo orden y necesita obtener los pares correspondientes. Entre las funciones propuestas, seleccione la que los forma.

- a) `enumerate`
- b) `sorted`
- c) `zip`
- d) `reversed`

**75.** ¿Qué tipo incorporado de Python almacena asociaciones de claves y valores?

- a) `dict`
- b) `complex`
- c) `tuple`
- d) `range`

**76.** ¿Cuál es el mecanismo de paso de argumentos en Java?

- a) Por valor-resultado
- b) Por valor, incluidas las referencias
- c) Por referencia real para objetos y por valor para primitivos
- d) Por nombre

**77.** ¿Qué mecanismo emplea Vala para su sistema de objetos?

- a) `JVM`
- b) `GObject`
- c) `CLR`
- d) `COM`

**78.** En una colección deben poder insertarse y extraerse elementos tanto por el extremo inicial como por el final. Indique la estructura de datos que ofrece esas operaciones.

- a) Deque
- b) Pila convencional
- c) Árbol binario
- d) Cola FIFO convencional

**79.** En Java se ejecuta `Integer.parseInt("12x")`. Entre las excepciones propuestas, indique la que se lanza.

- a) `NumberFormatException`
- b) `NullPointerException`
- c) `ArithmeticException`
- d) `ClassCastException`

**80.** ¿Qué palabra reservada de C# declara un parámetro que admite un número variable de argumentos mediante un array, en C# 12?

- a) `params`
- b) `stackalloc`
- c) `dynamic`
- d) `var`

**81.** ¿Qué puntero inteligente de C++17 representa propiedad exclusiva de un objeto?

- a) `std::weak_ptr`
- b) `std::reference_wrapper`
- c) `std::shared_ptr`
- d) `std::unique_ptr`

**82.** ¿Qué error de Java puede aparecer cuando una recursión agota la pila de llamadas?

- a) `StackOverflowError`
- b) `RecursionError`
- c) `IllegalStateException`
- d) `OutOfMemoryException`

**83.** ¿Qué tipo primitivo de Java SE 17 representa una unidad de código UTF-16 sin signo?

- a) `String`
- b) `char`
- c) `byte`
- d) `short`

**84.** En C#, `datos` es un array `int[]` no nulo. Se intenta leer `datos[datos.Length]`. Seleccione la excepción que se produce.

- a) `ArgumentNullException`
- b) `FormatException`
- c) `DivideByZeroException`
- d) `IndexOutOfRangeException`

**85.** ¿Qué lenguaje se asocia a la programación funcional pura y evaluación perezosa?

- a) Haskell
- b) Pascal
- c) C
- d) Visual Basic 6.0

**86.** ¿Qué palabra reservada de C11 introduce un tipo enumerado?

- a) `register`
- b) `typedef`
- c) `enum`
- d) `sizeof`

**87.** ¿Qué excepción de Python señala el uso de un identificador no definido?

- a) `SyntaxError`
- b) `AttributeError`
- c) `KeyError`
- d) `NameError`

**88.** En C# se necesita un tipo numérico de 128 bits adecuado para cálculos monetarios. Seleccione la palabra reservada que lo designa.

- a) `double`
- b) `long`
- c) `float`
- d) `decimal`

**89.** ¿Qué módulo de la biblioteca estándar de Python proporciona deque y Counter?

- a) `array`
- b) `functools`
- c) `itertools`
- d) `collections`

**90.** ¿Cuál de estos tipos incorporados de Python 3.12 es inmutable?

- a) `set`
- b) `tuple`
- c) `list`
- d) `dict`

**91.** En Python, `precios` es un `dict` ordinario. La expresión `precios["A3"]` se evalúa cuando la clave `"A3"` no está presente. Indique la excepción resultante.

- a) `KeyError`
- b) `ValueError`
- c) `NameError`
- d) `IndexError`

**92.** ¿Qué espacio de nombres de .NET contiene `List<T>` y `Dictionary<TKey,TValue>`?

- a) `System.IO`
- b) `System.Threading`
- c) `System.Text`
- d) `System.Collections.Generic`

**93.** ¿Qué clase estática de .NET proporciona métodos como Sqrt y Pow?

- a) `System.Convert`
- b) `System.Decimal`
- c) `System.Array`
- d) `System.Math`

**94.** ¿Qué función de C11 libera memoria obtenida mediante malloc o calloc?

- a) `delete`
- b) `release`
- c) `free`
- d) `dispose`

**95.** ¿Qué palabra reservada de C++17 declara que una función puede utilizarse en expresiones constantes si se satisfacen los requisitos?

- a) `virtual`
- b) `volatile`
- c) `mutable`
- d) `constexpr`

**96.** ¿Qué error detecta principalmente el analizador sintáctico?

- a) Acceso concurrente no sincronizado
- b) Resultado matemático incorrecto
- c) Agotamiento de memoria durante la ejecución
- d) Incumplimiento de la gramática del lenguaje

**97.** En C11 se necesita ampliar un bloque obtenido anteriormente mediante reserva dinámica. Seleccione la función que permite solicitar el nuevo tamaño.

- a) `realloc`
- b) `qsort`
- c) `memmove`
- d) `resize`

**98.** ¿Qué excepción de Python produce una conversión int de una cadena no numérica?

- a) `TypeError`
- b) `KeyError`
- c) `ValueError`
- d) `NameError`

**99.** En C y C++, seleccione la estructura de bucle que comprueba la condición después de ejecutar su cuerpo.

- a) `while`
- b) `do-while`
- c) `for`
- d) `switch`

**100.** ¿Qué función incorporada de Python devuelve pares de índice y elemento de un iterable?

- a) `map`
- b) `filter`
- c) `enumerate`
- d) `zip`

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 26 | B | 51 | C | 76 | B |
| 2 | D | 27 | C | 52 | D | 77 | B |
| 3 | A | 28 | D | 53 | B | 78 | A |
| 4 | D | 29 | B | 54 | D | 79 | A |
| 5 | A | 30 | D | 55 | D | 80 | A |
| 6 | D | 31 | D | 56 | A | 81 | D |
| 7 | B | 32 | D | 57 | A | 82 | A |
| 8 | C | 33 | A | 58 | A | 83 | B |
| 9 | D | 34 | C | 59 | C | 84 | D |
| 10 | C | 35 | A | 60 | C | 85 | A |
| 11 | D | 36 | C | 61 | D | 86 | C |
| 12 | C | 37 | C | 62 | C | 87 | D |
| 13 | D | 38 | A | 63 | C | 88 | D |
| 14 | A | 39 | D | 64 | B | 89 | D |
| 15 | B | 40 | C | 65 | C | 90 | B |
| 16 | D | 41 | B | 66 | D | 91 | A |
| 17 | D | 42 | A | 67 | C | 92 | D |
| 18 | C | 43 | B | 68 | C | 93 | D |
| 19 | C | 44 | B | 69 | A | 94 | C |
| 20 | D | 45 | B | 70 | D | 95 | D |
| 21 | A | 46 | C | 71 | A | 96 | D |
| 22 | A | 47 | D | 72 | B | 97 | A |
| 23 | A | 48 | C | 73 | A | 98 | C |
| 24 | A | 49 | B | 74 | C | 99 | B |
| 25 | A | 50 | D | 75 | A | 100 | C |
