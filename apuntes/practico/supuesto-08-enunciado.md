# Supuesto 8. Desarrollo de una aplicación para asignar y revisar expedientes

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado encarga a su equipo de desarrollo una aplicación interna para gestionar la revisión de expedientes. Los responsables asignan expedientes a revisores; estos pueden solicitar subsanaciones, aceptar o rechazar y, finalmente, archivar. El equipo usa UML 2.5.1, Java SE 17 y MVC de servidor. Cada pregunta parte de su situación inicial.

Las altas y los cambios de expediente se registran individualmente en transacciones breves. Para asignar un expediente se elige el de mayor prioridad numérica. Pueden llegar nuevas solicitudes en cualquier momento. Las prioridades de E1, E2 y E3 son 2, 5 y 3 respectivamente.

### Modelo de clases U1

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
    class Expediente {
        -long id
        -String estado
    }
    class Revisor {
        -long id
    }
    class Repositorio {
        <<interface>>
        +buscar(long id) Expediente
        +guardar(Expediente e) void
    }
    class RepositorioSql
    class ServicioExpediente
    Expediente "0..*" -- "0..1" Revisor : asignacion
    Repositorio <|.. RepositorioSql
    ServicioExpediente ..> Repositorio : utiliza
```

El servicio recibe por constructor el contrato `Repositorio`, que admite identificadores positivos válidos. Se estudia separar las operaciones de consulta de las de modificación, para que las vistas de consulta no dependan de la escritura.

El ciclo de revisión U2 arranca en Borrador. Presentar lleva a Presentado; asignar lleva de Presentado a En revisión. Desde En revisión, devolver lleva a Pendiente de subsanación, y corregir devuelve el expediente a Presentado. Desde En revisión, aceptar o rechazar lleva a Aceptado o Rechazado, respectivamente; desde cualquiera de esos dos estados se puede archivar. Un evento no permitido no cambia el estado. T2 intenta archivar inmediatamente después de presentar. Archivar termina el ciclo modelado, pero no borra el registro.

En MVC, el controlador recibe la petición, llama al servicio y selecciona la vista. En U3 el usuario presenta el expediente y el servicio consulta el repositorio para comprobar autorización, existencia y estado. La interacción se modela con un fragmento UML `alt` tras esa comprobación.

El componente de avisos P1 notifica el cambio de estado de forma síncrona después de la validación. Los suscriptores no lanzan excepciones ni modifican la lista de suscripción. En otro módulo, los formatos HTML y PDF tienen cada uno una pareja compatible de presentador y exportador. El historial de edición debe permitir restaurar borradores sin exponer la representación interna de su estado.

El equipo usa TDD y extrae métodos para eliminar duplicación sin cambiar el comportamiento observable. Para el componente con mayor incertidumbre se estudia un ciclo de vida organizado alrededor de la reducción de riesgos.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Qué valor decimal sin signo representa el indicador binario 00010110?

- A) 16.
- B) 26.
- C) 18.
- D) 22.

### 2.2. Pregunta 2

Según el diagrama U1, ¿qué relación existe entre Expediente y Revisor?

- A) Composición.
- B) Asociación.
- C) Generalización.
- D) Realización.

### 2.3. Pregunta 3

Según U1, ¿cuántos expedientes puede revisar un Revisor?

- A) Como máximo uno.
- B) De cero a muchos.
- C) Exactamente uno.
- D) De uno a muchos.

### 2.4. Pregunta 4

Un expediente de U1 ya está asociado a un revisor. Se propone añadirle un segundo revisor sin sustituir el primero. Señale la decisión que respeta la multiplicidad del modelo.

- A) Rechazarlo: un expediente puede tener como máximo un revisor a la vez.
- B) Aceptarlo: un expediente admite cualquier número de revisores.
- C) Rechazarlo: los revisores no pueden estar asociados a expedientes presentados.
- D) Aceptarlo solo si los dos revisores no tienen asignado ningún otro expediente.

### 2.5. Pregunta 5

¿Qué estructura resulta adecuada para extraer repetidamente el expediente con mayor prioridad, permitiendo nuevas inserciones?

- A) Cola FIFO sin ordenar.
- B) Cola de prioridad implementada con un montículo máximo.
- C) Pila LIFO.
- D) Lista enlazada sin ordenar con extracción siempre por la cabeza.

### 2.6. Pregunta 6

¿Qué estado alcanza el expediente en U2 tras los eventos presentar, asignar, devolver y corregir, en ese orden?

- A) En revisión.
- B) Archivado.
- C) Borrador.
- D) Presentado.

### 2.7. Pregunta 7

En U3, tras comprobar el expediente, el servicio distingue el resultado válido del que no supera la comprobación. Indique qué significa el fragmento `alt` empleado para modelarlo.

- A) Dos alternativas de interacción según el resultado de la comprobación.
- B) Dos interacciones que se ejecutan siempre en paralelo.
- C) Una repetición obligatoria de ambos caminos.
- D) Una declaración de herencia entre participantes.

### 2.8. Pregunta 8

El servicio de negocio recibe un contrato Repositorio en lugar de construir un repositorio SQL concreto. ¿Qué principio SOLID se aplica de forma directa?

- A) Responsabilidad única (SRP).
- B) Inversión de dependencias (DIP).
- C) Sustitución de Liskov (LSP).
- D) Segregación de interfaces (ISP).

### 2.9. Pregunta 9

¿Qué principio SOLID recomienda separar el contrato de consulta del contrato de modificación para que un cliente de solo lectura no dependa de operaciones de escritura?

- A) Segregación de interfaces (ISP).
- B) Inversión de dependencias (DIP).
- C) Abierto/cerrado (OCP).
- D) Sustitución de Liskov (LSP).

### 2.10. Pregunta 10

Una implementación de Repositorio rechaza identificadores positivos admitidos por el contrato, sin que este autorice esa restricción. ¿Qué principio se vulnera específicamente al sustituir la implementación original?

- A) Abierto/cerrado (OCP).
- B) Responsabilidad única (SRP).
- C) Segregación de interfaces (ISP).
- D) Sustitución de Liskov (LSP).

### 2.11. Pregunta 11

Con `Repositorio r` inyectado en el servicio, ¿qué cuerpo de método Java respeta el contrato de consulta mostrado en U1 y devuelve el expediente obtenido por identificador?

- A) `return r.guardar(id);`
- B) `return new Repositorio();`
- C) `return r.buscar();`
- D) `return r.buscar(id);`

### 2.12. Pregunta 12

¿Qué patrón GoF representa P1, donde un objeto notifica a los suscriptores registrados al cambiar el estado?

En P1, el notificador conserva las funciones suscritas y las invoca en orden de alta.

- A) Builder.
- B) Prototype.
- C) Observer.
- D) Bridge.

### 2.13. Pregunta 13

¿Qué salida produce P1 tras las operaciones indicadas?

```java
import java.util.ArrayList;
import java.util.List;
import java.util.function.Consumer;

class NotificadorEstado {
    private String estado = "PRESENTADO";
    private final List<Consumer<String>> observadores =
        new ArrayList<>();

    void suscribir(Consumer<String> observador) {
        observadores.add(observador);
    }

    void cambiar(String nuevoEstado) {
        estado = nuevoEstado;
        for (Consumer<String> observador : observadores) {
            observador.accept(estado);
        }
    }
}
```

```java
NotificadorEstado n = new NotificadorEstado();
n.suscribir(s -> System.out.println("A:" + s));
n.suscribir(s -> System.out.println("B:" + s));
n.cambiar("REVISION");
```

- A) `B:REVISION` y después `A:REVISION`.
- B) Solo `A:REVISION`.
- C) `A:REVISION` y después `B:REVISION`.
- D) `A:PRESENTADO` y después `B:PRESENTADO`.

### 2.14. Pregunta 14

El equipo encapsula la creación de una familia de componentes compatibles de presentación y exportación para cada formato. ¿Qué patrón se ajusta a ese objetivo?

- A) Abstract Factory.
- B) Command.
- C) Memento.
- D) Iterator.

### 2.15. Pregunta 15

¿Qué patrón permite guardar una instantánea del estado interno de un expediente para restaurarla posteriormente sin exponer su representación interna al historial?

- A) Facade.
- B) Flyweight.
- C) Memento.
- D) Visitor.

### 2.16. Pregunta 16

En la arquitectura MVC descrita, ¿qué componente recibe la acción del usuario, invoca el servicio y selecciona la vista?

- A) Controlador.
- B) Motor de base de datos.
- C) Vista.
- D) Modelo de datos exclusivamente.

### 2.17. Pregunta 17

El equipo extrae un método privado para eliminar duplicación, conservando el comportamiento observable. ¿Cómo se denomina esa técnica?

- A) Prueba de aceptación.
- B) Refactorización.
- C) Cambio funcional.
- D) Reingeniería de requisitos exclusivamente.

### 2.18. Pregunta 18

El gestor usa Maven y JUnit. ¿Qué fase permite ejecutar sus pruebas unitarias sin pasar por la fase de empaquetado?

- A) `test`.
- B) `compile`.
- C) `package`.
- D) `deploy`.

### 2.19. Pregunta 19

La comprobación duplicada se extrajo a un método privado y todavía no se ejecutó `git add`. ¿Qué comando muestra la diferencia entre el directorio de trabajo y el índice para ese archivo?

- A) `git diff --staged -- ServicioExpediente.java`
- B) `git diff -- ServicioExpediente.java`
- C) `git log -- ServicioExpediente.java`
- D) `git ls-files -- ServicioExpediente.java`

### 2.20. Pregunta 20

En T2, ¿qué técnica de pruebas de caja negra permite derivar casos a partir de las transiciones válidas e inválidas de U2?

- A) Análisis estático de tipos.
- B) Cobertura de sentencias.
- C) Cobertura de ramas del código fuente.
- D) Pruebas de transición de estados.
