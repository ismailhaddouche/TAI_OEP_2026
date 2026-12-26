# Test IV.8. Internet: arquitectura de red. Origen, evolución y estado actual. Principales servicios. Protocolos HTTP, HTTPS y SSL/TLS.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Al definir un servidor virtual de Apache HTTP Server se necesita indicar su nombre principal. Seleccione la directiva correspondiente:

- a) `ErrorLog`
- b) `DocumentRoot`
- c) `DirectoryIndex`
- d) `ServerName`

**2.** ¿Qué RFC especifica HTTP/3?

- a) RFC 9113.
- b) RFC 9114.
- c) RFC 9111.
- d) RFC 9001.

**3.** ¿Qué método WebDAV crea una colección?

- a) UNLOCK.
- b) PROPFIND.
- c) MOVE.
- d) MKCOL.

**4.** ¿Qué protocolo de distribución de archivos entre pares utiliza piezas de archivos distribuidas entre participantes?

- a) LDAP.
- b) NTP.
- c) BitTorrent.
- d) SMTP.

**5.** ¿Qué mecanismo de acuerdo de claves efímero permite secreto hacia adelante cuando se utiliza adecuadamente?

- a) ECDHE.
- b) RSA estático.
- c) Base64.
- d) MD5.

**6.** ¿Qué RFC de 2022 especifica HTTP/1.1?

- a) RFC 9110.
- b) RFC 9114.
- c) RFC 9113.
- d) RFC 9112.

**7.** El servidor quiere que el navegador presente un recurso como adjunto y sugerir un nombre para la descarga. El campo de respuesta que permite indicarlo es:

- a) `Content-Location`
- b) `Content-Encoding`
- c) `Content-Type`
- d) `Content-Disposition`

**8.** ¿Qué vulnerabilidad histórica se asocia a la compresión de respuestas HTTP con secretos?

- a) Logjam.
- b) POODLE.
- c) BREACH.
- d) Heartbleed.

**9.** ¿Qué extensión TLS 1.3 transporta las contribuciones al acuerdo de claves?

- a) `signature_algorithms`
- b) `supported_versions`
- c) `server_name`
- d) `key_share`

**10.** El cambio de URL es temporal y el cliente debe conservar el método en la redirección automática. ¿Cuál de los siguientes códigos HTTP reúne ambas condiciones?

- a) 308.
- b) 303.
- c) 307.
- d) 302.

**11.** Indique la organización que elabora estándares técnicos de Internet, como los de HTTP, dentro del proceso de normalización que culmina con su publicación como RFC.

- a) W3C.
- b) ISO.
- c) IETF.
- d) ICANN.

**12.** Antes de transferir datos de aplicación en una conexión TLS, los extremos negocian parámetros y establecen secretos. ¿Qué protocolo interno se ocupa de ese intercambio?

- a) Record.
- b) Application Data.
- c) Alert.
- d) Handshake.

**13.** Una caché necesita saber qué campos de la petición influyen en la selección de una representación guardada. El campo de respuesta que identifica esos campos es:

- a) `Vary`
- b) `Date`
- c) `Age`
- d) `Expires`

**14.** Se observa HTTP/3 sobre QUIC en una traza. La compresión de campos de cabecera en esa versión corresponde al mecanismo siguiente:

- a) LZW.
- b) HPACK.
- c) Brotli.
- d) QPACK.

**15.** Una política CSP debe restringir los orígenes desde los que la página puede cargar y ejecutar scripts. Seleccione la directiva destinada específicamente a ese tipo de recurso.

- a) `style-src`
- b) `frame-src`
- c) `script-src`
- d) `img-src`

**16.** ¿Qué RFC de 2022 especifica la semántica común de HTTP?

- a) RFC 9111.
- b) RFC 9110.
- c) RFC 9112.
- d) RFC 9114.

**17.** ¿Qué estándar PKCS especifica una interfaz para dispositivos criptográficos como tokens y HSM?

- a) PKCS#12.
- b) PKCS#11.
- c) PKCS#8.
- d) PKCS#10.

**18.** ¿Qué grupo mantiene los estándares vivos HTML y Fetch?

- a) IAB.
- b) WHATWG.
- c) IANA.
- d) ECMA.

**19.** ¿En qué año se fundó el World Wide Web Consortium?

- a) 2001.
- b) 1998.
- c) 1989.
- d) 1994.

**20.** ¿Qué método HTTP permite al receptor devolver el mensaje recibido con fines de diagnóstico?

- a) CONNECT.
- b) HEAD.
- c) PATCH.
- d) TRACE.

**21.** Un extremo de una conexión HTTP/2 va a comunicar cambios en los parámetros de configuración de la conexión. Indique la trama que los transporta:

- a) `RST_STREAM`
- b) `DATA`
- c) `HEADERS`
- d) `SETTINGS`

**22.** ¿Qué tecnología de streaming adaptativo se denomina HTTP Live Streaming?

- a) SIP.
- b) FTP.
- c) SFTP.
- d) HLS.

**23.** ¿Qué navegador de 1993 contribuyó a popularizar la Web gráfica?

- a) Edge.
- b) Firefox.
- c) Chrome.
- d) Mosaic.

**24.** Para pedir al servidor solo un intervalo de octetos de una representación HTTP, el cliente utiliza el campo:

- a) `Content-Range`
- b) `Range`
- c) `If-Match`
- d) `Content-Length`

**25.** Al examinar un certificado X.509, se quiere comprobar qué extensión permite indicar que el sujeto puede actuar como autoridad certificadora. Identifíquela.

- a) Subject Key Identifier.
- b) Authority Information Access.
- c) Basic Constraints.
- d) Subject Alternative Name.

**26.** ¿Qué vulnerabilidad histórica se asocia a la compresión TLS y la revelación de secretos?

- a) CRIME.
- b) Logjam.
- c) POODLE.
- d) BEAST.

**27.** Al analizar la respuesta de una caché HTTP se necesita el campo que comunica su antigüedad estimada. Seleccione el nombre correspondiente:

- a) `Expires`
- b) `Age`
- c) `Date`
- d) `Last-Modified`

**28.** En la gobernanza técnica de Internet se distingue elaborar estándares de investigar a largo plazo. Identifique el grupo orientado a esta segunda función.

- a) RIR.
- b) ICANN.
- c) IRTF.
- d) IETF.

**29.** ¿Qué selecciona la suite TLS 1.3 TLS_AES_128_GCM_SHA256?

- a) AES-128-GCM y SHA-256 para HKDF.
- b) ECDHE obligatorio y RSA-PSS obligatorio junto con AES-128-GCM.
- c) RSA estático, AES-128-CBC y SHA-256.
- d) AES-128-GCM y SHA-256 como algoritmo impuesto para la firma del certificado.

**30.** ¿Qué RFC establece la sintaxis genérica de los identificadores URI?

- a) RFC 1035.
- b) RFC 5280.
- c) RFC 9110.
- d) RFC 3986.

**31.** ¿Qué término identifica el servicio por el que una red obtiene acceso a otras redes mediante un proveedor?

- a) Tránsito IP.
- b) Multicast.
- c) Hosting virtual.
- d) Peering.

**32.** El servidor no ha recibido la petición completa dentro del tiempo que estaba dispuesto a esperar. En HTTP, esta situación corresponde al código:

- a) 408.
- b) 504.
- c) 429.
- d) 503.

**33.** Un portal ofrece archivos grandes a usuarios de varias regiones y quiere servir copias desde nodos cercanos a cada usuario, reduciendo el recorrido hasta el servidor de origen. Seleccione la tecnología apropiada.

- a) PKI.
- b) CDN.
- c) NTP.
- d) CGNAT.

**34.** Al validar la identidad de un servidor, se busca en el certificado X.509 la extensión con los nombres DNS y otros identificadores de servicio. ¿Cuál es?

- a) Serial Number.
- b) Subject Alternative Name.
- c) Basic Constraints.
- d) Key Usage.

**35.** ¿En qué año comenzaron a funcionar los primeros nodos de ARPANET?

- a) 1969.
- b) 1974.
- c) 1983.
- d) 1991.

**36.** ¿Qué subcomando de OpenSSL permite iniciar una conexión TLS de prueba como cliente?

- a) `s_client`
- b) `s_server`
- c) `x509`
- d) `req`

**37.** La fibra atraviesa el tramo entre la vivienda del abonado y el punto de acceso del operador. ¿Cómo se denomina ese tramo?

- a) Punto de presencia.
- b) Última milla.
- c) Backbone.
- d) Zona raíz.

**38.** ¿Qué opción de `curl` hace que se envíe una petición `HEAD` al acceder a una URL HTTP?

- a) `-I`
- b) `-v`
- c) `-i`
- d) `-L`

**39.** ¿Qué método WebDAV modifica propiedades de recursos?

- a) COPY.
- b) MKCOL.
- c) PROPFIND.
- d) PROPPATCH.

**40.** La negociación HTTP aplicada no ha producido una representación aceptable para el cliente. Señale el código de respuesta que describe ese resultado:

- a) 409.
- b) 405.
- c) 415.
- d) 406.

**41.** Un mismo servidor TLS dispone de varios sitios con certificados diferentes, asociados a distintos nombres de dominio. El cliente debe comunicar el nombre que solicita al inicio del intercambio. Seleccione la extensión que lo permite.

- a) key_share.
- b) supported_versions.
- c) ALPN.
- d) SNI.

**42.** Una caché HTTP compartida recibe una respuesta que el servidor quiere reservar para el almacenamiento en la caché privada del navegador. ¿Qué directiva de respuesta comunica esa condición?

- a) `public`.
- b) `max-age`.
- c) `private`.
- d) `must-revalidate`.

**43.** ¿Qué mensaje TLS 1.3 demuestra la posesión de la clave privada asociada al certificado mediante una firma del contexto del intercambio?

- a) Certificate.
- b) CertificateVerify.
- c) KeyUpdate.
- d) ServerHello.

**44.** Una URL contiene la referencia `https://ejemplo.test/indice#seccion2`. Indique cómo se denomina la parte `seccion2`, situada tras el signo # y procesada normalmente por el cliente.

- a) Consulta.
- b) Fragmento.
- c) Autoridad.
- d) Ruta.

**45.** ¿Qué mecanismo histórico de establecimiento de claves de TLS 1.2 dejó de admitirse en TLS 1.3, sin que ello impida usar RSA para firmas?

- a) Acuerdo efímero mediante ECDHE.
- b) Acuerdo efímero mediante DHE.
- c) Modos de establecimiento basados en PSK.
- d) Transporte de claves mediante RSA estático.

**46.** Un extremo HTTP/2 concede más capacidad de envío al aumentar la ventana de control de flujo. Para comunicar ese aumento emplea la trama:

- a) `PUSH_PROMISE`
- b) `GOAWAY`
- c) `WINDOW_UPDATE`
- d) `HEADERS`

**47.** Durante TLS, los extremos necesitan acordar si hablarán, por ejemplo, `h2` como protocolo de aplicación. Indique la extensión utilizada:

- a) ECH.
- b) ALPN.
- c) SNI.
- d) signature_algorithms.

**48.** ¿Qué propiedad de sistema Java indica la ruta del almacén de certificados de confianza usado por JSSE cuando se configura explícitamente?

- a) `javax.net.ssl.keyStorePassword`
- b) `javax.net.debug`
- c) `javax.net.ssl.trustStore`
- d) `javax.net.ssl.keyStore`

**49.** ¿Qué función de derivación de claves utiliza TLS 1.3?

- a) PBKDF2.
- b) bcrypt.
- c) HKDF.
- d) CRC32.

**50.** En una respuesta HTTP se quiere prohibir su almacenamiento según las reglas de caché aplicables, y no solo exigir que se valide después. La directiva es:

- a) `max-age`
- b) `no-cache`
- c) `no-store`
- d) `public`

**51.** ¿Qué RFC define ACME para automatizar la gestión de certificados?

- a) RFC 7301.
- b) RFC 8555.
- c) RFC 6960.
- d) RFC 6797.

**52.** El servidor conoce el método HTTP, pero no lo admite para el recurso solicitado. La respuesta debe incluir `Allow` con los métodos admitidos. Indique el código:

- a) 405.
- b) 415.
- c) 403.
- d) 406.

**53.** ¿Qué vulnerabilidad histórica se asocia al modo CBC de SSL 3.0?

- a) POODLE.
- b) Logjam.
- c) CRIME.
- d) BREACH.

**54.** ¿Qué infraestructura proporciona interconexión compartida entre sistemas autónomos?

- a) DSLAM.
- b) CDN.
- c) IXP.
- d) DNS recursivo.

**55.** ¿Qué mecanismo permite representar nombres de dominio internacionalizados en DNS?

- a) IDNA.
- b) MIME.
- c) ASN.1 BER.
- d) Base64.

**56.** ¿Qué RFC depreca expresamente TLS 1.0 y TLS 1.1?

- a) RFC 6066.
- b) RFC 7301.
- c) RFC 8996.
- d) RFC 5280.

**57.** ¿Qué código HTTP representa Continue y permite continuar el envío de contenido cuando procede?

- a) 100.
- b) 102.
- c) 103.
- d) 101.

**58.** Se quieren consultar los metadatos de una representación HTTP sin recibir el contenido de respuesta. El método adecuado es:

- a) GET.
- b) CONNECT.
- c) POST.
- d) HEAD.

**59.** ¿Qué valor asigna TLS al tipo `handshake` en su enumeración `ContentType`?

- a) 20.
- b) 21.
- c) 22.
- d) 23.

**60.** En una conexión HTTP/2 se necesita terminar de inmediato un flujo concreto sin cerrar todos los demás. ¿Cuál de las siguientes tramas corresponde a esa operación?

- a) `GOAWAY`
- b) `RST_STREAM`
- c) `PING`
- d) `SETTINGS`

**61.** ¿En qué año se realizó la transición de ARPANET a TCP/IP?

- a) 1974.
- b) 1990.
- c) 1983.
- d) 1969.

**62.** ¿En qué institución propuso Tim Berners-Lee la World Wide Web en 1989?

- a) NIST.
- b) MIT.
- c) DARPA.
- d) CERN.

**63.** El servidor satisface una solicitud de rangos enviando solo la parte pedida de una representación. El código de respuesta HTTP correspondiente es:

- a) 204.
- b) 206.
- c) 304.
- d) 207.

**64.** ¿Qué entidad afiliada a ICANN opera las funciones IANA?

- a) RIPE NCC.
- b) Internet Society.
- c) WHATWG.
- d) Public Technical Identifiers (PTI).

**65.** ¿Qué mensaje TLS 1.3 autentica el intercambio mediante claves derivadas?

- a) ClientHello.
- b) CertificateRequest.
- c) HelloRetryRequest.
- d) Finished.

**66.** Una aplicación web debe mantener una comunicación multimedia en tiempo real mediante las APIs del navegador. Indique la tecnología destinada a ese uso:

- a) WebAuthn.
- b) WebDAV.
- c) WebAssembly.
- d) WebRTC.

**67.** Una aplicación desea controlar cuándo el navegador envía una cookie al navegar desde otro sitio. Seleccione el atributo que permite esa política.

- a) `Secure`
- b) `SameSite`
- c) `Max-Age`
- d) `HttpOnly`

**68.** ¿Qué método HTTP es idempotente y solicita eliminar la asociación entre el recurso de destino y su funcionalidad actual?

- a) POST.
- b) PATCH.
- c) CONNECT.
- d) DELETE.

**69.** ¿Qué organismo coordina aspectos arquitectónicos y técnicos de Internet y se denomina Internet Architecture Board?

- a) IANA.
- b) IRTF.
- c) IAB.
- d) ISOC.

**70.** Dentro de una ventana de mantenimiento, se necesita reiniciar los servicios IIS completos y se acepta que la operación afecte a todos los sitios. El comando de Windows es:

- a) `gpupdate /force`
- b) `iisreset /restart`
- c) `ipconfig /renew`
- d) `netstat -ano`

**71.** ¿Qué directiva de Apache HTTP Server establece el directorio raíz de documentos de un sitio?

- a) `ServerName`
- b) `ServerAdmin`
- c) `DocumentRoot`
- d) `Listen`

**72.** Un cliente HTTP quiere comunicar que acepta contenido comprimido con gzip. El campo con el que anuncia las codificaciones aceptables es:

- a) `Accept-Encoding`
- b) `Transfer-Encoding`
- c) `Content-Encoding`
- d) `Accept-Language`

**73.** ¿Qué mensaje TLS 1.3 solicita al cliente repetir su saludo con parámetros de intercambio apropiados?

- a) ClientKeyExchange.
- b) NewSessionTicket.
- c) ServerHelloDone.
- d) HelloRetryRequest.

**74.** ¿Qué mecanismo de compresión de campos utiliza HTTP/2?

- a) DEFLATE.
- b) GZIP.
- c) HPACK.
- d) QPACK.

**75.** Entre las herramientas indicadas, seleccione la destinada a operar como proxy y caché HTTP:

- a) Kea.
- b) Dovecot.
- c) Squid.
- d) Postfix.

**76.** ¿Qué organismo especializado de Naciones Unidas desarrolla recomendaciones internacionales de telecomunicaciones?

- a) W3C.
- b) UIT.
- c) IETF.
- d) IEEE.

**77.** ¿Qué término identifica el nombre de dominio completo que determina una posición en la jerarquía DNS?

- a) ASN.
- b) FQDN.
- c) MAC.
- d) URI relativa.

**78.** Antes de ciertas peticiones entre orígenes, el navegador realiza una comprobación previa CORS. Cuando esa comprobación es necesaria, emplea el método:

- a) CONNECT.
- b) HEAD.
- c) TRACE.
- d) OPTIONS.

**79.** ¿Qué código de estado WebDAV comunica resultados de múltiples recursos u operaciones?

- a) 207 Multi-Status.
- b) 204 No Content.
- c) 202 Accepted.
- d) 206 Partial Content.

**80.** Una aplicación contempla aceptar datos tempranos 0-RTT de TLS 1.3 para operaciones que modifican el estado. ¿Cuál es el riesgo específico que debe considerar aunque los datos viajen cifrados?

- a) Repetición de solicitudes.
- b) Ausencia obligatoria de cifrado.
- c) Uso obligatorio de SSL 3.0.
- d) Imposibilidad de usar claves precompartidas.

**81.** El recurso se ha movido de forma permanente y la redirección automática debe mantener el método de la petición. Indique el código HTTP que cumple ambas condiciones:

- a) 308.
- b) 301.
- c) 307.
- d) 303.

**82.** ¿Qué cabecera comunica la política HSTS al navegador?

- a) `Strict-Transport-Security`
- b) `Access-Control-Allow-Origin`
- c) `Content-Security-Policy`
- d) `Upgrade`

**83.** ¿Qué tipo externo de registro utiliza TLS 1.3 para registros cifrados ordinarios?

- a) Alert.
- b) Application Data.
- c) ChangeCipherSpec.
- d) Handshake.

**84.** Una pasarela sí recibió respuesta de su servidor ascendente, pero esa respuesta era inválida. ¿Cuál de los códigos HTTP representa ese fallo?

- a) 502.
- b) 503.
- c) 501.
- d) 504.

**85.** ¿Qué código HTTP indica que se cambia de protocolo en una conexión HTTP/1.1?

- a) 301.
- b) 101.
- c) 100.
- d) 200.

**86.** ¿Qué RFC de julio de 2026 sustituye a RFC 8446 como especificación de TLS 1.3?

- a) RFC 9114.
- b) RFC 9001.
- c) RFC 9846.
- d) RFC 9525.

**87.** Para consultar propiedades de un recurso WebDAV, sin modificarlas, se utiliza el método:

- a) PROPPATCH.
- b) LOCK.
- c) MKCOL.
- d) PROPFIND.

**88.** Un servidor HTTP permite guardar una copia de la respuesta en caché, pero exige comprobar que siga vigente antes de utilizarla de nuevo. Seleccione la directiva Cache-Control de respuesta que expresa esa condición sin prohibir por sí misma el almacenamiento.

- a) `private`
- b) `no-store`
- c) `public`
- d) `no-cache`

**89.** Una API rechaza peticiones de un cliente porque supera la frecuencia de solicitudes permitida durante un intervalo. Seleccione el código de estado HTTP correspondiente a ese motivo.

- a) 413.
- b) 409.
- c) 429.
- d) 422.

**90.** Se quiere identificar la versión de HTTP que introdujo tramas binarias y flujos multiplexados sobre una conexión TCP. Seleccione esa versión:

- a) HTTP/3.
- b) HTTP/1.1.
- c) HTTP/1.0.
- d) HTTP/2.

**91.** Para consultar el nombre asociado a la dirección IPv4 192.0.2.18, ¿qué nombre se consulta en DNS con un registro PTR?

- a) 192.0.2.18.in-addr.arpa.
- b) 18.2.0.192.ip6.arpa.
- c) 18.2.0.192.in-addr.arpa.
- d) 192.0.2.18.ip6.arpa.

**92.** ¿Qué mecanismo protege información del ClientHello interno, incluidos nombres de servicio en despliegues compatibles?

- a) SAML.
- b) HSTS.
- c) ECH.
- d) HPACK.

**93.** Al alojar varios sitios en una instancia de Apache se necesita el contenedor de configuración destinado a definir cada sitio virtual. Su nombre es:

- a) `Files`
- b) `LocationMatch`
- c) `Directory`
- d) `VirtualHost`

**94.** ¿Qué RFC define WebDAV para autoría distribuida de recursos web?

- a) RFC 4918.
- b) RFC 6455.
- c) RFC 6265.
- d) RFC 6797.

**95.** ¿Qué protocolo de aplicación se utiliza para mensajería instantánea y presencia mediante XML?

- a) XMPP.
- b) SNMP.
- c) NTP.
- d) NNTP.

**96.** ¿Qué método HTTP se define como seguro e idempotente y permite consultar opciones de comunicación?

- a) POST.
- b) CONNECT.
- c) OPTIONS.
- d) PATCH.

**97.** Al revisar un `ETag` se quiere determinar si es un validador débil. El prefijo que lo identifica es:

- a) `E/`
- b) `W/`
- c) `V/`
- d) `S/`

**98.** ¿Qué método HTTP solicita establecer un túnel hacia el destino indicado?

- a) TRACE.
- b) OPTIONS.
- c) CONNECT.
- d) HEAD.

**99.** ¿Qué pseudocampo de HTTP/2 identifica la autoridad de destino de la petición?

- a) `:scheme`
- b) `:path`
- c) `:status`
- d) `:authority`

**100.** ¿De qué protocolo experimental deriva el desarrollo inicial de HTTP/2?

- a) SPDY.
- b) WebSocket.
- c) SPF.
- d) SCTP.

**101.** ¿Cuál es la última versión estable del protocolo TLS?

- a) TLS 1.2
- b) TLS 1.3
- c) TLS 1.4
- d) SSL 3.0

**102.** En el protocolo HTTP, el código de error que indica que el servicio no está disponible es el:

- a) 500
- b) 501
- c) 502
- d) 503

**103.** ¿Cuál de los siguientes registros DNS proporciona información sobre las características básicas del dominio y de la zona en la que se encuentra?

- a) AAAA
- b) PTR
- c) MX
- d) SOA

**104.** ¿Qué código de respuesta HTTP se devuelve si el usuario que hace la petición NO tiene autorización para obtener la información?

- a) 401
- b) 403
- c) 405
- d) 407

**105.** Indique la respuesta correcta sobre el IETF (Internet Engineering Task Force):

- a) Es un organismo creador de estándares en Internet.
- b) Es responsable de las funciones administrativas relacionadas con la raíz del sistema de nombres de dominio (DNS), el direccionamiento del protocolo de Internet y otros recursos del protocolo de Internet.
- c) Es responsable de administrar y supervisar la coordinación del sistema de nombres de dominio (DNS) de Internet y sus identificadores únicos, como las direcciones de protocolo de Internet (IP).
- d) Es el Foro de Gobernanza de Internet.

**106.** Sobre tipos de transferencia de archivos en el servicio FTP (File Transfer Protocol), es CORRECTO decir que:

- a) El tipo ASCII es adecuado para transferir archivos de texto plano.
- b) El tipo Multimedia es adecuado para transferir imágenes y archivos de audio.
- c) El tipo Binario solo es adecuado para transferir ficheros ejecutables para PC.
- d) El tipo ASCII es adecuado para transferir páginas HTML y las imágenes que puedan contener.

**107.** Según la categorización habitual de métodos HTTP, ¿cuál de los siguientes métodos es idempotente pero NO seguro?

- a) GET
- b) POST
- c) PUT
- d) CONNECT

**108.** ¿Cuál es una de las principales ventajas técnicas de TLS 1.3 respecto a TLS 1.2?

- a) Aumenta el número de pasos de verificación en el handshake para asegurar que la clave sea más larga.
- b) Elimina el uso de certificados digitales, basándose únicamente en contraseñas de un solo uso (OTP).
- c) Obliga a que el cliente y el servidor se encuentren en la misma subred física.
- d) Permite completar el handshake en un solo viaje de ida y vuelta (1-RTT), reduciendo la latencia.

**109.** En una interacción cliente-servidor mediante HTTP, ¿qué clase de códigos de estado indican que se ha producido un error por parte del cliente?

- a) Códigos 2xx
- b) Códigos 3xx
- c) Códigos 4xx
- d) Códigos 5xx

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 29 | A | 57 | A | 85 | B |
| 2 | B | 30 | D | 58 | D | 86 | C |
| 3 | D | 31 | A | 59 | C | 87 | D |
| 4 | C | 32 | A | 60 | B | 88 | D |
| 5 | A | 33 | B | 61 | C | 89 | C |
| 6 | D | 34 | B | 62 | D | 90 | D |
| 7 | D | 35 | A | 63 | B | 91 | C |
| 8 | C | 36 | A | 64 | D | 92 | C |
| 9 | D | 37 | B | 65 | D | 93 | D |
| 10 | C | 38 | A | 66 | D | 94 | A |
| 11 | C | 39 | D | 67 | B | 95 | A |
| 12 | D | 40 | D | 68 | D | 96 | C |
| 13 | A | 41 | D | 69 | C | 97 | B |
| 14 | D | 42 | C | 70 | B | 98 | C |
| 15 | C | 43 | B | 71 | C | 99 | D |
| 16 | B | 44 | B | 72 | A | 100 | A |
| 17 | B | 45 | D | 73 | D | 101 | B |
| 18 | B | 46 | C | 74 | C | 102 | D |
| 19 | D | 47 | B | 75 | C | 103 | D |
| 20 | D | 48 | C | 76 | B | 104 | B |
| 21 | D | 49 | C | 77 | B | 105 | A |
| 22 | D | 50 | C | 78 | D | 106 | A |
| 23 | D | 51 | B | 79 | A | 107 | C |
| 24 | B | 52 | A | 80 | A | 108 | D |
| 25 | C | 53 | A | 81 | A | 109 | C |
| 26 | A | 54 | C | 82 | A |  |  |
| 27 | B | 55 | A | 83 | B |  |  |
| 28 | C | 56 | C | 84 | A |  |  |
