# Supuesto 3. Desarrollo de una aplicación para tramitar solicitudes de ayuda

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El equipo de desarrollo de un organismo de la Administración General del Estado recibe el encargo de crear una aplicación interna de gestión de ayudas. Los gestores consultan las solicitudes de su unidad, modifican los importes autorizados y exportan los registros. La aplicación debe detectar modificaciones concurrentes. Se utiliza .NET 8, C# 12, ASP.NET Core 8, EF Core 8 y SQL Server 2022. Los ejemplos son independientes salvo que compartan expresamente los datos iniciales.

### Modelo de clases y datos

![Modelo de clases de la aplicación de ayudas](./diagramas/supuesto-03-clases-ayudas.svg)

El exportador genera un fichero de 256 registros consecutivos de 32 bytes, sin cabecera ni relleno. El historial de edición permite deshacer primero la operación más reciente.

Cada solicitud tiene una clave primaria `id` y una clave foránea obligatoria `unidad_id` que referencia `unidad.id`. Los importes son enteros en euros. La unidad 1 tiene las solicitudes abiertas 101 (20 €) y 102 (30 €), y la cerrada 103 (20 €). La unidad 2 tiene la abierta 104 (40 €) y la cerrada 105 (10 €). L2 usa estos cinco registros en memoria.

El contenedor registra el contrato de cálculo con ciclo de vida por petición y configura `AyudasContext` para SQL Server. En E2 se usa un contexto nuevo con seguimiento predeterminado. La propiedad `Version` es un token de concurrencia mapeado a `rowversion`. En R1 la petición supera los controles de acceso al recurso y el servicio devuelve `null` si la solicitud no existe. R2 delega la validación del importe y el control sobre la solicitud concreta.

## 2. Cuestionario

### 2.1. Pregunta 1

Se declara `int importe = 11;`. ¿Qué expresión C# calcula el resto de dividir dicho importe entre tres partidas?

- A) `importe / 3.0`
- B) `importe / 3`
- C) `importe & 3`
- D) `importe % 3`

### 2.2. Pregunta 2

¿Cuál es el tamaño del fichero de registros binarios descrito en el enunciado?

- A) 8 kB exactamente.
- B) 16 KiB.
- C) 128 KiB.
- D) 8 KiB.

### 2.3. Pregunta 3

Se dispone de `int? importe`, cuyo valor puede ser nulo. ¿Qué expresión C# de tipo `int` conserva el importe cuando existe y utiliza 5 en caso contrario?

- A) `importe ??= null`
- B) `importe ?? 5`
- C) `importe?.ToString() ?? "5"`
- D) `importe.GetValueOrDefault()`

### 2.4. Pregunta 4

Para gestionar las dependencias externas del proyecto .NET y obtenerlas de repositorios de paquetes, ¿qué gestor corresponde a ese ecosistema?

- A) NuGet.
- B) Maven.
- C) npm.
- D) Composer.

### 2.5. Pregunta 5

Con `datos` de tipo `List<int>`, ¿qué expresión LINQ materializa en un array únicamente los valores pares multiplicados por dos?

- A) `datos.Where(x => x % 2 != 0).Select(x => x * 2).ToArray()`
- B) `datos.Select(x => x * 2).Where(x => x % 2 == 0).ToArray()`
- C) `datos.Where(x => x % 2 == 0).Select(x => x * 2).ToList()`
- D) `datos.Where(x => x % 2 == 0).Select(x => x * 2).ToArray()`

### 2.6. Pregunta 6

¿Qué estructura abstracta permite extraer primero el elemento insertado más recientemente en el historial de deshacer?

- A) Cola FIFO.
- B) Pila LIFO.
- C) Cola de prioridad ascendente.
- D) Conjunto hash.

### 2.7. Pregunta 7

Según los datos de partida, ¿qué resultado devuelve L2?

```csharp
var totales = solicitudes
    .Where(s => s.Estado == "ABIERTO")
    .GroupBy(s => s.UnidadId)
    .Select(g => new
    {
        Unidad = g.Key,
        Total = g.Sum(s => s.Importe)
    })
    .OrderBy(x => x.Unidad)
    .ToList();
```

- A) `(1, 50), (2, 40)`.
- B) `(1, 50), (2, 50)`.
- C) `(1, 70), (2, 40)`.
- D) `(1, 2), (2, 1)`.

### 2.8. Pregunta 8

En un método `async Task<int>` se dispone de `Task<int> a` y `Task<int> b`. ¿Qué instrucción espera ambas tareas y devuelve la suma de sus resultados sin bloquear explícitamente el hilo?

- A) `return (await Task.WhenAny(a, b)).Sum();`
- B) `return await Task.WhenAll(a, b);`
- C) `return (await Task.WhenAll(a, b)).Sum();`
- D) `return Task.WaitAll(a, b).Sum();`

### 2.9. Pregunta 9

La nueva clase `CalculadorAlternativo` ya satisface el contrato de cálculo del diagrama. ¿Qué cambio permite utilizarla sin modificar el código del controlador ni el de `ServicioAyudas`?

- A) Registrar `CalculadorAlternativo` por su tipo concreto y conservar el registro anterior del contrato.
- B) Cambiar la implementación registrada para `ICalculador`, manteniendo su ciclo de vida.
- C) Cambiar el registro de `AyudasContext` a ciclo de vida transitorio y dejar el cálculo como estaba.
- D) Registrar el controlador como servicio de instancia única y conservar el mismo calculador.

### 2.10. Pregunta 10

Según el diagrama, `ServicioAyudas` accede a los datos mediante `AyudasContext`. Si necesita ejecutar dos consultas de EF Core simultáneamente dentro de la misma petición, ¿cómo debe organizar el uso de `DbContext`?

- A) Un contexto compartido entre ambas tareas.
- B) Un contexto común con `AsNoTracking()` en ambas consultas.
- C) Un contexto independiente para cada consulta concurrente.
- D) Un contexto único registrado como singleton.

### 2.11. Pregunta 11

Para un módulo de informes .NET que utiliza consultas SQL escritas a mano, se quiere un micro-ORM que mapee los resultados de `IDbConnection` a objetos C# mediante métodos de extensión. ¿Qué biblioteca se ajusta a ese objetivo?

- A) Dapper.
- B) Moq.
- C) AutoMapper.
- D) Serilog.

### 2.12. Pregunta 12

En un método asíncrono, con `db.Solicitudes` de tipo `DbSet<Solicitud>`, ¿qué expresión EF Core obtiene las solicitudes abiertas sin incorporarlas al seguimiento de cambios del contexto?

- A) `await db.Solicitudes.AsNoTracking().Where(s => s.Estado != "ABIERTO").ToListAsync()`
- B) `await db.Solicitudes.AsTracking().Where(s => s.Estado == "ABIERTO").ToListAsync()`
- C) `await db.Solicitudes.AsNoTracking().Where(s => s.Estado == "ABIERTO").ToListAsync()`
- D) `await db.Solicitudes.AsNoTracking().Where(s => s.Estado == "ABIERTO").CountAsync()`

### 2.13. Pregunta 13

En E2, si se cambia Importe en una entidad obtenida con seguimiento y se llama a SaveChangesAsync, ¿qué sucede si no hay errores?

```csharp
var solicitud = await db.Solicitudes
    .SingleAsync(s => s.Id == 101);

solicitud.Importe = 25;
await db.SaveChangesAsync();
```

- A) Se ejecuta la actualización de la entidad modificada.
- B) Se ejecuta una inserción de una entidad nueva.
- C) Se ejecuta la actualización solo si se llama a `Add`.
- D) No se envía la modificación a la base de datos.

### 2.14. Pregunta 14

Después de la lectura de E2 y antes de guardar, otra sesión ejecuta y confirma un `UPDATE` sobre la fila 101 que le asigna el mismo importe que ya tenía. ¿Qué sucede cuando E2 guarda sus cambios?

Usa el fragmento E2 de la pregunta 13.

- A) Guarda correctamente porque SQL Server conserva la versión cuando se asigna el mismo valor.
- B) Guarda correctamente porque EF Core vuelve a leer la última versión antes de actualizar la fila.
- C) Lanza `DbUpdateConcurrencyException` porque la versión original ya no coincide.
- D) Omite la actualización como innecesaria porque el importe anterior se mantuvo.

### 2.15. Pregunta 15

Al añadir `CalculadorAlternativo` para sustituir a `Calculador`, ¿qué relación UML debe tener con `ICalculador` para que `ServicioAyudas` siga usando el mismo contrato?

- A) Composición de `ICalculador`.
- B) Agregación de `ICalculador`.
- C) Generalización de una clase concreta.
- D) Realización de `ICalculador`.

### 2.16. Pregunta 16

¿Qué ruta relativa corresponde al recurso de R1 que consulta la solicitud 103?

```csharp
[ApiController]
[Route("api/solicitudes")]
public class SolicitudesController : ControllerBase
{
    [HttpGet("{id:int}")]
    public async Task<ActionResult<SolicitudDto>> Obtener(
        int id)
    {
        var dto = await servicio.BuscarAsync(id);

        if (dto is null)
        {
            return NotFound();
        }

        return Ok(dto);
    }
}
```

- A) `/solicitudes/api/103`.
- B) `/api/solicitudes?id=103`.
- C) `/api/solicitudes/103`.
- D) `/api/103/solicitudes`.

### 2.17. Pregunta 17

Una petición GET autorizada usa `/api/solicitudes/abc`. Con el fragmento R1 de la pregunta 16, sin otra ruta que coincida ni middleware que altere la respuesta, indique el estado HTTP resultante.

Usa el fragmento R1 de la pregunta 16.

- A) 200.
- B) 404.
- C) 204.
- D) 400.

### 2.18. Pregunta 18

Se invoca R2 con una identidad autenticada que tiene los roles CONSULTA y ADMIN, pero no GESTOR. No hay herencias entre roles ni otras directivas de autorización. ¿Qué ocurre antes de llamar a `ModificarAsync`?

```csharp
[HttpPut("{id:int}")]
[Authorize(Roles = "GESTOR")]
public async Task<IActionResult> Modificar(
    int id, ModificacionDto dto)
{
    await servicio.ModificarAsync(id, dto);
    return NoContent();
}
```

- A) La acción se ejecuta por disponer del rol ADMIN.
- B) La acción se ejecuta y se comprueba GESTOR al finalizar.
- C) La acción no se ejecuta por incumplir el requisito de rol.
- D) La acción se ejecuta por estar autenticado.

### 2.19. Pregunta 19

¿Qué efecto tiene utilizar FromSqlInterpolated con un valor externo en S1, tal como está escrito?

```csharp
var registros = await db.Solicitudes
    .FromSqlInterpolated(
        $"SELECT * FROM solicitud WHERE unidad_id = {unidad}")
    .ToListAsync();
```

- A) Se envía `unidad` como valor de un parámetro SQL.
- B) Se concatena `unidad` al texto de la sentencia SQL.
- C) Se envía `unidad` como nombre de una columna SQL.
- D) Se sustituye la consulta por un procedimiento almacenado.

### 2.20. Pregunta 20

Al autorizar una ayuda, el controlador debe registrar un evento de nivel información con el valor de `id` en la propiedad estructurada `SolicitudId`. Con `logger` de tipo `ILogger<SolicitudesController>` y los métodos de extensión de `Microsoft.Extensions.Logging` en ámbito, ¿qué instrucción cumple ambos requisitos?

- A) `logger.LogWarning("Solicitud {SolicitudId} autorizada", id);`
- B) `logger.LogInformation("Solicitud {SolicitudId} autorizada", id);`
- C) `logger.LogInformation($"Solicitud {id} autorizada");`
- D) `logger.LogInformation("Solicitud {0} autorizada", id);`
