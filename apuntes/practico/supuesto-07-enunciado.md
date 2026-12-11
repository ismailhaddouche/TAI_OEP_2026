# Supuesto 7. Desarrollo de una aplicación para gestionar incidencias y notificar su resolución

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El servicio de informática de un organismo de la Administración General del Estado debe implantar una aplicación interna de registro, asignación, seguimiento y notificación de incidencias. PostgreSQL 17 conserva los datos originales; MongoDB 8.0 mantiene una proyección documental de consulta y Redis 7.2 una caché temporal. Los ejemplos parten de los datos iniciales salvo indicación expresa.

### Arquitectura de servicios

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  flowchart:
    htmlLabels: false
    nodeSpacing: 14
    rankSpacing: 20
    padding: 8
    diagramPadding: 12
    useMaxWidth: true
    curve: linear
---
flowchart TD
    U["Cliente"] --> G["API Gateway"]
    G --> S["Servicio de incidencias"]
    G --> Q["Servicio de consulta"]
    S --> P[("PostgreSQL")]
    O["Publicador de outbox"] -->|"Lee pendientes"| P
    O --> B["Broker"]
    B --> N["Notificador"]
    B --> V["Proyector de consulta"]
    V --> M[("MongoDB")]
    Q --> M
    Q --> R[("Redis")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class G principal;
    class S,Q,O,B,N,V categoria;
    class U,P,M,R detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El alta `POST /api/incidencias` acepta la petición para procesarla más adelante y devuelve un identificador de operación. La consulta de I3 devuelve 200 si existe y el usuario está autorizado, o 403 si carece de permiso. `PUT /api/incidencias/I3/estado` sustituye el estado completo del subrecurso.

La incidencia y su evento se guardan en la misma transacción local. El publicador envía después los eventos pendientes al broker. En `outbox`, E1 de I1 y E3 de I3 siguen pendientes; E2 de I2 está publicado. La clave de `incidencia` es `id`; la de `outbox`, `evento_id`. La tabla `procesado` tiene una clave compuesta no diferible y válida como objetivo de conflicto; `recibido_en` es solo una marca temporal. En Q2 ya existe el par `(notificador, E1)`. Antes de T1 no existen I4 ni E4.

En C1 el servicio devuelve la entrada de Redis si existe. Si falta, consulta MongoDB, guarda el resultado con una expiración y lo devuelve. Invalida la entrada tras actualizar con éxito la proyección. En R1 se ejecuta `SET precarga:I3 pendiente NX EX 60`. La clave ya tiene un valor y una caducidad; no expira durante la prueba.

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
- B) Consumidor de eventos.
- C) Broker de mensajes.
- D) API Gateway.

### 2.3. Pregunta 3

La API admite un alta y devuelve un identificador para consultar su evolución. En ese momento todavía no se ha completado el procesamiento. Indique el estado HTTP que corresponde.

- A) 202 Accepted.
- B) 204 No Content.
- C) 409 Conflict.
- D) 201 Created.

### 2.4. Pregunta 4

¿Qué propiedad de HTTP caracteriza a PUT cuando se repite una petición idéntica?

- A) Seguridad semántica: nunca modifica recursos.
- B) Obligación de devolver siempre el mismo código de estado.
- C) Ausencia obligatoria de cuerpo en la petición.
- D) Idempotencia respecto al efecto pretendido sobre el servidor.

### 2.5. Pregunta 5

¿Qué identificadores devuelve la consulta M1?

```javascript
db.incidencias.insertMany([
  {
    _id: "I1",
    estado: "ABIERTA",
    revisiones: [
      { tipo: "TEC", puntos: 9 },
      { tipo: "ADM", puntos: 4 }
    ]
  },
  {
    _id: "I2",
    estado: "CERRADA",
    revisiones: [
      { tipo: "TEC", puntos: 5 },
      { tipo: "ADM", puntos: 9 }
    ]
  },
  {
    _id: "I3",
    estado: "ABIERTA",
    revisiones: [{ tipo: "TEC", puntos: 8 }]
  }
]);
```

```javascript
db.incidencias.find(
  {
    revisiones: {
      $elemMatch: { tipo: "TEC", puntos: { $gte: 8 } }
    }
  },
  { _id: 1 }
).sort({ _id: 1 });
```

- A) I1 únicamente.
- B) I1 e I3.
- C) I1, I2 e I3.
- D) I2 únicamente.

### 2.6. Pregunta 6

¿Qué clave primaria debe tener la tabla procesado para que un evento se registre como máximo una vez por cada consumidor, permitiendo que distintos consumidores lo procesen?

- A) (consumidor, evento_id).
- B) (evento_id, recibido_en).
- C) evento_id exclusivamente.
- D) consumidor exclusivamente.

### 2.7. Pregunta 7

¿Qué identificadores devuelve la consulta SQL Q1 en el orden establecido?

```sql
SELECT evento_id
FROM outbox
WHERE publicado = FALSE
ORDER BY evento_id;
```

- A) E1, E2, E3.
- B) E1, E2.
- C) E1, E3.
- D) E2, E3.

### 2.8. Pregunta 8

En Q2, si ya existe la combinación (notificador, E1), ¿cuántas filas nuevas se insertan?

```sql
INSERT INTO procesado (consumidor, evento_id, recibido_en)
VALUES ('notificador', 'E1', CURRENT_TIMESTAMP)
ON CONFLICT (consumidor, evento_id) DO NOTHING;
```

- A) 1.
- B) Se elimina la fila existente.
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

- A) Sustituye el valor y fija 60 segundos.
- B) Incrementa su valor en 60.
- C) Borra la clave existente.
- D) No sustituye el valor existente ni reinicia su caducidad.

### 2.11. Pregunta 11

¿Qué patrón de acceso a caché describe el flujo C1, en el que la aplicación consulta primero la caché y recurre a la persistencia si no encuentra la entrada?

- A) Write-Through exclusivamente.
- B) Cache-Aside.
- C) Circuit Breaker.
- D) Event Sourcing.

### 2.12. Pregunta 12

MongoDB ya contiene el estado nuevo de I3, pero Redis aún conserva la respuesta antigua de C1. Según la política del caso, ¿qué debe ocurrir para que la siguiente lectura pueda recuperar la proyección actualizada?

- A) Invalidar la entrada de caché correspondiente a I3, de modo que la próxima consulta lea la proyección y repueble la entrada.
- B) Renovar la caducidad de la respuesta antigua sin cambiar su contenido.
- C) Crear una segunda entrada para el estado nuevo y mantener que C1 consulte la antigua.
- D) Vaciar la marca de deduplicación del consumidor para que vuelva a aplicar el evento confirmado.

### 2.13. Pregunta 13

¿Qué lista produce el fragmento P1?

```python
incidencias = [
    ("I1", "ABIERTA", 2),
    ("I2", "CERRADA", 8),
    ("I3", "ABIERTA", 5),
]

abiertas = [i for i in incidencias if i[1] == "ABIERTA"]
resultado = [
    i[0] for i in sorted(
        abiertas, key=lambda i: i[2], reverse=True
    )
]
```

- A) `['I3', 'I1']`.
- B) `['I3', 'I2', 'I1']`.
- C) `['I1', 'I3']`.
- D) `['I2', 'I3']`.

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

En el flujo de asignación, si falla la notificación definitiva después de reservar capacidad y la política exige deshacer la reserva mediante otra operación local, ¿qué patrón se está aplicando?

- A) Singleton.
- B) Cache-Aside.
- C) Transacción distribuida XA obligatoria.
- D) Saga con acción compensatoria.

### 2.17. Pregunta 17

Si el broker entrega E1 más de una vez debido a la pérdida de una confirmación, ¿qué requisito debe satisfacer el consumidor para no duplicar el efecto de negocio?

- A) Procesamiento estrictamente síncrono.
- B) Procesamiento idempotente.
- C) Desactivar todas las confirmaciones.
- D) Uso obligatorio de HTTP GET.

### 2.18. Pregunta 18

¿Qué comprobación debe efectuar el servicio al recibir GET /api/incidencias/I3 de un usuario autenticado?

- A) Aceptar cualquier identificador si la interfaz oculta otras incidencias.
- B) Comprobar solo que el identificador no está vacío.
- C) Verificar que el usuario tiene autorización sobre esa incidencia concreta.
- D) Confiar únicamente en que el identificador aparece en la URL.

### 2.19. Pregunta 19

¿Qué tipo de prueba es T2 cuando utiliza instancias reales de PostgreSQL, el broker y el consumidor en laboratorio, sin navegador?

- A) Prueba de integración.
- B) Prueba estática de código.
- C) Prueba de accesibilidad visual.
- D) Prueba unitaria aislada.

### 2.20. Pregunta 20

¿Cuál es el resultado esperado de T3, que entrega E1 dos veces al mismo consumidor con confirmación y persistencia correctas?

- A) Dos actualizaciones de negocio y dos filas de deduplicación.
- B) Dos actualizaciones y ninguna fila de deduplicación.
- C) Una sola actualización de negocio y una fila de deduplicación para ese consumidor y evento.
- D) Cero actualizaciones y dos filas de deduplicación.
