# Supuesto 6. Desarrollo de una aplicación para tramitar solicitudes electrónicas y emitir justificantes

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado necesita una aplicación web para que sus unidades presenten solicitudes de material, consulten su estado y obtengan justificantes. El servidor valida los datos, asigna cada solicitud a su unidad y registra las operaciones. Se utiliza HTML, CSS, JavaScript, TypeScript, PHP 8.3, PDO, XML Schema 1.0, XPath 1.0 y XSLT 1.0. Los ejemplos son independientes salvo indicación expresa.

### Modelo relacional y datos

![Modelo de datos de solicitudes, justificantes y auditoría](./diagramas/supuesto-06-modelo-tramites.svg)

La importación de líneas de material en CSV usa coma como delimitador, comillas dobles para campos con comas y una primera fila de cabecera. La línea de datos es `101,"Cable, adaptador",3`. Los identificadores binarios se exportan en Base64 estándar con relleno y sin saltos de línea. El alta de una solicitud y su anotación de auditoría se confirman juntas o se revierten ambas en una única transacción.

Se analiza el envío nativo del formulario sin intervención de JavaScript. El servidor obtiene la unidad real de la identidad autenticada. Los paneles de C1 ocupan una sola línea de 500 px de anchura interior, sin márgenes, rellenos, bordes ni restricciones adicionales. El controlador PDO admite parámetros nombrados y recibe un código previamente validado.

Para XPath 1.0 se asocia el prefijo `d` a `urn:ejemplo:tramites`.

Tras un POST confirmado, el portal redirige con 303 y `Location` a la consulta del justificante. En la API independiente, el alta solo admite JSON como formato de petición. La consulta del justificante devuelve 200 si existe y 404 si no existe.

En un formulario, el error de validación solo se indica con un borde rojo, sin identificar ni describir el error en texto. El equipo usa WCAG 2.2 como referencia. T1 inicia un alta en el navegador y comprueba la redirección y la consulta del justificante guardado en la base de datos.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Cuántos caracteres ASCII ocupa la codificación Base64 de los 7 octetos del identificador binario, con relleno y sin saltos de línea?

- A) 8.
- B) 10.
- C) 12.
- D) 7.

### 2.2. Pregunta 2

Al enviar H1 de forma nativa pulsando Presentar, ¿qué ocurre con los campos `codigo` y `unidad`?

```html
<form action="/solicitudes" method="post">
  <label for="codigo">Código</label>
  <input id="codigo" name="codigo" value="101" readonly>

  <fieldset disabled>
    <legend>Datos internos</legend>
    <label for="unidad">Unidad</label>
    <input id="unidad" name="unidad" value="2">
  </fieldset>

  <button type="submit">Presentar</button>
</form>
```

- A) Se envían ambos.
- B) Se envía `codigo` y se omite `unidad`.
- C) Se omiten ambos.
- D) Se envía `unidad` y se omite `codigo`.

### 2.3. Pregunta 3

Se quiere completar el formulario de elección de modalidad con un grupo de controles de radio y una leyenda común. ¿Qué pareja de elementos HTML proporciona esa estructura?


- A) `section` y `h2`.
- B) `details` y `summary`.
- C) `fieldset` y `legend`.
- D) `div` y `label`.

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
- C) 100 px y 100 px.
- D) 200 px y 300 px.

### 2.5. Pregunta 5

En el registro CSV del apartado «Modelo relacional y datos», ¿cuántos campos contiene la línea de datos?

- A) 2.
- B) 5.
- C) 3.
- D) 4.

### 2.6. Pregunta 6

Dentro de `crearContador` se declara `let total = 2;`. Cada llamada a la función devuelta recibe un entero positivo pequeño `n`. ¿Qué expresión debe retornar `crearContador` para sumar `n` al total acumulado y devolver el valor actualizado?

- A) `n => total + n`
- B) `n => (total += n)`
- C) `n => (total = n)`
- D) `n => (total -= n)`

### 2.7. Pregunta 7

Para completar la pantalla de alta, el navegador solicita de forma independiente el catálogo de material y los estados disponibles. Las promesas correspondientes son `a` y `b`. ¿Qué expresión las reúne en un array en ese orden y hace que la promesa resultante se rechace si alguna falla?

- A) `Promise.all([a, b])`
- B) `Promise.allSettled([a, b])`
- C) `Promise.race([a, b])`
- D) `Promise.any([a, b])`

### 2.8. Pregunta 8

¿Qué tipo atribuye TypeScript a r.id dentro de la rama positiva de TS1?

```typescript
type Resultado =
  | { ok: true; id: number }
  | { ok: false; error: string };

function mostrar(r: Resultado): string {
  if (r.ok === true) {
    return r.id.toString();
  }
  return r.error;
}
```

- A) `number | undefined`.
- B) `never`.
- C) `string`.
- D) `number`.

### 2.9. Pregunta 9

En PHP 8.3, el identificador recibido debe coincidir con `101` tanto en valor como en tipo entero, sin conversiones implícitas. ¿Qué condición lo comprueba?

- A) `$codigo === 101`
- B) `$codigo == 101`
- C) `$codigo !== 101`
- D) `$codigo = 101`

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

- A) La validación del código en el formulario.
- B) La consulta preparada con un parámetro enlazado.
- C) La recuperación de filas con `PDO::FETCH_ASSOC`.
- D) La selección de las columnas `id` y `estado`.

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

En un esquema con el prefijo `xs` asociado a XML Schema 1.0, ¿qué declaración de un elemento local de tipo `xs:string` permite entre una y tres apariciones dentro de una secuencia?

- A) `<xs:element name="titulo" type="xs:string" minOccurs="1" maxOccurs="3"/>`
- B) `<xs:element name="titulo" type="xs:string" minOccurs="0" maxOccurs="3"/>`
- C) `<xs:element name="titulo" type="xs:string" minOccurs="3" maxOccurs="3"/>`
- D) `<xs:element name="titulo" type="xs:string" minOccurs="1" maxOccurs="unbounded"/>`

### 2.14. Pregunta 14

Una plantilla XSLT 1.0 procesa X1 con `d` vinculado al mismo espacio de nombres que en la pregunta 11. Dentro de `xsl:for-each` con `select="/d:tramites/d:tramite"`, ¿qué instrucción inicial ordena los trámites numéricamente por prioridad ascendente?

- A) `<xsl:sort select="d:prioridad" data-type="number" order="ascending"/>`
- B) `<xsl:sort select="d:prioridad" data-type="text" order="ascending"/>`
- C) `<xsl:sort select="d:prioridad" data-type="number" order="descending"/>`
- D) `<xsl:sort select="@prioridad" data-type="number" order="ascending"/>`

### 2.15. Pregunta 15

Ya existe un justificante de la solicitud 101. Se intenta insertar otro con un `id` distinto y el mismo `solicitud_id`. Según el diagrama, señale la restricción que impediría esa inserción.

- A) La unicidad de `justificante.solicitud_id`.
- B) La clave primaria `justificante.id` por sí sola.
- C) La clave foránea `justificante.solicitud_id` por sí sola.
- D) La unicidad de `solicitud.id` por sí sola.

### 2.16. Pregunta 16

El servidor PHP incorpora una biblioteca de generación de justificantes. En cada despliegue se deben instalar las versiones de las dependencias directas y transitivas fijadas en el archivo de bloqueo del proyecto. ¿Qué gestor se utiliza en este ecosistema?

- A) npm.
- B) NuGet.
- C) Composer.
- D) Apache Maven.

### 2.17. Pregunta 17

En el endpoint de alta, ¿qué estado HTTP debe devolver el servidor al rechazar `application/xml` por no ser un formato de petición admitido?

- A) 400 Bad Request.
- B) 406 Not Acceptable.
- C) 409 Conflict.
- D) 415 Unsupported Media Type.

### 2.18. Pregunta 18

El portal detecta un código no válido e indica el error con un borde rojo. ¿Qué cambio satisface el criterio WCAG 2.2 3.3.1 para ese error, si se quiere conservar el borde?

- A) Cambiar el borde a un color de mayor contraste.
- B) Aumentar el grosor del borde y mover el foco al formulario.
- C) Añadir un mensaje general sin identificar el campo ni el error.
- D) Identificar el campo afectado y describir el error en texto.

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
