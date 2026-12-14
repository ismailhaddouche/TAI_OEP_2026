# Anexo explicativo de supuestos · Supuesto 13. Desarrollo de una aplicación para reservar citas de atención al ciudadano

[Enunciado y cuestionario](../../practico/supuesto-13-enunciado.md) · [Solucionario](../../practico/supuesto-13-solucion.md)

## Pregunta 1 · B

El botón submit inicia el envío nativo del formulario. Si la validación del navegador impide ese envío, la solicitud no llega a realizarse. [Bloque III, tema 7, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#25-formularios) y [Bloque III, tema 7, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#26-envío-y-validación).

## Pregunta 2 · D

El navegador envía el texto con el nombre q y, para el selector, el valor de la opción elegida con el nombre modalidad. En H1 los pares son q=red y modalidad=online. [Bloque III, tema 7, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#26-envío-y-validación).

## Pregunta 3 · B

Con border-box, los 240 px declarados incluyen el ancho del contenido, el relleno y el borde. El margen se calcula fuera de esa medida. [Bloque III, tema 7, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#41-modelo-de-caja-y-flujo).

## Pregunta 4 · B

`display: flex` crea el contexto flex. `justify-content: center` centra en el eje principal y `align-items: center` en el eje transversal. [Bloque III, tema 7, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#43-flexbox-y-grid).

## Pregunta 5 · A

Dentro de la consulta de medios, `repeat(2, 1fr)` crea dos pistas con la misma fracción del espacio disponible. Fuera de ese intervalo de anchuras se conservan las tres pistas de C2. [Bloque III, tema 7, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#43-flexbox-y-grid) y [Bloque III, tema 7, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#44-responsive-y-animación).

## Pregunta 6 · D

El espacio selecciona descendientes de `#aviso`. La secuencia `p.destacado` exige que el mismo elemento sea un párrafo y tenga esa clase. [Bloque III, tema 7, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#32-selectores).

## Pregunta 7 · B

El filtro conserva las citas cuya modalidad es online y tienen más de cero plazas. La transformación posterior extrae el identificador de cada objeto filtrado. [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 8 · D

`reduce` parte de cero y suma cada valor, sustituyendo null por cero mediante `??`. El valor inicial también permite que un array vacío devuelva cero. [Bloque III, tema 7, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-07.md#92-ecmascript-y-sintaxis) y [Bloque III, tema 7, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-07.md#93-funciones-objetos-y-arrays).

## Pregunta 9 · B

Las llamadas síncronas escriben A y D. Luego se ejecuta la microtarea de la promesa, que escribe C, y la tarea del temporizador escribe B. [Bloque III, tema 7, § 9.5](../../bloque-03-desarrollo-de-sistemas/tema-07.md#95-scripts-y-asincronía).

## Pregunta 10 · C

`preventDefault()` cancela el envío que se realizaría por defecto. El evento puede seguir propagándose porque ese método no cambia la propagación. [Bloque III, tema 7, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#94-dom-y-eventos).

## Pregunta 11 · A

Angular combina componentes, plantillas e inyección de dependencias con TypeScript. El bloque `@if` controla qué contenido se muestra en su plantilla. [Bloque III, tema 7, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#111-modelos-y-frameworks).

## Pregunta 12 · C

El parámetro utiliza el tipo Cita y se declara `number` como valor de retorno. La instrucción return entrega cita.id, que tiene ese tipo. [Bloque III, tema 7, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#101-entornos-y-lenguajes).

## Pregunta 13 · D

Bootstrap organiza su cuadrícula en doce columnas. La clase `col-md-6` ocupa seis columnas a partir del punto de ruptura mediano. [Bloque III, tema 7, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-07.md#31-reglas-y-hojas-de-estilo).

## Pregunta 14 · A

El estado HTTP 503 no rechaza por sí mismo la promesa de fetch. En F1 llega un Response con ok falso y la función lanza el error antes de leer el JSON. [Bloque III, tema 7, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#96-ajax-y-apis-del-navegador).

## Pregunta 15 · C

La actualización tiene un origen distinto y usa PUT con JSON. Como no hay un preflight válido en caché, el navegador pregunta primero a la API mediante OPTIONS. [Bloque III, tema 7, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#96-ajax-y-apis-del-navegador).

## Pregunta 16 · B

La API debe indicar en `Access-Control-Allow-Origin` qué origen puede leer la respuesta. El valor exacto es el origen del portal. [Bloque III, tema 7, § 9.6](../../bloque-03-desarrollo-de-sistemas/tema-07.md#96-ajax-y-apis-del-navegador).

## Pregunta 17 · C

El rol status permite anunciar actualizaciones de estado mediante tecnologías de apoyo sin llevar el foco al mensaje. Su prioridad implícita de anuncio es polite. [Bloque III, tema 8, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-08.md#34-html-semántico-y-wai-aria).

## Pregunta 18 · A

La pantalla presenta la interfaz al usuario y el sensor táctil remite sus selecciones al equipo. El dispositivo participa en ambos sentidos del flujo de información. [Bloque II, tema 2, § 1.2](../../bloque-02-tecnologia-basica/tema-02.md#12-periféricos-de-entrada-y-salida).

## Pregunta 19 · A

La coma pertenece al texto del campo. Al delimitarlo con comillas dobles, el lector de CSV conserva Murcia, centro como un único valor. [Bloque II, tema 3, § 4.2.1](../../bloque-02-tecnologia-basica/tema-03.md#421-csv).

## Pregunta 20 · C

HttpOnly excluye la cookie del acceso ordinario mediante JavaScript. El navegador puede seguir adjuntándola a las peticiones HTTP que satisfagan sus demás condiciones. [Bloque III, tema 8, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-08.md#64-autenticación-sesiones-y-datos).
