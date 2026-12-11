# Supuesto 12. Desarrollo de una aplicación para gestionar documentos y controlar sus versiones

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado necesita una aplicación para custodiar documentos internos, conservar sus versiones y publicar las autorizadas. Una interfaz web permite gestionar el catálogo y un sistema heredado consulta los documentos mediante servicios web. C# 12, .NET 8, ASP.NET Core y EF Core 8 gestionan los metadatos sobre SQL Server 2022; el intercambio utiliza JSON, XML, XPath 1.0, XSLT 1.0 y SOAP 1.2. Las preguntas parten de los datos iniciales; los programas de consola se ejecutan por separado.

### Arquitectura de integración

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
    WEB["Navegador"] -->|"JSON"| API["API HTTP"]
    EXT["Sistema heredado"] -->|"XML"| SOAP["Adaptador SOAP"]
    API --> LOG["Capa de negocio"]
    SOAP --> LOG
    LOG --> REP["Repositorio de metadatos"]
    REP --> DB[("SQL Server")]
    LOG -->|"Contenido"| BIN[("Almacén de archivos")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class LOG principal;
    class API,SOAP,REP categoria;
    class WEB,EXT,DB,BIN detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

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

¿Qué resultado imprime el programa P1?

```csharp
using System;

public class Programa
{
    public static void Main()
    {
        int?[] paginas = { 4, null, 6 };
        int total = 0;

        foreach (int? valor in paginas)
        {
            total += valor ?? 0;
        }

        Console.WriteLine(total);
    }
}
```

- A) 6
- B) 8
- C) 10
- D) 12

### 2.3. Pregunta 3

En el programa P1 se quiere permitir que `total` represente tanto un número entero como la ausencia de valor. ¿Qué tipo C# debe declararse para ese propósito?

Usa el programa P1 de la pregunta 2.

- A) `int?`.
- B) `int`.
- C) `double`.
- D) `string`.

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

¿Qué filas y numeraciones devuelve Q1, en el orden indicado?

```sql
SELECT id,
       ROW_NUMBER() OVER (
           PARTITION BY documento_id
           ORDER BY numero DESC
       ) AS posicion
FROM dbo.version_documento
ORDER BY documento_id, posicion;
```

- A) (12,1), (11,2), (21,1).
- B) (12,1), (11,2), (21,3).
- C) (11,1), (12,1), (21,1).
- D) (11,1), (12,2), (21,1).

### 2.8. Pregunta 8

¿Qué devuelve Q2?

```sql
SELECT SUM(tamano_kib) AS total
FROM dbo.version_documento
WHERE estado = 'PUBLICADA';
```

- A) 320
- B) 250
- C) 270
- D) 420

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

¿Cuál es el resultado de la expresión XPath 1.0 count(/catalogo/documento/version) sobre X1?

Usa el documento X1 de la pregunta 11.

- A) 4
- B) 2
- C) 3
- D) 1

### 2.13. Pregunta 13

Para validar el atributo XML `numero`, obligatorio y estrictamente positivo, ¿qué declaración de XML Schema 1.0 es adecuada?

- A) `<xs:attribute name="numero" type="xs:nonNegativeInteger" use="required"/>`
- B) `<xs:attribute name="numero" type="xs:positiveInteger" use="required"/>`
- C) `<xs:attribute name="numero" type="xs:positiveInteger" use="optional"/>`
- D) `<xs:attribute name="numero" type="xs:integer" use="required"/>`

### 2.14. Pregunta 14

¿Qué resultado produce la transformación XSLT 1.0 X2 sobre X1, sin considerar espacios de serialización?

Aplica X2 al documento X1 de la pregunta 11.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform">
  <xsl:output method="xml" omit-xml-declaration="yes"/>
  <xsl:template match="/">
    <titulos>
      <xsl:for-each select="/catalogo/documento">
        <titulo>
          <xsl:value-of select="titulo"/>
        </titulo>
      </xsl:for-each>
    </titulos>
  </xsl:template>
</xsl:stylesheet>
```

- A) `<titulos><titulo>Informe anual</titulo></titulos>`
- B) `<titulos><titulo>Manual</titulo><titulo>Informe anual</titulo></titulos>`
- C) `<titulos>2</titulos>`
- D) `<catalogo/>`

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

En el mensaje SOAP S1, ¿qué elemento contiene la operación de aplicación ObtenerDocumento?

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

- A) soap:Body.
- B) soap:Header.
- C) soap:Fault.
- D) soap:Envelope directamente, sin contenedor.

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
