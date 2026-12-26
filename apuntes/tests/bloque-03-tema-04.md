# Test III.4. Diseño y programación orientada a objetos. Elementos y componentes software: objetos, clases, herencia, métodos, sobrecarga. Ventajas e inconvenientes. Patrones de diseño y lenguaje de modelado unificado (UML).

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Una aplicación admite varios estilos de interfaz. Cada estilo suministra botones y menús compatibles entre sí sin que el cliente conozca las clases concretas. Seleccione el patrón de creación adecuado.

- a) Facade.
- b) Abstract Factory.
- c) Factory Method como método para crear un tipo de producto.
- d) Singleton.

**2.** ¿Cómo se representa una generalización entre clases en UML?

- a) Línea continua con triángulo hueco dirigido al tipo general.
- b) Línea discontinua con triángulo hueco dirigido al tipo específico.
- c) Línea continua con flecha abierta hacia la subclase.
- d) Rombo hueco hacia la superclase.

**3.** Se quiere adaptar UML al modelado de un dominio sin sustituir el lenguaje base, añadiendo estereotipos, propiedades y restricciones. Identifique el mecanismo previsto.

- a) Caso de uso.
- b) Diagrama de despliegue.
- c) Perfil UML.
- d) Paquete Java.

**4.** Al copiar un objeto que contiene una referencia a una lista mutable se crea un nuevo objeto exterior, pero modificar la lista desde la copia también cambia la lista observada desde el original. Señale la característica que explica este comportamiento de la copia.

- a) No crea ninguna estructura nueva.
- b) Impide modificar el original mediante cualquier referencia.
- c) Duplica la estructura externa y los objetos internos alcanzables.
- d) Puede compartir objetos internos referenciados con el original.

**5.** ¿Qué principio SOLID establece que las entidades software estén abiertas a extensión y cerradas a modificación?

- a) DIP.
- b) LSP.
- c) OCP.
- d) SRP.

**6.** Para revisar un ejemplo concreto de ejecución se necesita representar dos instancias y el vínculo entre ellas en un instante, no la definición de sus clases. Indique el diagrama adecuado.

- a) Componentes.
- b) Clases.
- c) Objetos.
- d) Casos de uso.

**7.** ¿Qué diagrama de interacción representa cambios de estado o valor a lo largo del tiempo y restricciones temporales?

- a) Objetos.
- b) Temporización.
- c) Comunicación.
- d) Componentes.

**8.** ¿Qué especificación OMG proporciona una base para definir metamodelos?

- a) MOF.
- b) OCL.
- c) XMI.
- d) MDA.

**9.** ¿Qué autores se conocen como los tres amigos de UML?

- a) Grady Booch, James Rumbaugh e Ivar Jacobson.
- b) Edgar Codd, Peter Chen y Charles Bachman.
- c) Kent Beck, Martin Fowler y Robert Martin.
- d) Erich Gamma, Richard Helm y Ralph Johnson.

**10.** Una clase base declara un método de creación y cada subclase determina el producto concreto que devuelve ese método. Este diseño corresponde a:

- a) Factory Method.
- b) Abstract Factory.
- c) Builder.
- d) Prototype.

**11.** ¿Cómo se representa una interfaz provista por un componente en un diagrama UML?

- a) Un semicírculo unido al componente mediante un segmento.
- b) Un triángulo hueco unido al componente mediante un segmento.
- c) Un rombo relleno unido al componente mediante un segmento.
- d) Un círculo unido al componente mediante un segmento.

**12.** ¿Qué palabra reservada de C# indica que un método sustituye la implementación de un miembro virtual heredado?

- a) `new`.
- b) `static`.
- c) `sealed`.
- d) `override`.

**13.** Una aplicación procesa datos en etapas intercambiables. Cada etapa transforma la salida de la anterior, que recibe por un canal. Seleccione el patrón arquitectónico descrito.

- a) Master-Worker.
- b) Pipe and Filter.
- c) Blackboard.
- d) Broker.

**14.** Una petición pasa de un manejador al siguiente hasta que uno puede atenderla. El emisor no conoce al receptor final. Seleccione el patrón aplicado.

- a) Mediator.
- b) Command.
- c) Observer.
- d) Chain of Responsibility.

**15.** ¿En qué nivel del esquema clásico M0–M3 se sitúa el metamodelo UML?

- a) M1.
- b) M0.
- c) M2.
- d) M3.

**16.** Un pedido conoce sus líneas y los importes de cada una. Se le asigna la responsabilidad de calcular el total porque dispone de esa información. Indique el patrón GRASP que justifica la decisión.

- a) Creator.
- b) Indirection.
- c) Information Expert.
- d) Controller.

**17.** ¿Qué formato permite intercambiar modelos y metamodelos basados en MOF?

- a) XMI.
- b) XSD.
- c) SVG como formato de modelos.
- d) WSDL.

**18.** Varias vistas deben enterarse de que un modelo cambia, sin que el modelo tenga que conocer las clases concretas de las vistas. Seleccione el patrón adecuado.

- a) Observer.
- b) Strategy.
- c) Chain of Responsibility.
- d) Mediator.

**19.** La clase base mantiene la secuencia completa de un proceso de importación y deja que las subclases definan algunos pasos. Señale el patrón que sigue ese diseño.

- a) Interpreter.
- b) Builder.
- c) Strategy.
- d) Template Method.

**20.** ¿Qué actividad de MÉTRICA v3 corresponde al diseño de clases?

- a) DSI 4.
- b) DSI 1.
- c) DSI 9.
- d) DSI 3.

**21.** Una referencia del tipo `Documento` puede apuntar a instancias de diferentes subtipos, cada uno con su propia implementación del contrato. Identifique el mecanismo.

- a) Ocultación.
- b) Sobrecarga.
- c) Polimorfismo por subtipos.
- d) Polimorfismo paramétrico.

**22.** Un expediente pasa por estados como borrador, registrado y resuelto. Las transiciones dependen de eventos y guardas. Para documentar su ciclo de vida se usa el diagrama UML de:

- a) Paquetes.
- b) Casos de uso.
- c) Componentes.
- d) Máquina de estados.

**23.** El cliente espera una interfaz que una clase heredada no expone. Se necesita envolverla y traducir sus llamadas a la interfaz requerida. El patrón adecuado es:

- a) Proxy.
- b) Decorator.
- c) Adapter.
- d) Facade.

**24.** Una biblioteca contiene varios módulos y se quiere ofrecer un único acceso simplificado a sus operaciones más habituales. Señale el patrón que encaja con este objetivo.

- a) Composite.
- b) Adapter.
- c) Bridge.
- d) Facade.

**25.** Un método tiene una variante distinta para cada subtipo. Para eliminar una cadena de condicionales que comprueban el tipo concreto, se asigna a cada subtipo su propia realización de la operación. Identifique el patrón GRASP aplicado.

- a) Pure Fabrication.
- b) Polymorphism.
- c) Controller.
- d) Creator.

**26.** En un diagrama de interacción se quiere resaltar los vínculos entre participantes e indicar el orden de los mensajes mediante números. Identifique el tipo de diagrama UML.

- a) Comunicación.
- b) Temporización.
- c) Casos de uso.
- d) Actividades.

**27.** Tres interfaces de una aplicación de gestión organizan su lógica de presentación de distinta forma: la primera asigna al controlador la gestión de las peticiones; la segunda delega las acciones en un presentador que actualiza una vista pasiva; la tercera enlaza los controles a propiedades y comandos de un modelo de vista. Indique, respectivamente, los patrones empleados.

- a) MVC, MVP y MVVM.
- b) MVC, MVVM y MVP.
- c) MVP, MVC y MVVM.
- d) MVVM, MVP y MVC.

**28.** Un objeto local se presenta como sustituto de un servicio remoto y controla el acceso antes de delegar la llamada. Esta solución aplica:

- a) Decorator.
- b) Proxy.
- c) Adapter.
- d) Facade.

**29.** En UML, «Solicitar justificante» añade un comportamiento condicional a «Presentar solicitud». La relación parte del caso que añade el comportamiento y apunta al caso base. Señale su etiqueta.

- a) «realize».
- b) «import».
- c) «extend».
- d) «include».

**30.** Un módulo necesita utilizar servicios cuyo proveedor concreto puede variar. Se define una interfaz estable que evita que sus clientes dependan de cambios de implementación. Identifique el patrón GRASP que se aplica.

- a) High Cohesion.
- b) Controller.
- c) Creator.
- d) Protected Variations.

**31.** ¿Qué tipo de polimorfismo se asocia a los genéricos de Java y las plantillas de C++?

- a) Paramétrico.
- b) Por coerción.
- c) Por sobrecarga.
- d) Por subtipos.

**32.** ¿Qué propiedad mide el grado de dependencia entre módulos o componentes?

- a) Generalización.
- b) Atomicidad.
- c) Acoplamiento.
- d) Cohesión.

**33.** ¿Qué versión de Object Constraint Language publicó OMG en febrero de 2014?

- a) 1.0.
- b) 2.4.
- c) 2.5.1.
- d) 3.0.

**34.** En vez de crear el repositorio dentro de un servicio, se lo proporciona desde fuera mediante el constructor. Indique la técnica aplicada.

- a) Sobrecarga estática.
- b) Herencia múltiple.
- c) Inyección de dependencias.
- d) Reflexión.

**35.** ¿Qué versión de UML publicó OMG en diciembre de 2017?

- a) 2.4.1.
- b) 1.5.
- c) 2.0.
- d) 2.5.1.

**36.** El flujo de un trámite divide la ejecución en dos ramas que avanzan en paralelo y vuelven a unirse. Para representarlo en UML mediante `fork` y `join` se usa el diagrama de:

- a) Secuencia.
- b) Objetos.
- c) Máquina de estados.
- d) Actividades.

**37.** El diseño de un clasificador requiere mostrar sus partes internas, sus puertos y las conexiones que permiten colaborar a las partes. Seleccione la vista UML apropiada.

- a) Casos de uso.
- b) Objetos.
- c) Temporización.
- d) Estructura compuesta.

**38.** Un modelo de préstamo representa quién se lleva el ejemplar y cuándo debe devolverlo, pero no su color ni su peso. ¿Qué principio explica esa selección de información?

- a) Herencia.
- b) Encapsulación.
- c) Abstracción.
- d) Acoplamiento.

**39.** Para organizar el modelo se necesita agrupar elementos en espacios de nombres y mostrar dependencias entre los grupos. Indique el tipo de diagrama.

- a) Paquetes.
- b) Objetos.
- c) Temporización.
- d) Comunicación.

**40.** En una aplicación, la petición del usuario se conserva como un objeto en una cola para poder ejecutarla más tarde. El patrón aplicado es:

- a) Strategy.
- b) Command.
- c) Memento.
- d) State.

**41.** Una aplicación crea nuevos documentos tomando como punto de partida una instancia ya configurada y copiándola, en lugar de volver a inicializar todos sus datos. Es una aplicación del patrón:

- a) Adapter.
- b) Prototype.
- c) Factory Method.
- d) Singleton.

**42.** ¿Qué nombre recibe la redefinición de un método estático de una superclase mediante otro método estático con firma compatible en Java?

- a) Sobrecarga de constructores.
- b) Sobrescritura dinámica.
- c) Polimorfismo paramétrico.
- d) Ocultación (hiding).

**43.** ¿Qué diferencia existe entre sobrecarga y sobrescritura de métodos en Java?

- a) Cambiar el tipo de retorno permite distinguir ambos casos sin atender a los parámetros.
- b) La sobrecarga utiliza firmas distintas; la sobrescritura redefine un método de instancia heredado compatible.
- c) La sobrecarga exige herencia y la sobrescritura no.
- d) La sobrescritura consiste en volver a declarar el constructor de la superclase.

**44.** En un diagrama de secuencia UML, un mensaje conduce a dos ramas mutuamente alternativas, cada una con una condición. Indique el operador del fragmento combinado.

- a) `par`.
- b) `alt`.
- c) `opt`.
- d) `loop`.

**45.** Un cliente que solo consulta datos recibe una interfaz que le obliga a depender también de métodos de escritura. Separar esas operaciones en contratos más específicos aplica el principio:

- a) LSP.
- b) SRP.
- c) OCP.
- d) ISP.

**46.** Dos objetos Java distintos resultan iguales según `equals`. Para que puedan utilizarse coherentemente como claves de una colección basada en dispersión, indique el método cuyo resultado también debe respetar ese contrato de igualdad.

- a) `compareTo`.
- b) `toString`.
- c) `getClass`.
- d) `hashCode`.

**47.** ¿Qué diagrama UML combina nodos de control de actividad con referencias a interacciones completas?

- a) Estructura compuesta.
- b) Máquina de estados.
- c) Visión general de interacción.
- d) Perfiles.

**48.** ¿En qué nivel M0–M3 se sitúan las clases que componen un modelo UML de un sistema concreto?

- a) M2.
- b) M0.
- c) M1.
- d) M3.

**49.** ¿Qué diagrama UML representa clasificadores, atributos, operaciones y relaciones estáticas?

- a) Objetos.
- b) Actividades.
- c) Clases.
- d) Secuencia.

**50.** ¿Qué métodos confluyeron principalmente en la creación de UML?

- a) SSADM, DSDM y RAD.
- b) Booch, OMT y OOSE.
- c) IDEF0, DFD y Chen.
- d) Scrum, Kanban y XP.

**51.** Una aplicación dibuja miles de símbolos. Conserva una única representación compartida de los atributos comunes de cada símbolo y mantiene las coordenadas particulares fuera de ella. Seleccione el patrón de diseño aplicado.

- a) Flyweight.
- b) Singleton.
- c) Prototype.
- d) Memento.

**52.** En MDA, ¿qué pareja identifica los modelos independientes y específicos de plataforma, respectivamente?

- a) PIM y PSM.
- b) CIM y MOF.
- c) PSM y PIM.
- d) XMI y OCL.

**53.** ¿Qué patrón empresarial centraliza la recepción y distribución de peticiones de presentación?

- a) Composite View.
- b) Active Record.
- c) Front Controller.
- d) Data Mapper.

**54.** Una sola clase gestiona persistencia, permisos, emisión de informes y la interfaz de usuario. Seleccione el antipatrón que describe esa acumulación de responsabilidades.

- a) Facade.
- b) God Object o Blob.
- c) Data Mapper.
- d) Information Expert.

**55.** Se quiere situar fuera de la interfaz gráfica la recepción de eventos del sistema y la coordinación del caso de uso. Indique el patrón GRASP correspondiente.

- a) Information Expert.
- b) High Cohesion.
- c) Creator.
- d) Controller.

**56.** ¿Cómo se distribuyen los tipos de diagramas de UML 2.5.1 en las dos familias principales?

- a) 9 estructurales y 5 de comportamiento.
- b) 7 estructurales y 7 de comportamiento.
- c) 5 estructurales y 9 de comportamiento.
- d) 6 estructurales y 8 de comportamiento.

**57.** ¿Qué característica tienen los constructores de Java SE 17?

- a) Son de acceso público por su condición de constructores.
- b) Declaran `void` como tipo de retorno.
- c) Tienen el nombre de la clase y carecen de tipo de retorno declarado.
- d) Se heredan como los métodos de instancia.

**58.** ¿Qué tríada caracteriza a un objeto en el modelo orientado a objetos?

- a) Identidad, cardinalidad y dominio.
- b) Estado, compilación y enlace.
- c) Identidad, estado y comportamiento.
- d) Clase, paquete y biblioteca.

**59.** Un cliente debe recorrer una colección sin conocer si internamente se representa con un array o con una lista enlazada. Seleccione el patrón que separa ambas cosas.

- a) Composite.
- b) Proxy.
- c) Flyweight.
- d) Iterator.

**60.** Al reorganizar las responsabilidades de varios módulos se reduce el número de colaboradores que cada objeto necesita conocer, de modo que un cambio en uno de ellos afecta a menos objetos. Identifique el criterio GRASP que se busca principalmente.

- a) Creator.
- b) Information Expert.
- c) Low Coupling.
- d) High Cohesion.

**61.** En un diagrama de clases, un equipo agrupa recursos que conservan su existencia por separado. Identifique la notación UML para representar esa agregación compartida.

- a) Rombo hueco en el extremo del agregado.
- b) Rombo relleno en el extremo de la parte.
- c) Triángulo relleno hacia el agregado.
- d) Flecha discontinua hacia la parte.

**62.** ¿Qué patrón GRASP concentra responsabilidades relacionadas para mantener clases manejables?

- a) Indirection.
- b) Protected Variations.
- c) Low Coupling.
- d) High Cohesion.

**63.** ¿Qué principio reúne estado y comportamiento y controla el acceso a la representación interna?

- a) Encapsulación.
- b) Polimorfismo.
- c) Sobrecarga.
- d) Generalización.

**64.** Una clase calcula importes de facturación y decide cómo se presentan los informes. Se separan la facturación y la presentación para que cada clase tenga una sola razón de cambio. Identifique el principio SOLID aplicado.

- a) LSP.
- b) ISP.
- c) SRP.
- d) OCP.

**65.** Un explorador representa archivos y carpetas en un árbol y ofrece la misma operación para ambos tipos de elemento. Indique el patrón que permite tratarlos uniformemente.

- a) Chain of Responsibility.
- b) Decorator.
- c) Flyweight.
- d) Composite.

**66.** ¿Qué palabra reservada de Java SE 17 introduce las interfaces realizadas por una clase?

- a) `implements`.
- b) `inherits`.
- c) `interface`.
- d) `extends`.

**67.** Se quiere expresar un invariante sobre los elementos de un modelo UML sin convertirlo en código de implementación. Señale el lenguaje declarativo de OMG adecuado.

- a) SQL/PSM.
- b) BPMN.
- c) OCL.
- d) XMI.

**68.** Se quiere persistir objetos de dominio ordinarios sin añadirles conocimiento del esquema de base de datos. Un componente separado traduce sus atributos a las estructuras de almacenamiento. Identifique el patrón de persistencia.

- a) Front Controller.
- b) Active Record.
- c) Data Mapper.
- d) DTO.

**69.** ¿Qué patrón representa reglas de una gramática para interpretar expresiones de un lenguaje?

- a) Iterator.
- b) Template Method.
- c) Visitor.
- d) Interpreter.

**70.** ¿Qué característica presenta el enlace dinámico en Java para métodos de instancia sobrescribibles?

- a) El compilador fija la implementación a partir del tipo de la referencia.
- b) Se aplica a la invocación de métodos estáticos.
- c) La implementación se selecciona según el tipo real del receptor.
- d) La implementación se selecciona según el tipo declarado de la referencia.

**71.** ¿Qué patrón GRASP orienta la asignación de la creación de objetos a quienes los contienen, utilizan estrechamente o poseen sus datos de inicialización?

- a) Polymorphism.
- b) Pure Fabrication.
- c) Protected Variations.
- d) Creator.

**72.** Para documentar una operación se necesita mostrar el orden de los mensajes entre las líneas de vida del cliente, el servicio y el repositorio. Seleccione el diagrama UML.

- a) Clases.
- b) Paquetes.
- c) Secuencia.
- d) Despliegue.

**73.** ¿Qué patrón separa la construcción por etapas de un objeto complejo de su representación?

- a) Bridge.
- b) Builder.
- c) Composite.
- d) Prototype.

**74.** ¿Qué patrón separa una abstracción de su implementación de modo que ambas puedan variar independientemente?

- a) Bridge.
- b) Prototype.
- c) Composite.
- d) Adapter.

**75.** ¿Qué propiedad describe el grado de relación entre las responsabilidades internas de un módulo?

- a) Cohesión.
- b) Herencia.
- c) Acoplamiento.
- d) Navegabilidad.

**76.** Un servicio de cálculo permite intercambiar algoritmos de descuento, todos expuestos mediante el mismo contrato. El patrón de comportamiento adecuado es:

- a) State.
- b) Strategy.
- c) Decorator.
- d) Factory Method.

**77.** ¿Qué diagrama UML representa capacidades observables del sistema desde la perspectiva de roles externos?

- a) Casos de uso.
- b) Despliegue.
- c) Clases.
- d) Paquetes.

**78.** Un pedido responde de manera distinta al mismo mensaje cuando está pendiente, enviado o cerrado. Si se encapsula cada comportamiento en un objeto que representa la situación interna, ¿qué patrón se aplica?

- a) Visitor.
- b) Template Method.
- c) Strategy.
- d) State.

**79.** ¿Qué diagrama muestra unidades modulares de software e interfaces provistas y requeridas?

- a) Secuencia.
- b) Máquina de estados.
- c) Actividades.
- d) Componentes.

**80.** ¿Cómo se representa normalmente la realización de una interfaz por una clase en UML?

- a) Línea continua con rombo lleno hacia la interfaz.
- b) Línea discontinua con rombo hueco hacia la interfaz.
- c) Línea continua con triángulo hueco hacia la clase realizadora.
- d) Línea discontinua con triángulo hueco hacia la interfaz.

**81.** ¿Qué antipatrón describe un modelo de dominio con comportamiento relevante que se reduce a almacenar datos y desplaza sus reglas indiscriminadamente a servicios?

- a) Domain Model.
- b) Value Object.
- c) Anemic Domain Model.
- d) Active Record.

**82.** Se añade registro a un objeto envolviéndolo con otro que conserva su interfaz, sin cambiar la clase original. Se quiere poder encadenar nuevas responsabilidades de la misma manera. Indique el patrón.

- a) Proxy.
- b) Facade.
- c) Adapter.
- d) Decorator.

**83.** En un diagrama de clases UML, ¿qué significa que el nombre de una operación aparezca subrayado?

- a) Que la operación pertenece a la clase y no a una instancia.
- b) Que la operación tiene visibilidad privada.
- c) Que la operación tiene visibilidad de paquete.
- d) Que la operación es abstracta.

**84.** ¿Qué patrón permite añadir operaciones sobre una estructura de elementos sin modificar sus clases, aunque añadir nuevos tipos pueda exigir cambios en los visitantes?

- a) Composite.
- b) Iterator.
- c) Visitor.
- d) Decorator.

**85.** ¿Qué patrón controla la existencia de una única instancia de una clase y proporciona un punto de acceso a ella?

- a) Flyweight.
- b) Mediator.
- c) Builder.
- d) Singleton.

**86.** ¿Qué palabra reservada de Java impide que una clase pueda ser extendida?

- a) `static`.
- b) `final`.
- c) `private`.
- d) `abstract`.

**87.** ¿Qué patrón GRASP introduce una clase técnica sin equivalente directo en el dominio para mejorar el diseño?

- a) Creator.
- b) Information Expert.
- c) Pure Fabrication.
- d) Polymorphism.

**88.** ¿Qué patrón concentra la coordinación de interacciones entre objetos para reducir sus dependencias directas?

- a) Mediator.
- b) Command.
- c) Visitor.
- d) Observer.

**89.** En un diagrama de clases, la asociación entre un pedido y sus líneas es una composición. Señale cómo se dibuja el extremo correspondiente al todo.

- a) Rombo hueco en el extremo del todo.
- b) Rombo relleno en el extremo del todo.
- c) Triángulo hueco hacia la parte.
- d) Línea discontinua con flecha hacia el todo.

**90.** En un diagrama de casos de uso, «Registrar solicitud» siempre incorpora el comportamiento de «Validar identidad». La relación parte del primero y apunta al caso incorporado. Identifique la etiqueta.

- a) «extend».
- b) «access».
- c) «import».
- d) «include».

**91.** ¿Qué principio SOLID se asocia a la sustitución de objetos de un supertipo por objetos de sus subtipos sin quebrantar el contrato?

- a) ISP.
- b) LSP.
- c) DIP.
- d) OCP.

**92.** Se quiere mostrar en qué nodos y entornos de ejecución se instalan los artefactos de una aplicación. Para ello se utiliza el diagrama de:

- a) Despliegue.
- b) Paquetes.
- c) Comunicación.
- d) Actividades.

**93.** ¿Qué símbolo UML representa visibilidad de paquete?

- a) `-`.
- b) `~`.
- c) `+`.
- d) `#`.

**94.** ¿Qué afirmación describe correctamente UML?

- a) Es un lenguaje de modelado, no una metodología de desarrollo.
- b) Es una metodología que obliga a utilizar RUP.
- c) Es un estándar exclusivo de Java.
- d) Es un lenguaje de programación ejecutable de propósito general.

**95.** En diseño estructurado, un módulo entrega a otro una estructura con todos los datos de un pedido, aunque el receptor solo necesita su identificador. ¿Qué modalidad de acoplamiento describe este caso?

- a) Acoplamiento de control.
- b) Acoplamiento de marca (stamp).
- c) Acoplamiento de datos.
- d) Acoplamiento común.

**96.** Un servicio sustituye `pedido.getCliente().getDireccion().getLocalidad()` por `pedido.localidadEntrega()`. ¿Qué principio motiva directamente el cambio?

- a) Sustitución de Liskov.
- b) Abierto/cerrado.
- c) Ley de Demeter.
- d) Segregación de interfaces.

**97.** En el siguiente diagrama de clases, ¿qué permite la asociación entre `Cliente` y `Pedido`?

```text
Cliente  1 ───────────────── 0..*  Pedido
```

- a) Cada cliente debe tener al menos un pedido, y cada pedido pertenece exactamente a un cliente.
- b) Un cliente puede no tener pedidos o tener varios, y cada pedido pertenece exactamente a un cliente.
- c) Un cliente puede no tener pedidos o tener varios, y un pedido puede existir sin cliente.
- d) Cada cliente tiene exactamente un pedido y cada pedido puede pertenecer a varios clientes.

**98.** ¿Qué diagrama muestra estereotipos y extensiones de metaclases UML?

- a) Clases.
- b) Despliegue.
- c) Actividades.
- d) Perfiles.

**99.** ¿Qué patrón GRASP introduce un elemento intermediario para evitar una dependencia directa?

- a) High Cohesion.
- b) Information Expert.
- c) Creator.
- d) Indirection.

**100.** Un editor necesita guardar el estado de un documento y restaurarlo más adelante sin exponer indebidamente su representación interna. Seleccione el patrón previsto.

- a) State.
- b) Command.
- c) Prototype.
- d) Memento.

**101.** En Java, una clase declarada como 'abstract':

- a) Puede no estar implementada o estarlo de manera incompleta.
- b) Puede ser instanciada.
- c) No puede ser extendida por subclases.
- d) No existe el modificador abstract en Java.

**102.** En la declaración de una clase en java, ¿mediante qué cláusula es posible definir un listado de uno o varios interfaces para la clase en cuestión?

- a) Mediante la cláusula 'interfaces'.
- b) Mediante la cláusula 'declares'.
- c) Mediante la cláusula 'implements'.
- d) En Java no es posible declarar una clase con más de un interface.

**103.** Respecto a los patrones de diseño GoF (Gang of Four), indique cuál de las siguientes definiciones se corresponde con el patrón Decorator:

- a) Proporciona el poder agregar una nueva funcionalidad a un objeto dinámicamente.
- b) Proporciona una interfaz unificada para un conjunto de interfaces de un subsistema.
- c) Proporciona un sustituto o representante de otro objeto para controlar el acceso a éste.
- d) Proporciona un modo de acceder secuencialmente a los elementos de un objeto agregado sin exponer su representación interna.

**104.** Cuál de las siguientes afirmaciones NO se corresponde con el lenguaje UML:

- a) Una clase se representa mediante un rectángulo con tres secciones, la superior contiene el identificador o nombre de la clase, la central contiene los atributos, y la inferior, las operaciones o métodos que tienen asociados.
- b) Las asociaciones son los elementos que representan las relaciones que existen entre los elementos estructurales que se utilizan en los modelos.
- c) Un tipo de asociación entre elementos estructurales es la dispersión.
- d) La agregación es un tipo de asociación entre elementos estructurales que representa una clase que es parte de otra.

**105.** ¿Cuál de los siguientes términos hace referencia a patrones generales de software para asignación de responsabilidades en el diseño orientado a objetos?

- a) OOD
- b) GRASP
- c) Booch
- d) Fan-In & Fan-Out

**106.** Según METRICA v3, ¿cuál es diagrama que describe en detalle un determinado escenario de un caso de uso?

- a) Diagrama de Interacción.
- b) Diagrama de representación.
- c) Diagrama de flujo de datos.
- d) Diagrama de casos de uso.

**107.** En diseño y programación orientada a objetos, una relación de generalización entre clases:

- a) Implica que la subclase hereda las propiedades, el comportamiento y las relaciones de la superclase, a la vez que puede añadir sus propias propiedades, relaciones y comportamiento.
- b) Describe un conjunto de enlaces, que definen las interconexiones semánticas entre las instancias de las clases que participan en la relación.
- c) Asume una subordinación conceptual del tipo “todo/parte”, o bien “tiene un”.
- d) Se representa mediante una línea discontinua que une la superclase y subclase con un rectángulo al lado de la superclase.

**108.** Señale la respuesta INCORRECTA respecto al Lenguaje de Modelado Unificado (UML):

- a) Es un lenguaje basado en diagramas para la especificación, visualización, construcción y documentación de cualquier sistema software.
- b) Es independiente de las metodologías de análisis y diseño y de los lenguajes de programación que se utilicen en la construcción del software.
- c) Se basa en el paradigma de la orientación a objetos.
- d) Muestra únicamente el modelado estático de un sistema software, que puede utilizarse en las diferentes fases de su ciclo de desarrollo.

**109.** Señale la respuesta INCORRECTA. El patrón de diseño “Composite”:

- a) Es un patrón de diseño estructural que permite componer objetos en estructuras de árbol.
- b) Sirve para construir objetos complejos a partir de otros más simples y similares entre sí.
- c) Simplifica el tratamiento de los objetos creados que, al poseer de una interfaz común, se tratan todos de la misma manera.
- d) Se recomienda su uso cuando se quiere añadir responsabilidades a objetos concretos de manera dinámica y transparente y sin afectar a otros objetos.

**110.** ¿Qué patrón de diseño de comportamiento se utiliza para notificar automáticamente a múltiples objetos sobre los cambios de estado de un sujeto, manteniendo un acoplamiento débil?

- a) Singleton.
- b) Observer.
- c) Adapter.
- d) Factory Method.

**111.** En una arquitectura de herencia simple, si una subclase define un método con la misma lista de parámetros que un método de su superclase para especializar su comportamiento, ¿qué concepto se está aplicando?

- a) Sobrecarga (Overloading).
- b) Ocultación de atributos (Field Hiding).
- c) Sobrescritura (Overriding).
- d) Agregación (Aggregating).

**112.** En diseño modular de software, ¿qué tipo de acoplamiento se produce cuando varios módulos comparten una estructura global de datos?

- a) Acoplamiento de datos.
- b) Acoplamiento de control.
- c) Acoplamiento común.
- d) Acoplamiento de contenido.

**113.** En un diagrama de clases UML, ¿qué significado tiene el símbolo de resta ( - ) colocado antes del nombre de un atributo o método?

- a) Indica que el elemento tiene una visibilidad de tipo private.
- b) Indica que el elemento tiene una visibilidad de tipo public.
- c) Indica que el elemento tiene que ser revisado.
- d) Indica que el elemento almacena únicamente valores numéricos negativos.

**114.** ¿Qué principio de diseño establece que las clases de alto nivel no deben depender de las de bajo nivel, sino que ambas deben depender de abstracciones?

- a) Dependency Inversion Principle (DIP).
- b) Single Responsibility Principle (SRP).
- c) Liskov Substitution Principle (LSP).
- d) Interface Segregation Principle (ISP).

**115.** En UML, ¿qué tipo de diagrama se utiliza para representar la interacción entre objetos o participantes mediante los mensajes que se intercambian entre ellos?

- a) Diagrama de clases.
- b) Diagrama de secuencia.
- c) Diagrama de despliegue.
- d) Diagrama de componentes.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 30 | D | 59 | D | 88 | A |
| 2 | A | 31 | A | 60 | C | 89 | B |
| 3 | C | 32 | C | 61 | A | 90 | D |
| 4 | D | 33 | B | 62 | D | 91 | B |
| 5 | C | 34 | C | 63 | A | 92 | A |
| 6 | C | 35 | D | 64 | C | 93 | B |
| 7 | B | 36 | D | 65 | D | 94 | A |
| 8 | A | 37 | D | 66 | A | 95 | B |
| 9 | A | 38 | C | 67 | C | 96 | C |
| 10 | A | 39 | A | 68 | C | 97 | B |
| 11 | D | 40 | B | 69 | D | 98 | D |
| 12 | D | 41 | B | 70 | C | 99 | D |
| 13 | B | 42 | D | 71 | D | 100 | D |
| 14 | D | 43 | B | 72 | C | 101 | A |
| 15 | C | 44 | B | 73 | B | 102 | C |
| 16 | C | 45 | D | 74 | A | 103 | A |
| 17 | A | 46 | D | 75 | A | 104 | C |
| 18 | A | 47 | C | 76 | B | 105 | B |
| 19 | D | 48 | C | 77 | A | 106 | A |
| 20 | A | 49 | C | 78 | D | 107 | A |
| 21 | C | 50 | B | 79 | D | 108 | D |
| 22 | D | 51 | A | 80 | D | 109 | D |
| 23 | C | 52 | A | 81 | C | 110 | B |
| 24 | D | 53 | C | 82 | D | 111 | C |
| 25 | B | 54 | B | 83 | A | 112 | C |
| 26 | A | 55 | D | 84 | C | 113 | A |
| 27 | A | 56 | B | 85 | D | 114 | A |
| 28 | B | 57 | C | 86 | B | 115 | B |
| 29 | C | 58 | C | 87 | C |  |  |
