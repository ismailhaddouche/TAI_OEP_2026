# Supuesto 13. Desarrollo de una aplicación para reservar citas de atención al ciudadano

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

La unidad de atención al ciudadano de un organismo de la Administración General del Estado solicita una aplicación web de cita previa para consultar horarios y reservar atención en línea o presencial. El portal también se utiliza desde pantallas táctiles de las oficinas. Se utiliza HTML, CSS, JavaScript, TypeScript y una API HTTP con JSON. Los ejercicios son independientes salvo indicación expresa.

### Arquitectura del portal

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
    U["Usuario"] --> N["Navegador"]
    N -->|"Solicita recursos"| F["Servidor del portal"]
    F -->|"HTML, CSS y JavaScript"| N
    N -->|"Fetch y JSON"| A["API de citas"]
    A --> L["Lógica de negocio"]
    L --> DB[("Base de datos")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class N principal;
    class F,A,L categoria;
    class U,DB detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El navegador carga la aplicación desde `https://portal.example.org` y consulta la API en `https://api.example.org`. Son orígenes diferentes por su host. Las consultas públicas al catálogo no necesitan credenciales. Para reservar se requiere autenticación y comprobación de disponibilidad en el servidor.

H1 se estudia con el envío nativo, sin que JavaScript lo intercepte y con controles válidos y habilitados. Las reglas CSS comparten procedencia y capa; no hay estilos en línea, animaciones ni declaraciones con `!important`. J3 se ejecuta en una única tarea del navegador sin otros scripts que interfieran. J4 usa el DOM de H1 ya cargado y no realiza peticiones de red. En TypeScript está activo `strictNullChecks`.

La actualización de una reserva usa PUT con `Content-Type: application/json` desde otro origen, sin preflight autorizado en caché. Para el ejemplo F1 se presupone que la respuesta es accesible conforme a CORS y no hay fallos de red.

Se adopta WCAG 2.2 AA como objetivo técnico. La interfaz debe ser accesible mediante teclado y tecnologías de apoyo. Además de las llamadas directas del navegador a la API, existe un formulario autenticado de reserva que se sirve y procesa en el mismo origen del portal, con cookie de sesión. El texto de terceros se debe mostrar sin interpretar como marcado.

## 2. Cuestionario

### 2.1. Pregunta 1

En H1, ¿qué efecto tiene type="submit" en el botón Buscar?

```html
<form id="busqueda" action="/buscar" method="get">
  <label for="consulta">Buscar servicio</label>
  <input id="consulta" name="q" type="search" required>

  <label for="modalidad">Modalidad</label>
  <select id="modalidad" name="modalidad">
    <option value="presencial">Presencial</option>
    <option value="online">Online</option>
  </select>

  <button type="submit">Buscar</button>
</form>
<p id="resultado" role="status"></p>
```

- A) Impide el envío nativo del formulario.
- B) Activa el envío del formulario, sujeto a validación.
- C) Navega a una URL sin enviar los campos.
- D) Restablece los valores iniciales del formulario.

### 2.2. Pregunta 2

¿Qué pares nombre–valor se incluyen en el envío GET nativo de H1 cuando el texto es red y se selecciona la opción Online?

Usa el formulario H1 de la pregunta 1.

- A) `q=red y online=true.`
- B) `consulta=red y modalidad=Online.`
- C) `id=consulta y name=modalidad.`
- D) `q=red y modalidad=online.`

### 2.3. Pregunta 3

¿Cuál es la anchura exterior de la caja .ficha, incluidos relleno y borde pero no margen, según C1?

```css
.ficha {
  box-sizing: border-box;
  width: 240px;
  padding: 10px;
  border: 2px solid #000000;
  margin: 8px;
}
```

- A) 200 px.
- B) 240 px.
- C) 260 px.
- D) 264 px.

### 2.4. Pregunta 4

En C1 se cambia `box-sizing` a `content-box` sin modificar ancho, relleno, borde ni margen. Indique la nueva anchura exterior sin contar el margen.

Usa el fragmento C1 de la pregunta 3.

- A) 216 px.
- B) 264 px.
- C) 240 px.
- D) 280 px.

### 2.5. Pregunta 5

En C2, se desea mantener tres columnas iguales en pantallas anchas y mostrar dos, también iguales, con un viewport de hasta 640 px. ¿Qué regla debe sustituir a la declaración `grid-template-columns` dentro de la consulta de medios?

```css
.catalogo {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

@media (max-width: 640px) {
  .catalogo {
    grid-template-columns: 1fr;
  }
}
```

- A) `grid-template-columns: repeat(2, 1fr);`
- B) `grid-template-columns: 2fr;`
- C) `grid-template-columns: repeat(3, 1fr);`
- D) `grid-template-columns: 1fr 2fr;`

### 2.6. Pregunta 6

En C3, ¿qué color se aplica al texto del elemento con id="aviso" y class="destacado"?

```css
#aviso {
  color: #174A9C;
}

.destacado {
  color: #C00000;
}

p {
  color: #000000;
}
```

- A) `#C00000`.
- B) `#000000`.
- C) El color heredado del elemento padre.
- D) `#174A9C`.

### 2.7. Pregunta 7

¿Qué array devuelve el fragmento J1 tras filtrar las citas y extraer los identificadores?

```javascript
const citas = [
  { id: 101, modalidad: 'online', plazas: 3 },
  { id: 102, modalidad: 'presencial', plazas: 2 },
  { id: 103, modalidad: 'online', plazas: 0 },
  { id: 104, modalidad: 'online', plazas: 5 }
];

const ids = citas
  .filter(c => c.modalidad === 'online' && c.plazas > 0)
  .map(c => c.id);

console.log(ids);
```

- A) `[101, 103, 104]`
- B) `[101, 104]`
- C) `[3, 5]`
- D) `[102, 103]`

### 2.8. Pregunta 8

¿Qué valor imprime J2?

```javascript
const valores = [3, null, 0, 4];
const total = valores.reduce(
  (acum, valor) => acum + (valor ?? 0),
  0
);
console.log(total);
```

- A) 5
- B) 9
- C) 7
- D) NaN

### 2.9. Pregunta 9

¿Cuál es el orden de las salidas de J3?

```javascript
console.log('A');

setTimeout(() => console.log('B'), 0);

Promise.resolve().then(() => console.log('C'));

console.log('D');
```

- A) A, C, D, B.
- B) A, D, C, B.
- C) A, B, C, D.
- D) A, D, B, C.

### 2.10. Pregunta 10

En J4, ¿qué consigue event.preventDefault() al atender el evento submit?

```javascript
const formulario = document.querySelector('#busqueda');
const resultado = document.querySelector('#resultado');

formulario.addEventListener('submit', event => {
  event.preventDefault();
  const datos = new FormData(formulario);
  resultado.textContent = datos.get('q');
});
```

- A) Detiene la propagación sin cancelar la acción predeterminada.
- B) Cancela la acción predeterminada y todos los manejadores posteriores.
- C) Cancela la acción predeterminada sin detener por sí mismo la propagación.
- D) Desregistra el manejador del evento `submit`.

### 2.11. Pregunta 11

¿Qué panel del navegador permite comprobar que `#resultado` contiene un nodo de texto y no elementos HTML creados al interpretar el mensaje?

- A) Elementos (Elements).
- B) Red (Network).
- C) Memoria (Memory).
- D) Rendimiento (Performance).

### 2.12. Pregunta 12

En TypeScript, ¿qué tipo de retorno se infiere para la función obtenerId del fragmento T1?

```typescript
interface Cita {
  id: number;
  modalidad: 'online' | 'presencial';
  plazas: number;
}

function obtenerId(cita: Cita) {
  return cita.id;
}
```

- A) string.
- B) Cita.
- C) number.
- D) any.

### 2.13. Pregunta 13

Con `strictNullChecks` activado, ¿qué comando de TypeScript verifica el proyecto sin emitir archivos JavaScript y permite detectar el error de T2?

```typescript
let plazas: number = null;
```

- A) `tsc --noEmit`.
- B) `node --check`.
- C) `tsc --version`.
- D) `npm ls typescript`.

### 2.14. Pregunta 14

En F1, ¿qué ocurre si el servidor responde con estado HTTP 503 y la conexión funciona correctamente?

```javascript
async function cargarCitas() {
  const response = await fetch(
    'https://api.example.org/citas'
  );

  if (!response.ok) {
    throw new Error('Error HTTP: ' + response.status);
  }

  return await response.json();
}
```

- A) Se obtiene un `Response` y la función lanza el error al comprobar `ok`.
- B) Se ejecuta `response.json()` y se devuelve su resultado.
- C) La promesa de `fetch` se rechaza por el estado HTTP 503.
- D) Se devuelve el objeto `Response` directamente.

### 2.15. Pregunta 15

La reserva se actualiza con el PUT descrito y no hay un preflight autorizado en caché. Según las conexiones del diagrama, identifique la petición previa, su emisor y su destino.

- A) El navegador envía un OPTIONS al servidor que aloja el portal.
- B) La API de citas envía un OPTIONS al navegador antes de que este haga el PUT.
- C) El navegador envía un OPTIONS a la API de citas.
- D) El servidor del portal envía un OPTIONS a la API de citas.

### 2.16. Pregunta 16

¿Qué cabecera de respuesta autoriza al origen concreto del front-end a leer una respuesta CORS en el ejemplo?

- A) `Access-Control-Request-Method: PUT`
- B) `Access-Control-Allow-Origin: https://portal.example.org`
- C) `Host: portal.example.org`
- D) `Content-Type: application/json`

### 2.17. Pregunta 17

En H1 se actualiza dinámicamente el texto de un elemento con role="status". ¿Qué ventaja aporta para usuarios de tecnologías de apoyo?

Usa el fragmento H1 de la pregunta 1.

- A) El mensaje recibe el foco automáticamente.
- B) El mensaje se anuncia únicamente al pulsar una tecla.
- C) Los cambios pueden anunciarse sin desplazar el foco.
- D) El mensaje se abre en una ventana modal.

### 2.18. Pregunta 18

Una pantalla táctil del punto de atención muestra el portal y permite seleccionar una cita. ¿Cómo se clasifica por el flujo de información con el equipo?

- A) Periférico de entrada y salida.
- B) Solo periférico de entrada.
- C) Solo periférico de salida.
- D) Periférico de almacenamiento.

### 2.19. Pregunta 19

El sistema heredado exporta un CSV con coma como separador. ¿Cómo debe escribirse un único campo cuyo valor es `Murcia, centro`?

- A) `"Murcia, centro"`
- B) `Murcia, centro`
- C) `"Murcia", "centro"`
- D) `Murcia|centro`

### 2.20. Pregunta 20

Para que la sesión no sea legible por JavaScript mediante `document.cookie`, manteniendo el envío de la cookie por HTTP cuando proceda, ¿qué atributo debe configurarse?

- A) Secure.
- B) Path.
- C) HttpOnly.
- D) Max-Age.
