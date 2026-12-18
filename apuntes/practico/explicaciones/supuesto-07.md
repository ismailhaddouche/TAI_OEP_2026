# Anexo explicativo de supuestos · Supuesto 7. Desarrollo de una aplicación para gestionar incidencias y notificar su resolución

[Enunciado y cuestionario](../supuesto-07-enunciado.md) · [Solucionario](../supuesto-07-solucion.md)

## Pregunta 1 · D

MongoDB representa la proyección como documentos agrupados en colecciones. Los campos pueden contener otros documentos y arrays. [Bloque II, tema 5, § 5.3](../../bloque-02-tecnologia-basica/tema-05.md#53-documentos-y-mongodb).

## Pregunta 2 · B

El API Gateway recibe las solicitudes del cliente en una entrada común y las dirige al servicio que expone cada operación. [Bloque III, tema 6, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#41-soa-e-integración).

## Pregunta 3 · A

El estado 202 indica que el servidor acepta la petición para un procesamiento que aún no ha concluido. El identificador permite consultar su evolución y la aceptación no garantiza que el alta termine correctamente. [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado).

## Pregunta 4 · C

Repetir la misma sustitución mediante PUT conserva el mismo efecto pretendido sobre el subrecurso. Las respuestas y los efectos accesorios pueden diferir. [Bloque III, tema 6, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#62-métodos-http).

## Pregunta 5 · B

El operador `$elemMatch` aplica las dos condiciones a un único elemento de revisiones. El documento coincide cuando una revisión TEC tiene ocho puntos o más. [Bloque III, tema 3, § 1.1.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#111-consultas-y-operaciones-en-gestores-nosql).

## Pregunta 6 · A

La clave compuesta impide duplicar un evento para el mismo consumidor. Otros consumidores pueden registrar el mismo identificador de evento con su propia clave. [Bloque III, tema 1, § 3.2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#325-claves-simples-y-compuestas).

## Pregunta 7 · C

`publicado = FALSE` selecciona E1 y E3 y descarta E2. `ORDER BY evento_id` ordena ascendentemente esos identificadores. [Bloque III, tema 3, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-03.md#33-predicados-y-operadores) y [Bloque III, tema 3, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#32-duplicados-y-ordenación).

## Pregunta 8 · C

La combinación ya existe y coincide con el objetivo de conflicto. En PostgreSQL, `DO NOTHING` omite esa fila y el número de inserciones es cero. [Bloque III, tema 3, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-03.md#72-merge-y-operaciones-de-inserción-o-actualización).

## Pregunta 9 · D

La incidencia y su evento pendiente forman parte de la misma transacción local. El rollback previo a la confirmación revierte las dos inserciones. [Bloque III, tema 3, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-03.md#74-transacciones-y-propiedades-acid) y [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 10 · A

Con `NX`, la escritura solo puede ejecutarse si la clave está ausente. Como la clave existe, tampoco se aplica la nueva caducidad de 60 segundos. [Bloque III, tema 3, § 1.1.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#111-consultas-y-operaciones-en-gestores-nosql).

## Pregunta 11 · B

En Cache-Aside, la aplicación lee la caché y consulta el almacén cuando una entrada falta. Después incorpora a la caché el valor recuperado. [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 12 · D

Si Redis elimina la entrada después de guardar el cambio en MongoDB y no hay lecturas concurrentes, la siguiente consulta encuentra la caché vacía para esa clave y recarga la versión actualizada. [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 13 · A

La comprensión recorre las tuplas en su orden original y filtra por el estado situado en la posición 1. De cada tupla que pasa el filtro devuelve el identificador de la posición 0. [Bloque III, tema 2, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-02.md#22-tipos-de-datos-básicos-y-estructurados).

## Pregunta 14 · C

FIFO extrae los elementos en el mismo orden en que se incorporaron a una cola. El primero en entrar es el primero en salir. [Bloque II, tema 3, § 1.6](../../bloque-02-tecnologia-basica/tema-03.md#16-colas-y-bicolas).

## Pregunta 15 · A

Testcontainers integra en las pruebas el arranque y la retirada de contenedores temporales para los servicios que se necesitan durante la ejecución. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 16 · D

`@GET` selecciona el método HTTP y `@Path("/{id}")` vincula el segmento variable. Al combinar la ruta de aplicación y de clase, se obtiene el recurso solicitado. [Bloque III, tema 5, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#44-jakarta-rest-y-servicios-web).

## Pregunta 17 · B

Un consumidor idempotente evita repetir el efecto ante la segunda entrega. Guardar la marca y aplicar el cambio en la misma transacción permite tratar el evento como una sola operación. [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 18 · C

La identidad ya está autenticada. El servicio debe comprobar si tiene permiso para leer esa incidencia concreta, incluso si encuentra el registro en caché. [Bloque III, tema 8, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-08.md#64-autenticación-sesiones-y-datos).

## Pregunta 19 · A

T2 comprueba la interacción entre componentes reales de persistencia, mensajería y consumo. Su objetivo es la integración entre ellos. [Bloque III, tema 9, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#52-niveles-y-tipos).

## Pregunta 20 · C

Docker Compose define un conjunto de servicios en un fichero YAML. Sus órdenes up y down gestionan el arranque y la retirada conjunta del entorno. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).
