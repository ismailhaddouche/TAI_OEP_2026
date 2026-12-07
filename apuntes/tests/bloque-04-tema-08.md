# Test IV.8. Internet: arquitectura de red. Origen, evolución y estado actual. Principales servicios. Protocolos HTTP, HTTPS y SSL/TLS.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Al definir un servidor virtual de Apache HTTP Server se necesita indicar su nombre principal. Seleccione la directiva correspondiente:

- a) `DirectoryIndex`
- b) `DocumentRoot`
- c) `ErrorLog`
- d) `ServerName`

**2.** ¿Qué RFC especifica HTTP/3?

- a) RFC 9001.
- b) RFC 9111.
- c) RFC 9113.
- d) RFC 9114.

**3.** ¿Qué método WebDAV crea una colección?

- a) PROPFIND.
- b) MKCOL.
- c) UNLOCK.
- d) MOVE.

**4.** ¿Qué protocolo de distribución de archivos entre pares utiliza piezas de archivos distribuidas entre participantes?

- a) LDAP.
- b) NTP.
- c) BitTorrent.
- d) SMTP.

**5.** ¿Qué mecanismo de acuerdo de claves efímero permite secreto hacia adelante cuando se utiliza adecuadamente?

- a) MD5.
- b) Base64.
- c) RSA estático.
- d) ECDHE.

**6.** ¿Qué RFC de 2022 especifica HTTP/1.1?

- a) RFC 9114.
- b) RFC 9110.
- c) RFC 9112.
- d) RFC 9113.

**7.** El servidor quiere que el navegador presente un recurso como adjunto y sugerir un nombre para la descarga. El campo de respuesta que permite indicarlo es:

- a) `Content-Location`
- b) `Content-Disposition`
- c) `Content-Type`
- d) `Content-Encoding`

**8.** ¿Qué vulnerabilidad histórica se asocia a la compresión de respuestas HTTP con secretos?

- a) Logjam.
- b) BREACH.
- c) Heartbleed exclusivamente.
- d) POODLE.

**9.** ¿Qué extensión TLS 1.3 transporta las contribuciones al acuerdo de claves?

- a) `server_name`
- b) `key_share`
- c) `supported_versions`
- d) `signature_algorithms`

**10.** El cambio de URL es temporal y el cliente debe conservar el método en la redirección automática. ¿Cuál de los siguientes códigos HTTP reúne ambas condiciones?

- a) 303.
- b) 308.
- c) 302.
- d) 307.

**11.** Indique la organización que elabora estándares técnicos de Internet, como los de HTTP, dentro del proceso de normalización que culmina con su publicación como RFC.

- a) IETF.
- b) W3C.
- c) ICANN.
- d) ISO.

**12.** ¿Qué protocolo interno TLS negocia parámetros, autentica extremos y establece secretos?

- a) Handshake.
- b) Application Data.
- c) Alert.
- d) Record exclusivamente.

**13.** Una caché necesita saber qué campos de la petición influyen en la selección de una representación guardada. El campo de respuesta que identifica esos campos es:

- a) `Expires`
- b) `Vary`
- c) `Date`
- d) `Age`

**14.** ¿Qué mecanismo de compresión de campos utiliza HTTP/3?

- a) LZW.
- b) HPACK.
- c) QPACK.
- d) Brotli obligatoriamente.

**15.** ¿Qué directiva de Content-Security-Policy controla las fuentes de scripts permitidas?

- a) `frame-src`
- b) `script-src`
- c) `style-src`
- d) `img-src`

**16.** ¿Qué RFC de 2022 especifica la semántica común de HTTP?

- a) RFC 9111.
- b) RFC 9112.
- c) RFC 9114.
- d) RFC 9110.

**17.** ¿Qué estándar PKCS especifica una interfaz para dispositivos criptográficos como tokens y HSM?

- a) PKCS#12.
- b) PKCS#11.
- c) PKCS#10.
- d) PKCS#8.

**18.** ¿Qué grupo mantiene los estándares vivos HTML y Fetch?

- a) IAB.
- b) IANA.
- c) ECMA exclusivamente.
- d) WHATWG.

**19.** ¿En qué año se fundó el World Wide Web Consortium?

- a) 1994.
- b) 1989.
- c) 1998.
- d) 2001.

**20.** ¿Qué método HTTP permite al receptor devolver el mensaje recibido con fines de diagnóstico?

- a) CONNECT.
- b) PATCH.
- c) HEAD.
- d) TRACE.

**21.** Un extremo de una conexión HTTP/2 va a comunicar cambios en los parámetros de configuración de la conexión. Indique la trama que los transporta:

- a) `HEADERS`
- b) `DATA`
- c) `RST_STREAM`
- d) `SETTINGS`

**22.** ¿Qué tecnología de streaming adaptativo se denomina HTTP Live Streaming?

- a) SFTP.
- b) FTP.
- c) HLS.
- d) SIP.

**23.** ¿Qué navegador de 1993 contribuyó a popularizar la Web gráfica?

- a) Firefox.
- b) Chrome.
- c) Edge.
- d) Mosaic.

**24.** Para pedir al servidor solo un intervalo de octetos de una representación HTTP, el cliente utiliza el campo:

- a) `Content-Range`
- b) `If-Match`
- c) `Content-Length`
- d) `Range`

**25.** Al examinar un certificado X.509, se quiere comprobar qué extensión permite indicar que el sujeto puede actuar como autoridad certificadora. Identifíquela.

- a) Basic Constraints.
- b) Authority Information Access exclusivamente.
- c) Subject Key Identifier.
- d) Subject Alternative Name.

**26.** ¿Qué vulnerabilidad histórica se asocia a la compresión TLS y la revelación de secretos?

- a) CRIME.
- b) BEAST.
- c) Logjam.
- d) POODLE.

**27.** Al analizar la respuesta de una caché HTTP se necesita el campo que comunica su antigüedad estimada. Seleccione el nombre correspondiente:

- a) `Date`
- b) `Age`
- c) `Expires`
- d) `Last-Modified`

**28.** ¿Qué grupo se orienta a investigación de Internet a largo plazo?

- a) IRTF.
- b) IETF exclusivamente.
- c) ICANN.
- d) RIR.

**29.** ¿Qué selecciona la suite TLS 1.3 TLS_AES_128_GCM_SHA256?

- a) ECDHE obligatorio y RSA-PSS obligatorio junto con AES-128-GCM.
- b) AES-128-GCM y un certificado firmado necesariamente con SHA-256.
- c) AES-128-GCM y SHA-256 para HKDF.
- d) RSA estático, AES-128-CBC y SHA-256.

**30.** ¿Qué RFC establece la sintaxis genérica de los identificadores URI?

- a) RFC 9110.
- b) RFC 3986.
- c) RFC 5280.
- d) RFC 1035.

**31.** ¿Qué término identifica el servicio por el que una red obtiene acceso a otras redes mediante un proveedor?

- a) Peering exclusivamente.
- b) Multicast.
- c) Tránsito IP.
- d) Hosting virtual.

**32.** El servidor no ha recibido la petición completa dentro del tiempo que estaba dispuesto a esperar. En HTTP, esta situación corresponde al código:

- a) 408.
- b) 504.
- c) 503.
- d) 429.

**33.** ¿Qué tecnología distribuye contenido mediante nodos geográficamente dispersos?

- a) NTP.
- b) CGNAT.
- c) PKI.
- d) CDN.

**34.** Al validar la identidad de un servidor, se busca en el certificado X.509 la extensión con los nombres DNS y otros identificadores de servicio. ¿Cuál es?

- a) Serial Number.
- b) Basic Constraints.
- c) Key Usage exclusivamente.
- d) Subject Alternative Name.

**35.** ¿En qué año comenzaron a funcionar los primeros nodos de ARPANET?

- a) 1969.
- b) 1991.
- c) 1983.
- d) 1974.

**36.** ¿Qué subcomando de OpenSSL permite iniciar una conexión TLS de prueba como cliente?

- a) `x509`
- b) `s_client`
- c) `s_server`
- d) `req`

**37.** ¿Qué término designa el tramo de acceso que conecta al usuario con la red del operador?

- a) Punto de presencia exclusivamente.
- b) Última milla.
- c) Backbone.
- d) Zona raíz.

**38.** ¿Qué opción de `curl` hace que se envíe una petición `HEAD` al acceder a una URL HTTP?

- a) `-v`
- b) `-L`
- c) `-I`
- d) `-i`

**39.** ¿Qué método WebDAV modifica propiedades de recursos?

- a) COPY.
- b) MKCOL.
- c) PROPPATCH.
- d) PROPFIND.

**40.** La negociación HTTP aplicada no ha producido una representación aceptable para el cliente. Señale el código de respuesta que describe ese resultado:

- a) 406.
- b) 415.
- c) 409.
- d) 405.

**41.** ¿Qué extensión TLS indica el nombre del servidor solicitado?

- a) SNI.
- b) ALPN.
- c) supported_versions.
- d) key_share.

**42.** Delante de los servidores de origen se instala un intermediario que acepta las peticiones dirigidas a ellos y las reenvía. Este intermediario actúa como:

- a) Proxy directo del cliente.
- b) Resolver DNS recursivo.
- c) Proxy inverso.
- d) Servidor DHCP relay.

**43.** ¿Qué mensaje TLS 1.3 demuestra la posesión de la clave privada asociada al certificado mediante una firma del contexto del intercambio?

- a) KeyUpdate.
- b) ServerHello.
- c) CertificateVerify.
- d) Certificate exclusivamente.

**44.** ¿Qué componente de una URL se delimita mediante el signo # y se procesa normalmente en el cliente?

- a) Fragmento.
- b) Consulta.
- c) Ruta.
- d) Autoridad.

**45.** ¿Qué mecanismo histórico de establecimiento de claves de TLS 1.2 dejó de admitirse en TLS 1.3, sin que ello impida usar RSA para firmas?

- a) Acuerdo efímero mediante ECDHE.
- b) Acuerdo efímero mediante DHE.
- c) Transporte de claves mediante RSA estático.
- d) Modos de establecimiento basados en PSK.

**46.** Un extremo HTTP/2 concede más capacidad de envío al aumentar la ventana de control de flujo. Para comunicar ese aumento emplea la trama:

- a) `GOAWAY`
- b) `PUSH_PROMISE`
- c) `HEADERS`
- d) `WINDOW_UPDATE`

**47.** Durante TLS, los extremos necesitan acordar si hablarán, por ejemplo, `h2` como protocolo de aplicación. Indique la extensión utilizada:

- a) SNI.
- b) ALPN.
- c) ECH exclusivamente.
- d) signature_algorithms.

**48.** ¿Qué propiedad de sistema Java indica la ruta del almacén de certificados de confianza usado por JSSE cuando se configura explícitamente?

- a) `javax.net.ssl.keyStore`
- b) `javax.net.debug`
- c) `javax.net.ssl.trustStore`
- d) `javax.net.ssl.keyStorePassword`

**49.** ¿Qué función de derivación de claves utiliza TLS 1.3?

- a) HKDF.
- b) CRC32.
- c) PBKDF2 exclusivamente.
- d) bcrypt.

**50.** En una respuesta HTTP se quiere prohibir su almacenamiento según las reglas de caché aplicables, y no solo exigir que se valide después. La directiva es:

- a) `no-cache`
- b) `public`
- c) `no-store`
- d) `max-age`

**51.** ¿Qué RFC define ACME para automatizar la gestión de certificados?

- a) RFC 6960.
- b) RFC 6797.
- c) RFC 7301.
- d) RFC 8555.

**52.** El servidor conoce el método HTTP, pero no lo admite para el recurso solicitado. La respuesta debe incluir `Allow` con los métodos admitidos. Indique el código:

- a) 403.
- b) 415.
- c) 405.
- d) 406.

**53.** ¿Qué vulnerabilidad histórica se asocia al modo CBC de SSL 3.0?

- a) POODLE.
- b) BREACH.
- c) Logjam.
- d) CRIME.

**54.** ¿Qué infraestructura proporciona interconexión compartida entre sistemas autónomos?

- a) IXP.
- b) CDN.
- c) DNS recursivo.
- d) DSLAM.

**55.** ¿Qué mecanismo permite representar nombres de dominio internacionalizados en DNS?

- a) IDNA.
- b) ASN.1 BER.
- c) Base64 exclusivamente.
- d) MIME.

**56.** ¿Qué RFC depreca expresamente TLS 1.0 y TLS 1.1?

- a) RFC 5280.
- b) RFC 6066.
- c) RFC 7301.
- d) RFC 8996.

**57.** ¿Qué código HTTP representa Continue y permite continuar el envío de contenido cuando procede?

- a) 103.
- b) 100.
- c) 101.
- d) 102.

**58.** Se quieren consultar los metadatos de una representación HTTP sin recibir el contenido de respuesta. El método adecuado es:

- a) HEAD.
- b) POST.
- c) CONNECT.
- d) GET.

**59.** ¿Qué valor asigna TLS al tipo `handshake` en su enumeración `ContentType`?

- a) 20.
- b) 23.
- c) 21.
- d) 22.

**60.** En una conexión HTTP/2 se necesita terminar de inmediato un flujo concreto sin cerrar todos los demás. ¿Cuál de las siguientes tramas corresponde a esa operación?

- a) `RST_STREAM`
- b) `PING`
- c) `SETTINGS`
- d) `GOAWAY`

**61.** ¿En qué año se realizó la transición de ARPANET a TCP/IP?

- a) 1990.
- b) 1969.
- c) 1974.
- d) 1983.

**62.** ¿En qué institución propuso Tim Berners-Lee la World Wide Web en 1989?

- a) CERN.
- b) DARPA.
- c) NIST.
- d) MIT.

**63.** El servidor satisface una solicitud de rangos enviando solo la parte pedida de una representación. El código de respuesta HTTP correspondiente es:

- a) 206.
- b) 304.
- c) 204.
- d) 207.

**64.** ¿Qué entidad afiliada a ICANN opera las funciones IANA?

- a) Internet Society.
- b) WHATWG.
- c) RIPE NCC.
- d) Public Technical Identifiers (PTI).

**65.** ¿Qué mensaje TLS 1.3 autentica el intercambio mediante claves derivadas?

- a) ClientHello.
- b) HelloRetryRequest.
- c) Finished.
- d) CertificateRequest.

**66.** Una aplicación web debe mantener una comunicación multimedia en tiempo real mediante las APIs del navegador. Indique la tecnología destinada a ese uso:

- a) WebDAV.
- b) WebAssembly exclusivamente.
- c) WebAuthn.
- d) WebRTC.

**67.** ¿Qué atributo de cookie limita determinados envíos en contextos entre sitios?

- a) `HttpOnly`
- b) `SameSite`
- c) `Max-Age`
- d) `Secure`

**68.** ¿Qué método HTTP es idempotente y solicita eliminar la asociación entre el recurso de destino y su funcionalidad actual?

- a) DELETE.
- b) CONNECT.
- c) PATCH.
- d) POST.

**69.** ¿Qué organismo coordina aspectos arquitectónicos y técnicos de Internet y se denomina Internet Architecture Board?

- a) IANA.
- b) IAB.
- c) IRTF.
- d) ISOC.

**70.** Dentro de una ventana de mantenimiento, se necesita reiniciar los servicios IIS completos y se acepta que la operación afecte a todos los sitios. El comando de Windows es:

- a) `netstat -ano`
- b) `gpupdate /force`
- c) `iisreset /restart`
- d) `ipconfig /renew`

**71.** ¿Qué directiva de Apache HTTP Server establece el directorio raíz de documentos de un sitio?

- a) `Listen`
- b) `ServerAdmin`
- c) `DocumentRoot`
- d) `ServerName`

**72.** Un cliente HTTP quiere comunicar que acepta contenido comprimido con gzip. El campo con el que anuncia las codificaciones aceptables es:

- a) `Accept-Language`
- b) `Accept-Encoding`
- c) `Content-Encoding`
- d) `Transfer-Encoding`

**73.** ¿Qué mensaje TLS 1.3 solicita al cliente repetir su saludo con parámetros de intercambio apropiados?

- a) ServerHelloDone.
- b) ClientKeyExchange.
- c) HelloRetryRequest.
- d) NewSessionTicket.

**74.** ¿Qué mecanismo de compresión de campos utiliza HTTP/2?

- a) HPACK.
- b) GZIP obligatoriamente.
- c) DEFLATE obligatoriamente.
- d) QPACK.

**75.** Entre las herramientas indicadas, seleccione la destinada a operar como proxy y caché HTTP:

- a) Postfix.
- b) Kea.
- c) Squid.
- d) Dovecot.

**76.** ¿Qué organismo especializado de Naciones Unidas desarrolla recomendaciones internacionales de telecomunicaciones?

- a) IEEE exclusivamente.
- b) UIT.
- c) W3C.
- d) IETF.

**77.** ¿Qué término identifica el nombre de dominio completo que determina una posición en la jerarquía DNS?

- a) ASN.
- b) FQDN.
- c) MAC.
- d) URI relativa.

**78.** Antes de ciertas peticiones entre orígenes, el navegador realiza una comprobación previa CORS. Cuando esa comprobación es necesaria, emplea el método:

- a) TRACE.
- b) OPTIONS.
- c) CONNECT.
- d) HEAD.

**79.** ¿Qué código de estado WebDAV comunica resultados de múltiples recursos u operaciones?

- a) 202 Accepted.
- b) 204 No Content.
- c) 206 Partial Content.
- d) 207 Multi-Status.

**80.** ¿Qué riesgo particular presentan los datos tempranos 0-RTT de TLS 1.3?

- a) Ausencia obligatoria de cifrado.
- b) Imposibilidad de usar claves precompartidas.
- c) Repetición de solicitudes.
- d) Uso obligatorio de SSL 3.0.

**81.** El recurso se ha movido de forma permanente y la redirección automática debe mantener el método de la petición. Indique el código HTTP que cumple ambas condiciones:

- a) 308.
- b) 301.
- c) 303.
- d) 307.

**82.** ¿Qué cabecera comunica la política HSTS al navegador?

- a) `Access-Control-Allow-Origin`
- b) `Content-Security-Policy`
- c) `Upgrade`
- d) `Strict-Transport-Security`

**83.** ¿Qué tipo externo de registro utiliza TLS 1.3 para registros cifrados ordinarios?

- a) ChangeCipherSpec.
- b) Application Data.
- c) Handshake en claro siempre.
- d) Alert en claro siempre.

**84.** Una pasarela sí recibió respuesta de su servidor ascendente, pero esa respuesta era inválida. ¿Cuál de los códigos HTTP representa ese fallo?

- a) 504.
- b) 502.
- c) 503.
- d) 501.

**85.** ¿Qué código HTTP indica que se cambia de protocolo en una conexión HTTP/1.1?

- a) 100.
- b) 200.
- c) 301.
- d) 101.

**86.** ¿Qué RFC de julio de 2026 sustituye a RFC 8446 como especificación de TLS 1.3?

- a) RFC 9001.
- b) RFC 9114.
- c) RFC 9846.
- d) RFC 9525.

**87.** Para consultar propiedades de un recurso WebDAV, sin modificarlas, se utiliza el método:

- a) MKCOL.
- b) LOCK.
- c) PROPFIND.
- d) PROPPATCH.

**88.** ¿Qué directiva Cache-Control de respuesta exige validación antes de reutilizar la respuesta sin prohibir por sí misma su almacenamiento?

- a) `no-store`
- b) `no-cache`
- c) `public`
- d) `private`

**89.** ¿Qué código HTTP indica que el cliente ha enviado demasiadas peticiones en un periodo dado?

- a) 409.
- b) 422.
- c) 413.
- d) 429.

**90.** Se quiere identificar la versión de HTTP que introdujo tramas binarias y flujos multiplexados sobre una conexión TCP. Seleccione esa versión:

- a) HTTP/1.1.
- b) HTTP/3.
- c) HTTP/2.
- d) HTTP/1.0.

**91.** ¿Qué denominación comercial se aplica normalmente al operador que alcanza Internet global sin comprar tránsito IP?

- a) Tier 1.
- b) Tier 2.
- c) Tier IV de Uptime Institute.
- d) Tier 3.

**92.** ¿Qué mecanismo protege información del ClientHello interno, incluidos nombres de servicio en despliegues compatibles?

- a) HPACK.
- b) ECH.
- c) SAML.
- d) HSTS.

**93.** Al alojar varios sitios en una instancia de Apache se necesita el contenedor de configuración destinado a definir cada sitio virtual. Su nombre es:

- a) `VirtualHost`
- b) `LocationMatch`
- c) `Files`
- d) `Directory`

**94.** ¿Qué RFC define WebDAV para autoría distribuida de recursos web?

- a) RFC 6797.
- b) RFC 6455.
- c) RFC 4918.
- d) RFC 6265.

**95.** ¿Qué protocolo de aplicación se utiliza para mensajería instantánea y presencia mediante XML?

- a) SNMP.
- b) NNTP.
- c) NTP.
- d) XMPP.

**96.** ¿Qué método HTTP se define como seguro e idempotente y permite consultar opciones de comunicación?

- a) CONNECT.
- b) OPTIONS.
- c) PATCH.
- d) POST.

**97.** Al revisar un `ETag` se quiere determinar si es un validador débil. El prefijo que lo identifica es:

- a) `S/`
- b) `W/`
- c) `V/`
- d) `E/`

**98.** ¿Qué método HTTP solicita establecer un túnel hacia el destino indicado?

- a) CONNECT.
- b) OPTIONS.
- c) HEAD.
- d) TRACE.

**99.** ¿Qué pseudocampo de HTTP/2 identifica la autoridad de destino de la petición?

- a) `:status`
- b) `:scheme`
- c) `:path`
- d) `:authority`

**100.** ¿De qué protocolo experimental deriva el desarrollo inicial de HTTP/2?

- a) WebSocket.
- b) SPF.
- c) SPDY.
- d) SCTP.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 26 | A | 51 | D | 76 | B |
| 2 | D | 27 | B | 52 | C | 77 | B |
| 3 | B | 28 | A | 53 | A | 78 | B |
| 4 | C | 29 | C | 54 | A | 79 | D |
| 5 | D | 30 | B | 55 | A | 80 | C |
| 6 | C | 31 | C | 56 | D | 81 | A |
| 7 | B | 32 | A | 57 | B | 82 | D |
| 8 | B | 33 | D | 58 | A | 83 | B |
| 9 | B | 34 | D | 59 | D | 84 | B |
| 10 | D | 35 | A | 60 | A | 85 | D |
| 11 | A | 36 | B | 61 | D | 86 | C |
| 12 | A | 37 | B | 62 | A | 87 | C |
| 13 | B | 38 | C | 63 | A | 88 | B |
| 14 | C | 39 | C | 64 | D | 89 | D |
| 15 | B | 40 | A | 65 | C | 90 | C |
| 16 | D | 41 | A | 66 | D | 91 | A |
| 17 | B | 42 | C | 67 | B | 92 | B |
| 18 | D | 43 | C | 68 | A | 93 | A |
| 19 | A | 44 | A | 69 | B | 94 | C |
| 20 | D | 45 | C | 70 | C | 95 | D |
| 21 | D | 46 | D | 71 | C | 96 | B |
| 22 | C | 47 | B | 72 | B | 97 | B |
| 23 | D | 48 | C | 73 | C | 98 | A |
| 24 | D | 49 | A | 74 | A | 99 | D |
| 25 | A | 50 | C | 75 | C | 100 | C |
