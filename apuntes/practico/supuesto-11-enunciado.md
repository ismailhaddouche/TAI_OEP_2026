# Supuesto 11. Desarrollo de una aplicación para tramitar expedientes y vincular documentos

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El equipo de informática de un organismo de la Administración General del Estado recibe el encargo de desarrollar una aplicación web de tramitación electrónica de expedientes. Los gestores vinculan documentos reutilizables, consultan expedientes por estado, registran su resolución y envían avisos. Se utiliza Java SE 17, Jakarta Persistence 3.1, PostgreSQL 17 y una API HTTP. Las preguntas parten de los datos iniciales salvo indicación expresa.

### Modelo relacional

```mermaid
---
config:
  theme: base
  look: classic
  layout: dagre
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    direction TB
    UNIDAD ||..o{ EXPEDIENTE : gestiona
    EXPEDIENTE ||--o{ EXPEDIENTE_DOCUMENTO : contiene
    DOCUMENTO ||--o{ EXPEDIENTE_DOCUMENTO : vincula
    UNIDAD {
        int id PK
        string nombre
    }
    EXPEDIENTE {
        int id PK
        int unidad_id FK
        string asunto
        string estado
        date fecha_cierre
    }
    DOCUMENTO {
        int id PK
        string tipo
    }
    EXPEDIENTE_DOCUMENTO {
        int expediente_id PK, FK
        int documento_id PK, FK
    }
```

### Diseño y restricciones

Antes de adoptar el modelo se estudió una relación con `expediente_id`, `documento_id`, `estado` y `tipo`, todos atómicos. Su única clave candidata era la pareja de identificadores. Se consideraron `expediente_id → estado` y `documento_id → tipo`, junto con las dependencias derivadas de la clave. En el modelo definitivo todas las claves foráneas son obligatorias. La pareja unidad–estado puede repetirse. El estado se guarda como `PENDIENTE` o `RESUELTO`; solo los resueltos tienen fecha de cierre. El asunto tiene de 5 a 100 caracteres, inclusive.

Registro, Personal y Contratación son las unidades 10, 20 y 30. Registro tiene tres expedientes: 101, Solicitud de acceso, pendiente; 102, Certificado, resuelto el 12 de octubre de 2026; y 103, Rectificación, pendiente. Personal tiene el 104, Permiso, resuelto el 13 de octubre de 2026, y el 105, Traslado, pendiente. Contratación no tiene expedientes. Los documentos 201, 202 y 203 son de tipo Solicitud, Justificante e Informe. El 101 enlaza los documentos 201 y 202; el 103, el 202; y el 104, el 203. No hay otros enlaces.

T1 se ejecuta sin otras transacciones concurrentes ni disparadores que alteren el resultado. `Estadisticas.java` trabaja con un array de prueba independiente de la base de datos. El atributo `Expediente.unidad` es de tipo `Unidad`. Para notificar cambios de estado hay una clase base abstracta `Notificador` con `void enviar(String mensaje)`; otro componente usa una interfaz común para elegir canales en tiempo de ejecución. Las búsquedas por estado utilizan JDBC.

La API usa GET para listar o consultar, POST para crear y PUT para reemplazar un recurso identificado. El servidor comprueba los permisos sobre cada expediente y no oculta su existencia cuando deniega el acceso. El equipo trabaja con Git: la rama de desarrollo tiene commits propios y hay cambios de `main` pendientes de integrar.

## 2. Cuestionario

### 2.1. Pregunta 1

Según el modelo, ¿qué cardinalidad existe entre unidad y expediente?

- A) Un expediente puede pertenecer simultáneamente a varias unidades.
- B) Cada unidad debe tener exactamente un expediente.
- C) Un expediente puede carecer de unidad.
- D) Una unidad puede tener cero o muchos expedientes y cada expediente pertenece a una única unidad.

### 2.2. Pregunta 2

¿Qué clave primaria debe utilizarse en expediente_documento para impedir que un mismo documento se vincule dos veces al mismo expediente, permitiendo su reutilización en otros expedientes?

- A) (tipo)
- B) (expediente_id)
- C) (expediente_id, documento_id)
- D) (documento_id)

### 2.3. Pregunta 3

En la relación provisional del apartado «Diseño y restricciones», ¿qué condición incumple la dependencia expediente_id → estado respecto de la clave compuesta?

- A) La tercera forma normal exclusivamente, por ser una dependencia transitiva.
- B) La segunda forma normal, por existir una dependencia parcial de un atributo no primo.
- C) La integridad referencial, por tratarse de una clave foránea.
- D) La primera forma normal, por contener valores no atómicos.

### 2.4. Pregunta 4

¿Qué sucede al insertar un expediente con unidad_id = 99 si se mantienen los datos y restricciones indicados?

- A) Se sustituye automáticamente 99 por NULL.
- B) La inserción se admite porque unidad_id no es clave primaria de expediente.
- C) La inserción incumple la clave foránea y no se admite.
- D) La unidad 99 se crea automáticamente.

### 2.5. Pregunta 5

¿Cuál es el resultado de la consulta Q1, en el orden indicado?

```sql
SELECT u.id, COUNT(e.id) AS total
FROM unidad AS u
LEFT JOIN expediente AS e
    ON e.unidad_id = u.id
GROUP BY u.id
ORDER BY u.id;
```

- A) (10, 3), (20, 2), (30, 1).
- B) (10, 3), (20, 2), (30, 0).
- C) (10, 5), (20, 5), (30, 5).
- D) (10, 2), (20, 1).

### 2.6. Pregunta 6

¿Qué filas devuelve la consulta Q2?

```sql
SELECT unidad_id, COUNT(*) AS total
FROM expediente
WHERE estado = 'PENDIENTE'
GROUP BY unidad_id
HAVING COUNT(*) >= 2
ORDER BY unidad_id;
```

- A) (20, 2).
- B) (10, 2).
- C) (10, 1), (20, 1).
- D) (10, 3), (20, 2).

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

- A) Se elimina el expediente 101.
- B) RESUELTO y NULL.
- C) PENDIENTE y NULL.
- D) RESUELTO y 2026-10-15.

### 2.9. Pregunta 9

¿Qué sentencia crea un índice no único adecuado para acelerar búsquedas por unidad y estado, sin imponer que solo pueda existir un expediente con esa combinación?

- A) CREATE INDEX idx ON unidad (id, estado);
- B) CREATE INDEX idx ON expediente (unidad_id, estado);
- C) CREATE UNIQUE INDEX idx ON expediente (unidad_id, estado);
- D) ALTER TABLE expediente ADD PRIMARY KEY (unidad_id, estado);

### 2.10. Pregunta 10

¿Qué mecanismo de JDBC debe emplearse para ejecutar la consulta por estado recibido del usuario sin concatenarlo a la sentencia SQL?

- A) String.format para interpolar directamente el valor.
- B) Statement con concatenación del texto recibido.
- C) ResultSet como constructor de consultas.
- D) PreparedStatement con un marcador ? y setString.

### 2.11. Pregunta 11

¿Qué valor devuelve el método contarPendientes para el array de prueba del fragmento siguiente?

```java
public class Estadisticas {
    public static int contarPendientes(String[] estados) {
        int total = 0;
        for (String estado : estados) {
            if ("PENDIENTE".equals(estado)) {
                total++;
            }
        }
        return total;
    }

    public static void main(String[] args) {
        String[] estados = {
            "PENDIENTE", "RESUELTO", "PENDIENTE", null
        };
        System.out.println(contarPendientes(estados));
    }
}
```

- A) 3
- B) 1
- C) 2
- D) 5

### 2.12. Pregunta 12

Si una subclase de Notificador redefine enviar(String) con la misma firma y tipo de retorno, ¿qué mecanismo permite que se ejecute esa implementación al invocarla sobre una referencia Notificador que apunta al objeto de la subclase?

- A) Sobrescritura y despacho dinámico.
- B) Sobrecarga.
- C) Conversión de un tipo primitivo.
- D) Ocultación de un campo estático.

### 2.13. Pregunta 13

El sistema permite elegir un canal de notificación en tiempo de ejecución mediante implementaciones intercambiables de una interfaz común. ¿Qué patrón describe mejor este diseño?

- A) Strategy.
- B) Singleton.
- C) Adapter.
- D) Composite.

### 2.14. Pregunta 14

Los expedientes 101, 102 y 103 comparten la unidad 10, y el atributo `Expediente.unidad` apunta a una sola unidad. Seleccione la anotación Jakarta Persistence que corresponde a ese atributo.

- A) @OneToOne
- B) @ManyToOne
- C) @ManyToMany
- D) @OneToMany

### 2.15. Pregunta 15

Un POST a /api/expedientes crea un expediente con URI propia. ¿Qué respuesta indica la creación y comunica esa URI en una cabecera?

- A) 201 Created y Location con la URI del expediente creado.
- B) 204 No Content y una representación JSON en el cuerpo.
- C) 200 OK sin identificar el recurso como política obligatoria.
- D) 304 Not Modified y Location.

### 2.16. Pregunta 16

La unidad quiere digitalizar justificantes de varias páginas y hacer que su texto sea buscable. ¿Qué combinación de periférico y tratamiento se ajusta mejor?

- A) Impresora dúplex y captura de pantalla.
- B) Escáner de cama plana sin reconocimiento de caracteres.
- C) Cámara web con grabación de vídeo sin OCR.
- D) Escáner dúplex con alimentador y reconocimiento óptico de caracteres (OCR).

### 2.17. Pregunta 17

Cada documento empieza con un identificador de 128 bits. Si se guarda en binario sin relleno, ¿cuántos bytes ocupa ese identificador?

- A) 16.
- B) 8.
- C) 32.
- D) 128.

### 2.18. Pregunta 18

¿Qué modificación del formulario permite asociar explícitamente una etiqueta al campo asunto mediante HTML nativo?

```html
<label>Asunto</label>
<input id="asunto" name="asunto" type="text">
```

- A) Asignar el mismo atributo class a la etiqueta y al campo.
- B) Usar label con for="asunto" e input con id="asunto".
- C) Eliminar el elemento label y usar solo CSS.
- D) Cambiar el placeholder por un texto más largo.

### 2.19. Pregunta 19

El asunto admite entre 5 y 100 caracteres, ambos incluidos. ¿Qué conjunto de longitudes comprueba mejor los valores límite y sus vecinos exteriores?

- A) 5, 50, 100, 150.
- B) 0, 50, 100, 200.
- C) 4, 5, 100, 101.
- D) 10, 20, 30, 40.

### 2.20. Pregunta 20

En una rama de desarrollo se desea integrar la rama main conservando los commits existentes y forzando un commit de fusión incluso si Git pudiera realizar un avance rápido. ¿Qué comando corresponde, ejecutado desde la rama de desarrollo?

- A) git rebase main
- B) git checkout main
- C) git reset --hard main
- D) git merge --no-ff main
