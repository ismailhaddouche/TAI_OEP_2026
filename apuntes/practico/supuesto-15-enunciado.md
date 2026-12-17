# Supuesto 15. Desarrollo de una aplicación para registrar y aprobar solicitudes internas de material

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado encarga el desarrollo de una aplicación interna de solicitudes de material. Los responsables revisan y aprueban las peticiones de los empleados antes de remitirlas al almacén. El equipo organiza el desarrollo, las pruebas y la entrega con Métrica v3, UML 2.5.1, Scrum según la guía de 2020, Kanban y Git. Cada pregunta es independiente salvo indicación expresa.

El equipo mantiene la trazabilidad entre requisitos, entregables y elementos de configuración. Antes del diseño detallado se revisan las necesidades y el modelo de análisis. El diseño define la arquitectura y las interfaces.

En Sprints de dos semanas, el registro (HU-01), el cálculo (HU-02) y los avisos (HU-03) cumplen la Definition of Done; la aprobación (HU-04) queda pendiente de verificación. En el tablero hay cinco tarjetas pendientes y doce terminadas. En desarrollo hay tres tarjetas, con límite de tres, y en revisión dos, con límite de dos. Las doce terminadas corresponden a seis días laborables.

### Modelo de diseño

![Modelo UML de clases de solicitudes de material](./diagramas/supuesto-15-clases-material.svg)

`ServicioSolicitud` puede elegir en tiempo de ejecución entre varios algoritmos de prioridad que implementan el mismo contrato. Delega el cálculo en el algoritmo elegido.

La rama publicada `main` contiene `c1`, el commit de fusión `c2` y, después, `c3`. El primer padre de `c2` es `c1` y su segundo padre es la punta de la rama incorporada. `c3` cambia archivos independientes de la fusión. El equipo trabaja en `main` con el árbol y el índice limpios.

### Integración y entrega continua

La canalización compila, ejecuta las pruebas unitarias, ejecuta las pruebas de integración, empaqueta el artefacto y lo despliega en el entorno de pruebas. Cada etapa exige el éxito de la anterior, sin excepciones. En producción se mantiene una aprobación manual tras superar los controles.

### Pruebas y calidad

En cada línea de material, la cantidad válida es un entero de 1 a 100, incluidos ambos extremos. Las dos clases inválidas son los enteros por debajo y por encima de ese intervalo. Las pruebas ejecutaron 16 de 20 sentencias y 6 de 8 ramas. Tras corregir el validador se repite el caso defectuoso y se comprueba que las demás funciones conservan su comportamiento.

## 2. Cuestionario

### 2.1. Pregunta 1

El diagrama permite cambiar cómo se envían los avisos. ¿Qué tipo debería declarar el campo de `ServicioSolicitud` que recibe el notificador por constructor?

- A) `Notificador`.
- B) `NotificadorCorreo`.
- C) `NotificadorInterno`.
- D) `ServicioSolicitud`.

### 2.2. Pregunta 2

El atributo `cantidad` de `LineaSolicitud` es privado. ¿Qué método Java permite consultarlo sin añadir una operación pública de escritura?

```java
private int cantidad;
```

- A) `public int getCantidad(int cantidad) { return cantidad; }`
- B) `public int getCantidad() { return 0; }`
- C) `public int getCantidad() { return ++cantidad; }`
- D) `public int getCantidad() { return cantidad; }`

### 2.3. Pregunta 3

El método de edición debe rechazar las cantidades menores que 1 o mayores que 100. ¿Qué condición identifica únicamente las cantidades no válidas?

- A) `cantidad < 1 && cantidad > 100`
- B) `cantidad <= 1 || cantidad >= 100`
- C) `cantidad < 1 || cantidad > 100`
- D) `cantidad >= 1 && cantidad <= 100`

### 2.4. Pregunta 4

El equipo exporta las solicitudes a un fichero de registros consecutivos de 24 bytes, sin cabecera. Si los índices empiezan en cero, ¿en qué desplazamiento comienza el registro de índice 3?

- A) 24 bytes.
- B) 48 bytes.
- C) 96 bytes.
- D) 72 bytes.

### 2.5. Pregunta 5

La compilación y las pruebas arrancan como dos procesos independientes del sistema operativo. ¿Qué conjunto de direcciones puede usar cada proceso de forma independiente, aunque ambos puedan mapear una misma región física?

- A) El espacio de direcciones virtual de cada proceso.
- B) Los núcleos del procesador.
- C) El sistema de archivos.
- D) La memoria física gestionada por el sistema operativo.

### 2.6. Pregunta 6

La tarea HU-04 no satisface la Definition of Done al terminar el Sprint. ¿Qué tratamiento corresponde según Scrum 2020?

- A) No forma parte del Incremento y vuelve al Product Backlog.
- B) Se retira del Product Backlog y se trata como incidencia.
- C) Se incorpora al Incremento si el Product Owner lo aprueba.
- D) Se incorpora al Incremento como trabajo pendiente de verificación.

### 2.7. Pregunta 7

Según los límites del tablero Kanban, ¿qué debe hacerse antes de incorporar una cuarta tarjeta a la columna En desarrollo, si se mantiene el límite WIP?

- A) Iniciar la cuarta tarjeta y dejarla bloqueada.
- B) Aumentar el límite de la columna.
- C) Mover una tarjeta pendiente directamente a Terminado.
- D) Liberar una posición de En desarrollo antes de iniciar otra.

### 2.8. Pregunta 8

Con `lineas` de tipo `List<LineaSolicitud>` y un método `getCantidad()` que devuelve `int`, ¿qué expresión Java obtiene la suma de las cantidades mayores o iguales a 2?

- A) `lineas.stream().mapToInt(LineaSolicitud::getCantidad).filter(c -> c >= 2).count()`
- B) `lineas.stream().mapToInt(LineaSolicitud::getCantidad).filter(c -> c > 2).sum()`
- C) `lineas.stream().mapToInt(LineaSolicitud::getCantidad).filter(c -> c >= 2).sum()`
- D) `lineas.stream().mapToInt(LineaSolicitud::getCantidad).filter(c -> c < 2).sum()`

### 2.9. Pregunta 9

En el diagrama UML de clases, ¿qué relación existe entre Notificador y NotificadorCorreo?

- A) Realización de interfaz.
- B) Generalización entre dos clases concretas.
- C) Composición.
- D) Agregación compartida.

### 2.10. Pregunta 10

Se pretende guardar una `Solicitud` nueva con su colección de líneas vacía. Según el diagrama UML, indique cuántas líneas deben añadirse como mínimo para respetar la multiplicidad.

- A) Tres.
- B) Una.
- C) Dos.
- D) Cero.

### 2.11. Pregunta 11

¿Qué implica la composición entre Solicitud y LineaSolicitud, de acuerdo con el modelo definido?

- A) Cada línea puede pertenecer simultáneamente a varias solicitudes.
- B) La asociación no impone propiedad exclusiva sobre la línea.
- C) Cada línea tiene una única solicitud compuesta como propietaria.
- D) Cada línea puede sustituir a la solicitud por herencia.

### 2.12. Pregunta 12

El ServicioSolicitud permite intercambiar el algoritmo de cálculo de prioridad mediante implementaciones de un contrato común. ¿Qué patrón representa esta decisión?

- A) Singleton.
- B) Facade.
- C) Composite.
- D) Strategy.

### 2.13. Pregunta 13

¿Qué comando crea en `main` un commit nuevo que deshace los cambios incorporados por la fusión `c2`, tomando la versión previa de `main` como referencia y conservando los cambios de `c3`?

- A) `git revert -m 2 c2`
- B) `git revert c2`
- C) `git revert -m 1 c2`
- D) `git revert --no-commit -m 1 c2`

### 2.14. Pregunta 14

El equipo quiere automatizar las fases de compilación y pruebas de la aplicación mediante una plataforma de integración continua con canalizaciones declarativas basadas en Groovy, organizadas mediante los bloques `pipeline`, `agent`, `stages` y `steps`. ¿Qué herramienta utiliza este modelo?

- A) GitLab CI/CD.
- B) Jenkins.
- C) GitHub Actions.
- D) Azure Pipelines.

### 2.15. Pregunta 15

Si se inicia la canalización del apartado «Integración y entrega continua» y las pruebas unitarias fallan, ¿qué etapas posteriores se ejecutan según las dependencias descritas?

- A) Empaquetado y despliegue, pero no integración.
- B) Ninguna de las etapas posteriores.
- C) Solo despliegue.
- D) Todas las etapas posteriores.

### 2.16. Pregunta 16

La canalización deja un artefacto probado listo para producción, pero exige una aprobación manual para desplegarlo allí. ¿Cómo se clasifica la puesta en producción descrita?

- A) Despliegue continuo.
- B) Entrega continua.
- C) Integración continua sin entrega.
- D) Publicación manual de código fuente.

### 2.17. Pregunta 17

Para el campo cantidad, cuyo dominio válido es de 1 a 100 inclusive, ¿qué conjunto representa las clases de equivalencia válida y las dos inválidas mediante un valor por clase?

- A) 10, 20, 30.
- B) 0, 1, 100.
- C) 0, 50, 101.
- D) 1, 50, 100.

### 2.18. Pregunta 18

Con los resultados de cobertura del apartado «Pruebas y calidad», ¿qué porcentaje de cobertura de ramas se ha alcanzado?

- A) 60 %.
- B) 75 %.
- C) 80 %.
- D) 100 %.

### 2.19. Pregunta 19

Antes de integrar un cambio, el equipo desea analizar estáticamente el código Java y aplicar un umbral de calidad (quality gate) basado en defectos, vulnerabilidades y mantenibilidad. ¿Qué plataforma está especializada en ese análisis?

- A) JaCoCo.
- B) Apache JMeter.
- C) SonarQube.
- D) Nexus Repository.

### 2.20. Pregunta 20

Tras corregir el defecto de validación, ¿qué prueba pretende detectar efectos no deseados sobre funcionalidades que antes funcionaban correctamente?

- A) Prueba de regresión.
- B) Prueba de aceptación.
- C) Prueba de instalación.
- D) Prueba de carga.
