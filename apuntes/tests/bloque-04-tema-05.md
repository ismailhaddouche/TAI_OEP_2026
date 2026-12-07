# Test IV.5. Conceptos de seguridad de los sistemas de información. Seguridad física. Seguridad lógica. Amenazas y vulnerabilidades. Técnicas criptográficas y protocolos seguros. Mecanismos de firma digital. Infraestructura física de un CPD: acondicionamiento y equipamiento. Sistemas de gestión de incidencias. Control remoto de puestos de usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** ¿Qué RFC contiene el perfil de certificados X.509 y listas de revocación para la PKI de Internet?

- a) RFC 8446.
- b) RFC 6960.
- c) RFC 3161.
- d) RFC 5280.

**2.** ¿Qué norma establece requisitos para un sistema de gestión de servicios de TI?

- a) ISO/IEC 15408.
- b) ISO/IEC 20000-1.
- c) ISO 9241-11.
- d) ISO/IEC 27002.

**3.** El primer objetivo tras la caída de un servicio es restaurar su funcionamiento normal; el análisis de la causa podrá hacerse después. Señale la práctica de ITIL que responde a ese objetivo:

- a) Gestión de activos de TI.
- b) Gestión de incidencias.
- c) Gestión de problemas.
- d) Habilitación de cambios.

**4.** Una salvaguarda no evita el incidente, sino que ayuda a descubrirlo mientras sucede o después de que se haya producido. Se clasifica como un control:

- a) Disuasorio exclusivamente.
- b) Detectivo.
- c) Preventivo.
- d) Correctivo.

**5.** En una conexión TLS se exige autenticar con certificado no solo al servidor, sino también al cliente. Esta modalidad se conoce como:

- a) mTLS.
- b) DTLS exclusivamente.
- c) TLS con autenticación unilateral del servidor.
- d) STARTTLS necesariamente.

**6.** Conforme a FIPS 197, señale el conjunto completo de longitudes de clave admitidas por AES:

- a) 64, 128 y 256 bits.
- b) 128, 256 y 512 bits.
- c) 56, 112 y 168 bits.
- d) 128, 192 y 256 bits.

**7.** Una aplicación necesita consultar el estado de revocación de un certificado concreto, sin descargar necesariamente una lista completa. ¿Cuál de los siguientes protocolos corresponde a esa consulta?

- a) SFTP.
- b) LDAP exclusivamente.
- c) SAML.
- d) OCSP.

**8.** ¿Qué dos dimensiones añade el ENS a la tríada de confidencialidad, integridad y disponibilidad?

- a) Autorización y no repudio.
- b) Auditabilidad y portabilidad.
- c) Privacidad y resiliencia.
- d) Autenticidad y trazabilidad.

**9.** ¿Qué puerto utiliza habitualmente RDP para conexiones de escritorio remoto?

- a) 5985.
- b) 5900.
- c) 3389.
- d) 22.

**10.** El diseño de climatización de un CPD prioriza unidades de sala que utilizan agua refrigerada frente a unidades de expansión directa. El equipo habitual en ese diseño es:

- a) PDU.
- b) CRAC de expansión directa.
- c) CRAH.
- d) SAI.

**11.** La carga de un centro de datos se alimenta normalmente a través de una cadena continua de conversión de alterna a continua y de continua a alterna. Indique el tipo de SAI:

- a) Offline o standby.
- b) SAI pasivo sin inversor.
- c) Online de doble conversión.
- d) Line-interactive exclusivamente.

**12.** ¿Qué solución del CCN se orienta al análisis de tráfico para detectar amenazas persistentes avanzadas?

- a) metaOLVIDO.
- b) LUCÍA.
- c) CARMEN.
- d) PILAR.

**13.** ¿Qué base de datos de NIST enriquece registros de vulnerabilidades CVE con datos técnicos cuando están disponibles?

- a) NVD.
- b) CAPEC.
- c) KEV.
- d) EPSS.

**14.** ¿Qué componente proporciona funciones criptográficas vinculadas a la plataforma y protección de claves?

- a) IOMMU.
- b) NIC.
- c) TPM.
- d) PDU.

**15.** ¿Qué sistema estima la probabilidad de observar explotación de una vulnerabilidad durante los próximos 30 días?

- a) CPE.
- b) CVSS.
- c) CWE.
- d) EPSS.

**16.** Al elegir un sistema de códigos de un solo uso, se requiere que el factor variable sea un contador, no la hora. Señale el estándar que cumple el requisito:

- a) HOTP.
- b) WebAuthn exclusivamente.
- c) SAML.
- d) TOTP.

**17.** ¿Qué catálogo identifica vulnerabilidades concretas divulgadas mediante identificadores normalizados?

- a) CWE.
- b) CVE.
- c) CVSS.
- d) CPE.

**18.** ¿Qué tipo de equipo de seguridad se centra en detección, protección y respuesta defensiva?

- a) Red Team exclusivamente.
- b) White Team exclusivamente.
- c) Purple Team exclusivamente.
- d) Blue Team.

**19.** ¿Qué longitud efectiva tiene la clave del algoritmo DES original, sin contar bits de paridad?

- a) 64 bits.
- b) 56 bits.
- c) 128 bits.
- d) 112 bits.

**20.** Tras aplicar las salvaguardas previstas, una parte del riesgo sigue presente y debe evaluarse. En gestión de riesgos se denomina:

- a) Riesgo potencial.
- b) Amenaza acumulada.
- c) Impacto repercutido.
- d) Riesgo residual.

**21.** ¿Qué tipo de código malicioso se propaga autónomamente entre sistemas sin necesitar infectar un programa anfitrión?

- a) Virus de archivo.
- b) Troyano exclusivamente.
- c) Rootkit exclusivamente.
- d) Gusano.

**22.** ¿Qué tecnología se dedica a la administración de accesos privilegiados y sus credenciales?

- a) PAM (Privileged Access Management).
- b) MDM.
- c) DLP.
- d) NAC.

**23.** ¿Qué metodología española se orienta al análisis y gestión de riesgos de sistemas de información?

- a) COBIT exclusivamente.
- b) MÉTRICA v3.
- c) MAGERIT.
- d) ITIL.

**24.** Antes de almacenar el verificador de cada contraseña, se incorpora una sal individual a la función de derivación. ¿Qué efecto se busca?

- a) Garantizar que una contraseña débil nunca sea adivinada.
- b) Sustituir la función de derivación por cifrado reversible.
- c) Evitar que contraseñas iguales permitan reutilizar directamente los mismos cálculos de ataque.
- d) Mantener secreta la clave pública.

**25.** ¿Qué RFC publicó por primera vez la especificación de TLS 1.3 en agosto de 2018?

- a) RFC 5246.
- b) RFC 4301.
- c) RFC 8446.
- d) RFC 4253.

**26.** ¿Qué protocolo de administración Windows utiliza habitualmente WinRM?

- a) WS-Management.
- b) SNMP exclusivamente.
- c) RFB.
- d) SIP.

**27.** ¿Qué combinación de bloque y clave caracteriza al cifrador histórico IDEA?

- a) 64 bits de bloque y 128 de clave.
- b) 128 bits de bloque y 256 de clave.
- c) 64 bits de bloque y 56 de clave.
- d) 128 bits de bloque y 64 de clave.

**28.** ¿Qué área de ANSI/TIA-942 aloja los equipos finales, como servidores y almacenamiento?

- a) IDA.
- b) MDA.
- c) ZDA.
- d) EDA.

**29.** Un CPD debe poder someterse a mantenimiento sin interrumpir el servicio, pero no se exige el nivel superior de tolerancia a fallos. El nivel de Uptime Institute correspondiente es:

- a) Tier II.
- b) Tier III.
- c) Tier IV.
- d) Tier I.

**30.** ¿Qué norma establece requisitos para un sistema de gestión de seguridad de la información (SGSI)?

- a) ISO/IEC 27002.
- b) ISO/IEC 20000-1.
- c) ISO/IEC 27005.
- d) ISO/IEC 27001.

**31.** El equipo de redes y el de servidores quieren fijar compromisos internos que faciliten la prestación de un servicio común. ¿Qué clase de acuerdo deben establecer?

- a) RPO.
- b) SLO exclusivamente.
- c) SLA externo exclusivamente.
- d) OLA.

**32.** ¿Qué siglas identifican el equipo especializado en coordinación y respuesta a incidentes de seguridad informática?

- a) CSIRT.
- b) RADIUS.
- c) DCIM.
- d) SGBD.

**33.** Un cliente VNC muestra y controla un escritorio remoto. El protocolo de presentación remota en que se basa es:

- a) RDP.
- b) ICA.
- c) WS-Management.
- d) RFB.

**34.** ¿Qué método de evaluación de riesgos se conoce como Operationally Critical Threat, Asset, and Vulnerability Evaluation?

- a) MEHARI.
- b) OCTAVE.
- c) EBIOS.
- d) CRAMM.

**35.** ¿Qué diseño de redundancia duplica la capacidad necesaria mediante dos sistemas completos?

- a) 2N.
- b) N.
- c) N+1.
- d) N-1.

**36.** ¿Qué puerto TCP y UDP utiliza habitualmente Kerberos para el servicio de autenticación?

- a) 1812.
- b) 88.
- c) 389.
- d) 636.

**37.** En un esquema de firma digital asimétrica, la clave con la que se genera normalmente la firma es:

- a) La clave privada del destinatario.
- b) La clave privada del firmante.
- c) La clave pública del firmante.
- d) La clave pública del destinatario.

**38.** ¿Qué solución del CCN comprueba configuraciones y cumplimiento técnico en sistemas Windows y Linux compatibles?

- a) CLARA.
- b) REYES.
- c) OLVIDO.
- d) LUCÍA.

**39.** ¿Qué término histórico describe el abuso de sistemas de telefonía?

- a) Phreaking.
- b) Smishing.
- c) Pharming.
- d) Tailgating.

**40.** ¿Qué dispositivo especializado protege claves y realiza operaciones criptográficas en un entorno dedicado?

- a) KVM de consola.
- b) PDU.
- c) SAN.
- d) HSM.

**41.** ¿Qué área de distribución de cableado de un CPD según ANSI/TIA-942 cumple la función de distribución principal?

- a) HDA.
- b) MDA.
- c) EDA.
- d) ZDA.

**42.** Para consultar orientación sobre controles de seguridad de la información, en lugar de requisitos de certificación del SGSI, la referencia apropiada es:

- a) ISO/IEC 27001 exclusivamente.
- b) ISO 22301.
- c) ISO/IEC 27002.
- d) ISO/IEC 15408.

**43.** Un centro de operaciones necesita reunir eventos de seguridad de equipos distintos y correlacionarlos. Seleccione la tecnología orientada a esa función:

- a) PAM exclusivamente.
- b) SIEM.
- c) SOAR exclusivamente.
- d) HSM.

**44.** ¿Qué esquema se utiliza para cifrado RSA con relleno probabilístico adecuado?

- a) ECDSA.
- b) EdDSA.
- c) RSA-OAEP.
- d) RSA-PSS.

**45.** ¿Qué RFC especifica el protocolo de sellado de tiempo Time-Stamp Protocol (TSP)?

- a) RFC 8446.
- b) RFC 3161.
- c) RFC 6960.
- d) RFC 5280.

**46.** ¿Qué organismo mantiene el catálogo Known Exploited Vulnerabilities (KEV)?

- a) CISA.
- b) ENISA.
- c) FIRST.
- d) OWASP.

**47.** ¿Qué término se refiere a la redirección fraudulenta hacia un servicio falso mediante manipulación de resolución de nombres u otros mecanismos?

- a) Tailgating.
- b) Rootkit.
- c) Pharming.
- d) Flooding.

**48.** Un sistema de federación debe intercambiar aserciones de identidad en formato XML. Indique el estándar apropiado:

- a) SAML 2.0.
- b) JWT exclusivamente.
- c) TOTP.
- d) OAuth 2.0 exclusivamente.

**49.** ¿Qué algoritmo de firma sin estado basado en funciones hash normaliza FIPS 205?

- a) RSA-OAEP.
- b) ML-DSA.
- c) SLH-DSA.
- d) ML-KEM.

**50.** ¿Cuál es la altura de una unidad de rack (1 U)?

- a) 25,4 mm.
- b) 19 mm.
- c) 48,26 mm.
- d) 44,45 mm.

**51.** ¿Qué grupos de métricas define CVSS 4.0?

- a) Base, confidencialidad, integridad y disponibilidad.
- b) Impacto, probabilidad y exposición exclusivamente.
- c) Base, amenaza, ambientales y suplementarias.
- d) Base, temporales y ambientales exclusivamente.

**52.** ¿Qué norma se asocia a Common Criteria para la evaluación de seguridad de productos TI?

- a) ISO/IEC 25010.
- b) ISO/IEC 27005.
- c) ISO/IEC 12207.
- d) ISO/IEC 15408.

**53.** Un equipo aplica la metodología MAGERIT con apoyo de una herramienta del CCN. Seleccione la solución orientada a ese análisis y gestión de riesgos:

- a) CLARA.
- b) LUCÍA.
- c) PILAR.
- d) CARMEN.

**54.** ¿Qué algoritmo de firma digital utiliza curvas de Edwards y tiene como variante Ed25519?

- a) ML-KEM.
- b) RSA-PSS.
- c) ECDH.
- d) EdDSA.

**55.** ¿Qué herramienta está específicamente orientada a evaluar vulnerabilidades conocidas de sistemas?

- a) VeraCrypt.
- b) Nessus.
- c) Wireshark exclusivamente.
- d) GnuPG.

**56.** El requisito es cifrar archivos concretos de un volumen NTFS, no cifrar todo el volumen. ¿Cuál de las siguientes tecnologías cumple ese requisito?

- a) BitLocker To Go exclusivamente.
- b) FileVault.
- c) EFS.
- d) LUKS.

**57.** ¿Qué combinación de especificaciones constituye FIDO2?

- a) WebAuthn y CTAP.
- b) HOTP y TOTP.
- c) OAuth 2.0 y JWT.
- d) SAML y SCIM.

**58.** Se combinan controles independientes en la red, en los equipos y en las aplicaciones para que un fallo no anule toda la protección. Este principio se conoce como:

- a) Seguridad por oscuridad.
- b) Defensa en profundidad.
- c) Centralización de privilegios.
- d) Autenticación única.

**59.** Antes de que se emita un certificado, la política de la PKI exige comprobar la identidad del solicitante. Indique la entidad a la que corresponde esa verificación:

- a) OCSP responder exclusivamente.
- b) RA.
- c) TSA.
- d) CRL.

**60.** ¿Qué indicador expresa el inverso de PUE, habitualmente como porcentaje?

- a) ERE.
- b) CUE.
- c) WUE.
- d) DCiE.

**61.** ¿Qué modo de cifrado por bloques revela patrones al producir bloques cifrados iguales para bloques claros iguales bajo la misma clave?

- a) CTR.
- b) GCM.
- c) CBC.
- d) ECB.

**62.** ¿Qué mecanismo poscuántico normaliza FIPS 203 para encapsulación de claves?

- a) SLH-DSA.
- b) ECDSA.
- c) ML-KEM.
- d) ML-DSA.

**63.** ¿Qué propiedad no proporciona por sí sola una firma digital?

- a) Integridad verificable.
- b) Autenticación del origen bajo una vinculación de clave fiable.
- c) Verificación pública.
- d) Confidencialidad.

**64.** Para generar firmas RSA con un esquema probabilístico se utiliza:

- a) RSA-PSS.
- b) ECDH.
- c) RSA-OAEP.
- d) ECIES.

**65.** ¿Qué tasa biométrica mide la aceptación indebida de personas no autorizadas?

- a) FRR.
- b) EER.
- c) FTE.
- d) FAR.

**66.** ¿Qué formato representa estructuras ASN.1 en una codificación binaria canónica?

- a) LDIF.
- b) Base64 exclusivamente.
- c) DER.
- d) PEM.

**67.** ¿Qué función de resumen criptográfico está basada en Keccak?

- a) MD5.
- b) SHA-1.
- c) SHA-3.
- d) SHA-2.

**68.** ¿Qué algoritmo de firma poscuántica normaliza FIPS 204, derivado de CRYSTALS-Dilithium?

- a) SLH-DSA.
- b) ML-DSA.
- c) ML-KEM.
- d) ECDH.

**69.** El equipo busca la publicación del NIST de 2025 que guía la integración de la respuesta a incidentes en la gestión del riesgo según CSF 2.0. Indique su referencia:

- a) SP 800-145.
- b) SP 800-61 Rev. 3.
- c) SP 800-218.
- d) FIPS 203.

**70.** ¿Qué término ITIL designa la causa real o potencial de una o varias incidencias?

- a) Problema.
- b) Solicitud de servicio.
- c) Cambio.
- d) Evento.

**71.** ¿Qué mecanismo RDP autentica al usuario antes de establecer la sesión gráfica completa?

- a) NLA.
- b) NAT.
- c) NTP.
- d) NFS.

**72.** ¿Qué longitud de bloque utiliza AES en todas sus variantes normalizadas?

- a) 64 bits.
- b) 256 bits.
- c) 192 bits.
- d) 128 bits.

**73.** ¿Qué herramienta combina gestión de servicios, tickets e inventario de activos informáticos?

- a) Nmap.
- b) OpenSSL.
- c) GLPI.
- d) GnuPG.

**74.** Al firmar un documento PDF se desea utilizar el formato de firma avanzada diseñado para ese tipo de documento. Entre los propuestos corresponde:

- a) PAdES.
- b) XAdES.
- c) PKCS#10.
- d) CAdES.

**75.** ¿Qué modo de AES proporciona cifrado autenticado con datos asociados (AEAD)?

- a) CBC sin autenticación adicional.
- b) CTR sin autenticación adicional.
- c) ECB.
- d) GCM.

**76.** ¿Qué solución del CCN facilita la gestión federada de tickets de ciberincidentes?

- a) REYES.
- b) CARMEN.
- c) LUCÍA.
- d) CLARA.

**77.** ¿Qué algoritmo es un cifrador simétrico de flujo utilizado habitualmente junto con Poly1305?

- a) ChaCha20.
- b) AES exclusivamente como cifrador de flujo nativo.
- c) RSA.
- d) ECDSA.

**78.** Antes de emitir un certificado se prepara una solicitud de certificación de clave pública (CSR). Señale el estándar que define su formato:

- a) PKCS#12.
- b) PKCS#10.
- c) PKCS#7 exclusivamente.
- d) PKCS#11.

**79.** ¿Cuál es el nivel máximo de los paquetes de garantía de evaluación EAL de Common Criteria?

- a) EAL5.
- b) EAL7.
- c) EAL6.
- d) EAL10.

**80.** ¿Qué mecanismo permite establecer un secreto compartido mediante curvas elípticas?

- a) ECDH.
- b) SHA-3.
- c) EdDSA.
- d) ECDSA.

**81.** ¿Qué tecnología se orienta a orquestar y automatizar flujos de respuesta a incidentes de seguridad?

- a) SIEM exclusivamente.
- b) SAST.
- c) SOAR.
- d) DLP exclusivamente.

**82.** A diferencia de los formatos de firma orientados a PDF o basados en CMS, el formato de firma avanzada basado en XML es:

- a) PKCS#12.
- b) XAdES.
- c) CAdES.
- d) PAdES.

**83.** ¿Qué modalidad de ingeniería social utiliza llamadas de voz para engañar a la víctima?

- a) Vishing.
- b) Smishing.
- c) Pharming.
- d) Shoulder surfing.

**84.** ¿Qué término identifica una campaña dirigida y sostenida asociada a un adversario con objetivos y recursos específicos?

- a) APT.
- b) DDoS exclusivamente.
- c) Spam.
- d) Vishing.

**85.** ¿Qué intervalo corresponde a severidad crítica en CVSS 4.0?

- a) 4,0 a 6,9.
- b) 8,0 a 10,0.
- c) 7,0 a 8,9.
- d) 9,0 a 10,0.

**86.** En una infraestructura de clave pública, la identidad del solicitante ya se ha comprobado. Indique qué entidad firma y emite el certificado digital.

- a) Autoridad de certificación (CA).
- b) Módulo de seguridad hardware (HSM).
- c) Autoridad de sellado de tiempo (TSA).
- d) Autoridad de registro (RA).

**87.** Al ajustar el umbral biométrico se alcanza un punto en el que coinciden las tasas de falsa aceptación y falso rechazo. ¿Con qué indicador se identifica ese punto?

- a) ROC.
- b) FAR.
- c) EER.
- d) FRR.

**88.** ¿Qué protocolo proporciona transferencia de archivos a través de SSH?

- a) FTP sobre TLS explícito.
- b) TFTP.
- c) SFTP.
- d) FTPS.

**89.** ¿Qué modelo de acceso aplica políticas obligatorias, habitualmente mediante etiquetas de seguridad?

- a) MAC.
- b) DAC.
- c) ABAC exclusivamente.
- d) RBAC exclusivamente.

**90.** Para valorar la eficiencia de un CPD, se divide la energía total consumida por la que utilizan los equipos TI. El indicador calculado es:

- a) DCiE.
- b) PUE.
- c) WUE.
- d) CUE.

**91.** ¿Qué solución del CCN integró las capacidades de análisis estático de MARÍA y análisis dinámico de MARTA?

- a) EMMA.
- b) GLORIA.
- c) ADA.
- d) INES.

**92.** ¿Qué elemento distribuye alimentación eléctrica entre los equipos instalados en un rack?

- a) PDU.
- b) ODF.
- c) KVM.
- d) HBA.

**93.** ¿Qué formato de firma avanzada se basa en CMS?

- a) PAdES.
- b) JAdES.
- c) CAdES.
- d) XAdES.

**94.** El centro de soporte deriva una incidencia a un equipo con conocimientos técnicos especializados, no a un nivel directivo. ¿Cómo se clasifica este escalado?

- a) Funcional.
- b) Comercial.
- c) Jerárquico exclusivamente.
- d) Contractual exclusivamente.

**95.** ¿Qué estándar permite empaquetar certificados y claves privadas en un contenedor habitualmente protegido por contraseña?

- a) PKCS#10.
- b) PKCS#11.
- c) PKCS#1 exclusivamente.
- d) PKCS#12.

**96.** ¿Qué función de derivación para almacenamiento de contraseñas combina características de Argon2i y Argon2d?

- a) CRC32.
- b) Argon2id.
- c) SHA-256 sin sal.
- d) MD5.

**97.** Emisor y receptor comparten una clave secreta y quieren autenticar los mensajes mediante una función hash. El mecanismo que combina ambos elementos es:

- a) Base64.
- b) HMAC.
- c) Hash sin clave.
- d) Firma RSA-PSS.

**98.** ¿Qué solución del CCN se orienta a la vigilancia y control de dispositivos conectados a la infraestructura de red?

- a) PILAR.
- b) AMPARO.
- c) ATENEA.
- d) EMMA.

**99.** ¿Qué término describe el acceso físico a una zona restringida aprovechando el paso de una persona autorizada sin utilizar una credencial propia?

- a) Pharming.
- b) Tailgating.
- c) Shoulder surfing.
- d) Dumpster diving.

**100.** ¿Qué término identifica herramientas destinadas a ocultar presencia o actividad maliciosa en un sistema?

- a) Keylogger exclusivamente.
- b) Rootkit.
- c) Hoax.
- d) Adware.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 26 | A | 51 | C | 76 | C |
| 2 | B | 27 | A | 52 | D | 77 | A |
| 3 | B | 28 | D | 53 | C | 78 | B |
| 4 | B | 29 | B | 54 | D | 79 | B |
| 5 | A | 30 | D | 55 | B | 80 | A |
| 6 | D | 31 | D | 56 | C | 81 | C |
| 7 | D | 32 | A | 57 | A | 82 | B |
| 8 | D | 33 | D | 58 | B | 83 | A |
| 9 | C | 34 | B | 59 | B | 84 | A |
| 10 | C | 35 | A | 60 | D | 85 | D |
| 11 | C | 36 | B | 61 | D | 86 | A |
| 12 | C | 37 | B | 62 | C | 87 | C |
| 13 | A | 38 | A | 63 | D | 88 | C |
| 14 | C | 39 | A | 64 | A | 89 | A |
| 15 | D | 40 | D | 65 | D | 90 | B |
| 16 | A | 41 | B | 66 | C | 91 | C |
| 17 | B | 42 | C | 67 | C | 92 | A |
| 18 | D | 43 | B | 68 | B | 93 | C |
| 19 | B | 44 | C | 69 | B | 94 | A |
| 20 | D | 45 | B | 70 | A | 95 | D |
| 21 | D | 46 | A | 71 | A | 96 | B |
| 22 | A | 47 | C | 72 | D | 97 | B |
| 23 | C | 48 | A | 73 | C | 98 | D |
| 24 | C | 49 | C | 74 | A | 99 | B |
| 25 | C | 50 | D | 75 | D | 100 | B |
