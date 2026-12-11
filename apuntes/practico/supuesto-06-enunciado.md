# Supuesto 6. Desarrollo de una aplicación para tramitar solicitudes electrónicas y emitir justificantes

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado necesita una aplicación web para que sus unidades presenten solicitudes de material, consulten su estado y obtengan justificantes. El servidor valida los datos, asigna cada solicitud a su unidad y registra las operaciones. Se utiliza HTML, CSS, JavaScript, TypeScript, PHP 8.3, PDO, XML Schema 1.0, XPath 1.0 y XSLT 1.0. Los ejemplos son independientes salvo indicación expresa.

### Modelo relacional y datos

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 12
    minEntityWidth: 105
    diagramPadding: 12
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    direction TB
    UNIDAD ||..o{ SOLICITUD : tramita
    SOLICITUD ||..o| JUSTIFICANTE : genera
    SOLICITUD ||..o{ AUDITORIA : registra
    UNIDAD {
        int id PK
    }
    SOLICITUD {
        int id PK
        int unidad_id FK
        string codigo
        string estado
    }
    JUSTIFICANTE {
        int id PK
        int solicitud_id FK, UK
    }
    AUDITORIA {
        int id PK
        int solicitud_id FK
        string evento
    }
```

La importación de líneas de material en CSV usa coma como delimitador, comillas dobles para campos con comas y una primera fila de cabecera. La línea de datos es `101,"Cable, adaptador",3`. Los identificadores binarios se exportan en Base64 estándar con relleno y sin saltos de línea. El alta de una solicitud y su anotación de auditoría se confirman juntas o se revierten ambas en una única transacción.

Se analiza el envío nativo del formulario sin intervención de JavaScript. El servidor obtiene la unidad real de la identidad autenticada. H2 pertenece a otro formulario. Los paneles de C1 ocupan una sola línea de 500 px de anchura interior, sin márgenes, rellenos, bordes ni restricciones adicionales. En J2 las dos promesas se resuelven normalmente. El controlador PDO admite parámetros nombrados y recibe un código previamente validado.

Para XPath 1.0 se asocia el prefijo `d` a `urn:ejemplo:tramites`. X3 transforma X1 y separa los identificadores por coma y espacio.

Tras un POST confirmado, el portal redirige con 303 y `Location` a la consulta del justificante. En la API independiente, un tipo de contenido no admitido recibe 415; el alta solo acepta JSON. La consulta del justificante devuelve 200 si existe y 404 si no existe.

En un formulario, el error de validación solo se indica con un borde rojo, sin identificar ni describir el error en texto. El equipo usa WCAG 2.2 como referencia. T1 inicia un alta en el navegador y comprueba la redirección y la consulta del justificante guardado en la base de datos.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Cuántos caracteres ASCII ocupa la codificación Base64 de los 7 octetos del identificador binario, con relleno y sin saltos de línea?

- A) 8.
- B) 10.
- C) 12.
- D) 7.

### 2.2. Pregunta 2

Al enviar H1 de forma nativa, ¿qué ocurre con los campos codigo y unidad?

```html
<form action="/solicitudes" method="post">
  <label for="codigo">Código</label>
  <input id="codigo" name="codigo" value="101" readonly>

  <label for="unidad">Unidad</label>
  <input id="unidad" name="unidad" value="2" disabled>

  <button type="submit">Presentar</button>
</form>
```

- A) Se envían ambos.
- B) Se envía codigo; unidad se omite.
- C) Se omiten ambos.
- D) Se envía unidad; codigo se omite.

### 2.3. Pregunta 3

¿Qué elementos de H2 permiten identificar programáticamente el grupo de opciones de modalidad y su denominación?

```html
<fieldset>
  <legend>Modalidad</legend>
  <label>
    <input type="radio" name="modo" value="web" checked>
    Electrónica
  </label>
  <label>
    <input type="radio" name="modo" value="presencial">
    Presencial
  </label>
</fieldset>
```

- A) ol y li.
- B) section y footer.
- C) fieldset y legend.
- D) div y span sin atributos.

### 2.4. Pregunta 4

¿Qué anchuras finales tienen los paneles A y B de C1?

```css
.paneles {
  display: flex;
  width: 500px;
  gap: 0;
}

.a {
  flex: 1 1 100px;
}

.b {
  flex: 2 1 100px;
}
```

```html
<div class="paneles">
  <div class="a">A</div>
  <div class="b">B</div>
</div>
```

- A) 250 px y 250 px.
- B) 150 px y 350 px.
- C) 200 px y 300 px.
- D) 100 px y 100 px.

### 2.5. Pregunta 5

En el registro CSV del apartado «Modelo relacional y datos», ¿cuántos campos contiene la línea de datos?

- A) 2.
- B) 5.
- C) 3.
- D) 4.

### 2.6. Pregunta 6

¿Qué valor muestra J1?

```javascript
function crearContador() {
  let total = 2;
  return n => {
    total += n;
    return total;
  };
}

const contar = crearContador();
console.log(contar(3), contar(2));
```

- A) `7 7`.
- B) `2 2`.
- C) `5 5`.
- D) `5 7`.

### 2.7. Pregunta 7

¿Qué array recibe la función then de J2 si ambas promesas se resuelven como se indica?

```javascript
const a = new Promise(resolve => {
  setTimeout(() => resolve(10), 30);
});
const b = Promise.resolve(20);

Promise.all([a, b]).then(resultado => {
  console.log(resultado);
});
```

- A) `[20]`.
- B) `[10]`.
- C) `[20, 10]`.
- D) `[10, 20]`.

### 2.8. Pregunta 8

¿Qué tipo atribuye TypeScript a r.id dentro de la rama positiva de TS1?

```typescript
type Resultado =
  | { ok: true; id: number }
  | { ok: false; error: string };

function mostrar(r: Resultado): string {
  if (r.ok) {
    return r.id.toString();
  }
  return r.error;
}
```

- A) `number`.
- B) `never`.
- C) `string`.
- D) `number | undefined`.

### 2.9. Pregunta 9

¿Qué imprime P1 en PHP 8.3?

```php
<?php
$a = 5;
$b = "5";

echo ($a == $b ? "1" : "0");
echo ($a === $b ? "1" : "0");
```

- A) `10`.
- B) `01`.
- C) `00`.
- D) `11`.

### 2.10. Pregunta 10

En P2, ¿qué mecanismo evita interpretar el contenido de codigo como sintaxis SQL?

```php
<?php
$stmt = $pdo->prepare(
    "SELECT id, estado FROM solicitud WHERE codigo = :codigo"
);
$stmt->execute(["codigo" => $codigo]);
$filas = $stmt->fetchAll(PDO::FETCH_ASSOC);
```

- A) El método GET del formulario.
- B) La consulta preparada con un parámetro de valor enlazado.
- C) El encabezado Content-Type de la respuesta.
- D) La conversión de la respuesta a JSON.

### 2.11. Pregunta 11

Con el prefijo d asociado al espacio de nombres del XML X1, ¿qué selecciona la expresión XPath `/d:tramites/d:tramite[@estado='abierto']/d:titulo`?

```xml
<?xml version="1.0" encoding="UTF-8"?>
<tramites xmlns="urn:ejemplo:tramites">
  <tramite id="R1" estado="abierto">
    <titulo>Registro</titulo>
    <prioridad>10</prioridad>
  </tramite>
  <tramite id="R2" estado="cerrado">
    <titulo>Personal</titulo>
    <prioridad>2</prioridad>
  </tramite>
  <tramite id="R3" estado="abierto">
    <titulo>Archivo</titulo>
    <prioridad>5</prioridad>
  </tramite>
</tramites>
```

- A) Los tres elementos titulo.
- B) Los elementos titulo de Registro y Archivo.
- C) Ningún elemento.
- D) Solo el elemento titulo de Archivo.

### 2.12. Pregunta 12

¿Cuántos elementos selecciona `/tramites/tramite` en XPath 1.0 sobre X1 si no se utiliza ningún prefijo en la expresión?

Usa el documento X1 de la pregunta 11.

- A) 1.
- B) 2.
- C) 0.
- D) 3.

### 2.13. Pregunta 13

Según el XSD X2, ¿cuántos elementos tramite permite el esquema dentro de tramites?

```xml
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
           targetNamespace="urn:ejemplo:tramites"
           elementFormDefault="qualified">
  <xs:element name="tramites">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="tramite" minOccurs="1" maxOccurs="3">
          <xs:complexType>
            <xs:sequence>
              <xs:element name="titulo" type="xs:string"/>
              <xs:element name="prioridad"
                          type="xs:positiveInteger"/>
            </xs:sequence>
            <xs:attribute name="id" type="xs:string"
                          use="required"/>
            <xs:attribute name="estado" type="xs:string"
                          use="required"/>
          </xs:complexType>
        </xs:element>
      </xs:sequence>
    </xs:complexType>
  </xs:element>
</xs:schema>
```

- A) Entre uno y tres, incluidos ambos extremos.
- B) Entre cero y tres.
- C) Un número ilimitado.
- D) Exactamente tres.

### 2.14. Pregunta 14

¿Qué orden de identificadores produce la transformación XSLT X3?

Aplica X3 al documento X1 de la pregunta 11.

```xml
<xsl:stylesheet version="1.0"
                xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
                xmlns:d="urn:ejemplo:tramites">
  <xsl:output method="text"/>
  <xsl:template match="/">
    <xsl:for-each select="/d:tramites/d:tramite">
      <xsl:sort select="d:prioridad" data-type="number"
                order="ascending"/>
      <xsl:value-of select="@id"/>
      <xsl:if test="position() != last()">
        <xsl:text>, </xsl:text>
      </xsl:if>
    </xsl:for-each>
  </xsl:template>
</xsl:stylesheet>
```

- A) R2, R3, R1.
- B) R3, R2, R1.
- C) R1, R2, R3.
- D) R1, R3, R2.

### 2.15. Pregunta 15

Ya existe un justificante de la solicitud 101. Se intenta insertar otro con un `id` distinto y el mismo `solicitud_id`. Según el diagrama, señale la restricción que impediría esa inserción.

- A) La unicidad de `justificante.solicitud_id`.
- B) La clave primaria `justificante.id` por sí sola.
- C) La clave foránea `justificante.solicitud_id` por sí sola.
- D) La unicidad de `solicitud.id` por sí sola.

### 2.16. Pregunta 16

En el navegador, ¿qué panel de las herramientas de desarrollo permite comprobar el estado 303 y la cabecera `Location` justo después del POST?

- A) Elementos (Elements).
- B) Rendimiento (Performance).
- C) Red (Network).
- D) Memoria (Memory).

### 2.17. Pregunta 17

¿Qué código devuelve la API si recibe una petición con `Content-Type: application/xml` en un endpoint que solo acepta `application/json`, según el contrato?

- A) 415 Unsupported Media Type.
- B) 406 Not Acceptable.
- C) 409 Conflict.
- D) 404 Not Found.

### 2.18. Pregunta 18

El portal detecta un código no válido e indica el error con un borde rojo. ¿Qué cambio satisface el criterio WCAG 2.2 3.3.1 para ese error, si se quiere conservar el borde?

- A) Cambiar el color rojo por otro que contraste mejor con el fondo.
- B) Hacer que el borde sea más grueso y llevar el foco al formulario sin añadir texto.
- C) Añadir a la página un título que diga «Formulario de solicitudes».
- D) Identificar el campo afectado y describir el error en texto, por ejemplo «Código: introduzca seis caracteres».

### 2.19. Pregunta 19

Se quieren listar todas las solicitudes de una unidad, incluso las que aún no tienen justificante. ¿Qué cláusula completa la consulta tras `FROM solicitud s`, antes de filtrar por `s.unidad_id`?

- A) `INNER JOIN justificante j ON j.solicitud_id = s.id`.
- B) `LEFT JOIN justificante j ON j.id = s.id`.
- C) `LEFT JOIN justificante j ON j.solicitud_id = s.id`.
- D) `CROSS JOIN justificante j`.

### 2.20. Pregunta 20

T1 debe abrir el portal en un navegador, enviar el formulario y comprobar el justificante. ¿Qué herramienta encaja para automatizar ese recorrido?

- A) PHPStan.
- B) Selenium WebDriver.
- C) Composer.
- D) PHP_CodeSniffer.
