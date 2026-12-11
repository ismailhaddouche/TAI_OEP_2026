# Supuesto 3. Desarrollo de una aplicación para tramitar solicitudes de ayuda

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El equipo de desarrollo de un organismo de la Administración General del Estado recibe el encargo de crear una aplicación interna de gestión de ayudas. Los gestores consultan las solicitudes de su unidad, modifican los importes autorizados y exportan los registros. La aplicación debe detectar modificaciones concurrentes. Se utiliza .NET 8, C# 12, ASP.NET Core 8, EF Core 8 y SQL Server 2022. Los ejemplos son independientes salvo que compartan expresamente los datos iniciales.

### Modelo de clases y datos

```mermaid
---
config:
  theme: base
  layout: dagre
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    tertiaryColor: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
    classText: '#000000'
  class:
    htmlLabels: false
    padding: 12
    dividerMargin: 6
    nodeSpacing: 18
    rankSpacing: 26
    diagramPadding: 12
    useMaxWidth: true
---
classDiagram
    direction TB
    class SolicitudesController
    class ServicioAyudas
    class ICalculador {
        <<interface>>
        +Calcular(int importe) int
    }
    class Calculador
    class AyudasContext
    SolicitudesController --> ServicioAyudas : utiliza
    ServicioAyudas --> ICalculador
    ServicioAyudas --> AyudasContext : persiste
    ICalculador <|.. Calculador
```

El exportador genera un fichero de 256 registros consecutivos de 32 bytes, sin cabecera ni relleno. El historial de edición permite deshacer primero la operación más reciente.

Cada solicitud tiene una clave primaria `id` y una clave foránea obligatoria `unidad_id` que referencia `unidad.id`. Los importes son enteros en euros. La unidad 1 tiene las solicitudes abiertas 101 (20 €) y 102 (30 €), y la cerrada 103 (20 €). La unidad 2 tiene la abierta 104 (40 €) y la cerrada 105 (10 €). L2 usa estos cinco registros en memoria.

El contenedor registra `ICalculador` por petición con `AddScoped` y configura `AyudasContext` para SQL Server. En E2 se usa un contexto nuevo con seguimiento predeterminado. La propiedad `Version` es un token de concurrencia mapeado a `rowversion`. Si otra sesión modifica la fila después de la lectura, SQL Server cambia ese valor y EF Core conserva el original. En R1 la petición supera los controles de acceso al recurso y el servicio devuelve `null` si la solicitud no existe. R2 delega la validación del importe y el control sobre la solicitud concreta.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Qué imprime C1?

```csharp
int n = 11;
Console.WriteLine($"{n / 3} {n % 3}");
```

- A) `2 3`.
- B) `3 3`.
- C) `2 2`.
- D) `3 2`.

### 2.2. Pregunta 2

¿Cuál es el tamaño del fichero de registros binarios descrito en el enunciado?

- A) 8 kB exactamente.
- B) 16 KiB.
- C) 128 KiB.
- D) 8 KiB.

### 2.3. Pregunta 3

¿Qué imprime C2?

```csharp
int? cantidad = null;
int total = (cantidad ?? 5) + 2;
Console.WriteLine(total);
```

- A) `5`.
- B) `7`.
- C) `0`.
- D) `null`.

### 2.4. Pregunta 4

¿Qué imprime C3?

```csharp
class Base
{
    public string Nombre() => "base";
}

class Derivada : Base
{
    public new string Nombre() => "derivada";
}
```

```csharp
Derivada d = new Derivada();
Base b = d;
Console.WriteLine($"{b.Nombre()} {d.Nombre()}");
```

- A) `base derivada`.
- B) `derivada derivada`.
- C) No compila.
- D) `base base`.

### 2.5. Pregunta 5

¿Qué secuencia devuelve L1 al materializarse?

```csharp
var datos = new List<int> { 1, 2, 3, 4, 5 };

var consulta = datos
    .Where(x => x % 2 == 0)
    .Select(x => x * 2);

datos.Add(6);
int[] resultado = consulta.ToArray();
```

- A) `[4, 8]`.
- B) `[4, 8, 10, 12]`.
- C) `[4, 8, 12]`.
- D) `[2, 4, 6]`.

### 2.6. Pregunta 6

¿Qué estructura abstracta permite extraer primero el elemento insertado más recientemente en el historial de deshacer?

- A) Cola FIFO.
- B) Pila LIFO.
- C) Cola de prioridad ordenada por fecha ascendente.
- D) Lista ordenada por identificador ascendente.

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

Si ambas tareas de A1 finalizan correctamente, ¿qué valor devuelve el método?

```csharp
static async Task<int> CalcularAsync()
{
    Task<int> a = Task.FromResult(5);
    Task<int> b = Task.FromResult(6);
    int[] resultados = await Task.WhenAll(a, b);
    return resultados.Sum();
}
```

- A) `30`.
- B) `5`.
- C) `11`.
- D) `6`.

### 2.9. Pregunta 9

El controlador delega el cálculo en `ServicioAyudas`. Según el diagrama, ¿qué tipo debe recibir el constructor del servicio para permitir cambiar la implementación sin modificar el controlador?

- A) `Calculador`.
- B) `ICalculador`.
- C) `AyudasContext`.
- D) `SolicitudesController`.

### 2.10. Pregunta 10

Según el diagrama, `ServicioAyudas` accede a los datos mediante `AyudasContext`. Si necesita ejecutar dos consultas de EF Core simultáneamente dentro de la misma petición, ¿cómo debe organizar el uso de `DbContext`?

- A) Una única instancia de `AyudasContext` compartida por dos tareas con `Task.WhenAll`.
- B) Una única instancia de `AyudasContext` y `AsNoTracking()` en las dos consultas.
- C) Una instancia independiente de `AyudasContext` por consulta, por ejemplo creada con una factoría de contextos.
- D) Registrar `AyudasContext` como singleton para compartirlo entre todas las peticiones.

### 2.11. Pregunta 11

¿Qué comando del SDK de .NET compila el proyecto sin iniciarlo ni publicarlo?

- A) `dotnet build`.
- B) `dotnet run`.
- C) `dotnet restore`.
- D) `dotnet new`.

### 2.12. Pregunta 12

En E1, ¿qué efecto tiene AsNoTracking sobre las entidades devueltas por esa consulta?

```csharp
var abiertas = await db.Solicitudes
    .AsNoTracking()
    .Where(s => s.Estado == "ABIERTO")
    .ToListAsync();
```

- A) Se insertan automáticamente al invocar SaveChanges.
- B) Se eliminan del SGBD al terminar la petición.
- C) No quedan registradas para seguimiento de cambios por el contexto.
- D) Se convierten en entidades de solo lectura a nivel de base de datos.

### 2.13. Pregunta 13

En E2, si se cambia Importe en una entidad obtenida con seguimiento y se llama a SaveChangesAsync, ¿qué sucede si no hay errores?

```csharp
var solicitud = await db.Solicitudes
    .SingleAsync(s => s.Id == 101);

solicitud.Importe = 25;
await db.SaveChangesAsync();
```

- A) EF Core persiste la modificación detectada.
- B) Es obligatorio invocar Add para actualizar la entidad.
- C) Se crea automáticamente otra tabla.
- D) La modificación solo afecta a la memoria en todos los casos.

### 2.14. Pregunta 14

Si otra sesión actualiza la fila de E2 tras la lectura y modifica su rowversion, ¿qué excepción debe gestionar la aplicación si la actualización no afecta a ninguna fila por el token de concurrencia?

Usa el fragmento E2 de la pregunta 13.

- A) `NullReferenceException`.
- B) `FormatException`.
- C) `DbUpdateConcurrencyException`.
- D) `IndexOutOfRangeException`.

### 2.15. Pregunta 15

Al añadir `CalculadorAlternativo` para sustituir a `Calculador`, ¿qué relación UML debe tener con `ICalculador` para que `ServicioAyudas` siga usando el mismo contrato?

- A) Composición: `ICalculador` contiene y controla el ciclo de vida de `CalculadorAlternativo`.
- B) Asociación bidireccional: `ICalculador` y `CalculadorAlternativo` deben mantener referencias mutuas.
- C) Realización: `CalculadorAlternativo` implementa `ICalculador`.
- D) Herencia de clases: `ICalculador` extiende `CalculadorAlternativo`.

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
- B) 400.
- C) 204.
- D) 404.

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

- A) Se ejecuta la acción porque el rol ADMIN sustituye al rol exigido.
- B) Se ejecuta la acción y se comprueba GESTOR después de modificar la solicitud.
- C) Se ejecuta la acción porque basta con que la identidad esté autenticada.
- D) No se ejecuta la acción porque la identidad no satisface el requisito de rol.

### 2.19. Pregunta 19

¿Qué efecto tiene utilizar FromSqlInterpolated con un valor externo en S1, tal como está escrito?

```csharp
var registros = await db.Solicitudes
    .FromSqlInterpolated(
        $"SELECT * FROM solicitud WHERE unidad_id = {unidad}")
    .ToListAsync();
```

- A) El valor se transmite como parámetro SQL, no como fragmento de sintaxis.
- B) El valor se concatena como código SQL sin separación.
- C) Se eliminan todas las comprobaciones de autorización.
- D) La consulta pasa a ser necesariamente un procedimiento almacenado.

### 2.20. Pregunta 20

El proyecto ya tiene las pruebas xUnit de `Calculador`. ¿Qué comando del SDK las compila, si hace falta, y las ejecuta?

- A) `dotnet build`.
- B) `dotnet restore`.
- C) `dotnet format`.
- D) `dotnet test`.
