# Anexo explicativo de tests · III.2. Lenguajes de programación. Representación de tipos de datos. Operadores. Instrucciones condicionales. Bucles y recursividad. Procedimientos, funciones y parámetros. Vectores y registros. Estructura de un programa.

[Cuestionario y solucionario](../../tests/bloque-03-tema-02.md)

## Pregunta 2 · D

El operador `??` selecciona el valor de reserva cuando el operando izquierdo es nulo. La cadena vacía y un espacio son referencias válidas. [Bloque III, tema 2, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#34-operadores-sobre-bits-y-otros-operadores).

## Pregunta 8 · C

En Java, `long` es un entero de 64 bits con signo. Su extremo positivo es 2⁶³ − 1. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 16 · D

Los nombres `intN_t` designan tipos de ancho exacto con signo. El prefijo `uint` identifica la versión sin signo. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 18 · C

La variable conserva la misma referencia una vez inicializada. El objeto `ArrayList` al que apunta sigue admitiendo cambios en su contenido. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 24 · A

Las dos secuencias admiten lectura, longitud e iteración. Solo `bytearray` permite modificar un elemento existente por índice. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 26 · B

Los índices válidos empiezan en 0 y terminan en longitud menos uno. En Java, el índice −1 provoca `ArrayIndexOutOfBoundsException`. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 28 · D

La última forma recorre `nueva_linea` y añade sus dos valores por separado. En las otras tres, la lista original recibe un único elemento que es a su vez una lista. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 33 · A

El tamaño de `std::array` forma parte de su tipo y se fija en la declaración. Un contenedor dinámico como `std::vector` puede crecer. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 40 · C

Un `frozenset` es inmutable y carece de `add`. La unión calcula un nuevo conjunto inmutable y conserva el original. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 74 · C

Por defecto, `zip` empareja elementos por posición y se detiene cuando se agota el iterable más corto. El valor 6 corresponde a C y D queda sin pareja. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 76 · B

Java pasa la referencia por valor. Reasignar la copia local cambia solo el parámetro. Una modificación del objeto sí puede ser visible desde el llamador. [Bloque III, tema 2, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#63-parámetros-por-valor-y-por-referencia).

## Pregunta 79 · A

El método acepta dígitos decimales precedidos opcionalmente de un signo. La letra final de `"12x"` impide interpretar toda la cadena y produce `NumberFormatException`. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias).

## Pregunta 81 · D

La propiedad de `unique_ptr` es exclusiva. Puede transferirse mediante movimiento, pero el constructor de copia está deshabilitado. [Bloque III, tema 2, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#101-organización-general-de-un-programa).

## Pregunta 83 · B

El tipo `char` almacena una unidad UTF-16 de 16 bits sin signo. Su intervalo va de 0 a 65535. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 91 · A

La indexación de una clave ausente lanza `KeyError`. `get` devuelve `None` si no se facilita otro valor de reserva. [Bloque III, tema 2, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#93-registros-anidados-y-tipos-abstractos-de-datos).
