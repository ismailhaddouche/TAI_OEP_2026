# Test III.5. Arquitectura Java EE/Jakarta EE y plataforma.NET: componentes, persistencia y seguridad. Características, elementos, lenguajes y funciones en ambos entornos. Desarrollo de interfaces.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Un servidor ASP.NET Core necesita enviar al navegador el progreso de un proceso en tiempo real mediante hubs. Seleccione la biblioteca que ofrece ese modelo de comunicación.

- a) SignalR.
- b) Entity Framework Core.
- c) ADO.NET.
- d) Razor Pages.

**2.** ¿Qué organización mantiene Jakarta EE tras la transición desde Java EE?

- a) Apache Software Foundation.
- b) Eclipse Foundation.
- c) OpenJS Foundation.
- d) Object Management Group.

**3.** ¿Qué sigla identifica el conjunto de reglas que favorece la interoperabilidad entre lenguajes compatibles con CLI?

- a) `BCL.`
- b) `CIL.`
- c) `CTS.`
- d) `CLS.`

**4.** Una aplicación histórica de .NET Framework utiliza páginas `.aspx`, postbacks y `ViewState`. Identifique el modelo de desarrollo web.

- a) ASP.NET Web Forms.
- b) ASP.NET Core Minimal APIs.
- c) Blazor WebAssembly.
- d) Razor Pages.

**5.** ¿Qué mecanismo de C# permite agrupar y encadenar funciones con una firma compatible en un tipo seguro?

- a) `Ensamblado.`
- b) `Atributo.`
- c) `Delegado.`
- d) Espacio de nombres.

**6.** Una conexión JDBC debe ejecutar varias operaciones en una transacción cuya confirmación controla la aplicación. Indique el método de `Connection` que permite desactivar la confirmación automática.

- a) `setReadOnly`
- b) `setCatalog`
- c) `setAutoCommit`
- d) `setSchema`

**7.** Una entidad se modificó después de quedar separada del contexto de persistencia. Se desea copiar su estado al contexto y obtener la instancia gestionada correspondiente. El método de `EntityManager` es:

- a) `detach`
- b) `persist`
- c) `refresh`
- d) `merge`

**8.** Un bean CDI debe existir solo en el ámbito de una petición. Señale la anotación que declara ese ámbito.

- a) `@SessionScoped`
- b) `@ApplicationScoped`
- c) `@RequestScoped`
- d) `@Dependent`

**9.** Una entidad JPA tiene un identificador simple en la propiedad `codigo`. La anotación que la identifica como clave primaria es:

- a) `@Version`
- b) `@Column`
- c) `@Table`
- d) `@Id`

**10.** El servidor ha registrado un `DataSource` con un nombre que la aplicación Java conoce. Para localizar el recurso mediante ese nombre se utiliza:

- a) `JTA.`
- b) `JMS.`
- c) `JPA.`
- d) `JNDI.`

**11.** Un objeto .NET encapsula un recurso que debe liberarse explícitamente mediante `Dispose`. Seleccione la interfaz que establece ese contrato.

- a) `IComparable`
- b) `IEnumerable`
- c) `IDisposable`
- d) `IQueryable`

**12.** Un flujo de compra necesita conservar en un Enterprise Bean los datos de conversación de un cliente, de una invocación a otra. Indique el tipo de bean adecuado.

- a) Stateless Session Bean.
- b) Entity Bean como modelo moderno.
- c) Stateful Session Bean.
- d) Message-Driven Bean.

**13.** ¿Qué anotación CDI expone un nombre que puede resolverse mediante Expression Language?

- a) `@Path`
- b) `@Version`
- c) `@Named`
- d) `@Id`

**14.** En un recurso Jakarta REST con la ruta `/expedientes/{id}`, la aplicación necesita obtener en un parámetro el valor de `id`. Seleccione la anotación apropiada.

- a) `@HeaderParam`
- b) `@CookieParam`
- c) `@QueryParam`
- d) `@PathParam`

**15.** ¿Qué producto es una implementación ORM de Jakarta Persistence?

- a) `JDBC.`
- b) Hibernate ORM.
- c) Jakarta REST.
- d) Apache Maven.

**16.** ¿Qué clase de Java SE permite realizar peticiones HTTP mediante la API estándar introducida en Java 11?

- a) `java.nio.file.Files`
- b) `java.io.BufferedReader`
- c) `java.net.http.HttpClient`
- d) `java.net.ServerSocket`

**17.** ¿Qué patrón de presentación se asocia especialmente al enlace de datos en WPF?

- a) `MVVM.`
- b) `JTA.`
- c) `2PC.`
- d) `ORM.`

**18.** Se han asignado los parámetros de un `PreparedStatement` para una consulta `SELECT`. El método sin argumentos que ejecuta la consulta y devuelve un `ResultSet` es:

- a) `executeUpdate`
- b) `executeQuery`
- c) `executeBatch`
- d) `addBatch`

**19.** En una aplicación Servlet se quiere declarar un filtro con una anotación, sin añadir la declaración equivalente en `web.xml`. Indique la anotación que corresponde al filtro.

- a) `@Path`
- b) `@WebServlet`
- c) `@WebFilter`
- d) `@WebListener`

**20.** ¿Qué herramienta del JDK administra almacenes de claves y certificados?

- a) `keytool`
- b) `jshell`
- c) `jar`
- d) `jcmd`

**21.** ¿Qué utilidad permite desensamblar instrucciones CIL y metadatos de un ensamblado .NET?

- a) `MSBuild`
- b) `gacutil`
- c) `NuGet`
- d) `ILDasm`

**22.** ¿Qué siglas identifican los kits que permiten comprobar la compatibilidad con una especificación Jakarta EE?

- a) `JCA.`
- b) `JDK.`
- c) `SDK.`
- d) `TCK.`

**23.** Dos hilos comparten un contador de tipo compatible con `Interlocked`. Para que cada uno lo incremente en una unidad de forma atómica se usa el método:

- a) `Enter`
- b) `Increment`
- c) `WaitOne`
- d) `AddRange`

**24.** En CDI, el contenedor proporciona a un bean la dependencia que se indica en su punto de inyección. Señale la anotación que marca ese punto.

- a) `@Column`
- b) `@Inject`
- c) `@Entity`
- d) `@WebServlet`

**25.** ¿Qué sigla identifica el sistema común de tipos de .NET?

- a) `CLR.`
- b) `CTS.`
- c) `CIL.`
- d) `CLS.`

**26.** ¿Qué norma ECMA especifica Common Language Infrastructure (CLI)?

- a) `ECMA-262.`
- b) `ECMA-335.`
- c) `ECMA-334.`
- d) `ECMA-376.`

**27.** ¿Qué plataforma histórica de Microsoft se lanzó en 2002 y está orientada a Windows?

- a) .NET Core.
- b) .NET Framework.
- c) .NET MAUI.
- d) .NET Standard.

**28.** ¿Qué es .NET Standard?

- a) Un runtime independiente.
- b) Un ORM.
- c) Una especificación de superficie de APIs compartidas.
- d) Un compilador de C#.

**29.** ¿Qué mecanismo de .NET moderno permite controlar contextos de carga y aislamiento de ensamblados?

- a) Global Assembly Cache como mecanismo de .NET moderno
- b) `DbContext`
- c) `AppSettings`
- d) `AssemblyLoadContext`

**30.** El contenedor puede asignar instancias distintas de un grupo reutilizable a las invocaciones, sin mantener estado conversacional por cliente. Seleccione la anotación del bean de sesión.

- a) `@Stateless`
- b) `@Singleton`
- c) `@MessageDriven`
- d) `@Stateful`

**31.** ¿Qué tecnología .NET permite crear interfaces web interactivas con componentes Razor escritos en C#?

- a) `Blazor.`
- b) `ADO.NET.`
- c) `WCF.`
- d) Windows Forms.

**32.** ¿Qué tipo de Enterprise Bean se orienta a procesar mensajes de forma asíncrona?

- a) JavaBean tradicional.
- b) Stateless Session Bean exclusivamente.
- c) Stateful Session Bean.
- d) Message-Driven Bean.

**33.** Una aplicación ASP.NET Core que utiliza Minimal APIs va a exponer una ruta de consulta atendida mediante HTTP GET. Indique el método que registra el endpoint.

- a) `MapGet`
- b) `AddControllers`
- c) `MapPost`
- d) `UseRouting`

**34.** Una entidad JPA incluye un campo cuyo valor se comprueba para detectar si otra transacción modificó la fila desde que se leyó. Indique la anotación que identifica ese campo para el bloqueo optimista.

- a) `@Basic`
- b) `@GeneratedValue`
- c) `@Version`
- d) `@JoinTable`

**35.** El equipo necesita modificar las dependencias de un proyecto Apache Maven. El archivo en el que debe hacerlo es:

- a) `build.gradle`
- b) `pom.xml`
- c) `module-info.java`
- d) `web.xml`

**36.** ¿Qué clase de javax.naming proporciona el punto inicial para operaciones de búsqueda JNDI?

- a) `EntityManager`
- b) `JMSContext`
- c) `ServletContext`
- d) `InitialContext`

**37.** ¿Qué pareja representa las tecnologías ORM correspondientes a Java empresarial y .NET moderno, respectivamente?

- a) Jakarta Persistence y Entity Framework Core.
- b) JDBC y WPF.
- c) Jakarta Faces y SignalR.
- d) JNDI y ADO.NET.

**38.** Una asociación `OneToMany` se declara sin especificar `fetch`. Señale su estrategia de carga predeterminada según Jakarta Persistence 3.1.

- a) `EAGER`
- b) `LAZY`
- c) `IMMEDIATE`
- d) `EXPLICIT`

**39.** Una aplicación ASP.NET Core moderna usa un archivo habitual para su configuración. Seleccione su nombre entre los siguientes.

- a) `pom.xml`
- b) `AssemblyInfo.cs`
- c) `persistence.xml`
- d) `appsettings.json`

**40.** En `Microsoft.Data.SqlClient` se necesita recorrer un resultado fila a fila, solo hacia delante. La clase que se utiliza para leerlo es:

- a) `SqlDataReader`
- b) `SqlDataAdapter`
- c) `SqlConnection`
- d) `SqlParameter`

**41.** ¿Qué herramienta y ecosistema gestiona paquetes y dependencias de proyectos .NET?

- a) `Gradle.`
- b) `Maven.`
- c) `NuGet.`
- d) npm como gestor estándar de ensamblados .NET.

**42.** ¿Qué interfaz Java representa una asociación de claves con valores y no deriva de Collection?

- a) `Map`
- b) `List`
- c) `Set`
- d) `Queue`

**43.** ¿Qué edición de Jakarta EE introdujo el cambio de javax a jakarta en las APIs empresariales transferidas?

- a) Jakarta EE 11.
- b) Jakarta EE 9.1 exclusivamente.
- c) Jakarta EE 8.
- d) Jakarta EE 9.

**44.** ¿Qué versión mínima de Java SE exige Jakarta EE 11 como base de la plataforma?

- a) Java SE 17.
- b) Java SE 21.
- c) Java SE 11.
- d) Java SE 8.

**45.** ¿Qué norma ECMA especifica el lenguaje C#?

- a) `ECMA-334.`
- b) `ECMA-262.`
- c) `ECMA-402.`
- d) `ECMA-335.`

**46.** En `java.util.concurrent` se necesita representar una tarea que pueda devolver un resultado y lanzar una excepción comprobada. Seleccione la interfaz adecuada.

- a) `Executor`
- b) `Callable<V>`
- c) `ThreadFactory`
- d) `Runnable`

**47.** Un servicio de ASP.NET Core debe reutilizarse durante una petición HTTP pero tener otra instancia en la petición siguiente. Señale el método de registro de dependencias apropiado.

- a) `AddSingleton`
- b) `AddScoped`
- c) `AddTransient`
- d) `AddLogging`

**48.** ¿Qué palabra reservada de C# declara un evento que permite suscripción y cancelación de suscripción mediante delegados?

- a) `delegate`
- b) `override`
- c) `event`
- d) `sealed`

**49.** ¿Qué herramienta del JDK permite visualizar las instrucciones de bytecode de una clase compilada?

- a) `jarsigner`
- b) `javac`
- c) `javadoc`
- d) `javap`

**50.** ¿En qué versión de Java se incorporaron definitivamente los hilos virtuales mediante JEP 444?

- a) Java 19
- b) Java 21
- c) Java 17
- d) Java 11

**51.** ¿Qué palabra reservada de F# permite establecer una vinculación de valor o función?

- a) `dim`
- b) `def`
- c) `let`
- d) `var`

**52.** ¿Qué herramienta del JDK permite construir imágenes de ejecución modulares personalizadas?

- a) `jlink`
- b) `jdeps`
- c) `jdb`
- d) `jconsole`

**53.** ¿En qué versión de Java se introdujo JShell como herramienta REPL?

- a) Java 8
- b) Java 17
- c) Java 9
- d) Java 11

**54.** ¿Qué anotación de seguridad declara los roles autorizados para acceder a una clase o método compatible?

- a) `@RunAs`
- b) `@RolesAllowed`
- c) `@DenyAll`
- d) `@PermitAll`

**55.** ¿Qué anotación CDI permite declarar un método productor de dependencias?

- a) `@PrePersist`
- b) `@WebFilter`
- c) `@Consumes`
- d) `@Produces`

**56.** En JPA se quiere sincronizar explícitamente el contexto con la base de datos en una transacción activa, sin confirmarla en ese paso. Indique el método de `EntityManager` adecuado.

- a) `commit`
- b) `clear`
- c) `flush`
- d) `find`

**57.** ¿Qué tecnología moderna de .NET permite crear interfaces nativas multiplataforma y continúa el enfoque Xamarin.Forms?

- a) `WPF.`
- b) ASP.NET Web Forms.
- c) .NET MAUI.
- d) Windows Forms.

**58.** ¿Qué interfaz JDBC representa una sentencia SQL precompilada con parámetros?

- a) `DatabaseMetaData`
- b) `PreparedStatement`
- c) `ResultSet`
- d) `DriverManager`

**59.** ¿Qué iniciativa de especificaciones para microservicios Java aporta Config, Fault Tolerance, Health y Telemetry?

- a) Jakarta Faces.
- b) `MicroProfile.`
- c) Jakarta Connectors.
- d) Jakarta Persistence.

**60.** ¿Qué API de Jakarta EE coordina transacciones, incluidas las que implican varios recursos compatibles?

- a) Jakarta Validation.
- b) Jakarta Faces.
- c) Jakarta Transactions (JTA).
- d) Jakarta Messaging (JMS).

**61.** ¿Qué tecnología de escritorio Windows utiliza controles como Form y Button con un modelo de eventos clásico?

- a) Blazor Server.
- b) ASP.NET MVC.
- c) Jakarta Faces.
- d) Windows Forms.

**62.** Una consulta de EF Core se utiliza solo para lectura y no debe incorporar al contexto el seguimiento ordinario de las entidades devueltas. Seleccione el método aplicable.

- a) `Attach`
- b) `Include`
- c) `AsNoTracking`
- d) `Update`

**63.** Un comando ADO.NET ejecuta `SELECT COUNT(*) FROM pedidos`; interesa únicamente la primera columna de la primera fila. Indique el método de `DbCommand` apropiado.

- a) `Prepare`
- b) `ExecuteNonQuery`
- c) `ExecuteScalar`
- d) `ExecuteReader`

**64.** ¿Qué tecnología histórica de .NET Framework proporciona un modelo de comunicación orientado a servicios con bindings y endpoints?

- a) `WCF.`
- b) `JDBC.`
- c) `LINQ.`
- d) `WPF.`

**65.** ¿Qué atributo de ASP.NET Core permite exigir autorización sobre un controlador o acción?

- a) `[FromBody]`
- b) `[Authorize]`
- c) `[HttpGet]`
- d) `[AllowAnonymous]`

**66.** ¿A qué paquete Java SE pertenece DataSource, incluso en aplicaciones Jakarta EE 10?

- a) `java.sql`
- b) `jakarta.persistence`
- c) `javax.sql`
- d) `jakarta.sql`

**67.** ¿Qué clase no genérica de .NET representa una operación asíncrona que no proporciona un resultado tipado?

- a) `Mutex`
- b) `ThreadStart`
- c) `Task`
- d) `CancellationToken`

**68.** ¿Qué versión de C# se asocia a .NET 10 como versión predeterminada del lenguaje en proyectos que apuntan a dicho destino?

- a) C# 14.
- b) C# 15.
- c) C# 12.
- d) C# 10.

**69.** En una asociación bidireccional de JPA, el lado inverso debe indicar la propiedad que define la relación en el lado propietario. El atributo que hace esa referencia es:

- a) `fetch`
- b) `mappedBy`
- c) `orphanRemoval`
- d) `cascade`

**70.** ¿Qué anotación de JPA permite modelar una clave primaria compuesta mediante un objeto incrustado?

- a) `@JoinColumn`
- b) `@GeneratedValue`
- c) `@Transient`
- d) `@EmbeddedId`

**71.** ¿Qué objeto ADO.NET mantiene tablas y relaciones en memoria en el modelo desconectado?

- a) `DbConnection`
- b) `DataSet`
- c) `DataReader`
- d) `DbTransaction`

**72.** ¿Qué anotación de JPA declara una consulta SQL nativa con nombre?

- a) `@NamedNativeQuery`
- b) `@PersistenceContext`
- c) @Query de Spring Data
- d) `@NamedQuery`

**73.** En Jakarta Validation se valida un objeto cuyo campo `referencia` no puede ser `null`. Seleccione la anotación que declara exactamente esa restricción.

- a) `@NotNull`
- b) `@Pattern`
- c) `@Size`
- d) `@Positive`

**74.** ¿Qué método de DataAdapter rellena un DataSet o DataTable con los resultados de una consulta?

- a) `Read`
- b) `ExecuteScalar`
- c) `AcceptChanges`
- d) `Fill`

**75.** Una consulta LINQ debe conservar solo los elementos de una secuencia que cumplen un predicado, sin proyectarlos a otro valor. El método adecuado es:

- a) `GroupBy`
- b) `Where`
- c) `OrderBy`
- d) `Select`

**76.** Tras cambiar entidades que están bajo seguimiento en EF Core, se quieren aplicar esos cambios a la base de datos. Indique el método que los guarda.

- a) `AsQueryable`
- b) `SaveChanges`
- c) `EnsureCreated`
- d) `ToList`

**77.** ¿Qué clase representa una sesión de trabajo y seguimiento de entidades en EF Core?

- a) `DbContext`
- b) `HttpContext`
- c) `DataSet`
- d) `DbDataReader`

**78.** ¿Qué interfaz .NET permite implementar servicios administrados de fondo con métodos StartAsync y StopAsync?

- a) `IHostedService`
- b) `IDisposable`
- c) `IActionResult`
- d) `IServiceProvider`

**79.** ¿Qué descriptor estándar define una unidad de persistencia JPA?

- a) `META-INF/persistence.xml`
- b) `META-INF/beans.xml`
- c) `META-INF/application.xml`
- d) `WEB-INF/web.xml`

**80.** ¿Qué método del ciclo de vida de Servlet se invoca para inicializar una instancia antes de atender peticiones?

- a) `init`
- b) `service`
- c) `destroy`
- d) `doGet`

**81.** ¿Qué servidor web multiplataforma incorpora ASP.NET Core?

- a) IIS exclusivamente.
- b) Apache Tomcat.
- c) `WildFly.`
- d) `Kestrel.`

**82.** ¿En qué versión del JDK se retiraron wsimport y xjc de la distribución estándar?

- a) JDK 11
- b) JDK 9
- c) JDK 17
- d) JDK 8

**83.** ¿Qué biblioteca gráfica Java utiliza nodos de escena y documentos FXML?

- a) `JSP.`
- b) `Swing.`
- c) `AWT.`
- d) `JavaFX.`

**84.** Se omite `fetch` al declarar una asociación `ManyToOne` en Jakarta Persistence 3.1. Indique la estrategia de carga predeterminada.

- a) `LAZY`
- b) `DEFERRED`
- c) `EXPLICIT`
- d) `EAGER`

**85.** ¿Qué objeto de ASP.NET Core encapsula el contexto de una petición y su respuesta?

- a) `AssemblyLoadContext`
- b) `DbContext`
- c) `ServletContext`
- d) `HttpContext`

**86.** ¿Qué lenguaje de marcado se utiliza para declarar interfaces en WPF?

- a) `FXML.`
- b) `XAML.`
- c) `Facelets.`
- d) `JSP.`

**87.** ¿Qué lenguaje de consulta de JPA opera sobre entidades y sus atributos en lugar de directamente sobre tablas y columnas?

- a) `T-SQL.`
- b) `XQuery.`
- c) `JPQL.`
- d) `CQL.`

**88.** ¿Con qué versión pasó la rama moderna .NET Core a denominarse simplemente .NET?

- a) .NET Core 2.0.
- b) .NET 8.
- c) .NET Framework 4.8.
- d) .NET 5.

**89.** El contenedor de dependencias de .NET debe crear una instancia nueva del servicio en cada resolución, incluso si ambas son del mismo ámbito. Seleccione el método de registro.

- a) `AddTransient`
- b) `AddHostedService`
- c) `AddSingleton`
- d) `AddScoped`

**90.** ¿Qué tecnología traduce y compila páginas dinámicas del servidor a servlets?

- a) Jakarta Messaging.
- b) Jakarta Pages (JSP).
- c) `JavaFX.`
- d) Jakarta Persistence.

**91.** ¿Qué biblioteca gráfica de Java proporciona clases como JFrame y JButton?

- a) AWT exclusivamente.
- b) Jakarta Faces.
- c) `Swing.`
- d) `JavaFX.`

**92.** Una consulta de EF Core debe cargar anticipadamente la navegación `Lineas` de cada pedido. El método que indica la navegación a cargar es:

- a) `SaveChanges`
- b) `AsNoTracking`
- c) `Include`
- d) `Detach`

**93.** ¿Qué perfil se incorporó a Jakarta EE 10 para servicios ligeros basados en CDI Lite y REST/JSON sin exigir Servlet?

- a) Micro Edition.
- b) Core Profile.
- c) Web Profile.
- d) Full Profile.

**94.** ¿Qué enfoque de EF clásico parte de un modelo conceptual visual para generar el esquema?

- a) Database First.
- b) Model First.
- c) Schema First como denominación oficial de EF.
- d) Code First.

**95.** En LINQ se obtiene el nombre de cada empleado de una secuencia, conservando una proyección por cada elemento. Indique el método que permite esa transformación.

- a) `Select`
- b) `Any`
- c) `Where`
- d) `Distinct`

**96.** ¿Qué clase de .NET proporciona un semáforo ligero para sincronización dentro de un proceso?

- a) `Thread`
- b) `TaskScheduler`
- c) `SemaphoreSlim`
- d) `CancellationTokenSource`

**97.** ¿Qué producto es fundamentalmente un contenedor Servlet y no una implementación completa de Jakarta EE Platform?

- a) Payara Server.
- b) `WildFly.`
- c) Eclipse GlassFish.
- d) Apache Tomcat.

**98.** ¿Qué módulo integra el alojamiento ASP.NET Core con IIS?

- a) ASP.NET Web Forms.
- b) CLR exclusivamente.
- c) `JIT.`
- d) ANCM (ASP.NET Core Module).

**99.** ¿Qué tecnología de plantillas XHTML utiliza Jakarta Faces preferentemente?

- a) JSTL como motor de plantillas XHTML.
- b) Thymeleaf obligatoriamente.
- c) `Razor.`
- d) `Facelets.`

**100.** En EF Core, una entidad tiene una clave primaria que se quiere declarar en el modelo mediante Fluent API. Seleccione el método apropiado.

- a) `HasKey`
- b) `HasIndex`
- c) `HasForeignKey`
- d) `HasMaxLength`

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 26 | B | 51 | C | 76 | B |
| 2 | B | 27 | B | 52 | A | 77 | A |
| 3 | D | 28 | C | 53 | C | 78 | A |
| 4 | A | 29 | D | 54 | B | 79 | A |
| 5 | C | 30 | A | 55 | D | 80 | A |
| 6 | C | 31 | A | 56 | C | 81 | D |
| 7 | D | 32 | D | 57 | C | 82 | A |
| 8 | C | 33 | A | 58 | B | 83 | D |
| 9 | D | 34 | C | 59 | B | 84 | D |
| 10 | D | 35 | B | 60 | C | 85 | D |
| 11 | C | 36 | D | 61 | D | 86 | B |
| 12 | C | 37 | A | 62 | C | 87 | C |
| 13 | C | 38 | B | 63 | C | 88 | D |
| 14 | D | 39 | D | 64 | A | 89 | A |
| 15 | B | 40 | A | 65 | B | 90 | B |
| 16 | C | 41 | C | 66 | C | 91 | C |
| 17 | A | 42 | A | 67 | C | 92 | C |
| 18 | B | 43 | D | 68 | A | 93 | B |
| 19 | C | 44 | A | 69 | B | 94 | B |
| 20 | A | 45 | A | 70 | D | 95 | A |
| 21 | D | 46 | B | 71 | B | 96 | C |
| 22 | D | 47 | B | 72 | A | 97 | D |
| 23 | B | 48 | C | 73 | A | 98 | D |
| 24 | B | 49 | D | 74 | D | 99 | D |
| 25 | B | 50 | B | 75 | B | 100 | A |
