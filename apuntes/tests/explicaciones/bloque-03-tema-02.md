# Anexo explicativo de tests · III.2. Lenguajes de programación. Representación de tipos de datos. Operadores. Instrucciones condicionales. Bucles y recursividad. Procedimientos, funciones y parámetros. Vectores y registros. Estructura de un programa.

[Cuestionario y solucionario](../bloque-03-tema-02.md)

## Pregunta 1 · B

La ordenación estable mantiene el orden relativo de los registros con la misma prioridad. En C++17, `std::stable_sort` garantiza esa propiedad. [Bloque III, tema 2, § 8.8.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#884-comparación-de-complejidades-de-ordenación).

## Pregunta 2 · D

El operador `??` selecciona el valor de reserva cuando el operando izquierdo es nulo. La cadena vacía y un espacio son referencias válidas. [Bloque III, tema 2, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#34-operadores-sobre-bits-y-otros-operadores).

## Pregunta 3 · A

La instrucción `throw` lanza la excepción en el punto en que se ejecuta. La cláusula `throws` declara excepciones en la firma. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 4 · D

`new BigDecimal("0.1")` interpreta el valor decimal del texto. El constructor con `double` conserva la aproximación binaria de `0.1`, `scaleByPowerOfTen(1)` multiplica 1 por 10 y `setScale(1)` presenta el 1 como `1.0` sin cambiar su valor numérico. [Oracle, API de BigDecimal](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/math/BigDecimal.html) · [Bloque III, tema 2, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#24-representación-de-reales-y-texto).

## Pregunta 5 · A

En C11, `typedef` introduce un nombre alternativo para un tipo existente. Su declaración permite usar `contador_t` como nombre de tipo. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 6 · D

La función `malloc` reserva memoria dinámica cuyo contenido inicial es indeterminado. `calloc` inicializa los bytes de la reserva a cero. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 7 · B

Simula introdujo clases y objetos para representar entidades y procesos en simulaciones. Estos mecanismos influyeron en lenguajes orientados a objetos posteriores. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 8 · C

En Java, `long` es un entero de 64 bits con signo. Su extremo positivo es 2⁶³ − 1. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 9 · D

Un centinela señala el fin de los datos y se comprueba antes de incorporarlos al cálculo. El acumulador guarda la suma de los valores válidos. [Bloque III, tema 2, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-02.md#56-contadores-acumuladores-centinelas-y-banderas).

## Pregunta 10 · C

El enlazador combina los archivos objeto y resuelve las referencias entre ellos. En este caso, asocia la llamada con la definición de la función en el otro módulo. [Bloque III, tema 2, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#13-traducción-y-ejecución).

## Pregunta 11 · D

En una función de C que devuelve un valor, `return total;` termina la ejecución de la función y entrega el valor evaluado al llamador. [Bloque III, tema 2, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#62-procedimientos-y-funciones).

## Pregunta 12 · C

Una pila extrae primero el último elemento insertado (LIFO). Al apilar cada acción, la primera que se recupera para deshacer es la más reciente. [Bloque III, tema 2, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#95-pilas-lifo).

## Pregunta 13 · D

Un parámetro `out` permite entregar un valor al llamador mediante una variable que puede llegar sin inicializar. El método debe asignarla antes de devolver el control normalmente. [Bloque III, tema 2, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#63-parámetros-por-valor-y-por-referencia).

## Pregunta 14 · A

La cabecera `<stdio.h>` declara `printf`, que escribe salida formateada. Forma parte de las operaciones de entrada y salida de la biblioteca estándar de C. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 15 · B

Merge sort divide la secuencia, ordena las subsecuencias y fusiona sus resultados ordenados. La fusión selecciona de forma sucesiva el menor elemento pendiente de ambas partes. [Bloque III, tema 2, § 8.8.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#883-ordenación-por-mezcla-y-rápida).

## Pregunta 16 · D

Los nombres `intN_t` designan tipos de ancho exacto con signo. El prefijo `uint` identifica la versión sin signo. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 17 · D

Si una función ordinaria de Python contiene `yield`, llamarla devuelve un generador. Cuando se obtiene un elemento, `yield` entrega su valor y conserva el estado para reanudar la ejecución. [Bloque III, tema 2, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#65-diseño-de-contratos-y-descomposición-de-problemas).

## Pregunta 18 · C

La variable conserva la misma referencia una vez inicializada. El objeto `ArrayList` al que apunta sigue admitiendo cambios en su contenido. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 19 · C

La cláusula `throws` enumera las excepciones declaradas por el método. La instrucción `throw` se ejecuta en el lugar donde se produce un lanzamiento explícito. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 20 · D

El módulo `decimal` incluye el tipo `Decimal` y un contexto que controla la precisión y el redondeo de las operaciones. [Bloque III, tema 2, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#24-representación-de-reales-y-texto).

## Pregunta 21 · A

El método `Integer.parseInt` convierte la representación decimal válida en un `int` primitivo. Una entrada con formato incorrecto o fuera de rango provoca `NumberFormatException`. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias).

## Pregunta 22 · A

La biblioteca de Java utiliza `IOException` y sus subclases para comunicar numerosos fallos de entrada y salida. Es una excepción comprobada que debe capturarse o declararse cuando corresponda. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 23 · A

En C#, `long` es el alias de `System.Int64`. Ambos nombres designan un entero con signo de 64 bits. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 24 · A

Las dos secuencias admiten lectura, longitud e iteración. Solo `bytearray` permite modificar un elemento existente por índice. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 25 · A

En una declaración local de C11, `static` hace que el objeto tenga duración de almacenamiento estática. El nombre sigue limitado al ámbito del bloque. [Bloque III, tema 2, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#64-alcance-tiempo-de-vida-y-pila-de-llamadas).

## Pregunta 26 · B

Los índices válidos empiezan en 0 y terminan en longitud menos uno. En Java, el índice −1 provoca `ArrayIndexOutOfBoundsException`. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 27 · C

En Java, `>>>` desplaza a la derecha y rellena con ceros las posiciones de mayor peso. `>>` conserva el signo al rellenarlas. [Bloque III, tema 2, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#34-operadores-sobre-bits-y-otros-operadores).

## Pregunta 28 · D

La última forma recorre `nueva_linea` y añade sus dos valores por separado. En las otras tres, la lista original recibe un único elemento que es a su vez una lista. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 29 · B

En C11, `strtol` convierte la porción inicial válida de una cadena en un `long`. Su parámetro de salida permite localizar dónde se detuvo la conversión. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias).

## Pregunta 30 · D

Una expresión `lambda` crea una función a partir de una sola expresión. La función resultante se puede pasar directamente como argumento. [Bloque III, tema 2, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#65-diseño-de-contratos-y-descomposición-de-problemas).

## Pregunta 31 · D

La biblioteca estándar de C declara `sqrt` en la cabecera `<math.h>`. La función calcula la raíz cuadrada del argumento. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 32 · D

La clave 7 ocupa los índices 1 y 2. El contrato de `Arrays.binarySearch` permite devolver una coincidencia cualquiera cuando existen valores repetidos. [Oracle, API de Arrays en Java SE 17](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Arrays.html) · [Bloque III, tema 2, § 8.6](../../bloque-03-desarrollo-de-sistemas/tema-02.md#86-búsqueda-binaria).

## Pregunta 33 · A

El tamaño de `std::array` forma parte de su tipo y se fija en la declaración. Un contenedor dinámico como `std::vector` puede crecer. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 34 · C

Las tres iteraciones exteriores ejecutan dos veces el cuerpo interior. El incremento se realiza seis veces. [Bloque III, tema 2, § 5.7](../../bloque-03-desarrollo-de-sistemas/tema-02.md#57-bucles-anidados).

## Pregunta 35 · A

La cabecera `<vector>` declara `std::vector`. Para enteros como `int`, ofrece elementos contiguos y acceso aleatorio, con tamaño modificable. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 36 · C

La función `strcmp` compara dos cadenas de C hasta su primera diferencia o terminador. El signo del resultado indica cuál precede a la otra en orden lexicográfico. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 37 · C

La semántica de `memmove` preserva los bytes originales cuando las regiones se solapan. `memcpy` requiere regiones que no se solapen. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 38 · A

La instrucción `continue` omite el resto del cuerpo de la iteración actual. El bucle pasa al punto desde el que decide o inicia la iteración siguiente. [Bloque III, tema 2, § 5.8](../../bloque-03-desarrollo-de-sistemas/tema-02.md#58-salidas-anticipadas-y-errores-frecuentes).

## Pregunta 39 · D

La búsqueda por interpolación estima el índice a partir de la posición del objetivo en el intervalo de valores de los extremos. La búsqueda binaria elige el índice central del intervalo de posiciones. [Bloque III, tema 2, § 8.7](../../bloque-03-desarrollo-de-sistemas/tema-02.md#87-elección-de-un-algoritmo-de-búsqueda).

## Pregunta 40 · C

Un `frozenset` es inmutable y carece de `add`. La unión calcula un nuevo conjunto inmutable y conserva el original. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 41 · B

En Python, `nonlocal` hace referencia a un nombre ya vinculado en una función envolvente. Permite reasignarlo desde la función interna. [Bloque III, tema 2, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#64-alcance-tiempo-de-vida-y-pila-de-llamadas).

## Pregunta 42 · A

Fortran se diseñó para expresar fórmulas y cálculos numéricos en aplicaciones científicas y de ingeniería. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 43 · B

Un método Java declarado `native` se implementa en código nativo. La declaración Java especifica su firma sin incluir un cuerpo Java. [Bloque III, tema 2, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#65-diseño-de-contratos-y-descomposición-de-problemas).

## Pregunta 44 · B

El calificador `volatile` expresa que un objeto puede cambiar por causas ajenas al flujo normal del programa, como un registro de hardware. Los accesos a ese objeto deben respetar la semántica de los accesos volátiles. [Bloque III, tema 2, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#64-alcance-tiempo-de-vida-y-pila-de-llamadas).

## Pregunta 45 · B

En C11, `struct` agrupa campos con almacenamiento separado dentro del mismo registro. Una `union` comparte almacenamiento entre sus miembros. [Bloque III, tema 2, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#91-registro-campos-tipos-y-acceso).

## Pregunta 46 · C

En C++17, `std::list` permite recorrer la colección en ambos sentidos con iteradores bidireccionales. Insertar o borrar un elemento con un iterador ya localizado tiene coste constante. [Bloque III, tema 2, § 9.4.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#943-listas-dobles-y-circulares).

## Pregunta 47 · D

Para enteros, `//` redondea el cociente hacia menos infinito. Como −5 ÷ 2 = −2,5, el resultado es −3. [Bloque III, tema 2, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#31-operadores-aritméticos-y-asignación).

## Pregunta 48 · C

En Python, `is` comprueba si dos referencias identifican el mismo objeto. `==` evalúa su igualdad según los tipos y los valores comparados. [Bloque III, tema 2, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#32-operadores-relacionales-y-lógicos).

## Pregunta 49 · B

`strlen` cuenta los caracteres de la cadena de C hasta el primer nulo. El byte terminador queda fuera del recuento. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 50 · D

La cabecera `<algorithm>` declara `std::sort`. Esta función ordena el intervalo de elementos delimitado por los iteradores recibidos. [Bloque III, tema 2, § 8.8.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#884-comparación-de-complejidades-de-ordenación).

## Pregunta 51 · C

En una `union`, los miembros ocupan una misma región de memoria. Una `struct` dispone de almacenamiento para sus distintos campos. [Bloque III, tema 2, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#91-registro-campos-tipos-y-acceso).

## Pregunta 52 · D

El método `Arrays.sort` ordena el array. En las sobrecargas de arrays de objetos que reciben un comparador, este determina el orden. [Bloque III, tema 2, § 8.8.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#884-comparación-de-complejidades-de-ordenación).

## Pregunta 53 · B

Python lanza `RecursionError` al detectar que se ha excedido la profundidad máxima de recursión. Revisar la condición de parada y el avance hacia ella permite identificar recursiones que no terminan. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 54 · D

El acceso por desreferenciación fuera de los límites tiene comportamiento indefinido en C11. Un puntero inmediatamente posterior al último elemento puede servir para delimitar el recorrido, pero desreferenciarlo sigue siendo inválido. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 55 · D

`Integer` es una clase de referencia que envuelve valores del tipo primitivo `int`. Esa distinción permite que una referencia de tipo `Integer` tome el valor `null`. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 56 · A

La función `sorted` crea una lista nueva a partir de los elementos recibidos. `list.sort()` aplica la ordenación sobre la lista original. [Bloque III, tema 2, § 8.8.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#884-comparación-de-complejidades-de-ordenación).

## Pregunta 57 · A

COBOL se orientó al tratamiento de datos empresariales, como el procesamiento de registros y la producción de informes. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 58 · A

Prolog representa conocimiento mediante hechos y reglas. Las consultas permiten deducir si una relación se cumple y con qué valores. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 59 · C

Un parámetro `ref` de C# recibe una variable inicializada por referencia. El método puede leer su contenido y modificar la misma variable del llamador. [Bloque III, tema 2, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#63-parámetros-por-valor-y-por-referencia).

## Pregunta 60 · C

`sizeof` devuelve el tamaño de un tipo u objeto en bytes de C. La unidad satisface `sizeof(char) == 1`. [Bloque III, tema 2, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#34-operadores-sobre-bits-y-otros-operadores).

## Pregunta 61 · D

Un miembro declarado `static` pertenece a la clase. Su acceso no requiere una instancia concreta. [Bloque III, tema 2, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#64-alcance-tiempo-de-vida-y-pila-de-llamadas).

## Pregunta 62 · C

El primer argumento pasa a ser el divisor, 18. El segundo es el resto de dividir 30 entre 18, que vale 12. [Bloque III, tema 2, § 7.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#75-ejemplo-de-reducción-máximo-común-divisor).

## Pregunta 63 · C

`Arrays`, `Collections` y `Scanner` pertenecen al paquete `java.util`. Las dos primeras ofrecen operaciones auxiliares y la última permite leer y analizar entradas. [Bloque III, tema 2, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#93-registros-anidados-y-tipos-abstractos-de-datos).

## Pregunta 64 · B

La cabecera `<iostream>` declara `std::cout`. Este objeto representa el flujo estándar de salida de C++. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 65 · C

`String.substring` devuelve una parte de la cadena. En la sobrecarga con dos índices, el inicial se incluye y el final se excluye. [Bloque III, tema 2, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#24-representación-de-reales-y-texto).

## Pregunta 66 · D

La fórmula equivocada produce un resultado distinto del requerido aunque el programa se ejecute normalmente. El fallo está en la lógica del cálculo. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 67 · C

`template` introduce una plantilla en C++. Permite definir funciones y clases que se instancian con tipos u otros argumentos admitidos. [Bloque III, tema 2, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#65-diseño-de-contratos-y-descomposición-de-problemas).

## Pregunta 68 · C

`std::vector::at` verifica que la posición esté dentro del rango del contenedor. Si la comprobación falla, lanza `std::out_of_range`. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 69 · A

Scratch permite construir programas mediante bloques visuales que se encajan. Su entorno se utiliza para introducir conceptos de programación. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 70 · D

Cuando una operación necesita una instancia y la referencia es nula, .NET produce `NullReferenceException`. La referencia nula carece del objeto necesario para esa operación. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 71 · A

El cuerpo de una función en Python debe contener una instrucción. `pass` satisface esa exigencia sintáctica y se ejecuta sin efectos. [Bloque III, tema 2, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#44-selección-múltiple-y-condiciones-anidadas).

## Pregunta 72 · B

`_Bool` es el tipo lógico incorporado en C11. El nombre `bool` en esa versión se obtiene a través de la cabecera `<stdbool.h>`. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 73 · A

La cabecera `<limits.h>` define `INT_MAX`, el mayor valor que puede representar el tipo `int` de esa implementación. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 74 · C

Por defecto, `zip` empareja elementos por posición y se detiene cuando se agota el iterable más corto. El valor 6 corresponde a C y D queda sin pareja. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 75 · A

Un `dict` asocia claves con valores. El acceso mediante una clave recupera el valor asociado a ella. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados) y [Bloque III, tema 2, § 9.9](../../bloque-03-desarrollo-de-sistemas/tema-02.md#99-tablas-hash-y-búsqueda-por-clave).

## Pregunta 76 · B

Java pasa la referencia por valor. Reasignar la copia local cambia solo el parámetro. Una modificación del objeto sí puede ser visible desde el llamador. [Bloque III, tema 2, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#63-parámetros-por-valor-y-por-referencia).

## Pregunta 77 · B

Vala utiliza GObject, el sistema de objetos de GLib. Este proporciona la base para tipos, propiedades y señales. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 78 · A

Una deque admite insertar y extraer en ambos extremos. Según el extremo elegido para cada operación, puede usarse como cola o como pila. [Bloque III, tema 2, § 9.6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#963-deque-y-cola-de-prioridad).

## Pregunta 79 · A

El método acepta dígitos decimales precedidos opcionalmente de un signo. La letra final de `"12x"` impide interpretar toda la cadena y produce `NumberFormatException`. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias).

## Pregunta 80 · A

En C# 12, `params` permite declarar un parámetro de tipo array al final de la lista. El llamador puede proporcionar los elementos como argumentos separados. [Bloque III, tema 2, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#63-parámetros-por-valor-y-por-referencia).

## Pregunta 81 · D

La propiedad de `unique_ptr` es exclusiva. Puede transferirse mediante movimiento, pero el constructor de copia está deshabilitado. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 82 · A

Cada llamada recursiva activa ocupa espacio en la pila. Si se agota ese espacio, Java puede lanzar `StackOverflowError`. [Bloque III, tema 2, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#71-concepto-y-condiciones-de-terminación) y [Bloque III, tema 2, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#64-alcance-tiempo-de-vida-y-pila-de-llamadas).

## Pregunta 83 · B

El tipo `char` almacena una unidad UTF-16 de 16 bits sin signo. Su intervalo va de 0 a 65535. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 84 · D

En un array de longitud `n`, el último índice válido es `n - 1`. Acceder a `datos[datos.Length]` alcanza la primera posición inválida y provoca `IndexOutOfRangeException`. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad) y [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 85 · A

Haskell se asocia a la programación funcional pura y a la evaluación perezosa. Las expresiones se evalúan cuando es necesario usar su resultado. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 86 · C

`enum` declara una enumeración con constantes identificadas por nombres. En C11, esos enumeradores representan valores enteros. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 87 · D

Python lanza `NameError` cuando evalúa un nombre al que no puede asociar una definición en los ámbitos aplicables. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 88 · D

`decimal` es el alias de `System.Decimal` y ocupa 128 bits. Su representación decimal de precisión finita es apropiada para importes monetarios. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados) y [Bloque III, tema 2, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#24-representación-de-reales-y-texto).

## Pregunta 89 · D

El módulo `collections` de Python incluye `deque` para operar en ambos extremos y `Counter` para contar elementos por clave. [Bloque III, tema 2, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#93-registros-anidados-y-tipos-abstractos-de-datos).

## Pregunta 90 · B

Una tupla conserva las referencias a los elementos establecidos al crearla. Puede contener objetos mutables, cuyo contenido puede cambiar sin cambiar la secuencia de referencias. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 91 · A

La indexación de una clave ausente lanza `KeyError`. `get` devuelve `None` si no se facilita otro valor de reserva. [Bloque III, tema 2, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#93-registros-anidados-y-tipos-abstractos-de-datos).

## Pregunta 92 · D

El espacio de nombres `System.Collections.Generic` reúne las colecciones genéricas de .NET. Incluye la lista `List<T>` y el diccionario `Dictionary<TKey,TValue>`. [Bloque III, tema 2, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#93-registros-anidados-y-tipos-abstractos-de-datos).

## Pregunta 93 · D

AOP encapsula responsabilidades transversales para aplicarlas a operaciones de varias clases. [Bloque III, tema 2, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#12-clasificación-de-los-lenguajes).

## Pregunta 94 · C

`free` libera un bloque de memoria dinámica obtenido con una función de reserva compatible, como `malloc` o `calloc`. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 95 · D

Una función `constexpr` de C++17 puede intervenir en una expresión constante si la llamada satisface sus requisitos. También puede invocarse durante la ejecución. [Bloque III, tema 2, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#65-diseño-de-contratos-y-descomposición-de-problemas).

## Pregunta 96 · D

El analizador sintáctico comprueba que la secuencia de elementos del programa cumple la gramática. Una construcción incompatible con ella produce un error sintáctico. [Bloque III, tema 2, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#13-traducción-y-ejecución) y [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 97 · A

La función `realloc` solicita redimensionar una reserva previa. Puede moverla a otra dirección y, si falla para un tamaño positivo, la reserva original sigue siendo válida. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 98 · C

`int` acepta una cadena con una representación válida de entero. Para una cadena de tipo correcto con contenido no convertible, Python lanza `ValueError`. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias) y [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 99 · B

En C y C++, `do-while` ejecuta el cuerpo antes de evaluar la condición de continuidad. El cuerpo se ejecuta al menos una vez. [Bloque III, tema 2, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#53-bucle-repetir-comprobación-posterior).

## Pregunta 100 · C

La función `enumerate` produce pares de contador y elemento durante el recorrido. El contador empieza en cero de forma predeterminada. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 101 · C

do…while evalúa la condición después del cuerpo; por eso ejecuta al menos una iteración. [Bloque III, tema 2, § 5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#5-bucles-e-iteración) · [INAP · 2021-11-06 · pregunta 38](../../examenes/tai-l-2021.json).

## Pregunta 102 · D

6 es 110 y 3 es 011; XOR da 101, que vale 5. [Bloque III, tema 2, § 3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#3-operadores-y-expresiones) · [INAP · 2021-11-06 · pregunta 46](../../examenes/tai-l-2021.json).

## Pregunta 103 · D

Python delimita los bloques mediante sangría coherente, no llaves ni palabras de cierre. [Bloque III, tema 2, § 4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#4-estructuras-de-control-e-instrucciones-condicionales) · [INAP · 2021-11-06 · pregunta 51](../../examenes/tai-l-2021.json).

## Pregunta 104 · C

Un transpilador traduce código fuente de un lenguaje o versión a otro, no combina necesariamente interpretación y compilación. [Bloque III, tema 2, § 1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#1-fundamentos-de-la-programación) · [INAP · 2023-09-17 · pregunta 38](../../examenes/tai-l-2023.json).

## Pregunta 105 · C

La sobrecarga permite declarar funciones con el mismo nombre diferenciadas por sus parámetros. [Bloque III, tema 2, § 6](../../bloque-03-desarrollo-de-sistemas/tema-02.md#6-procedimientos-funciones-y-parámetros) · [INAP · 2023-09-17 · pregunta 39](../../examenes/tai-l-2023.json).

## Pregunta 106 · C

Con a=1 y c=3, a==c es falso; NOT lo convierte en verdadero y c>b (3>2) también es verdadero. [Bloque III, tema 2, § 3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#3-operadores-y-expresiones) · [INAP · 2024-12-14 · pregunta 34](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · C

Pasar por referencia permite a la función acceder a la variable del llamador y modificarla. [Bloque III, tema 2, § 6](../../bloque-03-desarrollo-de-sistemas/tema-02.md#6-procedimientos-funciones-y-parámetros) · [INAP · 2024-12-14 · pregunta 35](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · D

Cada iteración incrementa x, lo imprime y lo decrementa: retorna a cero y nunca deja de cumplir x<100. [Bloque III, tema 2, § 5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#5-bucles-e-iteración) · [INAP · 2024-12-14 · pregunta 36](../../examenes/tai-l-2024-a.json).

## Pregunta 109 · A

10+4=14, que es par; la condición es verdadera y se evalúa c+4=8. [Bloque III, tema 2, § 3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#3-operadores-y-expresiones) · [INAP · 2026-05-23 · pregunta 40](../../examenes/tai-l-2026-a.json).
