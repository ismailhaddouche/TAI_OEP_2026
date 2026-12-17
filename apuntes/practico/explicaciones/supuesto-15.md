# Anexo explicativo de supuestos · Supuesto 15. Desarrollo de una aplicación para registrar y aprobar solicitudes internas de material

[Enunciado y cuestionario](../supuesto-15-enunciado.md) · [Solucionario](../supuesto-15-solucion.md)

## Pregunta 1 · A

El servicio debe declarar el campo mediante la interfaz Notificador. Así puede recibir cualquier implementación compatible sin conocer cómo entrega el aviso. [Bloque III, tema 4, § 4.2.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#421-segregación-de-interfaces-e-inversión-de-dependencias).

## Pregunta 2 · D

El getter público devuelve la cantidad almacenada sin exponer el atributo privado ni proporcionar una operación que cambie su valor. [Bloque III, tema 4, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#22-atributos-y-métodos).

## Pregunta 3 · C

Las cantidades inválidas pertenecen a uno de dos intervalos disjuntos, por debajo de 1 o por encima de 100. La disyunción los cubre y deja fuera los límites válidos. [Bloque III, tema 2, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#32-operadores-relacionales-y-lógicos).

## Pregunta 4 · D

Sin cabecera, el desplazamiento del registro es su índice por la longitud fija. El índice 3 comienza en 3 × 24 = 72 bytes. [Bloque II, tema 3, § 2.2](../../bloque-02-tecnologia-basica/tema-03.md#22-registros-claves-y-bloqueo).

## Pregunta 5 · A

Cada proceso dispone de su propio espacio de direcciones virtuales. Dos espacios distintos pueden mapear una misma región física sin dejar de ser espacios independientes. [Bloque II, tema 4, § 2.1](../../bloque-02-tecnologia-basica/tema-04.md#21-procesos-e-hilos).

## Pregunta 6 · A

Según la Guía de Scrum de 2020, un elemento que todavía incumple la Definition of Done queda fuera del Incremento. HU-04 vuelve al Product Backlog para consideración futura. [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 7 · D

La columna tiene tres tarjetas y su límite es tres. Para iniciarse otra debe quedar antes una posición libre en esa columna. [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 8 · C

`mapToInt` convierte las líneas en un flujo de cantidades. Después el filtro conserva las cantidades de al menos 2 y `sum()` acumula las que pasan. [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 9 · A

La clase NotificadorCorreo implementa el contrato Notificador. El triángulo hueco y la línea discontinua del modelo indican realización de interfaz. [Bloque III, tema 4, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#66-generalización-y-realización).

## Pregunta 10 · B

La multiplicidad 1..* en el extremo de las líneas exige al menos una línea por solicitud. La colección vacía queda por debajo de ese mínimo. [Bloque III, tema 4, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#63-asociación-y-multiplicidades).

## Pregunta 11 · C

La composición expresa propiedad exclusiva de la parte respecto de su compuesto. La multiplicidad del modelo vincula cada línea a una sola solicitud propietaria. [Bloque III, tema 4, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#64-asociación-agregación-y-composición).

## Pregunta 12 · D

Strategy encapsula algoritmos alternativos bajo una interfaz. El servicio delega el cálculo en la estrategia seleccionada en tiempo de ejecución. [Bloque III, tema 4, § 9.4.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#941-strategy).

## Pregunta 13 · C

`git revert -m 1 c2` invierte la diferencia entre `c2` y `c1`, su primer padre, y registra otro commit. Los cambios independientes de `c3` se conservan. Con `--no-commit` se prepararía la inversión sin crear ese commit. [Git, git-revert](https://git-scm.com/docs/git-revert) · [Bloque III, tema 9, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#65-recuperación-y-conflictos).

## Pregunta 14 · B

Jenkins declara sus canalizaciones en un Jenkinsfile. El bloque pipeline organiza la ejecución por agentes, etapas y pasos. [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue).

## Pregunta 15 · B

Cada etapa del caso depende del éxito de la etapa anterior. Si fallan las pruebas unitarias, se bloquean las de integración, el empaquetado y el despliegue de pruebas. [Bloque III, tema 9, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#41-cicd-y-pipelines).

## Pregunta 16 · B

La entrega continua mantiene un artefacto probado y listo para desplegar. La aprobación manual separa esa preparación del despliegue en producción. [Bloque III, tema 9, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#41-cicd-y-pipelines).

## Pregunta 17 · C

El 0 representa la clase por debajo del mínimo, 50 pertenece a la clase válida y 101 cae por encima del máximo. El conjunto prueba un representante por clase. [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).

## Pregunta 18 · B

La medida solicitada divide las ramas ejecutadas por el total de ramas. Se cubrieron 6 de 8, que equivalen al 75 %. [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).

## Pregunta 19 · C

SonarQube analiza el código sin ejecutar la aplicación y evalúa el resultado con las condiciones del quality gate configurado. [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue).

## Pregunta 20 · A

La regresión vuelve a verificar funciones que ya operaban antes de la corrección. Su finalidad es detectar efectos adversos introducidos por el cambio. [Bloque III, tema 9, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#52-niveles-y-tipos).
