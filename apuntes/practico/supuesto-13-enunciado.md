# Supuesto 13. Desarrollo de una aplicación para reservar citas de atención al ciudadano

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

La unidad de atención al ciudadano de un organismo de la Administración General del Estado solicita una aplicación web de cita previa para consultar horarios y reservar atención en línea o presencial. El portal también se utiliza desde pantallas táctiles de las oficinas. Se utiliza HTML, CSS, JavaScript, TypeScript y una API HTTP con JSON. Los ejercicios son independientes salvo indicación expresa.

### Arquitectura del portal

![Arquitectura del portal de citas](./diagramas/supuesto-13-arquitectura-citas.svg)

El navegador carga la aplicación desde `https://portal.example.org` y consulta la API en `https://api.example.org`. Son orígenes diferentes por su host. Las consultas públicas al catálogo no necesitan credenciales. Para reservar se requiere autenticación y comprobación de disponibilidad en el servidor.

H1 se estudia con el envío nativo, sin que JavaScript lo intercepte y con controles válidos y habilitados. Las reglas CSS comparten procedencia y capa; no hay estilos en línea, animaciones ni declaraciones con `!important`. J3 se ejecuta en una única tarea del navegador sin otros scripts que interfieran. J4 usa el DOM de H1 ya cargado y no realiza peticiones de red.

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

Se quiere centrar un único elemento de tamaño fijo en ambos ejes de un contenedor con espacio libre horizontal y vertical, en una sola línea flex y con márgenes nulos. ¿Qué reglas CSS aplicadas al contenedor lo consiguen?

- A) `display: flex; justify-items: center; align-content: center;`
- B) `display: flex; justify-content: center; align-items: center;`
- C) `display: flex; justify-content: flex-start; align-items: center;`
- D) `display: flex; justify-content: center; align-items: flex-start;`

### 2.5. Pregunta 5

En C2, se desea mantener tres columnas iguales en pantallas anchas y mostrar dos, también iguales, con un viewport de hasta 640 px. El contenido cabe en las columnas resultantes sin imponer un mínimo mayor. ¿Qué regla debe sustituir a `grid-template-columns` dentro de la consulta de medios?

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

Se quiere aplicar un color únicamente a los párrafos con clase `destacado` que sean descendientes de un elemento con id `aviso`. ¿Qué selector CSS corresponde?

- A) `p.destacado #aviso`
- B) `.aviso p#destacado`
- C) `#aviso.destacado p`
- D) `#aviso p.destacado`

### 2.7. Pregunta 7

Dado un array `citas` de objetos con propiedades `id`, `modalidad` y `plazas`, ¿qué expresión JavaScript obtiene los identificadores de las citas online con plazas disponibles?

- A) `citas.filter(c => c.modalidad === 'online' || c.plazas > 0).map(c => c.id)`
- B) `citas.filter(c => c.modalidad === 'online' && c.plazas > 0).map(c => c.id)`
- C) `citas.filter(c => c.modalidad === 'online' && c.plazas > 0).map(c => c.plazas)`
- D) `citas.filter(c => c.modalidad !== 'online' && c.plazas > 0).map(c => c.id)`

### 2.8. Pregunta 8

Se recibe un array `valores` con números o `null`. ¿Qué expresión JavaScript suma sus elementos, tratando `null` como cero, también cuando el array está vacío?

- A) `valores.map(v => v ?? 0).length`
- B) `valores.reduce((a, v) => a + (v ?? 0))`
- C) `valores.reduce((a, v) => a + (v ?? 1), 0)`
- D) `valores.reduce((a, v) => a + (v ?? 0), 0)`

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

Para organizar la interfaz TypeScript del portal, se busca un framework con componentes, plantillas e inyección de dependencias cuyo lenguaje de plantillas admite el bloque condicional `@if (...)`. ¿Qué framework corresponde?

- A) Angular.
- B) React.
- C) Vue.js.
- D) Svelte.

### 2.12. Pregunta 12

En TypeScript, la interfaz `Cita` declara `id: number`. ¿Qué función devuelve ese identificador con un tipo de retorno explícito correcto?

- A) `function obtenerId(cita: Cita): Cita { return cita.id; }`
- B) `function obtenerId(cita: Cita): string { return cita.id; }`
- C) `function obtenerId(cita: Cita): number { return cita.id; }`
- D) `function obtenerId(cita: Cita): boolean { return cita.id; }`

### 2.13. Pregunta 13

El equipo quiere utilizar un framework CSS con una cuadrícula de 12 columnas, clases como `col-md-6` y componentes visuales predefinidos. ¿Qué tecnología se ajusta a ese sistema de clases?

- A) Foundation.
- B) Tailwind CSS.
- C) Bulma.
- D) Bootstrap.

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
