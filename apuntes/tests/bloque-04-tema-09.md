# Test IV.9. Seguridad y protección en redes de comunicaciones. Seguridad perimetral. Acceso remoto seguro a redes. Redes privadas virtuales (VPN). Seguridad en el puesto del usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** ¿Qué siglas identifican un intermediario de seguridad para el acceso a servicios en la nube?

- a) CSP exclusivamente.
- b) CBT.
- c) CIR.
- d) CASB.

**2.** ¿Qué opción de firewall-cmd selecciona la configuración persistente en lugar de la configuración de ejecución?

- a) `--quiet`
- b) `--zone`
- c) `--runtime-to-permanent`
- d) `--permanent`

**3.** ¿Qué herramienta de configuración simplificada de cortafuegos se denomina Uncomplicated Firewall?

- a) UFW.
- b) EPP.
- c) UTM.
- d) WAF.

**4.** Una organización quiere dar acceso contextual únicamente a aplicaciones autorizadas, sin extender a los usuarios la conectividad IP general de su red interna. Señale la tecnología:

- a) PPTP exclusivamente.
- b) ZTNA.
- c) RDP expuesto directamente.
- d) GRE exclusivamente.

**5.** ¿Qué campo aparece en el tráiler ESP pero no en la cabecera AH?

- a) Next Header.
- b) Pad Length.
- c) SPI.
- d) Sequence Number.

**6.** Dos sedes deben enlazar sus redes mediante un túnel entre las pasarelas, en lugar de establecer accesos individuales de usuario. La modalidad de VPN es:

- a) Host-to-host exclusivamente.
- b) Acceso remoto individual exclusivamente.
- c) Site-to-site.
- d) Loopback.

**7.** Una empresa necesita aplicar políticas al tráfico de navegación de sus usuarios y filtrar sus accesos web. Indique la tecnología orientada a ese fin:

- a) HSM.
- b) VLAN exclusivamente.
- c) SAD.
- d) SWG.

**8.** ¿Qué utilidad permite administrar firewalld desde la línea de comandos?

- a) `ufw`
- b) `netsh`
- c) `nft exclusivamente`
- d) `firewall-cmd`

**9.** ¿Cuál de las siguientes propiedades no proporciona AH por sí mismo?

- a) Autenticación del origen de datos.
- b) Protección antirrepetición cuando se habilita.
- c) Integridad sin conexión.
- d) Confidencialidad.

**10.** ¿Qué amenaza pretende agotar recursos de un servicio mediante tráfico procedente de numerosos orígenes?

- a) ARP spoofing exclusivamente.
- b) DNSSEC.
- c) DDoS.
- d) Replay exclusivamente.

**11.** ¿Qué campo IP mutable durante el tránsito no se autentica con su valor ordinario mediante AH?

- a) TTL.
- b) Identificación del protocolo superior en AH.
- c) Versión IP.
- d) Dirección de origen ordinaria.

**12.** ¿Qué opción de iptables muestra las reglas de la tabla seleccionada mediante su representación de especificaciones?

- a) `-X`
- b) `-F`
- c) `-S`
- d) `-Z`

**13.** El cifrado de MACsec se activa en un enlace Ethernet. Entre las propiedades propuestas, la que protege en ese enlace es:

- a) Confidencialidad de las tramas protegidas.
- b) Cifrado extremo a extremo de cualquier ruta IP.
- c) Autenticación de todas las aplicaciones remotas.
- d) Anonimato universal en Internet.

**14.** Un switch debe impedir que las respuestas DHCP procedentes de puertos no autorizados lleguen a los clientes. ¿Cuál de los siguientes controles clasifica los puertos según su confianza para aplicar esa protección?

- a) DHCP snooping.
- b) LLDP.
- c) Spanning Tree.
- d) Dynamic ARP Inspection exclusivamente.

**15.** ¿Qué vulnerabilidad divulgada en 2017 se relaciona con la reinstalación de claves en intercambios WPA/WPA2?

- a) BEAST.
- b) POODLE.
- c) Heartbleed.
- d) KRACK.

**16.** ¿Qué protocolo AAA orientado a administrar equipos de red permite solicitar autorización para cada comando de una sesión?

- a) RADIUS.
- b) EAP-TLS.
- c) CHAP.
- d) TACACS+.

**17.** ¿Qué puerto UDP utiliza habitualmente IKE cuando no se requiere NAT Traversal?

- a) 500.
- b) 1194.
- c) 1701.
- d) 4500.

**18.** ¿Qué protocolo permite encapsular paquetes de distintos protocolos de red, sin proporcionar cifrado propio?

- a) TLS.
- b) GRE.
- c) ESP con cifrado autenticado.
- d) SSH.

**19.** Para investigar un incidente se quiere correlacionar lo observado en los equipos finales, en la red y en otros ámbitos de seguridad. La tecnología orientada a esa correlación es:

- a) TPM.
- b) RPKI.
- c) EFS.
- d) XDR.

**20.** ¿Qué herramienta se orienta a la detección de intrusiones basada en host?

- a) OSSEC.
- b) OpenVPN.
- c) Wireshark exclusivamente.
- d) Nmap exclusivamente.

**21.** Para publicar que un sistema autónomo está autorizado a originar un prefijo se necesita un objeto de RPKI. Seleccione el objeto apropiado:

- a) SPN.
- b) ROA.
- c) CRL exclusivamente.
- d) SLA.

**22.** Un operador contrasta los anuncios BGP con las autorizaciones de origen obtenidas de RPKI y los clasifica como válidos, inválidos o sin cobertura. El procedimiento descrito es:

- a) Validación de origen de rutas (ROV).
- b) DNSSEC.
- c) MACsec.
- d) TLS.

**23.** La organización compra el dispositivo y permite que la persona usuaria lo utilice también para fines personales autorizados. Este modelo de gestión se denomina:

- a) BYOD.
- b) COBO sin uso personal.
- c) CYOD exclusivamente.
- d) COPE.

**24.** La investigación de una alerta concluye que la actividad señalada como maliciosa era legítima. Desde el punto de vista de la detección, el resultado es:

- a) Falso positivo.
- b) Verdadero negativo.
- c) Falso negativo.
- d) Verdadero positivo.

**25.** ¿Qué intercambio IKEv2 permite crear asociaciones adicionales o renovar asociaciones existentes?

- a) CREATE_CHILD_SA.
- b) Aggressive Mode.
- c) Quick Mode.
- d) IKE_SA_INIT exclusivamente.

**26.** ¿Qué mecanismo comprueba la confianza de los componentes de arranque conforme a una política de firmas?

- a) DNSSEC.
- b) BitLocker exclusivamente.
- c) NAC exclusivamente.
- d) Secure Boot.

**27.** ¿Qué tecnología VPN trabaja sobre UDP en capa IP y utiliza claves públicas con un conjunto criptográfico predefinido?

- a) PPTP.
- b) L2TP sin IPsec.
- c) WireGuard.
- d) SSTP.

**28.** ¿Qué tipo de interfaz virtual entrega tramas Ethernet a un programa de VPN compatible?

- a) Loopback exclusivamente.
- b) TAP.
- c) TUN.
- d) VRF.

**29.** ¿Qué significan las siglas AAA en gestión de acceso a redes?

- a) Autorización, anonimato y auditoría.
- b) Autenticación, auditoría y disponibilidad.
- c) Autenticación, acceso y administración.
- d) Autenticación, autorización y contabilización.

**30.** Para saber si un paquete pertenece a una conexión ya establecida, Netfilter recurre al componente de seguimiento denominado:

- a) Conntrack.
- b) NSS.
- c) Cron.
- d) PAM.

**31.** El objetivo de la supervisión es detectar modificaciones en archivos mediante controles de integridad. Indique la herramienta asociada a esa tarea:

- a) Kea.
- b) Tripwire.
- c) Squid.
- d) StrongSwan.

**32.** Un IDS ha aprendido un patrón de comportamiento habitual y alerta ante desviaciones, en lugar de limitarse a comparar firmas conocidas. La técnica descrita es:

- a) Detección de anomalías.
- b) Detección por firmas exclusivamente.
- c) Filtrado de direcciones estáticas.
- d) Control de acceso discrecional exclusivamente.

**33.** ¿Qué arquitectura combina funciones de conectividad WAN y seguridad suministradas habitualmente desde infraestructura distribuida?

- a) SIEM.
- b) HIDS.
- c) SSE exclusivamente.
- d) SASE.

**34.** ¿Qué mecanismo de autenticación PPP utiliza desafío y respuesta?

- a) PAP.
- b) IPCP.
- c) CHAP.
- d) LCP.

**35.** ¿Qué puerto UDP se utiliza habitualmente para contabilización RADIUS?

- a) 1813.
- b) 1812.
- c) 88.
- d) 4500.

**36.** ¿Qué componente Zero Trust aplica las decisiones de acceso controlando las conexiones al recurso?

- a) Policy Enforcement Point.
- b) RIR.
- c) Policy Engine exclusivamente.
- d) DNS resolver.

**37.** ¿Qué número de protocolo IP identifica a ESP?

- a) 50.
- b) 58.
- c) 47.
- d) 51.

**38.** Dos pasarelas IPsec deben transportar el paquete IP original completo como contenido de un nuevo paquete IP. Señale el modo que lo permite:

- a) Modo principal.
- b) Modo túnel.
- c) Modo agresivo.
- d) Modo transporte exclusivamente.

**39.** ¿Qué campo de AH y ESP se utiliza para identificar la asociación de seguridad con la que se procesa el paquete?

- a) SSID.
- b) SPN.
- c) ASN.
- d) SPI.

**40.** ¿Qué mecanismo Linux valida el camino inverso de paquetes IPv4 para ayudar a evitar determinadas suplantaciones de origen?

- a) ip_forward exclusivamente.
- b) TCP keepalive.
- c) rp_filter.
- d) SLAAC.

**41.** ¿Qué término describe la propagación de un compromiso desde un sistema inicial hacia otros recursos internos?

- a) Movimiento lateral.
- b) Exfiltración exclusivamente.
- c) Reconocimiento pasivo exclusivamente.
- d) Failover.

**42.** En Linux, un administrador utiliza `nft` para consultar y gestionar las reglas de filtrado. ¿Cuál de los sistemas propuestos está administrando con ese comando?

- a) OpenVPN.
- b) firewalld exclusivamente.
- c) nftables.
- d) iptables exclusivamente.

**43.** ¿Qué término identifica una solución integrada de gestión de amenazas que reúne funciones de firewall, antimalware e IPS?

- a) VDI.
- b) RPKI.
- c) UTM.
- d) VRF.

**44.** ¿Qué RFC declara obsoleto IKEv1 y determinados algoritmos heredados?

- a) RFC 3948.
- b) RFC 7296.
- c) RFC 9395.
- d) RFC 4301.

**45.** Además de gestionar accesos, la organización quiere impedir o detectar que se transfiera información fuera de los canales autorizados. La tecnología orientada a ese objetivo es:

- a) DHCP.
- b) NTP.
- c) DLP.
- d) LDP.

**46.** ¿Qué sistema centraliza y correlaciona registros de múltiples fuentes para analizar eventos de seguridad?

- a) PKI.
- b) SIEM.
- c) SAD.
- d) SOAR exclusivamente.

**47.** ¿Qué tipo de pasarela intermedia conexiones sin requerir inspección completa de los mensajes de aplicación?

- a) Circuit-level gateway.
- b) Proxy de aplicación necesariamente.
- c) Servidor DNS autoritativo.
- d) Router sin estado exclusivamente.

**48.** Una misma infraestructura debe mantener tablas de encaminamiento virtuales separadas, no solo separar redes en capa 2. ¿Cuál de las siguientes tecnologías cumple ese requisito?

- a) LACP.
- b) VLAN exclusivamente.
- c) WPS.
- d) VRF.

**49.** ¿Qué arquitectura clásica utiliza un router de filtrado y un host bastión protegido mediante reglas?

- a) Dual-homed host sin router de filtrado.
- b) Screened subnet necesariamente.
- c) Screened host.
- d) Red plana.

**50.** ¿Qué RFC especifica Authentication Header de IPsec?

- a) RFC 4303.
- b) RFC 4301.
- c) RFC 3948.
- d) RFC 4302.

**51.** ¿Qué puerto UDP utiliza normalmente IPsec NAT Traversal para transportar ESP encapsulado?

- a) 443.
- b) 500 exclusivamente.
- c) 1723.
- d) 4500.

**52.** ¿Qué comando permite consultar las reglas nftables actualmente cargadas?

- a) `ufw status`
- b) `nft list ruleset`
- c) `nft list tables exclusivamente`
- d) `iptables -S exclusivamente`

**53.** El equipo de seguridad necesita recoger telemetría de los puestos de usuario para detectar amenazas, investigarlas y responder a ellas. Seleccione la tecnología:

- a) VPN.
- b) DLP exclusivamente.
- c) MDM exclusivamente.
- d) EDR.

**54.** ¿Qué zona perimetral permite alojar servicios publicados con acceso restringido a la red interna?

- a) Red de almacenamiento exclusivamente.
- b) Red loopback.
- c) DMZ.
- d) Red de gestión exclusivamente.

**55.** ¿Qué arquitectura utiliza clásicamente un bastión con dos interfaces sin reenvío IP directo entre ellas?

- a) Screening router exclusivamente.
- b) Dual-homed host.
- c) Bridge transparente.
- d) Screened subnet necesariamente.

**56.** Se compara un cortafuegos que evalúa paquetes aisladamente con otro que conserva información sobre cada conexión. El segundo emplea:

- a) Filtrado de paquetes sin estado.
- b) Stateful inspection.
- c) Repetidor multipuerto.
- d) ACL sin estado exclusivamente.

**57.** ¿Qué técnica defensiva redirige la resolución de dominios maliciosos a destinos controlados?

- a) DNS rebinding.
- b) DNS sinkholing.
- c) DNS tunneling.
- d) DNS cache poisoning.

**58.** ¿Qué intercambio histórico de IKEv1 negociaba asociaciones IPsec durante su segunda fase?

- a) Aggressive Mode.
- b) Main Mode.
- c) Quick Mode.
- d) IKE_AUTH.

**59.** ¿Qué infraestructura del núcleo Linux proporciona puntos de tratamiento y filtrado de paquetes?

- a) LVM.
- b) Netfilter.
- c) SELinux exclusivamente.
- d) Systemd.

**60.** Un colector de monitorización necesita recibir información de flujos IP mediante un protocolo normalizado. Señale el protocolo apropiado:

- a) TACACS+.
- b) L2TP.
- c) IPFIX.
- d) RFB.

**61.** ¿Qué publicación del NIST describe la arquitectura Zero Trust?

- a) SP 800-207.
- b) SP 800-145.
- c) SP 800-218.
- d) SP 800-61.

**62.** ¿Qué base de datos IPsec contiene los parámetros de las asociaciones de seguridad activas?

- a) SPD.
- b) PAD.
- c) RIB.
- d) SAD.

**63.** Entre las referencias de IPsec, seleccione la que define la arquitectura general de seguridad para IP, no solo el protocolo AH o ESP:

- a) RFC 4303.
- b) RFC 4302.
- c) RFC 4301.
- d) RFC 7296.

**64.** ¿Qué mecanismo histórico de autenticación PPP no aporta protección criptográfica propia de las credenciales transmitidas?

- a) EAP-TLS.
- b) PAP.
- c) CHAP.
- d) Kerberos.

**65.** ¿Qué RFC especifica Encapsulating Security Payload?

- a) RFC 2784.
- b) RFC 4303.
- c) RFC 4302.
- d) RFC 4301.

**66.** Un control de seguridad examina el tráfico en línea y, si detecta una amenaza, puede bloquearlo. La categoría de protección descrita es:

- a) Honeypot exclusivamente.
- b) IPS.
- c) NetFlow collector.
- d) IDS pasivo exclusivamente.

**67.** ¿Qué protocolo de túnel utiliza habitualmente UDP 1701 y no cifra por sí mismo?

- a) SSTP.
- b) L2TP.
- c) IKEv2.
- d) OpenVPN.

**68.** ¿Qué número de protocolo IP identifica a AH?

- a) 47.
- b) 50.
- c) 46.
- d) 51.

**69.** ¿Qué protocolo VPN histórico utiliza un canal de control TCP 1723 y una variante de GRE?

- a) L2TP.
- b) WireGuard.
- c) PPTP.
- d) SSTP.

**70.** ¿Qué componente lógico de Zero Trust decide si se concede acceso a un recurso según las políticas aplicables?

- a) Policy Engine.
- b) Policy Administrator exclusivamente.
- c) Servidor de nombres.
- d) Policy Enforcement Point exclusivamente.

**71.** Para exigir dos factores no basta con pedir dos secretos memorizados. Indique la combinación que pertenece a dos categorías diferentes:

- a) PIN y pregunta secreta.
- b) Contraseña y llave física de seguridad.
- c) Dos contraseñas independientes.
- d) Contraseña y PIN.

**72.** ¿Qué RFC define el marco Extensible Authentication Protocol?

- a) RFC 7296.
- b) RFC 3748.
- c) RFC 4251.
- d) RFC 2865.

**73.** ¿Qué método EAP admite autenticación mutua mediante certificados?

- a) CHAP.
- b) EAP-TLS.
- c) PAP.
- d) EAP-MD5.

**74.** ¿Qué característica tienen las asociaciones de seguridad AH y ESP?

- a) Son unidireccionales.
- b) No requieren parámetros criptográficos.
- c) Son siempre bidireccionales.
- d) Solo se utilizan en IPv6.

**75.** Para comprobar la norma que define la protección de tramas Ethernet mediante MACsec debe consultarse:

- a) 802.1AB.
- b) 802.1Q.
- c) 802.1X.
- d) 802.1AE.

**76.** ¿Qué mecanismo de conmutación verifica asociaciones IPv4-MAC de confianza para proteger frente a ARP poisoning?

- a) Link Aggregation.
- b) Port mirroring.
- c) DHCP relay.
- d) Dynamic ARP Inspection.

**77.** ¿Qué mecanismo de autenticación utiliza WPA3-Personal?

- a) WEP.
- b) TKIP.
- c) SAE.
- d) PAP.

**78.** ¿Qué RFC especifica TACACS+?

- a) RFC 2865.
- b) RFC 8907.
- c) RFC 4301.
- d) RFC 3748.

**79.** La prioridad en los puestos de usuario es contar con medidas de protección preventivas integradas. Indique la categoría de producto que pone el foco en esa función:

- a) EPP.
- b) XDR exclusivamente.
- c) SIEM.
- d) EDR exclusivamente.

**80.** ¿Qué tipo de VPN de operador proporciona servicios de encaminamiento IP separado sin garantizar cifrado?

- a) L2VPN exclusivamente.
- b) L3VPN.
- c) SFTP.
- d) HTTPS.

**81.** ¿Qué motor WAF puede emplear las reglas OWASP Core Rule Set?

- a) WireGuard.
- b) Zeek exclusivamente.
- c) Postfix.
- d) ModSecurity.

**82.** ¿Qué denominación histórica tenía el analizador de red Zeek?

- a) Snort.
- b) Sagan.
- c) Bro.
- d) Tripwire.

**83.** Se necesita un software de VPN que admita tanto interfaces TUN como TAP y utilice TLS en su canal de control. Seleccione la solución:

- a) WireGuard exclusivamente.
- b) PPTP.
- c) OpenVPN.
- d) GRE.

**84.** ¿Qué arquitectura clásica utiliza una subred perimetral entre redes de distinta confianza?

- a) Screened subnet.
- b) Screened host sin subred intermedia.
- c) Peer-to-peer.
- d) Host-only.

**85.** ¿Qué protocolo VPN encapsula PPP sobre HTTPS normalmente mediante TCP 443?

- a) PPTP.
- b) L2F.
- c) SSTP.
- d) GRE.

**86.** ¿Qué intercambio IKEv2 autentica normalmente a los extremos y establece la primera CHILD_SA?

- a) INFORMATIONAL.
- b) IKE_SA_INIT.
- c) IKE_AUTH.
- d) Main Mode.

**87.** El equipo quiere coordinar y automatizar procedimientos de respuesta autorizados, no limitarse a centralizar eventos. Esta función corresponde a:

- a) SOAR.
- b) MDM exclusivamente.
- c) SNMP.
- d) SIEM exclusivamente.

**88.** ¿Qué herramienta de análisis de tráfico permite examinar protocolos mediante capturas autorizadas de paquetes?

- a) Keytool.
- b) Maven.
- c) Wireshark.
- d) SFC.

**89.** ¿Qué base de datos IPsec recoge información para autorizar interlocutores?

- a) FIB.
- b) PAD.
- c) SAD.
- d) SPD.

**90.** La protección debe centrarse en la aplicación web y para ello inspeccionará el tráfico HTTP. El tipo de cortafuegos diseñado específicamente para ese uso es:

- a) NIDS pasivo exclusivamente.
- b) WAF.
- c) DLP de almacenamiento exclusivamente.
- d) NAC.

**91.** ¿Qué RFC especifica la encapsulación UDP de paquetes ESP para atravesar NAT?

- a) RFC 3948.
- b) RFC 2637.
- c) RFC 2661.
- d) RFC 2784.

**92.** ¿Qué herramienta de administración clásica de Windows ofrece el contexto advfirewall?

- a) `diskpart`
- b) `bcdedit`
- c) `netsh`
- d) `regedit`

**93.** Al documentar la negociación IKEv2 se requiere citar su especificación de la IETF. Indique el RFC:

- a) RFC 2661.
- b) RFC 7296.
- c) RFC 9395.
- d) RFC 2409.

**94.** ¿Qué término identifica la interposición de un tercero entre dos interlocutores?

- a) Repudio.
- b) Movimiento lateral exclusivamente.
- c) Man-in-the-Middle.
- d) Denegación de servicio distribuida.

**95.** ¿Qué algoritmo permite proporcionar cifrado autenticado en ESP mediante una configuración compatible?

- a) SHA-256 sin clave.
- b) CRC32.
- c) Base64.
- d) AES-GCM.

**96.** Antes de procesar un paquete, IPsec debe decidir si lo descarta, lo protege o lo permite sin protección. Las políticas que guían esa decisión se guardan en:

- a) SAD.
- b) MIB.
- c) PAD.
- d) SPD.

**97.** ¿Qué puerto UDP se utiliza habitualmente para autenticación RADIUS según RFC 2865?

- a) 49.
- b) 636.
- c) 1813.
- d) 1812.

**98.** La política corporativa requiere encaminar en general el tráfico remoto por el túnel de la VPN, conforme a su configuración, en lugar de limitarlo a redes concretas. Indique la modalidad:

- a) Full tunnel.
- b) Host-only.
- c) Proxy directo exclusivamente.
- d) Split tunnel.

**99.** ¿Qué intercambio IKEv2 negocia parámetros criptográficos y comunica nonces y contribuciones Diffie-Hellman?

- a) INFORMATIONAL.
- b) IKE_AUTH exclusivamente.
- c) IKE_SA_INIT.
- d) Quick Mode.

**100.** ¿Qué término designa una red de recursos señuelo aislados y monitorizados?

- a) Honeynet.
- b) Backbone.
- c) Extranet.
- d) Honeypot individual necesariamente.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 26 | D | 51 | D | 76 | D |
| 2 | D | 27 | C | 52 | B | 77 | C |
| 3 | A | 28 | B | 53 | D | 78 | B |
| 4 | B | 29 | D | 54 | C | 79 | A |
| 5 | B | 30 | A | 55 | B | 80 | B |
| 6 | C | 31 | B | 56 | B | 81 | D |
| 7 | D | 32 | A | 57 | B | 82 | C |
| 8 | D | 33 | D | 58 | C | 83 | C |
| 9 | D | 34 | C | 59 | B | 84 | A |
| 10 | C | 35 | A | 60 | C | 85 | C |
| 11 | A | 36 | A | 61 | A | 86 | C |
| 12 | C | 37 | A | 62 | D | 87 | A |
| 13 | A | 38 | B | 63 | C | 88 | C |
| 14 | A | 39 | D | 64 | B | 89 | B |
| 15 | D | 40 | C | 65 | B | 90 | B |
| 16 | D | 41 | A | 66 | B | 91 | A |
| 17 | A | 42 | C | 67 | B | 92 | C |
| 18 | B | 43 | C | 68 | D | 93 | B |
| 19 | D | 44 | C | 69 | C | 94 | C |
| 20 | A | 45 | C | 70 | A | 95 | D |
| 21 | B | 46 | B | 71 | B | 96 | D |
| 22 | A | 47 | A | 72 | B | 97 | D |
| 23 | D | 48 | D | 73 | B | 98 | A |
| 24 | A | 49 | C | 74 | A | 99 | C |
| 25 | A | 50 | D | 75 | D | 100 | A |
