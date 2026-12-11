# Supuesto 15. Desarrollo de una aplicación para registrar y aprobar solicitudes internas de material

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado encarga el desarrollo de una aplicación interna de solicitudes de material. Los responsables revisan y aprueban las peticiones de los empleados antes de remitirlas al almacén. El equipo organiza el desarrollo, las pruebas y la entrega con Métrica v3, UML 2.5.1, Scrum según la guía de 2020, Kanban y Git. Cada pregunta es independiente salvo indicación expresa.

El equipo mantiene la trazabilidad entre requisitos, entregables y elementos de configuración. Antes del diseño detallado se revisan las necesidades y el modelo de análisis. El diseño define la arquitectura y las interfaces.

En Sprints de dos semanas, el registro (HU-01), el cálculo (HU-02) y los avisos (HU-03) cumplen la Definition of Done; la aprobación (HU-04) queda pendiente de verificación. En el tablero hay cinco tarjetas pendientes y doce terminadas. En desarrollo hay tres tarjetas, con límite de tres, y en revisión dos, con límite de dos. Las doce terminadas corresponden a seis días laborables.

### Modelo de diseño

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#174A9C'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    tertiaryColor: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
    classText: '#000000'
  class:
    htmlLabels: false
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Solicitud {
        -int id
        +agregarLinea()
    }
    class LineaSolicitud {
        -int cantidad
    }
    class Notificador {
        <<interface>>
        +enviar()
    }
    class NotificadorCorreo {
        +enviar()
    }
    class NotificadorInterno {
        +enviar()
    }
    class ServicioSolicitud {
        +tramitar()
    }
    Solicitud "1" *-- "1..*" LineaSolicitud
    Notificador <|.. NotificadorCorreo
    Notificador <|.. NotificadorInterno
    ServicioSolicitud ..> Notificador : utiliza
```

`ServicioSolicitud` puede elegir en tiempo de ejecución entre varios algoritmos de prioridad que implementan el mismo contrato. Delega el cálculo en el algoritmo elegido.

La rama publicada `main` tiene los commits `c1`, `c2` y `c3`, en ese orden. Se quiere deshacer el cambio de `c2` sin conflictos ni reescribir el historial. En la rama `feature/validacion`, el cambio de `Validador.java` está en el índice; el de `Solicitud.java`, sin preparar; y `notas.txt` no está seguido.

### Integración y entrega continua

La canalización compila, ejecuta las pruebas unitarias, ejecuta las pruebas de integración, empaqueta el artefacto y lo despliega en el entorno de pruebas. Cada etapa exige el éxito de la anterior, sin excepciones. En producción se mantiene una aprobación manual tras superar los controles.

### Pruebas y calidad

En cada línea de material, la cantidad válida es un entero de 1 a 100, incluidos ambos extremos. Las dos clases inválidas son los enteros por debajo y por encima de ese intervalo. Las pruebas ejecutaron 16 de 20 sentencias y 6 de 8 ramas. Para F1 se cuenta un punto inicial más uno por cada `if` o `while`; no hay decisiones compuestas ni excepciones explícitas. Tras corregir el validador se repite el caso defectuoso y se comprueba que las demás funciones conservan su comportamiento.

## 2. Cuestionario

### 2.1. Pregunta 1

El diagrama permite cambiar cómo se envían los avisos. ¿Qué tipo debería declarar el campo de `ServicioSolicitud` que recibe el notificador por constructor?

- A) `Notificador`.
- B) `NotificadorCorreo`.
- C) `LineaSolicitud`.
- D) `Solicitud`.

### 2.2. Pregunta 2

El atributo `cantidad` de `LineaSolicitud` es privado. ¿Qué método Java permite consultarlo sin añadir una operación pública de escritura?

```java
private int cantidad;
```

- A) `public void setCantidad(int valor) { cantidad = valor; }`
- B) `public int getCantidad() { return 0; }`
- C) `public void getCantidad() { cantidad = 0; }`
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

- A) Se considera terminada si se ha consumido el tiempo previsto.
- B) Se elimina definitivamente del Product Backlog.
- C) Se incorpora al Incremento con una nota de advertencia.
- D) No forma parte del Incremento; vuelve al Product Backlog para consideración futura.

### 2.7. Pregunta 7

Según los límites del tablero Kanban, ¿qué debe hacerse antes de incorporar una cuarta tarjeta a la columna En desarrollo, si se mantiene el límite WIP?

- A) Iniciar la cuarta tarjeta porque el límite solo afecta a tareas finalizadas.
- B) Aumentar automáticamente el límite a cuatro.
- C) Mover una tarjeta a Terminado sin realizar su trabajo.
- D) Liberar capacidad en esa columna; no iniciar otra tarjeta mientras esté en el límite.

### 2.8. Pregunta 8

Cada línea expone `getCantidad()`. ¿Qué devuelve esta expresión con cantidades 1, 4 y 2, en ese orden?

```java
lineas.stream()
    .mapToInt(LineaSolicitud::getCantidad)
    .filter(c -> c >= 2)
    .sum();
```

- A) `7`.
- B) `2`.
- C) `4`.
- D) `6`.

### 2.9. Pregunta 9

En el diagrama UML de clases, ¿qué relación existe entre Notificador y NotificadorCorreo?

- A) Realización de interfaz.
- B) Generalización entre dos clases concretas.
- C) Composición.
- D) Agregación compartida.

### 2.10. Pregunta 10

Se pretende guardar una `Solicitud` nueva con su colección de líneas vacía. Según el diagrama UML, indique cuántas líneas deben añadirse como mínimo para respetar la multiplicidad.

- A) Una.
- B) Un número ilimitado obligatorio.
- C) Dos.
- D) Cero.

### 2.11. Pregunta 11

¿Qué implica la composición entre Solicitud y LineaSolicitud, de acuerdo con el modelo definido?

- A) Una línea pertenece simultáneamente a cualquier número de solicitudes.
- B) Las dos clases son subclases de una interfaz común.
- C) Una línea pertenece de forma exclusiva a una solicitud compuesta, que controla su ciclo de vida.
- D) Las líneas no pueden tener atributos propios.

### 2.12. Pregunta 12

El ServicioSolicitud permite intercambiar el algoritmo de cálculo de prioridad mediante implementaciones de un contrato común. ¿Qué patrón representa esta decisión?

- A) Singleton.
- B) Facade.
- C) Composite.
- D) Strategy.

### 2.13. Pregunta 13

En Git, ¿qué comando genera una confirmación nueva que invierte los cambios introducidos por el commit c2, sin reescribir los commits publicados?

- A) `git checkout c2`
- B) `git commit --amend`
- C) `git revert c2`
- D) `git reset --hard c1`

### 2.14. Pregunta 14

En la rama feature/validacion, ¿qué comando muestra los cambios preparados en el área de staging que todavía no se han confirmado?

- A) `git branch --list`
- B) `git diff --cached`
- C) `git log --oneline`
- D) `git diff`

### 2.15. Pregunta 15

Si se inicia la canalización del apartado «Integración y entrega continua» y las pruebas unitarias fallan, ¿qué etapas posteriores se ejecutan según las dependencias descritas?

- A) Empaquetado y despliegue, pero no integración.
- B) Ninguna de las etapas de integración, empaquetado y despliegue.
- C) Solo despliegue.
- D) Todas, porque el fallo no afecta a jobs dependientes.

### 2.16. Pregunta 16

La canalización deja un artefacto probado listo para producción, pero exige una aprobación manual para desplegarlo allí. ¿Cómo se clasifica la puesta en producción descrita?

- A) Despliegue continuo, porque ya se automatizan las pruebas.
- B) Entrega continua, porque queda una decisión manual antes de desplegar a producción.
- C) Solo integración continua, porque un artefacto probado nunca puede considerarse desplegable.
- D) Despliegue continuo, porque también se ha desplegado automáticamente en pruebas.

### 2.17. Pregunta 17

Para el campo cantidad, cuyo dominio válido es de 1 a 100 inclusive, ¿qué conjunto representa las clases de equivalencia válida y las dos inválidas mediante un valor por clase?

- A) 10, 20, 30.
- B) 0, 1, 100.
- C) 1, 50, 100.
- D) 0, 50, 101.

### 2.18. Pregunta 18

Con los resultados de cobertura del apartado «Pruebas y calidad», ¿qué porcentaje de cobertura de ramas se ha alcanzado?

- A) 60 %.
- B) 75 %.
- C) 80 %.
- D) 100 %.

### 2.19. Pregunta 19

¿Qué complejidad ciclomática tiene el fragmento F1 según la regla indicada en el enunciado?

```java
public static int calcular(int unidades, boolean urgente) {
    int puntos = 0;

    if (urgente) {
        puntos += 5;
    }

    if (unidades > 50) {
        puntos += 2;
    }

    while (unidades > 10) {
        puntos++;
        unidades -= 10;
    }

    return puntos;
}
```

- A) 5.
- B) 2.
- C) 4.
- D) 3.

### 2.20. Pregunta 20

Tras corregir el defecto de validación, ¿qué prueba pretende detectar efectos no deseados sobre funcionalidades que antes funcionaban correctamente?

- A) Prueba de regresión.
- B) Prueba de aceptación exclusivamente.
- C) Prueba de instalación exclusivamente.
- D) Prueba de carga exclusivamente.
