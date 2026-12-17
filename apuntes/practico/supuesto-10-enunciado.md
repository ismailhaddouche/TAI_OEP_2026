# Supuesto 10. Desarrollo de una aplicación para gestionar cursos e inscripciones del personal

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

La unidad de formación de un organismo de la Administración General del Estado solicita una aplicación para publicar cursos, inscribir empleados, digitalizar documentación y exportar informes. La API controla el acceso; el servicio aplica las reglas de negocio y usa JPA para persistir cursos e inscripciones. El entorno utiliza PostgreSQL 17, Java SE 17, Jakarta EE 10, Python 3.12 y JavaScript. Las preguntas parten del estado inicial salvo indicación expresa.

El importador de documentación de los cursos puede usar varios hilos de un mismo proceso.

### Modelo y datos

Antes de normalizar se usa `R(curso_id, persona_id, titulo, nombre, unidad_id, unidad_nombre, nota)`. Los valores son atómicos. Las dependencias funcionales de partida son `curso_id → titulo, unidad_id`, `unidad_id → unidad_nombre`, `persona_id → nombre` y `(curso_id, persona_id) → nota`. No se presuponen otras dependencias independientes.

Registro es la unidad 1 y Personal, la 2. El curso 10 (SQL) pertenece a Registro y tiene 1 plaza disponible; el 20 (Java) pertenece a Personal y tiene 3; el 30 (Web) pertenece a Registro y tiene 2. Las personas 1, 2 y 3 son A, B y C, respectivamente. En el curso 10 obtuvieron 90, 90 y 70. En el 20 solo está inscrita la persona 2, con 80. El curso 30 no tiene inscripciones. La clave de `inscripcion` es `(curso_id, persona_id)` y ambas columnas son claves foráneas obligatorias. Las notas no son nulas.

Q3 se confirma sin modificaciones concurrentes. En producción, reducir plazas y crear la inscripción son operaciones de una misma transacción. En J1 el registro existe y el bloqueo se obtiene correctamente en una transacción activa. En E1 el invocador ya tiene una transacción activa y llama a través de la referencia administrada del bean.

### Modelo de clases U1

![Modelo UML de clases U1](./diagramas/supuesto-10-clases-exportacion.svg)

Las solicitudes de exportación encapsulan la operación y sus parámetros para ejecutarla más adelante. Los registros de aplicación se utilizan para investigar incidencias de exportación.

El ETag actual de la representación de las plazas del curso es `"v8"`. En H1 el usuario está autorizado, el cuerpo de la petición es válido y es el primer envío del cambio. La API solo aplica el cambio si se cumple la precondición. Un POST que crea un curso responde 201 e indica su URI en una cabecera. El formulario tiene un problema de orden secuencial del foco que altera su significado y operabilidad. T1 comprueba la capacidad inicial permitida de 1 a 20, inclusive, con los valores 0, 1, 20 y 21.

## 2. Cuestionario

### 2.1. Pregunta 1

El importador debe adjuntar la captura digitalizada de cada justificante de asistencia como imagen de color verdadero de 24 bits, con compresión sin pérdidas. ¿Qué formato cumple ambos requisitos?

- A) JPEG de línea base.
- B) BMP con BI_RGB.
- C) GIF de una sola imagen.
- D) PNG de color verdadero.

### 2.2. Pregunta 2

Según las dependencias de R, ¿qué clave candidata identifica una fila?

- A) (curso_id, persona_id).
- B) curso_id.
- C) (unidad_id, persona_id).
- D) persona_id.

### 2.3. Pregunta 3

Al descomponer R en las relaciones `unidad`, `curso`, `persona` e `inscripcion`, ¿qué cadena de dependencias explica por qué el nombre de la unidad no se guarda en la relación de inscripciones?

- A) curso_id → unidad_id → unidad_nombre.
- B) nota → persona_id → nombre.
- C) unidad_nombre → curso_id → nota.
- D) persona_id → curso_id → nota.

### 2.4. Pregunta 4

El importador Python recibe una lista de diccionarios `datos`, cada uno con la clave `curso_id`. ¿Qué expresión obtiene los identificadores sin repetición como un conjunto?

- A) `(d['curso_id'] for d in datos)`
- B) `[d['curso_id'] for d in datos]`
- C) `{d for d in datos}`
- D) `{d['curso_id'] for d in datos}`

### 2.5. Pregunta 5

Para listar todos los cursos, aunque no tengan inscripciones, y calcular su nota media (NULL cuando no haya notas), se agrupa por `c.id`. ¿Qué cláusula completa `FROM curso c`?

- A) `LEFT JOIN inscripcion i ON c.id = i.curso_id`
- B) `INNER JOIN inscripcion i ON c.id = i.curso_id`
- C) `LEFT JOIN inscripcion i ON c.id = i.persona_id`
- D) `CROSS JOIN inscripcion i`

### 2.6. Pregunta 6

En el proceso de importación, ¿qué recurso comparten normalmente los hilos del mismo proceso?

- A) La pila de ejecución individual de cada hilo.
- B) El contador de programa individual.
- C) El espacio de direcciones virtuales del proceso.
- D) El conjunto de registros de CPU individual.

### 2.7. Pregunta 7

En una consulta de inscripciones, ¿qué expresión asigna rangos por curso, de mayor a menor nota, sin dejar huecos después de los empates?

- A) `ROW_NUMBER() OVER (PARTITION BY curso_id ORDER BY nota DESC)`
- B) `RANK() OVER (PARTITION BY curso_id ORDER BY nota DESC)`
- C) `DENSE_RANK() OVER (PARTITION BY curso_id ORDER BY nota DESC)`
- D) `DENSE_RANK() OVER (PARTITION BY curso_id ORDER BY nota ASC)`

### 2.8. Pregunta 8

Si se ejecuta Q3 para el curso 10 con el dato inicial, ¿cuántas filas modifica y qué valor queda en plazas?

```sql
UPDATE curso
SET plazas = plazas - 1
WHERE id = 10 AND plazas > 0;
```

- A) Cero filas; 1.
- B) Una fila; 0.
- C) Dos filas; 0.
- D) Una fila; -1.

### 2.9. Pregunta 9

¿Qué relación UML une ExportadorCsv con Exportador en U1?

- A) Generalización entre clases concretas.
- B) Realización.
- C) Agregación compartida.
- D) Composición.

### 2.10. Pregunta 10

El equipo quiere representar cada operación de exportación como un objeto que pueda almacenarse en una cola y ejecutarse más tarde. ¿Qué patrón corresponde?

- A) Flyweight.
- B) Abstract Factory.
- C) Composite.
- D) Command.

### 2.11. Pregunta 11

En J1, ¿qué efecto tiene LockModeType.PESSIMISTIC_WRITE al obtener el curso dentro de una transacción activa?

```java
Curso curso = em.find(
    Curso.class, 10L, LockModeType.PESSIMISTIC_WRITE
);
```

- A) Solicita un bloqueo optimista de lectura.
- B) Solicita un bloqueo pesimista de lectura.
- C) Solicita una actualización forzada de la versión.
- D) Solicita un bloqueo pesimista de escritura.

### 2.12. Pregunta 12

En E1, ¿qué efecto tiene REQUIRES_NEW cuando el invocador ya tiene una transacción activa?

```java
@TransactionAttribute(TransactionAttributeType.REQUIRES_NEW)
public void registrarAuditoria(long cursoId) {
    // Persistencia del registro omitida.
}
```

- A) Suspende la transacción existente sin iniciar otra.
- B) Participa en la transacción existente.
- C) Suspende la transacción existente e inicia otra.
- D) Rechaza la invocación por existir una transacción.

### 2.13. Pregunta 13

Para las pruebas aisladas del catálogo Java se busca un motor de bases de datos relacional escrito en Java que pueda funcionar en memoria y al que se acceda mediante JDBC. ¿Qué SGBD cumple esas características?

- A) SQLite.
- B) H2.
- C) PostgreSQL.
- D) MongoDB.

### 2.14. Pregunta 14

Con la etiqueta fuerte actual indicada en el enunciado, ¿qué estado HTTP debe devolver el servidor al evaluar la precondición de H1?

```http
PUT /api/cursos/10/plazas HTTP/1.1
Host: formacion.example.org
If-Match: "v7"
Content-Type: application/json
Content-Length: 13

{"plazas": 4}
```

- A) 412 Precondition Failed.
- B) 304 Not Modified.
- C) 201 Created.
- D) 415 Unsupported Media Type.

### 2.15. Pregunta 15

Un POST a `/api/cursos` crea correctamente el curso 31. El servidor responde 201. Seleccione la cabecera que, según el contrato, comunica la URI `/api/cursos/31` al cliente.

- A) `Content-Location: /api/cursos/31`.
- B) `Location: /api/cursos/31`.
- C) `Referer: /api/cursos/31`.
- D) `Link: </api/cursos/31>; rel="alternate"`.

### 2.16. Pregunta 16

El formulario dispone de un objeto `seleccion` cuyas claves son identificadores y cuyos valores booleanos indican si están marcados. ¿Qué expresión JavaScript devuelve los identificadores seleccionados como números, en el orden de `Object.keys`?

- A) `Object.keys(seleccion).filter(id => seleccion[id]).map(Number)`
- B) `Object.keys(seleccion).map(Number)`
- C) `Object.values(seleccion).filter(Boolean).map(Number)`
- D) `Object.keys(seleccion).filter(id => !seleccion[id]).map(Number)`

### 2.17. Pregunta 17

El equipo quiere ejecutar desde el navegador una auditoría automatizada del portal con informes de rendimiento, accesibilidad, buenas prácticas y SEO. ¿Qué herramienta proporciona conjuntamente esas categorías?

- A) axe-core.
- B) Lighthouse.
- C) Selenium WebDriver.
- D) Apache JMeter.

### 2.18. Pregunta 18

El método Java `validarPlazas` devuelve `void` y lanza `IllegalArgumentException` cuando el valor queda fuera de 1 a 20. ¿Qué aserción de JUnit Jupiter comprueba que al invocarlo con 21 se lanza una excepción de ese tipo o de un subtipo?

- A) `assertThrows(IllegalStateException.class, () -> validarPlazas(21));`
- B) `assertThrows(IllegalArgumentException.class, () -> validarPlazas(20));`
- C) `assertThrows(IllegalArgumentException.class, () -> validarPlazas(21));`
- D) `assertDoesNotThrow(() -> validarPlazas(21));`

### 2.19. Pregunta 19

¿Qué medida reduce el riesgo de exponer datos personales en los registros de aplicación del módulo de exportación?

- A) Registrar los parámetros de autenticación de cada petición.
- B) Registrar identificadores de correlación y datos mínimos necesarios.
- C) Registrar el contenido completo del documento exportado.
- D) Registrar el resultado junto con todos los atributos del usuario.

### 2.20. Pregunta 20

En T1, ¿qué técnica de diseño de pruebas selecciona 0, 1, 20 y 21 para una entrada cuyo intervalo válido es de 1 a 20 inclusive?

- A) Prueba de carga.
- B) Cobertura de sentencias.
- C) Análisis de valores límite.
- D) Pruebas de transición de estados.
