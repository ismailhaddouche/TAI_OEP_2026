# Tema 8. Internet: arquitectura de red. Origen, evolución y estado actual. Principales servicios. Protocolos HTTP, HTTPS y SSL/TLS.

**Bloque IV. Sistemas y comunicaciones**

## 1. Internet y su arquitectura

### 1.1. Concepto

<u>Internet</u>: red mundial de redes autónomas interconectadas mediante TCP/IP, sin propietario único. WWW (World Wide Web): servicio de Internet, no sinónimo.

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

ISP (Internet Service Provider): conectividad. AS (Autonomous System): red o conjunto de redes con política de encaminamiento propia, identificado por ASN. BGP interconecta AS.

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

RFC: estándares, documentos informativos, experimentales o históricos. Las funciones IANA las opera Public Technical Identifiers (PTI), afiliada a ICANN.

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

Internet actual: fibra, cable, redes móviles, submarinas y satelitales; CPD, IXP, CDN, nube y edge computing (procesamiento próximo al usuario).

IPv4/IPv6, CGNAT, TLS y servicios distribuidos. Desafíos: disponibilidad, seguridad, privacidad, accesibilidad y brecha digital.

Web 1.0: predominantemente estática; Web 2.0: participativa; Web3: denominación heterogénea de tecnologías descentralizadas, no HTTP/3. No son versiones normativas.

## 3. Identificación y localización de recursos

### 3.1. URI, URL y URN

URI (Uniform Resource Identifier, RFC 3986): identifica recurso. URL (Uniform Resource Locator): localización/acceso. URN (Uniform Resource Name): identificador del esquema urn, concebido para persistencia.

Ejemplo: `https://www.example.org:8443/catalogo?id=25#detalle`.

| Componente | Valor |
| --- | --- |
| Esquema | https |
| Host | www.example.org |
| Puerto explícito | 8443 |
| Ruta | /catalogo |
| Consulta | id=25 |
| Fragmento | detalle |

Fragmento (#): cliente, no se envía en el destino HTTP. Puerto predeterminado según esquema; codificación porcentual: % y dos hexadecimales. IDNA: nombres de dominio internacionalizados.

![Partes de una URL de ejemplo: esquema, host, puerto, ruta, consulta y fragmento; este último se maneja del lado cliente.](../../recursos/imagenes/url-partes.svg)

### 3.2. Sistema de nombres de dominio

DNS: sistema distribuido y jerárquico. FQDN (Fully Qualified Domain Name): nombre completo en la jerarquía.

Cuando no existe una respuesta en caché, el cliente consulta a su resolvedor recursivo. Este consulta a un servidor raíz, que le indica los servidores del dominio de nivel superior (TLD); después consulta al servidor del TLD, que lo dirige hacia el servidor autoritativo del dominio. Finalmente obtiene el registro solicitado, o sigue las referencias y alias necesarios, y devuelve la respuesta al cliente.

| Registro | Función |
| --- | --- |
| A / AAAA | Dirección IPv4 / IPv6. |
| CNAME | Alias de nombre. |
| MX | Servidor de correo. |
| NS | Servidor de nombres. |
| SOA | Información de autoridad de zona. |
| PTR | Resolución inversa: dirección IP a nombre. |
| TXT | Datos textuales. |
| HTTPS / SVCB | Parámetros de acceso a servicios compatibles. |

La resolución inversa consulta un PTR bajo `in-addr.arpa` en IPv4 (octetos en orden inverso) o bajo `ip6.arpa` en IPv6 (dígitos hexadecimales en orden inverso). Por ejemplo, para 192.0.2.18 se consulta `18.2.0.192.in-addr.arpa.`.

TLD genéricos (.org) y territoriales (.es); registrador tramita registros, registro gestiona TLD. DNSSEC autentica datos; DoT/DoH cifran transporte.

## 4. Principales servicios de Internet

### 4.1. Servicios y protocolos

| Servicio | Protocolos o tecnologías |
| --- | --- |
| Web | HTTP, HTTPS, HTML, CSS, JavaScript. |
| Correo electrónico | SMTP, IMAP, POP3, MIME. |
| Transferencia de archivos | FTP, FTPS, SFTP, HTTPS. |
| Acceso remoto | SSH, RDP, VPN. |
| Resolución de nombres | DNS. |
| Mensajería y presencia | XMPP, servicios sobre HTTPS y WebSocket. |
| Telefonía y videoconferencia | SIP, RTP, SRTP, WebRTC. |
| Sincronización temporal | NTP. |
| Distribución multimedia | HTTP, HLS, MPEG-DASH. |
| Intercambio entre pares | P2P, por ejemplo BitTorrent. |

### 4.2. Arquitectura de la Web

HTML: estructura; CSS: presentación; JavaScript: comportamiento. Servidores web: Apache HTTP Server, Nginx, IIS. Alojamiento virtual por nombre (Host/SNI) o por IP/puerto.

Proxy directo: representa cliente. Proxy inverso: representa servidores de origen. Balanceador: distribuye carga. CDN: entrega contenido desde nodos distribuidos.

## 5. HTTP

### 5.1. Fundamentos y versiones

HTTP (Hypertext Transfer Protocol): petición/respuesta, capa de aplicación, sin estado de sesión propio.

| Versión | Características |
| --- | --- |
| HTTP/0.9 | Intercambio histórico muy simple. |
| HTTP/1.0 | Cabeceras, métodos y códigos de estado; conexiones no persistentes por defecto. |
| HTTP/1.1 | Conexiones persistentes por defecto, Host, delimitación de mensajes y mejoras de caché. |
| HTTP/2 | Tramas binarias, flujos multiplexados, compresión HPACK de cabeceras; normalmente sobre TLS y TCP. |
| HTTP/3 | Flujos sobre QUIC y UDP, compresión QPACK y seguridad integrada mediante TLS 1.3. |

RFC 9110 define semántica HTTP común; RFC 9111 regula caché; RFC 9112, 9113 y 9114 describen HTTP/1.1, HTTP/2 y HTTP/3 respectivamente.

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

HTTP/1.1: línea inicial, cabeceras, línea vacía y cuerpo opcional.

Ejemplo de línea de petición: `GET /catalogo HTTP/1.1`; de respuesta: `HTTP/1.1 200 OK`.

HTTP/2 y HTTP/3: tramas y campos estructurados. Pseudocampos: `:method`, `:scheme`, `:authority`, `:path` y `:status` según mensaje.

### 5.3. Métodos HTTP

| Método | Función | Seguro | Idempotente |
| --- | --- | --- | --- |
| GET | Obtener representación. | Sí | Sí |
| HEAD | Obtener metadatos sin contenido de respuesta. | Sí | Sí |
| POST | Procesar contenido según semántica del recurso. | No | No por definición |
| PUT | Crear o reemplazar estado del recurso identificado. | No | Sí |
| PATCH | Aplicar modificaciones parciales. | No | No por definición |
| DELETE | Solicitar eliminación de la asociación del recurso. | No | Sí |
| OPTIONS | Consultar opciones de comunicación. | Sí | Sí |
| TRACE | Diagnóstico mediante retorno del mensaje recibido. | Sí | Sí |
| CONNECT | Establecer un túnel. | No | No |

Seguro: no solicita modificación del estado. Idempotente: repetir petición tiene el mismo efecto pretendido, no necesariamente idéntica respuesta.

**WebDAV (Web Distributed Authoring and Versioning)**

WebDAV (RFC 4918) amplía HTTP para gestionar recursos remotos, propiedades y colecciones.

| Método | Función |
| --- | --- |
| PROPFIND / PROPPATCH | Consultar o modificar propiedades. |
| MKCOL | Crear una colección. |
| COPY / MOVE | Copiar o mover recursos. |
| LOCK / UNLOCK | Gestionar bloqueos. |

207 Multi-Status: resultados de varios recursos u operaciones.

### 5.4. Códigos de estado

| Familia | Significado |
| --- | --- |
| 1xx | Información provisional. |
| 2xx | Éxito. |
| 3xx | Redirección u otras acciones relacionadas. |
| 4xx | Error atribuible a la petición o condiciones del cliente. |
| 5xx | Error del servidor o intermediario. |

| Código | Significado |
| --- | --- |
| 100 Continue | Continuar con el envío del contenido. |
| 101 Switching Protocols | Cambio de protocolo en HTTP/1.1. |
| 200 OK | Petición satisfactoria. |
| 201 Created | Recurso creado. |
| 202 Accepted | Petición aceptada para su procesamiento, aún pendiente de completar. |
| 204 No Content | Éxito sin contenido. |
| 206 Partial Content | Representación parcial. |
| 207 Multi-Status | Resultados de varios recursos (WebDAV). |
| 301 / 308 | Permanente; 308 conserva método. |
| 302 / 307 | Temporal; 307 conserva método. |
| 303 See Other | Consultar otro recurso, normalmente mediante GET. |
| 304 Not Modified | Reutilizar representación validada en caché. |
| 400 Bad Request | Petición incorrecta. |
| 401 Unauthorized | Faltan credenciales válidas; requiere desafío de autenticación. |
| 403 Forbidden | Servidor rechaza la petición. |
| 404 Not Found | Recurso no encontrado o no revelado. |
| 405 Method Not Allowed | Método no permitido para el recurso; requiere el campo Allow. |
| 406 Not Acceptable | No existe una representación aceptable según negociación. |
| 408 Request Timeout | Solicitud incompleta dentro del tiempo de espera del servidor. |
| 409 Conflict | Conflicto con el estado actual. |
| 412 Precondition Failed | Precondición incumplida. |
| 413 Content Too Large | Contenido superior al límite admitido. |
| 415 Unsupported Media Type | Formato no admitido. |
| 416 Range Not Satisfiable | Rango solicitado no satisfacible. |
| 422 Unprocessable Content | Contenido comprendido pero no procesable. |
| 429 Too Many Requests | Exceso de peticiones. |
| 500 Internal Server Error | Error interno. |
| 501 Not Implemented | Funcionalidad no implementada. |
| 502 Bad Gateway | Respuesta inválida de servidor ascendente. |
| 503 Service Unavailable | Servicio temporalmente indisponible. |
| 504 Gateway Timeout | Espera agotada del servidor ascendente. |

307/308 conservan método y contenido; 301/302 pueden convertir POST en GET; 303 normalmente GET (o HEAD).

304 valida caché, no redirige a otra URI.

### 5.5. Cabeceras y negociación de contenido

| Campo | Función |
| --- | --- |
| Host | Autoridad de destino en HTTP/1.1. |
| Accept | Tipos de representación aceptados. |
| Accept-Language | Preferencias lingüísticas. |
| Accept-Encoding | Codificaciones de contenido aceptadas. |
| Content-Type | Tipo de medio del contenido. |
| Content-Encoding | Codificación aplicada al contenido. |
| Content-Length | Longitud del contenido en octetos cuando procede. |
| Transfer-Encoding | Codificación de transferencia en HTTP/1.1. |
| Authorization | Credenciales de acceso. |
| WWW-Authenticate | Desafío de autenticación. |
| Location | Referencia de recurso, por ejemplo en redirecciones. |
| Range / Content-Range | Solicitud y descripción de rangos. |
| Vary | Campos de petición que influyen en selección de respuesta. |

Tipos de medio: text/html, application/json, application/xml, multipart/form-data. Chunked: delimitación de contenido HTTP/1.1 de longitud inicialmente desconocida; no se usa en HTTP/2 ni HTTP/3.

| Campo adicional | Función |
| --- | --- |
| User-Agent | Información declarada sobre el agente cliente. |
| Server | Información declarada sobre el servidor. |
| Date | Fecha de generación del mensaje, no fecha de modificación del archivo. |
| Content-Disposition | Presentación en línea o descarga y nombre sugerido. |
| Connection | Opciones de conexión en HTTP/1.x; no se admite como campo específico de conexión en HTTP/2 o HTTP/3. |
| Accept-Charset | Preferencia histórica de juegos de caracteres; actualmente deprecada. |

Content-Encoding: codificación de representación (gzip). Transfer-Encoding: codificación de transferencia HTTP/1.1.

### 5.6. Caché HTTP

Squid: proxy y caché HTTP. Proxy de interceptación (habitualmente transparente): recibe tráfico redirigido sin configuración explícita del cliente.

Una respuesta fresca suele poder reutilizarse sin consultar al servidor. Si necesita validación, la caché puede enviar `If-None-Match` con el `ETag` guardado. Un `304 Not Modified` permite reutilizar el cuerpo ya almacenado. El `ETag` distingue versiones de una representación: es opaco, no tiene por qué ser un hash y puede ser débil (prefijo `W/`).

| Directiva o campo | Función |
| --- | --- |
| Cache-Control: max-age | Tiempo de frescura en segundos. |
| Cache-Control: no-cache | Exige validación antes de reutilizar, no prohíbe almacenar. |
| Cache-Control: no-store | Ordena no almacenar la respuesta según las reglas aplicables. |
| Cache-Control: private | Restringe almacenamiento en cachés compartidas. |
| Cache-Control: public | Permite almacenamiento por una caché compartida cuando se cumplen las demás condiciones. |
| ETag / If-None-Match | Validación mediante etiqueta de entidad. |
| Last-Modified / If-Modified-Since | Validación mediante fecha. |
| Expires | Fecha de expiración. |
| Age | Edad estimada de respuesta almacenada. |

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

Cookies: Set-Cookie (servidor), Cookie (cliente). Sesión: puede identificar estado almacenado en servidor.

| Atributo de cookie | Función |
| --- | --- |
| Secure | Restringe envío a canales seguros según reglas del navegador. |
| HttpOnly | Impide acceso mediante interfaces de script ordinarias. |
| SameSite | Restringe determinados envíos entre sitios. |
| Domain / Path | Delimitan alcance de envío. |
| Max-Age / Expires | Persistencia temporal. |

Basic: Base64, sin cifrado; requiere TLS. Bearer: token por posesión. OAuth 2.0: autorización; OpenID Connect: autenticación.

### 5.8. Comunicación web y políticas del navegador

Origen = esquema + host + puerto. Same-origin policy restringe accesos entre orígenes; CORS permite al servidor autorizarlos con `Access-Control-Allow-Origin`. Preflight: `OPTIONS` con `Origin` y `Access-Control-Request-Method`. `Access-Control-Request-Headers` se añade solo si hay cabeceras de petición no seguras para CORS. La respuesta incluye `Access-Control-Allow-Methods` y `Access-Control-Allow-Headers` cuando corresponda. CORS no sustituye autenticación/autorización.

WebSocket: comunicación bidireccional persistente. SSE (Server-Sent Events): eventos servidor → cliente por HTTP. REST: estilo arquitectónico, no transporte.

Preflight fallido no implica necesariamente HTTP 405. El comodín de origen no permite compartir respuestas con credenciales en el modo correspondiente.

## 6. SSL y TLS

### 6.1. Evolución y finalidad

SSL (Secure Sockets Layer): precursor de TLS (Transport Layer Security). TLS: confidencialidad, integridad y autenticación según configuración.

| Versión | Situación técnica |
| --- | --- |
| SSL 2.0 / 3.0 | Obsoletas e inseguras. |
| TLS 1.0 / 1.1 | Deprecadas por RFC 8996. |
| TLS 1.2 | Utilizable con configuración adecuada; RFC 5246 histórico sustituido por RFC 9846, que establece nuevos requisitos para implementaciones TLS 1.2. |
| TLS 1.3 | Versión publicada originalmente en RFC 8446 (2018), sustituida por RFC 9846 (julio de 2026). |

TLS no garantiza veracidad del contenido ni seguridad de aplicación.

### 6.2. Componentes y algoritmos

| Elemento | Función |
| --- | --- |
| Handshake | Negociación, autenticación y establecimiento de secretos. |
| Record | Protección de datos mediante claves de tráfico. |
| Alert | Notificación de errores y cierre. |
| ChangeCipherSpec | Cambio de estado criptográfico en versiones anteriores; en TLS 1.3 puede aparecer por compatibilidad. |

TLS 1.3: AEAD (AES-GCM, ChaCha20-Poly1305, entre otros) y HKDF. Suite selecciona AEAD y hash de HKDF; acuerdo de claves y firma se negocian aparte.

ECDHE: acuerdo efímero, secreto hacia adelante (forward secrecy). PSK: claves precompartidas; no todos los modos tienen secreto hacia adelante.

| Tipo de contenido Record | Identificador |
| --- | --- |
| ChangeCipherSpec | 20 |
| Alert | 21 |
| Handshake | 22 |
| Application Data | 23 |

TLS 1.3: registros cifrados ordinarios con tipo externo Application Data (23); tipo real dentro del cifrado. Sin compresión TLS.

TLS 1.2: `TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256` → ECDHE acuerdo, RSA firma, AES-128-GCM cifrado autenticado, SHA-256 función pseudoaleatoria. TLS 1.3: `TLS_AES_128_GCM_SHA256` → AES-128-GCM y SHA-256 para HKDF; no fija intercambio ni firma.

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

ClientHello: anuncia versiones, algoritmos, extensiones y contribución de claves. ServerHello: selecciona parámetros; tras él, mensajes ordinarios de handshake cifrados.

CertificateVerify: demuestra posesión de clave privada firmando contexto del handshake. Finished: autentica intercambio con claves derivadas. mTLS: autenticación del cliente mediante certificado además del servidor.

Reanudación: PSK. Datos tempranos 0-RTT: riesgo de repetición de solicitudes; evitar para operaciones no aptas para repetición.

| Establecimiento TLS | Latencia habitual del handshake |
| --- | --- |
| TLS 1.2 completo | Dos viajes de ida y vuelta (2 RTT) antes de enviar datos de aplicación en el intercambio convencional. |
| TLS 1.3 completo | Un viaje de ida y vuelta (1 RTT) para que el cliente complete su vuelo final y pueda enviar datos. |
| TLS 1.3 reanudado | Puede admitir datos tempranos 0-RTT con PSK y condiciones específicas; no implica que la autenticación del nuevo intercambio haya concluido. |

HelloRetryRequest: solicita repetir ClientHello con parámetros apropiados; añade un RTT. Latencias excluyen DNS/transporte.

**Comparación con TLS 1.2**

TLS 1.2 con ECDHE: ServerHello, Certificate, ServerKeyExchange, ServerHelloDone → ClientKeyExchange, ChangeCipherSpec, Finished → ChangeCipherSpec, Finished. El intercambio RSA estático histórico no aporta secreto hacia adelante y desaparece en TLS 1.3.

### 6.4. Certificados y validación

X.509: vincula clave pública e identidad mediante firma CA. Servidor envía certificado e intermedios; cliente dispone de anclas de confianza.

Validación: firmas, vigencia, identidad (Subject Alternative Name, SAN), restricciones, usos y revocación según política (CRL/OCSP). Autofirmado requiere confianza explícita.

DV, OV y EV: validación de dominio, organización y extendida; no niveles de cifrado. ACME (RFC 8555): automatiza emisión y renovación.

X.509 v3: versión, serie, emisor, sujeto, vigencia, clave pública, algoritmo y firma. SAN: identidad del servicio; Basic Constraints: indica si puede actuar como CA; Key Usage/EKU: usos permitidos. Comodín *.example.org: un nivel, no dominio raíz ni subdominio anidado.

| Formato | Uso |
| --- | --- |
| DER | Codificación binaria ASN.1. |
| PEM | Representación textual Base64 con delimitadores; puede contener certificados o claves. |
| .cer / .crt | Extensiones habituales de certificados, en DER o PEM. |
| PKCS#12 (.p12 / .pfx) | Contenedor de certificados y, opcionalmente, claves privadas. |
| JKS | Formato histórico de almacén Java. |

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

TLS convencional no oculta necesariamente SNI, IP, tamaños ni tiempos. ECH (RFC 9849, marzo de 2026) cifra el ClientHello interno, incluido el nombre de servicio, con soporte compatible.

### 6.6. Vulnerabilidades históricas y mitigación

| Vulnerabilidad | Contexto y medida |
| --- | --- |
| BEAST | Debilidades asociadas a CBC en TLS 1.0; retirar versiones antiguas. |
| CRIME | Filtración por compresión TLS; desactivar compresión TLS. |
| BREACH | Filtración por compresión HTTP de respuestas con secretos; requiere mitigaciones de aplicación. |
| POODLE | Debilidades de SSL 3.0 CBC; eliminar SSL 3.0. |
| Logjam | Grupos Diffie-Hellman débiles; usar grupos y configuraciones adecuados. |
| Downgrade | Negociación forzada hacia opciones débiles; desactivar versiones obsoletas y utilizar protecciones de negociación. |
| Renegociación insegura | Problemas históricos de vinculación de intercambios; usar implementaciones actualizadas. |
| Truncamiento | Cierre prematuro no autenticado; comprobar cierre y delimitación según protocolo. |

## 7. HTTPS

### 7.1. Funcionamiento

HTTPS: HTTP protegido por TLS. HTTP/1.1 y HTTP/2: TCP 443 habitual; HTTP/3: QUIC/UDP 443.

HTTP/3 no usa TCP. Terminación TLS en proxy inverso protege hasta el proxy; tramo posterior depende de configuración.

### 7.2. Protección y límites

| Mecanismo | Función |
| --- | --- |
| HSTS (HTTP Strict Transport Security) | Indica al navegador que utilice HTTPS durante un periodo. |
| CSP (Content Security Policy) | Restringe fuentes y comportamientos de contenido según política; directivas como script-src, img-src y style-src. |
| Secure y HttpOnly | Reducen determinados riesgos asociados a cookies. |
| Redirección HTTP a HTTPS | Facilita migración, pero no protege la petición HTTP inicial. |
| mTLS | Autenticación mutua mediante certificados cuando se configura. |

HSTS: `Strict-Transport-Security`, recibido por HTTPS; precarga protege primer acceso en navegadores compatibles. No requiere 301. CSP: `Content-Security-Policy` (por ejemplo `script-src` y `'self'`); distinta de CORS. Contenido mixto: página HTTPS solicita recursos inseguros.

HTTPS protege transporte, no elimina SQLi, XSS, CSRF ni fallos de autorización.

## 8. Administración y diagnóstico de servicios web

### 8.1. Comprobaciones básicas

| Comando u opción | Función |
| --- | --- |
| `curl -I` | Petición HEAD. |
| `curl -v` | Detalles de conexión y protocolo. |
| `curl -i` | Incluye cabeceras de respuesta. |
| `curl -L` | Sigue redirecciones. |
| `curl --http2` / `--http3` | Solicita HTTP/2 o HTTP/3 si existe soporte. |
| `openssl s_client -connect` | Cliente de prueba TLS (host:puerto). |
| `-servername` | Envía nombre SNI. |
| `-verify_hostname` | Comprueba nombre esperado. |
| `-verify_return_error` | Interrumpe ante error de validación. |
| `apachectl configtest` | Comprueba sintaxis Apache. |
| `apachectl -S` | Muestra configuración de sitios virtuales. |
| `nginx -t` | Valida configuración Nginx. |
| `iisreset /restart` | Reinicia IIS; puede afectar a todos los sitios. |

| Directiva Apache | Función |
| --- | --- |
| `VirtualHost` | Contenedor de configuración de sitio virtual. |
| `ServerName` | Nombre principal del servidor virtual. |
| `ServerAlias` | Nombres alternativos. |
| `DocumentRoot` | Directorio raíz de documentos. |
| `Listen` | Direcciones y puertos de escucha. |

DevTools del navegador: peticiones, respuestas, tiempos, caché, cookies y errores. No desactivar validación de certificados como solución permanente.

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
