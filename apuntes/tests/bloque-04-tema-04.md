# Test IV.4. Administración de redes de área local. Gestión de usuarios. Gestión de dispositivos. Monitorización y control de tráfico.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** Una búsqueda de Active Directory debe abarcar objetos de todo el bosque mediante una réplica parcial de atributos de otros dominios. El componente que facilita esa búsqueda es:

- a) Catálogo global.
- b) Servidor DHCP.
- c) GPO.
- d) RID Master.

**2.** En un dominio de Active Directory se diagnostican problemas de sincronización horaria y de propagación de cambios de contraseña. El rol FSMO relacionado con ambas funciones y con la compatibilidad es:

- a) PDC Emulator.
- b) Schema Master.
- c) Domain Naming Master.
- d) RID Master.

**3.** Una búsqueda LDAP debe devolver solo las entradas situadas inmediatamente por debajo de la base, sin incluir la propia base ni niveles más profundos. Indique el ámbito:

- a) `sub`
- b) `base`
- c) `all`
- d) `one`

**4.** ¿Cuántos bits ocupa DSCP en la cabecera IP?

- a) 3.
- b) 4.
- c) 6.
- d) 8.

**5.** Los clientes deben localizar un servicio a partir de su nombre y protocolo, con prioridad, peso y puerto publicados en DNS. Seleccione el tipo de registro:

- a) MX
- b) SRV
- c) CNAME
- d) A

**6.** ¿Qué extensión permite a Nagios ejecutar comprobaciones definidas en equipos remotos?

- a) NDP
- b) NTP
- c) NSS
- d) NRPE

**7.** Un cliente abre una sesión LDAP y necesita establecer en ella la identidad con la que se autentica. Indique la operación:

- a) Bind.
- b) Search.
- c) Modify DN.
- d) Compare.

**8.** ¿Qué RFC define SMIv2, incluida la macro OBJECT-TYPE?

- a) RFC 1157.
- b) RFC 2578.
- c) RFC 3414.
- d) RFC 2819.

**9.** Un servidor DNS necesita transferir toda una zona y no solo los cambios recientes. El tipo de transferencia que corresponde es:

- a) UPDATE
- b) IXFR
- c) AXFR
- d) NOTIFY

**10.** Para diagnosticar problemas de sincronización de Active Directory se quiere consultar un resumen del estado de replicación de los controladores de dominio. ¿Cuál de estas órdenes debe ejecutarse?

- a) `net user`
- b) `repadmin /replsummary`
- c) `gpupdate /force`
- d) `gpresult /r`

**11.** ¿Qué siglas identifican el árbol jerárquico de entradas de un directorio LDAP?

- a) RDN
- b) DN
- c) DSN
- d) DIT

**12.** Antes de probar una conexión en Linux, conviene saber qué ruta efectiva usaría el núcleo para un destino concreto. La orden que permite consultarla es:

- a) `ip neigh`
- b) `ip addr show`
- c) `ip link show`
- d) `ip route get`

**13.** El gestor desea recorrer una rama de la MIB con `GETBULK`, no obtener un único valor. La utilidad de Net-SNMP que realiza ese recorrido es:

- a) snmpwalk exclusivamente
- b) `snmpbulkwalk`
- c) `snmpget`
- d) `snmptrapd`

**14.** ¿Qué puerto UDP utiliza habitualmente un receptor de notificaciones SNMP?

- a) 6514.
- b) 162.
- c) 161.
- d) 1813.

**15.** ¿Qué protocolo de gestión estructurada de configuración especifica RFC 6241?

- a) SNMP
- b) RESTCONF
- c) RMON
- d) NETCONF

**16.** Un administrador de AD DS necesita aplicar una política granular de contraseñas. Indique los tipos de objetos a los que puede asignarla directamente.

- a) Cuentas de equipo y objetos de dominio.
- b) Grupos universales de seguridad y objetos de sitio.
- c) Unidades organizativas y grupos locales de dominio.
- d) Usuarios y grupos globales de seguridad.

**17.** Una aplicación de gestión SNMP necesita obtener varios sucesores lexicográficos en una sola petición. Indique la operación adecuada:

- a) REPORT
- b) GETBULK
- c) SET
- d) GETNEXT exclusivamente

**18.** Un administrador quiere identificar el objeto de política granular que resulta aplicable a un usuario de AD DS. El atributo calculado que lo identifica es:

- a) `userAccountControl`
- b) `msDS-PasswordSettingsPrecedence`
- c) `objectSid`
- d) `msDS-ResultantPSO`

**19.** En Active Directory, un equipo va a asignar permisos de acuerdo con AGDLP. Señale la secuencia correcta desde las cuentas hasta los permisos:

- a) Cuentas, GPO, grupos universales, permisos.
- b) Cuentas, grupos globales, grupos locales de dominio, permisos.
- c) Cuentas, grupos locales de dominio, grupos globales, permisos.
- d) Cuentas, grupos universales, dominios, permisos.

**20.** ¿Qué sufijo identifica habitualmente la instancia de un objeto escalar SNMP?

- a) `.255`
- b) `.128`
- c) .1 siempre
- d) `.0`

**21.** Un cliente DHCPv4 recibe una dirección, pero también necesita conocer los routers predeterminados que debe utilizar. El número de la opción que transporta esa información es:

- a) 1.
- b) 51.
- c) 6.
- d) 3.

**22.** ¿Qué tres participantes distingue el control de acceso basado en puerto IEEE 802.1X?

- a) Cliente, relay y servidor DHCP.
- b) Resolver, servidor recursivo y autoritativo.
- c) Suplicante, autenticador y servidor de autenticación.
- d) Agente, gestor y MIB.

**23.** La consulta de `ldapsearch` no debe continuar si falla la negociación de StartTLS. Seleccione la opción que exige que esa negociación tenga éxito:

- a) `-x`
- b) `-W`
- c) `-b`
- d) `-ZZ`

**24.** ¿Qué reglas de codificación de ASN.1 utiliza LDAPv3 para sus mensajes?

- a) JSON
- b) BER
- c) YAML
- d) XDR

**25.** ¿Qué puerto UDP utiliza habitualmente un agente SNMP para recibir consultas del gestor?

- a) 123.
- b) 162.
- c) 514.
- d) 161.

**26.** En RMON1 se configura el muestreo periódico de una variable y se definen umbrales superior e inferior. Indique el grupo que evalúa si se han cruzado esos umbrales.

- a) Alarm.
- b) Hosts.
- c) Statistics.
- d) Matrix.

**27.** Se quiere que un switch valide los mensajes ARP consultando asociaciones fiables, como las obtenidas mediante DHCP snooping. El mecanismo adecuado es:

- a) Dynamic ARP Inspection.
- b) LACP.
- c) STP.
- d) DHCP relay.

**28.** ¿Qué estándar permite transportar múltiples VLAN etiquetadas por un enlace troncal Ethernet?

- a) IEEE 802.1X.
- b) IEEE 802.1Q.
- c) IEEE 802.1AB.
- d) IEEE 802.3af.

**29.** ¿Qué algoritmo de privacidad especifica RFC 3826 para SNMP USM?

- a) AES-128 en modo CFB.
- b) RSA en modo OAEP.
- c) AES-256 en modo GCM.
- d) SHA-256.

**30.** ¿Qué modalidad de controlador de dominio aloja una copia de solo lectura del directorio?

- a) RWDC
- b) PDC Emulator
- c) GC exclusivamente
- d) RODC

**31.** ¿Qué versión de SNMP incorporó GETBULK y contadores de 64 bits, manteniendo comunidades en su variante c?

- a) SNMPv2c.
- b) SNMPv1.
- c) SNMPv3 exclusivamente.
- d) SNMPv4.

**32.** ¿Qué nivel de severidad syslog representa Emergency?

- a) 7.
- b) 1.
- c) 0.
- d) 3.

**33.** Cuando el tráfico supera la tasa fijada, se descarta o remarca el exceso en vez de retenerlo en una cola. ¿Cómo se denomina esta técnica de QoS?

- a) Link aggregation.
- b) Traffic policing.
- c) DNS caching.
- d) Traffic shaping.

**34.** ¿Cuántos roles FSMO existen por bosque y por dominio, respectivamente?

- a) 1 y 4.
- b) 5 y 0.
- c) 2 y 3.
- d) 3 y 2.

**35.** ¿Qué siglas identifican la gestión centralizada de espacios de direccionamiento IP?

- a) IPFIX
- b) IPAM
- c) IPsec
- d) RMON

**36.** Dos flujos muestran un retardo medio parecido, pero el retardo de los paquetes varía mucho más en uno de ellos. El indicador que mide esa variación es:

- a) Jitter.
- b) Disponibilidad.
- c) RTT exclusivamente.
- d) Goodput.

**37.** ¿Qué organismo mantiene la escala UTC(ROA), utilizada como base de la hora legal española?

- a) Real Instituto y Observatorio de la Armada.
- b) Centro Criptológico Nacional.
- c) Instituto Nacional de Estadística.
- d) Instituto Geográfico Nacional exclusivamente.

**38.** Antes de modificar el esquema de todo un bosque de Active Directory debe identificarse el rol FSMO que controla esos cambios. Indique cuál:

- a) Domain Naming Master.
- b) RID Master.
- c) Schema Master.
- d) Infrastructure Master.

**39.** ¿Qué protocolo permite a un agente SNMP principal delegar instrumentación en subagentes?

- a) AgentX
- b) IPFIX
- c) CMOT
- d) RMON2

**40.** ¿Qué mecanismo Linux proporciona módulos de autenticación y gestión de sesiones para aplicaciones compatibles?

- a) DNSSEC
- b) NSS exclusivamente
- c) NTP
- d) PAM

**41.** Para respetar una tasa de salida, un equipo retiene temporalmente en cola el tráfico excedente en lugar de descartarlo de inmediato. Esta técnica de QoS es:

- a) Packet capture.
- b) Traffic shaping.
- c) Traffic policing exclusivamente.
- d) Port mirroring.

**42.** Para comprobar la versión de una zona DNS se necesita su número de serie, que forma parte de sus datos administrativos. El registro donde figura es:

- a) PTR
- b) SRV
- c) SOA
- d) NS

**43.** Durante una captura con `tcpdump`, se quieren ver tanto las direcciones como los puertos en formato numérico. Seleccione la opción apropiada:

- a) `-nn`
- b) `-c`
- c) `-e`
- d) `-vv`

**44.** ¿Qué estructura de AD DS constituye la frontera de seguridad y agrupa dominios con esquema y configuración comunes?

- a) Sitio.
- b) Árbol necesariamente.
- c) Unidad organizativa.
- d) Bosque.

**45.** ¿Qué producto proporciona funcionalidades de centralita telefónica IP (PBX)?

- a) Kea.
- b) BIND.
- c) Asterisk.
- d) Unbound.

**46.** ¿Qué tipo SMIv2 representa tiempo en centésimas de segundo?

- a) Counter64
- b) TimeTicks
- c) Gauge32
- d) Integer32 exclusivamente

**47.** ¿Qué modelo de SNMPv3 define mecanismos de autenticación y privacidad basados en usuarios?

- a) RMON
- b) SMI
- c) VACM
- d) USM

**48.** Dos equipos deben negociar automáticamente la agregación de varios enlaces físicos. El protocolo empleado para esa negociación es:

- a) STP
- b) 802.1X
- c) LACP
- d) LLDP

**49.** ¿Qué modelo controla el acceso a objetos SNMP mediante vistas de la MIB?

- a) VACM
- b) AgentX
- c) USM exclusivamente
- d) SMIv2

**50.** ¿Qué estándar IETF define la exportación de información de flujos IP mediante RFC 7011?

- a) RMON
- b) LLDP
- c) IPFIX
- d) NETCONF

**51.** ¿Qué elemento LDAP determina atributos obligatorios y permitidos según el esquema de una entrada?

- a) `cn`
- b) `dc`
- c) `objectClass`
- d) `ou`

**52.** ¿Qué mecanismo filtra mensajes DHCP según la confianza asignada a los puertos del switch?

- a) Dynamic ARP Inspection.
- b) SPAN.
- c) DHCP snooping.
- d) Port mirroring.

**53.** Para representar en texto entradas de un directorio LDAP y cambios sobre ellas, el formato habitual es:

- a) PCAP
- b) DSML exclusivamente
- c) LDIF
- d) LDF

**54.** ¿Qué lenguaje permite modelar datos de configuración y estado en NETCONF y RESTCONF?

- a) YANG
- b) LDIF
- c) PCAP
- d) ASN.1 BER exclusivamente

**55.** El tráfico ya está guardado en un archivo. Para leerlo desde `tcpdump`, sin capturar de nuevo, debe seleccionarse la opción:

- a) `-r`
- b) `-n`
- c) `-c`
- d) `-w`

**56.** ¿Qué transporte y puerto utiliza habitualmente NTP?

- a) UDP 123.
- b) TCP 514.
- c) TCP 123.
- d) UDP 161.

**57.** ¿Qué modalidad de administración utiliza una infraestructura separada de la red de producción?

- a) Peer-to-peer.
- b) Out-of-band.
- c) Multicast.
- d) In-band.

**58.** ¿Qué cmdlet permite consultar la política granular de contraseña resultante de un usuario?

- a) `Get-ADGroupMember`
- b) `Get-ADDefaultDomainPasswordPolicy`
- c) `Get-ADUserResultantPasswordPolicy`
- d) `Get-GPO`

**59.** ¿Qué puertos UDP utilizan habitualmente el servidor y el cliente DHCPv4, respectivamente?

- a) 547 y 546.
- b) 68 y 67.
- c) 546 y 547.
- d) 67 y 68.

**60.** ¿Qué operación LDAP permite renombrar o trasladar una entrada dentro de las condiciones admitidas?

- a) Compare.
- b) Modify exclusivamente.
- c) Modify DN.
- d) Abandon.

**61.** Un sistema de monitorización necesita una notificación SNMP cuya recepción se confirme en el nivel de aplicación. Indique el tipo que debe utilizar:

- a) SET
- b) GET
- c) INFORM
- d) TRAP

**62.** ¿Qué herramienta está especialmente orientada a la representación histórica de métricas mediante gráficos y RRDTool?

- a) Cacti.
- b) OpenLDAP.
- c) Ansible.
- d) Wireshark.

**63.** ¿Qué protocolo definido en RFC 8040 permite acceder mediante HTTP a datos modelados con YANG?

- a) TACACS+
- b) RESTCONF
- c) CMIP
- d) NETCONF exclusivamente

**64.** ¿Qué comando Cisco IOS permite configurar un relay de determinadas difusiones UDP, entre ellas DHCP, en una interfaz de capa 3?

- a) `ip dhcp excluded-address`
- b) `ip name-server`
- c) `ip helper-address`
- d) `ip default-gateway`

**65.** ¿Qué RFC define el formato moderno estructurado de syslog?

- a) RFC 5424.
- b) RFC 6241.
- c) RFC 7011.
- d) RFC 2474.

**66.** Se quiere conservar en un archivo la captura que `tcpdump` está realizando, no leer una ya existente. La opción correspondiente es:

- a) `-c`
- b) `-i`
- c) `-w`
- d) `-r`

**67.** ¿Qué rol FSMO se ocupa de actualizar referencias a objetos de otros dominios cuando corresponde?

- a) Schema Master.
- b) Infrastructure Master.
- c) RID Master.
- d) Domain Naming Master.

**68.** ¿Qué tipo de grupos de Active Directory permite asignar permisos de acceso a recursos?

- a) Grupos de distribución exclusivamente.
- b) Unidades organizativas exclusivamente.
- c) Grupos de seguridad.
- d) Sitios.

**69.** Si un usuario tiene varios PSO directamente aplicados, ¿qué criterio de precedencia se evalúa primero?

- a) El nombre de objeto en orden alfabético.
- b) El menor valor de msDS-PasswordSettingsPrecedence.
- c) El mayor valor de msDS-PasswordSettingsPrecedence.
- d) La fecha de modificación más reciente.

**70.** ¿Qué área del modelo FCAPS se encarga de medir y atribuir el uso de recursos de red?

- a) Performance.
- b) Accounting.
- c) Configuration.
- d) Fault.

**71.** ¿Qué tipo SMIv2 representa un valor no negativo que puede aumentar o disminuir dentro de sus límites?

- a) Counter32
- b) IpAddress
- c) Gauge32
- d) Counter64

**72.** ¿Qué protocolo utiliza habitualmente TCP 49 para AAA de administración de dispositivos de red?

- a) LDAP
- b) TACACS+
- c) Kerberos
- d) RADIUS

**73.** ¿Qué utilidad Net-SNMP traduce nombres simbólicos de objetos a OID numéricos y viceversa?

- a) `snmptranslate`
- b) `snmptrapd`
- c) `snmpget`
- d) `snmpset`

**74.** Cada controlador de un dominio recibe un bloque de identificadores relativos para crear objetos. El rol FSMO que distribuye esos bloques es:

- a) Infrastructure Master.
- b) Schema Master.
- c) PDC Emulator.
- d) RID Master.

**75.** ¿Qué nivel numérico de severidad syslog corresponde a Warning?

- a) 4.
- b) 7.
- c) 5.
- d) 2.

**76.** ¿Qué función de Cisco IOS copia tráfico hacia un puerto de monitorización?

- a) VTP
- b) SPAN
- c) PAgP
- d) DTP

**77.** ¿Qué estructura de Active Directory representa la conectividad física mediante subredes?

- a) Unidad organizativa.
- b) Catálogo global.
- c) Árbol.
- d) Sitio.

**78.** Además de la dirección IP, el servidor DHCPv4 debe indicar al cliente qué resolutores DNS utilizar. El número de opción que comunica los servidores DNS es:

- a) 6.
- b) 3.
- c) 51.
- d) 15.

**79.** ¿Qué protocolo de telefonía IP se orienta al establecimiento, modificación y terminación de sesiones?

- a) RTCP exclusivamente
- b) RTP
- c) SNMP
- d) SIP

**80.** ¿Qué comando Cisco IOS muestra las VLAN y su asignación resumida a puertos de acceso?

- a) `show ip route`
- b) `show etherchannel summary`
- c) `show vlan brief`
- d) `show spanning-tree`

**81.** En Wireshark ya se dispone de todos los paquetes de la captura. El filtro que decide cuáles se muestran, sin volver a capturarlos, se denomina:

- a) Filtro de enlace.
- b) Filtro de captura.
- c) Filtro de visualización.
- d) Filtro de encaminamiento.

**82.** ¿Qué protocolo de descubrimiento de vecinos se asocia específicamente a Cisco?

- a) LLDP
- b) CDP
- c) NDP
- d) ARP

**83.** ¿Qué operación SNMP recupera el siguiente objeto en orden lexicográfico del OID?

- a) GETNEXT
- b) SET
- c) GET
- d) TRAP

**84.** ¿Qué nivel USM de SNMPv3 proporciona autenticación e integridad, pero no privacidad?

- a) `authNoPriv`
- b) `authPriv`
- c) `noAuthPriv`
- d) `noAuthNoPriv`

**85.** Se va a incorporar un nuevo dominio al bosque de Active Directory. El rol FSMO que controla la incorporación y eliminación de dominios se denomina:

- a) Domain Naming Master.
- b) Schema Master.
- c) PDC Emulator.
- d) RID Master.

**86.** ¿Qué estándar IEEE define LLDP para anunciar información a vecinos directamente conectados?

- a) IEEE 802.3ad.
- b) IEEE 802.1AB.
- c) IEEE 802.1Q.
- d) IEEE 802.1X.

**87.** ¿Qué tecnología exporta muestras de paquetes y contadores de interfaces?

- a) sFlow.
- b) LDAP.
- c) Syslog exclusivamente.
- d) TACACS+.

**88.** Después de recibir `DHCPACK`, el cliente comprueba que la dirección IPv4 asignada ya la utiliza otro equipo. El mensaje DHCPv4 que debe enviar es:

- a) DHCPNAK
- b) DHCPINFORM
- c) DHCPDECLINE
- d) DHCPRELEASE

**89.** ¿Qué herramienta está orientada a visualizar estados y alertas provenientes de sistemas como Nagios y otros monitores?

- a) tcpdump.
- b) Cacti exclusivamente.
- c) Kea.
- d) Nagstamon.

**90.** ¿Cuál es la secuencia ordinaria de obtención inicial de una concesión DHCPv4?

- a) REQUEST, OFFER, DISCOVER, ACK.
- b) OFFER, DISCOVER, ACK, REQUEST.
- c) DISCOVER, OFFER, REQUEST, ACK.
- d) DISCOVER, REQUEST, ACK, OFFER.

**91.** ¿Qué indicador expresa la tasa de datos útiles excluyendo sobrecarga y retransmisiones?

- a) Utilización.
- b) Goodput.
- c) Latencia.
- d) Throughput bruto.

**92.** ¿Qué componente Linux integra y almacena en caché identidades provenientes de servicios de directorio remotos?

- a) LVM
- b) SSSD
- c) Udev
- d) GRUB

**93.** ¿Qué mecanismo DNS autentica el origen y la integridad de los datos sin cifrar por sí mismo las consultas?

- a) DHCP snooping
- b) DoT
- c) DoH
- d) DNSSEC

**94.** ¿Qué objeto de Active Directory representa una política granular de contraseña y bloqueo?

- a) SID
- b) SPN
- c) PSO
- d) GPO exclusivamente

**95.** ¿Qué tipo de transferencia DNS permite recuperar cambios incrementales de una zona?

- a) UPDATE
- b) AXFR
- c) QUERY
- d) IXFR

**96.** Desde PowerShell se necesita comprobar si se alcanza un puerto TCP concreto del equipo de destino. ¿Cuál de las siguientes órdenes permite realizar esa prueba?

- a) `Get-NetRoute`
- b) `Resolve-DnsName`
- c) `Get-NetNeighbor`
- d) `Test-NetConnection`

**97.** ¿Qué rama OID identifica el espacio enterprises de Internet?

- a) 1.3.6.1.4.1
- b) `1.3.6.1.3`
- c) `1.3.6.1.1`
- d) 1.3.6.1.2.1

**98.** ¿Qué versión de RMON amplía la observación a protocolos de capas superiores?

- a) SNMPv1.
- b) CMIP.
- c) RMON1 exclusivamente.
- d) RMON2.

**99.** ¿Cuántos bits ocupa PCP en una etiqueta VLAN IEEE 802.1Q?

- a) 12.
- b) 3.
- c) 16.
- d) 6.

**100.** ¿Qué puerto TCP utiliza habitualmente SMB directamente sobre TCP/IP?

- a) 139.
- b) 631.
- c) 2049.
- d) 445.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 26 | A | 51 | C | 76 | B |
| 2 | A | 27 | A | 52 | C | 77 | D |
| 3 | D | 28 | B | 53 | C | 78 | A |
| 4 | C | 29 | A | 54 | A | 79 | D |
| 5 | B | 30 | D | 55 | A | 80 | C |
| 6 | D | 31 | A | 56 | A | 81 | C |
| 7 | A | 32 | C | 57 | B | 82 | B |
| 8 | B | 33 | B | 58 | C | 83 | A |
| 9 | C | 34 | C | 59 | D | 84 | A |
| 10 | B | 35 | B | 60 | C | 85 | A |
| 11 | D | 36 | A | 61 | C | 86 | B |
| 12 | D | 37 | A | 62 | A | 87 | A |
| 13 | B | 38 | C | 63 | B | 88 | C |
| 14 | B | 39 | A | 64 | C | 89 | D |
| 15 | D | 40 | D | 65 | A | 90 | C |
| 16 | D | 41 | B | 66 | C | 91 | B |
| 17 | B | 42 | C | 67 | B | 92 | B |
| 18 | D | 43 | A | 68 | C | 93 | D |
| 19 | B | 44 | D | 69 | B | 94 | C |
| 20 | D | 45 | C | 70 | B | 95 | D |
| 21 | D | 46 | B | 71 | C | 96 | D |
| 22 | C | 47 | D | 72 | B | 97 | A |
| 23 | D | 48 | C | 73 | A | 98 | D |
| 24 | B | 49 | A | 74 | D | 99 | B |
| 25 | D | 50 | C | 75 | A | 100 | D |
