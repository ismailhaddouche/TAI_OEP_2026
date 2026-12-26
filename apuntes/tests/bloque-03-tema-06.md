# Test III.6. Arquitectura de sistemas cliente/servidor y multicapas: componentes y operación. Arquitecturas de servicios web y protocolos asociados.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** ¿Cuál de estos métodos HTTP es idempotente, pero no seguro por su semántica estándar?

- a) HEAD.
- b) PUT.
- c) OPTIONS.
- d) GET.

**2.** Un contrato WSDL 1.1 debe reunir las operaciones del servicio sin indicar aún cómo se transportan los mensajes. Seleccione el elemento que agrupa esa interfaz abstracta.

- a) `portType`
- b) `binding`
- c) `service`
- d) `port`

**3.** ¿Qué estándar OASIS describe procesos ejecutables de servicios web?

- a) WS-Addressing.
- b) BPMN.
- c) WS-BPEL 2.0.
- d) WSDL 2.0.

**4.** ¿Qué combinación de estilo y uso de un binding SOAP en WSDL 1.1 trata el cuerpo como documento y usa el esquema en vez de las reglas de codificación SOAP?

- a) Document/literal.
- b) RPC/encoded wrapped.
- c) RPC/encoded.
- d) Document/encoded.

**5.** ¿Qué tipo de medio corresponde a JSON Merge Patch?

- a) `application/problem+json`
- b) `application/soap+xml`
- c) `application/merge-patch+json`
- d) `application/json-patch+json`

**6.** Dos equipos acuerdan los tipos, operaciones y errores de un servicio antes de implementar el servidor. La implementación deberá ajustarse a esa descripción. ¿Qué enfoque siguen?

- a) Code-first.
- b) Circuit breaker.
- c) Descubrimiento dinámico.
- d) Contract-first.

**7.** Un cliente hace un `GET` condicional con `If-None-Match`; la etiqueta de su copia coincide con la versión actual. Indique el código con el que el servidor señala que no necesita retransmitir la representación.

- a) 301.
- b) 204.
- c) 206.
- d) 304.

**8.** ¿Qué extensión WS-* proporciona propiedades de direccionamiento de mensajes independientes del transporte?

- a) WS-Policy.
- b) WS-Addressing.
- c) WS-Trust.
- d) WS-Security.

**9.** ¿Qué elementos son obligatorios en un Fault de SOAP 1.2?

- a) Role y Detail.
- b) Node y Role.
- c) faultcode y faultstring.
- d) Code y Reason.

**10.** ¿Qué distingue la orquestación de la coreografía en un flujo de trabajo entre servicios?

- a) La orquestación dirige el flujo desde un coordinador y la coreografía lo distribuye entre los participantes.
- b) La coreografía dirige el flujo desde un coordinador y la orquestación lo distribuye entre los participantes.
- c) La orquestación requiere un coordinador por participante y la coreografía un coordinador por evento.
- d) La orquestación y la coreografía dependen de un coordinador distinto para cada etapa del flujo.

**11.** Una petición ha finalizado correctamente y como resultado se ha creado un recurso. Señale el código de respuesta que expresa esa creación.

- a) 202.
- b) 204.
- c) 206.
- d) 201.

**12.** Un recurso admite JSON en una operación, pero la petición indica un tipo de medio XML que la operación no admite. Indique el código HTTP pertinente.

- a) 413.
- b) 409.
- c) 406.
- d) 415.

**13.** ¿Qué categoría de páginas de UDDI contiene información técnica de acceso a los servicios?

- a) Azules.
- b) Amarillas.
- c) Verdes.
- d) Blancas.

**14.** En WSDL 1.1 ya se han definido las operaciones abstractas. Se necesita concretar el protocolo y el formato de los mensajes. El elemento que contiene esa especificación es:

- a) `types`
- b) `portType`
- c) `binding`
- d) `message`

**15.** Al ejecutar una consulta GraphQL debe obtenerse el valor de uno de los campos seleccionados. Identifique el componente encargado de obtener ese valor.

- a) Stub de CORBA.
- b) Broker.
- c) Serializer.
- d) Resolver.

**16.** Dos aplicaciones CORBA se implementan en lenguajes distintos y deben compartir la descripción de sus interfaces. El lenguaje previsto para definir ese contrato es el siguiente:

- a) WSDL.
- b) IDL.
- c) CQL.
- d) OQL.

**17.** Una aplicación publica un intermediario al que se conectan los clientes externos; este actúa en nombre de los servidores internos y les reenvía las peticiones. Se trata de un:

- a) Controlador JDBC.
- b) Proxy directo del cliente.
- c) Proxy inverso.
- d) Stub local.

**18.** El cliente no debe acceder directamente al gestor de datos. En la arquitectura clásica de tres niveles, el componente intermedio que ejecuta la lógica de la aplicación es:

- a) Servidor de aplicaciones.
- b) Controlador de dominio.
- c) Servidor de archivos.
- d) Servidor DNS.

**19.** ¿Qué tecnología emplea registros distribuidos de eventos organizados en particiones?

- a) Apache Kafka.
- b) JAX-WS.
- c) Hibernate ORM.
- d) Apache Tomcat.

**20.** Una petición pasa por varios servicios. Se quieren correlacionar las operaciones de esa petición para localizar dónde se produjo la espera. Seleccione la técnica de observabilidad.

- a) Serialización XML.
- b) Partición vertical.
- c) Trazado distribuido.
- d) Desnormalización.

**21.** Una solución utiliza un solo componente sin réplica ni alternativa. Si ese componente falla, todo el servicio deja de funcionar. Indique la sigla que identifica este riesgo de arquitectura.

- a) SPOF.
- b) SLA.
- c) SLO.
- d) SDN.

**22.** ¿Qué tecnología permite invocar métodos de objetos remotos Java?

- a) JDBC.
- b) JNDI.
- c) RMI.
- d) JPA.

**23.** ¿Sobre qué protocolo de transporte se basa HTTP/3?

- a) RTP.
- b) SCTP.
- c) TCP directamente.
- d) QUIC.

**24.** Un servidor de origen exige autenticación y devuelve un código que le obliga a incluir al menos un desafío en `WWW-Authenticate`. Identifique ese código.

- a) 403.
- b) 407.
- c) 404.
- d) 401.

**25.** ¿Qué mecanismo OAuth protege el intercambio de un código de autorización mediante un verificador y un desafío?

- a) CORS.
- b) PKCE.
- c) JWS.
- d) JWK.

**26.** ¿Qué patrón coordina transacciones locales mediante acciones compensatorias?

- a) Cache Aside.
- b) Two-phase locking.
- c) Saga.
- d) Circuit Breaker.

**27.** En una URI con ruta, consulta y la referencia `#resultado`, el navegador no envía al servidor esta última al solicitar el recurso. Seleccione cómo se denomina esa parte de la URI.

- a) Ruta.
- b) Fragmento.
- c) Autoridad.
- d) Consulta.

**28.** Un cliente conoce el `ETag` de una versión de un recurso. Para que el servidor modifique el recurso solo si sigue coincidiendo esa etiqueta, el cliente incluye:

- a) Last-Modified.
- b) If-None-Match.
- c) If-Match.
- d) If-Modified-Since.

**29.** La garantía de una cola contempla que un mensaje pueda llegar repetido, pero excluye que se pierda dentro de las condiciones cubiertas. Identifique esa semántica de entrega.

- a) Best effort.
- b) At-least-once.
- c) At-most-once.
- d) Exactly-once como ausencia de duplicados en el ámbito garantizado.

**30.** Una API limita las peticiones y quiere indicar al cliente cuánto debe esperar antes de intentar otra solicitud. ¿Qué cabecera de respuesta puede comunicar ese plazo?

- a) `Age`.
- b) `ETag`.
- c) `If-Match`.
- d) `Retry-After`.

**31.** Una aplicación busca los datos de un expediente en caché. Si la entrada falta, los lee de la base de datos, guarda el resultado en caché y lo devuelve. ¿Qué patrón sigue?

- a) Transactional outbox.
- b) Cache-aside.
- c) Bulkhead.
- d) Circuit breaker.

**32.** ¿Cuál de las restricciones de REST tiene carácter opcional?

- a) Interfaz uniforme.
- b) Sistema por capas.
- c) Code on demand.
- d) Stateless.

**33.** Un servicio tiene varias instancias y se quiere repartir el tráfico entre las que estén disponibles. Seleccione el componente que puede usar comprobaciones de salud para esa distribución.

- a) Registro UDDI.
- b) Compilador JIT.
- c) Balanceador de carga.
- d) ORM.

**34.** ¿Qué extensión WS-* expresa requisitos y capacidades mediante políticas?

- a) WS-ReliableMessaging.
- b) WS-AtomicTransaction.
- c) WS-Policy.
- d) WS-Coordination.

**35.** ¿Qué herramienta representa interactivamente la descripción de una API OpenAPI?

- a) Wireshark.
- b) Apache Maven.
- c) Swagger UI.
- d) JConsole.

**36.** Una aplicación utiliza OAuth 2.0 y, además de delegar acceso, necesita un protocolo estándar para autenticar al usuario y obtener su identidad. Seleccione el protocolo.

- a) WS-Policy.
- b) OpenAPI.
- c) Kerberos.
- d) OpenID Connect.

**37.** ¿Qué cabecera identifica históricamente la acción en el binding HTTP de SOAP 1.1?

- a) SOAPAction.
- b) Content-Location.
- c) Accept-Action.
- d) Action como cabecera HTTP propia.

**38.** ¿Qué organismo publicó SOAP 1.2 como recomendación?

- a) OMG.
- b) W3C.
- c) IETF.
- d) ECMA.

**39.** Al inspeccionar un mensaje SOAP, su versión se distingue por el espacio de nombres del elemento raíz. Indique ese elemento.

- a) Envelope.
- b) Fault.
- c) Body.
- d) Header.

**40.** ¿Qué protocolo adapta GIOP a TCP/IP?

- a) JRMP.
- b) SOAP.
- c) AMQP.
- d) IIOP.

**41.** Tras crear un recurso, el servidor HTTP quiere indicar su URI en una cabecera de la respuesta. Seleccione la cabecera destinada a esa referencia.

- a) Origin.
- b) Host.
- c) Referer.
- d) Location.

**42.** ¿Qué tipo de cliente concentra la mayor parte del procesamiento en el servidor?

- a) Thin client.
- b) Thick client.
- c) Peer autónomo.
- d) Fat client.

**43.** En una llamada gRPC tanto el cliente como el servidor deben poder enviar varios mensajes, cada uno a través de su propio flujo. Seleccione la modalidad correspondiente.

- a) Client streaming.
- b) Unary.
- c) Server streaming.
- d) Bidirectional streaming.

**44.** ¿Qué atributo de SOAP 1.2 exige procesar un bloque de cabecera dirigido al nodo o generar un fallo si no se comprende?

- a) relay.
- b) encodingStyle.
- c) role.
- d) mustUnderstand.

**45.** ¿Qué siglas identifican la arquitectura que organiza capacidades de negocio mediante servicios con contratos explícitos?

- a) SOA.
- b) SCSI.
- c) SNA.
- d) SAML.

**46.** ¿Qué estructura UDDI representa una especificación o referencia técnica reutilizable?

- a) `businessService`
- b) `businessEntity`
- c) `publisherAssertion`
- d) `tModel`

**47.** ¿Qué RFC define JSON Patch?

- a) RFC 9457.
- b) RFC 7396.
- c) RFC 8259.
- d) RFC 6902.

**48.** ¿Qué RFC define Problem Details para APIs HTTP y sustituye a RFC 7807?

- a) RFC 3986.
- b) RFC 5789.
- c) RFC 9457.
- d) RFC 8259.

**49.** Un cliente envía `If-Match` en una petición `PUT`, pero la etiqueta ya no coincide y el servidor rechaza la petición por esa precondición. Indique el código de respuesta.

- a) 422.
- b) 412.
- c) 409.
- d) 415.

**50.** ¿Qué lenguaje de descripción de APIs REST se denomina RESTful API Modeling Language?

- a) WSDL.
- b) RAML.
- c) BPEL.
- d) WADL.

**51.** Un servicio reintenta una operación que ha fallado temporalmente. Se desea que cada intento espere más que el anterior para aliviar la carga sobre la dependencia. ¿Qué estrategia aplica?

- a) Tiempo de espera fijo por llamada.
- b) Aislamiento por grupos de recursos.
- c) Reintento con backoff.
- d) Reintento inmediato en cada fallo.

**52.** ¿Qué siglas identifican un objeto destinado principalmente a transferir datos entre componentes?

- a) DTO.
- b) DDL.
- c) DAO.
- d) DIP.

**53.** Además del contenido principal, un mensaje SOAP puede incorporar extensiones y metadatos de procesamiento. Indique en qué elemento opcional van.

- a) Envelope como sección separada.
- b) Body.
- c) Fault.
- d) Header.

**54.** Una consulta GraphQL puede devolver algunos campos aunque se haya producido un error al resolver otro. ¿En qué miembros de la respuesta se comunican conjuntamente los resultados parciales y el error?

- a) `data` y `schema`.
- b) `data` y `errors`.
- c) `result` y `errorCode`.
- d) `extensions` y `operationName`.

**55.** Al invocar un servicio gRPC, el cliente quiere fijar el instante límite hasta el que está dispuesto a esperar la respuesta. ¿Qué mecanismo expresa ese límite por llamada?

- a) Keepalive.
- b) Health check.
- c) Deadline.
- d) Client streaming.

**56.** Una API acepta una petición de generación de informe y la deja en cola. La respuesta se limita a comunicar que la petición se procesará más adelante. ¿Qué código HTTP expresa esa aceptación?

- a) 202.
- b) 304.
- c) 201.
- d) 200.

**57.** Un cliente HTTP abre una petición que el servidor retiene hasta que haya novedades o venza un plazo. Al recibir la respuesta vuelve a abrir otra. Esta técnica se denomina:

- a) RPC unario.
- b) Polling periódico de respuesta inmediata.
- c) Long polling.
- d) WebSocket como intercambio de tramas.

**58.** Un sistema separa presentación, negocio y datos en el código, pero despliega todos esos componentes en una única máquina virtual. Señale la diferencia entre capa lógica y nivel de despliegue que permite describirlo correctamente.

- a) La capa agrupa responsabilidades; el nivel separa entornos de ejecución.
- b) La capa lógica y el nivel de despliegue coinciden con la misma separación entre equipos.
- c) El nivel identifica la interfaz gráfica y la capa identifica el servidor físico.
- d) Cada capa exige un equipo físico propio.

**59.** Al diseñar un servicio `stateless`, se establece cómo manejar el estado de una petición a otra. Seleccione la afirmación que describe ese diseño.

- a) El servidor reconstruye cada petición a partir de la sesión que dejó la anterior.
- b) El servidor conserva el contexto de la conversación mientras siga abierta la conexión.
- c) Cada petición aporta solo los cambios sobre el estado de sesión previo.
- d) Cada petición aporta el contexto necesario para procesarla de forma independiente.

**60.** Después de varios fallos de una dependencia, un servicio deja de llamarla temporalmente y comprueba más adelante si se ha recuperado. Identifique el patrón aplicado.

- a) Circuit Breaker.
- b) Retry.
- c) Transactional Outbox.
- d) Bulkhead.

**61.** ¿Qué framework RPC utiliza habitualmente HTTP/2 y Protocol Buffers?

- a) GraphQL.
- b) SOAP 1.1.
- c) gRPC.
- d) JNDI.

**62.** ¿Qué extensión WS-* establece mecanismos de secuencias y confirmaciones para entrega fiable?

- a) WS-Inspection.
- b) WS-SecureConversation.
- c) WS-ReliableMessaging.
- d) WS-Trust.

**63.** ¿Quién formuló REST en su tesis doctoral de 2000?

- a) Tim Berners-Lee.
- b) Roy Fielding.
- c) Robert C. Martin.
- d) James Gosling.

**64.** ¿Qué término designa la preparación de argumentos para su transmisión mediante una llamada remota?

- a) Caching.
- b) Marshalling.
- c) Polling.
- d) Sharding.

**65.** ¿Qué pareja de códigos de fallo básicos corresponde a SOAP 1.2, en lugar de Client y Server de SOAP 1.1?

- a) Sender y Receiver.
- b) Request y Response.
- c) Input y Output.
- d) Consumer y Provider.

**66.** Se asignan recursos separados a dos subsistemas para que el agotamiento de uno no deje al otro sin capacidad. Indique el patrón de aislamiento.

- a) Service Discovery.
- b) Saga.
- c) Bulkhead.
- d) Adapter.

**67.** Un cliente remoto agota el tiempo de espera al invocar un procedimiento. Sin un mecanismo adicional de confirmación, ¿qué puede concluir sobre la ejecución en el servidor?

- a) Que el servidor descartó necesariamente la solicitud antes de ejecutarla.
- b) Que no puede determinar si el servidor llegó a ejecutar el procedimiento.
- c) Que el servidor terminó la operación antes de que expirara la espera.
- d) Que el servidor deshizo la operación al agotarse el tiempo en el cliente.

**68.** El código de negocio define contratos para la entrada y la salida, y se conecta a HTTP o a la base de datos mediante componentes que pueden sustituirse sin modificar el dominio. Seleccione la arquitectura.

- a) Modelo OSI.
- b) Arquitectura cliente pesado.
- c) Arquitectura hexagonal.
- d) Arquitectura de pizarra.

**69.** ¿Qué tecnología histórica de Microsoft extiende COM para la comunicación distribuida?

- a) DCOM.
- b) CLR.
- c) XAML.
- d) ADO.NET.

**70.** Un servicio SOAP intercambia documentos binarios voluminosos y se quiere evitar que toda su representación en base64 viaje escrita dentro del XML manteniendo el modelo lógico del mensaje. Indique el mecanismo de optimización basado en XOP que permite realizarlo.

- a) WS-Policy.
- b) WADL.
- c) UDDI.
- d) MTOM.

**71.** El dominio necesita consultar y guardar entidades sin conocer el almacén que las persiste. Señale el patrón que ofrece esas operaciones desde la perspectiva del dominio.

- a) Intercepting Filter.
- b) Front Controller.
- c) View Helper.
- d) Repository.

**72.** Una API REST envía errores mediante un objeto con campos `type`, `title`, `status` y `detail`. ¿Qué tipo de medio identifica este formato en JSON?

- a) `application/problem+json`.
- b) `application/json-patch+json`.
- c) `application/merge-patch+json`.
- d) `application/schema+json`.

**73.** ¿Qué marco de autorización delegada se define originalmente en RFC 6749?

- a) TLS 1.3.
- b) OAuth 2.0.
- c) OpenID Connect.
- d) SAML 2.0.

**74.** ¿Qué modalidad clásica cliente/servidor sitúa la presentación y la lógica en el cliente y la gestión de datos en el servidor?

- a) Gestión de datos remota.
- b) Presentación remota.
- c) Bases de datos distribuidas.
- d) Presentación distribuida.

**75.** ¿Qué elemento de HTTP/1.1 indica el número de octetos del contenido cuando se utiliza para delimitarlo?

- a) Content-Encoding.
- b) Accept-Length.
- c) Content-Type.
- d) Content-Length.

**76.** Una descripción WSDL 1.1 ya contiene la definición abstracta de las operaciones y un `binding`. Para indicar una dirección concreta en la que se encuentra disponible ese binding, se añade al servicio el elemento:

- a) `types`
- b) `definitions`
- c) `message`
- d) `port`

**77.** Se añade al esquema de GraphQL una operación para cambiar la dirección de un cliente. Indique el tipo que permite exponer esa modificación.

- a) `query`
- b) `mutation`
- c) `subscription`
- d) `fragment`

**78.** Un servicio decide si ha vencido un JWT comparando la hora actual con una de sus declaraciones registradas. Indique cuál debe consultar.

- a) `jti`
- b) `iat`
- c) `exp`
- d) `nbf`

**79.** ¿Qué elemento WS-Security puede transportar un certificado X.509 conforme al perfil correspondiente?

- a) Timestamp.
- b) Fault.
- c) BinarySecurityToken.
- d) UsernameToken.

**80.** El servicio confirma un cambio de negocio y registra un evento pendiente en la misma transacción local. Otro proceso publicará el evento más tarde. Identifique el patrón aplicado.

- a) CQRS.
- b) API Gateway.
- c) Event sourcing.
- d) Transactional Outbox.

**81.** Un contrato REST permite acceder a recursos identificados mediante URI. ¿Qué regla de diseño concuerda con la interfaz uniforme de REST?

- a) Definir una sesión de servidor que recuerde todas las peticiones del cliente.
- b) Sustituir los métodos HTTP por operaciones codificadas en un único método.
- c) Usar métodos HTTP con su semántica y representaciones de los recursos.
- d) Asignar una conexión persistente exclusiva a cada recurso.

**82.** ¿Qué estándar OASIS se denomina Advanced Message Queuing Protocol?

- a) MQTT.
- b) STOMP.
- c) AMQP.
- d) JMS.

**83.** ¿Qué componente de CORBA intermedia las solicitudes a objetos distribuidos?

- a) ORB.
- b) JVM.
- c) ESB.
- d) EJB.

**84.** Una descripción OpenAPI 3.1 repite el mismo esquema en varias operaciones. Indique el elemento donde se puede definir una vez como objeto reutilizable.

- a) `info`
- b) `paths`
- c) `servers`
- d) `components`

**85.** ¿Qué extensión identifica los ficheros de definición de mensajes y servicios de Protocol Buffers?

- a) `.proto`
- b) `.xsd`
- c) `.raml`
- d) `.wsdl`

**86.** ¿Qué protocolo ligero de publicación/suscripción se utiliza especialmente en IoT?

- a) MQTT.
- b) IIOP.
- c) WSDL.
- d) JDBC.

**87.** ¿Qué tipo de medio HTTP corresponde a SOAP 1.2?

- a) `application/soap+xml`
- b) `application/json`
- c) `application/wsdl+xml`
- d) `text/xml`

**88.** ¿Qué tecnología de integración facilita el enrutamiento y transformación de mensajes y la adaptación de protocolos mediante un bus?

- a) CDN.
- b) DNS.
- c) ORM.
- d) ESB.

**89.** Un servidor abre un flujo Server-Sent Events para enviar actualizaciones al navegador. Seleccione el valor de `Content-Type` de la respuesta.

- a) `text/websocket`
- b) `application/soap+xml`
- c) `text/event-stream`
- d) `application/grpc`

**90.** Un equipo quiere reunir en el buscador de registros las entradas que pertenecen a la misma petición, incluso si se generaron en servicios distintos. ¿Qué dato debe propagarse y registrarse en cada salto?

- a) El número del puerto local de cada servicio.
- b) Un identificador de correlación de la petición.
- c) El nombre de la instancia que arrancó primero.
- d) El código HTTP asignado a cada operación local.

**91.** ¿Qué siglas identifican la utilización de hipermedia como motor del estado de la aplicación?

- a) SOAP.
- b) CRUD.
- c) HATEOAS.
- d) WADL.

**92.** En una arquitectura de microservicios, solo el servicio de búsqueda necesita más capacidad. ¿Qué cambio aprovecha directamente su independencia de despliegue?

- a) Añadir instancias del servicio de búsqueda.
- b) Añadir una réplica completa de todos los servicios.
- c) Aumentar los recursos de la base de datos de todos los servicios.
- d) Trasladar la lógica de búsqueda a todos los consumidores.

**93.** ¿Qué elemento de WSDL 2.0 sustituye funcionalmente a portType de WSDL 1.1?

- a) `endpoint`
- b) `interface`
- c) `description`
- d) `service`

**94.** Un cliente HTTP prefiere recibir JSON y quiere expresar qué formatos de respuesta puede aceptar, sin describir el contenido de su propia petición. Seleccione la cabecera adecuada.

- a) Content-Type.
- b) Allow.
- c) Accept.
- d) Content-Encoding.

**95.** Para exponer varias APIs se quiere un punto común que pueda autenticar a los consumidores y aplicarles cuotas. Indique el componente que cumple esa función.

- a) API Gateway.
- b) Data Mapper.
- c) Message Store.
- d) DNS resolver.

**96.** Una API recibe un JWT bien formado y firmado, pero emitido para otra API. Para rechazarlo por no ser uno de sus destinatarios previstos, comprueba el valor del claim:

- a) `iss`
- b) `iat`
- c) `sub`
- d) `aud`

**97.** ¿Qué RFC especifica WebSocket?

- a) RFC 6455.
- b) RFC 9000.
- c) RFC 6749.
- d) RFC 9114.

**98.** ¿Qué biblioteca cliente JavaScript se asocia a GraphQL?

- a) Metro.
- b) Apollo Client.
- c) Jersey.
- d) Axis2.

**99.** ¿Qué elemento de WSDL 2.0 corresponde al punto de acceso que en WSDL 1.1 se denomina port?

- a) `message`
- b) `interface`
- c) `types`
- d) `endpoint`

**100.** ¿Qué extensión de seguridad permite firmar o cifrar elementos de un mensaje SOAP con independencia de la protección de cada canal de transporte?

- a) WS-Security.
- b) MTOM.
- c) WS-Addressing.
- d) WS-Policy.

**101.** ¿Cuál NO es una característica de los servicios REST?

- a) Utiliza métodos del protocolo HTTP de forma explícita.
- b) La solicitud no requiere que el servidor recupere información de estado de la aplicación.
- c) Son admitidos los formatos XML y JSON para la transmisión o recepción de datos.
- d) Usa la especificación UDDI para publicar y encontrar información sobre los servicios web expuestos.

**102.** Señale cuál es un estándar OASIS que define los mecanismos para establecer y compartir contextos de seguridad, y para obtener claves de contextos de seguridad:

- a) WS-Addressing
- b) WS-Federation
- c) WS-SecureConversation
- d) WS-Policy

**103.** Señale la afirmación correcta con respecto a WSIL:

- a) Es un método alternativo al descubrimiento de servicios Web.
- b) Define el modelo de programación y la arquitectura de ejecución para desplegar y buscar servicios Web en el entorno Java EE.
- c) Define un modo de publicar y encontrar información sobre servicios Web.
- d) Es una organización diseñada para promover la interoperatividad de servicios Web entre plataformas, sistemas operativos y lenguajes de programación.

**104.** ¿Cuál es una característica de los sistemas distribuidos?

- a) Falta de transparencia: un nodo no puede acceder a otros nodos del sistema y comunicarse con ellos.
- b) Procesamiento independiente: varias máquinas no pueden procesar la misma función a la vez.
- c) Escalabilidad: la capacidad computacional y de procesamiento puede escalarse hacia arriba según sea necesario cuando se añaden máquinas adicionales.
- d) Comunicación diferencial: usan nodos distintos para comunicarse y sincronizarse a través de redes independientes entre sí.

**105.** Señale la opción correcta sobre la arquitectura de servicios web REST:

- a) En la arquitectura REST, el servicio no almacena información sobre el estado del cliente entre peticiones.
- b) El uso de identificadores está basado en SOA.
- c) En la arquitectura REST, la interfaz para acceder a los recursos expuestos puede ser HTTP o FTP.
- d) Es una arquitectura no orientada a recursos.

**106.** ¿Cuál es la finalidad de WSDL 2.0, según la especificación del W3C?

- a) Ser un lenguaje XML para describir servicios web, permitiendo describir el servicio a partir de un modelo abstracto de lo que ofrece.
- b) Ser un protocolo de mensajería que define un “envelope” y reglas de codificación para invocaciones remotas.
- c) Ser un protocolo de aplicación que define métodos (GET, POST, PUT, DELETE) y códigos de estado para operar sobre recursos.
- d) Ser un protocolo de comunicación bidireccional con “handshake” y “framing” sobre TCP para tiempo real.

**107.** ¿Cuál es la última versión de SOAP (Simple Object Access Protocol)?

- a) SOAP 1.1
- b) SOAP 1.2
- c) SOAP 2.0
- d) SOAP 2.1

**108.** Señale la afirmación correcta con respecto a REST:

- a) Es un protocolo estándar de la capa de aplicación diseñado para garantizar el intercambio de mensajes NTP entre plataformas heterogéneas.
- b) Es un conjunto de principios arquitectónicos que se ajusta a las necesidades de las aplicaciones móviles y los servicios web ligeros.
- c) Es un protocolo propietario desarrollado por el consorcio W3C para sustituir las especificaciones basadas en RPC en entornos de escritorio.
- d) Es un patrón de diseño exclusivo para aplicaciones web tradicionales que prohíbe explícitamente la transferencia de datos en formatos JSON.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 28 | C | 55 | C | 82 | C |
| 2 | A | 29 | B | 56 | A | 83 | A |
| 3 | C | 30 | D | 57 | C | 84 | D |
| 4 | A | 31 | B | 58 | A | 85 | A |
| 5 | C | 32 | C | 59 | D | 86 | A |
| 6 | D | 33 | C | 60 | A | 87 | A |
| 7 | D | 34 | C | 61 | C | 88 | D |
| 8 | B | 35 | C | 62 | C | 89 | C |
| 9 | D | 36 | D | 63 | B | 90 | B |
| 10 | A | 37 | A | 64 | B | 91 | C |
| 11 | D | 38 | B | 65 | A | 92 | A |
| 12 | D | 39 | A | 66 | C | 93 | B |
| 13 | C | 40 | D | 67 | B | 94 | C |
| 14 | C | 41 | D | 68 | C | 95 | A |
| 15 | D | 42 | A | 69 | A | 96 | D |
| 16 | B | 43 | D | 70 | D | 97 | A |
| 17 | C | 44 | D | 71 | D | 98 | B |
| 18 | A | 45 | A | 72 | A | 99 | D |
| 19 | A | 46 | D | 73 | B | 100 | A |
| 20 | C | 47 | D | 74 | A | 101 | D |
| 21 | A | 48 | C | 75 | D | 102 | C |
| 22 | C | 49 | B | 76 | D | 103 | A |
| 23 | D | 50 | B | 77 | B | 104 | C |
| 24 | D | 51 | C | 78 | C | 105 | A |
| 25 | B | 52 | A | 79 | C | 106 | A |
| 26 | C | 53 | D | 80 | D | 107 | B |
| 27 | B | 54 | B | 81 | C | 108 | B |
