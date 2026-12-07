# Test III.4. Diseño y programación orientada a objetos. Elementos y componentes software: objetos, clases, herencia, métodos, sobrecarga. Ventajas e inconvenientes. Patrones de diseño y lenguaje de modelado unificado (UML).

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** Una aplicación admite varios estilos de interfaz. Cada estilo suministra botones y menús compatibles entre sí sin que el cliente conozca las clases concretas. Seleccione el patrón de creación adecuado.

- a) Singleton.
- b) Abstract Factory.
- c) Facade.
- d) Factory Method como creación de un solo tipo.

**2.** ¿Cómo se representa una generalización entre clases en UML?

- a) Rombo hueco hacia la superclase.
- b) Línea discontinua con triángulo hueco dirigido al tipo específico.
- c) Línea continua con triángulo hueco dirigido al tipo general.
- d) Línea continua con flecha abierta hacia la subclase.

**3.** Se quiere adaptar UML al modelado de un dominio sin sustituir el lenguaje base, añadiendo estereotipos, propiedades y restricciones. Identifique el mecanismo previsto.

- a) Caso de uso.
- b) Paquete Java exclusivamente.
- c) Diagrama de despliegue.
- d) Perfil UML.

**4.** ¿Qué característica distingue una copia superficial de una copia profunda?

- a) Impide modificar el original mediante cualquier referencia.
- b) Puede compartir objetos internos referenciados con el original.
- c) Siempre duplica todos los objetos alcanzables.
- d) No crea ninguna estructura nueva.

**5.** ¿Qué principio SOLID establece que las entidades software estén abiertas a extensión y cerradas a modificación?

- a) OCP.
- b) DIP.
- c) SRP.
- d) LSP.

**6.** Para revisar un ejemplo concreto de ejecución se necesita representar dos instancias y el vínculo entre ellas en un instante, no la definición de sus clases. Indique el diagrama adecuado.

- a) Componentes.
- b) Casos de uso.
- c) Clases exclusivamente.
- d) Objetos.

**7.** ¿Qué diagrama de interacción representa cambios de estado o valor a lo largo del tiempo y restricciones temporales?

- a) Comunicación.
- b) Objetos.
- c) Temporización.
- d) Componentes.

**8.** ¿Qué especificación OMG proporciona una base para definir metamodelos?

- a) MOF.
- b) OCL.
- c) XMI.
- d) MDA exclusivamente.

**9.** ¿Qué autores se conocen como los tres amigos de UML?

- a) Kent Beck, Martin Fowler y Robert Martin.
- b) Grady Booch, James Rumbaugh e Ivar Jacobson.
- c) Edgar Codd, Peter Chen y Charles Bachman.
- d) Erich Gamma, Richard Helm y Ralph Johnson.

**10.** Una clase base declara un método de creación y cada subclase determina el producto concreto que devuelve ese método. Este diseño corresponde a:

- a) Builder.
- b) Factory Method.
- c) Prototype.
- d) Abstract Factory.

**11.** ¿Qué símbolo representa una interfaz provista en la notación de componentes UML denominada lollipop?

- a) Triángulo hueco.
- b) Círculo unido al componente mediante un segmento.
- c) Rombo negro.
- d) Semicírculo o socket.

**12.** ¿Qué palabra reservada de C# indica que un método sustituye la implementación de un miembro virtual heredado?

- a) `sealed`.
- b) `new`.
- c) `override`.
- d) `static`.

**13.** ¿Qué patrón arquitectónico organiza transformaciones sucesivas mediante filtros conectados por canales?

- a) Master-Worker.
- b) Pipe and Filter.
- c) Broker.
- d) Blackboard.

**14.** Una petición pasa de un manejador al siguiente hasta que uno puede atenderla. El emisor no conoce al receptor final. Seleccione el patrón aplicado.

- a) Command.
- b) Mediator.
- c) Observer.
- d) Chain of Responsibility.

**15.** ¿En qué nivel del esquema clásico M0–M3 se sitúa el metamodelo UML?

- a) M1.
- b) M2.
- c) M3.
- d) M0.

**16.** Un pedido conoce sus líneas y los importes de cada una. Se le asigna la responsabilidad de calcular el total porque dispone de esa información. Indique el patrón GRASP que justifica la decisión.

- a) Creator.
- b) Controller.
- c) Indirection.
- d) Information Expert.

**17.** ¿Qué formato permite intercambiar modelos y metamodelos basados en MOF?

- a) XSD exclusivamente.
- b) WSDL.
- c) SVG como formato de modelos.
- d) XMI.

**18.** Varias vistas deben enterarse de que un modelo cambia, sin que el modelo tenga que conocer las clases concretas de las vistas. Seleccione el patrón adecuado.

- a) Mediator.
- b) Chain of Responsibility.
- c) Strategy.
- d) Observer.

**19.** La clase base mantiene la secuencia completa de un proceso de importación y deja que las subclases definan algunos pasos. Señale el patrón que sigue ese diseño.

- a) Builder.
- b) Template Method.
- c) Interpreter.
- d) Strategy.

**20.** ¿Qué actividad de MÉTRICA v3 corresponde al diseño de clases?

- a) DSI 3.
- b) DSI 9.
- c) DSI 1.
- d) DSI 4.

**21.** Una referencia del tipo `Documento` puede apuntar a instancias de diferentes subtipos, cada uno con su propia implementación del contrato. Identifique el mecanismo.

- a) Ocultación.
- b) Polimorfismo por subtipos.
- c) Sobrecarga exclusivamente.
- d) Polimorfismo paramétrico exclusivamente.

**22.** Un expediente pasa por estados como borrador, registrado y resuelto. Las transiciones dependen de eventos y guardas. Para documentar su ciclo de vida se usa el diagrama UML de:

- a) Casos de uso.
- b) Máquina de estados.
- c) Paquetes.
- d) Componentes.

**23.** El cliente espera una interfaz que una clase heredada no expone. Se necesita envolverla y traducir sus llamadas a la interfaz requerida. El patrón adecuado es:

- a) Decorator.
- b) Facade.
- c) Adapter.
- d) Proxy.

**24.** Una biblioteca contiene varios módulos y se quiere ofrecer un único acceso simplificado a sus operaciones más habituales. Señale el patrón que encaja con este objetivo.

- a) Facade.
- b) Bridge.
- c) Adapter.
- d) Composite.

**25.** ¿Qué patrón GRASP asigna las variantes de comportamiento a los tipos que las implementan?

- a) Controller.
- b) Creator.
- c) Polymorphism.
- d) Pure Fabrication.

**26.** En un diagrama de interacción se quiere resaltar los vínculos entre participantes e indicar el orden de los mensajes mediante números. Identifique el tipo de diagrama UML.

- a) Temporización.
- b) Casos de uso.
- c) Comunicación.
- d) Actividades.

**27.** ¿Qué patrón arquitectónico separa modelo, vista y controlador?

- a) Data Mapper.
- b) MVC.
- c) DAO.
- d) DTO.

**28.** Un objeto local se presenta como sustituto de un servicio remoto y controla el acceso antes de delegar la llamada. Esta solución aplica:

- a) Proxy.
- b) Adapter.
- c) Decorator.
- d) Facade.

**29.** En UML, «Solicitar justificante» añade un comportamiento condicional a «Presentar solicitud». La relación parte del caso que añade el comportamiento y apunta al caso base. Señale su etiqueta.

- a) «extend».
- b) «include».
- c) «realize».
- d) «import».

**30.** ¿Qué patrón GRASP protege frente a puntos previsibles de cambio mediante interfaces estables?

- a) Controller.
- b) High Cohesion.
- c) Creator.
- d) Protected Variations.

**31.** ¿Qué tipo de polimorfismo se asocia a los genéricos de Java y las plantillas de C++?

- a) Por sobrecarga exclusivamente.
- b) Paramétrico.
- c) Por coerción exclusivamente.
- d) Por subtipos exclusivamente.

**32.** ¿Qué propiedad mide el grado de dependencia entre módulos o componentes?

- a) Atomicidad.
- b) Cohesión.
- c) Acoplamiento.
- d) Generalización.

**33.** ¿Qué versión de Object Constraint Language publicó OMG en febrero de 2014?

- a) 3.0.
- b) 2.4.
- c) 1.0.
- d) 2.5.1.

**34.** En vez de crear el repositorio dentro de un servicio, se lo proporciona desde fuera mediante el constructor. Indique la técnica aplicada.

- a) Inyección de dependencias.
- b) Reflexión necesariamente.
- c) Sobrecarga estática.
- d) Herencia múltiple.

**35.** ¿Qué versión de UML publicó OMG en diciembre de 2017?

- a) 2.0.
- b) 1.5.
- c) 2.4.1.
- d) 2.5.1.

**36.** El flujo de un trámite divide la ejecución en dos ramas que avanzan en paralelo y vuelven a unirse. Para representarlo en UML mediante `fork` y `join` se usa el diagrama de:

- a) Secuencia exclusivamente.
- b) Objetos.
- c) Actividades.
- d) Máquina de estados exclusivamente.

**37.** El diseño de un clasificador requiere mostrar sus partes internas, sus puertos y las conexiones que permiten colaborar a las partes. Seleccione la vista UML apropiada.

- a) Estructura compuesta.
- b) Casos de uso.
- c) Temporización.
- d) Objetos exclusivamente.

**38.** ¿Qué principio selecciona las características relevantes de un elemento y omite sus detalles innecesarios?

- a) Herencia.
- b) Abstracción.
- c) Acoplamiento.
- d) Encapsulación exclusivamente.

**39.** Para organizar el modelo se necesita agrupar elementos en espacios de nombres y mostrar dependencias entre los grupos. Indique el tipo de diagrama.

- a) Temporización.
- b) Objetos.
- c) Paquetes.
- d) Comunicación.

**40.** En una aplicación, la petición del usuario se conserva como un objeto en una cola para poder ejecutarla más tarde. El patrón aplicado es:

- a) Memento.
- b) State.
- c) Strategy.
- d) Command.

**41.** ¿Qué patrón crea objetos nuevos a partir de un ejemplar que se copia?

- a) Factory Method.
- b) Adapter.
- c) Singleton.
- d) Prototype.

**42.** ¿Qué nombre recibe la redefinición de un método estático de una superclase mediante otro método estático con firma compatible en Java?

- a) Ocultación (hiding).
- b) Sobrecarga de constructores.
- c) Polimorfismo paramétrico.
- d) Sobrescritura dinámica.

**43.** ¿Qué diferencia existe entre sobrecarga y sobrescritura de métodos en Java?

- a) La sobrescritura solo se aplica a constructores.
- b) La sobrecarga exige herencia y la sobrescritura no.
- c) Ambas exigen cambiar únicamente el tipo de retorno.
- d) La sobrecarga utiliza firmas distintas; la sobrescritura redefine un método de instancia heredado compatible.

**44.** En un diagrama de secuencia UML, un mensaje conduce a dos ramas mutuamente alternativas, cada una con una condición. Indique el operador del fragmento combinado.

- a) `alt`.
- b) `par`.
- c) `opt`.
- d) `loop`.

**45.** Un cliente que solo consulta datos recibe una interfaz que le obliga a depender también de métodos de escritura. Separar esas operaciones en contratos más específicos aplica el principio:

- a) OCP.
- b) LSP.
- c) ISP.
- d) SRP.

**46.** ¿Qué método de Java debe mantener un resultado coherente con el contrato de equals?

- a) `getClass`.
- b) `hashCode`.
- c) `toString`.
- d) compareTo necesariamente.

**47.** ¿Qué diagrama UML combina nodos de control de actividad con referencias a interacciones completas?

- a) Máquina de estados exclusivamente.
- b) Estructura compuesta.
- c) Perfiles.
- d) Visión general de interacción.

**48.** ¿En qué nivel M0–M3 se sitúan las clases que componen un modelo UML de un sistema concreto?

- a) M3.
- b) M2.
- c) M1.
- d) M0.

**49.** ¿Qué diagrama UML representa clasificadores, atributos, operaciones y relaciones estáticas?

- a) Actividades.
- b) Secuencia.
- c) Clases.
- d) Objetos.

**50.** ¿Qué métodos confluyeron principalmente en la creación de UML?

- a) Booch, OMT y OOSE.
- b) IDEF0, DFD y Chen.
- c) SSADM, DSDM y RAD.
- d) Scrum, Kanban y XP.

**51.** ¿Qué patrón comparte estado intrínseco entre numerosos objetos finos para reducir consumo de memoria?

- a) Memento.
- b) Prototype.
- c) Singleton.
- d) Flyweight.

**52.** En MDA, ¿qué pareja identifica los modelos independientes y específicos de plataforma, respectivamente?

- a) PSM y PIM.
- b) CIM y MOF.
- c) PIM y PSM.
- d) XMI y OCL.

**53.** ¿Qué patrón empresarial centraliza la recepción y distribución de peticiones de presentación?

- a) Front Controller.
- b) Active Record.
- c) Composite View.
- d) Data Mapper.

**54.** Una sola clase gestiona persistencia, permisos, emisión de informes y la interfaz de usuario. Seleccione el antipatrón que describe esa acumulación de responsabilidades.

- a) Data Mapper.
- b) God Object o Blob.
- c) Facade.
- d) Information Expert.

**55.** Se quiere situar fuera de la interfaz gráfica la recepción de eventos del sistema y la coordinación del caso de uso. Indique el patrón GRASP correspondiente.

- a) Controller.
- b) Creator.
- c) Information Expert.
- d) High Cohesion.

**56.** ¿Cómo se distribuyen los tipos de diagramas de UML 2.5.1 en las dos familias principales?

- a) 9 estructurales y 5 de comportamiento.
- b) 7 estructurales y 7 de comportamiento.
- c) 5 estructurales y 9 de comportamiento.
- d) 6 estructurales y 8 de comportamiento.

**57.** ¿Qué característica tienen los constructores de Java SE 17?

- a) Deben ser siempre públicos.
- b) Devuelven obligatoriamente void en su declaración.
- c) Tienen el nombre de la clase y carecen de tipo de retorno declarado.
- d) Se heredan como los métodos de instancia.

**58.** ¿Qué tríada caracteriza a un objeto en el modelo orientado a objetos?

- a) Identidad, estado y comportamiento.
- b) Clase, paquete y biblioteca.
- c) Estado, compilación y enlace.
- d) Identidad, cardinalidad y dominio.

**59.** Un cliente debe recorrer una colección sin conocer si internamente se representa con un array o con una lista enlazada. Seleccione el patrón que separa ambas cosas.

- a) Composite.
- b) Proxy.
- c) Iterator.
- d) Flyweight.

**60.** ¿Qué patrón GRASP busca minimizar las dependencias innecesarias entre elementos?

- a) Creator.
- b) High Cohesion.
- c) Low Coupling.
- d) Information Expert.

**61.** ¿Qué representación utiliza UML para la agregación compartida?

- a) Flecha discontinua hacia la parte.
- b) Rombo relleno en el extremo de la parte.
- c) Triángulo relleno hacia el agregado.
- d) Rombo hueco en el extremo del agregado.

**62.** ¿Qué patrón GRASP concentra responsabilidades relacionadas para mantener clases manejables?

- a) High Cohesion.
- b) Indirection.
- c) Protected Variations.
- d) Low Coupling.

**63.** ¿Qué principio reúne estado y comportamiento y controla el acceso a la representación interna?

- a) Generalización.
- b) Sobrecarga.
- c) Polimorfismo exclusivamente.
- d) Encapsulación.

**64.** Una clase calcula importes de facturación y decide cómo se presentan los informes. Se separan la facturación y la presentación para que cada clase tenga una sola razón de cambio. Identifique el principio SOLID aplicado.

- a) LSP.
- b) OCP.
- c) ISP.
- d) SRP.

**65.** Un explorador representa archivos y carpetas en un árbol y ofrece la misma operación para ambos tipos de elemento. Indique el patrón que permite tratarlos uniformemente.

- a) Flyweight.
- b) Chain of Responsibility.
- c) Composite.
- d) Decorator.

**66.** ¿Qué palabra reservada de Java SE 17 introduce las interfaces realizadas por una clase?

- a) `implements`.
- b) `interface`.
- c) `inherits`.
- d) `extends`.

**67.** Se quiere expresar un invariante sobre los elementos de un modelo UML sin convertirlo en código de implementación. Señale el lenguaje declarativo de OMG adecuado.

- a) XMI.
- b) SQL/PSM.
- c) OCL.
- d) BPMN.

**68.** ¿Qué patrón de persistencia transfiere información entre objetos y almacenamiento sin exigir que el objeto conozca el mapeo?

- a) DTO.
- b) Active Record.
- c) Front Controller.
- d) Data Mapper.

**69.** ¿Qué patrón representa reglas de una gramática para interpretar expresiones de un lenguaje?

- a) Visitor.
- b) Template Method.
- c) Iterator.
- d) Interpreter.

**70.** ¿Qué característica presenta el enlace dinámico en Java para métodos de instancia sobrescribibles?

- a) Se aplica exclusivamente a métodos estáticos.
- b) Se selecciona siempre según el tipo declarado de la referencia.
- c) Se realiza únicamente durante la compilación.
- d) La implementación se selecciona según el tipo real del receptor.

**71.** ¿Qué patrón GRASP orienta la asignación de la creación de objetos a quienes los contienen, utilizan estrechamente o poseen sus datos de inicialización?

- a) Protected Variations.
- b) Creator.
- c) Polymorphism.
- d) Pure Fabrication.

**72.** Para documentar una operación se necesita mostrar el orden de los mensajes entre las líneas de vida del cliente, el servicio y el repositorio. Seleccione el diagrama UML.

- a) Paquetes.
- b) Secuencia.
- c) Clases.
- d) Despliegue.

**73.** ¿Qué patrón separa la construcción por etapas de un objeto complejo de su representación?

- a) Builder.
- b) Bridge.
- c) Prototype.
- d) Composite.

**74.** ¿Qué patrón separa una abstracción de su implementación de modo que ambas puedan variar independientemente?

- a) Composite.
- b) Adapter.
- c) Bridge.
- d) Prototype.

**75.** ¿Qué propiedad describe el grado de relación entre las responsabilidades internas de un módulo?

- a) Cohesión.
- b) Herencia.
- c) Navegabilidad.
- d) Acoplamiento.

**76.** Un servicio de cálculo permite intercambiar algoritmos de descuento, todos expuestos mediante el mismo contrato. El patrón de comportamiento adecuado es:

- a) Factory Method.
- b) State.
- c) Decorator.
- d) Strategy.

**77.** ¿Qué diagrama UML representa capacidades observables del sistema desde la perspectiva de roles externos?

- a) Clases.
- b) Paquetes.
- c) Casos de uso.
- d) Despliegue.

**78.** ¿Qué patrón modifica el comportamiento de un objeto en función de su estado interno?

- a) State.
- b) Strategy.
- c) Visitor.
- d) Template Method.

**79.** ¿Qué diagrama muestra unidades modulares de software e interfaces provistas y requeridas?

- a) Secuencia.
- b) Componentes.
- c) Actividades.
- d) Máquina de estados.

**80.** ¿Cómo se representa normalmente la realización de una interfaz por una clase en UML?

- a) Línea continua con triángulo hueco hacia la clase realizadora.
- b) Línea discontinua con triángulo hueco hacia la interfaz.
- c) Línea continua con rombo lleno hacia la interfaz.
- d) Línea discontinua con rombo hueco hacia la interfaz.

**81.** ¿Qué antipatrón describe un modelo de dominio con comportamiento relevante que se reduce a almacenar datos y desplaza sus reglas indiscriminadamente a servicios?

- a) Anemic Domain Model.
- b) Active Record.
- c) Value Object.
- d) Domain Model.

**82.** Se añade registro a un objeto envolviéndolo con otro que conserva su interfaz, sin cambiar la clase original. Se quiere poder encadenar nuevas responsabilidades de la misma manera. Indique el patrón.

- a) Proxy.
- b) Facade.
- c) Adapter.
- d) Decorator.

**83.** En un diagrama de clases UML, ¿qué significa que el nombre de una operación aparezca subrayado?

- a) Que la operación tiene visibilidad privada.
- b) Que la operación es abstracta.
- c) Que la operación pertenece a la clase y no a una instancia.
- d) Que la operación tiene visibilidad de paquete.

**84.** ¿Qué patrón permite añadir operaciones sobre una estructura de elementos sin modificar sus clases, aunque añadir nuevos tipos pueda exigir cambios en los visitantes?

- a) Visitor.
- b) Decorator.
- c) Composite.
- d) Iterator.

**85.** ¿Qué patrón controla la existencia de una única instancia de una clase y proporciona un punto de acceso a ella?

- a) Singleton.
- b) Mediator.
- c) Builder.
- d) Flyweight.

**86.** ¿Qué palabra reservada de Java impide que una clase pueda ser extendida?

- a) `abstract`.
- b) `private`.
- c) `final`.
- d) `static`.

**87.** ¿Qué patrón GRASP introduce una clase técnica sin equivalente directo en el dominio para mejorar el diseño?

- a) Pure Fabrication.
- b) Information Expert.
- c) Creator.
- d) Polymorphism.

**88.** ¿Qué patrón concentra la coordinación de interacciones entre objetos para reducir sus dependencias directas?

- a) Observer.
- b) Command.
- c) Mediator.
- d) Visitor.

**89.** En un diagrama de clases, la asociación entre un pedido y sus líneas es una composición. Señale cómo se dibuja el extremo correspondiente al todo.

- a) Triángulo hueco hacia la parte.
- b) Rombo hueco en el extremo del todo.
- c) Rombo relleno en el extremo del todo.
- d) Línea discontinua con flecha hacia el todo.

**90.** En un diagrama de casos de uso, «Registrar solicitud» siempre incorpora el comportamiento de «Validar identidad». La relación parte del primero y apunta al caso incorporado. Identifique la etiqueta.

- a) «access».
- b) «include».
- c) «import».
- d) «extend».

**91.** ¿Qué principio SOLID se asocia a la sustitución de objetos de un supertipo por objetos de sus subtipos sin quebrantar el contrato?

- a) LSP.
- b) OCP.
- c) ISP.
- d) DIP.

**92.** Se quiere mostrar en qué nodos y entornos de ejecución se instalan los artefactos de una aplicación. Para ello se utiliza el diagrama de:

- a) Comunicación.
- b) Despliegue.
- c) Actividades.
- d) Paquetes.

**93.** ¿Qué símbolo UML representa visibilidad de paquete?

- a) `-`.
- b) `~`.
- c) `#`.
- d) `+`.

**94.** ¿Qué afirmación describe correctamente UML?

- a) Es un lenguaje de programación ejecutable de propósito general.
- b) Es un estándar exclusivo de Java.
- c) Es una metodología que obliga a utilizar RUP.
- d) Es un lenguaje de modelado, no una metodología de desarrollo.

**95.** ¿Qué principio SOLID establece que los módulos de alto nivel y los de bajo nivel deben depender de abstracciones?

- a) DIP.
- b) LSP.
- c) ISP.
- d) SRP.

**96.** ¿Qué organización mantiene la especificación UML?

- a) Object Management Group (OMG).
- b) W3C.
- c) IEEE exclusivamente.
- d) IETF.

**97.** En el siguiente diagrama de clases, ¿qué permite la asociación entre `Cliente` y `Pedido`?

```text
Cliente  1 ───────────────── 0..*  Pedido
```

- a) Cada cliente tiene exactamente un pedido y cada pedido puede pertenecer a varios clientes.
- b) Un cliente puede no tener pedidos o tener varios, y cada pedido pertenece exactamente a un cliente.
- c) Cada cliente debe tener al menos un pedido, y cada pedido pertenece exactamente a un cliente.
- d) Un cliente puede no tener pedidos o tener varios, y un pedido puede existir sin cliente.

**98.** ¿Qué diagrama muestra estereotipos y extensiones de metaclases UML?

- a) Actividades.
- b) Despliegue.
- c) Clases exclusivamente.
- d) Perfiles.

**99.** ¿Qué patrón GRASP introduce un elemento intermediario para evitar una dependencia directa?

- a) Information Expert.
- b) High Cohesion.
- c) Creator.
- d) Indirection.

**100.** Un editor necesita guardar el estado de un documento y restaurarlo más adelante sin exponer indebidamente su representación interna. Seleccione el patrón previsto.

- a) Command.
- b) Prototype.
- c) Memento.
- d) State.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 26 | C | 51 | D | 76 | D |
| 2 | C | 27 | B | 52 | C | 77 | C |
| 3 | D | 28 | A | 53 | A | 78 | A |
| 4 | B | 29 | A | 54 | B | 79 | B |
| 5 | A | 30 | D | 55 | A | 80 | B |
| 6 | D | 31 | B | 56 | B | 81 | A |
| 7 | C | 32 | C | 57 | C | 82 | D |
| 8 | A | 33 | B | 58 | A | 83 | C |
| 9 | B | 34 | A | 59 | C | 84 | A |
| 10 | B | 35 | D | 60 | C | 85 | A |
| 11 | B | 36 | C | 61 | D | 86 | C |
| 12 | C | 37 | A | 62 | A | 87 | A |
| 13 | B | 38 | B | 63 | D | 88 | C |
| 14 | D | 39 | C | 64 | D | 89 | C |
| 15 | B | 40 | D | 65 | C | 90 | B |
| 16 | D | 41 | D | 66 | A | 91 | A |
| 17 | D | 42 | A | 67 | C | 92 | B |
| 18 | D | 43 | D | 68 | D | 93 | B |
| 19 | B | 44 | A | 69 | D | 94 | D |
| 20 | D | 45 | C | 70 | D | 95 | A |
| 21 | B | 46 | B | 71 | B | 96 | A |
| 22 | B | 47 | D | 72 | B | 97 | B |
| 23 | C | 48 | C | 73 | A | 98 | D |
| 24 | A | 49 | C | 74 | C | 99 | D |
| 25 | C | 50 | A | 75 | A | 100 | C |
