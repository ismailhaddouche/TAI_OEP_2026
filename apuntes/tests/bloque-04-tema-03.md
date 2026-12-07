# Test IV.3. Administración de servidores de correo electrónico y sus protocolos. Administración de contenedores y microservicios. Cloud Computing. IaaS, PaaS, SaaS. Nubes privadas, públicas e híbridas.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Se comparan herramientas de observabilidad. Interesa la que recopila métricas como series temporales y admite consultas PromQL. Seleccione el producto:

- a) Keycloak.
- b) RabbitMQ.
- c) Prometheus.
- d) Jaeger.

**2.** Al preparar el DNS de un dominio, se necesita indicar los servidores que recibirán su correo y sus preferencias. Señale el tipo de registro que contiene esa información:

- a) SRV
- b) CAA
- c) MX
- d) PTR

**3.** Dos contenedores ya tienen espacios de nombres separados. ¿Qué mecanismo del núcleo Linux permite imponer a cada grupo de procesos un límite distinto de memoria y CPU?

- a) OverlayFS exclusivamente.
- b) Namespaces exclusivamente.
- c) Cgroups.
- d) Udev.

**4.** ¿Qué tipo de registro DNS utiliza DANE para asociar certificados o claves protegidos mediante DNSSEC?

- a) TLSA
- b) CAA
- c) NAPTR
- d) MX

**5.** ¿Qué tecnología permite crear contenedores de sistema en Linux?

- a) WIM
- b) OVF
- c) VDI
- d) LXC

**6.** ¿Qué RFC especifica IMAP4rev2?

- a) RFC 3501.
- b) RFC 1939.
- c) RFC 9051.
- d) RFC 5321.

**7.** Hay mensajes de Postfix pendientes de entrega. Para consultar la cola, sin revisar únicamente los parámetros de configuración, se utiliza:

- a) `doveconf -n`
- b) `postfix check`
- c) `postconf -n`
- d) `postqueue -p`

**8.** La imagen debe conservar un ejecutable de entrada, que puede combinarse con argumentos predeterminados en `CMD`. En un Dockerfile, la instrucción encargada de fijarlo es:

- a) WORKDIR
- b) ENTRYPOINT
- c) RUN
- d) COPY

**9.** ¿Qué mecanismo obtiene un resultado válido si al menos una comprobación SPF o DKIM tiene éxito y su dominio está alineado con el del campo `From`?

- a) ARC
- b) DANE
- c) DMARC
- d) SPF exclusivamente

**10.** Se desea mantener un número determinado de réplicas de un Pod. ¿Cuál de los siguientes recursos de Kubernetes es el controlador que cumple esa función?

- a) ConfigMap
- b) PersistentVolume
- c) ReplicaSet
- d) Secret

**11.** ¿Qué protocolo permite sincronizar correo, contactos y calendarios de Microsoft Exchange con dispositivos móviles normalmente sobre HTTPS?

- a) Exchange ActiveSync.
- b) ODMR.
- c) POP3.
- d) QMTP.

**12.** Un contenedor Docker está en marcha. Para iniciar otro proceso dentro del mismo contenedor, sin acoplarse al proceso ya existente, la orden apropiada es:

- a) `docker create`
- b) `docker exec`
- c) `docker inspect`
- d) `docker attach`

**13.** Una organización conecta su nube privada con una pública mediante tecnología que permite trasladar datos y aplicaciones entre ambas. Las dos infraestructuras conservan su identidad. Según NIST, señale el modelo de despliegue resultante.

- a) Nube híbrida.
- b) Nube privada.
- c) Nube comunitaria.
- d) Nube pública.

**14.** Una carga de Kubernetes con estado necesita tanto una identidad estable como una asociación estable con el almacenamiento. El recurso apropiado es:

- a) StatefulSet
- b) Ingress
- c) ConfigMap
- d) ReplicaSet

**15.** ¿Qué producto se utiliza como service mesh para gestionar comunicaciones entre servicios?

- a) RabbitMQ.
- b) PostgreSQL.
- c) Jenkins.
- d) Istio.

**16.** Dos equipos deben desplegar exactamente el mismo contenido de una imagen aunque cambie su etiqueta. Indique el identificador criptográfico con el que deben referenciarla:

- a) Tag.
- b) Namespace.
- c) Digest.
- d) Repository exclusivamente.

**17.** ¿Qué agente se encarga principalmente de transferir mensajes entre servidores de correo?

- a) MTA
- b) MAA
- c) MUA
- d) MDA

**18.** El modelo que registra los cambios de una aplicación no coincide con el que utilizan sus consultas. Se desea mantener ambos modelos separados. El patrón que lo plantea es:

- a) CQRS
- b) Saga
- c) 2PC
- d) Event Sourcing necesariamente

**19.** En un diagnóstico de correo se quieren reconstruir los saltos de transporte del mensaje. La cabecera que permite seguirlos es:

- a) `In-Reply-To`
- b) `Content-Disposition`
- c) References
- d) Received

**20.** ¿Qué agente acepta mensajes originados por usuarios y aplica políticas de envío?

- a) MAA
- b) MUA
- c) MDA
- d) MSA

**21.** Para referenciar un nombre DNS externo desde un Service, sin que este cree por sí mismo un proxy de tráfico, se configura el tipo:

- a) LoadBalancer
- b) ClusterIP
- c) ExternalName
- d) NodePort

**22.** ¿Qué tipo de Service publica un puerto en los nodos del clúster según las condiciones de la plataforma?

- a) NodePort
- b) ExternalName
- c) ConfigMap
- d) ClusterIP

**23.** ¿Qué runtime de bajo nivel ejecuta contenedores conforme a la especificación OCI Runtime?

- a) Helm
- b) kubelet
- c) `etcd`
- d) `runc`

**24.** Un intermediario reenvía correo y se necesita conservar, mediante una cadena firmada, los resultados de autenticación observados antes del reenvío. El mecanismo es:

- a) MTA-STS
- b) TLS-RPT
- c) ARC
- d) SPF

**25.** Se va a transferir una imagen Docker con sus capas a otro anfitrión, donde deberá poder cargarse de nuevo. ¿Cuál de los comandos propuestos genera el archivo?

- a) `docker save`
- b) `docker export`
- c) `docker logs`
- d) `docker commit`

**26.** ¿Qué nombre de buzón funcional identifica RFC 2142 para incidencias relacionadas con el transporte de correo SMTP?

- a) WEBMASTER
- b) NEWSMASTER
- c) POSTMASTER
- d) HOSTMASTER

**27.** ¿Qué término de Domain-Driven Design delimita un ámbito dentro del cual un modelo de dominio tiene significado coherente?

- a) Bounded context.
- b) Data transfer object.
- c) Aggregate root exclusivamente.
- d) Value object.

**28.** ¿Qué registro DNS permite realizar resolución inversa de una dirección IP?

- a) PTR
- b) CNAME
- c) SOA
- d) MX

**29.** En Kubernetes, las solicitudes de administración del clúster llegan a un punto central de acceso a la API. ¿Cuál de los siguientes componentes desempeña ese papel?

- a) `kube-proxy`
- b) `kube-apiserver`
- c) `kube-scheduler`
- d) kubelet

**30.** Se quieren recibir informes de fallos en la negociación o el transporte TLS entre servidores SMTP, en lugar de publicar una política de exigencia de TLS. Señale el mecanismo:

- a) S/MIME
- b) TLS-RPT
- c) OpenPGP
- d) SPF

**31.** ¿Qué comando Docker crea un contenedor sin iniciarlo?

- a) `docker create`
- b) `docker run`
- c) `docker exec`
- d) `docker start`

**32.** El receptor quiere comprobar mediante una clave pública obtenida por DNS la firma de partes de un mensaje de correo. Indique el mecanismo de autenticación:

- a) TLS-RPT
- b) MTA-STS
- c) DKIM
- d) SPF

**33.** ¿Qué puerto TCP está registrado para submission de correo con TLS implícito?

- a) 993
- b) 465
- c) 587
- d) 995

**34.** ¿Qué codificación MIME permite representar datos binarios mediante caracteres ASCII sin proporcionar cifrado?

- a) `base64`
- b) UTF-16 exclusivamente
- c) SHA-256
- d) AES-GCM

**35.** Un valor se necesita durante la construcción de una imagen Docker, pero no debe convertirse automáticamente en una variable de entorno del contenedor. En el Dockerfile se define con:

- a) ARG
- b) USER
- c) ENV
- d) EXPOSE

**36.** ¿Qué característica esencial del cloud permite aprovisionar y liberar recursos rápidamente según la demanda?

- a) Servicio medido.
- b) Acceso amplio por red.
- c) Agrupación de recursos.
- d) Elasticidad rápida.

**37.** ¿Qué componente del ecosistema Netflix OSS se asocia al registro y descubrimiento de servicios?

- a) Eureka.
- b) Ribbon.
- c) Hystrix.
- d) Zuul.

**38.** En una instalación habitual de Postfix, los parámetros generales se comprueban en:

- a) `/etc/aliases exclusivamente`
- b) `/etc/postfix/main.cf`
- c) `/etc/postfix/master.cf`
- d) `/etc/dovecot/dovecot.conf`

**39.** ¿Qué parámetro de Postfix configura el nombre utilizado por el cliente SMTP saliente en HELO o EHLO?

- a) `mydestination`
- b) `relay_domains`
- c) `smtpd_banner`
- d) `smtp_helo_name`

**40.** ¿Qué formato de almacenamiento de correo utiliza archivos individuales para los mensajes y directorios como cur, new y tmp?

- a) EML como formato de directorios.
- b) Mbox.
- c) Maildir.
- d) PST exclusivamente.

**41.** ¿Qué parámetro de Content-Type delimita las partes de un mensaje MIME multiparte?

- a) `filename`
- b) `charset`
- c) `boundary`
- d) name

**42.** ¿Qué comando POP3 anula las marcas de eliminación de mensajes durante la transacción?

- a) QUIT
- b) RSET
- c) DELE
- d) STAT

**43.** Un contenedor necesita acceder a un directorio ya existente del anfitrión, elegido por su ruta concreta. La modalidad de montaje correspondiente es:

- a) Registry.
- b) Volumen gestionado necesariamente.
- c) Bind mount.
- d) Capa escribible.

**44.** ¿Qué recurso constituye la unidad mínima desplegable de Kubernetes?

- a) Deployment
- b) Pod
- c) Service
- d) Namespace

**45.** ¿Qué agente de Kubernetes gestiona los Pods asignados a un nodo?

- a) Helm
- b) kubelet
- c) `kube-apiserver`
- d) `kube-proxy exclusivamente`

**46.** ¿Qué RFC define On-Demand Mail Relay (ODMR), para sistemas con conectividad intermitente?

- a) RFC 2142.
- b) RFC 2645.
- c) RFC 6376.
- d) RFC 7208.

**47.** Una aplicación tarda en inicializarse. Elija la sonda de Kubernetes que retrasa las comprobaciones de vitalidad y disponibilidad hasta que el arranque se considera correcto:

- a) exec exclusivamente
- b) `livenessProbe`
- c) `startupProbe`
- d) `readinessProbe`

**48.** ¿Qué comando SMTP utiliza un cliente para iniciar una sesión ESMTP y conocer extensiones del servidor?

- a) VRFY
- b) HELO
- c) EHLO
- d) NOOP

**49.** ¿Qué publicación del NIST define cinco características esenciales, tres modelos de servicio y cuatro modelos de despliegue cloud?

- a) SP 800-218.
- b) SP 800-34.
- c) SP 800-145.
- d) SP 800-53.

**50.** En Kubernetes cabe distinguir el volumen persistente de la solicitud de almacenamiento que formula una carga. Esta última se representa mediante:

- a) StorageClass exclusivamente
- b) ConfigMap
- c) PersistentVolumeClaim
- d) PersistentVolume

**51.** ¿Qué cabecera de correo permite identificar individualmente un mensaje?

- a) `Return-Path`
- b) `Reply-To`
- c) Subject
- d) `Message-ID`

**52.** ¿Qué componente selecciona los nodos en los que se ejecutarán Pods pendientes de planificación?

- a) `kube-scheduler`
- b) kubelet
- c) `etcd`
- d) `kube-controller-manager`

**53.** ¿Qué producto permite operar un registro privado de imágenes compatible con OCI?

- a) Harbor.
- b) Grafana.
- c) Ansible.
- d) Dovecot.

**54.** El receptor quiere comprobar si la dirección IP del emisor está autorizada para la identidad SMTP evaluada. Señale el mecanismo que realiza esa comprobación:

- a) ARC
- b) DMARC exclusivamente
- c) DKIM
- d) SPF

**55.** Una aplicación solo necesita exponer un Service dentro de su clúster Kubernetes. Se desea la dirección interna estable del tipo predeterminado. Ese tipo es:

- a) NodePort
- b) ClusterIP
- c) ExternalName
- d) LoadBalancer

**56.** ¿Qué comando POP3 solicita negociar TLS sobre una conexión ya establecida?

- a) AUTH TLS
- b) RETR
- c) STLS
- d) STARTTLS

**57.** ¿Qué herramienta permite gestionar contenedores sin depender obligatoriamente de un daemon central y admite ejecución rootless?

- a) Podman.
- b) Kube-scheduler.
- c) Kube-proxy.
- d) Docker Swarm.

**58.** Un mensaje MIME incluye texto plano y HTML como representaciones alternativas del mismo contenido. El tipo de contenedor apropiado es:

- a) `application/octet-stream`
- b) `multipart/form-data`
- c) `multipart/mixed`
- d) `multipart/alternative`

**59.** ¿Qué componente de OpenStack proporciona servicios de identidad y autenticación?

- a) Keystone.
- b) Horizon.
- c) Nova.
- d) Neutron.

**60.** ¿Qué componente de OpenStack administra el almacenamiento persistente de bloques?

- a) Swift.
- b) Glance.
- c) Neutron.
- d) Cinder.

**61.** ¿En qué modelo de servicio cloud el consumidor despliega aplicaciones mientras el proveedor gestiona el sistema operativo y la plataforma de ejecución?

- a) PaaS
- b) DaaS
- c) SaaS exclusivamente
- d) IaaS

**62.** ¿Qué proyecto facilita la instrumentación, recopilación y exportación de señales de telemetría como trazas, métricas y logs?

- a) Kubernetes exclusivamente.
- b) OpenStack.
- c) Helm.
- d) OpenTelemetry.

**63.** ¿Qué instrucción Dockerfile documenta los puertos de escucha sin publicarlos automáticamente en el anfitrión?

- a) EXPOSE
- b) PUBLISH
- c) VOLUME
- d) ENTRYPOINT

**64.** ¿Qué mecanismo del núcleo Linux aísla las vistas de recursos de procesos, como PID y red?

- a) Cgroups.
- b) Namespaces.
- c) Journaling.
- d) LVM.

**65.** En un Dockerfile, la instrucción que declara directamente la imagen base de una etapa de construcción es:

- a) RUN
- b) FROM
- c) WORKDIR
- d) ARG

**66.** ¿Qué mecanismo Linux permite restringir las llamadas al sistema disponibles para un proceso?

- a) Systemd timers.
- b) Seccomp.
- c) PAM exclusivamente.
- d) GRUB.

**67.** ¿Qué familia de respuestas SMTP identifica fallos temporales?

- a) 5xx
- b) 4xx
- c) 3xx
- d) 2xx

**68.** En una transacción SMTP, el cliente comunica el remitente del sobre antes de indicar el destinatario. Indique la orden que establece ese remitente:

- a) DATA
- b) MAIL FROM
- c) EHLO
- d) RCPT TO

**69.** ¿En qué modelo de servicio cloud el consumidor administra habitualmente el sistema operativo invitado sobre infraestructura del proveedor?

- a) FaaS
- b) SaaS
- c) IaaS
- d) PaaS

**70.** ¿Qué patrón conserva una secuencia de eventos como fuente del estado de una entidad?

- a) Event Sourcing.
- b) Transactional Outbox exclusivamente.
- c) Circuit Breaker.
- d) Bulkhead.

**71.** ¿Qué iniciativa mantiene especificaciones abiertas de imágenes, ejecución y distribución de contenedores?

- a) CSI
- b) CRI
- c) OCI
- d) CNI

**72.** Un equipo va a desplegar un servicio gestionado de Kubernetes en Azure. Indique la oferta de Microsoft que corresponde a ese servicio:

- a) AKS
- b) EKS
- c) GKE
- d) EC2

**73.** ¿Qué modelo de despliegue del NIST reserva una nube a organizaciones que comparten requisitos o intereses comunes?

- a) Nube comunitaria.
- b) Nube híbrida.
- c) Multicloud.
- d) Nube pública.

**74.** ¿Qué componente almacena de forma persistente el estado del clúster Kubernetes?

- a) `kube-proxy`
- b) CoreDNS
- c) containerd
- d) `etcd`

**75.** ¿Qué servidor proporciona habitualmente acceso a buzones mediante IMAP y POP3?

- a) Thunderbird.
- b) Dovecot.
- c) Postfix exclusivamente.
- d) Sendmail exclusivamente.

**76.** El equipo quiere desplegar una copia de un Pod de monitorización en cada nodo elegible. El controlador que persigue ese patrón de despliegue es:

- a) Deployment
- b) HorizontalPodAutoscaler
- c) CronJob
- d) DaemonSet

**77.** ¿Qué agente realiza la entrega final al buzón de destino?

- a) MTA exclusivamente
- b) MSA
- c) MDA
- d) MUA

**78.** La demanda de una aplicación fluctúa. En Kubernetes se quiere ajustar automáticamente el número de réplicas a partir de las métricas configuradas. Indique el recurso:

- a) ResourceQuota
- b) StorageClass
- c) NetworkPolicy
- d) HorizontalPodAutoscaler

**79.** ¿Qué preferencia MX se selecciona prioritariamente cuando existen varios destinos disponibles con distintas preferencias?

- a) La del registro publicado más recientemente.
- b) La de valor numérico mayor.
- c) La del nombre más largo.
- d) La de valor numérico menor.

**80.** En una compra, el servicio de inventario confirma la reserva de stock. Si después falla el pago, se libera la reserva mediante otra transacción local. ¿Qué patrón coordina esos pasos?

- a) Cache Aside.
- b) Rate Limiting.
- c) 2PL.
- d) Saga.

**81.** ¿Qué recurso administra ReplicaSets y actualizaciones declarativas de cargas normalmente sin estado?

- a) DaemonSet
- b) Service
- c) Job
- d) Deployment

**82.** ¿Qué patrón limita la propagación de fallos aislando conjuntos de recursos entre componentes?

- a) Circuit Breaker exclusivamente.
- b) Service Discovery.
- c) Bulkhead.
- d) Retry.

**83.** ¿Qué comando IMAP selecciona un buzón en modo de solo lectura?

- a) STORE
- b) FETCH
- c) SELECT
- d) EXAMINE

**84.** Antes de enviar una orden SMTP, el cliente recibe un saludo del servidor Postfix. El parámetro que permite configurar el texto de ese saludo inicial es:

- a) `mydestination`
- b) `smtpd_banner`
- c) `relayhost`
- d) `smtp_helo_name`

**85.** ¿Qué puerto TCP corresponde al acceso IMAP con TLS implícito?

- a) 465
- b) 993
- c) 143
- d) 995

**86.** ¿Qué runtime de contenedores implementa la interfaz CRI de Kubernetes?

- a) CRI-O
- b) runc directamente como servidor CRI
- c) Docker Compose
- d) BuildKit

**87.** Durante una incidencia, una instancia sigue viva pero todavía no debe recibir tráfico ordinario. La sonda que comprueba si está lista para recibirlo es:

- a) `readinessProbe`
- b) `postStart`
- c) `livenessProbe`
- d) `startupProbe`

**88.** ¿Qué mecanismo permite publicar, en modo `enforce`, una política de transporte SMTP que exige TLS y validación del certificado?

- a) SPF
- b) TLS-RPT
- c) DKIM
- d) MTA-STS

**89.** ¿Cuál de estos protocolos de transporte admite el campo protocol de un Service de Kubernetes además de TCP y UDP, cuando existe soporte?

- a) HTTP
- b) FTP
- c) SCTP
- d) HTTPS

**90.** ¿Qué producto se utiliza habitualmente como MTA SMTP en sistemas Linux?

- a) Thunderbird.
- b) Postfix.
- c) Dovecot exclusivamente como servidor de acceso.
- d) Roundcube.

**91.** ¿Qué cabecera MIME permite indicar si un contenido se presenta como adjunto?

- a) `Content-Transfer-Encoding`
- b) `Content-Disposition`
- c) `Message-ID`
- d) `MIME-Version`

**92.** ¿Qué RFC especifica el formato de mensajes de Internet que sucedió a RFC 2822?

- a) RFC 5321.
- b) RFC 5322.
- c) RFC 9051.
- d) RFC 1939.

**93.** Se necesita exportar el sistema de archivos de un contenedor Docker, sin incluir el contenido de los volúmenes montados. ¿Cuál de las siguientes órdenes cumple el requisito?

- a) `docker inspect`
- b) `docker pull`
- c) `docker save`
- d) `docker export`

**94.** La aplicación ya ha arrancado, pero se quiere detectar que deja de responder y provocar el reinicio del contenedor si la comprobación falla repetidamente. Seleccione la sonda:

- a) `readinessProbe`
- b) startupProbe exclusivamente
- c) `preStop`
- d) `livenessProbe`

**95.** ¿Qué herramienta define y administra aplicaciones Docker multicontenedor mediante archivos YAML como compose.yaml?

- a) Docker Hub.
- b) Containerd.
- c) Dockerfile exclusivamente.
- d) Docker Compose.

**96.** ¿Qué proxy se utiliza como plano de datos en diversas arquitecturas de service mesh, incluido Istio en sus configuraciones habituales?

- a) Eureka.
- b) etcd.
- c) Envoy.
- d) Jaeger.

**97.** Una aplicación en AWS necesita guardar datos como objetos, no como volúmenes de bloques asociados a instancias. Seleccione el servicio diseñado para almacenamiento de objetos:

- a) Amazon EC2.
- b) Amazon S3.
- c) Amazon EKS.
- d) Amazon EBS.

**98.** ¿Qué interfaz integra runtimes de contenedores con kubelet?

- a) CSI
- b) OCI Image Specification
- c) CNI
- d) CRI

**99.** ¿Qué herramienta empaqueta aplicaciones Kubernetes en charts?

- a) Prometheus.
- b) Helm.
- c) Ansible exclusivamente.
- d) Istio.

**100.** ¿Qué puerto TCP se asocia a la transferencia SMTP entre MTA?

- a) 587
- b) 25
- c) 110
- d) 465

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 26 | C | 51 | D | 76 | D |
| 2 | C | 27 | A | 52 | A | 77 | C |
| 3 | C | 28 | A | 53 | A | 78 | D |
| 4 | A | 29 | B | 54 | D | 79 | D |
| 5 | D | 30 | B | 55 | B | 80 | D |
| 6 | C | 31 | A | 56 | C | 81 | D |
| 7 | D | 32 | C | 57 | A | 82 | C |
| 8 | B | 33 | B | 58 | D | 83 | D |
| 9 | C | 34 | A | 59 | A | 84 | B |
| 10 | C | 35 | A | 60 | D | 85 | B |
| 11 | A | 36 | D | 61 | A | 86 | A |
| 12 | B | 37 | A | 62 | D | 87 | A |
| 13 | A | 38 | B | 63 | A | 88 | D |
| 14 | A | 39 | D | 64 | B | 89 | C |
| 15 | D | 40 | C | 65 | B | 90 | B |
| 16 | C | 41 | C | 66 | B | 91 | B |
| 17 | A | 42 | B | 67 | B | 92 | B |
| 18 | A | 43 | C | 68 | B | 93 | D |
| 19 | D | 44 | B | 69 | C | 94 | D |
| 20 | D | 45 | B | 70 | A | 95 | D |
| 21 | C | 46 | B | 71 | C | 96 | C |
| 22 | A | 47 | C | 72 | A | 97 | B |
| 23 | D | 48 | C | 73 | A | 98 | D |
| 24 | C | 49 | C | 74 | D | 99 | B |
| 25 | A | 50 | C | 75 | B | 100 | B |
