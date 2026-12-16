# Supuesto 12. Desarrollo de una aplicación para gestionar documentos y controlar sus versiones

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado necesita una aplicación para custodiar documentos internos, conservar sus versiones y publicar las autorizadas. Una interfaz web permite gestionar el catálogo y un sistema heredado consulta los documentos mediante servicios web. C# 12, .NET 8, ASP.NET Core y EF Core 8 gestionan los metadatos sobre SQL Server 2022; el intercambio utiliza JSON, XML, XPath 1.0, XSLT 1.0 y SOAP 1.2. Las preguntas parten de los datos iniciales; los programas de consola se ejecutan por separado.

### Arquitectura de integración

![Arquitectura de integración documental](./diagramas/supuesto-12-arquitectura-documentos.svg)

Cada versión pertenece a un documento. `documento` y `version_documento` tienen `id` como clave primaria. `version_documento.documento_id` es una clave foránea obligatoria y el par `(documento_id, numero)` es único. Para el documento 1, Manual, la versión 1 (id 11) está publicada y ocupa 120 KiB; la versión 2 (id 12) está en borrador y ocupa 200 KiB. Para el documento 2, Informe anual, la versión 1 (id 21) está publicada y ocupa 150 KiB.

La tabla `auditoria` empieza vacía. Tiene una clave primaria `id` de tipo `int IDENTITY`, `version_id` como clave foránea entera y `operacion` de tipo `varchar(20)` no nulo. No hay otros disparadores ni procesos concurrentes.

### Operaciones de persistencia

Q3 se confirma correctamente y puede afectar a una versión ya `PUBLICADA`. El procedimiento `dbo.ListarVersiones` recibe un parámetro `@documento_id INT` y lista las versiones del documento por número. Se quiere añadir al repositorio un componente que conserve su interfaz, mida la duración de cada operación y delegue en el original. El repositorio y la capa de negocio se resuelven desde el contenedor de dependencias en cada petición.

El catálogo X1 no usa espacios de nombres de aplicación y se quiere validar que `numero` sea un entero positivo. El adaptador usa la vinculación SOAP 1.2 para WSDL 1.1. Las pruebas de persistencia usan un SQL Server aislado con los disparadores y restricciones reales del caso. Al procesar XML de terceros no se necesitan DTD ni entidades externas.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Qué componente de .NET ejecuta el código intermedio CIL y proporciona servicios como la gestión de memoria?

- A) CLR.
- B) CTS.
- C) CLS.
- D) CIL.

### 2.2. Pregunta 2

Para sumar el número de páginas de las versiones se recorre `int?[] paginas` en C#. Con `valor` de tipo `int?` y `total` de tipo `int`, ¿qué instrucción suma cero cuando el valor es nulo?

- A) `total += valor;`
- B) `total += valor.Value;`
- C) `total += valor ?? 0;`
- D) `total = valor ?? 0;`

### 2.3. Pregunta 3

Para implementar el cliente del adaptador SOAP en .NET 8 se necesitan las bibliotecas de `System.ServiceModel` y clases proxy generadas a partir del WSDL de un servicio. ¿Qué tecnología proporciona este modelo de cliente?

- A) WCF Client.
- B) gRPC for .NET.
- C) ASP.NET Core SignalR.
- D) ASP.NET Core MVC.

### 2.4. Pregunta 4

En P2, ¿qué valor imprime la llamada a Describir sobre la referencia de tipo Documento?

```csharp
using System;

public class Documento
{
    public virtual string Describir()
    {
        return "Documento";
    }
}

public class Informe : Documento
{
    public override string Describir()
    {
        return "Informe";
    }
}

public class Programa
{
    public static void Main()
    {
        Documento d = new Informe();
        Console.WriteLine(d.Describir());
    }
}
```

- A) null
- B) Se produce un error de compilación.
- C) Documento
- D) Informe

### 2.5. Pregunta 5

Si el sistema necesita envolver un repositorio existente para registrar el tiempo de cada operación, conservando su interfaz y delegando en el objeto original, ¿qué patrón se ajusta mejor?

- A) Factory Method.
- B) Singleton.
- C) Observer.
- D) Decorator.

### 2.6. Pregunta 6

Según el diagrama, una petición llega por la API HTTP o por el adaptador SOAP y termina consultando el repositorio. ¿Qué duración de EF Core permite compartir el contexto entre repositorio y servicio dentro de esa petición, sin compartirlo con otra?

- A) `Singleton`.
- B) `Transient`.
- C) Instancia estática compartida.
- D) `Scoped`.

### 2.7. Pregunta 7

En Transact-SQL, ¿qué expresión numera correlativamente las versiones de cada documento, comenzando por el número de versión más alto, sabiendo que `(documento_id, numero)` es único?

- A) `ROW_NUMBER() OVER (PARTITION BY documento_id ORDER BY numero DESC)`
- B) `ROW_NUMBER() OVER (ORDER BY numero DESC)`
- C) `ROW_NUMBER() OVER (PARTITION BY numero ORDER BY documento_id DESC)`
- D) `ROW_NUMBER() OVER (PARTITION BY documento_id ORDER BY numero ASC)`

### 2.8. Pregunta 8

¿Qué consulta Transact-SQL calcula la suma de tamaños de las versiones publicadas, utilizando `tamano_kib` y `estado` de `dbo.version_documento`?

- A) `SELECT AVG(tamano_kib) FROM dbo.version_documento WHERE estado = 'PUBLICADA';`
- B) `SELECT COUNT(tamano_kib) FROM dbo.version_documento WHERE estado = 'PUBLICADA';`
- C) `SELECT SUM(tamano_kib) FROM dbo.version_documento WHERE estado = 'PUBLICADA';`
- D) `SELECT SUM(tamano_kib) FROM dbo.version_documento WHERE estado <> 'PUBLICADA';`

### 2.9. Pregunta 9

Una vez creado el disparador en un lote separado, se ejecuta Q3 sobre los datos iniciales. ¿Cuántas filas se insertan en `auditoria`?

```sql
CREATE TRIGGER dbo.tr_version_auditoria
ON dbo.version_documento
AFTER UPDATE
AS
BEGIN
    SET NOCOUNT ON;

    INSERT INTO dbo.auditoria (version_id, operacion)
    SELECT id, 'UPDATE'
    FROM inserted;
END;
```

```sql
UPDATE dbo.version_documento
SET estado = 'PUBLICADA'
WHERE documento_id = 1;
```

- A) Una.
- B) Tres.
- C) Ninguna.
- D) Dos.

### 2.10. Pregunta 10

¿Qué instrucción de Transact-SQL ejecuta el procedimiento almacenado descrito en el apartado «Operaciones de persistencia» para el documento 2?

- A) `SELECT dbo.ListarVersiones(2);`
- B) `EXEC dbo.ListarVersiones @documento_id = 2;`
- C) `EXEC dbo.ListarVersiones @version_id = 2;`
- D) `CALL dbo.ListarVersiones(2);`

### 2.11. Pregunta 11

¿Qué selecciona la expresión XPath 1.0 /catalogo/documento[@id='2']/titulo aplicada al XML X1?

```xml
<?xml version="1.0" encoding="UTF-8"?>
<catalogo>
  <documento id="1">
    <titulo>Manual</titulo>
    <version numero="1"/>
    <version numero="2"/>
  </documento>
  <documento id="2">
    <titulo>Informe anual</titulo>
    <version numero="1"/>
  </documento>
</catalogo>
```

- A) El elemento titulo que contiene Informe anual.
- B) El atributo id con valor 2.
- C) Los dos elementos titulo.
- D) Ningún nodo.

### 2.12. Pregunta 12

Sobre el catálogo X1 de la pregunta 11, ¿qué expresión XPath 1.0 cuenta los elementos `version` pertenecientes exclusivamente al documento de identificador 2?

- A) `count(/catalogo/documento[id='2']/version)`
- B) `count(/catalogo/documento/version)`
- C) `count(/catalogo/documento[@id='2']/version)`
- D) `count(/catalogo/documento[@id='2']/@version)`

### 2.13. Pregunta 13

Para validar el atributo XML `numero`, obligatorio y estrictamente positivo, ¿qué declaración de XML Schema 1.0 es adecuada?

- A) `<xs:attribute name="numero" type="xs:nonNegativeInteger" use="required"/>`
- B) `<xs:attribute name="numero" type="xs:positiveInteger" use="required"/>`
- C) `<xs:attribute name="numero" type="xs:positiveInteger" use="optional"/>`
- D) `<xs:attribute name="numero" type="xs:integer" use="required"/>`

### 2.14. Pregunta 14

En una plantilla XSLT 1.0 cuyo nodo de contexto es un elemento `documento` de X1, ¿qué instrucción escribe el valor textual de su hijo `titulo` sin copiar el elemento XML?

- A) `<xsl:copy-of select="titulo"/>`
- B) `<xsl:value-of select="titulo"/>`
- C) `<xsl:value-of select="@titulo"/>`
- D) `<xsl:value-of select="/catalogo/titulo"/>`

### 2.15. Pregunta 15

El contrato de J1 exige que `publicado` sea booleano sin conversiones implícitas. Si el cliente cambia `true` por `"true"`, ¿cómo debe interpretar la API el nuevo valor al validar el documento?

```json
{
  "id": 2,
  "titulo": "Informe anual",
  "version": 1,
  "publicado": true
}
```

- A) Como un booleano con valor verdadero.
- B) Como un valor nulo.
- C) Como un número equivalente a 1.
- D) Como una cadena incompatible con el contrato.

### 2.16. Pregunta 16

Si el servicio que recibe S1 debe devolver un fallo SOAP 1.2, ¿dónde coloca `soap:Fault` para que se interprete como el error del mensaje?

```xml
<soap:Envelope
  xmlns:soap="http://www.w3.org/2003/05/soap-envelope"
  xmlns:doc="urn:ejemplo:documentos">
  <soap:Body>
    <doc:ObtenerDocumento>
      <doc:id>2</doc:id>
    </doc:ObtenerDocumento>
  </soap:Body>
</soap:Envelope>
```

- A) Como único elemento hijo de `soap:Body`.
- B) Como único elemento hijo de `soap:Header`.
- C) Dentro de `doc:ObtenerDocumento`, junto a `doc:id`.
- D) Como hijo directo de `soap:Envelope`, después de `soap:Body`.

### 2.17. Pregunta 17

Una página se digitaliza como imagen RGB de 24 bits con más de 256 colores. ¿Qué formato permite comprimirla conservando exactamente los valores de todos los píxeles?

- A) PNG.
- B) JPEG basal.
- C) GIF de 256 colores.
- D) WebP con compresión con pérdida.

### 2.18. Pregunta 18

Si una versión contiene un archivo de 150 KiB, ¿cuántos bytes hay que reservar para el contenido, sin metadatos ni relleno?

- A) 150 000.
- B) 153 600.
- C) 15 360.
- D) 1 228 800.

### 2.19. Pregunta 19

El equipo usa .NET y quiere iniciar en las pruebas una instancia desechable de SQL Server con sus restricciones y disparadores. ¿Qué biblioteca se ajusta a ese objetivo?

- A) Moq.
- B) FluentAssertions.
- C) Testcontainers for .NET.
- D) BenchmarkDotNet.

### 2.20. Pregunta 20

¿Qué medida reduce el riesgo de ataques XXE cuando se analiza XML de terceros y no se necesitan DTD ni entidades externas?

- A) Deshabilitar la validación del esquema, manteniendo las entidades externas.
- B) Permitir DTD externas y limitar la longitud de los nombres.
- C) Deshabilitar DTD y resolución de entidades externas.
- D) Limitar el tamaño del XML manteniendo la resolución de entidades externas.
