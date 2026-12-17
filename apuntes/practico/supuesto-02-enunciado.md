# Supuesto 2. Desarrollo de una aplicación para gestionar préstamos de equipamiento

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado necesita gestionar el préstamo de equipamiento audiovisual e informático a sus empleados. Los usuarios consultan los ejemplares disponibles y los gestores confirman y cierran préstamos; el servicio también envía avisos. Se utiliza Java SE 17 y Jakarta EE 10 con Servlet, CDI, Persistence, Enterprise Beans y REST. Los ejemplos son independientes salvo indicación expresa. Se presuponen las importaciones y clases auxiliares.

### Arquitectura de la aplicación

![Arquitectura de la aplicación de préstamos](./diagramas/supuesto-02-arquitectura-prestamos.svg)

La interfaz utiliza UTF-8. Las solicitudes pendientes de préstamo deben atenderse en orden de llegada. El servidor puede usar una misma instancia de servlet para varias peticiones concurrentes. El avisador tiene dos implementaciones CDI con calificadores distintos.

Cada préstamo debe referirse a un ejemplar existente y un ejemplar puede no tener préstamos. Los ejemplares 10, 20 y 30 son un portátil, un proyector y una cámara, respectivamente. Los préstamos 101, 102 y 103 corresponden a esos ejemplares en ese orden; 101 y 103 están abiertos y 102 está cerrado. El préstamo 104 corresponde al ejemplar 10 y está cerrado. Las entidades se mapean por campos. En la prueba de `merge`, la entidad original está separada, es válida y tiene una versión actual; la transacción está activa.

El contenedor gestiona las transacciones y la seguridad del servicio. En E1 la llamada atraviesa la referencia administrada y no es una autoinvocación. El rol GESTOR está configurado. En R1 la ruta es relativa al contexto de la aplicación, la petición supera los controles previos y el DTO solo contiene datos autorizados.

## 2. Cuestionario

### 2.1. Pregunta 1

El equipo usa la cadena `A€` para comprobar la codificación UTF-8 en el fichero de intercambio de préstamos. ¿Cuántos bytes ocupa ese campo sin BOM ni terminador?

- A) 4 bytes.
- B) 3 bytes.
- C) 2 bytes.
- D) 8 bytes.

### 2.2. Pregunta 2

Se quiere declarar una subclase concreta `TarifaUrgente` de `Tarifa`, que declara `public abstract int calcular(int base);`. ¿Qué declaración Java implementa correctamente ese método?

- A) `@Override public int calcular(long base) { return (int) base + 2; }`
- B) `@Override public long calcular(int base) { return base + 2; }`
- C) `@Override protected int calcular(int base) { return base + 2; }`
- D) `@Override public int calcular(int base) { return base + 2; }`

### 2.3. Pregunta 3

La clase de utilidades ya declara `static String tipo(int valor)`. ¿Qué segundo método constituye una sobrecarga válida en esa misma clase Java?

- A) `static int tipo(int valor) { return valor; }`
- B) `static String tipo(String valor) { return valor; }`
- C) `public static String tipo(int otro) { return "entero"; }`
- D) `static String tipo(int valor) throws Exception { return "entero"; }`

### 2.4. Pregunta 4

Cuando se libera un ejemplar, el gestor recupera primero la solicitud de préstamo más antigua que sigue pendiente. ¿Qué estructura abstracta reproduce ese orden?

- A) Árbol binario de búsqueda.
- B) Cola FIFO.
- C) Conjunto hash.
- D) Pila LIFO.

### 2.5. Pregunta 5

El módulo de avisos dispone de una `List<String> datos` sin elementos nulos. ¿Qué expresión Java 17 obtiene una lista sin el código `A`, sin duplicados y conservando el orden de encuentro?

- A) `datos.stream().filter(x -> x.equals("A")).distinct().toList()`
- B) `datos.stream().filter(x -> !x.equals("A")).distinct().toList()`
- C) `datos.stream().filter(x -> !x.equals("A")).toList()`
- D) `datos.stream().map(x -> "A").distinct().toList()`

### 2.6. Pregunta 6

En Jakarta Servlet 6.0, un POST llega a `/prestamos?codigo=Q` con el cuerpo `codigo=F` y tipo `application/x-www-form-urlencoded`. El servlet no ha leído el cuerpo y ningún filtro ha modificado la petición. ¿Qué valores tienen `codigo` y `codigos` tras ejecutar el fragmento en `doPost`?

```java
String codigo = req.getParameter("codigo");
String[] codigos = req.getParameterValues("codigo");
```

- A) `"F"` y `["F", "Q"]`.
- B) `"F"` y `["F"]`.
- C) `"Q"` y `["Q", "F"]`.
- D) `"Q"` y `["Q"]`.

### 2.7. Pregunta 7

El aviso debe seguir enviándose tanto al presentar el préstamo desde un servlet como desde un recurso REST. Según el diagrama, ¿dónde debe quedar la llamada común a Avisador?

- A) En el componente `EntityManager`.
- B) En el servicio de préstamos.
- C) En el recurso REST exclusivamente.
- D) En el componente Servlet exclusivamente.

### 2.8. Pregunta 8

El equipo quiere gestionar las dependencias Java y las fases de compilación, pruebas y empaquetado mediante un descriptor `pom.xml`. ¿Qué herramienta utiliza ese descriptor?

- A) Apache Maven.
- B) Gradle.
- C) Apache Ant.
- D) Bazel.

### 2.9. Pregunta 9

En C1, ¿qué elemento interviene en la resolución de la dependencia, además del tipo `Avisador`?

```java
@Qualifier
@Retention(RUNTIME)
@Target({TYPE, FIELD, PARAMETER, METHOD})
@interface Correo {}

interface Avisador {
    void avisar(long id);
}

@RequestScoped
@Correo
class AvisadorCorreo implements Avisador {
    public void avisar(long id) {
        // Envío simulado en el laboratorio.
    }
}

@RequestScoped
class GestorAvisos {
    @Inject
    @Correo
    Avisador avisador;
}
```

- A) El nombre del campo de inyección.
- B) El ámbito `@RequestScoped`.
- C) El calificador `@Correo`.
- D) El tipo de retorno de `avisar`.

### 2.10. Pregunta 10

¿Qué lado posee la relación JPA bidireccional entre Prestamo y Ejemplar en P1?

```java
@Entity
class Ejemplar {
    @Id
    private Long id;

    @OneToMany(mappedBy = "ejemplar")
    private List<Prestamo> prestamos = new ArrayList<>();

    protected Ejemplar() {}
}

@Entity
class Prestamo {
    @Id
    private Long id;

    @ManyToOne(optional = false)
    @JoinColumn(name = "ejemplar_id", nullable = false)
    private Ejemplar ejemplar;

    private String estado;

    @Version
    private long version;

    protected Prestamo() {}
}
```

- A) Ambos lados por igual.
- B) Ninguno, por tratarse de una relación bidireccional.
- C) Ejemplar, mediante prestamos.
- D) Prestamo, mediante el atributo ejemplar.

### 2.11. Pregunta 11

Para comprobar manualmente los endpoints REST del servicio, se necesita una aplicación con interfaz gráfica para organizar peticiones HTTP en colecciones y usar variables de entorno. ¿Cuál de estas herramientas está especializada en ese trabajo?

- A) Postman.
- B) Apache JMeter.
- C) WireMock.
- D) Swagger UI.

### 2.12. Pregunta 12

Tras ejecutar `Prestamo copia = em.merge(p);` con p separado y válido, ¿qué referencia representa el objeto gestionado retornado?

- A) Ninguna de las dos.
- B) Solo `p`.
- C) Solo `copia`.
- D) Ambas referencias.

### 2.13. Pregunta 13

Con `em` de tipo `EntityManager` y las entidades definidas en P1 (pregunta 10), ¿qué expresión JPQL selecciona únicamente los identificadores de los préstamos abiertos, ordenados ascendentemente?

- A) `SELECT p.id FROM Prestamo p WHERE p.estado = 'ABIERTO' ORDER BY p.id`
- B) `SELECT p FROM Prestamo p WHERE p.estado = 'ABIERTO' ORDER BY p.id`
- C) `SELECT p.id FROM Prestamo p WHERE p.estado = 'ABIERTO' GROUP BY p.estado`
- D) `SELECT p.id FROM Prestamo p WHERE p.estado <> 'ABIERTO' ORDER BY p.id`

### 2.14. Pregunta 14

¿Qué finalidad tiene la propiedad anotada con @Version en P1?

Usa el fragmento P1 de la pregunta 10.

- A) Detectar actualizaciones concurrentes mediante bloqueo optimista.
- B) Impedir lecturas concurrentes mediante bloqueo pesimista.
- C) Controlar la versión del esquema de la base de datos.
- D) Mantener una secuencia para generar claves primarias.

### 2.15. Pregunta 15

El método de negocio de E1 utiliza REQUIRED y el invocador ya tiene una transacción activa. ¿Qué ocurre?

```java
@Stateless
public class ServicioPrestamo {
    @PersistenceContext
    private EntityManager em;

    @TransactionAttribute(TransactionAttributeType.REQUIRED)
    @RolesAllowed("GESTOR")
    public void confirmar(long id) {
        Prestamo p = em.find(Prestamo.class, id);
        // Validación y cambio de estado omitidos.
    }

    public Prestamo buscar(long id) {
        return em.find(Prestamo.class, id);
    }
}
```

- A) Se ejecuta necesariamente sin transacción.
- B) Participa en la transacción existente.
- C) Suspende siempre la transacción y crea otra.
- D) Rechaza toda llamada con transacción activa.

### 2.16. Pregunta 16

Se quiere mantener información de un asistente de reserva asociada a un cliente concreto entre llamadas al servidor. ¿Qué tipo de bean de sesión resulta apropiado para ese nuevo componente?

Usa el fragmento E1 de la pregunta 15.

- A) `@Stateless`.
- B) `@Singleton`.
- C) `@RequestScoped`.
- D) `@Stateful`.

### 2.17. Pregunta 17

En R1, ¿qué ruta relativa al contexto de la aplicación corresponde a obtener el préstamo 101?

```java
@ApplicationPath("/api")
public class ApiConfig extends Application {}

@Path("/prestamos")
@RequestScoped
public class PrestamoResource {
    @EJB
    ServicioPrestamo servicio;

    @GET
    @Path("/{id}")
    @Produces(MediaType.APPLICATION_JSON)
    public Response obtener(@PathParam("id") long id) {
        Prestamo p = servicio.buscar(id);
        if (p == null) {
            return Response.status(
                Response.Status.NOT_FOUND
            ).build();
        }
        return Response.ok(PrestamoDTO.desde(p)).build();
    }
}
```

- A) `/api/prestamos/{101}`.
- B) `/prestamos?id=101`.
- C) `/api/prestamos/101`.
- D) `/api/101/prestamos`.

### 2.18. Pregunta 18

Se añade al recurso R1 un método que crea un préstamo. Si `uri` es un objeto `java.net.URI` con la dirección del nuevo recurso, ¿qué instrucción devuelve una respuesta HTTP 201 con esa dirección en `Location`?


- A) `return Response.ok(uri).build();`
- B) `return Response.created(uri).build();`
- C) `return Response.accepted(uri).build();`
- D) `return Response.noContent().build();`

### 2.19. Pregunta 19

Se invoca `confirmar` a través del contenedor usando E1 de la pregunta 15. La identidad está autenticada, pero tiene solo el rol CONSULTA y no GESTOR. ¿Qué ocurre antes de que se ejecute el cuerpo del método?

Usa el fragmento E1 de la pregunta 15.

- A) El contenedor deniega la invocación por el control de roles.
- B) El método se ejecuta porque la identidad ya está autenticada.
- C) El método se ejecuta, pero el contenedor ignora los cambios que produce.
- D) La comprobación del rol se aplaza hasta después de confirmar la transacción.

### 2.20. Pregunta 20

En una prueba del servicio de préstamos se inyecta un doble `avisador` de tipo `Avisador` creado con Mockito. Después de confirmar el préstamo 101, ¿qué instrucción verifica que `avisar(101L)` se llamó exactamente una vez?

- A) `Mockito.verify(avisador, Mockito.never()).avisar(101L);`
- B) `Mockito.verify(avisador, Mockito.times(2)).avisar(101L);`
- C) `Mockito.verify(avisador, Mockito.times(1)).avisar(102L);`
- D) `Mockito.verify(avisador, Mockito.times(1)).avisar(101L);`
