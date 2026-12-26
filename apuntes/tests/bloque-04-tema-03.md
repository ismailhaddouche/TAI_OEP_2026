# Test IV.3. Administración de servidores de correo electrónico y sus protocolos. Administración de contenedores y microservicios. Cloud Computing. IaaS, PaaS, SaaS. Nubes privadas, públicas e híbridas.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Se comparan herramientas de observabilidad. Interesa la que recopila métricas como series temporales y admite consultas PromQL. Seleccione el producto:

- a) RabbitMQ.
- b) Keycloak.
- c) Prometheus.
- d) Jaeger.

**2.** Al preparar el DNS de un dominio, se necesita indicar los servidores que recibirán su correo y sus preferencias. Señale el tipo de registro que contiene esa información:

- a) CAA
- b) SRV
- c) PTR
- d) MX

**3.** Dos contenedores ya tienen espacios de nombres separados. ¿Qué mecanismo del núcleo Linux permite imponer a cada grupo de procesos un límite distinto de memoria y CPU?

- a) Namespaces.
- b) Udev.
- c) OverlayFS.
- d) Cgroups.

**4.** ¿Qué tipo de registro DNS utiliza DANE para asociar certificados o claves protegidos mediante DNSSEC?

- a) MX
- b) TLSA
- c) NAPTR
- d) CAA

**5.** ¿Qué tecnología permite crear contenedores de sistema en Linux?

- a) VDI
- b) LXC
- c) OVF
- d) WIM

**6.** ¿Qué RFC especifica IMAP4rev2?

- a) RFC 3501.
- b) RFC 5321.
- c) RFC 1939.
- d) RFC 9051.

**7.** Hay mensajes de Postfix pendientes de entrega. Para consultar la cola, sin revisar únicamente los parámetros de configuración, se utiliza:

- a) `postconf -n`
- b) `doveconf -n`
- c) `postfix check`
- d) `postqueue -p`

**8.** La imagen debe conservar un ejecutable de entrada, que puede combinarse con argumentos predeterminados en `CMD`. En un Dockerfile, la instrucción encargada de fijarlo es:

- a) COPY
- b) RUN
- c) ENTRYPOINT
- d) WORKDIR

**9.** ¿Qué mecanismo obtiene un resultado válido si al menos una comprobación SPF o DKIM tiene éxito y su dominio está alineado con el del campo `From`?

- a) DMARC
- b) SPF
- c) ARC
- d) DANE

**10.** Se desea mantener un número determinado de réplicas de un Pod. ¿Cuál de los siguientes recursos de Kubernetes es el controlador que cumple esa función?

- a) ReplicaSet
- b) PersistentVolume
- c) Secret
- d) ConfigMap

**11.** ¿Qué protocolo permite sincronizar correo, contactos y calendarios de Microsoft Exchange con dispositivos móviles normalmente sobre HTTPS?

- a) POP3.
- b) Exchange ActiveSync.
- c) QMTP.
- d) ODMR.

**12.** Un contenedor Docker está en marcha. Para iniciar otro proceso dentro del mismo contenedor, sin acoplarse al proceso ya existente, la orden apropiada es:

- a) `docker attach`
- b) `docker create`
- c) `docker exec`
- d) `docker inspect`

**13.** Una organización conecta su nube privada con una pública mediante tecnología que permite trasladar datos y aplicaciones entre ambas. Las dos infraestructuras conservan su identidad. Según NIST, señale el modelo de despliegue resultante.

- a) Nube comunitaria.
- b) Nube pública.
- c) Nube privada.
- d) Nube híbrida.

**14.** Una carga de Kubernetes con estado necesita tanto una identidad estable como una asociación estable con el almacenamiento. El recurso apropiado es:

- a) StatefulSet
- b) ConfigMap
- c) Ingress
- d) ReplicaSet

**15.** ¿Qué producto se utiliza como service mesh para gestionar comunicaciones entre servicios?

- a) PostgreSQL.
- b) RabbitMQ.
- c) Jenkins.
- d) Istio.

**16.** Dos equipos deben desplegar exactamente el mismo contenido de una imagen aunque cambie su etiqueta. Indique el identificador criptográfico con el que deben referenciarla:

- a) Tag.
- b) Repository.
- c) Digest.
- d) Namespace.

**17.** ¿Qué agente se encarga principalmente de transferir mensajes entre servidores de correo?

- a) MAA
- b) MTA
- c) MUA
- d) MDA

**18.** El modelo que registra los cambios de una aplicación no coincide con el que utilizan sus consultas. Se desea mantener ambos modelos separados. El patrón que lo plantea es:

- a) CQRS
- b) Event Sourcing
- c) 2PC
- d) Saga

**19.** En un diagnóstico de correo se quieren reconstruir los saltos de transporte del mensaje. La cabecera que permite seguirlos es:

- a) `In-Reply-To`
- b) `Content-Disposition`
- c) `References`
- d) `Received`

**20.** ¿Qué agente acepta mensajes originados por usuarios y aplica políticas de envío?

- a) MDA
- b) MUA
- c) MAA
- d) MSA

**21.** Para referenciar un nombre DNS externo desde un Service, sin que este cree por sí mismo un proxy de tráfico, se configura el tipo:

- a) ExternalName
- b) LoadBalancer
- c) ClusterIP
- d) NodePort

**22.** Un servicio debe poder alcanzarse mediante un puerto abierto en las direcciones de los nodos de Kubernetes. ¿Qué tipo de Service proporciona ese comportamiento?

- a) NodePort
- b) ExternalName
- c) ClusterIP
- d) ConfigMap

**23.** ¿Qué runtime de bajo nivel ejecuta contenedores conforme a la especificación OCI Runtime?

- a) etcd
- b) kubelet
- c) Helm
- d) runc

**24.** Un intermediario reenvía correo y se necesita conservar, mediante una cadena firmada, los resultados de autenticación observados antes del reenvío. El mecanismo es:

- a) SPF
- b) MTA-STS
- c) TLS-RPT
- d) ARC

**25.** Se va a transferir una imagen Docker con sus capas a otro anfitrión, donde deberá poder cargarse de nuevo. ¿Cuál de los comandos propuestos genera el archivo?

- a) `docker logs`
- b) `docker save`
- c) `docker commit`
- d) `docker export`

**26.** ¿Qué nombre de buzón funcional identifica RFC 2142 para incidencias relacionadas con el transporte de correo SMTP?

- a) NEWSMASTER
- b) POSTMASTER
- c) WEBMASTER
- d) HOSTMASTER

**27.** ¿Qué término de Domain-Driven Design delimita un ámbito dentro del cual un modelo de dominio tiene significado coherente?

- a) Bounded context.
- b) Value object.
- c) Aggregate root.
- d) Data transfer object.

**28.** En un diagnóstico de DNS se conoce la dirección IP del servidor, pero se quiere averiguar el nombre asociado mediante la consulta inversa. Seleccione el tipo de registro que contiene esa asociación.

- a) MX
- b) PTR
- c) CNAME
- d) SOA

**29.** En Kubernetes, las solicitudes de administración del clúster llegan a un punto central de acceso a la API. ¿Cuál de los siguientes componentes desempeña ese papel?

- a) kube-scheduler
- b) kubelet
- c) kube-proxy
- d) kube-apiserver

**30.** Se quieren recibir informes de fallos en la negociación o el transporte TLS entre servidores SMTP, en lugar de publicar una política de exigencia de TLS. Señale el mecanismo:

- a) S/MIME
- b) SPF
- c) OpenPGP
- d) TLS-RPT

**31.** Se quiere preparar un contenedor para iniciarlo más adelante con una orden separada. Seleccione el comando de Docker que crea el contenedor sin iniciarlo.

- a) `docker run`
- b) `docker start`
- c) `docker create`
- d) `docker exec`

**32.** El receptor quiere comprobar mediante una clave pública obtenida por DNS la firma de partes de un mensaje de correo. Indique el mecanismo de autenticación:

- a) MTA-STS
- b) DKIM
- c) SPF
- d) TLS-RPT

**33.** ¿Qué puerto TCP está registrado para submission de correo con TLS implícito?

- a) 993
- b) 587
- c) 995
- d) 465

**34.** ¿Qué codificación MIME permite representar datos binarios mediante caracteres ASCII sin proporcionar cifrado?

- a) SHA-256
- b) UTF-16
- c) AES-GCM
- d) base64

**35.** Un valor se necesita durante la construcción de una imagen Docker, pero no debe convertirse automáticamente en una variable de entorno del contenedor. En el Dockerfile se define con:

- a) USER
- b) ARG
- c) ENV
- d) EXPOSE

**36.** ¿Qué característica esencial del cloud permite aprovisionar y liberar recursos rápidamente según la demanda?

- a) Agrupación de recursos.
- b) Elasticidad rápida.
- c) Servicio medido.
- d) Acceso amplio por red.

**37.** ¿Qué componente del ecosistema Netflix OSS se asocia al registro y descubrimiento de servicios?

- a) Hystrix.
- b) Eureka.
- c) Zuul.
- d) Ribbon.

**38.** En una instalación habitual de Postfix, los parámetros generales se comprueban en:

- a) `/etc/aliases`
- b) `/etc/dovecot/dovecot.conf`
- c) `/etc/postfix/main.cf`
- d) `/etc/postfix/master.cf`

**39.** ¿Qué parámetro de Postfix configura el nombre utilizado por el cliente SMTP saliente en HELO o EHLO?

- a) `relay_domains`
- b) `smtp_helo_name`
- c) `mydestination`
- d) `smtpd_banner`

**40.** Un servidor de correo debe almacenar los mensajes como archivos individuales, clasificados en los directorios cur, new y tmp, en vez de acumularlos en un único fichero de buzón. Seleccione el formato.

- a) Maildir.
- b) PST.
- c) EML como formato de directorios.
- d) Mbox.

**41.** ¿Qué parámetro de Content-Type delimita las partes de un mensaje MIME multiparte?

- a) `name`
- b) `boundary`
- c) `filename`
- d) `charset`

**42.** Durante una transacción POP3 un usuario marca un mensaje para borrarlo. Antes de finalizar la sesión decide conservarlo y quiere cancelar todas las marcas de borrado de la transacción. Seleccione el comando apropiado.

- a) QUIT
- b) RSET
- c) STAT
- d) DELE

**43.** Un contenedor necesita acceder a un directorio ya existente del anfitrión, elegido por su ruta concreta. La modalidad de montaje correspondiente es:

- a) Capa escribible.
- b) Volumen gestionado.
- c) Bind mount.
- d) Registry.

**44.** ¿Qué recurso constituye la unidad mínima desplegable de Kubernetes?

- a) Service
- b) Pod
- c) Namespace
- d) Deployment

**45.** ¿Qué agente de Kubernetes gestiona los Pods asignados a un nodo?

- a) kube-proxy
- b) kubelet
- c) Helm
- d) kube-apiserver

**46.** ¿Qué RFC define On-Demand Mail Relay (ODMR), para sistemas con conectividad intermitente?

- a) RFC 7208.
- b) RFC 6376.
- c) RFC 2142.
- d) RFC 2645.

**47.** Una aplicación tarda en inicializarse. Elija la sonda de Kubernetes que retrasa las comprobaciones de vitalidad y disponibilidad hasta que el arranque se considera correcto:

- a) `readinessProbe`
- b) `startupProbe`
- c) `livenessProbe`
- d) `exec`

**48.** ¿Qué comando SMTP utiliza un cliente para iniciar una sesión ESMTP y conocer extensiones del servidor?

- a) VRFY
- b) EHLO
- c) HELO
- d) NOOP

**49.** ¿Qué publicación del NIST define cinco características esenciales, tres modelos de servicio y cuatro modelos de despliegue cloud?

- a) SP 800-218.
- b) SP 800-34.
- c) SP 800-145.
- d) SP 800-53.

**50.** En Kubernetes cabe distinguir el volumen persistente de la solicitud de almacenamiento que formula una carga. Esta última se representa mediante:

- a) PersistentVolumeClaim
- b) PersistentVolume
- c) ConfigMap
- d) StorageClass

**51.** ¿Qué cabecera de correo permite identificar individualmente un mensaje?

- a) `Reply-To`
- b) `Return-Path`
- c) `Subject`
- d) `Message-ID`

**52.** En Kubernetes se crea un Pod y todavía no tiene nodo asignado. Seleccione el componente que debe elegir el nodo de ejecución según los requisitos de la carga.

- a) kube-scheduler
- b) kubelet
- c) kube-controller-manager
- d) etcd

**53.** ¿Qué producto permite operar un registro privado de imágenes compatible con OCI?

- a) Dovecot.
- b) Grafana.
- c) Ansible.
- d) Harbor.

**54.** El receptor quiere comprobar si la dirección IP del emisor está autorizada para la identidad SMTP evaluada. Señale el mecanismo que realiza esa comprobación:

- a) SPF
- b) DMARC
- c) DKIM
- d) ARC

**55.** Una aplicación solo necesita exponer un Service dentro de su clúster Kubernetes. Se desea la dirección interna estable del tipo predeterminado. Ese tipo es:

- a) NodePort
- b) ClusterIP
- c) ExternalName
- d) LoadBalancer

**56.** Un cliente POP3 ya ha conectado sin TLS y, antes de autenticarse, pide elevar la conexión a cifrada. ¿Qué comando utiliza?

- a) STARTTLS
- b) AUTH TLS
- c) STLS
- d) RETR

**57.** ¿Qué herramienta permite gestionar contenedores sin depender obligatoriamente de un daemon central y admite ejecución rootless?

- a) Kube-scheduler.
- b) Docker Swarm.
- c) Podman.
- d) Kube-proxy.

**58.** Un mensaje MIME incluye texto plano y HTML como representaciones alternativas del mismo contenido. El tipo de contenedor apropiado es:

- a) `multipart/mixed`
- b) `multipart/form-data`
- c) `multipart/alternative`
- d) `application/octet-stream`

**59.** ¿Qué componente de OpenStack proporciona servicios de identidad y autenticación?

- a) Keystone.
- b) Neutron.
- c) Nova.
- d) Horizon.

**60.** ¿Qué componente de OpenStack administra el almacenamiento persistente de bloques?

- a) Neutron.
- b) Swift.
- c) Glance.
- d) Cinder.

**61.** ¿En qué modelo de servicio cloud el consumidor despliega aplicaciones mientras el proveedor gestiona el sistema operativo y la plataforma de ejecución?

- a) SaaS
- b) DaaS
- c) PaaS
- d) IaaS

**62.** ¿Qué proyecto facilita la instrumentación, recopilación y exportación de señales de telemetría como trazas, métricas y logs?

- a) Kubernetes.
- b) OpenStack.
- c) Helm.
- d) OpenTelemetry.

**63.** Un Dockerfile debe indicar qué puerto escucha el programa dentro del contenedor. La declaración tiene carácter informativo y se gestionará la publicación por separado. Identifique la instrucción.

- a) PUBLISH
- b) ENTRYPOINT
- c) EXPOSE
- d) VOLUME

**64.** ¿Qué mecanismo del núcleo Linux aísla las vistas de recursos de procesos, como PID y red?

- a) Namespaces.
- b) Journaling.
- c) Cgroups.
- d) LVM.

**65.** En un Dockerfile, la instrucción que declara directamente la imagen base de una etapa de construcción es:

- a) ARG
- b) WORKDIR
- c) FROM
- d) RUN

**66.** ¿Qué mecanismo Linux permite restringir las llamadas al sistema disponibles para un proceso?

- a) PAM.
- b) GRUB.
- c) Seccomp.
- d) Systemd timers.

**67.** El servidor SMTP de destino rechaza temporalmente un mensaje y el agente emisor debe conservarlo para reintentar la entrega más adelante. ¿A qué familia de respuestas pertenece un rechazo temporal de SMTP?

- a) 5xx
- b) 4xx
- c) 3xx
- d) 2xx

**68.** En una transacción SMTP, el cliente comunica el remitente del sobre antes de indicar el destinatario. Indique la orden que establece ese remitente:

- a) RCPT TO
- b) DATA
- c) EHLO
- d) MAIL FROM

**69.** ¿En qué modelo de servicio cloud el consumidor administra habitualmente el sistema operativo invitado sobre infraestructura del proveedor?

- a) FaaS
- b) PaaS
- c) IaaS
- d) SaaS

**70.** ¿Qué patrón conserva una secuencia de eventos como fuente del estado de una entidad?

- a) Bulkhead.
- b) Circuit Breaker.
- c) Event Sourcing.
- d) Transactional Outbox.

**71.** ¿Qué iniciativa mantiene especificaciones abiertas de imágenes, ejecución y distribución de contenedores?

- a) CNI
- b) OCI
- c) CRI
- d) CSI

**72.** Un equipo va a desplegar un servicio gestionado de Kubernetes en Azure. Indique la oferta de Microsoft que corresponde a ese servicio:

- a) EC2
- b) AKS
- c) GKE
- d) EKS

**73.** ¿Qué modelo de despliegue del NIST reserva una nube a organizaciones que comparten requisitos o intereses comunes?

- a) Multicloud.
- b) Nube comunitaria.
- c) Nube híbrida.
- d) Nube pública.

**74.** Tras reiniciar el plano de control de Kubernetes, se necesitan conservar los objetos que describen el estado del clúster. Indique el almacén que cumple esa función.

- a) CoreDNS
- b) containerd
- c) kube-proxy
- d) etcd

**75.** ¿Qué servidor proporciona habitualmente acceso a buzones mediante IMAP y POP3?

- a) Postfix.
- b) Dovecot.
- c) Sendmail.
- d) Thunderbird.

**76.** El equipo quiere desplegar una copia de un Pod de monitorización en cada nodo elegible. El controlador que persigue ese patrón de despliegue es:

- a) Deployment
- b) DaemonSet
- c) HorizontalPodAutoscaler
- d) CronJob

**77.** ¿Qué agente realiza la entrega final al buzón de destino?

- a) MUA
- b) MTA
- c) MSA
- d) MDA

**78.** La demanda de una aplicación fluctúa. En Kubernetes se quiere ajustar automáticamente el número de réplicas a partir de las métricas configuradas. Indique el recurso:

- a) NetworkPolicy
- b) ResourceQuota
- c) HorizontalPodAutoscaler
- d) StorageClass

**79.** Un dominio publica dos registros MX con preferencias 10 y 20. Si los dos destinos están disponibles, señale el criterio que determina cuál se intenta primero.

- a) La del nombre más largo.
- b) La de valor numérico mayor.
- c) La de valor numérico menor.
- d) La del registro publicado más recientemente.

**80.** En un Deployment de Kubernetes con estrategia RollingUpdate, ¿qué parámetro controla cuántos Pods adicionales pueden crearse por encima del número de réplicas deseado durante la actualización?

- a) `maxUnavailable`.
- b) `minReadySeconds`.
- c) `maxSurge`.
- d) `revisionHistoryLimit`.

**81.** ¿Qué recurso administra ReplicaSets y actualizaciones declarativas de cargas normalmente sin estado?

- a) Deployment
- b) DaemonSet
- c) Job
- d) Service

**82.** En un despliegue blue-green se detecta un fallo minutos después de conmutar el tráfico al entorno nuevo. El entorno anterior se conserva operativo y el cambio no afectó al esquema de datos. ¿Cómo puede restablecerse con mayor rapidez la versión anterior?

- a) Eliminar los dos entornos y volver a desplegar la versión anterior.
- b) Reencaminar el tráfico hacia el entorno anterior.
- c) Aumentar las réplicas de la nueva versión mientras se sustituye el entorno anterior.
- d) Reducir las réplicas del entorno anterior y volver a reiniciar el nuevo.

**83.** Un cliente IMAP quiere abrir un buzón para consultarlo en modo de solo lectura, no en el modo ordinario de SELECT. Seleccione el comando apropiado.

- a) STORE
- b) EXAMINE
- c) SELECT
- d) FETCH

**84.** Antes de enviar una orden SMTP, el cliente recibe un saludo del servidor Postfix. El parámetro que permite configurar el texto de ese saludo inicial es:

- a) `smtp_helo_name`
- b) `relayhost`
- c) `smtpd_banner`
- d) `mydestination`

**85.** ¿Qué puerto TCP corresponde al acceso IMAP con TLS implícito?

- a) 995
- b) 465
- c) 993
- d) 143

**86.** ¿Qué runtime de contenedores implementa la interfaz CRI de Kubernetes?

- a) BuildKit
- b) CRI-O
- c) Docker Compose
- d) runc directamente como servidor CRI

**87.** Durante una incidencia, una instancia sigue viva pero todavía no debe recibir tráfico ordinario. La sonda que comprueba si está lista para recibirlo es:

- a) `startupProbe`
- b) `postStart`
- c) `readinessProbe`
- d) `livenessProbe`

**88.** ¿Qué mecanismo permite publicar, en modo `enforce`, una política de transporte SMTP que exige TLS y validación del certificado?

- a) SPF
- b) MTA-STS
- c) DKIM
- d) TLS-RPT

**89.** ¿Cuál de estos protocolos de transporte admite el campo protocol de un Service de Kubernetes además de TCP y UDP, cuando existe soporte?

- a) HTTPS
- b) FTP
- c) SCTP
- d) HTTP

**90.** ¿Qué producto se utiliza habitualmente como MTA SMTP en sistemas Linux?

- a) Thunderbird.
- b) Postfix.
- c) Dovecot.
- d) Roundcube.

**91.** ¿Qué cabecera MIME permite indicar si un contenido se presenta como adjunto?

- a) `Content-Disposition`
- b) `MIME-Version`
- c) `Message-ID`
- d) `Content-Transfer-Encoding`

**92.** ¿Qué RFC especifica el formato de mensajes de Internet que sucedió a RFC 2822?

- a) RFC 5322.
- b) RFC 9051.
- c) RFC 5321.
- d) RFC 1939.

**93.** Se necesita exportar el sistema de archivos de un contenedor Docker, sin incluir el contenido de los volúmenes montados. ¿Cuál de las siguientes órdenes cumple el requisito?

- a) `docker save`
- b) `docker pull`
- c) `docker inspect`
- d) `docker export`

**94.** La aplicación ya ha arrancado, pero se quiere detectar que deja de responder y provocar el reinicio del contenedor si la comprobación falla repetidamente. Seleccione la sonda:

- a) `startupProbe`
- b) `livenessProbe`
- c) `preStop`
- d) `readinessProbe`

**95.** ¿Qué herramienta define y administra aplicaciones Docker multicontenedor mediante archivos YAML como compose.yaml?

- a) Docker Hub.
- b) Containerd.
- c) Dockerfile.
- d) Docker Compose.

**96.** ¿Qué proxy se utiliza como plano de datos en diversas arquitecturas de service mesh, incluido Istio en sus configuraciones habituales?

- a) Envoy.
- b) Eureka.
- c) etcd.
- d) Jaeger.

**97.** Una aplicación en AWS necesita guardar datos como objetos, no como volúmenes de bloques asociados a instancias. Seleccione el servicio diseñado para almacenamiento de objetos:

- a) Amazon EKS.
- b) Amazon EBS.
- c) Amazon EC2.
- d) Amazon S3.

**98.** ¿Qué interfaz integra runtimes de contenedores con kubelet?

- a) CSI
- b) OCI Image Specification
- c) CNI
- d) CRI

**99.** ¿Qué herramienta empaqueta aplicaciones Kubernetes en charts?

- a) Helm.
- b) Ansible.
- c) Prometheus.
- d) Istio.

**100.** ¿Qué puerto TCP se asocia a la transferencia SMTP entre MTA?

- a) 110
- b) 25
- c) 465
- d) 587

**101.** Considerando que tanto en el punto de origen como en el punto de destino disponemos de un ordenador de usuario con un cliente de correo electrónico instalado y un servidor de correo electrónico, ¿qué papel juegan los protocolos SMTP, POP3 e IMAP durante el envío de uno de estos correos electrónicos?

- a) SMTP se usa desde el ordenador del usuario de origen al servidor de correo electrónico en el origen. POP3 o IMAP se usan entre el servidor de correo en el origen y el servidor de correo en el destino. SMTP se usa de nuevo entre el servidor de correo de destino y el destinatario, para enviarle el mensaje cuando se conecte.
- b) POP3 se usa desde el ordenador del usuario de origen al servidor de correo electrónico en el origen. IMAP se usa entre el servidor de correo en el origen y el servidor de correo en el destino. SMTP se usa entre el servidor de correo de destino y el destinatario, para enviarle el mensaje cuando se conecte.
- c) SMTP se usa desde el ordenador del usuario de origen al servidor de correo electrónico en el origen, así como desde el servidor de origen al servidor de destino. POP3 o IMAP se usan desde el servidor de correo en el destino hasta el ordenador del destinatario, para enviarle el mensaje cuando se conecte.
- d) POP3 o IMAP se usan desde el ordenador del usuario de origen al servidor de correo electrónico en el origen, así como desde el servidor de origen al servidor de destino. SMTP se usa desde el servidor de correo en el destino hasta el ordenador del destinatario, para enviarle el mensaje cuando se conecte.

**102.** En las arquitecturas de microservicios las funcionalidades se implementan mediante la composición de distintos microservicios. Existen dos estrategias para gestionar esta composición, que son:

- a) Coreografía y orquestación.
- b) Coreografía y coordinación.
- c) Coordinación y orquestación.
- d) Gestión y orquestación.

**103.** Cuál de los siguientes son los objetos básicos de Kubernetes:

- a) Pod, State, Volume, Namespace.
- b) Pod, Service, Volume, Namespace.
- c) Job, Service, Volume, Namespace.
- d) Job, Pod, Volume, Deployment.

**104.** ¿En qué campo del objeto de Kubernetes hay que incluir los valores que permiten identificar unívocamente al objeto?

- a) kind
- b) spec
- c) apiVersion
- d) metadata

**105.** ¿Cuál de los siguientes NO es un protocolo de correo electrónico?

- a) IMAP
- b) SMTP
- c) Outlook
- d) POP3

**106.** ¿Cuál es una ventaja del uso del protocolo IMAP en lugar de POP3?

- a) Permite visualizar los correos directamente en el servidor sin descargarlos.
- b) Es más sencillo que POP3.
- c) No requiere autenticación.
- d) Descarga los correos automáticamente del servidor.

**107.** Señale cuáles de las siguientes son tecnologías relacionadas con la contenerización y la gestión de contenedores:

- a) Docker, Containerd y Podman.
- b) Docker, CRI-O y nginx.
- c) Podman, Kubernetes y Ubuntu.
- d) Docker, Kubernetes y Debian.

**108.** ¿Qué comando de Docker permite crear e iniciar un nuevo contenedor, descargando la imagen si es necesario, y ejecutar en el contenedor un comando especificado?

- a) docker run
- b) docker start
- c) docker exec
- d) docker play

**109.** De los componentes de Kubernetes que forman el plano de control y que toman decisiones globales sobre el clúster, ¿cuál es responsable de decidir en qué nodo debe ejecutarse un Pod basándose en los recursos disponibles?

- a) kube-apiserver
- b) etcd
- c) kube-scheduler
- d) kube-controller-manager

**110.** ¿Qué es Kubernetes?

- a) Un emulador para ejecutar aplicaciones sobre arquitecturas de procesador diferentes.
- b) Una plataforma de orquestación de contenedores de código abierto.
- c) Un simulador de carga de bases de datos no relacionales.
- d) Un sistema de virtualización de contenedores a nivel de sistema operativo.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 29 | D | 57 | C | 85 | C |
| 2 | D | 30 | D | 58 | C | 86 | B |
| 3 | D | 31 | C | 59 | A | 87 | C |
| 4 | B | 32 | B | 60 | D | 88 | B |
| 5 | B | 33 | D | 61 | C | 89 | C |
| 6 | D | 34 | D | 62 | D | 90 | B |
| 7 | D | 35 | B | 63 | C | 91 | A |
| 8 | C | 36 | B | 64 | A | 92 | A |
| 9 | A | 37 | B | 65 | C | 93 | D |
| 10 | A | 38 | C | 66 | C | 94 | B |
| 11 | B | 39 | B | 67 | B | 95 | D |
| 12 | C | 40 | A | 68 | D | 96 | A |
| 13 | D | 41 | B | 69 | C | 97 | D |
| 14 | A | 42 | B | 70 | C | 98 | D |
| 15 | D | 43 | C | 71 | B | 99 | A |
| 16 | C | 44 | B | 72 | B | 100 | B |
| 17 | B | 45 | B | 73 | B | 101 | C |
| 18 | A | 46 | D | 74 | D | 102 | A |
| 19 | D | 47 | B | 75 | B | 103 | B |
| 20 | D | 48 | B | 76 | B | 104 | D |
| 21 | A | 49 | C | 77 | D | 105 | C |
| 22 | A | 50 | A | 78 | C | 106 | A |
| 23 | D | 51 | D | 79 | C | 107 | A |
| 24 | D | 52 | A | 80 | C | 108 | A |
| 25 | B | 53 | D | 81 | A | 109 | C |
| 26 | B | 54 | A | 82 | B | 110 | B |
| 27 | A | 55 | B | 83 | B |  |  |
| 28 | B | 56 | C | 84 | C |  |  |
