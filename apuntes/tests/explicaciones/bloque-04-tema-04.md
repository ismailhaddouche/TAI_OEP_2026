# Anexo explicativo de tests · IV.4. Administración de redes de área local. Gestión de usuarios. Gestión de dispositivos. Monitorización y control de tráfico.

[Cuestionario y solucionario](../bloque-04-tema-04.md)

## Pregunta 1 · C

El catálogo global permite buscar objetos de todo el bosque. Conserva una réplica completa de su dominio y una réplica parcial de atributos de los demás dominios. [Microsoft Learn, catálogo global](https://learn.microsoft.com/en-us/windows/win32/ad/global-catalog) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 2 · C

PDC Emulator interviene en la sincronización de hora del dominio y da tratamiento preferente a cambios de contraseña. También cumple funciones históricas de compatibilidad. [Microsoft Learn, roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 3 · D

El ámbito `one` de una búsqueda LDAP devuelve solo los hijos inmediatos de la entrada base. Los niveles inferiores quedan fuera de ese ámbito. [RFC 4511](https://www.rfc-editor.org/rfc/rfc4511.html) · [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 4 · C

DSCP ocupa seis bits del campo de servicios diferenciados de la cabecera IP. Los dos bits restantes se utilizan para ECN. [RFC 2474](https://www.rfc-editor.org/rfc/rfc2474.html) · [Bloque IV, tema 4, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#62-calidad-de-servicio).

## Pregunta 5 · D

Un registro SRV publica destinos para un servicio y protocolo. Incluye prioridad, peso, puerto y nombre del servidor. [RFC 2782](https://www.rfc-editor.org/rfc/rfc2782.html) · [Bloque IV, tema 4, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#22-dns) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 6 · A

Nagios Remote Plugin Executor (NRPE) permite solicitar comprobaciones predefinidas a un equipo remoto gestionado y recoger sus resultados. [Nagios, documentación de NRPE](https://github.com/NagiosEnterprises/nrpe) · [Bloque IV, tema 4, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#54-plataformas-de-supervisión).

## Pregunta 7 · A

La operación Bind permite al cliente establecer su identidad de autenticación en la sesión LDAP. El servidor aplica a esa identidad sus reglas de acceso. [RFC 4511](https://www.rfc-editor.org/rfc/rfc4511.html) · [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 8 · C

RFC 2578 define SMIv2, el lenguaje con el que se describe la información de gestión. Incluye `OBJECT-TYPE` para especificar objetos de una MIB. [RFC 2578](https://www.rfc-editor.org/rfc/rfc2578.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 9 · D

AXFR transmite el contenido completo de una zona DNS entre servidores autorizados. Es apropiada cuando el receptor necesita una copia completa. [RFC 5936](https://www.rfc-editor.org/rfc/rfc5936.html) · [Bloque IV, tema 4, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#22-dns).

## Pregunta 10 · C

`repadmin /replsummary` resume el estado de replicación de los controladores de dominio. Permite detectar participantes con retrasos o errores. [Microsoft Learn, Repadmin /replsummary](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc835092%28v%3Dws.11%29) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services) · [Bloque IV, tema 4, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#71-herramientas-de-administración).

## Pregunta 11 · B

Directory Information Tree (DIT) es el árbol jerárquico de entradas del directorio. La posición de cada entrada forma parte de su nombre distinguido. [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 12 · C

`ip route get` consulta la ruta que el núcleo seleccionaría para el destino indicado. La salida puede mostrar la interfaz, el siguiente salto y la dirección de origen elegida. [Manual de ip route](https://man7.org/linux/man-pages/man8/ip-route.8.html) · [Bloque IV, tema 4, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#13-configuración-ip-de-los-equipos) · [Bloque IV, tema 4, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#71-herramientas-de-administración).

## Pregunta 13 · B

`snmpbulkwalk` recorre una rama de la MIB mediante solicitudes GETBULK. Cada solicitud puede recibir varias entradas sucesivas. [Net-SNMP, documentación](https://www.net-snmp.org/docs/) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 14 · D

UDP 162 es el puerto habitual en el que escucha el receptor de notificaciones SNMP. Por ese canal puede recibir Trap o Inform. [RFC 3417](https://www.rfc-editor.org/rfc/rfc3417.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 15 · D

NETCONF está definido en RFC 6241. Usa operaciones estructuradas para consultar y modificar configuraciones de dispositivos. [RFC 6241](https://www.rfc-editor.org/rfc/rfc6241.html) · [Bloque IV, tema 4, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#42-interfaces-de-administración).

## Pregunta 16 · B

Una política de contraseña granular se puede asignar directamente a objetos de usuario y a grupos globales de seguridad del dominio. [Microsoft Learn, políticas de contraseña granulares](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 17 · C

GETBULK permite solicitar varios sucesores en el orden lexicográfico de los OID. Reduce el número de peticiones al recorrer tablas o ramas de una MIB. [RFC 3416](https://www.rfc-editor.org/rfc/rfc3416.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 18 · D

`msDS-ResultantPSO` es un atributo calculado que identifica el objeto de política granular resultante para un usuario de AD DS. [Microsoft, cálculo de msDS-ResultantPSO](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/ad735d45-ba6a-42fc-a41c-e91ced8e72d9) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 19 · D

AGDLP incorpora las cuentas a grupos globales y estos a grupos locales de dominio. Los permisos se asignan a esos grupos locales de dominio. [Microsoft Learn, grupos de seguridad de Active Directory](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/active-directory-security-groups) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 20 · D

El sufijo `.0` identifica la instancia única de un objeto escalar una vez añadido a su OID. Las instancias de una tabla se identifican mediante sus índices. [RFC 2578](https://www.rfc-editor.org/rfc/rfc2578.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 21 · D

La opción 3 de DHCPv4 proporciona una lista de routers para la subred del cliente. El equipo puede utilizar esa información para configurar su salida hacia otras redes. [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html) · [Bloque IV, tema 4, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#21-dhcp).

## Pregunta 22 · A

En 802.1X, el suplicante solicita acceso, el autenticador controla el puerto y el servidor de autenticación participa en la decisión de acceso. [IEEE 802.1, control de acceso basado en puerto](https://1.ieee802.org/security/802-1x/) · [Bloque IV, tema 4, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#35-control-de-acceso-a-la-red).

## Pregunta 23 · D

En `ldapsearch`, `-ZZ` exige que la operación StartTLS tenga éxito. Si la negociación falla, la utilidad no prosigue con la consulta. [OpenLDAP, manual de ldapsearch](https://www.openldap.org/software/man.cgi?query=ldapsearch) · [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 24 · C

LDAPv3 codifica sus mensajes con las reglas básicas BER de ASN.1, sujetas a las restricciones que indica el protocolo. [RFC 4511](https://www.rfc-editor.org/rfc/rfc4511.html) · [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 25 · C

El agente SNMP recibe normalmente peticiones del gestor en UDP 161. [RFC 3417](https://www.rfc-editor.org/rfc/rfc3417.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 26 · C

El grupo Alarm de RMON1 toma muestras de una variable y comprueba su cruce de umbrales configurados. Puede desencadenar un evento cuando se cumplen las condiciones. [RFC 2819](https://www.rfc-editor.org/rfc/rfc2819.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 27 · A

Dynamic ARP Inspection comprueba mensajes ARP frente a asociaciones de direcciones consideradas fiables, como la tabla creada por DHCP snooping. [Cisco, Dynamic ARP Inspection](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/fhs-sisf/fhs-and-sisf-configuration-guide/dynamic-arp-inspection.html) · [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches).

## Pregunta 28 · C

`Get-ADUser` recupera objetos de usuario. Para conocer la directiva de contraseña granular resultante se usa `Get-ADUserResultantPasswordPolicy`. [Microsoft Learn, Get-ADUser](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser) · [Bloque IV, tema 4, § 3.2.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#322-grupos-y-políticas).

## Pregunta 29 · A

RFC 3826 define para USM un protocolo de privacidad basado en AES con clave de 128 bits en modo CFB. [RFC 3826](https://www.rfc-editor.org/rfc/rfc3826.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 30 · C

Un RODC mantiene una copia de solo lectura de los datos del directorio. Los cambios se realizan en controladores de dominio escribibles. [Microsoft Learn, instalación de un RODC](https://learn.microsoft.com/en-us/windows/win32/ad/rodc-and-active-directory-schema) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 31 · B

SNMPv2 incorporó GETBULK y Counter64. La variante SNMPv2c conserva el modelo de comunidades para la administración de mensajes. [RFC 1901](https://www.rfc-editor.org/rfc/rfc1901.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 32 · C

Emergency corresponde a la severidad 0 de syslog. Es el nivel más alto de alarma de la escala. [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424.html) · [Bloque IV, tema 4, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#53-registros-y-telemetría).

## Pregunta 33 · C

El policing compara el tráfico con la tasa permitida y aplica al exceso acciones como descarte o remarcado. [Cisco, policing y shaping](https://www.cisco.com/c/en/us/support/docs/quality-of-service-qos/qos-policing/19645-policevsshape.html) · [Bloque IV, tema 4, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#62-calidad-de-servicio).

## Pregunta 34 · B

Cada bosque tiene dos roles FSMO de alcance forestal. Cada dominio tiene otros tres roles con alcance limitado a ese dominio. [Microsoft Learn, roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 35 · D

IPAM significa gestión de direcciones IP. Centraliza el inventario y la administración de rangos, asignaciones y uso del espacio de direcciones. [Microsoft Learn, IP Address Management](https://learn.microsoft.com/en-us/windows-server/networking/technologies/ipam/ipam-top) · [Bloque IV, tema 4, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#11-funciones-de-administración) · [Bloque IV, tema 4, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#21-dhcp).

## Pregunta 36 · A

El jitter mide la variabilidad del retardo entre paquetes. Dos flujos pueden tener el mismo retardo medio y una variación muy distinta. [RFC 3393](https://www.rfc-editor.org/rfc/rfc3393.html) · [Bloque IV, tema 4, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#51-indicadores-y-métodos) · [Bloque IV, tema 4, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#62-calidad-de-servicio).

## Pregunta 37 · A

El orden LSDOU procesa primero la directiva local, seguida de las de sitio, dominio y unidad organizativa. En condiciones ordinarias, la última directiva aplicable prevalece en caso de conflicto. [Bloque IV, tema 4, § 3.2.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#322-grupos-y-políticas).

## Pregunta 38 · B

Schema Master controla las modificaciones del esquema común de Active Directory. Existe un titular de ese rol por bosque. [Microsoft Learn, roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 39 · C

AgentX define cómo un agente SNMP principal se comunica con subagentes a los que delega partes de la instrumentación de la MIB. [RFC 2741](https://www.rfc-editor.org/rfc/rfc2741.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 40 · B

PAM organiza la autenticación, las comprobaciones de cuenta y la gestión de sesiones en módulos configurables para las aplicaciones compatibles. [Linux-PAM, documentación](https://linux-pam.org/Linux-PAM-html/) · [Bloque IV, tema 4, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#33-gestión-de-identidades-en-linux).

## Pregunta 41 · D

El shaping regula la tasa de salida reteniendo temporalmente paquetes en una cola. La salida se espacia de acuerdo con la tasa configurada. [Cisco, policing y shaping](https://www.cisco.com/c/en/us/support/docs/quality-of-service-qos/qos-policing/19645-policevsshape.html) · [Bloque IV, tema 4, § 6.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#62-calidad-de-servicio).

## Pregunta 42 · D

El registro SOA guarda los datos administrativos de la zona, incluido su número de serie. Las réplicas lo consultan para determinar si deben actualizarse. [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html) · [Bloque IV, tema 4, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#22-dns).

## Pregunta 43 · B

La opción `-nn` de `tcpdump` presenta las direcciones y los puertos en forma numérica, evitando su conversión en nombres durante la visualización. [Manual de tcpdump](https://www.tcpdump.org/manpages/tcpdump.1.html) · [Bloque IV, tema 4, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#61-captura-y-diagnóstico).

## Pregunta 44 · A

El bosque agrupa dominios de AD DS que comparten un esquema y una configuración. Es la frontera de seguridad del directorio. [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 45 · B

Asterisk es una plataforma para construir una centralita telefónica IP y prestar funciones como extensiones, llamadas y buzón de voz. [Proyecto Asterisk, documentación](https://docs.asterisk.org/) · [Bloque IV, tema 4, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#23-otros-servicios-de-infraestructura).

## Pregunta 46 · A

TimeTicks representa intervalos en centésimas de segundo. El objeto que lo utiliza determina entre qué instantes se mide el tiempo. [RFC 2578](https://www.rfc-editor.org/rfc/rfc2578.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 47 · C

User-based Security Model (USM) define los mecanismos de autenticación y privacidad de SNMPv3 basados en usuarios. [RFC 3414](https://www.rfc-editor.org/rfc/rfc3414.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 48 · A

`show etherchannel summary` muestra los canales lógicos, su estado y los puertos miembros. Las demás consultas muestran enlaces troncales, STP o aprendizaje de direcciones MAC. [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches).

## Pregunta 49 · D

View-based Access Control Model (VACM) determina qué partes de la MIB puede consultar o modificar cada identidad en un contexto dado. [RFC 3415](https://www.rfc-editor.org/rfc/rfc3415.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 50 · A

RFC 7011 especifica IPFIX, el protocolo para exportar registros con información sobre flujos IP desde un dispositivo hacia un colector. [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html) · [Bloque IV, tema 4, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#53-registros-y-telemetría).

## Pregunta 51 · C

`objectClass` declara las clases a las que pertenece la entrada. El esquema de LDAP determina los atributos que esas clases requieren o permiten. [RFC 4512](https://www.rfc-editor.org/rfc/rfc4512.html) · [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 52 · A

DHCP snooping clasifica puertos del switch por su nivel de confianza y filtra mensajes DHCP en función de esa clasificación. [Cisco, Dynamic ARP Inspection y DHCP snooping](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/fhs-sisf/fhs-and-sisf-configuration-guide/dynamic-arp-inspection.html) · [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches).

## Pregunta 53 · A

LDIF representa en texto tanto entradas de un directorio LDAP como cambios que se quieren aplicar sobre ellas. [RFC 2849](https://www.rfc-editor.org/rfc/rfc2849.html) · [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 54 · C

YANG modela estructuras de datos de configuración, estado, operaciones y notificaciones. NETCONF y RESTCONF pueden utilizar esos modelos. [RFC 7950](https://www.rfc-editor.org/rfc/rfc7950.html) · [Bloque IV, tema 4, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#42-interfaces-de-administración).

## Pregunta 55 · C

`tcpdump -r` lee los paquetes de un archivo de captura ya guardado para su análisis posterior. [Manual de tcpdump](https://www.tcpdump.org/manpages/tcpdump.1.html) · [Bloque IV, tema 4, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#61-captura-y-diagnóstico).

## Pregunta 56 · B

NTP utiliza habitualmente UDP 123 para intercambiar mensajes de sincronización de reloj. [RFC 5905](https://www.rfc-editor.org/rfc/rfc5905.html) · [Bloque IV, tema 4, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#23-otros-servicios-de-infraestructura).

## Pregunta 57 · B

La administración out-of-band usa un canal de gestión separado del que transporta los datos de producción. Puede conservarse operativo si falla la red principal. [Bloque IV, tema 4, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#42-interfaces-de-administración).

## Pregunta 58 · C

`Get-ADUserResultantPasswordPolicy` consulta la política granular efectiva para el usuario especificado. El resultado depende de las asignaciones y precedencias vigentes. [Microsoft Learn, política resultante de contraseña](https://learn.microsoft.com/powershell/module/activedirectory/get-aduserresultantpasswordpolicy) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 59 · D

En DHCPv4, el servidor escucha en UDP 67 y el cliente utiliza UDP 68. En el enunciado se pide el orden servidor, cliente. [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) · [Bloque IV, tema 4, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#21-dhcp).

## Pregunta 60 · D

Modify DN permite cambiar el nombre relativo de una entrada LDAP y, si el servidor y los permisos lo admiten, cambiar su entrada superior. [RFC 4511](https://www.rfc-editor.org/rfc/rfc4511.html) · [Bloque IV, tema 4, § 3.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#34-directorios-ldap).

## Pregunta 61 · B

Una notificación INFORM solicita una respuesta de aplicación al receptor. Esa respuesta confirma la recepción en el intercambio SNMP. [RFC 3416](https://www.rfc-editor.org/rfc/rfc3416.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 62 · C

Cacti presenta series históricas de métricas en gráficos. Utiliza RRDTool para manejar y representar esos datos. [Proyecto Cacti, documentación](https://github.com/Cacti/cacti) · [Bloque IV, tema 4, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#54-plataformas-de-supervisión).

## Pregunta 63 · A

RFC 8040 define RESTCONF, que ofrece acceso mediante HTTP a datos modelados con YANG. [RFC 8040](https://www.rfc-editor.org/rfc/rfc8040.html) · [Bloque IV, tema 4, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#42-interfaces-de-administración).

## Pregunta 64 · C

`ip helper-address` se utiliza en interfaces de capa 3 de Cisco IOS para reenviar determinadas difusiones UDP a un servidor designado, entre ellas DHCP. [Cisco, configuración del relay DHCP](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipaddr_dhcp/configuration/15-mt/dhcp-15-mt-book/config-dhcp-relay-agent.html) · [Bloque IV, tema 4, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#21-dhcp) · [Bloque IV, tema 4, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#42-interfaces-de-administración).

## Pregunta 65 · B

RFC 5424 especifica el formato de syslog con una cabecera y una sección de datos estructurados asociada al mensaje. [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424.html) · [Bloque IV, tema 4, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#53-registros-y-telemetría).

## Pregunta 66 · B

`tcpdump -w` guarda los paquetes de la captura en un archivo para analizarlos después. [Manual de tcpdump](https://www.tcpdump.org/manpages/tcpdump.1.html) · [Bloque IV, tema 4, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#61-captura-y-diagnóstico).

## Pregunta 67 · B

Infrastructure Master actualiza, cuando corresponde, las referencias del dominio a objetos de otros dominios. Tiene alcance de dominio. [Microsoft Learn, roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 68 · B

Los grupos de seguridad sirven para conceder permisos sobre recursos a varias identidades en conjunto. AD DS puede incluirlos en las comprobaciones de acceso. [Microsoft Learn, grupos de seguridad de Active Directory](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/active-directory-security-groups) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 69 · C

Cuando un usuario tiene varios PSO directamente aplicados, se prioriza el menor valor numérico de `msDS-PasswordSettingsPrecedence`. [Microsoft, cálculo de msDS-ResultantPSO](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-adts/ad735d45-ba6a-42fc-a41c-e91ced8e72d9) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 70 · A

En FCAPS, Accounting contabiliza el uso de recursos de red y lo atribuye a sus consumidores para fines de control o imputación. [Bloque IV, tema 4, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#51-indicadores-y-métodos).

## Pregunta 71 · C

Gauge32 representa un entero no negativo que puede aumentar o disminuir dentro del intervalo permitido. Es adecuado para magnitudes que suben y bajan en el tiempo. [RFC 2578](https://www.rfc-editor.org/rfc/rfc2578.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 72 · B

TACACS+ utiliza habitualmente TCP 49 y se emplea para autenticación, autorización y registro de la administración de dispositivos de red. [RFC 8907](https://www.rfc-editor.org/rfc/rfc8907.html) · [Bloque IV, tema 4, § 3.5](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#35-control-de-acceso-a-la-red) · [Bloque IV, tema 4, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#42-interfaces-de-administración).

## Pregunta 73 · C

`snmptranslate` convierte nombres simbólicos de objetos de la MIB en OID numéricos y puede realizar la conversión inversa cuando conoce la MIB. [Net-SNMP, documentación](https://www.net-snmp.org/docs/) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 74 · B

RID Master distribuye a los controladores de un dominio bloques de identificadores relativos. Al crear un objeto, el controlador utiliza uno para completar su SID. [Microsoft Learn, roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 75 · B

Warning tiene código 4 en la escala de severidades syslog. Los códigos numéricos menores representan niveles más graves. [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424.html) · [Bloque IV, tema 4, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#53-registros-y-telemetría).

## Pregunta 76 · A

SPAN replica tráfico seleccionado en un puerto destinado a monitorización. Permite analizar una copia de ese tráfico desde un equipo autorizado. [Cisco, Switch Port Analyzer](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/10570-41.html) · [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches) · [Bloque IV, tema 4, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#61-captura-y-diagnóstico).

## Pregunta 77 · D

Un sitio de Active Directory representa la topología física a partir de subredes asociadas. Esa información ayuda a localizar servicios cercanos y organizar la replicación. [Microsoft Learn, sitios y topología de Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/designing-the-site-topology) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 78 · C

La opción 6 de DHCPv4 comunica las direcciones de los servidores DNS que el cliente puede usar como resolutores. [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html) · [Bloque IV, tema 4, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#21-dhcp).

## Pregunta 79 · A

`ntds.dit` almacena la réplica local del directorio. Los archivos de registro y de punto de control respaldan el procesamiento de transacciones de la base de datos. [Microsoft Learn, base de datos de Active Directory](https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/ad-database-offline-defragmentation) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 80 · D

`show vlan brief` resume las VLAN del switch y los puertos de acceso asociados a ellas, junto con su nombre y estado. [Cisco, documentación de VLAN](https://www.cisco.com/c/en/us/tech/lan-switching/virtual-lans-vlan/index.html) · [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches) · [Bloque IV, tema 4, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#71-herramientas-de-administración).

## Pregunta 81 · D

Un filtro de visualización de Wireshark selecciona cuáles de los paquetes ya capturados aparecen en pantalla. El conjunto de paquetes del archivo se conserva. [Wireshark, filtros de visualización](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkBuildDisplayFilterSection.html) · [Bloque IV, tema 4, § 6.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#61-captura-y-diagnóstico).

## Pregunta 82 · A

CDP es el protocolo de Cisco para anunciar información de un equipo a sus vecinos conectados directamente. [Cisco, Cisco Discovery Protocol](https://www.cisco.com/c/en/us/support/docs/network-management/cisco-discovery-protocol-cdp/43485-cdponios43485.html) · [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches).

## Pregunta 83 · A

GETNEXT devuelve el siguiente objeto accesible en el orden lexicográfico de OID. Es la operación básica para recorrer parte de la MIB de manera sucesiva. [RFC 3416](https://www.rfc-editor.org/rfc/rfc3416.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 84 · C

`authNoPriv` exige autenticación e integridad en mensajes SNMPv3. Ese nivel deja el contenido sin cifrar. [RFC 3414](https://www.rfc-editor.org/rfc/rfc3414.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 85 · B

Domain Naming Master controla la incorporación y retirada de dominios del bosque. Es uno de los roles FSMO de alcance forestal. [Microsoft Learn, roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 86 · B

IEEE 802.1AB define LLDP, que permite anunciar información del equipo a sus vecinos de enlace directo. [IEEE 802.1, Link Layer Discovery Protocol](https://1.ieee802.org/maintenance/802-1ab-2016-revision/) · [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches).

## Pregunta 87 · C

sFlow exporta muestras de paquetes y mediciones de contadores de interfaces. Esos datos permiten observar tendencias del tráfico desde un colector. [sFlow, especificaciones](https://sflow.org/developers/specifications.php) · [Bloque IV, tema 4, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#53-registros-y-telemetría).

## Pregunta 88 · A

Al detectar que la dirección concedida ya está en uso, el cliente DHCPv4 envía DHCPDECLINE para rechazarla. Así informa al servidor del conflicto. [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) · [Bloque IV, tema 4, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#21-dhcp).

## Pregunta 89 · C

Nagstamon presenta en el escritorio estados y alertas procedentes de Nagios y otros sistemas de monitorización compatibles. [Nagstamon, documentación](https://nagstamon.de/) · [Bloque IV, tema 4, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#54-plataformas-de-supervisión).

## Pregunta 90 · A

En la concesión inicial DHCPv4, el cliente descubre servidores con DISCOVER, recibe OFFER, selecciona mediante REQUEST y obtiene confirmación con ACK. [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) · [Bloque IV, tema 4, § 2.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#21-dhcp).

## Pregunta 91 · C

Goodput mide el caudal de datos útiles entregados. Excluye la sobrecarga de protocolo y los datos retransmitidos. [Bloque IV, tema 4, § 5.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#51-indicadores-y-métodos).

## Pregunta 92 · A

SSSD enlaza el sistema Linux con servicios de identidad remotos. Puede conservar en caché parte de la información para que se mantengan disponibles consultas habituales. [SSSD, documentación](https://sssd.io/) · [Bloque IV, tema 4, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#33-gestión-de-identidades-en-linux).

## Pregunta 93 · B

DNSSEC proporciona autenticación de origen e integridad de los datos DNS mediante firmas. La confidencialidad del canal de consulta requiere un mecanismo específico. [RFC 4033](https://www.rfc-editor.org/rfc/rfc4033.html) · [Bloque IV, tema 4, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#22-dns).

## Pregunta 94 · A

Un Password Settings Object (PSO) contiene ajustes granulares de contraseña y bloqueo. Se puede aplicar a usuarios o a grupos globales de seguridad. [Microsoft Learn, políticas de contraseña granulares](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies) · [Bloque IV, tema 4, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).

## Pregunta 95 · D

IXFR solicita los cambios de una zona DNS respecto al número de serie conocido por el servidor secundario. [RFC 1995](https://www.rfc-editor.org/rfc/rfc1995.html) · [Bloque IV, tema 4, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#22-dns).

## Pregunta 96 · C

`Test-NetConnection` puede comprobar si se establece una conexión TCP al puerto solicitado de un destino. El resultado ayuda a diagnosticar la conectividad del servicio. [Microsoft Learn, Test-NetConnection](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection) · [Bloque IV, tema 4, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#71-herramientas-de-administración).

## Pregunta 97 · A

`1.3.6.1.4.1` identifica la rama `enterprises` de Internet. Bajo ella se asignan números de empresa para definir identificadores privados de objetos. [IANA, números privados de empresa](https://www.iana.org/assignments/enterprise-numbers/) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 98 · D

RMON2 amplía la monitorización para distinguir protocolos de capas superiores, como los de red y aplicación. [RFC 4502](https://www.rfc-editor.org/rfc/rfc4502.html) · [Bloque IV, tema 4, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#52-snmp).

## Pregunta 99 · D

`show interfaces trunk` consulta la configuración efectiva de los enlaces troncales, incluidas su VLAN nativa y las VLAN permitidas. [Bloque IV, tema 4, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#43-administración-de-switches).

## Pregunta 100 · A

SMB directo sobre TCP/IP utiliza habitualmente el puerto TCP 445. Es el puerto de referencia para el uso de SMB sin el transporte de sesión NetBIOS. [Microsoft Learn, SMB directo sobre TCP/IP](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/direct-hosting-of-smb-over-tcpip) · [Bloque IV, tema 4, § 2.3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#23-otros-servicios-de-infraestructura) · [Bloque IV, tema 4, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#71-herramientas-de-administración).

## Pregunta 101 · C

nmap identifica puertos y servicios accesibles en un objetivo autorizado, a diferencia de herramientas que solo muestran procesos. [Bloque IV, tema 4, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#7-diagnóstico-y-mantenimiento) · [INAP · 2021-11-06 · pregunta 58](../../examenes/tai-l-2021.json).

## Pregunta 102 · B

SNMPv3 incorpora autenticación y privacidad mediante modelos de seguridad; v1 y v2c se basan en comunidades. [RFC 3411](https://www.rfc-editor.org/rfc/rfc3411) · [Bloque IV, tema 4, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#5-monitorización-de-redes) · [INAP · 2021-11-06 · pregunta 65](../../examenes/tai-l-2021.json).

## Pregunta 103 · D

CMIP es un protocolo de gestión de redes del modelo OSI, distinto de protocolos de transferencia o correo. [Bloque IV, tema 4, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#5-monitorización-de-redes) · [INAP · 2023-09-17 · pregunta 67](../../examenes/tai-l-2023.json).

## Pregunta 104 · B

GETBULK de SNMP permite recuperar múltiples variables o sucesores de MIB en una operación. [Bloque IV, tema 4, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#5-monitorización-de-redes) · [INAP · 2023-09-17 · pregunta 68](../../examenes/tai-l-2023.json).

## Pregunta 105 · A

Un Password Settings Object permite políticas de contraseña y bloqueo de cuenta diferenciadas en AD DS. [Bloque IV, tema 4, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#3-gestión-de-usuarios) · [INAP · 2026-05-23 · pregunta 66](../../examenes/tai-l-2026-a.json).

## Pregunta 106 · A

Una MAC sticky es aprendida dinámicamente por port security y añadida a la configuración en ejecución. [Bloque IV, tema 4, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#4-gestión-de-dispositivos) · [INAP · 2026-05-23 · pregunta 67](../../examenes/tai-l-2026-a.json).

## Pregunta 107 · B

AD DS administra de forma jerárquica objetos como usuarios, grupos y equipos, permitiendo su localización y autenticación. [Bloque IV, tema 4, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#3-gestión-de-usuarios) · [INAP · 2026-07-24 · pregunta 27](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 108 · A

Datadog integra observabilidad y seguridad, incluidos servicios APM de monitorización del rendimiento de aplicaciones. [Bloque IV, tema 4, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#54-plataformas-de-supervisión) · [Fuente oficial](https://docs.datadoghq.com/tracing/) · [INAP · 2026-07-24 · pregunta 58](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 109 · C

Jamf Now está enfocado a gestión de dispositivos del ecosistema Apple (MDM). [Bloque IV, tema 4, § 4.4](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#44-gestión-de-puestos-y-periféricos) · [Fuente oficial](https://learn.jamf.com/r/en-US/jamf-now-documentation/About_Jamf_Now) · [INAP · 2026-07-24 · pregunta 65](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 110 · B

FCAPS agrupa gestión de fallos, configuración, contabilidad, rendimiento y seguridad; almacenamiento no es área propia. [Bloque IV, tema 4, § 1.1](../../bloque-04-sistemas-y-comunicaciones/tema-04.md#11-funciones-de-administración) · [INAP · 2026-07-24 · pregunta 71](../../examenes/tai-l-2026-extraordinario.json).
