# Tema 4. Diseño y programación orientada a objetos. Elementos y componentes software: objetos, clases, herencia, métodos, sobrecarga. Ventajas e inconvenientes. Patrones de diseño y lenguaje de modelado unificado (UML).

**Bloque III. Desarrollo de sistemas**

## 1. Fundamentos del diseño y la programación orientada a objetos

### 1.1. Del programa estructurado al modelo de objetos

<mark>La <u>programación orientada a objetos</u> (POO, Object-Oriented Programming u OOP) organiza el software mediante objetos que mantienen estado y ofrecen operaciones para colaborar entre sí.</mark> Una clase describe un conjunto de objetos con propiedades y comportamiento comunes. El diseño orientado a objetos decide qué responsabilidades corresponden a cada objeto y cómo se relacionan.

| Enfoque | Organización principal |
| --- | --- |
| Procedimental | Funciones y procedimientos que operan sobre datos. |
| Orientado a objetos | Objetos con estado y responsabilidades que colaboran mediante operaciones. |
| Funcional | Composición de funciones y transformación de valores; favorece la inmutabilidad. |

Java y C# son lenguajes multiparadigma. UML es independiente del lenguaje de implementación.

### 1.2. Abstracción, encapsulación, herencia y polimorfismo

| Principio | Significado | Ejemplo |
| --- | --- | --- |
| <mark>Abstracción</mark> | <mark>Seleccionar propiedades y operaciones relevantes y omitir detalles innecesarios.</mark> | <mark>Una matrícula permite calificar sin representar toda la información personal del alumno.</mark> |
| <mark>Encapsulación</mark> | <mark>Reunir estado y comportamiento, controlar el acceso y preservar invariantes.</mark> | <mark>Impedir asignar una nota fuera del intervalo válido.</mark> |
| <mark>Herencia</mark> | <mark>Definir una especialización de un tipo general.</mark> | <mark>Un empleado docente es una especialización de empleado.</mark> |
| <mark>Polimorfismo</mark> | <mark>Utilizar un contrato común con distintas implementaciones.</mark> | <mark>Notificar por correo o mediante otro canal sin cambiar el servicio que solicita la notificación.</mark> |

<mark>Abstracción: qué representa y ofrece un objeto. Encapsulación: cómo protege y organiza su implementación. Son independientes: una interfaz abstrae sin almacenar estado; una clase puede encapsular sin heredar.</mark>

### 1.3. Análisis, diseño e implementación

<mark>El análisis representa requisitos y reglas del dominio; el diseño asigna responsabilidades y contratos; la implementación los traduce a código.</mark>

| Nivel | Pregunta principal |
| --- | --- |
| Análisis orientado a objetos | ¿Qué conceptos y relaciones existen en el problema? |
| Diseño orientado a objetos | ¿Qué clases e interfaces colaboran y qué responsabilidad tiene cada una? |
| Implementación | ¿Cómo se construyen los objetos y se ejecutan sus operaciones en un lenguaje? |

Una clase no equivale necesariamente a una tabla: servicios, objetos de valor, controladores y estrategias pueden carecer de tabla propia.

### 1.4. Diseño de clases en MÉTRICA Versión 3

<mark>En MÉTRICA Versión 3, el Diseño del Sistema de Información (DSI) transforma los modelos del análisis en especificaciones de diseño adaptadas al entorno tecnológico.</mark> En orientación a objetos se añaden clases de interfaz, control, persistencia y servicios técnicos cuando se necesitan, sin trasladar esas responsabilidades a las clases del dominio.

<mark>La actividad DSI 4 (Diseño de Clases) se realiza en paralelo con DSI 3 (Diseño de Casos de Uso Reales). Los escenarios de interacción ayudan a identificar las operaciones y responsabilidades de las clases.</mark>

| Tarea | Finalidad |
| --- | --- |
| DSI 4.1. Identificación de Clases Adicionales | Completar las clases del análisis con elementos de diseño. |
| DSI 4.2. Diseño de Asociaciones y Agregaciones | Precisar relaciones y navegación. |
| DSI 4.3. Identificación de Atributos de las Clases | Concretar tipos, formatos y restricciones. |
| DSI 4.4. Identificación de Operaciones de las Clases | Detallar responsabilidades y comportamiento. |
| DSI 4.5. Diseño de la Jerarquía | Revisar especializaciones y clases abstractas. |
| DSI 4.6. Descripción de Métodos de las Operaciones | Especificar cómo se realizan las operaciones. |
| DSI 4.7. Especificación de Necesidades de Migración y Carga Inicial de Datos | Preparar las necesidades de migración cuando proceda. |

El producto principal de las tareas 4.1 a 4.6 es el modelo de clases de diseño; la tarea 4.4 añade el comportamiento de clases de diseño y utiliza también diagramas de transición de estados. La tarea 4.7 contribuye al plan de migración y carga inicial, que se completa en DSI 9. El equipo del proyecto participa en el diseño de clases; analistas y usuarios expertos intervienen en la especificación de migración.

## 2. Objetos, clases y componentes software

### 2.1. Clase, objeto, instancia y referencia

Un <mark><u>objeto</u> posee identidad, estado y comportamiento</mark>. La <mark>identidad distingue objetos incluso si sus atributos tienen los mismos valores</mark>. El <mark>estado es el conjunto de valores relevantes</mark> en un instante; el <mark>comportamiento son las operaciones que puede realizar o recibir</mark>.

Una <mark><u>clase</u> define propiedades, operaciones y reglas comunes de sus instancias</mark>. <mark>Instanciar significa crear un objeto de esa clase</mark>. Una <mark>variable de tipo referencia puede identificar un objeto</mark> sin contener una copia independiente de todos sus campos.

#### 2.1.1. Definición de una clase

En Java, la declaración de una clase contiene campos, constructores y métodos. La clase puede utilizarse como tipo de una variable, parámetro o retorno; cada objeto posee sus propios campos de instancia.

**Declaración de la clase Alumno**

```java
class Alumno {
    private final String id;
    private String nombre;

    Alumno(String id, String nombre) {
        this.id = id;
        this.nombre = nombre;
    }

    public String getId() {
        return id;
    }

    public String getNombre() {
        return nombre;
    }
}
```

En este fragmento la clase tiene dos atributos, un constructor y dos métodos públicos de consulta. El identificador no se puede reasignar tras la construcción; el nombre es privado. La palabra `class` declara el tipo, `private` limita el acceso y `final` impide reasignar el campo una vez inicializado.

**Representación de Alumno en UML**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Alumno {
        -String id
        -String nombre
        ~Alumno(String id, String nombre)
        +getId() String
        +getNombre() String
    }
```

El signo ~ indica acceso de paquete del constructor; - identifica atributos privados y + métodos públicos.

#### 2.1.2. Creación de objetos y referencias

El siguiente fragmento puede ejecutarse dentro de `main` con la clase `Alumno` ya declarada.

```java
Alumno a = new Alumno("A1", "Ana");
Alumno b = new Alumno("A2", "Luis");
Alumno c = a;
```

Cada `new Alumno(...)` crea un objeto. Su constructor guarda el identificador y el nombre recibidos. `a` apunta al objeto de Ana y `b`, a otro objeto. `c = a` copia solo la referencia: hay tres variables, pero dos objetos. Por eso `a == c` es verdadero y `a == b`, falso. Con `null` no hay objeto al que llamar.

**Referencias y objetos en memoria (representación conceptual)**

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
    A["Variable a"] --> O["Objeto 1: Alumno<br/>id = A1<br/>nombre = Ana"]
    B["Variable b"] --> P["Objeto 2: Alumno<br/>id = A2<br/>nombre = Luis"]
    C["Variable c"] --> O
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class O,P principal;
    class A,B,C categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El diagrama representa referencias simbólicas, no direcciones físicas de memoria. Las operaciones sobre un objeto mutable a través de a son observables a través de c porque ambos señalan al mismo objeto. Reasignar c a otro objeto no cambia a.

#### 2.1.3. Identidad, igualdad y copia

```java
Alumno d = new Alumno("A1", "Ana");
System.out.println(a == d);
System.out.println(a.getId().equals(d.getId()));
```

La primera instrucción de salida muestra false y la segunda true. a y d identifican objetos distintos, pero sus identificadores de negocio tienen el mismo valor. En Java, <mark>== entre referencias comprueba si identifican el mismo objeto</mark> (o ambas son null). <mark>equals puede expresar igualdad lógica</mark> cuando se redefine de forma coherente; hashCode debe respetar su contrato: <mark>si dos objetos son iguales según equals, deben producir el mismo hashCode, aunque el inverso no es obligatorio</mark>. En C#, == puede estar sobrecargado y Equals depende de su implementación.

Una copia superficial crea una estructura nueva, pero puede compartir objetos internos referenciados. Una copia profunda duplica también los objetos internos que deben ser independientes, según las reglas de propiedad del modelo. La asignación de una referencia no constituye ninguna de las dos copias. Java pasa todos los argumentos por valor; cuando el argumento es una referencia, se copia esa referencia. Por eso un método puede modificar un objeto mutable recibido, pero reasignar su parámetro no reasigna la variable del llamador.

### 2.2. Atributos y métodos

<mark>Los atributos o campos almacenan estado; los métodos implementan comportamiento. Una operación puede recibir parámetros, devolver resultados, consultar el estado o modificarlo. En UML una operación especifica un servicio; un método es un comportamiento que lo implementa.</mark>

| Elemento | Ejemplo | Interpretación |
| --- | --- | --- |
| <mark>Atributo</mark> | <mark>`private int nota`</mark> | <mark>Estado del objeto.</mark> |
| <mark>Método de consulta</mark> | <mark>`getNota()`</mark> | <mark>Obtiene un dato sin necesidad de cambiarlo.</mark> |
| <mark>Método modificador</mark> | <mark>`calificar(int nota)`</mark> | <mark>Cambia el estado respetando reglas.</mark> |
| <mark>Parámetro</mark> | <mark>`int nota`</mark> | <mark>Entrada formal de la operación.</mark> |
| <mark>Retorno</mark> | <mark>`boolean`</mark> | <mark>Tipo del resultado de la operación.</mark> |

Un método concreto posee declaración y cuerpo. En `public boolean estaAprobada()`: public indica visibilidad; boolean, retorno; estaAprobada, nombre; () indica ausencia de parámetros explícitos. En un método de instancia, this identifica al objeto receptor. Un mensaje es una invocación a un objeto; `m.calificar(8)` solicita calificar a m con argumento 8.

Los nombres get y set son convenciones de acceso, no palabras reservadas ni requisitos universales de POO.

<mark>La firma de un método se distingue por su nombre y parámetros según las reglas del lenguaje. Las reglas de sobrecarga utilizan la firma para decidir qué método se invoca.</mark>

### 2.3. Constructores, ciclo de vida y miembros de clase

<mark>Un constructor inicializa un objeto y establece un estado válido. En Java tiene el nombre de la clase y no declara tipo de retorno.</mark> Puede sobrecargarse. Si no se declara ningún constructor, el compilador puede generar el constructor predeterminado sin argumentos; si se declara uno, no se genera automáticamente ese constructor.

```java
class Contador {
    private static int creados = 0;
    private int valor;

    Contador() {
        this(0);
    }

    Contador(int inicial) {
        valor = inicial;
        creados++;
    }

    public void incrementar() {
        valor++;
    }

    public int getValor() {
        return valor;
    }

    public static int getCreados() {
        return creados;
    }
}
```

**Estado de instancia y estado de clase**

```java
Contador a = new Contador();
Contador b = new Contador(5);

a.incrementar();
b.incrementar();
a.incrementar();

System.out.println(a.getValor());
System.out.println(b.getValor());
System.out.println(Contador.getCreados());
```

| Instante | a.valor | b.valor | creados |
| --- | ---: | ---: | ---: |
| Tras crear a | 0 | — | 1 |
| Tras crear b | 0 | 5 | 2 |
| Tras a.incrementar() | 1 | 5 | 2 |
| Tras b.incrementar() | 1 | 6 | 2 |
| Tras a.incrementar() | 2 | 6 | 2 |

Las tres salidas son 2, 6 y 2. Se supone que no existían otras instancias y que la ejecución es secuencial. El constructor sin argumentos delega en el constructor con argumento mediante this(0), por lo que creados aumenta una sola vez por objeto.

**Miembros estáticos y de instancia en Contador**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Contador {
        -int creados$
        -int valor
        ~Contador()
        ~Contador(int inicial)
        +incrementar() void
        +getValor() int
        +getCreados() int$
    }
```

Los miembros estáticos aparecen subrayados; Mermaid utiliza el sufijo `$`.

| Miembro | Pertenece a | Acceso habitual |
| --- | --- | --- |
| <mark>De instancia</mark> | <mark>Cada objeto.</mark> | <mark>Mediante una referencia a un objeto.</mark> |
| <mark>Estático</mark> | <mark>La clase, compartido por sus instancias en el contexto de carga.</mark> | <mark>Mediante el nombre de clase.</mark> |

this identifica el objeto actual; this(...) invoca otro constructor de la misma clase en Java. super permite acceder a miembros de la superclase y super(...) inicializa la parte heredada mediante su constructor. Un método estático no dispone de this.

La gestión automática de memoria recupera objetos inalcanzables según el recolector; no garantiza liberación inmediata ni sustituye el cierre de archivos, conexiones o recursos externos. Java dispone de try-with-resources para AutoCloseable; C# utiliza IDisposable y using. En lenguajes como C++ los destructores siguen reglas de duración y propiedad diferentes.

En C++, el destructor `~Clase()` se ejecuta al terminar la vida del objeto. La técnica RAII aprovecha este comportamiento: un objeto local puede liberar el recurso que posee al abandonar su ámbito. No equivale a esperar que un recolector de basura recupere un objeto inalcanzable.

### 2.4. Encapsulación, visibilidad e invariantes

<mark>Una invariante es una propiedad que debe cumplirse en los estados válidos de un objeto. Ocultar un campo no es suficiente si un método público permite asignarle cualquier valor. Los métodos deben ofrecer operaciones que representen reglas del dominio.</mark>

```java
class Matricula {
    private Integer nota;

    public void calificar(int nuevaNota) {
        if (nuevaNota < 0 || nuevaNota > 10) {
            throw new IllegalArgumentException("Nota no válida");
        }
        nota = nuevaNota;
    }

    public Integer getNota() {
        return nota;
    }

    public boolean estaAprobada() {
        return nota != null && nota >= 5;
    }
}
```

Integer distingue nota pendiente (null) de cero. Una nota inválida provoca una excepción antes de modificar el estado.

| Operación | Estado posterior | Resultado |
| --- | --- | --- |
| Crear matrícula | null | Pendiente. |
| estaAprobada() | null | false. |
| calificar(8) | 8 | Retorno normal. |
| estaAprobada() | 8 | true. |
| calificar(12) | 8 | Excepción. |
| calificar(0) | 0 | Retorno normal. |
| estaAprobada() | 0 | false. |

Para continuar tras calificar(12), el llamador debe capturar la excepción. La representación interna puede cambiar si se conserva el contrato público.

| UML | Java | Alcance |
| --- | --- | --- |
| <mark>+</mark> | <mark>public</mark> | <mark>Acceso desde otros elementos, sujeto a la accesibilidad del tipo.</mark> |
| <mark>-</mark> | <mark>private</mark> | <mark>Restringido a la clase y reglas de acceso del lenguaje.</mark> |
| <mark>#</mark> | <mark>protected</mark> | <mark>Acceso en subclases y, en Java, también dentro del paquete.</mark> |
| <mark>~</mark> | <mark>Sin modificador</mark> | <mark>Acceso de paquete en Java.</mark> |

C# dispone además de internal (ensamblado), protected internal y private protected. No se identifica internal automáticamente con la visibilidad de paquete UML. Los modificadores se interpretan según el lenguaje. Una clase inmutable evita modificar su estado observable tras construirse; final en una referencia Java impide reasignarla, pero no vuelve inmutable el objeto referido.

### 2.5. Interfaces, módulos y componentes

<mark>Una <u>interfaz</u> define un contrato de operaciones que los clientes pueden utilizar sin conocer la implementación. Una clase concreta realiza el contrato.</mark>

Un paquete agrupa elementos en un espacio de nombres. Un módulo organiza unidades y dependencias según el lenguaje o plataforma. Un componente es una unidad modular de software con responsabilidades y contratos explícitos, susceptible de sustituirse conforme a sus interfaces. Un artefacto es una pieza física de información, como un archivo JAR, DLL o ejecutable.

| Elemento | Ejemplo |
| --- | --- |
| Clase | Alumno, Matricula. |
| Interfaz | Notificador. |
| Paquete | formacion.dominio. |
| Componente | Servicio de matrículas. |
| Artefacto | formacion.jar. |

## 3. Herencia, polimorfismo y sobrecarga

### 3.1. Herencia y generalización

<mark>La <u>herencia</u> permite definir una clase especializada a partir de una clase general. La clase base establece características comunes y la derivada añade o especializa comportamiento.</mark> Una relación de generalización expresa una relación «es un»: un docente es un empleado, pero un curso no es un docente.

**Jerarquía de empleados**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Empleado {
        -String nombre
        +getNombre() String
        +descripcion() String
    }
    class Docente {
        -String especialidad
        +descripcion() String
    }
    class Administrativo {
        +descripcion() String
    }
    Empleado <|-- Docente
    Empleado <|-- Administrativo
```

El triángulo hueco señala la clase general, no la especializada. Un objeto Docente puede utilizarse donde se espera Empleado si respeta su contrato. Los campos privados de la superclase forman parte del estado del objeto, pero no son accesibles directamente desde la subclase por el mero hecho de heredar.

| Forma | Característica |
| --- | --- |
| <mark>Simple</mark> | <mark>Una superclase directa por clase.</mark> |
| <mark>Multinivel</mark> | <mark>Una cadena de especializaciones.</mark> |
| <mark>Jerárquica</mark> | <mark>Varias subclases de una misma superclase.</mark> |
| <mark>Múltiple</mark> | <mark>Una clase tiene más de una superclase directa, si el lenguaje lo admite.</mark> |

La generalización múltiple depende del lenguaje de implementación.

#### 3.1.1. Implementación de la herencia y constructores

La siguiente implementación corresponde a la jerarquía de empleados anterior. La clase Empleado contiene un nombre común y una operación descripcion. Docente añade especialidad y Administrativo redefine descripcion sin introducir atributos adicionales.

```java
class Empleado {
    private final String nombre;

    Empleado(String nombre) {
        this.nombre = nombre;
    }

    public String getNombre() {
        return nombre;
    }

    public String descripcion() {
        return "Empleado: " + nombre;
    }
}

class Docente extends Empleado {
    private final String especialidad;

    Docente(String nombre, String especialidad) {
        super(nombre);
        this.especialidad = especialidad;
    }

    @Override
    public String descripcion() {
        return getNombre() + " - " + especialidad;
    }
}

class Administrativo extends Empleado {
    Administrativo(String nombre) {
        super(nombre);
    }

    @Override
    public String descripcion() {
        return getNombre() + " - Administración";
    }
}
```

```java
Docente docente = new Docente("Ana", "Informática");
System.out.println(docente.getNombre());
System.out.println(docente.descripcion());
```

Se muestra Ana y Ana - Informática. La primera operación se hereda; la segunda se sobrescribe. La llamada super(nombre) ejecuta el constructor de Empleado antes de completar la inicialización de Docente. En Java 17, la llamada explícita a super(...) o this(...) debe ocupar la primera instrucción del constructor. Si no se escribe ninguna, el compilador inserta super() cuando corresponde, lo que requiere un constructor sin argumentos accesible de la superclase.

Los constructores no se heredan. Los miembros privados no se heredan en Java, aunque el objeto conserva el estado de la superclase. En Java, una clase final no puede extenderse y un método final no puede sobrescribirse. protected permite acceso de paquete y acceso desde subclases, con restricciones adicionales fuera del paquete. Los modificadores abstract y final son incompatibles en una clase Java.

#### 3.1.2. Tipos de jerarquía y relaciones de especialización

**Herencia simple y jerárquica**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Persona
    class Empleado
    class Docente
    class Administrativo
    Persona <|-- Empleado
    Empleado <|-- Docente
    Empleado <|-- Administrativo
```

Hay herencia simple en cada relación directa, herencia multinivel entre Docente y Persona, y jerárquica porque Docente y Administrativo comparten Empleado. Estas categorías no son excluyentes.

**Herencia múltiple y problema del diamante**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class A
    class B
    class C
    class D
    A <|-- B
    A <|-- C
    B <|-- D
    C <|-- D
```

D hereda de A por dos caminos (problema del diamante). C++ puede compartir el ancestro mediante herencia virtual; C++ y Python admiten herencia múltiple de clases. Java, C# y Visual Basic .NET admiten una sola superclase directa, pero varias interfaces. Los métodos default incompatibles de interfaces Java requieren resolver el conflicto. Smalltalk se basa en objetos y envío de mensajes.

#### 3.1.3. Herencia frente a asociación

<mark>La pregunta que distingue especialización de colaboración es si el objeto específico satisface el contrato del tipo general.</mark> Un Docente es un Empleado; un Curso tiene docentes, pero no es un Docente. La primera relación se representa por generalización y la segunda por asociación. Heredar únicamente para reutilizar una función puede introducir una relación de tipos falsa.

### 3.2. Clases abstractas y clases concretas

<mark>Una clase abstracta no puede instanciarse directamente. Puede tener campos, constructores, operaciones implementadas y operaciones abstractas sin implementación. Una subclase concreta debe proporcionar las implementaciones exigidas que no haya heredado.</mark>

**Clase abstracta Figura y sus especializaciones**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Figura {
        +area() double*
    }
    <<abstract>> Figura
    class Rectangulo {
        -double base
        -double altura
        +area() double
    }
    class Circulo {
        -double radio
        +area() double
    }
    Figura <|-- Rectangulo
    Figura <|-- Circulo
```

```java
abstract class Figura {
    public abstract double area();
}

class Rectangulo extends Figura {
    private final double base;
    private final double altura;

    Rectangulo(double base, double altura) {
        this.base = base;
        this.altura = altura;
    }

    @Override
    public double area() {
        return base * altura;
    }
}

class Circulo extends Figura {
    private final double radio;

    Circulo(double radio) {
        this.radio = radio;
    }

    @Override
    public double area() {
        return Math.PI * radio * radio;
    }
}
```

Los constructores presuponen dimensiones finitas y positivas. La clase Figura determina qué operación existe, pero delega el cálculo a cada subclase. Una clase abstracta puede carecer de métodos abstractos; su carácter abstracto impide igualmente instanciarla. Una variable de tipo Figura sí puede contener una referencia a un Rectangulo o Circulo. El constructor de la clase abstracta, si lo tiene, se ejecuta al inicializar una subclase concreta. Un método abstracto define una operación sin cuerpo; los métodos concretos de la misma clase pueden reutilizarse y llamar a esa operación.

| Declaración Java | Resultado |
| --- | --- |
| `Figura f = new Rectangulo(3, 4);` | Válida: referencia al subtipo concreto. |
| `Figura f = new Figura();` | No compila: Figura es abstracta. |
| `Rectangulo r = new Circulo(2);` | No compila: tipos incompatibles. |

Los dos últimos fragmentos son ejemplos deliberadamente incorrectos, no instrucciones de un programa ejecutable.

### 3.3. Realización de interfaces

**Realización de la interfaz Notificador**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Notificador {
        +enviar(String mensaje) void
    }
    <<interface>> Notificador
    class NotificadorCorreo {
        +enviar(String mensaje) void
    }
    class NotificadorConsola {
        +enviar(String mensaje) void
    }
    Notificador <|.. NotificadorCorreo
    Notificador <|.. NotificadorConsola
```

```java
interface Notificador {
    void enviar(String mensaje);
}

class NotificadorConsola implements Notificador {
    @Override
    public void enviar(String mensaje) {
        System.out.println(mensaje);
    }
}
```

<mark>El cliente declara una referencia del tipo de la interfaz, pero crea un objeto de una clase concreta:</mark>

```java
Notificador canal = new NotificadorConsola();
canal.enviar("Matrícula registrada");
```

1. `new NotificadorConsola()` crea el objeto y `canal` guarda su referencia. La interfaz no se puede instanciar directamente.
2. El compilador admite `canal.enviar(...)` porque `enviar` forma parte del contrato de `Notificador`.
3. Se ejecuta el método de `NotificadorConsola` y se imprime «Matrícula registrada». Si se inicializa `canal` con un `NotificadorCorreo`, la misma llamada usa el método de esa clase.

En Java 17, una interfaz admite métodos abstractos, `default`, `static` y privados según las reglas del lenguaje; sus campos son `public static final`. <mark>Una clase abstracta puede dejar parte del contrato sin implementar. En UML, el triángulo hueco con línea discontinua apunta a la interfaz.</mark> Una clase usa `implements`; una interfaz que amplía otra usa `extends`.

| Característica | Clase abstracta | Interfaz |
| --- | --- | --- |
| <mark>Instanciación directa</mark> | <mark>No.</mark> | <mark>No.</mark> |
| <mark>Estado de instancia</mark> | <mark>Puede tenerlo.</mark> | <mark>No declara campos de instancia ordinarios en Java.</mark> |
| <mark>Constructores</mark> | <mark>Puede tenerlos.</mark> | <mark>No tiene constructores de instancia.</mark> |
| <mark>Implementación de operaciones</mark> | <mark>Puede ser parcial o completa.</mark> | <mark>Define contratos y, según lenguaje, algunas implementaciones.</mark> |
| <mark>Especialización Java</mark> | <mark>extends una clase.</mark> | <mark>implements una o más interfaces.</mark> |

### 3.4. Sobrecarga (overloading)

<mark>La <u>sobrecarga</u> consiste en ofrecer varias operaciones con el mismo nombre y diferentes listas de parámetros. El compilador selecciona una alternativa aplicando las reglas del lenguaje a los tipos estáticos y argumentos de la llamada.</mark>

```java
class Calculadora {
    public int sumar(int a, int b) {
        return a + b;
    }

    public int sumar(int a, int b, int c) {
        return a + b + c;
    }

    public double sumar(double a, double b) {
        return a + b;
    }
}
```

| Llamada | Sobrecarga elegida | Resultado |
| --- | --- | --- |
| sumar(2, 3) | Dos int. | 5 |
| sumar(2, 3, 4) | Tres int. | 9 |
| sumar(2.5, 3.0) | Dos double. | 5,5 |
| sumar(2, 3.5) | Dos double, con conversión de int. | 5,5 |

Cambiar únicamente el tipo de retorno no permite sobrecargar un método en Java o C#. Cambiar solo el nombre de parámetros tampoco. Las conversiones implícitas, argumentos variables y genéricos pueden influir en la resolución. Algunas llamadas resultan ambiguas y se rechazan.

En Java, si una clase declara `f(int n)` y `f(long n)`, la llamada `f(2)` selecciona la primera y `f(2L)` la segunda. <mark>La elección no depende del tipo dinámico del objeto receptor; en un método de instancia sobrescribible, el despacho dinámico puede determinar después la implementación de la firma seleccionada.</mark>

### 3.5. Sobrescritura (overriding) y polimorfismo por subtipos

<mark>La <u>sobrescritura</u> redefine en una subclase una operación de instancia heredada compatible. En Java los métodos de instancia sobrescribibles utilizan despacho dinámico; los métodos privados y finales no pueden sobrescribirse. La anotación @Override permite verificar que la declaración sobrescribe o implementa una operación.</mark>

```java
Figura f1 = new Rectangulo(3, 4);
Figura f2 = new Circulo(2);

System.out.println(f1.area());
System.out.println(f2.area());
```

Ambas referencias tienen tipo declarado Figura, pero apuntan a objetos Rectangulo y Circulo. Los resultados son 12,0 y aproximadamente 12,56637.

En Java un método sobrescrito no puede reducir la visibilidad del original; admite un retorno covariante de referencia y no puede ampliar libremente las excepciones comprobadas. Los métodos static se ocultan, no se sobrescriben mediante despacho de instancia. Los campos también se resuelven según reglas distintas de las de métodos virtuales. <mark>En C# el método base debe habilitar la sobrescritura mediante virtual, abstract u override y el derivado utiliza override; new puede ocultar un miembro.</mark>

#### 3.5.1. Polimorfismo mediante una colección de objetos

<mark>El <u>polimorfismo por subtipos</u> permite tratar objetos concretos diferentes de manera uniforme a través de un tipo común. La selección de la implementación de un método de instancia puede variar en cada invocación, aunque la instrucción del cliente sea idéntica.</mark>

```java
Figura[] figuras = {
    new Rectangulo(3, 4),
    new Circulo(2),
    new Rectangulo(2, 5)
};

double total = 0;
for (Figura figura : figuras) {
    total += figura.area();
}

System.out.println(total);
```

| Iteración | Tipo real | Área | Total |
| --- | --- | ---: | ---: |
| 1 | Rectangulo | 12 | 12 |
| 2 | Circulo | 12,56637 | 24,56637 |
| 3 | Rectangulo | 10 | 34,56637 |

El compilador comprueba que `Figura` declara `area()`; en cada iteración se ejecuta el método del objeto concreto. Así, el mismo bucle admite nuevas figuras sin comprobar su clase ni cambiar la llamada.

#### 3.5.2. Enlace estático y dinámico

Enlace estático: resolución mediante información de compilación. Enlace dinámico (late binding): selección de la implementación según el tipo real del receptor en ejecución.

El polimorfismo no permite llamar a cualquier método de la clase real a través de una referencia general: solo son accesibles las operaciones que ofrece el tipo declarado y las que permiten sus reglas de acceso. Si Figura no declara una operación específica de Circulo, una referencia Figura no permite invocarla directamente.

### 3.6. Diferencias entre sobrecarga, sobrescritura y ocultación

| Criterio | Overloading | Overriding | Hiding |
| --- | --- | --- | --- |
| <mark>Nombre</mark> | <mark>Igual.</mark> | <mark>Igual.</mark> | <mark>Igual.</mark> |
| <mark>Parámetros</mark> | <mark>Diferentes.</mark> | <mark>Firma compatible.</mark> | <mark>Puede coincidir.</mark> |
| <mark>Herencia necesaria</mark> | <mark>No.</mark> | <mark>Sí o realización de contrato.</mark> | <mark>Normalmente existe un miembro heredado.</mark> |
| <mark>Selección (Java)</mark> | <mark>Compilación.</mark> | <mark>Tipo real del receptor.</mark> | <mark>Tipo declarado y reglas del miembro.</mark> |
| <mark>Retorno distinto por sí solo</mark> | <mark>No basta.</mark> | <mark>Debe ser compatible.</mark> | <mark>Depende de las reglas del lenguaje.</mark> |

**Ejemplo integrado de resolución estática y dinámica**

```java
class Base {
    public String procesar(Object x) {
        return "Base-Object";
    }

    public String procesar(String x) {
        return "Base-String";
    }
}

class Derivada extends Base {
    @Override
    public String procesar(Object x) {
        return "Derivada-Object";
    }
}
```

Fragmento de uso:

```java
Base servicio = new Derivada();
Object dato = "texto";

System.out.println(servicio.procesar(dato));
System.out.println(servicio.procesar("texto"));
```

| Llamada | Firma resuelta | Salida |
| --- | --- | --- |
| procesar(dato) | procesar(Object). | Derivada-Object. |
| procesar("texto") | procesar(String). | Base-String. |

<mark>Primero se elige la firma según los tipos estáticos; después se selecciona la implementación de instancia de esa firma. Que dato contenga un String no cambia la sobrecarga elegida.</mark>

### 3.7. Conversiones de referencia y otras formas de polimorfismo

<mark>Upcasting convierte una referencia a un tipo más general; downcasting a uno más específico y exige compatibilidad real. La conversión no copia ni transforma el objeto.</mark>

| Comprobación | Java | C# |
| --- | --- | --- |
| <mark>Compatibilidad del objeto</mark> | <mark>`obj instanceof Clase`</mark> | <mark>`obj is Clase`</mark> |
| <mark>Obtener un tipo</mark> | <mark>`Clase.class`</mark> | <mark>`typeof(Clase)`</mark> |
| <mark>Comprobación mediante tipo obtenido dinámicamente</mark> | <mark>`tipo.isInstance(obj)`</mark> | <mark>`tipo.IsInstanceOfType(obj)`</mark> |

En Java tipo es un objeto Class; en C#, System.Type. typeof no comprueba por sí mismo la compatibilidad de un objeto.

```java
Figura f = new Rectangulo(3, 4);

if (f instanceof Rectangulo r) {
    System.out.println(r.area());
}

if (f instanceof Circulo c) {
    System.out.println(c.area());
}
```

En Java 17, instanceof permite comprobar el tipo y vincular una variable del tipo comprobado. Solo se muestra 12.0. La conversión explícita `(Circulo) f` produciría ClassCastException al ejecutarse, porque el objeto es Rectangulo. El upcasting de Rectangulo a Figura es implícito y seguro; el downcasting exige compatibilidad real. Una referencia null no satisface instanceof.

El uso habitual del polimorfismo evita conversiones repetidas para seleccionar comportamiento. Las conversiones son útiles cuando una operación específica necesita características adicionales de un subtipo.

El polimorfismo paramétrico utiliza tipos genéricos: `List<Alumno>` y `List<Curso>` reutilizan la misma abstracción con diferentes tipos de elemento. La sobrecarga constituye polimorfismo ad hoc en una clasificación habitual. No debe confundirse el polimorfismo paramétrico con el despacho dinámico.

## 4. Diseño orientado a objetos: responsabilidades y calidad

### 4.1. Cohesión, acoplamiento y delegación

<mark>La <u>cohesión</u> mide hasta qué punto las responsabilidades de un módulo guardan relación entre sí. El acoplamiento mide las dependencias entre elementos. Se busca cohesión alta y acoplamiento reducido, sin eliminar las colaboraciones necesarias.</mark>

| Acoplamiento en diseño estructurado | Relación entre módulos |
| --- | --- |
| <mark>Datos</mark> | <mark>Intercambian únicamente datos necesarios mediante parámetros.</mark> |
| <mark>Marca (stamp)</mark> | <mark>Comparten una estructura de datos de la que puede utilizarse solo una parte.</mark> |
| <mark>Control</mark> | <mark>Un módulo pasa indicadores que condicionan el comportamiento de otro.</mark> |
| <mark>Externo</mark> | <mark>Dependen de un formato, protocolo o interfaz externa común.</mark> |
| <mark>Común</mark> | <mark>Comparten datos globales.</mark> |
| <mark>Contenido</mark> | <mark>Un módulo depende de la implementación interna de otro o accede a ella indebidamente.</mark> |

Esta clasificación clásica de diseño estructurado no equivale a los tipos de relación UML.

Una clase Matricula debe aplicar sus reglas de calificación; una clase MatriculaRepository gestiona persistencia y un servicio coordina el caso de uso. Delegar consiste en solicitar a otro objeto que realice una tarea en lugar de implementarla en el objeto llamador.

La <mark>ley de Demeter o principio de conocimiento mínimo limita el conocimiento que un objeto tiene de la estructura interna de otros</mark>. Si un servicio necesita la localidad de entrega, puede pedírsela al pedido mediante `pedido.localidadEntrega()` en vez de navegar por `pedido.getCliente().getDireccion().getLocalidad()`. <mark>Reduce acoplamiento; no prohíbe mecánicamente encadenar métodos</mark>.

### 4.2. Principios SOLID

| Principio | Significado | Aplicación |
| --- | --- | --- |
| <mark>SRP (Single Responsibility Principle)</mark> | <mark>Una unidad debe tener un motivo coherente de cambio.</mark> | <mark>Separar reglas de matrícula de envío de notificaciones.</mark> |
| <mark>OCP (Open/Closed Principle)</mark> | <mark>Favorecer extensiones sin modificar continuamente código estable.</mark> | <mark>Añadir un Notificador alternativo.</mark> |
| <mark>LSP (Liskov Substitution Principle)</mark> | <mark>Los subtipos deben respetar los contratos de sus tipos base.</mark> | <mark>Toda Figura debe ofrecer area con el significado acordado.</mark> |
| <mark>ISP (Interface Segregation Principle)</mark> | <mark>No obligar a clientes a depender de operaciones que no utilizan.</mark> | <mark>Separar consulta de modificación si sus clientes difieren.</mark> |
| <mark>DIP (Dependency Inversion Principle)</mark> | <mark>Las políticas de alto nivel y los detalles dependen de abstracciones.</mark> | <mark>ServicioMatriculas depende de MatriculaRepository, no de una implementación SQL concreta.</mark> |

LSP es más exigente que coincidir en firmas: un <mark>subtipo no debe reforzar precondiciones ni debilitar las garantías del contrato</mark>. Si una clase Rectangulo permite cambiar anchura y altura independientemente, un Cuadrado mutable que fuerce ambas a ser iguales puede incumplir ese contrato. <mark>No basta con una relación geométrica «es un»</mark>.

#### 4.2.1. Segregación de interfaces e inversión de dependencias

Un servicio puede ofrecer consulta y modificación de matrículas, pero no todos los clientes necesitan ambas operaciones. ISP permite definir contratos separados sin duplicar necesariamente la implementación.

**Clientes dependientes de interfaces específicas**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class ClienteConsulta
    class ClienteGestion
    class ConsultaMatriculas {
        +consultar(String id) String
    }
    <<interface>> ConsultaMatriculas
    class GestionMatriculas {
        +registrar(String id) void
    }
    <<interface>> GestionMatriculas
    class ServicioFormacion {
        +consultar(String id) String
        +registrar(String id) void
    }
    ClienteConsulta --> ConsultaMatriculas
    ClienteGestion --> GestionMatriculas
    ServicioFormacion ..|> ConsultaMatriculas
    ServicioFormacion ..|> GestionMatriculas
```

```java
interface ConsultaMatriculas {
    String consultar(String id);
}

interface GestionMatriculas {
    void registrar(String id);
}

class ServicioFormacion
        implements ConsultaMatriculas, GestionMatriculas {
    private final java.util.Set<String> ids =
        new java.util.HashSet<>();

    public String consultar(String id) {
        return ids.contains(id) ? "Registrada" : "No registrada";
    }

    public void registrar(String id) {
        ids.add(id);
    }
}
```

```java
ServicioFormacion servicio = new ServicioFormacion();
GestionMatriculas gestion = servicio;
ConsultaMatriculas consulta = servicio;

gestion.registrar("M1");
System.out.println(consulta.consultar("M1"));
```

Se muestra Registrada. Ambas referencias identifican el mismo objeto, pero sus tipos declarados ofrecen operaciones distintas: consulta no permite invocar registrar directamente. Si otra implementación respeta ambos contratos, los clientes pueden recibirla sin cambiar sus operaciones. La inversión de dependencias se refleja en que dependen de contratos, no de la clase concreta. Este diseño no constituye por sí solo un control de autorización.

### 4.3. Composición frente a herencia e inyección de dependencias

<mark>La composición de objetos permite reutilizar comportamiento por colaboración, sin crear una jerarquía únicamente para reutilizar código.</mark>

```java
class ServicioAvisos {
    private final Notificador notificador;

    ServicioAvisos(Notificador notificador) {
        this.notificador = notificador;
    }

    public void avisar(String mensaje) {
        notificador.enviar(mensaje);
    }
}
```

<mark>El servicio recibe su dependencia desde el exterior (inyección por constructor). Puede emplear NotificadorConsola o cualquier realización compatible. El principio de inversión de dependencias es una regla de diseño; la inyección de dependencias es una técnica para suministrar objetos y no exige un framework.</mark>

Otros principios habituales son DRY (Don't Repeat Yourself), evitar duplicar conocimiento; KISS (Keep It Simple), evitar complejidad innecesaria; y YAGNI (You Aren't Gonna Need It), no implementar funciones especulativas. La aplicación de patrones debe responder a problemas reales.

#### 4.3.1. Reutilización por composición: una pila

Una pila tiene un contrato LIFO (Last In, First Out). Si heredara una lista pública, podrían quedar accesibles operaciones de inserción o eliminación en posiciones arbitrarias, ajenas al contrato de pila. La composición permite reutilizar el almacenamiento sin exponerlo.

**Pila con almacenamiento delegado**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Pila~T~ {
        +push(T dato) void
        +pop() T
        +estaVacia() boolean
    }
    class Deque~T~
    <<interface>> Deque
    class ArrayDeque~T~
    Pila --> Deque : delega
    Deque <|.. ArrayDeque
```

```java
class Pila<T> {
    private final java.util.Deque<T> datos =
        new java.util.ArrayDeque<>();

    public void push(T dato) {
        datos.push(dato);
    }

    public T pop() {
        return datos.pop();
    }

    public boolean estaVacia() {
        return datos.isEmpty();
    }
}
```

Al ejecutar push(A), push(B) y pop() sobre una pila de cadenas, se obtiene B y queda A. El almacenamiento es privado. pop sobre una pila vacía lanza NoSuchElementException en esta implementación.

### 4.4. Ventajas e inconvenientes

| Ventajas | Inconvenientes o costes |
| --- | --- |
| Modularidad y separación de responsabilidades. | Puede generar demasiadas abstracciones y clases. |
| Reutilización mediante composición, contratos y especialización. | Jerarquías profundas pueden ser frágiles y difíciles de entender. |
| Extensibilidad mediante polimorfismo. | El despacho y las asignaciones pueden añadir costes según implementación. |
| Encapsulación de reglas e invariantes. | El estado mutable compartido complica concurrencia y razonamiento. |
| Facilita sustitución y pruebas aisladas mediante interfaces. | El diseño deficiente aumenta acoplamiento y dificultad de pruebas. |
| Modelos cercanos al dominio cuando resultan apropiados. | No todo problema se expresa mejor mediante objetos. |

<mark>La POO no garantiza por sí sola seguridad, calidad o eficiencia. En problemas centrados en transformaciones de datos puede resultar más adecuado otro paradigma.</mark>

La encapsulación no garantiza por sí misma que un objeto sea seguro para varios hilos. Las instancias mutables compartidas requieren coordinación de sus operaciones; los objetos inmutables reducen ese riesgo.

### 4.5. Principios GRASP

<mark>GRASP (General Responsibility Assignment Software Patterns) reúne nueve criterios de asignación de responsabilidades orientados a objetos. Complementan SOLID: permiten decidir qué objeto debe ejecutar una operación, crear otro objeto o coordinar una colaboración.</mark>

| Patrón GRASP | Criterio y ejemplo |
| --- | --- |
| <mark>Information Expert</mark> | <mark>Asignar la tarea al objeto que posee la información necesaria. Matricula determina si está aprobada.</mark> |
| <mark>Creator</mark> | <mark>Asignar la creación a quien contiene, registra, utiliza estrechamente o conoce los datos de inicialización del objeto.</mark> |
| <mark>Controller</mark> | <mark>Encargar a un objeto no perteneciente a la interfaz gráfica la recepción de eventos del sistema y la coordinación de un caso de uso.</mark> |
| <mark>Low Coupling</mark> | <mark>Reducir dependencias innecesarias.</mark> |
| <mark>High Cohesion</mark> | <mark>Concentrar responsabilidades relacionadas.</mark> |
| <mark>Polymorphism</mark> | <mark>Delegar comportamiento variable a los tipos que lo implementan.</mark> |
| <mark>Pure Fabrication</mark> | <mark>Introducir una clase técnica sin equivalente directo en el dominio para mejorar el diseño, como un repositorio.</mark> |
| <mark>Indirection</mark> | <mark>Interponer un objeto que reduzca la dependencia directa entre otros.</mark> |
| <mark>Protected Variations</mark> | <mark>Proteger a los clientes frente a puntos previsibles de cambio mediante contratos estables.</mark> |

### 4.6. Antipatrones

| Antipatrón | Problema | Alternativa |
| --- | --- | --- |
| <mark>Blob o God Object</mark> | <mark>Una clase concentra responsabilidades de numerosos subsistemas.</mark> | <mark>Separar responsabilidades cohesionadas.</mark> |
| <mark>Anemic Domain Model</mark> | <mark>Un modelo de dominio con comportamiento relevante mantiene solo datos y desplaza indiscriminadamente las reglas a servicios.</mark> | <mark>Encapsular invariantes en el dominio cuando sea adecuado.</mark> |
| <mark>Spaghetti Code</mark> | <mark>Flujo y dependencias difíciles de seguir.</mark> | <mark>Estructurar operaciones, contratos y colaboraciones.</mark> |
| <mark>Overengineering</mark> | <mark>Abstracciones y patrones sin una necesidad justificada.</mark> | <mark>Introducir complejidad cuando resuelva un problema real.</mark> |

<mark>Un objeto de transporte sin lógica de negocio no constituye por ese hecho un modelo anémico; su responsabilidad es diferente.</mark>

## 5. UML: lenguaje unificado de modelado

### 5.1. Definición y alcance

<mark>El <u>lenguaje unificado de modelado</u> (UML, Unified Modeling Language) es un lenguaje visual estandarizado por OMG (Object Management Group). UML 2.5.1 (diciembre de 2017) define la estructura y el comportamiento de sistemas; no es un lenguaje de programación ni una metodología.</mark>

UML se formó a partir de métodos orientados a objetos como Booch, OMT (Object Modeling Technique) y OOSE (Object-Oriented Software Engineering). <mark>Sus autores principales, conocidos como los tres amigos (Three Amigos), fueron Grady Booch, James Rumbaugh e Ivar Jacobson.</mark> OMG adoptó UML en 1997; UML 2 amplió las capacidades de modelado estructural y de comportamiento.

Un modelo contiene elementos con significado; un diagrama es una vista parcial del modelo. Una nota UML añade una explicación y no constituye por sí misma una restricción formal. Los mecanismos de extensión y restricciones se estudian en 5.4.

### 5.2. Clasificación de los diagramas UML

| Familia | Diagrama | Qué representa |
| --- | --- | --- |
| <mark>Estructural</mark> | <mark>Clases</mark> | <mark>Clasificadores y relaciones estáticas.</mark> |
| <mark>Estructural</mark> | <mark>Objetos</mark> | <mark>Instancias y vínculos en un instante.</mark> |
| <mark>Estructural</mark> | <mark>Componentes</mark> | <mark>Unidades de software e interfaces.</mark> |
| <mark>Estructural</mark> | <mark>Estructura compuesta</mark> | <mark>Partes, puertos y conectores internos de un clasificador.</mark> |
| <mark>Estructural</mark> | <mark>Paquetes</mark> | <mark>Organización lógica y dependencias.</mark> |
| <mark>Estructural</mark> | <mark>Despliegue</mark> | <mark>Nodos de ejecución y artefactos.</mark> |
| <mark>Estructural</mark> | <mark>Perfiles</mark> | <mark>Adaptaciones mediante estereotipos y restricciones.</mark> |
| <mark>Comportamiento</mark> | <mark>Casos de uso</mark> | <mark>Funciones observables desde actores externos.</mark> |
| <mark>Comportamiento</mark> | <mark>Actividades</mark> | <mark>Flujos de acciones, control y objetos.</mark> |
| <mark>Comportamiento</mark> | <mark>Máquina de estados</mark> | <mark>Estados y transiciones de una entidad.</mark> |
| <mark>Interacción</mark> | <mark>Secuencia</mark> | <mark>Orden temporal de mensajes.</mark> |
| <mark>Interacción</mark> | <mark>Comunicación</mark> | <mark>Vínculos y mensajes numerados.</mark> |
| <mark>Interacción</mark> | <mark>Visión general de interacción</mark> | <mark>Flujo de control entre interacciones.</mark> |
| <mark>Interacción</mark> | <mark>Temporización</mark> | <mark>Cambios de estado o valor a lo largo del tiempo.</mark> |

<mark>UML 2.5.1: 14 tipos de diagramas, 7 estructurales y 7 de comportamiento (3 generales y 4 de interacción).</mark>

### 5.3. Metamodelado y niveles de abstracción

<mark>MOF (Meta Object Facility) define metamodelos. El metamodelo UML define Class, Property y Association, utilizados por los modelos de usuario.</mark>

| Nivel | Ejemplo |
| --- | --- |
| M3 | Lenguaje para definir metamodelos. |
| M2 | Class, concepto de clase del metamodelo UML. |
| M1 | Alumno, clase de un modelo de formación. |
| M0 | Ana, instancia de Alumno. |

ISO/IEC 19501:2005 corresponde a UML 1.4.2. ISO/IEC 19505-1:2012 (Infrastructure) y 19505-2:2012 (Superstructure) corresponden a UML 2.4.1. OMG UML 2.5.1 integra ambas materias.

### 5.4. Extensibilidad y restricciones: perfiles, estereotipos y OCL

<mark>Los perfiles UML adaptan el metamodelo a dominios específicos mediante estereotipos, propiedades y restricciones. Los valores etiquetados (tagged values) son valores de las propiedades definidas por un estereotipo aplicado. No constituyen un mecanismo para alterar arbitrariamente la semántica básica de UML.</mark>

| Mecanismo | Finalidad | Ejemplo |
| --- | --- | --- |
| <mark>Estereotipo</mark> | <mark>Especializar el uso de una metaclase mediante un perfil.</mark> | <mark>«entity» para una clase del dominio.</mark> |
| <mark>Valor etiquetado</mark> | <mark>Valor de una propiedad de un estereotipo aplicado.</mark> | <mark>{procesadores=3}, si el perfil define esa propiedad.</mark> |
| <mark>Restricción</mark> | <mark>Expresar una condición del modelo.</mark> | <mark>{ordered} en un extremo de asociación.</mark> |
| <mark>Perfil</mark> | <mark>Agrupar extensiones de UML para un dominio o plataforma.</mark> | <mark>Perfil para componentes de una tecnología.</mark> |

<mark>OCL (Object Constraint Language) es un lenguaje declarativo de OMG para expresar restricciones y consultas sobre modelos UML.</mark> No modifica el modelo. Una invariante debe cumplirse en los estados válidos de un objeto; una precondición debe cumplirse antes de ejecutar una operación y una postcondición describe el resultado esperado tras su ejecución normal.

Por ejemplo, una matrícula puede tener como invariante que su nota, cuando esté asignada, se encuentre entre 0 y 10. Una operación de calificación puede exigir como precondición una nota válida y como postcondición que la nota quede almacenada.

### 5.5. MDA e intercambio de modelos

<mark>MDA (Model Driven Architecture), propuesta por OMG, distingue el significado del sistema de su implementación tecnológica.</mark>

| Modelo | Finalidad |
| --- | --- |
| <mark>CIM (Computation Independent Model)</mark> | <mark>Requisitos y contexto del negocio sin especificar la computación.</mark> |
| <mark>PIM (Platform Independent Model)</mark> | <mark>Estructura y comportamiento independientes de una plataforma determinada.</mark> |
| <mark>PSM (Platform Specific Model)</mark> | <mark>Modelo que incorpora decisiones de una plataforma concreta.</mark> |

Ejemplo: PIM de formación → PSM Java con decisiones de persistencia. XMI (XML Metadata Interchange) intercambia modelos y metamodelos basados en MOF; no garantiza conservar toda la apariencia gráfica.

RUP (Rational Unified Process) es un proceso de desarrollo iterativo que puede utilizar UML. UML proporciona la notación y semántica del modelo, no prescribe fases ni una metodología.

## 6. Diagramas de clases UML

### 6.1. Compartimentos y sintaxis de miembros

<mark>El diagrama de clases representa la estructura estática: clases, interfaces, atributos, operaciones y relaciones. El rectángulo de una clase puede tener tres compartimentos: nombre, atributos y operaciones. Pueden omitirse compartimentos no relevantes para la vista.</mark>

**Representación de la clase Matricula**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Matricula {
        -Integer nota
        +calificar(int nuevaNota) void
        +getNota() Integer
        +estaAprobada() boolean
    }
```

En notación UML textual un atributo se escribe visibilidad nombre: Tipo y una operación visibilidad nombre(parámetro: Tipo): TipoRetorno. Mermaid admite una sintaxis propia para generar el rectángulo; se mantienen los nombres y tipos del código Java.

| Notación UML | Significado |
| --- | --- |
| <mark>`- nota: Integer [0..1]`</mark> | <mark>Atributo privado y opcional.</mark> |
| <mark>`+ calificar(nuevaNota: Integer): void`</mark> | <mark>Operación pública, con entrada y sin retorno ordinario.</mark> |
| <mark>`+ estaAprobada(): Boolean`</mark> | <mark>Operación pública que devuelve un lógico.</mark> |
| <mark>`# calcular(): Real`</mark> | <mark>Operación protegida.</mark> |
| <mark>`~ validar(): Boolean`</mark> | <mark>Visibilidad de paquete.</mark> |
| <mark>`/ total: Real`</mark> | <mark>Propiedad derivada.</mark> |
| <mark>`{readOnly}`</mark> | <mark>Propiedad de solo lectura según el modelo.</mark> |

<mark>En UML un miembro estático se subraya; una clase u operación abstracta se escribe en cursiva o se indica su abstracción.</mark> Mermaid utiliza el sufijo `$` para miembro estático y `*` para operación abstracta. Una interfaz se reconoce por «interface» o mediante el símbolo circular de interfaz provista en determinadas vistas.

### 6.2. Relaciones: símbolos, dirección y significado

**Leyenda de relaciones UML**

![Símbolos de las relaciones de clases UML](../../recursos/ejemplos/uml-relaciones-clases.svg)

| Relación | Símbolo | Lectura |
| --- | --- | --- |
| <mark>Asociación</mark> | <mark>Línea continua.</mark> | <mark>Existe un vínculo estructural entre instancias.</mark> |
| <mark>Asociación navegable</mark> | <mark>Línea continua con punta abierta hacia el destino.</mark> | <mark>Es posible navegar hacia el destino conforme al modelo.</mark> |
| <mark>Dependencia</mark> | <mark>Línea discontinua y punta abierta hacia proveedor.</mark> | <mark>El cliente utiliza o depende del proveedor; el estereotipo es opcional.</mark> |
| <mark>Generalización</mark> | <mark>Línea continua y triángulo hueco hacia superclase.</mark> | <mark>La clase específica es subtipo de la general.</mark> |
| <mark>Realización</mark> | <mark>Línea discontinua y triángulo hueco hacia interfaz.</mark> | <mark>El realizador satisface el contrato.</mark> |
| <mark>Agregación compartida</mark> | <mark>Línea continua y rombo hueco en el todo.</mark> | <mark>Relación todo-parte de semántica compartida.</mark> |
| <mark>Composición</mark> | <mark>Línea continua y rombo negro en el compuesto.</mark> | <mark>Propiedad compuesta exclusiva en cada instante.</mark> |

<mark>Una flecha de navegabilidad no equivale a una flecha de herencia ni representa necesariamente el sentido temporal de los mensajes.</mark> Una asociación sin flechas no declara necesariamente navegabilidad bidireccional: puede no especificarla. Un pequeño triángulo sólido junto al nombre de asociación, si aparece, indica sentido de lectura del nombre, no navegabilidad.

### 6.3. Asociación y multiplicidades

Una <mark><u>asociación</u> describe vínculos entre instancias de clasificadores</mark>. Un <mark>vínculo (link) es una instancia de la asociación</mark>. Cada extremo puede tener nombre de rol, multiplicidad, navegabilidad y otras propiedades. La <mark>multiplicidad situada junto a una clase indica cuántas instancias de esa clase se relacionan con una instancia situada en el extremo opuesto</mark>.

| Multiplicidad | Límites (mín.–máx.) | Interpretación |
| --- | --- | --- |
| <mark>1</mark> | <mark>1–1</mark> | <mark>Exactamente una.</mark> |
| <mark>0..1</mark> | <mark>0–1</mark> | <mark>Opcional, como máximo una.</mark> |
| <mark>0..* o *</mark> | <mark>0–ilimitado</mark> | <mark>Cero o muchas.</mark> |
| <mark>1..*</mark> | <mark>1–ilimitado</mark> | <mark>Una o muchas.</mark> |
| <mark>2..5</mark> | <mark>2–5</mark> | <mark>Entre dos y cinco.</mark> |
| <mark>3</mark> | <mark>3–3</mark> | <mark>Exactamente tres.</mark> |

El asterisco indica límite superior ilimitado en el modelo (sin máximo finito). Una multiplicidad no se deduce del número de objetos presentes en una captura concreta. Si se omite una multiplicidad en un diagrama de asociación, puede haberse omitido gráficamente; no debe inferirse una regla de negocio sin información suficiente.

**Ejemplos de multiplicidades**

![Lectura de multiplicidades UML en los dos extremos](../../recursos/ejemplos/uml-multiplicidades.svg)

Se lee de izquierda a derecha: un Centro puede agrupar cero o muchos alumnos. De derecha a izquierda: cada Alumno pertenece exactamente a un Centro. La etiqueta 1 está junto a Centro porque cuenta centros para un alumno; 0..* está junto a Alumno porque cuenta alumnos para un centro.

### 6.4. Asociación, agregación y composición

#### 6.4.1. Asociación ordinaria

**Asociación entre docentes y cursos**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Docente
    class Curso
    Docente "0..*" -- "0..*" Curso : imparte
```

En esta asociación ambos extremos admiten cero o varios objetos: un docente puede no impartir cursos y un curso puede no tener docentes. Ninguna de esas reglas implica propiedad todo-parte ni destrucción de objetos. Es suficiente una asociación.

#### 6.4.2. Agregación compartida

**Agregación compartida de empleados**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Equipo
    class Empleado
    Equipo "0..*" o-- "0..*" Empleado : integra
```

<mark>El rombo hueco se coloca junto a Equipo, el todo. Un empleado puede participar en varios equipos, y existe independientemente de ellos según el ejemplo.</mark> UML deja la semántica de la agregación compartida dependiente del dominio; no impone de forma universal un ciclo de vida ni exige que la parte se comparta efectivamente.

#### 6.4.3. Composición

**Composición de un expediente y sus anotaciones**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Expediente
    class Anotacion
    Expediente "1" *-- "0..*" Anotacion : contiene
```

El rombo negro se coloca junto a Expediente. Una Anotacion pertenece en este modelo a un único Expediente y no se comparte simultáneamente entre compuestos. UML impone que una parte compuesta pertenezca como máximo a un compuesto a la vez; el compuesto responde de la existencia de sus partes y al destruirlo se destruyen las partes que todavía le pertenecen. Una parte puede haberse separado antes si las multiplicidades y reglas lo permiten. No significa que en Java el recolector libere inmediatamente la memoria de los objetos.

| Criterio | Asociación | Agregación | Composición |
| --- | --- | --- | --- |
| <mark>Vínculo estructural</mark> | <mark>Sí.</mark> | <mark>Sí.</mark> | <mark>Sí.</mark> |
| <mark>Todo-parte declarado</mark> | <mark>No necesariamente.</mark> | <mark>Sí.</mark> | <mark>Sí.</mark> |
| <mark>Rombo</mark> | <mark>Ninguno.</mark> | <mark>Hueco.</mark> | <mark>Negro.</mark> |
| <mark>Exclusividad del compuesto</mark> | <mark>No impuesta.</mark> | <mark>No impuesta por UML.</mark> | <mark>Como máximo un propietario compuesto simultáneo.</mark> |
| <mark>Ciclo de vida</mark> | <mark>Según dominio.</mark> | <mark>Según dominio.</mark> | <mark>Se destruyen las partes aún contenidas.</mark> |

La composición de objetos en POO (4.3) es más amplia que la composición UML. Una referencia a un repositorio inyectado no implica propiedad compuesta.

### 6.5. Dependencia y navegabilidad

**Dependencia entre servicio y formateador**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class ServicioInforme {
        +generar(formato) void
    }
    class Formateador {
        +formatear(datos) String
    }
    ServicioInforme ..> Formateador : utiliza
```

<mark>Una dependencia expresa que un cambio del proveedor puede afectar al cliente, por ejemplo si ServicioInforme llama a Formateador, lo recibe como parámetro o utiliza su tipo.</mark> Una asociación expresa un vínculo estructural, que en un diseño Java puede implementarse mediante un campo referencia o colección. No toda dependencia temporal debe convertirse en asociación.

La navegabilidad indica que una instancia puede acceder a las relacionadas conforme al modelo. Una asociación puede implementarse en un sentido o en ambos. Si se mantienen dos referencias inversas, las operaciones deben preservar su coherencia.

### 6.6. Generalización y realización

**Generalización y realización en una misma vista**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Persona {
        +identificar() String
    }
    class Empleado {
        +trabajar() void
    }
    class Docente {
        +impartir() void
    }
    class Notificable {
        +notificar() void
    }
    <<interface>> Notificable
    Persona <|-- Empleado
    Empleado <|-- Docente
    Notificable <|.. Docente
```

<mark>Docente hereda de Empleado y, de forma indirecta, de Persona. Realiza además Notificable. Los triángulos apuntan al elemento más general o al contrato.</mark> La generalización no lleva multiplicidades de asociación. Las operaciones y atributos heredados no necesitan repetirse en cada subclase; solo se muestran cuando se redefinen o cuando la vista lo requiere. El hecho de que dos clases posean atributos iguales no basta para establecer una relación de herencia.

Un conjunto de generalizaciones puede declararse {disjoint} si los subtipos no se solapan y {complete} si cubren todas las instancias del tipo general. {overlapping} e {incomplete} expresan las alternativas. Estas son restricciones del modelo UML.

### 6.7. Asociación reflexiva, clase de asociación y asociación n-aria

#### 6.7.1. Asociación reflexiva

**Asociación reflexiva de supervisión**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Empleado
    Empleado "0..1" -- "0..*" Empleado : supervisa
```

El extremo 0..1 representa al supervisor y 0..* a los subordinados. Cada empleado puede tener como máximo un supervisor y supervisar varios empleados. Se trata de instancias de una misma clase; no es una clase que hereda de sí misma. Si se prohíben ciclos o la supervisión de uno mismo, deben declararse esas restricciones adicionalmente.

#### 6.7.2. Clase de asociación

<mark>Si el vínculo entre Alumno y Curso tiene fecha y nota, esos atributos pertenecen a la matrícula y no exclusivamente a Alumno o Curso. UML permite representar Matricula como clase de asociación, unida con una línea discontinua a la asociación de Alumno y Curso.</mark>

![Clase de asociación y representación equivalente mediante clase intermedia](../../recursos/ejemplos/uml-clase-asociacion.svg)

La alternativa mediante clase intermedia es especialmente útil para implementación. Una Matricula corresponde a exactamente un Alumno y un Curso. Si el dominio exige una sola matrícula por pareja, debe expresarse esa restricción, pues las multiplicidades binarias por sí solas permiten varias matrículas entre los mismos objetos.

#### 6.7.3. Asociación n-aria

Una asociación n-aria relaciona tres o más clasificadores simultáneamente, por ejemplo Proveedor, Material y Centro. <mark>UML la representa mediante un rombo de asociación conectado a los participantes; no es el rombo de agregación o composición.</mark> La multiplicidad de un extremo se interpreta fijando una combinación de instancias de los otros extremos. Descomponer una relación ternaria en asociaciones binarias puede perder información.

### 6.8. Correspondencia entre UML y código

| Notación | Implementación Java habitual |
| --- | --- |
| <mark>Clase concreta</mark> | <mark>class.</mark> |
| <mark>Clase abstracta</mark> | <mark>abstract class.</mark> |
| <mark>Interfaz</mark> | <mark>interface.</mark> |
| <mark>Generalización</mark> | <mark>extends.</mark> |
| <mark>Realización</mark> | <mark>implements.</mark> |
| <mark>Asociación a uno</mark> | <mark>Campo referencia de tipo correspondiente.</mark> |
| <mark>Asociación a muchos</mark> | <mark>Colección de referencias.</mark> |
| <mark>Dependencia</mark> | <mark>Tipo de parámetro, variable local, llamada u otro uso.</mark> |
| <mark>Composición</mark> | <mark>Control explícito de creación, propiedad y eliminación lógica.</mark> |

<mark>Los campos y colecciones no garantizan por sí solos las multiplicidades. Para 1 se exige una referencia válida; para 1..* debe impedirse que la colección quede vacía; para 0..1 se admite ausencia; para 2..5 se verifican ambos límites.</mark> El lenguaje Java no impide compartir una referencia a una parte por el mero hecho de guardarla en un campo private.

### 6.9. Caso completo: sistema de formación

<mark>Se desea representar centros, alumnos, cursos y matrículas. Cada alumno pertenece a un centro; un centro puede no tener alumnos.</mark> Los alumnos se matriculan en cursos y cada pareja alumno-curso admite una matrícula. La nota puede estar pendiente. La siguiente es una vista de diseño, no un esquema de tablas. Se muestra la navegación desde Alumno hacia Centro y desde Matricula hacia Alumno y Curso, tal como se implementa después.

**Modelo de clases del dominio**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Centro {
        -String id
        -String nombre
    }
    class Alumno {
        -String id
        -String nombre
    }
    class Curso {
        -String id
        -String nombre
    }
    class Matricula {
        -Integer nota
        +calificar(int nuevaNota) void
        +estaAprobada() boolean
    }
    Alumno "0..*" --> "1" Centro : pertenece
    Matricula "0..*" --> "1" Alumno : corresponde
    Matricula "0..*" --> "1" Curso : corresponde
```

| Clase | Responsabilidad |
| --- | --- |
| Centro | Identificar el centro de formación. |
| Alumno | Identificar al participante. |
| Curso | Representar la actividad formativa. |
| Matricula | Vincular alumno y curso y mantener el estado de calificación. |

El siguiente fragmento Java traduce las asociaciones unidireccionales necesarias a campos. Se trata de una variante de las clases anteriores, no de clases que se añadan al mismo archivo con nombres duplicados.

```java
import java.util.Objects;

record Centro(String id, String nombre) {}

record Alumno(String id, String nombre, Centro centro) {
    Alumno {
        Objects.requireNonNull(centro);
    }
}

record Curso(String id, String nombre) {}

class Matricula {
    private final Alumno alumno;
    private final Curso curso;
    private Integer nota;

    Matricula(Alumno alumno, Curso curso) {
        this.alumno = Objects.requireNonNull(alumno);
        this.curso = Objects.requireNonNull(curso);
    }

    public void calificar(int nuevaNota) {
        if (nuevaNota < 0 || nuevaNota > 10) {
            throw new IllegalArgumentException("Nota no válida");
        }
        nota = nuevaNota;
    }

    public boolean estaAprobada() {
        return nota != null && nota >= 5;
    }
}
```

Los records de Java 17 representan datos mediante componentes de solo lectura superficial y generan métodos de acceso para dichos componentes. El fragmento no implementa la restricción de unicidad global: un repositorio debe impedir que se almacenen dos matrículas con la misma pareja de identificadores. Tampoco exige que todos los identificadores de los records sean no nulos; se presupone que se validan al crear los datos del ejemplo.

```java
Centro norte = new Centro("F1", "Norte");
Alumno ana = new Alumno("A1", "Ana", norte);
Curso sql = new Curso("C1", "Bases de datos");

Matricula m = new Matricula(ana, sql);
m.calificar(8);

System.out.println(m.estaAprobada());
```

El resultado es `true`. El modelo de objetos admite una nota pendiente. Si la columna de la base de datos exige `NOT NULL`, hay que adaptar el esquema o representar la nota pendiente sin almacenarla como nulo.

### 6.10. Interpretación y construcción del diagrama

Para construir un diagrama de clases se <mark>identifican primero conceptos y responsabilidades</mark>. Se añaden <mark>atributos necesarios, operaciones que expresan el comportamiento y relaciones justificadas</mark>. Después se establecen <mark>multiplicidades en ambos extremos, dirección de navegación cuando proceda y restricciones</mark> que no pueden expresarse solo con multiplicidades.

| Regla del problema | Elemento UML |
| --- | --- |
| Cada alumno pertenece a un centro. | 1 junto a Centro. |
| Un centro puede carecer de alumnos. | 0..* junto a Alumno. |
| Una matrícula corresponde a un alumno y un curso. | Dos asociaciones, cada una con 1 en el extremo del elemento referido. |
| Solo una matrícula por pareja alumno-curso. | Restricción adicional de unicidad de la pareja. |
| Nota opcional entre 0 y 10. | Atributo con multiplicidad 0..1 y restricción de rango. |
| Un notificador de correo satisface Notificador. | Realización hacia la interfaz. |

No debe confundirse una multiplicidad UML con la cardinalidad máxima expresada en el centro de una relación Chen ni con los terminadores de Crow's Foot. Las convenciones son distintas aunque puedan representar reglas de negocio relacionadas.

## 7. Diagramas UML de comportamiento e interacción

### 7.1. Casos de uso

<mark>Un caso de uso describe una capacidad observable del sistema que produce un resultado de valor para uno o varios actores. Un actor representa un rol externo, humano u otro sistema, y no una persona concreta.</mark> El límite del sistema contiene las elipses de los casos de uso. La distinción entre actor principal y secundario depende de su papel, no de su posición a izquierda o derecha.

![Diagrama UML de casos de uso del sistema de formación](../../recursos/ejemplos/uml-casos-uso.svg)

| Relación | Dirección | Significado |
| --- | --- | --- |
| <mark>Asociación</mark> | <mark>Línea continua entre actor y caso.</mark> | <mark>Participación o comunicación.</mark> |
| <mark>«include»</mark> | <mark>Caso base → caso incluido.</mark> | <mark>Incorpora el comportamiento del incluido.</mark> |
| <mark>«extend»</mark> | <mark>Caso de extensión → caso base.</mark> | <mark>Añade comportamiento bajo condiciones en puntos de extensión.</mark> |
| <mark>Generalización</mark> | <mark>Específico → general, triángulo hueco.</mark> | <mark>Especializa un actor o caso de uso.</mark> |

En el ejemplo, el actor Gestor participa en Matricular alumno, que incluye Comprobar plazas. Enviar aviso extiende Matricular alumno si el alumno solicita aviso y la matrícula se completa correctamente. Include no significa que el incluido se ejecute antes por definición; extend no representa una mera secuencia temporal ni es la única forma de describir comportamiento opcional.

Un caso de uso puede documentarse con actor principal, precondiciones, flujo principal, alternativas y postcondiciones. Por ejemplo, Matricular alumno presupone alumno y curso válidos; comprueba plazas, registra matrícula si hay disponibilidad y confirma el resultado. Si no hay plazas, no crea matrícula.

### 7.2. Diagramas de secuencia

<mark>Un diagrama de secuencia representa mensajes entre participantes ordenados de arriba abajo. Un mensaje puede expresar una llamada a un método, una señal u otra comunicación; no siempre es una llamada síncrona.</mark> La línea de vida identifica la participación de una instancia o rol. La activación muestra un intervalo de ejecución. Las flechas distinguen llamadas, mensajes asíncronos y respuestas.

**Calificación de una matrícula**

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
  sequence:
    diagramMarginX: 28
    diagramMarginY: 20
    actorMargin: 28
    width: 150
    height: 60
    boxTextMargin: 10
    wrap: true
    wrapPadding: 12
    actorFontFamily: 'Arial, sans-serif'
    actorFontSize: 15
    messageFontFamily: 'Arial, sans-serif'
    messageFontSize: 15
    noteFontFamily: 'Arial, sans-serif'
    noteFontSize: 15
    useMaxWidth: true
---
sequenceDiagram
    actor D as Docente
    participant S as ServicioMatriculas
    participant R as MatriculaRepository
    participant M as Matricula
    D->>S: calificar(id, nota)
    activate S
    S->>R: buscar(id)
    R-->>S: matricula
    S->>M: calificar(nota)
    alt Nota válida
        M-->>S: confirmación
        S->>R: guardar(matricula)
        R-->>S: guardada
        S-->>D: éxito
    else Nota no válida
        M-->>S: excepción
        S-->>D: error
    end
    deactivate S
```

El fragmento alt representa las alternativas de calificación; con nota igual a 8 se sigue la rama válida. La figura presupone una matrícula existente y omite la gestión transaccional. Los fragmentos opt y loop representan comportamiento opcional y repetido. El orden vertical no mide duración real.

### 7.3. Máquinas de estados

<mark>Un estado representa una situación estable de un objeto. Una transición conecta estados y puede etiquetarse como evento [guarda] / efecto. Una guarda es una condición que debe cumplirse para que la transición pueda dispararse.</mark>

**Ciclo de vida de una solicitud de matrícula**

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
  state:
    padding: 16
    useMaxWidth: true
---
stateDiagram-v2
    [*] --> Pendiente
    Pendiente --> Admitida : aceptar [hayPlazas]
    Pendiente --> Rechazada : rechazar
    Pendiente --> Cancelada : cancelar
    Admitida --> Cancelada : cancelar
    Admitida --> Finalizada : cerrar
    Rechazada --> [*]
    Cancelada --> [*]
    Finalizada --> [*]
```

El círculo inicial representa entrada a la máquina; el final indica terminación de esa región. Pendiente, Admitida y Rechazada son estados, mientras que aceptar, rechazar y cancelar son eventos. Una actividad entry se realiza al entrar y exit al salir. Las transiciones internas no deben confundirse con salir y volver a entrar en un estado. Estados compuestos permiten organizar subestados; regiones ortogonales permiten comportamiento concurrente.

### 7.4. Diagramas de actividades

<mark>Los diagramas de actividades representan flujos de control u objetos. Una acción se representa mediante rectángulo redondeado; decisión y merge mediante rombo; fork y join mediante barras para dividir y sincronizar flujos concurrentes.</mark>

![Actividad UML de matriculación con decisión y sincronización](../../recursos/ejemplos/uml-actividad.svg)

En el ejemplo se valida disponibilidad. Si no hay plazas se informa del rechazo; si hay plazas se registra la matrícula y después pueden ejecutarse en paralelo la generación del justificante y el registro de auditoría. La barra join sincroniza ambos flujos antes de confirmar. Las particiones o calles (swimlanes) agrupan acciones según responsabilidades, no representan estados.

### 7.5. Otros diagramas de interacción

| Diagrama | Elementos y aplicación |
| --- | --- |
| <mark>Comunicación</mark> | <mark>Participantes y vínculos con mensajes numerados, por ejemplo 1: calificar, 1.1: buscar, 1.2: guardar. Destaca la colaboración estructural.</mark> |
| <mark>Visión general de interacción</mark> | <mark>Nodos de control que referencian interacciones completas; combina el flujo de actividad con interacciones.</mark> |
| <mark>Temporización</mark> | <mark>Líneas temporales con estados o valores y restricciones temporales; útil para protocolos y sistemas de tiempo real.</mark> |

<mark>Secuencia destaca el orden de mensajes; comunicación (colaboración en UML 1.x), los vínculos. Ambos pueden describir una interacción. Temporización representa cambios y restricciones temporales; la distancia vertical de secuencia no mide tiempo real.</mark>

## 8. Otros diagramas UML estructurales

### 8.1. Diagramas de objetos

<mark>Un diagrama de objetos muestra instancias concretas de clases en un instante. La notación instancia:Clase se subraya; los atributos se muestran con valores, no con una declaración de tipo general. Los vínculos instancian asociaciones.</mark>

![Instancias y vínculos del sistema de formación](../../recursos/ejemplos/uml-objetos.svg)

La figura presenta norte:Centro, ana:Alumno, sql:Curso y m:Matricula con nota 8. Un modelo puede admitir muchos alumnos aunque el diagrama muestre uno solo.

### 8.2. Componentes y paquetes

<mark>Un diagrama de componentes modela unidades de software, interfaces provistas y requeridas y dependencias. El círculo (lollipop) indica interfaz provista y el semicírculo (socket) una interfaz requerida, cuando se usa esa representación. Los conectores de ensamblaje vinculan requerimientos y provisiones compatibles.</mark>

![Componentes de formación y contratos](../../recursos/ejemplos/uml-componentes.svg)

Un diagrama de paquetes organiza elementos en agrupaciones con nombres y dependencias. El paquete de aplicación puede depender del dominio, y el de infraestructura puede realizar contratos del dominio. Las relaciones «import» y «access» tienen reglas UML propias y no equivalen automáticamente a herencia.

### 8.3. Despliegue

<mark>Un diagrama de despliegue representa nodos físicos o entornos de ejecución, artefactos desplegados y caminos de comunicación. Un dispositivo puede contener un entorno de ejecución; un artefacto puede manifestar un componente software. Un componente lógico no equivale por sí mismo a una máquina.</mark>

![Despliegue simplificado del sistema de formación](../../recursos/ejemplos/uml-despliegue.svg)

El navegador presenta la interfaz, el servidor de aplicación ejecuta la lógica y el servidor de datos proporciona persistencia.

### 8.4. Estructura compuesta y perfiles

<mark>Un diagrama de estructura compuesta describe la organización interna de un clasificador, con partes, puertos y conectores. Un puerto es un punto de interacción de un clasificador con su entorno. Puede tener interfaces provistas y requeridas.</mark>

Un diagrama de perfiles representa extensiones de metaclases UML y relaciones entre estereotipos.

## 9. Patrones de diseño

### 9.1. Concepto y clasificación

<mark>Un <u>patrón de diseño</u> es una solución reutilizable a un problema recurrente de diseño. Describe intención, participantes, colaboraciones y consecuencias; no es código prefabricado ni una arquitectura completa.</mark>

El catálogo clásico de Gamma, Helm, Johnson y Vlissides (Gang of Four, GoF) reúne 23 patrones de diseño, organizados en tres familias.

| Familia | Finalidad |
| --- | --- |
| <mark>Creacionales (5)</mark> | <mark>Controlar cómo se crean objetos.</mark> |
| <mark>Estructurales (7)</mark> | <mark>Organizar clases y objetos en estructuras mayores.</mark> |
| <mark>Comportamiento (11)</mark> | <mark>Distribuir responsabilidades y coordinar colaboraciones.</mark> |

Además del nivel de diseño, existen patrones de análisis (estructuras conceptuales recurrentes, como cantidad con valor y unidad) y patrones arquitectónicos (organización de subsistemas).

### 9.2. Patrones creacionales

| Patrón | Intención |
| --- | --- |
| <mark>Singleton</mark> | <mark>Garantizar una instancia dentro de un ámbito definido y proporcionar acceso a ella.</mark> |
| <mark>Factory Method</mark> | <mark>Delegar en una especialización la decisión sobre el producto creado.</mark> |
| <mark>Abstract Factory</mark> | <mark>Crear familias de productos relacionados sin depender de clases concretas.</mark> |
| <mark>Builder</mark> | <mark>Construir un objeto complejo paso a paso, separando construcción y representación.</mark> |
| <mark>Prototype</mark> | <mark>Crear nuevos objetos copiando un prototipo.</mark> |

#### 9.2.1. Factory Method

El creador define una operación de creación; sus subclases deciden qué producto concreto instanciar. El código que utiliza el producto depende de su interfaz.

**Factory Method: creador y producto**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Notificador {
        +enviar(String mensaje) void
    }
    <<interface>> Notificador
    class CreadorAvisos {
        #crearNotificador() Notificador*
        +avisar(String mensaje) void
    }
    <<abstract>> CreadorAvisos
    class CreadorConsola {
        #crearNotificador() Notificador
    }
    class NotificadorConsola {
        +enviar(String mensaje) void
    }
    CreadorAvisos <|-- CreadorConsola
    Notificador <|.. NotificadorConsola
    CreadorAvisos ..> Notificador : usa
    CreadorConsola ..> NotificadorConsola : crea
```

```java
abstract class CreadorAvisos {
    protected abstract Notificador crearNotificador();

    public void avisar(String mensaje) {
        crearNotificador().enviar(mensaje);
    }
}

class CreadorConsola extends CreadorAvisos {
    @Override
    protected Notificador crearNotificador() {
        return new NotificadorConsola();
    }
}
```

<mark>La llamada new CreadorConsola().avisar("Matrícula registrada") muestra ese mensaje. Factory Method no equivale necesariamente a una fábrica estática que contiene un switch: en el patrón GoF el método de creación es un punto de extensión del creador.</mark>

#### 9.2.2. Abstract Factory, Builder y Prototype

<mark>Abstract Factory ofrece operaciones para crear familias de productos compatibles sin que el cliente conozca las clases concretas.</mark>

**Abstract Factory**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class FabricaInterfaz {
        +crearBoton() Boton
        +crearCampo() Campo
    }
    <<interface>> FabricaInterfaz
    class FabricaClara {
        +crearBoton() Boton
        +crearCampo() Campo
    }
    class FabricaOscura {
        +crearBoton() Boton
        +crearCampo() Campo
    }
    class Boton
    <<interface>> Boton
    class Campo
    <<interface>> Campo
    class Cliente
    FabricaInterfaz <|.. FabricaClara
    FabricaInterfaz <|.. FabricaOscura
    FabricaInterfaz ..> Boton : crea
    FabricaInterfaz ..> Campo : crea
    Cliente --> FabricaInterfaz
```

<mark>Cada fábrica concreta devuelve botones y campos de su familia (por ejemplo, BotonClaro y CampoClaro). Factory Method se centra en un punto de creación extensible; Abstract Factory en un contrato para varios productos relacionados.</mark>

Builder separa la construcción gradual del producto de su representación. Un Director opcional coordina pasos, por ejemplo preparar cabecera, cuerpo y pie de un informe. Distintos constructores pueden producir HTML o texto.

**Builder**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class DirectorInforme {
        +construir() void
    }
    class ConstructorInforme {
        +cabecera() void
        +cuerpo() void
        +pie() void
    }
    <<interface>> ConstructorInforme
    class ConstructorHTML {
        +resultado() String
    }
    class ConstructorTexto {
        +resultado() String
    }
    DirectorInforme --> ConstructorInforme
    ConstructorInforme <|.. ConstructorHTML
    ConstructorInforme <|.. ConstructorTexto
```

Un Builder también puede ofrecer operaciones encadenadas y validación en build, sin director explícito. Prototype crea objetos a partir de un ejemplar existente; la copia superficial o profunda se elige.

#### 9.2.3. Singleton

```java
enum Configuracion {
    INSTANCIA;

    public String idioma() {
        return "es";
    }
}
```

Configuracion.INSTANCIA identifica una única instancia en su contexto de carga, no entre servidores o procesos. Singleton puede introducir estado global y acoplamiento. La inicialización perezosa requiere controlar la concurrencia.

Implementación clásica: constructor privado, instancia estática y método de acceso.

```java
final class ConfiguracionUnica {
    private static final ConfiguracionUnica INSTANCIA =
        new ConfiguracionUnica();

    private ConfiguracionUnica() {}

    public static ConfiguracionUnica getInstancia() {
        return INSTANCIA;
    }
}
```

getInstancia devuelve la misma referencia dentro de su contexto de carga. La inicialización estática de Java evita la carrera de creación; un constructor privado por sí solo no garantiza unicidad.

### 9.3. Patrones estructurales

| Patrón | Intención |
| --- | --- |
| <mark>Adapter</mark> | <mark>Convertir una interfaz existente en otra esperada por el cliente.</mark> |
| <mark>Bridge</mark> | <mark>Separar una abstracción de su implementación para que varíen independientemente.</mark> |
| <mark>Composite</mark> | <mark>Tratar objetos individuales y composiciones de objetos de forma uniforme.</mark> |
| <mark>Decorator</mark> | <mark>Añadir responsabilidades mediante envoltorios que respetan un contrato.</mark> |
| <mark>Facade</mark> | <mark>Proporcionar una interfaz simplificada a un subsistema.</mark> |
| <mark>Flyweight</mark> | <mark>Compartir estado intrínseco para reducir el coste de numerosos objetos.</mark> |
| <mark>Proxy</mark> | <mark>Interponer un representante que controla el acceso a otro objeto.</mark> |

#### 9.3.1. Adapter

**Adapter: contrato y servicio adaptado**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Notificador {
        +enviar(String mensaje) void
    }
    <<interface>> Notificador
    class ServicioLegado {
        +publicar(String texto) void
    }
    class AdaptadorNotificador {
        +enviar(String mensaje) void
    }
    Notificador <|.. AdaptadorNotificador
    AdaptadorNotificador --> ServicioLegado : delega
```

El cliente llama a enviar; el adaptador traduce la llamada a publicar. El servicio legado no necesita cambiar. Esta variante utiliza un adaptador de objeto. Existe también un adaptador de clase, basado en herencia cuando el lenguaje y los tipos lo permiten.

```java
class ServicioLegado {
    public void publicar(String texto) {
        System.out.println(texto);
    }
}

class AdaptadorNotificador implements Notificador {
    private final ServicioLegado legado;

    AdaptadorNotificador(ServicioLegado legado) {
        this.legado = legado;
    }

    public void enviar(String mensaje) {
        legado.publicar(mensaje);
    }
}
```

enviar("Aviso") muestra Aviso a través de publicar.

#### 9.3.2. Composite

**Composite: elementos simples y compuestos**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Elemento {
        +contar() int
    }
    <<interface>> Elemento
    class Documento {
        +contar() int
    }
    class Carpeta {
        +contar() int
    }
    Elemento <|.. Documento
    Elemento <|.. Carpeta
    Carpeta "0..1" *-- "0..*" Elemento : contiene
```

En este modelo cada carpeta contiene elementos que pueden ser documentos u otras carpetas. contar puede devolver 1 en Documento y la suma de sus hijos en Carpeta. Se evita la creación de ciclos y se exige propiedad exclusiva para justificar el rombo negro. Una carpeta raíz no pertenece a otro compuesto.

#### 9.3.3. Decorator, Proxy y Facade

**Decorator: notificador envuelto**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Notificador {
        +enviar(String mensaje) void
    }
    <<interface>> Notificador
    class NotificadorConsola {
        +enviar(String mensaje) void
    }
    class NotificadorAuditoria {
        +enviar(String mensaje) void
    }
    Notificador <|.. NotificadorConsola
    Notificador <|.. NotificadorAuditoria
    NotificadorAuditoria --> Notificador : envuelto
```

<mark>Decorator mantiene el contrato y añade comportamiento antes o después de delegar. Es posible combinar envoltorios, por ejemplo uno para registrar notificaciones y otro para medir su duración.</mark>

**Proxy de acceso**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Cliente
    class Factura {
        +consultar() String
    }
    <<interface>> Factura
    class FacturaReal {
        +consultar() String
    }
    class ProxyFactura {
        +consultar() String
    }
    Cliente --> Factura
    Factura <|.. FacturaReal
    Factura <|.. ProxyFactura
    ProxyFactura --> FacturaReal : controla acceso
```

Proxy conserva un contrato compatible y controla acceso, carga diferida o comunicación. Su finalidad difiere de la extensión de responsabilidades de Decorator.

**Facade de matriculación**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Cliente
    class FachadaFormacion {
        +matricular() void
    }
    class ControlPlazas
    class ServicioMatriculas
    class ServicioAvisos
    Cliente --> FachadaFormacion
    FachadaFormacion --> ControlPlazas
    FachadaFormacion --> ServicioMatriculas
    FachadaFormacion --> ServicioAvisos
```

<mark>Facade ofrece una operación de alto nivel que coordina varias clases. No necesita implementar Singleton ni Factory Method; pueden combinarse si existe una necesidad independiente.</mark>

![Patrón Decorator como envoltorios anidados de cifrado y compresión alrededor de un componente con contrato común.](../../recursos/imagenes/decorator-envoltorios.svg)

#### 9.3.4. Bridge y Flyweight

Bridge separa dos dimensiones de variación. Por ejemplo, los tipos de informe y los formatos de salida pueden evolucionar independientemente si cada informe utiliza un contrato de renderizado, en lugar de una subclase por combinación.

Flyweight separa estado intrínseco compartido de estado extrínseco suministrado por el cliente. En un editor, numerosos caracteres pueden compartir un objeto con su forma tipográfica; la posición concreta se mantiene fuera de ese objeto. Su objetivo es reducir memoria a cambio de gestionar el estado externo.

### 9.4. Patrones de comportamiento

| Patrón | Intención |
| --- | --- |
| <mark>Chain of Responsibility</mark> | <mark>Pasar una solicitud por una cadena de posibles manejadores.</mark> |
| <mark>Command</mark> | <mark>Encapsular una solicitud como objeto.</mark> |
| <mark>Interpreter</mark> | <mark>Representar una gramática y evaluar expresiones de un lenguaje.</mark> |
| <mark>Iterator</mark> | <mark>Recorrer elementos sin exponer la representación interna.</mark> |
| <mark>Mediator</mark> | <mark>Centralizar reglas de colaboración entre objetos.</mark> |
| <mark>Memento</mark> | <mark>Capturar y restaurar estado sin exponer indebidamente su representación.</mark> |
| <mark>Observer</mark> | <mark>Notificar a dependientes los cambios o eventos de un sujeto.</mark> |
| <mark>State</mark> | <mark>Variar el comportamiento según el estado interno.</mark> |
| <mark>Strategy</mark> | <mark>Intercambiar algoritmos mediante un contrato común.</mark> |
| <mark>Template Method</mark> | <mark>Definir el esqueleto de un algoritmo y permitir especializar pasos.</mark> |
| <mark>Visitor</mark> | <mark>Añadir operaciones sobre una estructura de elementos mediante despacho de visitas.</mark> |

#### 9.4.1. Strategy

<mark>Strategy encapsula algoritmos intercambiables. El contexto delega el cálculo en una estrategia y no necesita conocer sus clases concretas.</mark>

**Strategy: contexto y algoritmos intercambiables**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Tarifa {
        +importe(double base) double
    }
    <<interface>> Tarifa
    class TarifaNormal {
        +importe(double base) double
    }
    class TarifaReducida {
        +importe(double base) double
    }
    class CalculadorTarifa {
        +calcular(double base) double
    }
    Tarifa <|.. TarifaNormal
    Tarifa <|.. TarifaReducida
    CalculadorTarifa --> Tarifa : estrategia
```

```java
interface Tarifa {
    double importe(double base);
}

class TarifaNormal implements Tarifa {
    public double importe(double base) {
        return base;
    }
}

class TarifaReducida implements Tarifa {
    public double importe(double base) {
        return base * 0.8;
    }
}

class CalculadorTarifa {
    private final Tarifa estrategia;

    CalculadorTarifa(Tarifa estrategia) {
        this.estrategia = estrategia;
    }

    public double calcular(double base) {
        return estrategia.importe(base);
    }
}
```

Con base 100, TarifaNormal devuelve 100 y TarifaReducida 80. Los cálculos monetarios requieren un tipo decimal y reglas de redondeo adecuadas. El contexto no necesita un condicional para cada nueva estrategia.

#### 9.4.2. Observer

**Observer: publicador y suscriptores**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Observador {
        +actualizar(mensaje) void
    }
    <<interface>> Observador
    class Publicador {
        +suscribir(observador) void
        +retirar(observador) void
        +publicar(mensaje) void
    }
    class ObservadorConsola {
        +actualizar(mensaje) void
    }
    Observador <|.. ObservadorConsola
    Publicador "0..*" --> "0..*" Observador : suscritos
```

**Notificación a dos observadores**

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
  sequence:
    diagramMarginX: 28
    diagramMarginY: 20
    actorMargin: 28
    width: 150
    height: 60
    boxTextMargin: 10
    wrap: true
    wrapPadding: 12
    actorFontFamily: 'Arial, sans-serif'
    actorFontSize: 15
    messageFontFamily: 'Arial, sans-serif'
    messageFontSize: 15
    noteFontFamily: 'Arial, sans-serif'
    noteFontSize: 15
    useMaxWidth: true
---
sequenceDiagram
    participant P as Publicador
    participant O1 as Observador A
    participant O2 as Observador B
    P->>O1: actualizar(mensaje)
    O1-->>P: retorno
    P->>O2: actualizar(mensaje)
    O2-->>P: retorno
```

El sujeto notifica a los observadores registrados sin depender de sus clases concretas. La notificación puede ser síncrona o asíncrona según la implementación; el patrón no garantiza orden, entrega persistente ni funcionamiento distribuido. Retirar suscripciones evita referencias innecesarias y posibles fugas de memoria. Observer no equivale necesariamente a un broker de eventos.

#### 9.4.3. State y Template Method

State delega el comportamiento dependiente del estado a objetos que representan estados. Una factura emitida puede abonarse, pero una anulada debe rechazar el abono.

**State aplicado a una factura simplificada**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Factura {
        +abonar() void
        +estadoActual() String
    }
    class EstadoFactura {
        +abonar(Factura factura) void
    }
    <<interface>> EstadoFactura
    class Emitida
    class Pagada
    class Anulada
    Factura --> EstadoFactura : estado actual
    EstadoFactura <|.. Emitida
    EstadoFactura <|.. Pagada
    EstadoFactura <|.. Anulada
```

| Estado actual | Abono total | Estado posterior |
| --- | --- | --- |
| Emitida | Aceptar abono. | Pagada |
| Pagada | Rechazar abono duplicado. | Pagada |
| Anulada | Rechazar abono. | Anulada |

El contexto delega abonar al estado actual. Emitida realiza la transición a Pagada, mientras las demás rechazan la operación. <mark>El modelo omite abonos parciales. Una máquina de estados expresa transiciones; State es una posible implementación de ese comportamiento. A diferencia de Strategy, el cambio de estado forma parte del ciclo de vida del contexto.</mark>

<mark>Template Method fija el orden de los pasos y deja puntos de extensión a las subclases.</mark>

```java
abstract class GeneradorInforme {
    public final void generar() {
        cabecera();
        contenido();
        pie();
    }

    protected void cabecera() {
        System.out.println("Informe");
    }

    protected abstract void contenido();

    protected void pie() {
        System.out.println("Fin");
    }
}

class InformeMatriculas extends GeneradorInforme {
    protected void contenido() {
        System.out.println("Matrículas");
    }
}
```

Al ejecutar generar sobre InformeMatriculas se muestran Informe, Matrículas y Fin. El método plantilla final impide sobrescribir el esqueleto. Strategy favorece composición; Template Method utiliza herencia.

#### 9.4.4. Command, Iterator y otros patrones

Command representa una solicitud mediante un objeto con una operación de ejecución. Se separa quien solicita la acción (invocador) de quien realiza el trabajo (receptor).

**Command: invocador, comando y receptor**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class Invocador
    class Comando {
        +ejecutar() void
    }
    <<interface>> Comando
    class ComandoExportar
    class Exportador
    Invocador --> Comando
    Comando <|.. ComandoExportar
    ComandoExportar --> Exportador : receptor
```

<mark>Un comando puede almacenarse en una cola o conservar información para deshacer una acción reversible. Memento captura el estado de un objeto para restaurarlo sin exponer indebidamente su estructura. Command representa una acción; Memento conserva estado. Pueden colaborar para implementar Undo.</mark>

Iterator separa el recorrido de la representación de una colección. En Java, Iterable proporciona iterator y el objeto Iterator mantiene el estado mediante hasNext y next. Separarlos permite recorridos independientes.

```java
static void mostrar(Iterable<String> elementos) {
    java.util.Iterator<String> it = elementos.iterator();
    while (it.hasNext()) {
        System.out.println(it.next());
    }
}
```

El método, declarado dentro de una clase, acepta listas o conjuntos iterables de cadenas. List.of("A", "B") produce A y B, en ese orden. Un conjunto solo garantiza orden si su implementación lo especifica. next sin elementos restantes lanza NoSuchElementException.

<mark>Chain of Responsibility pasa una petición entre manejadores; algunos pueden interrumpir la cadena. Mediator concentra reglas de interacción.</mark> Visitor separa operaciones del conjunto de elementos, a costa de que añadir tipos nuevos pueda exigir modificar visitantes. <mark>Interpreter representa reglas de una gramática para evaluar expresiones; no sustituye necesariamente a un analizador completo.</mark>

### 9.5. Diferencias entre patrones de propósito próximo

| Patrones | Criterio distintivo |
| --- | --- |
| <mark>Factory Method / Abstract Factory / Builder</mark> | <mark>Punto de creación especializado / familias compatibles / construcción por pasos.</mark> |
| <mark>Adapter / Decorator / Proxy / Facade</mark> | <mark>Cambiar interfaz / añadir responsabilidad / controlar acceso / simplificar subsistema.</mark> |
| <mark>Composite / Decorator</mark> | <mark>Árbol de elementos / envoltorio de un elemento.</mark> |
| <mark>Strategy / State / Template Method</mark> | <mark>Algoritmo intercambiable / comportamiento dependiente del estado / esqueleto especializado mediante herencia.</mark> |
| <mark>Command / Memento</mark> | <mark>Encapsular una acción / conservar estado restaurable.</mark> |
| <mark>Observer / Mediator</mark> | <mark>Notificar a dependientes / coordinar sus interacciones.</mark> |

<mark>La forma del diagrama por sí sola no basta para identificar un patrón: Strategy y State pueden compartir una estructura similar, pero responden a problemas distintos.</mark>

### 9.6. Patrones arquitectónicos y de aplicación

<mark>Los patrones arquitectónicos organizan los componentes y sus responsabilidades. MVC, MVP y MVVM separan la presentación de los datos y las reglas de negocio. No pertenecen al catálogo de los 23 patrones GoF.</mark>

Repository abstrae colecciones del dominio; DAO encapsula acceso a datos; DTO (Data Transfer Object) transporta datos; Service Layer coordina casos de uso. Capas de presentación, negocio y persistencia son separaciones lógicas, no necesariamente físicas (temas 5 y 6).

#### 9.6.1. Principales patrones arquitectónicos

| Patrón | Organización y finalidad |
| --- | --- |
| <mark>Layered</mark> | <mark>Capas con dependencias reguladas; las variantes estrictas limitan el acceso a capas adyacentes.</mark> |
| <mark>Client-Server</mark> | <mark>Clientes solicitan servicios a servidores.</mark> |
| <mark>Master-Worker (Master-Slave, denominación histórica)</mark> | <mark>Un coordinador distribuye tareas y reúne resultados de trabajadores.</mark> |
| <mark>Pipe and Filter</mark> | <mark>Filtros sucesivos transforman datos que circulan por conductos.</mark> |
| <mark>Broker</mark> | <mark>Un intermediario facilita la comunicación distribuida.</mark> |
| <mark>Peer-to-Peer</mark> | <mark>Nodos que pueden actuar como proveedores y consumidores.</mark> |
| <mark>Event Bus</mark> | <mark>Productores emiten eventos y consumidores se suscriben.</mark> |
| <mark>MVC, MVP y MVVM</mark> | <mark>Separan la lógica de presentación de la lógica de negocio.</mark> |
| <mark>Arquitectura hexagonal (Ports and Adapters)</mark> | <mark>Aísla la lógica de negocio de tecnologías externas mediante puertos y adaptadores (tema 6).</mark> |
| <mark>Blackboard</mark> | <mark>Componentes especializados colaboran sobre un espacio común de conocimiento.</mark> |
| <mark>Interpreter (nivel arquitectónico)</mark> | <mark>Organiza la ejecución alrededor de la interpretación de un lenguaje.</mark> |

Interpreter también es un patrón GoF. Event Bus desacopla productores y consumidores; ESB (Enterprise Service Bus) integra, enruta y transforma mensajes entre sistemas.

En los tres patrones de presentación, el <mark>modelo representa el estado y las reglas de la aplicación; no equivale únicamente a la base de datos</mark>. La <mark>vista muestra información y recoge acciones del usuario</mark>. La <mark>diferencia se encuentra en el componente que coordina esa interacción</mark>.

| Patrón | Componente de coordinación | Ejemplo de funcionamiento |
| --- | --- | --- |
| <mark>MVC (Model-View-Controller, modelo-vista-controlador)</mark> | <mark>Controller: recibe acciones, consulta o modifica el modelo y coordina la presentación.</mark> | <mark>En ASP.NET Core MVC o Spring MVC, al solicitar un expediente, el controlador obtiene sus datos y selecciona la vista que los muestra.</mark> |
| <mark>MVP (Model-View-Presenter, modelo-vista-presentador)</mark> | <mark>Presenter: contiene la lógica de presentación y coordina la vista mediante una interfaz. El modelo no depende de la vista.</mark> | <mark>Al pulsar Buscar, la vista delega en el presentador, que consulta el modelo y pide a la vista mostrar el resultado.</mark> |
| <mark>MVVM (Model-View-ViewModel, modelo-vista-modelo de vista)</mark> | <mark>ViewModel: expone propiedades con el estado de presentación y acciones o comandos; no necesita conocer los controles concretos de la vista.</mark> | <mark>Al pulsar Buscar, un comando del ViewModel obtiene los datos y modifica una propiedad enlazada a la interfaz, que refleja el cambio.</mark> |

En <mark>MVP</mark>, la variante <mark>vista pasiva (Passive View) delega también la actualización de la interfaz en el presentador</mark>; otras variantes permiten que la vista realice parte de esa tarea. <mark>En MVVM, el enlace de datos (data binding) conecta propiedades de la vista y del ViewModel</mark>, y puede ser <mark>unidireccional o bidireccional</mark>. <mark>WPF y .NET MAUI</mark> son ejemplos de tecnologías que permiten aplicar MVVM mediante XAML (tema 5, apartado 9.4). La separación facilita probar la lógica de presentación sin ejecutar los controles gráficos.

#### 9.6.2. Patrones de aplicaciones empresariales

El catálogo histórico Core J2EE Patterns incluye patrones aplicados a sistemas empresariales, distintos del catálogo GoF.

| Patrón | Aplicación |
| --- | --- |
| <mark>Intercepting Filter</mark> | <mark>Preprocesar o posprocesar solicitudes mediante filtros reutilizables, por ejemplo autenticación.</mark> |
| <mark>Composite View</mark> | <mark>Construir una vista compleja mediante vistas parciales reutilizables.</mark> |
| <mark>Front Controller</mark> | <mark>Centralizar la recepción y distribución de solicitudes de presentación.</mark> |
| <mark>DAO</mark> | <mark>Separar persistencia de lógica de negocio.</mark> |
| <mark>Data Mapper</mark> | <mark>Transferir datos entre objetos y almacenamiento sin exigir que el objeto conozca el mapeo.</mark> |
| <mark>Active Record</mark> | <mark>Representar datos y operaciones de persistencia en el propio objeto.</mark> |

Data Mapper y Active Record son patrones de persistencia adicionales, no entradas del catálogo GoF ni del catálogo Core J2EE.

## 10. Integración del diseño y la implementación

### 10.1. Colaboración de clases y patrones en el sistema de formación

<mark>Un servicio de matrícula puede solicitar una notificación después de confirmar la unidad de trabajo. No se debe enviar un aviso de éxito antes de que la confirmación se haya completado. En sistemas distribuidos pueden requerirse mecanismos adicionales de entrega fiable.</mark>

**Vista de diseño del servicio**

```mermaid
---
config:
  theme: base
  htmlLabels: false
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  class:
    htmlLabels: false
    hideEmptyMembersBox: true
    padding: 20
    dividerMargin: 10
    nodeSpacing: 28
    rankSpacing: 44
    diagramPadding: 28
    useMaxWidth: true
---
classDiagram
    direction TB
    class ServicioMatriculas {
        +calificar(String id, int nota) void
    }
    class Matricula {
        +calificar(int nota) void
    }
    class MatriculaRepository {
        +buscar(String id) Matricula
        +guardar(Matricula matricula) void
    }
    <<interface>> MatriculaRepository
    class Notificador {
        +enviar(String mensaje) void
    }
    <<interface>> Notificador
    class RepositorioSql
    class NotificadorConsola
    ServicioMatriculas --> MatriculaRepository
    ServicioMatriculas --> Notificador
    ServicioMatriculas ..> Matricula
    MatriculaRepository <|.. RepositorioSql
    Notificador <|.. NotificadorConsola
```

El dominio mantiene sus invariantes. El repositorio abstrae persistencia y el notificador representa el contrato de salida. La inyección permite probar el servicio con implementaciones en memoria o dobles de prueba sin conectarse a un SGBD. Esta vista omite un componente de gestión transaccional; su implementación corresponde a la arquitectura utilizada.

### 10.2. Coherencia de las vistas UML

<mark>La clasificación de las vistas se recoge en 5.2. Su consistencia se comprueba relacionando las reglas de negocio con los modelos que las representan.</mark>

| Comprobación | Aplicación al ejemplo |
| --- | --- |
| Clases y objetos | Cada matrícula tiene un alumno y un curso; el diagrama de objetos respeta ambas multiplicidades. |
| Clases y secuencia | Las operaciones buscar, calificar y guardar aparecen en los contratos del servicio y sus colaboradores. |
| Casos de uso y actividad | Matricular exige comprobar plazas y solo registra la matrícula si hay disponibilidad. |
| Estados y reglas | Una solicitud rechazada no pasa directamente a admitida en la máquina de estados propuesta. |
| Componentes y despliegue | El servicio y el repositorio son componentes lógicos; el artefacto de aplicación se aloja en el servidor. |

Las vistas pueden omitir detalles diferentes, pero no contradecirse sobre una misma regla. El diagrama de secuencia de calificación y el de actividad de matriculación representan casos de uso distintos.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Object Management Group: Unified Modeling Language 2.5.1](https://www.omg.org/spec/UML/2.5.1).
- [Oracle: conceptos de programación orientada a objetos](https://docs.oracle.com/javase/tutorial/java/concepts/index.html).
- [Oracle: clases y objetos](https://docs.oracle.com/javase/tutorial/java/javaOO/index.html).
- [Oracle: interfaces y herencia](https://docs.oracle.com/javase/tutorial/java/IandI/index.html).
- [Oracle: Java Language Specification, Java SE 17](https://docs.oracle.com/javase/specs/jls/se17/html/index.html).
- [Microsoft Learn: programación orientada a objetos en C#](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/concepts/object-oriented-programming).
- [Microsoft Learn: polimorfismo en C#](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/polymorphism).
- [Gamma, Helm, Johnson y Vlissides: Design Patterns, catálogo original en la editorial Addison-Wesley](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462).
- [Mermaid: diagramas de clases](https://mermaid.js.org/syntax/classDiagram.html).
- [Mermaid: diagramas de secuencia](https://mermaid.js.org/syntax/sequenceDiagram.html).
- [Mermaid: diagramas de estados](https://mermaid.js.org/syntax/stateDiagram.html).
- [MÉTRICA Versión 3: Diseño del Sistema de Información](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3A7f366cd1-6759-42d9-9e0b-31edce0256d9/METRICA_V3_Diseno_del_Sistema_de_Informacion.pdf).
- [OMG: Meta Object Facility 2.5.1](https://www.omg.org/spec/MOF/2.5.1).
- [OMG: Object Constraint Language 2.4](https://www.omg.org/spec/OCL/2.4).
- [OMG: Model Driven Architecture](https://www.omg.org/mda/).
- [ISO/IEC 19505-1:2012, UML Infrastructure](https://www.iso.org/standard/32624.html).
- [ISO/IEC 19505-2:2012, UML Superstructure](https://www.iso.org/standard/52854.html).
- [Oracle: Core J2EE Patterns](https://www.oracle.com/java/technologies/design-patterns-catalog.html).
- [Microsoft Learn: arquitectura MVC en ASP.NET Core](https://learn.microsoft.com/es-es/aspnet/core/mvc/overview).
- [Martin Fowler: arquitecturas de interfaz gráfica (MVC y variantes de MVP)](https://martinfowler.com/eaaDev/uiArchs.html).
- [Microsoft Learn: patrón MVVM](https://learn.microsoft.com/es-es/dotnet/architecture/maui/mvvm).
- [Oracle: Java SE 17, Iterator](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Iterator.html).
- [Oracle: Java SE 17, Class](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Class.html).
- [ISO/IEC 19501:2005, UML 1.4.2](https://www.iso.org/standard/32620.html).
- [Microsoft Learn: Type.IsInstanceOfType](https://learn.microsoft.com/dotnet/api/system.type.isinstanceoftype).
- [Microsoft: destructores de C++](https://learn.microsoft.com/es-es/cpp/cpp/destructors-cpp).
- [Northeastern University: ley de Demeter](https://khoury.northeastern.edu/home/lieber/LoD.html).
