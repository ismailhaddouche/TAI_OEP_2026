# Test III.6. Arquitectura de sistemas cliente/servidor y multicapas: componentes y operación. Arquitecturas de servicios web y protocolos asociados.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** ¿Cuál de estos métodos HTTP es idempotente, pero no seguro por su semántica estándar?

- a) HEAD.
- b) PUT.
- c) GET.
- d) OPTIONS.

**2.** Un contrato WSDL 1.1 debe reunir las operaciones del servicio sin indicar aún cómo se transportan los mensajes. Seleccione el elemento que agrupa esa interfaz abstracta.

- a) `portType`
- b) `binding`
- c) `service`
- d) `port`

**3.** ¿Qué estándar OASIS describe procesos ejecutables de servicios web?

- a) WS-BPEL 2.0.
- b) WS-Addressing.
- c) WSDL 2.0.
- d) BPMN exclusivamente.

**4.** ¿Qué combinación de estilo y uso de un binding SOAP en WSDL 1.1 trata el cuerpo como documento y usa el esquema en vez de las reglas de codificación SOAP?

- a) Document/literal.
- b) RPC/encoded wrapped.
- c) Document/encoded.
- d) RPC/encoded.

**5.** ¿Qué tipo de medio corresponde a JSON Merge Patch?

- a) `application/merge-patch+json`
- b) `application/soap+xml`
- c) `application/json-patch+json`
- d) `application/problem+json`

**6.** ¿Qué organismo mantiene BPMN?

- a) OMG.
- b) OASIS exclusivamente.
- c) ECMA.
- d) IETF.

**7.** Un cliente hace un `GET` condicional con `If-None-Match`; la etiqueta de su copia coincide con la versión actual. Indique el código con el que el servidor señala que no necesita retransmitir la representación.

- a) 301.
- b) 206.
- c) 304.
- d) 204.

**8.** ¿Qué extensión WS-* proporciona propiedades de direccionamiento de mensajes independientes del transporte?

- a) WS-Addressing.
- b) WS-Security.
- c) WS-Policy.
- d) WS-Trust.

**9.** ¿Qué elementos son obligatorios en un Fault de SOAP 1.2?

- a) Role y Detail.
- b) Code y Reason.
- c) faultcode y faultstring.
- d) Node y Role.

**10.** En un diseño se asigna a un componente la coordinación del flujo; en otro, los participantes colaboran sin ese coordinador. Señale la opción que distingue la orquestación de la coreografía.

- a) La coreografía exige siempre un coordinador global.
- b) Ambas son protocolos de transporte.
- c) La orquestación solo utiliza UDP.
- d) La orquestación utiliza un coordinador; la coreografía distribuye la coordinación entre participantes.

**11.** Una petición ha finalizado correctamente y como resultado se ha creado un recurso. Señale el código de respuesta que expresa esa creación.

- a) 202.
- b) 201.
- c) 206.
- d) 204.

**12.** Un recurso admite JSON en una operación, pero la petición indica un tipo de medio XML que la operación no admite. Indique el código HTTP pertinente.

- a) 413.
- b) 415.
- c) 406.
- d) 409.

**13.** ¿Qué categoría de páginas de UDDI contiene información técnica de acceso a los servicios?

- a) Amarillas.
- b) Verdes.
- c) Blancas.
- d) Azules.

**14.** En WSDL 1.1 ya se han definido las operaciones abstractas. Se necesita concretar el protocolo y el formato de los mensajes. El elemento que contiene esa especificación es:

- a) `message`
- b) `portType`
- c) `types`
- d) `binding`

**15.** Al ejecutar una consulta GraphQL debe obtenerse el valor de uno de los campos seleccionados. Identifique el componente encargado de obtener ese valor.

- a) Stub de CORBA.
- b) Resolver.
- c) Broker.
- d) Serializer exclusivamente.

**16.** ¿Qué lenguaje de CORBA describe interfaces independientes del lenguaje de implementación?

- a) CQL.
- b) OQL.
- c) IDL.
- d) WSDL exclusivamente.

**17.** Una aplicación publica un intermediario al que se conectan los clientes externos; este actúa en nombre de los servidores internos y les reenvía las peticiones. Se trata de un:

- a) Proxy inverso.
- b) Stub local exclusivamente.
- c) Proxy directo del cliente.
- d) Controlador JDBC.

**18.** El cliente no debe acceder directamente al gestor de datos. En la arquitectura clásica de tres niveles, el componente intermedio que ejecuta la lógica de la aplicación es:

- a) Servidor de aplicaciones.
- b) Controlador de dominio.
- c) Servidor de archivos exclusivamente.
- d) Servidor DNS exclusivamente.

**19.** ¿Qué tecnología emplea registros distribuidos de eventos organizados en particiones?

- a) JAX-WS.
- b) Apache Kafka.
- c) Hibernate ORM.
- d) Apache Tomcat.

**20.** Una petición pasa por varios servicios. Se quieren correlacionar las operaciones de esa petición para localizar dónde se produjo la espera. Seleccione la técnica de observabilidad.

- a) Partición vertical.
- b) Desnormalización.
- c) Trazado distribuido.
- d) Serialización XML.

**21.** Una solución utiliza un solo componente sin réplica ni alternativa. Si ese componente falla, todo el servicio deja de funcionar. Indique la sigla que identifica este riesgo de arquitectura.

- a) SLA.
- b) SLO.
- c) SPOF.
- d) SDN.

**22.** ¿Qué tecnología permite invocar métodos de objetos remotos Java?

- a) JDBC.
- b) JPA.
- c) JNDI.
- d) RMI.

**23.** ¿Sobre qué protocolo de transporte se basa HTTP/3?

- a) RTP.
- b) TCP directamente.
- c) SCTP.
- d) QUIC.

**24.** Un servidor de origen exige autenticación y devuelve un código que le obliga a incluir al menos un desafío en `WWW-Authenticate`. Identifique ese código.

- a) 407.
- b) 403.
- c) 404.
- d) 401.

**25.** ¿Qué mecanismo OAuth protege el intercambio de un código de autorización mediante un verificador y un desafío?

- a) JWS.
- b) PKCE.
- c) CORS.
- d) JWK.

**26.** ¿Qué patrón coordina transacciones locales mediante acciones compensatorias?

- a) Cache Aside.
- b) Saga.
- c) Circuit Breaker.
- d) Two-phase locking.

**27.** En una URI con ruta, consulta y la referencia `#resultado`, el navegador no envía al servidor esta última al solicitar el recurso. Seleccione cómo se denomina esa parte de la URI.

- a) Fragmento.
- b) Consulta.
- c) Autoridad.
- d) Ruta.

**28.** Un cliente conoce el `ETag` de una versión de un recurso. Para que el servidor modifique el recurso solo si sigue coincidiendo esa etiqueta, el cliente incluye:

- a) If-Modified-Since.
- b) If-Match.
- c) If-None-Match exclusivamente como condición de coincidencia.
- d) Last-Modified.

**29.** La garantía de una cola contempla que un mensaje pueda llegar repetido, pero excluye que se pierda dentro de las condiciones cubiertas. Identifique esa semántica de entrega.

- a) Exactly-once como ausencia de duplicados en el ámbito garantizado.
- b) At-least-once.
- c) Best effort exclusivamente.
- d) At-most-once.

**30.** ¿Cuál de estos métodos HTTP es seguro e idempotente por su semántica estándar?

- a) HEAD.
- b) PATCH.
- c) POST.
- d) DELETE.

**31.** ¿Qué RFC de la serie HTTP 9110–9114 especifica el almacenamiento en caché?

- a) RFC 9113.
- b) RFC 9114.
- c) RFC 9110.
- d) RFC 9111.

**32.** ¿Cuál de las restricciones de REST tiene carácter opcional?

- a) Code on demand.
- b) Stateless.
- c) Interfaz uniforme.
- d) Sistema por capas.

**33.** Un servicio tiene varias instancias y se quiere repartir el tráfico entre las que estén disponibles. Seleccione el componente que puede usar comprobaciones de salud para esa distribución.

- a) ORM.
- b) Compilador JIT.
- c) Registro UDDI exclusivamente.
- d) Balanceador de carga.

**34.** ¿Qué extensión WS-* expresa requisitos y capacidades mediante políticas?

- a) WS-Coordination.
- b) WS-Policy.
- c) WS-ReliableMessaging.
- d) WS-AtomicTransaction.

**35.** ¿Qué herramienta representa interactivamente la descripción de una API OpenAPI?

- a) JConsole.
- b) Wireshark exclusivamente.
- c) Swagger UI.
- d) Apache Maven.

**36.** Una aplicación utiliza OAuth 2.0 y, además de delegar acceso, necesita un protocolo estándar para autenticar al usuario y obtener su identidad. Seleccione el protocolo.

- a) OpenAPI.
- b) WS-Policy.
- c) OpenID Connect.
- d) Kerberos exclusivamente.

**37.** ¿Qué cabecera identifica históricamente la acción en el binding HTTP de SOAP 1.1?

- a) Accept-Action.
- b) Content-Location.
- c) SOAPAction.
- d) Action obligatoriamente como cabecera HTTP propia.

**38.** ¿Qué organismo publicó SOAP 1.2 como recomendación?

- a) W3C.
- b) IETF.
- c) OMG.
- d) ECMA.

**39.** Al inspeccionar un mensaje SOAP, su versión se distingue por el espacio de nombres del elemento raíz. Indique ese elemento.

- a) Body.
- b) Envelope.
- c) Fault.
- d) Header.

**40.** ¿Qué protocolo adapta GIOP a TCP/IP?

- a) AMQP.
- b) JRMP.
- c) SOAP.
- d) IIOP.

**41.** Tras crear un recurso, el servidor HTTP quiere indicar su URI en una cabecera de la respuesta. Seleccione la cabecera destinada a esa referencia.

- a) Location.
- b) Host.
- c) Origin.
- d) Referer.

**42.** ¿Qué tipo de cliente concentra la mayor parte del procesamiento en el servidor?

- a) Fat client.
- b) Peer autónomo.
- c) Thin client.
- d) Thick client.

**43.** En una llamada gRPC tanto el cliente como el servidor deben poder enviar varios mensajes, cada uno a través de su propio flujo. Seleccione la modalidad correspondiente.

- a) Client streaming exclusivamente.
- b) Server streaming exclusivamente.
- c) Bidirectional streaming.
- d) Unary.

**44.** ¿Qué atributo de SOAP 1.2 exige procesar un bloque de cabecera dirigido al nodo o generar un fallo si no se comprende?

- a) relay.
- b) mustUnderstand.
- c) role.
- d) encodingStyle.

**45.** ¿Qué siglas identifican la arquitectura que organiza capacidades de negocio mediante servicios con contratos explícitos?

- a) SAML.
- b) SOA.
- c) SNA.
- d) SCSI.

**46.** ¿Qué estructura UDDI representa una especificación o referencia técnica reutilizable?

- a) `businessService`
- b) `businessEntity`
- c) `publisherAssertion`
- d) `tModel`

**47.** ¿Qué RFC define JSON Patch?

- a) RFC 7396.
- b) RFC 6902.
- c) RFC 9457.
- d) RFC 8259.

**48.** ¿Qué RFC define Problem Details para APIs HTTP y sustituye a RFC 7807?

- a) RFC 3986.
- b) RFC 8259.
- c) RFC 5789.
- d) RFC 9457.

**49.** Un cliente envía `If-Match` en una petición `PUT`, pero la etiqueta ya no coincide y el servidor rechaza la petición por esa precondición. Indique el código de respuesta.

- a) 412.
- b) 409.
- c) 415.
- d) 422.

**50.** ¿Qué lenguaje de descripción de APIs REST se denomina RESTful API Modeling Language?

- a) RAML.
- b) WSDL.
- c) WADL.
- d) BPEL.

**51.** ¿Qué mecanismo de compresión de cabeceras utiliza HTTP/3?

- a) QPACK.
- b) Brotli obligatoriamente.
- c) DEFLATE obligatoriamente.
- d) HPACK.

**52.** ¿Qué siglas identifican un objeto destinado principalmente a transferir datos entre componentes?

- a) DTO.
- b) DDL.
- c) DAO.
- d) DIP.

**53.** Además del contenido principal, un mensaje SOAP puede incorporar extensiones y metadatos de procesamiento. Indique en qué elemento opcional van.

- a) Envelope como sección separada.
- b) Header.
- c) Body.
- d) Fault.

**54.** ¿Qué mecanismo permite negociar un protocolo de aplicación durante el establecimiento de TLS?

- a) SNI exclusivamente.
- b) ALPN.
- c) ARP.
- d) OCSP.

**55.** ¿Qué interfaz de Kubernetes utiliza gRPC entre kubelet y el runtime de contenedores?

- a) CNI.
- b) CSI.
- c) OCI Image Specification.
- d) CRI.

**56.** Una API recibe una petición de generación de informe y la acepta para su procesamiento posterior. Cuando responde, el informe todavía no está terminado. Indique el código HTTP que expresa esa situación.

- a) 200.
- b) 202.
- c) 304.
- d) 201.

**57.** Un cliente HTTP abre una petición que el servidor retiene hasta que haya novedades o venza un plazo. Al recibir la respuesta vuelve a abrir otra. Esta técnica se denomina:

- a) Polling periódico de respuesta inmediata.
- b) RPC unario necesariamente.
- c) Long polling.
- d) WebSocket como intercambio de tramas.

**58.** ¿Qué diferencia existe entre una capa lógica y un nivel de despliegue (tier)?

- a) Ambos términos exigen siempre idéntica distribución física.
- b) Cada capa exige un equipo físico propio.
- c) La capa agrupa responsabilidades; el nivel separa entornos de ejecución.
- d) El nivel identifica exclusivamente una interfaz gráfica.

**59.** Al diseñar un servicio `stateless`, se establece cómo manejar el estado de una petición a otra. Seleccione la afirmación que describe ese diseño.

- a) No puede acceder a datos persistentes.
- b) No puede utilizar conexiones TCP.
- c) No depende de estado conversacional de solicitudes anteriores conservado en el servidor.
- d) No admite autenticación.

**60.** Después de varios fallos de una dependencia, un servicio deja de llamarla temporalmente y comprueba más adelante si se ha recuperado. Identifique el patrón aplicado.

- a) Bulkhead.
- b) Transactional Outbox.
- c) Circuit Breaker.
- d) Retry exclusivamente.

**61.** ¿Qué framework RPC utiliza habitualmente HTTP/2 y Protocol Buffers?

- a) SOAP 1.1 necesariamente.
- b) GraphQL.
- c) JNDI.
- d) gRPC.

**62.** ¿Qué extensión WS-* establece mecanismos de secuencias y confirmaciones para entrega fiable?

- a) WS-Trust.
- b) WS-Inspection.
- c) WS-SecureConversation.
- d) WS-ReliableMessaging.

**63.** ¿Quién formuló REST en su tesis doctoral de 2000?

- a) Tim Berners-Lee.
- b) Roy Fielding.
- c) Robert C. Martin.
- d) James Gosling.

**64.** ¿Qué término designa la preparación de argumentos para su transmisión mediante una llamada remota?

- a) Sharding.
- b) Polling.
- c) Marshalling.
- d) Caching.

**65.** ¿Qué pareja de códigos de fallo básicos corresponde a SOAP 1.2, en lugar de Client y Server de SOAP 1.1?

- a) Sender y Receiver.
- b) Consumer y Provider.
- c) Request y Response.
- d) Input y Output.

**66.** Se asignan recursos separados a dos subsistemas para que el agotamiento de uno no deje al otro sin capacidad. Indique el patrón de aislamiento.

- a) Service Discovery.
- b) Saga.
- c) Adapter.
- d) Bulkhead.

**67.** ¿Qué organismo mantiene CORBA?

- a) OMG.
- b) OASIS.
- c) W3C.
- d) IETF.

**68.** El código de negocio define contratos para la entrada y la salida, y se conecta a HTTP o a la base de datos mediante componentes que pueden sustituirse sin modificar el dominio. Seleccione la arquitectura.

- a) Arquitectura cliente pesado.
- b) Arquitectura hexagonal.
- c) Modelo OSI.
- d) Arquitectura de pizarra.

**69.** ¿Qué tecnología histórica de Microsoft extiende COM para la comunicación distribuida?

- a) DCOM.
- b) XAML.
- c) CLR.
- d) ADO.NET.

**70.** ¿Qué mecanismo optimiza la transmisión de contenido binario lógico de mensajes SOAP mediante XOP y paquetes MIME?

- a) WS-Policy.
- b) WADL.
- c) MTOM.
- d) UDDI.

**71.** El dominio necesita consultar y guardar entidades sin conocer el almacén que las persiste. Señale el patrón que ofrece esas operaciones desde la perspectiva del dominio.

- a) View Helper.
- b) Front Controller.
- c) Intercepting Filter.
- d) Repository.

**72.** Una operación Jakarta REST admite contenidos de petición de un tipo de medio concreto. La anotación que permite declarar los tipos aceptados es:

- a) `@Consumes`
- b) `@HeaderParam`
- c) `@Produces`
- d) `@PathParam`

**73.** ¿Qué marco de autorización delegada se define originalmente en RFC 6749?

- a) OpenID Connect exclusivamente.
- b) OAuth 2.0.
- c) SAML 2.0.
- d) TLS 1.3.

**74.** ¿Qué modalidad clásica cliente/servidor sitúa la presentación y la lógica en el cliente y la gestión de datos en el servidor?

- a) Presentación distribuida.
- b) Bases de datos distribuidas.
- c) Presentación remota.
- d) Gestión de datos remota.

**75.** ¿Qué elemento de HTTP/1.1 indica el número de octetos del contenido cuando se utiliza para delimitarlo?

- a) Accept-Length.
- b) Content-Type.
- c) Content-Encoding.
- d) Content-Length.

**76.** ¿Qué elemento de WSDL 1.1 asocia un binding con una dirección de acceso?

- a) `types`
- b) `definitions`
- c) `port`
- d) `message`

**77.** Se añade al esquema de GraphQL una operación para cambiar la dirección de un cliente. Indique el tipo que permite exponer esa modificación.

- a) `subscription`
- b) `query`
- c) `mutation`
- d) `fragment`

**78.** ¿Qué claim registrado de JWT representa el instante de expiración?

- a) `iat`
- b) `exp`
- c) `nbf`
- d) `jti`

**79.** ¿Qué elemento WS-Security puede transportar un certificado X.509 conforme al perfil correspondiente?

- a) UsernameToken exclusivamente.
- b) Fault.
- c) BinarySecurityToken.
- d) Timestamp.

**80.** El servicio confirma un cambio de negocio y registra un evento pendiente en la misma transacción local. Otro proceso publicará el evento más tarde. Identifique el patrón aplicado.

- a) Event sourcing necesariamente.
- b) Transactional Outbox.
- c) API Gateway.
- d) CQRS necesariamente.

**81.** ¿Qué mecanismo de compresión de cabeceras utiliza HTTP/2?

- a) QPACK.
- b) GZIP obligatoriamente.
- c) HPACK.
- d) LZW.

**82.** ¿Qué estándar OASIS se denomina Advanced Message Queuing Protocol?

- a) MQTT.
- b) JMS.
- c) STOMP.
- d) AMQP.

**83.** ¿Qué componente de CORBA intermedia las solicitudes a objetos distribuidos?

- a) EJB.
- b) JVM.
- c) ESB necesariamente.
- d) ORB.

**84.** Una descripción OpenAPI 3.1 repite el mismo esquema en varias operaciones. Indique el elemento donde se puede definir una vez como objeto reutilizable.

- a) `paths`
- b) `servers`
- c) `info`
- d) `components`

**85.** ¿Qué extensión identifica los ficheros de definición de mensajes y servicios de Protocol Buffers?

- a) `.xsd`
- b) `.raml`
- c) `.proto`
- d) `.wsdl`

**86.** ¿Qué protocolo ligero de publicación/suscripción se utiliza especialmente en IoT?

- a) JDBC.
- b) IIOP.
- c) MQTT.
- d) WSDL.

**87.** ¿Qué tipo de medio HTTP corresponde a SOAP 1.2?

- a) `application/json`
- b) `application/wsdl+xml`
- c) text/xml como tipo propio de SOAP 1.2
- d) `application/soap+xml`

**88.** ¿Qué tecnología de integración facilita el enrutamiento y transformación de mensajes y la adaptación de protocolos mediante un bus?

- a) ESB.
- b) ORM.
- c) DNS.
- d) CDN.

**89.** Un servidor abre un flujo Server-Sent Events para enviar actualizaciones al navegador. Seleccione el valor de `Content-Type` de la respuesta.

- a) `text/event-stream`
- b) `application/soap+xml`
- c) `application/grpc`
- d) `text/websocket`

**90.** ¿Qué RFC especifica HTTP/2?

- a) RFC 9114.
- b) RFC 9112.
- c) RFC 9113.
- d) RFC 9000.

**91.** ¿Qué siglas identifican la utilización de hipermedia como motor del estado de la aplicación?

- a) WADL.
- b) SOAP.
- c) CRUD.
- d) HATEOAS.

**92.** Un servicio utiliza HTTP/2 en producción y HTTP/3 en pruebas. La interpretación de los métodos y los códigos de estado no cambia. Señale el RFC que define esa semántica común.

- a) RFC 9111.
- b) RFC 9114.
- c) RFC 9110.
- d) RFC 9112.

**93.** ¿Qué elemento de WSDL 2.0 sustituye funcionalmente a portType de WSDL 1.1?

- a) `endpoint`
- b) `interface`
- c) `service`
- d) `description`

**94.** Un cliente HTTP prefiere recibir JSON y quiere expresar qué formatos de respuesta puede aceptar, sin describir el contenido de su propia petición. Seleccione la cabecera adecuada.

- a) Accept.
- b) Content-Type.
- c) Allow.
- d) Content-Encoding.

**95.** Para exponer varias APIs se quiere un punto común que pueda autenticar a los consumidores y aplicarles cuotas. Indique el componente que cumple esa función.

- a) API Gateway.
- b) DNS resolver.
- c) Message Store.
- d) Data Mapper.

**96.** ¿Qué claim registrado de JWT identifica a los destinatarios previstos del token?

- a) `iss`
- b) `iat`
- c) `sub`
- d) `aud`

**97.** ¿Qué RFC especifica WebSocket?

- a) RFC 9000.
- b) RFC 6749.
- c) RFC 6455.
- d) RFC 9114.

**98.** ¿Qué biblioteca cliente JavaScript se asocia a GraphQL?

- a) Jersey.
- b) Metro.
- c) Axis2.
- d) Apollo Client.

**99.** ¿Qué elemento de WSDL 2.0 corresponde al punto de acceso que en WSDL 1.1 se denomina port?

- a) `message`
- b) `interface`
- c) `types`
- d) `endpoint`

**100.** ¿Qué extensión de seguridad permite firmar o cifrar elementos de un mensaje SOAP con independencia de la protección de cada canal de transporte?

- a) WS-Policy exclusivamente.
- b) WS-Addressing.
- c) WS-Security.
- d) MTOM.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 26 | B | 51 | A | 76 | C |
| 2 | A | 27 | A | 52 | A | 77 | C |
| 3 | A | 28 | B | 53 | B | 78 | B |
| 4 | A | 29 | B | 54 | B | 79 | C |
| 5 | A | 30 | A | 55 | D | 80 | B |
| 6 | A | 31 | D | 56 | B | 81 | C |
| 7 | C | 32 | A | 57 | C | 82 | D |
| 8 | A | 33 | D | 58 | C | 83 | D |
| 9 | B | 34 | B | 59 | C | 84 | D |
| 10 | D | 35 | C | 60 | C | 85 | C |
| 11 | B | 36 | C | 61 | D | 86 | C |
| 12 | B | 37 | C | 62 | D | 87 | D |
| 13 | B | 38 | A | 63 | B | 88 | A |
| 14 | D | 39 | B | 64 | C | 89 | A |
| 15 | B | 40 | D | 65 | A | 90 | C |
| 16 | C | 41 | A | 66 | D | 91 | D |
| 17 | A | 42 | C | 67 | A | 92 | C |
| 18 | A | 43 | C | 68 | B | 93 | B |
| 19 | B | 44 | B | 69 | A | 94 | A |
| 20 | C | 45 | B | 70 | C | 95 | A |
| 21 | C | 46 | D | 71 | D | 96 | D |
| 22 | D | 47 | B | 72 | A | 97 | C |
| 23 | D | 48 | D | 73 | B | 98 | D |
| 24 | D | 49 | A | 74 | D | 99 | D |
| 25 | B | 50 | A | 75 | D | 100 | C |
