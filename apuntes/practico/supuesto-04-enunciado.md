# Supuesto 4. Desarrollo de una aplicación para asistir en la consulta de documentación mediante inteligencia artificial

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado proyecta incorporar un asistente documental para su personal. El usuario formula una consulta y recibe una respuesta orientativa con referencias a documentos que puede consultar; la herramienta no adopta decisiones administrativas ni modifica expedientes. El entorno de laboratorio utiliza Python 3.12, JSON, un modelo de lenguaje, MCP y PostgreSQL 17. El equipo responsable dispone de un cuadro de mando sobre el uso histórico.

### Modelo de datos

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
    UNIDAD ||..o{ DOCUMENTO : posee
    DOCUMENTO ||..o{ FRAGMENTO : contiene
    UNIDAD ||--o{ RESUMEN : registra
    UNIDAD {
        int id PK
    }
    DOCUMENTO {
        int id PK
        int unidad_id FK
        text titulo
    }
    FRAGMENTO {
        int id PK
        int documento_id FK
        text contenido
    }
    RESUMEN {
        date mes PK
        int unidad_id PK, FK
        int consultas
    }
```

El servicio verifica la identidad y solo recupera fragmentos autorizados. Para el usuario de la unidad 1 se consideran sus documentos con similitud de al menos 0,75. Se admiten hasta dos resultados, ordenados por similitud descendente y, en caso de empate, por identificador ascendente. Los fragmentos no pueden cambiar la política de acceso. El servicio depende del contrato `Generador`; dos adaptadores traducen las llamadas a proveedores distintos. Sin fuentes autorizadas suficientes, se devuelve el estado interno `SIN_FUENTES` y no se invoca al generador.

Un cliente MCP consulta herramientas autorizadas. La operación `buscar_documento` recibe un argumento `consulta` de tipo cadena. M1 pertenece a una sesión ya inicializada. Las posibles escrituras sensibles exigirían permisos verificados y aprobación explícita. La API HTTP es independiente de MCP y no oculta la existencia de recursos al denegar el acceso.

En P2 el cliente simulado tarda 0,2 s y el plazo es de 0,1 s. El temporizador funciona normalmente y no hay cancelaciones externas.

### Almacén analítico

En la tabla de uso `resumen`, el mes se representa por su primer día y `consultas` es un entero no negativo. En enero de 2026 las unidades 1 y 2 registraron 100 y 80 consultas; en febrero, 50 y 30, respectivamente. No hay otras filas. Las consultas son independientes y Q2 no presupone orden.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Qué técnica de IA combina la recuperación de fragmentos documentales con su incorporación al contexto de un modelo generativo?

- A) Ajuste fino supervisado.
- B) Destilación de modelos.
- C) RAG.
- D) Aprendizaje por refuerzo.

### 2.2. Pregunta 2

Según el modelo, ¿qué condición de unión asocia cada fragmento `f` con su documento `d` para recuperar el título?

- A) `f.id = d.id`.
- B) `f.documento_id = d.unidad_id`.
- C) `f.documento_id = d.id`.
- D) `f.id = d.unidad_id`.

### 2.3. Pregunta 3

Al ejecutar P1 para el usuario de la unidad 1, indique qué identificadores se guardan en la lista `resultado`.

```python
documentos = [
    ("D1", 1, 0.80),
    ("D2", 2, 0.99),
    ("D3", 1, 0.90),
    ("D4", 1, 0.60),
]

autorizados = [
    d for d in documentos
    if d[1] == 1 and d[2] >= 0.75
]

ordenados = sorted(
    autorizados, key=lambda d: (-d[2], d[0])
)
resultado = [d[0] for d in ordenados[:2]]
```

- A) `['D2', 'D3']`.
- B) `['D3', 'D4']`.
- C) `['D1', 'D3']`.
- D) `['D3', 'D1']`.

### 2.4. Pregunta 4

El generador puede devolver un texto vacío. ¿Qué código Python devuelve `SIN_RESPUESTA` si el texto está vacío o solo contiene caracteres de espacio en blanco y, en otro caso, conserva la respuesta original?

- A) `return texto if texto else 'SIN_RESPUESTA'`
- B) `return texto.strip() if texto.strip() else texto`
- C) `return texto if texto.strip() else 'SIN_RESPUESTA'`
- D) `return texto or 'SIN_RESPUESTA'`

### 2.5. Pregunta 5

El equipo quiere incorporar otra herramienta aprobada al asistente sin cambiar la interfaz que usa su aplicación para descubrir e invocar herramientas. En la arquitectura descrita, señale qué aporta MCP.

- A) Un modelo común para redefinir las claves primarias del almacén documental.
- B) Un protocolo común para que la aplicación descubra herramientas expuestas y solicite su invocación.
- C) Una técnica para ajustar los parámetros del modelo con las consultas de producción.
- D) Un mecanismo de control de versiones para publicar cambios en el esquema de PostgreSQL.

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

- A) `WHERE f.id = :unidad_autorizada`.
- B) `WHERE f.documento_id = :unidad_autorizada`.
- C) `WHERE d.id = :unidad_autorizada`.
- D) `WHERE d.unidad_id = :unidad_autorizada`.

### 2.8. Pregunta 8

El servicio usa un contrato Generador y dos adaptadores que traducen ese contrato a interfaces incompatibles de proveedores. ¿Qué patrón expresa esa adaptación?

- A) Observer.
- B) Singleton.
- C) Composite.
- D) Adapter.

### 2.9. Pregunta 9

Para mostrar una respuesta textual no confiable sin interpretarla como marcado en el elemento HTML destino, ¿qué propiedad es adecuada?

- A) `insertAdjacentHTML`.
- B) `outerHTML`.
- C) `innerHTML`.
- D) `textContent`.

### 2.10. Pregunta 10

La API recibe una solicitud bien formada con credenciales válidas, pero el usuario carece de permiso. No se oculta la existencia del recurso. Indique el código de respuesta que corresponde.

- A) 422.
- B) 401.
- C) 403.
- D) 404.

### 2.11. Pregunta 11

¿Qué devuelve P2 cuando el cliente simulado tarda más de 0,1 segundos y no ocurre ningún otro error?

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

- A) OLTP exclusivamente.
- B) OLAP.
- C) Paginación de memoria.
- D) Procesamiento de interrupciones.

### 2.13. Pregunta 13

Según el diagrama, ¿qué clave primaria identifica una fila de `resumen` y permite que distintas unidades tengan datos del mismo mes?

- A) `(mes)`.
- B) `(unidad_id)`.
- C) `(mes, consultas)`.
- D) `(mes, unidad_id)`.

### 2.14. Pregunta 14

¿Qué total devuelve Q1 para la unidad 1?

```sql
SELECT unidad_id, SUM(consultas) AS total
FROM resumen
GROUP BY unidad_id
ORDER BY unidad_id;
```

- A) 150.
- B) 230.
- C) 180.
- D) 100.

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

En Q3, ¿qué acumulado corresponde a la unidad 2 en febrero?

```sql
SELECT mes, unidad_id, consultas,
       SUM(consultas) OVER (
           PARTITION BY unidad_id
           ORDER BY mes
           ROWS BETWEEN UNBOUNDED PRECEDING
                    AND CURRENT ROW
       ) AS acumulado
FROM resumen
ORDER BY unidad_id, mes;
```

- A) 80.
- B) 260.
- C) 110.
- D) 30.

### 2.17. Pregunta 17

¿Qué número de consultas devuelve Q4 para las filas del mes de enero?

```sql
SELECT SUM(consultas) AS total
FROM resumen
WHERE mes = DATE '2026-01-01';
```

- A) 180.
- B) 80.
- C) 100.
- D) 260.

### 2.18. Pregunta 18

El equipo ha escrito las pruebas del asistente con pytest. Desde la raíz del proyecto, ¿qué comando ejecuta únicamente las pruebas de `tests/test_asistente.py`?

- A) `python -m pytest tests/test_asistente.py`.
- B) `python -m pip show pytest`.
- C) `python -m compileall tests/test_asistente.py`.
- D) `python -m pytest --collect-only tests/test_asistente.py`.

### 2.19. Pregunta 19

Un documento nuevo se incorpora al índice documental, pero el proceso que lo divide en fragmentos todavía no ha empezado. Según el diagrama, ¿es válido guardar ese documento?

- A) No. La relación obliga a crear exactamente un fragmento con el documento.
- B) No. Todo documento necesita como mínimo dos fragmentos.
- C) Sí, pero solo si no pertenece a ninguna unidad.
- D) Sí. El documento puede existir con cero fragmentos.

### 2.20. Pregunta 20

¿Qué criterio de aceptación es más adecuado para comprobar la respuesta cuando no hay documentos autorizados que superen el umbral?

- A) Devuelve un error interno 500 en toda consulta sin fuentes.
- B) Devuelve un estado explícito sin fuentes suficientes y no invoca al generador.
- C) Reduce automáticamente el umbral hasta recuperar un documento restringido.
- D) Siempre genera una respuesta afirmativa, aunque carezca de fuentes.
