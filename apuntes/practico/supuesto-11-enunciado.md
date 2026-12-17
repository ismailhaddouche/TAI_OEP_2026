# Supuesto 11. Desarrollo de una aplicación para tramitar expedientes y vincular documentos

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El equipo de informática de un organismo de la Administración General del Estado recibe el encargo de desarrollar una aplicación web de tramitación electrónica de expedientes. Los gestores vinculan documentos reutilizables, consultan expedientes por estado, registran su resolución y envían avisos. Se utiliza Java SE 17, Jakarta Persistence 3.1, PostgreSQL 17 y una API HTTP. Las preguntas parten de los datos iniciales salvo indicación expresa.

### Modelo relacional

![Modelo relacional de expedientes y documentos](./diagramas/supuesto-11-modelo-expedientes.svg)

### Diseño y restricciones

Antes de adoptar el modelo se estudió una relación con `expediente_id`, `documento_id`, `estado` y `tipo`, todos atómicos. Su única clave candidata era la pareja de identificadores. Se consideraron `expediente_id → estado` y `documento_id → tipo`, junto con las dependencias derivadas de la clave. En el modelo definitivo todas las claves foráneas son obligatorias. La pareja unidad–estado puede repetirse. El estado se guarda como `PENDIENTE` o `RESUELTO`; solo los resueltos tienen fecha de cierre. El asunto tiene de 5 a 100 caracteres, inclusive.

Registro, Personal y Contratación son las unidades 10, 20 y 30. Registro tiene tres expedientes: 101, Solicitud de acceso, pendiente; 102, Certificado, resuelto el 12 de octubre de 2026; y 103, Rectificación, pendiente. Personal tiene el 104, Permiso, resuelto el 13 de octubre de 2026, y el 105, Traslado, pendiente. Contratación no tiene expedientes. Los documentos 201, 202 y 203 son de tipo Solicitud, Justificante e Informe. El 101 enlaza los documentos 201 y 202; el 103, el 202; y el 104, el 203. No hay otros enlaces.

T1 se ejecuta sin otras transacciones concurrentes ni disparadores que alteren el resultado. `Estadisticas.java` trabaja con un array de prueba independiente de la base de datos. El atributo `Expediente.unidad` es de tipo `Unidad`. Para notificar cambios de estado hay una clase base abstracta `Notificador` con `void enviar(String mensaje)`. Las búsquedas por estado utilizan JDBC.

La API usa GET para listar o consultar, POST para crear y PUT para reemplazar un recurso identificado. El servidor comprueba los permisos sobre cada expediente y no oculta su existencia cuando deniega el acceso.

## 2. Cuestionario

### 2.1. Pregunta 1

Según el modelo, ¿qué cardinalidad existe entre unidad y expediente?

- A) Una unidad tiene cero o un expediente; un expediente tiene una unidad.
- B) Una unidad tiene uno o más expedientes; un expediente tiene una unidad.
- C) Una unidad tiene cero o más expedientes; un expediente tiene cero o una unidad.
- D) Una unidad tiene cero o más expedientes; un expediente tiene una unidad.

### 2.2. Pregunta 2

¿Qué clave primaria debe utilizarse en expediente_documento para impedir que un mismo documento se vincule dos veces al mismo expediente, permitiendo su reutilización en otros expedientes?

- A) (tipo)
- B) (expediente_id)
- C) (expediente_id, documento_id)
- D) (documento_id)

### 2.3. Pregunta 3

En la relación provisional del apartado «Diseño y restricciones», ¿qué condición incumple la dependencia expediente_id → estado respecto de la clave compuesta?

- A) Tercera forma normal, por dependencia transitiva.
- B) Primera forma normal, por falta de atomicidad.
- C) Forma normal de Boyce-Codd, por dependencia multivaluada.
- D) Segunda forma normal, por dependencia parcial.

### 2.4. Pregunta 4

¿Qué sucede al insertar un expediente con unidad_id = 99 si se mantienen los datos y restricciones indicados?

- A) Se inserta el expediente con `unidad_id = NULL`.
- B) Se inserta el expediente con `unidad_id = 99`.
- C) Se rechaza la inserción por la clave foránea.
- D) Se inserta previamente una unidad con `id = 99`.

### 2.5. Pregunta 5

Para contar los expedientes por unidad, incluidas las unidades sin expedientes, se realiza un `LEFT JOIN` de `unidad u` a `expediente e`. ¿Qué cláusula completa `SELECT u.id, COUNT(e.id) FROM unidad u LEFT JOIN expediente e ON e.unidad_id = u.id`?

- A) `GROUP BY e.id ORDER BY u.id;`
- B) `GROUP BY u.id ORDER BY u.id;`
- C) `ORDER BY u.id GROUP BY u.id;`
- D) `GROUP BY e.unidad_id ORDER BY e.unidad_id;`

### 2.6. Pregunta 6

Se quiere localizar las unidades con al menos dos expedientes pendientes. ¿Qué cláusula completa `SELECT unidad_id, COUNT(*) FROM expediente WHERE estado = 'PENDIENTE' GROUP BY unidad_id`?

- A) `WHERE COUNT(*) >= 2;`
- B) `HAVING COUNT(*) >= 2;`
- C) `HAVING COUNT(*) > 2;`
- D) `HAVING SUM(unidad_id) >= 2;`

### 2.7. Pregunta 7

La unidad 10 abre un listado que solo muestra sus expedientes sin fecha de cierre. Aplicando la condición `unidad_id = 10 AND fecha_cierre IS NULL` a los datos iniciales, ¿qué identificadores deben mostrarse?

- A) 101 y 103.
- B) 101, 102 y 103.
- C) 102 únicamente.
- D) 101, 103 y 105.

### 2.8. Pregunta 8

La transacción T1 se ejecuta íntegramente. ¿Qué estado y fecha de cierre quedan finalmente en el expediente 101?

```sql
BEGIN;

UPDATE expediente
SET estado = 'RESUELTO',
    fecha_cierre = DATE '2026-10-15'
WHERE id = 101;

ROLLBACK;
```

- A) PENDIENTE y NULL.
- B) RESUELTO y NULL.
- C) Se elimina el expediente 101.
- D) RESUELTO y 2026-10-15.

### 2.9. Pregunta 9

¿Qué sentencia crea un índice no único adecuado para acelerar búsquedas por unidad y estado, sin imponer que solo pueda existir un expediente con esa combinación?

- A) CREATE INDEX idx ON unidad (id, estado);
- B) CREATE INDEX idx ON expediente (unidad_id, estado);
- C) CREATE UNIQUE INDEX idx ON expediente (unidad_id, estado);
- D) ALTER TABLE expediente ADD PRIMARY KEY (unidad_id, estado);

### 2.10. Pregunta 10

Para simplificar las consultas SQL del módulo Java sin adoptar un ORM, el equipo quiere utilizar la clase `JdbcTemplate` y el enlace de parámetros. ¿Qué tecnología proporciona esa clase?

- A) Hibernate ORM.
- B) MyBatis.
- C) Jakarta Persistence.
- D) Spring JDBC.

### 2.11. Pregunta 11

En `Estadisticas.java`, con `estados` de tipo `String[]` que puede contener valores nulos, ¿qué condición Java cuenta solo los elementos cuyo contenido es `PENDIENTE` sin lanzar `NullPointerException`?

- A) `estado == "PENDIENTE"`
- B) `estado.equals("PENDIENTE")`
- C) `"PENDIENTE".equals(estado)`
- D) `estado.compareTo("PENDIENTE") == 0`

### 2.12. Pregunta 12

La clase base `Notificador` declara el método abstracto `public abstract void enviar(String mensaje);`. ¿Qué declaración Java de una subclase concreta implementa correctamente ese contrato?

- A) `@Override private void enviar(String mensaje) { /* aviso */ }`
- B) `@Override public int enviar(String mensaje) { return 1; }`
- C) `@Override public void enviar(String mensaje) { /* aviso */ }`
- D) `@Override public void enviar(Object mensaje) { /* aviso */ }`

### 2.13. Pregunta 13

El servicio dispone de una lista `expedientes` con los datos iniciales en orden de identificador. Cada elemento expone `getEstado()` y `getAsunto()`, ambos con resultado de tipo `String`. ¿Qué instrucción Java envía a `notificador.enviar` solo el asunto de los expedientes pendientes, en ese orden?

- A) `expedientes.stream().filter(e -> "PENDIENTE".equals(e.getEstado())).map(Expediente::getAsunto).forEachOrdered(notificador::enviar);`
- B) `expedientes.stream().filter(e -> "RESUELTO".equals(e.getEstado())).map(Expediente::getAsunto).forEachOrdered(notificador::enviar);`
- C) `expedientes.stream().filter(e -> "PENDIENTE".equals(e.getEstado())).map(Expediente::getEstado).forEachOrdered(notificador::enviar);`
- D) `expedientes.stream().map(Expediente::getAsunto).forEachOrdered(notificador::enviar);`

### 2.14. Pregunta 14

Los expedientes 101, 102 y 103 comparten la unidad 10. Cada expediente debe referenciar una unidad mediante la columna `unidad_id`. ¿Qué anotaciones de Jakarta Persistence reflejan esa regla en el atributo `Expediente.unidad` y declaran la columna no anulable?

- A) `@OneToOne(optional = false)` y `@JoinColumn(name = "unidad_id", nullable = false)`.
- B) `@ManyToOne(optional = false)` y `@JoinColumn(name = "unidad_id", nullable = false)`.
- C) `@ManyToOne(optional = true)` y `@JoinColumn(name = "unidad_id", nullable = true)`.
- D) `@ManyToOne(optional = false)` y `@JoinColumn(name = "unidad_id", nullable = false, unique = true)`.

### 2.15. Pregunta 15

Un controlador Spring MVC crea un expediente al recibir un POST a `/api/expedientes`. Con `uri` de tipo `URI`, ¿qué instrucción devuelve 201 con esa dirección en `Location` y cuerpo vacío?

- A) `return ResponseEntity.created(uri).build();`
- B) `return ResponseEntity.ok().location(uri).build();`
- C) `return ResponseEntity.accepted().location(uri).build();`
- D) `return ResponseEntity.noContent().location(uri).build();`

### 2.16. Pregunta 16

La unidad quiere digitalizar justificantes de varias páginas y hacer que su texto sea buscable. ¿Qué combinación de periférico y tratamiento se ajusta mejor?

- A) Impresora dúplex y OCR.
- B) Escáner plano sin OCR.
- C) Escáner dúplex con alimentador y sin OCR.
- D) Escáner dúplex con alimentador y OCR.

### 2.17. Pregunta 17

El lector de documentos debe saltar un identificador binario inicial de 128 bits antes de leer el contenido. Si se almacena sin relleno, ¿a partir de qué desplazamiento en bytes comienza el contenido, contando desde cero?

- A) 16.
- B) 8.
- C) 32.
- D) 128.

### 2.18. Pregunta 18

El formulario contiene un campo con `id="asunto"`. ¿Qué código HTML asocia explícitamente su etiqueta visible con él?


- A) `<label id="asunto">Asunto</label>`
- B) `<label for="asunto">Asunto</label>`
- C) `<label name="asunto">Asunto</label>`
- D) `<label class="asunto">Asunto</label>`

### 2.19. Pregunta 19

El asunto admite entre 5 y 100 caracteres, ambos incluidos. ¿Qué conjunto de longitudes comprueba mejor los valores límite y sus vecinos exteriores?

- A) 5, 50, 100, 150.
- B) 0, 50, 100, 200.
- C) 4, 5, 100, 101.
- D) 10, 20, 30, 40.

### 2.20. Pregunta 20

Para que otros servicios puedan consumir la API de expedientes, se desea generar bibliotecas cliente a partir de un documento OpenAPI en distintos lenguajes. ¿Qué herramienta está especializada en esa generación?

- A) Javadoc.
- B) Apache Maven.
- C) SonarQube.
- D) OpenAPI Generator.
