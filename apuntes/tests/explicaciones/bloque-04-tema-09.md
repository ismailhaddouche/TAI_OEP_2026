# Anexo explicativo de tests · IV.9. Seguridad y protección en redes de comunicaciones. Seguridad perimetral. Acceso remoto seguro a redes. Redes privadas virtuales (VPN). Seguridad en el puesto del usuario.

[Cuestionario y solucionario](../bloque-04-tema-09.md)

## Pregunta 1 · D

Un CASB (Cloud Access Security Broker) aplica controles de seguridad al uso de servicios en la nube. Puede aportar visibilidad sobre las aplicaciones utilizadas y aplicar políticas de acceso y protección de datos. [Bloque IV, tema 9, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#33-confianza-cero).

## Pregunta 2 · B

La opción `--permanent` selecciona la configuración persistente de firewalld. Una consulta con esta opción puede mostrar valores distintos de los que están activos en ejecución. [firewalld, manual de firewall-cmd](https://firewalld.org/documentation/man-pages/firewall-cmd.html) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 3 · B

UFW significa Uncomplicated Firewall. Ofrece una interfaz simplificada para administrar el filtrado de red del equipo. [Ubuntu Server, Uncomplicated Firewall](https://ubuntu.com/server/docs/how-to/security/firewalls/) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 4 · C

ZTNA (Zero Trust Network Access) autoriza el acceso a aplicaciones concretas según la identidad, el dispositivo y el contexto. El alcance de la sesión queda limitado a los recursos que permite la política. [NIST SP 800-207](https://doi.org/10.6028/NIST.SP.800-207) · [Bloque IV, tema 9, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#33-confianza-cero).

## Pregunta 5 · B

Pad Length indica cuántos octetos de relleno contiene el tráiler ESP. El campo Next Header del mismo tráiler identifica el tipo de datos encapsulados. [RFC 4303](https://www.rfc-editor.org/rfc/rfc4303.html) · [Bloque IV, tema 9, § 5.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#511-campos-de-ah-y-esp).

## Pregunta 6 · B

Una VPN site-to-site enlaza redes completas a través de sus pasarelas. Los equipos de cada sede intercambian tráfico entre redes sin establecer una VPN individual por usuario. [Bloque IV, tema 9, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#41-concepto-y-modalidades).

## Pregunta 7 · B

Un SWG (Secure Web Gateway) aplica políticas a la navegación de los usuarios. Puede filtrar destinos web y examinar contenido para detectar amenazas según la configuración autorizada. [Bloque IV, tema 9, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#23-proxies-y-protección-de-aplicaciones).

## Pregunta 8 · C

`firewall-cmd` es la interfaz de línea de comandos de firewalld. Permite consultar y administrar zonas, servicios y reglas de filtrado. [firewalld, manual de firewall-cmd](https://firewalld.org/documentation/man-pages/firewall-cmd.html) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 9 · B

AH protege la integridad y autentica el origen de los datos. Como carece de cifrado, el contenido protegido por AH sigue siendo legible y la opción que falta es la confidencialidad. [RFC 4302](https://www.rfc-editor.org/rfc/rfc4302.html) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura).

## Pregunta 10 · C

En un DDoS (Distributed Denial of Service), múltiples fuentes contribuyen a saturar ancho de banda, capacidad de proceso u otros recursos. El objetivo es degradar o impedir la disponibilidad del servicio. [Bloque IV, tema 9, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#12-amenazas-específicas-de-red).

## Pregunta 11 · B

TTL es un campo mutable de IPv4 porque los routers lo reducen al reenviar el paquete. AH lo trata como mutable en su cálculo de integridad para que esos cambios legítimos no invaliden la comprobación. [RFC 4302](https://www.rfc-editor.org/rfc/rfc4302.html) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura) · [Bloque IV, tema 9, § 5.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#511-campos-de-ah-y-esp).

## Pregunta 12 · D

En iptables, `-S` presenta las reglas como especificaciones, con el formato usado para describir cada regla. `-L` ofrece un listado de cadenas y reglas con otra presentación. [Manual de iptables](https://man7.org/linux/man-pages/man8/iptables.8.html) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 13 · C

Con el cifrado activado, MACsec protege la confidencialidad de los datos de las tramas en el enlace Ethernet. La protección se aplica a nivel de enlace entre entidades que participan en la asociación de seguridad. [IEEE 802.1AE, MACsec](https://1.ieee802.org/security/802-1ae/) · [Bloque IV, tema 9, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#13-protección-por-capas).

## Pregunta 14 · D

Protected Management Frames protege determinadas tramas de gestión. SAE y 802.1X intervienen en la autenticación y WPS facilita la incorporación de dispositivos. [Bloque IV, tema 9, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#25-segmentación-y-control-de-acceso).

## Pregunta 15 · B

KRACK es la denominación de una familia de vulnerabilidades de reinstalación de claves divulgada en 2017 en implementaciones de WPA y WPA2. La protección se apoya en aplicar las actualizaciones de los dispositivos afectados. [CERT/CC, aviso VU#228519](https://kb.cert.org/vuls/id/228519) · [Bloque IV, tema 9, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#25-segmentación-y-control-de-acceso).

## Pregunta 16 · C

TACACS+ separa autenticación, autorización y contabilización en el acceso administrativo. Esa separación permite consultar al servidor si el operador está autorizado a ejecutar un comando concreto. [RFC 8907](https://www.rfc-editor.org/rfc/rfc8907.html) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 17 · A

IKE usa normalmente UDP 500 para iniciar la negociación. Cuando se utiliza encapsulación UDP para atravesar NAT, el tráfico pasa habitualmente a UDP 4500. [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296.html) · [Bloque IV, tema 9, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#54-ike).

## Pregunta 18 · D

GRE (Generic Routing Encapsulation) permite transportar diversos protocolos de red dentro de un paquete de otro protocolo. La encapsulación conserva la conectividad lógica y la confidencialidad requiere un mecanismo adicional. [RFC 2784](https://www.rfc-editor.org/rfc/rfc2784.html) · [Bloque IV, tema 9, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#42-túneles-y-encaminamiento).

## Pregunta 19 · B

XDR (Extended Detection and Response) combina telemetría de varios ámbitos, como endpoints, red, identidad o correo. La correlación permite investigar eventos relacionados que se observan en controles distintos. [Bloque IV, tema 9, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#72-protección-y-respuesta-en-endpoints).

## Pregunta 20 · B

OSSEC es un sistema de detección de intrusiones basado en el host (HIDS). Recoge información del equipo vigilado y puede examinar registros e integridad de archivos. [OSSEC, documentación](https://www.ossec.net/docs/) · [Bloque IV, tema 9, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#24-ids-e-ips).

## Pregunta 21 · C

Una ROA (Route Origin Authorization) es un objeto firmado de RPKI que autoriza a un sistema autónomo a originar uno o varios prefijos. Puede indicar la longitud máxima de los anuncios cubiertos por esa autorización. [RFC 9582](https://www.rfc-editor.org/info/rfc9582/) · [Bloque IV, tema 9, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#12-amenazas-específicas-de-red).

## Pregunta 22 · C

ROV (Route Origin Validation) compara el prefijo anunciado y el sistema autónomo de origen con las autorizaciones validadas de RPKI. El resultado es válido si coinciden el origen y la longitud autorizados, inválido si hay cobertura pero falla esa comprobación, y no encontrado si no hay cobertura. [RFC 6811](https://www.rfc-editor.org/rfc/rfc6811.html) · [Bloque IV, tema 9, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#12-amenazas-específicas-de-red).

## Pregunta 23 · D

COPE (Corporate-Owned, Personally Enabled) describe un dispositivo de propiedad de la organización con uso personal permitido según su política. En BYOD, el dispositivo pertenece a la persona usuaria. [Bloque IV, tema 9, § 7.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#74-gestión-de-dispositivos-y-teletrabajo).

## Pregunta 24 · D

Un falso positivo es una alerta que clasifica una actividad legítima como amenaza. El falso negativo se produce si una actividad maliciosa pasa sin ser detectada. [Bloque IV, tema 9, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#24-ids-e-ips).

## Pregunta 25 · D

`CREATE_CHILD_SA` permite establecer una CHILD_SA adicional o renovar las claves de una asociación existente. IKEv2 utiliza este intercambio tanto para renovar CHILD_SA como para renovar la asociación IKE. [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296.html) · [Bloque IV, tema 9, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#54-ike).

## Pregunta 26 · B

La microsegmentación aplica controles por carga de trabajo o servicio. Permite limitar las comunicaciones internas incluso entre equipos del mismo segmento de red. [Bloque IV, tema 9, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#25-segmentación-y-control-de-acceso).

## Pregunta 27 · D

WireGuard transporta paquetes IP encapsulados sobre UDP. Identifica los pares mediante claves públicas y utiliza un conjunto criptográfico definido por el protocolo. [WireGuard, descripción del protocolo](https://www.wireguard.com/protocol/) · [Bloque IV, tema 9, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#61-comparación-de-protocolos).

## Pregunta 28 · B

Una interfaz virtual TAP entrega y recibe tramas Ethernet, por lo que actúa en capa 2. Una interfaz TUN opera en capa 3 y entrega paquetes IP. [Linux Kernel, dispositivos TUN y TAP](https://docs.kernel.org/networking/tuntap.html) · [Bloque IV, tema 9, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#62-vpn-basadas-en-tls).

## Pregunta 29 · D

AAA agrupa la autenticación de la identidad, la autorización de las operaciones y la contabilización de la actividad. La última función puede registrar el uso del servicio y la duración de las sesiones. [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 30 · B

Conntrack es el subsistema de seguimiento de conexiones de Netfilter. Su información permite al cortafuegos saber si un paquete pertenece a un intercambio ya establecido. [Netfilter, seguimiento de conexiones](https://www.netfilter.org/projects/conntrack-tools/) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 31 · D

Tripwire verifica la integridad de archivos comparando su estado actual con una referencia. Los cambios detectados pueden investigarse como modificaciones autorizadas o incidentes. [Bloque IV, tema 9, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#24-ids-e-ips).

## Pregunta 32 · D

La detección de anomalías compara la actividad observada con una referencia de comportamiento habitual. Una desviación significativa puede generar una alerta aunque carezca de una firma conocida. [Bloque IV, tema 9, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#24-ids-e-ips).

## Pregunta 33 · C

SASE (Secure Access Service Edge) reúne conectividad WAN y controles de seguridad de acceso. El modelo presta normalmente ambas funciones desde una infraestructura distribuida cercana a los usuarios. [Bloque IV, tema 9, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#33-confianza-cero).

## Pregunta 34 · A

CHAP (Challenge Handshake Authentication Protocol) valida al interlocutor mediante un intercambio de desafío y respuesta. Es un mecanismo histórico usado con PPP. [RFC 1994](https://www.rfc-editor.org/rfc/rfc1994.html) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 35 · B

La contabilización de RADIUS utiliza habitualmente UDP 1813. La autenticación RADIUS tiene asignado el puerto UDP 1812. [RFC 2866](https://www.rfc-editor.org/rfc/rfc2866.html) · [IANA, registro de puertos de servicio](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 36 · B

El Policy Enforcement Point (PEP) hace cumplir las decisiones de acceso. Puede establecer, supervisar o finalizar la conexión del sujeto con el recurso conforme a la política aplicada. [NIST SP 800-207](https://doi.org/10.6028/NIST.SP.800-207) · [Bloque IV, tema 9, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#33-confianza-cero).

## Pregunta 37 · C

ESP (Encapsulating Security Payload) se identifica con el número de protocolo IP 50 cuando se transporta directamente sobre IP. Ese valor corresponde al campo Protocol o Next Header, según la versión de IP. [RFC 4303](https://www.rfc-editor.org/rfc/rfc4303.html) · [IANA, números de protocolo IP](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura).

## Pregunta 38 · B

En modo túnel, el paquete IP original completo queda dentro de la carga protegida. Una cabecera IP exterior permite encaminarlo entre los extremos del túnel. [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301.html) · [Bloque IV, tema 9, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#52-modos-transporte-y-túnel).

## Pregunta 39 · C

SPI (Security Parameters Index) es el identificador de asociación de seguridad presente tanto en AH como en ESP. El destinatario lo usa en la selección de los parámetros con los que debe procesar el paquete. [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301.html) · [RFC 4302](https://www.rfc-editor.org/rfc/rfc4302.html) · [RFC 4303](https://www.rfc-editor.org/rfc/rfc4303.html) · [Bloque IV, tema 9, § 5.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#511-campos-de-ah-y-esp) · [Bloque IV, tema 9, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#53-asociaciones-de-seguridad).

## Pregunta 40 · A

`rp_filter` activa la validación del camino inverso para IPv4 en Linux. La comprobación de la ruta hacia la dirección de origen ayuda a descartar tráfico con orígenes incoherentes con la política de encaminamiento. [Linux Kernel, parámetros IPv4](https://docs.kernel.org/networking/ip-sysctl.html) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 41 · D

El movimiento lateral es la extensión de un compromiso desde el equipo inicial a otros recursos internos. La segmentación y el acceso limitado por identidad reducen el alcance de esa propagación. [Bloque IV, tema 9, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#12-amenazas-específicas-de-red).

## Pregunta 42 · A

`nft` es la herramienta de espacio de usuario que consulta y administra el conjunto de reglas de nftables. Netfilter aporta el procesamiento correspondiente en el núcleo Linux. [Netfilter, manual de nft](https://netfilter.org/projects/nftables/manpage.html) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 43 · A

UTM (Unified Threat Management) agrupa varias funciones de protección en una solución, como cortafuegos, antimalware e IPS. Su característica es la gestión integrada de esos controles. [Bloque IV, tema 9, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#22-cortafuegos).

## Pregunta 44 · C

El RFC 9395 declara obsoleto IKEv1 y depreca algoritmos heredados identificados en el documento. IKEv2 mantiene su propia especificación en el RFC 7296. [RFC 9395](https://www.rfc-editor.org/rfc/rfc9395.html) · [Bloque IV, tema 9, § 5.4.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#541-evolución-de-ike).

## Pregunta 45 · B

DLP (Data Loss Prevention) identifica datos sensibles y aplica políticas para impedir o detectar su transferencia por canales no autorizados. Puede actuar en los puestos, la red o los servicios en la nube. [Bloque IV, tema 9, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#72-protección-y-respuesta-en-endpoints) · [Bloque IV, tema 9, § 7.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#74-gestión-de-dispositivos-y-teletrabajo).

## Pregunta 46 · D

El cortafuegos descrito termina la evaluación en la primera coincidencia. Para aplicar la excepción, la denegación del equipo debe preceder al permiso general. [Bloque IV, tema 9, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#22-cortafuegos).

## Pregunta 47 · C

Una pasarela de circuito intermedia sesiones a nivel de transporte y valida el establecimiento de la comunicación según su política. Un proxy de aplicación interpreta los mensajes del protocolo de aplicación. [Bloque IV, tema 9, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#22-cortafuegos).

## Pregunta 48 · D

VRF (Virtual Routing and Forwarding) mantiene instancias con tablas IP de encaminamiento separadas. Mientras una VLAN separa dominios de difusión, una VRF separa decisiones de reenvío en capa 3. [Bloque IV, tema 9, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#25-segmentación-y-control-de-acceso).

## Pregunta 49 · B

En la arquitectura screened host, un router de filtrado regula el acceso al host bastión situado en la red interna. El diseño screened subnet incorpora una subred perimetral propia. [Bloque IV, tema 9, § 2.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#211-arquitecturas-clásicas-de-referencia).

## Pregunta 50 · C

El RFC 4302 especifica AH (Authentication Header). Define su formato y su uso para la integridad, la autenticación del origen y la protección frente a repeticiones cuando se aplica. [RFC 4302](https://www.rfc-editor.org/rfc/rfc4302.html) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura) · [Bloque IV, tema 9, § 5.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#511-campos-de-ah-y-esp).

## Pregunta 51 · D

NAT Traversal suele transportar ESP encapsulado en UDP 4500. Esta encapsulación permite que el tráfico protegido atraviese equipos que traducen direcciones y puertos. [RFC 3948](https://www.rfc-editor.org/rfc/rfc3948.html) · [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296.html) · [Bloque IV, tema 9, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#54-ike).

## Pregunta 52 · C

`nft list ruleset` consulta el conjunto de reglas nftables que está cargado en el núcleo. El resultado puede contener las tablas, las cadenas y las reglas aplicadas. [Netfilter, manual de nft](https://netfilter.org/projects/nftables/manpage.html) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 53 · B

EDR (Endpoint Detection and Response) registra actividad del puesto para detectar amenazas e investigar su contexto. También facilita medidas de respuesta autorizadas, como aislar un equipo afectado. [Bloque IV, tema 9, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#72-protección-y-respuesta-en-endpoints).

## Pregunta 54 · C

La DMZ (zona desmilitarizada) aloja servicios accesibles desde redes externas en un segmento separado de los sistemas internos. Las políticas de filtrado regulan el tráfico entre las zonas. [Bloque IV, tema 9, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#21-arquitectura-y-zonas-de-seguridad).

## Pregunta 55 · D

Un dual-homed host se conecta a dos redes mediante dos interfaces y mantiene desactivado su reenvío IP directo. Las comunicaciones permitidas se intermedian mediante los servicios del bastión. [Bloque IV, tema 9, § 2.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#211-arquitecturas-clásicas-de-referencia).

## Pregunta 56 · C

Un cortafuegos stateful conserva información sobre las conexiones observadas. Así puede aplicar reglas distintas a los paquetes de una conexión ya establecida y a los intentos de establecer conexiones nuevas. [Bloque IV, tema 9, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#22-cortafuegos).

## Pregunta 57 · B

El DNS sinkholing hace que las consultas por dominios maliciosos conocidos reciban una respuesta que apunta a infraestructura bajo control defensivo. Permite bloquear la comunicación original o registrar intentos de conexión. [Bloque IV, tema 9, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#12-amenazas-específicas-de-red).

## Pregunta 58 · B

Quick Mode era el intercambio de la segunda fase de IKEv1 con el que se negociaban las asociaciones que protegían el tráfico IPsec. Pertenece a la especificación histórica de IKEv1. [RFC 2409](https://www.rfc-editor.org/rfc/rfc2409.html) · [RFC 9395](https://www.rfc-editor.org/rfc/rfc9395.html) · [Bloque IV, tema 9, § 5.4.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#541-evolución-de-ike).

## Pregunta 59 · A

Netfilter es la infraestructura del núcleo Linux que proporciona puntos para tratar paquetes a lo largo de su recorrido. nftables e iptables son mecanismos de administración del filtrado sobre esa infraestructura. [Proyecto Netfilter](https://www.netfilter.org/) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 60 · C

La VPN basada en políticas aplica selectores para determinar qué tráfico se protege. La basada en rutas utiliza el encaminamiento por una interfaz lógica o un mecanismo equivalente. [Bloque IV, tema 9, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#42-túneles-y-encaminamiento).

## Pregunta 61 · B

NIST SP 800-207 describe la arquitectura Zero Trust y sus componentes lógicos. El modelo decide el acceso a recursos según la política y el contexto de la solicitud. [NIST SP 800-207](https://doi.org/10.6028/NIST.SP.800-207) · [Bloque IV, tema 9, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#33-confianza-cero).

## Pregunta 62 · D

La SAD (Security Association Database) conserva los parámetros de las asociaciones activas, como su SPI, algoritmos y estado. Estos datos se usan al proteger o comprobar los paquetes. [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301.html) · [Bloque IV, tema 9, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#53-asociaciones-de-seguridad).

## Pregunta 63 · D

El RFC 4301 especifica la arquitectura IPsec, incluidas las políticas de seguridad y las asociaciones. Los formatos y el procesamiento específicos de AH y ESP se describen en sus respectivos RFC. [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301.html) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura) · [Bloque IV, tema 9, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#53-asociaciones-de-seguridad).

## Pregunta 64 · A

PAP (Password Authentication Protocol) envía las credenciales de autenticación PPP sin cifrado propio. La protección del intercambio depende de controles externos a PAP. [RFC 1334](https://www.rfc-editor.org/rfc/rfc1334.html) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 65 · D

El RFC 4303 especifica Encapsulating Security Payload (ESP). Define los campos y el procesamiento que permiten ofrecer confidencialidad, integridad u otros servicios según la asociación de seguridad. [RFC 4303](https://www.rfc-editor.org/rfc/rfc4303.html) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura) · [Bloque IV, tema 9, § 5.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#511-campos-de-ah-y-esp).

## Pregunta 66 · A

Un IPS (Intrusion Prevention System) puede intervenir sobre el tráfico porque lo inspecciona en línea. Ante una detección, puede descartar paquetes o interrumpir una comunicación según la política. [Bloque IV, tema 9, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#24-ids-e-ips).

## Pregunta 67 · D

L2TP (Layer 2 Tunneling Protocol) transporta sesiones de enlace habitualmente sobre UDP 1701. Si se requiere confidencialidad, se combina con un mecanismo de protección como IPsec. [RFC 2661](https://www.rfc-editor.org/rfc/rfc2661.html) · [Bloque IV, tema 9, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#61-comparación-de-protocolos).

## Pregunta 68 · A

AH (Authentication Header) se identifica con el número de protocolo IP 51. ESP tiene el número 50. [RFC 4302](https://www.rfc-editor.org/rfc/rfc4302.html) · [IANA, números de protocolo IP](https://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura).

## Pregunta 69 · A

PPTP es un protocolo histórico que establece su canal de control sobre TCP 1723 y transporta los datos mediante una variante de GRE. Su interés en este contexto es identificar la arquitectura heredada. [RFC 2637](https://www.rfc-editor.org/rfc/rfc2637.html) · [Bloque IV, tema 9, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#61-comparación-de-protocolos).

## Pregunta 70 · D

El Policy Engine evalúa la solicitud conforme a la política y toma la decisión de acceso. El Policy Enforcement Point aplica esa decisión sobre la conexión. [NIST SP 800-207](https://doi.org/10.6028/NIST.SP.800-207) · [Bloque IV, tema 9, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#33-confianza-cero).

## Pregunta 71 · D

WebAuthn vincula la credencial al servicio que la registra y el navegador media la comprobación del origen. Los códigos de un solo uso introducidos manualmente pueden retransmitirse en tiempo real antes de que caduquen. [NIST SP 800-63B, resistencia al phishing](https://pages.nist.gov/800-63-4/sp800-63b.html#phishresist) · [Bloque IV, tema 9, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#31-requisitos-y-arquitectura).

## Pregunta 72 · B

El RFC 3748 define EAP (Extensible Authentication Protocol) como un marco que admite distintos métodos de autenticación. EAP-TLS es uno de los métodos que utiliza ese marco. [RFC 3748](https://www.rfc-editor.org/rfc/rfc3748.html) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 73 · C

EAP-TLS utiliza TLS y permite que cada extremo se autentique con un certificado. El servidor y el cliente pueden verificar así sus respectivas identidades. [RFC 9190](https://www.rfc-editor.org/rfc/rfc9190.html) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 74 · A

Las asociaciones de seguridad de AH y ESP son unidireccionales. Una comunicación protegida en ambos sentidos necesita una asociación para cada dirección. [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301.html) · [Bloque IV, tema 9, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#53-asociaciones-de-seguridad).

## Pregunta 75 · B

IEEE 802.1AE define MACsec, la seguridad de tramas en la capa MAC. Incluye la protección de integridad y permite activar la protección de la confidencialidad del tráfico de enlace. [IEEE 802.1AE, MACsec](https://1.ieee802.org/security/802-1ae/) · [Bloque IV, tema 9, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#13-protección-por-capas).

## Pregunta 76 · C

La pasarela de Escritorio remoto controla el acceso a los equipos internos e intermedia las conexiones. Los equipos de destino no precisan puertos RDP expuestos directamente. [Bloque IV, tema 9, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#32-tecnologías-de-acceso-remoto).

## Pregunta 77 · B

WPA3-Personal utiliza SAE (Simultaneous Authentication of Equals) para autenticar a los participantes y acordar material de claves a partir de una contraseña compartida. [Cisco, guía de WPA3 Personal](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/technical-reference/wpa3-dg.pdf#page=24) · [Bloque IV, tema 9, § 2.5](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#25-segmentación-y-control-de-acceso).

## Pregunta 78 · B

El RFC 8907 especifica TACACS+ para la administración de dispositivos de red. Describe los intercambios diferenciados de autenticación, autorización y contabilización. [RFC 8907](https://www.rfc-editor.org/rfc/rfc8907.html) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 79 · B

Una EPP (Endpoint Protection Platform) reúne controles preventivos para los dispositivos finales, como protección antimalware y control de aplicaciones. Su foco es impedir o contener la ejecución de amenazas en el puesto. [Bloque IV, tema 9, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#72-protección-y-respuesta-en-endpoints).

## Pregunta 80 · D

Una L3VPN proporciona encaminamiento IP separado para cada red privada sobre la infraestructura del operador. El aislamiento de rutas y la protección criptográfica son propiedades independientes. [RFC 4026](https://www.rfc-editor.org/rfc/rfc4026.html) · [RFC 4364](https://www.rfc-editor.org/rfc/rfc4364.html) · [Bloque IV, tema 9, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#41-concepto-y-modalidades).

## Pregunta 81 · B

ModSecurity es un motor WAF compatible con las reglas de OWASP Core Rule Set. El motor inspecciona los intercambios HTTP y ejecuta las reglas para detectar solicitudes o respuestas que incumplen la política. [OWASP Core Rule Set, documentación](https://coreruleset.org/docs/) · [Bloque IV, tema 9, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#23-proxies-y-protección-de-aplicaciones).

## Pregunta 82 · B

Zeek se denominaba originalmente Bro. Es una plataforma de monitorización que transforma observaciones del tráfico en eventos y registros de protocolos para análisis defensivo. [Zeek, documentación e historia](https://docs.zeek.org/en/v6.2.1/about.html) · [Bloque IV, tema 9, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#24-ids-e-ips) · [Bloque IV, tema 9, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#81-telemetría-y-herramientas).

## Pregunta 83 · C

SoftEther aporta un protocolo propio y funciones de servidor para varios protocolos, entre ellos OpenVPN, SSTP y L2TP/IPsec. [Bloque IV, tema 9, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#61-comparación-de-protocolos).

## Pregunta 84 · A

Screened subnet instala una subred perimetral entre la red externa y la interna. El filtrado de los límites permite alojar servicios expuestos manteniendo el aislamiento de la red interna. [Bloque IV, tema 9, § 2.1.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#211-arquitecturas-clásicas-de-referencia).

## Pregunta 85 · B

SSTP (Secure Socket Tunneling Protocol) transporta tramas PPP a través de HTTPS. El transporte habitual usa TCP 443. [Microsoft, especificación SSTP](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-sstp/) · [Bloque IV, tema 9, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#61-comparación-de-protocolos).

## Pregunta 86 · C

`IKE_AUTH` autentica a los interlocutores y normalmente negocia la primera CHILD_SA para proteger tráfico IPsec. Tiene lugar después del intercambio inicial `IKE_SA_INIT`. [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296.html) · [Bloque IV, tema 9, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#54-ike).

## Pregunta 87 · C

Aislar el puesto limita la propagación y ayuda a preservar evidencias. La eliminación de la causa y la vuelta al servicio pertenecen a la erradicación y la recuperación. [Bloque IV, tema 9, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#82-respuesta-a-incidentes).

## Pregunta 88 · B

Wireshark captura o abre capturas de tráfico y desglosa los campos de los protocolos. En un diagnóstico autorizado permite interpretar los paquetes que componen una conversación. [Wireshark, guía de usuario](https://www.wireshark.org/docs/wsug_html_chunked/) · [Bloque IV, tema 9, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#81-telemetría-y-herramientas).

## Pregunta 89 · A

La PAD (Peer Authorization Database) asocia identidades de interlocutores con métodos y datos de autenticación y con restricciones de autorización. IPsec la consulta para determinar qué pares pueden establecer asociaciones. [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301.html) · [Bloque IV, tema 9, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#53-asociaciones-de-seguridad).

## Pregunta 90 · B

Un WAF (Web Application Firewall) aplica reglas a solicitudes y respuestas HTTP de una aplicación web. Puede examinar elementos del protocolo como métodos, cabeceras y datos de entrada. [OWASP Core Rule Set, documentación](https://coreruleset.org/docs/) · [Bloque IV, tema 9, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#22-cortafuegos) · [Bloque IV, tema 9, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#23-proxies-y-protección-de-aplicaciones).

## Pregunta 91 · B

El RFC 3948 define la encapsulación de ESP en UDP para atravesar NAT. El formato permite transportar ESP cuando el dispositivo intermedio gestiona comunicaciones mediante números de puerto. [RFC 3948](https://www.rfc-editor.org/rfc/rfc3948.html) · [Bloque IV, tema 9, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#54-ike).

## Pregunta 92 · D

En Windows, `netsh` ofrece el contexto `advfirewall` para administrar el cortafuegos avanzado. Este contexto permite consultar perfiles y reglas desde la consola. [Microsoft Learn, netsh advfirewall](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-advfirewall) · [Bloque IV, tema 9, § 2.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#221-filtrado-en-linux).

## Pregunta 93 · A

El RFC 7296 especifica IKEv2, el protocolo de intercambio de claves de IPsec. Define los intercambios que autentican a los participantes y establecen, renuevan o eliminan asociaciones de seguridad. [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296.html) · [Bloque IV, tema 9, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#54-ike).

## Pregunta 94 · D

Man-in-the-Middle describe la interposición de un tercero en la comunicación entre dos interlocutores. La autenticación de los extremos y la comprobación de certificados ayudan a proteger el intercambio. [Bloque IV, tema 9, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#12-amenazas-específicas-de-red).

## Pregunta 95 · B

AES-GCM es un modo de cifrado autenticado que puede emplearse con ESP. Combina confidencialidad y comprobación de integridad bajo una configuración de asociación compatible. [RFC 4106](https://www.rfc-editor.org/rfc/rfc4106.html) · [Bloque IV, tema 9, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#51-arquitectura).

## Pregunta 96 · B

La SPD (Security Policy Database) contiene las políticas que clasifican el tráfico para descartarlo, permitirlo sin protección IPsec o protegerlo con IPsec. Los parámetros concretos de las asociaciones activas se conservan en la SAD. [RFC 4301](https://www.rfc-editor.org/rfc/rfc4301.html) · [Bloque IV, tema 9, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#53-asociaciones-de-seguridad).

## Pregunta 97 · A

RADIUS utiliza el puerto UDP 1812 para la autenticación y autorización de acceso según el RFC 2865. Su servicio de contabilización se asigna a UDP 1813. [RFC 2865](https://www.rfc-editor.org/rfc/rfc2865.html) · [Bloque IV, tema 9, § 3.2.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#321-autenticación-y-servicios-aaa).

## Pregunta 98 · C

Full tunnel dirige de forma general el tráfico del cliente remoto por la VPN conforme a la política de rutas configurada. Split tunnel envía por el túnel solo el tráfico destinado a los prefijos seleccionados. [Bloque IV, tema 9, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#41-concepto-y-modalidades) · [Bloque IV, tema 9, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#42-túneles-y-encaminamiento).

## Pregunta 99 · C

`IKE_SA_INIT` negocia los algoritmos de la asociación IKE y transporta nonces y contribuciones al acuerdo Diffie-Hellman. La autenticación de identidades llega habitualmente en `IKE_AUTH`. [RFC 7296](https://www.rfc-editor.org/rfc/rfc7296.html) · [Bloque IV, tema 9, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#54-ike).

## Pregunta 100 · C

Una honeynet reúne varios recursos señuelo en una red aislada y monitorizada. El aislamiento permite estudiar la actividad observada sin conectar los señuelos a los recursos de producción. [Bloque IV, tema 9, § 2.4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#24-ids-e-ips).

## Pregunta 101 · D

P2TP no es el protocolo normalizado de túnel; PPTP y L2TP sí son nombres de tecnologías de túnel. [Bloque IV, tema 9, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#6-otras-tecnologías-vpn) · [INAP · 2021-11-06 · pregunta 78](../../examenes/tai-l-2021.json).

## Pregunta 102 · D

Un portal cautivo intercepta inicialmente el acceso a la red y solicita identificación o aceptación de condiciones. [Bloque IV, tema 9, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#7-seguridad-en-el-puesto-del-usuario) · [INAP · 2023-09-17 · pregunta 77](../../examenes/tai-l-2023.json).

## Pregunta 103 · D

KSEC 1.1 no es un protocolo VPN estandarizado; IPsec y otros protocolos sí ofrecen protección de túneles. [Bloque IV, tema 9, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#4-redes-privadas-virtuales) · [INAP · 2023-09-17 · pregunta 78](../../examenes/tai-l-2023.json).

## Pregunta 104 · D

WPS incluye métodos de configuración como PIN, pulsación de botón, NFC y USB, aunque no todos son igualmente seguros ni habituales. [Bloque IV, tema 9, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#7-seguridad-en-el-puesto-del-usuario) · [INAP · 2023-09-17 · reserva 5](../../examenes/tai-l-2023.json).

## Pregunta 105 · C

Vishing es phishing mediante llamadas o comunicaciones de voz. [Bloque IV, tema 9, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#7-seguridad-en-el-puesto-del-usuario) · [INAP · 2024-12-14 · pregunta 78](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · D

Un honeypot expone un señuelo controlado para atraer y analizar intrusiones. [Bloque IV, tema 9, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#2-seguridad-perimetral) · [INAP · 2024-12-14 · pregunta 79](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · A

Pharming altera la resolución de nombres, redirigiendo al usuario aun cuando escriba la dirección correcta. [Bloque IV, tema 9, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#7-seguridad-en-el-puesto-del-usuario) · [INAP · 2026-05-23 · pregunta 77](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · B

Una DMZ sitúa servicios expuestos en una zona separada y filtra los flujos hacia la LAN interna. [Bloque IV, tema 9, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#2-seguridad-perimetral) · [INAP · 2026-05-23 · pregunta 78](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · D

WireGuard implementa una interfaz de red virtual y túneles cifrados de capa 3, con transporte UDP. [Bloque IV, tema 9, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#4-redes-privadas-virtuales) · [INAP · 2026-07-24 · pregunta 77](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 110 · A

IEEE 802.1AE define MACsec, protección de tramas Ethernet en capa de enlace. [Bloque IV, tema 9, § 2](../../bloque-04-sistemas-y-comunicaciones/tema-09.md#2-seguridad-perimetral) · [INAP · 2026-07-24 · reserva 3](../../examenes/tai-l-2026-extraordinario.json).
