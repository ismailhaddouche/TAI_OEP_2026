# Test III.2. Lenguajes de programación. Representación de tipos de datos. Operadores. Instrucciones condicionales. Bucles y recursividad. Procedimientos, funciones y parámetros. Vectores y registros. Estructura de un programa.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Un vector de registros se ordena por prioridad en C++17. Los registros de la misma prioridad deben conservar su posición relativa inicial. Seleccione el algoritmo adecuado.

- a) `std::partition`
- b) `std::stable_sort`
- c) `std::sort`
- d) `std::reverse`

**2.** En C# se evalúa `nombre ?? "sin nombre"`. ¿En qué caso NO se devuelve el valor original de `nombre`?

- a) Contiene la cadena vacía.
- b) Contiene un espacio.
- c) Contiene la cadena `Ana`.
- d) Contiene `null`.

**3.** En Java se quiere provocar explícitamente una excepción en el cuerpo de un método cuando un argumento no es válido. Señale la palabra reservada que ejecuta ese lanzamiento.

- a) `throw`
- b) `catch`
- c) `finally`
- d) `throws`

**4.** En Java SE 17 se ha importado `java.math.BigDecimal`. ¿Qué expresión representa exactamente el importe de una décima?

- a) `new BigDecimal(0.1)`
- b) `new BigDecimal("1").scaleByPowerOfTen(1)`
- c) `new BigDecimal(1).setScale(1)`
- d) `new BigDecimal("0.1")`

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

**8.** ¿Cuál de estos valores NO puede representarse con el tipo primitivo `long` de Java SE 17?

- a) −2⁶³.
- b) 2⁶³ − 1.
- c) 2⁶³.
- d) 0.

**9.** Un programa lee números en orden. Debe sumar los valores hasta encontrar `-1`, que señala el final de los datos y queda fuera de la suma. ¿Qué papel cumple `-1`?

- a) Contador de iteraciones.
- b) Acumulador parcial.
- c) Valor inicial de la suma.
- d) Valor centinela.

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

**16.** En C11, suponiendo disponibles los tipos de ancho exacto siguientes de `<stdint.h>`, ¿cuál NO representa un entero con signo?

- a) `int8_t`.
- b) `int16_t`.
- c) `int32_t`.
- d) `uint32_t`.

**17.** En Python, la presencia en el cuerpo de una función de la siguiente palabra reservada hace que sea una función generadora:

- a) `raise`
- b) `return`
- c) `assert`
- d) `yield`

**18.** En Java se declara `final ArrayList<String> nombres = new ArrayList<>();`. ¿Qué operación NO queda prohibida por `final`?

- a) `nombres = new ArrayList<>();`
- b) `nombres = null;`
- c) `nombres.add("Ana");`
- d) `nombres = nombres;`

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

**21.** En Java se necesita que el tipo de la expresión `Integer.____("42")` sea `int` primitivo y no `Integer`, sin recurrir al desempaquetado automático. ¿Cuál de los métodos propuestos completa la invocación?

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

**24.** En Python, ¿qué operación puede realizarse con `bytearray` pero NO directamente con `bytes`?

- a) Asignar un nuevo valor a un octeto existente por índice.
- b) Consultar el primer octeto mediante un índice válido.
- c) Obtener el número de octetos con `len`.
- d) Recorrer los octetos en el orden de la secuencia.

**25.** En C11 se declara una variable local cuyo almacenamiento debe durar toda la ejecución, sin ampliar su ámbito al resto del programa. La palabra reservada que lo permite es:

- a) `static`
- b) `inline`
- c) `register`
- d) `auto`

**26.** En Java, el array `datos` contiene tres elementos. ¿Qué acceso NO es válido para ese array?

- a) `datos[0]`.
- b) `datos[-1]`.
- c) `datos[1]`.
- d) `datos[2]`.

**27.** En Java se desplaza a la derecha un entero y se necesita rellenar con ceros las posiciones que se liberan, incluso si es negativo. Para ello se utiliza:

- a) `<<`
- b) `>>`
- c) `>>>`
- d) `^`

**28.** En Python, `nueva_linea` contiene dos valores y `datos` es una lista. ¿Qué operación NO añade `nueva_linea` como un único elemento al final?

- a) `datos.append(nueva_linea)`
- b) `datos.extend([nueva_linea])`
- c) `datos += [nueva_linea]`
- d) `datos.extend(nueva_linea)`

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

**32.** En Java SE 17 se ejecuta `Arrays.binarySearch(new int[] {2, 7, 7, 9}, 7)`. ¿Qué resultado garantiza el contrato?

- a) Devuelve siempre el índice 1.
- b) Devuelve siempre el índice 2.
- c) Devuelve −1 porque hay más de una coincidencia.
- d) Devuelve un índice de una coincidencia, sin garantizar si es 1 o 2.

**33.** En C++17 se declara `std::array<int, 20> valores{};`. ¿Qué operación NO proporciona ese contenedor?

- a) Añadir un elemento y aumentar su tamaño a 21.
- b) Consultar su tamaño mediante `size()`.
- c) Acceder al primer elemento con un índice válido.
- d) Obtener iteradores para recorrer sus elementos.

**34.** En Java se inicializa `int cuenta = 0;`. Después se ejecuta `for (int i = 0; i < 3; i++) for (int j = 0; j < 2; j++) cuenta++;`. ¿Qué valor queda en `cuenta`?

- a) 5.
- b) 4.
- c) 6.
- d) 3.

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

**40.** En Python se guarda `s = frozenset({1, 2})`. ¿Qué operación NO está disponible para ese objeto?

- a) `1 in s`
- b) `len(s)`
- c) `s.add(3)`
- d) `s.union({3})`

**41.** En Python, una función interna necesita incrementar con `contador += 1` una variable `contador` que pertenece a la función que la contiene, sin convertirla en variable global. Indique la declaración que admite esa asignación.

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

**51.** En C11 se necesita representar con un mismo bloque de memoria alternativamente un entero o una secuencia de bytes. Seleccione la palabra reservada que permite declarar miembros con almacenamiento superpuesto.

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

**62.** Una función recursiva calcula el máximo común divisor mediante `mcd(a,b) = mcd(b,a % b)` mientras `b` es distinto de cero. ¿Qué llamada sigue a `mcd(30,18)`?

- a) `mcd(18,6)`.
- b) `mcd(12,18)`.
- c) `mcd(18,12)`.
- d) `mcd(30,12)`.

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

**65.** Para que `"ABCDE".____(1, 4)` devuelva `"BCD"` en Java se debe completar la expresión con el método:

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

**68.** Se declara en C++17 `std::vector<int> v{2, 4, 6};`. Al evaluar `v.at(3)` se produce la siguiente excepción:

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

**74.** En Python 3.12 se evalúa `list(zip(["A", "B", "C", "D"], [2, 4, 6]))`. ¿Qué par NO figura en el resultado?

- a) `("A", 2)`.
- b) `("B", 4)`.
- c) `("D", 6)`.
- d) `("C", 6)`.

**75.** ¿Qué tipo incorporado de Python almacena asociaciones de claves y valores?

- a) `dict`
- b) `complex`
- c) `tuple`
- d) `range`

**76.** Un método Java recibe una lista mutable que se ha pasado como argumento. ¿Qué comportamiento NO produce por el mero hecho de recibir ese parámetro?

- a) Obtener una copia local de la referencia al objeto.
- b) Reasignar la variable del llamador al asignar otra lista al parámetro.
- c) Poder leer la lista a través de la referencia copiada.
- d) Poder modificar el objeto compartido mediante una operación de la lista.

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

**79.** ¿Cuál de las cadenas siguientes NO puede convertirse con `Integer.parseInt` de Java en su forma decimal ordinaria?

- a) `"12x"`.
- b) `"012"`.
- c) `"-12"`.
- d) `"+12"`.

**80.** ¿Qué palabra reservada de C# declara un parámetro que admite un número variable de argumentos mediante un array, en C# 12?

- a) `params`
- b) `stackalloc`
- c) `dynamic`
- d) `var`

**81.** En C++17 se tiene `std::unique_ptr<int> p` con un objeto válido. ¿Qué operación NO está permitida?

- a) `*p` para acceder al entero.
- b) `p.get()` para obtener su puntero.
- c) `std::move(p)` para ceder la propiedad al inicializar otro `unique_ptr`.
- d) `std::unique_ptr<int> q = p;` para copiar el propietario.

**82.** ¿Qué error de Java puede aparecer cuando una recursión agota la pila de llamadas?

- a) `StackOverflowError`
- b) `RecursionError`
- c) `IllegalStateException`
- d) `OutOfMemoryException`

**83.** En Java SE 17, ¿qué valor NO puede representarse mediante `char` sin una conversión que lo altere?

- a) 0.
- b) −1.
- c) 65.
- d) 65535.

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

**87.** En un intérprete Python 3 limpio, se ejecuta `print(total)` sin haber definido previamente `total`. Indique la excepción que señala este error.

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

**91.** En Python, el diccionario `precios` no contiene la clave `"A3"`. ¿Qué expresión NO produce un resultado normal al evaluarse?

- a) `precios["A3"]`
- b) `precios.get("A3")`
- c) `"A3" in precios`
- d) `len(precios)`

**92.** ¿Qué espacio de nombres de .NET contiene `List<T>` y `Dictionary<TKey,TValue>`?

- a) `System.IO`
- b) `System.Threading`
- c) `System.Text`
- d) `System.Collections.Generic`

**93.** Un equipo quiere registrar la duración de operaciones de clases distintas sin repetir el código de registro dentro de cada método. ¿Qué enfoque modulariza esa responsabilidad transversal?

- a) Programación lógica.
- b) Programación estructurada.
- c) Programación funcional.
- d) Programación orientada a aspectos.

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

**98.** En Python 3 se ejecuta `int("expediente")`. Identifique la excepción que produce la conversión.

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

**101.** En el lenguaje C++, si hablamos de un bucle con estructura do…while:

- a) Sólo se ejecuta si la condición del bucle es verdadera.
- b) Evalúa la condición del bucle y después se ejecuta al menos una vez.
- c) Se ejecuta una vez antes de evaluar la condición del bucle.
- d) Se ejecuta una sola vez siempre y cuando sea verdadera la condición del bucle.

**102.** En JAVA, siendo x=6 e y=3 (ambas variables de tipo int), la operación x^y da como resultado:

- a) 216
- b) 63
- c) 3
- d) 5

**103.** En una sentencia "if" en el lenguaje de programación Python, ¿cómo se identifica el bloque de código a ejecutar si la condición se cumple?

- a) El bloque debe estar delimitado por llaves {}
- b) El bloque debe estar delimitado por corchetes []
- c) El bloque debe estar delimitado por corchetes ()
- d) Cada línea del bloque debe estar precedida por el mismo número de espacios en blanco, con la misma sangría.

**104.** Sobre los traductores de lenguajes y herramientas de programación, cuál de las siguientes afirmaciones es FALSA:

- a) Un intérprete es un programa que ejecuta directamente las instrucciones escritas en un lenguaje de programación dado.
- b) Un compilador es un programa que transforma el código fuente de un programa a su equivalente en otro lenguaje de programación de más bajo nivel.
- c) Un transpilador es un programa que hace de intérprete y de compilador al mismo tiempo.
- d) Un compilador cruzado o cross compiler es un compilador capaz de crear código ejecutable para otra plataforma distinta a aquélla en la que se ejecuta.

**105.** C++ permite especificar más de una función con el mismo nombre en el mismo ámbito. ¿Cómo se denominan estas funciones?

- a) Funciones dobles.
- b) Funciones repetidas.
- c) Funciones sobrecargadas.
- d) En C++ no se puede nombrar más de una función con el mismo nombre.

**106.** Para las variables a=1, b=2, c=3, d=1 ¿cuál es la operación lógica que da un resultado true?

- a) ((a>b) or (a`<c)) and ((a==c) or (a>`=b))
- b) ((a>=b) or (a`<d)) and ((a>`=d) or (c>d))
- c) Not (a==c) and (c>b)
- d) Not (a>=d) and not (c>=b)

**107.** Señale la respuesta correcta en relación con las funciones y los procedimientos:

- a) Una llamada a un procedimiento puede aparecer como operando de una expresión.
- b) El paso de parámetros por referencia envía una copia del valor que tenga el parámetro real, por lo que no se podrá alterar el contenido de la variable.
- c) Los parámetros por referencia se pueden emplear como parámetros de entrada/salida.
- d) Todo procedimiento debe ejecutar una sentencia de return.

**108.** Suponga el siguiente programa escrito en un lenguaje de programación estándar:

```text
integer x=0; while x<100 do (x=x+1; print x; x=x-1;)
```

- a) Este programa imprime los números enteros del 1 al 100.
- b) Este programa imprime los números impares del 1 al 100.
- c) Este programa imprime los números pares del 1 al 100.
- d) Este programa es un bucle infinito.

**109.** En JavaScript, siendo a = 10, b = 4 y c = 4, la expresión condicional (a + b) % 2 == 0 ? c + 4 : c - 2 da como resultado:

- a) 8
- b) 4
- c) 7
- d) 9

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 29 | B | 57 | A | 85 | A |
| 2 | D | 30 | D | 58 | A | 86 | C |
| 3 | A | 31 | D | 59 | C | 87 | D |
| 4 | D | 32 | D | 60 | C | 88 | D |
| 5 | A | 33 | A | 61 | D | 89 | D |
| 6 | D | 34 | C | 62 | C | 90 | B |
| 7 | B | 35 | A | 63 | C | 91 | A |
| 8 | C | 36 | C | 64 | B | 92 | D |
| 9 | D | 37 | C | 65 | C | 93 | D |
| 10 | C | 38 | A | 66 | D | 94 | C |
| 11 | D | 39 | D | 67 | C | 95 | D |
| 12 | C | 40 | C | 68 | C | 96 | D |
| 13 | D | 41 | B | 69 | A | 97 | A |
| 14 | A | 42 | A | 70 | D | 98 | C |
| 15 | B | 43 | B | 71 | A | 99 | B |
| 16 | D | 44 | B | 72 | B | 100 | C |
| 17 | D | 45 | B | 73 | A | 101 | C |
| 18 | C | 46 | C | 74 | C | 102 | D |
| 19 | C | 47 | D | 75 | A | 103 | D |
| 20 | D | 48 | C | 76 | B | 104 | C |
| 21 | A | 49 | B | 77 | B | 105 | C |
| 22 | A | 50 | D | 78 | A | 106 | C |
| 23 | A | 51 | C | 79 | A | 107 | C |
| 24 | A | 52 | D | 80 | A | 108 | D |
| 25 | A | 53 | B | 81 | D | 109 | A |
| 26 | B | 54 | D | 82 | A |  |  |
| 27 | C | 55 | D | 83 | B |  |  |
| 28 | D | 56 | A | 84 | D |  |  |
