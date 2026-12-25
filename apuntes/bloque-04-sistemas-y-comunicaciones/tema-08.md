# Tema 8. Internet: arquitectura de red. Origen, evolución y estado actual. Principales servicios. Protocolos HTTP, HTTPS y SSL/TLS.

**Bloque IV. Sistemas y comunicaciones**

## 1. Internet y su arquitectura

### 1.1. Concepto

<mark><u>Internet</u>: red mundial de redes autónomas interconectadas mediante TCP/IP, sin propietario único. WWW (World Wide Web): servicio de Internet, no sinónimo.</mark>

Intranet: tecnologías de Internet dentro de organización. Extranet: acceso controlado a entidades externas.

### 1.2. Redes de acceso, transporte e interconexión

**Arquitectura simplificada de Internet**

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
    A["Terminal de usuario"] --> B["Red de acceso"]
    B --> C["Proveedor de Internet"]
    C --> D["Redes de tránsito e interconexión"]
    D --> E["Red de destino"]
    E --> F["Servidor o servicio"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class D principal;
    class B,C,E categoria;
    class A,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>ISP (Internet Service Provider): conectividad</mark>. <mark>AS (Autonomous System): red o conjunto de redes con política de encaminamiento propia, identificado por ASN</mark>. <mark>BGP interconecta AS</mark>.

| Concepto | Función |
| --- | --- |
| Backbone | Infraestructura troncal de alta capacidad. |
| Tránsito IP | Servicio que proporciona acceso a otras redes. |
| Peering | Intercambio de tráfico entre redes según acuerdos. |
| IXP (Internet Exchange Point) | Infraestructura compartida para interconectar redes. |
| Última milla | Tramo de acceso al usuario. |
| CDN (Content Delivery Network) | Distribución de contenidos mediante nodos próximos a los usuarios. |

Tier 1, 2 y 3: clasificación comercial, no jerarquía normativa.

| Tipo de operador | Caracterización comercial habitual |
| --- | --- |
| Tier 1 | Alcanza Internet global mediante clientes y acuerdos de peering sin adquirir tránsito IP. |
| Tier 2 | Combina peering y adquisición de tránsito. |
| Tier 3 | Depende principalmente de proveedores de tránsito para ofrecer acceso. |

Peering: privado o mediante IXP, remunerado o sin compensación directa. IXP: ESPANIX, CATNIX, DE-CIX. CDN: Akamai, Cloudflare.

### 1.3. Gobernanza y normalización

| Entidad | Función |
| --- | --- |
| IETF (Internet Engineering Task Force) | Desarrollo de estándares de Internet mediante RFC. |
| IAB (Internet Architecture Board) | Supervisión arquitectónica y coordinación técnica. |
| IRTF (Internet Research Task Force) | Investigación a largo plazo. |
| ISOC (Internet Society) | Promoción de una Internet abierta y accesible. |
| ICANN | Coordinación de identificadores únicos y sistema de nombres de dominio. |
| UIT (ITU, International Telecommunication Union) | Organismo especializado de Naciones Unidas en telecomunicaciones; desarrolla recomendaciones técnicas y coordina aspectos internacionales del espectro y las radiocomunicaciones. |
| IANA | Funciones de coordinación de parámetros de protocolos, recursos numéricos y zona raíz DNS. |
| RIR | Distribución regional de direcciones IP y números de sistemas autónomos. |
| W3C (World Wide Web Consortium) | Estándares y recomendaciones de tecnologías web. |
| WHATWG | Desarrollo de estándares vivos como HTML y Fetch. |

<mark>RFC: estándares, documentos informativos, experimentales o históricos. Las funciones IANA las opera Public Technical Identifiers (PTI), afiliada a ICANN.</mark>

## 2. Origen, evolución y estado actual

### 2.1. Evolución histórica

| Año | Hito |
| --- | --- |
| 1969 | Primeros nodos de ARPANET. |
| 1971 | Desarrollo del correo electrónico en ARPANET. |
| 1974 | Cerf y Kahn publican su propuesta de interconexión de redes. |
| 1983 | Transición de ARPANET a TCP/IP. |
| 1983–1984 | Primeras especificaciones y despliegue de DNS. |
| 1986 | Desarrollo de NSFNET como infraestructura académica. |
| 1989 | Tim Berners-Lee propone la Web en el CERN. |
| 1990 | Primer servidor y navegador web; retirada de ARPANET. |
| 1991 | Difusión pública inicial de la Web. |
| 1993 | CERN libera el software de la Web; aparece Mosaic. |
| 1994 | Fundación del W3C. |
| 1995 | Retirada de la troncal NSFNET y consolidación de redes comerciales. |
| 1998 | Constitución de ICANN. |
| 2012 | World IPv6 Launch. |
| 2015 | Normalización inicial de HTTP/2. |
| 2018 | Publicación de TLS 1.3 (RFC 8446). |
| 2022 | Publicación de HTTP/3 como RFC 9114. |
| 2026 | Publicación de RFC 9846 en julio: revisión de TLS 1.3 que sustituye a RFC 8446. |

### 2.2. Características de Internet contemporánea

<mark>Internet actual: fibra, cable, redes móviles, submarinas y satelitales; CPD, IXP, CDN, nube y edge computing (procesamiento próximo al usuario).</mark>

IPv4/IPv6, CGNAT, TLS y servicios distribuidos. Desafíos: disponibilidad, seguridad, privacidad, accesibilidad y brecha digital.

Web 1.0: predominantemente estática; Web 2.0: participativa; Web3: denominación heterogénea de tecnologías descentralizadas, no HTTP/3. No son versiones normativas.

## 3. Identificación y localización de recursos

### 3.1. URI, URL y URN

<mark>URI (Uniform Resource Identifier, RFC 3986): identifica recurso</mark>. <mark>URL (Uniform Resource Locator): localización/acceso</mark>. <mark>URN (Uniform Resource Name): identificador del esquema urn, concebido para persistencia</mark>.

Ejemplo: `https://www.example.org:8443/catalogo?id=25#detalle`.

| Componente | Valor |
| --- | --- |
| <mark>Esquema</mark> | <mark>https</mark> |
| <mark>Host</mark> | <mark>www.example.org</mark> |
| <mark>Puerto explícito</mark> | <mark>8443</mark> |
| <mark>Ruta</mark> | <mark>/catalogo</mark> |
| <mark>Consulta</mark> | <mark>id=25</mark> |
| <mark>Fragmento</mark> | <mark>detalle</mark> |

Fragmento (#): cliente, no se envía en el destino HTTP. Puerto predeterminado según esquema; codificación porcentual: % y dos hexadecimales. IDNA: nombres de dominio internacionalizados.

![Partes de una URL de ejemplo: esquema, host, puerto, ruta, consulta y fragmento; este último se maneja del lado cliente.](../../recursos/imagenes/url-partes.svg)

### 3.2. Sistema de nombres de dominio

<mark>DNS: sistema distribuido y jerárquico. FQDN (Fully Qualified Domain Name): nombre completo en la jerarquía.</mark>

Cuando no existe una respuesta en caché, el cliente consulta a su resolvedor recursivo. Este consulta a un servidor raíz, que le indica los servidores del dominio de nivel superior (TLD); después consulta al servidor del TLD, que lo dirige hacia el servidor autoritativo del dominio. Finalmente obtiene el registro solicitado, o sigue las referencias y alias necesarios, y devuelve la respuesta al cliente.

| Registro | Función |
| --- | --- |
| <mark>A / AAAA</mark> | <mark>Dirección IPv4 / IPv6.</mark> |
| <mark>CNAME</mark> | <mark>Alias de nombre.</mark> |
| <mark>MX</mark> | <mark>Servidor de correo.</mark> |
| <mark>NS</mark> | <mark>Servidor de nombres.</mark> |
| <mark>SOA</mark> | <mark>Información de autoridad de zona.</mark> |
| <mark>PTR</mark> | <mark>Resolución inversa: dirección IP a nombre.</mark> |
| <mark>TXT</mark> | <mark>Datos textuales.</mark> |
| <mark>HTTPS / SVCB</mark> | <mark>Parámetros de acceso a servicios compatibles.</mark> |

La <mark>resolución inversa consulta un PTR</mark> bajo <mark>`in-addr.arpa` en IPv4 (octetos en orden inverso)</mark> o bajo <mark>`ip6.arpa` en IPv6 (dígitos hexadecimales en orden inverso)</mark>. Por ejemplo, para 192.0.2.18 se consulta `18.2.0.192.in-addr.arpa.`.

TLD genéricos (.org) y territoriales (.es); registrador tramita registros, registro gestiona TLD. DNSSEC autentica datos; DoT/DoH cifran transporte.

## 4. Principales servicios de Internet

### 4.1. Servicios y protocolos

| Servicio | Protocolos o tecnologías |
| --- | --- |
| <mark>Web</mark> | <mark>HTTP, HTTPS, HTML, CSS, JavaScript.</mark> |
| <mark>Correo electrónico</mark> | <mark>SMTP, IMAP, POP3, MIME.</mark> |
| <mark>Transferencia de archivos</mark> | <mark>FTP, FTPS, SFTP, HTTPS.</mark> |
| <mark>Acceso remoto</mark> | <mark>SSH, RDP, VPN.</mark> |
| <mark>Resolución de nombres</mark> | <mark>DNS.</mark> |
| <mark>Mensajería y presencia</mark> | <mark>XMPP, servicios sobre HTTPS y WebSocket.</mark> |
| <mark>Telefonía y videoconferencia</mark> | <mark>SIP, RTP, SRTP, WebRTC.</mark> |
| <mark>Sincronización temporal</mark> | <mark>NTP.</mark> |
| <mark>Distribución multimedia</mark> | <mark>HTTP, HLS, MPEG-DASH.</mark> |
| <mark>Intercambio entre pares</mark> | <mark>P2P, por ejemplo BitTorrent.</mark> |

### 4.2. Arquitectura de la Web

<mark>HTML: estructura; CSS: presentación; JavaScript: comportamiento. Servidores web: Apache HTTP Server, Nginx, IIS. Alojamiento virtual por nombre (Host/SNI) o por IP/puerto.</mark>

<mark>Proxy directo: representa cliente. Proxy inverso: representa servidores de origen. Balanceador: distribuye carga. CDN: entrega contenido desde nodos distribuidos.</mark>

## 5. HTTP

### 5.1. Fundamentos y versiones

<mark>HTTP (Hypertext Transfer Protocol): petición/respuesta, capa de aplicación, sin estado de sesión propio.</mark>

| Versión | Características |
| --- | --- |
| <mark>HTTP/0.9</mark> | <mark>Intercambio histórico muy simple.</mark> |
| <mark>HTTP/1.0</mark> | <mark>Cabeceras, métodos y códigos de estado; conexiones no persistentes por defecto.</mark> |
| <mark>HTTP/1.1</mark> | <mark>Conexiones persistentes por defecto, Host, delimitación de mensajes y mejoras de caché.</mark> |
| <mark>HTTP/2</mark> | <mark>Tramas binarias, flujos multiplexados, compresión HPACK de cabeceras; normalmente sobre TLS y TCP.</mark> |
| <mark>HTTP/3</mark> | <mark>Flujos sobre QUIC y UDP, compresión QPACK y seguridad integrada mediante TLS 1.3.</mark> |

<mark>RFC 9110 define semántica HTTP común; RFC 9111 regula caché; RFC 9112, 9113 y 9114 describen HTTP/1.1, HTTP/2 y HTTP/3 respectivamente.</mark>

HTTP/2 multiplexa varios flujos de solicitudes y respuestas sobre una conexión TCP. Si se pierde un segmento TCP, la entrega ordenada puede detener temporalmente todos esos flujos. HTTP/3 utiliza QUIC sobre UDP: los flujos independientes pueden seguir entregando datos aunque otro espere una retransmisión, si bien la congestión puede afectar al conjunto de la conexión.

HTTP/2 deriva de SPDY. Frame: unidad de intercambio; stream: secuencia bidireccional de tramas. Server Push: envío anticipado asociado a recursos, sujeto a soporte del cliente; distinto de SSE/WebSocket. HTTP/2 puede funcionar sin TLS, aunque navegadores suelen exigirlo.

| Trama HTTP/2 | Función |
| --- | --- |
| `HEADERS` / `DATA` | Campos / contenido. |
| `SETTINGS` | Parámetros de conexión. |
| `WINDOW_UPDATE` | Aumenta ventana de control de flujo. |
| `RST_STREAM` | Termina flujo individual. |
| `GOAWAY` | Señala cierre de conexión y límite de flujos procesados. |

### 5.2. Peticiones y respuestas

<mark>HTTP/1.1: línea inicial, cabeceras, línea vacía y cuerpo opcional.</mark>

Ejemplo de línea de petición: `GET /catalogo HTTP/1.1`; de respuesta: `HTTP/1.1 200 OK`.

HTTP/2 y HTTP/3: tramas y campos estructurados. Pseudocampos: `:method`, `:scheme`, `:authority`, `:path` y `:status` según mensaje.

### 5.3. Métodos HTTP

| Método | Función | Seguro | Idempotente |
| --- | --- | --- | --- |
| <mark>GET</mark> | <mark>Obtener representación.</mark> | <mark>Sí</mark> | <mark>Sí</mark> |
| <mark>HEAD</mark> | <mark>Obtener metadatos sin contenido de respuesta.</mark> | <mark>Sí</mark> | <mark>Sí</mark> |
| <mark>POST</mark> | <mark>Procesar contenido según semántica del recurso.</mark> | <mark>No</mark> | <mark>No por definición</mark> |
| <mark>PUT</mark> | <mark>Crear o reemplazar estado del recurso identificado.</mark> | <mark>No</mark> | <mark>Sí</mark> |
| <mark>PATCH</mark> | <mark>Aplicar modificaciones parciales.</mark> | <mark>No</mark> | <mark>No por definición</mark> |
| <mark>DELETE</mark> | <mark>Solicitar eliminación de la asociación del recurso.</mark> | <mark>No</mark> | <mark>Sí</mark> |
| <mark>OPTIONS</mark> | <mark>Consultar opciones de comunicación.</mark> | <mark>Sí</mark> | <mark>Sí</mark> |
| <mark>TRACE</mark> | <mark>Diagnóstico mediante retorno del mensaje recibido.</mark> | <mark>Sí</mark> | <mark>Sí</mark> |
| <mark>CONNECT</mark> | <mark>Establecer un túnel.</mark> | <mark>No</mark> | <mark>No</mark> |

<mark>Seguro: no solicita modificación del estado. Idempotente: repetir petición tiene el mismo efecto pretendido, no necesariamente idéntica respuesta.</mark>

**WebDAV (Web Distributed Authoring and Versioning)**

WebDAV (RFC 4918) amplía HTTP para gestionar recursos remotos, propiedades y colecciones.

| Método | Función |
| --- | --- |
| <mark>PROPFIND / PROPPATCH</mark> | <mark>Consultar o modificar propiedades.</mark> |
| <mark>MKCOL</mark> | <mark>Crear una colección.</mark> |
| <mark>COPY / MOVE</mark> | <mark>Copiar o mover recursos.</mark> |
| <mark>LOCK / UNLOCK</mark> | <mark>Gestionar bloqueos.</mark> |

207 Multi-Status: resultados de varios recursos u operaciones.

### 5.4. Códigos de estado

| Familia | Significado |
| --- | --- |
| <mark>1xx</mark> | <mark>Información provisional.</mark> |
| <mark>2xx</mark> | <mark>Éxito.</mark> |
| <mark>3xx</mark> | <mark>Redirección u otras acciones relacionadas.</mark> |
| <mark>4xx</mark> | <mark>Error atribuible a la petición o condiciones del cliente.</mark> |
| <mark>5xx</mark> | <mark>Error del servidor o intermediario.</mark> |

| Código | Significado |
| --- | --- |
| <mark>100 Continue</mark> | <mark>Continuar con el envío del contenido.</mark> |
| <mark>101 Switching Protocols</mark> | <mark>Cambio de protocolo en HTTP/1.1.</mark> |
| <mark>200 OK</mark> | <mark>Petición satisfactoria.</mark> |
| <mark>201 Created</mark> | <mark>Recurso creado.</mark> |
| <mark>202 Accepted</mark> | <mark>Petición aceptada para su procesamiento, aún pendiente de completar.</mark> |
| <mark>204 No Content</mark> | <mark>Éxito sin contenido.</mark> |
| <mark>206 Partial Content</mark> | <mark>Representación parcial.</mark> |
| <mark>207 Multi-Status</mark> | <mark>Resultados de varios recursos (WebDAV).</mark> |
| <mark>301 / 308</mark> | <mark>Permanente; 308 conserva método.</mark> |
| <mark>302 / 307</mark> | <mark>Temporal; 307 conserva método.</mark> |
| <mark>303 See Other</mark> | <mark>Consultar otro recurso, normalmente mediante GET.</mark> |
| <mark>304 Not Modified</mark> | <mark>Reutilizar representación validada en caché.</mark> |
| <mark>400 Bad Request</mark> | <mark>Petición incorrecta.</mark> |
| <mark>401 Unauthorized</mark> | <mark>Faltan credenciales válidas; requiere desafío de autenticación.</mark> |
| <mark>403 Forbidden</mark> | <mark>Servidor rechaza la petición.</mark> |
| <mark>404 Not Found</mark> | <mark>Recurso no encontrado o no revelado.</mark> |
| <mark>405 Method Not Allowed</mark> | <mark>Método no permitido para el recurso; requiere el campo Allow.</mark> |
| <mark>406 Not Acceptable</mark> | <mark>No existe una representación aceptable según negociación.</mark> |
| <mark>408 Request Timeout</mark> | <mark>Solicitud incompleta dentro del tiempo de espera del servidor.</mark> |
| <mark>409 Conflict</mark> | <mark>Conflicto con el estado actual.</mark> |
| <mark>412 Precondition Failed</mark> | <mark>Precondición incumplida.</mark> |
| <mark>413 Content Too Large</mark> | <mark>Contenido superior al límite admitido.</mark> |
| <mark>415 Unsupported Media Type</mark> | <mark>Formato no admitido.</mark> |
| <mark>416 Range Not Satisfiable</mark> | <mark>Rango solicitado no satisfacible.</mark> |
| <mark>422 Unprocessable Content</mark> | <mark>Contenido comprendido pero no procesable.</mark> |
| <mark>429 Too Many Requests</mark> | <mark>Exceso de peticiones.</mark> |
| <mark>500 Internal Server Error</mark> | <mark>Error interno.</mark> |
| <mark>501 Not Implemented</mark> | <mark>Funcionalidad no implementada.</mark> |
| <mark>502 Bad Gateway</mark> | <mark>Respuesta inválida de servidor ascendente.</mark> |
| <mark>503 Service Unavailable</mark> | <mark>Servicio temporalmente indisponible.</mark> |
| <mark>504 Gateway Timeout</mark> | <mark>Espera agotada del servidor ascendente.</mark> |

<mark>307/308 conservan método y contenido; 301/302 pueden convertir POST en GET; 303 normalmente GET (o HEAD).</mark>

304 valida caché, no redirige a otra URI.

### 5.5. Cabeceras y negociación de contenido

| Campo | Función |
| --- | --- |
| <mark>Host</mark> | <mark>Autoridad de destino en HTTP/1.1.</mark> |
| <mark>Accept</mark> | <mark>Tipos de representación aceptados.</mark> |
| <mark>Accept-Language</mark> | <mark>Preferencias lingüísticas.</mark> |
| <mark>Accept-Encoding</mark> | <mark>Codificaciones de contenido aceptadas.</mark> |
| <mark>Content-Type</mark> | <mark>Tipo de medio del contenido.</mark> |
| <mark>Content-Encoding</mark> | <mark>Codificación aplicada al contenido.</mark> |
| <mark>Content-Length</mark> | <mark>Longitud del contenido en octetos cuando procede.</mark> |
| <mark>Transfer-Encoding</mark> | <mark>Codificación de transferencia en HTTP/1.1.</mark> |
| <mark>Authorization</mark> | <mark>Credenciales de acceso.</mark> |
| <mark>WWW-Authenticate</mark> | <mark>Desafío de autenticación.</mark> |
| <mark>Location</mark> | <mark>Referencia de recurso, por ejemplo en redirecciones.</mark> |
| <mark>Range / Content-Range</mark> | <mark>Solicitud y descripción de rangos.</mark> |
| <mark>Vary</mark> | <mark>Campos de petición que influyen en selección de respuesta.</mark> |

<mark>Tipos de medio: text/html, application/json, application/xml, multipart/form-data. Chunked: delimitación de contenido HTTP/1.1 de longitud inicialmente desconocida; no se usa en HTTP/2 ni HTTP/3.</mark>

| Campo adicional | Función |
| --- | --- |
| <mark>User-Agent</mark> | <mark>Información declarada sobre el agente cliente.</mark> |
| <mark>Server</mark> | <mark>Información declarada sobre el servidor.</mark> |
| <mark>Date</mark> | <mark>Fecha de generación del mensaje, no fecha de modificación del archivo.</mark> |
| <mark>Content-Disposition</mark> | <mark>Presentación en línea o descarga y nombre sugerido.</mark> |
| <mark>Connection</mark> | <mark>Opciones de conexión en HTTP/1.x; no se admite como campo específico de conexión en HTTP/2 o HTTP/3.</mark> |
| <mark>Accept-Charset</mark> | <mark>Preferencia histórica de juegos de caracteres; actualmente deprecada.</mark> |

Content-Encoding: codificación de representación (gzip). Transfer-Encoding: codificación de transferencia HTTP/1.1.

### 5.6. Caché HTTP

<mark>Squid: proxy y caché HTTP. Proxy de interceptación (habitualmente transparente): recibe tráfico redirigido sin configuración explícita del cliente.</mark>

Una respuesta fresca suele poder reutilizarse sin consultar al servidor. Si necesita validación, la caché puede enviar `If-None-Match` con el `ETag` guardado. Un `304 Not Modified` permite reutilizar el cuerpo ya almacenado. El `ETag` distingue versiones de una representación: es opaco, no tiene por qué ser un hash y puede ser débil (prefijo `W/`).

| Directiva o campo | Función |
| --- | --- |
| <mark>Cache-Control: max-age</mark> | <mark>Tiempo de frescura en segundos.</mark> |
| <mark>Cache-Control: no-cache</mark> | <mark>Exige validación antes de reutilizar, no prohíbe almacenar.</mark> |
| <mark>Cache-Control: no-store</mark> | <mark>Ordena no almacenar la respuesta según las reglas aplicables.</mark> |
| <mark>Cache-Control: private</mark> | <mark>Restringe almacenamiento en cachés compartidas.</mark> |
| <mark>Cache-Control: public</mark> | <mark>Permite almacenamiento por una caché compartida cuando se cumplen las demás condiciones.</mark> |
| <mark>ETag / If-None-Match</mark> | <mark>Validación mediante etiqueta de entidad.</mark> |
| <mark>Last-Modified / If-Modified-Since</mark> | <mark>Validación mediante fecha.</mark> |
| <mark>Expires</mark> | <mark>Fecha de expiración.</mark> |
| <mark>Age</mark> | <mark>Edad estimada de respuesta almacenada.</mark> |

**Reutilización y validación de una respuesta HTTP en caché**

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
    A["Petición de recurso"] --> B{"¿Respuesta reutilizable en caché?"}
    B -->|Sí| C["Entregar respuesta almacenada"]
    B -->|No| D["Consultar servidor"]
    D --> E{"¿Validación sin cambios?"}
    E -->|Sí| F["304 y reutilización"]
    E -->|No| G["Nueva respuesta"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,D,E categoria;
    class C,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 5.7. Sesiones y autenticación

<mark>Cookies: Set-Cookie (servidor), Cookie (cliente). Sesión: puede identificar estado almacenado en servidor.</mark>

| Atributo de cookie | Función |
| --- | --- |
| <mark>Secure</mark> | <mark>Restringe envío a canales seguros según reglas del navegador.</mark> |
| <mark>HttpOnly</mark> | <mark>Impide acceso mediante interfaces de script ordinarias.</mark> |
| <mark>SameSite</mark> | <mark>Restringe determinados envíos entre sitios.</mark> |
| <mark>Domain / Path</mark> | <mark>Delimitan alcance de envío.</mark> |
| <mark>Max-Age / Expires</mark> | <mark>Persistencia temporal.</mark> |

Basic: Base64, sin cifrado; requiere TLS. Bearer: token por posesión. OAuth 2.0: autorización; OpenID Connect: autenticación.

### 5.8. Comunicación web y políticas del navegador

<mark>Origen = esquema + host + puerto</mark>. <mark>Same-origin policy restringe accesos entre orígenes</mark>; <mark>CORS permite al servidor autorizarlos con `Access-Control-Allow-Origin`</mark>. <mark>Preflight: `OPTIONS`</mark> con `Origin` y `Access-Control-Request-Method`. `Access-Control-Request-Headers` se añade solo si hay cabeceras de petición no seguras para CORS. La respuesta incluye `Access-Control-Allow-Methods` y `Access-Control-Allow-Headers` cuando corresponda. <mark>CORS no sustituye autenticación/autorización</mark>.

<mark>WebSocket: comunicación bidireccional persistente. SSE (Server-Sent Events): eventos servidor → cliente por HTTP. REST: estilo arquitectónico, no transporte.</mark>

Preflight fallido no implica necesariamente HTTP 405. El comodín de origen no permite compartir respuestas con credenciales en el modo correspondiente.

## 6. SSL y TLS

### 6.1. Evolución y finalidad

<mark>SSL (Secure Sockets Layer): precursor de TLS (Transport Layer Security). TLS: confidencialidad, integridad y autenticación según configuración.</mark>

| Versión | Situación técnica |
| --- | --- |
| <mark>SSL 2.0 / 3.0</mark> | <mark>Obsoletas e inseguras.</mark> |
| <mark>TLS 1.0 / 1.1</mark> | <mark>Deprecadas por RFC 8996.</mark> |
| <mark>TLS 1.2</mark> | <mark>Utilizable con configuración adecuada; RFC 5246 histórico sustituido por RFC 9846, que establece nuevos requisitos para implementaciones TLS 1.2.</mark> |
| <mark>TLS 1.3</mark> | <mark>Versión publicada originalmente en RFC 8446 (2018), sustituida por RFC 9846 (julio de 2026).</mark> |

TLS no garantiza veracidad del contenido ni seguridad de aplicación.

### 6.2. Componentes y algoritmos

| Elemento | Función |
| --- | --- |
| <mark>Handshake</mark> | <mark>Negociación, autenticación y establecimiento de secretos.</mark> |
| <mark>Record</mark> | <mark>Protección de datos mediante claves de tráfico.</mark> |
| <mark>Alert</mark> | <mark>Notificación de errores y cierre.</mark> |
| <mark>ChangeCipherSpec</mark> | <mark>Cambio de estado criptográfico en versiones anteriores; en TLS 1.3 puede aparecer por compatibilidad.</mark> |

<mark>TLS 1.3: AEAD (AES-GCM, ChaCha20-Poly1305, entre otros) y HKDF</mark>. <mark>Suite selecciona AEAD y hash de HKDF</mark>; <mark>acuerdo de claves y firma se negocian aparte</mark>.

ECDHE: acuerdo efímero, secreto hacia adelante (forward secrecy). PSK: claves precompartidas; no todos los modos tienen secreto hacia adelante.

| Tipo de contenido Record | Identificador |
| --- | --- |
| <mark>ChangeCipherSpec</mark> | <mark>20</mark> |
| <mark>Alert</mark> | <mark>21</mark> |
| <mark>Handshake</mark> | <mark>22</mark> |
| <mark>Application Data</mark> | <mark>23</mark> |

TLS 1.3: registros cifrados ordinarios con tipo externo Application Data (23); tipo real dentro del cifrado. Sin compresión TLS.

<mark>TLS 1.2: `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256`</mark> → <mark>ECDHE acuerdo, RSA firma, AES-128-GCM cifrado autenticado, SHA-256 función pseudoaleatoria</mark>. <mark>TLS 1.3: `TLS_AES_128_GCM_SHA256`</mark> → <mark>AES-128-GCM y SHA-256 para HKDF</mark>; <mark>no fija intercambio ni firma</mark>.

### 6.3. Establecimiento TLS 1.3

**Intercambio simplificado con autenticación del servidor mediante certificado**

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
    A["Cliente: ClientHello"]
    A --> B["Servidor: ServerHello"]
    B --> C["Derivación de claves de handshake"]
    C --> D["Servidor: EncryptedExtensions"]
    D --> E["Certificate y CertificateVerify"]
    E --> F["Servidor: Finished"]
    F --> G["Cliente valida servidor y envía Finished"]
    G --> H["Datos de aplicación protegidos"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F,G categoria;
    class H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>ClientHello: anuncia versiones, algoritmos, extensiones y contribución de claves. ServerHello: selecciona parámetros; tras él, mensajes ordinarios de handshake cifrados.</mark>

CertificateVerify: demuestra posesión de clave privada firmando contexto del handshake. Finished: autentica intercambio con claves derivadas. mTLS: autenticación del cliente mediante certificado además del servidor.

<mark>Reanudación: PSK. Datos tempranos 0-RTT: riesgo de repetición de solicitudes; evitar para operaciones no aptas para repetición.</mark>

| Establecimiento TLS | Latencia habitual del handshake |
| --- | --- |
| <mark>TLS 1.2 completo</mark> | <mark>Dos viajes de ida y vuelta (2 RTT) antes de enviar datos de aplicación en el intercambio convencional.</mark> |
| <mark>TLS 1.3 completo</mark> | <mark>Un viaje de ida y vuelta (1 RTT) para que el cliente complete su vuelo final y pueda enviar datos.</mark> |
| <mark>TLS 1.3 reanudado</mark> | <mark>Puede admitir datos tempranos 0-RTT con PSK y condiciones específicas; no implica que la autenticación del nuevo intercambio haya concluido.</mark> |

HelloRetryRequest: solicita repetir ClientHello con parámetros apropiados; añade un RTT. Latencias excluyen DNS/transporte.

**Comparación con TLS 1.2**

TLS 1.2 con ECDHE: ServerHello, Certificate, ServerKeyExchange, ServerHelloDone → ClientKeyExchange, ChangeCipherSpec, Finished → ChangeCipherSpec, Finished. El intercambio RSA estático histórico no aporta secreto hacia adelante y desaparece en TLS 1.3.

### 6.4. Certificados y validación

<mark>X.509: vincula clave pública e identidad mediante firma CA. Servidor envía certificado e intermedios; cliente dispone de anclas de confianza.</mark>

<mark>Validación: firmas, vigencia, identidad (Subject Alternative Name, SAN), restricciones, usos y revocación según política (CRL/OCSP). Autofirmado requiere confianza explícita.</mark>

DV, OV y EV: validación de dominio, organización y extendida; no niveles de cifrado. ACME (RFC 8555): automatiza emisión y renovación.

X.509 v3: versión, serie, emisor, sujeto, vigencia, clave pública, algoritmo y firma. SAN: identidad del servicio; Basic Constraints: indica si puede actuar como CA; Key Usage/EKU: usos permitidos. Comodín *.example.org: un nivel, no dominio raíz ni subdominio anidado.

| Formato | Uso |
| --- | --- |
| <mark>DER</mark> | <mark>Codificación binaria ASN.1.</mark> |
| <mark>PEM</mark> | <mark>Representación textual Base64 con delimitadores; puede contener certificados o claves.</mark> |
| <mark>.cer / .crt</mark> | <mark>Extensiones habituales de certificados, en DER o PEM.</mark> |
| <mark>PKCS#12 (.p12 / .pfx)</mark> | <mark>Contenedor de certificados y, opcionalmente, claves privadas.</mark> |
| <mark>JKS</mark> | <mark>Formato histórico de almacén Java.</mark> |

PKCS#1: RSA; #5: criptografía basada en contraseña; #7: antecedente de CMS; #8: información de clave privada; #10: CSR; PKCS#11: interfaz de tokens/HSM; #12: contenedor de claves y certificados.

### 6.5. Extensiones relevantes

| Extensión | Función |
| --- | --- |
| SNI (Server Name Indication) | Indica nombre del servidor solicitado para selección de configuración y certificado. |
| ALPN (Application-Layer Protocol Negotiation) | Negocia protocolo de aplicación, por ejemplo h2 o http/1.1. |
| supported_versions | Anuncia o selecciona versiones TLS. |
| key_share | Transporta contribuciones al intercambio de claves. |
| signature_algorithms | Indica algoritmos de firma compatibles. |
| ECH (Encrypted Client Hello, RFC 9849) | Protege información del ClientHello interno en despliegues compatibles. |

<mark>TLS convencional no oculta necesariamente SNI, IP, tamaños ni tiempos</mark>. <mark>ECH (RFC 9849, marzo de 2026) cifra el ClientHello interno, incluido el nombre de servicio, con soporte compatible</mark>.

### 6.6. Vulnerabilidades históricas y mitigación

| Vulnerabilidad | Contexto y medida |
| --- | --- |
| <mark>BEAST</mark> | <mark>Debilidades asociadas a CBC en TLS 1.0; retirar versiones antiguas.</mark> |
| <mark>CRIME</mark> | <mark>Filtración por compresión TLS; desactivar compresión TLS.</mark> |
| <mark>BREACH</mark> | <mark>Filtración por compresión HTTP de respuestas con secretos; requiere mitigaciones de aplicación.</mark> |
| <mark>POODLE</mark> | <mark>Debilidades de SSL 3.0 CBC; eliminar SSL 3.0.</mark> |
| <mark>Logjam</mark> | <mark>Grupos Diffie-Hellman débiles; usar grupos y configuraciones adecuados.</mark> |
| <mark>Downgrade</mark> | <mark>Negociación forzada hacia opciones débiles; desactivar versiones obsoletas y utilizar protecciones de negociación.</mark> |
| <mark>Renegociación insegura</mark> | <mark>Problemas históricos de vinculación de intercambios; usar implementaciones actualizadas.</mark> |
| <mark>Truncamiento</mark> | <mark>Cierre prematuro no autenticado; comprobar cierre y delimitación según protocolo.</mark> |

## 7. HTTPS

### 7.1. Funcionamiento

<mark>HTTPS: HTTP protegido por TLS. HTTP/1.1 y HTTP/2: TCP 443 habitual; HTTP/3: QUIC/UDP 443.</mark>

<mark>HTTP/3 no usa TCP. Terminación TLS en proxy inverso protege hasta el proxy; tramo posterior depende de configuración.</mark>

### 7.2. Protección y límites

| Mecanismo | Función |
| --- | --- |
| <mark>HSTS (HTTP Strict Transport Security)</mark> | <mark>Indica al navegador que utilice HTTPS durante un periodo.</mark> |
| <mark>CSP (Content Security Policy)</mark> | <mark>Restringe fuentes y comportamientos de contenido según política; directivas como script-src, img-src y style-src.</mark> |
| <mark>Secure y HttpOnly</mark> | <mark>Reducen determinados riesgos asociados a cookies.</mark> |
| <mark>Redirección HTTP a HTTPS</mark> | <mark>Facilita migración, pero no protege la petición HTTP inicial.</mark> |
| <mark>mTLS</mark> | <mark>Autenticación mutua mediante certificados cuando se configura.</mark> |

<mark>HSTS: `Strict-Transport-Security`, recibido por HTTPS; precarga protege primer acceso en navegadores compatibles</mark>. <mark>No requiere 301</mark>. <mark>CSP: `Content-Security-Policy`</mark> (por ejemplo `script-src` y `'self'`); <mark>distinta de CORS</mark>. <mark>Contenido mixto: página HTTPS solicita recursos inseguros</mark>.

HTTPS protege transporte, no elimina SQLi, XSS, CSRF ni fallos de autorización.

## 8. Administración y diagnóstico de servicios web

### 8.1. Comprobaciones básicas

| Comando u opción | Función |
| --- | --- |
| <mark>`curl -I`</mark> | <mark>Petición HEAD.</mark> |
| <mark>`curl -v`</mark> | <mark>Detalles de conexión y protocolo.</mark> |
| <mark>`curl -i`</mark> | <mark>Incluye cabeceras de respuesta.</mark> |
| <mark>`curl -L`</mark> | <mark>Sigue redirecciones.</mark> |
| <mark>`curl --http2` / `--http3`</mark> | <mark>Solicita HTTP/2 o HTTP/3 si existe soporte.</mark> |
| <mark>`openssl s_client -connect`</mark> | <mark>Cliente de prueba TLS (host:puerto).</mark> |
| <mark>`-servername`</mark> | <mark>Envía nombre SNI.</mark> |
| <mark>`-verify_hostname`</mark> | <mark>Comprueba nombre esperado.</mark> |
| <mark>`-verify_return_error`</mark> | <mark>Interrumpe ante error de validación.</mark> |
| <mark>`apachectl configtest`</mark> | <mark>Comprueba sintaxis Apache.</mark> |
| <mark>`apachectl -S`</mark> | <mark>Muestra configuración de sitios virtuales.</mark> |
| <mark>`nginx -t`</mark> | <mark>Valida configuración Nginx.</mark> |
| <mark>`iisreset /restart`</mark> | <mark>Reinicia IIS; puede afectar a todos los sitios.</mark> |

| Directiva Apache | Función |
| --- | --- |
| <mark>`VirtualHost`</mark> | <mark>Contenedor de configuración de sitio virtual.</mark> |
| <mark>`ServerName`</mark> | <mark>Nombre principal del servidor virtual.</mark> |
| <mark>`ServerAlias`</mark> | <mark>Nombres alternativos.</mark> |
| <mark>`DocumentRoot`</mark> | <mark>Directorio raíz de documentos.</mark> |
| <mark>`Listen`</mark> | <mark>Direcciones y puertos de escucha.</mark> |

<mark>DevTools del navegador: peticiones, respuestas, tiempos, caché, cookies y errores. No desactivar validación de certificados como solución permanente.</mark>

**Almacenes de certificados en Java**

JSSE (Java Secure Socket Extension): keyStore (claves propias) y trustStore (confianza). `cacerts` habitual en `JAVA_HOME/lib/security/cacerts`; Java antiguo, `JAVA_HOME/jre/lib/security/cacerts`. Tipo predeterminado moderno: PKCS#12; admite JKS.

| Propiedad del sistema | Función |
| --- | --- |
| `javax.net.ssl.keyStore` | Ruta del almacén de claves propias. |
| `javax.net.ssl.keyStorePassword` | Contraseña del almacén. |
| `javax.net.ssl.trustStore` | Ruta del almacén de confianza. |
| `javax.net.ssl.trustStorePassword` | Contraseña del almacén de confianza. |
| `javax.net.debug` | Diagnóstico JSSE, por ejemplo ssl,handshake. |

| Comando | Función |
| --- | --- |
| `keytool -list -keystore` | Lista entradas del almacén indicado. |
| `keytool -printcert -file` | Inspecciona certificado. |
| `keytool -importcert` | Importa certificado o respuesta de CA, según contexto. |
| `-storetype PKCS12` | Selecciona formato PKCS#12. |

No exponer contraseñas en comandos, registros o repositorios. Almacenes de confianza dependen de aplicación y plataforma.

### 8.2. Interpretación de fallos

| Síntoma | Comprobación |
| --- | --- |
| Nombre no resuelto | DNS, registros y resolvedor. |
| Conexión rechazada | Servicio escuchando, puerto y configuración de red. |
| Tiempo de espera agotado | Conectividad, filtrado, carga y disponibilidad. |
| Error de certificado | Nombre, vigencia, cadena y confianza. |
| Error de negociación TLS | Versiones, algoritmos y configuración de extremos. |
| 401 / 403 | Autenticación, autorización y políticas. |
| 502 / 504 | Comunicación del intermediario con el servidor ascendente. |
| Respuesta antigua | Caché, frescura y validadores. |

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Internet Society: historia de Internet](https://www.internetsociety.org/internet/history-internet/brief-history-internet/).
- [CERN: nacimiento de la Web](https://home.cern/science/computing/birth-web).
- [IETF](https://www.ietf.org/).
- [IANA](https://www.iana.org/).
- [ICANN](https://www.icann.org/).
- [W3C](https://www.w3.org/).
- [WHATWG](https://whatwg.org/).
- [RFC 3986: URI](https://www.rfc-editor.org/rfc/rfc3986).
- [RFC 1034: DNS](https://www.rfc-editor.org/rfc/rfc1034).
- [RFC 9110: semántica HTTP](https://www.rfc-editor.org/rfc/rfc9110).
- [RFC 9111: caché HTTP](https://www.rfc-editor.org/rfc/rfc9111).
- [RFC 9112: HTTP/1.1](https://www.rfc-editor.org/rfc/rfc9112).
- [RFC 9113: HTTP/2](https://www.rfc-editor.org/rfc/rfc9113).
- [RFC 9114: HTTP/3](https://www.rfc-editor.org/rfc/rfc9114).
- [RFC 6265: cookies](https://www.rfc-editor.org/rfc/rfc6265).
- [RFC 4918: WebDAV](https://www.rfc-editor.org/rfc/rfc4918).
- [RFC 7457: ataques conocidos contra TLS](https://www.rfc-editor.org/rfc/rfc7457).
- [RFC 7292: PKCS#12](https://www.rfc-editor.org/rfc/rfc7292).
- [Fetch Standard: CORS](https://fetch.spec.whatwg.org/).
- [RFC 6455: WebSocket](https://www.rfc-editor.org/rfc/rfc6455).
- [RFC 9846: TLS 1.3, revisión de julio de 2026](https://www.rfc-editor.org/rfc/rfc9846).
- [RFC 8446: TLS 1.3, especificación original de 2018, sustituida por RFC 9846](https://www.rfc-editor.org/rfc/rfc8446).
- [RFC 5246: TLS 1.2, referencia histórica sustituida por RFC 9846](https://www.rfc-editor.org/rfc/rfc5246).
- [RFC 8996: deprecación TLS 1.0 y 1.1](https://www.rfc-editor.org/rfc/rfc8996).
- [RFC 5280: certificados X.509](https://www.rfc-editor.org/rfc/rfc5280).
- [RFC 9525: identidad de servicios TLS](https://www.rfc-editor.org/rfc/rfc9525).
- [RFC 8555: ACME](https://www.rfc-editor.org/rfc/rfc8555).
- [RFC 6797: HSTS](https://www.rfc-editor.org/rfc/rfc6797).
- [RFC 7301: ALPN](https://www.rfc-editor.org/rfc/rfc7301).
- [RFC 6066: extensiones TLS](https://www.rfc-editor.org/rfc/rfc6066).
- [RFC 9001: TLS en QUIC](https://www.rfc-editor.org/rfc/rfc9001).
- [Squid: documentación oficial](https://www.squid-cache.org/Doc/).
- [Apache HTTP Server — Virtual Hosts](https://httpd.apache.org/docs/2.4/vhosts/).
- [RFC 9849: TLS Encrypted Client Hello (ECH), marzo de 2026](https://www.rfc-editor.org/rfc/rfc9849).
- [OpenSSL: s_client](https://docs.openssl.org/master/man1/openssl-s_client/).
- [curl: manual](https://curl.se/docs/manpage.html).
- [RFC 1035: DNS e in-addr.arpa](https://www.rfc-editor.org/rfc/rfc1035.html).
- [RFC 3596: extensiones DNS para IPv6](https://www.rfc-editor.org/rfc/rfc3596.html).
