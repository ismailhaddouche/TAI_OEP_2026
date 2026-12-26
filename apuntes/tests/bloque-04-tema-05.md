# Test IV.5. Conceptos de seguridad de los sistemas de información. Seguridad física. Seguridad lógica. Amenazas y vulnerabilidades. Técnicas criptográficas y protocolos seguros. Mecanismos de firma digital. Infraestructura física de un CPD: acondicionamiento y equipamiento. Sistemas de gestión de incidencias. Control remoto de puestos de usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Cuestionario

**1.** ¿Qué RFC contiene el perfil de certificados X.509 y listas de revocación para la PKI de Internet?

- a) RFC 6960.
- b) RFC 8446.
- c) RFC 5280.
- d) RFC 3161.

**2.** ¿Qué norma establece requisitos para un sistema de gestión de servicios de TI?

- a) ISO 9241-11.
- b) ISO/IEC 15408.
- c) ISO/IEC 20000-1.
- d) ISO/IEC 27002.

**3.** El primer objetivo tras la caída de un servicio es restaurar su funcionamiento normal; el análisis de la causa podrá hacerse después. Señale la práctica de ITIL que responde a ese objetivo:

- a) Gestión de incidencias.
- b) Gestión de problemas.
- c) Habilitación de cambios.
- d) Gestión de activos de TI.

**4.** Una salvaguarda no evita el incidente, sino que ayuda a descubrirlo mientras sucede o después de que se haya producido. Se clasifica como un control:

- a) Detectivo.
- b) Disuasorio.
- c) Preventivo.
- d) Correctivo.

**5.** En una conexión TLS se exige autenticar con certificado no solo al servidor, sino también al cliente. Esta modalidad se conoce como:

- a) STARTTLS.
- b) DTLS.
- c) mTLS.
- d) TLS con autenticación unilateral del servidor.

**6.** Conforme a FIPS 197, señale el conjunto completo de longitudes de clave admitidas por AES:

- a) 64, 128 y 256 bits.
- b) 128, 256 y 512 bits.
- c) 56, 112 y 168 bits.
- d) 128, 192 y 256 bits.

**7.** Una aplicación necesita consultar el estado de revocación de un certificado concreto, sin descargar necesariamente una lista completa. ¿Cuál de los siguientes protocolos corresponde a esa consulta?

- a) OCSP.
- b) LDAP.
- c) SAML.
- d) SFTP.

**8.** En un CPD con pasillos fríos y calientes alternos, ¿qué parte de los racks debe quedar enfrentada en un pasillo frío?

- a) Las salidas de aire de los equipos.
- b) La entrada de una fila y la salida de la fila de enfrente.
- c) Las entradas de aire de los equipos.
- d) Las entradas y salidas orientadas indistintamente.

**9.** Desde un equipo Windows se abre una sesión de escritorio remoto RDP con la configuración de puerto predeterminada. ¿Qué número corresponde al servicio?

- a) 5985.
- b) 5900.
- c) 3389.
- d) 22.

**10.** El diseño de climatización de un CPD prioriza unidades de sala que utilizan agua refrigerada frente a unidades de expansión directa. El equipo habitual en ese diseño es:

- a) CRAC de expansión directa.
- b) PDU.
- c) SAI.
- d) CRAH.

**11.** La carga de un centro de datos se alimenta normalmente a través de una cadena continua de conversión de alterna a continua y de continua a alterna. Indique el tipo de SAI:

- a) Line-interactive.
- b) Offline o standby.
- c) Online de doble conversión.
- d) SAI pasivo sin inversor.

**12.** ¿Qué solución del CCN se orienta al análisis de tráfico para detectar amenazas persistentes avanzadas?

- a) metaOLVIDO.
- b) PILAR.
- c) CARMEN.
- d) LUCÍA.

**13.** Un equipo de desarrollo necesita clasificar las debilidades de software por su tipo, con independencia de las vulnerabilidades concretas que hayan recibido un identificador CVE. ¿Qué clasificación debe consultar?

- a) CWE.
- b) EPSS.
- c) KEV.
- d) CVSS.

**14.** Un equipo necesita un componente integrado que pueda custodiar claves y vincular sus operaciones criptográficas al estado de la propia plataforma. Seleccione el componente correspondiente.

- a) PDU.
- b) TPM.
- c) NIC.
- d) IOMMU.

**15.** Un equipo quiere priorizar parches según la probabilidad de que se observe explotación de una vulnerabilidad en los próximos 30 días. Seleccione el sistema que ofrece esa estimación.

- a) CPE.
- b) CWE.
- c) EPSS.
- d) CVSS.

**16.** Al elegir un sistema de códigos de un solo uso, se requiere que el factor variable sea un contador, no la hora. Señale el estándar que cumple el requisito:

- a) HOTP.
- b) TOTP.
- c) SAML.
- d) WebAuthn.

**17.** ¿Qué catálogo identifica vulnerabilidades concretas divulgadas mediante identificadores normalizados?

- a) CWE.
- b) CVE.
- c) CPE.
- d) CVSS.

**18.** ¿Qué tipo de equipo de seguridad se centra en detección, protección y respuesta defensiva?

- a) Blue Team.
- b) Purple Team.
- c) White Team.
- d) Red Team.

**19.** ¿Qué longitud efectiva tiene la clave del algoritmo DES original, sin contar bits de paridad?

- a) 128 bits.
- b) 112 bits.
- c) 64 bits.
- d) 56 bits.

**20.** Tras aplicar las salvaguardas previstas, una parte del riesgo sigue presente y debe evaluarse. En gestión de riesgos se denomina:

- a) Amenaza acumulada.
- b) Impacto repercutido.
- c) Riesgo residual.
- d) Riesgo potencial.

**21.** ¿Qué tipo de código malicioso se propaga autónomamente entre sistemas sin necesitar infectar un programa anfitrión?

- a) Rootkit.
- b) Troyano.
- c) Gusano.
- d) Virus de archivo.

**22.** La organización necesita gestionar cuentas con privilegios elevados y sus credenciales. Indique la categoría de tecnología dedicada a esa tarea.

- a) DLP.
- b) PAM (Privileged Access Management).
- c) NAC.
- d) MDM.

**23.** ¿Qué metodología española se orienta al análisis y gestión de riesgos de sistemas de información?

- a) MÉTRICA v3.
- b) ITIL.
- c) MAGERIT.
- d) COBIT.

**24.** Antes de almacenar el verificador de cada contraseña, se incorpora una sal individual a la función de derivación. ¿Qué efecto se busca?

- a) Evitar que contraseñas iguales permitan reutilizar directamente los mismos cálculos de ataque.
- b) Elevar por sí sola el coste de adivinar una contraseña débil para que sea comparable al de una contraseña larga y aleatoria.
- c) Sustituir la función de derivación por cifrado reversible.
- d) Mantener secreta la clave pública.

**25.** Un CPD necesita tres módulos de SAI para alimentar su carga. Tiene cuatro módulos de la misma capacidad y puede perder uno sin interrumpir el suministro. ¿Qué esquema de redundancia de módulos describe el caso?

- a) N.
- b) 2N.
- c) N+1.
- d) 2N+1.

**26.** ¿Qué protocolo de administración Windows utiliza habitualmente WinRM?

- a) WS-Management.
- b) SIP.
- c) SNMP.
- d) RFB.

**27.** ¿Qué combinación de bloque y clave caracteriza al cifrador histórico IDEA?

- a) 128 bits de bloque y 64 de clave.
- b) 128 bits de bloque y 256 de clave.
- c) 64 bits de bloque y 128 de clave.
- d) 64 bits de bloque y 56 de clave.

**28.** En la infraestructura de cableado de un CPD según ANSI/TIA-942, se necesita identificar el área que alberga la distribución principal y la conexión troncal. ¿Cuál es?

- a) MDA.
- b) IDA.
- c) HDA.
- d) ZDA.

**29.** Un CPD debe poder someterse a mantenimiento sin interrumpir el servicio, pero no se exige el nivel superior de tolerancia a fallos. El nivel de Uptime Institute correspondiente es:

- a) Tier II.
- b) Tier IV.
- c) Tier III.
- d) Tier I.

**30.** ¿Qué norma establece requisitos para un sistema de gestión de seguridad de la información (SGSI)?

- a) ISO/IEC 27001.
- b) ISO/IEC 27002.
- c) ISO/IEC 20000-1.
- d) ISO/IEC 27005.

**31.** El equipo de redes y el de servidores quieren fijar compromisos internos que faciliten la prestación de un servicio común. ¿Qué clase de acuerdo deben establecer?

- a) OLA.
- b) SLA externo.
- c) SLO.
- d) RPO.

**32.** ¿Qué siglas identifican el equipo especializado en coordinación y respuesta a incidentes de seguridad informática?

- a) RADIUS.
- b) SGBD.
- c) DCIM.
- d) CSIRT.

**33.** Un cliente VNC muestra y controla un escritorio remoto. El protocolo de presentación remota en que se basa es:

- a) WS-Management.
- b) ICA.
- c) RFB.
- d) RDP.

**34.** ¿Qué método de evaluación de riesgos se conoce como Operationally Critical Threat, Asset, and Vulnerability Evaluation?

- a) MEHARI.
- b) OCTAVE.
- c) CRAMM.
- d) EBIOS.

**35.** Para soportar el fallo de una instalación eléctrica completa en un CPD se prevén dos sistemas independientes, cada uno capaz de asumir por sí mismo toda la carga necesaria. Identifique el modelo de redundancia.

- a) N-1.
- b) N.
- c) N+1.
- d) 2N.

**36.** ¿Qué puerto TCP y UDP utiliza habitualmente Kerberos para el servicio de autenticación?

- a) 1812.
- b) 88.
- c) 389.
- d) 636.

**37.** En un esquema de firma digital asimétrica, la clave con la que se genera normalmente la firma es:

- a) La clave privada del destinatario.
- b) La clave pública del firmante.
- c) La clave privada del firmante.
- d) La clave pública del destinatario.

**38.** ¿Qué solución del CCN comprueba configuraciones y cumplimiento técnico en sistemas Windows y Linux compatibles?

- a) OLVIDO.
- b) CLARA.
- c) REYES.
- d) LUCÍA.

**39.** ¿Qué término histórico describe el abuso de sistemas de telefonía?

- a) Tailgating.
- b) Pharming.
- c) Smishing.
- d) Phreaking.

**40.** Un servicio de firma requiere operar con claves privadas dentro de un dispositivo dedicado, sin exponer esas claves a la aplicación. De los propuestos, seleccione el dispositivo diseñado para esa función.

- a) SAN.
- b) HSM.
- c) PDU.
- d) KVM de consola.

**41.** ¿Qué área de distribución de cableado de un CPD según ANSI/TIA-942 cumple la función de distribución principal?

- a) ZDA.
- b) MDA.
- c) HDA.
- d) EDA.

**42.** Para consultar orientación sobre controles de seguridad de la información, en lugar de requisitos de certificación del SGSI, la referencia apropiada es:

- a) ISO/IEC 27002.
- b) ISO/IEC 27001.
- c) ISO/IEC 15408.
- d) ISO 22301.

**43.** Un centro de operaciones necesita reunir eventos de seguridad de equipos distintos y correlacionarlos. Seleccione la tecnología orientada a esa función:

- a) SIEM.
- b) SOAR.
- c) PAM.
- d) HSM.

**44.** ¿Qué esquema se utiliza para cifrado RSA con relleno probabilístico adecuado?

- a) ECDSA.
- b) EdDSA.
- c) RSA-PSS.
- d) RSA-OAEP.

**45.** ¿Qué RFC especifica el protocolo de sellado de tiempo Time-Stamp Protocol (TSP)?

- a) RFC 3161.
- b) RFC 8446.
- c) RFC 5280.
- d) RFC 6960.

**46.** Una administración consulta el catálogo KEV para comprobar qué vulnerabilidades tienen explotación conocida. ¿Quién mantiene ese catálogo?

- a) FIRST.
- b) OWASP.
- c) ENISA.
- d) CISA.

**47.** Un atacante vuelve a enviar un mensaje de autenticación válido capturado previamente para que el receptor lo acepte otra vez. ¿Qué ataque describe el caso?

- a) Flooding.
- b) Tailgating.
- c) Replay.
- d) Eavesdropping.

**48.** Un sistema de federación debe intercambiar aserciones de identidad en formato XML. Indique el estándar apropiado:

- a) JWT.
- b) SAML 2.0.
- c) TOTP.
- d) OAuth 2.0.

**49.** ¿Qué algoritmo de firma sin estado basado en funciones hash normaliza FIPS 205?

- a) ML-KEM.
- b) RSA-OAEP.
- c) ML-DSA.
- d) SLH-DSA.

**50.** ¿Cuál es la altura de una unidad de rack (1 U)?

- a) 48,26 mm.
- b) 25,4 mm.
- c) 44,45 mm.
- d) 19 mm.

**51.** ¿Qué grupos de métricas define CVSS 4.0?

- a) Impacto, probabilidad y exposición.
- b) Base, confidencialidad, integridad y disponibilidad.
- c) Base, temporales y ambientales.
- d) Base, amenaza, ambientales y suplementarias.

**52.** ¿Qué norma se asocia a Common Criteria para la evaluación de seguridad de productos TI?

- a) ISO/IEC 25010.
- b) ISO/IEC 12207.
- c) ISO/IEC 27005.
- d) ISO/IEC 15408.

**53.** Un equipo aplica la metodología MAGERIT con apoyo de una herramienta del CCN. Seleccione la solución orientada a ese análisis y gestión de riesgos:

- a) LUCÍA.
- b) CARMEN.
- c) CLARA.
- d) PILAR.

**54.** ¿Qué algoritmo de firma digital utiliza curvas de Edwards y tiene como variante Ed25519?

- a) ML-KEM.
- b) RSA-PSS.
- c) EdDSA.
- d) ECDH.

**55.** ¿Qué herramienta está específicamente orientada a evaluar vulnerabilidades conocidas de sistemas?

- a) GnuPG.
- b) Nessus.
- c) VeraCrypt.
- d) Wireshark.

**56.** El requisito es cifrar archivos concretos de un volumen NTFS, no cifrar todo el volumen. ¿Cuál de las siguientes tecnologías cumple ese requisito?

- a) LUKS.
- b) EFS.
- c) BitLocker To Go.
- d) FileVault.

**57.** ¿Qué combinación de especificaciones constituye FIDO2?

- a) SAML y SCIM.
- b) OAuth 2.0 y JWT.
- c) WebAuthn y CTAP.
- d) HOTP y TOTP.

**58.** Se combinan controles independientes en la red, en los equipos y en las aplicaciones para que un fallo no anule toda la protección. Este principio se conoce como:

- a) Seguridad por oscuridad.
- b) Centralización de privilegios.
- c) Defensa en profundidad.
- d) Autenticación única.

**59.** Antes de que se emita un certificado, la política de la PKI exige comprobar la identidad del solicitante. Indique la entidad a la que corresponde esa verificación:

- a) OCSP responder.
- b) RA.
- c) TSA.
- d) CRL.

**60.** ¿Qué indicador expresa el inverso de PUE, habitualmente como porcentaje?

- a) WUE.
- b) ERE.
- c) DCiE.
- d) CUE.

**61.** Al cifrar una imagen con un cifrador por bloques, el resultado permite distinguir formas repetidas porque bloques iguales de texto claro producen el mismo bloque cifrado bajo una misma clave. Identifique el modo responsable de ese patrón.

- a) CBC.
- b) GCM.
- c) CTR.
- d) ECB.

**62.** ¿Qué mecanismo poscuántico normaliza FIPS 203 para encapsulación de claves?

- a) ML-KEM.
- b) ECDSA.
- c) SLH-DSA.
- d) ML-DSA.

**63.** Un receptor verifica correctamente la firma de un documento transmitido sin cifrar. A pesar de la firma, un tercero que obtuvo una copia puede leer su contenido. Señale la propiedad que la firma digital no aporta por sí sola.

- a) Verificación pública.
- b) Confidencialidad.
- c) Autenticación del origen bajo una vinculación de clave fiable.
- d) Integridad verificable.

**64.** Para generar firmas RSA con un esquema probabilístico se utiliza:

- a) ECIES.
- b) RSA-PSS.
- c) RSA-OAEP.
- d) ECDH.

**65.** En una prueba biométrica, algunas personas que no son usuarias autorizadas superan la verificación. Identifique la tasa que cuantifica ese error.

- a) FAR.
- b) FTE.
- c) FRR.
- d) EER.

**66.** ¿Qué formato representa estructuras ASN.1 en una codificación binaria canónica?

- a) DER.
- b) PEM.
- c) Base64.
- d) LDIF.

**67.** ¿Qué función de resumen criptográfico está basada en Keccak?

- a) MD5.
- b) SHA-2.
- c) SHA-1.
- d) SHA-3.

**68.** ¿Qué algoritmo de firma poscuántica normaliza FIPS 204, derivado de CRYSTALS-Dilithium?

- a) SLH-DSA.
- b) ML-DSA.
- c) ECDH.
- d) ML-KEM.

**69.** El equipo busca la publicación del NIST de 2025 que guía la integración de la respuesta a incidentes en la gestión del riesgo según CSF 2.0. Indique su referencia:

- a) SP 800-218.
- b) SP 800-145.
- c) FIPS 203.
- d) SP 800-61 Rev. 3.

**70.** En gestión de servicios ITIL, varias incidencias se han resuelto individualmente, pero comparten una causa subyacente que todavía no se ha eliminado. Seleccione el término utilizado para esa causa real o potencial.

- a) Cambio.
- b) Solicitud de servicio.
- c) Evento.
- d) Problema.

**71.** Un equipo RDP debe comprobar las credenciales del usuario antes de reservar recursos para establecer toda la sesión gráfica. Seleccione el mecanismo diseñado para esa autenticación previa.

- a) NAT.
- b) NLA.
- c) NTP.
- d) NFS.

**72.** ¿Qué longitud de bloque utiliza AES en todas sus variantes normalizadas?

- a) 128 bits.
- b) 256 bits.
- c) 64 bits.
- d) 192 bits.

**73.** ¿Qué herramienta combina gestión de servicios, tickets e inventario de activos informáticos?

- a) GnuPG.
- b) OpenSSL.
- c) GLPI.
- d) Nmap.

**74.** Al firmar un documento PDF se desea utilizar el formato de firma avanzada diseñado para ese tipo de documento. Entre los propuestos corresponde:

- a) PAdES.
- b) XAdES.
- c) CAdES.
- d) PKCS#10.

**75.** ¿Qué modo de AES proporciona cifrado autenticado con datos asociados (AEAD)?

- a) CBC sin autenticación adicional.
- b) CTR sin autenticación adicional.
- c) ECB.
- d) GCM.

**76.** Una entidad necesita intercambiar información sobre ciberamenazas con otras organizaciones mediante una solución del CCN. ¿Qué herramienta está orientada a ese propósito?

- a) REYES.
- b) ADA.
- c) CLARA.
- d) ELSA.

**77.** ¿Qué algoritmo es un cifrador simétrico de flujo utilizado habitualmente junto con Poly1305?

- a) AES.
- b) RSA.
- c) ECDSA.
- d) ChaCha20.

**78.** Antes de emitir un certificado se prepara una solicitud de certificación de clave pública (CSR). Señale el estándar que define su formato:

- a) PKCS#7.
- b) PKCS#11.
- c) PKCS#12.
- d) PKCS#10.

**79.** ¿Cuál es el nivel máximo de los paquetes de garantía de evaluación EAL de Common Criteria?

- a) EAL5.
- b) EAL7.
- c) EAL6.
- d) EAL10.

**80.** ¿Qué mecanismo permite establecer un secreto compartido mediante curvas elípticas?

- a) EdDSA.
- b) ECDSA.
- c) SHA-3.
- d) ECDH.

**81.** ¿Qué tecnología se orienta a orquestar y automatizar flujos de respuesta a incidentes de seguridad?

- a) SAST.
- b) SOAR.
- c) SIEM.
- d) DLP.

**82.** A diferencia de los formatos de firma orientados a PDF o basados en CMS, el formato de firma avanzada basado en XML es:

- a) PAdES.
- b) XAdES.
- c) PKCS#12.
- d) CAdES.

**83.** Un mensaje difundido masivamente advierte de una supuesta amenaza inexistente y pide que se reenvíe a todos los contactos. ¿Qué término describe específicamente esa difusión engañosa?

- a) Smishing.
- b) Session hijacking.
- c) Pharming.
- d) Hoax.

**84.** ¿Qué término identifica una campaña dirigida y sostenida asociada a un adversario con objetivos y recursos específicos?

- a) Spam.
- b) Vishing.
- c) DDoS.
- d) APT.

**85.** ¿Qué intervalo corresponde a severidad crítica en CVSS 4.0?

- a) 9,0 a 10,0.
- b) 4,0 a 6,9.
- c) 7,0 a 8,9.
- d) 8,0 a 10,0.

**86.** En una infraestructura de clave pública, la identidad del solicitante ya se ha comprobado. Indique qué entidad firma y emite el certificado digital.

- a) Autoridad de certificación (CA).
- b) Autoridad de registro (RA).
- c) Autoridad de sellado de tiempo (TSA).
- d) Módulo de seguridad hardware (HSM).

**87.** Al ajustar el umbral biométrico se alcanza un punto en el que coinciden las tasas de falsa aceptación y falso rechazo. ¿Con qué indicador se identifica ese punto?

- a) ROC.
- b) FRR.
- c) EER.
- d) FAR.

**88.** ¿Qué protocolo proporciona transferencia de archivos a través de SSH?

- a) FTPS.
- b) TFTP.
- c) FTP sobre TLS explícito.
- d) SFTP.

**89.** ¿Qué modelo de acceso aplica políticas obligatorias, habitualmente mediante etiquetas de seguridad?

- a) RBAC.
- b) MAC.
- c) DAC.
- d) ABAC.

**90.** Para valorar la eficiencia de un CPD, se divide la energía total consumida por la que utilizan los equipos TI. El indicador calculado es:

- a) PUE.
- b) CUE.
- c) DCiE.
- d) WUE.

**91.** ¿Qué solución del CCN integró las capacidades de análisis estático de MARÍA y análisis dinámico de MARTA?

- a) INES.
- b) GLORIA.
- c) ADA.
- d) EMMA.

**92.** ¿Qué elemento distribuye alimentación eléctrica entre los equipos instalados en un rack?

- a) PDU.
- b) KVM.
- c) ODF.
- d) HBA.

**93.** ¿Qué formato de firma avanzada se basa en CMS?

- a) PAdES.
- b) XAdES.
- c) CAdES.
- d) JAdES.

**94.** El centro de soporte deriva una incidencia a un equipo con conocimientos técnicos especializados, no a un nivel directivo. ¿Cómo se clasifica este escalado?

- a) Contractual.
- b) Funcional.
- c) Jerárquico.
- d) Comercial.

**95.** ¿Qué estándar permite empaquetar certificados y claves privadas en un contenedor habitualmente protegido por contraseña?

- a) PKCS#1.
- b) PKCS#11.
- c) PKCS#12.
- d) PKCS#10.

**96.** ¿Qué función de derivación para almacenamiento de contraseñas combina características de Argon2i y Argon2d?

- a) SHA-256 sin sal.
- b) MD5.
- c) Argon2id.
- d) CRC32.

**97.** Emisor y receptor comparten una clave secreta y quieren autenticar los mensajes mediante una función hash. El mecanismo que combina ambos elementos es:

- a) HMAC.
- b) Firma RSA-PSS.
- c) Base64.
- d) Hash sin clave.

**98.** Una organización debe eliminar de forma segura metadatos de documentos antes de difundirlos. ¿Qué solución del CCN está orientada específicamente a esa tarea?

- a) metaOLVIDO.
- b) CLARA.
- c) ATENEA.
- d) PILAR.

**99.** ¿Qué término describe el acceso físico a una zona restringida aprovechando el paso de una persona autorizada sin utilizar una credencial propia?

- a) Dumpster diving.
- b) Shoulder surfing.
- c) Pharming.
- d) Tailgating.

**100.** ¿Qué término identifica herramientas destinadas a ocultar presencia o actividad maliciosa en un sistema?

- a) Hoax.
- b) Adware.
- c) Keylogger.
- d) Rootkit.

**101.** ¿Indique la afirmación FALSA con respecto al proceso de firma digital?

- a) La aplicación o dispositivo digital utilizados para la firma digital crea un resumen del documento a firmar utilizando una función hash.
- b) La aplicación cifra el documento a firmar asegurando la confidencialidad.
- c) La aplicación cifra el resumen del documento a firmar obteniendo a su vez otro documento electrónico que corresponde con la firma electrónica.
- d) Para cifrar el resumen, la aplicación utiliza la clave privada.

**102.** Indique cuál de las siguientes opciones se corresponde con el concepto de ITIL:

- a) Su origen proviene de la metodología Kaizen y ofrece a las organizaciones un instrumento útil para la sistematización de las actividades que dan soporte al ciclo de vida del software.
- b) Es una librería java, referida a la seguridad, que forma parte de la plataforma de Jakarta EE.
- c) Es una colección de mejores prácticas de gestión de servicios de tecnologías de la información.
- d) Es una metodología de análisis y gestión de riesgos de los sistemas de información.

**103.** La herramienta del CCN-CERT que permite realizar análisis estático de código dañino a través de múltiples motores antivirus y antimalware para plataformas Windows y Linux es:

- a) MARIA
- b) PILAR
- c) CLARA
- d) REYES

**104.** Para valorar el nivel de disponibilidad y seguridad de un CPD, el estándar ANSI EIA/TIA 942 estableció:

- a) Cuatro niveles, siendo TIER I el de mayor disponibilidad y TIER IV el de menor.
- b) Tres niveles, siendo TIER I el de mayor disponibilidad y TIER III el de menor.
- c) Tres niveles, siendo TIER I el de menor disponibilidad y TIER III el de mayor.
- d) Cuatro niveles, siendo TIER I el de menor disponibilidad y TIER IV el de mayor.

**105.** Señale qué afirmación es correcta con respecto a las soluciones de Ciberseguridad proporcionadas por el Centro Criptológico Nacional (CCN):

- a) CLARA, protección y trazabilidad del dato.
- b) ELENA, Simulador de Técnicas de Cibervigilancia.
- c) GLORIA, Gestión de eventos e información de seguridad.
- d) MONICA, Gestor de logs para responder ante incidentes y amenazas.

**106.** ¿Qué es ECDSA?

- a) Un algoritmo de firma.
- b) Un estándar estadounidense de cableado.
- c) Un organismo regulador internacional.
- d) Un protocolo de nivel de enlace.

**107.** ¿Cuál de las siguientes es una herramienta de ticketing para la gestión de incidentes de seguridad en las entidades del ámbito de aplicación del Esquema Nacional de Seguridad?

- a) ATENEA.
- b) MONICA.
- c) LUCIA.
- d) INES.

**108.** Indique la respuesta correcta sobre tipos de ataque a un sistema de información:

- a) El sniffing es la generación de tráfico utilizando un origen falseado.
- b) El spoofing es la captura del tráfico que circula por una red.
- c) Denegacion de servicio distribuida (DDoS) es un ataque a varios objetivos desde un solo punto, con la finalidad de degradar total o parcialmente los servicios prestados por esos recursos a sus usuarios legítimos.
- d) El barrido (“escaneo”) de puertos es un ataque que trata de obtener información básica acerca de qué servicios se ofrecen en un determinado sistema, así como otros detalles técnicos del mismo.

**109.** La herramienta del CCN que proporciona visibilidad y control sobre la red es:

- a) CARMEN.
- b) EMMA.
- c) MONICA.
- d) OLVIDO.

**110.** De acuerdo con el CCN-CERT, ¿cuál de los siguientes NO se considera un mecanismo de Autenticación Multi-Factor (MFA)?

- a) Contraseña + Token OTP (One Time Password).
- b) Escáner de Iris + Huella dactilar.
- c) Contraseña + Escáner de Iris.
- d) Tarjeta de identificación + Reconocimiento facial.

**111.** ¿Cuál de las siguientes es una base de datos de vulnerabilidades?

- a) NVD.
- b) UTM.
- c) CVDB.
- d) SCAP.

**112.** Según el estándar ANSI/TIA 942-B, la zona de un Centro de Procesamiento de Datos donde se ubican elementos finales, como un servidor o un mainframe, se denomina:

- a) MDA (Main Distribution Area).
- b) EDA (Equipment Distribution Area).
- c) HDA (Horizontal Distribution Area).
- d) IDA (Intermediate Distribution Area).

**113.** De acuerdo con el CCN-CERT, solo se autorizan los métodos de Key Exchange que proporcionen una fortaleza de seguridad de, al menos:

- a) 192 bits.
- b) 128 bits.
- c) 112 bits.
- d) 256 bits.

**114.** ¿Cuál de los siguientes es un sistema de gestión de servicios (ITSM)?

- a) RabbitMQ.
- b) Remedy/Helix.
- c) Hibernate.
- d) Snort.

**115.** ¿Cuál de las siguientes metodologías NO se corresponde a una metodología de riesgos?

- a) OCTAVE.
- b) MAGERIT.
- c) NIST SP 800-30.
- d) PRICE3.

**116.** ¿Qué es el plenum, de acuerdo con el estándar ANSI/TIA 942-B?

- a) Un compartimento donde uno o más conductos de aire están conectados y que forma parte del sistema de distribución del aire.
- b) Un conductor metálico sólido o trenzado aislado individualmente.
- c) Una unión de conductores destinada a ser permanente.
- d) Un cable utilizado para establecer conexiones en un panel de conexión.

**117.** ¿Qué tipo de cifrado es el algoritmo RSA?

- a) Un criptosistema de clave privada.
- b) Un criptosistema de clave pública.
- c) Un criptosistema lineal.
- d) Un criptosistema elipsoidal.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 31 | A | 61 | D | 91 | C |
| 2 | C | 32 | D | 62 | A | 92 | A |
| 3 | A | 33 | C | 63 | B | 93 | C |
| 4 | A | 34 | B | 64 | B | 94 | B |
| 5 | C | 35 | D | 65 | A | 95 | C |
| 6 | D | 36 | B | 66 | A | 96 | C |
| 7 | A | 37 | C | 67 | D | 97 | A |
| 8 | C | 38 | B | 68 | B | 98 | A |
| 9 | C | 39 | D | 69 | D | 99 | D |
| 10 | D | 40 | B | 70 | D | 100 | D |
| 11 | C | 41 | B | 71 | B | 101 | B |
| 12 | C | 42 | A | 72 | A | 102 | C |
| 13 | A | 43 | A | 73 | C | 103 | A |
| 14 | B | 44 | D | 74 | A | 104 | D |
| 15 | C | 45 | A | 75 | D | 105 | B |
| 16 | A | 46 | D | 76 | A | 106 | A |
| 17 | B | 47 | C | 77 | D | 107 | C |
| 18 | A | 48 | B | 78 | D | 108 | D |
| 19 | D | 49 | D | 79 | B | 109 | B |
| 20 | C | 50 | C | 80 | D | 110 | B |
| 21 | C | 51 | D | 81 | B | 111 | A |
| 22 | B | 52 | D | 82 | B | 112 | B |
| 23 | C | 53 | D | 83 | D | 113 | C |
| 24 | A | 54 | C | 84 | D | 114 | B |
| 25 | C | 55 | B | 85 | A | 115 | D |
| 26 | A | 56 | B | 86 | A | 116 | A |
| 27 | C | 57 | C | 87 | C | 117 | B |
| 28 | A | 58 | C | 88 | D |  |  |
| 29 | C | 59 | B | 89 | B |  |  |
| 30 | A | 60 | C | 90 | A |  |  |
