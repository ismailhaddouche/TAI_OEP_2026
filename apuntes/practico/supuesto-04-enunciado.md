# Supuesto 4. Desarrollo de una aplicación para asistir en la consulta de documentación mediante inteligencia artificial

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado proyecta incorporar un asistente documental para su personal. El usuario formula una consulta y recibe una respuesta orientativa con referencias a documentos que puede consultar; la herramienta no adopta decisiones administrativas ni modifica expedientes. El entorno de laboratorio utiliza Python 3.12, JSON, un modelo de lenguaje, MCP y PostgreSQL 17. El equipo responsable dispone de un cuadro de mando sobre el uso histórico.

### Modelo de datos

![Modelo de datos del asistente documental](./diagramas/supuesto-04-modelo-documental.svg)

El servicio verifica la identidad. El usuario de la unidad 1 puede recuperar fragmentos de documentos de su unidad cuya similitud con la consulta sea de al menos 0,75. Se admiten hasta dos fragmentos, ordenados por similitud descendente y, en caso de empate, por identificador de fragmento ascendente. Los fragmentos no pueden cambiar la política de acceso. El servicio depende del contrato `Generador` y admite dos proveedores con interfaces distintas. Si ningún fragmento cumple ambos criterios, el servicio devuelve `SIN_FUENTES`. Si al menos uno cumple ambos, invoca al generador.

Un cliente MCP consulta herramientas autorizadas. La operación `buscar_documento` recibe un argumento `consulta` de tipo cadena. M1 pertenece a una sesión ya inicializada. Las posibles escrituras sensibles exigirían permisos verificados y aprobación explícita. La API HTTP es independiente de MCP y no oculta la existencia de recursos al denegar el acceso.

En P2 el cliente simulado tarda 0,2 s y el plazo es de 0,1 s. El temporizador funciona normalmente y no hay cancelaciones externas.

### Almacén analítico

En la tabla de uso `resumen`, el mes se representa por su primer día y `consultas` es un entero no negativo. En enero de 2026 las unidades 1 y 2 registraron 100 y 80 consultas; en febrero, 50 y 30, respectivamente. No hay otras filas. Las consultas son independientes y Q2 no presupone orden.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Qué técnica de IA combina la recuperación de fragmentos documentales con su incorporación al contexto de un modelo generativo?

- A) Ajuste fino supervisado (SFT).
- B) Destilación de conocimiento.
- C) Aprendizaje por refuerzo (RL).
- D) Generación aumentada por recuperación (RAG).

### 2.2. Pregunta 2

Según el modelo, ¿qué condición de unión asocia cada fragmento `f` con su documento `d` para recuperar el título?

- A) `f.id = d.id`.
- B) `f.documento_id = d.unidad_id`.
- C) `f.documento_id = d.id`.
- D) `f.id = d.unidad_id`.

### 2.3. Pregunta 3

Se dispone de una lista Python `documentos` de tuplas `(id, unidad, similitud)`. ¿Qué comprensión filtra únicamente los documentos de la unidad 1 con similitud de al menos 0,75?

- A) `[d for d in documentos if d[1] != 1 and d[2] >= 0.75]`
- B) `[d for d in documentos if d[1] == 1 or d[2] >= 0.75]`
- C) `[d for d in documentos if d[1] == 1 and d[2] > 0.75]`
- D) `[d for d in documentos if d[1] == 1 and d[2] >= 0.75]`

### 2.4. Pregunta 4

En una función que recibe `texto` como cadena no nula, ¿qué instrucción conserva el texto original si contiene algún carácter distinto de espacio en blanco y devuelve `SIN_RESPUESTA` en caso contrario?

- A) `return texto if texto else 'SIN_RESPUESTA'`
- B) `return texto.strip() if texto.strip() else texto`
- C) `return texto if texto.strip() else 'SIN_RESPUESTA'`
- D) `return 'SIN_RESPUESTA' if texto.strip() else texto`

### 2.5. Pregunta 5

El cliente MCP ya está conectado a una sesión inicializada. ¿Qué método del protocolo solicita el catálogo de herramientas disponibles?

- A) `resources/list`.
- B) `tools/list`.
- C) `prompts/list`.
- D) `tools/call`.

### 2.6. Pregunta 6

En el mensaje M1, ¿qué campo permite correlacionar una respuesta JSON-RPC con esa petición?

```json
{
  "jsonrpc": "2.0",
  "id": 17,
  "method": "tools/call",
  "params": {
    "name": "buscar_documento",
    "arguments": {
      "consulta": "manual de registro"
    }
  }
}
```

- A) `params.name` con valor buscar_documento.
- B) `id` con valor 17.
- C) `method` con valor tools/call.
- D) `jsonrpc` con valor 2.0.

### 2.7. Pregunta 7

Antes de calcular la similitud, la consulta une `fragmento f` con `documento d` por la clave foránea. ¿Qué filtro permite recuperar solo fragmentos de documentos de la unidad autorizada?

- A) `WHERE d.unidad_id = :unidad_autorizada`.
- B) `WHERE f.documento_id = :unidad_autorizada`.
- C) `WHERE d.id = :unidad_autorizada`.
- D) `WHERE f.id = :unidad_autorizada`.

### 2.8. Pregunta 8

El equipo incorpora un proveedor cuya interfaz no coincide con el contrato `Generador`. ¿Qué patrón permite reutilizarlo sin cambiar el contrato?

- A) Observer.
- B) Facade.
- C) Composite.
- D) Adapter.

### 2.9. Pregunta 9

Para mostrar una respuesta textual no confiable sin interpretarla como marcado en el elemento HTML destino, ¿qué propiedad es adecuada?

- A) `insertAdjacentHTML`.
- B) `textContent`.
- C) `innerHTML`.
- D) `outerHTML`.

### 2.10. Pregunta 10

La API recibe una solicitud bien formada con credenciales válidas, pero el usuario carece de permiso. No se oculta la existencia del recurso. Indique el código de respuesta que corresponde.

- A) 422.
- B) 401.
- C) 403.
- D) 404.

### 2.11. Pregunta 11

En P2, ¿qué devuelve `await consultar()` con la demora indicada y sin cancelaciones externas?

```python
import asyncio

async def cliente():
    await asyncio.sleep(0.2)
    return "RESPUESTA"

async def consultar():
    try:
        return await asyncio.wait_for(
            cliente(), timeout=0.1
        )
    except TimeoutError:
        return "NO_DISPONIBLE"
```

- A) Una lista vacía.
- B) `None`.
- C) `'NO_DISPONIBLE'`.
- D) `'RESPUESTA'`.

### 2.12. Pregunta 12

¿Qué tipo de procesamiento caracteriza el análisis de totales históricos por mes y unidad sobre el almacén analítico?

- A) Procesamiento transaccional (OLTP).
- B) Procesamiento analítico (OLAP).
- C) Procesamiento de eventos en tiempo real (CEP).
- D) Procesamiento por lotes (batch).

### 2.13. Pregunta 13

Según el diagrama, ¿qué clave primaria identifica una fila de `resumen` y permite que distintas unidades tengan datos del mismo mes?

- A) `(mes)`.
- B) `(unidad_id)`.
- C) `(mes, consultas)`.
- D) `(mes, unidad_id)`.

### 2.14. Pregunta 14

¿Qué consulta PostgreSQL obtiene una fila por unidad con la suma de sus consultas históricas?

- A) `SELECT unidad_id, SUM(consultas) FROM resumen GROUP BY unidad_id;`
- B) `SELECT unidad_id, COUNT(consultas) FROM resumen GROUP BY unidad_id;`
- C) `SELECT unidad_id, SUM(consultas) FROM resumen GROUP BY mes;`
- D) `SELECT unidad_id, AVG(consultas) FROM resumen GROUP BY unidad_id;`

### 2.15. Pregunta 15

En Q2, ¿cuántas filas de resultado se generan, incluidos subtotales y total general?

```sql
SELECT mes, unidad_id, SUM(consultas) AS total
FROM resumen
GROUP BY ROLLUP (mes, unidad_id);
```

- A) 9.
- B) 7.
- C) 6.
- D) 4.

### 2.16. Pregunta 16

El equipo quiere generar documentación HTML del módulo Python a partir de sus docstrings, utilizando la extensión `autodoc`. ¿Qué herramienta proporciona esa extensión?

- A) MkDocs.
- B) pydoc.
- C) Sphinx.
- D) Doxygen.

### 2.17. Pregunta 17

¿Qué predicado SQL selecciona las filas de enero de 2026 de `resumen`, teniendo en cuenta que `mes` es de tipo `date` y se almacena el primer día del mes?

- A) `WHERE mes = DATE '2026-01-01'`
- B) `WHERE mes = DATE '2026-01-31'`
- C) `WHERE mes > DATE '2026-01-01' AND mes < DATE '2026-02-01'`
- D) `WHERE mes = DATE '2026-02-01'`

### 2.18. Pregunta 18

Para las pruebas del asistente Python, el equipo quiere utilizar fixtures declaradas mediante un decorador, que se inyectan en las funciones de prueba indicando sus nombres como parámetros. ¿Qué framework proporciona este mecanismo de forma nativa?

- A) pytest.
- B) unittest.
- C) doctest.
- D) Hypothesis.

### 2.19. Pregunta 19

Un documento nuevo se incorpora al índice documental, pero el proceso que lo divide en fragmentos todavía no ha empezado. Según el diagrama, ¿es válido guardar ese documento?

- A) No, debe contener exactamente un fragmento.
- B) No, debe contener al menos un fragmento.
- C) Sí, puede contener cero fragmentos.
- D) Sí, si el documento no pertenece a una unidad.

### 2.20. Pregunta 20

Se necesita una prueba que devuelva `SIN_FUENTES` con ambos filtros activos, pero encuentre al menos un fragmento si se omite cualquiera de ellos. ¿Qué datos de entrada cumplen esa condición?

- A) Dos fragmentos de documentos de la unidad autorizada, con similitudes 0,80 y 0,90.
- B) Un fragmento de un documento de otra unidad con 0,90 y otro de la unidad autorizada con 0,60.
- C) Dos fragmentos de documentos de la unidad autorizada, con similitudes 0,75 y 0,80.
- D) Un fragmento de un documento de la unidad autorizada con 0,80 y otro de una unidad distinta con 0,90.
