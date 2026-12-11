# Supuesto 2. Desarrollo de una aplicación para gestionar préstamos de equipamiento

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado necesita gestionar el préstamo de equipamiento audiovisual e informático a sus empleados. Los usuarios consultan los ejemplares disponibles y los gestores confirman y cierran préstamos; el servicio también envía avisos. Se utiliza Java SE 17 y Jakarta EE 10 con Servlet, CDI, Persistence, Enterprise Beans y REST. Los ejemplos son independientes salvo indicación expresa. Se presuponen las importaciones y clases auxiliares.

### Arquitectura de la aplicación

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
    U["Usuario"] -->|"Consultar o confirmar"| WEB["Servlet o recurso REST"]
    WEB --> S["Servicio de préstamos"]
    S --> EM["EntityManager"]
    EM --> DB[("Base de datos")]
    S -->|"Enviar aviso"| AV["Avisador CDI"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class S principal;
    class WEB,EM,AV categoria;
    class U,DB detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

La interfaz utiliza UTF-8. Las solicitudes pendientes de préstamo deben atenderse en orden de llegada. El servidor puede usar una misma instancia de servlet para varias peticiones concurrentes. En S1 se supone que llega el parámetro `codigo`. El avisador tiene dos implementaciones CDI con calificadores distintos.

Cada préstamo debe referirse a un ejemplar existente y un ejemplar puede no tener préstamos. Los ejemplares 10, 20 y 30 son un portátil, un proyector y una cámara, respectivamente. Los préstamos 101, 102 y 103 corresponden a esos ejemplares en ese orden; 101 y 103 están abiertos y 102 está cerrado. El préstamo 104 corresponde al ejemplar 10 y está cerrado. Las entidades se mapean por campos. P2 consulta en JPQL y enlaza sus parámetros. En la prueba de `merge`, la entidad original está separada, es válida y tiene una versión actual; la transacción está activa.

El contenedor gestiona las transacciones y la seguridad del servicio. En E1 la llamada atraviesa la referencia administrada y no es una autoinvocación. El rol GESTOR está configurado. En R1 la ruta es relativa al contexto de la aplicación, la petición supera los controles previos y el DTO solo contiene datos autorizados.

## 2. Cuestionario

### 2.1. Pregunta 1

El servidor almacena un texto en UTF-8. ¿Cuántos bytes ocupa la cadena `A€` sin BOM ni terminador?

- A) 4 bytes.
- B) 3 bytes.
- C) 2 bytes.
- D) 8 bytes.

### 2.2. Pregunta 2

En el cálculo de una tarifa de préstamo, ¿qué salida produce el fragmento Java J1?

```java
abstract class Tarifa {
    abstract int calcular(int base);
}

class TarifaUrgente extends Tarifa {
    @Override
    int calcular(int base) {
        return base + 2;
    }
}
```

```java
Tarifa t = new TarifaUrgente();
System.out.println(t.calcular(10));
```

- A) `10`.
- B) No compila porque Tarifa es abstracta.
- C) `2`.
- D) `12`.

### 2.3. Pregunta 3

Para clasificar los parámetros recibidos por el servicio, se utiliza la sobrecarga de métodos J2. Indique la salida.

```java
static String tipo(Object valor) {
    return "objeto";
}

static String tipo(int valor) {
    return "entero";
}

static String tipo(String valor) {
    return "texto";
}
```

```java
System.out.println(tipo(5));
```

- A) No compila por ambigüedad.
- B) `entero`.
- C) `objeto`.
- D) `texto`.

### 2.4. Pregunta 4

¿Qué estructura abstracta permite atender las solicitudes por orden de entrada?

- A) Árbol binario de búsqueda.
- B) Cola FIFO.
- C) Conjunto hash.
- D) Pila LIFO.

### 2.5. Pregunta 5

El módulo de avisos filtra identificadores de destinatarios y elimina repeticiones mediante J3. ¿Qué lista se muestra?

```java
List<String> datos = List.of("A", "B", "B", "C");
List<String> resultado = datos.stream()
    .filter(x -> !x.equals("A"))
    .distinct()
    .toList();

System.out.println(resultado);
```

- A) `[A, B, C]`.
- B) `[B, C]`.
- C) `[B, B, C]`.
- D) `[C, B]`.

### 2.6. Pregunta 6

Llega al servlet S1 un POST válido a `/solicitudes` con el parámetro `codigo=AB17`. Señale el valor que escribe en el cuerpo de la respuesta.

```java
@WebServlet("/solicitudes")
public class SolicitudServlet extends HttpServlet {
    @Override
    protected void doPost(
        HttpServletRequest req,
        HttpServletResponse resp
    ) throws IOException {
        int longitud = req.getParameter("codigo").length();
        resp.getWriter().println(longitud);
    }
}
```

- A) `3`.
- B) `5`.
- C) `4`.
- D) `17`.

### 2.7. Pregunta 7

El aviso debe seguir enviándose tanto al presentar el préstamo desde un servlet como desde un recurso REST. Según el diagrama, ¿dónde debe quedar la llamada común a Avisador?

- A) En el componente `EntityManager`.
- B) En el servicio de préstamos.
- C) En el recurso REST exclusivamente.
- D) En el componente Servlet exclusivamente.

### 2.8. Pregunta 8

El equipo usa Maven. ¿Qué comando ejecuta las pruebas unitarias vinculadas a la fase `test` sin empaquetar la aplicación?

- A) `mvn test`.
- B) `mvn validate`.
- C) `mvn clean`.
- D) `mvn dependency:tree`.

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

- A) Prestamo, mediante el atributo ejemplar.
- B) Ninguno, por tratarse de una relación bidireccional.
- C) Ejemplar, mediante prestamos.
- D) Ambos lados por igual.

### 2.11. Pregunta 11

El servicio de pruebas expone `http://localhost:8080/salud`. ¿Qué comando consulta ese recurso mediante GET y muestra las cabeceras junto con el cuerpo?

- A) `curl -i http://localhost:8080/salud`
- B) `curl -I http://localhost:8080/salud`
- C) `curl -X OPTIONS http://localhost:8080/salud`
- D) `curl -o respuesta.json http://localhost:8080/salud`

### 2.12. Pregunta 12

Tras ejecutar `Prestamo copia = em.merge(p);` con p separado y válido, ¿qué referencia representa el objeto gestionado retornado?

- A) Ninguna de las dos.
- B) Solo `p`.
- C) Solo `copia`.
- D) Ambas referencias.

### 2.13. Pregunta 13

¿Qué identificadores devuelve la consulta JPQL P2 con los datos iniciales?

```java
List<Long> ids = em.createQuery(
    "SELECT p.id FROM Prestamo p " +
    "WHERE p.estado = :estado ORDER BY p.id",
    Long.class
).setParameter("estado", "ABIERTO")
 .getResultList();
```

- A) `101, 103`.
- B) `103, 104`.
- C) `101, 102`.
- D) `102, 104`.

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

En una prueba JUnit Jupiter, se quiere comprobar que `servicio.contarAbiertos()` devuelve 2. Con `Assertions` importada, ¿qué instrucción es correcta?

- A) `Assertions.assertFalse(servicio.contarAbiertos() == 2);`
- B) `Assertions.assertNotEquals(2, servicio.contarAbiertos());`
- C) `Assertions.assertNull(servicio.contarAbiertos());`
- D) `Assertions.assertEquals(2, servicio.contarAbiertos());`
