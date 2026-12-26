# Anexo explicativo de tests · IV.5. Conceptos de seguridad de los sistemas de información. Seguridad física. Seguridad lógica. Amenazas y vulnerabilidades. Técnicas criptográficas y protocolos seguros. Mecanismos de firma digital. Infraestructura física de un CPD: acondicionamiento y equipamiento. Sistemas de gestión de incidencias. Control remoto de puestos de usuario.

[Cuestionario y solucionario](../bloque-04-tema-05.md)

## Pregunta 1 · C

El RFC 5280 adapta X.509 a la infraestructura de clave pública (PKI) de Internet. Define el perfil de los certificados y de las listas de revocación (CRL), además de las reglas de validación de la cadena. [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html) · [Bloque IV, tema 5, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#72-infraestructura-de-clave-pública).

## Pregunta 2 · C

ISO/IEC 20000-1 contiene los requisitos para establecer, mantener y mejorar un sistema de gestión de servicios. El alcance incluye la planificación, la entrega y la mejora de los servicios. [ISO/IEC 20000-1](https://www.iso.org/standard/70636.html) · [Bloque IV, tema 5, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#91-gestión-de-servicios).

## Pregunta 3 · A

La gestión de incidencias busca recuperar el nivel normal de servicio cuanto antes. La investigación de la causa y la prevención de recurrencias corresponden a la gestión de problemas. [Bloque IV, tema 5, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#91-gestión-de-servicios).

## Pregunta 4 · A

Un control detectivo aporta indicios de que un incidente se está produciendo o ya se produjo. Una alarma de acceso ilustra esa función al avisar cuando se registra un evento. [Bloque IV, tema 5, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#13-controles-y-principios).

## Pregunta 5 · C

TLS mutuo (mTLS) autentica los dos extremos mediante certificados. Al solicitar el certificado del cliente, el servidor puede verificar su identidad y la prueba de posesión de la clave correspondiente. [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [Bloque IV, tema 5, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#6-protocolos-seguros).

## Pregunta 6 · D

AES admite claves de 128, 192 y 256 bits, que dan nombre a AES-128, AES-192 y AES-256. El bloque de datos mide 128 bits en las tres variantes. [NIST FIPS 197](https://csrc.nist.gov/pubs/fips/197/final) · [Bloque IV, tema 5, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#52-criptografía-simétrica).

## Pregunta 7 · A

OCSP consulta el estado de un certificado individual mediante un respondedor que devuelve un resultado firmado. Así se puede conocer su estado de revocación sin obtener la lista CRL completa. [RFC 6960](https://www.rfc-editor.org/rfc/rfc6960.html) · [Bloque IV, tema 5, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#72-infraestructura-de-clave-pública).

## Pregunta 8 · C

Las entradas de aire se sitúan frente al suministro frío. Las salidas se orientan al pasillo caliente para separar las dos corrientes. [Bloque IV, tema 5, § 8.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#83-climatización-y-protección-ambiental).

## Pregunta 9 · C

El servicio de Escritorio remoto de Windows escucha de forma predeterminada en el puerto 3389. La asignación es configurable y RDP puede utilizar TCP y UDP según el despliegue. [Microsoft Learn, puerto de Escritorio remoto](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/change-listening-port) · [Bloque IV, tema 5, § 10.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#101-tecnologías).

## Pregunta 10 · D

Una unidad CRAH (Computer Room Air Handler) utiliza habitualmente una batería de intercambio alimentada por agua refrigerada. Las unidades CRAC de expansión directa enfrían el aire con un circuito de refrigerante. [Bloque IV, tema 5, § 8.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#83-climatización-y-protección-ambiental).

## Pregunta 11 · C

En un SAI en línea de doble conversión, el rectificador transforma la corriente alterna en continua y el inversor vuelve a generar corriente alterna para la carga. Esa cadena es el camino normal de alimentación. [Bloque IV, tema 5, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#82-alimentación-eléctrica).

## Pregunta 12 · C

CARMEN analiza tráfico de red para identificar anomalías asociadas a amenazas persistentes avanzadas. La información obtenida ayuda a investigar indicios de compromiso en la organización. [CCN-CERT, CARMEN](https://www.ccn-cert.cni.es/es/soluciones-seguridad/carmen.html) · [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn).

## Pregunta 13 · A

La National Vulnerability Database (NVD) de NIST incorpora registros CVE y puede añadir información como métricas de severidad y productos afectados. Su contribución es el enriquecimiento de los datos técnicos disponibles. [NIST, NVD](https://nvd.nist.gov/general) · [Bloque IV, tema 5, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#43-identificación-y-valoración).

## Pregunta 14 · B

El Trusted Platform Module (TPM) ofrece operaciones criptográficas y permite proteger claves vinculadas a la plataforma. Los sistemas pueden emplearlo para respaldar el cifrado y verificar el estado de arranque. [Microsoft Learn, TPM](https://learn.microsoft.com/en-us/windows/security/hardware-security/tpm/trusted-platform-module-overview) · [Bloque IV, tema 5, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#32-protección-de-sistemas-y-datos).

## Pregunta 15 · C

EPSS (Exploit Prediction Scoring System) estima la probabilidad de observar actividad de explotación de un CVE en los próximos 30 días. CVSS expresa severidad y proporciona información complementaria para priorizar. [FIRST, EPSS](https://www.first.org/epss/) · [Bloque IV, tema 5, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#43-identificación-y-valoración).

## Pregunta 16 · A

HOTP utiliza un contador como factor móvil de la contraseña de un solo uso. TOTP aplica el mismo principio con un contador derivado del tiempo. [RFC 4226, HOTP](https://www.rfc-editor.org/rfc/rfc4226.html) · [Bloque IV, tema 5, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#33-federación-de-identidades).

## Pregunta 17 · B

CVE asigna identificadores únicos a vulnerabilidades divulgadas para que fabricantes y bases de datos puedan referirse a la misma entrada. El registro identifica la vulnerabilidad y puede enlazar a información adicional. [CVE Program](https://www.cve.org/About/Overview) · [Bloque IV, tema 5, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#43-identificación-y-valoración).

## Pregunta 18 · A

El Blue Team realiza labores defensivas, como monitorizar, detectar amenazas y contener incidentes. Sus observaciones permiten comprobar la eficacia de los controles. [Bloque IV, tema 5, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#45-auditoría-y-equipos-de-seguridad).

## Pregunta 19 · D

En la representación clásica de la clave DES, 8 de los 64 bits son de paridad. Los 56 bits restantes constituyen la clave efectiva del cifrador. [NIST FIPS 46-3, referencia histórica](https://csrc.nist.gov/pubs/fips/46-3/final) · [Bloque IV, tema 5, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#52-criptografía-simétrica).

## Pregunta 20 · C

El riesgo residual es el que permanece después de aplicar las medidas de tratamiento. Su nivel se evalúa frente a los criterios de aceptación y se mantiene bajo seguimiento. [Bloque IV, tema 5, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#12-gestión-del-riesgo).

## Pregunta 21 · C

Un gusano puede replicarse como programa independiente entre sistemas. La necesidad de un programa anfitrión caracteriza a los virus que se incorporan a otros archivos. [Bloque IV, tema 5, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#41-clasificación-de-amenazas).

## Pregunta 22 · B

PAM (Privileged Access Management) centraliza el control de cuentas y credenciales con permisos elevados. Puede incluir autorización temporal, custodia de credenciales y registro de sesiones. [Bloque IV, tema 5, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#32-protección-de-sistemas-y-datos).

## Pregunta 23 · C

MAGERIT es una metodología de análisis y gestión de riesgos de los sistemas de información utilizada en las Administraciones españolas. Relaciona activos, amenazas, impactos y salvaguardas para estimar y tratar el riesgo. [Portal de Administración Electrónica, MAGERIT](https://administracionelectronica.gob.es/documentacion/metodologias-guias/pae-magerit) · [Bloque IV, tema 5, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#12-gestión-del-riesgo).

## Pregunta 24 · A

Una sal distinta por verificador hace que una misma contraseña produzca resultados diferentes entre cuentas. Esto evita reutilizar directamente cálculos previos para todos los verificadores y complementa el coste de la función de derivación. [Bloque IV, tema 5, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#54-hash-mac-y-derivación-de-claves).

## Pregunta 25 · C

Se necesitan tres módulos para cubrir la carga, que representan N. El cuarto añade una unidad redundante, por lo que la configuración es N+1. [Bloque IV, tema 5, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#82-alimentación-eléctrica).

## Pregunta 26 · A

Windows Remote Management (WinRM) implementa WS-Management. Este protocolo permite intercambiar información de gestión con equipos remotos. [Microsoft Learn, WinRM](https://learn.microsoft.com/en-us/windows/win32/winrm/portal) · [Bloque IV, tema 5, § 10.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#101-tecnologías).

## Pregunta 27 · C

IDEA es un cifrador simétrico que transforma bloques de 64 bits utilizando una clave de 128 bits. Ambas magnitudes describen propiedades distintas del algoritmo. [RFC 3058](https://www.rfc-editor.org/rfc/rfc3058.html) · [Bloque IV, tema 5, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#52-criptografía-simétrica).

## Pregunta 28 · A

EDA significa Equipment Distribution Area. Es el área de distribución que aloja los equipos finales, como servidores y unidades de almacenamiento, y sus conexiones al cableado. [TIA, glosario de cableado para CPD](https://standards.tiaonline.org/standards_/committees/documents/2017-02_TIA_Working_Dictionary.pdf) · [Bloque IV, tema 5, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#81-organización-y-equipamiento).

## Pregunta 29 · C

Tier III exige mantenibilidad concurrente. Se pueden retirar de servicio componentes o recorridos de distribución para su mantenimiento planificado sin detener la carga crítica, dentro del diseño del centro. [Uptime Institute, clasificación Tier](https://uptimeinstitute.com/tiers) · [Bloque IV, tema 5, § 8.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#84-disponibilidad-y-eficiencia).

## Pregunta 30 · A

ISO/IEC 27001 fija requisitos para el sistema de gestión de seguridad de la información (SGSI). Entre ellos se encuentran la evaluación y el tratamiento del riesgo de seguridad de la información. [ISO/IEC 27001](https://www.iso.org/standard/27001) · [Bloque IV, tema 5, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#13-controles-y-principios).

## Pregunta 31 · A

Un OLA (Operational Level Agreement) fija compromisos entre equipos internos que contribuyen a prestar el servicio. El SLA (Service Level Agreement) recoge el nivel acordado con el cliente. [Bloque IV, tema 5, § 9.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#92-ciclo-de-vida).

## Pregunta 32 · D

CSIRT significa Computer Security Incident Response Team. El equipo coordina la atención de incidentes y apoya su análisis, contención y recuperación. [Bloque IV, tema 5, § 9.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#93-incidentes-de-ciberseguridad).

## Pregunta 33 · C

VNC se basa en Remote Framebuffer (RFB), que intercambia actualizaciones de la pantalla y los eventos de entrada. El cliente presenta el escritorio y comunica las acciones del usuario al servidor. [RFC 6143, RFB](https://www.rfc-editor.org/rfc/rfc6143.html) · [Bloque IV, tema 5, § 10.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#101-tecnologías).

## Pregunta 34 · B

OCTAVE desarrolla las siglas Operationally Critical Threat, Asset, and Vulnerability Evaluation. El análisis parte de los activos críticos y de los riesgos que afectan a la organización. [Software Engineering Institute, OCTAVE](https://www.sei.cmu.edu/library/operationally-critical-threat-asset-and-vulnerability-evaluation-octave-framework-version-10/) · [Bloque IV, tema 5, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#12-gestión-del-riesgo).

## Pregunta 35 · D

Si N es la capacidad necesaria para soportar la carga, 2N instala dos sistemas completos de capacidad N. Cada uno puede asumir por sí mismo la carga para la que está diseñado. [Bloque IV, tema 5, § 8.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#84-disponibilidad-y-eficiencia).

## Pregunta 36 · B

El servicio de autenticación de Kerberos se asigna al puerto 88 tanto en TCP como en UDP. El centro de distribución de claves atiende las solicitudes de autenticación y de tickets. [RFC 4120, § 7.2](https://www.rfc-editor.org/rfc/rfc4120.html#section-7.2) · [Bloque IV, tema 5, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#6-protocolos-seguros).

## Pregunta 37 · C

El firmante genera la firma con su clave privada. El verificador utiliza la clave pública asociada para comprobar la firma sobre el mensaje recibido. [NIST FIPS 186-5](https://csrc.nist.gov/pubs/fips/186-5/final) · [Bloque IV, tema 5, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#71-firma-y-verificación).

## Pregunta 38 · B

CLARA comprueba configuraciones frente a las guías de cumplimiento técnico del CCN. El centro amplió el análisis a entornos Linux compatibles, además de los sistemas Windows ya contemplados. [CCN-CERT, CLARA](https://www.ccn-cert.cni.es/es/soluciones-seguridad/clara.html) · [CCN-CERT, CLARA en Linux](https://www.ccn-cert.cni.es/es/comunicacion-eventos/comunicados-ccn-cert/10582-la-solucion-clara-amplia-su-ambito-de-actuacion-para-llevar-a-cabo-analisis-de-cumplimiento-de-seguridad-sobre-entornos-linux?format=html) · [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn).

## Pregunta 39 · D

Phreaking es la denominación histórica del uso abusivo de sistemas de telefonía. El término se refiere al ámbito telefónico en la clasificación de amenazas. [Bloque IV, tema 5, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#41-clasificación-de-amenazas).

## Pregunta 40 · B

Un HSM (Hardware Security Module) es un módulo especializado que custodia claves y puede ejecutar operaciones como la firma dentro de su perímetro criptográfico. Esto reduce la exposición de la clave a otros componentes. [Bloque IV, tema 5, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#55-gestión-de-claves-y-criptografía-poscuántica).

## Pregunta 41 · B

MDA significa Main Distribution Area y concentra la distribución principal del cableado del centro de datos. El área EDA se sitúa en el extremo de equipos del esquema. [TIA, glosario de cableado para CPD](https://standards.tiaonline.org/standards_/committees/documents/2017-02_TIA_Working_Dictionary.pdf) · [Bloque IV, tema 5, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#81-organización-y-equipamiento).

## Pregunta 42 · A

ISO/IEC 27002 ofrece directrices para seleccionar e implantar controles de seguridad de la información. Los requisitos del sistema de gestión los establece ISO/IEC 27001. [ISO/IEC 27002](https://www.iso.org/standard/75652.html) · [Bloque IV, tema 5, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#13-controles-y-principios).

## Pregunta 43 · A

Un SIEM (Security Information and Event Management) centraliza eventos de fuentes distintas y los correlaciona. Por ejemplo, puede vincular alertas de varios equipos que forman parte de un mismo incidente. [Bloque IV, tema 5, § 9.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#93-incidentes-de-ciberseguridad).

## Pregunta 44 · D

RSAES-OAEP es el esquema de cifrado RSA que incorpora una semilla aleatoria en la codificación. RSASSA-PSS es un esquema distinto, destinado a la firma digital. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Bloque IV, tema 5, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#53-criptografía-asimétrica).

## Pregunta 45 · A

El RFC 3161 define el protocolo de sellado de tiempo (TSP). Una autoridad de sellado emite un token firmado que vincula la huella de los datos con un instante. [RFC 3161, TSP](https://www.rfc-editor.org/rfc/rfc3161.html) · [Bloque IV, tema 5, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#73-formatos-y-conservación).

## Pregunta 46 · D

CISA mantiene el catálogo Known Exploited Vulnerabilities (KEV). La inclusión en KEV indica que existe evidencia de explotación conocida, un criterio que puede elevar la prioridad de corrección. [CISA, catálogo KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [Bloque IV, tema 5, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#43-identificación-y-valoración).

## Pregunta 47 · C

El pharming consiste en desviar a los usuarios hacia un servicio falso, por ejemplo mediante alteraciones de la resolución de nombres. La clave del concepto es la redirección de la conexión prevista. [Bloque IV, tema 5, § 4.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#42-ataques-y-medidas-de-protección).

## Pregunta 48 · B

SAML 2.0 define aserciones XML que un proveedor de identidad transmite a un proveedor de servicios. Las aserciones pueden expresar información de autenticación y atributos del usuario. [OASIS, SAML 2.0 Core](https://docs.oasis-open.org/security/saml/v2.0/saml-core-2.0-os.pdf) · [Bloque IV, tema 5, § 3.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#33-federación-de-identidades).

## Pregunta 49 · D

FIPS 205 normaliza SLH-DSA, un algoritmo de firma digital sin estado basado en funciones hash y derivado de SPHINCS+. El firmante puede producir firmas sin mantener un contador de usos de la clave. [NIST FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) · [Bloque IV, tema 5, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#55-gestión-de-claves-y-criptografía-poscuántica).

## Pregunta 50 · C

La unidad de altura de rack equivale a 1,75 pulgadas. Al multiplicar por 25,4 mm por pulgada se obtienen 44,45 mm. [Bloque IV, tema 5, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#81-organización-y-equipamiento).

## Pregunta 51 · D

CVSS 4.0 agrupa las métricas en base, amenaza, ambientales y suplementarias. Las últimas añaden contexto a la evaluación sin modificar la puntuación CVSS. [FIRST, especificación CVSS 4.0](https://www.first.org/cvss/v4.0/specification-document) · [Bloque IV, tema 5, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#43-identificación-y-valoración).

## Pregunta 52 · D

La serie ISO/IEC 15408 corresponde a Common Criteria y se utiliza para evaluar la seguridad de productos de tecnologías de la información. Distingue los requisitos de funcionalidad y las garantías de evaluación. [Common Criteria](https://commoncriteriaportal.org/cc/index.cfm) · [Bloque IV, tema 5, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#13-controles-y-principios).

## Pregunta 53 · D

PILAR apoya el análisis y la gestión de riesgos con MAGERIT. Permite plasmar los activos, las amenazas y el efecto de las salvaguardas en una evaluación. [CCN-CERT, soluciones de ciberseguridad](https://www.ccn-cert.cni.es/es/soluciones-seguridad?format=html) · [Bloque IV, tema 5, § 1.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#12-gestión-del-riesgo) · [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn).

## Pregunta 54 · C

EdDSA es el algoritmo de firma basado en curvas de Edwards que incluye Ed25519. El RFC 8032 especifica también la variante Ed448. [RFC 8032, EdDSA](https://www.rfc-editor.org/rfc/rfc8032.html) · [Bloque IV, tema 5, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#53-criptografía-asimétrica).

## Pregunta 55 · B

Nessus es un escáner de vulnerabilidades para evaluar equipos y servicios autorizados. Sus informes reúnen hallazgos que el equipo de seguridad puede contrastar y priorizar. [Tenable, Nessus](https://www.tenable.com/products/nessus) · [Bloque IV, tema 5, § 4.5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#45-auditoría-y-equipos-de-seguridad).

## Pregunta 56 · B

EFS (Encrypting File System) cifra archivos y carpetas concretos en NTFS. BitLocker aplica el cifrado en el ámbito del volumen. [Microsoft Learn, cifrado de archivos](https://learn.microsoft.com/en-us/windows/win32/fileio/file-encryption) · [Bloque IV, tema 5, § 3.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#32-protección-de-sistemas-y-datos).

## Pregunta 57 · C

FIDO2 combina WebAuthn, la interfaz de autenticación web, con CTAP, el protocolo de comunicación con autenticadores. La combinación permite usar credenciales criptográficas de clave pública. [FIDO Alliance, FIDO2](https://fidoalliance.org/fido2/) · [Bloque IV, tema 5, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#31-identidad-y-acceso).

## Pregunta 58 · C

La defensa en profundidad distribuye controles complementarios por varias capas. Si una medida falla, las demás pueden seguir limitando la exposición, detectando el incidente o reduciendo su impacto. [Bloque IV, tema 5, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#13-controles-y-principios).

## Pregunta 59 · B

La autoridad de registro (RA) comprueba la identidad del solicitante según la política de certificación. La autoridad de certificación (CA) asume la emisión del certificado tras las comprobaciones aplicables. [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html) · [Bloque IV, tema 5, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#72-infraestructura-de-clave-pública).

## Pregunta 60 · C

DCiE expresa la energía de los equipos TI como proporción de la energía total. PUE usa el cociente inverso, por lo que DCiE como porcentaje se calcula con 100 dividido entre PUE. [Bloque IV, tema 5, § 8.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#84-disponibilidad-y-eficiencia).

## Pregunta 61 · D

ECB cifra cada bloque de forma independiente con la misma clave. Dos bloques claros iguales producen el mismo bloque cifrado y dejan visibles patrones de repetición. [NIST SP 800-38A](https://csrc.nist.gov/pubs/sp/800/38/a/final) · [Bloque IV, tema 5, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#52-criptografía-simétrica).

## Pregunta 62 · A

FIPS 203 define ML-KEM, un mecanismo de encapsulación de claves derivado de CRYSTALS-Kyber. Sirve para establecer un secreto compartido que puede alimentar otros mecanismos criptográficos. [NIST FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [Bloque IV, tema 5, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#55-gestión-de-claves-y-criptografía-poscuántica).

## Pregunta 63 · B

La firma digital permite verificar la integridad de los datos y la autenticidad con la clave pública asociada. La confidencialidad requiere cifrar el contenido por separado. [Bloque IV, tema 5, § 7.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#71-firma-y-verificación).

## Pregunta 64 · B

RSASSA-PSS combina RSA con una codificación de firma que admite una sal aleatoria. El uso de esa sal da lugar al comportamiento probabilístico del esquema. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Bloque IV, tema 5, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#53-criptografía-asimétrica).

## Pregunta 65 · A

FAR (False Acceptance Rate) mide la proporción de intentos de impostores que el sistema acepta como genuinos. El rechazo de una persona legítima se contabiliza en FRR. [Bloque IV, tema 5, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#22-identificación-física).

## Pregunta 66 · A

DER (Distinguished Encoding Rules) es una codificación binaria canónica de valores ASN.1. Sus restricciones fijan una representación única para cada valor codificable, útil al verificar datos firmados. [UIT-T X.690](https://www.itu.int/rec/T-REC-X.690/en) · [Bloque IV, tema 5, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#73-formatos-y-conservación).

## Pregunta 67 · D

SHA-3 es la familia de funciones de resumen normalizada en FIPS 202 a partir de Keccak. Incluye SHA3-224, SHA3-256, SHA3-384 y SHA3-512. [NIST FIPS 202](https://csrc.nist.gov/pubs/fips/202/final) · [Bloque IV, tema 5, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#54-hash-mac-y-derivación-de-claves).

## Pregunta 68 · B

FIPS 204 normaliza ML-DSA, un algoritmo de firma basado en retículas modulares y derivado de CRYSTALS-Dilithium. En el conjunto de estándares poscuánticos, es un mecanismo de firma y verificación. [NIST FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [Bloque IV, tema 5, § 5.5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#55-gestión-de-claves-y-criptografía-poscuántica).

## Pregunta 69 · D

NIST SP 800-61 Rev. 3, publicado en abril de 2025, incorpora la respuesta a incidentes a la gestión del riesgo mediante un perfil comunitario de CSF 2.0. Sustituye a la revisión 2. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Bloque IV, tema 5, § 9.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#93-incidentes-de-ciberseguridad).

## Pregunta 70 · D

En ITIL, un problema es la causa real o potencial de una o más incidencias. Puede seguir investigándose después de recuperar el servicio interrumpido. [Bloque IV, tema 5, § 9.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#91-gestión-de-servicios).

## Pregunta 71 · B

NLA (Network Level Authentication) verifica al usuario antes de que RDP establezca la sesión gráfica completa. La comprobación previa reduce los recursos asignados a conexiones sin autenticar. [Microsoft Learn, habilitar Escritorio remoto](https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access) · [Bloque IV, tema 5, § 10.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#101-tecnologías).

## Pregunta 72 · A

El bloque AES contiene 128 bits en todas las variantes de FIPS 197. Las denominaciones AES-128, AES-192 y AES-256 distinguen los tamaños de clave. [NIST FIPS 197](https://csrc.nist.gov/pubs/fips/197/final) · [Bloque IV, tema 5, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#52-criptografía-simétrica).

## Pregunta 73 · C

GLPI integra gestión de servicios y tickets con inventario de activos informáticos. Así puede asociarse una incidencia al equipo registrado en el inventario. [GLPI, documentación](https://help.glpi-project.org/) · [Bloque IV, tema 5, § 9.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#92-ciclo-de-vida).

## Pregunta 74 · A

PAdES (PDF Advanced Electronic Signatures) define perfiles de firma digital integrados en documentos PDF. El formato permite reunir la firma con evidencias de validación según el perfil empleado. [ETSI EN 319 142-1, PAdES](https://www.etsi.org/deliver/etsi_en/319100_319199/31914201/) · [Bloque IV, tema 5, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#73-formatos-y-conservación).

## Pregunta 75 · D

GCM (Galois/Counter Mode) proporciona cifrado autenticado. También autentica datos asociados, como una cabecera que debe quedar visible, y genera una etiqueta para verificar la integridad. [NIST SP 800-38D](https://csrc.nist.gov/pubs/sp/800/38/d/final) · [Bloque IV, tema 5, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#52-criptografía-simétrica).

## Pregunta 76 · A

LUCÍA es el sistema del CCN para la gestión federada de tickets de ciberincidentes. Facilita el seguimiento y la coordinación entre las entidades participantes. [CCN-CERT, soluciones de ciberseguridad](https://www.ccn-cert.cni.es/es/soluciones-seguridad?format=html) · [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn).

## Pregunta 77 · D

ChaCha20 es un cifrador simétrico de flujo. Poly1305 aporta la autenticación y, en conjunto, forman un mecanismo de cifrado autenticado con datos asociados. [RFC 8439, ChaCha20 y Poly1305](https://www.rfc-editor.org/rfc/rfc8439.html) · [Bloque IV, tema 5, § 5.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#52-criptografía-simétrica).

## Pregunta 78 · D

PKCS#10 define el formato de una solicitud de certificado (CSR). La solicitud lleva los datos del sujeto, su clave pública y una firma de la solicitud con la clave privada asociada. [RFC 2986, PKCS#10](https://www.rfc-editor.org/rfc/rfc2986.html) · [Bloque IV, tema 5, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#73-formatos-y-conservación).

## Pregunta 79 · B

EAL7 es el nivel más alto de la serie predefinida EAL1–EAL7 de Common Criteria. Los niveles EAL describen conjuntos de requisitos de garantía utilizados en la evaluación. [Common Criteria 2022, parte 5](https://www.commoncriteriaportal.org/files/ccfiles/CC2022PART5R1.pdf) · [Bloque IV, tema 5, § 1.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#13-controles-y-principios).

## Pregunta 80 · D

ECDH es la variante de Diffie-Hellman basada en curvas elípticas. Los dos participantes derivan un secreto compartido usando su propia clave privada y la clave pública del otro. [Bloque IV, tema 5, § 5.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#53-criptografía-asimétrica).

## Pregunta 81 · B

SOAR (Security Orchestration, Automation and Response) coordina herramientas y flujos de respuesta a incidentes. Puede automatizar tareas defensivas repetitivas conforme a un procedimiento aprobado. [Bloque IV, tema 5, § 9.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#93-incidentes-de-ciberseguridad).

## Pregunta 82 · B

XAdES (XML Advanced Electronic Signatures) amplía XML Signature con propiedades adecuadas para firmas avanzadas. PAdES se integra en PDF y CAdES utiliza CMS. [ETSI EN 319 132-1, XAdES](https://www.etsi.org/deliver/etsi_en/319100_319199/31913201/) · [Bloque IV, tema 5, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#73-formatos-y-conservación).

## Pregunta 83 · D

El vishing es una modalidad de ingeniería social que usa llamadas o comunicaciones de voz. El canal permite distinguirlo del smishing, que se realiza por mensajes de texto. [Bloque IV, tema 5, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#41-clasificación-de-amenazas).

## Pregunta 84 · D

Una APT (Advanced Persistent Threat) se asocia a actividad dirigida y sostenida en el tiempo. Sus objetivos concretos y su persistencia distinguen la campaña de un intento aislado. [Bloque IV, tema 5, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#41-clasificación-de-amenazas).

## Pregunta 85 · A

La escala cualitativa de CVSS 4.0 asigna la categoría crítica a las puntuaciones de 9,0 a 10,0. La categoría alta abarca de 7,0 a 8,9. [FIRST, especificación CVSS 4.0](https://www.first.org/cvss/v4.0/specification-document) · [Bloque IV, tema 5, § 4.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#43-identificación-y-valoración).

## Pregunta 86 · A

La autoridad de certificación (CA) emite y firma el certificado, que vincula una clave pública con el titular identificado. La firma de la CA permite verificar quién ha certificado esa vinculación. [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html) · [Bloque IV, tema 5, § 7.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#72-infraestructura-de-clave-pública).

## Pregunta 87 · C

EER (Equal Error Rate) es la tasa de error en el punto en que la falsa aceptación (FAR) y el falso rechazo (FRR) coinciden. Un valor menor indica menos errores en el punto de equilibrio para las condiciones evaluadas. [Bloque IV, tema 5, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#22-identificación-física).

## Pregunta 88 · D

SFTP utiliza un canal SSH para transferir archivos y realizar operaciones sobre ellos. FTPS protege una sesión FTP con TLS. [Bloque IV, tema 5, § 6](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#6-protocolos-seguros).

## Pregunta 89 · B

MAC (Mandatory Access Control) aplica una política de acceso obligatoria, normalmente con etiquetas de objetos y niveles de autorización de sujetos. La política restringe incluso los permisos que puede conceder el propietario de un recurso. [Bloque IV, tema 5, § 3.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#31-identidad-y-acceso).

## Pregunta 90 · A

PUE (Power Usage Effectiveness) es la energía total del centro dividida por la energía consumida por los equipos TI. El total incluye servicios auxiliares como la refrigeración y la distribución eléctrica. [Bloque IV, tema 5, § 8.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#84-disponibilidad-y-eficiencia).

## Pregunta 91 · C

ADA es la plataforma del CCN que integró el análisis estático procedente de MARÍA y el análisis dinámico procedente de MARTA. Ambos métodos aportan información complementaria sobre muestras de malware. [CCN-CERT, integración de MARÍA](https://www.ccn-cert.cni.es/es/seguridad-al-dia/actualidad-ccn/11910-el-ccn-cert-integra-las-capacidades-de-la-solucion-maria-en-ada.html) · [CCN-CERT, integración de MARTA](https://www.ccn-cert.cni.es/es/seguridad-al-dia/actualidad-ccn/11108-el-ccn-cert-integra-las-capacidades-de-la-solucion-marta-en-ada.html) · [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn).

## Pregunta 92 · A

Una PDU (Power Distribution Unit) reparte la alimentación entre los equipos del rack. El SAI se encarga de la continuidad temporal del suministro. [Bloque IV, tema 5, § 8.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#81-organización-y-equipamiento) · [Bloque IV, tema 5, § 8.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#82-alimentación-eléctrica).

## Pregunta 93 · C

CAdES (CMS Advanced Electronic Signatures) define perfiles de firma avanzada sobre Cryptographic Message Syntax (CMS). Su estructura permite incluir atributos y evidencias de validación según el perfil. [ETSI EN 319 122-1, CAdES](https://www.etsi.org/deliver/etsi_en/319100_319199/31912201/) · [Bloque IV, tema 5, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#73-formatos-y-conservación).

## Pregunta 94 · B

El escalado funcional traslada el ticket a un grupo con competencia técnica para resolverlo. El escalado jerárquico recurre a un nivel de responsabilidad superior. [Bloque IV, tema 5, § 9.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#92-ciclo-de-vida).

## Pregunta 95 · C

PKCS#12 define un contenedor para transportar claves privadas y certificados, normalmente con protección basada en contraseña. Puede incluir los certificados de la cadena junto con el del titular. [RFC 7292, PKCS#12](https://www.rfc-editor.org/rfc/rfc7292.html) · [Bloque IV, tema 5, § 7.3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#73-formatos-y-conservación).

## Pregunta 96 · C

Argon2id reúne características de Argon2i y Argon2d y es la variante recomendada en el RFC 9106 para usos generales de Argon2. Permite ajustar el coste de memoria y tiempo al proteger verificadores de contraseñas. [RFC 9106, Argon2](https://www.rfc-editor.org/rfc/rfc9106.html) · [Bloque IV, tema 5, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#54-hash-mac-y-derivación-de-claves).

## Pregunta 97 · A

HMAC combina una función hash criptográfica y una clave secreta compartida para calcular un código de autenticación. La comprobación del código permite detectar cambios y confirmar que se usó la clave compartida. [RFC 2104, HMAC](https://www.rfc-editor.org/rfc/rfc2104.html) · [Bloque IV, tema 5, § 5.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#54-hash-mac-y-derivación-de-claves).

## Pregunta 98 · A

EMMA aporta visibilidad sobre los dispositivos conectados a la infraestructura y apoya el control de su acceso. Su función se centra en la vigilancia de la red y de los activos conectados. [CCN-CERT, EMMA](https://www.ccn-cert.cni.es/es/seguridad-al-dia/actualidad-ccn/10088-emma-medidas-complementarias-de-vigilancia-del-ccn-cert-2.html) · [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn).

## Pregunta 99 · D

Tailgating designa el paso a una zona restringida siguiendo a alguien que sí está autorizado. El registro individual de entradas y los controles físicos de paso ayudan a evitarlo. [Bloque IV, tema 5, § 2.2](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#22-identificación-física).

## Pregunta 100 · D

Un rootkit agrupa herramientas utilizadas para ocultar la presencia o la actividad maliciosa en un sistema. La ocultación es su rasgo definitorio frente a categorías centradas en la propagación. [Bloque IV, tema 5, § 4.1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#41-clasificación-de-amenazas).

## Pregunta 101 · B

La firma digital acredita autenticidad e integridad, no cifra por sí misma el contenido para aportar confidencialidad. [Bloque IV, tema 5, § 7](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#7-firma-digital-y-certificados) · [INAP · 2021-11-06 · pregunta 66](../../examenes/tai-l-2021.json).

## Pregunta 102 · C

ITIL reúne prácticas de gestión de servicios de TI; no es un lenguaje ni un protocolo. [Bloque IV, tema 5, § 9](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#9-sistemas-de-gestión-de-incidencias) · [INAP · 2021-11-06 · pregunta 67](../../examenes/tai-l-2021.json).

## Pregunta 103 · A

MARIA analiza código malicioso mediante múltiples motores de análisis; PILAR es de riesgos, no un antivirus multimotor. [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn) · [INAP · 2021-11-06 · pregunta 77](../../examenes/tai-l-2021.json).

## Pregunta 104 · D

La clasificación de CPD distingue cuatro niveles crecientes de redundancia y resiliencia. TIA-942 los denomina Rated 1 a Rated 4; Uptime Institute emplea Tier I a Tier IV. [Bloque IV, tema 5, § 8](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#8-infraestructura-física-de-un-cpd) · [INAP · 2021-11-06 · reserva 4](../../examenes/tai-l-2021.json).

## Pregunta 105 · B

ELENA es un simulador de técnicas de cibervigilancia del CCN; las otras denominaciones no se corresponden con la función descrita. [Bloque IV, tema 5, § 9](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#9-sistemas-de-gestión-de-incidencias) · [INAP · 2023-09-17 · pregunta 17](../../examenes/tai-l-2023.json).

## Pregunta 106 · A

ECDSA es el algoritmo de firma digital de curva elíptica, no un cifrador simétrico. [Bloque IV, tema 5, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#5-técnicas-criptográficas) · [INAP · 2023-09-17 · pregunta 69](../../examenes/tai-l-2023.json).

## Pregunta 107 · C

LUCIA es una herramienta del CCN para gestionar y notificar ciberincidentes mediante tickets. [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn) · [INAP · 2024-12-14 · pregunta 67](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · D

El escaneo de puertos identifica servicios de red expuestos y es una técnica de reconocimiento; puede usarse legítimamente en auditorías autorizadas. [Bloque IV, tema 5, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#4-amenazas-y-vulnerabilidades) · [INAP · 2024-12-14 · pregunta 69](../../examenes/tai-l-2024-a.json).

## Pregunta 109 · B

EMMA facilita visibilidad y control sobre dispositivos y accesos de una red. [Bloque IV, tema 5, § 9.4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#94-soluciones-de-ciberseguridad-del-ccn) · [INAP · 2024-12-14 · pregunta 80](../../examenes/tai-l-2024-a.json).

## Pregunta 110 · B

Iris y huella son dos credenciales biométricas del mismo factor de inherencia; MFA combina factores de categorías distintas. [Bloque IV, tema 5, § 3](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#3-seguridad-lógica) · [INAP · 2026-05-23 · pregunta 55](../../examenes/tai-l-2026-a.json).

## Pregunta 111 · A

NVD es la National Vulnerability Database de NIST, con información sobre vulnerabilidades y puntuaciones. [Bloque IV, tema 5, § 4](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#4-amenazas-y-vulnerabilidades) · [INAP · 2026-05-23 · pregunta 68](../../examenes/tai-l-2026-a.json).

## Pregunta 112 · B

EDA es Equipment Distribution Area, donde se sitúan equipos finales de TI como servidores. [Bloque IV, tema 5, § 8](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#8-infraestructura-física-de-un-cpd) · [INAP · 2026-05-23 · pregunta 70](../../examenes/tai-l-2026-a.json).

## Pregunta 113 · C

La guía CCN-STIC 807 exige para el acuerdo de clave SSH mecanismos autorizados con fortaleza mínima de 112 bits; no significa una longitud de clave universal. [Bloque IV, tema 5, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#5-técnicas-criptográficas) · [Fuente oficial](https://www.ccn-cert.cni.es/es/pdf/guias/series-ccn-stic/800-guia-esquema-nacional-de-seguridad/513-ccn-stic-807-criptologia-de-empleo-en-el-ens/file.html) · [INAP · 2026-05-23 · reserva 2](../../examenes/tai-l-2026-a.json).

## Pregunta 114 · B

Remedy y su sucesor BMC Helix ITSM gestionan servicios de TI, incluidos incidentes y solicitudes. [Bloque IV, tema 5, § 9](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#9-sistemas-de-gestión-de-incidencias) · [INAP · 2026-07-24 · pregunta 66](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 115 · D

MAGERIT y otras metodologías se orientan al análisis de riesgos; PRICE3 no corresponde a una metodología de riesgos. [Bloque IV, tema 5, § 1](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#1-seguridad-de-los-sistemas-de-información) · [INAP · 2026-07-24 · pregunta 67](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 116 · A

El plenum forma parte de la distribución de aire, por ejemplo el espacio bajo un falso suelo usado para climatización. [Bloque IV, tema 5, § 8](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#8-infraestructura-física-de-un-cpd) · [INAP · 2026-07-24 · pregunta 68](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 117 · B

RSA usa un par de claves pública y privada; es criptografía asimétrica, no cifrado simétrico. [Bloque IV, tema 5, § 5](../../bloque-04-sistemas-y-comunicaciones/tema-05.md#5-técnicas-criptográficas) · [INAP · 2026-07-24 · pregunta 79](../../examenes/tai-l-2026-extraordinario.json).
