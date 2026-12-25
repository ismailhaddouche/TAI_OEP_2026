# Tema 6. Arquitectura de sistemas cliente/servidor y multicapas: componentes y operación. Arquitecturas de servicios web y protocolos asociados.

**Bloque III. Desarrollo de sistemas**

## 1. Arquitectura cliente/servidor

### 1.1. Componentes y funcionamiento

La <mark><u>arquitectura cliente/servidor</u></mark> distribuye responsabilidades entre <mark>clientes que solicitan servicios y servidores que los proporcionan</mark> mediante una interfaz y un protocolo. Son <mark>roles lógicos</mark>: pueden ejecutarse en <mark>equipos diferentes o en procesos de un mismo equipo</mark>. Un <mark>servidor puede actuar como cliente de otro</mark>.

| Componente | Función |
| --- | --- |
| <mark>Cliente</mark> | <mark>Inicia solicitudes y consume resultados.</mark> |
| <mark>Servidor</mark> | <mark>Recibe solicitudes, comprueba permisos, procesa y responde.</mark> |
| <mark>API (Application Programming Interface)</mark> | <mark>Contrato de operaciones, datos y errores, local o remoto.</mark> |
| <mark>Endpoint</mark> | <mark>Punto de acceso a una interfaz remota.</mark> |
| <mark>Protocolo</mark> | <mark>Reglas de intercambio e interpretación de mensajes.</mark> |
| <mark>Middleware</mark> | <mark>Software intermedio de comunicación e integración.</mark> |
| <mark>Red o IPC (Inter-Process Communication)</mark> | <mark>Comunicación entre procesos.</mark> |
| <mark>Almacenamiento</mark> | <mark>Conservación de datos persistentes.</mark> |

En una consulta de matrículas, el navegador pide los datos a la aplicación. Esta responde al navegador como servidor, pero actúa como cliente al consultar el sistema gestor de bases de datos (SGBD).

El servidor atiende peticiones concurrentes con procesos, hilos, pools o bucles de eventos y puede limitar su número para proteger recursos. Un sistema centralizado concentra el procesamiento; uno distribuido lo reparte. En P2P (Peer-to-Peer), los nodos pueden ejercer ambos roles.

### 1.2. Tipos de clientes y servidores

| Cliente | Características |
| --- | --- |
| <mark>Terminal</mark> | <mark>Entrada y salida; procesamiento remoto.</mark> |
| <mark>Thin client</mark> | <mark>Cliente ligero; poca lógica local.</mark> |
| <mark>Thick o fat client</mark> | <mark>Cliente pesado; lógica y posibles datos locales.</mark> |
| <mark>Cliente web</mark> | <mark>Navegador; puede ejecutar abundante lógica en una SPA (Single Page Application).</mark> |
| <mark>Cliente móvil</mark> | <mark>Aplicación instalada o interfaz web móvil.</mark> |

| Servidor | Servicio |
| --- | --- |
| <mark>Archivos</mark> | <mark>Compartición de archivos y directorios.</mark> |
| <mark>Base de datos</mark> | <mark>Consultas, cambios y transacciones.</mark> |
| <mark>Web</mark> | <mark>Recursos HTTP; contenido estático y dinámico.</mark> |
| <mark>Aplicaciones</mark> | <mark>Lógica de negocio y servicios de infraestructura.</mark> |
| <mark>Mensajería</mark> | <mark>Enrutamiento y entrega de mensajes.</mark> |
| <mark>Directorio</mark> | <mark>Consulta de identidades y objetos.</mark> |
| <mark>Proxy</mark> | <mark>Intermediación, filtrado o caché.</mark> |

### 1.3. Distribución de funciones y estado

| Modalidad clásica | Distribución |
| --- | --- |
| <mark>Presentación distribuida</mark> | <mark>Interfaz repartida entre cliente y servidor.</mark> |
| <mark>Presentación remota</mark> | <mark>Cliente presenta; servidor ejecuta lógica y datos.</mark> |
| <mark>Función distribuida</mark> | <mark>Lógica repartida entre ambos.</mark> |
| <mark>Gestión de datos remota</mark> | <mark>Presentación y lógica en cliente; datos en servidor.</mark> |
| <mark>Bases de datos distribuidas</mark> | <mark>Gestión de datos repartida entre nodos.</mark> |

- <mark>Stateless: cada solicitud aporta contexto suficiente; no depende del estado conversacional de solicitudes anteriores conservado en el servidor. Facilita repartir peticiones entre instancias; no excluye datos persistentes.</mark>
- Stateful: el servidor conserva contexto de interacción, como una sesión, entre solicitudes.

La arquitectura facilita compartir recursos, centralizar datos, separar responsabilidades y escalar componentes. Introduce dependencia de red, latencia, fallos parciales y complejidad operativa. Un servidor sin alternativa puede constituir un SPOF (Single Point of Failure), punto único de fallo.

## 2. Arquitecturas multicapa

### 2.1. Capas y niveles

<mark>Una <u>capa lógica</u> (layer) agrupa responsabilidades; un nivel de despliegue (tier) separa entornos de ejecución. Varias capas pueden instalarse en un mismo equipo.</mark>

| Capa | Función |
| --- | --- |
| <mark>Presentación</mark> | <mark>Interfaz de usuario.</mark> |
| <mark>Aplicación</mark> | <mark>Coordinar casos de uso y transacciones.</mark> |
| <mark>Dominio o negocio</mark> | <mark>Entidades y reglas.</mark> |
| <mark>Acceso a datos</mark> | <mark>Consultas y cambios persistentes.</mark> |
| <mark>Infraestructura</mark> | <mark>Recursos técnicos y sistemas externos.</mark> |

<mark>En el modelo clásico, presentación, negocio y datos constituyen las tres capas principales. Seguridad, configuración y registro son servicios transversales. Las capas estrictas utilizan solo la capa inferior inmediata; las relajadas permiten saltos.</mark>

![Mismas tres capas lógicas desplegadas en un único equipo o en tres equipos físicamente separados.](../../recursos/imagenes/capas-logicas-niveles-fisicos.svg)

### 2.2. Arquitecturas de uno, dos, tres y N niveles

| Arquitectura | Distribución |
| --- | --- |
| <mark>One-tier</mark> | <mark>Presentación, lógica y datos locales.</mark> |
| <mark>Two-tier</mark> | <mark>Cliente con presentación y habitualmente negocio; acceso directo al SGBD.</mark> |
| <mark>Three-tier</mark> | <mark>Cliente, servidor de aplicaciones y servidor de datos.</mark> |
| <mark>N-tier</mark> | <mark>Niveles adicionales: frontal web, proxy inverso, caché y servicios especializados.</mark> |

<mark>En dos niveles el cliente llega directamente al SGBD, por ejemplo mediante JDBC o ADO.NET. En tres niveles solo el servidor de aplicaciones accede al SGBD: centraliza reglas y permisos.</mark>

**Arquitectura de tres niveles**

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
    A["Nivel 1: cliente<br/>Presentación"] <-->|API HTTP| B["Nivel 2: aplicación<br/>Reglas y servicios"]
    B <-->|SQL| C["Nivel 3: datos<br/>SGBD"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B categoria;
    class C detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Los niveles adicionales permiten distribuir carga y responsabilidades, pero aumentan las comunicaciones. Un nivel puede disponer de varias instancias.

### 2.3. Patrones de organización

| Patrón | Función |
| --- | --- |
| <mark>MVC (Model-View-Controller)</mark> | <mark>Separa modelo, vista y controlador; no implica tres servidores.</mark> |
| <mark>DAO (Data Access Object)</mark> | <mark>Encapsula operaciones de acceso a datos.</mark> |
| <mark>Repository</mark> | <mark>Abstrae la persistencia mediante operaciones del dominio.</mark> |
| <mark>DTO (Data Transfer Object)</mark> | <mark>Transfiere datos entre componentes.</mark> |
| <mark>Arquitectura hexagonal (Ports and Adapters)</mark> | <mark>Aísla el núcleo de negocio mediante puertos (contratos) y adaptadores (implementaciones).</mark> |

<mark>El núcleo de una arquitectura hexagonal no depende de la tecnología concreta de los adaptadores.</mark>

## 3. Comunicación y middleware

### 3.1. Protocolos, formatos y sockets

| Tecnología | Función |
| --- | --- |
| <mark>DNS</mark> | <mark>Resuelve nombres a registros, incluidas direcciones IP.</mark> |
| <mark>IP</mark> | <mark>Direccionamiento y encaminamiento.</mark> |
| <mark>TCP</mark> | <mark>Flujo fiable y ordenado de bytes, orientado a conexión.</mark> |
| <mark>UDP</mark> | <mark>Datagramas sin garantía propia de entrega u orden.</mark> |
| <mark>TLS</mark> | <mark>Protección criptográfica del canal.</mark> |
| <mark>HTTP</mark> | <mark>Semántica de solicitudes y respuestas.</mark> |
| <mark>JSON, XML, Protocol Buffers</mark> | <mark>Representación y serialización de datos.</mark> |

<mark>Serializar es convertir datos a una representación transmisible; deserializar es reconstruirlos. Un socket representa un extremo de comunicación.</mark> En TCP el servidor asocia un socket a una dirección y puerto, escucha y acepta conexiones; el cliente conecta. TCP no conserva límites de mensajes; UDP sí conserva límites de datagramas. La aplicación define el formato y la delimitación de sus mensajes.

### 3.2. Llamadas remotas

| Tecnología | Función |
| --- | --- |
| <mark>RPC (Remote Procedure Call)</mark> | <mark>Invocar procedimientos remotos.</mark> |
| <mark>RMI (Remote Method Invocation)</mark> | <mark>Invocar métodos de objetos remotos Java.</mark> |
| <mark>CORBA</mark> | <mark>Objetos distribuidos interoperables.</mark> |
| <mark>COM / DCOM</mark> | <mark>Componentes Microsoft; DCOM extiende COM para comunicación distribuida.</mark> |
| <mark>MOM (Message-Oriented Middleware)</mark> | <mark>Comunicación mediante mensajes.</mark> |
| <mark>ODBC / JDBC</mark> | <mark>Interfaces de acceso a datos.</mark> |

<mark>Marshalling prepara argumentos para su transmisión; unmarshalling los reconstruye. El proxy cliente y la infraestructura receptora ocultan detalles de comunicación. Un timeout no garantiza que la operación no se haya ejecutado.</mark>

**Invocación remota RPC**

![Diagrama de secuencia RPC: cliente, proxy cliente y servidor; solicitudes, ejecución y retorno del resultado.](../../recursos/imagenes/invocacion-remota-rpc.svg)

CORBA (Common Object Request Broker Architecture) es un estándar de OMG (Object Management Group). ORB (Object Request Broker) intermedia solicitudes; IDL (Interface Definition Language) describe interfaces independientes del lenguaje; GIOP define comunicación entre ORB e IIOP adapta GIOP a TCP/IP. Orbix es una implementación histórica. RMI-IIOP permitió interoperar Java RMI con CORBA.

### 3.3. Comunicación síncrona y asíncrona

| Modalidad | Comportamiento |
| --- | --- |
| <mark>Síncrona</mark> | <mark>El consumidor espera el resultado de la operación.</mark> |
| <mark>Asíncrona</mark> | <mark>Continúa y recibe o consulta el resultado posteriormente.</mark> |
| <mark>Unidireccional</mark> | <mark>Sin respuesta de negocio obligatoria.</mark> |
| <mark>Bidireccional</mark> | <mark>Ambos extremos intercambian mensajes.</mark> |

<mark>Una operación HTTP puede esperarse de forma asíncrona en el código sin convertirse en mensajería. Un broker intermedia mensajes. Una cola distribuye trabajo entre consumidores; publicación/suscripción distribuye eventos a suscripciones.</mark>

**Cola y publicación/suscripción**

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
    A["Productor"] --> B["Broker"]
    B --> C["Cola de trabajo"]
    B --> D["Tema de eventos"]
    C --> E["Un consumidor por entrega"]
    D --> F["Suscripción A"]
    D --> G["Suscripción B"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Tecnología | Característica |
| --- | --- |
| <mark>AMQP (Advanced Message Queuing Protocol)</mark> | <mark>Estándar OASIS de mensajería.</mark> |
| <mark>MQTT (Message Queuing Telemetry Transport)</mark> | <mark>Protocolo ligero de publicación/suscripción, frecuente en IoT.</mark> |
| <mark>JMS (Java Message Service)</mark> | <mark>API Java de mensajería, no protocolo de red.</mark> |
| <mark>RabbitMQ</mark> | <mark>Broker de mensajes.</mark> |
| <mark>Apache Kafka</mark> | <mark>Plataforma de eventos con registros distribuidos y particiones.</mark> |

| Garantía | Significado |
| --- | --- |
| <mark>At-most-once</mark> | <mark>Como máximo una entrega; puede perderse.</mark> |
| <mark>At-least-once</mark> | <mark>Al menos una entrega bajo condiciones previstas; puede repetirse.</mark> |
| <mark>Exactly-once</mark> | <mark>Un único efecto dentro del ámbito y condiciones garantizados.</mark> |

Una confirmación del broker no garantiza el commit de negocio. Los identificadores de operación permiten detectar duplicados. El orden puede garantizarse por cola o partición, no necesariamente en todo el sistema. Las colas de mensajes no procesables (dead-letter queues) aíslan mensajes fallidos.

## 4. Arquitecturas orientadas a servicios

### 4.1. SOA e integración

<mark><u>SOA</u> (Service-Oriented Architecture)</mark> organiza capacidades de negocio en <mark>servicios con contratos explícitos, bajo acoplamiento, autonomía, abstracción, reutilización y composición</mark>. <mark>No exige SOAP ni WSDL</mark>. En el modelo clásico el <mark>proveedor publica un contrato en un registro</mark>, el <mark>consumidor lo descubre y después invoca el servicio</mark>.

| Elemento | Función |
| --- | --- |
| <mark>EAI (Enterprise Application Integration)</mark> | <mark>Integración de aplicaciones heterogéneas.</mark> |
| <mark>ESB (Enterprise Service Bus)</mark> | <mark>Bus que enruta, transforma mensajes y adapta protocolos; Mule ESB es un ejemplo.</mark> |
| <mark>API Gateway</mark> | <mark>Centraliza acceso a APIs: enrutamiento, autenticación, cuotas y agregación.</mark> |
| <mark>Registro de servicios</mark> | <mark>Localiza servicios o sus contratos.</mark> |

El ESB se centra en integración entre sistemas; el API Gateway, en la exposición y control de APIs a consumidores.

### 4.2. Orquestación y coreografía

<mark>La orquestación utiliza un coordinador; la coreografía distribuye la coordinación entre participantes que reaccionan a mensajes o eventos sin un coordinador central de todo el proceso.</mark>

**Orquestación**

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
    A["Solicitud"] --> B["Orquestador"]
    B <-->|1. Comprobar| C["Servicio de plazas"]
    B <-->|2. Registrar| D["Servicio de matrícula"]
    B <-->|3. Solicitar| E["Servicio de avisos"]
    B --> F["Resultado"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**Coreografía**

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
    A["Servicio de matrícula"] -->|Matrícula registrada| B["Bus de eventos"]
    B --> C["Servicio de avisos"]
    B --> D["Servicio de informes"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B categoria;
    class C,D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

WS-BPEL 2.0 (Web Services Business Process Execution Language) es un estándar OASIS para procesos ejecutables de servicios web. BPMN (Business Process Model and Notation), de OMG, es una notación de modelado de procesos. No son protocolos de transporte.

### 4.3. Monolito y microservicios

| Criterio | Monolito modular | Microservicios |
| --- | --- | --- |
| <mark>Despliegue</mark> | <mark>Una unidad.</mark> | <mark>Servicios independientes.</mark> |
| <mark>Comunicación</mark> | <mark>Llamadas internas.</mark> | <mark>Red y mensajes.</mark> |
| <mark>Escalado</mark> | <mark>De la unidad.</mark> | <mark>Por servicio.</mark> |
| <mark>Datos</mark> | <mark>Transacciones locales.</mark> | <mark>Coordinación entre límites.</mark> |
| <mark>Operación</mark> | <mark>Menos componentes de red.</mark> | <mark>Mayor complejidad distribuida.</mark> |

Los <mark>microservicios delimitan capacidades y contratos; su propiedad de datos puede ser lógica sin exigir un SGBD físico por servicio</mark>. <mark>Compartir esquemas internos y obligar a desplegar todo conjuntamente reduce su independencia</mark>. Un monolito también puede tener capas y módulos.

### 4.4. Resiliencia y consistencia

| Patrón | Función |
| --- | --- |
| <mark>Timeout</mark> | <mark>Limitar la espera.</mark> |
| <mark>Retry con backoff</mark> | <mark>Reintentar fallos transitorios con esperas crecientes.</mark> |
| <mark>Circuit breaker</mark> | <mark>Suspender llamadas a una dependencia que falla repetidamente.</mark> |
| <mark>Bulkhead</mark> | <mark>Aislar recursos para contener fallos.</mark> |
| <mark>Saga</mark> | <mark>Coordinar transacciones locales mediante compensaciones.</mark> |
| <mark>Transactional outbox</mark> | <mark>Guardar el cambio de negocio y un evento pendiente en la misma transacción local.</mark> |

<mark>Circuit breaker distingue estados cerrado (permite llamadas), abierto (las bloquea) y semiabierto (prueba recuperación)</mark>. <mark>Saga no equivale a una única transacción ACID distribuida</mark>. El publicador <mark>outbox puede repetir eventos</mark>; el <mark>consumidor controla duplicados</mark>. Los reintentos se limitan y se aplican solo cuando la semántica lo permite.

En el patrón Cache-Aside, la aplicación lee primero la caché. Si la entrada falta, consulta el almacén, guarda el resultado en caché y lo devuelve. Tras actualizar el almacén se puede invalidar la entrada para que la próxima lectura la vuelva a cargar. Una lectura concurrente puede obtener el valor anterior del almacén antes de la actualización y escribirlo en la caché después de la invalidación. Si se necesita garantizar la frescura, hay que coordinar las escrituras y las recargas.

## 5. Servicios web

### 5.1. Tecnologías y contratos

<mark>Un <u>servicio web</u> permite la interacción entre aplicaciones mediante una interfaz de red con estándares web. Una aplicación web ofrece habitualmente una interfaz a personas; una API web, a software.</mark>

| Tecnología | Naturaleza |
| --- | --- |
| <mark>SOAP</mark> | <mark>Marco protocolario de mensajes XML.</mark> |
| <mark>WSDL</mark> | <mark>Lenguaje de descripción de servicios.</mark> |
| <mark>UDDI</mark> | <mark>Registro y descubrimiento de servicios.</mark> |
| <mark>REST</mark> | <mark>Estilo arquitectónico.</mark> |
| <mark>OpenAPI</mark> | <mark>Descripción de interfaces HTTP.</mark> |
| <mark>XML / JSON</mark> | <mark>Formatos de datos.</mark> |
| <mark>HTTP / TLS</mark> | <mark>Protocolo de aplicación / protección del canal.</mark> |

El contrato define operaciones, tipos, errores y condiciones. Contract-first parte del contrato; code-first deriva la descripción de la implementación. Los cambios incompatibles de tipos u operaciones pueden romper consumidores.

### 5.2. Interoperabilidad y herramientas

<mark>WS-I (Web Services Interoperability) establece perfiles de interoperabilidad SOAP/WSDL. Basic Profile 1.2 incluye WS-Addressing y MTOM; Basic Security Profile trata seguridad. WS-I no es un registro de servicios.</mark>

| Herramienta | Función |
| --- | --- |
| <mark>SoapUI</mark> | <mark>Pruebas de servicios SOAP y APIs HTTP.</mark> |
| <mark>Swagger UI</mark> | <mark>Visualización interactiva de OpenAPI.</mark> |
| <mark>SwaggerHub</mark> | <mark>Diseño, documentación y colaboración en contratos API.</mark> |
| <mark>Apache CXF, Axis2, Metro, JBossWS</mark> | <mark>Tecnologías de servicios SOAP.</mark> |
| <mark>Jersey, RESTEasy, CXF</mark> | <mark>Implementaciones de JAX-RS/Jakarta REST.</mark> |
| <mark>Restlet</mark> | <mark>Framework de servicios REST.</mark> |

## 6. HTTP en servicios web

### 6.1. Identificadores y mensajes

<mark>URI (Uniform Resource Identifier) identifica un recurso. URL (Uniform Resource Locator) identifica mediante localización; URN (Uniform Resource Name) mediante un esquema de nombre.</mark>

En `https://formacion.example/api/alumnos?centro=F1#lista`, `https` es el esquema; `formacion.example`, autoridad; `/api/alumnos`, ruta; `centro=F1`, consulta; y `lista`, fragmento. El fragmento no se transmite en una solicitud HTTP ordinaria.

HTTP (Hypertext Transfer Protocol) es un protocolo de aplicación sin estado conversacional intrínseco. En HTTP/1.1, petición y respuesta contienen línea inicial, cabeceras, línea vacía y contenido opcional. Se utilizan saltos CRLF; `Content-Length` cuenta octetos.

```http
GET /api/alumnos/A1 HTTP/1.1
Host: formacion.example
Accept: application/json
```

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 26

{"id":"A1","nombre":"Ana"}
```

### 6.2. Métodos HTTP

<mark>Un método seguro (safe) tiene semántica de lectura; uno idempotente conserva el efecto pretendido al repetir una solicitud idéntica.</mark>

| Método | Función | Seguro / idempotente |
| --- | --- | --- |
| <mark>GET</mark> | <mark>Recuperar representación.</mark> | <mark>Sí / Sí</mark> |
| <mark>HEAD</mark> | <mark>Metadatos sin contenido.</mark> | <mark>Sí / Sí</mark> |
| <mark>OPTIONS / TRACE</mark> | <mark>Opciones / eco diagnóstico.</mark> | <mark>Sí / Sí</mark> |
| <mark>PUT</mark> | <mark>Crear o reemplazar estado del recurso identificado.</mark> | <mark>No / Sí</mark> |
| <mark>DELETE</mark> | <mark>Eliminar asociación entre recurso y URI.</mark> | <mark>No / Sí</mark> |
| <mark>POST</mark> | <mark>Solicitar procesamiento.</mark> | <mark>No / No</mark> |
| <mark>PATCH</mark> | <mark>Modificación parcial.</mark> | <mark>No / No</mark> |
| <mark>CONNECT</mark> | <mark>Establecer túnel.</mark> | <mark>No / No</mark> |

POST y PATCH pueden ser idempotentes bajo un contrato concreto. DELETE puede responder 204 inicialmente y 404 al repetirse sin perder idempotencia. Seguro no significa cifrado.

### 6.3. Códigos de estado

| Código | Significado |
| --- | --- |
| <mark>1xx</mark> | <mark>Información provisional.</mark> |
| <mark>200 OK</mark> | <mark>Operación correcta.</mark> |
| <mark>201 Created</mark> | <mark>Uno o varios recursos creados.</mark> |
| <mark>202 Accepted</mark> | <mark>Petición aceptada para su procesamiento, aún pendiente de completar.</mark> |
| <mark>204 No Content</mark> | <mark>Éxito sin contenido de respuesta.</mark> |
| <mark>3xx</mark> | <mark>Redirección u otra acción sobre la representación.</mark> |
| <mark>304 Not Modified</mark> | <mark>GET o HEAD condicional; representación no modificada.</mark> |
| <mark>400 Bad Request</mark> | <mark>Solicitud incorrecta.</mark> |
| <mark>401 Unauthorized</mark> | <mark>Faltan credenciales válidas; exige desafío en `WWW-Authenticate`.</mark> |
| <mark>403 Forbidden</mark> | <mark>Acceso rechazado.</mark> |
| <mark>404 Not Found</mark> | <mark>Recurso no encontrado o existencia no revelada.</mark> |
| <mark>405 Method Not Allowed</mark> | <mark>Método no permitido para el recurso.</mark> |
| <mark>406 Not Acceptable</mark> | <mark>Representación no aceptable.</mark> |
| <mark>409 Conflict</mark> | <mark>Conflicto con el estado del recurso.</mark> |
| <mark>412 Precondition Failed</mark> | <mark>Precondición incumplida.</mark> |
| <mark>415 Unsupported Media Type</mark> | <mark>Formato de contenido no admitido.</mark> |
| <mark>422 Unprocessable Content</mark> | <mark>Contenido entendido, instrucciones no procesables.</mark> |
| <mark>429 Too Many Requests</mark> | <mark>Límite de solicitudes excedido.</mark> |
| <mark>500 Internal Server Error</mark> | <mark>Fallo interno.</mark> |
| <mark>502 / 503 / 504</mark> | <mark>Respuesta ascendente inválida / indisponibilidad / espera agotada en gateway.</mark> |

<mark>Las familias 2xx, 4xx y 5xx identifican éxito, errores de solicitud y errores del servidor.</mark>

### 6.4. Cabeceras, caché y negociación

| Cabecera | Función |
| --- | --- |
| <mark>`Accept`</mark> | <mark>Tipos de medios aceptables para el cliente.</mark> |
| <mark>`Content-Type`</mark> | <mark>Formato del contenido enviado.</mark> |
| <mark>`Content-Length`</mark> | <mark>Longitud del contenido en octetos cuando corresponde.</mark> |
| <mark>`Authorization`</mark> | <mark>Credenciales.</mark> |
| <mark>`WWW-Authenticate`</mark> | <mark>Desafío de autenticación.</mark> |
| <mark>`Location`</mark> | <mark>Nueva ubicación o referencia al recurso creado.</mark> |
| <mark>`ETag`</mark> | <mark>Etiqueta de versión de una representación.</mark> |
| <mark>`If-Match`</mark> | <mark>Condición de coincidencia con etiqueta conocida.</mark> |
| <mark>`If-None-Match`</mark> | <mark>Condición de no coincidencia.</mark> |
| <mark>`Cache-Control`</mark> | <mark>Política de caché.</mark> |
| <mark>`Retry-After`</mark> | <mark>Momento o plazo para reintentar.</mark> |

<mark>`If-None-Match: "v1"` compara las etiquetas de forma débil</mark>. <mark>Si coinciden al evaluar la precondición, el servidor devuelve `304 Not Modified` ante GET o HEAD y `412 Precondition Failed` ante otros métodos</mark>. Por ejemplo, <mark>`If-None-Match: *` en un PUT permite crear el recurso solo si aún no existe</mark>. <mark>`If-Match: "v1"` usa comparación fuerte y permite condicionar una modificación a la versión que vio el cliente</mark>. <mark>Si falla esa precondición, el servidor no aplica la modificación y devuelve `412 Precondition Failed`</mark>. Puede responder con un código 2xx si determina que el cambio solicitado ya está aplicado (RFC 9110, apartados 13.1.1 y 13.2.2).

La caché puede estar en el navegador, un proxy o una CDN (Content Delivery Network). Las [directivas y reglas de reutilización de respuestas](../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http) se aplican según el tipo de caché y el estado de la respuesta almacenada.

### 6.5. Versiones y estándares

<mark>Los métodos y códigos de estado conservan su semántica entre versiones de HTTP. Un servicio puede mantener el mismo contrato al cambiar el transporte utilizado por sus clientes.</mark> HTTP/3, por ejemplo, utiliza QUIC para transportar las peticiones y respuestas. La [evolución de HTTP, incluida la compresión de cabeceras](../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones), y las [extensiones TLS, incluida ALPN](../bloque-04-sistemas-y-comunicaciones/tema-08.md#65-extensiones-relevantes), se tratan en el tema de Internet.

## 7. SOAP

### 7.1. Estructura y versiones

<mark><u>SOAP</u>, históricamente Simple Object Access Protocol, es un marco de intercambio de mensajes XML; SOAP 1.2 es recomendación W3C y conserva SOAP como nombre. Puede usar HTTP u otros bindings, sin exigir WSDL ni UDDI.</mark>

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
    A["Envelope"] --> B["Header: opcional"]
    A --> C["Body: obligatorio"]
    B --> D["Metadatos y extensiones"]
    C -->|Normal| E["Datos de aplicación"]
    C -->|Error| F["Fault"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Elemento | Función |
| --- | --- |
| <mark>`Envelope`</mark> | <mark>Raíz obligatoria; namespace identifica versión.</mark> |
| <mark>`Header`</mark> | <mark>Opcional; metadatos y extensiones.</mark> |
| <mark>`Body`</mark> | <mark>Obligatorio; datos de aplicación.</mark> |
| <mark>`Fault`</mark> | <mark>Error SOAP.</mark> |

Ejemplo SOAP 1.2:

```xml
<env:Envelope xmlns:env="http://www.w3.org/2003/05/soap-envelope"
    xmlns:f="urn:formacion">
  <env:Body>
    <f:ConsultarAlumno>
      <f:id>A1</f:id>
    </f:ConsultarAlumno>
  </env:Body>
</env:Envelope>
```

| Aspecto | SOAP 1.1 | SOAP 1.2 |
| --- | --- | --- |
| <mark>W3C</mark> | <mark>Nota.</mark> | <mark>Recomendación.</mark> |
| <mark>Tipo HTTP</mark> | <mark>`text/xml`</mark> | <mark>`application/soap+xml`</mark> |
| <mark>Acción</mark> | <mark>Cabecera `SOAPAction`</mark> | <mark>Parámetro `action` cuando procede.</mark> |
| <mark>Fault obligatorio</mark> | <mark>`faultcode`, `faultstring`</mark> | <mark>`Code`, `Reason`</mark> |
| <mark>Códigos de fallo</mark> | <mark>Client, Server</mark> | <mark>Sender, Receiver</mark> |
| <mark>Destinatario de Header</mark> | <mark>`actor`</mark> | <mark>`role`</mark> |

<mark>Namespace SOAP 1.1: `http://schemas.xmlsoap.org/soap/envelope/`. SOAP 1.2: `http://www.w3.org/2003/05/soap-envelope`.</mark> En SOAP 1.2, `Node`, `Role` y `Detail` son opcionales en Fault; este debe ser el único hijo de Body cuando representa un error. `mustUnderstand` exige comprender y procesar un bloque obligatorio dirigido al nodo o generar un fallo.

<mark>En el binding HTTP, SOAP 1.1 usa 500 para fallos de procesamiento SOAP; SOAP 1.2 distingue Sender (400) y Receiver (500) según el caso.</mark>

### 7.2. Binding y datos binarios

<mark>WSDL 1.1 distingue estilo RPC (procedimientos) y document (documentos XML), y uso literal (conforme al esquema) o encoded (reglas de codificación)</mark>. <mark>Document/literal es habitual para interoperabilidad</mark>; <mark>wrapped agrupa parámetros en un elemento envolvente</mark>. RPC/literal también existe.

MTOM (Message Transmission Optimization Mechanism) optimiza contenido binario lógico de SOAP mediante XOP (XML-binary Optimized Packaging). `xop:Include` referencia partes binarias de un paquete MIME `multipart/related`, cuya parte raíz utiliza `application/xop+xml`. Evita la expansión de Base64 y permite reconstruir el mensaje.

## 8. WSDL, UDDI y WS-*

### 8.1. WSDL

<mark><u>WSDL</u> (Web Services Description Language) describe contratos, operaciones y acceso; no ejecuta servicios. WSDL 1.1 es una nota W3C ampliamente utilizada; WSDL 2.0 es una recomendación.</mark>

| WSDL 1.1 | Función |
| --- | --- |
| <mark>`definitions`</mark> | <mark>Raíz y namespaces.</mark> |
| <mark>`types`</mark> | <mark>Tipos de datos, habitualmente XSD (XML Schema Definition).</mark> |
| <mark>`message`</mark> | <mark>Mensajes abstractos y partes.</mark> |
| <mark>`portType`</mark> | <mark>Operaciones abstractas.</mark> |
| <mark>`binding`</mark> | <mark>Protocolo y formato concretos.</mark> |
| <mark>`service`</mark> | <mark>Agrupa puertos.</mark> |
| <mark>`port`</mark> | <mark>Asocia binding y dirección de acceso.</mark> |

**Partes abstractas y concretas**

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
    A["definitions"] --> B["Parte abstracta<br/>· types<br/>· message<br/>· portType"]
    A --> C["Parte concreta<br/>· binding<br/>· service y port"]
    C -.->|binding refiere portType| B
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

WSDL 2.0 utiliza `description`, `interface` y `endpoint` en lugar de `definitions`, `portType` y `port`. No dispone del elemento independiente `message` de 1.1; utiliza tipos de elemento y patrones de intercambio. Admite bindings SOAP y HTTP.

### 8.2. Implementación y generación

<mark>JAX-WS (Java API for XML Web Services), actualmente Jakarta XML Web Services, implementa SOAP</mark>. Utilizaba <mark>`javax.jws` y `javax.xml.ws`; Jakarta XML Web Services 4.0 usa `jakarta.jws` y `jakarta.xml.ws`</mark>. El <mark>JDK 11 retiró estas API y herramientas integradas</mark>.

| Herramienta o anotación | Función |
| --- | --- |
| <mark>`wsimport`</mark> | <mark>Generar clases y clientes Java a partir de WSDL.</mark> |
| <mark>`wsgen`</mark> | <mark>Generar artefactos de servicio desde Java.</mark> |
| <mark>`xjc`</mark> | <mark>Generar clases Java a partir de XSD (JAXB).</mark> |
| <mark>`@WebService`</mark> | <mark>Declara servicio o interfaz.</mark> |
| <mark>`@WebMethod`</mark> | <mark>Personaliza operación.</mark> |
| <mark>`@WebParam` / `@WebResult`</mark> | <mark>Mapea parámetros / resultados.</mark> |
| <mark>`@RequestWrapper` / `@ResponseWrapper`</mark> | <mark>Personaliza envolventes.</mark> |
| <mark>`@WebServiceClient`</mark> | <mark>Identifica clase cliente de servicio.</mark> |

`serviceName` y `portName` identifican servicio y puerto; `endpointInterface` identifica interfaz Java; `wsdlLocation` localiza contrato. En .NET Framework, ASMX suele publicar WSDL mediante `?wsdl`; WCF publica metadatos si se configura.

### 8.3. UDDI y descubrimiento

<mark>UDDI (Universal Description, Discovery and Integration) especifica registros de servicios, públicos o privados.</mark>

| Clasificación | Información |
| --- | --- |
| <mark>Páginas blancas</mark> | <mark>Identidad y contacto de proveedores.</mark> |
| <mark>Páginas amarillas</mark> | <mark>Categorías y clasificaciones.</mark> |
| <mark>Páginas verdes</mark> | <mark>Información técnica de acceso.</mark> |

| Estructura | Función |
| --- | --- |
| <mark>`businessEntity`</mark> | <mark>Entidad proveedora.</mark> |
| <mark>`businessService`</mark> | <mark>Servicio lógico.</mark> |
| <mark>`bindingTemplate`</mark> | <mark>Información técnica de acceso.</mark> |
| <mark>`tModel`</mark> | <mark>Modelo o referencia técnica reutilizable.</mark> |
| <mark>`publisherAssertion`</mark> | <mark>Relaciones entre entidades.</mark> |

JAXR (Java API for XML Registries) era la API histórica Java EE para registros XML. WSIL (Web Services Inspection Language) permite descubrir servicios mediante documentos XML de inspección distribuidos, frente al registro UDDI. WS-I define interoperabilidad, no descubrimiento.

### 8.4. Extensiones WS-*

| Especificación | Finalidad |
| --- | --- |
| <mark>WS-Addressing</mark> | <mark>Direccionamiento de mensajes independiente del transporte.</mark> |
| <mark>WS-Security</mark> | <mark>Tokens, firma y cifrado de mensajes SOAP.</mark> |
| <mark>WS-Policy</mark> | <mark>Capacidades y requisitos mediante políticas.</mark> |
| <mark>WS-ReliableMessaging</mark> | <mark>Secuencias y confirmaciones para entrega fiable.</mark> |
| <mark>WS-Coordination</mark> | <mark>Coordinación de actividades distribuidas.</mark> |
| <mark>WS-AtomicTransaction</mark> | <mark>Transacciones atómicas compatibles.</mark> |
| <mark>WS-Federation</mark> | <mark>Federación de identidades entre dominios de confianza.</mark> |
| <mark>WS-Trust</mark> | <mark>Emisión e intercambio de tokens.</mark> |
| <mark>WS-SecureConversation</mark> | <mark>Contextos de seguridad de mensajes.</mark> |

<mark>WS-Security puede proteger elementos de mensajes a través de intermediarios, frente a TLS que protege cada canal. Su bloque `Security` dentro de Header admite:</mark>

| Elemento o perfil | Función |
| --- | --- |
| <mark>`UsernameToken`</mark> | <mark>Identidad de usuario y prueba de contraseña cuando procede.</mark> |
| <mark>`BinarySecurityToken`</mark> | <mark>Token binario, como certificado X.509 o Kerberos según perfil.</mark> |
| <mark>SAML Token Profile</mark> | <mark>Afirmaciones SAML.</mark> |
| <mark>XML Signature</mark> | <mark>Firma e integridad de elementos.</mark> |
| <mark>XML Encryption</mark> | <mark>Cifrado de elementos.</mark> |
| <mark>`Timestamp`</mark> | <mark>Vigencia y control de repetición.</mark> |

## 9. REST y APIs HTTP

### 9.1. Restricciones

<mark><u>REST</u> (Representational State Transfer) es un estilo arquitectónico formulado por Roy Fielding en su tesis doctoral de 2000. No es un protocolo ni exige JSON.</mark>

| Restricción | Función |
| --- | --- |
| <mark>Cliente/servidor</mark> | <mark>Separación de responsabilidades.</mark> |
| <mark>Stateless</mark> | <mark>Solicitudes autosuficientes.</mark> |
| <mark>Caché</mark> | <mark>Reutilización controlada de respuestas.</mark> |
| <mark>Interfaz uniforme</mark> | <mark>Contratos generales de interacción.</mark> |
| <mark>Sistema por capas</mark> | <mark>Permite intermediarios.</mark> |
| <mark>Code on demand</mark> | <mark>Transferir código ejecutable al cliente; única restricción opcional.</mark> |

La interfaz uniforme incluye identificación de recursos, manipulación mediante representaciones, mensajes autodescriptivos y HATEOAS (Hypermedia as the Engine of Application State). HATEOAS permite descubrir transiciones mediante enlaces y controles de hipermedia. Por ejemplo, la representación de una solicitud pendiente puede incluir un enlace para cancelarla; si ya está resuelta, la acción no está disponible y el enlace puede omitirse. Una petición sin estado de sesión previo puede consultar o cambiar el estado del recurso: stateless se refiere a la interacción, no a que el servidor carezca de datos.

El <u>modelo de madurez de Richardson</u> distingue cuatro niveles de una API HTTP. El nivel 0 trata las peticiones como llamadas remotas (RPC). El nivel 1 identifica recursos, el nivel 2 aplica la semántica de los métodos y códigos de estado HTTP y el nivel 3 incorpora controles de hipermedia.

### 9.2. Operaciones, parches y errores

| CRUD | Operación habitual |
| --- | --- |
| <mark>Create</mark> | <mark>`POST /api/alumnos`</mark> |
| <mark>Read</mark> | <mark>`GET /api/alumnos/A1`</mark> |
| <mark>Update completo</mark> | <mark>`PUT /api/alumnos/A1`</mark> |
| <mark>Update parcial</mark> | <mark>`PATCH /api/alumnos/A1`</mark> |
| <mark>Delete</mark> | <mark>`DELETE /api/alumnos/A1`</mark> |

<mark>La creación puede responder 201 y `Location: /api/alumnos/A5`. Los filtros y paginación forman parte del contrato, no de HTTP. Una tarea larga puede devolver 202 y proporcionar un recurso de seguimiento.</mark>

| Formato de parche | Características |
| --- | --- |
| <mark>JSON Patch (RFC 6902)</mark> | <mark>Operaciones `add`, `remove`, `replace`, `move`, `copy` y `test`; tipo `application/json-patch+json`.</mark> |
| <mark>JSON Merge Patch (RFC 7396)</mark> | <mark>Documento con cambios; `null` elimina miembros de objetos; tipo `application/merge-patch+json`.</mark> |

Ejemplo JSON Patch que modifica el nombre:

```json
[
  {"op": "replace", "path": "/nombre", "value": "Eva"}
]
```

Problem Details (RFC 9457, sustituye RFC 7807) define errores estructurados con tipo `application/problem+json` y campos como `type`, `title`, `status`, `detail` e `instance`. No sustituye el estado HTTP.

### 9.3. Descripción e implementación

<mark>OpenAPI Specification (OAS) describe interfaces HTTP. Swagger 2.0 es la denominación histórica anterior; Swagger UI representa el contrato y otras herramientas generan documentación o clientes.</mark>

| Elemento OpenAPI 3.1 | Función |
| --- | --- |
| <mark>`openapi` / `info`</mark> | <mark>Versión de especificación / información de API.</mark> |
| <mark>`servers`</mark> | <mark>Direcciones base.</mark> |
| <mark>`paths`</mark> | <mark>Rutas y operaciones.</mark> |
| <mark>`parameters`</mark> | <mark>Parámetros de ruta, consulta, cabecera o cookie.</mark> |
| <mark>`requestBody` / `responses`</mark> | <mark>Contenido de entrada / respuestas.</mark> |
| <mark>`components`</mark> | <mark>Esquemas y objetos reutilizables.</mark> |
| <mark>`security`</mark> | <mark>Requisitos de seguridad.</mark> |

Otras descripciones: RAML (RESTful API Modeling Language, habitualmente YAML), WADL (Web Application Description Language, XML) y WSDL 2.0 con binding HTTP. Una descripción no implementa un servicio ni garantiza REST.

| Anotación Jakarta REST (JAX-RS) | Función |
| --- | --- |
| <mark>`@Path`</mark> | <mark>Ruta del recurso.</mark> |
| <mark>`@GET`, `@POST`, `@PUT`, `@DELETE`, `@PATCH`</mark> | <mark>Método HTTP.</mark> |
| <mark>`@Consumes` / `@Produces`</mark> | <mark>Medios admitidos de petición / respuesta.</mark> |
| <mark>`@PathParam` / `@QueryParam`</mark> | <mark>Variable de ruta / consulta.</mark> |
| <mark>`@HeaderParam` / `@CookieParam`</mark> | <mark>Parámetro de cabecera / de cookie.</mark> |
| <mark>`@MatrixParam`</mark> | <mark>Valor de un parámetro de matriz (`;clave=valor`) del último segmento coincidente de la ruta.</mark> |
| <mark>`@FormParam` / `@DefaultValue` / `@Context`</mark> | <mark>Formulario / valor alternativo / contexto.</mark> |

JAX-RS es una API de programación, no REST. Define componentes para exponer servicios HTTP en Java.

### 9.4. SOAP frente a REST

| Criterio | SOAP | REST sobre HTTP |
| --- | --- | --- |
| <mark>Naturaleza</mark> | <mark>Marco protocolario.</mark> | <mark>Estilo arquitectónico.</mark> |
| <mark>Interacción</mark> | <mark>Mensajes y operaciones.</mark> | <mark>Recursos y representaciones.</mark> |
| <mark>Formato</mark> | <mark>XML con sobre.</mark> | <mark>JSON, XML u otros.</mark> |
| <mark>Contrato habitual</mark> | <mark>WSDL.</mark> | <mark>OpenAPI.</mark> |
| <mark>Transporte</mark> | <mark>HTTP u otros bindings.</mark> | <mark>Habitualmente HTTP.</mark> |
| <mark>Seguridad</mark> | <mark>TLS y extensiones de mensaje.</mark> | <mark>TLS y esquemas de autenticación.</mark> |
| <mark>Estado</mark> | <mark>Según contrato.</mark> | <mark>Stateless.</mark> |

<mark>SOAP no garantiza seguridad, transacciones ni fiabilidad sin los mecanismos correspondientes. REST no es necesariamente más rápido.</mark>

## 10. Otros modelos de servicios

### 10.1. gRPC y Protocol Buffers

<mark>gRPC es un framework RPC originado en Google que normalmente utiliza HTTP/2 y Protocol Buffers.</mark> Los archivos `.proto` describen mensajes y servicios. Las herramientas generan código cliente y servidor. El cliente puede fijar un plazo límite de espera por llamada (deadline). Si vence antes de recibir respuesta, el estado para el cliente es `DEADLINE_EXCEEDED`.

| Modalidad | Intercambio |
| --- | --- |
| <mark>Unary</mark> | <mark>Una solicitud y una respuesta.</mark> |
| <mark>Server streaming</mark> | <mark>Solicitud y flujo de respuestas.</mark> |
| <mark>Client streaming</mark> | <mark>Flujo de solicitudes y respuesta.</mark> |
| <mark>Bidirectional streaming</mark> | <mark>Flujos en ambos sentidos.</mark> |

En Kubernetes, CRI (Container Runtime Interface) define la interfaz gRPC entre kubelet y el runtime de contenedores. Los navegadores pueden requerir gRPC-Web.

### 10.2. GraphQL

<mark>GraphQL es un lenguaje de consulta y modelo de ejecución de APIs sobre esquema tipado, originado en Facebook. El consumidor selecciona campos y los resolvers obtienen sus valores.</mark>

| Operación | Función |
| --- | --- |
| <mark>Query</mark> | <mark>Consulta datos.</mark> |
| <mark>Mutation</mark> | <mark>Modifica datos según esquema.</mark> |
| <mark>Subscription</mark> | <mark>Suscripción a actualizaciones.</mark> |

Apollo Client es una biblioteca cliente JavaScript; Lighthouse integra GraphQL en Laravel. GraphQL no es un SGBD ni ORM; suele usar un endpoint HTTP, sin que la especificación imponga un número fijo. La respuesta puede combinar `data` y `errors`. Requiere autorización por objeto y campo y límites de complejidad.

### 10.3. Comunicación continua y otros protocolos

| Mecanismo | Operación |
| --- | --- |
| <mark>Polling</mark> | <mark>Consultas periódicas del cliente.</mark> |
| <mark>Long polling</mark> | <mark>Mantiene petición abierta hasta datos o timeout y vuelve a solicitar.</mark> |
| <mark>SSE (Server-Sent Events)</mark> | <mark>Flujo unidireccional del servidor al cliente; `text/event-stream`, EventSource.</mark> |
| <mark>WebSocket</mark> | <mark>Comunicación bidireccional persistente (RFC 6455).</mark> |
| <mark>Webhook</mark> | <mark>Petición HTTP iniciada por servidor ante un evento.</mark> |

<mark>WebSocket sobre HTTP/1.1 negocia Upgrade y recibe 101 Switching Protocols; después intercambia tramas. `ws` y `wss` identifican conexiones sin y con TLS. Webhooks requieren autenticar el origen y controlar reintentos.</mark>

| Tecnología | Función |
| --- | --- |
| <mark>XML-RPC</mark> | <mark>RPC mediante XML sobre HTTP.</mark> |
| <mark>JSON-RPC</mark> | <mark>RPC mediante JSON.</mark> |
| <mark>OData</mark> | <mark>Convenciones HTTP de datos y consultas.</mark> |
| <mark>AsyncAPI</mark> | <mark>Descripción de interfaces orientadas a mensajes.</mark> |

## 11. Seguridad y operación

### 11.1. Identidad, autorización y transporte

<mark>HTTPS protege HTTP mediante TLS. Aporta confidencialidad, integridad y autenticación del servidor en su configuración habitual. mTLS autentica también al cliente mediante certificado.</mark>

| Mecanismo | Función |
| --- | --- |
| <mark>HTTP Basic</mark> | <mark>Credenciales codificadas en Base64; necesita canal protegido.</mark> |
| <mark>API key</mark> | <mark>Identifica consumidor según contrato.</mark> |
| <mark>Bearer token</mark> | <mark>Credencial utilizable por su poseedor.</mark> |
| <mark>OAuth 2.0 (RFC 6749)</mark> | <mark>Autorización delegada.</mark> |
| <mark>OpenID Connect (OIDC)</mark> | <mark>Identidad y autenticación sobre OAuth 2.0.</mark> |
| <mark>SAML</mark> | <mark>Afirmaciones XML de identidad y atributos.</mark> |

OAuth 2.0 distingue propietario del recurso, cliente, servidor de autorización y servidor de recursos. Access token accede a recursos; refresh token permite solicitar nuevos tokens cuando se concede. OIDC añade ID token para el cliente, distinto del access token.

En OpenID Connect Discovery, el documento `/.well-known/openid-configuration` publica metadatos del proveedor, incluidos los endpoints de autorización y token y la URI de las claves públicas. Keycloak es un proveedor de identidad de código abierto con inicio de sesión único y soporte de OpenID Connect y SAML 2.0.

PKCE (Proof Key for Code Exchange, RFC 7636) vincula el canje del código de autorización con la solicitud original: se envía un challenge y posteriormente el code verifier correspondiente. El servidor comprueba su coincidencia. RFC 9700 recoge buenas prácticas de seguridad OAuth, incluida la prohibición del flujo de contraseña del propietario del recurso.

### 11.2. JWT

<mark>JWT (JSON Web Token) representa afirmaciones (claims), no un protocolo de autenticación</mark>. Un <mark>JWT firmado con JWS (JSON Web Signature) compacto contiene tres segmentos Base64url separados por puntos: Header, Payload y Signature</mark>. <mark>JWE (JSON Web Encryption) proporciona cifrado y su representación compacta contiene cinco segmentos</mark>.

| Claim | Significado |
| --- | --- |
| <mark>`iss`</mark> | <mark>Emisor.</mark> |
| <mark>`sub`</mark> | <mark>Sujeto.</mark> |
| <mark>`aud`</mark> | <mark>Destinatarios previstos.</mark> |
| <mark>`exp`</mark> | <mark>Expiración.</mark> |
| <mark>`nbf`</mark> | <mark>Instante anterior al cual no debe aceptarse.</mark> |
| <mark>`iat`</mark> | <mark>Emisión.</mark> |
| <mark>`jti`</mark> | <mark>Identificador.</mark> |

Los valores temporales usan NumericDate (segundos desde la época Unix). HS256 utiliza HMAC; RS256 y ES256, firmas asimétricas. Se valida protección criptográfica, algoritmos permitidos, emisor, audiencia y vigencia requeridos. Base64url no cifra. OAuth puede utilizar tokens opacos o JWT; los claims no equivalen automáticamente a permisos.

### 11.3. Seguridad de APIs

| Riesgo | Control |
| --- | --- |
| <mark>Acceso a objetos ajenos</mark> | <mark>Autorización por recurso.</mark> |
| <mark>Inyección y XXE</mark> | <mark>Parámetros, validación y desactivación de entidades XML externas innecesarias.</mark> |
| <mark>XSS / CSRF</mark> | <mark>Codificación y protección antifalsificación cuando procede.</mark> |
| <mark>Abuso de recursos</mark> | <mark>Cuotas, límites de tamaño y frecuencia.</mark> |
| <mark>Robo de credenciales</mark> | <mark>TLS, secretos protegidos y no registrar tokens.</mark> |
| <mark>Webhook falso o repetido</mark> | <mark>Autenticación, integridad y control de repetición.</mark> |

<mark>CORS (Cross-Origin Resource Sharing) regula el acceso del navegador a respuestas de otros orígenes (esquema, host y puerto). No sustituye la autorización.</mark>

### 11.4. Escalado y observabilidad

<mark>Escalado vertical (scale up) aumenta recursos de una instancia; horizontal (scale out) añade instancias. Un balanceador de carga reparte solicitudes mediante round robin, menor número de conexiones u otros criterios; health checks identifican instancias aptas.</mark>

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
    A["Clientes"] --> B["Balanceador"]
    B --> C["Aplicación 1"]
    B --> D["Aplicación 2"]
    C --> E["Datos compartidos"]
    D --> E
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>Un proxy directo representa a los clientes ante los servidores; un proxy inverso recibe solicitudes en nombre de los servidores internos.</mark> El balanceo de nivel 4 utiliza información de transporte, como direcciones y puertos; el de nivel 7 interpreta protocolos de aplicación, como HTTP. La afinidad de sesión (sticky sessions) dirige las solicitudes de un cliente a la misma instancia, pero no protege frente a su caída. Guardar la sesión en un almacenamiento compartido o diseñar solicitudes autosuficientes facilita distribuir la carga entre instancias. Un balanceador sin redundancia puede convertirse en un punto único de fallo (SPOF).

| Elemento | Función |
| --- | --- |
| Logs | Eventos de ejecución. |
| Métricas | Latencia, tráfico, errores y saturación. |
| Trazado distribuido | Correlacionar operaciones de una misma petición entre servicios. |
| Correlation ID | Asociar eventos de una interacción. |
| Health checks | Comprobar disponibilidad y aptitud. |
| SLA / SLO | Acuerdo de nivel de servicio / objetivo medible. |

La latencia mide el tiempo de respuesta y el throughput (rendimiento o tasa de procesamiento) mide la cantidad de trabajo por unidad de tiempo. El percentil 95 (p95) de latencia indica un valor que aproximadamente el 95 % de las observaciones no supera. Si p95 es 200 ms, cerca del 95 % de las solicitudes tarda como máximo 200 ms.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [OMG: CORBA](https://www.omg.org/spec/CORBA/).
- [OMG: BPMN](https://www.omg.org/spec/BPMN/).
- [W3C: Web Services Architecture](https://www.w3.org/TR/ws-arch/).
- [W3C: SOAP 1.1](https://www.w3.org/TR/2000/NOTE-SOAP-20000508/).
- [W3C: SOAP 1.2, parte 1](https://www.w3.org/TR/soap12/).
- [W3C: SOAP 1.2, parte 2](https://www.w3.org/TR/soap12-part2/).
- [W3C: WSDL 1.1](https://www.w3.org/TR/wsdl.html).
- [W3C: WSDL 2.0](https://www.w3.org/TR/wsdl20/).
- [OASIS: UDDI 3.0.2](https://www.oasis-open.org/committees/uddi-spec/doc/spec/v3/uddi-v3.0.2-20041019.htm).
- [OASIS: WS-BPEL 2.0](https://docs.oasis-open.org/wsbpel/2.0/OS/wsbpel-v2.0-OS.html).
- [OASIS: WS-Security SOAP Message Security 1.1.1](https://docs.oasis-open.org/wss-m/wss/v1.1.1/os/wss-SOAPMessageSecurity-v1.1.1-os.html).
- [W3C: WS-Addressing](https://www.w3.org/TR/ws-addr-core/).
- [W3C: WS-Policy](https://www.w3.org/TR/ws-policy/).
- [Roy Fielding: Architectural Styles and the Design of Network-based Software Architectures, capítulo 5](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm).
- [Microsoft Learn — Diseño de API web y modelo de madurez de Richardson](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design).
- [Microsoft Learn — Patrón Cache-Aside](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside).
- [IETF: RFC 3986, URI](https://www.rfc-editor.org/rfc/rfc3986).
- [IETF: RFC 9110, semántica HTTP](https://www.rfc-editor.org/rfc/rfc9110).
- [IETF: RFC 9111, caché HTTP](https://www.rfc-editor.org/rfc/rfc9111).
- [IETF: RFC 9112, HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112).
- [IETF: RFC 9113, HTTP/2](https://www.rfc-editor.org/rfc/rfc9113).
- [IETF: RFC 9114, HTTP/3](https://www.rfc-editor.org/rfc/rfc9114).
- [IETF: RFC 9000, QUIC](https://www.rfc-editor.org/rfc/rfc9000).
- [IETF: RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846).
- [IETF: RFC 6455, WebSocket](https://www.rfc-editor.org/rfc/rfc6455).
- [IETF: RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259).
- [IETF: RFC 5789, PATCH](https://www.rfc-editor.org/rfc/rfc5789).
- [IETF: RFC 6902, JSON Patch](https://www.rfc-editor.org/rfc/rfc6902).
- [IETF: RFC 7396, JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396).
- [IETF: RFC 9457, Problem Details](https://www.rfc-editor.org/rfc/rfc9457).
- [IETF: RFC 6749, OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749).
- [IETF: RFC 9700, buenas prácticas OAuth 2.0](https://www.rfc-editor.org/rfc/rfc9700).
- [IETF: RFC 7519, JWT](https://www.rfc-editor.org/rfc/rfc7519).
- [OpenID Foundation: OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html).
- [OpenAPI Initiative: OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.html).
- [gRPC: conceptos y arquitectura](https://grpc.io/docs/what-is-grpc/core-concepts/).
- [GraphQL: especificación](https://spec.graphql.org/).
- [OASIS: AMQP 1.0](https://docs.oasis-open.org/amqp/core/v1.0/os/amqp-core-overview-v1.0-os.html).
- [OASIS: MQTT 5.0](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html).
- [WHATWG: Server-sent events](https://html.spec.whatwg.org/multipage/server-sent-events.html).
- [OWASP: API Security](https://owasp.org/www-project-api-security/).
- [OASIS: WS-I Basic Profile 1.2](https://docs.oasis-open.org/ws-brsp/BasicProfile/v1.2/BasicProfile-v1.2.html).
- [W3C: MTOM](https://www.w3.org/TR/soap12-mtom/).
- [W3C: WSDL 2.0, bindings y extensiones](https://www.w3.org/TR/wsdl20-adjuncts/).
- [W3C: WADL, propuesta de miembros](https://www.w3.org/submissions/wadl/).
- [Oracle: wsimport del JDK 8](https://docs.oracle.com/javase/8/docs/technotes/tools/windows/wsimport.html).
- [Jakarta EE: Jakarta XML Web Services 4.0](https://jakarta.ee/specifications/xml-web-services/4.0/).
- [Jakarta EE: Jakarta RESTful Web Services 3.1](https://jakarta.ee/specifications/restful-ws/3.1/jakarta-restful-ws-spec-3.1).
- [Jakarta REST 3.1: anotación MatrixParam](https://jakarta.ee/specifications/restful-ws/3.1/apidocs/jakarta.ws.rs/jakarta/ws/rs/matrixparam).
- [IETF: RFC 8725, buenas prácticas JWT](https://www.rfc-editor.org/rfc/rfc8725).
- [Kubernetes: Container Runtime Interface](https://kubernetes.io/docs/concepts/containers/cri/).
- [IETF: RFC 7636, PKCE](https://www.rfc-editor.org/rfc/rfc7636).
- [OpenID Foundation: OpenID Connect Discovery 1.0](https://openid.net/specs/openid-connect-discovery-1_0.html).
- [Keycloak: protocolos e inicio de sesión único](https://www.keycloak.org/).
- [OASIS: WS-Federation 1.2](https://docs.oasis-open.org/wsfed/federation/v1.2/os/ws-federation-1.2-spec-os.html).
