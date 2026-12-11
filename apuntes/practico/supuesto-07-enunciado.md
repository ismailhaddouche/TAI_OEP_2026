# Supuesto 7. Desarrollo de una aplicación para gestionar incidencias y notificar su resolución

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El servicio de informática de un organismo de la Administración General del Estado debe implantar una aplicación interna de registro, asignación, seguimiento y notificación de incidencias. PostgreSQL 17 conserva los datos originales; MongoDB 8.0 mantiene una proyección documental de consulta y Redis 7.2 una caché temporal. Los ejemplos parten de los datos iniciales salvo indicación expresa.

### Arquitectura de servicios

![Arquitectura de servicios de incidencias](./diagramas/supuesto-07-arquitectura-incidencias.svg)

El alta `POST /api/incidencias` acepta la petición para procesarla más adelante y devuelve un identificador de operación. La consulta de I3 devuelve 200 si existe y el usuario está autorizado, o 403 si carece de permiso. `PUT /api/incidencias/I3/estado` sustituye el estado completo del subrecurso.

La incidencia y su evento se guardan en la misma transacción local. El publicador envía después los eventos pendientes al broker. En `outbox`, E1 de I1 y E3 de I3 siguen pendientes; E2 de I2 está publicado. La clave de `incidencia` es `id`; la de `outbox`, `evento_id`. La tabla `procesado` tiene una clave compuesta no diferible y válida como objetivo de conflicto; `recibido_en` es solo una marca temporal. En Q2 ya existe el par `(notificador, E1)`. Antes de T1 no existen I4 ni E4.

En C1 el servicio devuelve la entrada de Redis si existe. Si falta, consulta MongoDB, guarda el resultado con una expiración y lo devuelve. Tras actualizar con éxito la proyección se debe impedir que las consultas posteriores devuelvan el valor obsoleto. En R1 se ejecuta `SET precarga:I3 pendiente NX EX 60`. La clave ya tiene un valor y una caducidad; no expira durante la prueba.

El broker puede entregar un evento más de una vez. El consumidor registra la marca de procesamiento y aplica el cambio dentro de la misma transacción; si la marca ya existe, omite el cambio.

La asignación de una incidencia reserva capacidad del equipo responsable y después solicita una notificación en operaciones locales separadas. Si falla definitivamente la notificación, se libera la capacidad en otra operación local. El servicio verifica el permiso sobre cada incidencia, incluso si está en caché.

T2 usa PostgreSQL, el broker y el consumidor reales de laboratorio, sin navegador. T3 entrega E1 dos veces al mismo consumidor; no estaba procesado al comenzar y ambas entregas terminan sin otros errores.

## 2. Cuestionario

### 2.1. Pregunta 1

¿A qué modelo NoSQL pertenece MongoDB en el escenario?

- A) Columnas anchas.
- B) Clave-valor exclusivamente.
- C) Grafo.
- D) Documental.

### 2.2. Pregunta 2

¿Qué componente constituye el punto de entrada común que encamina las peticiones del cliente hacia los servicios correspondientes?

- A) Repositorio de persistencia.
- B) API Gateway.
- C) Broker de mensajes.
- D) Consumidor de eventos.

### 2.3. Pregunta 3

La API admite un alta y devuelve un identificador para consultar su evolución. En ese momento todavía no se ha completado el procesamiento. Indique el estado HTTP que corresponde.

- A) 202 Accepted.
- B) 204 No Content.
- C) 409 Conflict.
- D) 201 Created.

### 2.4. Pregunta 4

¿Qué propiedad de HTTP caracteriza a PUT cuando se repite una petición idéntica?

- A) Es un método seguro que no pretende modificar recursos.
- B) Devuelve el mismo estado HTTP en todas las repeticiones.
- C) Es idempotente respecto al efecto pretendido en el servidor.
- D) No permite una representación en el cuerpo de la petición.

### 2.5. Pregunta 5

En MongoDB, cada documento de `incidencias` contiene un array `revisiones` de objetos con campos `tipo` y `puntos`. ¿Qué filtro de `find` exige que una misma revisión sea de tipo TEC y tenga al menos 8 puntos?

- A) `{ "revisiones.tipo": "TEC", "revisiones.puntos": { $gte: 8 } }`
- B) `{ revisiones: { $elemMatch: { tipo: "TEC", puntos: { $gte: 8 } } } }`
- C) `{ revisiones: { $elemMatch: { tipo: "TEC", puntos: { $gt: 8 } } } }`
- D) `{ revisiones: { $elemMatch: { tipo: "ADM", puntos: { $gte: 8 } } } }`

### 2.6. Pregunta 6

¿Qué clave primaria debe tener la tabla procesado para que un evento se registre como máximo una vez por cada consumidor, permitiendo que distintos consumidores lo procesen?

- A) (consumidor, evento_id).
- B) (evento_id, recibido_en).
- C) evento_id exclusivamente.
- D) consumidor exclusivamente.

### 2.7. Pregunta 7

La tabla `outbox` tiene los campos `evento_id`, `incidencia_id` y `publicado` booleano no nulo. ¿Qué consulta SQL obtiene los eventos pendientes, ordenados ascendentemente por identificador?

- A) `SELECT evento_id FROM outbox WHERE publicado = TRUE ORDER BY evento_id;`
- B) `SELECT incidencia_id FROM outbox WHERE publicado = FALSE ORDER BY evento_id;`
- C) `SELECT evento_id FROM outbox WHERE publicado = FALSE ORDER BY evento_id;`
- D) `SELECT evento_id FROM outbox WHERE publicado = FALSE ORDER BY evento_id DESC;`

### 2.8. Pregunta 8

En Q2, si ya existe la combinación (notificador, E1), ¿cuántas filas nuevas se insertan?

```sql
INSERT INTO procesado (consumidor, evento_id, recibido_en)
VALUES ('notificador', 'E1', CURRENT_TIMESTAMP)
ON CONFLICT (consumidor, evento_id) DO NOTHING;
```

- A) 1.
- B) Se produce un error por duplicidad.
- C) 0.
- D) 2.

### 2.9. Pregunta 9

Si se produce un error que provoca ROLLBACK antes de confirmar T1, ¿qué ocurre con la incidencia y el evento insertados por esa transacción?

```sql
BEGIN;

INSERT INTO incidencia (id, estado)
VALUES ('I4', 'ABIERTA');

INSERT INTO outbox (evento_id, incidencia_id, publicado)
VALUES ('E4', 'I4', FALSE);

COMMIT;
```

- A) Solo se revierte el evento.
- B) Solo se revierte la incidencia.
- C) Se conservan ambas inserciones.
- D) Se revierten ambas inserciones.

### 2.10. Pregunta 10

¿Qué comportamiento tiene SET en R1 si la clave ya existe y todavía no ha caducado?

- A) Conserva el valor y la caducidad.
- B) Conserva el valor y renueva la caducidad.
- C) Sustituye el valor y conserva la caducidad.
- D) Sustituye el valor y renueva la caducidad.

### 2.11. Pregunta 11

¿Qué patrón de acceso a caché describe el flujo C1, en el que la aplicación consulta primero la caché y recurre a la persistencia si no encuentra la entrada?

- A) Write-Through.
- B) Cache-Aside.
- C) Write-Behind.
- D) Read-Through.

### 2.12. Pregunta 12

Se quiere asegurar que las modificaciones de una incidencia sean visibles en la siguiente consulta. ¿Qué operación sobre Redis debe realizar el proyector tras guardar correctamente el cambio en MongoDB?

- A) Eliminar la entrada correspondiente a la incidencia.
- B) Renovar la caducidad de la entrada anterior.
- C) Copiar el valor anterior a una entrada nueva.
- D) Eliminar la marca de procesamiento del evento.

### 2.13. Pregunta 13

El servicio dispone de `incidencias`, una lista Python de tuplas `(id, estado, prioridad)`. ¿Qué expresión devuelve los identificadores de las abiertas respetando el orden de la lista?

- A) `[i[0] for i in incidencias if i[1] == 'ABIERTA']`
- B) `[i[1] for i in incidencias if i[1] == 'ABIERTA']`
- C) `[i[0] for i in incidencias if i[1] != 'ABIERTA']`
- D) `[i[0] for i in incidencias if i[2] == 'ABIERTA']`

### 2.14. Pregunta 14

El broker debe entregar al consumidor los eventos en el mismo orden en que llegaron a una única cola, sin prioridades ni reordenamientos. ¿Qué disciplina necesita esa cola?

- A) LIFO.
- B) Orden de prioridad descendente.
- C) FIFO.
- D) Selección aleatoria.

### 2.15. Pregunta 15

En el entorno de pruebas, ¿qué herramienta permite iniciar contenedores efímeros de PostgreSQL y Redis desde las pruebas de integración y retirarlos al terminar?

- A) Testcontainers.
- B) SonarQube.
- C) OpenAPI Generator.
- D) ESLint.

### 2.16. Pregunta 16

El servicio va a publicar una operación REST de consulta de incidencia mediante Jakarta REST. ¿Qué anotaciones de método y ruta permiten atender `GET /api/incidencias/I3` en una clase con `@Path("/incidencias")`, suponiendo `@ApplicationPath("/api")`?

- A) `@POST @Path("/{id}")`
- B) `@GET @Path("/api/incidencias/{id}")`
- C) `@GET @Path("/id")`
- D) `@GET @Path("/{id}")`

### 2.17. Pregunta 17

Si el broker entrega E1 más de una vez debido a la pérdida de una confirmación, ¿qué requisito debe satisfacer el consumidor para no duplicar el efecto de negocio?

- A) Procesamiento estrictamente síncrono.
- B) Procesamiento idempotente.
- C) Desactivar todas las confirmaciones.
- D) Uso obligatorio de HTTP GET.

### 2.18. Pregunta 18

¿Qué comprobación debe efectuar el servicio al recibir GET /api/incidencias/I3 de un usuario autenticado?

- A) Validar solo la estructura del identificador de incidencia.
- B) Validar el permiso general para iniciar sesión.
- C) Validar el permiso del usuario sobre la incidencia solicitada.
- D) Validar la existencia del identificador en la caché.

### 2.19. Pregunta 19

¿Qué tipo de prueba es T2 cuando utiliza instancias reales de PostgreSQL, el broker y el consumidor en laboratorio, sin navegador?

- A) Prueba de integración.
- B) Prueba estática de código.
- C) Prueba de accesibilidad visual.
- D) Prueba unitaria aislada.

### 2.20. Pregunta 20

¿Cuál es el resultado esperado de T3, que entrega E1 dos veces al mismo consumidor con confirmación y persistencia correctas?

- A) Dos cambios de negocio y dos marcas de procesamiento.
- B) Dos cambios de negocio y una marca de procesamiento.
- C) Un cambio de negocio y una marca de procesamiento.
- D) Un cambio de negocio y dos marcas de procesamiento.
