# Tema 3. Administración de servidores de correo electrónico y sus protocolos. Administración de contenedores y microservicios. Cloud Computing. IaaS, PaaS, SaaS. Nubes privadas, públicas e híbridas.

**Bloque IV. Sistemas y comunicaciones**

## 1. Correo electrónico

### 1.1. Arquitectura y agentes

<mark>El <u>correo electrónico</u> intercambia mensajes asíncronos mediante agentes de usuario, transferencia, entrega y acceso.</mark>

| Agente | Función |
| --- | --- |
| <mark>MUA (Mail User Agent)</mark> | <mark>Redacción, envío y lectura de mensajes.</mark> |
| <mark>MSA (Mail Submission Agent)</mark> | <mark>Aceptación de mensajes enviados por usuarios y aplicación de políticas de envío.</mark> |
| <mark>MTA (Mail Transfer Agent)</mark> | <mark>Transferencia y encaminamiento entre servidores.</mark> |
| <mark>MDA (Mail Delivery Agent)</mark> | <mark>Entrega al buzón de destino.</mark> |
| <mark>MAA (Mail Access Agent)</mark> | <mark>Acceso a mensajes almacenados.</mark> |

**Flujo de envío y recepción**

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
    A["MUA remitente"] -->|SMTP submission| B["MSA"]
    B --> C["MTA origen"]
    C -->|SMTP| D["MTA destino"]
    D --> E["MDA"]
    E --> F[("Buzón")]
    F --> G["MAA"]
    G -->|IMAP o POP3| H["MUA destinatario"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,G categoria;
    class F,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Webmail: HTTPS entre navegador y aplicación web. Spool: almacenamiento de colas o buzones según implementación.

### 1.2. Formato del mensaje

<mark>RFC 5322 sucede a RFC 2822 y RFC 822: cabeceras y cuerpo separados por una línea vacía. El sobre SMTP es independiente de las cabeceras.</mark>

| Cabecera | Función |
| --- | --- |
| From, To, Cc | Remitente y destinatarios visibles. |
| Date, Subject | Fecha de origen y asunto. |
| Message-ID | Identificador del mensaje. |
| In-Reply-To, References | Relaciones entre mensajes de una conversación. |
| Reply-To | Dirección sugerida para responder. |
| Received | Trazabilidad de saltos de transporte. |
| Return-Path | Dirección de retorno derivada del sobre en la entrega final. |

MIME (Multipurpose Internet Mail Extensions, RFC 2045 y siguientes) permite representar contenidos y adjuntos.

| Campo o valor | Función |
| --- | --- |
| <mark>MIME-Version</mark> | <mark>Versión de MIME.</mark> |
| <mark>Content-Type</mark> | <mark>Tipo de contenido y parámetros.</mark> |
| <mark>multipart/mixed</mark> | <mark>Agrupación de partes, incluidos adjuntos.</mark> |
| <mark>multipart/alternative</mark> | <mark>Representaciones alternativas del mismo contenido.</mark> |
| boundary | Delimitador entre partes MIME. |
| <mark>Content-Transfer-Encoding</mark> | <mark>Codificación de transferencia: 7bit, 8bit, binary, quoted-printable o base64.</mark> |
| <mark>Content-Disposition</mark> | <mark>Presentación como adjunto o contenido en línea.</mark> |

<mark>Base64 representa datos binarios mediante caracteres ASCII; no proporciona cifrado.</mark>

### 1.3. SMTP y ESMTP

<mark>Exchange ActiveSync sincroniza correo, contactos y calendarios de Microsoft Exchange normalmente mediante HTTPS</mark>. QMTP (Quick Mail Transfer Protocol): puerto 209 registrado; protocolo alternativo minoritario.

SMTP (Simple Mail Transfer Protocol, RFC 5321) transfiere mensajes. ODMR (On-Demand Mail Relay, RFC 2645) permite entrega a sistemas con conectividad intermitente. RFC 2142: buzones POSTMASTER (SMTP), HOSTMASTER (DNS), WEBMASTER o WWW (HTTP). <mark>ESMTP negocia extensiones mediante `EHLO` en lugar de `HELO`</mark>.

| Puerto TCP | Uso habitual |
| --- | --- |
| <mark>25</mark> | <mark>Transferencia entre MTA; puede negociar STARTTLS.</mark> |
| <mark>587</mark> | <mark>Envío autenticado de clientes, habitualmente con STARTTLS.</mark> |
| <mark>465</mark> | <mark>Envío de mensajes mediante TLS implícito.</mark> |
| 2525 | Alternativa de algunos proveedores, no puerto estándar de submission. |

`STARTTLS` inicia TLS (Transport Layer Security) sobre una conexión existente sin cambiar de puerto. La extensión SMTP AUTH permite autenticar al cliente; los mecanismos PLAIN y LOGIN no cifran por sí mismos las credenciales.

| Comando SMTP | Función |
| --- | --- |
| <mark>`HELO` / `EHLO`</mark> | <mark>Saludo básico / ESMTP y extensiones.</mark> |
| <mark>`MAIL FROM`</mark> | <mark>Remitente del sobre.</mark> |
| <mark>`RCPT TO`</mark> | <mark>Destinatario del sobre.</mark> |
| <mark>`DATA`</mark> | <mark>Contenido; termina con una línea que contiene solo un punto.</mark> |
| <mark>`RSET`</mark> | <mark>Cancela transacción actual.</mark> |
| <mark>`NOOP`</mark> | <mark>Sin operación; solicita respuesta.</mark> |
| <mark>`VRFY`</mark> | <mark>Verifica destinatario si se permite.</mark> |
| <mark>`QUIT`</mark> | <mark>Finaliza sesión.</mark> |

Respuestas SMTP: 2xx éxito, 3xx información adicional, 4xx fallo temporal, 5xx fallo permanente. 220 saludo, 250 éxito, 354 inicio de datos y 221 despedida. DSN notifica resultados; la cola permite reintentos ante fallos temporales.

### 1.4. POP3

<mark>POP3 (Post Office Protocol version 3) permite recuperar mensajes de un buzón. Utiliza TCP 110 (con posibilidad de negociar TLS mediante `STLS`) o TCP 995 (TLS implícito).</mark>

| Comando | Función |
| --- | --- |
| <mark>`USER`, `PASS`</mark> | <mark>Autenticación tradicional; requiere protección del canal.</mark> |
| <mark>`STAT`</mark> | <mark>Número de mensajes y tamaño total.</mark> |
| <mark>`LIST`</mark> | <mark>Listado de mensajes y tamaños.</mark> |
| <mark>`RETR`</mark> | <mark>Recuperación de un mensaje.</mark> |
| <mark>`DELE`</mark> | <mark>Marcado para eliminación.</mark> |
| <mark>`RSET`</mark> | <mark>Anulación de marcas de eliminación.</mark> |
| <mark>`QUIT`</mark> | <mark>Finalización; en estado de transacción inicia la actualización del buzón.</mark> |

POP3 no obliga a borrar mensajes descargados; las marcas de eliminación se aplican al actualizar el buzón.

### 1.5. IMAP

<mark>IMAP (Internet Message Access Protocol)</mark> permite <mark>gestionar buzones y carpetas en el servidor</mark>. IMAP4rev2 se especifica en RFC 9051; IMAP4rev1 sigue presente en instalaciones. Utiliza <mark>TCP 143</mark> (con posibilidad de negociar TLS mediante <mark>`STARTTLS`</mark>) o <mark>TCP 993 (TLS implícito)</mark>.

| Comando | Función |
| --- | --- |
| <mark>`LOGIN`, `AUTHENTICATE`</mark> | <mark>Autenticación.</mark> |
| <mark>`LIST`, `STATUS`</mark> | <mark>Carpetas e información de buzones.</mark> |
| <mark>`SELECT`, `EXAMINE`</mark> | <mark>Selección de buzón; EXAMINE en solo lectura.</mark> |
| <mark>`FETCH`, `UID FETCH`</mark> | <mark>Recuperación de atributos o contenido.</mark> |
| <mark>`SEARCH`</mark> | <mark>Búsqueda de mensajes.</mark> |
| <mark>`STORE`</mark> | <mark>Modificación de indicadores.</mark> |
| <mark>`EXPUNGE`</mark> | <mark>Eliminación de mensajes marcados con el indicador `\Deleted`.</mark> |
| <mark>`IDLE`</mark> | <mark>Notificación de cambios cuando está disponible.</mark> |

IMAP conserva carpetas e indicadores en servidor y facilita sincronización multidispositivo. POP3 recupera mensajes. SMTP envía correo.

## 2. Administración y seguridad del correo

### 2.1. Servidores y almacenamiento

| Producto | Función habitual |
| --- | --- |
| <mark>Postfix, Exim, Sendmail</mark> | <mark>Transferencia SMTP.</mark> |
| <mark>Dovecot</mark> | <mark>Acceso IMAP/POP3 y entrega local según configuración.</mark> |
| <mark>Microsoft Exchange</mark> | <mark>Plataforma integrada de correo y colaboración.</mark> |
| <mark>Zimbra, HCL Domino</mark> | <mark>Correo y colaboración.</mark> |
| <mark>Outlook, Thunderbird</mark> | <mark>Clientes de usuario.</mark> |

<mark>Mbox almacena varios mensajes en un archivo; Maildir utiliza archivos individuales y directorios. En Postfix, `/etc/postfix/main.cf` contiene parámetros generales y `master.cf` define servicios. Dovecot utiliza habitualmente `/etc/dovecot/`. Las rutas dependen de distribución.</mark>

<mark>Postfix: `smtp_helo_name` define nombre HELO/EHLO del cliente saliente; `smtpd_banner`, saludo 220 del servidor receptor; `myhostname`, nombre del sistema y valor predeterminado de `smtp_helo_name`.</mark>

| Operación | Ejemplo |
| --- | --- |
| Validar Postfix | `postfix check` |
| Mostrar configuración no predeterminada | `postconf -n` |
| Consultar cola | `postqueue -p` |
| Recargar configuración | `postfix reload` |
| Mostrar configuración Dovecot | `doveconf -n` |
| Consultar registros systemd | `journalctl -u postfix` |

Administración: alias, cuotas, certificados, colas, filtros y copias. Un open relay permite retransmisión no autorizada.

### 2.2. DNS aplicado al correo

Para entregar un mensaje, el <mark>servidor emisor consulta los registros MX del dominio destinatario</mark>. Prueba antes los de <mark>menor valor numérico</mark>. <mark>Si no existen registros MX, SMTP puede intentar la entrega usando las direcciones del propio dominio</mark>. Un MX nulo es distinto: el dominio declara expresamente que no acepta correo.

| Registro | Función |
| --- | --- |
| <mark>MX</mark> | <mark>Servidores receptores y preferencias.</mark> |
| <mark>A / AAAA</mark> | <mark>Direcciones IPv4 / IPv6.</mark> |
| <mark>PTR</mark> | <mark>Resolución inversa.</mark> |
| <mark>CNAME</mark> | <mark>Alias de nombre; el destino de MX no debe ser un alias.</mark> |
| <mark>TXT</mark> | <mark>Políticas SPF, claves DKIM y DMARC.</mark> |
| <mark>SRV</mark> | <mark>Descubrimiento de servicios compatibles.</mark> |
| TLSA | Asociación de certificados o claves para DANE. |
| CAA | Restricciones de emisión de certificados. |
| <mark>SOA</mark> | <mark>Información administrativa de la zona.</mark> |

### 2.3. Autenticación de dominios y protección

| Mecanismo | Función |
| --- | --- |
| <mark>SPF (Sender Policy Framework)</mark> | <mark>Comprueba si la IP emisora está autorizada para la identidad SMTP evaluada.</mark> |
| <mark>DKIM (DomainKeys Identified Mail)</mark> | <mark>Firma cabeceras seleccionadas y cuerpo; publica clave mediante DNS.</mark> |
| <mark>DMARC (Domain-based Message Authentication, Reporting and Conformance)</mark> | <mark>Exige alineación del dominio From con SPF o DKIM válidos y publica política.</mark> |
| <mark>ARC (Authenticated Received Chain)</mark> | <mark>Conserva resultados de autenticación a través de intermediarios mediante una cadena firmada.</mark> |
| <mark>DANE (DNS-based Authentication of Named Entities)</mark> | <mark>Usa TLSA protegido por DNSSEC para autenticar TLS.</mark> |
| <mark>MTA-STS</mark> | <mark>Publica una política de transporte SMTP con TLS y validación de certificados.</mark> |
| <mark>TLS-RPT</mark> | <mark>Informa de fallos de transporte TLS.</mark> |

<mark>DMARC exige SPF o DKIM válido y alineado, no ambos</mark>. <mark>Políticas: none, quarantine, reject</mark>. <mark>SPF puede fallar en reenvíos; DKIM si se modifica contenido firmado</mark>. <mark>ARC no garantiza confianza por sí solo</mark>.

TLS protege saltos de transporte; S/MIME y OpenPGP permiten firma y cifrado extremo a extremo. Antispam, antivirus y MFA complementan la protección.

## 3. Administración de contenedores

### 3.1. Fundamentos

<mark>Un <u>contenedor</u> es un entorno aislado que comparte el núcleo anfitrión compatible. Una VM utiliza un núcleo invitado independiente.</mark>

<mark>Linux: namespaces aíslan recursos; cgroups limitan y contabilizan recursos; capabilities dividen privilegios; seccomp restringe llamadas al sistema; SELinux y AppArmor aplican control obligatorio.</mark>

![Comparación de máquinas virtuales con sistemas invitados independientes y contenedores que comparten el núcleo anfitrión.](../../recursos/imagenes/vm-contenedores-capas.svg)

### 3.2. Imágenes, registros y estándares

<mark>Imagen: capas de solo lectura y metadatos. Contenedor: instancia de imagen, normalmente con capa escribible.</mark>

| Elemento | Función |
| --- | --- |
| <mark>Dockerfile</mark> | <mark>Receta de construcción.</mark> |
| <mark>Imagen</mark> | <mark>Artefacto distribuible.</mark> |
| <mark>Tag</mark> | <mark>Referencia modificable a una imagen.</mark> |
| <mark>Digest</mark> | <mark>Identificador criptográfico del contenido referenciado.</mark> |
| <mark>Registry</mark> | <mark>Servicio de almacenamiento y distribución de imágenes.</mark> |
| <mark>Repositorio</mark> | <mark>Colección de imágenes relacionadas dentro de un registro.</mark> |

OCI (Open Container Initiative): especificaciones de imagen, ejecución y distribución. CRI (Container Runtime Interface): interfaz Kubernetes. containerd y CRI-O implementan CRI; runc y crun son runtimes de bajo nivel OCI.

Docker Engine utiliza una arquitectura cliente-servidor; Podman permite ejecución sin daemon central obligatorio y modo rootless. LXC proporciona contenedores de sistema. Docker Hub, Harbor y registros compatibles con OCI distribuyen imágenes.

### 3.3. Dockerfile y construcción

| Instrucción | Función |
| --- | --- |
| <mark>`FROM`</mark> | <mark>Imagen base o scratch.</mark> |
| <mark>`RUN`</mark> | <mark>Ejecutar durante construcción.</mark> |
| <mark>`COPY`</mark> | <mark>Copiar desde contexto o etapa de construcción.</mark> |
| <mark>`ADD`</mark> | <mark>Copia con capacidades adicionales, como extracción de archivos locales tar.</mark> |
| <mark>`ARG`</mark> | <mark>Parámetro de construcción.</mark> |
| <mark>`ENV`</mark> | <mark>Variable de entorno persistente en la configuración de imagen.</mark> |
| <mark>`WORKDIR`</mark> | <mark>Directorio de trabajo.</mark> |
| <mark>`USER`</mark> | <mark>Usuario de ejecución.</mark> |
| <mark>`EXPOSE`</mark> | <mark>Documentar puerto; no lo publica.</mark> |
| <mark>`VOLUME`</mark> | <mark>Declarar punto de montaje.</mark> |
| <mark>`ENTRYPOINT`</mark> | <mark>Ejecutable de entrada, sustituible con opción explícita.</mark> |
| <mark>`CMD`</mark> | <mark>Comando o argumentos predeterminados.</mark> |

<mark>`docker build -t` construye una imagen y le asigna nombre/etiqueta. No todas las instrucciones generan capas de sistema de archivos. Las construcciones multietapa permiten separar construcción y ejecución.</mark>

### 3.4. Ciclo de vida y comandos

| Comando | Función |
| --- | --- |
| <mark>`docker build -t`</mark> | <mark>Construye y etiqueta imagen.</mark> |
| <mark>`docker info`, `docker version`</mark> | <mark>Información del entorno.</mark> |
| <mark>`docker pull`, `docker push`</mark> | <mark>Descargar y publicar imágenes.</mark> |
| <mark>`docker image ls`</mark> | <mark>Listar imágenes.</mark> |
| <mark>`docker create`</mark> | <mark>Crear sin iniciar.</mark> |
| <mark>`docker run`</mark> | <mark>Crear e iniciar.</mark> |
| <mark>`docker ps -a`</mark> | <mark>Listar contenedores, incluidos detenidos.</mark> |
| <mark>`docker start`, `docker stop`</mark> | <mark>Iniciar y detener.</mark> |
| `docker kill` | Enviar señal, SIGKILL por defecto. |
| `docker exec` | Ejecutar proceso adicional. |
| `docker attach` | Conectar flujos al proceso principal. |
| `docker logs`, `docker stats` | Registros y consumo de recursos. |
| `docker inspect` | Metadatos y configuración. |
| `docker rm`, `docker rmi` | Eliminar contenedor o imagen. |
| `docker commit` | Crear imagen desde cambios del contenedor. |
| `docker export` | Exportar sistema de archivos sin volúmenes. |
| `docker save`, `docker load` | Guardar y cargar imágenes con sus capas. |
| `docker import` | Crea imagen desde sistema de archivos exportado. |
| `docker volume ls`, `docker network ls` | Lista volúmenes y redes. |

<mark>Opciones: `-i` mantiene entrada abierta; `-t` asigna pseudoterminal; `-d` ejecuta en segundo plano; `--name` asigna nombre; `-p` publica puerto anfitrión:contenedor; `-v` y `--mount` montan almacenamiento.</mark>

### 3.5. Persistencia, redes y Compose

| Almacenamiento | Característica |
| --- | --- |
| <mark>Capa escribible</mark> | <mark>Asociada al ciclo de vida del contenedor.</mark> |
| <mark>Volumen</mark> | <mark>Almacenamiento gestionado por el motor.</mark> |
| <mark>Bind mount</mark> | <mark>Montaje de ruta del anfitrión.</mark> |
| <mark>tmpfs</mark> | <mark>Almacenamiento temporal en memoria, según plataforma.</mark> |

<mark>Redes: bridge (puente virtual), host (red anfitriona), none (sin conectividad ordinaria), overlay (conecta nodos compatibles).</mark>

<mark>Docker Compose define servicios, redes y volúmenes en YAML (`compose.yaml`); no equivale por sí solo a orquestación distribuida.</mark>

| Comando | Función |
| --- | --- |
| <mark>`docker compose up -d`</mark> | <mark>Crea e inicia servicios en segundo plano.</mark> |
| <mark>`docker compose ps`</mark> | <mark>Lista contenedores de la aplicación.</mark> |
| <mark>`docker compose logs`</mark> | <mark>Consulta registros.</mark> |
| <mark>`docker compose down`</mark> | <mark>Detiene y elimina contenedores y redes gestionadas según configuración.</mark> |

Las copias deben proteger volúmenes y configuración con consistencia de aplicación.

## 4. Orquestación de contenedores

### 4.1. Arquitectura Kubernetes

<mark>Kubernetes mantiene el estado deseado de cargas distribuidas. Un clúster contiene plano de control y nodos de ejecución.</mark>

**Componentes de un clúster Kubernetes**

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
    A["Plano de control"] --> B["API server"]
    B --- C[("etcd")]
    D["Scheduler"] --> B
    E["Controllers"] --> B
    B <--> F["Kubelet del nodo"]
    F --> G["Runtime CRI"]
    G --> H["Pods"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,D,E,F,G categoria;
    class C,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Componente | Función |
| --- | --- |
| <mark>kube-apiserver</mark> | <mark>Interfaz central de la API.</mark> |
| <mark>etcd</mark> | <mark>Almacenamiento del estado del clúster.</mark> |
| <mark>kube-scheduler</mark> | <mark>Selección de nodos para Pods pendientes.</mark> |
| <mark>kube-controller-manager</mark> | <mark>Bucles de reconciliación.</mark> |
| <mark>kubelet</mark> | <mark>Gestión de Pods asignados al nodo.</mark> |
| <mark>Runtime</mark> | <mark>Ejecución de contenedores mediante CRI.</mark> |
| <mark>kube-proxy</mark> | <mark>Implementación de conectividad de Services cuando se utiliza.</mark> |
| <mark>CNI (Container Network Interface)</mark> | <mark>Integración de red de contenedores.</mark> |
| <mark>CSI (Container Storage Interface)</mark> | <mark>Integración de almacenamiento.</mark> |

### 4.2. Objetos y controladores

| Objeto | Función |
| --- | --- |
| <mark>Pod</mark> | <mark>Unidad mínima desplegable; comparte red y volúmenes definidos.</mark> |
| <mark>ReplicaSet</mark> | <mark>Mantiene número de réplicas.</mark> |
| <mark>Deployment</mark> | <mark>Gestiona ReplicaSets y actualizaciones declarativas.</mark> |
| <mark>StatefulSet</mark> | <mark>Identidades y almacenamiento estable para cargas con estado.</mark> |
| <mark>DaemonSet</mark> | <mark>Ejecuta Pods en nodos seleccionados.</mark> |
| <mark>Job / CronJob</mark> | <mark>Trabajos finitos o programados.</mark> |
| <mark>Namespace</mark> | <mark>Ámbito lógico de recursos, no aislamiento completo de seguridad.</mark> |
| <mark>ConfigMap / Secret</mark> | <mark>Configuración y datos sensibles; Secret no implica cifrado en reposo.</mark> |
| <mark>PV (PersistentVolume) / PVC (PersistentVolumeClaim)</mark> | <mark>Recursos de almacenamiento persistente y solicitudes.</mark> |
| <mark>StorageClass</mark> | <mark>Clase y aprovisionamiento de almacenamiento.</mark> |

<mark>ReplicationController es histórico; Deployment y ReplicaSet se utilizan para cargas sin estado. Los Pods se recrean, no se migran en vivo.</mark>

<mark>Service admite TCP (predeterminado), UDP y SCTP cuando existe soporte; campo `spec.ports[].protocol`. HTTP y HTTPS son protocolos de aplicación.</mark>

### 4.3. Acceso y escalado

| Recurso | Función |
| --- | --- |
| <mark>Service</mark> | <mark>Punto de acceso estable a un conjunto de destinos, normalmente Pods.</mark> |
| <mark>ClusterIP</mark> | <mark>Service predeterminado, acceso interno estable.</mark> |
| <mark>NodePort</mark> | <mark>Publicación en puertos de nodos.</mark> |
| <mark>LoadBalancer</mark> | <mark>Integración con balanceador externo cuando existe soporte.</mark> |
| <mark>ExternalName</mark> | <mark>Alias DNS hacia nombre externo.</mark> |
| <mark>Ingress</mark> | <mark>Reglas de acceso HTTP/HTTPS mediante controlador.</mark> |
| <mark>Gateway API</mark> | <mark>Modelo extensible de encaminamiento mediante recursos y controladores.</mark> |
| <mark>HorizontalPodAutoscaler (HPA)</mark> | <mark>Escalado horizontal según métricas.</mark> |
| <mark>NetworkPolicy</mark> | <mark>Restricciones de tráfico con plugin compatible.</mark> |

| Sonda | Función |
| --- | --- |
| <mark>`startupProbe`</mark> | <mark>Comprueba arranque; suspende las otras sondas hasta éxito.</mark> |
| <mark>`readinessProbe`</mark> | <mark>Determina si recibe tráfico; un fallo no implica reinicio.</mark> |
| <mark>`livenessProbe`</mark> | <mark>Comprueba vitalidad; fallos repetidos pueden causar reinicio.</mark> |

<mark>Requests: intervienen en planificación</mark>; <mark>limits: restringen recursos</mark>. En un Deployment con actualización gradual, <mark>`maxSurge` limita los Pods adicionales</mark> y <mark>`maxUnavailable` limita los que pueden faltar</mark> respecto a las réplicas deseadas. <mark>Helm empaqueta aplicaciones en charts</mark>; Docker Swarm es otra alternativa.

### 4.4. Comandos de administración

<mark>Los manifiestos YAML declaran recursos mediante `apiVersion`, `kind`, `metadata` y normalmente `spec`.</mark>

| Comando | Función |
| --- | --- |
| <mark>`kubectl apply -f`</mark> | <mark>Aplica manifiesto declarativo.</mark> |
| <mark>`kubectl create`</mark> | <mark>Crea recurso.</mark> |
| <mark>`kubectl run`</mark> | <mark>Crea Pod.</mark> |
| <mark>`kubectl get nodes` / `kubectl get pods`</mark> | <mark>Lista nodos / Pods.</mark> |
| <mark>`kubectl get services`</mark> | <mark>Lista Services.</mark> |
| <mark>`kubectl describe`</mark> | <mark>Información detallada y eventos.</mark> |
| <mark>`kubectl logs`</mark> | <mark>Registros de contenedores.</mark> |
| <mark>`kubectl exec`</mark> | <mark>Ejecuta comandos en contenedor.</mark> |
| `kubectl rollout status` | Estado de actualización. |
| `kubectl rollout undo` | Revierte actualización compatible. |
| `kubectl scale` | Modifica número de réplicas. |
| `kubectl delete` | Elimina recursos. |
| `-n` / `-o yaml` | Selecciona namespace / formato de salida. |
| `helm install` / `helm upgrade` | Instala / actualiza release. |

Seguridad: RBAC, cuentas de servicio, políticas de admisión, protección de secretos, imágenes verificadas y copias de etcd.

## 5. Administración de microservicios

### 5.1. Arquitectura y diseño

<mark>Los <u>microservicios</u> se despliegan independientemente y se organizan por capacidades de negocio. DDD (Domain-Driven Design) utiliza bounded context para delimitar el significado coherente de un modelo.</mark>

| Monolito modular | Microservicios |
| --- | --- |
| <mark>Despliegue conjunto.</mark> | <mark>Despliegues independientes.</mark> |
| <mark>Comunicación interna directa.</mark> | <mark>Comunicación distribuida.</mark> |
| <mark>Transacciones locales más sencillas.</mark> | <mark>Coordinación y consistencia distribuidas.</mark> |
| <mark>Menor complejidad operativa inicial.</mark> | <mark>Escalado selectivo y mayor complejidad operativa.</mark> |

Cada servicio controla datos y contratos; no exige una base física exclusiva.

### 5.2. Comunicación y descubrimiento

| Tecnología | Característica |
| --- | --- |
| <mark>REST</mark> | <mark>Interfaz basada en recursos y semántica HTTP.</mark> |
| <mark>gRPC</mark> | <mark>RPC habitualmente sobre HTTP/2 y Protocol Buffers.</mark> |
| <mark>SOAP</mark> | <mark>Mensajes XML y contratos de servicios.</mark> |
| <mark>GraphQL</mark> | <mark>Consultas y mutaciones según esquema.</mark> |
| <mark>Mensajería</mark> | <mark>Colas y publicación/suscripción.</mark> |
| <mark>Eventos</mark> | <mark>Notificación de hechos ocurridos.</mark> |

<mark>Comunicación síncrona: respuesta inmediata y dependencia temporal. Asíncrona: desacoplamiento de productores y consumidores. Kafka, RabbitMQ, ActiveMQ y Pub/Sub son tecnologías de mensajería.</mark>

Descubrimiento: DNS, Eureka u orquestador. API Gateway centraliza acceso externo y encaminamiento. Service mesh gestiona comunicación entre servicios, con plano de control y de datos.

Istio y Linkerd: service mesh. Envoy: proxy. Netflix OSS histórico: Eureka (descubrimiento), Zuul (gateway), Hystrix (resiliencia), Ribbon (balanceo cliente).

### 5.3. Datos y transacciones distribuidas

| Patrón | Función |
| --- | --- |
| <mark>CQRS (Command Query Responsibility Segregation)</mark> | <mark>Separa modelos de escritura y consulta.</mark> |
| <mark>Event Sourcing</mark> | <mark>Conserva eventos como fuente del estado.</mark> |
| <mark>2PC (Two-Phase Commit)</mark> | <mark>Protocolo de confirmación distribuida en fases de preparación y confirmación.</mark> |
| <mark>[Saga](../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia)</mark> | <mark>Permite compensar efectos de operaciones locales que ya se confirmaron.</mark> |
| <mark>Transactional outbox</mark> | <mark>Registra cambios y eventos pendientes en una transacción local.</mark> |

<mark>CQRS puede utilizarse sin Event Sourcing</mark>. <mark>2PC coordina la confirmación conjunta de una transacción distribuida</mark>. Al operar una <mark>saga conviene registrar los pasos confirmados y el resultado de cada compensación</mark> para poder investigar los fallos sin confundir los estados intermedios con el estado final.

Orquestación: coordinador central; coreografía: coordinación por eventos.

### 5.4. Resiliencia y escalabilidad

| Patrón | Función |
| --- | --- |
| <mark>Timeout</mark> | <mark>Limitar espera de una operación.</mark> |
| <mark>Retry</mark> | <mark>Reintentar fallos temporales con un límite de intentos y esperas entre ellos (backoff). El jitter introduce una variación aleatoria para evitar reintentos simultáneos.</mark> |
| <mark>Circuit breaker</mark> | <mark>Interrumpir llamadas ante fallos repetidos.</mark> |
| <mark>[Bulkhead](../bloque-03-desarrollo-de-sistemas/tema-06.md#44-resiliencia-y-consistencia)</mark> | <mark>Separar recursos para que la saturación de un servicio no agote los de otro.</mark> |
| <mark>Rate limiting</mark> | <mark>Limitar frecuencia de peticiones.</mark> |
| <mark>Idempotencia</mark> | <mark>Repetir una operación sin alterar su efecto previsto.</mark> |

<mark>Escalado vertical: más recursos por instancia; horizontal: más instancias. Circuit breaker: closed (permite), open (interrumpe), half-open (prueba recuperación).</mark>

### 5.5. Despliegue, observabilidad y seguridad

<mark>CI/CD e IaC automatizan despliegues. Un rolling update sustituye instancias gradualmente y un canary expone la versión nueva a una parte del tráfico.</mark> En blue-green se conmuta entre dos entornos completos. Si el entorno anterior sigue operativo y los datos son compatibles, se puede revertir el despliegue redirigiendo el tráfico hacia ese entorno.

| Señal | Herramientas y función |
| --- | --- |
| <mark>Métricas</mark> | <mark>Prometheus: series temporales y PromQL.</mark> |
| <mark>Logs</mark> | <mark>Elasticsearch u otros sistemas de agregación.</mark> |
| <mark>Trazas</mark> | <mark>Jaeger: seguimiento distribuido.</mark> |
| <mark>Telemetría</mark> | <mark>OpenTelemetry: instrumentación, recopilación y exportación de métricas, logs y trazas.</mark> |
| <mark>Visualización</mark> | <mark>Grafana, Kiali según plataforma.</mark> |

SLI (Service Level Indicator): indicador; SLO (Service Level Objective): objetivo; SLA (Service Level Agreement): acuerdo.

Seguridad: identidad, mínimo privilegio, TLS mutuo y secretos. OAuth 2.0: autorización; OpenID Connect: autenticación; JWT: formato de token. Keycloak: identidades. Plataformas y frameworks: Spring Boot, Quarkus, Micronaut, Jakarta EE/MicroProfile, ASP.NET Core y Flask. Node.js es un entorno de ejecución de JavaScript.

## 6. Cloud Computing

### 6.1. Características esenciales

La <mark><u>computación en la nube</u> permite acceso bajo demanda a recursos compartidos configurables</mark>. <mark>NIST SP 800-145 define cinco características esenciales: autoservicio bajo demanda, acceso amplio por red, agrupación de recursos, elasticidad rápida y servicio medido</mark>. <mark>Elasticidad adapta capacidad a demanda; escalabilidad permite aumentarla</mark>.

### 6.2. Modelos de servicio

| Modelo | Responsabilidad principal del consumidor |
| --- | --- |
| <mark>IaaS (Infrastructure as a Service)</mark> | <mark>SO invitado, aplicaciones, datos y configuración de recursos.</mark> |
| <mark>PaaS (Platform as a Service)</mark> | <mark>Aplicaciones, datos y configuración de plataforma permitida.</mark> |
| <mark>SaaS (Software as a Service)</mark> | <mark>Uso, datos, identidades y configuración disponible de la aplicación.</mark> |
| <mark>CaaS (Containers as a Service)</mark> | <mark>Imágenes, cargas y configuración de contenedores.</mark> |
| <mark>FaaS (Function as a Service)</mark> | <mark>Código de funciones, eventos y permisos.</mark> |

<mark>Los tres modelos principales de NIST son IaaS, PaaS y SaaS. Serverless abstrae administración de servidores; no elimina su existencia. KaaS: Kubernetes gestionado.</mark>

![Capas de gestión de una instalación local, IaaS, PaaS y SaaS, indicando cliente o proveedor en cada capa.](../../recursos/imagenes/cloud-responsabilidades.svg)

### 6.3. Nubes privadas, públicas e híbridas

Según los modelos de despliegue definidos en <mark>NIST SP 800-145</mark>, la infraestructura en la nube se clasifica en <mark>cuatro tipos según quién accede a ella, dónde se aloja y cómo se gestiona</mark>.

| Modelo de despliegue | Titularidad y acceso | Ubicación y gestión habitual |
| --- | --- | --- |
| <mark>Nube pública</mark> | <mark>Uso abierto al público general o a múltiples organizaciones (multitenant).</mark> | <mark>Alojada y operada fuera de la organización por un proveedor externo.</mark> |
| <mark>Nube privada</mark> | <mark>Uso exclusivo de una única organización.</mark> | <mark>Local (on-premises) o alojada y gestionada por un tercero en infraestructura dedicada.</mark> |
| <mark>Nube comunitaria</mark> | <mark>Uso compartido por organizaciones con requisitos, misión o cumplimiento comunes.</mark> | <mark>Gestionada por una o varias organizaciones de la comunidad o por un tercero.</mark> |
| <mark>Nube híbrida</mark> | <mark>Dos o más nubes diferenciadas (privada, comunitaria o pública) integradas.</mark> | <mark>Conectadas mediante tecnología que permite portabilidad de datos y aplicaciones.</mark> |

La **nube pública** reduce la inversión inicial y aporta elasticidad rápida bajo pago por uso al delegar el mantenimiento físico en el proveedor, a cambio de menor control sobre la infraestructura subyacente y mayor exposición a dependencia de proveedor. La **nube privada** prioriza el control, el aislamiento, la personalización y el cumplimiento normativo estricto, pero exige mayor inversión y capacidad operativa propia (por ejemplo, plataformas como OpenStack).

La **nube híbrida** combina ambos enfoques conservando la identidad propia de cada entorno: permite mantener datos sensibles o cargas estables en nube privada y desbordar picos de demanda hacia nube pública (*cloud bursting*). La **nube comunitaria** resulta habitual en el sector público cuando varios organismos comparten requisitos de seguridad o normativa, como la Nube SARA en la Administración General del Estado. Por su parte, **multicloud** implica utilizar servicios de varios proveedores de nube pública simultáneamente, lo cual no equivale por sí solo a una nube híbrida si no existe integración y portabilidad entre entornos.

### 6.4. Plataformas y servicios

<mark>Amazon Web Services (AWS), Microsoft Azure y Google Cloud Platform (GCP) ofrecen infraestructura y plataformas gestionadas.</mark>

**Cómputo y almacenamiento**

| Función | AWS | Azure | Google Cloud |
| --- | --- | --- | --- |
| <mark>Máquinas virtuales</mark> | <mark>Amazon EC2</mark> | <mark>Azure Virtual Machines</mark> | <mark>Compute Engine</mark> |
| <mark>Objetos</mark> | <mark>Amazon S3</mark> | <mark>Azure Blob Storage</mark> | <mark>Cloud Storage</mark> |
| <mark>Bloques</mark> | <mark>Amazon EBS</mark> | <mark>Azure Managed Disks</mark> | <mark>Persistent Disk</mark> |
| <mark>Archivos</mark> | <mark>Amazon EFS</mark> | <mark>Azure Files</mark> | <mark>Filestore</mark> |
| <mark>Aplicaciones PaaS</mark> | <mark>AWS Elastic Beanstalk</mark> | <mark>Azure App Service</mark> | <mark>App Engine</mark> |
| <mark>Kubernetes gestionado</mark> | <mark>Amazon EKS</mark> | <mark>Azure AKS</mark> | <mark>Google GKE</mark> |
| <mark>Funciones serverless</mark> | <mark>AWS Lambda</mark> | <mark>Azure Functions</mark> | <mark>Cloud Run functions</mark> |

EC2 significa Elastic Compute Cloud; S3, Simple Storage Service; EBS, Elastic Block Store; EKS, Elastic Kubernetes Service; AKS, Azure Kubernetes Service; y GKE, Google Kubernetes Engine. Cloud Run functions es la denominación de las funciones anteriormente conocidas como Cloud Functions.

**Datos, redes y administración**

| Función | AWS | Azure | Google Cloud |
| --- | --- | --- | --- |
| Bases relacionales | Amazon RDS | Azure SQL Database | Cloud SQL |
| Bases NoSQL | Amazon DynamoDB | Azure Cosmos DB | Firestore |
| Almacén analítico | Amazon Redshift | Azure Synapse Analytics | BigQuery |
| Mensajería | Amazon SQS / SNS | Azure Service Bus | Pub/Sub |
| Red virtual | Amazon VPC | Azure VNet | VPC |
| DNS | Amazon Route 53 | Azure DNS | Cloud DNS |
| Identidad y permisos | AWS IAM | Microsoft Entra ID y Azure RBAC | Cloud IAM |
| Claves criptográficas | AWS KMS | Azure Key Vault | Cloud KMS |
| Monitorización | Amazon CloudWatch | Azure Monitor | Cloud Monitoring |
| Aprendizaje automático | Amazon SageMaker AI | Azure Machine Learning | Vertex AI |

VM: IaaS; aplicaciones y bases gestionadas: PaaS habitual. Entra ID (antes Azure Active Directory): identidad; Azure RBAC: permisos sobre recursos. CLI: AWS CLI (`aws`), Azure CLI (`az`), Google Cloud CLI (`gcloud`).

| Componente OpenStack | Función |
| --- | --- |
| <mark>Nova</mark> | <mark>Cómputo.</mark> |
| <mark>Neutron</mark> | <mark>Redes.</mark> |
| <mark>Cinder</mark> | <mark>Bloques.</mark> |
| <mark>Swift</mark> | <mark>Objetos.</mark> |
| <mark>Glance</mark> | <mark>Imágenes.</mark> |
| <mark>Keystone</mark> | <mark>Identidad.</mark> |
| <mark>Horizon</mark> | <mark>Interfaz web.</mark> |

OpenShift: plataforma basada en Kubernetes. Cloud Foundry y Heroku: plataformas de aplicaciones. Nube SARA: infraestructura compartida en la AGE según catálogo institucional.

### 6.5. Administración y seguridad cloud

| Área | Controles |
| --- | --- |
| <mark>IAM (Identity and Access Management)</mark> | <mark>Identidades, roles, permisos y autenticación multifactor.</mark> |
| <mark>Red</mark> | <mark>Redes virtuales, subredes, reglas y puntos de acceso privados.</mark> |
| <mark>Datos</mark> | <mark>Cifrado, gestión de claves, copias y clasificación.</mark> |
| <mark>Disponibilidad</mark> | <mark>Zonas, regiones, balanceo y recuperación.</mark> |
| <mark>Operación</mark> | <mark>Inventario, métricas, registros, alertas e infraestructura como código (IaC).</mark> |
| <mark>Costes</mark> | <mark>Etiquetas, presupuestos, cuotas y dimensionamiento.</mark> |

<mark>Región: ámbito geográfico; zona de disponibilidad: separación de fallos según proveedor</mark>. <mark>FinOps: gestión económica y técnica del consumo</mark>. Considerar dependencia de proveedor, portabilidad, residencia de datos y ENS. <mark>La redundancia no sustituye backup</mark>.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [RFC 5321: SMTP](https://www.rfc-editor.org/rfc/rfc5321).
- [RFC 5322: formato de mensajes](https://www.rfc-editor.org/rfc/rfc5322).
- [RFC 2045: MIME](https://www.rfc-editor.org/rfc/rfc2045).
- [RFC 1939: POP3](https://www.rfc-editor.org/rfc/rfc1939).
- [RFC 9051: IMAP4rev2](https://www.rfc-editor.org/rfc/rfc9051).
- [RFC 8314: TLS para acceso y envío de correo](https://www.rfc-editor.org/rfc/rfc8314).
- [RFC 7208: SPF](https://www.rfc-editor.org/rfc/rfc7208).
- [RFC 6376: DKIM](https://www.rfc-editor.org/rfc/rfc6376).
- [RFC 9989: DMARC](https://www.rfc-editor.org/rfc/rfc9989).
- [RFC 8617: ARC](https://www.rfc-editor.org/rfc/rfc8617).
- [RFC 7672: DANE SMTP](https://www.rfc-editor.org/rfc/rfc7672).
- [Postfix: documentación](https://www.postfix.org/documentation.html).
- [Dovecot: documentación](https://doc.dovecot.org/).
- [Docker: documentación](https://docs.docker.com/).
- [OCI: especificaciones](https://opencontainers.org/).
- [Kubernetes: documentación](https://kubernetes.io/docs/).
- [Istio: documentación](https://istio.io/latest/docs/).
- [OpenTelemetry: documentación](https://opentelemetry.io/docs/).
- [NIST SP 800-145: definición de cloud computing](https://csrc.nist.gov/pubs/sp/800/145/final).
- [OpenStack: documentación](https://docs.openstack.org/).
- [AWS: documentación](https://docs.aws.amazon.com/).
- [Microsoft Azure: documentación](https://learn.microsoft.com/azure/).
- [Google Cloud: documentación](https://cloud.google.com/docs).
- [Postfix: parámetros de configuración](https://www.postfix.org/postconf.5.html).
- [Kubernetes: protocolos admitidos por Services](https://kubernetes.io/docs/reference/networking/service-protocols/).
- [Microsoft Learn: Exchange ActiveSync](https://learn.microsoft.com/exchange/clients-and-mobile-in-exchange-online/exchange-activesync/exchange-activesync).
- [IANA: registro de nombres de servicio y puertos](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml).
- [RFC 2645 — On-Demand Mail Relay](https://www.rfc-editor.org/rfc/rfc2645).
- [RFC 2142 — Mailbox Names for Common Services, Roles and Functions](https://www.rfc-editor.org/rfc/rfc2142).
- [Google Cloud: comparación de servicios de AWS, Azure y Google Cloud](https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison?hl=es).
- [Microsoft Learn: comparación de servicios de AWS y Azure](https://learn.microsoft.com/en-us/azure/architecture/aws-professional/).
- [AWS: servicios incluidos en Cloud Practitioner](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/clf-02-in-scope-services.html).
