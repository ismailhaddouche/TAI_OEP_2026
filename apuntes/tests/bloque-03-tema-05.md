# Test III.5. Arquitectura Java EE/Jakarta EE y plataforma.NET: componentes, persistencia y seguridad. Características, elementos, lenguajes y funciones en ambos entornos. Desarrollo de interfaces.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Un servidor ASP.NET Core necesita enviar al navegador el progreso de un proceso en tiempo real mediante hubs. Seleccione la biblioteca que ofrece ese modelo de comunicación.

- a) ADO.NET.
- b) Entity Framework Core.
- c) SignalR.
- d) Razor Pages.

**2.** ¿Qué organización mantiene Jakarta EE tras la transición desde Java EE?

- a) Eclipse Foundation.
- b) Object Management Group.
- c) Apache Software Foundation.
- d) OpenJS Foundation.

**3.** ¿Qué sigla identifica el conjunto de reglas que favorece la interoperabilidad entre lenguajes compatibles con CLI?

- a) `BCL.`
- b) `CTS.`
- c) `CLS.`
- d) `CIL.`

**4.** Una aplicación histórica de .NET Framework utiliza páginas `.aspx`, postbacks y `ViewState`. Identifique el modelo de desarrollo web.

- a) Razor Pages.
- b) ASP.NET Web Forms.
- c) ASP.NET Core Minimal APIs.
- d) Blazor WebAssembly.

**5.** En C# se necesita almacenar referencias tipadas a métodos con la misma firma, pasarlas como argumento y encadenar sus invocaciones. Indique el mecanismo que permite hacerlo.

- a) Atributo.
- b) Espacio de nombres.
- c) Ensamblado.
- d) Delegado.

**6.** Una conexión JDBC debe ejecutar varias operaciones en una transacción cuya confirmación controla la aplicación. Indique el método de `Connection` que permite desactivar la confirmación automática.

- a) `setSchema`
- b) `setCatalog`
- c) `setAutoCommit`
- d) `setReadOnly`

**7.** Una entidad se modificó después de quedar separada del contexto de persistencia. Se desea copiar su estado al contexto y obtener la instancia gestionada correspondiente. El método de `EntityManager` es:

- a) `detach`
- b) `persist`
- c) `refresh`
- d) `merge`

**8.** Un bean CDI debe existir solo en el ámbito de una petición. Señale la anotación que declara ese ámbito.

- a) `@Dependent`
- b) `@ApplicationScoped`
- c) `@RequestScoped`
- d) `@SessionScoped`

**9.** Una entidad JPA tiene un identificador simple en la propiedad `codigo`. La anotación que la identifica como clave primaria es:

- a) `@Table`
- b) `@Version`
- c) `@Id`
- d) `@Column`

**10.** El servidor ha registrado un `DataSource` con un nombre que la aplicación Java conoce. Para localizar el recurso mediante ese nombre se utiliza:

- a) `JNDI.`
- b) `JTA.`
- c) `JMS.`
- d) `JPA.`

**11.** Un objeto .NET encapsula un recurso que debe liberarse explícitamente mediante `Dispose`. Seleccione la interfaz que establece ese contrato.

- a) `IQueryable`
- b) `IDisposable`
- c) `IComparable`
- d) `IEnumerable`

**12.** Un flujo de compra necesita conservar en un Enterprise Bean los datos de conversación de un cliente, de una invocación a otra. Indique el tipo de bean adecuado.

- a) Stateless Session Bean.
- b) Entity Bean como modelo moderno.
- c) Stateful Session Bean.
- d) Message-Driven Bean.

**13.** Una vista debe resolver una instancia gestionada por CDI con Expression Language. Seleccione la anotación que permite exponer su nombre.

- a) `@Id`
- b) `@Path`
- c) `@Version`
- d) `@Named`

**14.** En un recurso Jakarta REST con la ruta `/expedientes/{id}`, la aplicación necesita obtener en un parámetro el valor de `id`. Seleccione la anotación apropiada.

- a) `@QueryParam`
- b) `@CookieParam`
- c) `@HeaderParam`
- d) `@PathParam`

**15.** Una aplicación declara sus entidades mediante las anotaciones de Jakarta Persistence y necesita un proveedor que implemente esa especificación y realice el mapeo objeto-relacional. Seleccione el producto adecuado.

- a) Jakarta REST.
- b) Apache Maven.
- c) Hibernate ORM.
- d) JDBC.

**16.** ¿Qué clase de Java SE permite realizar peticiones HTTP mediante la API estándar introducida en Java 11?

- a) `java.nio.file.Files`
- b) `java.net.http.HttpClient`
- c) `java.net.ServerSocket`
- d) `java.io.BufferedReader`

**17.** En una aplicación WPF, se enlazan propiedades y comandos de la interfaz a un objeto intermedio que representa el estado de presentación. Indique el patrón de presentación asociado a esta separación.

- a) `JTA.`
- b) `MVVM.`
- c) `2PC.`
- d) `ORM.`

**18.** Se han asignado los parámetros de un `PreparedStatement` para una consulta `SELECT`. El método sin argumentos que ejecuta la consulta y devuelve un `ResultSet` es:

- a) `executeBatch`
- b) `addBatch`
- c) `executeQuery`
- d) `executeUpdate`

**19.** En una aplicación Servlet se quiere declarar un filtro con una anotación, sin añadir la declaración equivalente en `web.xml`. Indique la anotación que corresponde al filtro.

- a) `@Path`
- b) `@WebListener`
- c) `@WebServlet`
- d) `@WebFilter`

**20.** Para revisar un certificado guardado en un almacén Java, un administrador utiliza una utilidad distribuida con el JDK. Identifíquela.

- a) `jar`
- b) `keytool`
- c) `jshell`
- d) `jcmd`

**21.** Al inspeccionar un ensamblado .NET compilado se necesita examinar su código CIL y metadatos, sin recompilar el proyecto ni ejecutarlo. Seleccione la utilidad adecuada.

- a) `MSBuild`
- b) `NuGet`
- c) `ILDasm`
- d) `gacutil`

**22.** ¿Qué siglas identifican los kits que permiten comprobar la compatibilidad con una especificación Jakarta EE?

- a) `SDK.`
- b) `JCA.`
- c) `TCK.`
- d) `JDK.`

**23.** Dos hilos comparten un contador de tipo compatible con `Interlocked`. Para que cada uno lo incremente en una unidad de forma atómica se usa el método:

- a) `WaitOne`
- b) `AddRange`
- c) `Increment`
- d) `Enter`

**24.** En CDI, el contenedor proporciona a un bean la dependencia que se indica en su punto de inyección. Señale la anotación que marca ese punto.

- a) `@Column`
- b) `@Entity`
- c) `@Inject`
- d) `@WebServlet`

**25.** ¿Qué sigla identifica el sistema común de tipos de .NET?

- a) `CTS.`
- b) `CIL.`
- c) `CLS.`
- d) `CLR.`

**26.** ¿Qué norma ECMA especifica Common Language Infrastructure (CLI)?

- a) `ECMA-376.`
- b) `ECMA-334.`
- c) `ECMA-262.`
- d) `ECMA-335.`

**27.** ¿Qué plataforma histórica de Microsoft se lanzó en 2002 y está orientada a Windows?

- a) .NET Core.
- b) .NET Framework.
- c) .NET MAUI.
- d) .NET Standard.

**28.** Una biblioteca de clases debe exponer API compatibles con varias implementaciones de .NET. Señale la afirmación que describe .NET Standard.

- a) Una especificación de API comunes a varias implementaciones de .NET.
- b) Un entorno que ejecuta exclusivamente aplicaciones antiguas de .NET.
- c) Un conjunto de herramientas de acceso relacional compartido por los runtimes.
- d) Un compilador intermedio que traduce los lenguajes compatibles con .NET.

**29.** Una aplicación .NET moderna carga extensiones con dependencias propias y necesita delimitar su contexto de carga de ensamblados. Identifique el mecanismo adecuado.

- a) Global Assembly Cache
- b) `DbContext`
- c) `AssemblyLoadContext`
- d) `AppSettings`

**30.** El contenedor puede asignar instancias distintas de un grupo reutilizable a las invocaciones, sin mantener estado conversacional por cliente. Seleccione la anotación del bean de sesión.

- a) `@MessageDriven`
- b) `@Stateful`
- c) `@Stateless`
- d) `@Singleton`

**31.** ¿Qué tecnología .NET permite crear interfaces web interactivas con componentes Razor escritos en C#?

- a) Windows Forms.
- b) Blazor.
- c) WCF.
- d) ADO.NET.

**32.** ¿Qué tipo de Enterprise Bean se orienta a procesar mensajes de forma asíncrona?

- a) Stateful Session Bean.
- b) Message-Driven Bean.
- c) JavaBean tradicional.
- d) Stateless Session Bean.

**33.** Una aplicación ASP.NET Core que utiliza Minimal APIs va a exponer una ruta de consulta atendida mediante HTTP GET. Indique el método que registra el endpoint.

- a) `MapGet`
- b) `MapPost`
- c) `AddControllers`
- d) `UseRouting`

**34.** Una entidad JPA incluye un campo cuyo valor se comprueba para detectar si otra transacción modificó la fila desde que se leyó. Indique la anotación que identifica ese campo para el bloqueo optimista.

- a) `@Basic`
- b) `@GeneratedValue`
- c) `@JoinTable`
- d) `@Version`

**35.** El equipo necesita modificar las dependencias de un proyecto Apache Maven. El archivo en el que debe hacerlo es:

- a) `build.gradle`
- b) `web.xml`
- c) `module-info.java`
- d) `pom.xml`

**36.** Una aplicación va a realizar una búsqueda JNDI mediante la API `javax.naming`. Señale la clase que proporciona el contexto desde el que comienza la búsqueda.

- a) `JMSContext`
- b) `InitialContext`
- c) `EntityManager`
- d) `ServletContext`

**37.** ¿Qué pareja identifica, respectivamente, la especificación de persistencia objeto–relacional de Java empresarial y un ORM de .NET moderno?

- a) Jakarta Faces y SignalR.
- b) Jakarta Persistence y Entity Framework Core.
- c) JDBC y WPF.
- d) JNDI y ADO.NET.

**38.** Una asociación `OneToMany` se declara sin especificar `fetch`. Señale su estrategia de carga predeterminada según Jakarta Persistence 3.1.

- a) `LAZY`
- b) `IMMEDIATE`
- c) `EAGER`
- d) `EXPLICIT`

**39.** Una aplicación ASP.NET Core moderna usa un archivo habitual para su configuración. Seleccione su nombre entre los siguientes.

- a) `persistence.xml`
- b) `appsettings.json`
- c) `AssemblyInfo.cs`
- d) `pom.xml`

**40.** En `Microsoft.Data.SqlClient` se necesita recorrer un resultado fila a fila, solo hacia delante. La clase que se utiliza para leerlo es:

- a) `SqlDataAdapter`
- b) `SqlDataReader`
- c) `SqlParameter`
- d) `SqlConnection`

**41.** En un proyecto .NET con las referencias NuGet declaradas, ¿qué comando del SDK resuelve y descarga las dependencias necesarias sin compilar ni ejecutar la aplicación?

- a) `dotnet clean`.
- b) `dotnet run`.
- c) `dotnet publish`.
- d) `dotnet restore`.

**42.** En Java se quiere consultar un valor a partir de una clave única y sustituir el valor cuando esa clave ya existe. Indique la interfaz que representa esa estructura, que no deriva de Collection.

- a) `Map`
- b) `Queue`
- c) `List`
- d) `Set`

**43.** ¿Qué edición de Jakarta EE introdujo el cambio de javax a jakarta en las APIs empresariales transferidas?

- a) Jakarta EE 8.
- b) Jakarta EE 9.1.
- c) Jakarta EE 11.
- d) Jakarta EE 9.

**44.** ¿Qué versión mínima de Java SE exige Jakarta EE 11 como base de la plataforma?

- a) Java SE 11.
- b) Java SE 21.
- c) Java SE 8.
- d) Java SE 17.

**45.** ¿Qué norma ECMA especifica el lenguaje C#?

- a) `ECMA-262.`
- b) `ECMA-335.`
- c) `ECMA-402.`
- d) `ECMA-334.`

**46.** En `java.util.concurrent` se necesita representar una tarea que pueda devolver un resultado y lanzar una excepción comprobada. Seleccione la interfaz adecuada.

- a) `Runnable`
- b) `ThreadFactory`
- c) `Executor`
- d) `Callable<V>`

**47.** Un servicio de ASP.NET Core debe reutilizarse durante una petición HTTP pero tener otra instancia en la petición siguiente. Señale el método de registro de dependencias apropiado.

- a) `AddSingleton`
- b) `AddLogging`
- c) `AddTransient`
- d) `AddScoped`

**48.** ¿Qué palabra reservada de C# declara un evento que permite suscripción y cancelación de suscripción mediante delegados?

- a) `delegate`
- b) `event`
- c) `sealed`
- d) `override`

**49.** Un desarrollador dispone de un archivo .class y necesita ver las instrucciones de bytecode que contiene, sin volver a compilar el fuente. Indique la utilidad del JDK.

- a) `javap`
- b) `jarsigner`
- c) `javac`
- d) `javadoc`

**50.** ¿En qué versión de Java se incorporaron definitivamente los hilos virtuales mediante JEP 444?

- a) Java 19
- b) Java 17
- c) Java 21
- d) Java 11

**51.** Se diseña una clase Pedido para persistir datos con Entity Framework Core sin acoplar su modelo al ORM. Señale la afirmación que describe una entidad POCO.

- a) Necesita implementar las interfaces de seguimiento que impone Entity Framework.
- b) Necesita heredar de DbContext para representar las filas en memoria.
- c) Puede ser una clase ordinaria de .NET independiente de las clases e interfaces del ORM.
- d) Necesita un proxy generado dinámicamente por Entity Framework para ser una entidad.

**52.** ¿Qué herramienta del JDK permite construir imágenes de ejecución modulares personalizadas?

- a) `jlink`
- b) `jdeps`
- c) `jconsole`
- d) `jdb`

**53.** ¿En qué versión de Java se introdujo JShell como herramienta REPL?

- a) Java 9
- b) Java 11
- c) Java 17
- d) Java 8

**54.** Un método de una aplicación Jakarta EE debe admitir únicamente a usuarios con determinados roles declarados. Indique la anotación que expresa directamente esa autorización.

- a) `@PermitAll`
- b) `@RolesAllowed`
- c) `@DenyAll`
- d) `@RunAs`

**55.** ¿Qué anotación CDI permite declarar un método productor de dependencias?

- a) `@Produces`
- b) `@Consumes`
- c) `@PrePersist`
- d) `@WebFilter`

**56.** En JPA se quiere sincronizar explícitamente el contexto con la base de datos en una transacción activa, sin confirmarla en ese paso. Indique el método de `EntityManager` adecuado.

- a) `flush`
- b) `commit`
- c) `find`
- d) `clear`

**57.** En WPF, un objeto del modelo de vista modifica el valor de una propiedad enlazada a la interfaz. ¿Qué interfaz permite notificar el cambio de esa propiedad a los enlaces de datos?

- a) INotifyPropertyChanged.
- b) ICommand.
- c) IDisposable.
- d) IEnumerable<T>.

**58.** ¿Qué interfaz JDBC representa una sentencia SQL precompilada con parámetros?

- a) `DatabaseMetaData`
- b) `DriverManager`
- c) `PreparedStatement`
- d) `ResultSet`

**59.** ¿Qué iniciativa de especificaciones para microservicios Java aporta Config, Fault Tolerance, Health y Telemetry?

- a) MicroProfile.
- b) Jakarta Persistence.
- c) Jakarta Connectors.
- d) Jakarta Faces.

**60.** ¿Qué API de Jakarta EE coordina transacciones, incluidas las que implican varios recursos compatibles?

- a) Jakarta Messaging (JMS).
- b) Jakarta Transactions (JTA).
- c) Jakarta Faces.
- d) Jakarta Validation.

**61.** Un equipo mantiene una aplicación Windows que construye sus ventanas con `Form`, `Button` y manejadores de eventos clásicos. La tecnología de interfaz que emplea es la siguiente:

- a) Blazor Server.
- b) Jakarta Faces.
- c) Windows Forms.
- d) ASP.NET MVC.

**62.** Una consulta de EF Core se utiliza solo para lectura y no debe incorporar al contexto el seguimiento ordinario de las entidades devueltas. Seleccione el método aplicable.

- a) `Attach`
- b) `Update`
- c) `AsNoTracking`
- d) `Include`

**63.** Un comando ADO.NET ejecuta `SELECT COUNT(*) FROM pedidos`; interesa únicamente la primera columna de la primera fila. Indique el método de `DbCommand` apropiado.

- a) `ExecuteScalar`
- b) `Prepare`
- c) `ExecuteNonQuery`
- d) `ExecuteReader`

**64.** ¿Qué tecnología histórica de .NET Framework proporciona un modelo de comunicación orientado a servicios con bindings y endpoints?

- a) `JDBC.`
- b) `WPF.`
- c) `LINQ.`
- d) `WCF.`

**65.** En ASP.NET Core se quiere exigir autorización para acceder a las acciones de un controlador. Seleccione el atributo que permite declararlo.

- a) `[HttpGet]`
- b) `[Authorize]`
- c) `[AllowAnonymous]`
- d) `[FromBody]`

**66.** ¿A qué paquete Java SE pertenece DataSource, incluso en aplicaciones Jakarta EE 10?

- a) `jakarta.sql`
- b) `java.sql`
- c) `javax.sql`
- d) `jakarta.persistence`

**67.** Un método C# ejecutado de forma asíncrona debe permitir esperar a que finalice, pero no devuelve un resultado tipado. Indique la clase .NET no genérica que representa esa operación.

- a) `ThreadStart`
- b) `Mutex`
- c) `Task`
- d) `CancellationToken`

**68.** ¿Qué versión de C# se asocia a .NET 10 como versión predeterminada del lenguaje en proyectos que apuntan a dicho destino?

- a) C# 10.
- b) C# 12.
- c) C# 15.
- d) C# 14.

**69.** En una asociación bidireccional de JPA, el lado inverso indica el nombre del campo o propiedad que define la relación en el lado propietario. ¿Qué elemento de la anotación contiene ese nombre?

- a) `mappedBy`
- b) `fetch`
- c) `cascade`
- d) `orphanRemoval`

**70.** En una entidad JPA, los componentes de una clave primaria compuesta se agrupan en un objeto de tipo incrustable. Seleccione la anotación de la propiedad que lo contiene.

- a) `@Transient`
- b) `@GeneratedValue`
- c) `@JoinColumn`
- d) `@EmbeddedId`

**71.** Una aplicación ADO.NET trabaja con varias tablas y sus relaciones en memoria después de cerrar la conexión. Indique el objeto que admite esa representación.

- a) `DataReader`
- b) `DataSet`
- c) `DbConnection`
- d) `DbTransaction`

**72.** ¿Qué anotación de JPA declara una consulta SQL nativa con nombre?

- a) `@PersistenceContext`
- b) `@Query`
- c) `@NamedQuery`
- d) `@NamedNativeQuery`

**73.** En Jakarta Validation se valida un objeto cuyo campo `referencia` no puede ser `null`. Seleccione la anotación que declara exactamente esa restricción.

- a) `@NotNull`
- b) `@Size`
- c) `@Pattern`
- d) `@Positive`

**74.** En el modelo desconectado de ADO.NET, un DataAdapter dispone de una consulta de selección y debe cargar sus resultados en un DataTable. Indique el método adecuado.

- a) `AcceptChanges`
- b) `Fill`
- c) `Read`
- d) `ExecuteScalar`

**75.** Una consulta LINQ debe conservar solo los elementos de una secuencia que cumplen un predicado, sin proyectarlos a otro valor. El método adecuado es:

- a) `OrderBy`
- b) `GroupBy`
- c) `Select`
- d) `Where`

**76.** Tras cambiar entidades que están bajo seguimiento en EF Core, se quieren aplicar esos cambios a la base de datos. Indique el método que los guarda.

- a) `SaveChanges`
- b) `AsQueryable`
- c) `ToList`
- d) `EnsureCreated`

**77.** En Entity Framework Core, una operación de la aplicación carga y modifica varias entidades y necesita hacer seguimiento de ellas en la misma sesión de trabajo. ¿Qué clase representa esa sesión?

- a) `DataSet`
- b) `HttpContext`
- c) `DbDataReader`
- d) `DbContext`

**78.** Una aplicación .NET aloja un servicio de fondo y necesita un contrato que permita al host iniciarlo y detenerlo mediante StartAsync y StopAsync. Identifique la interfaz.

- a) `IHostedService`
- b) `IServiceProvider`
- c) `IActionResult`
- d) `IDisposable`

**79.** ¿Qué descriptor estándar define una unidad de persistencia JPA?

- a) `WEB-INF/web.xml`
- b) `META-INF/beans.xml`
- c) `META-INF/application.xml`
- d) `META-INF/persistence.xml`

**80.** ¿Qué método del ciclo de vida de Servlet se invoca para inicializar una instancia antes de atender peticiones?

- a) `init`
- b) `destroy`
- c) `service`
- d) `doGet`

**81.** ¿Qué servidor web multiplataforma incorpora ASP.NET Core?

- a) Kestrel.
- b) IIS.
- c) WildFly.
- d) Apache Tomcat.

**82.** ¿En qué versión del JDK se retiraron wsimport y xjc de la distribución estándar?

- a) JDK 11
- b) JDK 9
- c) JDK 17
- d) JDK 8

**83.** Una aplicación de escritorio Java utiliza un grafo de escena y define sus interfaces en archivos FXML. Indique la biblioteca correspondiente.

- a) `JSP.`
- b) `JavaFX.`
- c) `AWT.`
- d) `Swing.`

**84.** Se omite `fetch` al declarar una asociación `ManyToOne` en Jakarta Persistence 3.1. Indique la estrategia de carga predeterminada.

- a) `EXPLICIT`
- b) `DEFERRED`
- c) `EAGER`
- d) `LAZY`

**85.** Un middleware de ASP.NET Core necesita consultar las cabeceras de la solicitud actual y establecer las cabeceras de su respuesta. Seleccione el objeto que encapsula ambos elementos.

- a) `AssemblyLoadContext`
- b) `HttpContext`
- c) `DbContext`
- d) `ServletContext`

**86.** ¿Qué lenguaje de marcado se utiliza para declarar interfaces en WPF?

- a) `XAML.`
- b) `FXML.`
- c) `Facelets.`
- d) `JSP.`

**87.** ¿Qué lenguaje de consulta de JPA opera sobre entidades y sus atributos en lugar de directamente sobre tablas y columnas?

- a) `JPQL.`
- b) `XQuery.`
- c) `CQL.`
- d) `T-SQL.`

**88.** ¿Con qué versión pasó la rama moderna .NET Core a denominarse simplemente .NET?

- a) .NET 8.
- b) .NET 5.
- c) .NET Core 2.0.
- d) .NET Framework 4.8.

**89.** El contenedor de dependencias de .NET debe crear una instancia nueva del servicio en cada resolución, incluso si ambas son del mismo ámbito. Seleccione el método de registro.

- a) `AddSingleton`
- b) `AddTransient`
- c) `AddHostedService`
- d) `AddScoped`

**90.** ¿Qué tecnología traduce y compila páginas dinámicas del servidor a servlets?

- a) Jakarta Persistence.
- b) JavaFX.
- c) Jakarta Messaging.
- d) Jakarta Pages (JSP).

**91.** ¿Qué biblioteca gráfica de Java proporciona clases como JFrame y JButton?

- a) Jakarta Faces.
- b) Swing.
- c) AWT.
- d) JavaFX.

**92.** Una consulta de EF Core debe cargar anticipadamente la navegación `Lineas` de cada pedido. El método que indica la navegación a cargar es:

- a) `SaveChanges`
- b) `Detach`
- c) `AsNoTracking`
- d) `Include`

**93.** ¿Qué perfil se incorporó a Jakarta EE 10 para servicios ligeros basados en CDI Lite y REST/JSON sin exigir Servlet?

- a) Core Profile.
- b) Full Profile.
- c) Web Profile.
- d) Micro Edition.

**94.** ¿Qué enfoque de EF clásico parte de un modelo conceptual visual para generar el esquema?

- a) Code First.
- b) Database First.
- c) Model First.
- d) Schema First como denominación oficial de EF.

**95.** En LINQ se obtiene el nombre de cada empleado de una secuencia, conservando una proyección por cada elemento. Indique el método que permite esa transformación.

- a) `Distinct`
- b) `Any`
- c) `Select`
- d) `Where`

**96.** ¿Qué clase de .NET proporciona un semáforo ligero para sincronización dentro de un proceso?

- a) `Thread`
- b) `CancellationTokenSource`
- c) `SemaphoreSlim`
- d) `TaskScheduler`

**97.** ¿Qué producto es fundamentalmente un contenedor Servlet y no una implementación completa de Jakarta EE Platform?

- a) Payara Server.
- b) Apache Tomcat.
- c) WildFly.
- d) Eclipse GlassFish.

**98.** ¿Qué módulo integra el alojamiento ASP.NET Core con IIS?

- a) ASP.NET Web Forms.
- b) CLR.
- c) JIT.
- d) ANCM (ASP.NET Core Module).

**99.** ¿Qué tecnología de plantillas XHTML utiliza Jakarta Faces preferentemente?

- a) Razor.
- b) Facelets.
- c) Thymeleaf.
- d) JSTL.

**100.** En EF Core, una entidad tiene una clave primaria que se quiere declarar en el modelo mediante Fluent API. Seleccione el método apropiado.

- a) `HasIndex`
- b) `HasForeignKey`
- c) `HasMaxLength`
- d) `HasKey`

**101.** ¿Cuál de los siguientes NO es un ORM (Mapeador Objeto-Relacional)?

- a) ADO.NET Entity Framework
- b) Ruby Hibernation
- c) NHibernate
- d) Hibernate

**102.** En el entorno de programación .Net, indique que es un NuGet:

- a) Una biblioteca de clases base.
- b) Un administrador de paquetes.
- c) Una implementación de .Net.
- d) Un entorno de ejecución.

**103.** Indique cuál de las siguientes opciones corresponde a una API de Java para el procesamiento de documentos en formato XML.

- a) JNA
- b) StAX
- c) JNI
- d) JPaX

**104.** En JAVA podemos utilizar el interface PreparedStatement para:

- a) Inicializar las variables locales del programa con valores preestablecidos.
- b) Preparar los valores que introduciremos en un archivo de texto externo al programa.
- c) Permitir ejecutar muchas veces una sentencia SQL.
- d) Administrar el consumo de memoria que utilizan los objetos creados.

**105.** Señale la respuesta correcta sobre los tipos de controladores (drivers) JDBC:

- a) Los drivers tipo 1 utilizan Java puro para implementar un protocolo de red de proveedores del Sistema Gestor de Base de Datos.
- b) Los drivers tipo 3 utilizan un protocolo de red y middleware para comunicarse con un servidor.
- c) Según la tecnología utilizada para conectarse a la base de datos, los drivers JDBC se categorizan en 3 tipos diferentes.
- d) Los drivers tipo 2 son controladores "puente", que utilizan otra tecnología (por ejemplo ODBC) para comunicarse con la base de datos.

**106.** Indique cuál de las siguientes NO es una librería de Java proporcionada por la Apache Foundation:

- a) Log4J
- b) httpclient
- c) commons-io
- d) Mockete

**107.** Seleccione la respuesta correcta sobre .NET:

- a) .NET es un marco multiplataforma gratuito de Google para compilar aplicaciones y servicios en la nube.
- b) .NET es un proyecto de código abierto.
- c) .NET sirve exclusivamente para desarrollar aplicaciones móviles.
- d) .NET admite un amplio rango de lenguajes de programación, a excepción de C#

**108.** ¿Qué es .NET MAUI?

- a) .NET MAUI es un marco multiplataforma para crear aplicaciones móviles y de escritorio nativas con C# y XAML.
- b) Es una plataforma para desarrollar aplicaciones en Java.
- c) Es una herramienta de pruebas automatizadas.
- d) Es una plataforma para desarrollar aplicaciones móviles que se puede ejecutar en sistema Android solamente.

**109.** En el ámbito de ASP.NET Core, señale la respuesta correcta respecto a Razor:

- a) Razor es la sintaxis de plantillas utilizada en ASP.NET Core para crear vistas dinámicas en aplicaciones web.
- b) Es uno de los lenguajes de programación que se utilizan con ASP.NET Core.
- c) Razor se ejecuta directamente en el navegador del cliente.
- d) Razor utiliza el @símbolo para realizar la transición de C# a HTML.

**110.** La persistencia en Jakarta EE se gestiona principalmente a través de la especificación Jakarta Persistence API (JPA). Indique la respuesta correcta:

- a) Una de sus ventajas es que no necesita utilizar un proveedor de JPA.
- b) El lenguaje de consulta similar a SQL pero orientado a objetos de JPA es JPSQL.
- c) Normalmente, una entidad representa una tabla en una base de datos relacional y cada instancia de la entidad corresponde a una fila de esa tabla.
- d) JPA no permite definir relaciones entre entidades del tipo uno a muchos.

**111.** Sobre herramientas de desarrollo para las plataformas Apple, señale la respuesta correcta:

- a) Xcode es un IDE que contiene herramientas destinadas exclusivamente al desarrollo software para iOS.
- b) Xcode Cloud no existe.
- c) SwiftUI es un framework que facilita la creación de aplicaciones para cualquier dispositivo Apple.
- d) iOS SDK permite el desarrollo de aplicaciones para macOS, iOS, watchOS y tvOS.

**112.** ¿Cuál es el componente encargado de compilar el código intermedio a código máquina en tiempo de ejecución en la arquitectura Java EE/Jakarta EE?

- a) El Garbage Collector.
- b) El bytecode.
- c) El JIT (Just-In-Time Compiler).
- d) El SDK (Software Development Kit).

**113.** Dentro de la plataforma .NET, ¿cómo se denomina el componente encargado de ejecutar el manejo de excepciones y la recolección de basura?

- a) MSBuild.
- b) Kestrel.
- c) CLR (Common Language Runtime).
- d) NuGet.

**114.** Las aplicaciones de .NET 10 se pueden escribir en los siguientes lenguajes de programación:

- a) C#, F# y Visual Basic.
- b) C#, Java y Visual Basic.
- c) C#, F#, Java, R y Visual Basic.
- d) Java, PHP y Visual Basic.

**115.** ¿Qué especificación de la Arquitectura Jakarta EE es la homóloga funcional a 'Entity Framework Core' en la plataforma .NET para la gestión de la persistencia?

- a) Jakarta JDBC.
- b) Jakarta Transactions.
- c) Jakarta Persistence.
- d) Jakarta Validation.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 30 | C | 59 | A | 88 | B |
| 2 | A | 31 | B | 60 | B | 89 | B |
| 3 | C | 32 | B | 61 | C | 90 | D |
| 4 | B | 33 | A | 62 | C | 91 | B |
| 5 | D | 34 | D | 63 | A | 92 | D |
| 6 | C | 35 | D | 64 | D | 93 | A |
| 7 | D | 36 | B | 65 | B | 94 | C |
| 8 | C | 37 | B | 66 | C | 95 | C |
| 9 | C | 38 | A | 67 | C | 96 | C |
| 10 | A | 39 | B | 68 | D | 97 | B |
| 11 | B | 40 | B | 69 | A | 98 | D |
| 12 | C | 41 | D | 70 | D | 99 | B |
| 13 | D | 42 | A | 71 | B | 100 | D |
| 14 | D | 43 | D | 72 | D | 101 | B |
| 15 | C | 44 | D | 73 | A | 102 | B |
| 16 | B | 45 | D | 74 | B | 103 | B |
| 17 | B | 46 | D | 75 | D | 104 | C |
| 18 | C | 47 | D | 76 | A | 105 | B |
| 19 | D | 48 | B | 77 | D | 106 | D |
| 20 | B | 49 | A | 78 | A | 107 | B |
| 21 | C | 50 | C | 79 | D | 108 | A |
| 22 | C | 51 | C | 80 | A | 109 | A |
| 23 | C | 52 | A | 81 | A | 110 | C |
| 24 | C | 53 | A | 82 | A | 111 | C |
| 25 | A | 54 | B | 83 | B | 112 | C |
| 26 | D | 55 | A | 84 | C | 113 | C |
| 27 | B | 56 | A | 85 | B | 114 | A |
| 28 | A | 57 | A | 86 | A | 115 | C |
| 29 | C | 58 | C | 87 | A |  |  |
