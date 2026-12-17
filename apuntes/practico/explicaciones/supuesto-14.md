# Anexo explicativo de supuestos · Supuesto 14. Desarrollo de una aplicación para clasificar y localizar solicitudes pendientes

[Enunciado y cuestionario](../supuesto-14-enunciado.md) · [Solucionario](../supuesto-14-solucion.md)

## Pregunta 1 · D

`addLast(id)` inserta por el extremo final. `pollFirst()` extrae por el extremo inicial y devuelve null si el deque está vacío. [Bloque III, tema 2, § 9.6.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#963-deque-y-cola-de-prioridad) y [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 2 · A

El último elemento introducido es el primero que sale, C3. Después se coloca C4 en la cima y la segunda extracción devuelve C4. [Bloque III, tema 2, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#95-pilas-lifo).

## Pregunta 3 · D

Las dos solicitudes de prioridad 1 son las primeras. En el empate sale antes S102, que llegó antes que S104, y después se atienden las prioridades 2 y 3. [Bloque II, tema 3, § 1.8](../../bloque-02-tecnologia-basica/tema-03.md#18-colas-de-prioridad-y-montículos).

## Pregunta 4 · C

La primera asignación enlaza nuevo con la antigua cabeza, incluso si es nula. La segunda cambia cabeza a nuevo y conserva la cadena anterior. [Bloque III, tema 2, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#94-listas-secuenciales-y-enlazadas).

## Pregunta 5 · B

La función visita primero el subárbol izquierdo, luego imprime la clave y finalmente visita el derecho. Ese recorrido en orden produce las claves ascendentes del árbol de búsqueda. [Bloque III, tema 2, § 9.7.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#972-recorridos-en-profundidad-y-anchura).

## Pregunta 6 · A

La búsqueda va a la derecha de 50, a la izquierda de 70 y a la derecha de 60. Ese último hijo está ausente y la función termina tras imprimir 50, 70 y 60. [Bloque III, tema 2, § 9.7](../../bloque-03-desarrollo-de-sistemas/tema-02.md#97-árboles-búsqueda-y-recorridos).

## Pregunta 7 · D

Desde A se encolan B y C. B añade D y E, y C encuentra E ya marcado y añade F. La extracción en orden de llegada imprime A, B, C, D, E y F. [Bloque III, tema 2, § 9.8](../../bloque-03-desarrollo-de-sistemas/tema-02.md#98-grafos-y-algoritmos-de-recorrido).

## Pregunta 8 · C

B1 agota su intervalo sin encontrar 23 y devuelve `-1`. En Java, 23 se insertaría delante de 31, en el índice 4, así que `Arrays.binarySearch` devuelve `-4 - 1 = -5`. [Bloque III, tema 2, § 8.6](../../bloque-03-desarrollo-de-sistemas/tema-02.md#86-búsqueda-binaria).

## Pregunta 9 · B

`get(id)` consulta la clave sin cambiar el diccionario. Si la clave falta y no se indica otro valor de reserva, devuelve None. [Bloque III, tema 2, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#93-registros-anidados-y-tipos-abstractos-de-datos).

## Pregunta 10 · D

Python evalúa primero ambos valores de la derecha y luego los asigna a sus destinos. Así se conservan los dos valores originales durante el intercambio. [Bloque III, tema 2, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#31-operadores-aritméticos-y-asignación).

## Pregunta 11 · B

El filtro conserva únicamente las solicitudes de prioridad 1. La operación terminal `count()` devuelve la cantidad de elementos como long. [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 12 · A

CMake lee la configuración del proyecto y genera el sistema de construcción adecuado para la plataforma y el generador elegido. Puede generar Makefiles o archivos de Ninja. [Bloque III, tema 9, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#22-construcción-y-dependencias).

## Pregunta 13 · C

Un entero es impar si su resto al dividirlo entre dos es distinto de cero. En C11 el resto de un impar negativo puede ser −1, por lo que compararlo solo con 1 sería insuficiente. [Bloque III, tema 2, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#31-operadores-aritméticos-y-asignación).

## Pregunta 14 · B

Al reducir n en una unidad por llamada se llega al caso base 0. Al regresar se suman 1, 2, 3 y 4, con resultado 10. [Bloque III, tema 2, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#71-concepto-y-condiciones-de-terminación).

## Pregunta 15 · C

El bucle acumula una vez cada entero entre 1 y n, que son los mismos sumandos de R1. Para n igual a cero no hay iteraciones y se conserva el resultado del caso base. [Bloque III, tema 2, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#71-concepto-y-condiciones-de-terminación) y [Bloque III, tema 2, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-02.md#54-bucle-para-recorrido-controlado).

## Pregunta 16 · A

El argumento `Integer.valueOf(20)` selecciona `remove(Object)` y la `ArrayList` elimina la primera aparición del valor. `remove(20)` intenta borrar el índice 20, `removeAll` borra ambas apariciones y `lastIndexOf(20)` devuelve el índice de la última. [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream) y [Bloque III, tema 4, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#34-sobrecarga-overloading).

## Pregunta 17 · B

Javadoc genera documentación de la API a partir de las declaraciones y comentarios Java, con etiquetas como `@param` y `@return`. [Bloque III, tema 9, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#23-documentación).

## Pregunta 18 · C

La asignación `b = a` deja ambos nombres referidos a la misma lista. Cambiar su primer elemento a través de b se observa también al imprimir a. [Bloque III, tema 2, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-02.md#25-tipado-conversiones-y-referencias).

## Pregunta 19 · D

Se consulta el contador anterior con valor de reserva cero. Tras sumarle uno, el resultado se guarda en la misma clave, ya exista o sea nueva. [Bloque III, tema 2, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#93-registros-anidados-y-tipos-abstractos-de-datos).

## Pregunta 20 · C

Cada registro anterior ocupa 32 bytes. Al empezar los índices por cero y carecer de cabecera, el índice 5 comienza después de 5 × 32 = 160 bytes. [Bloque II, tema 3, § 2.2](../../bloque-02-tecnologia-basica/tema-03.md#22-registros-claves-y-bloqueo).
