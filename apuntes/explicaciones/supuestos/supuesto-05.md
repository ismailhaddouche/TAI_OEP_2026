# Anexo explicativo de supuestos · Supuesto 5. Desarrollo de una aplicación para importar y validar registros de inventario

[Enunciado y cuestionario](../../practico/supuesto-05-enunciado.md) · [Solucionario](../../practico/supuesto-05-solucion.md)

## Pregunta 1 · B

El bit de mayor peso vale 1. Para obtener el valor con signo en ocho bits, se resta 256 al valor sin signo 246, con resultado −10. [Bloque II, tema 1, § 2.4](../../bloque-02-tecnologia-basica/tema-01.md#24-representación-de-números-enteros).

## Pregunta 2 · A

El puntero p apunta al primer elemento. Sumarle 1 lo desplaza una posición de tipo int y la asignación mediante desreferencia cambia solo el segundo elemento. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 3 · A

La instrucción `continue` omite los índices pares 0 y 2. Se acumulan a[1] y a[3], que valen 3 y 5, respectivamente. [Bloque III, tema 2, § 5.8](../../bloque-03-desarrollo-de-sistemas/tema-02.md#58-salidas-anticipadas-y-errores-frecuentes).

## Pregunta 4 · B

R1 suma los restos de las divisiones sucesivas entre dos. La traza de argumentos es 13, 6, 3, 1 y 0. Los restos aportados son 1, 0, 1 y 1. [Bloque III, tema 2, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#71-concepto-y-condiciones-de-terminación).

## Pregunta 5 · C

Las tres claves producen el índice inicial 2. La clave 12 ocupa esa posición y el sondeo lineal sitúa 17 en la posición libre 3. La clave 22 ocupa después la 4. [Bloque II, tema 3, § 1.10](../../bloque-02-tecnologia-basica/tema-03.md#110-conjuntos-diccionarios-y-tablas-hash).

## Pregunta 6 · C

El cociente entre el tamaño del array local y el de uno de sus elementos da su número de elementos. En este contexto, el operando de `sizeof` conserva el tipo array. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento) y [Bloque III, tema 2, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#34-operadores-sobre-bits-y-otros-operadores).

## Pregunta 7 · A

AddressSanitizer detecta durante la ejecución los accesos a bloques dinámicos liberados. El informe localiza la operación de memoria que infringe la vida útil del bloque. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 8 · C

`int& r = a;` vincula r como referencia lvalue al objeto a. Una asignación posterior a r modifica ese mismo entero. [Bloque III, tema 2, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#63-parámetros-por-valor-y-por-referencia).

## Pregunta 9 · D

El método de la clase base es virtual y el objeto efectivo es Especial. La llamada usa la sobrescritura, que suma 2 al argumento 10. [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos).

## Pregunta 10 · B

En la diagonal principal, los índices de fila y columna coinciden. El incremento exige además que el elemento de esa posición sea estrictamente positivo. [Bloque III, tema 2, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#84-matrices-y-arrays-multidimensionales) y [Bloque III, tema 2, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#32-operadores-relacionales-y-lógicos).

## Pregunta 11 · C

Se imprime A y la conversión de x lanza `NumberFormatException` antes de imprimir B. El manejador imprime C y el bloque `finally` imprime F. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias) y [Bloque III, tema 5, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#13-particularidades-del-lenguaje).

## Pregunta 12 · A

El límite superior Number permite leer un elemento como Number. El tipo concreto de elemento sigue siendo desconocido a través de esa referencia, de modo que no se le puede añadir un Integer no nulo. [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 13 · B

`put` asigna a una clave el valor indicado. Si el mapa ya contiene la clave A, sustituye el valor anterior por 20. [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 14 · D

La rebanada completa construye una lista distinta con los mismos elementos. Reasignar el elemento de índice 0 de a no cambia la posición correspondiente de b. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 15 · B

El paso 2 produce los valores 1, 3 y 5 y excluye el límite 6. El acumulador suma 2, 4 y 6. [Bloque III, tema 2, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#54-bucle-para-recorrido-controlado).

## Pregunta 16 · D

`zip` empareja elementos por posición y la comprensión construye una lista con la suma de cada par. Como ambas entradas tienen la misma longitud, se utiliza cada elemento una vez. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento).

## Pregunta 17 · A

GDB permite detener la ejecución antes de la instrucción que accede al array y consultar el valor actual de la variable indice. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 18 · C

La búsqueda compara sucesivamente 4, 1 y 3. La primera coincidencia se encuentra en el índice 2, contando desde cero. [Bloque III, tema 2, § 8.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#85-búsqueda-secuencial).

## Pregunta 19 · C

La primera comparación descarta índices negativos y la segunda excluye la longitud y todos los valores superiores. La condición debe cumplirse antes de acceder al array. [Bloque III, tema 2, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#81-concepto-índices-y-almacenamiento) y [Bloque III, tema 2, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#32-operadores-relacionales-y-lógicos).

## Pregunta 20 · D

El vector vacío termina sin coincidencias y devuelve −1. En el vector con repeticiones, el primer elemento ya coincide y el algoritmo devuelve 0. [Bloque III, tema 2, § 8.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#85-búsqueda-secuencial).
