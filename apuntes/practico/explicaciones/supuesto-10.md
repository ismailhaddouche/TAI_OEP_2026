# Anexo explicativo de supuestos · Supuesto 10. Cursos e inscripciones del personal

[Enunciado y cuestionario](../supuesto-10-enunciado.md) · [Solucionario](../supuesto-10-solucion.md)

## Pregunta 1 · D

PNG de color verdadero permite almacenar los canales rojo, verde y azul con 8 bits por canal y compresión sin pérdidas. BMP con `BI_RGB` carece de compresión, JPEG de línea base aplica compresión con pérdidas y cada imagen GIF utiliza una paleta de hasta 256 colores. [Bloque II, tema 2, § 5.3](../../bloque-02-tecnologia-basica/tema-02.md#53-formatos-tratamiento-y-reconocimiento) y [tema 3, § 4.4](../../bloque-02-tecnologia-basica/tema-03.md#44-formatos-de-imagen).

## Pregunta 2 · A

El par `(curso_id, persona_id)` determina la nota y, a través de las dependencias del curso y la persona, todos los demás atributos de `R`. Quitar cualquiera de los dos identificadores impide determinar el otro. [Bloque III, tema 1, § 3.2.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#322-superclave-y-clave-candidata).

## Pregunta 3 · A

El curso determina la unidad y esta determina su nombre. La descomposición conserva `unidad_id` en la relación de cursos y `unidad_nombre` en la de unidades. [Bloque III, tema 1, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#62-dependencias-completas-parciales-y-transitivas).

## Pregunta 4 · D

La comprensión `{d['curso_id'] for d in datos}` extrae el identificador de cada diccionario e inserta el valor en un conjunto, que conserva una sola ocurrencia de cada valor. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 5 · A

`LEFT JOIN` conserva la fila de cada curso y la condición `c.id = i.curso_id` enlaza sus inscripciones. En un curso sin inscripciones, las columnas de la derecha quedan a `NULL` y la nota media también resulta nula. [Bloque III, tema 3, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#43-left-join-right-join-y-full-outer-join).

## Pregunta 6 · C

Los hilos del importador comparten el espacio de direcciones virtuales de su proceso. Cada hilo conserva su pila, su contador de programa y su contexto de registros. [Bloque II, tema 4, § 2.1](../../bloque-02-tecnologia-basica/tema-04.md#21-procesos-e-hilos).

## Pregunta 7 · C

`PARTITION BY curso_id` reinicia el ranking en cada curso. `ORDER BY nota DESC` sitúa las notas mayores primero y `DENSE_RANK` asigna rangos iguales a los empates, sin huecos posteriores. Las notas 90, 90 y 70 reciben rangos 1, 1 y 2. [Bloque III, tema 3, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-03.md#66-funciones-de-ventana).

## Pregunta 8 · B

Antes de Q3, el curso 10 tiene una plaza. Es la única fila que cumple simultáneamente `id = 10` y `plazas > 0`. La actualización le resta una plaza y la transacción deja el valor en cero. [Bloque III, tema 3, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#71-insert-update-y-delete).

## Pregunta 9 · B

En U1, la línea discontinua con triángulo hueco hacia `Exportador` indica que la clase `ExportadorCsv` realiza la interfaz. [Bloque III, tema 4, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#66-generalización-y-realización).

## Pregunta 10 · D

Command encapsula una solicitud y sus parámetros en un objeto. La cola puede guardar ese objeto y diferir la ejecución de la exportación. [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 11 · D

Al recuperar una entidad en la transacción activa de J1, `PESSIMISTIC_WRITE` solicita un bloqueo pesimista de escritura. [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 12 · C

En E1, el contenedor suspende la transacción del invocador y abre otra para ejecutar el método. Al terminar la invocación se reanuda la anterior. [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 13 · B

H2 es un gestor relacional implementado en Java que puede abrir bases de datos en memoria y ofrece un controlador JDBC. [Bloque II, tema 5, § 1.3](../../bloque-02-tecnologia-basica/tema-05.md#13-tecnologías-por-modelo).

## Pregunta 14 · A

La comparación fuerte de `If-Match` falla porque el cliente presenta `"v7"` y la representación actual tiene `"v8"`. Como es el primer envío y los demás requisitos se cumplen, el servidor responde `412 Precondition Failed` sin aplicar el cambio. [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 15 · B

En una respuesta `201 Created`, `Location` comunica la URI del recurso principal creado. El contrato de la API establece que se devuelve la URI del curso 31. [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 16 · A

`Object.keys` obtiene los identificadores como cadenas. `filter` conserva las claves cuyo valor asociado es verdadero y `map(Number)` convierte esas claves a números en el mismo orden. [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 17 · B

Lighthouse reúne en la auditoría de una página las categorías de rendimiento, accesibilidad, buenas prácticas y SEO. Puede ejecutarse desde Chrome DevTools. [Bloque III, tema 8, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-08.md#36-evaluación-de-accesibilidad).

## Pregunta 18 · C

`assertThrows` ejecuta la llamada aplazada en la lambda y verifica que la excepción es del tipo esperado o un subtipo. El valor 21 está fuera del intervalo y el método del supuesto lanza `IllegalArgumentException`. [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas).

## Pregunta 19 · B

Un identificador de correlación permite enlazar eventos de una misma operación. Limitar los demás campos a los necesarios reduce la exposición de datos personales en los registros. [Bloque III, tema 8, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-08.md#64-autenticación-sesiones-y-datos).

## Pregunta 20 · C

El análisis de valores límite toma los extremos válidos 1 y 20 y los valores inmediatamente exteriores 0 y 21. El conjunto comprueba la transición entre entradas admitidas y rechazadas. [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).
