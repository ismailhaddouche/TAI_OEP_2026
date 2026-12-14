# Anexo explicativo de supuestos · Supuesto 8. Desarrollo de una aplicación para asignar y revisar expedientes

[Enunciado y cuestionario](../../practico/supuesto-08-enunciado.md) · [Solucionario](../../practico/supuesto-08-solucion.md)

## Pregunta 1 · D

Los bits activos tienen pesos 16, 4 y 2. Como el indicador se interpreta sin signo, su valor es 22. [Bloque II, tema 1, § 2.3.1](../../bloque-02-tecnologia-basica/tema-01.md#231-conversión-entre-bases).

## Pregunta 2 · C

El modelo une Expediente y Revisor mediante una línea de asociación con multiplicidades en los extremos. La relación vincula instancias de ambas clases. [Bloque III, tema 4, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#63-asociación-y-multiplicidades).

## Pregunta 3 · B

La multiplicidad junto a Expediente es 0..*. Un revisor puede no tener expedientes asignados o tener uno o más. [Bloque III, tema 4, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#63-asociación-y-multiplicidades).

## Pregunta 4 · A

La multiplicidad del extremo Revisor es 0..1. Asociar un segundo revisor sin sustituir el primero excede el máximo permitido. [Bloque III, tema 4, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#63-asociación-y-multiplicidades).

## Pregunta 5 · B

La cola de prioridad permite añadir nuevos expedientes y extraer en cada turno el de mayor prioridad. En un montículo máximo, ese expediente está en la raíz. [Bloque II, tema 3, § 1.8](../../bloque-02-tecnologia-basica/tema-03.md#18-colas-de-prioridad-y-montículos).

## Pregunta 6 · D

La secuencia lleva el expediente de Borrador a Presentado, después a En revisión y a Pendiente de subsanación. El evento corregir lo devuelve a Presentado. [Bloque III, tema 4, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#73-máquinas-de-estados).

## Pregunta 7 · A

El fragmento combinado alt modela caminos alternativos. Se ejecuta el operando cuya guarda corresponda al resultado de la comprobación. [Bloque III, tema 4, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#72-diagramas-de-secuencia).

## Pregunta 8 · B

El servicio depende del contrato Repositorio. La implementación concreta se proporciona desde fuera y queda separada de las reglas de negocio. [Bloque III, tema 4, § 4.2.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#421-segregación-de-interfaces-e-inversión-de-dependencias).

## Pregunta 9 · A

Dividir consulta y modificación permite que una vista de solo lectura dependa exclusivamente de las operaciones que utiliza. Esa es la segregación de interfaces. [Bloque III, tema 4, § 4.2.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#421-segregación-de-interfaces-e-inversión-de-dependencias).

## Pregunta 10 · C

La implementación añade una precondición al rechazar entradas que admite el contrato. Por ese motivo no puede sustituir a la original en todos sus usos válidos. [Bloque III, tema 4, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#42-principios-solid).

## Pregunta 11 · D

El modelo declara la operación `buscar(long id)` en el repositorio. El servicio delega la consulta en r con el identificador recibido y devuelve el Expediente resultante. [Bloque III, tema 4, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#96-patrones-arquitectónicos-y-de-aplicación).

## Pregunta 12 · C

El componente actúa como sujeto observado y comunica un cambio de estado a sus suscriptores. Observer permite definir esa relación entre un sujeto y varios observadores. [Bloque III, tema 4, § 9.4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#942-observer).

## Pregunta 13 · C

`forEach` recorre la lista en su orden y la expresión lambda ejecuta `accept(estado)` en cada consumidor. Todos reciben el mismo estado validado. [Bloque III, tema 4, § 9.4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#942-observer) y [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 14 · A

Abstract Factory proporciona una interfaz para crear familias de objetos relacionados. Cada fábrica concreta crea el presentador y el exportador compatibles con su formato. [Bloque III, tema 4, § 9.2.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#922-abstract-factory-builder-y-prototype).

## Pregunta 15 · C

Memento captura el estado que el expediente puede restaurar más tarde. El historial conserva la instantánea sin depender de su representación interna. [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 16 · A

El controlador interpreta la acción, invoca el servicio y selecciona cómo presentar el resultado. La vista se ocupa de mostrar la información. [Bloque III, tema 4, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#96-patrones-arquitectónicos-y-de-aplicación).

## Pregunta 17 · B

Extraer un método altera la estructura interna para eliminar duplicación y mantiene el resultado observable. Es una refactorización. [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas).

## Pregunta 18 · A

Mockito crea dobles de objetos Java y permite programar que una llamada concreta devuelva un valor mediante `when(...).thenReturn(...)`. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 19 · B

`DispatcherServlet` es el controlador frontal de Spring MVC. Recibe las peticiones y delega su tratamiento en los componentes configurados. [Bloque III, tema 5, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#15-bibliotecas-estándar-y-herramientas-externas).

## Pregunta 20 · D

Las pruebas de transición de estados comprueban el resultado ante eventos válidos o inválidos para un estado dado. Archivar justo después de presentar debe mantener el estado Presentado. [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba) y [Bloque III, tema 4, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#73-máquinas-de-estados).
