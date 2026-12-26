# Anexo explicativo de tests · III.4. Diseño y programación orientada a objetos. Elementos y componentes software: objetos, clases, herencia, métodos, sobrecarga. Ventajas e inconvenientes. Patrones de diseño y lenguaje de modelado unificado (UML).

[Cuestionario y solucionario](../bloque-03-tema-04.md)

## Pregunta 1 · B

Abstract Factory proporciona un punto de creación para cada tipo de producto de la familia. Elegir la fábrica correspondiente al estilo mantiene la coherencia entre sus botones y menús. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.2.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#922-abstract-factory-builder-y-prototype).

## Pregunta 2 · A

La generalización se dibuja con línea continua y triángulo hueco en el extremo de la clase general. Permite leer la relación desde la subclase hacia su superclase. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#62-relaciones-símbolos-dirección-y-significado) · [Bloque III, tema 4, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#66-generalización-y-realización).

## Pregunta 3 · C

Un perfil adapta UML a un dominio mediante estereotipos que extienden metaclases, propiedades y restricciones. Los elementos del modelo siguen teniendo la semántica base de UML. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#54-extensibilidad-y-restricciones-perfiles-estereotipos-y-ocl) · [Bloque III, tema 4, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#84-estructura-compuesta-y-perfiles).

## Pregunta 4 · D

Una copia superficial crea el objeto exterior y copia sus referencias a los objetos internos. Así, una modificación en un objeto interno compartido puede observarse también desde el original. [Bloque III, tema 4, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#21-clase-objeto-instancia-y-referencia).

## Pregunta 5 · C

El principio abierto/cerrado (OCP) propone incorporar nuevos comportamientos extendiendo puntos previstos del diseño. Por ejemplo, añadir una nueva implementación permite ampliar un servicio sin editar su lógica estable. [Bloque III, tema 4, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#42-principios-solid).

## Pregunta 6 · C

Un diagrama de objetos representa instancias concretas y los enlaces existentes entre ellas en un instante. Puede incluir los valores que tienen entonces sus atributos. [Bloque III, tema 4, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#81-diagramas-de-objetos).

## Pregunta 7 · B

El diagrama de temporización ordena estados o valores en un eje temporal. Ayuda a especificar duraciones y plazos entre los cambios observados. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#75-otros-diagramas-de-interacción).

## Pregunta 8 · A

Meta Object Facility (MOF) da a OMG una base común para definir metamodelos. UML utiliza ese marco para especificar los conceptos con los que se construyen sus modelos. [OMG, MOF 2.5.1](https://www.omg.org/spec/MOF/2.5.1) · [Bloque III, tema 4, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#53-metamodelado-y-niveles-de-abstracción) · [Bloque III, tema 4, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#55-mda-e-intercambio-de-modelos).

## Pregunta 9 · A

Grady Booch, James Rumbaugh e Ivar Jacobson integraron sus enfoques de análisis y diseño al desarrollar UML. Por esa colaboración se los conoce como los «tres amigos». [OMG, origen de UML](https://www.omg.org/uml/why-uml-is-important.htm) · [Bloque III, tema 4, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#51-definición-y-alcance).

## Pregunta 10 · A

Factory Method deja en la clase base el contrato de un método de creación. Cada subclase decide qué producto concreto devuelve al implementar ese método. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.2.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#921-factory-method).

## Pregunta 11 · D

La interfaz provista usa un círculo unido al componente mediante un segmento. El símbolo semicircular identifica en esa notación una interfaz requerida. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#82-componentes-y-paquetes).

## Pregunta 12 · D

En C#, `override` redefine un miembro virtual heredado que admite sobrescritura. Una llamada al miembro mediante una referencia base conserva el despacho a la implementación derivada. [Microsoft Learn, polimorfismo en C#](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/classes-and-structs/polymorphism) · [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos) · [Bloque III, tema 4, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#36-diferencias-entre-sobrecarga-sobrescritura-y-ocultación).

## Pregunta 13 · B

En Pipe and Filter cada filtro transforma un flujo de datos y lo entrega por un canal a la etapa siguiente. Los filtros se pueden sustituir por otros que respeten el mismo contrato de entrada y salida. [Bloque III, tema 4, § 9.6.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#961-principales-patrones-arquitectónicos).

## Pregunta 14 · D

Chain of Responsibility organiza los manejadores en una cadena. Cada uno decide si tramita la petición o la pasa al siguiente, de modo que el emisor puede enviar la petición sin elegir al receptor final. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 15 · C

M2 contiene las metaclases del lenguaje de modelado, como `Class`. Una clase concreta descrita en M1 es una instancia de esa metaclase. [OMG, MOF 2.5.1](https://www.omg.org/spec/MOF/2.5.1) · [Bloque III, tema 4, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#53-metamodelado-y-niveles-de-abstracción).

## Pregunta 16 · C

Information Expert asigna una responsabilidad al objeto que dispone de la información necesaria. El pedido reúne sus líneas y puede obtener de ellas los importes que debe sumar. [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 17 · A

XML Metadata Interchange (XMI) permite serializar e intercambiar modelos que se ajustan a metamodelos definidos en MOF. El intercambio requiere que emisor y receptor utilicen un metamodelo compatible. [OMG, XMI 2.5.1](https://www.omg.org/spec/XMI/2.5.1) · [Bloque III, tema 4, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#53-metamodelado-y-niveles-de-abstracción) · [Bloque III, tema 4, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#55-mda-e-intercambio-de-modelos).

## Pregunta 18 · A

Observer permite que las vistas se suscriban a las notificaciones del modelo. El modelo notifica los cambios mediante el contrato de observación y puede desconocer los tipos concretos de las vistas. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#942-observer).

## Pregunta 19 · D

Template Method fija en la clase base el orden general del algoritmo. Las subclases implementan o redefinen los pasos previstos sin decidir la secuencia completa. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#943-state-y-template-method).

## Pregunta 20 · A

MÉTRICA v3 identifica DSI 4 como la actividad «Diseño de clases». En ella se detallan las clases y sus relaciones para preparar la implementación. [MÉTRICA v3, diseño de clases](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3A7f366cd1-6759-42d9-9e0b-31edce0256d9/METRICA_V3_Diseno_del_Sistema_de_Informacion.pdf#page=24) · [Bloque III, tema 4, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#14-diseño-de-clases-en-métrica-versión-3).

## Pregunta 21 · C

La referencia `Documento` proporciona acceso a un contrato común. El subtipo real del objeto determina qué implementación de un método sobrescribible se ejecuta. [Bloque III, tema 4, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#12-abstracción-encapsulación-herencia-y-polimorfismo) · [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos).

## Pregunta 22 · D

Una máquina de estados representa el ciclo de vida mediante estados y transiciones. Los eventos disparan las transiciones y las guardas determinan si pueden efectuarse. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#73-máquinas-de-estados).

## Pregunta 23 · C

Adapter presenta al cliente el contrato esperado y traduce las operaciones a las de la clase heredada. Así se puede reutilizar esa clase aunque su interfaz sea incompatible. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.3.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#931-adapter).

## Pregunta 24 · D

Facade ofrece un punto de entrada sencillo a las operaciones de un subsistema y coordina las llamadas a sus módulos. El cliente necesita conocer menos detalles de ese subsistema. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.3.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#933-decorator-proxy-y-facade).

## Pregunta 25 · B

El patrón GRASP Polymorphism asigna cada variante del comportamiento al tipo que la implementa. La llamada se realiza a través de un contrato común. [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 26 · A

El diagrama de comunicación resalta los enlaces entre los participantes. La numeración de sus mensajes permite reconstruir el orden de la interacción. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#72-diagramas-de-secuencia) · [Bloque III, tema 4, § 7.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#75-otros-diagramas-de-interacción).

## Pregunta 27 · A

MVC utiliza un controlador; MVP emplea un presentador que coordina la vista y el modelo, y MVVM expone propiedades y comandos enlazados a la vista. Ninguno pertenece al catálogo GoF. [Bloque III, tema 4, § 9.6.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#961-principales-patrones-arquitectónicos).

## Pregunta 28 · B

El Proxy ofrece al cliente un sustituto que representa al servicio remoto. Puede comprobar el acceso o gestionar la comunicación antes de delegar la operación. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.3.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#933-decorator-proxy-y-facade).

## Pregunta 29 · C

`«extend»` apunta desde el caso que aporta el comportamiento hacia el caso base. En el ejemplo, «Solicitar justificante» añade su comportamiento solo cuando se cumplen las condiciones de la extensión. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#71-casos-de-uso).

## Pregunta 30 · D

Protected Variations identifica un punto de cambio previsible y lo encapsula tras una interfaz estable. El resto del sistema depende de ese contrato. [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 31 · A

El polimorfismo paramétrico define operaciones o tipos usando parámetros de tipo. Un genérico Java o una plantilla C++ se puede reutilizar con distintos tipos compatibles. [Bloque III, tema 4, § 3.7](../../bloque-03-desarrollo-de-sistemas/tema-04.md#37-conversiones-de-referencia-y-otras-formas-de-polimorfismo).

## Pregunta 32 · C

El acoplamiento mide cuánto depende un elemento de otros. Si un módulo conoce muchos detalles de otro, los cambios en este último se propagan con más facilidad. [Bloque III, tema 4, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#41-cohesión-acoplamiento-y-delegación).

## Pregunta 33 · B

OMG publicó OCL 2.4 en febrero de 2014. La especificación define un lenguaje para expresar restricciones y otras expresiones sobre modelos. [OMG, OCL 2.4](https://www.omg.org/spec/OCL/2.4) · [Bloque III, tema 4, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#54-extensibilidad-y-restricciones-perfiles-estereotipos-y-ocl).

## Pregunta 34 · C

Hay inyección de dependencias cuando el repositorio se entrega al servicio desde fuera. Recibirlo como parámetro del constructor permite usar el mismo servicio con distintas implementaciones. [Bloque III, tema 4, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#43-composición-frente-a-herencia-e-inyección-de-dependencias).

## Pregunta 35 · D

El catálogo de OMG sitúa la publicación de UML 2.5.1 en diciembre de 2017. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#51-definición-y-alcance).

## Pregunta 36 · D

Un diagrama de actividades puede dividir un flujo en ramas concurrentes mediante un nodo `fork`. El nodo `join` sincroniza las ramas antes de continuar. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#74-diagramas-de-actividades).

## Pregunta 37 · D

La estructura compuesta describe cómo colaboran las partes internas de un clasificador. Sus puertos y conectores muestran los puntos por los que interactúan. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#84-estructura-compuesta-y-perfiles).

## Pregunta 38 · C

La abstracción selecciona las características necesarias para el propósito del modelo. Para gestionar préstamos importan el ejemplar, el prestatario y el plazo de devolución. [Bloque III, tema 4, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#12-abstracción-encapsulación-herencia-y-polimorfismo).

## Pregunta 39 · A

Un diagrama de paquetes organiza elementos en grupos que funcionan como espacios de nombres. También puede mostrar dependencias e importaciones entre dichos grupos. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#82-componentes-y-paquetes).

## Pregunta 40 · B

Command encapsula la petición en un objeto que conserva la acción y los datos necesarios. Al poner ese objeto en una cola, la aplicación puede ejecutar la petición más tarde. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 41 · B

Prototype construye una nueva instancia copiando un ejemplar configurado. El contrato de copia determina qué partes se duplican y cuáles se comparten. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.2.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#922-abstract-factory-builder-y-prototype).

## Pregunta 42 · D

En Java un método estático de la subclase puede ocultar un método estático compatible de la superclase. El método aplicable se selecciona según el tipo conocido en compilación. [JLS 17, clases](https://docs.oracle.com/javase/specs/jls/se17/html/jls-8.html) · [Bloque III, tema 4, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#36-diferencias-entre-sobrecarga-sobrescritura-y-ocultación).

## Pregunta 43 · B

La sobrecarga ofrece métodos del mismo nombre con firmas distintas. La sobrescritura proporciona en una subclase una implementación compatible de un método de instancia heredado. [JLS 17, clases](https://docs.oracle.com/javase/specs/jls/se17/html/jls-8.html) · [Bloque III, tema 4, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#34-sobrecarga-overloading) · [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos).

## Pregunta 44 · B

`alt` representa alternativas de ejecución en una interacción. Las guardas de los operandos hacen explícitas las condiciones bajo las que se ejecuta cada rama. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#72-diagramas-de-secuencia).

## Pregunta 45 · D

El principio de segregación de interfaces (ISP) pide contratos ajustados a lo que necesita cada cliente. Separar lectura y escritura permite que el cliente de consulta dependa únicamente de la primera. [Bloque III, tema 4, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#42-principios-solid).

## Pregunta 46 · D

El contrato de `hashCode` exige que dos objetos iguales según `equals` devuelvan el mismo código hash. Dos objetos distintos pueden tener el mismo código. [Java SE 17, Object](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/Object.html) · [Bloque III, tema 4, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#21-clase-objeto-instancia-y-referencia) · [Bloque III, tema 4, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#24-encapsulación-visibilidad-e-invariantes).

## Pregunta 47 · C

La visión general de interacción organiza un flujo de recorridos entre interacciones. Utiliza nodos de control de actividad y puede hacer referencia a interacciones descritas por separado. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#75-otros-diagramas-de-interacción).

## Pregunta 48 · C

M1 contiene el modelo del sistema, incluidas sus clases concretas como elementos del modelo. Las metaclases que definen qué es una clase pertenecen a M2. [Bloque III, tema 4, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#53-metamodelado-y-niveles-de-abstracción).

## Pregunta 49 · C

El diagrama de clases muestra la estructura estática mediante clasificadores, sus atributos y operaciones, y relaciones como asociación y generalización. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#52-clasificación-de-los-diagramas-uml) · [Bloque III, tema 4, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#61-compartimentos-y-sintaxis-de-miembros).

## Pregunta 50 · B

UML se formó a partir de los enfoques de Booch, OMT de Rumbaugh y OOSE de Jacobson. Unificó su vocabulario y sus notaciones de modelado. [OMG, origen de UML](https://www.omg.org/uml/why-uml-is-important.htm) · [Bloque III, tema 4, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#51-definición-y-alcance).

## Pregunta 51 · A

Flyweight comparte entre muchos objetos el estado intrínseco que tienen en común. El contexto proporciona el estado que varía en cada uso, lo que reduce la memoria ocupada. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.3.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#934-bridge-y-flyweight).

## Pregunta 52 · A

En Model Driven Architecture, un PIM describe el sistema con independencia de una plataforma concreta. Un PSM incorpora decisiones y detalles de la plataforma elegida. [OMG, Model Driven Architecture](https://www.omg.org/mda/) · [Bloque III, tema 4, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#55-mda-e-intercambio-de-modelos).

## Pregunta 53 · C

Front Controller recibe las peticiones de presentación en un punto común. Allí aplica el procesamiento compartido y deriva cada petición al manejador adecuado. [Oracle, catálogo de patrones J2EE](https://www.oracle.com/java/technologies/design-patterns-catalog.html) · [Bloque III, tema 4, § 9.6.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#962-patrones-de-aplicaciones-empresariales).

## Pregunta 54 · B

Un God Object o Blob concentra responsabilidades que deberían colaborar desde elementos distintos. Mezclar persistencia, permisos, informes y presentación hace que la clase cambie por motivos muy diferentes. [Bloque III, tema 4, § 4.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#46-antipatrones).

## Pregunta 55 · D

El Controller de GRASP recibe eventos del sistema y coordina la operación del caso de uso. La interfaz gráfica puede limitarse a capturar y enviar las acciones del usuario. [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 56 · B

La clasificación habitual de UML 2.5.1 comprende siete diagramas estructurales y siete de comportamiento. Cuatro de estos últimos son diagramas de interacción. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#52-clasificación-de-los-diagramas-uml).

## Pregunta 57 · C

Un constructor de Java lleva el nombre simple de su clase y se declara sin tipo de retorno. Su ejecución inicializa la instancia creada. [JLS 17, clases](https://docs.oracle.com/javase/specs/jls/se17/html/jls-8.html) · [Bloque III, tema 4, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#23-constructores-ciclo-de-vida-y-miembros-de-clase).

## Pregunta 58 · C

La identidad distingue al objeto de otros, su estado recoge los valores actuales y su comportamiento describe las operaciones que puede realizar. [Bloque III, tema 4, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#21-clase-objeto-instancia-y-referencia).

## Pregunta 59 · D

Iterator proporciona una interfaz para recorrer elementos sin depender de cómo se almacenan. La colección puede usar un array o una lista enlazada y exponer el mismo contrato de iteración. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 60 · C

Low Coupling orienta el reparto de responsabilidades para reducir dependencias innecesarias. Así, cambiar un elemento afecta a menos colaboradores. [Bloque III, tema 4, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#41-cohesión-acoplamiento-y-delegación) · [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 61 · A

La agregación compartida lleva un rombo hueco en el extremo del agregado. Las partes del ejemplo son recursos que conservan su existencia por separado. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#62-relaciones-símbolos-dirección-y-significado) · [Bloque III, tema 4, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#64-asociación-agregación-y-composición).

## Pregunta 62 · D

High Cohesion concentra en un elemento responsabilidades estrechamente relacionadas. Esto facilita comprender su cometido y mantener la clase. [Bloque III, tema 4, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#41-cohesión-acoplamiento-y-delegación) · [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 63 · A

La encapsulación agrupa estado y comportamiento y expone operaciones con acceso controlado. Las operaciones pueden preservar invariantes al cambiar el estado. [Bloque III, tema 4, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#12-abstracción-encapsulación-herencia-y-polimorfismo) · [Bloque III, tema 4, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#24-encapsulación-visibilidad-e-invariantes).

## Pregunta 64 · C

El principio de responsabilidad única (SRP) busca una sola razón de cambio por unidad de diseño. Separar el cálculo y la presentación permite que sus respectivas reglas evolucionen de forma independiente. [Bloque III, tema 4, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#42-principios-solid).

## Pregunta 65 · D

Composite organiza hojas y elementos compuestos en un árbol y les da un contrato común. El explorador puede aplicar la misma operación a un archivo o a una carpeta. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.3.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#932-composite).

## Pregunta 66 · A

En Java `implements` introduce las interfaces que realiza una clase. La clase concreta debe proporcionar o heredar las implementaciones requeridas. [JLS 17, clases](https://docs.oracle.com/javase/specs/jls/se17/html/jls-8.html) · [Bloque III, tema 4, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#33-realización-de-interfaces).

## Pregunta 67 · C

OCL permite declarar una condición que debe cumplirse en el modelo, como un invariante sobre todas las instancias de una clase. La condición se expresa sin prescribir un algoritmo para aplicarla. [OMG, OCL 2.4](https://www.omg.org/spec/OCL/2.4) · [Bloque III, tema 4, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#54-extensibilidad-y-restricciones-perfiles-estereotipos-y-ocl).

## Pregunta 68 · C

Data Mapper traslada datos entre objetos del dominio y almacenamiento mediante un componente de mapeo. Así el objeto de dominio puede trabajar sin conocer los detalles de persistencia. [Martin Fowler, Data Mapper](https://martinfowler.com/eaaCatalog/dataMapper.html) · [Bloque III, tema 4, § 9.6.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#962-patrones-de-aplicaciones-empresariales).

## Pregunta 69 · D

Interpreter representa las reglas de una gramática mediante objetos de expresión. Cada expresión sabe interpretar la parte del lenguaje que representa en un contexto dado. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 70 · C

Java determina qué implementación de un método de instancia sobrescribible invocar a partir de la clase real del receptor. El tipo estático de la referencia sigue delimitando qué llamadas son válidas. [JLS 17, invocación de métodos](https://docs.oracle.com/javase/specs/jls/se17/html/jls-15.html#jls-15.12.4.4) · [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos) · [Bloque III, tema 4, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#36-diferencias-entre-sobrecarga-sobrescritura-y-ocultación).

## Pregunta 71 · D

Creator asigna la construcción a una clase que contiene, usa estrechamente o posee los datos para inicializar el objeto. Así se sitúa la creación cerca de quien ya tiene la información necesaria. [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 72 · C

El diagrama de secuencia muestra los mensajes sobre las líneas de vida de cliente, servicio y repositorio. Su disposición permite seguir el orden de la interacción. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#72-diagramas-de-secuencia).

## Pregunta 73 · B

Builder organiza la construcción de un producto complejo en pasos. Un mismo proceso puede producir representaciones distintas al utilizar constructores diferentes. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.2.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#922-abstract-factory-builder-y-prototype).

## Pregunta 74 · A

Bridge enlaza una jerarquía de abstracciones con una jerarquía de implementaciones mediante composición. Cada una puede crecer sin crear una subclase por cada combinación. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.3.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#934-bridge-y-flyweight).

## Pregunta 75 · A

La cohesión mide cuánto contribuyen las responsabilidades de un mismo módulo a una finalidad común. Un módulo cohesivo agrupa operaciones con un propósito relacionado. [Bloque III, tema 4, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#41-cohesión-acoplamiento-y-delegación).

## Pregunta 76 · B

Strategy encapsula cada algoritmo de descuento tras una interfaz común. El servicio selecciona la estrategia adecuada y delega en ella el cálculo. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#941-strategy).

## Pregunta 77 · A

Un diagrama de casos de uso muestra qué objetivos o servicios ofrece el sistema a los actores. El actor representa un rol externo que interactúa con el sistema. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#71-casos-de-uso).

## Pregunta 78 · D

State encapsula el comportamiento asociado a cada situación interna del pedido. El pedido delega la operación en su objeto de estado actual, que puede cambiar a lo largo del ciclo de vida. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#943-state-y-template-method).

## Pregunta 79 · D

Un diagrama de componentes muestra unidades modulares y cómo se conectan por sus interfaces provistas y requeridas. Sirve para describir la organización lógica del software. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#82-componentes-y-paquetes).

## Pregunta 80 · D

La realización de interfaz utiliza línea discontinua con triángulo hueco hacia la interfaz. La clase situada en el otro extremo se compromete con el contrato de la interfaz. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#62-relaciones-símbolos-dirección-y-significado) · [Bloque III, tema 4, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#66-generalización-y-realización).

## Pregunta 81 · C

Se habla de Anemic Domain Model cuando las entidades del dominio quedan reducidas a datos y sus reglas relevantes se dispersan fuera de ellas. El problema es la pérdida de un lugar claro para el comportamiento y las invariantes. [Martin Fowler, Anemic Domain Model](https://martinfowler.com/bliki/AnemicDomainModel.html) · [Bloque III, tema 4, § 4.6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#46-antipatrones).

## Pregunta 82 · D

Decorator conserva el contrato del objeto que envuelve y añade una responsabilidad, como registrar una llamada. Varios decoradores pueden encadenarse porque todos respetan ese contrato. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.3.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#933-decorator-proxy-y-facade).

## Pregunta 83 · A

El subrayado indica un miembro de alcance de clasificador en UML. Una operación subrayada pertenece a la clase en conjunto y puede corresponder a una operación estática. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#61-compartimentos-y-sintaxis-de-miembros).

## Pregunta 84 · C

Visitor separa una operación nueva de las clases que componen la estructura. Añadir un tipo de elemento puede obligar a ampliar el contrato y las implementaciones de los visitantes. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 85 · D

Singleton controla la creación de la instancia de una clase y proporciona un punto de acceso a ella. Su garantía depende del ámbito donde se mantiene la instancia. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.2.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#923-singleton).

## Pregunta 86 · B

Una clase Java declarada `final` no admite subclases. La restricción afecta a la herencia de esa clase completa. [JLS 17, clases](https://docs.oracle.com/javase/specs/jls/se17/html/jls-8.html) · [Bloque III, tema 4, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#31-herencia-y-generalización).

## Pregunta 87 · C

Pure Fabrication introduce una clase técnica cuando repartir su responsabilidad entre las clases del dominio reduciría la cohesión o aumentaría el acoplamiento. Un servicio técnico separado puede reunir esa responsabilidad. [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 88 · A

Mediator concentra las reglas de colaboración de varios objetos. Los participantes se comunican con el mediador y pueden depender menos unos de otros directamente. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 89 · B

La composición se distingue por un rombo relleno situado en el lado del todo. Como el pedido contiene sus líneas, el rombo se sitúa junto a `Pedido`. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#62-relaciones-símbolos-dirección-y-significado) · [Bloque III, tema 4, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#64-asociación-agregación-y-composición).

## Pregunta 90 · D

`«include»` señala que un caso incorpora el comportamiento de otro. La flecha va desde «Registrar solicitud» hacia «Validar identidad», que aporta ese comportamiento. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#71-casos-de-uso).

## Pregunta 91 · B

El principio de sustitución de Liskov (LSP) exige que un subtipo conserve las garantías del contrato base. Un cliente que usa el contrato debe seguir obteniendo un comportamiento válido con ese subtipo. [Bloque III, tema 4, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#42-principios-solid).

## Pregunta 92 · A

Un diagrama de despliegue asigna artefactos a nodos y entornos de ejecución. Permite documentar en qué infraestructura se ejecuta o instala cada parte. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#83-despliegue).

## Pregunta 93 · B

El símbolo `~` designa visibilidad de paquete en UML. El miembro es visible para los elementos autorizados por ese ámbito. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#61-compartimentos-y-sintaxis-de-miembros).

## Pregunta 94 · A

UML define conceptos y notaciones para construir modelos. La elección de actividades, plazos y entregables pertenece a la metodología de desarrollo empleada. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#51-definición-y-alcance).

## Pregunta 95 · B

El principio de inversión de dependencias (DIP) pide que la política de alto nivel y los detalles de implementación dependan de contratos abstractos. Así puede cambiar un detalle sin imponer una dependencia directa a la política. [Bloque III, tema 4, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-04.md#42-principios-solid) · [Bloque III, tema 4, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#43-composición-frente-a-herencia-e-inyección-de-dependencias).

## Pregunta 96 · C

La ley de Demeter limita el conocimiento del servicio sobre la estructura interna del pedido. [Bloque III, tema 4, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-04.md#41-cohesión-acoplamiento-y-delegación).

## Pregunta 97 · B

El `0..*` junto a `Pedido` se lee como cero o más pedidos por cliente. El `1` junto a `Cliente` se lee como un cliente por pedido. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#63-asociación-y-multiplicidades).

## Pregunta 98 · D

Un diagrama de perfiles permite ver los estereotipos que define un perfil y las metaclases de UML que extienden. También puede recoger sus propiedades y restricciones. [OMG, UML 2.5.1](https://www.omg.org/spec/UML/2.5.1) · [Bloque III, tema 4, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#54-extensibilidad-y-restricciones-perfiles-estereotipos-y-ocl) · [Bloque III, tema 4, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#84-estructura-compuesta-y-perfiles).

## Pregunta 99 · D

Indirection introduce un intermediario entre elementos que de otro modo quedarían acoplados de forma directa. El intermediario recibe las llamadas y puede adaptarlas o dirigirlas al destino. [Bloque III, tema 4, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#45-principios-grasp).

## Pregunta 100 · D

Memento captura el estado que el objeto necesita recuperar más adelante. Otro componente puede custodiar esa captura sin que se expongan los detalles internos del objeto. [Gamma et al., catálogo original de patrones](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462) · [Bloque III, tema 4, § 9.4.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#944-command-iterator-y-otros-patrones).

## Pregunta 101 · A

abstract impide instanciar directamente una clase y permite declarar métodos abstractos; puede contener métodos concretos. [Bloque III, tema 4, § 3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#3-herencia-polimorfismo-y-sobrecarga) · [INAP · 2021-11-06 · pregunta 40](../../examenes/tai-l-2021.json).

## Pregunta 102 · C

Una clase Java utiliza implements para declarar las interfaces que implementa; extends expresa herencia de clase. [Bloque III, tema 4, § 3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#3-herencia-polimorfismo-y-sobrecarga) · [INAP · 2021-11-06 · pregunta 41](../../examenes/tai-l-2021.json).

## Pregunta 103 · A

Decorator incorpora responsabilidades a objetos mediante composición, sin cambiar la clase original. [Bloque III, tema 4, § 9](../../bloque-03-desarrollo-de-sistemas/tema-04.md#9-patrones-de-diseño) · [INAP · 2021-11-06 · pregunta 44](../../examenes/tai-l-2021.json).

## Pregunta 104 · C

UML incluye asociaciones, agregación, composición, generalización y dependencia; dispersión no es una relación UML. [Bloque III, tema 4, § 5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#5-uml-lenguaje-unificado-de-modelado) · [INAP · 2021-11-06 · pregunta 45](../../examenes/tai-l-2021.json).

## Pregunta 105 · B

GRASP agrupa patrones para asignar responsabilidades a objetos de forma coherente. [Bloque III, tema 4, § 4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#4-diseño-orientado-a-objetos-responsabilidades-y-calidad) · [INAP · 2023-09-17 · pregunta 44](../../examenes/tai-l-2023.json).

## Pregunta 106 · A

Un diagrama de interacción desarrolla un escenario mostrando mensajes entre participantes, por ejemplo una secuencia. [Bloque III, tema 4, § 7](../../bloque-03-desarrollo-de-sistemas/tema-04.md#7-diagramas-uml-de-comportamiento-e-interacción) · [INAP · 2023-09-17 · pregunta 46](../../examenes/tai-l-2023.json).

## Pregunta 107 · A

La generalización modela una relación es-un; una subclase hereda características del tipo general. [Bloque III, tema 4, § 3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#3-herencia-polimorfismo-y-sobrecarga) · [INAP · 2024-12-14 · pregunta 40](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · D

UML incluye diagramas estructurales y de comportamiento, por ejemplo clases, actividades y secuencias. [Bloque III, tema 4, § 5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#5-uml-lenguaje-unificado-de-modelado) · [INAP · 2024-12-14 · pregunta 41](../../examenes/tai-l-2024-a.json).

## Pregunta 109 · D

Composite representa jerarquías parte-todo y trata hojas y compuestos uniformemente; añadir responsabilidades dinámicas corresponde a Decorator. [Bloque III, tema 4, § 9](../../bloque-03-desarrollo-de-sistemas/tema-04.md#9-patrones-de-diseño) · [INAP · 2024-12-14 · pregunta 42](../../examenes/tai-l-2024-a.json).

## Pregunta 110 · B

Observer notifica a los suscriptores cuando cambia el estado del sujeto observado. [Bloque III, tema 4, § 9](../../bloque-03-desarrollo-de-sistemas/tema-04.md#9-patrones-de-diseño) · [INAP · 2026-05-23 · pregunta 45](../../examenes/tai-l-2026-a.json).

## Pregunta 111 · C

Sobrescritura redefine en la subclase un método heredado con firma compatible; sobrecarga usa distintos parámetros. [Bloque III, tema 4, § 3](../../bloque-03-desarrollo-de-sistemas/tema-04.md#3-herencia-polimorfismo-y-sobrecarga) · [INAP · 2026-05-23 · pregunta 46](../../examenes/tai-l-2026-a.json).

## Pregunta 112 · C

El acoplamiento común se da cuando varios módulos comparten datos o estado global. [Bloque III, tema 4, § 4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#4-diseño-orientado-a-objetos-responsabilidades-y-calidad) · [INAP · 2026-07-24 · pregunta 41](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 113 · A

UML usa '-' para visibilidad private, '+' para public, '#' para protected y '~' para package. [Bloque III, tema 4, § 6](../../bloque-03-desarrollo-de-sistemas/tema-04.md#6-diagramas-de-clases-uml) · [INAP · 2026-07-24 · pregunta 42](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 114 · A

DIP exige depender de abstracciones y no de detalles de implementación, tanto en módulos de alto como de bajo nivel. [Bloque III, tema 4, § 4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#4-diseño-orientado-a-objetos-responsabilidades-y-calidad) · [INAP · 2026-07-24 · pregunta 43](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 115 · B

El diagrama de secuencia UML muestra mensajes entre líneas de vida en orden temporal. [Bloque III, tema 4, § 7](../../bloque-03-desarrollo-de-sistemas/tema-04.md#7-diagramas-uml-de-comportamiento-e-interacción) · [INAP · 2026-07-24 · reserva 5](../../examenes/tai-l-2026-extraordinario.json).
