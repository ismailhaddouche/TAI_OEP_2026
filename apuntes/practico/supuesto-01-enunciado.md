# Supuesto 1. Desarrollo de una aplicación para gestionar pedidos y existencias de material

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El servicio de informática de un organismo de la Administración General del Estado recibe el encargo de desarrollar una aplicación para solicitar material del almacén. La aplicación registra pedidos, consulta productos, calcula importes y actualiza existencias al confirmar las operaciones. Se utiliza PostgreSQL 17 y, para integrar un sistema heredado, Oracle Database 19c con PL/SQL en una base independiente. Cada pregunta parte de los datos iniciales. Los importes son euros enteros, sin impuestos ni descuentos.

### Modelo inicial

`R(pedido_id, producto_id, cantidad, unidad_id, unidad_nombre, producto_nombre, precio)` tiene atributos atómicos. Sus únicas dependencias funcionales de partida son `pedido_id → unidad_id`, `unidad_id → unidad_nombre`, `producto_id → producto_nombre, precio` y `(pedido_id, producto_id) → cantidad`. Los nombres no son únicos.

### Modelo relacional y datos

![Esquema relacional de unidades, pedidos, productos y líneas](./diagramas/supuesto-01-modelo-relacional.svg)

Las claves foráneas del diagrama son obligatorias; la tabla auxiliar `revision` admite una unidad nula. Para confirmar un pedido debe haber al menos una línea. Cantidad y precio son positivos; el stock no es negativo.

**Unidades y pedidos.** La unidad 1 (Registro) tiene los pedidos 101 `APROBADO` y 102 `PENDIENTE`; la 2 (Personal), el 103 `PENDIENTE`; la 3 (Informática), el 104 `APROBADO`; y la 4 (Archivo), ninguno.

**Productos (precio; stock).** 10, Carpeta (10 €; 20); 20, Tóner (30 €; 15); 30, Caja (10 €; 25); 40, Cable (20 €; 12).

**Líneas (producto × cantidad).** Pedido 101: 10 × 2 y 20 × 1; 102: 20 × 1; 103: 10 × 2; 104: 10 × 2, 30 × 2 y 40 × 1. En `revision`, la fila 1 referencia a la unidad 1 y la fila 2 tiene `unidad_id = NULL`.

La vista ordinaria `v_pedidos_aprobados` muestra `id` y `unidad_id` de los pedidos aprobados. T1 se ejecuta sin errores ni escrituras concurrentes. En Oracle las columnas son equivalentes y los objetos ya están creados; los identificadores generados no colisionan. La barra final de los fragmentos Oracle es un separador de SQL*Plus.

## 2. Cuestionario

### 2.1. Pregunta 1

Al revisar el listado de pedidos, el SGBD compara planes con distintos órdenes de unión y métodos de acceso. Indique qué componente decide el plan que se utilizará.

- A) El gestor de búferes.
- B) El gestor de bloqueos.
- C) El catálogo del sistema.
- D) El optimizador de consultas.

### 2.2. Pregunta 2

La aplicación registra y confirma altas individuales, con actualizaciones frecuentes de existencias. Clasifique la carga habitual de ese módulo.

- A) Análisis multidimensional de datos históricos.
- B) Carga periódica de un almacén mediante ETL.
- C) Procesamiento de transacciones en línea (OLTP).
- D) Reprocesamiento masivo por lotes de pedidos ya cerrados.

### 2.3. Pregunta 3

Para versionar y ejecutar en orden los cambios de esquema de PostgreSQL, ¿qué herramienta es la más adecuada?

- A) Flyway.
- B) pgAdmin Query Tool.
- C) Grafana.
- D) JMeter.

### 2.4. Pregunta 4

¿Cuál es la clave candidata de la relación inicial R, atendiendo exclusivamente a las dependencias funcionales indicadas?

- A) pedido_id.
- B) (unidad_id, producto_id).
- C) producto_id.
- D) (pedido_id, producto_id).

### 2.5. Pregunta 5

¿Cuál es la primera forma normal que R incumple debido a las dependencias parciales respecto de su clave compuesta?

- A) Primera forma normal (1FN).
- B) Ninguna: ya está en 3FN.
- C) Solo cuarta forma normal (4FN).
- D) Segunda forma normal (2FN).

### 2.6. Pregunta 6

¿Qué dependencia provoca una dependencia transitiva desde pedido_id hacia unidad_nombre en una relación que conserve los tres atributos?

- A) cantidad → unidad_id.
- B) unidad_nombre → pedido_id.
- C) unidad_id → unidad_nombre.
- D) producto_id → cantidad.

### 2.7. Pregunta 7

Según el modelo lógico, ¿qué restricción evita dos líneas del mismo producto dentro de un mismo pedido sin impedir que ese producto aparezca en otros pedidos?

- A) Clave primaria formada solo por producto_id en linea.
- B) UNIQUE (pedido_id) en linea.
- C) Clave primaria compuesta (pedido_id, producto_id) en linea.
- D) Clave foránea de cantidad a producto.id.

### 2.8. Pregunta 8

¿Qué identificadores devuelve Q1, en el orden establecido?

```sql
SELECT u.id
FROM unidad u
WHERE NOT EXISTS (
    SELECT 1
    FROM pedido p
    WHERE p.unidad_id = u.id
      AND p.estado = 'APROBADO'
)
ORDER BY u.id;
```

- A) 2, 3, 4.
- B) 4 únicamente.
- C) 1, 3.
- D) 2, 4.

### 2.9. Pregunta 9

¿Qué valor tiene la columna `total` en la fila de la unidad 4 que devuelve Q2?

```sql
SELECT u.id, COUNT(p.id) AS total
FROM unidad u
LEFT JOIN pedido p ON p.unidad_id = u.id
GROUP BY u.id
ORDER BY u.id;
```

- A) No aparece ninguna fila.
- B) NULL.
- C) 1.
- D) 0.

### 2.10. Pregunta 10

¿Qué valor devuelve Q3 para el pedido 101?

```sql
SELECT l.pedido_id, SUM(l.cantidad * p.precio) AS importe
FROM linea l
JOIN producto p ON p.id = l.producto_id
GROUP BY l.pedido_id
ORDER BY l.pedido_id;
```

- A) 60.
- B) 30.
- C) 70.
- D) 50.

### 2.11. Pregunta 11

¿Qué pedidos devuelve Q4, ordenados por id?

```sql
SELECT l.pedido_id
FROM linea l
JOIN producto p ON p.id = l.producto_id
GROUP BY l.pedido_id
HAVING SUM(l.cantidad * p.precio) >= 50
ORDER BY l.pedido_id;
```

- A) 104 únicamente.
- B) 101, 104.
- C) 102, 103.
- D) 101, 102, 104.

### 2.12. Pregunta 12

¿Qué devuelve Q5, en el orden indicado?

```sql
SELECT producto_id FROM linea WHERE pedido_id = 101
INTERSECT
SELECT producto_id FROM linea WHERE pedido_id = 102
ORDER BY producto_id;
```

- A) 10, 20, 30, 40.
- B) 10, 30.
- C) 20.
- D) 10, 20.

### 2.13. Pregunta 13

¿Qué filas devuelve Q6?

```sql
SELECT id
FROM unidad
WHERE id NOT IN (SELECT unidad_id FROM revision)
ORDER BY id;
```

- A) 2 y 4.
- B) Todas las unidades.
- C) 4 únicamente.
- D) Ninguna.

### 2.14. Pregunta 14

¿Qué rango asigna DENSE_RANK en Q7 a los pedidos 102 y 103, respectivamente?

```sql
WITH importes AS (
    SELECT l.pedido_id, SUM(l.cantidad * p.precio) AS total
    FROM linea l
    JOIN producto p ON p.id = l.producto_id
    GROUP BY l.pedido_id
)
SELECT pedido_id, total,
       DENSE_RANK() OVER (ORDER BY total DESC) AS rango
FROM importes
ORDER BY rango, pedido_id;
```

- A) 3 y 4.
- B) 3 y 3.
- C) 4 y 5.
- D) 2 y 3.

### 2.15. Pregunta 15

¿Qué total devuelve Q8?

```sql
WITH cantidades AS (
    SELECT producto_id, SUM(cantidad) AS total
    FROM linea
    GROUP BY producto_id
)
SELECT SUM(c.total) AS unidades
FROM cantidades c
JOIN producto p ON p.id = c.producto_id
WHERE p.precio < 15;
```

- A) 12.
- B) 8.
- C) 6.
- D) 10.

### 2.16. Pregunta 16

El equipo quiere ver el plan estimado de Q3 sin ejecutarla en PostgreSQL. ¿Qué debe anteponer a la consulta?

- A) `EXPLAIN ANALYZE`.
- B) `PREPARE`.
- C) `EXPLAIN`.
- D) `VACUUM ANALYZE`.

### 2.17. Pregunta 17

Tras ejecutar T1, ¿qué existencias quedan en los productos 10 y 20 respectivamente?

```sql
BEGIN;

UPDATE producto
SET stock = stock - 2
WHERE id = 10;

SAVEPOINT antes_segundo;

UPDATE producto
SET stock = stock - 1
WHERE id = 20;

ROLLBACK TO SAVEPOINT antes_segundo;
COMMIT;
```

- A) 18 y 14.
- B) 18 y 15.
- C) 20 y 14.
- D) 20 y 15.

### 2.18. Pregunta 18

El disparador Oracle O1 está desplegado y `pedido_seq` no se ha usado aún. Se inserta primero un pedido con `id` nulo y después otro con `id = 2000`. Si ambas inserciones son válidas, ¿qué identificadores se guardan, respectivamente?

```sql
CREATE SEQUENCE pedido_seq
    START WITH 1000
    INCREMENT BY 1
    NOCYCLE;

CREATE OR REPLACE TRIGGER tr_pedido_id
BEFORE INSERT ON pedido
FOR EACH ROW
BEGIN
    IF :NEW.id IS NULL THEN
        :NEW.id := pedido_seq.NEXTVAL;
    END IF;
END;
/
```

- A) 1000 y 2000.
- B) 1000 y 1001.
- C) 2000 y 1000.
- D) 1001 y 2000.

### 2.19. Pregunta 19

Antes de aplicar la migración de pedidos en PostgreSQL, ¿qué utilidad genera un volcado lógico de una base de datos?

- A) `pg_restore`.
- B) `pg_dump`.
- C) `pg_isready`.
- D) `pg_basebackup`.

### 2.20. Pregunta 20

Se llama al procedimiento O2 con un identificador de pedido que no tiene líneas. La variable que el invocador pasa como `p_total` valía 99. Sin otras filas ni errores, ¿qué valor recibe al terminar la llamada?

```sql
CREATE OR REPLACE PROCEDURE calcular_total (
    p_id IN NUMBER,
    p_total OUT NUMBER
) AS
BEGIN
    SELECT NVL(SUM(l.cantidad * p.precio), 0)
    INTO p_total
    FROM linea l
    JOIN producto p ON p.id = l.producto_id
    WHERE l.pedido_id = p_id;
END;
/
```

- A) `NULL`.
- B) `0`.
- C) `99`.
- D) No recibe ningún valor: se lanza `NO_DATA_FOUND`.
