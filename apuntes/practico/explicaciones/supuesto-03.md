# Anexo explicativo de supuestos · Supuesto 3. Desarrollo de una aplicación para tramitar solicitudes de ayuda

[Enunciado y cuestionario](../supuesto-03-enunciado.md) · [Solucionario](../supuesto-03-solucion.md)

## Pregunta 1 · D

El operador `%` calcula el resto. Al dividir 11 entre 3, el cociente entero es 3 y sobran 2 unidades. [Bloque III, tema 2, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-02.md#31-operadores-aritméticos-y-asignación).

## Pregunta 2 · D

Sin cabecera ni relleno, 256 registros por 32 bytes suman 8192 bytes. Con 1024 bytes por KiB, el fichero ocupa 8 KiB. [Bloque II, tema 1, § 2.2](../../bloque-02-tecnologia-basica/tema-01.md#22-unidades-de-información).

## Pregunta 3 · B

La expresión `importe ?? 5` devuelve el valor de `importe` si existe y aplica 5 cuando el entero anulable contiene `null`. [Bloque III, tema 5, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#64-características-de-c).

## Pregunta 4 · A

NuGet es el gestor de paquetes de .NET. El proyecto declara las dependencias y las restaura desde los orígenes NuGet configurados. [Bloque III, tema 5, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#63-sdk-y-herramientas).

## Pregunta 5 · D

El filtro `Where` comprueba la paridad de los valores originales. `Select` duplica los seleccionados y `ToArray()` materializa el resultado en un array. [Bloque III, tema 5, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#66-colecciones-linq-y-bibliotecas).

## Pregunta 6 · B

La pila LIFO extrae primero el último elemento insertado, que representa la operación más reciente del historial. [Bloque II, tema 3, § 1.5](../../bloque-02-tecnologia-basica/tema-03.md#15-pilas).

## Pregunta 7 · A

L2 descarta las cerradas 103 y 105. Para la unidad 1 suma 20 y 30, y para la unidad 2 conserva 40. `OrderBy` ordena los grupos por unidad. [Bloque III, tema 5, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-05.md#66-colecciones-linq-y-bibliotecas).

## Pregunta 8 · C

Al esperar `Task.WhenAll(a, b)`, se obtiene el array con ambos resultados una vez terminadas las tareas. `Sum()` calcula el entero que devuelve el método. [Bloque III, tema 5, § 6.7](../../bloque-03-desarrollo-de-sistemas/tema-05.md#67-delegados-eventos-y-concurrencia).

## Pregunta 9 · B

El constructor del servicio depende del contrato `ICalculador`. Al cambiar su registro, el contenedor proporciona `CalculadorAlternativo` al mismo consumidor por petición. [Bloque III, tema 5, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#72-host-capas-e-inyección-de-dependencias).

## Pregunta 10 · C

Una instancia de `DbContext` no admite operaciones simultáneas. Si las consultas se ejecutan en paralelo, cada una debe usar su propia instancia. [Bloque III, tema 5, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#72-host-capas-e-inyección-de-dependencias).

## Pregunta 11 · A

Dapper añade métodos de extensión a la conexión y mapea resultados SQL a objetos C#. El equipo mantiene el control del texto de las consultas. [Bloque III, tema 5, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#81-adonet).

## Pregunta 12 · C

`AsNoTracking()` excluye los resultados del seguimiento. El filtro conserva las abiertas y `ToListAsync()` materializa las entidades de forma asíncrona. [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core).

## Pregunta 13 · A

La entidad leída está en seguimiento. Al detectar el nuevo importe, `SaveChangesAsync()` emite una actualización de la fila existente. [Bloque III, tema 5, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#82-entity-framework-y-ef-core).

## Pregunta 14 · C

El `UPDATE` de la otra sesión cambia `rowversion` aunque conserve el importe. E2 intenta guardar con el token que leyó originalmente, por lo que su actualización afecta a cero filas y EF Core lanza `DbUpdateConcurrencyException`. [Bloque III, tema 5, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#83-entidades-configuración-y-relaciones).

## Pregunta 15 · D

Una realización vincula una clase concreta con la interfaz que implementa. `CalculadorAlternativo` debe realizar `ICalculador` para ser sustituible. [Bloque III, tema 4, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#66-generalización-y-realización).

## Pregunta 16 · C

ASP.NET Core combina la ruta de controlador `api/solicitudes` con `{id:int}` del método GET. El identificador 103 satisface la restricción entera. [Bloque III, tema 5, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#93-apis-http-y-comunicación).

## Pregunta 17 · B

El segmento `abc` no cumple la restricción `int` y la selección de rutas descarta ese endpoint. Sin otra coincidencia, se devuelve 404. [Bloque III, tema 5, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#93-apis-http-y-comunicación).

## Pregunta 18 · C

La directiva de la acción exige pertenecer a GESTOR. La identidad autenticada carece de ese rol y la autorización detiene la solicitud antes de llamar al servicio. [Bloque III, tema 5, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#101-identidad-autenticación-y-autorización).

## Pregunta 19 · A

EF Core extrae `unidad` de la cadena interpolada y la vincula como valor de un parámetro de la sentencia. El texto y el dato viajan separados. [Bloque III, tema 5, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#84-consultas-transacciones-y-migraciones).

## Pregunta 20 · B

`LogInformation` selecciona el nivel información. La plantilla contiene el marcador `SolicitudId` y el argumento `id` aporta su valor al registro estructurado. [Bloque III, tema 5, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#73-middleware-alojamiento-y-configuración).
