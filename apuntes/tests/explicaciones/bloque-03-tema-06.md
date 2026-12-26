# Anexo explicativo de tests · III.6. Arquitectura de sistemas cliente/servidor y multicapas: componentes y operación. Arquitecturas de servicios web y protocolos asociados.

[Cuestionario y solucionario](../bloque-03-tema-06.md)

## Pregunta 1 · B

`PUT` solicita crear o reemplazar el estado de un recurso, así que su semántica puede modificarlo. Repetir la misma petición tiene el mismo efecto previsto sobre el recurso que hacerla una sola vez. [RFC 9110, métodos HTTP](https://www.rfc-editor.org/rfc/rfc9110.html#section-9) · [Bloque III, tema 6, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#62-métodos-http).

## Pregunta 2 · A

En WSDL 1.1, `portType` reúne las operaciones abstractas y sus mensajes. El `binding` concreta después el protocolo y el formato de intercambio. [W3C, WSDL 1.1](https://www.w3.org/TR/wsdl.html) · [Bloque III, tema 6, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#81-wsdl).

## Pregunta 3 · C

WS-BPEL 2.0 permite describir un proceso ejecutable que coordina llamadas, decisiones y tareas entre servicios web. Es un estándar de OASIS. [OASIS, WS-BPEL 2.0](https://docs.oasis-open.org/wsbpel/2.0/OS/wsbpel-v2.0-OS.html) · [Bloque III, tema 6, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#42-orquestación-y-coreografía).

## Pregunta 4 · A

El estilo `document` lleva al cuerpo SOAP elementos de documento. El uso `literal` hace que los mensajes se ajusten al esquema declarado sin aplicar las reglas de codificación SOAP. [W3C, WSDL 1.1](https://www.w3.org/TR/wsdl.html) · [Bloque III, tema 6, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#72-binding-y-datos-binarios) · [Bloque III, tema 6, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#81-wsdl).

## Pregunta 5 · C

`application/merge-patch+json` identifica un documento de JSON Merge Patch. El formato expresa los cambios mediante una estructura JSON que el servidor combina con la representación de destino. [RFC 7396, JSON Merge Patch](https://www.rfc-editor.org/rfc/rfc7396) · [Bloque III, tema 6, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#92-operaciones-parches-y-errores).

## Pregunta 6 · D

En contract-first se define primero la interfaz que compartirán los equipos. En code-first, la descripción se obtiene a partir de la implementación. [Bloque III, tema 6, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#51-tecnologías-y-contratos).

## Pregunta 7 · D

En un `GET` con `If-None-Match`, si coincide la etiqueta, el servidor devuelve `304 Not Modified`. El cliente puede reutilizar la representación que ya tiene almacenada. [RFC 9110, peticiones condicionales](https://www.rfc-editor.org/rfc/rfc9110.html#section-13) · [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado) · [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 8 · B

WS-Addressing define propiedades de destino, acción y correlación que se adjuntan al mensaje. Su significado se conserva con independencia del transporte empleado. [W3C, WS-Addressing](https://www.w3.org/TR/ws-addr-core/) · [Bloque III, tema 6, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#84-extensiones-ws-).

## Pregunta 9 · D

El `Fault` de SOAP 1.2 exige `Code` para clasificar el fallo y `Reason` para describirlo. Elementos como `Detail` pueden añadirse si aportan información. [W3C, SOAP 1.2, parte 1](https://www.w3.org/TR/soap12-part1/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 10 · A

En la orquestación un coordinador decide qué servicios intervienen y en qué orden. En la coreografía cada participante actúa según las reglas de interacción acordadas y los eventos que recibe. [Bloque III, tema 6, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#42-orquestación-y-coreografía).

## Pregunta 11 · D

`201 Created` indica que la petición se completó y dio lugar a uno o más recursos nuevos. Si se incluye `Location`, permite identificar el recurso principal creado. [RFC 9110, códigos de estado](https://www.rfc-editor.org/rfc/rfc9110.html#section-15) · [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado) · [Bloque III, tema 6, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#92-operaciones-parches-y-errores).

## Pregunta 12 · D

`415 Unsupported Media Type` indica que la operación no admite el formato del contenido enviado. En el caso planteado, el servidor acepta JSON y rechaza el XML de la petición. [RFC 9110, códigos de estado](https://www.rfc-editor.org/rfc/rfc9110.html#section-15) · [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado) · [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 13 · C

Las páginas verdes de UDDI recogen datos técnicos para localizar e invocar servicios, como sus enlaces de acceso. Los datos de organización y su clasificación corresponden a otras categorías. [OASIS, UDDI 3.0.2](https://www.oasis-open.org/committees/uddi-spec/doc/spec/v3/uddi-v3.0.2-20041019.htm) · [Bloque III, tema 6, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#83-uddi-y-descubrimiento).

## Pregunta 14 · C

El `binding` de WSDL 1.1 toma un `portType` y concreta las reglas de intercambio para sus operaciones, incluido el protocolo y la representación de los mensajes. [W3C, WSDL 1.1](https://www.w3.org/TR/wsdl.html) · [Bloque III, tema 6, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#81-wsdl).

## Pregunta 15 · D

El resolver de un campo obtiene el valor que debe aparecer en ese lugar del resultado GraphQL. Puede tomarlo del objeto padre o solicitarlo a la fuente de datos correspondiente. [Especificación GraphQL](https://spec.graphql.org/) · [Bloque III, tema 6, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#102-graphql).

## Pregunta 16 · B

IDL describe las operaciones y tipos de una interfaz CORBA con independencia del lenguaje de implementación. Los mapeos a cada lenguaje permiten que las dos aplicaciones utilicen un contrato común. [OMG, CORBA](https://www.omg.org/spec/CORBA/) · [Bloque III, tema 6, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#32-llamadas-remotas).

## Pregunta 17 · C

El proxy inverso recibe solicitudes dirigidas a un servicio publicado y las reenvía a servidores internos. Ante el cliente, actúa como punto de entrada en nombre de esos servidores. [RFC 9110, semántica HTTP](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque III, tema 6, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#12-tipos-de-clientes-y-servidores) · [Bloque III, tema 6, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#114-escalado-y-observabilidad).

## Pregunta 18 · A

En tres niveles el servidor de aplicaciones ejecuta las reglas de negocio entre la presentación y la base de datos. El cliente solicita las operaciones a ese servidor y este accede a los datos. [Bloque III, tema 6, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#22-arquitecturas-de-uno-dos-tres-y-n-niveles).

## Pregunta 19 · A

Kafka conserva eventos en registros distribuidos organizados en temas y particiones. Cada partición permite a los consumidores seguir el orden de su propio registro. [Apache Kafka, conceptos](https://kafka.apache.org/intro) · [Bloque III, tema 6, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#33-comunicación-síncrona-y-asíncrona).

## Pregunta 20 · C

El trazado distribuido agrupa bajo un mismo identificador las operaciones de una petición a través de varios servicios. Los tiempos de cada tramo permiten localizar dónde se concentra la espera. [OpenTelemetry, propagación de contexto](https://opentelemetry.io/docs/concepts/context-propagation/) · [Bloque III, tema 6, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#114-escalado-y-observabilidad).

## Pregunta 21 · A

SPOF significa punto único de fallo. Si ese componente resulta indispensable y carece de alternativa, su fallo impide que el servicio siga funcionando. [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia) · [Bloque III, tema 6, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#114-escalado-y-observabilidad).

## Pregunta 22 · C

Java RMI proporciona invocación remota de métodos sobre objetos Java. El cliente llama a operaciones declaradas en una interfaz remota. [Oracle, Java RMI](https://docs.oracle.com/en/java/javase/17/docs/specs/rmi/index.html) · [Bloque III, tema 6, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#32-llamadas-remotas).

## Pregunta 23 · D

HTTP/3 transporta HTTP sobre QUIC. QUIC proporciona flujos independientes sobre UDP y gestiona su entrega fiable. [RFC 9114, HTTP/3](https://www.rfc-editor.org/rfc/rfc9114) · [Bloque III, tema 6, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-06.md#65-versiones-y-estándares).

## Pregunta 24 · D

Un servidor de origen que responde `401 Unauthorized` debe incluir al menos un desafío en `WWW-Authenticate`. El desafío indica uno o más esquemas de autenticación aplicables al recurso. [RFC 9110, códigos de estado](https://www.rfc-editor.org/rfc/rfc9110.html#section-15) · [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado) · [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 25 · B

PKCE vincula el código de autorización a un desafío del cliente. El servidor comprueba el verificador correspondiente cuando el cliente legítimo canjea el código. [RFC 7636, PKCE](https://www.rfc-editor.org/rfc/rfc7636) · [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 26 · C

Una saga encadena transacciones locales confirmadas de forma independiente. Si un paso falla, las acciones compensatorias corrigen los efectos previos que deban deshacerse. [Microsoft Azure, Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) · [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 27 · B

El componente situado después de `#` es el fragmento. El agente de usuario lo usa para identificar una parte o vista de la representación y lo separa antes de solicitar el recurso al servidor. [RFC 3986, fragmento de una URI](https://www.rfc-editor.org/rfc/rfc3986.html#section-3.5) · [Bloque III, tema 6, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#61-identificadores-y-mensajes).

## Pregunta 28 · C

`If-Match` condiciona la operación a que una etiqueta facilitada coincida mediante comparación fuerte con la representación seleccionada. Así se puede evitar sobrescribir un cambio posterior. [RFC 9110, peticiones condicionales](https://www.rfc-editor.org/rfc/rfc9110.html#section-13) · [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación) · [Bloque III, tema 6, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#92-operaciones-parches-y-errores).

## Pregunta 29 · B

At-least-once garantiza al menos una entrega dentro de las condiciones del sistema. Los reintentos ante incertidumbre pueden producir duplicados, por lo que un consumidor puede necesitar reconocer eventos ya tratados. [Bloque III, tema 6, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#33-comunicación-síncrona-y-asíncrona).

## Pregunta 30 · D

`Retry-After` permite comunicar cuándo conviene reintentar la solicitud, mediante una fecha HTTP o un número de segundos. [RFC 9110, § 10.2.3](https://www.rfc-editor.org/rfc/rfc9110#section-10.2.3) · [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 31 · B

En cache-aside la aplicación comprueba la caché y carga desde el almacén cuando necesita rellenarla. Los demás patrones abordan consistencia de eventos o aislamiento de fallos. [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 32 · C

Code on demand permite ampliar temporalmente el comportamiento del cliente enviándole código para ejecutar. Fielding lo presenta como una restricción opcional del estilo REST. [Roy Fielding, restricciones de REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) · [Bloque III, tema 6, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#91-restricciones).

## Pregunta 33 · C

Un balanceador distribuye las solicitudes entre las instancias disponibles. Las comprobaciones de salud le permiten excluir del reparto las instancias que no pueden atender tráfico. [Bloque III, tema 6, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#114-escalado-y-observabilidad).

## Pregunta 34 · C

WS-Policy expresa en documentos las capacidades y requisitos de una entidad de servicios web. Puede combinar afirmaciones y agruparlas en alternativas de política. [W3C, WS-Policy](https://www.w3.org/TR/ws-policy/) · [Bloque III, tema 6, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#84-extensiones-ws-).

## Pregunta 35 · C

Swagger UI interpreta una descripción OpenAPI y presenta sus operaciones, parámetros y respuestas en una interfaz navegable. También puede facilitar su prueba desde el navegador. [Documentación de Swagger UI](https://swagger.io/tools/swagger-ui/) · [Bloque III, tema 6, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#93-descripción-e-implementación).

## Pregunta 36 · D

OpenID Connect añade una capa de autenticación sobre OAuth 2.0. El cliente puede obtener un `ID Token` con información sobre la autenticación y la identidad del usuario. [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) · [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 37 · A

En el binding HTTP de SOAP 1.1, la cabecera `SOAPAction` identifica la intención de la petición. El contrato WSDL puede declarar su valor para una operación. [W3C, SOAP 1.1](https://www.w3.org/TR/2000/NOTE-SOAP-20000508/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 38 · B

W3C publicó SOAP 1.2 como Recomendación. La parte 1 especifica el marco de mensajería y la parte 2 detalla reglas complementarias, como el binding HTTP. [W3C, SOAP 1.2, parte 1](https://www.w3.org/TR/soap12-part1/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 39 · A

`Envelope` es el elemento raíz de un mensaje SOAP. El espacio de nombres de ese elemento permite distinguir un sobre SOAP 1.1 de uno SOAP 1.2. [W3C, SOAP 1.2, parte 1](https://www.w3.org/TR/soap12-part1/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 40 · D

IIOP define cómo se transportan los mensajes del protocolo general GIOP sobre TCP/IP. Así pueden interoperar objetos CORBA distribuidos. [OMG, CORBA](https://www.omg.org/spec/CORBA/) · [Bloque III, tema 6, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#32-llamadas-remotas).

## Pregunta 41 · D

En una respuesta `201 Created`, la cabecera `Location` puede identificar mediante una referencia URI el recurso principal generado por la petición. [RFC 9110, códigos de estado](https://www.rfc-editor.org/rfc/rfc9110.html#section-15) · [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado) · [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 42 · A

Un cliente ligero concentra en el servidor las tareas de proceso y mantiene en el cliente principalmente la presentación y la interacción. Esto reduce lo que debe ejecutarse en el dispositivo. [Bloque III, tema 6, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#12-tipos-de-clientes-y-servidores).

## Pregunta 43 · D

En bidirectional streaming, cliente y servidor mantienen sendos flujos de mensajes. Pueden enviar varios mensajes cada uno sin esperar a que el otro termine su flujo. [gRPC, conceptos y arquitectura](https://grpc.io/docs/what-is-grpc/core-concepts/) · [Bloque III, tema 6, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#101-grpc-y-protocol-buffers).

## Pregunta 44 · D

`mustUnderstand` indica que el nodo al que va dirigido el bloque debe entenderlo y procesarlo conforme a su semántica o generar un fallo `MustUnderstand`. [W3C, SOAP 1.2, parte 1](https://www.w3.org/TR/soap12-part1/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 45 · A

SOA significa arquitectura orientada a servicios. Organiza capacidades de negocio reutilizables que se publican mediante contratos de servicio explícitos. [Bloque III, tema 6, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#41-soa-e-integración).

## Pregunta 46 · D

Un `tModel` de UDDI identifica un modelo técnico, por ejemplo, una especificación de interfaz. Los registros pueden referenciarlo para indicar qué especificaciones cumplen. [OASIS, UDDI 3.0.2](https://www.oasis-open.org/committees/uddi-spec/doc/spec/v3/uddi-v3.0.2-20041019.htm) · [Bloque III, tema 6, § 8.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#83-uddi-y-descubrimiento).

## Pregunta 47 · D

RFC 6902 define JSON Patch como una secuencia ordenada de operaciones sobre un documento JSON. Cada operación indica su tipo y la ruta sobre la que se aplica. [RFC 6902, JSON Patch](https://www.rfc-editor.org/rfc/rfc6902) · [Bloque III, tema 6, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#92-operaciones-parches-y-errores).

## Pregunta 48 · C

RFC 9457 define Problem Details para que los errores de una API HTTP se puedan describir de forma estructurada. Sustituye la definición anterior de RFC 7807. [RFC 9457, Problem Details](https://www.rfc-editor.org/rfc/rfc9457) · [Bloque III, tema 6, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#92-operaciones-parches-y-errores).

## Pregunta 49 · B

`412 Precondition Failed` indica que no se ha cumplido la precondición enviada. Si `If-Match` no coincide y se rechaza el `PUT`, el servidor no aplica la modificación solicitada. [RFC 9110, peticiones condicionales](https://www.rfc-editor.org/rfc/rfc9110.html#section-13) · [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado) · [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 50 · B

RAML significa RESTful API Modeling Language. Permite describir recursos, métodos, parámetros y tipos de datos de una API HTTP. [Iniciativa RAML, descripción del lenguaje](https://raml.org/about-raml) · [Bloque III, tema 6, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#93-descripción-e-implementación).

## Pregunta 51 · C

El backoff aumenta la espera entre reintentos. Un tiempo de espera fijo por llamada limita su duración, pero no introduce una separación creciente entre intentos. [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 52 · A

DTO significa objeto de transferencia de datos. Agrupa los datos que necesitan viajar juntos entre componentes o niveles. [Bloque III, tema 6, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#23-patrones-de-organización).

## Pregunta 53 · D

`Header` es la sección opcional del sobre SOAP destinada a extensiones y datos de procesamiento. Sus bloques se distinguen del contenido principal que viaja en `Body`. [W3C, SOAP 1.2, parte 1](https://www.w3.org/TR/soap12-part1/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 54 · B

La respuesta de ejecución de GraphQL puede incluir `data` con los datos que pudieron resolverse y `errors` con los errores de ejecución. [Especificación GraphQL, formato de respuesta](https://spec.graphql.org/September2025/#sec-Response-Format) · [Bloque III, tema 6, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#102-graphql).

## Pregunta 55 · C

Un deadline fija el límite temporal de una llamada para el cliente. Si vence mientras espera el resultado, el cliente puede recibir `DEADLINE_EXCEEDED`. [gRPC, plazos de llamada](https://grpc.io/docs/guides/deadlines/) · [Bloque III, tema 6, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#101-grpc-y-protocol-buffers).

## Pregunta 56 · A

`202 Accepted` indica que se ha aceptado la petición para su procesamiento, pero este todavía no se ha completado. La respuesta puede facilitar un enlace para consultar el estado posterior. [RFC 9110, códigos de estado](https://www.rfc-editor.org/rfc/rfc9110.html#section-15) · [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado) · [Bloque III, tema 6, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#92-operaciones-parches-y-errores).

## Pregunta 57 · C

En long polling el servidor mantiene abierta la petición hasta tener datos o alcanzar un plazo. Tras la respuesta, el cliente inicia otra petición para seguir esperando novedades. [Bloque III, tema 6, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#103-comunicación-continua-y-otros-protocolos).

## Pregunta 58 · A

Una capa lógica agrupa responsabilidades como presentación, negocio o persistencia. Un nivel de despliegue indica dónde se ejecutan y pueden coexistir varias capas en un mismo nivel. [Bloque III, tema 6, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#21-capas-y-niveles).

## Pregunta 59 · D

Un servicio sin estado conversacional procesa cada petición con la información que esta proporciona y los datos compartidos que necesite. Su ejecución no depende de una conversación previa guardada en la instancia que responde. [Roy Fielding, restricciones de REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) · [Bloque III, tema 6, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#13-distribución-de-funciones-y-estado) · [Bloque III, tema 6, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#91-restricciones).

## Pregunta 60 · A

Circuit Breaker interrumpe temporalmente las llamadas a una dependencia tras detectar fallos repetidos. Después permite peticiones de prueba para decidir si puede restablecer las llamadas. [Microsoft Azure, Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) · [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 61 · C

gRPC es un marco de llamadas remotas que habitualmente transporta los mensajes por HTTP/2. Protocol Buffers aporta la descripción de servicios y el formato de mensajes habitual. [gRPC, conceptos y arquitectura](https://grpc.io/docs/what-is-grpc/core-concepts/) · [Bloque III, tema 6, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#101-grpc-y-protocol-buffers).

## Pregunta 62 · C

WS-ReliableMessaging agrupa mensajes en secuencias y permite confirmar qué mensajes llegaron. Esas confirmaciones sirven para gestionar la entrega fiable entre los extremos. [OASIS, WS-ReliableMessaging 1.2](https://docs.oasis-open.org/ws-rx/wsrm/200702/wsrm-1.2-spec-os.pdf) · [Bloque III, tema 6, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#84-extensiones-ws-).

## Pregunta 63 · B

Roy Fielding formuló REST en su tesis doctoral de 2000. Lo definió como un estilo arquitectónico basado en restricciones como la interfaz uniforme y la comunicación sin estado. [Roy Fielding, restricciones de REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) · [Bloque III, tema 6, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#91-restricciones).

## Pregunta 64 · B

Marshalling transforma los argumentos de una llamada remota en una representación que se puede transmitir. En el destino, el proceso inverso reconstruye los datos según el contrato. [Bloque III, tema 6, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#32-llamadas-remotas).

## Pregunta 65 · A

SOAP 1.2 utiliza `Sender` para problemas atribuibles al mensaje recibido y `Receiver` para errores del procesamiento en el receptor. Son los equivalentes funcionales de `Client` y `Server` en SOAP 1.1. [W3C, SOAP 1.2, parte 1](https://www.w3.org/TR/soap12-part1/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones).

## Pregunta 66 · C

Bulkhead separa los recursos de distintos subsistemas, por ejemplo, sus grupos de ejecución o conexiones. Si un grupo se agota, los otros pueden conservar capacidad para operar. [Microsoft Azure, Bulkhead](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) · [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 67 · B

El vencimiento del plazo informa de que el cliente no recibió el resultado a tiempo. Puede deberse a retrasos, pérdida de la solicitud o pérdida de la respuesta. [Bloque III, tema 6, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#32-llamadas-remotas).

## Pregunta 68 · C

La arquitectura hexagonal sitúa los contratos de entrada y salida en puertos. Los adaptadores conectan esos puertos con tecnologías externas como HTTP y almacenamiento. [Bloque III, tema 6, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#23-patrones-de-organización).

## Pregunta 69 · A

DCOM es la extensión distribuida del modelo de componentes COM de Microsoft. Proporciona comunicación entre objetos COM que pueden encontrarse en equipos diferentes. [Microsoft Open Specifications, DCOM](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-dcom/) · [Bloque III, tema 6, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#32-llamadas-remotas).

## Pregunta 70 · D

MTOM optimiza el envío de contenido binario lógico de SOAP usando XOP y un empaquetado MIME. El receptor puede reconstruir el contenido lógico del mensaje a partir de las partes recibidas. [W3C, SOAP MTOM](https://www.w3.org/TR/soap12-mtom/) · [Bloque III, tema 6, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#72-binding-y-datos-binarios).

## Pregunta 71 · D

Repository expone al dominio operaciones para recuperar y guardar entidades mediante un contrato orientado a ese dominio. Su implementación decide cómo comunicarse con el almacén. [Martin Fowler, Repository](https://martinfowler.com/eaaCatalog/repository.html) · [Bloque III, tema 6, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#23-patrones-de-organización).

## Pregunta 72 · A

Problem Details define `application/problem+json` para describir errores de forma estructurada. El código de estado HTTP sigue formando parte de la respuesta. [RFC 9457, § 3](https://www.rfc-editor.org/rfc/rfc9457#section-3) · [Bloque III, tema 6, § 9.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#92-operaciones-parches-y-errores).

## Pregunta 73 · B

RFC 6749 define OAuth 2.0 como un marco de autorización delegada. Un cliente puede recibir acceso limitado a recursos protegidos conforme a una concesión autorizada. [RFC 6749, OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749) · [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 74 · A

En gestión de datos remota, el cliente conserva la presentación y la lógica de la aplicación. El servidor gestiona el acceso y la persistencia de los datos. [Bloque III, tema 6, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#13-distribución-de-funciones-y-estado) · [Bloque III, tema 6, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#22-arquitecturas-de-uno-dos-tres-y-n-niveles).

## Pregunta 75 · D

`Content-Length` expresa una longitud en octetos. En HTTP/1.1, cuando se aplica y no hay una codificación de transferencia que determine el encuadre, puede delimitar el contenido del mensaje. [RFC 9112, HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112.html#section-6) · [Bloque III, tema 6, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#61-identificadores-y-mensajes) · [Bloque III, tema 6, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-06.md#65-versiones-y-estándares).

## Pregunta 76 · D

Un `port` de WSDL 1.1 identifica un punto de acceso que combina un `binding` y una dirección. El elemento `service` agrupa los puertos del servicio. [W3C, WSDL 1.1](https://www.w3.org/TR/wsdl.html) · [Bloque III, tema 6, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#81-wsdl).

## Pregunta 77 · B

GraphQL expone las operaciones que modifican datos a través del tipo raíz de mutación. El cliente invoca una de ellas con la operación `mutation`. [Especificación GraphQL](https://spec.graphql.org/) · [Bloque III, tema 6, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#102-graphql).

## Pregunta 78 · C

`exp` indica el instante de expiración del JWT como fecha numérica. El receptor compara su reloj con ese instante y aplica, si procede, el margen de desfase previsto por su política. [RFC 7519, declaraciones de JWT](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1) · [Bloque III, tema 6, § 11.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#112-jwt).

## Pregunta 79 · C

`BinarySecurityToken` permite transportar en la cabecera de seguridad un token binario. El perfil X.509 especifica cómo representar un certificado en ese elemento. [OASIS, perfil X.509 de WS-Security](https://docs.oasis-open.org/wss-m/wss/v1.1.1/os/wss-x509TokenProfile-v1.1.1-os.html) · [Bloque III, tema 6, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#84-extensiones-ws-).

## Pregunta 80 · D

Transactional Outbox escribe el evento pendiente en el mismo commit que el cambio de negocio. Un proceso separado publica más tarde lo que ha quedado registrado de forma duradera. [AWS Prescriptive Guidance, Transactional Outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html) · [Bloque III, tema 6, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia).

## Pregunta 81 · C

La interfaz uniforme permite interactuar con recursos mediante representaciones y una semántica común. En HTTP, los métodos y códigos de estado proporcionan parte de esa semántica. [Bloque III, tema 6, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#91-restricciones).

## Pregunta 82 · C

AMQP significa Advanced Message Queuing Protocol. OASIS especifica su versión 1.0, destinada a intercambiar mensajes de forma interoperable. [OASIS, AMQP 1.0](https://docs.oasis-open.org/amqp/core/v1.0/os/amqp-core-overview-v1.0-os.html) · [Bloque III, tema 6, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#33-comunicación-síncrona-y-asíncrona) · [Bloque III, tema 6, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#103-comunicación-continua-y-otros-protocolos).

## Pregunta 83 · A

El Object Request Broker (ORB) recibe y encamina las solicitudes a objetos distribuidos. Ofrece al cliente y al servidor una infraestructura común de invocación. [OMG, CORBA](https://www.omg.org/spec/CORBA/) · [Bloque III, tema 6, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#32-llamadas-remotas).

## Pregunta 84 · D

`components` de OpenAPI 3.1 contiene definiciones reutilizables. Por ejemplo, un esquema puede declararse una vez en `components.schemas` y referenciarse mediante `$ref`. [OpenAPI Specification 3.1](https://spec.openapis.org/oas/v3.1.html) · [Bloque III, tema 6, § 9.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#93-descripción-e-implementación).

## Pregunta 85 · A

Los archivos `.proto` contienen definiciones de mensajes, tipos y, cuando proceda, servicios. Las herramientas de Protocol Buffers los usan para generar código en los lenguajes compatibles. [Protocol Buffers, sintaxis proto3](https://protobuf.dev/programming-guides/proto3/) · [Bloque III, tema 6, § 10.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#101-grpc-y-protocol-buffers).

## Pregunta 86 · A

MQTT es un protocolo ligero de publicación y suscripción mediante temas. Su bajo coste de comunicación lo hace habitual en dispositivos IoT con recursos limitados. [OASIS, MQTT 5.0](https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html) · [Bloque III, tema 6, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#33-comunicación-síncrona-y-asíncrona).

## Pregunta 87 · A

SOAP 1.2 utiliza `application/soap+xml` para identificar el mensaje en HTTP. El binding diferencia este tipo de medio del `text/xml` usado habitualmente con SOAP 1.1. [W3C, SOAP 1.2, parte 2](https://www.w3.org/TR/soap12-part2/) · [Bloque III, tema 6, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#71-estructura-y-versiones) · [Bloque III, tema 6, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#72-binding-y-datos-binarios).

## Pregunta 88 · D

Un Enterprise Service Bus (ESB) integra aplicaciones mediante un bus común. Puede encaminar mensajes, transformar su contenido y adaptar los protocolos de los participantes. [Bloque III, tema 6, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#41-soa-e-integración).

## Pregunta 89 · C

Un flujo Server-Sent Events se publica con `Content-Type: text/event-stream`. Con ese tipo de medio, `EventSource` interpreta la respuesta como una sucesión de eventos de texto. [HTML Living Standard, Server-Sent Events](https://html.spec.whatwg.org/multipage/server-sent-events.html) · [Bloque III, tema 6, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#103-comunicación-continua-y-otros-protocolos).

## Pregunta 90 · B

El identificador de correlación se conserva a través de los servicios para asociar eventos de una misma interacción. El puerto, la instancia o un código de estado no identifican por sí solos esa petición. [Bloque III, tema 6, § 11.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#114-escalado-y-observabilidad).

## Pregunta 91 · C

HATEOAS designa el uso de hipermedia como motor del estado de la aplicación. El cliente descubre las operaciones que puede realizar a través de los controles ofrecidos en la representación. [Roy Fielding, restricciones de REST](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) · [Bloque III, tema 6, § 9.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#91-restricciones).

## Pregunta 92 · A

El despliegue separado permite escalar el servicio que soporta más carga sin aumentar el número de instancias de los demás. [Bloque III, tema 6, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#43-monolito-y-microservicios).

## Pregunta 93 · B

En WSDL 2.0, `interface` agrupa las operaciones abstractas del servicio. Cumple la función que corresponde a `portType` en WSDL 1.1. [W3C, WSDL 2.0](https://www.w3.org/TR/wsdl20/) · [Bloque III, tema 6, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#81-wsdl).

## Pregunta 94 · C

`Accept` comunica los tipos de medio que el cliente puede recibir y sus preferencias. `Content-Type` describe el formato del contenido del mensaje que lleva esa cabecera. [RFC 9110, cabecera Accept](https://www.rfc-editor.org/rfc/rfc9110.html#section-12.5.1) · [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 95 · A

Un API Gateway ofrece una entrada común para varias APIs. Puede autenticar a los consumidores, aplicar cuotas y encaminar la petición al servicio correspondiente. [Bloque III, tema 6, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#41-soa-e-integración).

## Pregunta 96 · D

`aud` identifica uno o varios destinatarios previstos del JWT. El servicio comprueba que forma parte de esa audiencia antes de aceptar el token. [RFC 7519, declaraciones de JWT](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1) · [Bloque III, tema 6, § 11.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#112-jwt).

## Pregunta 97 · A

RFC 6455 define el protocolo WebSocket, que permite un intercambio bidireccional de mensajes sobre una conexión persistente. Incluye el acuerdo inicial y el formato de las tramas. [RFC 6455, WebSocket](https://www.rfc-editor.org/rfc/rfc6455) · [Bloque III, tema 6, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#103-comunicación-continua-y-otros-protocolos).

## Pregunta 98 · B

Apollo Client es una biblioteca JavaScript para consultar y modificar datos expuestos mediante GraphQL. Puede almacenar localmente los resultados para reutilizarlos. [Apollo Client, documentación](https://www.apollographql.com/docs/react/) · [Bloque III, tema 6, § 10.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#102-graphql).

## Pregunta 99 · D

En WSDL 2.0, `endpoint` representa un punto de acceso del servicio con un binding y, cuando se declara, una dirección. Su función corresponde a `port` en WSDL 1.1. [W3C, WSDL 2.0](https://www.w3.org/TR/wsdl20/) · [Bloque III, tema 6, § 8.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#81-wsdl).

## Pregunta 100 · A

WS-Security aplica mecanismos como firma y cifrado a partes del mensaje SOAP. La protección se asocia al mensaje y puede conservarse al pasar por diferentes tramos de transporte. [OASIS, WS-Security 1.1.1](https://docs.oasis-open.org/wss-m/wss/v1.1.1/os/wss-SOAPMessageSecurity-v1.1.1-os.html) · [Bloque III, tema 6, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#84-extensiones-ws-) · [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 101 · D

REST se basa en restricciones arquitectónicas; UDDI es un mecanismo de descubrimiento asociado al ecosistema de servicios SOAP. [Bloque III, tema 6, § 9](../../bloque-03-desarrollo-de-sistemas/tema-06.md#9-rest-y-apis-http) · [INAP · 2021-11-06 · pregunta 49](../../examenes/tai-l-2021.json).

## Pregunta 102 · C

WS-SecureConversation permite acordar y compartir contextos de seguridad en servicios web, evitando negociar desde cero cada mensaje. [Bloque III, tema 6, § 8](../../bloque-03-desarrollo-de-sistemas/tema-06.md#8-wsdl-uddi-y-ws-) · [INAP · 2023-09-17 · pregunta 51](../../examenes/tai-l-2023.json).

## Pregunta 103 · A

WSIL ofrece descubrimiento de servicios mediante documentos de inspección, como alternativa al registro UDDI. [Bloque III, tema 6, § 8](../../bloque-03-desarrollo-de-sistemas/tema-06.md#8-wsdl-uddi-y-ws-) · [INAP · 2023-09-17 · pregunta 52](../../examenes/tai-l-2023.json).

## Pregunta 104 · C

Un sistema distribuido puede escalar vertical u horizontalmente; la escalabilidad es una propiedad deseable de estas arquitecturas. [Bloque III, tema 6, § 1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#1-arquitectura-clienteservidor) · [INAP · 2024-12-14 · pregunta 46](../../examenes/tai-l-2024-a.json).

## Pregunta 105 · A

La restricción stateless de REST exige que cada petición aporte el contexto requerido; el servidor no guarda sesión de cliente entre peticiones. [Bloque III, tema 6, § 9](../../bloque-03-desarrollo-de-sistemas/tema-06.md#9-rest-y-apis-http) · [INAP · 2024-12-14 · pregunta 47](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · A

WSDL describe interfaces, operaciones, enlaces y puntos de servicio web mediante XML. [Bloque III, tema 6, § 8](../../bloque-03-desarrollo-de-sistemas/tema-06.md#8-wsdl-uddi-y-ws-) · [INAP · 2026-05-23 · pregunta 50](../../examenes/tai-l-2026-a.json).

## Pregunta 107 · B

SOAP 1.2 es la recomendación más reciente de W3C para SOAP; 1.1 es la versión anterior. [W3C SOAP](https://www.w3.org/TR/soap/) · [Bloque III, tema 6, § 7](../../bloque-03-desarrollo-de-sistemas/tema-06.md#7-soap) · [INAP · 2026-07-24 · pregunta 47](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 108 · B

REST es un estilo de arquitectura con interfaz uniforme, ausencia de estado de sesión y otras restricciones adecuadas para servicios ligeros. [Bloque III, tema 6, § 9](../../bloque-03-desarrollo-de-sistemas/tema-06.md#9-rest-y-apis-http) · [INAP · 2026-07-24 · pregunta 49](../../examenes/tai-l-2026-extraordinario.json).
