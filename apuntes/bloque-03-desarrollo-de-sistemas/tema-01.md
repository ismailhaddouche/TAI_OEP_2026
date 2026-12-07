# Tema 1. Modelado de datos, metodologías y reglas. Entidades, atributos y relaciones. Diseño de bases de datos. Diseño lógico y físico. El modelo lógico relacional. Normalización.

**Bloque III. Desarrollo de sistemas**

## 1. Fundamentos del modelado de datos

### 1.1. Del problema real a la base de datos

Un <u>dato</u> representa un hecho, propiedad o valor; interpretado en su contexto, proporciona información. Una base de datos reúne datos relacionados y organizados para su almacenamiento, consulta y modificación controlados.

El <u>modelado de datos</u> identifica la información necesaria, su organización, relaciones y restricciones. El modelo representa la parte de la realidad relevante para el sistema; en la gestión de expedientes, por ejemplo, expedientes, órganos responsables y personas interesadas.

| Concepto | Ejemplo |
| --- | --- |
| Dato | 2026-001. |
| Información | El expediente 2026-001 pertenece al órgano O1. |
| Modelo de datos | Estructura que permite representar expedientes y órganos y vincularlos. |
| Base de datos | Conjunto de datos almacenados conforme a una estructura. |
| Sistema de gestión de bases de datos (SGBD) | Software que administra los datos, sus restricciones y su acceso. |

### 1.2. Niveles de abstracción

El diseño distingue tres niveles de abstracción.

| Nivel | Pregunta | Resultado |
| --- | --- | --- |
| Conceptual | ¿Qué información existe y qué reglas la relacionan? | Entidades, atributos y relaciones del dominio. |
| Lógico | ¿Cómo se organiza conforme al modelo elegido? | Relaciones, claves, atributos y restricciones; por ejemplo, un esquema relacional. |
| Físico | ¿Cómo se implementa y almacena en el SGBD concreto? | Tipos concretos, índices, particiones y organización de almacenamiento. |

**Proceso de diseño de una base de datos**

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
    A["Requisitos y reglas de negocio"] --> B["Diseño conceptual"]
    B --> C["Diseño lógico"]
    C --> D["Normalización"]
    D --> E["Diseño físico"]
    E --> F["Implementación y validación"]
    F -.->|refinamiento| B
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El nivel conceptual es independiente del SGBD. El diseño lógico depende del modelo de datos seleccionado, pero puede mantenerse independiente de un producto concreto. El físico incorpora decisiones del producto y del entorno de explotación.

Esta división no es idéntica a la arquitectura de tres esquemas ANSI/SPARC (externo, conceptual e interno): esta última distingue las vistas de usuario, el esquema global y el almacenamiento. La independencia física permite modificar la organización interna sin cambiar el esquema lógico ni las aplicaciones que lo utilizan; la independencia lógica permite modificar el esquema global sin modificar las vistas externas cuando la transformación puede mantenerse.

La decisión sobre el modelo lógico puede dar lugar a estructuras diferentes: jerárquica (árbol de registros), de red (registros vinculados mediante múltiples asociaciones), relacional (relaciones y claves), orientada a objetos u otros modelos de datos. Un mismo modelo conceptual puede transformarse en diferentes modelos lógicos.

**Arquitectura de tres esquemas ANSI/SPARC**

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
    E1["Vista de registro"] --> C["Esquema conceptual global"]
    E2["Vista de consulta"] --> C
    C --> I["Esquema interno"]
    I --> A[("Datos almacenados")]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class C principal;
    class E1,E2,I categoria;
    class A detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Por ejemplo, un usuario de registro visualiza los datos necesarios para tramitar expedientes, mientras que otro usuario solo consulta el número y el estado. Las dos vistas externas pueden obtenerse del mismo esquema conceptual global. Cambiar la organización de los archivos o añadir un índice es un ejemplo de independencia física. Dividir una tabla lógica y mantener la vista anterior mediante una reunión ilustra la independencia lógica, si conserva sus resultados y operaciones admitidas.

### 1.3. Metodologías de diseño y reglas de negocio

Una metodología establece actividades, técnicas y productos del diseño. Entre los enfoques posibles se encuentran:

| Enfoque | Procedimiento |
| --- | --- |
| Descendente (top-down) | Parte de conceptos generales y los descompone en elementos más detallados. |
| Ascendente (bottom-up) | Parte de atributos, documentos o datos existentes y los agrupa conforme a sus dependencias. |
| Dentro hacia fuera (inside-out) | Comienza por un núcleo de entidades y amplía progresivamente el modelo. |
| Integración de vistas | Construye modelos de áreas de usuario y resuelve sus discrepancias en un esquema común. |
| Mixto | Combina estrategias y refina el diseño de manera iterativa. |

El modelo entidad-relación (ER), propuesto por Peter Chen en 1976, es una técnica de modelado conceptual. El modelo relacional, formulado por Edgar F. Codd en 1970, proporciona una base lógica para representar y operar sobre relaciones. Son conceptos complementarios, no metodologías incompatibles.

Una <u>regla de negocio</u> expresa una condición del dominio que debe respetarse. Por ejemplo: «Cada expediente tiene exactamente un órgano responsable; un órgano puede tramitar cero o muchos expedientes». La regla define tanto el máximo como el mínimo de participación.

El proceso de modelado comprende:

1. Delimitar el sistema y recoger requisitos mediante entrevistas, formularios, documentos y procesos.
2. Identificar los datos que deben persistir, su significado, su origen y su ciclo de vida.
3. Identificar entidades y atributos, establecer identificadores y detectar relaciones.
4. Determinar cardinalidades, obligatoriedad y restricciones adicionales.
5. Elaborar y validar el modelo conceptual con casos ordinarios y casos límite.
6. Transformar el modelo conceptual en un esquema lógico, analizar dependencias y normalizar.
7. Implementar el diseño físico y comprobar que las restricciones y operaciones satisfacen los requisitos.

Un diccionario de datos documenta el significado de cada elemento, su dominio, obligatoriedad, identificador, restricciones y procedencia. Evita, por ejemplo, que dos campos denominados «estado» se utilicen con significados incompatibles.

| Tipo de regla | Ejemplo |
| --- | --- |
| Dominio | La cantidad de unidades es un entero positivo. |
| Identificación | El código de órgano es único y obligatorio. |
| Cardinalidad | Cada expediente tiene un órgano responsable. |
| Temporal | La fecha de resolución no precede a la de solicitud. |
| Transversal | La suma de las cantidades asignadas no puede superar el presupuesto disponible. |

No todas las reglas pueden implementarse con una clave o una restricción sencilla de fila. Algunas requieren restricciones más complejas, transacciones o lógica de aplicación. La regla se documenta aunque el modelo gráfico no pueda representarla por sí solo.

### 1.4. MÉTRICA Versión 3 y técnicas de análisis

MÉTRICA Versión 3 es una metodología de planificación, desarrollo y mantenimiento de sistemas de información publicada por la Administración española. Admite tanto el enfoque estructurado como el orientado a objetos. Distingue los modelos de datos y los modelos de procesos: los primeros describen la estructura de la información; los segundos describen su transformación y circulación. Ambas vistas deben ser coherentes.

| Técnica | Objeto de análisis |
| --- | --- |
| Modelo entidad-relación (ER) | Estructura y restricciones de los datos. |
| Modelo entidad-relación extendido (EER) | Entidades, asociaciones, jerarquías y abstracciones semánticas. |
| Diagrama de flujo de datos (DFD) | Procesos, entradas, salidas y almacenes de información. |
| Diagrama de clases UML | Estructura estática de un sistema orientado a objetos. |
| Diagrama de actividades UML | Comportamiento, actividades y flujos de control u objetos. |

RM/T (modelo relacional extendido de Codd): modelo semántico, distinto de Chen. UML permite representar estructuras y comportamientos, pero sus diagramas de clases y actividades no equivalen exactamente a ER y DFD.

### 1.5. Diagramas de flujo de datos (DFD)

#### 1.5.1. Concepto y elementos

Un <u>diagrama de flujo de datos</u> representa qué información recibe un sistema, qué transformaciones aplica, dónde conserva los datos y qué información produce. No representa necesariamente el orden temporal de ejecución, las instrucciones de un programa ni la estructura de las tablas.

| Elemento | Representación habitual | Ejemplo |
| --- | --- | --- |
| Entidad externa | Rectángulo | Ciudadano que entrega una solicitud. |
| Proceso | Burbuja o rectángulo redondeado, según la notación | Registrar solicitud. |
| Almacén | Líneas paralelas o rectángulo abierto, según la notación | Expedientes almacenados. |
| Flujo de datos | Flecha rotulada con la información transportada | Número de expediente. |

Las notaciones de Yourdon/DeMarco y Gane-Sarson difieren en las formas de los procesos y almacenes. En Mermaid, los procesos pueden representarse mediante formas redondeadas, las entidades externas mediante rectángulos y los almacenes mediante cilindros identificados con códigos como D1. Las flechas representan flujos de datos.

Un almacén es un elemento pasivo: conserva datos, no realiza operaciones por sí mismo. Puede representar una o varias tablas, ficheros u otras estructuras. Una entidad externa en DFD se define por su posición respecto del sistema; no equivale necesariamente a una entidad del modelo ER.

#### 1.5.2. Descomposición y balanceo

El análisis funcional descendente descompone un proceso general en procesos más detallados. En la numeración de MÉTRICA v3, el nivel 0 es el diagrama de contexto y el nivel 1 recibe el nombre de diagrama 0. Otras convenciones denominan nivel 0 a la primera descomposición; debe identificarse la convención aplicada.

| Nivel según MÉTRICA v3 | Contenido |
| --- | --- |
| 0: contexto | Un proceso que representa el sistema completo, entidades externas y flujos de frontera. |
| 1: diagrama 0 | Procesos principales y almacenes necesarios. |
| 2 y sucesivos | Descomposición de procesos en funciones más concretas. |
| Último nivel | Procesos primitivos suficientemente detallados para especificar su comportamiento. |

Sistema de gestión de expedientes: el ciudadano entrega una solicitud y recibe un justificante; el gestor solicita información y recibe el estado del expediente.

**DFD de contexto: nivel 0**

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
flowchart LR
    C["Ciudadano"] -->|Solicitud| S("0. Gestión de expedientes")
    S -->|Justificante| C
    G["Gestor"] -->|Petición de consulta| S
    S -->|Estado del expediente| G
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class S principal;
    class C,G categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**Primera descomposición: nivel 1**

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
    C["Ciudadano"] -->|Solicitud| P1("1. Registrar solicitud")
    P1 -->|Justificante| C
    P1 -->|Expediente registrado| D1[("D1. Expedientes")]
    G["Gestor"] -->|Petición de consulta| P2("2. Consultar expediente")
    D1 -->|Datos del expediente| P2
    P2 -->|Estado del expediente| G
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class P1,P2 principal;
    class C,G categoria;
    class D1 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El nivel 1 conserva las cuatro comunicaciones externas del nivel 0. Aparecen internamente dos procesos y el almacén D1, que no eran visibles en el contexto. El <u>balanceo</u> consiste en mantener la correspondencia de entradas y salidas entre el proceso padre y su descomposición; pueden detallarse o agruparse flujos equivalentes, pero no perderse ni introducirse arbitrariamente información de frontera.

En una descomposición del proceso 1, podrían distinguirse la validación de la solicitud y su registro. La solicitud recibida, el justificante devuelto y la escritura de los datos en D1 seguirían siendo las comunicaciones de frontera de ese proceso.

#### 1.5.3. Reglas de construcción y tipos de flujo

| Conexión | Validez |
| --- | --- |
| Entidad externa y proceso | Sí. |
| Proceso y proceso | Sí. |
| Proceso y almacén | Sí. |
| Entidad externa y almacén | No; necesita un proceso intermediario. |
| Almacén y almacén | No; necesita un proceso intermediario. |
| Entidad externa y entidad externa | Fuera del modelo de procesos del sistema. |

Todo proceso debe recibir información suficiente para generar sus salidas. Errores habituales: proceso con entradas sin salidas, con salidas sin entradas o con salidas que no pueden justificarse a partir de sus entradas. Los flujos de control y las entradas de otros mecanismos deben documentarse cuando procedan.

| Flujo con un almacén | Significado |
| --- | --- |
| Consulta | Lectura de datos conservados; del almacén al proceso. |
| Actualización | Creación, modificación o borrado; del proceso al almacén. |
| Diálogo | Intercambio de lectura y actualización, mediante dos sentidos o su símbolo convencional. |

En la descripción estructurada de MÉTRICA v3, el intercambio directo entre procesos representa información síncrona, mientras que el almacenamiento permite desacoplar la producción y el consumo de datos. Un DFD lógico no establece por sí solo el protocolo, el tiempo de respuesta ni el mecanismo de concurrencia de una implementación.

En sistemas que requieren control se añaden procesos y flujos de control. El proceso de control coordina y sincroniza procesos; el flujo de control representa las señales o acontecimientos intercambiados entre ellos. Una señal de activación o de finalización coordina actividades, a diferencia de un flujo de datos que transporta información del dominio. El evento de control puede desencadenar una actividad sin constituir un dato almacenado.

### 1.6. Modelos de procesos y representación de algoritmos

Un flujograma representa la secuencia de acciones y decisiones de un algoritmo, por ejemplo el comportamiento de un proceso primitivo. Nassi-Shneiderman: secuencias, alternativas y bucles en bloques. Warnier-Orr y Jackson: diseño de programas a partir de la estructura de los datos. Bertini: técnica clásica de programación estructurada, especialmente asociada a COBOL. Tabourier: representación arborescente de algoritmos.

| Representación | Pregunta que responde |
| --- | --- |
| ER | ¿Qué datos existen y cómo se asocian? |
| DFD | ¿Qué datos circulan, se almacenan o se transforman? |
| Flujograma | ¿En qué orden se ejecutan las instrucciones y decisiones? |

## 2. Modelo entidad-relación

### 2.1. Entidades e instancias

Una <u>entidad</u> representa un objeto, persona, concepto o acontecimiento distinguible sobre el que se necesita almacenar información. El tipo de entidad define sus propiedades comunes; una instancia u ocurrencia es un ejemplar concreto.

| Tipo de entidad | Instancia |
| --- | --- |
| ÓRGANO | Órgano O1. |
| EXPEDIENTE | Expediente E101. |
| PERSONA | Persona P15. |
| DOCUMENTO | Documento D90. |

En el modelo relacional, una fila puede representar una ocurrencia de la entidad.

Una entidad fuerte posee un identificador propio. Una <u>entidad débil</u> se identifica mediante la clave de su propietaria y, cuando existe, una clave parcial. Ejemplo: una línea de expediente se identifica por el número de expediente y su número local de línea. Participa obligatoriamente en la relación identificadora. La dependencia en existencia no implica necesariamente debilidad.

Se distinguen dos clases de dependencia entre entidades:

| Dependencia | Condición | Ejemplo |
| --- | --- | --- |
| En existencia | La entidad dependiente no puede existir sin la propietaria, aunque tenga identificador propio. | Factura con número único que, según la regla del sistema, exige un pedido. |
| En identificación | La entidad dependiente necesita la clave de la propietaria para completar su identificación. | Ejemplar identificado por código de libro y número de ejemplar dentro del libro. |

La segunda presupone la primera en el modelo ER clásico, pero la primera no presupone la segunda. La relación identificadora transmite la clave de la propietaria al identificador de la entidad débil.

### 2.2. Atributos y dominios

Un <u>atributo</u> describe una propiedad de una entidad o relación. El dominio es el conjunto de valores admisibles para el atributo, incluyendo su tipo y restricciones. Por ejemplo, el dominio de la prioridad podría limitarse a baja, media o alta.

| Tipo de atributo | Significado y ejemplo |
| --- | --- |
| Simple | Se trata como una unidad: código de expediente. |
| Compuesto | Puede descomponerse: dirección en calle y localidad. |
| Monovalorado | Admite como máximo un valor por ocurrencia: fecha de nacimiento. |
| Multivalorado | Puede tener varios valores: teléfonos de un órgano. |
| Almacenado | Se conserva directamente: fecha de nacimiento. |
| Derivado | Puede calcularse: edad a partir de la fecha de nacimiento y la fecha de referencia. |
| Identificador | Permite distinguir ocurrencias: código de expediente. |
| Obligatorio | Debe tener al menos un valor: código de expediente. |
| Opcional | Puede carecer de valor: fecha de resolución de un expediente abierto. |

Las clasificaciones son independientes. Un atributo puede ser simple, monovalorado y obligatorio al mismo tiempo. La atomicidad depende del uso previsto: una dirección puede ser un único texto si nunca se necesita acceder a sus partes, pero puede descomponerse si se buscan expedientes por municipio.

No debe utilizarse el valor cero, una cadena vacía o una fecha ficticia como sustituto indiscriminado de la ausencia de información.

### 2.3. Relaciones, grado y roles

Una <u>relación</u> es una asociación significativa entre ocurrencias de entidades. Por ejemplo, un órgano tramita un expediente. El tipo de relación expresa la asociación general y cada ocurrencia de la relación vincula instancias concretas. El grado de una relación ER es el número de tipos de entidad participantes; en una relación recursiva un mismo tipo desempeña varios roles.

Una relación puede tener atributos propios. Si una persona participa en un expediente con una función y una fecha de incorporación, estos datos pertenecen a la participación, no necesariamente a la persona ni al expediente por separado.

| Grado | Ejemplo |
| --- | --- |
| Unario o recursivo | Un empleado supervisa a otros empleados. |
| Binario | Un órgano tramita expedientes. |
| Ternario | Un proveedor suministra un producto a un almacén. |
| Cuaternario | Asociación entre cuatro tipos de entidad. |
| N-ario | Asociación de grado N; se emplea también para generalizar asociaciones de grado superior a dos. |

En una relación recursiva se indican los roles de cada participante: supervisor y subordinado, por ejemplo. En una relación ternaria, tres relaciones binarias independientes no siempre conservan el significado de la asociación original. Saber que un proveedor suministra un producto y trabaja con un almacén no demuestra que suministre ese producto a dicho almacén.

### 2.4. Cardinalidad y participación

Las restricciones de cardinalidad y participación describen cuántas ocurrencias de una entidad pueden o deben intervenir en una relación. Se establecen mediante las reglas de negocio, no a partir del nombre de las entidades ni de la cantidad de datos almacenados en un momento determinado.

En una relación binaria entre A y B se formulan dos preguntas independientes: dado un ejemplar de A, ¿con cuántos ejemplares de B puede o debe relacionarse? Y, a la inversa, dado un ejemplar de B, ¿con cuántos ejemplares de A puede o debe relacionarse? Cada pregunta requiere determinar un mínimo y un máximo.

#### 2.4.1. Cardinalidad máxima o tipo de correspondencia

La <u>cardinalidad máxima</u> expresa el número máximo de ocurrencias de una entidad que pueden relacionarse con una ocurrencia de la otra. La combinación de ambos máximos determina el tipo de correspondencia de una relación binaria.

| Correspondencia | Significado | Ejemplo |
| --- | --- | --- |
| 1∶1 (uno a uno) | Cada A se relaciona como máximo con un B y cada B como máximo con un A. | Persona y tarjeta de acceso, si no se admite más de una tarjeta por persona. |
| 1∶N (uno a muchos) | Un A puede relacionarse con varios B, pero cada B con un solo A como máximo. | Departamento y empleado, si un empleado pertenece a un solo departamento. |
| N∶1 (muchos a uno) | Un A se relaciona como máximo con un B, pero un B puede relacionarse con varios A. | Empleado y departamento, observados en el orden inverso. |
| N∶M (muchos a muchos) | Cada A puede relacionarse con varios B y cada B con varios A. | Alumno y curso, si ambos admiten varias asociaciones. |

N y M representan máximos múltiples, no necesariamente iguales. N∶1 y 1∶N describen la misma asociación en sentidos opuestos. Un máximo de uno no implica obligatoriedad: el mínimo puede ser cero. Los pares de participación de Chen se leen junto a la propia entidad; en pata de gallo se lee el extremo opuesto. La transformación se basa en las dos reglas expresadas verbalmente.

#### 2.4.2. Participación mínima: total y parcial

La <u>participación</u> establece si una ocurrencia de una entidad está obligada a intervenir en una relación. Se analiza por separado para cada entidad participante.

| Participación | Mínimo | Significado |
| --- | --- | --- |
| Parcial, opcional o facultativa | 0 | Puede existir una ocurrencia sin participar en la relación. |
| Total u obligatoria | 1 o superior | Toda ocurrencia debe participar al menos una vez; si se exige un mínimo mayor, debe indicarse. |

Por ejemplo, un departamento puede existir antes de contratar a ningún empleado: su participación en agrupa es parcial. En cambio, si cada empleado tiene que pertenecer a un departamento, la participación de EMPLEADO es total. La misma relación puede tener participación parcial en un extremo y total en el otro.

| Participación de A | Participación de B | Significado |
| --- | --- | --- |
| Parcial | Parcial | Ambos tipos de entidad pueden tener ocurrencias sin asociación. |
| Parcial | Total | A puede existir sin asociación; toda B debe participar. |
| Total | Parcial | Toda A debe participar; B puede existir sin asociación. |
| Total | Total | Toda ocurrencia de ambos tipos debe participar. |

Estos cuatro casos son independientes del tipo de correspondencia. Por ejemplo, una relación 1∶1 puede ser opcional por ambos lados u obligatoria por ambos lados, sin dejar de ser 1∶1.

#### 2.4.3. Pares de participación mínimo-máximo

En la variante de Chen con pares mínimo-máximo, el par situado junto a una entidad indica cuántas veces participa cada ocurrencia de esa entidad. El primer valor es el mínimo exigido y el segundo, el máximo permitido. Para leer un extremo, se fija una sola ocurrencia de esa entidad: si junto a Pedido figura (1,N), se pregunta «¿en cuántas asociaciones con Línea participa un pedido concreto?». No se está contando cuántos pedidos puede tener una línea.

| Par | Significado | Ejemplo de regla |
| --- | --- | --- |
| (0,1) | Cero o uno: opcional y única. | Una persona puede carecer de tarjeta o tener una. |
| (1,1) | Exactamente uno: obligatoria y única. | Una tarjeta debe pertenecer a una única persona. |
| (0,N) | Cero, uno o muchos: opcional y múltiple. | Un departamento puede no tener empleados o tener varios. |
| (1,N) | Uno o muchos: obligatoria y múltiple. | Un pedido debe contener al menos una línea y puede contener varias. |

La notación mínimo-máximo permite también límites concretos. Por ejemplo, (2,5) exige entre dos y cinco participaciones; (3,3) exige exactamente tres; (0,3) admite hasta tres, incluida ninguna. N representa un máximo múltiple sin límite concreto especificado por el modelo, no una cantidad necesariamente infinita.

El mínimo nunca puede superar al máximo. La ausencia de una ocurrencia relacionada no significa que la entidad deje de existir si su participación es opcional.

#### 2.4.4. Representación gráfica de los tipos de correspondencia

La notación Chen con pares mínimo-máximo utiliza una sola línea entre cada entidad y el rombo. La correspondencia máxima 1∶1, 1∶N o N∶M se coloca encima del rombo y los pares de participación encima de las líneas junto a sus entidades.

**Cardinalidades y participación en tres relaciones binarias**

![Tres diagramas Chen: persona y tarjeta 1∶1 con (0,1) y (1,1); departamento y empleado 1∶N con (0,N) y (1,1); alumno y curso N∶M con (0,N) y (0,M).](../../recursos/ejemplos/cardinalidades-chen.svg)

En el primer caso, una persona sin tarjeta es válida, pero una tarjeta sin persona no lo es. En el segundo, un departamento puede estar vacío, pero un empleado sin departamento incumple la regla. En el tercero, ambos tipos admiten ocurrencias sin asociación y permiten asociaciones múltiples.

El mínimo de cada extremo puede cambiar sin modificar la correspondencia máxima. Si se exige que cada curso tenga al menos un alumno, su participación cambia de (0,M) a (1,M), pero la relación sigue siendo N∶M.

#### 2.4.5. Obtención de las cardinalidades a partir de los requisitos

Supóngase que cada vehículo pertenece a un único titular y que un titular puede poseer cero o varios vehículos.

1. Se fija una ocurrencia de TITULAR. El mínimo de vehículos es cero y el máximo es N. Su participación en Chen es (0,N).
2. Se fija una ocurrencia de VEHICULO. El mínimo y el máximo de titulares son uno. Su participación en Chen es (1,1).
3. Los máximos determinan una correspondencia 1∶N desde TITULAR hacia VEHICULO.
4. Se comprueba que el modelo admite un titular sin vehículos y rechaza un vehículo sin titular o con dos titulares.

En pata de gallo, el extremo de VEHICULO expresa la cantidad de vehículos por titular y el extremo de TITULAR expresa la cantidad de titulares por vehículo. Por ello, no se trasladan mecánicamente las etiquetas de una notación a la otra.

| Notación | Junto a TITULAR | Junto a VEHICULO |
| --- | --- | --- |
| Chen, mínimo-máximo de participación | (0,N) | (1,1) |
| Pata de gallo | Exactamente uno (1..1). | Cero o muchos (0..N). |

Ambas notaciones representan la misma regla con convenciones de lectura distintas (apartado 2.7).

### 2.5. Notación de Chen

Chen representa entidades mediante rectángulos, relaciones mediante rombos y atributos mediante óvalos. La variante mínimo-máximo utiliza líneas simples, pares de participación junto a las entidades y la correspondencia máxima encima del rombo. Otra convención representa la participación total mediante línea doble y la parcial mediante línea simple.

| Símbolo | Significado | Ejemplo |
| --- | --- | --- |
| Rectángulo simple | Entidad fuerte, con identificador propio. | DEPARTAMENTO. |
| Rectángulo doble | Entidad débil, cuya identificación necesita la entidad propietaria. | EJEMPLAR de un LIBRO. |
| Rombo simple | Relación entre entidades. | Agrupa. |
| Rombo doble | Relación identificadora de una entidad débil. | LIBRO identifica a EJEMPLAR. |
| Óvalo simple | Atributo sin marcas especiales; puede representar un atributo simple. | Nombre. |
| Óvalo doble | Atributo multivalorado: admite varios valores por ocurrencia. | Teléfonos del departamento. |
| Óvalo de contorno discontinuo | Atributo derivado: se obtiene a partir de otros datos. | Edad a partir de la fecha de nacimiento. |
| Óvalo unido a otros óvalos | Atributo compuesto, formado por componentes. | Dirección: calle y ciudad. |
| Nombre subrayado dentro del óvalo | Atributo identificador o componente de la clave. | id_depto. |
| Nombre con subrayado discontinuo | Clave parcial de una entidad débil. | Número de ejemplar dentro de un libro. |
| Línea simple | Conexión entre entidad y relación, o entre atributo y elemento al que pertenece. | DEPARTAMENTO — agrupa. |
| Par (mínimo, máximo) junto a la entidad | Participación de cada ocurrencia de esa entidad. | (0,N): cero o muchas; (1,1): exactamente una. |
| 1∶1, 1∶N o N∶M encima del rombo | Cardinalidad máxima o tipo de correspondencia. | 1∶N entre DEPARTAMENTO y EMPLEADO. |

**Entidades, atributos y relación binaria en notación Chen**

![Notación Chen: departamento y empleado unidos por agrupa mediante líneas simples, cardinalidad 1∶N sobre el rombo y participaciones (0,N) junto a departamento y (1,1) junto a empleado; claves subrayadas, teléfono multivalorado, dirección compuesta y edad derivada. Incluye una leyenda gráfica de todos los símbolos de la notación.](../../recursos/ejemplos/modelo-chen.svg)

Lectura del ejemplo: cada departamento agrupa cero o muchos empleados (0,N); cada empleado pertenece a un único departamento (1,1). Los identificadores id_depto e id_emp se subrayan. Teléfono es multivalorado; dirección se compone de calle y ciudad; edad se deriva de la fecha de nacimiento y la fecha de referencia. Para representar un ejemplar identificado por libro y número local se combinan rectángulo doble, rombo doble y subrayado discontinuo de la clave parcial.

### 2.6. Modelo entidad-relación extendido (EER)

El modelo entidad-relación extendido añade mecanismos de generalización, especialización y abstracción. Una superclase contiene atributos y relaciones comunes; una subclase representa un subconjunto con propiedades específicas y hereda las aplicables de la superclase.

La generalización agrupa tipos concretos en uno común. La especialización parte de un tipo general para obtener subtipos. La restricción de disyunción y la de completitud son independientes.

La jerarquía se representa mediante un triángulo invertido (ES-UN), con el supertipo arriba y los subtipos debajo. En la notación de círculo y arco, las conexiones son líneas simples. Los dos símbolos expresan restricciones independientes de especialización.

| Símbolo | Significado |
| --- | --- |
| Triángulo invertido | Generalización o especialización (ES-UN). |
| Círculo en la línea superior | Total: toda ocurrencia del supertipo pertenece al menos a un subtipo. |
| Línea superior sin círculo | Parcial: una ocurrencia puede no pertenecer a ningún subtipo. |
| Arco que une las ramas inferiores | Exclusiva o disjunta: cada ocurrencia pertenece como máximo a un subtipo. |
| Ramas inferiores sin arco | Solapada o inclusiva: una ocurrencia puede pertenecer a varios subtipos simultáneamente. |

**Representación de las cuatro especializaciones**

![Cuatro diagramas EER: total exclusiva con círculo y arco; parcial exclusiva con arco; total solapada con círculo; parcial solapada sin círculo ni arco. Todos emplean triángulo invertido y líneas simples.](../../recursos/ejemplos/modelo-eer.svg)

| Especialización | Participación en subtipos | Símbolos |
| --- | --- | --- |
| Total y exclusiva | (1,1): exactamente uno. | Círculo y arco. |
| Parcial y exclusiva | (0,1): cero o uno. | Solo arco. |
| Total y solapada | (1,N): uno o varios. | Solo círculo. |
| Parcial y solapada | (0,N): cero, uno o varios. | Ni círculo ni arco. |

El círculo determina la pertenencia mínima y el arco limita la máxima. N representa el número máximo de subtipos permitidos; en una jerarquía con dos subtipos, la máxima efectiva es dos si pueden coexistir.

Los cuatro casos del diagrama se basan en reglas de negocio diferentes:

- Total y exclusiva: en el supuesto, toda PERSONA es FÍSICA o JURÍDICA y nunca ambas.
- Parcial y exclusiva: un VEHÍCULO puede ser TURISMO, CAMIÓN u otro tipo no representado, pero no ambos subtipos a la vez.
- Total y solapada: todo CONTACTO es CLIENTE, PROVEEDOR o ambos; no existen contactos ajenos a las dos categorías en este supuesto.
- Parcial y solapada: un EMPLEADO puede ser DOCENTE, INVESTIGADOR, ambas cosas o ninguna.

Otras notaciones EER utilizan d (disjoint) para exclusividad, o (overlapping) para solapamiento, línea doble para totalidad y simple para parcialidad. La interpretación depende de la convención del diagrama.

Un <u>atributo discriminador</u> indica la pertenencia a un subtipo. Por ejemplo, un atributo tipo_persona con valores F o J identifica a la persona física o jurídica de una especialización total y exclusiva. En una especialización solapada, un único valor exclusivo no basta: pueden necesitarse varios indicadores o relaciones de pertenencia.

La agregación EER permite tratar una asociación como un objeto de nivel superior para relacionarla con otro elemento. Ejemplo: la asociación EMPLEADO–trabaja en–PROYECTO puede vincularse con un SUPERVISOR que controla una asignación concreta, no únicamente al empleado o al proyecto por separado.

### 2.7. Notación de pata de gallo

La notación Crow's Foot (pata de gallo) representa las multiplicidades de las asociaciones mediante símbolos en los extremos de las líneas. A diferencia de Chen, no utiliza rombos intermedios para las relaciones. Sus rectángulos pueden representar entidades conceptuales o tablas del esquema lógico; la inclusión de claves foráneas corresponde al nivel lógico o físico. Los símbolos de los extremos no son atributos: indican cantidades de ocurrencias relacionadas.

#### 2.7.1. Significado de los símbolos

Cada extremo combina dos marcas: la que está más alejada de la entidad expresa el mínimo, y la que está junto a la entidad expresa el máximo.

| Marca | Significado |
| --- | --- |
| Círculo | Mínimo cero: la asociación es opcional. |
| Barra perpendicular interior | Mínimo uno: la asociación es obligatoria. |
| Barra perpendicular junto a la entidad | Máximo uno. |
| Pata de gallo (tres ramas) | Máximo muchos (N). |

| Multiplicidad | Símbolos | Interpretación |
| --- | --- | --- |
| 0..1 | Círculo y barra | Cero o uno. |
| 1..1 | Dos barras perpendiculares | Exactamente uno. |
| 0..N | Círculo y pata de gallo | Cero o muchos. |
| 1..N | Barra y pata de gallo | Uno o muchos. |

Un círculo aislado solo indica opcionalidad; sin la marca de máximo no permite distinguir entre 0..1 y 0..N. Los dos extremos de una asociación deben expresar sus mínimos y máximos para que el modelo sea inequívoco.

**Terminadores y combinaciones de la notación de pata de gallo**

![Leyenda gráfica de cuatro terminadores y diez combinaciones entre A y B. Cada extremo indica la cantidad de ocurrencias de su entidad por una ocurrencia de la entidad opuesta.](../../recursos/ejemplos/modelo-pata-de-gallo.svg)

#### 2.7.2. Combinaciones de multiplicidades

En una relación binaria hay cuatro terminadores posibles en cada extremo. Hay dieciséis combinaciones ordenadas, o diez si no se cuentan dos veces las que solo intercambian las entidades A y B. El tipo 1∶1, 1∶N o N∶M se deduce de los máximos; los mínimos indican si la relación es obligatoria u opcional.

| Extremo A | Extremo B | Correspondencia |
| --- | --- | --- |
| 0..1 | 0..1 | 1∶1 |
| 0..1 | 1..1 | 1∶1 |
| 0..1 | 0..N | 1∶N |
| 0..1 | 1..N | 1∶N |
| 1..1 | 1..1 | 1∶1 |
| 1..1 | 0..N | 1∶N |
| 1..1 | 1..N | 1∶N |
| 0..N | 0..N | N∶M |
| 0..N | 1..N | N∶M |
| 1..N | 1..N | N∶M |

Ejemplos de interpretación: si A es PERSONA y B es TARJETA, A = 1..1 y B = 0..1 significa que cada tarjeta pertenece a una persona y que cada persona tiene cero o una tarjeta. Si A es ÓRGANO y B es EXPEDIENTE, A = 1..1 y B = 0..N significa que cada expediente tiene un órgano y cada órgano puede tramitar cero o muchos expedientes. Si A es ALUMNO y B es CURSO, A = 0..N y B = 0..N permite alumnos sin cursos y cursos sin alumnos, además de asociaciones múltiples en ambas direcciones.

En una relación N∶M con ambos mínimos iguales a uno, cada instancia de ambas entidades debe participar al menos una vez. Una tabla de asociación con dos claves foráneas no garantiza por sí sola esos mínimos inversos.

#### 2.7.3. Lectura de un diagrama y equivalencia con Chen

Para leer la multiplicidad se parte de una ocurrencia de una entidad y se observa el terminador de la entidad opuesta. Por ejemplo, si cada departamento puede agrupar cero o muchos empleados y cada empleado pertenece a un departamento, el extremo EMPLEADO tiene círculo y pata de gallo, y el extremo DEPARTAMENTO tiene dos barras.

| Notación | Junto a DEPARTAMENTO | Junto a EMPLEADO |
| --- | --- | --- |
| Chen, participación de la propia entidad | (0,N) | (1,1) |
| Pata de gallo, cantidad de la entidad del extremo | 1..1 (dos barras) | 0..N (círculo y pata de gallo) |

Las etiquetas se sitúan en extremos distintos porque expresan convenciones de lectura diferentes. No se mezclan los rombos y pares de Chen con los terminadores de pata de gallo en una misma representación.

**Relación conceptual entre órgano y expediente**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    ORGANO ||..o{ EXPEDIENTE : tramita
```

Los símbolos junto a ORGANO indican cuántos órganos corresponden a cada expediente. Los símbolos junto a EXPEDIENTE indican cuántos expedientes corresponden a cada órgano. Una línea discontinua en Mermaid ER indica una relación no identificadora; una continua, una identificadora. No equivale a la participación parcial o total de Chen.

## 3. Fundamentos del modelo lógico relacional

### 3.1. Relación, tupla, atributo, esquema e instancia

El <u>modelo relacional</u> representa la información mediante relaciones matemáticas. Una relación es un conjunto de tuplas definidas sobre dominios. Una tabla SQL es su representación habitual, aunque SQL incorpora elementos que no coinciden exactamente con el modelo matemático, como duplicados en determinadas consultas y valores `NULL`.

| Término formal | Representación habitual |
| --- | --- |
| Relación | Tabla. |
| Tupla | Fila o registro. |
| Atributo | Columna o campo. |
| Dominio | Conjunto de valores admitidos. |
| Grado o aridad | Número de atributos. |
| Cardinalidad | Número de tuplas. |
| Esquema de relación (intensión) | Nombre, atributos, dominios y restricciones. |
| Instancia de relación (extensión) | Conjunto de tuplas en un momento determinado. |

**Instancia de la relación organo**

| id_organo | nombre | localidad |
| --- | --- | --- |
| O1 | Registro | Madrid |
| O2 | Personal | Toledo |
| O3 | Archivo | Madrid |

La relación tiene grado 3 y cardinalidad 3. Si se añade una nueva tupla distinta, su cardinalidad aumenta a 4, pero su grado permanece en 3. En el modelo ER, la cardinalidad describe las asociaciones entre ocurrencias (apartado 2.4).

En el modelo relacional clásico no hay tuplas duplicadas, el orden de las filas no tiene significado y los valores de cada atributo pertenecen a su dominio. El orden de presentación de las columnas tampoco define el significado del dato si los atributos están identificados por nombre.

En la terminología clásica de ficheros, una tabla se asemeja a un fichero de registros y cada atributo a un campo. El paralelismo es descriptivo: una relación formal no depende de un fichero físico concreto. La extensión es el conjunto de tuplas, mientras que la cardinalidad es el tamaño de ese conjunto.

### 3.2. Claves

#### 3.2.1. Finalidad de las claves: identificar y relacionar

Una clave es un atributo o conjunto de atributos con función de identificación o referencia. Dos empleados pueden compartir nombre, pero necesitan identificadores inequívocos.

Supuesto: cada empleado tiene un identificador interno y un código de funcionario, ambos únicos, obligatorios y permanentes. Nombre y departamento no son únicos.

| id_empleado | codigo_funcionario | nombre | id_depto |
| --- | --- | --- | --- |
| 101 | F001 | Ana | D1 |
| 102 | F002 | Luis | D1 |
| 103 | F003 | Ana | D2 |

El nombre Ana aparece en dos filas; 101 y F001 identifican cada uno una sola fila.

La identificación debe estar garantizada por las reglas del dominio para todos los estados válidos de la base de datos, no solo por los datos que aparecen en un ejemplo. Una columna no constituye una clave por el simple hecho de que sus valores actuales sean distintos.

#### 3.2.2. Superclave y clave candidata

Una <u>superclave</u> es cualquier conjunto de atributos capaz de identificar inequívocamente una tupla. Puede contener atributos que no sean necesarios para identificarla.

Una <u>clave candidata</u> (candidate key) es una superclave mínima por inclusión. Cumple dos condiciones simultáneas:

- Unicidad: dos tuplas distintas nunca pueden tener los mismos valores para todos los atributos de la clave.
- Minimalidad: no puede eliminarse ninguno de sus atributos sin perder la unicidad.

En SQL, para representar una clave candidata, sus atributos deben ser obligatorios y su combinación debe ser única. Una clave candidata puede tener uno o varios atributos.

| Conjunto de atributos de empleado | ¿Es único? | ¿Es mínimo? |
| --- | --- | --- |
| id_empleado | Sí | Sí |
| codigo_funcionario | Sí | Sí |
| id_empleado, nombre | Sí | No |
| id_empleado, codigo_funcionario | Sí | No |
| nombre | No | No procede |
| id_depto | No | No procede |

Los dos primeros conjuntos son claves candidatas. Los dos siguientes son superclaves que no son candidatas: se puede eliminar un atributo y mantener la identificación. Nombre e id_depto no son superclaves.

Mínima por inclusión no significa que tenga el menor número de atributos entre todas las claves candidatas. Pueden coexistir una candidata simple y otra compuesta, siempre que ninguna de ellas contenga atributos innecesarios.

#### 3.2.3. Clave primaria y claves alternativas

La <u>clave primaria</u> (Primary Key, PK) es una de las claves candidatas elegida por el diseñador como identificador principal de la relación. Solo puede declararse una clave primaria por tabla, aunque dicha clave esté compuesta por varias columnas.

Las <u>claves alternativas</u> (Alternate Key, AK) son las candidatas no elegidas como primaria. Si id_empleado es la PK, codigo_funcionario es una alternativa; ambos identifican inequívocamente una tupla.

**Jerarquía de claves de identificación**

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
    A["Superclaves"] --> B["Mínimas: claves candidatas"]
    A --> C["No mínimas: atributos sobrantes"]
    B --> D["Una elegida: clave primaria"]
    B --> E["Restantes: claves alternativas"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

En un diseño lógico, todas las claves candidatas son válidas para identificar una tupla. La selección de la clave primaria no modifica las dependencias funcionales de la relación.

#### 3.2.4. Criterios para seleccionar la clave primaria

Entre las claves candidatas se aplican los siguientes criterios para elegir la primaria.

| Criterio | Motivo |
| --- | --- |
| Unicidad garantizada | Evita que dos filas compartan identificador. |
| Obligatoriedad | Toda fila debe tener identificador. |
| Estabilidad | Es preferible que su valor no cambie durante la vida de la entidad. |
| Simplicidad | Un identificador breve y con pocos atributos facilita referencias y operaciones. |
| Independencia semántica | Evita depender de datos que pueden cambiar por motivos administrativos o personales. |
| Privacidad | Evita propagar identificadores personales innecesarios a otras tablas. |
| Disponibilidad | Debe poder asignarse al crear la entidad. |

Las dos primeras condiciones son necesarias para una clave primaria SQL. Los demás criterios orientan la elección, pero no son requisitos matemáticos del modelo relacional. Una clave compuesta puede ser perfectamente adecuada.

id_empleado es breve, estable e interno. codigo_funcionario conserva unicidad y obligatoriedad. Un correo electrónico podría ser candidato si es único y obligatorio, pero sus cambios pueden desaconsejarlo como PK.

#### 3.2.5. Claves simples y compuestas

Una clave simple contiene un único atributo. Una <u>clave compuesta</u> contiene dos o más atributos que, conjuntamente, permiten identificar una tupla. Una clave compuesta no es una colección de varias claves primarias.

Supóngase que cada alumno puede matricularse en varios cursos, que cada curso admite varios alumnos y que solo se permite una matrícula por pareja alumno-curso.

| id_alumno | id_curso | nota |
| --- | --- | --- |
| A1 | C1 | 8 |
| A1 | C2 | 7 |
| A2 | C1 | 9 |

id_alumno no identifica una matrícula porque A1 aparece dos veces. id_curso tampoco porque C1 aparece dos veces. La pareja (id_alumno, id_curso) sí identifica una única matrícula y ninguno de los dos atributos sobra: es una clave candidata compuesta, que se elige como primaria si no hay otro identificador.

| Nueva pareja | Resultado según la clave |
| --- | --- |
| (A2, C2) | Válida: no existe esa combinación. |
| (A1, C1) | Inválida: la pareja ya existe. |
| (A1, NULL) | Inválida: un componente de la primaria no puede ser nulo. |

No se deduce que una combinación sea clave porque esté formada por identificadores de otras tablas: deben analizarse las reglas. Si se permiten varias matrículas de un alumno en el mismo curso en distintos años, puede ser necesario incorporar el año o un identificador de edición del curso.

#### 3.2.6. Claves naturales y artificiales

Una <u>clave natural</u> es un identificador que ya tiene significado en el dominio. Una <u>clave artificial</u>, sustituta o subrogada (surrogate key) es un identificador creado para el sistema, sin significado de negocio necesario.

| Tipo | Ejemplo | Característica |
| --- | --- | --- |
| Natural | Código de funcionario. | Identificador existente en el dominio. |
| Artificial | id_empleado asignado por el sistema. | Identificador interno independiente del código. |
| Natural compuesta | Código de centro y número local de expediente. | La combinación identifica en el contexto definido. |
| Artificial generada | Entero generado o UUID. | Se obtiene mediante un mecanismo técnico de asignación. |

UUID significa identificador universalmente único (Universally Unique Identifier). Utilizar un mecanismo generador no sustituye la restricción de unicidad de la base de datos. Una clave artificial no elimina las restricciones naturales del dominio: si codigo_funcionario debe ser único, se mantiene esa condición aunque la PK sea id_empleado.

La normalización se aplica igualmente si se utiliza una clave artificial (apartado 7).

#### 3.2.7. Clave foránea, ajena o externa

La <u>clave foránea</u> (Foreign Key, FK), también denominada clave ajena o externa, es un atributo o conjunto de atributos de una relación cuyos valores hacen referencia a una clave de otra relación o de la misma relación. Su finalidad es vincular las filas y preservar la integridad referencial, no necesariamente identificar la fila que contiene la referencia.

**Tabla departamento**

| id_depto (PK) | nombre |
| --- | --- |
| D1 | Registro |
| D2 | Personal |

**Tabla empleado**

| id_empleado (PK) | nombre | id_depto (FK) |
| --- | --- | --- |
| 101 | Ana | D1 |
| 102 | Luis | D1 |
| 103 | Ana | D2 |

La columna id_depto es primaria en departamento y foránea en empleado. El código D1 se puede repetir en empleado porque dos empleados pueden pertenecer al mismo departamento. La referencia D3 no sería válida si no existe un departamento con ese código. Si la participación de empleado es obligatoria, id_depto tampoco puede admitir valores nulos.

**Relación entre clave primaria y clave foránea**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    DEPARTAMENTO ||..o{ EMPLEADO : agrupa
    DEPARTAMENTO {
        string id_depto PK
        string nombre
    }
    EMPLEADO {
        int id_empleado PK
        string nombre
        string id_depto FK
    }
```

Una FK puede referenciar una PK u otra clave con unicidad apta para la referencia. Puede ser simple o compuesta, obligatoria u opcional, y formar parte de la PK de la tabla dependiente. Para FK de una sola columna: sin `UNIQUE` admite varias filas dependientes; con `UNIQUE` admite como máximo una por valor no nulo; `NOT NULL` exige referencia para cada fila dependiente. Ninguna de estas restricciones exige por sí sola una fila dependiente por cada fila referenciada.

#### 3.2.8. Clave propagada, identificación derivada y clave parcial

Clave derivada no tiene un significado relacional único; se distingue entre propagación, identificación dependiente e identificadores calculados.

| Concepto | Significado |
| --- | --- |
| Clave propagada o migrada | Identificador de otra entidad incorporado al esquema lógico como clave foránea. |
| Identificación derivada de una entidad propietaria | La clave del elemento dependiente incluye o utiliza la de su propietario. |
| Clave parcial o discriminante | Atributo que distingue ocurrencias de una entidad débil dentro de su propietario. |
| Identificador calculado | Valor obtenido a partir de otros datos mediante una expresión o algoritmo. |

En la transformación de una relación uno a muchos (apartado 4.2), el identificador de órgano se incorpora a expediente como FK, sin convertirse necesariamente en PK.

En una entidad débil EJEMPLAR, el número de ejemplar solo es único dentro del mismo libro. La identidad completa se obtiene a partir del identificador del libro y el número local del ejemplar.

| id_libro (PK, FK) | num_ejemplar (PK) | estado |
| --- | --- | --- |
| L1 | 1 | Disponible |
| L1 | 2 | Prestado |
| L2 | 1 | Disponible |

La clave parcial num_ejemplar se repite en libros distintos. La PK de ejemplar es la pareja (id_libro, num_ejemplar); id_libro es simultáneamente FK y componente de la PK. En Chen, la entidad débil se dibuja con rectángulo doble, la relación identificadora con rombo doble y la clave parcial con subrayado discontinuo.

Un identificador calculado debe garantizar unicidad y obligatoriedad para identificar una fila; una clave candidata, además, es mínima. La concatenación de códigos debe ser inequívoca: 1 + 23 y 12 + 3 pueden producir el mismo texto «123». Un atributo derivado, como edad, no es necesariamente una clave.

#### 3.2.9. Clave secundaria y atributos primos

La expresión clave secundaria puede referirse a un atributo o conjunto de atributos utilizado como criterio de búsqueda o acceso alternativo, sin garantizar necesariamente la identificación única. Por ejemplo, id_depto permite buscar todos los empleados de un departamento. En algunos textos se utiliza como sinónimo de clave alternativa; por ello, es importante atender al contexto. Una clave alternativa, en sentido relacional estricto, siempre es una clave candidata.

Un atributo primo pertenece a al menos una clave candidata, sea o no la elegida como primaria. Un atributo no primo no pertenece a ninguna clave candidata. Esta distinción es necesaria para aplicar las definiciones formales de segunda y tercera forma normal. Si empleado tiene como candidatas id_empleado y codigo_funcionario, ambos atributos son primos; nombre e id_depto son no primos, bajo las reglas del ejemplo.

#### 3.2.10. Procedimiento de identificación y clasificación de claves

**Decisión sobre un conjunto de atributos**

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
    A["Conjunto de atributos"] --> B{"¿Identifica de forma única?"}
    B -->|No| C["No es superclave"]
    B -->|Sí| D{"¿Puede quitarse un atributo sin perder unicidad?"}
    D -->|Sí| E["Superclave no mínima"]
    D -->|No| F["Clave candidata"]
    F --> G{"¿Se elige como identificador principal?"}
    G -->|Sí| H["Clave primaria"]
    G -->|No| I["Clave alternativa"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,D,G categoria;
    class C,E,F,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Para determinar las claves de una relación se parte de las reglas del dominio. Se comprueba la unicidad, se elimina cualquier atributo innecesario y se conservan todos los conjuntos mínimos. Después se selecciona la PK y se documentan las alternativas. Por separado se identifican las FK que representan referencias. Cuando se proporcionan dependencias funcionales, el cierre de atributos permite demostrar formalmente estas condiciones.

La siguiente definición SQL, compatible con PostgreSQL, representa el ejemplo de empleado y departamento en un esquema vacío de práctica.

```sql
CREATE TABLE departamento (
    id_depto VARCHAR(10) PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
);

CREATE TABLE empleado (
    id_empleado INTEGER PRIMARY KEY,
    codigo_funcionario VARCHAR(20) NOT NULL UNIQUE,
    nombre VARCHAR(100) NOT NULL,
    id_depto VARCHAR(10) NOT NULL,
    FOREIGN KEY (id_depto) REFERENCES departamento (id_depto)
);
```

La restricción `PRIMARY KEY` declara la clave primaria; la combinación de `NOT NULL` y `UNIQUE` conserva la segunda candidata como alternativa; `FOREIGN KEY` establece la referencia. Un valor de nombre repetido es válido, dos códigos de funcionario iguales no lo son y un código de departamento inexistente tampoco.

| Clase de clave | ¿Identifica de forma única? | ¿Es mínima? |
| --- | --- | --- |
| Superclave | Sí | No necesariamente. |
| Candidata | Sí | Sí. |
| Primaria | Sí | Sí. |
| Alternativa | Sí | Sí. |
| Foránea | No necesariamente. | No necesariamente. |
| Parcial de entidad débil | Solo dentro de su propietaria. | Según las reglas locales. |
| Secundaria de búsqueda | No necesariamente. | No necesariamente. |

Las clasificaciones no son excluyentes: una clave puede ser primaria, compuesta y natural simultáneamente. Un atributo puede formar parte de una clave primaria y ser también una clave foránea.

### 3.3. Restricciones de integridad y valores nulos

La <u>integridad de los datos</u> garantiza que los estados de la base de datos respetan las condiciones definidas.

| Integridad | Condición |
| --- | --- |
| De dominio | Cada valor respeta el tipo, rango y formato admitidos. |
| De entidad | La clave primaria identifica una sola tupla y no admite nulos. |
| Referencial | Una clave foránea no nula referencia una clave existente, conforme a las reglas de correspondencia. |
| Semántica | Los datos respetan las restantes reglas de negocio. |

`NULL` en SQL representa ausencia, desconocimiento o inaplicabilidad, según el significado definido por el modelo. No es cero, una cadena vacía ni un valor ordinario. Las comparaciones ordinarias con `NULL` producen el tercer valor lógico desconocido (`UNKNOWN`), distinto de verdadero (`TRUE`) y falso (`FALSE`); para comprobar su ausencia se emplea `IS NULL` o `IS NOT NULL`.

En una FK compuesta, `MATCH SIMPLE` (predeterminado en PostgreSQL) exime de comprobar la referencia si alguno de sus componentes es nulo. `MATCH FULL` exige que todos sean nulos o que todos tengan valores con una referencia válida. Si la asociación es obligatoria, se aplica `NOT NULL` a todos los componentes. Las posibilidades dependen del SGBD.

La integridad referencial debe considerar qué sucede al modificar o eliminar la clave referenciada.

| Acción referencial | Efecto |
| --- | --- |
| `NO ACTION` | Impide una infracción de integridad en el momento de comprobación de la restricción. |
| `RESTRICT` | Impide la operación si existe una referencia incompatible; normalmente no admite aplazamiento. |
| `CASCADE` | Propaga el borrado o la modificación a las filas dependientes. |
| `SET NULL` | Establece a `NULL` las referencias afectadas, si está permitido. |
| `SET DEFAULT` | Aplica el valor predeterminado, que debe satisfacer las restricciones. |

La disponibilidad y los detalles dependen del producto. En particular, borrar un órgano con expedientes asociados no debe producir expedientes huérfanos. La decisión de impedir el borrado, reasignar o eliminar dependientes procede de las reglas de negocio y del ciclo de vida de los datos.

### 3.4. Las reglas de Codd

Codd formuló criterios para determinar el carácter relacional de un SGBD. Se conocen como las doce reglas de Codd, aunque la numeración incluye una regla 0.

| Regla | Principio |
| --- | --- |
| 0. Regla fundamental | El sistema gestiona la base de datos mediante sus capacidades relacionales. |
| 1. Información | La información se representa lógicamente mediante valores en tablas. |
| 2. Acceso garantizado | Todo valor es accesible por tabla, clave primaria y atributo. |
| 3. Valores nulos | Tratamiento sistemático de valores nulos. |
| 4. Catálogo dinámico | Catálogo relacional en línea accesible mediante el mismo lenguaje. |
| 5. Sublenguaje completo | Definición, consulta, manipulación, integridad, autorización y transacciones. |
| 6. Actualización de vistas | Actualización de todas las vistas teóricamente actualizables. |
| 7. Operaciones de alto nivel | Inserción, actualización y borrado de conjuntos de filas. |
| 8. Independencia física | Cambios de almacenamiento sin modificar el esquema lógico ni las aplicaciones. |
| 9. Independencia lógica | Cambios compatibles del esquema lógico sin modificar las aplicaciones. |
| 10. Independencia de integridad | Las restricciones se definen en el SGBD, no exclusivamente en las aplicaciones. |
| 11. Independencia de distribución | La ubicación y distribución física se abstraen del acceso lógico. |
| 12. No subversión | Un acceso de bajo nivel no puede eludir las restricciones relacionales. |

Las reglas describen un ideal relacional y no implican que todos los productos SQL satisfagan plenamente todos sus requisitos.

## 4. Transformación del modelo conceptual al diseño lógico

La transformación relacional convierte entidades y asociaciones en tablas, atributos y restricciones. PK: clave primaria; FK: clave foránea; UK (Unique Key): unicidad. Una columna puede combinar estas funciones. Una UK solo representa una clave candidata si también cumple obligatoriedad y minimalidad (apartados 3.2 y 3.3).

### 4.1. Transformación de entidades y atributos

Una entidad fuerte se transforma normalmente en una relación con sus atributos simples y una clave primaria. Los atributos compuestos se descomponen cuando sus componentes son necesarios. Un atributo multivalorado se transforma en una relación separada. Los derivados suelen calcularse cuando se necesitan, salvo que existan motivos para almacenarlos y mecanismos para mantener su coherencia.

Supuesto: un órgano tiene un código, un nombre y varios teléfonos.

| Relación | Atributos | Clave primaria |
| --- | --- | --- |
| organo | id_organo, nombre | id_organo |
| telefono_organo | id_organo, telefono | id_organo, telefono |

El atributo id_organo de telefono_organo referencia a organo. La clave compuesta impide registrar dos veces el mismo teléfono para un órgano, pero no impide compartir un número entre órganos si el dominio lo permite.

### 4.2. Transformación de una relación 1∶N

La clave de la entidad del lado uno se incorpora como clave foránea en la relación del lado muchos. Los atributos propios de la relación pueden incorporarse también al lado muchos cuando existe una única asociación por ocurrencia de este lado.

**Esquema lógico de una relación 1∶N**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    ORGANO ||..o{ EXPEDIENTE : tramita
    ORGANO {
        string id_organo PK
        string nombre
    }
    EXPEDIENTE {
        string id_expediente PK
        string id_organo FK "Obligatorio"
    }
```

| Órgano (id_organo) | Nombre |
| --- | --- |
| O1 | Registro |
| O2 | Personal |

| Expediente (id_expediente) | id_organo |
| --- | --- |
| E101 | O1 |
| E102 | O1 |
| E103 | O2 |

Cada expediente contiene el código de su órgano. El código O1 puede aparecer en varias filas de expediente sin dejar de ser único en organo. Si el expediente debe tener órgano, la clave foránea es obligatoria. Si se admite un expediente sin órgano asignado, la clave foránea puede aceptar `NULL`.

La FK se sitúa en expediente (lado N): un único id_expediente en organo no representaría todos los expedientes. La FK no garantiza que cada órgano tenga al menos un expediente. Si existe ese mínimo inverso, debe imponerse mediante una restricción adicional.

### 4.3. Transformación de una relación 1∶1

Una relación 1∶1 puede implementarse mediante una clave foránea con restricción `UNIQUE`, preferentemente en la tabla cuya participación es total. Si esa participación es obligatoria, se añade `NOT NULL`. La restricción `UNIQUE` evita que varias filas referencien al mismo registro.

**Ejemplo: empleado y tarjeta de acceso**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    EMPLEADO ||..o| TARJETA : posee
    EMPLEADO {
        string id_empleado PK
    }
    TARJETA {
        string id_tarjeta PK
        string id_empleado FK, UK "Obligatorio"
    }
```

En este supuesto, cada tarjeta pertenece a un empleado y cada empleado posee cero o una tarjeta. La relación tarjeta contiene id_empleado como clave foránea obligatoria y única. Otra solución es utilizar una clave primaria compartida cuando la tarjeta se identifica por el empleado.

Si ambas participaciones son opcionales, puede emplearse una relación de asociación con dos claves foráneas, cada una obligatoria y única en esa relación. Si ambas son totales y los elementos tienen el mismo ciclo de vida, puede ser razonable fusionarlos; una clave foránea única no garantiza por sí sola que todos los registros de la tabla referenciada tengan correspondencia.

### 4.4. Transformación de una relación muchos a muchos (N∶M)

Una relación muchos a muchos se transforma en una relación asociativa que contiene las claves de las dos entidades como claves foráneas. Con frecuencia, la combinación de ambas constituye su clave primaria, si cada pareja puede aparecer como máximo una vez.

Una persona puede participar en varios expedientes y un expediente puede tener varias personas interesadas. Se registra además el rol de cada persona en el expediente.

**Asociación conceptual muchos a muchos (N∶M)**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    PERSONA }o..o{ EXPEDIENTE : participa
```

**Transformación a dos relaciones 1∶N**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    PERSONA ||--o{ PARTICIPACION : realiza
    EXPEDIENTE ||--o{ PARTICIPACION : incluye
    PERSONA {
        string id_persona PK
    }
    EXPEDIENTE {
        string id_expediente PK
    }
    PARTICIPACION {
        string id_persona PK, FK
        string id_expediente PK, FK
        string rol
    }
```

| id_persona | id_expediente | rol |
| --- | --- | --- |
| P1 | E101 | Solicitante |
| P2 | E101 | Representante |
| P1 | E102 | Solicitante |

La clave primaria de participacion es (id_persona, id_expediente). Cada componente se puede repetir, pero la pareja no. Si una persona puede desempeñar simultáneamente varios roles en el mismo expediente, esta clave no es suficiente: se necesita incorporar el rol a la clave o identificar las participaciones de otra forma conforme a los requisitos.

La tabla intermedia representa los hechos propios de la asociación. Sus FK no garantizan por sí solas que cada persona y cada expediente tengan al menos una participación.

### 4.5. Entidades débiles, relaciones recursivas y ternarias

| Caso | Transformación |
| --- | --- |
| Entidad débil | Su clave incorpora el identificador del propietario y la clave parcial. |
| Recursiva 1∶N | Clave foránea en la misma relación; puede admitir `NULL` para la raíz. |
| Recursiva N∶M | Relación intermedia con dos claves foráneas hacia la misma relación, diferenciadas por sus roles. |
| Ternaria o N-aria | Relación que contiene las claves de las entidades participantes y los atributos de la asociación; la clave se deduce de las cardinalidades y dependencias. |

**Identificación de una línea por su expediente**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    EXPEDIENTE ||--o{ LINEA_EXPEDIENTE : contiene
    EXPEDIENTE {
        string id_expediente PK
    }
    LINEA_EXPEDIENTE {
        string id_expediente PK, FK
        int num_linea PK
        string descripcion
    }
```

La clave de linea_expediente es (id_expediente, num_linea). La numeración puede reiniciarse en cada expediente, de modo que E101 puede tener la línea 1 y E102 también. La relación identificadora se representa con una línea continua.

En una jerarquía de empleados, empleado(id_empleado, nombre, id_supervisor) puede tener id_supervisor como clave foránea a empleado.id_empleado. Si una persona se supervisa a sí misma o existe un ciclo, la clave foránea por sí sola no lo impide; estas prohibiciones requieren restricciones adicionales.

Supuesto ternario: suministro_almacen(id_proveedor, id_producto, id_almacen, cantidad). Si ninguna pareja determina la tercera referencia y cada terna identifica una asignación, la PK es (id_proveedor, id_producto, id_almacen). Si (id_producto, id_almacen) determina un único proveedor y una única asignación, esa pareja es una clave candidata. En una relación ternaria, el máximo de un participante se interpreta fijando los otros dos. Las reglas determinan la clave.

### 4.6. Transformación de generalizaciones y especializaciones

| Alternativa | Características |
| --- | --- |
| Tabla de superclase y tabla por subtipo | Los subtipos comparten su clave primaria con la superclase; es una clave foránea. Permite atributos comunes sin redundancia. |
| Tabla única | Reúne atributos comunes y específicos; utiliza un discriminador u otros indicadores. Puede requerir columnas opcionales y restricciones de coherencia. |
| Tabla por subtipo concreto | Repite los atributos comunes en cada subtipo. Es más sencilla cuando la especialización es total y disjunta, pero complica restricciones globales y referencias. |

Ejemplo: especialización total y exclusiva de PERSONA en FISICA y JURIDICA, con id_persona como identificador, domicilio común y atributos específicos nombre y razon_social.

- Superclase y subtipos: persona(id_persona PK, domicilio); fisica(id_persona PK y FK, nombre); juridica(id_persona PK y FK, razon_social).
- Tabla única: persona(id_persona PK, domicilio, tipo, nombre, razon_social). El discriminador tipo distingue ambos subtipos; las restricciones deben exigir los atributos correspondientes e impedir los incompatibles.
- Tablas por subtipo concreto: fisica(id_persona PK, domicilio, nombre) y juridica(id_persona PK, domicilio, razon_social). La identidad y la exclusividad entre ambas requieren control adicional.

En la primera alternativa, las FK garantizan que cada subtipo tiene una persona, pero no la pertenencia de toda persona a exactamente un subtipo. Totalidad y exclusividad deben comprobarse por separado.

## 5. Operaciones del modelo relacional

### 5.1. Álgebra relacional

El <u>álgebra relacional</u> es un lenguaje formal de operaciones sobre relaciones cuyo resultado es otra relación. Esta propiedad de cierre permite encadenar operaciones.

Para los ejemplos se emplean las relaciones organo(id_organo, nombre, localidad) del apartado 3.1 y expediente(id_expediente, id_organo) del apartado 4.2.

| Operación | Símbolo | Resultado |
| --- | --- | --- |
| Selección | σ | Tuplas que cumplen una condición; filtra filas. |
| Proyección | π | Atributos seleccionados; elimina duplicados en el modelo formal. |
| Unión | ∪ | Tuplas presentes en cualquiera de las relaciones. |
| Diferencia | − | Tuplas de la primera que no están en la segunda. |
| Intersección | ∩ | Tuplas comunes a ambas. |
| Producto cartesiano | × | Todas las combinaciones de una tupla de cada relación. |
| Reunión o join | ⋈ | Combina tuplas conforme a una condición. |
| División | ÷ | Obtiene los valores relacionados con todos los valores del divisor. |
| Renombramiento | ρ | Cambia nombres para identificar atributos o relaciones. |

La unión, intersección y diferencia requieren relaciones compatibles en número de atributos y dominios correspondientes. En el producto cartesiano se renombran atributos coincidentes cuando sea necesario.

Selección: σ localidad = 'Madrid' (organo) devuelve O1 y O3 con sus tres atributos. Proyección: π localidad (organo) devuelve Madrid y Toledo sin duplicados. Composición: π nombre (σ localidad = 'Madrid' (organo)) devuelve Registro y Archivo; se evalúa primero la selección interior. La reunión natural organo ⋈ expediente por id_organo conserva los tres expedientes y sus órganos. O3 queda fuera al no tener expedientes. La proyección sobre id_expediente, id_organo y nombre produce:

| id_expediente | id_organo | nombre |
| --- | --- | --- |
| E101 | O1 | Registro |
| E102 | O1 | Registro |
| E103 | O2 | Personal |

Una reunión natural compara todos los atributos homónimos y conserva una sola copia de ellos. Una equirreunión (equijoin) usa condiciones de igualdad; una theta-reunión (theta join) admite comparaciones más generales. Las reuniones externas (left, right, full outer join) conservan filas sin correspondencia de la izquierda, derecha o ambas, completando con `NULL` en SQL. Ejemplo: la reunión externa izquierda de organo con expediente por id_organo conserva O3, con id_expediente nulo; la reunión interna no.

En SQL, la lista de columnas de `SELECT` corresponde principalmente a la proyección, aunque pueden conservarse duplicados, y `WHERE` a la selección σ.

#### 5.1.1. Operaciones de conjuntos y producto cartesiano

Sean R(A) = {a, b} y S(A) = {b, c}. Al tener el mismo esquema, pueden aplicarse las operaciones de conjuntos.

| Expresión | Resultado |
| --- | --- |
| R ∪ S | {a, b, c} |
| R ∩ S | {b} |
| R − S | {a} |
| S − R | {c} |

La unión y la intersección son conmutativas; la diferencia no lo es. El operador de unión no concatena filas duplicadas ni exige que se ordenen.

Para el producto, sean R(A) = {a, b} y T(B) = {1, 2, 3}. La relación R × T tiene grado 2 y cardinalidad 2 × 3 = 6.

| A | B |
| --- | --- |
| a | 1 |
| a | 2 |
| a | 3 |
| b | 1 |
| b | 2 |
| b | 3 |

Una reunión con condición equivale a R ⋈θ S = σθ(R × S); si θ contiene únicamente igualdades, es una equirreunión. La reunión natural añade una proyección que elimina las columnas comunes repetidas. Para esquemas sin atributos homónimos, equivale al producto cartesiano.

#### 5.1.2. División relacional: ejemplo resuelto

Se utiliza matricula(id_alumno, id_curso) y obligatorio(id_curso). Los cursos obligatorios son C1 y C2. Se quiere obtener a los alumnos que han realizado todos los cursos obligatorios.

| id_alumno | id_curso |
| --- | --- |
| A1 | C1 |
| A1 | C2 |
| A1 | C3 |
| A2 | C1 |
| A3 | C2 |

El resultado de matricula ÷ obligatorio tiene un único atributo, id_alumno.

| id_alumno | ¿Tiene C1? | ¿Tiene C2? |
| --- | --- | --- |
| A1 | Sí | Sí |
| A2 | Sí | No |
| A3 | No | Sí |

Solo A1 aparece en el resultado. C3 es irrelevante para la condición. En general, para R(X, Y) y S(Y), R ÷ S devuelve los valores de X de la proyección de R que están asociados a todos los valores de Y de S. Si S está vacía, todos los valores de X presentes en R satisfacen la condición universal.

Las operaciones básicas suelen enumerarse como selección, proyección, unión, diferencia, producto cartesiano y renombramiento; intersección, reunión y división pueden construirse mediante ellas. Las reuniones externas son extensiones de uso práctico, particularmente en SQL.

### 5.2. Cálculo relacional

El álgebra relacional indica las operaciones que se combinan; el <u>cálculo relacional</u> expresa qué condiciones deben satisfacer los datos sin indicar cómo recuperarlos. El cálculo relacional seguro y el álgebra relacional clásica son equivalentes en capacidad expresiva.

| Variante | Qué representa la variable | Ejemplo de condición |
| --- | --- | --- |
| Cálculo de tuplas | Una fila completa. | Seleccionar filas de órgano cuya localidad sea Madrid. |
| Cálculo de dominios | Un valor de un atributo. | Seleccionar pares de identificador y nombre para los que existe una fila de órgano con esos valores y localidad Madrid. |

SQL comparte el enfoque declarativo: la consulta expresa qué resultado se quiere obtener y el gestor decide cómo acceder a los datos.

## 6. Dependencias funcionales

### 6.1. Definición y significado

Una <u>dependencia funcional</u> (DF) X → Y expresa que para cualquier par de tuplas válidas que coincida en los valores de X, también deben coincidir los valores de Y. X es el determinante e Y el conjunto determinado.

Supuesto: cada código de departamento identifica un único nombre de departamento. Se cumple id_depto → nombre_depto. Si dos filas tienen el mismo id_depto, deben tener el mismo nombre_depto. No se deduce que nombre_depto → id_depto, pues dos departamentos podrían compartir nombre.

| id_depto | nombre_depto | id_empleado |
| --- | --- | --- |
| D1 | Registro | E1 |
| D1 | Registro | E2 |
| D2 | Personal | E3 |

Los datos son compatibles con la DF id_depto → nombre_depto. En cambio, id_depto → id_empleado no se cumple, ya que D1 está asociado a dos identificadores de empleado distintos. Una muestra puede refutar una dependencia, pero no demostrar que se cumple en todas las instancias posibles: las dependencias se obtienen de las reglas del dominio.

Una DF es trivial si el conjunto determinado está incluido en el determinante, por ejemplo (A, B) → A. Es no trivial si incluye algún atributo que no pertenece al determinante.

#### 6.1.1. Comprobación de dependencias sobre una instancia

Sea la siguiente instancia de R(A, B, C, D).

| A | B | C | D |
| --- | --- | --- | --- |
| 1 | x | 3 | p |
| 1 | y | 3 | q |
| 1 | x | 3 | r |
| 2 | z | 4 | s |

| Dependencia propuesta | Comprobación |
| --- | --- |
| A → B | Falsa en la instancia: A = 1 tiene valores x e y. |
| A → C | Compatible: A = 1 siempre tiene C = 3. |
| A → D | Falsa: A = 1 tiene valores p, q y r. |
| C → D | Falsa: C = 3 tiene varios valores de D. |
| (A, B) → D | Falsa: (1, x) tiene valores p y r. |

Comprobación: agrupar las filas por el determinante y buscar valores distintos del atributo determinado. Una contradicción refuta la dependencia; la ausencia de contradicciones solo demuestra compatibilidad de la instancia.

La relevancia de una dependencia para la normalización depende de las claves candidatas y de la forma normal analizada (apartado 7).

### 6.2. Dependencias completas, parciales y transitivas

Una dependencia funcional X → Y es completa si X determina Y y ningún subconjunto propio de X determina Y. Es parcial si un subconjunto propio ya determina Y.

Ejemplo: matricula(id_alumno, id_curso, nombre_alumno, nota), con clave (id_alumno, id_curso). id_alumno → nombre_alumno es parcial; (id_alumno, id_curso) → nota es completa si ninguno por separado determina la nota. La descomposición alumno(id_alumno, nombre_alumno) y matricula(id_alumno, id_curso, nota) elimina la dependencia parcial y conserva id_alumno como FK. Una clave compuesta no implica incumplir 2FN.

Una dependencia transitiva se obtiene al encadenar dependencias. Si X → Y e Y → Z, entonces X → Z. En normalización interesa especialmente el caso en que una clave determina un atributo no primo mediante un determinante que no es superclave.

Ejemplo: id_empleado → id_depto e id_depto → nombre_depto. El nombre del departamento depende transitivamente del identificador del empleado a través del código de departamento.

![Ejemplos de dependencia parcial y transitiva con descomposiciones para eliminar las dependencias problemáticas en segunda y tercera forma normal.](../../recursos/imagenes/dependencias-normalizacion.svg)

### 6.3. Axiomas de Armstrong

Los axiomas permiten inferir dependencias funcionales que se deducen de un conjunto de dependencias conocidas.

| Axioma | Regla |
| --- | --- |
| Reflexividad | Si Y está incluido en X, entonces X → Y. |
| Aumento | Si X → Y, entonces XZ → YZ. |
| Transitividad | Si X → Y e Y → Z, entonces X → Z. |

XZ indica la unión de los conjuntos de atributos X y Z. De estos axiomas se deducen otras reglas útiles.

| Regla derivada | Expresión |
| --- | --- |
| Unión | Si X → Y y X → Z, entonces X → YZ. |
| Descomposición | Si X → YZ, entonces X → Y y X → Z. |

Los axiomas de Armstrong son correctos y completos para inferir dependencias funcionales: solo permiten deducir dependencias válidas y permiten obtener todas las que se deducen de F. El cierre F⁺ es el conjunto de esas dependencias. El cierre X⁺ de un conjunto de atributos X es el conjunto de atributos que X determina conforme a F. No son el mismo concepto.

### 6.4. Cierre de atributos y obtención de claves candidatas

Para calcular X⁺ se parte de X y se añaden sucesivamente los atributos de cada dependencia cuyo determinante ya está incluido en el cierre. El proceso termina cuando no se pueden añadir más atributos.

**Ejemplo resuelto: relación R(A, B, C, D, E)**

Dependencias: A → B; C → D; BD → E.

Se desea obtener el cierre de AC.

| Paso | Dependencia aplicada | Cierre |
| --- | --- | --- |
| 0 | Atributos iniciales | A, C |
| 1 | A → B | A, B, C |
| 2 | C → D | A, B, C, D |
| 3 | BD → E | A, B, C, D, E |

AC es superclave porque determina todos los atributos. A⁺ = AB y C⁺ = CD; por tanto, ninguno de sus componentes por separado es superclave. AC es clave candidata.

Además, A y C no aparecen en el lado derecho de ninguna dependencia no trivial del conjunto dado, de modo que no pueden deducirse a partir de otros atributos. Toda clave debe contenerlos. AC es la única clave candidata en este supuesto.

**Procedimiento de comprobación de una clave**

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
    A["Conjunto inicial X"] --> B["Calcular cierre X⁺"]
    B --> C{"¿Contiene todos los atributos?"}
    C -->|No| D["No es superclave"]
    C -->|Sí| E{"¿Algún subconjunto propio es superclave?"}
    E -->|Sí| F["Superclave no mínima"]
    E -->|No| G["Clave candidata"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,E categoria;
    class D,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Para obtener todas las claves candidatas: comenzar por los atributos que no aparecen en ningún lado derecho después de separar los lados derechos y eliminar dependencias triviales. Calcular su cierre. Si no determina todos los atributos, añadir combinaciones de los restantes en orden creciente de tamaño, descartando superconjuntos de claves ya encontradas. Un conjunto es candidato si X⁺ = R y, al quitar cualquiera de sus atributos, el cierre deja de ser R. Los atributos presentes a la derecha también pueden pertenecer a claves candidatas.

### 6.5. Recubrimiento mínimo

Un recubrimiento mínimo es un conjunto equivalente de dependencias funcionales simplificado. Permite reducir reglas redundantes y construir descomposiciones.

1. Separar los lados derechos de las dependencias hasta que contengan un único atributo.
2. Eliminar atributos extraños en los determinantes comprobando los cierres correspondientes.
3. Eliminar dependencias redundantes si se deducen de las restantes.

Ejemplo: F = {A → BC, B → C, AB → D}. Se descompone A → BC en A → B y A → C. En AB → D, B es extraño porque A determina B y, por tanto, puede determinar D aplicando AB → D. Se sustituye por A → D. Finalmente A → C es redundante porque se deduce de A → B y B → C.

Un recubrimiento mínimo resultante es {A → B, B → C, A → D}. Pueden existir recubrimientos mínimos diferentes pero equivalentes.

## 7. Normalización

### 7.1. Finalidad y anomalías

La <u>normalización</u> es el proceso de analizar las dependencias y reorganizar relaciones para reducir redundancias problemáticas y anomalías de inserción, modificación y borrado. La repetición de claves foráneas necesaria para representar asociaciones no es por sí misma una anomalía.

Considérese una relación en la que se guardan conjuntamente los empleados y los nombres de sus departamentos.

| id_empleado | id_depto | nombre_depto |
| --- | --- | --- |
| E1 | D1 | Registro |
| E2 | D1 | Registro |
| E3 | D2 | Personal |

| Anomalía | Consecuencia |
| --- | --- |
| Inserción | No se puede registrar un departamento sin empleados si cada fila exige un empleado. |
| Modificación | Renombrar D1 obliga a cambiar varias filas; si solo se cambia una, aparecen nombres contradictorios. |
| Borrado | Eliminar al último empleado de D2 hace desaparecer la información sobre ese departamento. |

Separar departamento(id_depto, nombre_depto) de empleado(id_empleado, id_depto) permite almacenar el nombre de cada departamento una sola vez y vincular a todos sus empleados mediante el identificador.

### 7.2. Primera forma normal (1FN)

Una relación está en <u>primera forma normal</u> cuando cada atributo contiene un único valor de su dominio por tupla, sin grupos repetitivos ni relaciones anidadas en las celdas del modelo relacional clásico.

Una lista de cursos en una celda impide tratar cada matrícula como un hecho independiente. Crear columnas curso_1, curso_2 y curso_3 tampoco proporciona un diseño adecuado para un número variable de cursos, aunque cada celda pueda contener un valor atómico. La atomicidad depende del dominio y del uso previsto: no obliga a descomponer todo texto en caracteres.

Para transformar los grupos repetitivos, se identifica el hecho que representa cada fila, se registran sus valores por separado y se establece un identificador. Los datos propios de una entidad que pueden existir sin participar en la asociación deben conservarse también de forma independiente.

### 7.3. Segunda forma normal (2FN)

Una relación está en <u>segunda forma normal</u> si está en 1FN y ningún atributo no primo depende funcionalmente de un subconjunto propio de alguna clave candidata.

Se analizan todas las claves candidatas, no solo la primaria elegida. Cuando todas las claves candidatas son simples, y no existen dependencias con determinante vacío, la 2FN se cumple automáticamente si se satisface la 1FN.

Para eliminar una dependencia parcial X → Y, se separan los atributos determinados por X en una relación donde X sea superclave; si contiene atributos sobrantes, se reduce a una clave candidata. El determinante se conserva en el esquema restante para reconstruir la información y establecer la referencia cuando corresponda. Los atributos que dependen de la clave completa permanecen en la relación que representa ese hecho.

### 7.4. Tercera forma normal (3FN)

Una relación está en <u>tercera forma normal</u> si, para toda dependencia funcional no trivial X → A que se deduce de sus dependencias, X es superclave o A es un atributo primo.

Con una única clave candidata, la formulación habitual exige que la relación esté en 2FN y que los atributos no clave no dependan transitivamente de la clave a través de un determinante que no sea superclave. Con varias claves candidatas se aplica la definición formal.

Para resolver una dependencia prohibida X → A, se separa la información determinada por X y se conserva el determinante como atributo de enlace. En una descomposición binaria se comprueba que la reunión sea sin pérdida; si se desea garantizar también la preservación de dependencias, se utiliza la síntesis en 3FN descrita en el apartado 7.8.

### 7.5. Forma normal de Boyce-Codd (FNBC)

La <u>forma normal de Boyce-Codd</u> (Boyce-Codd Normal Form, BCNF) exige que, para toda dependencia funcional no trivial X → Y, X sea superclave. Es más estricta que 3FN porque no admite la excepción relativa a los atributos primos.

Una relación puede estar en 3FN y no en FNBC cuando una dependencia tiene como determinante un conjunto que no es superclave y como atributo determinado un atributo primo. La existencia de varias claves candidatas no implica por sí sola que la relación incumpla FNBC.

Para corregir la infracción se descompone la relación mediante la dependencia correspondiente, según el procedimiento del apartado 7.8. La descomposición en FNBC puede no preservar todas las dependencias funcionales, aunque sea sin pérdida.

### 7.6. Cuarta forma normal (4FN)

Una <u>dependencia multivaluada</u> X ↠ Y expresa que, para un valor de X, los valores de Y son independientes de los restantes atributos. La 4FN exige que el determinante de toda dependencia multivaluada no trivial sea una superclave.

Ejemplo: un alumno puede conocer varios idiomas y poseer varias competencias independientes. Una tabla que combine alumno, idioma y competencia repetiría todas las combinaciones. Se separa en dos relaciones: AlumnoIdioma y AlumnoCompetencia.

### 7.7. Quinta forma normal (5FN) y formas adicionales

La 5FN, o forma normal de proyección-reunión (PJNF), exige que toda dependencia de reunión no trivial se deduzca de las claves candidatas. Evita redundancias que requieren descomponer una relación en varias proyecciones cuya reunión natural reconstruya exactamente los datos.

La 6FN exige que todas las dependencias de reunión sean triviales. La forma normal de dominio-clave (DKNF) exige que todas las restricciones se deriven de dominios y claves; no es un escalón obligatorio posterior a 6FN.

Las formas normales clásicas son acumulativas: 5FN implica 4FN, 4FN implica FNBC y esta implica 3FN, 2FN y 1FN.

### 7.8. Descomposición sin pérdida y preservación de dependencias

Una descomposición es <u>sin pérdida</u> cuando es posible reconstruir exactamente la relación original mediante la reunión natural de sus proyecciones, sin eliminar tuplas ni generar tuplas espurias.

Criterio para una descomposición binaria de R en R1 y R2, respecto de dependencias funcionales: la reunión es sin pérdida si y solo si (R1 ∩ R2) → R1 o (R1 ∩ R2) → R2 pertenece a F⁺. En la práctica, calcular el cierre de los atributos comunes y comprobar que contiene una de las relaciones completas.

Ejemplo: R(A, B, C), con A → B, se descompone en R1(A, B) y R2(A, C). El atributo común A determina R1; la reunión es sin pérdida.

Una descomposición puede perder información sobre qué valores estaban asociados. Supuesto R(A, B, C) sin dependencias adicionales:

| A | B | C |
| --- | --- | --- |
| a1 | b1 | c1 |
| a2 | b1 | c2 |

Proyectar R1(A, B) y R2(B, C) y reunir por B genera:

| A | B | C |
| --- | --- | --- |
| a1 | b1 | c1 |
| a1 | b1 | c2 |
| a2 | b1 | c1 |
| a2 | b1 | c2 |

Las combinaciones a1-b1-c2 y a2-b1-c1 no estaban en la relación original. Son tuplas espurias. La descomposición no es sin pérdida.

La preservación de dependencias significa que las dependencias originales pueden comprobarse mediante las dependencias proyectadas en las relaciones resultantes, sin necesidad de reunirlas. Es un criterio independiente de la ausencia de pérdida.

La síntesis en 3FN permite obtener una descomposición sin pérdida que conserva las dependencias funcionales. Una descomposición en FNBC también puede realizarse sin pérdida, pero no garantiza la conservación de todas las dependencias. Por ello, un diseño en 3FN puede ser preferible cuando las dependencias deben verificarse directamente en las tablas resultantes.

### 7.9. Determinación de la forma normal máxima

Para la relación R(A, B, C, D, E), supónganse las dependencias AB → C, A → D y C → E, sin dependencias independientes adicionales. Todos los atributos son atómicos. La pareja AB es la única clave candidata: A y B no aparecen en los lados derechos y su cierre contiene todos los atributos.

| Comprobación | Diagnóstico |
| --- | --- |
| 1FN | Se cumple por el supuesto de atomicidad. |
| 2FN | No se cumple: A → D es una dependencia parcial. |
| 3FN y superiores | No se cumplen, porque 2FN es condición previa. |

La forma normal máxima de la relación original es 1FN. Para alcanzar 2FN se separa R1(A, D), con clave A, y queda R2(A, B, C, E), con clave AB. En R2, C → E es una dependencia transitiva de la clave AB; se separa R3(C, E), con clave C, y queda R4(A, B, C), con clave AB.

El resultado R1(A, D), R3(C, E) y R4(A, B, C) está en FNBC bajo las dependencias dadas. Las dos descomposiciones binarias son sin pérdida porque A y C determinan, respectivamente, los atributos de las relaciones separadas; las tres dependencias originales quedan preservadas.

**Decisión sobre la forma normal de una relación**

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
    A{"¿Valores atómicos?"} -->|No| B["No está en 1FN"]
    A -->|Sí| C{"¿Dependencia parcial<br/>de atributo no primo?"}
    C -->|Sí| D["Máxima: 1FN"]
    C -->|No| E{"¿DF no trivial con<br/>determinante no superclave<br/>y atributo no primo?"}
    E -->|Sí| F["Máxima: 2FN"]
    E -->|No| G{"¿DF no trivial con<br/>determinante no superclave?"}
    G -->|Sí| H["Máxima: 3FN"]
    G -->|No| I["FNBC o superior"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class C,E,G categoria;
    class B,D,F,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Las comprobaciones de 2FN y 3FN se realizan respecto de todas las claves candidatas y las dependencias implicadas, no únicamente respecto de la clave primaria. Una relación en FNBC todavía debe examinarse respecto de dependencias multivaluadas y de reunión para verificar 4FN y 5FN. El diagrama permite diagnosticar hasta FNBC. A partir de ese nivel se aplican las siguientes comprobaciones, en este orden.

| Comprobación | Si existe una infracción | Si no existe |
| --- | --- | --- |
| Dependencia multivaluada no trivial con determinante que no es superclave | FNBC. | Se alcanza 4FN. |
| Dependencia de reunión no trivial no implicada por las claves candidatas | 4FN. | Se alcanza 5FN. |
| Cualquier dependencia de reunión no trivial | 5FN. | Se alcanza 6FN. |

### 7.10. Caso práctico integrado: normalización de un sistema de formación

#### 7.10.1. Punto de partida: ficha sin normalizar y reglas de negocio

Un centro de formación utiliza una ficha general para registrar matrículas, asignaciones de docentes, perfiles de alumnos y suministros autorizados. Cada grupo representa hechos diferentes del mismo sistema. En la ficha inicial se permiten listas y grupos repetidos. No se presupone que exista una única tabla relacional válida: primero se identifican los hechos y sus reglas.

**Grupos de datos de la ficha inicial**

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
    A["Ficha general de formación"] --> B["Matrículas y centros"]
    A --> C["Asignación de docentes"]
    A --> D["Idiomas y competencias"]
    A --> E["Suministros autorizados"]
    B --> B1["· Grupos repetidos<br/>· Dependencias parciales<br/>· Dependencias transitivas"]
    C --> C1["Determinante no superclave"]
    D --> D1["Valores independientes"]
    E --> E1["Dependencia de reunión"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class B1,C1,D1,E1 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

La ficha reúne cuatro grupos de hechos; el diagrama todavía no es un esquema relacional ni implica cruzar todos los datos en una única tabla.

Las reglas de negocio del supuesto son:

- Cada alumno tiene un nombre y pertenece a un único centro; cada centro tiene un nombre.
- Cada curso tiene un nombre y cada alumno obtiene una única nota por curso.
- Cada alumno tiene un único profesor por curso; cada profesor imparte un único curso, aunque puede atender a varios alumnos.
- Los idiomas y las competencias de cada alumno son conjuntos independientes: conocer un idioma no implica ni limita una competencia determinada.
- Un proveedor puede suministrar un material a un curso exactamente cuando están autorizadas las tres parejas proveedor-material, proveedor-curso y material-curso. No se requieren autorizaciones adicionales por terna.

**Contenido inicial de la ficha de matrículas**

| Alumno | Nombre | Centro | Nombre centro |
| --- | --- | --- | --- |
| A1 | Ana | F1 | Norte |
| A2 | Luis | F1 | Norte |
| A3 | Eva | F2 | Sur |

| Alumno | Cursos (código, nombre, nota) |
| --- | --- |
| A1 | (C1, Bases de datos, 8); (C2, Programación, 7) |
| A2 | (C1, Bases de datos, 9) |
| A3 | (C2, Programación, 6) |

Los dos cuadros anteriores son partes de una ficha, no tablas normalizadas. La segunda parte contiene grupos repetidos: una misma celda almacena varios cursos junto a sus propiedades.

**Otros grupos de la ficha**

| Grupo | Datos iniciales |
| --- | --- |
| Docencia | A1: (C1, P1), (C2, P3); A2: (C1, P2); A3: (C2, P3). |
| Perfil de A1 | Idiomas: Inglés, Francés; competencias: Redes, SQL. |
| Suministro | Ternas autorizadas de proveedor, material y curso. |

**Secuencia de transformación del sistema**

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
    A["Ficha sin normalizar"] -->|Una fila por hecho| B["1FN: cuatro relaciones iniciales"]
    B -->|Separar dependencias parciales| C["2FN: alumno, curso y matrícula"]
    C -->|Separar dependencia transitiva| D["3FN: separar centro"]
    D -->|Revisar determinantes| E["FNBC: descomponer docencia"]
    E -->|Separar conjuntos independientes| F["4FN: idiomas y competencias"]
    F -->|Separar reunión de tres proyecciones| G["5FN: autorizaciones binarias"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F,G categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Cada relación se descompone únicamente si infringe la forma normal analizada. Matrículas: 1FN–3FN; docencia: FNBC; perfil: 4FN; suministros: 5FN.

#### 7.10.2. Paso de datos sin normalizar a 1FN: eliminar grupos repetitivos

La primera operación consiste en identificar el hecho que representa cada fila y transformar los grupos repetidos en valores atómicos. En este ejemplo todos los alumnos, centros y cursos enumerados participan en alguna matrícula. Si hubiera entidades sin matrícula, sus datos se conservarían también por separado desde la ficha inicial. Se crea una fila por matrícula y se repiten temporalmente los atributos del alumno, centro y curso. Esta repetición es admisible en 1FN: todavía no se han eliminado las dependencias parciales ni transitivas.

La relación resultante tiene el esquema matricula_1fn(id_alumno, id_curso, nombre_alumno, id_centro, nombre_centro, nombre_curso, nota). Ambas proyecciones corresponden a una misma relación de siete atributos y cuatro tuplas, identificadas por la pareja (id_alumno, id_curso).

**Matrícula en 1FN: datos de alumno y centro**

| id_alumno | id_curso | nombre_alumno | id_centro | nombre_centro |
| --- | --- | --- | --- | --- |
| A1 | C1 | Ana | F1 | Norte |
| A1 | C2 | Ana | F1 | Norte |
| A2 | C1 | Luis | F1 | Norte |
| A3 | C2 | Eva | F2 | Sur |

**Matrícula en 1FN: datos de curso y nota**

| id_alumno | id_curso | nombre_curso | nota |
| --- | --- | --- | --- |
| A1 | C1 | Bases de datos | 8 |
| A1 | C2 | Programación | 7 |
| A2 | C1 | Bases de datos | 9 |
| A3 | C2 | Programación | 6 |

La clave primaria es la pareja (id_alumno, id_curso). A1 se repite y C1 se repite, pero ninguna pareja aparece dos veces. Esta unicidad está garantizada por la regla de una nota por alumno y curso, no únicamente por la muestra.

Los otros grupos se representan también en 1FN, con sus respectivos esquemas:

| Relación inicial | Atributos |
| --- | --- |
| docencia | id_alumno, id_curso, id_profesor |
| alumno_idioma_competencia | id_alumno, idioma, competencia |
| suministro | id_proveedor, id_material, id_curso |

En docencia se almacena una fila por asignación. En alumno_idioma_competencia se representa una fila por combinación de idioma y competencia de un alumno que tiene ambos tipos de datos. Para este ejercicio, A1 posee valores en ambos grupos. Si uno estuviera vacío, los valores del otro tendrían que conservarse por separado desde la ficha inicial; una tabla ternaria vacía no permitiría recuperarlos. En suministro se representa una fila por terna autorizada. La 1FN no exige separar todas las entidades ni elimina todavía la repetición de datos.

#### 7.10.3. Paso de 1FN a 2FN: eliminar dependencias parciales

El primer análisis se realiza sobre matricula_1fn. Las reglas del supuesto permiten escribir las dependencias funcionales:

- id_alumno → nombre_alumno, id_centro.
- id_centro → nombre_centro.
- id_curso → nombre_curso.
- (id_alumno, id_curso) → nota.

Por transitividad, id_alumno → nombre_centro. El cierre de la pareja (id_alumno, id_curso) contiene los siete atributos; ninguno por separado determina toda la relación. Es la única clave candidata, según las dependencias dadas.

**Diagrama de dependencias antes de la transformación**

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
    K["PK: id_alumno e id_curso"] -->|Completa| N["nota"]
    K --- A["id_alumno"]
    K --- C["id_curso"]
    A -->|Parcial| X["nombre_alumno, id_centro"]
    A -->|Parcial por transitividad| Y["nombre_centro"]
    C -->|Parcial| Z["nombre_curso"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class K principal;
    class A,C categoria;
    class N,X,Y,Z detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

La nota depende de la clave completa, porque un mismo alumno puede obtener notas diferentes en diferentes cursos. El nombre del alumno y los datos de su centro dependen solo de id_alumno. El nombre del curso depende solo de id_curso. Estos atributos no primos presentan dependencias parciales y, por tanto, la relación no cumple 2FN.

La operación de descomposición se realiza así:

1. Se crea una relación alumno_2fn con id_alumno como PK y los atributos que dependen de ese identificador.
2. Se crea curso con id_curso como PK y nombre_curso.
3. Se conserva matricula con la PK compuesta original y la nota.
4. Se conservan id_alumno e id_curso en matricula como FK, además de ser componentes de la PK.

**Tabla alumno_2fn**

| id_alumno (PK) | nombre_alumno | id_centro | nombre_centro |
| --- | --- | --- | --- |
| A1 | Ana | F1 | Norte |
| A2 | Luis | F1 | Norte |
| A3 | Eva | F2 | Sur |

**Tabla curso**

| id_curso (PK) | nombre_curso |
| --- | --- |
| C1 | Bases de datos |
| C2 | Programación |

**Tabla matricula**

| id_alumno (PK, FK) | id_curso (PK, FK) | nota |
| --- | --- | --- |
| A1 | C1 | 8 |
| A1 | C2 | 7 |
| A2 | C1 | 9 |
| A3 | C2 | 6 |

**Esquema resultante en 2FN**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    ALUMNO_2FN ||--o{ MATRICULA : realiza
    CURSO ||--o{ MATRICULA : recibe
    ALUMNO_2FN {
        string id_alumno PK
        string nombre_alumno
        string id_centro
        string nombre_centro
    }
    CURSO {
        string id_curso PK
        string nombre_curso
    }
    MATRICULA {
        string id_alumno PK, FK
        string id_curso PK, FK
        decimal nota
    }
```

La descomposición es sin pérdida: id_alumno determina todos los atributos de alumno_2fn e id_curso determina todos los atributos de curso. Al reunir las tres relaciones por esos identificadores se recuperan las cuatro filas originales.

Se han eliminado las dependencias parciales. No obstante, alumno_2fn conserva una redundancia: Norte aparece dos veces porque dos alumnos pertenecen al mismo centro. En las otras tres relaciones iniciales (docencia, perfil y suministro), bajo las reglas indicadas, no existen dependencias parciales de atributos no primos respecto de claves candidatas; se mantienen en esta etapa.

#### 7.10.4. Paso de 2FN a 3FN: eliminar dependencias transitivas prohibidas

En alumno_2fn, la clave primaria es id_alumno. Se cumplen id_alumno → id_centro e id_centro → nombre_centro. Por transitividad, id_alumno → nombre_centro.

**Dependencia transitiva pendiente**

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
    A["id_alumno: PK"] --> B["id_centro"]
    B --> C["nombre_centro"]
    A -.->|Dependencia transitiva| C
    B --> D["Crear CENTRO"]
    D --> E["Conservar id_centro como FK"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,D categoria;
    class C,E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

id_centro no es superclave de alumno_2fn: un mismo centro puede tener muchos alumnos. nombre_centro no es primo. La dependencia id_centro → nombre_centro incumple 3FN aunque la tabla esté en 2FN.

Se crea centro(id_centro, nombre_centro), con id_centro como PK. Se elimina nombre_centro de alumno_2fn, pero se conserva id_centro como FK hacia centro. La relación resultante se denomina alumno.

**Tabla centro**

| id_centro (PK) | nombre_centro |
| --- | --- |
| F1 | Norte |
| F2 | Sur |

**Tabla alumno**

| id_alumno (PK) | nombre_alumno | id_centro (FK) |
| --- | --- | --- |
| A1 | Ana | F1 |
| A2 | Luis | F1 |
| A3 | Eva | F2 |

Las tablas curso y matricula conservan exactamente las filas y claves del paso anterior.

**Esquema relacional normalizado**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    CENTRO ||..o{ ALUMNO : agrupa
    ALUMNO ||--o{ MATRICULA : realiza
    CURSO ||--o{ MATRICULA : recibe
    CENTRO {
        string id_centro PK
        string nombre_centro
    }
    ALUMNO {
        string id_alumno PK
        string nombre_alumno
        string id_centro FK
    }
    CURSO {
        string id_curso PK
        string nombre_curso
    }
    MATRICULA {
        string id_alumno PK, FK
        string id_curso PK, FK
        decimal nota
    }
```

La dependencia id_centro → nombre_centro se verifica ahora en centro, donde id_centro es clave. Se conserva sin pérdida la información del alumno y su centro, y las dependencias originales pueden comprobarse por separado. Las cuatro relaciones (centro, alumno, curso y matricula) cumplen 3FN y FNBC bajo las reglas funcionales dadas; no se modifican en los pasos posteriores.

En docencia, las dos claves candidatas son (id_alumno, id_curso) e (id_alumno, id_profesor). Todos sus atributos son primos; por ello cumple 3FN. Perfil y suministro tampoco contienen dependencias funcionales no triviales adicionales en este supuesto.

#### 7.10.5. Paso de 3FN a FNBC: revisar todos los determinantes

Se analiza ahora docencia(id_alumno, id_curso, id_profesor). No se cambia la regla de negocio a mitad del ejercicio: desde el principio, cada profesor imparte un único curso y cada alumno tiene un único profesor por curso.

| id_alumno | id_curso | id_profesor |
| --- | --- | --- |
| A1 | C1 | P1 |
| A1 | C2 | P3 |
| A2 | C1 | P2 |
| A3 | C2 | P3 |

Dependencias funcionales:

- (id_alumno, id_curso) → id_profesor.
- id_profesor → id_curso.

| Conjunto | Cierre |
| --- | --- |
| id_alumno, id_curso | Los tres atributos. |
| id_alumno, id_profesor | Los tres atributos. |
| id_profesor | id_profesor, id_curso. |

Las dos primeras parejas son claves candidatas mínimas. Se elige (id_alumno, id_curso) como PK. Los tres atributos son primos. La dependencia id_profesor → id_curso satisface 3FN porque id_curso pertenece a una candidata, aunque id_profesor no sea superclave. Sin embargo, incumple FNBC porque su determinante no identifica toda la relación.

**Descomposición de docencia**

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
    A["DOCENCIA: alumno, curso, profesor"] --> B["PK: alumno y curso"]
    A --> C["Otra candidata: alumno y profesor"]
    A --> D["profesor determina curso"]
    D --> E["PROFESOR_CURSO"]
    D --> F["ALUMNO_PROFESOR"]
    E ---|profesor común| F
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Se crea profesor_curso con id_profesor como PK y el curso que imparte. En alumno_profesor se conservan los identificadores de alumno y profesor como PK compuesta, ambos referenciables a sus entidades correspondientes.

| id_profesor (PK) | id_curso |
| --- | --- |
| P1 | C1 |
| P2 | C1 |
| P3 | C2 |

| id_alumno (PK) | id_profesor (PK, FK) |
| --- | --- |
| A1 | P1 |
| A1 | P3 |
| A2 | P2 |
| A3 | P3 |

**Descomposición relacional en FNBC**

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
    attributeBackgroundColorEven: '#FFFFFF'
    attributeBackgroundColorOdd: '#FFFFFF'
  er:
    fontSize: 15
    entityPadding: 24
    minEntityWidth: 160
    diagramPadding: 24
    layoutDirection: TB
    useMaxWidth: true
    stroke: '#000000'
    fill: '#FFFFFF'
---
erDiagram
    PROFESOR_CURSO ||--o{ ALUMNO_PROFESOR : identifica
    PROFESOR_CURSO {
        string id_profesor PK
        string id_curso
    }
    ALUMNO_PROFESOR {
        string id_alumno PK
        string id_profesor PK, FK
    }
```

El esquema gráfico muestra la descomposición local; id_alumno también referencia a alumno e id_curso a curso en el esquema global. La reunión por id_profesor reconstruye las cuatro filas originales porque ese atributo determina todos los atributos de profesor_curso.

La descomposición es sin pérdida, pero la dependencia (id_alumno, id_curso) → id_profesor no se preserva localmente. Por ejemplo, si se añadiera (A1, P2) a alumno_profesor, la nueva pareja sería única y válida respecto de su PK, pero A1 tendría dos profesores para C1 al reunir las tablas. Esta regla requiere una comprobación adicional sobre ambas relaciones. Si se necesita preservar directamente la dependencia, puede preferirse el diseño en 3FN. La elección no se limita a alcanzar la forma normal más alta.

#### 7.10.6. Paso de FNBC a 4FN: separar conjuntos independientes

Para A1, que habla Inglés y Francés y posee las competencias Redes y SQL, el grupo inicial en 1FN contiene las cuatro combinaciones.

| id_alumno | idioma | competencia |
| --- | --- | --- |
| A1 | Inglés | Redes |
| A1 | Inglés | SQL |
| A1 | Francés | Redes |
| A1 | Francés | SQL |

La clave candidata es la terna (id_alumno, idioma, competencia). No hay dependencias funcionales no triviales bajo las reglas del supuesto. La relación cumple FNBC, pero el idioma y la competencia son independientes para cada alumno.

Se cumplen las dependencias multivaluadas id_alumno ↠ idioma e id_alumno ↠ competencia. Son no triviales e id_alumno no es superclave. Por tanto, la relación incumple 4FN.

**Separación de las dependencias multivaluadas**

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
    A["ALUMNO_IDIOMA_COMPETENCIA"] --> B["A1: Inglés y Francés"]
    A --> C["A1: Redes y SQL"]
    B --> D["ALUMNO_IDIOMA"]
    C --> E["ALUMNO_COMPETENCIA"]
    D ---|id_alumno común| E
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Se crean dos relaciones, cada una con una PK compuesta:

| id_alumno (PK, FK) | idioma (PK) |
| --- | --- |
| A1 | Inglés |
| A1 | Francés |

| id_alumno (PK, FK) | competencia (PK) |
| --- | --- |
| A1 | Redes |
| A1 | SQL |

La reunión natural por id_alumno vuelve a producir las cuatro combinaciones de la relación original. Añadir un idioma a A1 requiere ahora una sola fila, independientemente del número de competencias. Además, ambas relaciones permiten registrar un alumno con idiomas pero sin competencias, o al contrario, sin inventar valores para completar una terna.

La separación es sin pérdida de las ternas originales por la independencia indicada. Los idiomas o competencias de alumnos que carecen del otro conjunto deben conservarse a partir de los datos independientes de la ficha; no se pueden deducir de una relación ternaria sin filas. Si una competencia estuviera asociada específicamente a un idioma, la reunión podría generar asociaciones falsas y no sería correcta.

#### 7.10.7. Paso de 4FN a 5FN: separar dependencias de reunión

En `suministro(id_proveedor, id_material, id_curso)`, la regla de negocio establece que una terna es válida si y solo si sus tres parejas están autorizadas.

**Ternas autorizadas en la relación original**

| id_proveedor | id_material | id_curso |
| --- | --- | --- |
| V1 | M1 | C1 |
| V1 | M1 | C2 |
| V1 | M2 | C1 |
| V2 | M1 | C1 |

La terna completa es la única clave candidata según las reglas del supuesto; no se presume que ninguna pareja determine el atributo restante. La muestra permite descartar las dependencias multivaluadas no triviales con determinante de un único atributo, y también las dependencias funcionales de una pareja hacia el atributo restante. Para una relación de tres atributos, las dependencias multivaluadas con determinantes de dos atributos son triviales; las de determinante vacío no se cumplen en este supuesto.

| Determinante fijado | Combinación que falta |
| --- | --- |
| V1: proveedor | M2 y C2 no forman una terna autorizada, aunque ambos aparecen con V1. |
| M1: material | V2 y C2 no forman una terna autorizada, aunque ambos aparecen con M1. |
| C1: curso | V2 y M2 no forman una terna autorizada, aunque ambos aparecen con C1. |

Por tanto, ninguno de esos determinantes obliga a combinar independientemente los otros dos atributos. La relación cumple 4FN bajo las reglas indicadas. Sin embargo, se puede reconstruir exactamente mediante la reunión de tres proyecciones binarias. Esta dependencia de reunión no se deduce de las claves candidatas y es la que impide alcanzar 5FN.

**Descomposición mediante tres proyecciones**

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
    A["SUMINISTRO: proveedor, material, curso"] --> B["PROVEEDOR_MATERIAL"]
    A --> C["PROVEEDOR_CURSO"]
    A --> D["MATERIAL_CURSO"]
    B --> E["Reunión de las tres relaciones"]
    C --> E
    D --> E
    E --> F["Ternas autorizadas originales"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| id_proveedor (PK) | id_material (PK) |
| --- | --- |
| V1 | M1 |
| V1 | M2 |
| V2 | M1 |

| id_proveedor (PK) | id_curso (PK) |
| --- | --- |
| V1 | C1 |
| V1 | C2 |
| V2 | C1 |

| id_material (PK) | id_curso (PK) |
| --- | --- |
| M1 | C1 |
| M2 | C1 |
| M1 | C2 |

Cada pareja es una clave compuesta de su relación. La reunión de las tres relaciones devuelve exactamente las cuatro ternas originales. La regla de negocio garantiza que esta reconstrucción de las ternas es correcta para cualquier instancia válida, no solo para la muestra. Si las autorizaciones binarias tienen significado propio y pueden existir sin participar en ninguna terna, deben conservarse directamente como hechos independientes: proyectar solo las ternas no permite recuperar esas autorizaciones aisladas. La comprobación puede realizarse combinando las proyecciones:

| Terna evaluada | Resultado |
| --- | --- |
| V1, M1, C1 | Válida: existen las tres parejas. |
| V1, M2, C1 | Válida: existen las tres parejas. |
| V2, M1, C1 | Válida: existen las tres parejas. |
| V1, M1, C2 | Válida: existen las tres parejas. |
| V2, M1, C2 | Inválida: falta V2-C2. |
| V2, M2, C1 | Inválida: falta V2-M2. |
| V1, M2, C2 | Inválida: falta M2-C2. |
| V2, M2, C2 | Inválida: faltan V2-M2, V2-C2 y M2-C2. |

No basta con reunir dos de las tres proyecciones. Por ejemplo, proveedor_material y material_curso permitirían V2-M1-C2, que no estaba autorizada. La tercera relación proveedor_curso descarta esa terna.

Si el dominio exigiera una autorización específica por cada terna, la descomposición no estaría justificada. La 5FN no consiste en dividir cualquier relación ternaria en tres relaciones binarias, sino en comprobar la dependencia de reunión.

#### 7.10.8. Resultado global y comprobación de las transformaciones

**Organización final de las relaciones del caso hasta 5FN**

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
    A["Esquema de formación normalizado"] --> B["Matrículas: cuatro tablas"]
    A --> C["Docencia: dos tablas"]
    A --> D["Perfil: dos tablas"]
    A --> E["Suministro: tres tablas"]
    B --> B1["· CENTRO<br/>· ALUMNO<br/>· CURSO<br/>· MATRICULA"]
    C --> C1["· PROFESOR_CURSO<br/>· ALUMNO_PROFESOR"]
    D --> D1["· ALUMNO_IDIOMA<br/>· ALUMNO_COMPETENCIA"]
    E --> E1["· PROVEEDOR_MATERIAL<br/>· PROVEEDOR_CURSO<br/>· MATERIAL_CURSO"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class B1,C1,D1,E1 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Las once relaciones obtenidas hasta 5FN representan los cuatro grupos de hechos. El sistema completo puede requerir tablas maestras adicionales (profesor, proveedor, material y catálogos de idiomas o competencias) y sus correspondientes FK.

El objetivo es conservar los hechos y evitar las anomalías, no alcanzar una cantidad predeterminada de tablas. Cambiar el nombre del centro F1 requiere una sola actualización. Un curso puede existir sin matrículas. La nota queda asociada a la pareja alumno-curso. Los idiomas se pueden añadir independientemente de las competencias y las autorizaciones de suministro se mantienen mediante parejas.

La comprobación final distingue las propiedades de cada grupo: la descomposición de matrículas preserva dependencias y es sin pérdida; la de docencia en FNBC es sin pérdida, pero requiere una restricción adicional para mantener la unicidad de profesor por alumno y curso; la de perfil es sin pérdida por la independencia multivaluada; la de suministro es sin pérdida por la regla de reunión ternaria.

### 7.11. Caso adicional con varias claves candidatas

Sea R(A, B, C, D) con dependencias A → B, B → A y C → D. Se supone que no existen otras dependencias independientes.

| Conjunto | Cierre |
| --- | --- |
| A | A, B |
| B | A, B |
| C | C, D |
| AC | A, B, C, D |
| BC | A, B, C, D |

Las claves candidatas son AC y BC. Los atributos primos son A, B y C; D no es primo. C → D es una dependencia parcial de ambas claves, por lo que R no está en 2FN con independencia de cuál se elija como clave primaria.

Se descompone primero en R1(C, D) y R2(A, B, C). R2 está en 3FN, pero A → B y B → A incumplen FNBC porque sus determinantes no determinan C. Una descomposición adicional en R3(A, B) y R4(A, C) satisface FNBC y preserva las dependencias del supuesto. Las reuniones son sin pérdida porque C determina R1 y A determina R3.

### 7.12. Normalización y desnormalización

La normalización busca una estructura coherente conforme a las dependencias, no una cantidad predeterminada de tablas.

La <u>desnormalización</u> introduce redundancia deliberada o agrupaciones que no cumplen alguna forma normal para satisfacer una necesidad concreta de rendimiento. Puede reducir reuniones o cálculos, pero aumenta el coste de escritura y mantenimiento de coherencia. Requiere justificar el beneficio mediante medidas y establecer mecanismos de actualización. La técnica de optimización del modelo físico de MÉTRICA Versión 3 contempla la desnormalización controlada, incluida la introducción de elementos redundantes para reducir o simplificar los accesos a la base de datos.

Las bases de datos transaccionales suelen favorecer diseños normalizados; los modelos dimensionales analíticos pueden optar por redundancia controlada.

## 8. Diseño físico e implementación

### 8.1. Decisiones de implementación

El diseño físico adapta el esquema lógico al SGBD, al volumen esperado de datos, a la carga de trabajo y a las necesidades de disponibilidad y rendimiento.

| Decisión | Finalidad |
| --- | --- |
| Tipos de datos concretos | Representar valores con tamaño, rango y precisión adecuados. |
| Restricciones | Hacer cumplir las reglas identificadas en el diseño lógico. |
| Índices | Facilitar determinados accesos, búsquedas y ordenaciones. |
| Particiones | Dividir lógicamente una tabla o índice en unidades gestionables. |
| Organización física | Determinar estructuras, espacios de almacenamiento y distribución de datos. |
| Vistas y materialización | Ofrecer representaciones derivadas; almacenar resultados cuando proceda. |

El diseño físico no altera por sí mismo la cardinalidad conceptual ni las dependencias funcionales. Añadir un índice no convierte una relación en 3FN. La clave primaria y el índice tampoco son el mismo concepto: la primera es una restricción lógica, mientras que el segundo es una estructura de acceso que puede ayudar a implementarla.

### 8.2. Tipos de datos y restricciones

| Tipo SQL habitual | Uso |
| --- | --- |
| `INTEGER` | Valores enteros. |
| `DECIMAL(p, s)` | Números de precisión decimal, con p dígitos totales y s decimales. |
| `CHAR(n)` | Texto de longitud fija. |
| `VARCHAR(n)` | Texto de longitud variable limitada. |
| `DATE` | Fecha. |
| `TIMESTAMP` | Fecha y hora, con variantes según el producto. |
| `BOOLEAN` | Valor lógico en motores que lo admiten directamente. |

El código de un expediente puede ser texto aunque contenga dígitos: no se realizan operaciones aritméticas con él y puede incluir ceros iniciales. Para importes monetarios se prefieren tipos decimales exactos frente a tipos de coma flotante cuando se requiere exactitud decimal.

| Restricción SQL | Propósito |
| --- | --- |
| `PRIMARY KEY` | Unicidad y no nulidad de la clave primaria. |
| `FOREIGN KEY` | Integridad referencial. |
| `UNIQUE` | Unicidad según las reglas del SGBD, incluida la gestión de nulos. |
| `NOT NULL` | Impide la ausencia de valor. |
| `CHECK` | Exige una condición conforme a la semántica del motor. |
| `DEFAULT` | Proporciona un valor predeterminado si se omite; no es una restricción de integridad por sí mismo. |

Un `CHECK` sobre una nota entre 0 y 10 no sustituye necesariamente a `NOT NULL`: en SQL una condición de comprobación desconocida por la presencia de un nulo puede ser aceptada.

### 8.3. Implementación de las matrículas en SQL

Implementación del grupo de matrículas (apartado 7.10) mediante el lenguaje de consulta estructurado (Structured Query Language, SQL), con sintaxis de definición de datos compatible con PostgreSQL. Requiere un esquema vacío. Las tablas referenciadas se crean antes que las dependientes.

```sql
CREATE TABLE centro (
    id_centro VARCHAR(10) PRIMARY KEY,
    nombre_centro VARCHAR(100) NOT NULL
);

CREATE TABLE curso (
    id_curso VARCHAR(10) PRIMARY KEY,
    nombre_curso VARCHAR(100) NOT NULL
);

CREATE TABLE alumno (
    id_alumno VARCHAR(10) PRIMARY KEY,
    nombre_alumno VARCHAR(100) NOT NULL,
    id_centro VARCHAR(10) NOT NULL,
    FOREIGN KEY (id_centro) REFERENCES centro (id_centro)
);

CREATE TABLE matricula (
    id_alumno VARCHAR(10) NOT NULL,
    id_curso VARCHAR(10) NOT NULL,
    nota DECIMAL(4, 2) NOT NULL CHECK (nota BETWEEN 0 AND 10),
    PRIMARY KEY (id_alumno, id_curso),
    FOREIGN KEY (id_alumno) REFERENCES alumno (id_alumno),
    FOREIGN KEY (id_curso) REFERENCES curso (id_curso)
);
```

La clave primaria compuesta impide repetir la matrícula del mismo alumno en el mismo curso. Las claves foráneas impiden matricular alumnos o cursos inexistentes. La nota es obligatoria y debe estar entre 0 y 10, ambos incluidos.

| Operación propuesta | Resultado esperado |
| --- | --- |
| Insertar alumno A1 con centro F1 existente | Válida si A1 no existe y los demás valores cumplen las restricciones. |
| Insertar matrícula de A1 en C1 inexistente | Rechazada por la clave foránea. |
| Repetir la pareja A1-C1 | Rechazada por la clave primaria. |
| Insertar nota 11 | Rechazada por `CHECK`. |
| Insertar nota `NULL` | Rechazada por `NOT NULL`. |

### 8.4. Índices y organización de almacenamiento

Un <u>índice</u> es una estructura auxiliar que permite localizar filas sin recorrer necesariamente toda la tabla. Los índices de tipo árbol equilibrado, como B-tree, permiten búsquedas por igualdad y rangos; los índices hash están orientados principalmente a igualdad cuando el motor los admite. Otros tipos responden a necesidades específicas.

Un índice compuesto sobre (id_alumno, id_curso) puede favorecer búsquedas por id_alumno y por la pareja. Su utilidad para búsquedas por id_curso únicamente depende del motor y del plan de ejecución. El orden de los atributos del índice influye en el acceso aunque el conjunto de atributos de la clave sea el mismo.

En PostgreSQL las claves primarias y restricciones `UNIQUE` generan índices únicos automáticamente. Las claves foráneas no crean automáticamente un índice en sus columnas referenciadoras. Un índice adicional puede ser apropiado para consultas frecuentes por curso:

```sql
CREATE INDEX idx_matricula_curso
ON matricula (id_curso);
```

Los índices ocupan espacio y deben mantenerse durante inserciones, borrados y modificaciones. No se añade un índice a todas las columnas de forma indiscriminada. El optimizador elige el plan de acceso según estadísticas, selectividad, costes y condiciones de consulta.

La organización mediante páginas, ficheros, espacios de tablas y particiones pertenece al nivel físico. Una partición por rango de fechas puede facilitar operaciones que afectan a un periodo determinado. Particionar no equivale necesariamente a distribuir los datos entre servidores ni a normalizar una tabla.

### 8.5. Validación del modelo y del diseño

La validación compara el diseño con los requisitos: las entidades y sus asociaciones deben permitir representar todos los estados válidos y rechazar los estados inválidos. Se comprueban identificadores, mínimos y máximos de participación, dependencias funcionales, ausencia de pérdida, restricciones referenciales y tipos de datos.

Por ejemplo, si se exigiera que cada curso tuviera al menos un alumno matriculado, el diagrama debería cambiar el mínimo de matrícula respecto de curso de cero a uno. Las claves foráneas del ejemplo no garantizan esa obligación inversa. Se necesitaría una estrategia adicional compatible con el momento de creación de cursos y matrículas.

Las pruebas del diseño físico incluyen consultas representativas, casos de ausencia de datos, duplicados, borrados de registros referenciados, valores límite, cambios de datos y análisis de rendimiento. El diseño se refina si las pruebas muestran restricciones ausentes o estructuras de acceso inadecuadas, manteniendo las reglas de negocio.

## 9. Del modelo conceptual al diseño físico

![Resumen visual del modelado conceptual, modelo lógico relacional, transformación de relaciones, álgebra y cálculo relacional, dependencias funcionales, normalización y diseño físico.](../../recursos/imagenes/resumen-visual-bloque-03-tema-01.svg)

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [IBM Db2: diseño de bases de datos](https://www.ibm.com/docs/en/db2/12.1.x?topic=databases-designing).
- [IBM Db2: normalización en el diseño de bases de datos](https://www.ibm.com/docs/es/db2-for-zos/12.0.0?topic=modeling-normalization-in-database-design).
- [PostgreSQL: definición de datos y restricciones](https://www.postgresql.org/docs/current/ddl-constraints.html).
- [Portal de Administración Electrónica: MÉTRICA Versión 3, técnicas y prácticas](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf).
- [Govern de les Illes Balears: formación profesional, generalización y especialización en el modelo E/R extendido](https://sarreplec.caib.es/pluginfile.php/9827/mod_resource/content/2/72_generalizacin_y_especializacin.html).
- [Mermaid: documentación oficial de diagramas entidad-relación](https://mermaid.js.org/syntax/entityRelationshipDiagram.html).
- [IBM: definición de una base de datos relacional y reglas de Codd](https://www.ibm.com/support/pages/node/683255).
