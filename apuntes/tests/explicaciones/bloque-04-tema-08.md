# Anexo explicativo de tests · IV.8. Internet: arquitectura de red. Origen, evolución y estado actual. Principales servicios. Protocolos HTTP, HTTPS y SSL/TLS.

[Cuestionario y solucionario](../bloque-04-tema-08.md)

## Pregunta 1 · D

En Apache HTTP Server, `ServerName` establece el nombre principal con el que se identifica un servidor virtual. Los nombres adicionales se declaran con `ServerAlias`. [Apache HTTP Server, directivas del núcleo](https://httpd.apache.org/docs/2.4/mod/core.html) · [Bloque IV, tema 8, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#81-comprobaciones-básicas).

## Pregunta 2 · B

El RFC 9114 especifica HTTP/3, que transporta los intercambios HTTP sobre flujos QUIC. La semántica común de los métodos y códigos de estado se define en el RFC 9110. [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 3 · D

MKCOL crea una colección WebDAV en el URI de la petición. Una colección permite organizar otros recursos, de forma comparable a un directorio. [RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 4 · C

BitTorrent divide el contenido en piezas que los participantes pueden intercambiar entre sí. Cada participante puede recibir partes de varios pares y distribuir a otros las que ya posee. [BitTorrent, BEP 3](https://www.bittorrent.org/beps/bep_0003.html) · [Bloque IV, tema 8, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#41-servicios-y-protocolos).

## Pregunta 5 · A

ECDHE establece un secreto de sesión mediante claves efímeras de curva elíptica. Con parámetros adecuados, el compromiso posterior de una clave de autenticación de largo plazo no permite derivar el secreto de sesiones anteriores. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#62-componentes-y-algoritmos).

## Pregunta 6 · D

El RFC 9112 especifica el formato de los mensajes y el funcionamiento de las conexiones HTTP/1.1. El RFC 9110 define la semántica que comparten las distintas versiones de HTTP. [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 7 · D

`Content-Disposition` con la disposición `attachment` indica que la respuesta debe tratarse como adjunto. Los parámetros `filename` o `filename*` permiten sugerir un nombre al guardarla. [RFC 6266](https://www.rfc-editor.org/rfc/rfc6266.html) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido).

## Pregunta 8 · C

BREACH se asocia a la exposición de información confidencial en respuestas HTTP comprimidas. La mitigación corresponde a la capa de aplicación, por ejemplo, excluyendo de la compresión las respuestas que contienen secretos. [RFC 7457](https://www.rfc-editor.org/rfc/rfc7457.html) · [Bloque IV, tema 8, § 6.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#66-vulnerabilidades-históricas-y-mitigación).

## Pregunta 9 · D

La extensión `key_share` lleva las contribuciones públicas al establecimiento de claves de TLS 1.3. Los extremos las usan para derivar el secreto compartido del intercambio. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#63-establecimiento-tls-13) · [Bloque IV, tema 8, § 6.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#65-extensiones-relevantes).

## Pregunta 10 · C

El código 307 (Temporary Redirect) indica un cambio temporal de ubicación. Si el cliente sigue automáticamente la redirección, conserva el método de la petición. [RFC 9110, § 15.4.8](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.8) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 11 · C

La IETF (Internet Engineering Task Force) desarrolla estándares técnicos de Internet, entre ellos las especificaciones de HTTP. Los documentos aprobados pueden publicarse en la serie RFC. [IETF, proceso de normalización](https://www.ietf.org/process/process/) · [Bloque IV, tema 8, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#13-gobernanza-y-normalización).

## Pregunta 12 · D

Handshake es el protocolo interno que negocia los parámetros de TLS, establece secretos y autentica a los extremos cuando procede. La capa de registros protege los mensajes una vez que dispone de las claves correspondientes. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#62-componentes-y-algoritmos) · [Bloque IV, tema 8, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#63-establecimiento-tls-13).

## Pregunta 13 · A

`Vary` señala qué campos de la petición condicionan la representación seleccionada, como `Accept-Encoding`. Una caché consulta esos campos antes de reutilizar la variante almacenada. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido) · [Bloque IV, tema 8, § 5.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http).

## Pregunta 14 · D

QPACK comprime campos de cabecera y tráiler en HTTP/3. Su diseño se adapta al transporte en varios flujos QUIC, que pueden progresar de forma independiente. [RFC 9204](https://www.rfc-editor.org/rfc/rfc9204.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 15 · C

La directiva `script-src` de Content Security Policy define las fuentes de scripts permitidas y otras condiciones de ejecución de scripts para un documento. Puede restringir, por ejemplo, la carga a orígenes autorizados. [W3C, Content Security Policy](https://www.w3.org/TR/CSP3/#directive-script-src) · [Bloque IV, tema 8, § 5.8](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#58-comunicación-web-y-políticas-del-navegador) · [Bloque IV, tema 8, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#72-protección-y-límites).

## Pregunta 16 · B

El RFC 9110 unifica la semántica de HTTP, incluidos métodos, códigos de estado y campos comunes. Los RFC de cada versión detallan cómo se transportan sus mensajes. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 17 · B

PKCS#11 define una interfaz de programación para módulos criptográficos, como tokens y módulos de seguridad hardware (HSM). La interfaz permite invocar operaciones criptográficas y gestionar objetos como claves y certificados. [OASIS, especificación PKCS#11](https://docs.oasis-open.org/pkcs11/pkcs11-spec/v3.1/pkcs11-spec-v3.1.html) · [Bloque IV, tema 8, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#64-certificados-y-validación).

## Pregunta 18 · B

WHATWG mantiene HTML y Fetch como estándares vivos. Su modelo de publicación incorpora cambios en la especificación mantenida de forma continua. [WHATWG, estándares vivos](https://whatwg.org/) · [Bloque IV, tema 8, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#13-gobernanza-y-normalización).

## Pregunta 19 · D

El World Wide Web Consortium (W3C) se fundó en 1994. Su propósito es desarrollar estándares para la Web y favorecer la interoperabilidad. [W3C, fundación del consorcio](https://www.w3.org/news/1994/world-wide-web-consortium-w3c-founded/) · [Bloque IV, tema 8, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#21-evolución-histórica).

## Pregunta 20 · D

TRACE solicita una devolución diagnóstica del mensaje HTTP recibido por el destinatario final. Permite observar el mensaje tal como llegó tras pasar por los intermediarios. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 21 · D

La trama `SETTINGS` comunica parámetros que afectan a una conexión HTTP/2. Se envía en el identificador de flujo 0 porque su alcance es la conexión. [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 22 · D

HLS (HTTP Live Streaming) entrega contenido multimedia mediante listas de reproducción y segmentos accesibles por HTTP. Con varias variantes disponibles, el reproductor puede adaptar la calidad a las condiciones de la conexión. [RFC 8216](https://www.rfc-editor.org/rfc/rfc8216.html) · [Bloque IV, tema 8, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#41-servicios-y-protocolos).

## Pregunta 23 · D

Mosaic apareció en 1993 y contribuyó a difundir la Web gráfica. Permitía presentar texto e imágenes en una misma interfaz de navegación. [W3C, historia de la Web](https://www.w3.org/History.html) · [Bloque IV, tema 8, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#21-evolución-histórica).

## Pregunta 24 · B

`Range` permite solicitar una parte de los datos de la representación. Con la unidad `bytes`, el cliente identifica el intervalo de octetos deseado. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido).

## Pregunta 25 · C

Basic Constraints incluye el indicador `cA`, que señala si el sujeto del certificado puede actuar como autoridad de certificación. La extensión también puede limitar la longitud de la cadena subordinada. [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html) · [Bloque IV, tema 8, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#64-certificados-y-validación).

## Pregunta 26 · A

CRIME se asoció históricamente a la filtración de información a través de la compresión de TLS. TLS 1.3 prescinde de esa compresión. [RFC 7457](https://www.rfc-editor.org/rfc/rfc7457.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#66-vulnerabilidades-históricas-y-mitigación).

## Pregunta 27 · B

`Age` expresa en segundos cuánto tiempo estima la caché que ha transcurrido desde que el origen generó o validó la respuesta. Ese valor interviene en la evaluación de la frescura. [RFC 9111, § 5.1](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.1) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido) · [Bloque IV, tema 8, § 5.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http).

## Pregunta 28 · C

La IRTF (Internet Research Task Force) promueve investigación a largo plazo sobre tecnologías de Internet. Su actividad se organiza en grupos de investigación, mientras que la IETF desarrolla especificaciones de ingeniería y estándares. [IRTF, cometido y grupos de investigación](https://irtf.org/) · [Bloque IV, tema 8, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#13-gobernanza-y-normalización).

## Pregunta 29 · A

La suite `TLS_AES_128_GCM_SHA256` fija AES-128-GCM para el cifrado autenticado y SHA-256 como función hash de HKDF. TLS 1.3 negocia aparte los mecanismos de acuerdo de claves y de firma. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#62-componentes-y-algoritmos).

## Pregunta 30 · D

El RFC 3986 define la sintaxis genérica de los URI y sus componentes. También explica cómo se resuelven referencias relativas frente a un URI base. [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986.html) · [Bloque IV, tema 8, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#31-uri-url-y-urn).

## Pregunta 31 · A

En el tránsito IP, un proveedor transporta el tráfico de su cliente hacia otras redes y le ofrece conectividad más allá de sus propios destinos. Es un servicio de alcance distinto del intercambio directo de rutas entre pares. [Bloque IV, tema 8, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#12-redes-de-acceso-transporte-e-interconexión).

## Pregunta 32 · A

408 (Request Timeout) indica que el servidor agotó el tiempo dispuesto para recibir la petición completa. El código describe la espera por la solicitud en el servidor que la recibe. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 33 · B

Una CDN (Content Delivery Network) distribuye o sirve contenido desde nodos repartidos geográficamente. Aproximar las respuestas a los usuarios puede reducir latencia y carga del servidor de origen. [Bloque IV, tema 8, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#12-redes-de-acceso-transporte-e-interconexión) · [Bloque IV, tema 8, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#22-características-de-internet-contemporánea).

## Pregunta 34 · B

Subject Alternative Name (SAN) contiene identificadores como nombres DNS o direcciones IP. La validación compara el identificador del servicio esperado con una entrada del tipo adecuado. [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html) · [Bloque IV, tema 8, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#64-certificados-y-validación).

## Pregunta 35 · A

Los primeros nodos de ARPANET entraron en funcionamiento en 1969. Durante ese año se incorporaron los primeros cuatro equipos de la red experimental. [Internet Society, historia de Internet](https://www.internetsociety.org/internet/history-internet/brief-history-internet/) · [Bloque IV, tema 8, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#21-evolución-histórica).

## Pregunta 36 · A

El subcomando `s_client` de OpenSSL actúa como un cliente TLS de diagnóstico. Sus resultados permiten examinar el establecimiento de la conexión y los certificados presentados por un servicio bajo administración. [OpenSSL, manual de s_client](https://docs.openssl.org/master/man1/openssl-s_client/) · [Bloque IV, tema 8, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#81-comprobaciones-básicas).

## Pregunta 37 · B

La última milla es el tramo de la red de acceso que une al abonado con la infraestructura del operador. El medio puede ser fibra, cobre o un enlace inalámbrico. [Bloque IV, tema 8, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#12-redes-de-acceso-transporte-e-interconexión).

## Pregunta 38 · A

Al usar `curl -I` con una URL HTTP, la herramienta envía HEAD y muestra las cabeceras de la respuesta. El método HEAD permite obtener metadatos sin descargar el contenido de respuesta. [curl, manual de la opción HEAD](https://curl.se/docs/manpage.html#-I) · [Bloque IV, tema 8, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#81-comprobaciones-básicas).

## Pregunta 39 · D

PROPPATCH establece o elimina propiedades de un recurso WebDAV. PROPFIND se emplea para consultarlas. [RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 40 · D

406 (Not Acceptable) indica que la negociación de contenido no ha encontrado una representación aceptable según la petición y que el servidor no ofrece una alternativa predeterminada en esa respuesta. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido).

## Pregunta 41 · D

SNI (Server Name Indication) permite al cliente señalar el nombre del servidor en TLS. El extremo receptor puede seleccionar el certificado apropiado cuando aloja varios servicios en la misma dirección. [RFC 6066](https://www.rfc-editor.org/rfc/rfc6066.html) · [Bloque IV, tema 8, § 6.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#65-extensiones-relevantes).

## Pregunta 42 · C

La directiva `private` impide que una caché compartida almacene la respuesta. Una caché privada puede almacenarla si cumple las demás reglas. [RFC 9111, § 5.2.2.7](https://www.rfc-editor.org/rfc/rfc9111#section-5.2.2.7) · [Bloque IV, tema 8, § 5.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http).

## Pregunta 43 · B

CertificateVerify firma el contexto del intercambio con la clave privada asociada al certificado presentado. El otro extremo verifica esa firma con la clave pública del certificado. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#63-establecimiento-tls-13).

## Pregunta 44 · B

El signo `#` inicia el componente de fragmento de un URI. En una URL web suele identificar una parte del recurso que el cliente interpreta después de recibir la representación. [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986.html) · [Bloque IV, tema 8, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#31-uri-url-y-urn).

## Pregunta 45 · D

TLS 1.3 elimina el transporte de claves mediante RSA estático de las suites históricas de TLS 1.2. RSA sigue disponible como algoritmo de firma para autenticar el intercambio en los esquemas permitidos. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#61-evolución-y-finalidad) · [Bloque IV, tema 8, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#62-componentes-y-algoritmos).

## Pregunta 46 · C

WINDOW_UPDATE aumenta el crédito que el receptor anuncia a su par para enviar datos en HTTP/2. El incremento puede aplicarse a un flujo concreto o a toda la conexión. [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 47 · B

ALPN (Application-Layer Protocol Negotiation) permite seleccionar el protocolo de aplicación durante el establecimiento TLS. El identificador `h2` corresponde a HTTP/2. [RFC 7301](https://www.rfc-editor.org/rfc/rfc7301.html) · [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) · [Bloque IV, tema 8, § 6.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#65-extensiones-relevantes).

## Pregunta 48 · C

La propiedad `javax.net.ssl.trustStore` indica a JSSE la ruta del almacén de certificados usados para decidir en qué pares se confía. `javax.net.ssl.keyStore` señala el almacén que puede contener la identidad y la clave privada propias. [Oracle, guía de JSSE](https://docs.oracle.com/en/java/javase/26/security/java-secure-socket-extension-jsse-reference-guide.html) · [Bloque IV, tema 8, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#81-comprobaciones-básicas).

## Pregunta 49 · C

TLS 1.3 utiliza HKDF, una función de derivación basada en HMAC. Deriva secretos y claves diferenciados para el establecimiento del canal y para la protección del tráfico de aplicación. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html) · [Bloque IV, tema 8, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#62-componentes-y-algoritmos).

## Pregunta 50 · C

La directiva de respuesta `no-store` prohíbe que la caché almacene la respuesta conforme a las reglas HTTP. `no-cache` permite el almacenamiento y exige validación antes de la reutilización. [RFC 9111, § 5.2.2.5](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2.5) · [Bloque IV, tema 8, § 5.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http).

## Pregunta 51 · B

El RFC 8555 define ACME (Automatic Certificate Management Environment). Permite automatizar la comprobación de control de los identificadores y la solicitud y gestión de certificados. [RFC 8555](https://www.rfc-editor.org/rfc/rfc8555.html) · [Bloque IV, tema 8, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#64-certificados-y-validación).

## Pregunta 52 · A

405 (Method Not Allowed) se aplica cuando el servidor conoce el método, pero este no está permitido en el recurso de destino. La respuesta debe incluir `Allow` con los métodos admitidos. [RFC 9110, § 15.5.6](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.5.6) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido).

## Pregunta 53 · A

POODLE identifica una debilidad histórica en el tratamiento del relleno CBC de SSL 3.0. El RFC 7568 establece que SSL 3.0 no debe usarse ni negociarse. [RFC 7568](https://www.rfc-editor.org/rfc/rfc7568.html) · [Bloque IV, tema 8, § 6.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#66-vulnerabilidades-históricas-y-mitigación).

## Pregunta 54 · C

Un IXP (Internet Exchange Point) facilita que varios sistemas autónomos se interconecten mediante una infraestructura compartida. Los acuerdos de intercambio determinan las rutas que anuncia cada operador. [Bloque IV, tema 8, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#12-redes-de-acceso-transporte-e-interconexión).

## Pregunta 55 · A

IDNA (Internationalized Domain Names in Applications) representa etiquetas de dominio con caracteres internacionales en un formato compatible con DNS. Las etiquetas ASCII equivalentes usan el prefijo `xn--`. [RFC 5890](https://www.rfc-editor.org/rfc/rfc5890.html) · [Bloque IV, tema 8, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#31-uri-url-y-urn).

## Pregunta 56 · C

El RFC 8996 declara obsoletas las versiones TLS 1.0 y TLS 1.1 y prohíbe negociarlas. Las versiones posteriores se usan según los requisitos de compatibilidad y seguridad aplicables. [RFC 8996](https://www.rfc-editor.org/rfc/rfc8996.html) · [Bloque IV, tema 8, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#61-evolución-y-finalidad).

## Pregunta 57 · A

100 (Continue) es una respuesta provisional que permite al cliente continuar enviando el contenido de su petición. Es habitual en el intercambio iniciado con `Expect: 100-continue`. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 58 · D

HEAD solicita las cabeceras que corresponderían a GET, con las excepciones previstas para campos que dependen de generar el contenido. El servidor omite el cuerpo de respuesta. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 59 · C

En la enumeración ContentType de TLS, `handshake` tiene el valor 22. Este tipo identifica mensajes de establecimiento cuando el tipo se transmite en claro o dentro de la parte cifrada, según el registro. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#62-componentes-y-algoritmos).

## Pregunta 60 · B

`RST_STREAM` termina de inmediato un flujo concreto de HTTP/2. Otros flujos de la misma conexión pueden continuar su intercambio. [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 61 · C

ARPANET realizó su transición de NCP a TCP/IP el 1 de enero de 1983. A partir de ese cambio, sus nodos se comunicaron con la nueva familia de protocolos. [Internet Society, historia de Internet](https://www.internetsociety.org/internet/history-internet/brief-history-internet/) · [Bloque IV, tema 8, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#21-evolución-histórica).

## Pregunta 62 · D

Tim Berners-Lee presentó en el CERN la propuesta inicial de la Web en 1989. Buscaba facilitar que los investigadores localizaran y compartieran información mediante hipertexto. [CERN, origen de la Web](https://home.cern/science/computing/birth-web) · [Bloque IV, tema 8, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#21-evolución-histórica).

## Pregunta 63 · B

206 (Partial Content) indica que el servidor ha atendido una solicitud de rangos transfiriendo parte de la representación. Para un solo intervalo, `Content-Range` describe la porción transferida. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido).

## Pregunta 64 · D

Public Technical Identifiers (PTI), entidad afiliada a ICANN, opera las funciones IANA. Estas incluyen la coordinación de parámetros de protocolos y la gestión operativa de recursos numéricos y de la raíz del DNS. [IANA, funciones y organización](https://www.iana.org/about) · [Bloque IV, tema 8, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#13-gobernanza-y-normalización).

## Pregunta 65 · D

Finished verifica el historial del establecimiento TLS con un código de autenticación calculado a partir de claves derivadas. Su validación confirma que el extremo ha obtenido las claves correspondientes al intercambio. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#63-establecimiento-tls-13).

## Pregunta 66 · D

WebRTC proporciona API de navegador para comunicaciones en tiempo real de audio, vídeo y datos. Puede emplearse para videollamadas entre participantes de una aplicación web. [W3C, especificación WebRTC](https://www.w3.org/TR/webrtc/) · [Bloque IV, tema 8, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#41-servicios-y-protocolos).

## Pregunta 67 · B

`SameSite` condiciona el envío de cookies en contextos entre sitios. Los valores `Strict`, `Lax` y `None` expresan políticas distintas y `None` requiere `Secure` en navegadores compatibles. [IETF, borrador de especificación de cookies](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-rfc6265bis#section-4.1.2.7) · [Bloque IV, tema 8, § 5.7](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#57-sesiones-y-autenticación).

## Pregunta 68 · D

DELETE solicita eliminar la asociación entre el identificador del recurso y su funcionalidad actual. Es idempotente porque una repetición deja el mismo efecto previsto aunque la respuesta sea diferente. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 69 · C

El IAB (Internet Architecture Board) lleva a cabo la supervisión arquitectónica y atiende cuestiones del proceso de normalización de Internet. Su cometido incluye la coordinación técnica a largo plazo. [IAB, cometido](https://www.iab.org/about/) · [Bloque IV, tema 8, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#13-gobernanza-y-normalización).

## Pregunta 70 · B

`iisreset /restart` reinicia los servicios de IIS en el equipo, con impacto sobre los sitios atendidos por esa instancia. El alcance del enunciado comprende el servidor web completo. [Microsoft Learn, reinicio de IIS](https://learn.microsoft.com/es-es/troubleshoot/developer/webapps/iis/www-administration-management/using-iisreset-restart-iis-result-error) · [Bloque IV, tema 8, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#81-comprobaciones-básicas).

## Pregunta 71 · C

`DocumentRoot` fija el directorio desde el que Apache sirve los documentos de un sitio por defecto. Puede configurarse de forma independiente en un servidor virtual. [Apache HTTP Server, directivas del núcleo](https://httpd.apache.org/docs/2.4/mod/core.html) · [Bloque IV, tema 8, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#81-comprobaciones-básicas).

## Pregunta 72 · A

`Accept-Encoding` indica las codificaciones de contenido que el cliente acepta, como `gzip`. `Content-Encoding` identifica la codificación que realmente se ha aplicado en la respuesta. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#55-cabeceras-y-negociación-de-contenido).

## Pregunta 73 · D

HelloRetryRequest solicita un nuevo ClientHello cuando el servidor necesita otros parámetros para continuar, como una contribución de clave de un grupo compatible que el cliente no envió inicialmente. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#63-establecimiento-tls-13).

## Pregunta 74 · C

HPACK comprime los campos HTTP/2 mediante representaciones compactas y tablas de entradas. QPACK cumple la función equivalente en HTTP/3, adaptada a los flujos QUIC. [RFC 7541](https://www.rfc-editor.org/rfc/rfc7541.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 75 · C

Squid es un proxy con caché para HTTP. Puede reutilizar respuestas que se puedan almacenar conforme a sus políticas y a las reglas de caché del protocolo. [Squid, documentación oficial](https://www.squid-cache.org/Doc/) · [Bloque IV, tema 8, § 5.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http).

## Pregunta 76 · B

La Unión Internacional de Telecomunicaciones (UIT) es un organismo especializado de las Naciones Unidas. Su sector de normalización, UIT-T, publica recomendaciones en materia de telecomunicaciones. [UIT, presentación](https://www.itu.int/es/about/Pages/default.aspx) · [Bloque IV, tema 8, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#13-gobernanza-y-normalización).

## Pregunta 77 · B

FQDN (Fully Qualified Domain Name) designa un nombre que identifica por completo la posición de un nodo en el árbol DNS, desde su etiqueta hasta la raíz. El punto final expresa explícitamente esa raíz en la representación textual absoluta. [RFC 9499](https://www.rfc-editor.org/rfc/rfc9499.html) · [Bloque IV, tema 8, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#32-sistema-de-nombres-de-dominio).

## Pregunta 78 · D

En una comprobación previa CORS, el navegador envía OPTIONS para preguntar si el servidor permite la petición desde el origen indicado. La cabecera `Access-Control-Request-Method` señala el método que se desea usar después. [WHATWG, comprobación previa CORS](https://fetch.spec.whatwg.org/#cors-preflight-fetch) · [Bloque IV, tema 8, § 5.8](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#58-comunicación-web-y-políticas-del-navegador).

## Pregunta 79 · A

207 (Multi-Status) reúne estados que pueden corresponder a varios recursos o propiedades en una sola respuesta WebDAV. El cliente consulta los resultados individuales en el cuerpo de la respuesta. [RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 80 · A

Con 0-RTT los datos tempranos pueden repetirse, por lo que su recepción no garantiza que constituyan una ejecución nueva. La aplicación debe limitar ese modo a operaciones que toleren repetición y aplicar sus medidas de protección. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8470](https://www.rfc-editor.org/rfc/rfc8470.html) · [Bloque IV, tema 8, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#63-establecimiento-tls-13) · [Bloque IV, tema 8, § 6.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#66-vulnerabilidades-históricas-y-mitigación).

## Pregunta 81 · A

308 (Permanent Redirect) comunica un traslado permanente y obliga a mantener el método original si el cliente sigue la redirección automáticamente. Con un 301, el cliente puede convertir un POST en GET. [RFC 9110, § 15.4.9](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.9) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 82 · A

`Strict-Transport-Security` anuncia HSTS al navegador mediante una respuesta HTTPS. La política indica durante cuánto tiempo debe utilizar HTTPS para ese host. [RFC 6797](https://www.rfc-editor.org/rfc/rfc6797.html) · [Bloque IV, tema 8, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#72-protección-y-límites).

## Pregunta 83 · B

Un registro cifrado ordinario de TLS 1.3 lleva Application Data, valor 23, como tipo externo. El tipo efectivo del mensaje queda protegido dentro del registro cifrado. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 8, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#62-componentes-y-algoritmos).

## Pregunta 84 · A

502 (Bad Gateway) indica que una pasarela o proxy recibió una respuesta inválida del servidor ascendente. 504 (Gateway Timeout) corresponde a la falta de una respuesta a tiempo. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 85 · B

101 (Switching Protocols) confirma un cambio de protocolo aceptado por el servidor en HTTP/1.1. El campo `Upgrade` identifica el protocolo al que se cambia. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 86 · C

El RFC 9846, publicado en julio de 2026, sustituye al RFC 8446 como especificación de TLS 1.3. El RFC 8446 corresponde a la publicación original de esa versión en 2018. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html) · [Bloque IV, tema 8, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#61-evolución-y-finalidad).

## Pregunta 87 · D

PROPFIND devuelve propiedades de un recurso WebDAV y, según la profundidad solicitada, puede incluir las de elementos de una colección. La modificación de propiedades corresponde a PROPPATCH. [RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 88 · D

La directiva de respuesta `no-cache` sin argumentos permite que una caché almacene la respuesta, pero exige validarla antes de reutilizarla. La prohibición de almacenar corresponde a `no-store`. [RFC 9111, § 5.2.2.4](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2.4) · [Bloque IV, tema 8, § 5.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http).

## Pregunta 89 · C

429 (Too Many Requests) comunica que se ha superado un límite de peticiones en un intervalo. El servidor puede adjuntar `Retry-After` para indicar cuándo volver a intentarlo. [RFC 6585](https://www.rfc-editor.org/rfc/rfc6585.html) · [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado).

## Pregunta 90 · D

HTTP/2 representa los mensajes mediante tramas binarias y permite multiplexar varios flujos en una conexión TCP. HTTP/3 conserva la multiplexación utilizando QUIC como transporte. [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) · [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 91 · C

En IPv4 se invierte el orden de los octetos y se añade in-addr.arpa. IPv6 utiliza ip6.arpa con los dígitos hexadecimales invertidos. [Bloque IV, tema 8, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#32-sistema-de-nombres-de-dominio).

## Pregunta 92 · C

ECH (Encrypted Client Hello) protege el ClientHello interno, que puede contener el nombre de servicio solicitado. Requiere que cliente e infraestructura del servicio sean compatibles con el mecanismo. [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html) · [Bloque IV, tema 8, § 6.5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#65-extensiones-relevantes) · [Bloque IV, tema 8, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#72-protección-y-límites).

## Pregunta 93 · D

El contenedor `<VirtualHost>` delimita la configuración de un sitio virtual en Apache. Dentro de él se establecen parámetros propios del sitio, como su `ServerName` y `DocumentRoot`. [Apache HTTP Server, servidores virtuales](https://httpd.apache.org/docs/2.4/vhosts/) · [Bloque IV, tema 8, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#81-comprobaciones-básicas).

## Pregunta 94 · A

El RFC 4918 define WebDAV como un conjunto de extensiones de HTTP para la autoría distribuida. Incluye colecciones, propiedades y operaciones de gestión sobre recursos web. [RFC 4918](https://www.rfc-editor.org/rfc/rfc4918.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 95 · A

XMPP (Extensible Messaging and Presence Protocol) usa flujos XML para intercambiar mensajes e información de presencia. Permite comunicar, por ejemplo, si un usuario está disponible. [RFC 6120](https://www.rfc-editor.org/rfc/rfc6120.html) · [RFC 6121](https://www.rfc-editor.org/rfc/rfc6121.html) · [Bloque IV, tema 8, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#41-servicios-y-protocolos).

## Pregunta 96 · C

OPTIONS consulta las opciones de comunicación que ofrece un recurso o un servidor. Es seguro porque solicita información y es idempotente porque repetirlo mantiene el mismo efecto previsto sobre el servidor. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 97 · B

El prefijo `W/` marca una etiqueta de entidad como validador débil. Indica equivalencia para ciertos usos de validación, sin afirmar identidad de los octetos de la representación. [RFC 9110, § 8.8.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-8.8.3) · [Bloque IV, tema 8, § 5.6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#56-caché-http).

## Pregunta 98 · C

CONNECT solicita al receptor que establezca un túnel hasta el destino indicado. Tras una respuesta satisfactoria, los datos pueden pasar por el túnel entre los extremos. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [Bloque IV, tema 8, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#53-métodos-http).

## Pregunta 99 · D

`:authority` indica la autoridad del destino en una petición HTTP/2. Transporta el host y, cuando forma parte de la autoridad, el puerto. [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) · [Bloque IV, tema 8, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#52-peticiones-y-respuestas).

## Pregunta 100 · A

HTTP/2 tomó SPDY como punto de partida experimental. Su desarrollo conservó la idea de multiplexar intercambios en una conexión y la normalizó en el marco de HTTP. [IETF, inicio del desarrollo de HTTP/2](https://www.ietf.org/blog/http2-approved/) · [Bloque IV, tema 8, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#51-fundamentos-y-versiones).

## Pregunta 101 · B

TLS 1.3 sigue siendo la versión estandarizada más reciente, revisada en RFC 9846; SSL está obsoleto. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846) · [Bloque IV, tema 8, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#6-ssl-y-tls) · [INAP · 2021-11-06 · pregunta 68](../../examenes/tai-l-2021.json).

## Pregunta 102 · D

503 Service Unavailable indica indisponibilidad temporal del servicio, no error de cliente. [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado) · [INAP · 2021-11-06 · pregunta 74](../../examenes/tai-l-2021.json).

## Pregunta 103 · D

SOA (Start of Authority) identifica la autoridad y parámetros de la zona DNS, como número de serie y temporizadores. [Bloque IV, tema 8, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#4-principales-servicios-de-internet) · [INAP · 2021-11-06 · pregunta 75](../../examenes/tai-l-2021.json).

## Pregunta 104 · B

403 Forbidden expresa que el servidor rechaza autorizar la petición; 401 indica falta de credenciales de autenticación válidas. [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado) · [INAP · 2024-12-14 · pregunta 75](../../examenes/tai-l-2024-a.json).

## Pregunta 105 · A

IETF desarrolla estándares de Internet a través de documentos RFC. [Bloque IV, tema 8, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#1-internet-y-su-arquitectura) · [INAP · 2024-12-14 · pregunta 76](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · A

El modo ASCII de FTP adapta la representación de texto; para archivos binarios se utiliza el modo binario. [Bloque IV, tema 8, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#4-principales-servicios-de-internet) · [INAP · 2024-12-14 · pregunta 77](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · C

PUT es idempotente porque repetir la misma petición mantiene el efecto pretendido, pero no seguro porque puede modificar recursos. [Bloque IV, tema 8, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#5-http) · [INAP · 2026-05-23 · pregunta 51](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · D

TLS 1.3 permite un handshake completo de un RTT en el caso habitual, reduciendo latencia respecto a TLS 1.2. [Bloque IV, tema 8, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#6-ssl-y-tls) · [INAP · 2026-05-23 · pregunta 75](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · C

Las respuestas HTTP 4xx indican errores del cliente; 5xx indican errores del servidor. [Bloque IV, tema 8, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-08.md#54-códigos-de-estado) · [INAP · 2026-05-23 · pregunta 76](../../examenes/tai-l-2026-a.json).
