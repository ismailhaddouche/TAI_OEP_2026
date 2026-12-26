# Test IV.9. Seguridad y protección en redes de comunicaciones. Seguridad perimetral. Acceso remoto seguro a redes. Redes privadas virtuales (VPN). Seguridad en el puesto del usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** ¿Qué siglas identifican un intermediario de seguridad para el acceso a servicios en la nube?

- a) CBT.
- b) CIR.
- c) CSP.
- d) CASB.

**2.** El administrador usa firewall-cmd para registrar una configuración que debe mantenerse después de que se recargue el cortafuegos. Seleccione la opción que opera sobre la configuración persistente.

- a) `--runtime-to-permanent`
- b) `--permanent`
- c) `--quiet`
- d) `--zone`

**3.** ¿Qué herramienta de configuración simplificada de cortafuegos se denomina Uncomplicated Firewall?

- a) UTM.
- b) UFW.
- c) EPP.
- d) WAF.

**4.** Una organización quiere dar acceso contextual únicamente a aplicaciones autorizadas, sin extender a los usuarios la conectividad IP general de su red interna. Señale la tecnología:

- a) RDP expuesto directamente.
- b) PPTP.
- c) ZTNA.
- d) GRE.

**5.** Al comparar la estructura de AH con la de ESP, se inspecciona el tráiler de ESP para saber cuántos bytes de relleno incluye. Seleccione el campo que indica esa cantidad.

- a) Sequence Number.
- b) Pad Length.
- c) SPI.
- d) Next Header.

**6.** Dos sedes deben enlazar sus redes mediante un túnel entre las pasarelas, en lugar de establecer accesos individuales de usuario. La modalidad de VPN es:

- a) Loopback.
- b) Site-to-site.
- c) Host-to-host.
- d) Acceso remoto individual.

**7.** Una empresa necesita aplicar políticas al tráfico de navegación de sus usuarios y filtrar sus accesos web. Indique la tecnología orientada a ese fin:

- a) SAD.
- b) SWG.
- c) HSM.
- d) VLAN.

**8.** ¿Qué utilidad permite administrar firewalld desde la línea de comandos?

- a) `ufw`
- b) `netsh`
- c) `firewall-cmd`
- d) `nft`

**9.** ¿Cuál de las siguientes propiedades no proporciona AH por sí mismo?

- a) Autenticación del origen de datos.
- b) Confidencialidad.
- c) Integridad sin conexión.
- d) Protección antirrepetición cuando se habilita.

**10.** Un servicio se queda sin recursos frente a peticiones simultáneas anómalas que provienen de numerosos orígenes distintos. Identifique la clase de amenaza que describe el incidente.

- a) Replay.
- b) DNSSEC.
- c) DDoS.
- d) ARP spoofing.

**11.** ¿Qué campo IP mutable durante el tránsito no se autentica con su valor ordinario mediante AH?

- a) Versión IP.
- b) TTL.
- c) Dirección de origen ordinaria.
- d) Identificación del protocolo superior en AH.

**12.** ¿Qué opción de iptables muestra las reglas de la tabla seleccionada mediante su representación de especificaciones?

- a) `-Z`
- b) `-X`
- c) `-F`
- d) `-S`

**13.** El cifrado de MACsec se activa en un enlace Ethernet. Entre las propiedades propuestas, la que protege en ese enlace es:

- a) Autenticación de todas las aplicaciones remotas.
- b) Cifrado extremo a extremo de cualquier ruta IP.
- c) Confidencialidad de las tramas protegidas.
- d) Anonimato universal en Internet.

**14.** Una red inalámbrica ya autentica correctamente a sus clientes. Se busca proteger determinadas tramas de gestión frente a falsificación. ¿Qué mecanismo cumple esa función?

- a) SAE.
- b) 802.1X.
- c) WPS.
- d) PMF.

**15.** ¿Qué vulnerabilidad divulgada en 2017 se relaciona con la reinstalación de claves en intercambios WPA/WPA2?

- a) BEAST.
- b) KRACK.
- c) Heartbleed.
- d) POODLE.

**16.** ¿Qué protocolo AAA orientado a administrar equipos de red permite solicitar autorización para cada comando de una sesión?

- a) EAP-TLS.
- b) CHAP.
- c) TACACS+.
- d) RADIUS.

**17.** ¿Qué puerto UDP utiliza habitualmente IKE cuando no se requiere NAT Traversal?

- a) 500.
- b) 1194.
- c) 1701.
- d) 4500.

**18.** ¿Qué protocolo permite encapsular paquetes de distintos protocolos de red, sin proporcionar cifrado propio?

- a) TLS.
- b) SSH.
- c) ESP con cifrado autenticado.
- d) GRE.

**19.** Para investigar un incidente se quiere correlacionar lo observado en los equipos finales, en la red y en otros ámbitos de seguridad. La tecnología orientada a esa correlación es:

- a) TPM.
- b) XDR.
- c) RPKI.
- d) EFS.

**20.** El equipo quiere detectar intrusiones mediante un agente que vigile la actividad de cada servidor desde el propio sistema. Entre las herramientas propuestas, ¿cuál se orienta a esa función?

- a) Wireshark.
- b) OSSEC.
- c) Nmap.
- d) OpenVPN.

**21.** Para publicar que un sistema autónomo está autorizado a originar un prefijo se necesita un objeto de RPKI. Seleccione el objeto apropiado:

- a) SLA.
- b) CRL.
- c) ROA.
- d) SPN.

**22.** Un operador contrasta los anuncios BGP con las autorizaciones de origen obtenidas de RPKI y los clasifica como válidos, inválidos o sin cobertura. El procedimiento descrito es:

- a) TLS.
- b) MACsec.
- c) Validación de origen de rutas (ROV).
- d) DNSSEC.

**23.** La organización compra el dispositivo y permite que la persona usuaria lo utilice también para fines personales autorizados. Este modelo de gestión se denomina:

- a) CYOD.
- b) BYOD.
- c) COBO sin uso personal.
- d) COPE.

**24.** La investigación de una alerta concluye que la actividad señalada como maliciosa era legítima. Desde el punto de vista de la detección, el resultado es:

- a) Verdadero positivo.
- b) Falso negativo.
- c) Verdadero negativo.
- d) Falso positivo.

**25.** ¿Qué intercambio IKEv2 permite crear asociaciones adicionales o renovar asociaciones existentes?

- a) IKE_SA_INIT.
- b) Quick Mode.
- c) Aggressive Mode.
- d) CREATE_CHILD_SA.

**26.** Dentro de una misma red de servidores se requiere que cada carga solo pueda comunicarse con los servicios concretos que necesita. ¿Qué enfoque aplica políticas de acceso a esa granularidad?

- a) Segmentación por edificio.
- b) Microsegmentación.
- c) Filtrado en el enlace de Internet.
- d) Separación de tablas de rutas por delegación.

**27.** ¿Qué tecnología VPN trabaja sobre UDP en capa IP y utiliza claves públicas con un conjunto criptográfico predefinido?

- a) SSTP.
- b) PPTP.
- c) L2TP sin IPsec.
- d) WireGuard.

**28.** ¿Qué tipo de interfaz virtual entrega tramas Ethernet a un programa de VPN compatible?

- a) Loopback.
- b) TAP.
- c) TUN.
- d) VRF.

**29.** ¿Qué significan las siglas AAA en gestión de acceso a redes?

- a) Autenticación, auditoría y disponibilidad.
- b) Autenticación, acceso y administración.
- c) Autorización, anonimato y auditoría.
- d) Autenticación, autorización y contabilización.

**30.** Para saber si un paquete pertenece a una conexión ya establecida, Netfilter recurre al componente de seguimiento denominado:

- a) Cron.
- b) Conntrack.
- c) NSS.
- d) PAM.

**31.** El objetivo de la supervisión es detectar modificaciones en archivos mediante controles de integridad. Indique la herramienta asociada a esa tarea:

- a) Kea.
- b) StrongSwan.
- c) Squid.
- d) Tripwire.

**32.** Un IDS ha aprendido un patrón de comportamiento habitual y alerta ante desviaciones, en lugar de limitarse a comparar firmas conocidas. La técnica descrita es:

- a) Filtrado de direcciones estáticas.
- b) Control de acceso discrecional.
- c) Detección por firmas.
- d) Detección de anomalías.

**33.** ¿Qué arquitectura combina funciones de conectividad WAN y seguridad suministradas habitualmente desde infraestructura distribuida?

- a) HIDS.
- b) SSE.
- c) SASE.
- d) SIEM.

**34.** ¿Qué mecanismo de autenticación PPP utiliza desafío y respuesta?

- a) CHAP.
- b) LCP.
- c) PAP.
- d) IPCP.

**35.** ¿Qué puerto UDP se utiliza habitualmente para contabilización RADIUS?

- a) 1812.
- b) 1813.
- c) 4500.
- d) 88.

**36.** En una arquitectura Zero Trust un componente decide el acceso conforme a las políticas y otro controla la conexión para hacer cumplir esa decisión. Seleccione el componente lógico encargado de aplicar la decisión.

- a) RIR.
- b) Policy Enforcement Point.
- c) DNS resolver.
- d) Policy Engine.

**37.** Un analizador muestra el campo Protocolo de un paquete IPv4 de IPsec. Seleccione el valor que identifica a ESP.

- a) 47.
- b) 58.
- c) 50.
- d) 51.

**38.** Dos pasarelas IPsec deben transportar el paquete IP original completo como contenido de un nuevo paquete IP. Señale el modo que lo permite:

- a) Modo principal.
- b) Modo túnel.
- c) Modo agresivo.
- d) Modo transporte.

**39.** Al recibir un paquete IPsec, el destinatario debe localizar la asociación de seguridad con la que comprobarlo. Indique el campo de AH y ESP que permite identificarla.

- a) ASN.
- b) SSID.
- c) SPI.
- d) SPN.

**40.** ¿Qué mecanismo Linux valida el camino inverso de paquetes IPv4 para ayudar a evitar determinadas suplantaciones de origen?

- a) rp_filter.
- b) SLAAC.
- c) ip_forward.
- d) TCP keepalive.

**41.** Un equipo de respuesta investiga un incidente que comenzó en una estación de trabajo y se extendió desde ella a otros sistemas internos. Seleccione el término que designa esa propagación.

- a) Reconocimiento pasivo.
- b) Failover.
- c) Exfiltración.
- d) Movimiento lateral.

**42.** En Linux, un administrador utiliza `nft` para consultar y gestionar las reglas de filtrado. ¿Cuál de los sistemas propuestos está administrando con ese comando?

- a) nftables.
- b) iptables.
- c) OpenVPN.
- d) firewalld.

**43.** ¿Qué término identifica una solución integrada de gestión de amenazas que reúne funciones de firewall, antimalware e IPS?

- a) UTM.
- b) RPKI.
- c) VRF.
- d) VDI.

**44.** ¿Qué RFC declara obsoleto IKEv1 y determinados algoritmos heredados?

- a) RFC 4301.
- b) RFC 7296.
- c) RFC 9395.
- d) RFC 3948.

**45.** Además de gestionar accesos, la organización quiere impedir o detectar que se transfiera información fuera de los canales autorizados. La tecnología orientada a ese objetivo es:

- a) NTP.
- b) DLP.
- c) DHCP.
- d) LDP.

**46.** Un cortafuegos aplica la primera regla coincidente. Una regla permite HTTPS desde toda una subred y la siguiente deniega HTTPS desde uno de sus equipos. ¿Qué ocurrirá con el tráfico de ese equipo que coincida con ambas reglas?

- a) Se denegará porque prevalece la regla con el origen más específico.
- b) Se denegará porque las reglas de denegación tienen prioridad.
- c) Se denegará porque dos reglas coincidentes anulan el permiso.
- d) Se permitirá porque la primera regla aplicable concede el acceso.

**47.** ¿Qué tipo de pasarela tiene como función característica intermediar conexiones a nivel de transporte, sin interpretar los mensajes en el protocolo de aplicación?

- a) Router sin estado.
- b) Servidor DNS autoritativo.
- c) Circuit-level gateway.
- d) Proxy de aplicación.

**48.** Una misma infraestructura debe mantener tablas de encaminamiento virtuales separadas, no solo separar redes en capa 2. ¿Cuál de las siguientes tecnologías cumple ese requisito?

- a) WPS.
- b) LACP.
- c) VLAN.
- d) VRF.

**49.** ¿Qué arquitectura clásica sitúa un host bastión detrás de un router de filtrado, dentro de la red interna y sin crear una subred perimetral independiente?

- a) Dual-homed host sin router de filtrado.
- b) Screened host.
- c) Screened subnet.
- d) Red plana.

**50.** ¿Qué RFC especifica Authentication Header de IPsec?

- a) RFC 4303.
- b) RFC 3948.
- c) RFC 4302.
- d) RFC 4301.

**51.** ¿Qué puerto UDP utiliza normalmente IPsec NAT Traversal para transportar ESP encapsulado?

- a) 443.
- b) 500.
- c) 1723.
- d) 4500.

**52.** ¿Qué comando permite consultar las reglas nftables actualmente cargadas?

- a) `ufw status`
- b) `nft list tables`
- c) `nft list ruleset`
- d) `iptables -S`

**53.** El equipo de seguridad necesita recoger telemetría de los puestos de usuario para detectar amenazas, investigarlas y responder a ellas. Seleccione la tecnología:

- a) DLP.
- b) EDR.
- c) VPN.
- d) MDM.

**54.** Un servicio accesible desde Internet necesita quedar en un segmento separado de los equipos internos. Seleccione la zona perimetral diseñada para ese alojamiento.

- a) Red de almacenamiento.
- b) Red loopback.
- c) DMZ.
- d) Red de gestión.

**55.** ¿Qué arquitectura utiliza clásicamente un bastión con dos interfaces sin reenvío IP directo entre ellas?

- a) Screened subnet.
- b) Screening router.
- c) Bridge transparente.
- d) Dual-homed host.

**56.** Se compara un cortafuegos que evalúa paquetes aisladamente con otro que conserva información sobre cada conexión. El segundo emplea:

- a) ACL sin estado.
- b) Repetidor multipuerto.
- c) Stateful inspection.
- d) Filtrado de paquetes sin estado.

**57.** ¿Qué técnica defensiva redirige la resolución de dominios maliciosos a destinos controlados?

- a) DNS tunneling.
- b) DNS sinkholing.
- c) DNS rebinding.
- d) DNS cache poisoning.

**58.** ¿Qué intercambio histórico de IKEv1 negociaba asociaciones IPsec durante su segunda fase?

- a) Aggressive Mode.
- b) Quick Mode.
- c) Main Mode.
- d) IKE_AUTH.

**59.** ¿Qué infraestructura del núcleo Linux proporciona puntos de tratamiento y filtrado de paquetes?

- a) Netfilter.
- b) LVM.
- c) SELinux.
- d) Systemd.

**60.** En una VPN entre dos pasarelas, la selección del tráfico que debe cifrarse se hace mediante selectores de origen y destino, sin enviar los paquetes a una interfaz de túnel asociada a una ruta. ¿Qué configuración describe el caso?

- a) VPN basada en rutas.
- b) VPN host-to-host.
- c) VPN basada en políticas.
- d) VPN de acceso remoto de usuario.

**61.** ¿Qué publicación del NIST describe la arquitectura Zero Trust?

- a) SP 800-145.
- b) SP 800-207.
- c) SP 800-61.
- d) SP 800-218.

**62.** ¿Qué base de datos IPsec contiene los parámetros de las asociaciones de seguridad activas?

- a) RIB.
- b) SPD.
- c) PAD.
- d) SAD.

**63.** Entre las referencias de IPsec, seleccione la que define la arquitectura general de seguridad para IP, no solo el protocolo AH o ESP:

- a) RFC 7296.
- b) RFC 4303.
- c) RFC 4302.
- d) RFC 4301.

**64.** ¿Qué mecanismo histórico de autenticación PPP no aporta protección criptográfica propia de las credenciales transmitidas?

- a) PAP.
- b) EAP-TLS.
- c) CHAP.
- d) Kerberos.

**65.** ¿Qué RFC especifica Encapsulating Security Payload?

- a) RFC 4301.
- b) RFC 2784.
- c) RFC 4302.
- d) RFC 4303.

**66.** Un control de seguridad examina el tráfico en línea y, si detecta una amenaza, puede bloquearlo. La categoría de protección descrita es:

- a) IPS.
- b) IDS pasivo.
- c) Honeypot.
- d) NetFlow collector.

**67.** ¿Qué protocolo de túnel utiliza habitualmente UDP 1701 y no cifra por sí mismo?

- a) SSTP.
- b) OpenVPN.
- c) IKEv2.
- d) L2TP.

**68.** ¿Qué número de protocolo IP identifica a AH?

- a) 51.
- b) 47.
- c) 50.
- d) 46.

**69.** ¿Qué protocolo VPN histórico utiliza un canal de control TCP 1723 y una variante de GRE?

- a) PPTP.
- b) WireGuard.
- c) L2TP.
- d) SSTP.

**70.** En Zero Trust, un componente evalúa la identidad, el estado del dispositivo y las políticas antes de permitir o denegar el acceso solicitado a un recurso. Seleccione el componente lógico que toma esa decisión, en lugar de limitarse a hacerla cumplir.

- a) Policy Administrator.
- b) Servidor de nombres.
- c) Policy Enforcement Point.
- d) Policy Engine.

**71.** Para autenticar a quienes acceden a una aplicación remota se necesita que la credencial quede vinculada al sitio legítimo y resista la suplantación de ese sitio por phishing. ¿Qué mecanismo de la lista ofrece esa propiedad?

- a) Contraseña con código por SMS.
- b) Contraseña con código TOTP.
- c) Contraseña acompañada de un PIN memorizado.
- d) WebAuthn con clave de seguridad.

**72.** ¿Qué RFC define el marco Extensible Authentication Protocol?

- a) RFC 4251.
- b) RFC 3748.
- c) RFC 7296.
- d) RFC 2865.

**73.** ¿Qué método EAP admite autenticación mutua mediante certificados?

- a) PAP.
- b) CHAP.
- c) EAP-TLS.
- d) EAP-MD5.

**74.** Se requiere tráfico protegido mediante ESP en sentido A→B y también B→A. La propiedad de las asociaciones de seguridad AH y ESP que obliga a tratarlas por separado en ambos sentidos es:

- a) Son unidireccionales.
- b) No requieren parámetros criptográficos.
- c) Son bidireccionales.
- d) Están definidas para IPv6, con exclusión de IPv4.

**75.** Para comprobar la norma que define la protección de tramas Ethernet mediante MACsec debe consultarse:

- a) 802.1X.
- b) 802.1AE.
- c) 802.1Q.
- d) 802.1AB.

**76.** Un administrador necesita acceder por RDP a varios equipos internos sin publicar el puerto RDP de cada uno en Internet. ¿Qué componente intermedia específicamente esas sesiones según una política de acceso?

- a) Un proxy HTTP de salida.
- b) Un servidor de nombres autoritativo.
- c) Una pasarela de Escritorio remoto.
- d) Un servidor de archivos de la red interna.

**77.** ¿Qué mecanismo de autenticación utiliza WPA3-Personal?

- a) WEP.
- b) SAE.
- c) PAP.
- d) TKIP.

**78.** ¿Qué RFC especifica TACACS+?

- a) RFC 4301.
- b) RFC 8907.
- c) RFC 2865.
- d) RFC 3748.

**79.** La prioridad en los puestos de usuario es contar con medidas de protección preventivas integradas. Indique la categoría de producto que pone el foco en esa función:

- a) EDR.
- b) EPP.
- c) SIEM.
- d) XDR.

**80.** ¿Qué tipo de VPN de operador proporciona servicios de encaminamiento IP separado sin garantizar cifrado?

- a) SFTP.
- b) HTTPS.
- c) L2VPN.
- d) L3VPN.

**81.** ¿Qué motor WAF puede emplear las reglas OWASP Core Rule Set?

- a) Postfix.
- b) ModSecurity.
- c) WireGuard.
- d) Zeek.

**82.** ¿Qué denominación histórica tenía el analizador de red Zeek?

- a) Snort.
- b) Bro.
- c) Sagan.
- d) Tripwire.

**83.** ¿Qué software servidor VPN ofrece un protocolo propio además de compatibilidad con OpenVPN, SSTP y L2TP/IPsec?

- a) WireGuard.
- b) OpenVPN.
- c) SoftEther VPN.
- d) strongSwan.

**84.** Una organización quiere publicar servidores en una red distinta de la red interna, con políticas de filtrado diferenciadas entre la red externa, esa red de servidores y la red interna. Seleccione la arquitectura clásica correspondiente.

- a) Screened subnet.
- b) Host-only.
- c) Peer-to-peer.
- d) Screened host sin subred intermedia.

**85.** ¿Qué protocolo VPN encapsula PPP sobre HTTPS normalmente mediante TCP 443?

- a) L2F.
- b) SSTP.
- c) PPTP.
- d) GRE.

**86.** ¿Qué intercambio IKEv2 autentica normalmente a los extremos y establece la primera CHILD_SA?

- a) IKE_SA_INIT.
- b) INFORMATIONAL.
- c) IKE_AUTH.
- d) Main Mode.

**87.** Se confirma que un puesto comprometido intenta comunicarse con otros equipos de la red. ¿Qué actuación corresponde a la fase de contención inmediata?

- a) Reinstalar el puesto para eliminar la causa de la infección.
- b) Volver a integrar el puesto cuando se compruebe su funcionamiento.
- c) Aislar el puesto de la red conservando las evidencias.
- d) Revisar el procedimiento tras el cierre de la incidencia.

**88.** ¿Qué herramienta de análisis de tráfico permite examinar protocolos mediante capturas autorizadas de paquetes?

- a) SFC.
- b) Wireshark.
- c) Maven.
- d) Keytool.

**89.** ¿Qué base de datos IPsec recoge información para autorizar interlocutores?

- a) PAD.
- b) SPD.
- c) SAD.
- d) FIB.

**90.** La protección debe centrarse en la aplicación web y para ello inspeccionará el tráfico HTTP. El tipo de cortafuegos diseñado específicamente para ese uso es:

- a) NAC.
- b) WAF.
- c) DLP de almacenamiento.
- d) NIDS pasivo.

**91.** ¿Qué RFC especifica la encapsulación UDP de paquetes ESP para atravesar NAT?

- a) RFC 2784.
- b) RFC 3948.
- c) RFC 2637.
- d) RFC 2661.

**92.** ¿Qué herramienta de administración clásica de Windows ofrece el contexto advfirewall?

- a) `bcdedit`
- b) `regedit`
- c) `diskpart`
- d) `netsh`

**93.** Al documentar la negociación IKEv2 se requiere citar su especificación de la IETF. Indique el RFC:

- a) RFC 7296.
- b) RFC 2661.
- c) RFC 9395.
- d) RFC 2409.

**94.** ¿Qué término identifica la interposición de un tercero entre dos interlocutores?

- a) Denegación de servicio distribuida.
- b) Movimiento lateral.
- c) Repudio.
- d) Man-in-the-Middle.

**95.** ¿Qué algoritmo permite proporcionar cifrado autenticado en ESP mediante una configuración compatible?

- a) CRC32.
- b) AES-GCM.
- c) SHA-256 sin clave.
- d) Base64.

**96.** Antes de procesar un paquete, IPsec debe decidir si lo descarta, lo protege o lo permite sin protección. Las políticas que guían esa decisión se guardan en:

- a) PAD.
- b) SPD.
- c) SAD.
- d) MIB.

**97.** ¿Qué puerto UDP se utiliza habitualmente para autenticación RADIUS según RFC 2865?

- a) 1812.
- b) 1813.
- c) 49.
- d) 636.

**98.** La política corporativa requiere encaminar en general el tráfico remoto por el túnel de la VPN, conforme a su configuración, en lugar de limitarlo a redes concretas. Indique la modalidad:

- a) Split tunnel.
- b) Proxy directo.
- c) Full tunnel.
- d) Host-only.

**99.** ¿Qué intercambio IKEv2 negocia parámetros criptográficos y comunica nonces y contribuciones Diffie-Hellman?

- a) IKE_AUTH.
- b) Quick Mode.
- c) IKE_SA_INIT.
- d) INFORMATIONAL.

**100.** ¿Qué término designa una red de recursos señuelo aislados y monitorizados?

- a) Honeypot individual.
- b) Extranet.
- c) Honeynet.
- d) Backbone.

**101.** En relación con las VPN de nivel de enlace, ¿cuál de los siguientes protocolos NO se utiliza para la implementación de dicha VPN?

- a) PPTP (Point-to-Point Tunneling Protocol).
- b) L2F (Layer Two Forwarding).
- c) L2TP (Layer Two Tunneling Protocol).
- d) P2TP (Point two Tunneling Protocol).

**102.** ¿Qué es un portal cautivo?

- a) Un sitio web bloqueado por un ransomware, cuyo acceso no se recupera hasta que se paga un rescate.
- b) Una página o aplicación web con acceso limitado, generalmente en fase de pruebas como paso previo a ponerse en producción.
- c) Un sitio web que no cumple los criterios del nivel AA de WCAG.
- d) Una página web que gestiona el acceso de los usuarios a una red, generalmente inalámbrica.

**103.** Entre los protocolos que puede usar una VPN para proporcionar cifrado NO se encuentra:

- a) PPTP/MPPE
- b) IPSec
- c) L2TP/IPSec
- d) KSEC 1.1

**104.** Indique cuáles son los diferentes tipos de configuración contemplados para WPS:

- a) PIN, PBC, USB
- b) PIN, NFC, USB
- c) PIN, USB
- d) PIN, PBC, NFC, USB

**105.** ¿Cuál de los siguientes ataques consiste en suplantar a una entidad legítima por medio de llamadas telefónicas?

- a) Pharming.
- b) Smishing.
- c) Vishing.
- d) Whaling.

**106.** La creación de un señuelo atractivo para potenciales atacantes con el objetivo de aprender sus ataques y poder prevenirlos o defenderlos en el futuro se hace mediante un:

- a) IPS.
- b) SIEM.
- c) IDS.
- d) Honeypot.

**107.** Dentro de las amenazas dirigidas al puesto del usuario, ¿en qué consiste la técnica de "Pharming" para la obtención ilícita de credenciales?

- a) En la alteración del proceso de resolución de nombres (fichero hosts o caché DNS) para redirigir al usuario a una página web falsa, incluso si este escribe la dirección correcta en el navegador.
- b) En el envío masivo de correos electrónicos suplantando la identidad de una entidad financiera para que el usuario pinche en un enlace malicioso.
- c) En la instalación de un programa malicioso que registra todas las pulsaciones de teclas realizadas en un dispositivo infectado.
- d) En el uso de técnicas de ingeniería social telefónica con las que se suplanta la identidad de una empresa, organización o persona de confianza, con el fin de obtener información personal y sensible.

**108.** En el diseño de una arquitectura de red segura, ¿qué configuración perimetral permite aislar los servidores que ofrecen servicios al exterior, impidiendo que una intrusión en estos comprometa directamente la red interna?

- a) La implementación de una red privada virtual (VPN) de acceso remoto para todos los usuarios externos.
- b) La creación de una zona desmilitarizada (DMZ) mediante el uso de cortafuegos que segmenten el tráfico.
- c) El uso de un único sistema de detección de intrusiones (IDS) configurado en modo promiscuo en el núcleo de la red.
- d) La asignación de direcciones IP públicas directamente a los terminales de los usuarios internos.

**109.** Según las recomendaciones del CCN-CERT sobre seguridad en redes privadas virtuales, ¿qué nombre recibe el túnel de red seguro que opera en la capa de red y que se implementa como un kernel de interfaz virtual de red para Linux?

- a) MACsec.
- b) IKEV2.
- c) EAPoL.
- d) WireGuard.

**110.** Señale cuál es un estándar que especifica un conjunto de protocolos que proporcionan medidas de seguridad para la protección de los datos en la capa de enlace de redes de área local tipo Ethernet, conocido como MAC Security:

- a) IEEE 802.1AE
- b) IEEE 802.1AP
- c) IEEE 802.1AF
- d) IEEE 802.1AZ

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 29 | D | 57 | B | 85 | B |
| 2 | B | 30 | B | 58 | B | 86 | C |
| 3 | B | 31 | D | 59 | A | 87 | C |
| 4 | C | 32 | D | 60 | C | 88 | B |
| 5 | B | 33 | C | 61 | B | 89 | A |
| 6 | B | 34 | A | 62 | D | 90 | B |
| 7 | B | 35 | B | 63 | D | 91 | B |
| 8 | C | 36 | B | 64 | A | 92 | D |
| 9 | B | 37 | C | 65 | D | 93 | A |
| 10 | C | 38 | B | 66 | A | 94 | D |
| 11 | B | 39 | C | 67 | D | 95 | B |
| 12 | D | 40 | A | 68 | A | 96 | B |
| 13 | C | 41 | D | 69 | A | 97 | A |
| 14 | D | 42 | A | 70 | D | 98 | C |
| 15 | B | 43 | A | 71 | D | 99 | C |
| 16 | C | 44 | C | 72 | B | 100 | C |
| 17 | A | 45 | B | 73 | C | 101 | D |
| 18 | D | 46 | D | 74 | A | 102 | D |
| 19 | B | 47 | C | 75 | B | 103 | D |
| 20 | B | 48 | D | 76 | C | 104 | D |
| 21 | C | 49 | B | 77 | B | 105 | C |
| 22 | C | 50 | C | 78 | B | 106 | D |
| 23 | D | 51 | D | 79 | B | 107 | A |
| 24 | D | 52 | C | 80 | D | 108 | B |
| 25 | D | 53 | B | 81 | B | 109 | D |
| 26 | B | 54 | C | 82 | B | 110 | A |
| 27 | D | 55 | D | 83 | C |  |  |
| 28 | B | 56 | C | 84 | A |  |  |
