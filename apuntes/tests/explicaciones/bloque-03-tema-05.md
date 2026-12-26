# Anexo explicativo de tests · III.5. Arquitectura Java EE/Jakarta EE y plataforma.NET: componentes, persistencia y seguridad. Características, elementos, lenguajes y funciones en ambos entornos. Desarrollo de interfaces.

[Cuestionario y solucionario](../bloque-03-tema-05.md)

## Pregunta 1 · C

ASP.NET Core SignalR admite comunicación en tiempo real mediante hubs. El servidor puede invocar métodos del cliente conectado para enviar actualizaciones de progreso. [Microsoft Learn, ASP.NET Core SignalR](https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction) · [Bloque III, tema 5, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#93-apis-http-y-comunicación).

## Pregunta 2 · A

La Eclipse Foundation mantiene Jakarta EE mediante su proceso de especificaciones y su grupo de trabajo. La plataforma continúa la evolución de las tecnologías empresariales transferidas de Java EE. [Eclipse Foundation, Jakarta EE Platform](https://jakarta.ee/specifications/platform/) · [Bloque III, tema 5, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#21-evolución-perfiles-e-implementaciones).

## Pregunta 3 · C

La Common Language Specification (CLS) define reglas que favorecen que tipos y bibliotecas se puedan utilizar desde distintos lenguajes compatibles con CLI. Se aplica especialmente a las interfaces públicas. [ECMA-335, CLI](https://ecma-international.org/publications-and-standards/standards/ecma-335/) · [Bloque III, tema 5, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#62-cli-clr-y-ensamblados).

## Pregunta 4 · B

ASP.NET Web Forms emplea páginas `.aspx`, controles de servidor y postbacks. `ViewState` ayuda a conservar el estado de los controles entre peticiones. [Microsoft Learn, ASP.NET Web Forms](https://learn.microsoft.com/en-us/aspnet/web-forms/what-is-web-forms) · [Bloque III, tema 5, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#92-aspnet-web-forms).

## Pregunta 5 · D

Un delegado de C# representa referencias a métodos con firmas compatibles. Un delegado multidifusión puede mantener una lista de invocaciones y ejecutar sus métodos en orden. [Microsoft Learn, delegados de C#](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/delegates/using-delegates) · [Bloque III, tema 5, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#67-delegados-eventos-y-concurrencia).

## Pregunta 6 · C

`Connection.setAutoCommit(false)` desactiva la confirmación automática de cada sentencia JDBC. La aplicación decide si confirma el conjunto con `commit()` o lo revierte con `rollback()`. [JDBC, Connection](https://docs.oracle.com/en/java/javase/17/docs/api/java.sql/java/sql/Connection.html) · [Bloque III, tema 5, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#31-jdbc-acceso-directo-a-datos) · [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 7 · D

`EntityManager.merge` copia el estado de la entidad separada a una instancia gestionada y devuelve esa instancia. El objeto que se pasó como argumento sigue separado. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#34-entitymanager-estados-y-consultas).

## Pregunta 8 · C

`@RequestScoped` vincula la instancia contextual a la petición activa. Una nueva petición obtiene su propio contexto de petición. [Jakarta CDI 4.0](https://jakarta.ee/specifications/cdi/4.0/jakarta-cdi-spec-4.0) · [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans).

## Pregunta 9 · C

`@Id` marca el identificador de la entidad JPA. Como el ejemplo usa acceso por propiedad, la anotación se aplica al método de acceso de `codigo`. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#32-orm-y-jakarta-persistence-jpa).

## Pregunta 10 · A

JNDI permite resolver por nombre un recurso registrado por el servidor, como un `DataSource`. La aplicación puede obtenerlo sin construir directamente la configuración de la fuente. [Java SE 17, InitialContext](https://docs.oracle.com/en/java/javase/17/docs/api/java.naming/javax/naming/InitialContext.html) · [Bloque III, tema 5, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#25-despliegue-y-configuración) · [Bloque III, tema 5, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#31-jdbc-acceso-directo-a-datos).

## Pregunta 11 · B

`IDisposable` expone el método `Dispose()` para liberar recursos de forma determinista. `using` permite invocarlo al salir del ámbito que controla el recurso. [Microsoft Learn, IDisposable](https://learn.microsoft.com/en-us/dotnet/api/system.idisposable) · [Bloque III, tema 5, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#64-características-de-c) · [Bloque III, tema 5, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#81-adonet).

## Pregunta 12 · C

Un Stateful Session Bean conserva estado conversacional de un cliente a través de varias llamadas. Por eso puede mantener los datos intermedios del proceso de compra. [Jakarta Enterprise Beans 4.0](https://jakarta.ee/specifications/enterprise-beans/4.0/) · [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans).

## Pregunta 13 · D

`@Named` asigna a un bean CDI un nombre que puede resolverse desde Expression Language. Una vista puede usar ese nombre para acceder a las propiedades o métodos del bean. [Jakarta CDI 4.0](https://jakarta.ee/specifications/cdi/4.0/jakarta-cdi-spec-4.0) · [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans) · [Bloque III, tema 5, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#42-jsp-jstl-y-expression-language).

## Pregunta 14 · D

`@PathParam("id")` obtiene el valor del segmento que coincide con `{id}` en la plantilla de ruta. Jakarta REST lo inyecta en el parámetro del recurso. [Jakarta REST 3.1](https://jakarta.ee/specifications/restful-ws/3.1/) · [Bloque III, tema 5, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#44-jakarta-rest-y-servicios-web).

## Pregunta 15 · C

Hibernate ORM implementa Jakarta Persistence y traduce operaciones sobre entidades a acceso a la base de datos. Una aplicación JPA puede usar Hibernate como proveedor de persistencia. [Hibernate ORM](https://hibernate.org/orm/) · [Bloque III, tema 5, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#32-orm-y-jakarta-persistence-jpa).

## Pregunta 16 · B

`java.net.http.HttpClient` permite enviar peticiones y recibir respuestas de forma síncrona o asíncrona. La API se estandarizó en Java 11. [OpenJDK, JEP 321](https://openjdk.org/jeps/321) · [Bloque III, tema 5, § 1.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#15-bibliotecas-estándar-y-herramientas-externas).

## Pregunta 17 · B

Model–View–ViewModel (MVVM) usa el enlace de datos para conectar la vista WPF con propiedades y comandos del ViewModel. Este adapta el estado y las acciones para la interfaz. [Bloque III, tema 5, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#94-windows-forms-wpf-y-net-maui).

## Pregunta 18 · C

`PreparedStatement.executeQuery()` ejecuta la consulta preparada con los parámetros asignados previamente y devuelve un `ResultSet` que permite recorrer las filas. [JDBC, PreparedStatement](https://docs.oracle.com/en/java/javase/17/docs/api/java.sql/java/sql/PreparedStatement.html) · [Bloque III, tema 5, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#31-jdbc-acceso-directo-a-datos).

## Pregunta 19 · D

`@WebFilter` declara un filtro y permite asociarlo a patrones de URL o servlets. El contenedor utiliza esa información para incorporar el filtro a la cadena de procesamiento. [Jakarta Servlet 6.0](https://jakarta.ee/specifications/servlet/6.0/) · [Bloque III, tema 5, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#41-servlet-filtros-y-sesiones).

## Pregunta 20 · B

`keytool` es la utilidad del JDK para gestionar y examinar claves y certificados de almacenes Java. Permite consultar la información del certificado guardado. [JDK 17, keytool](https://docs.oracle.com/en/java/javase/17/docs/specs/man/keytool.html) · [Bloque III, tema 5, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#12-herramientas-módulos-y-versiones).

## Pregunta 21 · C

ILDasm muestra las instrucciones del lenguaje intermedio (CIL) y los metadatos de un ensamblado. Puede producir una representación legible del contenido compilado. [Microsoft Learn, ILDasm](https://learn.microsoft.com/en-us/dotnet/framework/tools/ildasm-exe-il-disassembler) · [Bloque III, tema 5, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#62-cli-clr-y-ensamblados) · [Bloque III, tema 5, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#63-sdk-y-herramientas).

## Pregunta 22 · C

Technology Compatibility Kit (TCK) designa las pruebas con las que se comprueba que una implementación cumple los requisitos de una especificación Jakarta EE. [Eclipse Foundation, Jakarta EE Platform](https://jakarta.ee/specifications/platform/) · [Bloque III, tema 5, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#21-evolución-perfiles-e-implementaciones).

## Pregunta 23 · C

`Interlocked.Increment` suma uno al contador en una operación atómica. Dos hilos concurrentes pueden usarlo para incrementar el mismo valor sin perder una actualización por una lectura y escritura separadas. [Microsoft Learn, Interlocked.Increment](https://learn.microsoft.com/en-us/dotnet/api/system.threading.interlocked.increment) · [Bloque III, tema 5, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#67-delegados-eventos-y-concurrencia).

## Pregunta 24 · C

`@Inject` identifica el punto en el que debe proporcionarse una dependencia. CDI resuelve el bean según su tipo y los calificadores aplicables. [Jakarta CDI 4.0](https://jakarta.ee/specifications/cdi/4.0/jakarta-cdi-spec-4.0) · [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans).

## Pregunta 25 · A

El Common Type System (CTS) define los tipos y sus reglas de uso en el entorno común de ejecución. Permite que lenguajes diferentes representen e intercambien valores compatibles. [ECMA-335, CLI](https://ecma-international.org/publications-and-standards/standards/ecma-335/) · [Bloque III, tema 5, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#62-cli-clr-y-ensamblados).

## Pregunta 26 · D

ECMA-335 especifica Common Language Infrastructure (CLI), incluido su sistema común de tipos, los metadatos y el lenguaje intermedio CIL. [ECMA-335, CLI](https://ecma-international.org/publications-and-standards/standards/ecma-335/) · [Bloque III, tema 5, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#62-cli-clr-y-ensamblados).

## Pregunta 27 · B

.NET Framework es la implementación original de Microsoft orientada a Windows. Se lanzó en 2002 y sirve de base a tecnologías históricas como ASP.NET Web Forms. [Microsoft Learn, .NET Framework](https://learn.microsoft.com/en-us/dotnet/framework/get-started/overview) · [Bloque III, tema 5, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#61-evolución-y-familias).

## Pregunta 28 · A

.NET Standard especifica una superficie de API compartida por distintas implementaciones de .NET. Una biblioteca que apunta a un nivel puede utilizar las API de ese nivel en implementaciones compatibles. [Microsoft Learn, .NET Standard](https://learn.microsoft.com/en-us/dotnet/standard/net-standard) · [Bloque III, tema 5, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#61-evolución-y-familias) · [Bloque III, tema 5, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#62-cli-clr-y-ensamblados).

## Pregunta 29 · C

`AssemblyLoadContext` controla cómo se buscan y cargan los ensamblados en .NET moderno. Contextos distintos permiten resolver, por ejemplo, dependencias de versiones diferentes. [Microsoft Learn, AssemblyLoadContext](https://learn.microsoft.com/en-us/dotnet/core/dependency-loading/understanding-assemblyloadcontext) · [Bloque III, tema 5, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#62-cli-clr-y-ensamblados).

## Pregunta 30 · C

`@Stateless` identifica un bean de sesión sin estado conversacional asociado a un cliente. El contenedor puede reutilizar instancias de un grupo para atender distintas invocaciones. [Jakarta Enterprise Beans 4.0](https://jakarta.ee/specifications/enterprise-beans/4.0/) · [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans).

## Pregunta 31 · B

Blazor construye interfaces web interactivas con componentes Razor que combinan marcado y lógica C#. Los componentes pueden renderizarse y ejecutarse según el modelo de alojamiento elegido. [Microsoft Learn, ASP.NET Core Blazor](https://learn.microsoft.com/en-us/aspnet/core/blazor/) · [Bloque III, tema 5, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#91-aspnet-mvc-razor-pages-y-blazor).

## Pregunta 32 · B

Un Message-Driven Bean recibe y procesa mensajes de manera asíncrona, por ejemplo, desde un destino de Jakarta Messaging. El contenedor gestiona su entrega al bean. [Jakarta Enterprise Beans 4.0](https://jakarta.ee/specifications/enterprise-beans/4.0/) · [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans) · [Bloque III, tema 5, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#53-jakarta-messaging-jms).

## Pregunta 33 · A

`MapGet` registra un endpoint de Minimal APIs para peticiones HTTP GET. Asocia un patrón de ruta con el delegado que genera la respuesta. [Microsoft Learn, controladores de ruta de Minimal APIs](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/minimal-apis/route-handlers) · [Bloque III, tema 5, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#93-apis-http-y-comunicación).

## Pregunta 34 · D

`@Version` marca el atributo empleado para el bloqueo optimista. El proveedor comprueba la versión al sincronizar los cambios y detecta si otra transacción modificó la fila. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#32-orm-y-jakarta-persistence-jpa) · [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 35 · D

Maven lee el modelo del proyecto de `pom.xml`. Su sección `dependencies` declara las dependencias directas y las versiones o ámbitos que correspondan. [Apache Maven, POM](https://maven.apache.org/pom.html) · [Bloque III, tema 5, § 1.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#17-construcción-y-empaquetado).

## Pregunta 36 · B

`javax.naming.InitialContext` proporciona el punto inicial desde el que se puede llamar a `lookup` con el nombre JNDI del recurso. [Java SE 17, InitialContext](https://docs.oracle.com/en/java/javase/17/docs/api/java.naming/javax/naming/InitialContext.html) · [Bloque III, tema 5, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#25-despliegue-y-configuración).

## Pregunta 37 · B

Jakarta Persistence define la API y las reglas de persistencia de entidades en Java empresarial. Entity Framework Core proporciona el mapeo objeto–relacional correspondiente en .NET moderno. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#32-orm-y-jakarta-persistence-jpa) · [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core).

## Pregunta 38 · A

En Jakarta Persistence 3.1 el valor predeterminado de `fetch` para `@OneToMany` es `LAZY`. La carga diferida es una indicación al proveedor, que puede cargar la asociación antes. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#33-relaciones-carga-y-cascadas).

## Pregunta 39 · B

`appsettings.json` es el archivo JSON habitual de configuración de ASP.NET Core. El host puede combinarlo con un archivo específico del entorno y con otros orígenes, como variables de entorno. [Microsoft Learn, configuración de ASP.NET Core](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/configuration/) · [Bloque III, tema 5, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#73-middleware-alojamiento-y-configuración).

## Pregunta 40 · B

`SqlDataReader` recorre el conjunto de resultados de SQL Server en avance secuencial. `Read()` mueve el lector a la fila siguiente. [Microsoft Learn, SqlDataReader](https://learn.microsoft.com/en-us/dotnet/api/microsoft.data.sqlclient.sqldatareader) · [Bloque III, tema 5, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#81-adonet).

## Pregunta 41 · D

`dotnet restore` resuelve las dependencias directas y transitivas con NuGet y descarga las necesarias. Los comandos de ejecución y publicación pueden restaurar como paso previo, pero realizan además otras operaciones. [Microsoft Learn, dotnet restore](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-restore) · [Bloque III, tema 5, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#63-sdk-y-herramientas).

## Pregunta 42 · A

`Map` relaciona claves con valores y forma su propia jerarquía de interfaces. Sus métodos permiten obtener vistas de claves, valores y entradas. [Java SE 17, Map](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Map.html) · [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 43 · D

Jakarta EE 9 trasladó a `jakarta.*` los paquetes de las API empresariales transferidas. Las API de Java SE, como `javax.sql`, conservaron sus nombres. [Jakarta EE Platform 9](https://jakarta.ee/specifications/platform/9/) · [Bloque III, tema 5, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#21-evolución-perfiles-e-implementaciones) · [Bloque III, tema 5, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#23-api-empresariales).

## Pregunta 44 · D

La especificación Jakarta EE Platform 11 exige Java SE 17 como versión mínima. Las implementaciones pueden admitir versiones posteriores. [Jakarta EE Platform 11](https://jakarta.ee/specifications/platform/11/) · [Bloque III, tema 5, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#21-evolución-perfiles-e-implementaciones).

## Pregunta 45 · D

ECMA-334 especifica la sintaxis y la semántica del lenguaje C#. ECMA-335 define la infraestructura común sobre la que se ejecuta C# junto con otros lenguajes. [ECMA-334, C#](https://ecma-international.org/publications-and-standards/standards/ecma-334/) · [Bloque III, tema 5, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#64-características-de-c).

## Pregunta 46 · D

`Callable<V>` declara `call()`, que devuelve un resultado de tipo `V` y puede lanzar una excepción comprobada. Un ejecutor puede entregar un `Future<V>` asociado a esa tarea. [Java SE 17, Callable](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/concurrent/Callable.html) · [Bloque III, tema 5, § 1.6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#16-concurrencia-y-tareas).

## Pregunta 47 · D

`AddScoped` registra una vida útil de una instancia por ámbito. ASP.NET Core crea habitualmente un ámbito por petición, por lo que las resoluciones de esa petición comparten la instancia. [Microsoft Learn, vidas útiles de servicios](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection#service-lifetimes) · [Bloque III, tema 5, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#72-host-capas-e-inyección-de-dependencias).

## Pregunta 48 · B

`event` declara un evento basado en un delegado. Los suscriptores pueden agregar y quitar manejadores mediante `+=` y `-=`. [Microsoft Learn, eventos de C#](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/event) · [Bloque III, tema 5, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#67-delegados-eventos-y-concurrencia).

## Pregunta 49 · A

`javap` desensambla los archivos de clase. Su opción `-c` muestra las instrucciones de bytecode de los métodos. [JDK 17, javap](https://docs.oracle.com/en/java/javase/17/docs/specs/man/javap.html) · [Bloque III, tema 5, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#12-herramientas-módulos-y-versiones).

## Pregunta 50 · C

JEP 444 incorporó definitivamente los hilos virtuales en Java 21. Permiten usar un gran número de hilos administrados por la JVM, especialmente en tareas con esperas de E/S. [OpenJDK, JEP 444](https://openjdk.org/jeps/444) · [Bloque III, tema 5, § 1.6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#16-concurrencia-y-tareas).

## Pregunta 51 · C

Una entidad POCO (Plain Old CLR Object) permite representar datos de dominio mediante clases ordinarias, sin herencia ni interfaces impuestas por el ORM. EF puede generar proxies en determinados casos, pero no son un requisito para que una clase sea POCO. [Microsoft Learn, terminología de EF](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/ef/terminology) · [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core).

## Pregunta 52 · A

`jlink` ensambla una imagen de ejecución que incluye los módulos elegidos y los necesarios para resolver sus dependencias. La imagen se puede distribuir junto con la aplicación. [JDK 17, jlink](https://docs.oracle.com/en/java/javase/17/docs/specs/man/jlink.html) · [Bloque III, tema 5, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#12-herramientas-módulos-y-versiones) · [Bloque III, tema 5, § 1.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#17-construcción-y-empaquetado).

## Pregunta 53 · A

JShell llegó en Java 9 mediante JEP 222. Es un entorno interactivo REPL para evaluar declaraciones, expresiones e instrucciones de Java. [OpenJDK, JEP 222](https://openjdk.org/jeps/222) · [Bloque III, tema 5, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#12-herramientas-módulos-y-versiones).

## Pregunta 54 · B

`@RolesAllowed` indica los roles que pueden acceder al recurso protegido. El contenedor aplica la restricción allí donde su modelo de seguridad admite esa anotación. [Jakarta Annotations, RolesAllowed](https://jakarta.ee/specifications/platform/10/apidocs/jakarta/annotation/security/rolesallowed) · [Bloque III, tema 5, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#51-autenticación-y-autorización).

## Pregunta 55 · A

`@Produces` marca un método CDI cuyo valor devuelto puede suministrarse como dependencia. Se utiliza, por ejemplo, para proporcionar un objeto que requiere una inicialización propia. [Jakarta CDI 4.0](https://jakarta.ee/specifications/cdi/4.0/jakarta-cdi-spec-4.0) · [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans).

## Pregunta 56 · A

`EntityManager.flush()` sincroniza los cambios pendientes del contexto de persistencia con la base. La transacción sigue abierta y los cambios aún se pueden revertir. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#34-entitymanager-estados-y-consultas) · [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 57 · A

.NET MAUI permite desarrollar aplicaciones con interfaz nativa para varias plataformas desde un proyecto .NET. Continúa y amplía el enfoque de interfaz compartida de Xamarin.Forms. [Microsoft Learn, .NET MAUI](https://learn.microsoft.com/en-us/dotnet/maui/what-is-maui) · [Bloque III, tema 5, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#94-windows-forms-wpf-y-net-maui).

## Pregunta 58 · C

`PreparedStatement` representa una sentencia SQL preparada cuyos marcadores se enlazan con métodos como `setInt` o `setString`. Puede ejecutarse con distintos valores de los parámetros. [JDBC, PreparedStatement](https://docs.oracle.com/en/java/javase/17/docs/api/java.sql/java/sql/PreparedStatement.html) · [Bloque III, tema 5, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#31-jdbc-acceso-directo-a-datos).

## Pregunta 59 · A

MicroProfile agrupa especificaciones Java para servicios, como configuración, tolerancia a fallos, comprobaciones de salud y telemetría. Una implementación puede ofrecerlas en su entorno de ejecución. [MicroProfile 7.1](https://microprofile.io/releases/7-1/) · [Bloque III, tema 5, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#21-evolución-perfiles-e-implementaciones) · [Bloque III, tema 5, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#23-api-empresariales).

## Pregunta 60 · B

Jakarta Transactions (JTA) define la gestión de transacciones y su coordinación entre aplicaciones, servidores y recursos compatibles. Los recursos XA pueden participar en una misma transacción distribuida. [Jakarta Transactions 2.0](https://jakarta.ee/specifications/transactions/2.0/) · [Bloque III, tema 5, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#23-api-empresariales) · [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 61 · C

Windows Forms construye aplicaciones Windows con formularios, controles como `Button` y un modelo de eventos para responder a las acciones del usuario. [Microsoft Learn, Windows Forms](https://learn.microsoft.com/en-us/dotnet/desktop/winforms/) · [Bloque III, tema 5, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#94-windows-forms-wpf-y-net-maui).

## Pregunta 62 · C

`AsNoTracking()` desactiva el seguimiento ordinario de las entidades devueltas por esa consulta EF Core. Por ello, modificarlas después no basta para que `SaveChanges()` persista sus cambios. [Microsoft Learn, seguimiento de consultas de EF Core](https://learn.microsoft.com/en-us/ef/core/querying/tracking) · [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core) · [Bloque III, tema 5, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#84-consultas-transacciones-y-migraciones).

## Pregunta 63 · A

`ExecuteScalar()` devuelve la primera columna de la primera fila del resultado. En la consulta propuesta devuelve el único valor producido por `COUNT(*)`. [Microsoft Learn, DbCommand.ExecuteScalar](https://learn.microsoft.com/en-us/dotnet/api/system.data.common.dbcommand.executescalar) · [Bloque III, tema 5, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#81-adonet).

## Pregunta 64 · D

Windows Communication Foundation (WCF) estructura la comunicación mediante endpoints con dirección, binding y contrato. El binding define aspectos del transporte y del protocolo usados por el servicio. [Microsoft Learn, conceptos básicos de WCF](https://learn.microsoft.com/en-us/dotnet/framework/wcf/fundamental-concepts) · [Bloque III, tema 5, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#71-modelos-de-aplicación) · [Bloque III, tema 5, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#93-apis-http-y-comunicación).

## Pregunta 65 · B

`[Authorize]` exige autorización al aplicar la directiva correspondiente a un controlador o acción. Puede indicar, por ejemplo, una directiva con nombre o roles concretos. [Microsoft Learn, autorización en ASP.NET Core](https://learn.microsoft.com/en-us/aspnet/core/security/authorization/simple) · [Bloque III, tema 5, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#101-identidad-autenticación-y-autorización).

## Pregunta 66 · C

`DataSource` pertenece a `javax.sql`, que forma parte de Java SE. El cambio de espacio de nombres de Jakarta EE afectó a las API empresariales transferidas. [JDBC, DataSource](https://docs.oracle.com/en/java/javase/17/docs/api/java.sql/javax/sql/DataSource.html) · [Bloque III, tema 5, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#23-api-empresariales) · [Bloque III, tema 5, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#31-jdbc-acceso-directo-a-datos).

## Pregunta 67 · C

`Task` representa una operación asíncrona sin resultado tipado. Cuando la operación devuelve un valor de tipo `T`, la variante es `Task<T>`. [Microsoft Learn, Task](https://learn.microsoft.com/en-us/dotnet/api/system.threading.tasks.task) · [Bloque III, tema 5, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#67-delegados-eventos-y-concurrencia).

## Pregunta 68 · D

Un proyecto que apunta a .NET 10 usa de forma predeterminada C# 14. La configuración de `LangVersion` puede indicar otra versión cuando proceda. [Microsoft Learn, versiones del lenguaje C#](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-versioning) · [Bloque III, tema 5, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#63-sdk-y-herramientas) · [Bloque III, tema 5, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#64-características-de-c).

## Pregunta 69 · A

`mappedBy` señala el nombre del atributo o propiedad que define la asociación en el lado propietario. Con ello JPA identifica el lado inverso en una relación bidireccional. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#33-relaciones-carga-y-cascadas).

## Pregunta 70 · D

`@EmbeddedId` declara el atributo que contiene un identificador compuesto como objeto incrustado. Los componentes de su tipo embebible aportan los valores de la clave. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#32-orm-y-jakarta-persistence-jpa).

## Pregunta 71 · B

`DataSet` mantiene en memoria un conjunto de tablas y sus relaciones. Se puede consultar o modificar sin que la conexión a la base permanezca abierta. [Microsoft Learn, DataSet de ADO.NET](https://learn.microsoft.com/en-us/dotnet/framework/data/adonet/ado-net-datasets) · [Bloque III, tema 5, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#81-adonet).

## Pregunta 72 · D

`@NamedNativeQuery` registra con un nombre una consulta escrita en SQL nativo. Después puede solicitarse con ese nombre mediante el gestor de entidades. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#34-entitymanager-estados-y-consultas).

## Pregunta 73 · A

`@NotNull` rechaza `null` y admite una cadena vacía. Las otras opciones comprueban tamaño, patrón o signo y admiten `null`. [Jakarta Validation 3.1](https://jakarta.ee/specifications/bean-validation/3.1/) · [Bloque III, tema 5, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#52-validación-y-protección-de-datos).

## Pregunta 74 · B

`DataAdapter.Fill` carga los resultados del comando de selección en un `DataSet` o `DataTable`. Los datos quedan disponibles para su uso en memoria. [Microsoft Learn, DataAdapter.Fill](https://learn.microsoft.com/en-us/dotnet/api/system.data.common.dataadapter.fill) · [Bloque III, tema 5, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#81-adonet).

## Pregunta 75 · D

`Where` devuelve los elementos para los que el predicado es verdadero. Los elementos conservados mantienen el tipo y valor que tenían en la secuencia de origen. [Microsoft Learn, operadores de LINQ](https://learn.microsoft.com/en-us/dotnet/csharp/linq/standard-query-operators/) · [Bloque III, tema 5, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#66-colecciones-linq-y-bibliotecas).

## Pregunta 76 · A

`SaveChanges()` aplica a la base de datos las inserciones, actualizaciones y eliminaciones que detecta el contexto entre sus entidades bajo seguimiento. [Microsoft Learn, SaveChanges de EF Core](https://learn.microsoft.com/en-us/ef/core/saving/basic) · [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core) · [Bloque III, tema 5, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#84-consultas-transacciones-y-migraciones).

## Pregunta 77 · D

`DbContext` representa una sesión de trabajo con la base de datos. El mismo contexto puede cargar entidades, registrar sus cambios y guardarlos como una unidad de trabajo. [Microsoft Learn, ciclo de vida de DbContext](https://learn.microsoft.com/en-us/ef/core/dbcontext-configuration/) · [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core).

## Pregunta 78 · A

`IHostedService` establece el contrato de un servicio administrado por el host .NET. `StartAsync` y `StopAsync` se invocan como parte de su ciclo de vida. [Microsoft Learn, servicios hospedados en ASP.NET Core](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/host/hosted-services) · [Bloque III, tema 5, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#72-host-capas-e-inyección-de-dependencias) · [Bloque III, tema 5, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#73-middleware-alojamiento-y-configuración).

## Pregunta 79 · D

`META-INF/persistence.xml` declara una o más unidades de persistencia, con su nombre y su configuración. La unidad agrupa las clases gestionadas y los recursos que utiliza JPA. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 80 · A

El contenedor Servlet llama a `init` al inicializar la instancia antes de ponerla en servicio. Posteriormente `service` atiende las peticiones. [Jakarta Servlet 6.0](https://jakarta.ee/specifications/servlet/6.0/) · [Bloque III, tema 5, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#41-servlet-filtros-y-sesiones).

## Pregunta 81 · A

Kestrel es el servidor HTTP multiplataforma de ASP.NET Core. Puede aceptar conexiones directamente o funcionar detrás de un proxy inverso. [Microsoft Learn, Kestrel](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/servers/kestrel) · [Bloque III, tema 5, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#73-middleware-alojamiento-y-configuración).

## Pregunta 82 · A

JDK 11 retiró los módulos de Java EE y CORBA incluidos hasta entonces en el JDK. Con los módulos de herramientas se retiraron `wsimport`, de JAX-WS, y `xjc`, de JAXB. [OpenJDK, JEP 320](https://openjdk.org/jeps/320) · [Bloque III, tema 5, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#12-herramientas-módulos-y-versiones) · [Bloque III, tema 5, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#23-api-empresariales).

## Pregunta 83 · B

JavaFX organiza su interfaz en un grafo de escena compuesto por nodos. FXML permite declarar la estructura de esos nodos y sus propiedades en XML. [OpenJFX, documentación de JavaFX](https://openjfx.io/) · [Bloque III, tema 5, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#45-desarrollo-de-interfaces-de-escritorio).

## Pregunta 84 · C

En Jakarta Persistence 3.1, `@ManyToOne` tiene `EAGER` como estrategia predeterminada. Se requiere cargar la asociación de forma anticipada, sin que eso obligue a usar una reunión SQL concreta. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#33-relaciones-carga-y-cascadas).

## Pregunta 85 · B

`HttpContext` agrupa la información de la petición HTTP activa, su respuesta y otros datos como el usuario autenticado. Cada petición tiene su propio contexto. [Microsoft Learn, HttpContext](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/http-context) · [Bloque III, tema 5, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#73-middleware-alojamiento-y-configuración) · [Bloque III, tema 5, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#93-apis-http-y-comunicación).

## Pregunta 86 · A

XAML permite declarar la jerarquía de controles y sus propiedades, estilos o enlaces de datos en WPF. El código C# puede complementar esa declaración con lógica. [Microsoft Learn, XAML en WPF](https://learn.microsoft.com/en-us/dotnet/desktop/wpf/xaml/) · [Bloque III, tema 5, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#94-windows-forms-wpf-y-net-maui).

## Pregunta 87 · A

JPQL consulta el modelo de entidades y sus atributos. El proveedor traduce la consulta al acceso a las tablas y columnas que corresponden al mapeo. [Jakarta Persistence 3.1](https://jakarta.ee/specifications/persistence/3.1/jakarta-persistence-spec-3.1) · [Bloque III, tema 5, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#34-entitymanager-estados-y-consultas).

## Pregunta 88 · B

.NET 5 continuó la línea de .NET Core 3.1 bajo el nombre .NET y sin el calificativo «Core». Es el inicio de la numeración de la rama moderna con esa denominación. [Microsoft Learn, novedades de .NET 5](https://learn.microsoft.com/en-us/dotnet/core/whats-new/dotnet-5) · [Bloque III, tema 5, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#61-evolución-y-familias).

## Pregunta 89 · B

`AddTransient` registra un servicio que se construye de nuevo en cada resolución. Dos resoluciones dentro de una misma petición pueden recibir instancias diferentes. [Microsoft Learn, vidas útiles de servicios](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection#service-lifetimes) · [Bloque III, tema 5, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#72-host-capas-e-inyección-de-dependencias).

## Pregunta 90 · D

Jakarta Pages (JSP) permite definir páginas dinámicas del servidor. El contenedor traduce la página a una clase servlet y la compila para atender las peticiones. [Eclipse Foundation, Jakarta Pages](https://jakarta.ee/specifications/pages/) · [Bloque III, tema 5, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#42-jsp-jstl-y-expression-language).

## Pregunta 91 · B

Swing incluye componentes gráficos como `JFrame` para ventanas y `JButton` para botones. Estas clases pertenecen al paquete `javax.swing`. [Java SE 17, Swing](https://docs.oracle.com/en/java/javase/17/docs/api/java.desktop/javax/swing/package-summary.html) · [Bloque III, tema 5, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#45-desarrollo-de-interfaces-de-escritorio).

## Pregunta 92 · D

`Include` indica a EF Core que cargue datos relacionados como parte de la consulta. En este caso, la navegación seleccionada es `Lineas` de cada pedido. [Microsoft Learn, carga anticipada en EF Core](https://learn.microsoft.com/en-us/ef/core/querying/related-data/eager) · [Bloque III, tema 5, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#83-entidades-configuración-y-relaciones) · [Bloque III, tema 5, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#84-consultas-transacciones-y-migraciones).

## Pregunta 93 · A

El Core Profile de Jakarta EE 10 ofrece un conjunto reducido centrado en CDI Lite, REST y tecnologías JSON. Servlet no forma parte de los requisitos de ese perfil. [Jakarta EE Core Profile 10](https://jakarta.ee/specifications/coreprofile/10/) · [Bloque III, tema 5, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#21-evolución-perfiles-e-implementaciones).

## Pregunta 94 · C

En Model First de EF clásico se diseña primero el modelo conceptual en el diseñador visual. A partir de él, las herramientas generan el esquema de base de datos. [Microsoft Learn, Model First en EF6](https://learn.microsoft.com/en-us/ef/ef6/modeling/designer/workflows/model-first) · [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core).

## Pregunta 95 · C

`Select` aplica una transformación a cada elemento de la secuencia. La expresión del ejemplo proyecta cada empleado a su nombre. [Microsoft Learn, operadores de LINQ](https://learn.microsoft.com/en-us/dotnet/csharp/linq/standard-query-operators/) · [Bloque III, tema 5, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#66-colecciones-linq-y-bibliotecas).

## Pregunta 96 · C

`SemaphoreSlim` limita cuántas operaciones pueden entrar simultáneamente en una región dentro de un proceso. También admite esperas asíncronas con `WaitAsync`. [Microsoft Learn, SemaphoreSlim](https://learn.microsoft.com/en-us/dotnet/api/system.threading.semaphoreslim) · [Bloque III, tema 5, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#67-delegados-eventos-y-concurrencia).

## Pregunta 97 · B

Apache Tomcat implementa Servlet y distintas especificaciones web de Jakarta. Su alcance es el de un contenedor web y no cubre por sí solo todos los requisitos de Jakarta EE Platform. [Apache Tomcat, especificaciones implementadas](https://tomcat.apache.org/whichversion.html) · [Bloque III, tema 5, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#21-evolución-perfiles-e-implementaciones) · [Bloque III, tema 5, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#22-capas-y-contenedores).

## Pregunta 98 · D

ASP.NET Core Module (ANCM) integra las aplicaciones ASP.NET Core con IIS. Gestiona la relación entre el proceso de IIS y la aplicación según el modelo de alojamiento configurado. [Microsoft Learn, ASP.NET Core Module](https://learn.microsoft.com/en-us/aspnet/core/host-and-deploy/aspnet-core-module) · [Bloque III, tema 5, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#73-middleware-alojamiento-y-configuración).

## Pregunta 99 · B

Facelets es el sistema de declaración de vistas usado en Jakarta Faces. Sus plantillas XHTML combinan componentes de interfaz, expresiones y composición de vistas. [Jakarta Faces 4.0](https://jakarta.ee/specifications/faces/4.0/) · [Bloque III, tema 5, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#43-jakarta-faces-jsf).

## Pregunta 100 · D

`HasKey` declara la propiedad o el conjunto de propiedades que forman la clave primaria de una entidad mediante Fluent API. Se aplica al configurar el modelo de EF Core. [Microsoft Learn, claves de EF Core](https://learn.microsoft.com/en-us/ef/core/modeling/keys) · [Bloque III, tema 5, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#83-entidades-configuración-y-relaciones).

## Pregunta 101 · B

Hibernate, Entity Framework y otros ORM vinculan clases con estructuras relacionales; Ruby Hibernation no es un ORM de los enumerados. [Bloque III, tema 5, § 3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#3-persistencia-y-transacciones-en-java) · [INAP · 2021-11-06 · pregunta 33](../../examenes/tai-l-2021.json).

## Pregunta 102 · B

NuGet administra dependencias y paquetes de .NET. [Bloque III, tema 5, § 6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#6-plataforma-net-y-lenguajes) · [INAP · 2021-11-06 · pregunta 47](../../examenes/tai-l-2021.json).

## Pregunta 103 · B

StAX es una API de procesamiento XML por flujo de eventos en Java, a diferencia de un parser DOM que construye un árbol. [Bloque III, tema 5, § 2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#2-arquitectura-java-ee-y-jakarta-ee) · [INAP · 2021-11-06 · pregunta 48](../../examenes/tai-l-2021.json).

## Pregunta 104 · C

PreparedStatement representa una sentencia parametrizada que puede reutilizarse con distintos valores. [Bloque III, tema 5, § 3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#3-persistencia-y-transacciones-en-java) · [INAP · 2021-11-06 · reserva 3](../../examenes/tai-l-2021.json).

## Pregunta 105 · B

JDBC tipo 3 utiliza middleware y protocolo de red para traducir las peticiones de la aplicación al gestor. [Bloque III, tema 5, § 3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#3-persistencia-y-transacciones-en-java) · [INAP · 2023-09-17 · pregunta 41](../../examenes/tai-l-2023.json).

## Pregunta 106 · D

Log4j, HttpClient y Commons IO son proyectos de Apache. Mockete no corresponde a una de esas bibliotecas. [Bloque III, tema 5, § 2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#2-arquitectura-java-ee-y-jakarta-ee) · [INAP · 2023-09-17 · pregunta 47](../../examenes/tai-l-2023.json).

## Pregunta 107 · B

.NET moderno es una plataforma de código abierto; no se limita al antiguo .NET Framework. [Bloque III, tema 5, § 6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#6-plataforma-net-y-lenguajes) · [INAP · 2023-09-17 · pregunta 48](../../examenes/tai-l-2023.json).

## Pregunta 108 · A

.NET MAUI permite desarrollar aplicaciones nativas para móviles y escritorio mediante C# y XAML. [Bloque III, tema 5, § 9](../../bloque-03-desarrollo-de-sistemas/tema-05.md#9-interfaces-y-servicios-net) · [INAP · 2024-12-14 · pregunta 43](../../examenes/tai-l-2024-a.json).

## Pregunta 109 · A

Razor combina HTML y sintaxis C# para generar vistas o páginas dinámicas de ASP.NET Core. [Bloque III, tema 5, § 9](../../bloque-03-desarrollo-de-sistemas/tema-05.md#9-interfaces-y-servicios-net) · [INAP · 2024-12-14 · pregunta 44](../../examenes/tai-l-2024-a.json).

## Pregunta 110 · C

En el mapeo relacional habitual de JPA, una entidad se asigna a una tabla y cada instancia a una fila, con excepciones de mapeo. [Bloque III, tema 5, § 3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#3-persistencia-y-transacciones-en-java) · [INAP · 2024-12-14 · pregunta 45](../../examenes/tai-l-2024-a.json).

## Pregunta 111 · C

SwiftUI es el framework declarativo de interfaces de Apple, compatible con distintos sistemas de su ecosistema. [Bloque III, tema 5, § 9](../../bloque-03-desarrollo-de-sistemas/tema-05.md#9-interfaces-y-servicios-net) · [INAP · 2024-12-14 · reserva 5](../../examenes/tai-l-2024-a.json).

## Pregunta 112 · C

El compilador JIT de la JVM traduce bytecode Java a código máquina durante la ejecución; el recolector de basura gestiona memoria. [Bloque III, tema 5, § 1.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#11-ediciones-y-entorno-de-ejecución) · [INAP · 2026-05-23 · pregunta 47](../../examenes/tai-l-2026-a.json).

## Pregunta 113 · C

El CLR es el entorno de ejecución administrado de .NET y gestiona excepciones, memoria y recolección de basura. [Bloque III, tema 5, § 6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#6-plataforma-net-y-lenguajes) · [INAP · 2026-05-23 · pregunta 48](../../examenes/tai-l-2026-a.json).

## Pregunta 114 · A

Los principales lenguajes .NET son C#, F# y Visual Basic, que se ejecutan sobre la plataforma común. [Bloque III, tema 5, § 6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#6-plataforma-net-y-lenguajes) · [INAP · 2026-07-24 · pregunta 45](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 115 · C

Jakarta Persistence (JPA) y Entity Framework Core son tecnologías homólogas para persistencia y mapeo objeto-relacional. [Bloque III, tema 5, § 11](../../bloque-03-desarrollo-de-sistemas/tema-05.md#11-correspondencias-entre-plataformas) · [INAP · 2026-07-24 · pregunta 46](../../examenes/tai-l-2026-extraordinario.json).
