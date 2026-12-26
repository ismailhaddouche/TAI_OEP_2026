# Anexo explicativo de tests · IV.3. Administración de servidores de correo electrónico y sus protocolos. Administración de contenedores y microservicios. Cloud Computing. IaaS, PaaS, SaaS. Nubes privadas, públicas e híbridas.

[Cuestionario y solucionario](../bloque-04-tema-03.md)

## Pregunta 1 · C

Prometheus almacena métricas como series temporales identificadas mediante etiquetas. PromQL permite seleccionar, agregar y combinar esas series. [Prometheus, documentación de PromQL](https://prometheus.io/docs/prometheus/latest/querying/basics/) · [Bloque IV, tema 3, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#55-despliegue-observabilidad-y-seguridad).

## Pregunta 2 · D

Los registros MX indican los nombres de los servidores que aceptan correo para el dominio y el valor de preferencia asignado a cada uno. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#22-dns-aplicado-al-correo).

## Pregunta 3 · D

Los cgroups agrupan procesos y permiten contabilizar y limitar por grupo el uso de recursos, como CPU y memoria. [Linux Kernel, cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [Bloque IV, tema 3, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#31-fundamentos).

## Pregunta 4 · B

DANE utiliza registros TLSA autenticados con DNSSEC. Esos registros asocian el servicio a un certificado o una clave según los parámetros publicados. [RFC 7672](https://www.rfc-editor.org/rfc/rfc7672.html) · [Bloque IV, tema 3, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#23-autenticación-de-dominios-y-protección).

## Pregunta 5 · B

LXC permite ejecutar sistemas Linux aislados en contenedores que comparten el núcleo del anfitrión. [Linux Containers, LXC](https://linuxcontainers.org/lxc/introduction/) · [Bloque IV, tema 3, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#31-fundamentos).

## Pregunta 6 · D

RFC 9051 especifica IMAP4rev2 y define sus estados de sesión, comandos y respuestas. [RFC 9051](https://www.rfc-editor.org/rfc/rfc9051.html) · [Bloque IV, tema 3, § 1.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#15-imap).

## Pregunta 7 · D

`postqueue -p` muestra la cola de correo de Postfix y permite ver mensajes pendientes y, cuando se conoce, la causa del aplazamiento. [Postfix, manual de postqueue](https://www.postfix.org/postqueue.1.html) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 8 · C

`ENTRYPOINT` fija el ejecutable principal de un contenedor. Con la forma ejecutable, `CMD` puede proporcionar los argumentos predeterminados que se le pasan. [Docker, referencia de Dockerfile](https://docs.docker.com/reference/dockerfile/) · [Bloque IV, tema 3, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#33-dockerfile-y-construcción).

## Pregunta 9 · A

DMARC pasa si SPF o DKIM produce un resultado válido y la identidad comprobada por ese mecanismo está alineada con el dominio del campo `From`. [RFC 9989](https://www.rfc-editor.org/rfc/rfc9989.html) · [Bloque IV, tema 3, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#23-autenticación-de-dominios-y-protección).

## Pregunta 10 · A

ReplicaSet observa cuántos Pods coinciden con su selector y crea o elimina réplicas para mantener el número declarado. [Kubernetes, ReplicaSet](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/) · [Bloque IV, tema 3, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#42-objetos-y-controladores).

## Pregunta 11 · B

Exchange ActiveSync sincroniza correo, contactos y calendarios entre Exchange y dispositivos móviles, normalmente mediante HTTPS. [Microsoft Learn, Exchange ActiveSync](https://learn.microsoft.com/exchange/clients-and-mobile-in-exchange-online/exchange-activesync/exchange-activesync) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 12 · C

`docker exec` inicia un proceso adicional en un contenedor que está en ejecución. `docker attach` se vincula a los flujos del proceso principal ya existente. [Docker, docker container exec](https://docs.docker.com/reference/cli/docker/container/exec/) · [Bloque IV, tema 3, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#34-ciclo-de-vida-y-comandos).

## Pregunta 13 · D

Para NIST, una nube híbrida combina infraestructuras que conservan sus identidades y están conectadas mediante tecnología que permite portar datos y aplicaciones entre ellas. [NIST SP 800-145, definición de cloud](https://csrc.nist.gov/pubs/sp/800/145/final) · [Bloque IV, tema 3, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#63-nubes-privadas-públicas-e-híbridas).

## Pregunta 14 · A

StatefulSet asigna a sus Pods una identidad estable y facilita que cada uno conserve su asociación con el almacenamiento al sustituirse la instancia. [Kubernetes, StatefulSet](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/) · [Bloque IV, tema 3, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#42-objetos-y-controladores).

## Pregunta 15 · D

Istio es una malla de servicios que aplica políticas de comunicación y facilita la observación del tráfico entre servicios. [Istio, arquitectura](https://istio.io/latest/docs/ops/deployment/architecture/) · [Bloque IV, tema 3, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#52-comunicación-y-descubrimiento) · [Bloque IV, tema 3, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#55-despliegue-observabilidad-y-seguridad).

## Pregunta 16 · C

El digest identifica contenido mediante un resumen criptográfico. Una referencia por digest se mantiene ligada al mismo contenido aunque una etiqueta se reasigne a otra imagen. [Docker, digest de imagen](https://docs.docker.com/dhi/core-concepts/digests/) · [Bloque IV, tema 3, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#32-imágenes-registros-y-estándares).

## Pregunta 17 · B

El MTA, o agente de transferencia de correo, encamina mensajes entre servidores. SMTP es el protocolo habitual para esa transferencia. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#11-arquitectura-y-agentes).

## Pregunta 18 · A

CQRS separa el modelo que procesa cambios del modelo que responde consultas. Cada uno se puede adaptar a su tipo de operación. [Microsoft Azure, patrón CQRS](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs) · [Bloque IV, tema 3, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#53-datos-y-transacciones-distribuidas).

## Pregunta 19 · D

Los servidores de transporte añaden campos `Received` cuando tramitan el mensaje. Esos campos permiten reconstruir los saltos y sus marcas temporales. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#12-formato-del-mensaje).

## Pregunta 20 · D

El MSA recibe mensajes de los usuarios o de sus aplicaciones para incorporarlos al sistema de correo. En ese punto aplica las políticas de envío del servicio. [RFC 6409](https://www.rfc-editor.org/rfc/rfc6409.html) · [Bloque IV, tema 3, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#11-arquitectura-y-agentes) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 21 · A

ExternalName hace que el DNS del clúster resuelva el nombre del Service mediante un alias hacia el nombre externo configurado. El Service por sí mismo no actúa como proxy. [Kubernetes, Service](https://kubernetes.io/docs/concepts/services-networking/service/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 22 · A

NodePort asigna un puerto al Service en las direcciones de los nodos habilitadas para ese servicio. Desde ese puerto se encamina tráfico a sus destinos. [Kubernetes, Service](https://kubernetes.io/docs/concepts/services-networking/service/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 23 · D

`runc` es un runtime de bajo nivel que crea y ejecuta contenedores a partir de configuraciones conformes a OCI Runtime Specification. [Proyecto runc, documentación](https://github.com/opencontainers/runc) · [Bloque IV, tema 3, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#32-imágenes-registros-y-estándares).

## Pregunta 24 · D

ARC permite a los intermediarios registrar las comprobaciones de autenticación observadas y sellarlas en una cadena que acompaña al mensaje reenviado. [RFC 8617](https://www.rfc-editor.org/rfc/rfc8617.html) · [Bloque IV, tema 3, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#23-autenticación-de-dominios-y-protección).

## Pregunta 25 · B

`docker save` reúne una imagen y sus capas en un archivo. Otro anfitrión puede incorporar ese contenido con `docker load`. [Docker, docker image save](https://docs.docker.com/reference/cli/docker/image/save/) · [Bloque IV, tema 3, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#34-ciclo-de-vida-y-comandos).

## Pregunta 26 · B

RFC 2142 asigna `POSTMASTER` al contacto operativo del transporte de correo SMTP. [RFC 2142](https://www.rfc-editor.org/rfc/rfc2142.html) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 27 · A

Un bounded context fija los límites dentro de los cuales los términos y reglas de un modelo de dominio conservan un significado coherente. [Bloque IV, tema 3, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#51-arquitectura-y-diseño).

## Pregunta 28 · B

Un registro PTR vincula un nombre del espacio de resolución inversa con un nombre de dominio. Así se puede consultar el nombre asociado a una dirección IP. [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) · [Bloque IV, tema 3, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#22-dns-aplicado-al-correo).

## Pregunta 29 · D

`kube-apiserver` expone la API del clúster. Los clientes y controladores envían allí sus peticiones de consulta y administración. [Kubernetes, componentes del clúster](https://kubernetes.io/docs/concepts/overview/components/) · [Bloque IV, tema 3, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#41-arquitectura-kubernetes).

## Pregunta 30 · D

TLS-RPT permite solicitar informes agregados sobre problemas de entrega SMTP relacionados con TLS. La política que exige requisitos de transporte se publica mediante mecanismos como MTA-STS. [RFC 8460](https://www.rfc-editor.org/rfc/rfc8460.html) · [Bloque IV, tema 3, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#23-autenticación-de-dominios-y-protección).

## Pregunta 31 · C

`docker create` genera el contenedor y deja pendiente su ejecución. `docker start` permite iniciarlo después. [Docker, docker container create](https://docs.docker.com/reference/cli/docker/container/create/) · [Bloque IV, tema 3, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#34-ciclo-de-vida-y-comandos).

## Pregunta 32 · B

DKIM permite verificar la firma de partes del mensaje usando la clave pública publicada por el dominio firmante. Una verificación correcta confirma la firma y la integridad de las partes cubiertas. [RFC 6376](https://www.rfc-editor.org/rfc/rfc6376.html) · [Bloque IV, tema 3, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#23-autenticación-de-dominios-y-protección).

## Pregunta 33 · D

El puerto TCP 465 corresponde a submission con TLS implícito. La negociación TLS precede al intercambio de órdenes SMTP. [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.html) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 34 · D

Base64 representa bytes mediante caracteres ASCII transportables en MIME. Los datos se recuperan mediante la decodificación del contenido. [RFC 2045](https://www.rfc-editor.org/rfc/rfc2045.html) · [Bloque IV, tema 3, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#12-formato-del-mensaje).

## Pregunta 35 · B

`ARG` declara un valor disponible en la construcción dentro de su ámbito. Para definir una variable que quede en el entorno de la imagen se emplea `ENV`. [Docker, referencia de Dockerfile](https://docs.docker.com/reference/dockerfile/) · [Bloque IV, tema 3, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#33-dockerfile-y-construcción).

## Pregunta 36 · B

La elasticidad rápida permite aumentar o liberar capacidad conforme cambia la demanda. Desde el punto de vista del consumidor, los recursos se ajustan con rapidez al trabajo que se requiere. [NIST SP 800-145, definición de cloud](https://csrc.nist.gov/pubs/sp/800/145/final) · [Bloque IV, tema 3, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#61-características-esenciales).

## Pregunta 37 · B

Eureka mantiene un registro de instancias de servicio. Los clientes consultan ese registro para descubrir a qué instancia pueden dirigirse. [Netflix Eureka, documentación](https://github.com/Netflix/eureka/wiki/Eureka-at-a-glance) · [Bloque IV, tema 3, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#52-comunicación-y-descubrimiento).

## Pregunta 38 · C

`/etc/postfix/main.cf` es el archivo habitual de parámetros generales de Postfix. La definición de los servicios del sistema se mantiene en `master.cf`. [Postfix, parámetros de configuración](https://www.postfix.org/postconf.5.html) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 39 · B

`smtp_helo_name` determina el nombre que presenta el cliente SMTP de Postfix en su saludo `HELO` o `EHLO` al servidor de destino. [Postfix, parámetros de configuración](https://www.postfix.org/postconf.5.html) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 40 · A

Maildir guarda cada mensaje en un archivo individual. La estructura distingue `tmp` para la entrega temporal, `new` para mensajes recién entregados y `cur` para los mensajes trasladados al área de mensajes actuales. [Dovecot, formato Maildir](https://doc.dovecot.org/2.3/admin_manual/mailbox_formats/maildir/) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 41 · B

El parámetro `boundary` establece la cadena delimitadora que separa las partes de un cuerpo MIME multiparte. [RFC 2046](https://www.rfc-editor.org/rfc/rfc2046.html) · [Bloque IV, tema 3, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#12-formato-del-mensaje).

## Pregunta 42 · B

`RSET` retira las marcas de borrado aplicadas durante la transacción POP3. Los mensajes vuelven a estar disponibles antes de cerrar esa sesión. [RFC 1939](https://www.rfc-editor.org/rfc/rfc1939.html) · [Bloque IV, tema 3, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#14-pop3).

## Pregunta 43 · C

Un bind mount vincula al contenedor una ruta concreta del sistema de archivos del anfitrión. La ruta origen es la que el administrador especifica para el montaje. [Docker, bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) · [Bloque IV, tema 3, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#35-persistencia-redes-y-compose).

## Pregunta 44 · B

El Pod es la unidad que Kubernetes coloca en un nodo. Puede agrupar uno o varios contenedores que comparten determinados recursos, como la red del Pod. [Kubernetes, Pods](https://kubernetes.io/docs/concepts/workloads/pods/) · [Bloque IV, tema 3, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#41-arquitectura-kubernetes) · [Bloque IV, tema 3, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#42-objetos-y-controladores).

## Pregunta 45 · B

El kubelet es el agente del nodo que vela por que se ejecuten los contenedores de los Pods asignados a ese nodo. [Kubernetes, componentes del clúster](https://kubernetes.io/docs/concepts/overview/components/) · [Bloque IV, tema 3, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#41-arquitectura-kubernetes).

## Pregunta 46 · D

RFC 2645 define On-Demand Mail Relay para que determinados sistemas puedan solicitar la entrega de correo cuando se conectan. [RFC 2645](https://www.rfc-editor.org/rfc/rfc2645.html) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 47 · B

La `startupProbe` comprueba si ha terminado el arranque. Las sondas de vitalidad y disponibilidad se activan después de que esa comprobación tenga éxito. [Kubernetes, sondas de contenedores](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 48 · B

`EHLO` inicia la conversación ESMTP y permite al cliente conocer las extensiones que anuncia el servidor. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 49 · C

NIST SP 800-145 organiza la definición de cloud en cinco características esenciales, tres modelos de servicio y cuatro modelos de despliegue. [NIST SP 800-145, definición de cloud](https://csrc.nist.gov/pubs/sp/800/145/final) · [Bloque IV, tema 3, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#61-características-esenciales) · [Bloque IV, tema 3, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#62-modelos-de-servicio) · [Bloque IV, tema 3, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#63-nubes-privadas-públicas-e-híbridas).

## Pregunta 50 · A

Una PersistentVolumeClaim es una solicitud de almacenamiento con requisitos como capacidad y modo de acceso. Kubernetes puede vincularla a un PersistentVolume adecuado. [Kubernetes, Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/) · [Bloque IV, tema 3, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#42-objetos-y-controladores) · [Bloque IV, tema 3, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#44-comandos-de-administración).

## Pregunta 51 · D

`Message-ID` es el campo previsto para asignar un identificador individual al mensaje. Otros campos de cabecera pueden referirse a él para relacionar respuestas. [RFC 5322](https://www.rfc-editor.org/rfc/rfc5322.html) · [Bloque IV, tema 3, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#12-formato-del-mensaje).

## Pregunta 52 · A

`kube-scheduler` busca Pods aún sin nodo y selecciona dónde planificarlos de acuerdo con sus requisitos y con la capacidad disponible. [Kubernetes, componentes del clúster](https://kubernetes.io/docs/concepts/overview/components/) · [Bloque IV, tema 3, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#41-arquitectura-kubernetes).

## Pregunta 53 · D

Harbor permite hospedar un registro privado para imágenes y otros artefactos compatibles con OCI. [Proyecto Harbor](https://goharbor.io/) · [Bloque IV, tema 3, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#32-imágenes-registros-y-estándares).

## Pregunta 54 · A

SPF comprueba si la IP remitente está autorizada por la política del dominio de la identidad SMTP evaluada, como la del remitente del sobre. [RFC 7208](https://www.rfc-editor.org/rfc/rfc7208.html) · [Bloque IV, tema 3, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#23-autenticación-de-dominios-y-protección).

## Pregunta 55 · B

ClusterIP es el tipo predeterminado de Service y proporciona una dirección virtual accesible dentro del clúster. [Kubernetes, Service](https://kubernetes.io/docs/concepts/services-networking/service/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 56 · C

`STLS` es la orden POP3 que solicita iniciar TLS sobre una conexión ya establecida. Debe enviarse antes de autenticar al usuario, si el servidor anuncia soporte. [RFC 2595](https://www.rfc-editor.org/rfc/rfc2595.html) · [Bloque IV, tema 3, § 1.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#14-pop3).

## Pregunta 57 · C

Podman puede gestionar contenedores sin un demonio central permanente. También admite su ejecución bajo una cuenta sin privilegios de root. [Podman, documentación](https://podman.io/docs) · [Bloque IV, tema 3, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#31-fundamentos) · [Bloque IV, tema 3, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#34-ciclo-de-vida-y-comandos).

## Pregunta 58 · C

`multipart/alternative` agrupa varias representaciones del mismo contenido, como texto plano y HTML. El cliente escoge cuál mostrar según sus capacidades. [RFC 2046](https://www.rfc-editor.org/rfc/rfc2046.html) · [Bloque IV, tema 3, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#12-formato-del-mensaje).

## Pregunta 59 · A

Keystone proporciona la identidad y autenticación de OpenStack. Permite obtener credenciales de servicio conforme a los permisos de la identidad autenticada. [OpenStack, Keystone](https://docs.openstack.org/keystone/latest/) · [Bloque IV, tema 3, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#64-plataformas-y-servicios).

## Pregunta 60 · D

Cinder proporciona almacenamiento persistente de bloques en OpenStack. Gestiona volúmenes que se pueden asociar a instancias compatibles. [OpenStack, Cinder](https://docs.openstack.org/cinder/latest/) · [Bloque IV, tema 3, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#64-plataformas-y-servicios).

## Pregunta 61 · C

En PaaS se publica la aplicación sobre un entorno gestionado por el proveedor. Este opera el sistema y la plataforma de ejecución subyacentes. [NIST SP 800-145, definición de cloud](https://csrc.nist.gov/pubs/sp/800/145/final) · [Bloque IV, tema 3, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#62-modelos-de-servicio).

## Pregunta 62 · D

OpenTelemetry proporciona API, SDK y herramientas para instrumentar aplicaciones y recopilar y exportar trazas, métricas y logs. [OpenTelemetry, documentación](https://opentelemetry.io/docs/) · [Bloque IV, tema 3, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#55-despliegue-observabilidad-y-seguridad).

## Pregunta 63 · C

`EXPOSE` documenta los puertos en los que escucha la aplicación en la imagen. La publicación hacia el anfitrión se configura al desplegar el contenedor. [Docker, referencia de Dockerfile](https://docs.docker.com/reference/dockerfile/) · [Bloque IV, tema 3, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#33-dockerfile-y-construcción).

## Pregunta 64 · A

Los namespaces aíslan la vista de recursos del núcleo para un conjunto de procesos. Entre esos recursos pueden estar los identificadores de proceso y la red. [Manual de namespaces en Linux](https://man7.org/linux/man-pages/man7/namespaces.7.html) · [Bloque IV, tema 3, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#31-fundamentos).

## Pregunta 65 · C

`FROM` inicia una etapa de construcción y marca la imagen base sobre la que se ejecutarán las instrucciones de esa etapa. [Docker, referencia de Dockerfile](https://docs.docker.com/reference/dockerfile/) · [Bloque IV, tema 3, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#33-dockerfile-y-construcción).

## Pregunta 66 · C

Seccomp limita qué llamadas al sistema puede realizar un proceso. Un perfil de ejecución puede aplicarlo como medida de aislamiento del contenedor. [Linux Kernel, filtros seccomp](https://docs.kernel.org/userspace-api/seccomp_filter.html) · [Bloque IV, tema 3, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#31-fundamentos).

## Pregunta 67 · B

En SMTP, un código 4xx indica un fallo temporal. El cliente puede volver a intentar la entrega conforme a su política de reintentos. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 68 · D

`MAIL FROM` inicia la transacción SMTP y establece el remitente del sobre. Después se especifican los destinatarios mediante `RCPT TO`. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 69 · C

En IaaS, el proveedor ofrece infraestructura de cómputo, red y almacenamiento. El consumidor administra normalmente el sistema operativo invitado y sus aplicaciones. [NIST SP 800-145, definición de cloud](https://csrc.nist.gov/pubs/sp/800/145/final) · [Bloque IV, tema 3, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#62-modelos-de-servicio).

## Pregunta 70 · C

Event Sourcing guarda los eventos que han modificado una entidad como fuente de su estado. Ese estado se puede reconstruir aplicando los eventos en orden. [Microsoft Azure, patrón Event Sourcing](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing) · [Bloque IV, tema 3, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#53-datos-y-transacciones-distribuidas).

## Pregunta 71 · B

OCI mantiene especificaciones abiertas para el formato de imagen, el entorno de ejecución y la distribución de contenedores. [Open Container Initiative, especificaciones](https://opencontainers.org/) · [Bloque IV, tema 3, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#32-imágenes-registros-y-estándares).

## Pregunta 72 · B

Azure Kubernetes Service (AKS) es la oferta de Kubernetes gestionado de Microsoft Azure. [Microsoft Learn, Azure Kubernetes Service](https://learn.microsoft.com/en-us/azure/aks/what-is-aks) · [Bloque IV, tema 3, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#64-plataformas-y-servicios).

## Pregunta 73 · B

En la clasificación del NIST, la nube comunitaria se reserva a una comunidad de organizaciones con requisitos o intereses compartidos. [NIST SP 800-145, definición de cloud](https://csrc.nist.gov/pubs/sp/800/145/final) · [Bloque IV, tema 3, § 6.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#63-nubes-privadas-públicas-e-híbridas).

## Pregunta 74 · D

etcd es el almacén persistente de clave y valor que conserva los datos de estado del clúster Kubernetes. [Kubernetes, componentes del clúster](https://kubernetes.io/docs/concepts/overview/components/) · [Bloque IV, tema 3, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#41-arquitectura-kubernetes).

## Pregunta 75 · B

Dovecot proporciona acceso a buzones a través de IMAP y POP3. Un sistema de correo puede combinarlo con un MTA que se ocupe del transporte SMTP. [Dovecot, documentación](https://doc.dovecot.org/) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 76 · B

DaemonSet procura que una copia del Pod se ejecute en cada nodo elegible. Se usa, por ejemplo, para agentes de monitorización que deben existir en todos esos nodos. [Kubernetes, DaemonSet](https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/) · [Bloque IV, tema 3, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#42-objetos-y-controladores).

## Pregunta 77 · D

El MDA realiza la entrega final al buzón del destinatario, donde el mensaje queda disponible para su consulta. [RFC 5598](https://www.rfc-editor.org/rfc/rfc5598.html) · [Bloque IV, tema 3, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#11-arquitectura-y-agentes).

## Pregunta 78 · C

HorizontalPodAutoscaler ajusta el número de réplicas del recurso a partir de métricas y valores objetivo configurados. [Kubernetes, Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 79 · C

El valor numérico más bajo indica el MX preferido. Los de valor más alto permiten ofrecer destinos alternativos. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#22-dns-aplicado-al-correo).

## Pregunta 80 · C

`maxSurge` acota las réplicas adicionales durante una actualización gradual. `maxUnavailable` limita cuántas pueden faltar respecto al objetivo de disponibilidad. [Kubernetes, RollingUpdate](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-update-deployment) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 81 · A

Deployment gestiona ReplicaSets y despliega cambios declarativos sobre sus Pods. Se usa habitualmente para cargas sin estado. [Kubernetes, Deployment](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) · [Bloque IV, tema 3, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#42-objetos-y-controladores).

## Pregunta 82 · B

El entorno anterior puede volver a recibir tráfico de inmediato mientras se investiga el fallo. Se aprovecha la separación que proporciona blue-green. [Bloque IV, tema 3, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#55-despliegue-observabilidad-y-seguridad).

## Pregunta 83 · B

`EXAMINE` abre un buzón IMAP en modo de solo lectura y permite inspeccionar su contenido en ese estado. [RFC 9051](https://www.rfc-editor.org/rfc/rfc9051.html) · [Bloque IV, tema 3, § 1.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#15-imap).

## Pregunta 84 · C

`smtpd_banner` configura el saludo inicial que presenta el servidor SMTP de Postfix al cliente al aceptar la conexión. [Postfix, parámetros de configuración](https://www.postfix.org/postconf.5.html) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 85 · C

IMAP con TLS implícito utiliza el puerto TCP 993. La conexión segura se establece antes de las órdenes IMAP. [RFC 8314](https://www.rfc-editor.org/rfc/rfc8314.html) · [Bloque IV, tema 3, § 1.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#15-imap).

## Pregunta 86 · B

CRI-O implementa CRI y se integra con kubelet para ejecutar los contenedores de Kubernetes. [Proyecto CRI-O](https://cri-o.io/) · [Bloque IV, tema 3, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#41-arquitectura-kubernetes).

## Pregunta 87 · C

`readinessProbe` determina si una instancia puede recibir tráfico ordinario. Si la comprobación falla, Kubernetes deja de considerarla como destino listo del servicio. [Kubernetes, sondas de contenedores](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 88 · B

MTA-STS permite al dominio receptor publicar una política que exige TLS y un certificado válido en modo `enforce`. Los emisores compatibles aplican esa política a los MX indicados. [RFC 8461](https://www.rfc-editor.org/rfc/rfc8461.html) · [Bloque IV, tema 3, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#23-autenticación-de-dominios-y-protección).

## Pregunta 89 · C

Kubernetes admite SCTP en el campo `protocol` de un Service además de TCP y UDP, cuando lo soporta la infraestructura de red. [Kubernetes, protocolos de Service](https://kubernetes.io/docs/reference/networking/service-protocols/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 90 · B

Postfix es un MTA que recibe, encamina y envía correo SMTP. Puede utilizarse junto a un servidor de acceso a buzones como Dovecot. [Postfix, documentación](https://www.postfix.org/documentation.html) · [Bloque IV, tema 3, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#21-servidores-y-almacenamiento).

## Pregunta 91 · A

`Content-Disposition` permite marcar el contenido de una parte como adjunto mediante `attachment`. También admite parámetros como el nombre sugerido del archivo. [RFC 2183](https://www.rfc-editor.org/rfc/rfc2183.html) · [Bloque IV, tema 3, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#12-formato-del-mensaje).

## Pregunta 92 · A

RFC 5322 sucede a RFC 2822 y define la sintaxis de los mensajes de Internet, incluidas sus cabeceras y su cuerpo. [RFC 5322](https://www.rfc-editor.org/rfc/rfc5322.html) · [Bloque IV, tema 3, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#12-formato-del-mensaje).

## Pregunta 93 · D

`docker export` genera un archivo con el sistema de archivos del contenedor. El contenido almacenado en los volúmenes montados queda excluido. [Docker, docker container export](https://docs.docker.com/reference/cli/docker/container/export/) · [Bloque IV, tema 3, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#34-ciclo-de-vida-y-comandos) · [Bloque IV, tema 3, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#35-persistencia-redes-y-compose).

## Pregunta 94 · B

`livenessProbe` evalúa la vitalidad del contenedor. Si el fallo alcanza el umbral configurado, el kubelet termina el contenedor y aplica su política de reinicio. [Kubernetes, sondas de contenedores](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/) · [Bloque IV, tema 3, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#43-acceso-y-escalado).

## Pregunta 95 · D

Docker Compose describe servicios, redes y volúmenes de una aplicación multicontenedor mediante un fichero YAML como `compose.yaml`. [Docker, Compose](https://docs.docker.com/compose/) · [Bloque IV, tema 3, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#35-persistencia-redes-y-compose).

## Pregunta 96 · A

Envoy puede actuar como proxy del plano de datos de una malla. En las configuraciones de Istio que lo utilizan, aplica las decisiones de tráfico y genera telemetría. [Istio, arquitectura](https://istio.io/latest/docs/ops/deployment/architecture/) · [Bloque IV, tema 3, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#52-comunicación-y-descubrimiento) · [Bloque IV, tema 3, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#55-despliegue-observabilidad-y-seguridad).

## Pregunta 97 · D

Amazon S3 almacena los datos como objetos dentro de contenedores llamados buckets. Atiende el almacenamiento de objetos que pide el caso. [AWS, Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) · [Bloque IV, tema 3, § 6.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#64-plataformas-y-servicios).

## Pregunta 98 · D

Container Runtime Interface (CRI) define la comunicación de kubelet con los runtimes que gestionan los contenedores del nodo. [Kubernetes, Container Runtime Interface](https://kubernetes.io/docs/concepts/containers/cri/) · [Bloque IV, tema 3, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#41-arquitectura-kubernetes).

## Pregunta 99 · A

Helm empaqueta recursos de una aplicación Kubernetes en charts. Estos reúnen plantillas, valores configurables y metadatos desplegables. [Helm, charts](https://helm.sh/docs/topics/charts/) · [Bloque IV, tema 3, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#44-comandos-de-administración).

## Pregunta 100 · B

La transferencia SMTP entre agentes de correo usa habitualmente el puerto TCP 25. Los puertos de submission se emplean para el envío desde clientes. [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html) · [Bloque IV, tema 3, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#13-smtp-y-esmtp).

## Pregunta 101 · C

SMTP transfiere el correo al servidor y entre servidores; POP3 e IMAP permiten al destinatario acceder a su buzón. [Bloque IV, tema 3, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#1-correo-electrónico) · [INAP · 2021-11-06 · pregunta 62](../../examenes/tai-l-2021.json).

## Pregunta 102 · A

La orquestación coordina mediante un componente central; la coreografía distribuye la coordinación mediante eventos. [Bloque IV, tema 3, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#5-administración-de-microservicios) · [INAP · 2021-11-06 · pregunta 63](../../examenes/tai-l-2021.json).

## Pregunta 103 · B

Pod, Service, Volume y Namespace son objetos o conceptos básicos de Kubernetes; no son motores de virtualización. [Bloque IV, tema 3, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#4-orquestación-de-contenedores) · [INAP · 2023-09-17 · pregunta 23](../../examenes/tai-l-2023.json).

## Pregunta 104 · D

metadata alberga nombre, espacio de nombres, etiquetas y datos de identidad del objeto. [Bloque IV, tema 3, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#4-orquestación-de-contenedores) · [INAP · 2023-09-17 · pregunta 65](../../examenes/tai-l-2023.json).

## Pregunta 105 · C

Outlook es un cliente de correo; SMTP, POP3 e IMAP son protocolos. [Bloque IV, tema 3, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#1-correo-electrónico) · [INAP · 2023-09-17 · pregunta 66](../../examenes/tai-l-2023.json).

## Pregunta 106 · A

IMAP permite gestionar y sincronizar el correo almacenado en el servidor sin descargarlo permanentemente al equipo. [Bloque IV, tema 3, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#1-correo-electrónico) · [INAP · 2024-12-14 · pregunta 63](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · A

Docker, containerd y Podman son tecnologías de contenedores; no dependen de virtualizar un sistema operativo invitado por contenedor. [Bloque IV, tema 3, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#3-administración-de-contenedores) · [INAP · 2024-12-14 · pregunta 64](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · A

docker run crea y ejecuta un contenedor a partir de una imagen; docker start arranca uno ya creado. [Bloque IV, tema 3, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#3-administración-de-contenedores) · [INAP · 2026-05-23 · pregunta 64](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · C

kube-scheduler asigna Pods pendientes a nodos que satisfacen sus requisitos y restricciones. [Bloque IV, tema 3, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#4-orquestación-de-contenedores) · [INAP · 2026-05-23 · pregunta 65](../../examenes/tai-l-2026-a.json).

## Pregunta 110 · B

Kubernetes automatiza despliegue, escalado y operación de aplicaciones en contenedores. [Bloque IV, tema 3, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-03.md#4-orquestación-de-contenedores) · [INAP · 2026-07-24 · pregunta 64](../../examenes/tai-l-2026-extraordinario.json).
