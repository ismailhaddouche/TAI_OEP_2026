# Tema 5. Arquitectura Java EE/Jakarta EE y plataforma.NET: componentes, persistencia y seguridad. Características, elementos, lenguajes y funciones en ambos entornos. Desarrollo de interfaces.

**Bloque III. Desarrollo de sistemas**

## 1. Java: lenguaje y plataforma

### 1.1. Ediciones y entorno de ejecución

<mark>Java es un lenguaje de tipado estático y una plataforma de ejecución. La compilación genera bytecode, independiente de la arquitectura física, que se ejecuta mediante una máquina virtual compatible.</mark>

| Elemento | Función |
| --- | --- |
| <mark>Java SE (Standard Edition)</mark> | <mark>Lenguaje, bibliotecas y entorno de ejecución de propósito general.</mark> |
| <mark>Java EE (Enterprise Edition)</mark> | <mark>Denominación histórica de las especificaciones empresariales.</mark> |
| <mark>Jakarta EE</mark> | <mark>Continuación de Java EE bajo Eclipse Foundation.</mark> |
| <mark>Java ME (Micro Edition)</mark> | <mark>Dispositivos con recursos limitados.</mark> |
| <mark>JavaFX</mark> | <mark>Tecnología gráfica distribuida separadamente del JDK moderno.</mark> |

| Sigla | Significado y función |
| --- | --- |
| <mark>JDK</mark> | <mark>Java Development Kit: compilador, herramientas, bibliotecas y entorno de ejecución.</mark> |
| <mark>JRE</mark> | <mark>Java Runtime Environment: JVM y bibliotecas de ejecución. No siempre se distribuye por separado.</mark> |
| <mark>JVM</mark> | <mark>Java Virtual Machine: carga, verifica y ejecuta bytecode.</mark> |
| <mark>JIT</mark> | <mark>Just-In-Time: compilación de bytecode a código nativo durante la ejecución.</mark> |
| <mark>GC</mark> | <mark>Garbage Collector: recupera memoria de objetos que ya no son alcanzables.</mark> |

![Relación entre JDK, entorno de ejecución y JVM.](../../recursos/imagenes/jdk-jre-jvm-contenedores.svg)

Los archivos `.java` se compilan a `.class` mediante `javac`. La orden `java` inicia el entorno de ejecución. La portabilidad depende de la versión de la JVM y de las bibliotecas utilizadas; no implica que cualquier aplicación sea compatible con cualquier versión de Java.

GraalVM Native Image aplica compilación anticipada (AOT, Ahead-of-Time) al bytecode Java para producir un ejecutable nativo para una plataforma concreta.

### 1.2. Herramientas, módulos y versiones

| Herramienta | Función |
| --- | --- |
| <mark>`javac` / `java`</mark> | <mark>Compilar / ejecutar.</mark> |
| <mark>`jar` / `jarsigner`</mark> | <mark>Empaquetar / firmar y verificar archivos JAR.</mark> |
| <mark>`javap`</mark> | <mark>Mostrar información y desensamblar bytecode de archivos `.class`.</mark> |
| <mark>`javadoc`</mark> | <mark>Generar documentación de las API.</mark> |
| <mark>`jdb`</mark> | <mark>Depurar aplicaciones.</mark> |
| <mark>`jshell`</mark> | <mark>Entorno interactivo REPL (Read-Eval-Print Loop), desde Java 9.</mark> |
| `jlink` | Construir imágenes de ejecución modulares. |
| `jdeps` / `jdeprscan` | Analizar dependencias / detectar API obsoletas. |
| <mark>`keytool`</mark> | <mark>Administrar claves y certificados.</mark> |
| `jconsole` / `jcmd` | Monitorizar y diagnosticar la JVM. |
| `rmiregistry` | Registro para localizar objetos remotos RMI. |

El <mark>classpath localiza clases y bibliotecas</mark>; el <mark>module path localiza módulos</mark>. <mark>Java 9 incorporó el Java Platform Module System (JPMS)</mark>, con descriptores <mark>`module-info.java`</mark>. Un cargador de clases (<mark>class loader</mark>) incorpora clases a la JVM.

| Versión | Hitos |
| --- | --- |
| <mark>Java 8</mark> | <mark>Lambdas, Stream API y `java.time`.</mark> |
| <mark>Java 9</mark> | <mark>JPMS, JShell y jlink.</mark> |
| <mark>Java 11</mark> | <mark>Cliente HTTP estándar; retirada de módulos Java EE y CORBA del JDK 11, incluidas las herramientas `wsimport` y `xjc`.</mark> |
| <mark>Java 17</mark> | <mark>Versión LTS (Long-Term Support); clases selladas.</mark> |
| <mark>Java 21</mark> | <mark>LTS; hilos virtuales definitivos (JEP 444).</mark> |
| <mark>Java 25</mark> | <mark>LTS; mantiene la evolución de la plataforma SE.</mark> |

LTS designa versiones con soporte prolongado según la política del distribuidor, no un requisito general de Jakarta EE.

### 1.3. Particularidades del lenguaje

| Concepto | Java |
| --- | --- |
| <mark>Tipos primitivos</mark> | <mark>`byte` (8 bits), `short` (16), `int` (32), `long` (64), `float` (32), `double` (64), `char` (unidad UTF-16 de 16 bits) y `boolean`.</mark> |
| <mark>Referencias</mark> | <mark>Clases, interfaces y arrays; `null` indica ausencia de referencia.</mark> |
| <mark>Envoltorios</mark> | <mark>`Byte`, `Short`, `Integer`, `Long`, `Float`, `Double`, `Character` y `Boolean`; boxing y unboxing.</mark> |
| <mark>Parámetros</mark> | <mark>Siempre por valor, incluida la copia de una referencia a un objeto.</mark> |
| <mark>Cadenas</mark> | <mark>`String` es inmutable; `StringBuilder` permite construir texto modificable.</mark> |
| <mark>Comparación</mark> | <mark>`==` compara valores primitivos o identidad de referencias; `equals()` expresa igualdad lógica según implementación.</mark> |
| <mark>Herencia</mark> | <mark>Una superclase directa (`extends`); varias interfaces (`implements`).</mark> |
| <mark>Visibilidad</mark> | <mark>`public`, `protected`, `private` y acceso de paquete si no se indica modificador.</mark> |
| <mark>Modificadores</mark> | <mark>`static` (miembro de clase), `final` (restricción de reasignación, sobrescritura o herencia según elemento), `abstract`, `native`, `transient` y `volatile`.</mark> |
| <mark>Excepciones</mark> | <mark>Las comprobadas deben capturarse o declararse; `RuntimeException` y `Error` no están sujetas a esa obligación.</mark> |

En Java 17, el punto de entrada tradicional es <mark>`public static void main(String[] args)`</mark>. Los <mark>argumentos no incluyen el nombre del programa</mark>. La declaración <mark>`package` identifica el paquete</mark> y <mark>`import` permite utilizar nombres simples de otros paquetes</mark>. <mark>`java.lang` se importa implícitamente</mark>.

La sentencia `try-with-resources` cierra recursos que implementan `AutoCloseable`. `finally` permite ejecutar tareas de limpieza en condiciones normales de ejecución; la recolección de basura no sustituye el cierre de conexiones o archivos.

### 1.4. Colecciones, genéricos y Stream

<mark>Java Collections Framework define interfaces y clases para organizar objetos.</mark> Los genéricos permiten especificar el tipo de elemento y <mark>comprobarlo en compilación</mark>; los tipos primitivos se representan mediante sus envoltorios.

| Contrato | Características |
| --- | --- |
| <mark>`Iterable`</mark> | <mark>Permite recorrer elementos mediante `iterator()`.</mark> |
| <mark>`Collection`</mark> | <mark>Base de `List`, `Set` y `Queue`; operaciones `add()`, `remove()`, `size()` y `contains()`.</mark> |
| <mark>`List`</mark> | <mark>Secuencia ordenada con repetidos; `ArrayList`, `LinkedList`; acceso `get()`.</mark> |
| <mark>`Set`</mark> | <mark>Sin duplicados; `HashSet` sin orden garantizado, `TreeSet` ordenado.</mark> |
| <mark>`Queue` / `Deque`</mark> | <mark>Cola / cola de doble extremo; `offer()`, `poll()`, `peek()`.</mark> |
| <mark>`Map`</mark> | <mark>Claves y valores; no extiende `Collection`. `HashMap`, `TreeMap` y `LinkedHashMap`.</mark> |

`Map` proporciona `put()`, `get()`, `containsKey()`, `keySet()`, `values()` y `entrySet()`. `LinkedList` también implementa `Deque`; `ArrayDeque` permite implementar pilas y colas.

En una `List<Integer>` que admite borrados, `remove(20)` elimina el elemento situado en el índice 20 y `remove(Integer.valueOf(20))` elimina la primera aparición del valor 20 si existe. El borrado es opcional en `List`. `ArrayList` lo admite. `List.of()` crea listas no modificables y `Arrays.asList()` crea listas de tamaño fijo que permiten sustituir elementos mediante `set()`.

En un `Deque`, `addLast()` inserta al final y `pollFirst()` extrae del principio o devuelve `null` si está vacío.

Las expresiones lambda implementan interfaces funcionales, como `Predicate<T>`, `Function<T,R>`, `Consumer<T>` y `Supplier<T>`. Stream API procesa secuencias mediante operaciones intermedias, normalmente perezosas, y terminales.

| Operación | Función |
| --- | --- |
| <mark>`filter()`</mark> | <mark>Seleccionar elementos que cumplen un predicado.</mark> |
| <mark>`map()`</mark> | <mark>Transformar elementos.</mark> |
| <mark>`sorted()` / `distinct()`</mark> | <mark>Ordenar / eliminar repetidos.</mark> |
| <mark>`reduce()` / `collect()`</mark> | <mark>Combinar resultados / agruparlos.</mark> |
| <mark>`count()` / `forEach()`</mark> | <mark>Contar / realizar una acción por elemento.</mark> |
| <mark>`forEachOrdered()`</mark> | <mark>Realizar una acción por elemento siguiendo el orden de encuentro, si la secuencia lo tiene definido.</mark> |

### 1.5. Bibliotecas estándar y herramientas externas

| Paquete | Función y ejemplos |
| --- | --- |
| <mark>`java.lang`</mark> | <mark>`Object`, `String`, `Math`, `System`, `Thread`.</mark> |
| <mark>`java.util`</mark> | <mark>Colecciones, `Scanner`, `Optional`.</mark> |
| <mark>`java.io` / `java.nio.file`</mark> | <mark>Flujos, archivos, `Path` y `Files`.</mark> |
| <mark>`java.net`</mark> | <mark>`Socket`, `ServerSocket`, `URL`, `URI`.</mark> |
| <mark>`java.net.http`</mark> | <mark>Cliente `java.net.http.HttpClient`, `HttpRequest` y `HttpResponse` desde Java 11.</mark> |
| <mark>`java.sql` / `javax.sql`</mark> | <mark>JDBC, `Connection` y `DataSource`.</mark> |
| <mark>`javax.naming`</mark> | <mark>JNDI, `InitialContext`.</mark> |
| <mark>`java.time`</mark> | <mark>`LocalDate`, `LocalTime`, `LocalDateTime`, `Instant`, `ZonedDateTime`.</mark> |
| <mark>`java.util.concurrent`</mark> | <mark>Tareas, ejecutores, sincronización.</mark> |
| `java.util.regex` / `java.util.logging` | Expresiones regulares / registro. |
| `java.security` / `javax.crypto` | Seguridad y criptografía. |
| `javax.xml.parsers` / `javax.xml.stream` | XML: DOM, SAX y StAX. |
| `java.awt` / `javax.swing` | Interfaces gráficas. |
| `java.lang.reflect` | Reflexión. |

<mark>`LocalDateTime` no contiene zona ni desplazamiento UTC; `OffsetDateTime` contiene desplazamiento; `ZonedDateTime` contiene zona y `Instant` representa un punto en la línea temporal.</mark>

| Biblioteca o producto | Función |
| --- | --- |
| <mark>Spring Framework / Spring Boot</mark> | <mark>Inversión de control, desarrollo web y autoconfiguración; no son Jakarta EE.</mark> |
| <mark>Hibernate ORM / EclipseLink</mark> | <mark>Implementaciones de persistencia JPA.</mark> |
| <mark>Jackson / Gson</mark> | <mark>Procesamiento JSON.</mark> |
| <mark>JDOM</mark> | <mark>Modelo de objetos XML para Java.</mark> |
| <mark>Apache HttpComponents / Commons IO</mark> | <mark>Cliente HTTP y utilidades de entrada/salida.</mark> |
| <mark>SLF4J / Logback / Log4j 2</mark> | <mark>Fachada de registro / implementaciones o sistemas de registro.</mark> |
| <mark>JUnit / Mockito / JMeter</mark> | <mark>Pruebas unitarias, dobles de prueba y pruebas de carga.</mark> |
| <mark>Flyway / Liquibase</mark> | <mark>Migraciones del esquema de base de datos.</mark> |
| <mark>Apache POI / PDFBox / Tika</mark> | <mark>Documentos Office, PDF y extracción de contenido.</mark> |

Spring MVC desarrolla aplicaciones web mediante MVC; Spring Data facilita el acceso a datos; Spring Security aporta autenticación y autorización. Spring Boot simplifica la configuración y ejecución de aplicaciones, habitualmente con servidor incorporado.

En Spring MVC, `DispatcherServlet` actúa como controlador frontal y delega en los componentes que procesan la solicitud. `ResponseEntity.created(uri).build()` devuelve una respuesta HTTP 201 sin cuerpo con `Location` apuntando a `uri`. Spring JDBC ofrece `JdbcTemplate` para ejecutar SQL con parámetros y gestionar operaciones repetitivas de JDBC.

### 1.6. Concurrencia y tareas

Un hilo es una unidad de ejecución dentro de un proceso. <mark>`Thread.start()` inicia un hilo</mark>; <mark>llamar a `run()` directamente no crea otro hilo</mark>. <mark>`join()` espera su terminación</mark> y <mark>`sleep()` suspende temporalmente el hilo actual sin liberar los monitores que posee</mark>.

| Elemento | Función |
| --- | --- |
| <mark>`Runnable`</mark> | <mark>Tarea sin resultado.</mark> |
| <mark>`Callable<V>`</mark> | <mark>Tarea con resultado y posibilidad de lanzar excepciones comprobadas.</mark> |
| <mark>`ExecutorService`</mark> | <mark>Ejecuta tareas mediante un servicio de ejecución; puede utilizar un pool.</mark> |
| <mark>`Future<V>` / `CompletableFuture`</mark> | <mark>Resultado futuro / composición de operaciones asíncronas.</mark> |
| <mark>`synchronized`</mark> | <mark>Exclusión mutua mediante monitor.</mark> |
| <mark>`wait()` / `notifyAll()`</mark> | <mark>Esperar liberando el monitor / despertar hilos en espera del mismo monitor.</mark> |
| <mark>`volatile`</mark> | <mark>Visibilidad y orden de accesos; no convierte `i++` en operación atómica.</mark> |
| <mark>`AtomicInteger`</mark> | <mark>Operaciones atómicas, como `incrementAndGet()`.</mark> |
| <mark>`Semaphore`</mark> | <mark>Limita accesos simultáneos mediante permisos.</mark> |
| `ReentrantLock` | Bloqueo explícito, liberado mediante `unlock()`. |
| `ReentrantReadWriteLock` | Lectores concurrentes o escritor exclusivo. |
| `CountDownLatch` / `CyclicBarrier` | Espera de eventos / coordinación de participantes. |
| `BlockingQueue` | Cola con operaciones bloqueantes para productor-consumidor. |
| `ProcessBuilder` | Inicia procesos externos. |

Si dos hilos leen el valor 0 de un contador entero antes de que se realice la primera escritura, ambos pueden guardar 1 al ejecutar `contador++`. El método `AtomicInteger.incrementAndGet()` realiza el incremento como una operación atómica.

En un patrón productor-consumidor con una `BlockingQueue` de capacidad limitada, `put()` espera si la cola está llena y `take()` espera si está vacía.

Los estados de `Thread.State` son `NEW`, `RUNNABLE`, `BLOCKED`, `WAITING`, `TIMED_WAITING` y `TERMINATED`. Los hilos virtuales de Java 21 permiten gestionar gran número de tareas bloqueantes con menor coste por hilo; no incrementan por sí mismos la capacidad de cálculo de la CPU.

### 1.7. Construcción y empaquetado

<mark>Apache Maven define el proyecto mediante `pom.xml`, con coordenadas `groupId`, `artifactId` y `version`. Su estructura habitual incluye `src/main/java`, `src/main/resources`, `src/test/java` y `target`.</mark> Las fases principales son validate, compile, test, package, verify, install y deploy; `mvn clean package` limpia y empaqueta. Gradle utiliza normalmente `build.gradle` o `build.gradle.kts`.

| Archivo | Contenido |
| --- | --- |
| <mark>JAR (Java Archive)</mark> | <mark>Clases y recursos; biblioteca o aplicación.</mark> |
| <mark>WAR (Web Application Archive)</mark> | <mark>Aplicación web desplegable.</mark> |
| <mark>EAR (Enterprise Application Archive)</mark> | <mark>Aplicación empresarial con varios módulos.</mark> |

## 2. Arquitectura Java EE y Jakarta EE

### 2.1. Evolución, perfiles e implementaciones

<mark>Jakarta EE es un conjunto de especificaciones empresariales sobre Java SE.</mark> <mark>Eclipse Foundation mantiene la plataforma</mark> tras la transferencia de Java EE por Oracle. El código utiliza las API; los servidores y proveedores aportan su implementación.

| Edición | Característica |
| --- | --- |
| <mark>J2EE 1.2–1.4</mark> | <mark>Servlet, JSP, EJB y servicios empresariales clásicos.</mark> |
| <mark>Java EE 5–8</mark> | <mark>Anotaciones, JPA, CDI y simplificación de EJB.</mark> |
| <mark>Jakarta EE 8</mark> | <mark>Conserva las API empresariales con `javax.*`.</mark> |
| <mark>Jakarta EE 9</mark> | <mark>Cambia las API transferidas a `jakarta.*`.</mark> |
| Jakarta EE 9.1 | Añade compatibilidad con Java SE 11. |
| <mark>Jakarta EE 10</mark> | <mark>Introduce Core Profile; base Java SE 11.</mark> |
| <mark>Jakarta EE 11</mark> | <mark>Base Java SE 17; Jakarta Persistence 3.2 y Jakarta Data 1.0; retira la especificación Managed Beans en favor de CDI.</mark> |

El cambio de espacio de nombres no afecta a los paquetes de Java SE como `javax.sql`, `javax.naming`, `javax.swing` o `javax.crypto`. Una aplicación empresarial `javax.servlet` no es directamente compatible con un entorno que exige `jakarta.servlet` sin adaptación.

| Perfil | Alcance |
| --- | --- |
| <mark>Platform</mark> | <mark>Conjunto amplio de servicios empresariales.</mark> |
| <mark>Web Profile</mark> | <mark>Aplicaciones web con persistencia, CDI, transacciones y EJB Lite, entre otros.</mark> |
| <mark>Core Profile</mark> | <mark>Servicios ligeros con CDI Lite y REST/JSON; no exige Servlet.</mark> |

Los TCK (Technology Compatibility Kits) permiten comprobar la compatibilidad con las especificaciones. Ejemplos de servidores empresariales son Eclipse GlassFish, Payara Server, WildFly (sucesor de JBoss AS), Open Liberty y Oracle WebLogic. <mark>Apache Tomcat es fundamentalmente un contenedor Servlet y JSP, no una implementación completa de Jakarta EE Platform.</mark> Jetty es un servidor y contenedor Servlet; Apache TomEE añade tecnologías empresariales a Tomcat.

MicroProfile es una iniciativa de especificaciones para microservicios Java: Config, Fault Tolerance, Health, OpenAPI, REST Client y Telemetry, entre otras. Complementa Jakarta EE sin ser equivalente a la plataforma completa.

### 2.2. Capas y contenedores

<mark>El <u>contenedor</u> administra componentes y su ciclo de vida, seguridad, recursos, inyección y transacciones según el perfil. Una capa lógica separa responsabilidades; no requiere un servidor físico independiente.</mark>

**Arquitectura de una aplicación Jakarta EE**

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
    A["Cliente<br/>Navegador o aplicación"] --> B["Contenedor web"]
    B --> C["Servlet, Faces<br/>o Jakarta REST"]
    C --> D["Servicios de negocio<br/>CDI o EJB"]
    D --> E["Persistencia<br/>JPA o JDBC"]
    E --> F["SGBD"]
    G["Servicios<br/>del contenedor"] --> D
    G --> C
    G --> E
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,G principal;
    class B,D,E categoria;
    class C,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

- Presentación: Servlet, Faces y recursos REST reciben solicitudes.
- Negocio: servicios CDI o EJB aplican reglas y permisos.
- Persistencia: JPA o JDBC acceden al SGBD (sistema de gestión de bases de datos).
- Infraestructura: servidor, recursos, transacciones, seguridad y mensajería.

### 2.3. API empresariales

| API | Función |
| --- | --- |
| <mark>Jakarta Servlet</mark> | <mark>Peticiones y respuestas HTTP.</mark> |
| <mark>Jakarta Pages (JSP)</mark> | <mark>Páginas dinámicas del servidor.</mark> |
| <mark>Jakarta Faces (JSF)</mark> | <mark>Interfaces web de componentes.</mark> |
| <mark>CDI</mark> | <mark>Contextos e inyección de dependencias.</mark> |
| <mark>Jakarta Enterprise Beans (EJB)</mark> | <mark>Componentes empresariales administrados.</mark> |
| <mark>Jakarta Persistence (JPA)</mark> | <mark>Persistencia y mapeo objeto-relacional.</mark> |
| <mark>Jakarta Data</mark> | <mark>Repositorios y abstracción de acceso a datos.</mark> |
| <mark>Jakarta Transactions (JTA)</mark> | <mark>Coordinación de transacciones.</mark> |
| <mark>Jakarta REST (JAX-RS)</mark> | <mark>Servicios REST.</mark> |
| <mark>Jakarta Messaging (JMS)</mark> | <mark>Mensajería asíncrona.</mark> |
| <mark>Jakarta Validation</mark> | <mark>Validación declarativa de datos.</mark> |
| <mark>Jakarta Security</mark> | <mark>Identidad, autenticación y autorización.</mark> |
| <mark>Jakarta WebSocket</mark> | <mark>Comunicación persistente bidireccional.</mark> |
| <mark>JSON-P / JSON-B</mark> | <mark>Procesamiento JSON / enlace JSON con objetos.</mark> |
| <mark>Jakarta Mail</mark> | <mark>Correo electrónico.</mark> |
| <mark>Jakarta Batch</mark> | <mark>Procesamiento por lotes. Un paso puede leer elementos, transformarlos y escribir los resultados por bloques.</mark> |
| <mark>Jakarta Connectors (JCA)</mark> | <mark>Integración con sistemas empresariales.</mark> |

<mark>JDBC (Java Database Connectivity) y JNDI (Java Naming and Directory Interface) pertenecen a Java SE. JNDI localiza recursos por nombre: `InitialContext.lookup()` permite obtener un `DataSource` registrado. `@Resource` inyecta recursos administrados.</mark>

JAX-WS (XML Web Services), JAXB (XML Binding), SAAJ (SOAP with Attachments API for Java) y JAX-RPC son denominaciones de tecnologías XML y SOAP de distintas generaciones. JAXB enlaza documentos XML con objetos; JAX-WS facilita servicios SOAP; JAX-RPC es anterior. No todas forman parte de las ediciones modernas de Jakarta EE. Apache CXF es un framework para servicios web.

### 2.4. CDI, JavaBeans y Enterprise Beans

<mark>CDI (Contexts and Dependency Injection) permite resolver dependencias por tipo y calificadores, gestionar su ciclo de vida y emitir eventos. La inversión de control reduce el acoplamiento a implementaciones concretas.</mark>

| Anotación CDI | Finalidad |
| --- | --- |
| <mark>`@Inject`</mark> | <mark>Inyectar una dependencia.</mark> |
| <mark>`@ApplicationScoped`</mark> | <mark>Ámbito de aplicación.</mark> |
| <mark>`@RequestScoped`</mark> | <mark>Ámbito de petición.</mark> |
| <mark>`@SessionScoped`</mark> | <mark>Ámbito de sesión; sujeto a requisitos de pasivación.</mark> |
| <mark>`@Dependent`</mark> | <mark>Ciclo de vida dependiente del consumidor.</mark> |
| <mark>`@Named`</mark> | <mark>Exponer un nombre resoluble desde Expression Language.</mark> |
| <mark>`@Produces`</mark> | <mark>Declarar un productor de dependencias.</mark> |
| <mark>`@Qualifier`</mark> | <mark>Definir un calificador para distinguir implementaciones.</mark> |

`@PostConstruct` y `@PreDestroy` señalan callbacks de ciclo de vida en componentes compatibles.

Un POJO (Plain Old Java Object) es un objeto Java ordinario sin exigencia de heredar de clases de un framework. Un JavaBean sigue convenciones de propiedades, getters/setters y constructor público sin argumentos para su uso por herramientas; no equivale a un EJB.

Los Enterprise Beans son componentes administrados que pueden disponer de transacciones, seguridad y otros servicios del contenedor.

| Tipo EJB | Característica |
| --- | --- |
| <mark>Stateless Session Bean (`@Stateless`)</mark> | <mark>No conserva estado conversacional de un cliente entre invocaciones.</mark> |
| <mark>Stateful Session Bean (`@Stateful`)</mark> | <mark>Mantiene estado conversacional de un cliente.</mark> |
| <mark>Singleton Session Bean (`@Singleton`)</mark> | <mark>Instancia empresarial compartida en el ámbito previsto.</mark> |
| <mark>MDB (`@MessageDriven`)</mark> | <mark>Procesa mensajes de forma asíncrona.</mark> |
| <mark>Entity Bean</mark> | <mark>Componente de persistencia histórico anterior a JPA.</mark> |

Los EJB de sesión pueden ofrecer vistas locales o remotas. Un MDB (Message-Driven Bean) no se invoca como un servicio de sesión ordinario. Las transacciones administradas por el contenedor (CMT) se distinguen de las administradas por el bean (BMT).

### 2.5. Despliegue y configuración

| Recurso | Finalidad |
| --- | --- |
| `WEB-INF/web.xml` | Configuración Servlet, mapeos, filtros y restricciones. |
| `WEB-INF/classes` | Clases y recursos de aplicación web. |
| `WEB-INF/lib` | Bibliotecas de aplicación web. |
| `META-INF/ejb-jar.xml` | Descriptor EJB. |
| `META-INF/application.xml` | Descriptor EAR. |
| `META-INF/persistence.xml` | Unidades de persistencia JPA. |
| `beans.xml` | Descriptor CDI, bajo META-INF o WEB-INF según empaquetado. |

Las anotaciones permiten sustituir numerosas declaraciones XML. Los descriptores pueden complementar o modificar la configuración conforme a las reglas de cada especificación. <mark>Los recursos de `WEB-INF` no son accesibles directamente como archivos públicos del navegador.</mark>

## 3. Persistencia y transacciones en Java

### 3.1. JDBC: acceso directo a datos

<mark>JDBC proporciona una API estándar para ejecutar SQL</mark> mediante controladores específicos del SGBD. <mark>Los controladores tipo 1 utilizan un puente; tipo 2, bibliotecas nativas; tipo 3, middleware; tipo 4, protocolo del SGBD mediante Java.</mark> Los controladores tipo 4 son habituales en aplicaciones modernas.

| Tipo | Función |
| --- | --- |
| <mark>`DriverManager`</mark> | <mark>Obtiene conexiones mediante controladores registrados.</mark> |
| <mark>`DataSource`</mark> | <mark>Fuente de conexiones configurable, compatible con pooling según implementación.</mark> |
| <mark>`Connection`</mark> | <mark>Conexión y control de transacción.</mark> |
| <mark>`Statement`</mark> | <mark>Ejecuta sentencias SQL.</mark> |
| <mark>`PreparedStatement`</mark> | <mark>Sentencia parametrizada y potencialmente precompilada.</mark> |
| <mark>`CallableStatement`</mark> | <mark>Invoca procedimientos almacenados.</mark> |
| <mark>`ResultSet`</mark> | <mark>Filas devueltas por una consulta.</mark> |

| Método | Resultado |
| --- | --- |
| <mark>`executeQuery()`</mark> | <mark>Devuelve un `ResultSet`.</mark> |
| <mark>`executeUpdate()`</mark> | <mark>Devuelve número de filas afectadas o 0 para sentencias que no producen ese recuento.</mark> |
| <mark>`execute()`</mark> | <mark>Indica si el primer resultado es un `ResultSet`.</mark> |
| <mark>`ResultSet.next()`</mark> | <mark>Avanza a la siguiente fila.</mark> |
| <mark>`setAutoCommit(false)`</mark> | <mark>Desactiva confirmación automática.</mark> |
| <mark>`commit()` / `rollback()`</mark> | <mark>Confirma / revierte la transacción.</mark> |

Los parámetros JDBC usan índices desde **1**. La parametrización separa datos e instrucciones SQL y ayuda a prevenir inyección SQL. Ejemplo de fragmento JDBC dentro de un método con conexión `con` disponible:

```java
String sql = "SELECT nombre_alumno FROM alumno WHERE id_alumno = ?";
try (PreparedStatement ps = con.prepareStatement(sql)) {
    ps.setString(1, "A1");
    try (ResultSet rs = ps.executeQuery()) {
        while (rs.next()) {
            System.out.println(rs.getString("nombre_alumno"));
        }
    }
}
```

`setString(1, "A1")` asocia `A1` al primer `?`. `executeQuery()` devuelve un cursor situado antes de la primera fila. Cada `next()` avanza: si hay una fila, se imprime su nombre; si no, termina el bucle. El ejemplo requiere `java.sql` y gestión de `SQLException`.

Si hay un pool, cerrar la conexión lógica suele devolverla al pool para reutilizar la conexión física. `DataSource` por sí solo no garantiza pooling.

### 3.2. ORM y Jakarta Persistence (JPA)

<mark>El <u>mapeo objeto-relacional</u> (ORM, Object-Relational Mapping) vincula clases, atributos y asociaciones con tablas, columnas y claves. JPA es la especificación; Hibernate ORM, EclipseLink y OpenJPA son implementaciones. El proveedor utiliza JDBC para acceder a bases de datos relacionales.</mark>

La entidad representa un objeto persistente con identidad. En JPA, el contexto de persistencia mantiene las instancias gestionadas y registra sus modificaciones.

| Anotación | Función |
| --- | --- |
| <mark>`@Entity` / `@Table`</mark> | <mark>Entidad / tabla asociada.</mark> |
| <mark>`@Id` / `@GeneratedValue`</mark> | <mark>Identificador / generación de clave.</mark> |
| <mark>`@Basic` / `@Column`</mark> | <mark>Propiedad persistente / mapeo de columna.</mark> |
| <mark>`@Embeddable` / `@Embedded`</mark> | <mark>Tipo de valor / incorporación en entidad.</mark> |
| <mark>`@EmbeddedId` / `@IdClass`</mark> | <mark>Clave primaria compuesta.</mark> |
| <mark>`@Transient`</mark> | <mark>Atributo no persistente.</mark> |
| <mark>`@Version`</mark> | <mark>Control optimista de concurrencia.</mark> |
| <mark>`@JoinColumn` / `@JoinTable`</mark> | <mark>Columna / tabla de unión.</mark> |
| <mark>`@NamedQuery` / `@NamedNativeQuery`</mark> | <mark>Consulta JPQL / SQL nativo con nombre.</mark> |

Fragmento de entidad para Jakarta EE 10 o 11; las anotaciones proceden de `jakarta.persistence`.

```java
@Entity
@Table(name = "alumno")
public class Alumno {
    @Id
    @GeneratedValue
    private Long id;

    @Column(nullable = false)
    private String nombre;

    protected Alumno() {
    }
}
```

### 3.3. Relaciones, carga y cascadas

| Anotación | Cardinalidad y carga por defecto en JPA 3.1/3.2 |
| --- | --- |
| <mark>`@ManyToOne`</mark> | <mark>Muchos a uno; `EAGER`.</mark> |
| <mark>`@OneToOne`</mark> | <mark>Uno a uno; `EAGER`.</mark> |
| <mark>`@OneToMany`</mark> | <mark>Uno a muchos; `LAZY`.</mark> |
| <mark>`@ManyToMany`</mark> | <mark>Muchos a muchos; `LAZY`.</mark> |

<mark>`EAGER` exige carga anticipada. `LAZY` es una indicación de carga diferida al proveedor. En una asociación bidireccional, `mappedBy` se declara en el lado inverso y apunta al atributo del lado propietario, que controla la actualización del vínculo.</mark>

En `@ManyToOne`, `optional` vale `true` por defecto. `optional = false` exige que la entidad tenga una referencia asociada. `@JoinColumn(nullable = false)` declara no anulable la columna de unión al generar el esquema. Si el esquema ya existe, la base de datos debe aplicar su propia restricción `NOT NULL`.

`cascade` propaga operaciones como `PERSIST`, `MERGE` y `REMOVE`; `orphanRemoval` puede eliminar entidades dependientes separadas de su relación cuando se aplica a asociaciones compatibles. Cascada, carga y propiedad de la asociación son conceptos independientes.

### 3.4. EntityManager, estados y consultas

<mark>`EntityManager` administra el <u>contexto de persistencia</u>: el conjunto de entidades que está gestionando. Cambiar una entidad gestionada puede dar lugar a una actualización al sincronizar el contexto; cambiar una entidad separada no la actualiza por sí solo.</mark>

`@PersistenceContext` permite inyectar una referencia a un `EntityManager` administrado por el contenedor. `EntityManagerFactory` permite a la aplicación crear su propio `EntityManager` cuando corresponde.

**Estados de una entidad JPA**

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
    A["Nueva<br/>Sin contexto asociado"] -->|persist| B["Gestionada"]
    B -->|detach o fin de contexto| C["Separada"]
    C -->|merge: copia estado| B
    B -->|remove| D["Eliminada"]
    D -->|flush y confirmación| E["Borrado en base de datos"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class B principal;
    class A,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Método | Efecto |
| --- | --- |
| <mark>`persist()`</mark> | <mark>Hace gestionada una entidad nueva.</mark> |
| <mark>`find()`</mark> | <mark>Busca por clave primaria; devuelve `null` si no existe.</mark> |
| <mark>`getReference()`</mark> | <mark>Obtiene una referencia cuyo estado puede cargarse posteriormente. Si falta la entidad, lanza `EntityNotFoundException` al acceder a su estado o al pedir la referencia.</mark> |
| <mark>`merge()`</mark> | <mark>Devuelve la instancia gestionada que contiene el estado de la entidad pasada como argumento.</mark> |
| <mark>`remove()`</mark> | <mark>Marca una entidad gestionada para eliminarla.</mark> |
| <mark>`flush()`</mark> | <mark>Sincroniza el contexto con la base; no confirma por sí solo la transacción.</mark> |
| <mark>`detach()` / `clear()`</mark> | <mark>Separa una entidad / todas las entidades del contexto.</mark> |
| <mark>`refresh()` / `contains()`</mark> | <mark>Recarga el estado / comprueba si la entidad está gestionada.</mark> |

<mark>Si `alumno` está separado, `em.merge(alumno)` copia su estado a la instancia gestionada que devuelve. Cualquier cambio posterior destinado a la base debe realizarse sobre esa instancia. `alumno` sigue separado.</mark>

<mark>JPQL</mark> (Jakarta Persistence Query Language, históricamente Java Persistence Query Language) <mark>opera sobre entidades y atributos. SQL nativo opera sobre tablas y columnas.</mark> <mark>Criteria API construye consultas programáticamente.</mark> Ejemplo de consulta JPQL parametrizada, con `em` como `EntityManager`:

```java
em.createQuery(
    "SELECT a FROM Alumno a WHERE a.nombre = :nombre", Alumno.class)
    .setParameter("nombre", "Eva")
    .getResultList();
```

`getResultList()` devuelve una lista, posiblemente vacía. `getSingleResult()` lanza `NoResultException` si no hay resultados y `NonUniqueResultException` si hay varios. Desde Jakarta Persistence 3.2, `getSingleResultOrNull()` devuelve `null` si la consulta no produce resultados y también lanza `NonUniqueResultException` si hay varios.

`@Query` de Spring Data pertenece a esa biblioteca. Las anotaciones `@PrePersist`, `@PostPersist`, `@PreUpdate`, `@PostUpdate`, `@PreRemove`, `@PostRemove` y `@PostLoad` identifican callbacks de JPA.

### 3.5. Unidades de persistencia y transacciones

<mark>Una unidad de persistencia agrupa clases, proveedor y configuración de acceso a datos. Se declara habitualmente en `META-INF/persistence.xml`. `RESOURCE_LOCAL` identifica transacciones locales gestionadas mediante `EntityTransaction`; `JTA` utiliza Jakarta Transactions (históricamente Java Transaction API).</mark>

JTA coordina transacciones, incluidas las que afectan a varios recursos compatibles mediante XA. `@Transactional` permite declarar límites transaccionales en componentes compatibles. <mark>En EJB, `@TransactionAttribute` configura la propagación. `REQUIRED` reutiliza una transacción existente o inicia una nueva.</mark> Con `REQUIRES_NEW`, el contenedor suspende la transacción del invocador si existe, ejecuta el método en una nueva y reanuda la anterior al terminar.

El bloqueo optimista supone que los conflictos son poco frecuentes: normalmente comprueba una versión de la entidad antes de actualizarla y detecta si otra transacción la ha modificado. El bloqueo pesimista solicita a la base de datos un bloqueo para controlar accesos concurrentes. En Jakarta Persistence, el modo `PESSIMISTIC_WRITE` solicita un bloqueo de escritura sobre la entidad en la transacción activa.

La caché de primer nivel pertenece al contexto de persistencia. La de segundo nivel, cuando está configurada, puede reutilizar datos entre distintos contextos.

## 4. Interfaces y servicios Java

### 4.1. Servlet, filtros y sesiones

<mark>Un Servlet es un componente del servidor que recibe peticiones y genera respuestas. En aplicaciones HTTP se utiliza `HttpServlet`.</mark>

| Método | Función |
| --- | --- |
| <mark>`init()`</mark> | <mark>Inicialización de la instancia.</mark> |
| <mark>`service()`</mark> | <mark>Atiende solicitudes; en HttpServlet despacha según el método HTTP.</mark> |
| <mark>`doGet()` / `doPost()`</mark> | <mark>Tratan GET / POST.</mark> |
| <mark>`doPut()` / `doDelete()`</mark> | <mark>Tratan PUT / DELETE.</mark> |
| <mark>`destroy()`</mark> | <mark>Finalización antes de retirar la instancia.</mark> |

El contenedor puede atender peticiones concurrentes sobre la misma instancia; los datos de petición no deben guardarse en campos mutables compartidos sin protección. `@WebServlet` declara el mapeo de un Servlet; `@WebFilter` declara un filtro y `@WebListener` un oyente.

`HttpServletRequest` permite leer parámetros, cabeceras y atributos. `HttpServletResponse` configura estado, cabeceras y cuerpo mediante `getWriter()` para caracteres o `getOutputStream()` para bytes. Un `Filter` intercepta solicitudes y respuestas mediante `doFilter()` y `FilterChain`.

| Operación | Función |
| --- | --- |
| <mark>`getParameter()` / `getParameterValues()`</mark> | <mark>Devuelve el primer valor del parámetro o el conjunto de sus valores como un array, respectivamente.</mark> |
| <mark>`getHeader()`</mark> | <mark>Lee una cabecera HTTP por su nombre.</mark> |
| <mark>`getSession()`</mark> | <mark>Obtiene o crea sesión; `getSession(false)` no la crea.</mark> |
| <mark>`setAttribute()`</mark> | <mark>Almacena un atributo en el ámbito correspondiente.</mark> |
| <mark>`RequestDispatcher.forward()`</mark> | <mark>Reenvío interno en servidor, sin nueva petición del navegador.</mark> |
| <mark>`sendRedirect()`</mark> | <mark>Redirección del cliente; normalmente HTTP 302.</mark> |
| <mark>`sendError()`</mark> | <mark>Respuesta de error.</mark> |
| <mark>`addCookie()`</mark> | <mark>Añade una cookie de respuesta.</mark> |

En Jakarta Servlet 6.0, los parámetros de la cadena de consulta preceden a los del cuerpo de un POST con `application/x-www-form-urlencoded`. Para un mismo nombre, `getParameter()` devuelve el primer valor de `getParameterValues()`. Los cuerpos JSON se leen como contenido de la petición.

`ServletContext` representa la aplicación web y permite compartir información entre sus componentes. `ServletConfig` contiene la configuración de un Servlet concreto. `HttpSession` conserva atributos asociados a una sesión en el servidor; habitualmente el navegador envía la cookie `JSESSIONID` para identificarla. La cookie contiene el identificador de sesión, no necesariamente los datos almacenados en ella.

<mark>AJP (Apache JServ Protocol) conecta un servidor web frontal, por ejemplo Apache HTTP Server con `mod_jk`, con un backend Tomcat. El navegador utiliza HTTP, no AJP.</mark>

### 4.2. JSP, JSTL y Expression Language

<mark>Jakarta Pages (JSP, JavaServer Pages) permite generar contenido dinámico en el servidor. El contenedor traduce la página a un Servlet y lo compila. La página puede combinar marcado, expresiones, etiquetas y datos.</mark>

| Sintaxis | Función |
| --- | --- |
| <mark>`<%@ ... %>`</mark> | <mark>Directiva.</mark> |
| <mark>`<%= ... %>`</mark> | <mark>Expresión Java histórica.</mark> |
| <mark>`<% ... %>`</mark> | <mark>Scriptlet histórico.</mark> |
| <mark>`<%! ... %>`</mark> | <mark>Declaración histórica.</mark> |
| <mark>`${...}`</mark> | <mark>Expression Language (EL).</mark> |

JSTL (JSP Standard Tag Library, actualmente Jakarta Standard Tag Library) proporciona etiquetas para condiciones, iteraciones, formato y otras tareas; por ejemplo, `c:if` y `c:forEach`. EL accede a propiedades y objetos de los ámbitos de página, petición, sesión y aplicación. La lógica de negocio se mantiene en clases y servicios, no en scriptlets.

### 4.3. Jakarta Faces (JSF)

<mark>Jakarta Faces (JavaServer Faces) es un framework web de componentes gestionados en el servidor. Facelets utiliza vistas XHTML; `FacesServlet` coordina las peticiones y el ciclo de vida. Los componentes `h:form`, `h:inputText`, `h:commandButton` y `h:outputText` representan formularios, entradas, acciones y salidas.</mark>

El árbol de componentes se vincula mediante EL con propiedades de beans CDI. Faces integra conversión, validación, eventos, navegación y renderizado. `@ViewScoped` mantiene estado durante la vida de una vista.

**Ciclo de vida de Faces en un postback válido**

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
    A["Restaurar vista"] --> B["Aplicar valores<br/>de petición"]
    B --> C["Procesar validaciones"]
    C --> D["Actualizar valores<br/>del modelo"]
    D --> E["Invocar aplicación"]
    E --> F["Renderizar respuesta"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,F principal;
    class B,C,D,E categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Si falla conversión o validación, el ciclo puede pasar directamente al renderizado sin actualizar el modelo ni ejecutar la acción de negocio. La primera petición crea la vista; no recorre necesariamente todas las fases de un postback.

### 4.4. Jakarta REST y servicios web

<mark>Jakarta REST (JAX-RS) define recursos mediante anotaciones. Los proveedores Jersey, RESTEasy y Apache CXF implementan esta API.</mark>

| Anotación | Función |
| --- | --- |
| <mark>`@ApplicationPath` / `@Path`</mark> | <mark>Ruta base / ruta del recurso.</mark> |
| <mark>`@GET`, `@POST`, `@PUT`, `@DELETE`</mark> | <mark>Método HTTP atendido.</mark> |
| <mark>`@PathParam`</mark> | <mark>Variable de la ruta.</mark> |
| <mark>`@QueryParam`</mark> | <mark>Parámetro de consulta.</mark> |
| <mark>`@Consumes` / `@Produces`</mark> | <mark>Tipos de medio recibidos / generados.</mark> |

Ejemplo de fragmento de recurso Jakarta REST, con importaciones de `jakarta.ws.rs`:

```java
@Path("/saludos")
public class SaludoResource {
    @GET
    @Path("/{nombre}")
    @Produces("text/plain")
    public String saludar(@PathParam("nombre") String nombre) {
        return "Hola, " + nombre;
    }
}
```

JSON-P permite construir y procesar JSON; JSON-B convierte objetos y JSON. Jakarta WebSocket permite comunicación bidireccional mediante una conexión persistente. RMI (Remote Method Invocation) invoca métodos de objetos remotos Java; IIOP se asocia históricamente a CORBA y RMI-IIOP.

### 4.5. Desarrollo de interfaces de escritorio

| Tecnología | Características |
| --- | --- |
| <mark>AWT (Abstract Window Toolkit)</mark> | <mark>Controles, dibujo y eventos; utiliza recursos nativos.</mark> |
| <mark>Swing</mark> | <mark>Componentes sobre AWT: `JFrame`, `JPanel`, `JButton`, `JTable`.</mark> |
| <mark>JavaFX</mark> | <mark>Grafo de escena, `Stage`, `Scene`, nodos, CSS, FXML y propiedades observables.</mark> |
| <mark>SWT (Standard Widget Toolkit)</mark> | <mark>Toolkit externo asociado a Eclipse, con controles nativos.</mark> |

<mark>Swing procesa eventos en el Event Dispatch Thread (EDT); JavaFX usa el JavaFX Application Thread. Los trabajos largos no deben bloquear el hilo de interfaz. FXML permite declarar la interfaz JavaFX y asociarla con un controlador; no es JSP ni XAML.</mark>

## 5. Seguridad, validación y mensajería en Jakarta EE

### 5.1. Autenticación y autorización

<mark>La autenticación comprueba la identidad; la autorización determina las acciones permitidas. Un principal representa una identidad y un rol agrupa permisos. Jakarta Security y las especificaciones de cada contenedor permiten configurar estos mecanismos.</mark>

| Elemento | Función |
| --- | --- |
| <mark>`@RolesAllowed`</mark> | <mark>Autoriza a roles determinados.</mark> |
| <mark>`@PermitAll` / `@DenyAll`</mark> | <mark>Permite / deniega acceso según el componente.</mark> |
| <mark>`@DeclareRoles`</mark> | <mark>Declara roles de aplicación.</mark> |
| <mark>`@RunAs`</mark> | <mark>Establece identidad de rol para invocaciones salientes compatibles.</mark> |
| <mark>`@ServletSecurity`</mark> | <mark>Restricciones declarativas de Servlet.</mark> |
| <mark>`SecurityContext`</mark> | <mark>Consulta identidad y roles según la API utilizada.</mark> |

Las restricciones pueden establecerse mediante anotaciones o descriptores. Los mecanismos HTTP clásicos incluyen BASIC, DIGEST, FORM y CLIENT-CERT; BASIC requiere transporte seguro para proteger las credenciales. Jakarta Authentication (JASPIC) integra mecanismos de autenticación con contenedores; JAAS pertenece al ecosistema de seguridad Java SE.

### 5.2. Validación y protección de datos

<mark>Jakarta Validation (Bean Validation) declara restricciones mediante anotaciones. `@NotNull` exige un valor distinto de `null`. `@NotBlank` exige texto con al menos un carácter que no sea de espacio en blanco y también rechaza `null`. `@Size` controla la longitud o el tamaño, `@Min` y `@Max` fijan límites, `@Pattern` comprueba una expresión regular y `@Email` comprueba el formato de correo. Estas cinco restricciones admiten `null`.</mark> Por ejemplo, un correo obligatorio puede validarse con `@NotBlank @Email`. `@Valid` activa la validación en cascada.

| Riesgo | Control |
| --- | --- |
| Inyección SQL | Consultas parametrizadas JDBC/JPA. |
| XSS | Codificación de salida según contexto. |
| CSRF | Tokens y medidas adecuadas para credenciales enviadas automáticamente. |
| Robo de sesión | TLS, renovación del identificador, expiración e invalidación. |
| Acceso indebido | Roles y comprobación de permisos sobre cada recurso. |
| Secretos expuestos | Configuración protegida, no credenciales en el código. |

Los atributos de cookies `Secure`, `HttpOnly` y `SameSite` protegen frente a riesgos distintos. La validación en cliente no sustituye la validación en servidor.

### 5.3. Jakarta Messaging (JMS)

<mark>JMS (históricamente Java Message Service) define una API de mensajería mediante proveedores. Un productor envía mensajes y uno o varios consumidores los reciben según el destino.</mark>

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
    A["Productor"] --> B["Proveedor de mensajería"]
    B --> C["Queue"]
    B --> D["Topic"]
    C --> E["Consumidor"]
    D --> F["Suscriptor A"]
    D --> G["Suscriptor B"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class B principal;
    class A,C,D categoria;
    class E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Una Queue entrega cada mensaje a un consumidor en una entrega determinada, con posibilidad de reentrega; un Topic distribuye publicaciones a suscripciones según sus condiciones. `JMSContext` simplifica el manejo de conexiones y sesiones. `MessageListener.onMessage()` recibe mensajes de forma asíncrona y un MDB puede procesarlos con servicios del contenedor.

## 6. Plataforma .NET y lenguajes

### 6.1. Evolución y familias

<mark>.NET es una plataforma de desarrollo de Microsoft que comprende entorno de ejecución, bibliotecas, herramientas y modelos de aplicación. C#, Visual Basic .NET y F# son lenguajes que utilizan su infraestructura común.</mark>

| Plataforma | Característica |
| --- | --- |
| <mark>.NET Framework (2002)</mark> | <mark>Plataforma histórica Windows: CLR, ASP.NET clásico, WCF, Windows Forms y WPF.</mark> |
| <mark>.NET Core (2016)</mark> | <mark>Rama moderna, abierta y multiplataforma.</mark> |
| <mark>.NET 5 (2020) y posteriores</mark> | <mark>Continuación de .NET Core bajo la denominación .NET.</mark> |
| <mark>Mono</mark> | <mark>Implementación de ejecución .NET, empleada históricamente por Xamarin.</mark> |
| <mark>.NET Standard</mark> | <mark>Especificación de superficie de APIs compartidas, no un entorno de ejecución.</mark> |

| Versión | Lenguaje C# predeterminado |
| --- | --- |
| .NET 6 | C# 10 |
| .NET 8 | C# 12 |
| .NET 9 | C# 13 |
| .NET 10 | C# 14; versión LTS publicada en 2025. |
| .NET 11 | C# 15; versión STS publicada en 2026. |

LTS (Long-Term Support) y STS (Standard Term Support) identifican ramas de soporte prolongado y estándar. La versión del lenguaje depende del framework objetivo y la configuración del proyecto.

### 6.2. CLI, CLR y ensamblados

<mark>La <u>CLI</u> (Common Language Infrastructure), normalizada en ECMA-335, especifica una infraestructura común de ejecución e interoperabilidad. C# se normaliza en ECMA-334.</mark>

| Sigla | Función |
| --- | --- |
| <mark>CLR (Common Language Runtime)</mark> | <mark>Entorno de ejecución administrado: memoria, excepciones, tipos y ejecución.</mark> |
| <mark>CIL (Common Intermediate Language)</mark> | <mark>Lenguaje intermedio; IL o MSIL en terminología histórica.</mark> |
| <mark>CTS (Common Type System)</mark> | <mark>Sistema común de tipos y reglas de uso.</mark> |
| <mark>CLS (Common Language Specification)</mark> | <mark>Subconjunto de reglas que favorece interoperabilidad entre lenguajes.</mark> |
| <mark>BCL (Base Class Library)</mark> | <mark>Tipos y servicios de las bibliotecas base.</mark> |
| <mark>JIT / AOT</mark> | <mark>Compilación durante la ejecución / anticipada.</mark> |
| <mark>GC</mark> | <mark>Recolección automática de memoria administrada.</mark> |

![Compilación de lenguajes a CIL y metadatos y ejecución mediante el CLR.](../../recursos/imagenes/dotnet-cil-clr-jit.svg)

Un ensamblado (assembly) constituye una unidad de código, metadatos y versión, normalmente `.dll` o `.exe`. El manifiesto identifica el ensamblado y sus dependencias. El código administrado se ejecuta bajo el runtime; P/Invoke permite invocar código nativo. `ildasm` muestra instrucciones CIL y metadatos.

<mark>En .NET Framework, GAC (Global Assembly Cache) almacena determinados ensamblados compartidos con nombre seguro y `AppDomain` proporciona ámbitos de aplicación. En .NET moderno, `AssemblyLoadContext` gestiona contextos de carga y permite aislamiento de dependencias; no es una frontera de seguridad.</mark>

### 6.3. SDK y herramientas

<mark>El SDK (Software Development Kit) incluye herramientas de compilación y el entorno de ejecución. El runtime permite ejecutar aplicaciones compatibles, pero no sustituye al SDK para construirlas.</mark>

| Archivo o elemento | Función |
| --- | --- |
| `.cs` / `.vb` / `.fs` | Código C#, Visual Basic y F#. |
| `.csproj` | Proyecto MSBuild, framework objetivo y paquetes. |
| `.sln` / `.slnx` | Agrupación de proyectos. |
| `bin` / `obj` | Resultados / archivos intermedios. |
| NuGet | Gestión y distribución de paquetes. |
| MSBuild | Sistema de construcción de proyectos. |
| Visual Studio | Entorno integrado de desarrollo. |

| Comando | Función |
| --- | --- |
| <mark>`dotnet new`</mark> | <mark>Crea un proyecto.</mark> |
| <mark>`dotnet restore`</mark> | <mark>Restaura dependencias.</mark> |
| <mark>`dotnet build` / `dotnet run`</mark> | <mark>Compila / ejecuta, compilando cuando procede.</mark> |
| <mark>`dotnet test`</mark> | <mark>Ejecuta pruebas.</mark> |
| <mark>`dotnet publish`</mark> | <mark>Prepara el despliegue.</mark> |
| <mark>`dotnet add package`</mark> | <mark>Agrega un paquete; en .NET 10 también `dotnet package add`.</mark> |

La publicación dependiente del framework requiere un runtime compatible; la autocontenida incorpora el entorno de ejecución. Native AOT genera código nativo anticipadamente con limitaciones en funcionalidades dinámicas.

### 6.4. Características de C#

| Concepto | C# |
| --- | --- |
| <mark>Tipos por valor</mark> | <mark>`struct`, `enum` y tipos numéricos.</mark> |
| <mark>Tipos por referencia</mark> | <mark>Clases, interfaces, arrays, cadenas y delegados.</mark> |
| <mark>Enteros</mark> | <mark>`sbyte`/`byte` (8 bits), `short`/`ushort` (16), `int`/`uint` (32), `long`/`ulong` (64).</mark> |
| <mark>Reales</mark> | <mark>`float` (32 bits), `double` (64), `decimal` (decimal de 128 bits).</mark> |
| <mark>Otros tipos</mark> | <mark>`char` (unidad UTF-16), `bool`, `string` (inmutable), `object`.</mark> |
| <mark>Tipos anulables</mark> | <mark>`int?` equivale a `Nullable<int>`; las referencias anulables son anotaciones analizadas por el compilador.</mark> |
| <mark>Parámetros</mark> | <mark>Por valor por defecto; `ref`, `out` e `in` permiten distintas formas de paso por referencia.</mark> |
| <mark>Herencia</mark> | <mark>Una clase base directa y varias interfaces; `virtual` y `override`.</mark> |
| <mark>Modificadores</mark> | <mark>`internal` (ensamblado), `protected internal` (unión), `private protected` (intersección), `sealed` (restricción de herencia o sobrescritura).</mark> |
| <mark>Propiedades</mark> | <mark>Accesores `get`, `set` e `init`.</mark> |
| <mark>Excepciones</mark> | <mark>`try`, `catch`, `finally` y `throw`; sin obligación general de declarar excepciones comprobadas.</mark> |

<mark>El punto de entrada explícito es `Main`, habitualmente estático; las instrucciones de nivel superior son posibles desde C# 9. `Console.WriteLine()` escribe una línea y `Console.ReadLine()` lee una línea o devuelve `null` al finalizar la entrada.</mark>

<mark>`namespace` agrupa tipos y `using` permite utilizar nombres sin calificarlos. La sentencia `using` aplicada a recursos garantiza la llamada a `Dispose()` de `IDisposable`; `await using` admite `IAsyncDisposable`. La palabra reservada `var` infiere el tipo estático y no equivale a `dynamic`.</mark>

### 6.5. Otros lenguajes y comparación de sintaxis

<mark>Visual Basic .NET utiliza `Dim`, `Sub`, `Function`, `Imports`, `ByVal` y `ByRef`. F# favorece la programación funcional, con inferencia de tipos, inmutabilidad por defecto y vinculaciones `let`. Ambos compilan para la infraestructura .NET.</mark>

| Java | C# |
| --- | --- |
| <mark>`package` / `import`</mark> | <mark>`namespace` / `using`</mark> |
| <mark>`extends` / `implements`</mark> | <mark>`:`</mark> |
| <mark>`final` en clase</mark> | <mark>`sealed`</mark> |
| <mark>`final` en campo</mark> | <mark>`readonly` o `const` según finalidad, sin equivalencia exacta.</mark> |
| <mark>`@Override`</mark> | <mark>`override`</mark> |
| <mark>`String` / `boolean`</mark> | <mark>`string` / `bool`</mark> |
| <mark>`System.out.println()`</mark> | <mark>`Console.WriteLine()`</mark> |
| <mark>`try-with-resources`</mark> | <mark>Sentencia `using`</mark> |

El mismo contrato de notificación del [tema 4](tema-04.md#33-realización-de-interfaces) se expresa en C# con `:` en lugar de `implements`:

```csharp
interface INotificador
{
    void Enviar(string mensaje);
}

class NotificadorConsola : INotificador
{
    public void Enviar(string mensaje) => System.Console.WriteLine(mensaje);
}
```

Dentro de `Main`, `INotificador canal = new NotificadorConsola();` crea el objeto y guarda su referencia. `canal.Enviar("Matrícula registrada");` está permitido por la interfaz, pero se ejecuta el método de la clase concreta y se imprime el mensaje. Implementar una interfaz no exige usar `override`.

### 6.6. Colecciones, LINQ y bibliotecas

| Tipo | Función |
| --- | --- |
| <mark>`T[]`</mark> | <mark>Array de longitud fija.</mark> |
| <mark>`List<T>` / `HashSet<T>`</mark> | <mark>Lista redimensionable / conjunto.</mark> |
| <mark>`Dictionary<TKey,TValue>`</mark> | <mark>Mapa clave-valor.</mark> |
| <mark>`Queue<T>` / `Stack<T>`</mark> | <mark>FIFO / LIFO.</mark> |
| <mark>`IEnumerable<T>`</mark> | <mark>Contrato de enumeración.</mark> |
| <mark>`IQueryable<T>`</mark> | <mark>Consulta representable mediante expresiones interpretadas por un proveedor.</mark> |

<mark>LINQ (Language Integrated Query) permite expresar consultas sobre secuencias y fuentes de datos.</mark> En EF Core, el proveedor intenta traducir las expresiones compatibles a SQL. <mark>La ejecución suele diferirse hasta enumerar o materializar los resultados.</mark>

| Método LINQ | Función |
| --- | --- |
| <mark>`Where()`</mark> | <mark>Filtra según predicado.</mark> |
| <mark>`Select()`</mark> | <mark>Proyecta o transforma.</mark> |
| <mark>`OrderBy()` / `ThenBy()`</mark> | <mark>Ordena por criterios.</mark> |
| <mark>`GroupBy()` / `Join()`</mark> | <mark>Agrupa / combina secuencias por clave.</mark> |
| <mark>`Distinct()`</mark> | <mark>Elimina duplicados.</mark> |
| <mark>`Any()` / `All()`</mark> | <mark>Comprueba existencia / cumplimiento universal.</mark> |
| <mark>`FirstOrDefault()`</mark> | <mark>Primer elemento o valor por defecto.</mark> |
| <mark>`ToList()` / `ToArray()`</mark> | <mark>Materializa resultados.</mark> |

Ejemplo de fragmento C# con `System.Linq` disponible:

```csharp
int[] numeros = { 1, 2, 3, 4 };
var resultado = numeros.Where(n => n % 2 == 0)
                       .Select(n => n * n);
```

Al enumerar `resultado` se obtienen 4 y 16.

| Namespace | Función |
| --- | --- |
| <mark>`System`</mark> | <mark>Tipos fundamentales, `Console`, `Math`.</mark> |
| <mark>`System.Collections.Generic`</mark> | <mark>Colecciones genéricas.</mark> |
| <mark>`System.Collections`</mark> | <mark>Colecciones no genéricas, `ArrayList` y `Hashtable`.</mark> |
| <mark>`System.Linq`</mark> | <mark>Consultas LINQ.</mark> |
| <mark>`System.IO`</mark> | <mark>Archivos y flujos.</mark> |
| <mark>`System.Net.Http`</mark> | <mark>`HttpClient`.</mark> |
| <mark>`System.Threading` / `System.Threading.Tasks`</mark> | <mark>Hilos, sincronización y tareas.</mark> |
| <mark>`System.Data` / `System.Data.Common`</mark> | <mark>ADO.NET.</mark> |
| `System.Text.Json` | Serialización JSON. |
| `System.Xml` / `System.Xml.Linq` | XML, `XmlReader` y `XDocument`. |
| `System.Security.Cryptography` | Criptografía. |
| `System.Reflection` | Reflexión. |
| `System.Text.RegularExpressions` | Expresiones regulares. |
| `System.Diagnostics` | Procesos y diagnóstico. |

### 6.7. Delegados, eventos y concurrencia

Un <u>delegado</u> es un tipo seguro que representa referencias a métodos compatibles con una firma. Puede encadenar varios métodos. `Action` no devuelve resultado, `Func` devuelve un valor y `Predicate<T>` devuelve un booleano. Un `event` restringe la invocación externa del delegado y permite suscribirse con `+=` y cancelar con `-=`.

| Elemento | Función |
| --- | --- |
| <mark>`Thread` / `ThreadStart`</mark> | <mark>Hilo y delegado de entrada; `Start()` y `Join()`.</mark> |
| <mark>`Task` / `Task<T>`</mark> | <mark>Operación asíncrona sin resultado tipado / con resultado.</mark> |
| <mark>`async` / `await`</mark> | <mark>Composición asíncrona sin exigir un nuevo hilo por operación.</mark> |
| <mark>`Task.WhenAll()` / `Task.WhenAny()`</mark> | <mark>Espera de todas / primera tarea completada.</mark> |
| <mark>`CancellationToken`</mark> | <mark>Cancelación cooperativa.</mark> |
| <mark>`lock` / `Monitor`</mark> | <mark>Exclusión mutua en el proceso.</mark> |
| <mark>`Monitor.Wait()` / `PulseAll()`</mark> | <mark>Esperar liberando el monitor / señalizar a los hilos en espera.</mark> |
| <mark>`Interlocked.Increment()`</mark> | <mark>Incremento atómico.</mark> |
| `Mutex` | Exclusión mutua; puede coordinar procesos mediante nombres. |
| `Semaphore` / `SemaphoreSlim` | Permisos concurrentes; SemaphoreSlim es local al proceso. |
| `ReaderWriterLockSlim` | Lectores concurrentes o escritor exclusivo. |
| `BlockingCollection<T>` / `Channel<T>` | Productor-consumidor. |
| `Parallel` / `ThreadPool` | Paralelismo y reutilización de hilos. |
| `Process` / `ProcessStartInfo` | Procesos externos. |

Con `Channel.CreateBounded<T>(capacidad)`, el productor y el consumidor pueden intercambiar datos mediante un canal de capacidad limitada. Con el modo `BoundedChannelFullMode.Wait`, `WriteAsync()` espera de forma asíncrona a que haya espacio cuando el canal está lleno.

## 7. Arquitectura de aplicaciones .NET

### 7.1. Modelos de aplicación

| Tecnología | Función |
| --- | --- |
| <mark>ASP.NET Core</mark> | <mark>Aplicaciones web, APIs y servicios modernos.</mark> |
| <mark>ASP.NET Web Forms</mark> | <mark>Web histórico de .NET Framework con controles servidor.</mark> |
| <mark>ASP.NET MVC / Web API clásicos</mark> | <mark>MVC y APIs HTTP de .NET Framework.</mark> |
| <mark>Windows Forms / WPF</mark> | <mark>Interfaces de escritorio Windows.</mark> |
| <mark>.NET MAUI</mark> | <mark>Interfaces nativas multiplataforma.</mark> |
| <mark>ADO.NET / Entity Framework Core</mark> | <mark>Acceso directo a datos / ORM.</mark> |
| <mark>WCF (Windows Communication Foundation)</mark> | <mark>Modelo de comunicación orientado a servicios, histórico en .NET Framework.</mark> |

<mark>ASP.NET Core no depende de `System.Web`. Las bibliotecas cliente WCF y CoreWCF cubren determinados escenarios en .NET moderno; no equivalen a toda la plataforma WCF clásica.</mark>

### 7.2. Host, capas e inyección de dependencias

<mark>El host coordina el arranque, la configuración, el registro de servicios, el logging y la vida de la aplicación. La arquitectura separa presentación, reglas de negocio y acceso a datos.</mark>

**Arquitectura lógica de ASP.NET Core**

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
    A["Cliente HTTP"] --> B["Host y servidor web"]
    B --> C["Middleware"]
    C --> D["Endpoint<br/>Controlador, página o API"]
    D --> E["Servicio de negocio"]
    E --> F["Repositorio o DbContext"]
    F --> G["SGBD"]
    H["DI, configuración<br/>y logging"] --> D
    H --> E
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,H principal;
    class B,C,D,E categoria;
    class F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El contenedor DI (Dependency Injection) de .NET resuelve servicios a partir de sus registros, normalmente mediante inyección por constructor.

| Método | Ciclo de vida |
| --- | --- |
| <mark>`AddTransient()`</mark> | <mark>Nueva instancia en cada resolución.</mark> |
| <mark>`AddScoped()`</mark> | <mark>Una instancia por ámbito; habitualmente una petición HTTP.</mark> |
| <mark>`AddSingleton()`</mark> | <mark>Una instancia durante la vida del contenedor raíz.</mark> |

<mark>Un singleton no debe capturar directamente un servicio scoped. `DbContext` se registra normalmente con ámbito de petición mediante `AddDbContext()`. No admite operaciones en paralelo sobre una misma instancia.</mark>

### 7.3. Middleware, alojamiento y configuración

Un middleware recibe <mark>`HttpContext`, que encapsula petición, respuesta y contexto asociado.</mark> Puede ejecutar acciones antes y después del componente siguiente o terminar el procesamiento. <mark>El orden de registro determina el comportamiento.</mark>

**Pipeline HTTP simplificado**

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
    A["Petición"] --> B["Tratamiento de errores<br/>y HTTPS"]
    B --> C["Enrutamiento"]
    C --> D["Autenticación"]
    D --> E["Autorización"]
    E --> F["Endpoint"]
    F --> G["Respuesta"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,G principal;
    class B,C,D,E categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

`Use()` incorpora middleware al procesamiento de solicitudes y puede delegar el trabajo al siguiente componente. `Run()` permite registrar un componente terminal que no continúa la cadena. El enrutamiento selecciona el endpoint que corresponde a la solicitud. Cuando se aplican ambas operaciones, primero se autentica al usuario y después se comprueban sus permisos.

`ILogger<T>` permite registrar eventos con una categoría asociada al tipo `T`. `LogInformation("Solicitud {SolicitudId} autorizada", id)` registra un evento informativo y entrega al proveedor el argumento asociado al marcador `SolicitudId` para su tratamiento como dato estructurado.

| Elemento | Función |
| --- | --- |
| <mark>Kestrel</mark> | <mark>Servidor HTTP multiplataforma de ASP.NET Core.</mark> |
| <mark>IIS (Internet Information Services)</mark> | <mark>Servidor web de Windows.</mark> |
| <mark>ANCM (ASP.NET Core Module)</mark> | <mark>Integra el alojamiento de ASP.NET Core con IIS.</mark> |
| `System.Web` | Infraestructura ASP.NET clásica. |
| <mark>`web.config`</mark> | <mark>Configuración IIS y del módulo; también configuración ASP.NET clásica.</mark> |
| <mark>`appsettings.json`</mark> | <mark>Configuración habitual ASP.NET Core.</mark> |
| <mark>`Program.cs`</mark> | <mark>Arranque, servicios y pipeline en plantillas modernas.</mark> |
| <mark>`Startup.cs`</mark> | <mark>Clase de configuración habitual en plantillas anteriores.</mark> |

La configuración puede combinar archivos JSON, variables de entorno y argumentos. `IConfiguration` permite acceder a valores; `ILogger<T>` proporciona registro por categorías y niveles. `IHostedService` define `StartAsync()` y `StopAsync()` para servicios de fondo; `BackgroundService` facilita tareas de ejecución prolongada.

## 8. Persistencia y transacciones en .NET

### 8.1. ADO.NET

<mark>ADO.NET facilita el acceso a datos mediante proveedores específicos.</mark> Las clases de `System.Data.Common` definen contratos comunes; <mark>Microsoft.Data.SqlClient aporta el proveedor moderno para SQL Server</mark>, con clases `SqlConnection`, `SqlCommand`, `SqlParameter`, `SqlDataReader`, `SqlDataAdapter` y `SqlTransaction`. <mark>`SqlDataReader` permite recorrer las filas de un resultado hacia delante.</mark>

| Tipo | Función |
| --- | --- |
| <mark>`DbConnection`</mark> | <mark>Conexión a datos.</mark> |
| <mark>`DbCommand`</mark> | <mark>Ejecuta SQL o procedimientos.</mark> |
| <mark>`DbParameter`</mark> | <mark>Parámetros de la sentencia.</mark> |
| <mark>`DbDataReader`</mark> | <mark>Lectura hacia delante de filas.</mark> |
| <mark>`DbDataAdapter`</mark> | <mark>Intercambio entre base de datos y estructuras desconectadas.</mark> |
| <mark>`DataSet` / `DataTable`</mark> | <mark>Datos en memoria; DataSet agrupa tablas y relaciones.</mark> |
| <mark>`DbTransaction`</mark> | <mark>Transacción local.</mark> |

| Método | Resultado |
| --- | --- |
| <mark>`ExecuteReader()`</mark> | <mark>Devuelve lector de filas.</mark> |
| <mark>`ExecuteScalar()`</mark> | <mark>Primera columna de la primera fila.</mark> |
| <mark>`ExecuteNonQuery()`</mark> | <mark>Ejecuta sin devolver un conjunto de filas; recuento según sentencia y proveedor.</mark> |
| <mark>`Read()`</mark> | <mark>Avanza el lector a la siguiente fila.</mark> |
| <mark>`Fill()` / `Update()`</mark> | <mark>DataAdapter rellena estructuras desconectadas / propaga modificaciones configuradas.</mark> |
| <mark>`BeginTransaction()`</mark> | <mark>Inicia transacción local.</mark> |
| <mark>`Commit()` / `Rollback()`</mark> | <mark>Confirma / revierte.</mark> |

El modelo conectado utiliza una conexión abierta durante la lectura; el desconectado permite trabajar sobre un DataSet o DataTable sin mantenerla abierta permanentemente.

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
    A["Aplicación ADO.NET"] --> B["Modelo conectado"]
    A --> C["Modelo desconectado"]
    B --> D["DbCommand y DataReader"]
    C --> E["DataAdapter y DataSet"]
    D --> F["Proveedor y SGBD"]
    E --> F
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Fragmento C# para SQL Server, con `Microsoft.Data.SqlClient` y una conexión abierta `con` disponibles:

```csharp
using var cmd = new SqlCommand(
    "SELECT nombre FROM alumno WHERE id = @id", con);
cmd.Parameters.Add("@id", System.Data.SqlDbType.Int).Value = 10;
using var lector = cmd.ExecuteReader();
while (lector.Read())
{
    Console.WriteLine(lector.GetString(0));
}
```

Los índices de columnas del lector empiezan en **0**. El pool de conexiones del proveedor reutiliza conexiones físicas; liberar la conexión lógica permite su reutilización.

Dapper añade métodos de extensión a la conexión de ADO.NET. `Query<T>()` ejecuta la consulta SQL indicada por la aplicación y mapea sus filas a objetos de tipo `T`.

### 8.2. Entity Framework y EF Core

<mark>Entity Framework (EF) y Entity Framework Core son ORM de .NET.</mark> EF 6 corresponde a la rama anterior; <mark>EF Core constituye la evolución moderna</mark> con arquitectura y APIs propias. El ORM no sustituye al motor de datos.

Un <mark>POCO (Plain Old CLR Object)</mark> es una clase ordinaria de .NET; en persistencia, una entidad POCO no necesita heredar de clases de Entity Framework ni implementar sus interfaces. El glosario de .NET distingue el <mark>POCO puro</mark>, estructura con <mark>campos o propiedades públicos</mark>, sin métodos, eventos, delegados, clases base propias ni interfaces. Este concepto permite representar datos sin acoplar la clase al ORM.

| Elemento | Función |
| --- | --- |
| <mark>`DbContext`</mark> | <mark>Sesión de trabajo, seguimiento y persistencia de cambios.</mark> |
| <mark>`DbSet<T>`</mark> | <mark>Conjunto consultable de entidades de un tipo.</mark> |
| <mark>`SaveChanges()` / `SaveChangesAsync()`</mark> | <mark>Persiste modificaciones detectadas.</mark> |
| <mark>`Find()`</mark> | <mark>Busca por clave, consultando primero entidades ya seguidas.</mark> |
| <mark>`Add()` / `Update()` / `Remove()`</mark> | <mark>Registra operaciones sobre entidades.</mark> |
| <mark>`Attach()`</mark> | <mark>Adjunta entidades al contexto.</mark> |
| <mark>`AsNoTracking()`</mark> | <mark>Consulta sin seguimiento ordinario de las entidades devueltas.</mark> |
| <mark>`Include()` / `ThenInclude()`</mark> | <mark>Carga anticipada de navegaciones.</mark> |

Los estados de seguimiento son `Detached`, `Unchanged`, `Added`, `Modified` y `Deleted`. El contexto no es seguro para uso simultáneo desde varios hilos. La carga puede ser anticipada, explícita o diferida; la carga diferida necesita configuración compatible y no es una regla automática general de EF Core.

| Enfoque | Punto de partida |
| --- | --- |
| <mark>Code First</mark> | <mark>Clases y configuración; migraciones para evolucionar el esquema.</mark> |
| <mark>Database First</mark> | <mark>Base existente; scaffolding de clases y contexto.</mark> |
| <mark>Model First</mark> | <mark>Modelo conceptual visual que genera esquema, propio de EF clásico.</mark> |

En EF clásico, <mark>EDM (Entity Data Model) representa modelos conceptual, de almacenamiento y correspondencias</mark>; el diseñador puede utilizar archivos <mark>`.edmx`</mark>. <mark>EF Core no utiliza ese diseñador Model First</mark> como mecanismo ordinario.

### 8.3. Entidades, configuración y relaciones

<mark>EF Core configura el mapeo por convenciones, anotaciones de datos y Fluent API. La configuración explícita mediante Fluent API prevalece normalmente sobre convenciones y anotaciones.</mark>

| Anotación o método | Función |
| --- | --- |
| <mark>`[Key]` / `HasKey()`</mark> | <mark>Clave primaria.</mark> |
| <mark>`[Table]` / `ToTable()`</mark> | <mark>Tabla asociada.</mark> |
| <mark>`[Required]` / `IsRequired()`</mark> | <mark>Obligatoriedad.</mark> |
| <mark>`[MaxLength]` / `HasMaxLength()`</mark> | <mark>Tamaño máximo.</mark> |
| <mark>`[NotMapped]` / `Ignore()`</mark> | <mark>Exclusión del modelo.</mark> |
| <mark>`HasOne()` / `WithMany()`</mark> | <mark>Asociación muchos a uno desde la entidad dependiente.</mark> |
| <mark>`HasMany()` / `WithMany()`</mark> | <mark>Asociación muchos a muchos.</mark> |
| <mark>`HasForeignKey()`</mark> | <mark>Clave externa.</mark> |
| <mark>`HasIndex()`</mark> | <mark>Índice.</mark> |
| <mark>`OnDelete()`</mark> | <mark>Comportamiento ante eliminación.</mark> |
| <mark>`IsConcurrencyToken()` / `[Timestamp]`</mark> | <mark>Control de concurrencia optimista.</mark> |

En SQL Server, `rowversion` es un valor binario de 8 octetos generado a partir de un contador de la base de datos. Se renueva con cada actualización de la fila, incluso si se asignan los valores que ya tenía. Al guardar cambios, EF Core incluye el token original en la condición de actualización o borrado. Si la operación esperaba afectar a una fila y el predicado no encuentra ninguna, lanza `DbUpdateConcurrencyException`.

Ejemplo de fragmento Fluent API dentro de `OnModelCreating()`, con `modelBuilder` y la clase `Alumno` disponibles:

```csharp
modelBuilder.Entity<Alumno>().HasKey(a => a.Id);
modelBuilder.Entity<Alumno>()
    .Property(a => a.Nombre)
    .IsRequired()
    .HasMaxLength(100);
```

### 8.4. Consultas, transacciones y migraciones

<mark>EF Core integra LINQ para consultar entidades. En una consulta SQL mediante `FromSqlInterpolated`, los valores interpolados se envían como parámetros. La aplicación puede mantener fijos el texto y los identificadores de la consulta y pasar los datos externos como valores.</mark>

`SaveChanges()` agrupa las modificaciones de una llamada en una transacción cuando el proveedor la admite. `Database.BeginTransaction()` permite delimitar varias operaciones explícitamente; `TransactionScope` coordina transacciones según los recursos y plataformas compatibles.

Las migraciones registran y aplican cambios del esquema; `dotnet ef migrations add Nombre` crea una migración y `dotnet ef database update` la aplica con las herramientas EF instaladas. `EnsureCreated()` crea el esquema sin utilizar el historial ordinario de migraciones.

## 9. Interfaces y servicios .NET

### 9.1. ASP.NET MVC, Razor Pages y Blazor

<mark>MVC (Model-View-Controller) separa datos y reglas, presentación y coordinación de solicitudes. En ASP.NET Core MVC, los controladores ofrecen acciones; las vistas Razor utilizan archivos `.cshtml`.</mark> El model binding transforma los datos de petición en parámetros y modelos; `ModelState.IsValid` permite consultar el resultado de validación.

| Tecnología | Modelo |
| --- | --- |
| <mark>MVC</mark> | <mark>Controladores, acciones y vistas.</mark> |
| <mark>Razor Pages</mark> | <mark>Página `.cshtml` y `PageModel`; manejadores `OnGet()` y `OnPost()`.</mark> |
| <mark>Blazor</mark> | <mark>Componentes Razor `.razor` escritos con C#; modos servidor, WebAssembly y combinados según versión y configuración.</mark> |
| <mark>ASP.NET Web Forms</mark> | <mark>Páginas `.aspx`, controles de servidor, postback y ViewState; .NET Framework.</mark> |

Razor es una sintaxis de plantillas que combina marcado y C# mediante `@`. Blazor WebAssembly ejecuta código .NET en el navegador; el modo interactivo de servidor procesa eventos en el servidor y utiliza SignalR para la comunicación.

### 9.2. ASP.NET Web Forms

<mark>Una página Web Forms deriva de `System.Web.UI.Page`. El code-behind (`.aspx.cs` o `.aspx.vb`) responde a eventos.</mark> ViewState conserva determinado estado de controles entre peticiones, normalmente mediante un campo oculto; no sustituye a la sesión. `IsPostBack` distingue la primera petición de las siguientes.

El ciclo de vida incluye inicialización, restauración de estado y datos enviados, carga, eventos, prerenderizado, guardado de estado, renderizado y descarga. Master Pages (`.master`) proporcionan una plantilla de páginas y los User Controls (`.ascx`) encapsulan componentes reutilizables.

ASP.NET clásico dispone de estado de aplicación, estado de sesión, caché y cookies con finalidades distintas. ASP.NET Core no reproduce el modelo Web Forms.

### 9.3. APIs HTTP y comunicación

<mark>ASP.NET Core Web API utiliza controladores y acciones; `[ApiController]` habilita comportamientos específicos de API. `[Route]`, `[HttpGet]`, `[HttpPost]` y otros atributos declaran rutas y métodos. `[FromRoute]`, `[FromQuery]` y `[FromBody]` indican orígenes de parámetros.</mark>

La restricción de ruta `{id:int}` solo admite un segmento convertible a entero. Si el segmento incumple la restricción y ninguna otra ruta coincide, se devuelve 404.

Minimal APIs permiten registrar endpoints directamente mediante `MapGet()`, `MapPost()` y métodos equivalentes. Ejemplo completo de `Program.cs` para un proyecto ASP.NET Core con SDK y referencias del framework web:

```csharp
var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
app.MapGet("/saludo", () => "Hola");
app.Run();
```

| Tecnología | Función |
| --- | --- |
| <mark>SignalR</mark> | <mark>Comunicación en tiempo real mediante hubs; puede usar WebSockets y transportes alternativos.</mark> |
| <mark>gRPC</mark> | <mark>RPC basado habitualmente en HTTP/2 y Protocol Buffers.</mark> |
| <mark>WCF</mark> | <mark>Servicios con endpoints, contratos y bindings.</mark> |
| <mark>ASMX</mark> | <mark>Servicios SOAP históricos de ASP.NET.</mark> |
| <mark>.NET Remoting</mark> | <mark>Comunicación remota histórica de .NET Framework.</mark> |

En WCF, el endpoint se caracteriza por ABC: Address (dirección), Binding (cómo se comunica) y Contract (operaciones disponibles). `[ServiceContract]` y `[OperationContract]` declaran contratos y operaciones. WCF admite diversos transportes y formatos según binding; no se limita a SOAP sobre HTTP.

### 9.4. Windows Forms, WPF y .NET MAUI

| Tecnología | Características |
| --- | --- |
| <mark>Windows Forms</mark> | <mark>Controles `Form`, `Button`, `TextBox` y eventos; escritorio Windows.</mark> |
| <mark>WPF (Windows Presentation Foundation)</mark> | <mark>XAML, gráficos vectoriales, estilos, plantillas, enlace de datos y comandos; Windows.</mark> |
| <mark>.NET MAUI (Multi-platform App UI)</mark> | <mark>Interfaces nativas compartidas para Android, iOS, macOS mediante Mac Catalyst y Windows.</mark> |
| <mark>Xamarin.Forms</mark> | <mark>Tecnología anterior continuada por .NET MAUI.</mark> |
| <mark>WinUI</mark> | <mark>Tecnología de interfaz moderna para Windows.</mark> |

<mark>WPF utiliza XAML (Extensible Application Markup Language) para declarar interfaces. El [patrón MVVM (Model-View-ViewModel)](tema-04.md#961-principales-patrones-arquitectónicos) separa la vista, el modelo de presentación y los datos o reglas.</mark>

**Patrón MVVM**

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
    A["View: controles y XAML"] -->|binding y comandos| B["ViewModel"]
    B -->|operaciones| C["Model"]
    C --> D["Datos y reglas"]
    B -->|notificación de cambios| A
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

`DataContext` proporciona el origen de enlace; `INotifyPropertyChanged` notifica cambios de propiedades y `ObservableCollection<T>` cambios en la composición de una colección. `ICommand` representa comandos de interfaz. Windows Forms utiliza principalmente un modelo clásico de eventos y controles. Ambos disponen de hilo de interfaz que no debe bloquearse con operaciones largas.

## 10. Seguridad en .NET

### 10.1. Identidad, autenticación y autorización

| Componente | Función |
| --- | --- |
| <mark>ASP.NET Core Identity</mark> | <mark>Gestión de usuarios, contraseñas, roles y mecanismos de identidad.</mark> |
| <mark>Authentication</mark> | <mark>Esquemas de autenticación, como cookies o JWT bearer.</mark> |
| <mark>Authorization</mark> | <mark>Políticas, roles, claims y comprobación de requisitos.</mark> |
| <mark>`[Authorize]`</mark> | <mark>Exige autorización sobre controlador, acción o endpoint compatible.</mark> |
| <mark>`[AllowAnonymous]`</mark> | <mark>Permite acceso anónimo según el endpoint.</mark> |
| <mark>Data Protection</mark> | <mark>Protege criptográficamente datos de aplicación, como cookies de autenticación.</mark> |

<mark>`ClaimsPrincipal` representa al usuario y puede agrupar varias instancias de `ClaimsIdentity`. Cada `ClaimsIdentity` reúne los claims (afirmaciones) de esa identidad.</mark> Los roles constituyen una forma de autorización; las políticas permiten combinar requisitos. HTTP 401 indica falta de credenciales de autenticación válidas; HTTP 403 indica que el servidor rechaza autorizar el acceso.

ASP.NET clásico utiliza mecanismos como Forms Authentication, Windows Authentication y Membership. La seguridad de acceso a código (CAS, Code Access Security) pertenece al .NET Framework histórico y no constituye el mecanismo de autorización de .NET moderno.

### 10.2. Validación y protección

<mark>Data Annotations permite validar modelos mediante atributos como `[Required]`, `[StringLength]`, `[Range]`, `[RegularExpression]` y `[EmailAddress]`. La validación del servidor sigue siendo necesaria aunque el navegador valide los datos.</mark>

| Riesgo | Control |
| --- | --- |
| Inyección SQL | Parámetros ADO.NET y consultas EF correctamente parametrizadas. |
| XSS | Codificación de Razor; evitar salida HTML sin escape de datos externos. |
| CSRF | Antiforgery cuando se utilizan credenciales enviadas automáticamente. |
| Robo de sesión | HTTPS, expiración y configuración apropiada de cookies. |
| Acceso no autorizado | Políticas y permisos sobre cada recurso. |
| Credenciales expuestas | User Secrets solo para desarrollo; almacén seguro en producción. |

OAuth 2.0 es un marco de autorización delegada; OpenID Connect añade una capa de identidad. JWT es un formato de token, no un protocolo de autenticación por sí solo. CORS controla el acceso desde orígenes web distintos y no sustituye a la autorización del servidor.

## 11. Correspondencias entre plataformas

| Java / Jakarta EE | C# / .NET |
| --- | --- |
| JDK | .NET SDK |
| JVM / bytecode | CLR / CIL |
| Maven, Gradle | MSBuild, NuGet y CLI dotnet |
| CDI, EJB | DI y servicios de aplicación |
| Servlet, Filter | Endpoints y middleware |
| JSP, Faces | Razor, Razor Pages, MVC o Blazor |
| Jakarta REST | ASP.NET Core Web API, Minimal APIs |
| JDBC | ADO.NET |
| Jakarta Persistence (JPA), Hibernate ORM | Entity Framework Core |
| EntityManager | DbContext |
| JPQL, Criteria | LINQ con proveedor |
| Jakarta Transactions | Transacciones .NET y proveedores |
| Jakarta Security | Authentication, Authorization e Identity |
| Swing, JavaFX | Windows Forms, WPF, .NET MAUI |

Las tecnologías ORM correspondientes son Jakarta Persistence y Entity Framework Core. Las correspondencias son funcionales, no equivalencias exactas de API: <mark>JPA es una especificación con varias implementaciones, mientras que EF Core es un ORM concreto;</mark> Jakarta EE define una plataforma empresarial de especificaciones, mientras que .NET integra un runtime, bibliotecas y frameworks de aplicación.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Oracle: Java SE 17, especificación del lenguaje](https://docs.oracle.com/javase/specs/jls/se17/html/index.html).
- [Oracle: Java SE 17, especificación de la máquina virtual](https://docs.oracle.com/javase/specs/jvms/se17/html/index.html).
- [Oracle: Java SE 17, documentación de APIs](https://docs.oracle.com/en/java/javase/17/docs/api/index.html).
- [Oracle: Java SE 17, interfaz List](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html).
- [Oracle: Java SE 17, clase Arrays](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Arrays.html).
- [Oracle: tutorial de JDBC](https://docs.oracle.com/javase/tutorial/jdbc/).
- [Oracle: herramientas JDK 17](https://docs.oracle.com/en/java/javase/17/docs/specs/man/index.html).
- [Oracle: herramientas y componentes retirados del JDK](https://docs.oracle.com/en/java/javase/17/migrate/removed-tools-and-components.html).
- [OpenJDK: JEP 444, Virtual Threads](https://openjdk.org/jeps/444).
- [Dev.java: aprendizaje del lenguaje Java](https://dev.java/learn/).
- [Apache Maven: documentación](https://maven.apache.org/guides/).
- [Gradle: documentación](https://docs.gradle.org/current/userguide/userguide.html).
- [OpenJFX: documentación de JavaFX](https://openjfx.io/).
- [Eclipse Foundation: especificaciones Jakarta EE](https://jakarta.ee/specifications/).
- [Eclipse Foundation: Jakarta EE Platform 10](https://jakarta.ee/specifications/platform/10/).
- [Eclipse Foundation: Jakarta EE Platform 11](https://jakarta.ee/specifications/platform/11/).
- [Eclipse Foundation: tutorial Jakarta EE](https://jakarta.ee/learn/docs/jakartaee-tutorial/current/index.html).
- [Eclipse Foundation — Jakarta Batch, API de procesamiento por bloques](https://jakarta.ee/specifications/platform/10/apidocs/jakarta/batch/api/chunk/package-summary).
- [GraalVM — Native Image](https://www.graalvm.org/jdk21/reference-manual/native-image/).
- [Eclipse Foundation: Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/).
- [Eclipse Foundation: Jakarta Servlet 6.0, parámetros de petición](https://jakarta.ee/specifications/servlet/6.0/jakarta-servlet-spec-6.0).
- [Eclipse Foundation: Jakarta Enterprise Beans 4.0](https://jakarta.ee/specifications/enterprise-beans/4.0/).
- [Eclipse Foundation: especificación Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1).
- [MicroProfile 7.1](https://microprofile.io/releases/7-1/).
- [ECMA-334: C#](https://ecma-international.org/publications-and-standards/standards/ecma-334/).
- [ECMA-335: CLI](https://ecma-international.org/publications-and-standards/standards/ecma-335/).
- [Microsoft Learn: introducción a .NET](https://learn.microsoft.com/en-us/dotnet/core/introduction).
- [Microsoft Learn: glosario de .NET, POCO](https://learn.microsoft.com/en-us/dotnet/standard/glossary#poco).
- [Microsoft Learn: implementaciones de .NET](https://learn.microsoft.com/en-us/dotnet/fundamentals/implementations).
- [Microsoft Learn: .NET 10](https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-10/overview).
- [Microsoft Learn: lenguaje C#](https://learn.microsoft.com/en-us/dotnet/csharp/).
- [Microsoft Learn: Common Language Runtime](https://learn.microsoft.com/en-us/dotnet/standard/clr).
- [Microsoft Learn: LINQ](https://learn.microsoft.com/en-us/dotnet/csharp/linq/).
- [Microsoft Learn: ASP.NET Core](https://learn.microsoft.com/en-us/aspnet/core/).
- [Microsoft Learn: enrutamiento de ASP.NET Core](https://learn.microsoft.com/aspnet/core/fundamentals/routing).
- [Microsoft Learn: concurrencia optimista en EF Core](https://learn.microsoft.com/ef/core/saving/concurrency).
- [Microsoft Learn: tipo rowversion en SQL Server](https://learn.microsoft.com/en-us/sql/t-sql/data-types/rowversion-transact-sql).
- [Microsoft Learn: consultas SQL en EF Core](https://learn.microsoft.com/ef/core/querying/sql-queries).
- [Dapper: documentación](https://github.com/DapperLib/Dapper).
- [Microsoft Learn: inyección de dependencias en .NET](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection).
- [Microsoft Learn: ADO.NET](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/).
- [Microsoft Learn: Entity Framework Core](https://learn.microsoft.com/en-us/ef/core/).
- [Microsoft Learn: seguridad en ASP.NET Core](https://learn.microsoft.com/en-us/aspnet/core/security/).
- [Microsoft Learn: Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/).
- [Microsoft Learn: WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/).
- [Microsoft Learn: .NET MAUI](https://learn.microsoft.com/en-us/dotnet/maui/).
- [Microsoft Learn: Visual Basic](https://learn.microsoft.com/en-us/dotnet/visual-basic/).
- [Microsoft Learn: Entity Framework 6](https://learn.microsoft.com/en-us/ef/ef6/).
- [Oracle: organización de paquetes Java](https://docs.oracle.com/javase/tutorial/java/package/packages.html).
- [Microsoft Learn: estructura de un programa C#](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/program-structure).
- [Microsoft Learn: bibliotecas principales de .NET](https://learn.microsoft.com/en-us/dotnet/standard/class-library-overview).
- [Oracle: Java SE 17, java.util.concurrent](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/concurrent/package-summary.html).
- [Oracle — BlockingQueue](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/BlockingQueue.html).
- [Microsoft Learn — Canales de .NET](https://learn.microsoft.com/es-es/dotnet/core/extensions/channels).
- [Oracle: Java SE 17, ProcessBuilder](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/ProcessBuilder.html).
- [Microsoft Learn: primitivas de sincronización](https://learn.microsoft.com/en-us/dotnet/standard/threading/overview-of-synchronization-primitives).
- [Microsoft Learn: biblioteca paralela de tareas](https://learn.microsoft.com/en-us/dotnet/standard/parallel-programming/task-parallel-library-tpl).
- [Microsoft Learn: Semaphore y SemaphoreSlim](https://learn.microsoft.com/en-us/dotnet/standard/threading/semaphore-and-semaphoreslim).
- [Oracle: API Java SE, java.time](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/time/package-summary.html).
- [Microsoft Learn: vinculaciones let en F#](https://learn.microsoft.com/en-us/dotnet/fsharp/language-reference/functions/let-bindings).
- [Microsoft Learn: terminología de Entity Framework](https://learn.microsoft.com/en-us/ef/ef6/resources/glossary).
- [Oracle: ServerSocket](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/net/ServerSocket.html).
- [Jakarta Pages](https://jakarta.ee/specifications/pages/).
- [Apache CXF: JAX-WS](https://cxf.apache.org/docs/jax-ws.html).
- [JDOM: documentación](https://www.jdom.org/docs/apidocs/).
- [Microsoft Learn: System.Collections](https://learn.microsoft.com/en-us/dotnet/api/system.collections).
- [Microsoft Learn: Console.ReadLine](https://learn.microsoft.com/en-us/dotnet/api/system.console.readline).
- [Microsoft Learn: SqlDataReader](https://learn.microsoft.com/en-us/dotnet/api/microsoft.data.sqlclient.sqldatareader).
- [Spring Boot 3.2 — Getting Started](https://docs.spring.io/spring-boot/docs/3.2.x/reference/html/getting-started.html).
- [Spring Framework: API de ResponseEntity](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/http/ResponseEntity.html).
- [Spring Framework: DispatcherServlet](https://docs.spring.io/spring-framework/reference/web/webmvc/mvc-servlet.html).
- [Spring Framework: JdbcTemplate](https://docs.spring.io/spring-framework/reference/data-access/jdbc/core.html).
- [Microsoft Learn — AssemblyLoadContext](https://learn.microsoft.com/es-es/dotnet/core/dependency-loading/understanding-assemblyloadcontext).
- [Apache Tomcat — Lifecycle listeners](https://tomcat.apache.org/tomcat-10.1-doc/config/listeners.html).
- [Microsoft Learn — Logging in .NET](https://learn.microsoft.com/en-us/dotnet/core/extensions/logging).
- [Java SE 25 — InitialContext](https://docs.oracle.com/en/java/javase/25/docs/api/java.naming/javax/naming/InitialContext.html).
- [Apache HttpComponents](https://hc.apache.org/).
- [Apache Commons IO](https://commons.apache.org/proper/commons-io/).
- [Eclipse Foundation: Jakarta EE 11, novedades](https://jakarta.ee/release/11/).
- [Eclipse Foundation: Jakarta Persistence 3.2](https://jakarta.ee/specifications/persistence/3.2/).
- [Eclipse Foundation: Jakarta Validation 3.1](https://jakarta.ee/specifications/bean-validation/3.1/).
- [Microsoft Learn: versiones del lenguaje C#](https://learn.microsoft.com/dotnet/csharp/language-reference/language-versioning).
- [Microsoft Learn: versiones y soporte de .NET](https://learn.microsoft.com/en-us/dotnet/core/releases-and-support).
- [Microsoft Learn: middleware de ASP.NET Core](https://learn.microsoft.com/aspnet/core/fundamentals/middleware).
- [Apache Tomcat Connectors: AJP](https://tomcat.apache.org/connectors-doc/).
