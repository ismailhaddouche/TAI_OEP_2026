# Test IV.4. Administración de redes de área local. Gestión de usuarios. Gestión de dispositivos. Monitorización y control de tráfico.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Una búsqueda de Active Directory debe abarcar objetos de todo el bosque mediante una réplica parcial de atributos de otros dominios. El componente que facilita esa búsqueda es:

- a) Servidor DHCP.
- b) GPO.
- c) Catálogo global.
- d) RID Master.

**2.** En un dominio de Active Directory se diagnostican problemas de sincronización horaria y de propagación de cambios de contraseña. El rol FSMO relacionado con ambas funciones y con la compatibilidad es:

- a) Schema Master.
- b) RID Master.
- c) PDC Emulator.
- d) Domain Naming Master.

**3.** Una búsqueda LDAP debe devolver solo las entradas situadas inmediatamente por debajo de la base, sin incluir la propia base ni niveles más profundos. Indique el ámbito:

- a) `sub`
- b) `all`
- c) `base`
- d) `one`

**4.** ¿Cuántos bits ocupa DSCP en la cabecera IP?

- a) 3.
- b) 4.
- c) 6.
- d) 8.

**5.** Los clientes deben localizar un servicio a partir de su nombre y protocolo, con prioridad, peso y puerto publicados en DNS. Seleccione el tipo de registro:

- a) MX
- b) CNAME
- c) A
- d) SRV

**6.** ¿Qué extensión permite a Nagios ejecutar comprobaciones definidas en equipos remotos?

- a) NRPE
- b) NSS
- c) NTP
- d) NDP

**7.** Un cliente abre una sesión LDAP y necesita establecer en ella la identidad con la que se autentica. Indique la operación:

- a) Bind.
- b) Modify DN.
- c) Compare.
- d) Search.

**8.** ¿Qué RFC define SMIv2, incluida la macro OBJECT-TYPE?

- a) RFC 1157.
- b) RFC 3414.
- c) RFC 2578.
- d) RFC 2819.

**9.** Un servidor DNS necesita transferir toda una zona y no solo los cambios recientes. El tipo de transferencia que corresponde es:

- a) IXFR
- b) NOTIFY
- c) UPDATE
- d) AXFR

**10.** Para diagnosticar problemas de sincronización de Active Directory se quiere consultar un resumen del estado de replicación de los controladores de dominio. ¿Cuál de estas órdenes debe ejecutarse?

- a) `gpresult /r`
- b) `net user`
- c) `repadmin /replsummary`
- d) `gpupdate /force`

**11.** ¿Qué siglas identifican el árbol jerárquico de entradas de un directorio LDAP?

- a) DN
- b) DIT
- c) DSN
- d) RDN

**12.** Antes de probar una conexión en Linux, conviene saber qué ruta efectiva usaría el núcleo para un destino concreto. La orden que permite consultarla es:

- a) `ip link show`
- b) `ip neigh`
- c) `ip route get`
- d) `ip addr show`

**13.** El gestor desea recorrer una rama de la MIB con `GETBULK`, no obtener un único valor. La utilidad de Net-SNMP que realiza ese recorrido es:

- a) `snmpwalk`
- b) `snmpbulkwalk`
- c) `snmpget`
- d) `snmptrapd`

**14.** En una instalación SNMP, un agente envía una notificación a un receptor. Entre los puertos propuestos, seleccione el que suele usar el receptor para escuchar esas notificaciones.

- a) 161.
- b) 6514.
- c) 1813.
- d) 162.

**15.** ¿Qué protocolo de gestión estructurada de configuración especifica RFC 6241?

- a) SNMP
- b) RMON
- c) RESTCONF
- d) NETCONF

**16.** Un administrador de AD DS necesita aplicar una política granular de contraseñas. Indique los tipos de objetos a los que puede asignarla directamente.

- a) Grupos universales de seguridad y objetos de sitio.
- b) Usuarios y grupos globales de seguridad.
- c) Unidades organizativas y grupos locales de dominio.
- d) Cuentas de equipo y objetos de dominio.

**17.** Una aplicación de gestión SNMP necesita obtener varios sucesores lexicográficos en una sola petición. Indique la operación adecuada:

- a) SET
- b) GETNEXT
- c) GETBULK
- d) REPORT

**18.** Un administrador quiere identificar el objeto de política granular que resulta aplicable a un usuario de AD DS. El atributo calculado que lo identifica es:

- a) `userAccountControl`
- b) `msDS-PasswordSettingsPrecedence`
- c) `objectSid`
- d) `msDS-ResultantPSO`

**19.** En Active Directory, un equipo va a asignar permisos de acuerdo con AGDLP. Señale la secuencia correcta desde las cuentas hasta los permisos:

- a) Cuentas, grupos locales de dominio, grupos globales, permisos.
- b) Cuentas, GPO, grupos universales, permisos.
- c) Cuentas, grupos universales, dominios, permisos.
- d) Cuentas, grupos globales, grupos locales de dominio, permisos.

**20.** ¿Qué sufijo identifica habitualmente la instancia de un objeto escalar SNMP?

- a) `.1`
- b) `.255`
- c) `.128`
- d) `.0`

**21.** Un cliente DHCPv4 recibe una dirección, pero también necesita conocer los routers predeterminados que debe utilizar. El número de la opción que transporta esa información es:

- a) 1.
- b) 6.
- c) 51.
- d) 3.

**22.** ¿Qué tres participantes distingue el control de acceso basado en puerto IEEE 802.1X?

- a) Suplicante, autenticador y servidor de autenticación.
- b) Agente, gestor y MIB.
- c) Cliente, relay y servidor DHCP.
- d) Resolver, servidor recursivo y autoritativo.

**23.** La consulta de `ldapsearch` no debe continuar si falla la negociación de StartTLS. Seleccione la opción que exige que esa negociación tenga éxito:

- a) `-W`
- b) `-b`
- c) `-x`
- d) `-ZZ`

**24.** ¿Qué reglas de codificación de ASN.1 utiliza LDAPv3 para sus mensajes?

- a) YAML
- b) JSON
- c) BER
- d) XDR

**25.** ¿Qué puerto UDP utiliza habitualmente un agente SNMP para recibir consultas del gestor?

- a) 123.
- b) 162.
- c) 161.
- d) 514.

**26.** En RMON1 se configura el muestreo periódico de una variable y se definen umbrales superior e inferior. Indique el grupo que evalúa si se han cruzado esos umbrales.

- a) Hosts.
- b) Matrix.
- c) Alarm.
- d) Statistics.

**27.** Se quiere que un switch valide los mensajes ARP consultando asociaciones fiables, como las obtenidas mediante DHCP snooping. El mecanismo adecuado es:

- a) Dynamic ARP Inspection.
- b) DHCP relay.
- c) STP.
- d) LACP.

**28.** Con el módulo ActiveDirectory, una técnica necesita consultar los atributos de una cuenta de usuario del dominio a partir de su identidad. ¿Qué cmdlet consulta el objeto de usuario?

- a) `Get-ADComputer`.
- b) `Get-ADGroup`.
- c) `Get-ADUser`.
- d) `Get-ADUserResultantPasswordPolicy`.

**29.** ¿Qué algoritmo de privacidad especifica RFC 3826 para SNMP USM?

- a) AES-128 en modo CFB.
- b) RSA en modo OAEP.
- c) SHA-256.
- d) AES-256 en modo GCM.

**30.** Una oficina remota de una organización necesita disponer de un controlador de dominio local, pero no se quiere mantener en ella una copia del directorio que admita las operaciones normales de escritura. Seleccione la modalidad adecuada.

- a) PDC Emulator
- b) RWDC
- c) RODC
- d) GC

**31.** ¿Qué versión de SNMP incorporó GETBULK y contadores de 64 bits, manteniendo comunidades en su variante c?

- a) SNMPv4.
- b) SNMPv2c.
- c) SNMPv3.
- d) SNMPv1.

**32.** ¿Qué nivel de severidad syslog representa Emergency?

- a) 1.
- b) 7.
- c) 0.
- d) 3.

**33.** Cuando el tráfico supera la tasa fijada, se descarta o remarca el exceso en vez de retenerlo en una cola. ¿Cómo se denomina esta técnica de QoS?

- a) Link aggregation.
- b) DNS caching.
- c) Traffic policing.
- d) Traffic shaping.

**34.** ¿Cuántos roles FSMO existen por bosque y por dominio, respectivamente?

- a) 1 y 4.
- b) 2 y 3.
- c) 5 y 0.
- d) 3 y 2.

**35.** ¿Qué siglas identifican la gestión centralizada de espacios de direccionamiento IP?

- a) IPFIX
- b) RMON
- c) IPsec
- d) IPAM

**36.** Dos flujos muestran un retardo medio parecido, pero el retardo de los paquetes varía mucho más en uno de ellos. El indicador que mide esa variación es:

- a) Jitter.
- b) Goodput.
- c) Disponibilidad.
- d) RTT.

**37.** En Active Directory, un mismo parámetro tiene valores incompatibles en directivas local, de sitio, de dominio y de unidad organizativa. ¿En qué orden se procesan habitualmente si no hay excepciones de herencia ni vínculos forzados?

- a) Local, sitio, dominio, unidad organizativa.
- b) Local, dominio, sitio, unidad organizativa.
- c) Sitio, local, unidad organizativa, dominio.
- d) Dominio, sitio, local, unidad organizativa.

**38.** Antes de modificar el esquema de todo un bosque de Active Directory debe identificarse el rol FSMO que controla esos cambios. Indique cuál:

- a) Infrastructure Master.
- b) Schema Master.
- c) Domain Naming Master.
- d) RID Master.

**39.** ¿Qué protocolo permite a un agente SNMP principal delegar instrumentación en subagentes?

- a) IPFIX
- b) CMOT
- c) AgentX
- d) RMON2

**40.** ¿Qué mecanismo Linux proporciona módulos de autenticación y gestión de sesiones para aplicaciones compatibles?

- a) NTP
- b) PAM
- c) NSS
- d) DNSSEC

**41.** Para respetar una tasa de salida, un equipo retiene temporalmente en cola el tráfico excedente en lugar de descartarlo de inmediato. Esta técnica de QoS es:

- a) Packet capture.
- b) Port mirroring.
- c) Traffic policing.
- d) Traffic shaping.

**42.** Para comprobar la versión de una zona DNS se necesita su número de serie, que forma parte de sus datos administrativos. El registro donde figura es:

- a) PTR
- b) NS
- c) SRV
- d) SOA

**43.** Durante una captura con `tcpdump`, se quieren ver tanto las direcciones como los puertos en formato numérico. Seleccione la opción apropiada:

- a) `-vv`
- b) `-nn`
- c) `-e`
- d) `-c`

**44.** Una organización necesita agrupar varios dominios de AD DS bajo un esquema común y una misma frontera de seguridad. Identifique la estructura que ofrece ambas propiedades.

- a) Bosque.
- b) Árbol.
- c) Sitio.
- d) Unidad organizativa.

**45.** ¿Qué producto proporciona funcionalidades de centralita telefónica IP (PBX)?

- a) BIND.
- b) Asterisk.
- c) Kea.
- d) Unbound.

**46.** ¿Qué tipo SMIv2 representa tiempo en centésimas de segundo?

- a) TimeTicks
- b) Gauge32
- c) Counter64
- d) Integer32

**47.** ¿Qué modelo de SNMPv3 define mecanismos de autenticación y privacidad basados en usuarios?

- a) RMON
- b) SMI
- c) USM
- d) VACM

**48.** Dos enlaces físicos entre conmutadores Cisco IOS deberían formar un único EtherChannel. ¿Qué comando resume los grupos de agregación e indica qué interfaces participan en ellos?

- a) `show etherchannel summary`.
- b) `show interfaces trunk`.
- c) `show spanning-tree`.
- d) `show mac address-table`.

**49.** El administrador de SNMPv3 debe restringir qué objetos MIB pueden consultar los distintos grupos de usuarios. Seleccione el modelo que define ese control de acceso por vistas.

- a) AgentX
- b) SMIv2
- c) USM
- d) VACM

**50.** ¿Qué estándar IETF define la exportación de información de flujos IP mediante RFC 7011?

- a) IPFIX
- b) LLDP
- c) NETCONF
- d) RMON

**51.** Al dar de alta una entrada LDAP, el servidor valida qué atributos son obligatorios y cuáles puede incluir. Señale el elemento de la entrada que determina esas reglas.

- a) `cn`
- b) `dc`
- c) `objectClass`
- d) `ou`

**52.** En una red conmutada solo se confía en los puertos que conectan con los servidores DHCP legítimos y se quiere filtrar los mensajes según esa condición. Seleccione el mecanismo de protección.

- a) DHCP snooping.
- b) SPAN.
- c) Port mirroring.
- d) Dynamic ARP Inspection.

**53.** Para representar en texto entradas de un directorio LDAP y cambios sobre ellas, el formato habitual es:

- a) LDIF
- b) PCAP
- c) LDF
- d) DSML

**54.** ¿Qué lenguaje permite modelar datos de configuración y estado en NETCONF y RESTCONF?

- a) ASN.1 BER
- b) LDIF
- c) YANG
- d) PCAP

**55.** El tráfico ya está guardado en un archivo. Para leerlo desde `tcpdump`, sin capturar de nuevo, debe seleccionarse la opción:

- a) `-n`
- b) `-c`
- c) `-r`
- d) `-w`

**56.** ¿Qué transporte y puerto utiliza habitualmente NTP?

- a) TCP 514.
- b) UDP 123.
- c) UDP 161.
- d) TCP 123.

**57.** Cuando cae la red de producción se necesita conservar la capacidad de acceder a los equipos de comunicaciones mediante otra infraestructura. Seleccione la modalidad administrativa que proporciona esa separación.

- a) In-band.
- b) Out-of-band.
- c) Peer-to-peer.
- d) Multicast.

**58.** ¿Qué cmdlet permite consultar la política granular de contraseña resultante de un usuario?

- a) `Get-ADGroupMember`
- b) `Get-GPO`
- c) `Get-ADUserResultantPasswordPolicy`
- d) `Get-ADDefaultDomainPasswordPolicy`

**59.** Un cliente DHCPv4 envía una petición desde su puerto habitual al puerto del servidor. Identifique el par de puertos UDP en el orden servidor, cliente.

- a) 68 y 67.
- b) 546 y 547.
- c) 547 y 546.
- d) 67 y 68.

**60.** ¿Qué operación LDAP permite renombrar o trasladar una entrada dentro de las condiciones admitidas?

- a) Compare.
- b) Modify.
- c) Abandon.
- d) Modify DN.

**61.** Un sistema de monitorización necesita una notificación SNMP cuya recepción se confirme en el nivel de aplicación. Indique el tipo que debe utilizar:

- a) TRAP
- b) INFORM
- c) SET
- d) GET

**62.** ¿Qué herramienta está especialmente orientada a la representación histórica de métricas mediante gráficos y RRDTool?

- a) Ansible.
- b) OpenLDAP.
- c) Cacti.
- d) Wireshark.

**63.** ¿Qué protocolo definido en RFC 8040 permite acceder mediante HTTP a datos modelados con YANG?

- a) RESTCONF
- b) CMIP
- c) TACACS+
- d) NETCONF

**64.** ¿Qué comando Cisco IOS permite configurar un relay de determinadas difusiones UDP, entre ellas DHCP, en una interfaz de capa 3?

- a) `ip dhcp excluded-address`
- b) `ip name-server`
- c) `ip helper-address`
- d) `ip default-gateway`

**65.** ¿Qué RFC define el formato moderno estructurado de syslog?

- a) RFC 7011.
- b) RFC 5424.
- c) RFC 2474.
- d) RFC 6241.

**66.** Se quiere conservar en un archivo la captura que `tcpdump` está realizando, no leer una ya existente. La opción correspondiente es:

- a) `-r`
- b) `-w`
- c) `-c`
- d) `-i`

**67.** ¿Qué rol FSMO se ocupa de actualizar referencias a objetos de otros dominios cuando corresponde?

- a) RID Master.
- b) Infrastructure Master.
- c) Domain Naming Master.
- d) Schema Master.

**68.** ¿Qué tipo de grupos de Active Directory permite asignar permisos de acceso a recursos?

- a) Unidades organizativas.
- b) Grupos de seguridad.
- c) Grupos de distribución.
- d) Sitios.

**69.** Si un usuario tiene varios PSO directamente aplicados, ¿qué criterio de precedencia se evalúa primero?

- a) La fecha de modificación más reciente.
- b) El mayor valor de msDS-PasswordSettingsPrecedence.
- c) El menor valor de msDS-PasswordSettingsPrecedence.
- d) El nombre de objeto en orden alfabético.

**70.** ¿Qué área del modelo FCAPS se encarga de medir y atribuir el uso de recursos de red?

- a) Accounting.
- b) Performance.
- c) Fault.
- d) Configuration.

**71.** Una métrica SMIv2 mide el número de conexiones activas y debe representar tanto incrementos como decrementos de ese número, sin signo y dentro de un límite. Seleccione el tipo adecuado.

- a) IpAddress
- b) Counter32
- c) Gauge32
- d) Counter64

**72.** ¿Qué protocolo utiliza habitualmente TCP 49 para AAA de administración de dispositivos de red?

- a) Kerberos
- b) TACACS+
- c) LDAP
- d) RADIUS

**73.** ¿Qué utilidad Net-SNMP traduce nombres simbólicos de objetos a OID numéricos y viceversa?

- a) `snmpget`
- b) `snmptrapd`
- c) `snmptranslate`
- d) `snmpset`

**74.** Cada controlador de un dominio recibe un bloque de identificadores relativos para crear objetos. El rol FSMO que distribuye esos bloques es:

- a) PDC Emulator.
- b) RID Master.
- c) Infrastructure Master.
- d) Schema Master.

**75.** El administrador filtra mensajes syslog por el código de severidad que corresponde a Warning. Señale ese valor numérico.

- a) 7.
- b) 4.
- c) 2.
- d) 5.

**76.** ¿Qué función de Cisco IOS copia tráfico hacia un puerto de monitorización?

- a) SPAN
- b) PAgP
- c) VTP
- d) DTP

**77.** Una organización agrupa en Active Directory varias subredes de una sede conectadas por enlaces de alta velocidad para reflejar su topología física. La estructura que representa esa agrupación es:

- a) Catálogo global.
- b) Unidad organizativa.
- c) Árbol.
- d) Sitio.

**78.** Además de la dirección IP, el servidor DHCPv4 debe indicar al cliente qué resolutores DNS utilizar. El número de opción que comunica los servidores DNS es:

- a) 15.
- b) 3.
- c) 6.
- d) 51.

**79.** El diagnóstico de un controlador de dominio distingue la base de datos del directorio, los registros de transacciones y la carpeta de políticas. ¿Qué archivo corresponde a la base de datos?

- a) `ntds.dit`.
- b) `edb.log`.
- c) `edb.chk`.
- d) `Registry.pol`.

**80.** ¿Qué comando Cisco IOS muestra las VLAN y su asignación resumida a puertos de acceso?

- a) `show spanning-tree`
- b) `show ip route`
- c) `show etherchannel summary`
- d) `show vlan brief`

**81.** En Wireshark ya se dispone de todos los paquetes de la captura. El filtro que decide cuáles se muestran, sin volver a capturarlos, se denomina:

- a) Filtro de enlace.
- b) Filtro de encaminamiento.
- c) Filtro de captura.
- d) Filtro de visualización.

**82.** ¿Qué protocolo de descubrimiento de vecinos se asocia específicamente a Cisco?

- a) CDP
- b) LLDP
- c) NDP
- d) ARP

**83.** ¿Qué operación SNMP recupera el siguiente objeto en orden lexicográfico del OID?

- a) GETNEXT
- b) TRAP
- c) SET
- d) GET

**84.** ¿Qué nivel USM de SNMPv3 proporciona autenticación e integridad, pero no privacidad?

- a) `noAuthNoPriv`
- b) `noAuthPriv`
- c) `authNoPriv`
- d) `authPriv`

**85.** Se va a incorporar un nuevo dominio al bosque de Active Directory. El rol FSMO que controla la incorporación y eliminación de dominios se denomina:

- a) RID Master.
- b) Domain Naming Master.
- c) Schema Master.
- d) PDC Emulator.

**86.** ¿Qué estándar IEEE define LLDP para anunciar información a vecinos directamente conectados?

- a) IEEE 802.3ad.
- b) IEEE 802.1AB.
- c) IEEE 802.1X.
- d) IEEE 802.1Q.

**87.** ¿Qué tecnología exporta muestras de paquetes y contadores de interfaces?

- a) Syslog.
- b) LDAP.
- c) sFlow.
- d) TACACS+.

**88.** Después de recibir `DHCPACK`, el cliente comprueba que la dirección IPv4 asignada ya la utiliza otro equipo. El mensaje DHCPv4 que debe enviar es:

- a) DHCPDECLINE
- b) DHCPINFORM
- c) DHCPRELEASE
- d) DHCPNAK

**89.** ¿Qué herramienta está orientada a visualizar estados y alertas provenientes de sistemas como Nagios y otros monitores?

- a) Cacti.
- b) tcpdump.
- c) Nagstamon.
- d) Kea.

**90.** ¿Cuál es la secuencia ordinaria de obtención inicial de una concesión DHCPv4?

- a) DISCOVER, OFFER, REQUEST, ACK.
- b) OFFER, DISCOVER, ACK, REQUEST.
- c) REQUEST, OFFER, DISCOVER, ACK.
- d) DISCOVER, REQUEST, ACK, OFFER.

**91.** ¿Qué indicador expresa la tasa de datos útiles excluyendo sobrecarga y retransmisiones?

- a) Utilización.
- b) Latencia.
- c) Goodput.
- d) Throughput bruto.

**92.** ¿Qué componente Linux integra y almacena en caché identidades provenientes de servicios de directorio remotos?

- a) SSSD
- b) Udev
- c) GRUB
- d) LVM

**93.** ¿Qué mecanismo DNS autentica el origen y la integridad de los datos sin cifrar por sí mismo las consultas?

- a) DoT
- b) DNSSEC
- c) DHCP snooping
- d) DoH

**94.** ¿Qué objeto de Active Directory representa una política granular de contraseña y bloqueo?

- a) PSO
- b) SPN
- c) SID
- d) GPO

**95.** Un servidor DNS secundario tiene una versión anterior de una zona y se quiere que recupere solo los cambios disponibles, en lugar de transferir toda la zona. Seleccione el tipo de transferencia.

- a) QUERY
- b) UPDATE
- c) AXFR
- d) IXFR

**96.** Desde PowerShell se necesita comprobar si se alcanza un puerto TCP concreto del equipo de destino. ¿Cuál de las siguientes órdenes permite realizar esa prueba?

- a) `Get-NetRoute`
- b) `Get-NetNeighbor`
- c) `Test-NetConnection`
- d) `Resolve-DnsName`

**97.** ¿Qué rama OID identifica el espacio enterprises de Internet?

- a) `1.3.6.1.4.1`
- b) `1.3.6.1.3`
- c) `1.3.6.1.2.1`
- d) `1.3.6.1.1`

**98.** ¿Qué versión de RMON amplía la observación a protocolos de capas superiores?

- a) RMON1.
- b) SNMPv1.
- c) CMIP.
- d) RMON2.

**99.** En un conmutador Cisco IOS, un enlace entre dos switches debería quedar operativo como troncal. ¿Qué comando muestra la VLAN nativa y las VLAN permitidas en los enlaces troncales?

- a) `show vlan brief`.
- b) `show mac address-table`.
- c) `show interfaces status`.
- d) `show interfaces trunk`.

**100.** ¿Qué puerto TCP utiliza habitualmente SMB directamente sobre TCP/IP?

- a) 445.
- b) 631.
- c) 2049.
- d) 139.

**101.** En Linux, ¿cuál de las siguientes opciones utilizaría para conocer qué puertos tiene abiertos un servidor?

- a) ntpq
- b) ntport
- c) nmap
- d) traceroute

**102.** ¿Cuál es la última versión del protocolo de administración de red SNMP?

- a) SNMP v2
- b) SNMP v3
- c) SNMP v4
- d) SNMP v5

**103.** De los siguientes protocolos, ¿cuál se utiliza para administrar dispositivos de una red?

- a) SMTP
- b) DNS
- c) FTP
- d) CMIP

**104.** ¿Cuál es el comando usado por el administrador SNMP que se utiliza para recuperar datos voluminosos de una tabla MIB grande?

- a) GET
- b) GET BULK
- c) GET NEXT
- d) GET RESPONSE

**105.** Al administrar la seguridad de usuarios en Windows Server, ¿qué objeto de Directorio Activo (AD) permite aplicar políticas de contraseña diferentes a usuarios o grupos específicos dentro de un mismo dominio?

- a) Password Settings Object (PSO).
- b) Group Policy Container (GPC).
- c) Fine-Grained Schema Object (FGSO).
- d) Account Lockout Controller (ALC).

**106.** Dentro de la administración de seguridad en switches, ¿en qué consiste una dirección MAC de tipo "sticky"?

- a) Es una dirección aprendida dinámicamente que se convierte en parte de la configuración en ejecución y puede guardarse de forma permanente.
- b) Es una dirección que se borra automáticamente de la tabla de direcciones tras un reinicio del dispositivo.
- c) Es una dirección a través de la cual, si se recibe una BPDU cualquiera, el puerto se apaga automáticamente.
- d) Es una dirección que permite al puerto del switch entrar en modo "forwarding" ignorando el protocolo Spanning Tree.

**107.** ¿Qué es Active Directory Domain Services (AD DS) en el ecosistema Windows Server?

- a) Un mecanismo para implementar la protección y verificación de integridad del sistema de archivos.
- b) Un servicio que almacena información sobre los objetos de la red y facilita a los administradores y usuarios la búsqueda y uso.
- c) Un dispositivo físico de seguridad diseñado para el control de acceso de los usuarios a las distintas aplicaciones, sistemas, recursos y dispositivos.
- d) Una herramienta integrada en el sistema operativo para la monitorización de las acciones del usuario y administradores.

**108.** Señale cuál de las siguientes es una plataforma integrada para monitorización y seguridad entre cuyos servicios está la monitorización del rendimiento de aplicaciones:

- a) Datadog.
- b) Voldemort.
- c) Atohalan.
- d) Cockroach.

**109.** ¿Cuál de las siguientes soluciones de gestión de dispositivos móviles es exclusiva para dispositivos Apple?

- a) Citrix Endpoint Management.
- b) Miradore.
- c) Jamf Now.
- d) Scalefusion.

**110.** La gestión de una red de comunicaciones, según el modelo OSI, puede descomponerse en cinco áreas funcionales conocidas por el acrónimo FCAPS. Señale cuál NO es una de ellas:

- a) Gestión de Fallos (Fault).
- b) Gestión del Almacenamiento (Storage).
- c) Gestión de la Configuración (Configuration).
- d) Gestión del Rendimiento (Performance).

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 29 | A | 57 | B | 85 | B |
| 2 | C | 30 | C | 58 | C | 86 | B |
| 3 | D | 31 | B | 59 | D | 87 | C |
| 4 | C | 32 | C | 60 | D | 88 | A |
| 5 | D | 33 | C | 61 | B | 89 | C |
| 6 | A | 34 | B | 62 | C | 90 | A |
| 7 | A | 35 | D | 63 | A | 91 | C |
| 8 | C | 36 | A | 64 | C | 92 | A |
| 9 | D | 37 | A | 65 | B | 93 | B |
| 10 | C | 38 | B | 66 | B | 94 | A |
| 11 | B | 39 | C | 67 | B | 95 | D |
| 12 | C | 40 | B | 68 | B | 96 | C |
| 13 | B | 41 | D | 69 | C | 97 | A |
| 14 | D | 42 | D | 70 | A | 98 | D |
| 15 | D | 43 | B | 71 | C | 99 | D |
| 16 | B | 44 | A | 72 | B | 100 | A |
| 17 | C | 45 | B | 73 | C | 101 | C |
| 18 | D | 46 | A | 74 | B | 102 | B |
| 19 | D | 47 | C | 75 | B | 103 | D |
| 20 | D | 48 | A | 76 | A | 104 | B |
| 21 | D | 49 | D | 77 | D | 105 | A |
| 22 | A | 50 | A | 78 | C | 106 | A |
| 23 | D | 51 | C | 79 | A | 107 | B |
| 24 | C | 52 | A | 80 | D | 108 | A |
| 25 | C | 53 | A | 81 | D | 109 | C |
| 26 | C | 54 | C | 82 | A | 110 | B |
| 27 | A | 55 | C | 83 | A |  |  |
| 28 | C | 56 | B | 84 | C |  |  |
