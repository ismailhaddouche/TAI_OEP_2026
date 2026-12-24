# Tema 5. Conceptos de seguridad de los sistemas de información. Seguridad física. Seguridad lógica. Amenazas y vulnerabilidades. Técnicas criptográficas y protocolos seguros. Mecanismos de firma digital. Infraestructura física de un CPD: acondicionamiento y equipamiento. Sistemas de gestión de incidencias. Control remoto de puestos de usuario.

**Bloque IV. Sistemas y comunicaciones**

## 1. Seguridad de los sistemas de información

### 1.1. Dimensiones de seguridad

<mark>La <u>seguridad de la información</u> protege los datos y servicios frente a riesgos que comprometen sus propiedades.</mark>

| Dimensión | Finalidad |
| --- | --- |
| Confidencialidad | Impedir acceso o divulgación no autorizados. |
| Integridad | Impedir alteraciones o destrucción no autorizadas. |
| Disponibilidad | Garantizar acceso y uso cuando se requieren. |
| Autenticidad | Garantizar la identidad o procedencia declarada. |
| Trazabilidad | Permitir atribuir y reconstruir actuaciones. |

La tríada CIA (Confidentiality, Integrity, Availability) recoge las tres primeras dimensiones. El Esquema Nacional de Seguridad (ENS) contempla también autenticidad y trazabilidad.

### 1.2. Gestión del riesgo

| Concepto | Definición |
| --- | --- |
| <mark>Activo</mark> | <mark>Elemento con valor para la organización.</mark> |
| <mark>Amenaza</mark> | <mark>Causa potencial de un incidente.</mark> |
| <mark>Vulnerabilidad</mark> | <mark>Debilidad susceptible de explotación.</mark> |
| <mark>Impacto</mark> | <mark>Consecuencia de la materialización de un riesgo.</mark> |
| <mark>Riesgo</mark> | <mark>Efecto de la incertidumbre sobre los objetivos; se estima considerando probabilidad e impacto.</mark> |
| <mark>Salvaguarda</mark> | <mark>Medida que modifica el riesgo.</mark> |
| <mark>Riesgo residual</mark> | <mark>Riesgo restante tras aplicar medidas.</mark> |

**Proceso de gestión del riesgo**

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
    A["Activos"] --> B["Amenazas y vulnerabilidades"]
    B --> C["Evaluación del riesgo"]
    C --> D["Tratamiento"]
    D --> E["Riesgo residual"]
    E --> F["Seguimiento y revisión"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>El tratamiento puede evitar, reducir, compartir o aceptar el riesgo. MAGERIT es una metodología de análisis y gestión de riesgos de los sistemas de información; PILAR es una herramienta de apoyo.</mark>

Riesgo potencial: antes de salvaguardas. Impacto acumulado: incluye dependencias entre activos. En modelos cuantitativos sencillos, pérdida esperada = probabilidad × impacto económico durante un periodo.

| Método o referencia | Aplicación |
| --- | --- |
| OCTAVE | Evaluación de riesgos centrada en activos y organización. |
| EBIOS Risk Manager | Análisis de riesgos mediante escenarios. |
| MEHARI / CRAMM | Metodologías de análisis y gestión de riesgos. |
| NIST SP 800-30 | Orientación para evaluaciones de riesgos. |

La evaluación de impacto del artículo 35 del RGPD se refiere específicamente a protección de datos personales.

### 1.3. Controles y principios

| Clasificación | Ejemplos |
| --- | --- |
| Preventivos | Control de acceso, configuración segura. |
| Detectivos | Alarmas, auditoría y monitorización. |
| Correctivos | Reparación y restauración. |
| Disuasorios | Señalización y vigilancia visible. |
| Compensatorios | Medidas alternativas ante limitaciones de otros controles. |

<mark>La defensa en profundidad combina controles independientes; mínimo privilegio y separación de funciones limitan el abuso. Zero Trust (NIST SP 800-207): no concede confianza implícita por ubicación de red o propiedad del equipo; exige autenticación y autorización explícitas, evaluación contextual y acceso de mínimo privilegio.</mark>

<mark>ISO/IEC 27001 establece requisitos para un SGSI (Sistema de Gestión de Seguridad de la Información); ISO/IEC 27002 proporciona orientación sobre controles.</mark> ISO/IEC 27005 aborda la gestión de riesgos. El ciclo PDCA (Plan, Do, Check, Act) representa planificación, ejecución, comprobación y mejora continua del sistema de gestión. COBIT aborda gobierno y gestión de TI; ITIL se centra en gestión de servicios.

<mark>Common Criteria (ISO/IEC 15408) permite evaluar propiedades de seguridad de productos mediante objetivos y requisitos de seguridad.</mark> Los niveles EAL (Evaluation Assurance Level) van de EAL1 a EAL7 y expresan paquetes de requisitos de garantía de evaluación, no una medida absoluta de invulnerabilidad. TCSEC e ITSEC son antecedentes históricos.

NIST CSF 2.0 (Cybersecurity Framework, 2024) organiza la gestión de ciberseguridad en seis funciones continuas: Govern (gobernar), Identify (identificar), Protect (proteger), Detect (detectar), Respond (responder) y Recover (recuperar). Govern es la función añadida respecto a CSF 1.1.

## 2. Seguridad física

### 2.1. Protección de instalaciones

<mark>La seguridad física protege personas, instalaciones y equipos frente a intrusión, daños ambientales y fallos de suministro.</mark>

| Amenaza | Medidas |
| --- | --- |
| Intrusión o robo | Cerraduras, tarjetas, vigilancia y registro de visitantes. |
| <mark>Incendio</mark> | <mark>Detección temprana, compartimentación y extinción adecuada.</mark> |
| Inundación | Ubicación apropiada, sensores y protección de canalizaciones. |
| Fallo eléctrico | SAI, generadores y alimentación redundante. |
| Temperatura o humedad inadecuadas | Climatización y sensores ambientales. |
| Manipulación | Armarios cerrados, control de acceso y custodia. |

Acceso por zonas y necesidad operativa; no impedir evacuación.

### 2.2. Identificación física

<mark>Tarjetas, credenciales, PIN y biometría pueden combinarse. En biometría, FAR (False Acceptance Rate) mide falsas aceptaciones y FRR (False Rejection Rate) falsos rechazos; EER (Equal Error Rate) es el punto en que ambas tasas coinciden bajo determinadas condiciones.</mark>

Datos biométricos: especial protección; control de visitantes y revocación de credenciales.

Tailgating o piggybacking: acceso físico aprovechando el paso de una persona autorizada sin credencial propia. Distinción frecuente: tailgating sin conocimiento de la persona autorizada; piggybacking con colaboración.

## 3. Seguridad lógica

### 3.1. Identidad y acceso

<mark>Token físico: factor de posesión, como llave FIDO2 o generador OTP. No todo token es físico.</mark>

Seguridad lógica: controles sobre identidades, permisos, aplicaciones y datos.

| Factor | Ejemplo |
| --- | --- |
| Conocimiento | Contraseña o PIN. |
| Posesión | Tarjeta criptográfica o llave de seguridad. |
| Inherencia | Característica biométrica. |

<mark>MFA (Multi-Factor Authentication) combina factores de categorías diferentes. Dos contraseñas no constituyen dos factores.FIDO2 combina WebAuthn y CTAP para autenticación basada en criptografía de clave pública, resistente al phishing cuando se aplica correctamente.</mark>

| Modelo | Característica |
| --- | --- |
| <mark>DAC (Discretionary Access Control)</mark> | <mark>Control discrecional por titulares autorizados.</mark> |
| <mark>MAC (Mandatory Access Control)</mark> | <mark>Control obligatorio mediante políticas y etiquetas.</mark> |
| <mark>RBAC (Role-Based Access Control)</mark> | <mark>Permisos asociados a roles.</mark> |
| <mark>ABAC (Attribute-Based Access Control)</mark> | <mark>Decisiones basadas en atributos y contexto.</mark> |

### 3.2. Protección de sistemas y datos

<mark>El hardening reduce la superficie de ataque mediante eliminación de servicios innecesarios, configuración segura, actualización, permisos restrictivos y control de aplicaciones.</mark>

| Tecnología | Función |
| --- | --- |
| Antivirus / antimalware | Detección y tratamiento de código malicioso. |
| EPP (Endpoint Protection Platform) | Prevención y protección de puestos. |
| EDR (Endpoint Detection and Response) | Telemetría, detección, investigación y respuesta en puestos. |
| XDR (Extended Detection and Response) | Correlación y respuesta entre puestos, red, identidades y otras fuentes. |
| NDR (Network Detection and Response) | Detección y respuesta mediante telemetría de red. |
| MDR (Managed Detection and Response) | Servicio gestionado de detección y respuesta. |
| DLP (Data Loss Prevention) | Control de usos y transferencias de información sensible. |
| PAM (Privileged Access Management) | Gestión de accesos privilegiados. |
| <mark>TPM (Trusted Platform Module)</mark> | <mark>Funciones criptográficas y protección de claves vinculadas al dispositivo.</mark> |
| Secure Boot | Verificación de componentes de arranque según una cadena de confianza. |

El cifrado de disco protege datos en reposo, no necesariamente frente a sesiones comprometidas.

| Herramienta | Ámbito |
| --- | --- |
| BitLocker / BitLocker To Go | Volúmenes Windows y unidades extraíbles, respectivamente. |
| <mark>EFS (Encrypting File System)</mark> | <mark>Cifrado de archivos en NTFS.</mark> |
| FileVault | Cifrado de almacenamiento macOS. |
| LUKS (Linux Unified Key Setup) | Formato de gestión de claves para cifrado de dispositivos de bloque Linux. |
| VeraCrypt | Volúmenes cifrados y contenedores. |
| GnuPG | Cifrado y firma de archivos y mensajes mediante OpenPGP. |

TrueCrypt está discontinuado. BitLocker moderno admite XTS-AES; proteger claves de recuperación.

### 3.3. Federación de identidades

| Tecnología | Función |
| --- | --- |
| SAML 2.0 (Security Assertion Markup Language) | Aserciones XML de identidad, federación y SSO. |
| OAuth 2.0 | Marco de autorización delegada. |
| OpenID Connect | Capa de autenticación sobre OAuth 2.0. |
| JWT (JSON Web Token) | Formato de representación de declaraciones; no es un protocolo de autenticación. |
| OTP (One-Time Password) | Contraseña de un solo uso; HOTP (HMAC-Based One-Time Password) usa contador y TOTP (Time-Based One-Time Password) utiliza tiempo. |

<mark>SSO (Single Sign-On): autenticación inicial para varios servicios. Federación: confianza entre dominios de identidad.</mark>

## 4. Amenazas y vulnerabilidades

### 4.1. Clasificación de amenazas

<mark>Phreaking: abuso histórico de sistemas de telefonía. Sniffing: captura de tráfico, legítima si está autorizada. Desbordamiento de búfer: escritura fuera de límites de memoria.</mark>

| Amenaza | Característica |
| --- | --- |
| Virus | Código que infecta otros archivos o programas. |
| Gusano | Propagación autónoma entre sistemas. |
| <mark>Troyano</mark> | <mark>Programa que aparenta una función legítima.</mark> |
| Ransomware | Extorsión mediante cifrado, bloqueo o sustracción de datos. Ryuk y WannaCry son ejemplos de familias de ransomware. |
| Spyware | Recogida encubierta de información. |
| Rootkit | Ocultación de componentes o actividad maliciosa. |
| Botnet | Conjunto de dispositivos controlados de forma coordinada. |
| Phishing | Engaño para obtener información o inducir acciones. |
| DoS / DDoS | Degradación de disponibilidad mediante una o múltiples fuentes. |
| Amenaza interna | Riesgo originado por personas con acceso autorizado. |
| Backdoor | Mecanismo que elude controles ordinarios de acceso. |
| Keylogger / infostealer | Captura pulsaciones o sustrae información sensible. |
| Adware / scareware | Publicidad intrusiva o engaños mediante falsas alertas. |

Spear phishing se dirige a objetivos concretos; smishing emplea mensajes de texto y vishing llamadas. La ingeniería social explota factores humanos y organizativos. Una amenaza de cadena de suministro afecta a dependencias, proveedores o procesos de distribución.

<mark>APT (Advanced Persistent Threat): campaña dirigida y sostenida asociada a adversarios con objetivos y recursos específicos; no es una familia de malware.</mark>

| Amenaza actual | Característica y defensa |
| --- | --- |
| Ransomware de doble extorsión | Cifrado y amenaza de divulgar datos robados; copias aisladas, segmentación y respuesta temprana. |
| RaaS (Ransomware as a Service) | Modelo de prestación de herramientas e infraestructura de ransomware a afiliados. |
| Ataque a cadena de suministro | Compromiso de dependencias, proveedores o actualizaciones; verificación de procedencia, firmas y componentes. |
| BEC (Business Email Compromise) | Fraude mediante suplantación o compromiso de correo empresarial; verificar cambios de pago por canal independiente. |
| Credential stuffing | Reutilización automatizada de credenciales filtradas; credenciales únicas y MFA. |
| Password spraying | Intentos con pocas contraseñas comunes sobre múltiples cuentas; MFA y detección de anomalías. |
| MFA fatigue | Abuso de solicitudes de aprobación; autenticación resistente al phishing. |
| Fileless malware | Abuso de memoria y herramientas legítimas, sin depender de un ejecutable malicioso convencional en disco. |
| Living off the land | Uso indebido de herramientas legítimas del sistema; supervisión y control de aplicaciones. |
| Deepfake | Contenido sintético utilizado para suplantación o fraude; verificación independiente de identidad. |
| Cryptojacking | Uso no autorizado de recursos para minería de criptomonedas. |

### 4.2. Ataques y medidas de protección

| Ataque | Característica y protección |
| --- | --- |
| Inyección SQL | Alteración de consultas mediante entradas no confiables; consultas parametrizadas. |
| XSS (Cross-Site Scripting) | Ejecución de contenido no confiable en contexto web; codificación contextual, sanitización y CSP. |
| CSRF (Cross-Site Request Forgery) | Induce una petición con sesión de la víctima; tokens antifalsificación y controles SameSite. |
| SSRF (Server-Side Request Forgery) | Induce al servidor a solicitar recursos no previstos; restricciones de destinos y red. |
| MitM (Man-in-the-Middle) | Intermediario no autorizado; cifrado y validación de identidad. |
| Replay | Reutilización de mensajes válidos; nonces, marcas de tiempo y controles de sesión. |
| Pharming | Redirección fraudulenta mediante manipulación de resolución de nombres u otros mecanismos. |
| Spoofing | Suplantación de identidad o procedencia. |
| Eavesdropping | Escucha no autorizada de comunicaciones. |
| Session hijacking | Apropiación de una sesión legítima; protección de tokens y canales. |
| Hoax | Mensaje engañoso que difunde información falsa. |
| Flooding | Saturación de recursos mediante exceso de tráfico o solicitudes. |

<mark>CSP (Content Security Policy) complementa el tratamiento seguro de entradas y salidas.</mark>

OWASP Top 10:2025 clasifica riesgos de aplicaciones web. A03 incorpora fallos de la cadena de suministro de software y A10, tratamiento incorrecto de condiciones excepcionales.

### 4.3. Identificación y valoración

| Sistema | Función |
| --- | --- |
| <mark>CVE (Common Vulnerabilities and Exposures)</mark> | <mark>Identificadores de vulnerabilidades divulgadas.</mark> |
| <mark>NVD (National Vulnerability Database)</mark> | <mark>Base de datos de NIST que enriquece registros CVE con información de análisis, productos afectados y métricas cuando están disponibles. No equivale al identificador CVE ni al sistema de puntuación CVSS.</mark> |
| <mark>CWE (Common Weakness Enumeration)</mark> | <mark>Clasificación de tipos de debilidades.</mark> |
| <mark>CVSS (Common Vulnerability Scoring System)</mark> | <mark>Valoración normalizada de severidad técnica.</mark> |
| <mark>EPSS (Exploit Prediction Scoring System)</mark> | <mark>Estimación de probabilidad de observar actividad de explotación de una vulnerabilidad en los próximos 30 días.</mark> |
| <mark>KEV (Known Exploited Vulnerabilities)</mark> | <mark>Catálogo de CISA de vulnerabilidades con explotación conocida.</mark> |

<mark>CVSS no mide por sí solo el riesgo particular de una organización. En CVSS 4.0 se distinguen métricas base, de amenaza, ambientales y suplementarias. La puntuación va de 0 a 10.</mark>

| Puntuación | Severidad cualitativa |
| --- | --- |
| 0,0 | Ninguna. |
| 0,1–3,9 | Baja. |
| 4,0–6,9 | Media. |
| 7,0–8,9 | Alta. |
| 9,0–10,0 | Crítica. |

Una vulnerabilidad de día cero se asocia a una debilidad desconocida para quienes deben corregirla o sin corrección disponible en el contexto de su explotación o divulgación inicial.

MITRE ATT&CK es una base de conocimiento de comportamiento adversario: tácticas (objetivos), técnicas y subtécnicas (formas de actuar) y procedimientos observados. No asigna puntuaciones CVSS. IOC (Indicator of Compromise): evidencia observable de compromiso, como un hash o dominio; IOA (Indicator of Attack): comportamiento indicativo de actividad ofensiva. TTP: tácticas, técnicas y procedimientos. SBOM (Software Bill of Materials): inventario de componentes de software y dependencias.

### 4.4. Gestión de vulnerabilidades

<mark>Gestión de vulnerabilidades: inventario → detección → validación → priorización → corrección o mitigación → nueva comprobación. Pentest: evaluación de explotación dentro de alcance autorizado.</mark>

### 4.5. Auditoría y equipos de seguridad

| Herramienta | Uso autorizado |
| --- | --- |
| Nmap | Inventario y evaluación de exposición de servicios. |
| Nessus / Greenbone | Evaluación de vulnerabilidades. |
| Nikto | Evaluación de configuraciones y problemas de servidores web. |
| Metasploit | Validación controlada de vulnerabilidades en pruebas autorizadas. |
| John the Ripper | Auditoría de resistencia de contraseñas. |
| Shodan | Consulta de exposición de servicios indexados públicamente. |
| Snort | Detección y prevención de intrusiones de red. |
| Wireshark / tcpdump | Análisis de tráfico. |
| Kali Linux | Distribución que integra herramientas de auditoría. |

<mark>Red Team: ejercicios ofensivos autorizados. Blue Team: detección, protección y respuesta. Purple Team: colaboración para mejorar defensas.</mark>

## 5. Técnicas criptográficas

### 5.1. Conceptos fundamentales

<mark>La <u>criptografía</u> emplea algoritmos y claves para proteger información. El cifrado transforma texto claro en texto cifrado; el descifrado recupera el original con la clave correspondiente.</mark>

Codificación, compresión y cifrado son operaciones diferentes. Base64 no proporciona confidencialidad.

### 5.2. Criptografía simétrica

<mark>IDEA (International Data Encryption Algorithm): cifrador histórico de 64 bits de bloque y 128 de clave. ECIES: esquema híbrido basado en curvas elípticas y cifrado simétrico.</mark>

Utiliza una clave secreta compartida. Es eficiente para grandes volúmenes de datos.

| Algoritmo | Características |
| --- | --- |
| AES (Advanced Encryption Standard) | Estandarización de una variante de Rijndael con bloques de 128 bits y claves de 128, 192 o 256 bits. |
| GOST 28147-89 | Cifrador simétrico histórico de bloques; GOST también designa una familia de normas que incluye otros mecanismos criptográficos. |
| DES (Data Encryption Standard) | Bloques de 64 bits y clave efectiva de 56 bits; obsoleto. |
| 3DES | Aplicación múltiple de DES; tecnología heredada retirada para nuevos usos de protección según NIST. |
| ChaCha20 | Cifrado de flujo, habitualmente combinado con Poly1305. |

| Modo | Característica |
| --- | --- |
| <mark>ECB (Electronic Codebook)</mark> | <mark>Bloques iguales producen bloques cifrados iguales; no adecuado para datos generales.</mark> |
| <mark>CBC (Cipher Block Chaining)</mark> | <mark>Encadena bloques; requiere un vector de inicialización (IV) impredecible y autenticación adicional.</mark> |
| <mark>CTR (Counter)</mark> | <mark>Genera flujo mediante contador; exige no reutilizar la secuencia con la misma clave.</mark> |
| <mark>GCM (Galois/Counter Mode)</mark> | <mark>Cifrado autenticado con datos asociados; requiere unicidad de nonce por clave.</mark> |

AEAD (Authenticated Encryption with Associated Data) combina confidencialidad y autenticación de datos, permitiendo autenticar información adicional no cifrada. AES-GCM y ChaCha20-Poly1305 son ejemplos.

### 5.3. Criptografía asimétrica

<mark>Emplea un par de claves relacionadas: pública y privada. Las operaciones disponibles dependen del algoritmo.</mark>

| Algoritmo | Aplicación |
| --- | --- |
| RSA | Cifrado RSA-OAEP; firma RSA-PSS. |
| DH (Diffie-Hellman) | Acuerdo de claves; requiere autenticación para evitar intermediarios. |
| ECDH | Acuerdo de claves mediante curvas elípticas. |
| ECDSA | Firma digital mediante curvas elípticas. |
| EdDSA | Firma digital, por ejemplo Ed25519. |

ECC (Elliptic Curve Cryptography) es una familia de técnicas basadas en curvas elípticas. Las longitudes de claves simétricas y asimétricas no se comparan directamente.

<mark>El cifrado híbrido combina mecanismos de clave pública para establecer o proteger claves de sesión y cifrado simétrico para los datos.</mark>

| Necesidad | Mecanismo apropiado |
| --- | --- |
| <mark>Detectar diferencias entre dos archivos, con resumen de referencia fiable</mark> | <mark>Función hash criptográfica.</mark> |
| <mark>Verificar integridad y autenticidad entre entidades con secreto compartido</mark> | <mark>MAC, por ejemplo HMAC.</mark> |
| <mark>Permitir verificación pública de una firma</mark> | <mark>Firma digital con clave privada del firmante y clave pública de verificación.</mark> |
| <mark>Proteger el contenido frente a lectura no autorizada</mark> | <mark>Cifrado; un modo autenticado como AES-GCM aporta también integridad y autenticación de datos bajo una clave compartida.</mark> |

Una función hash sin clave no autentica al emisor si un adversario puede sustituir tanto el mensaje como su resumen. Una firma digital no proporciona por sí misma confidencialidad.

![Cifrado simétrico con la misma clave secreta para cifrar y descifrar; asimétrico con clave pública del destinatario y su clave privada, para algoritmos de cifrado apropiados.](../../recursos/imagenes/cifrado-simetrico-asimetrico.svg)

### 5.4. Hash, MAC y derivación de claves

<mark>Una función hash criptográfica produce un resumen de longitud definida para una variante concreta. La resistencia a preimagen dificulta encontrar un mensaje a partir de un resumen dado.</mark> La resistencia a segunda preimagen dificulta encontrar otro mensaje con el resumen de uno ya fijado. La resistencia a colisiones dificulta encontrar dos mensajes distintos con el mismo resumen cuando se pueden elegir ambos.

| Mecanismo | Característica |
| --- | --- |
| MD5 | Resumen de 128 bits; colisiones prácticas. |
| SHA-1 | Resumen de 160 bits; no adecuado para nuevas firmas. |
| SHA-2 | Familia que incluye SHA-224, SHA-256, SHA-384 y SHA-512. |
| SHA-3 | Familia basada en Keccak. |
| HMAC (Hash-based Message Authentication Code) | Autenticación e integridad mediante hash y clave secreta. |

Un hash sin clave no autentica al remitente. Un MAC (Message Authentication Code) permite verificar integridad y autenticidad entre quienes comparten la clave, pero no aporta atribución pública de una firma.

Contraseñas: largas, únicas e impredecibles; gestores de contraseñas y MFA. Evitar datos personales y patrones previsibles.

<mark>Las contraseñas deben almacenarse mediante funciones específicas de derivación resistentes a intentos masivos, como Argon2id, scrypt, bcrypt o PBKDF2, con sal individual y parámetros adecuados. Una sal no necesita ser secreta; evita reutilizar cálculos entre contraseñas iguales.</mark>

### 5.5. Gestión de claves y criptografía poscuántica

<mark>Ciclo de claves: generación, distribución, almacenamiento, uso, rotación, revocación y destrucción. HSM (Hardware Security Module): protege claves y ejecuta operaciones criptográficas.</mark>

| Norma NIST | Algoritmo | Función |
| --- | --- | --- |
| FIPS 203 | ML-KEM (derivado de CRYSTALS-Kyber) | Encapsulación de claves. |
| FIPS 204 | ML-DSA (derivado de CRYSTALS-Dilithium) | Firma digital basada en retículas. |
| FIPS 205 | SLH-DSA (derivado de SPHINCS+) | Firma digital sin estado basada en hash. |

PQC (Post-Quantum Cryptography): algoritmos clásicos diseñados para resistir ataques de ordenadores cuánticos. No equivale a QKD (distribución cuántica de claves). La migración exige inventario y agilidad criptográfica; los esquemas híbridos combinan mecanismos clásicos y poscuánticos.

## 6. Protocolos seguros

| Protocolo | Función y puerto habitual |
| --- | --- |
| TLS | Protección de comunicaciones de aplicación; no tiene un único puerto. |
| HTTPS | HTTP sobre transporte protegido; habitualmente 443. |
| SSH | Acceso remoto y canales seguros; TCP 22. |
| SFTP | Transferencia de archivos mediante SSH. |
| FTPS | FTP protegido mediante TLS. |
| IPsec | Protección de paquetes IP mediante AH o ESP según configuración. |
| Kerberos | Autenticación mediante tickets; TCP/UDP 88. |
| SNMPv3 | Gestión de red con seguridad configurable. |

<mark>TLS proporciona confidencialidad e integridad y normalmente autenticación del servidor; mTLS añade autenticación del cliente mediante certificado. TLS 1.3 (RFC 9846) elimina numerosos mecanismos heredados. SSL y TLS 1.0/1.1 no deben utilizarse en nuevos despliegues.</mark>

SSH verifica la identidad del servidor mediante claves de host y permite autenticación de usuario por clave pública u otros mecanismos. SFTP no es FTP sobre TLS.

La guía CCN-STIC 807, edición de noviembre de 2026, apartado 4.2.1, exige para el intercambio de claves de SSHv2 mecanismos autorizados de acuerdo de claves con una fortaleza de seguridad de al menos **112 bits**. Esta fortaleza no equivale a la longitud nominal de las claves. La tabla 4-4 de la guía distingue, por ejemplo, mecanismos de 112 bits de categoría limitada y mecanismos de 128 bits o superior de categoría recomendada. El umbral no autoriza automáticamente cualquier algoritmo que alcance esa fortaleza: deben respetarse también la categoría de uso, las restricciones y los demás requisitos de la guía.

## 7. Firma digital y certificados

### 7.1. Firma y verificación

<mark>La <u>firma digital</u> utiliza un algoritmo de firma y una clave privada para generar un valor verificable con la clave pública correspondiente.</mark>

Firmar no equivale a cifrar con clave privada: RSA-PSS, ECDSA y EdDSA tienen operaciones propias. La firma no proporciona confidencialidad ni garantiza por sí sola el no repudio jurídico.

![Firma del documento mediante clave privada y algoritmo de firma; el verificador recibe documento y firma y usa la clave pública para comprobarlos.](../../recursos/imagenes/firma-digital-verificacion.svg)

### 7.2. Infraestructura de clave pública

<mark>PKI (Public Key Infrastructure) comprende entidades, políticas y mecanismos para gestionar certificados y claves.</mark>

| Elemento | Función |
| --- | --- |
| <mark>CA (Certification Authority)</mark> | <mark>Emite y firma certificados.</mark> |
| <mark>RA (Registration Authority)</mark> | <mark>Verifica identidades y solicitudes según política.</mark> |
| <mark>Certificado X.509</mark> | <mark>Vincula una clave pública con un sujeto y otros atributos.</mark> |
| <mark>CRL (Certificate Revocation List)</mark> | <mark>Lista publicada de certificados revocados.</mark> |
| <mark>OCSP (Online Certificate Status Protocol)</mark> | <mark>Consulta del estado de un certificado.</mark> |
| <mark>TSA (Time-Stamping Authority)</mark> | <mark>Emite sellos de tiempo.</mark> |

![Cadena de certificación con raíz de confianza, CA intermedia y certificado del titular; la validación comprueba la cadena de firmas.](../../recursos/imagenes/pki-cadena-certificados.svg)

Validación: firmas, anclaje de confianza, vigencia, restricciones, usos de clave, identidad y revocación según política. Autofirmado no significa confiable.

### 7.3. Formatos y conservación

| Formato | Uso |
| --- | --- |
| DER | Codificación binaria ASN.1. |
| PEM | Representación textual Base64 con delimitadores. |
| PKCS#10 | Solicitud de certificado. |
| <mark>PKCS#12</mark> | <mark>Contenedor de certificados y claves privadas, normalmente protegido.</mark> |
| CMS / CAdES | Firmas y estructuras criptográficas basadas en CMS; la representación binaria puede resultar compacta para archivos de gran tamaño frente a determinadas representaciones XML con contenido codificado en Base64. |
| XAdES | Firmas avanzadas basadas en XML. |
| PAdES | Firmas avanzadas en PDF. |

<mark>Un sello de tiempo RFC 3161 acredita la existencia de unos datos en un instante según la autoridad emisora. Los perfiles de firma de larga duración incorporan evidencias de validación y sellos según formato.</mark>

### 7.4. Herramientas de administración criptográfica

| Comando | Función |
| --- | --- |
| `sha256sum` | Calcula resumen SHA-256 de archivos. |
| `sha256sum -c` | Comprueba resúmenes de un fichero de verificación. |
| `Get-FileHash -Algorithm SHA256` | Calcula hash en PowerShell. |
| `openssl version` | Consulta versión de OpenSSL. |
| `openssl dgst -sha256` | Calcula resumen SHA-256. |
| `openssl x509 -in certificado.pem -noout -text` | Inspecciona certificado X.509. |
| `openssl req -new` | Genera una solicitud CSR con parámetros apropiados. |
| `openssl verify -CAfile` | Verifica certificado usando autoridades de confianza indicadas. |
| `openssl s_client -connect` | Diagnostica conexión TLS; no sustituye validación de identidad. |
| `gpg --list-keys` | Lista claves públicas OpenPGP. |
| <mark>`gpg --verify`</mark> | <mark>Verifica firma OpenPGP.</mark> |
| `manage-bde -status` | Consulta estado BitLocker. |
| `Get-BitLockerVolume` | Consulta volúmenes BitLocker. |
| `cryptsetup luksDump` | Consulta metadatos LUKS de dispositivo. |

## 8. Infraestructura física de un CPD

### 8.1. Organización y equipamiento

<mark>Un <u>centro de proceso de datos (CPD)</u> aloja infraestructura informática, comunicaciones y sistemas auxiliares para mantener condiciones de funcionamiento controladas.</mark>

En la distribución de cableado de un CPD según ANSI/TIA-942 se distinguen áreas funcionales:

| Área | Función |
| --- | --- |
| <mark>MDA (Main Distribution Area)</mark> | <mark>Distribución principal y conexión troncal.</mark> |
| <mark>IDA (Intermediate Distribution Area)</mark> | <mark>Distribución intermedia cuando la arquitectura lo requiere.</mark> |
| <mark>HDA (Horizontal Distribution Area)</mark> | <mark>Distribución horizontal hacia equipos.</mark> |
| <mark>EDA (Equipment Distribution Area)</mark> | <mark>Ubicación de equipos finales, como servidores y almacenamiento.</mark> |
| <mark>ZDA (Zone Distribution Area)</mark> | <mark>Punto de distribución opcional dentro del cableado horizontal.</mark> |

| Elemento | Función |
| --- | --- |
| Rack | Armario normalizado para equipos; 1 U equivale a 44,45 mm. |
| PDU (Power Distribution Unit) | Distribución eléctrica dentro del rack. |
| Cableado estructurado | Conexiones organizadas y documentadas. |
| ODF (Optical Distribution Frame) / panel de parcheo | Terminación y distribución de fibra o cobre según elemento. |
| KVM (Keyboard, Video, Mouse) | Acceso a teclado, vídeo y ratón de varios equipos. |
| DCIM (Data Center Infrastructure Management) | Gestión de infraestructura, capacidad, energía y condiciones ambientales. |

Diseño: carga del suelo, espacio, accesibilidad, separación de recorridos y protección contra incendios. Suelo técnico opcional.

Racks de 19 pulgadas: anchura nominal de montaje. ANSI/TIA-568: cableado. CCTV: circuito cerrado de televisión.

### 8.2. Alimentación eléctrica

<mark>Un SAI (Sistema de Alimentación Ininterrumpida), o UPS (Uninterruptible Power Supply), mantiene temporalmente el suministro y puede acondicionar la energía. El generador proporciona autonomía prolongada según combustible y capacidad.</mark>

| Tipo de SAI | Característica |
| --- | --- |
| Offline / standby | Conmuta a batería ante anomalías. |
| Line-interactive | Regula tensión y conmuta cuando corresponde. |
| Online de doble conversión | Alimenta normalmente la carga mediante conversión continua. |

N representa la capacidad necesaria; N+1 añade una unidad redundante; 2N duplica la capacidad mediante sistemas completos. La redundancia de componentes no garantiza por sí sola independencia de rutas ni tolerancia a todos los fallos.

EPO (Emergency Power Off): desconexión eléctrica de emergencia según diseño.

### 8.3. Climatización y protección ambiental

<mark>HVAC (Heating, Ventilation and Air Conditioning) comprende calefacción, ventilación y climatización. Los pasillos fríos enfrentan entradas de aire de equipos y los calientes sus salidas.</mark> El confinamiento reduce mezcla de corrientes. CRAC (Computer Room Air Conditioner) y CRAH (Computer Room Air Handler) son sistemas de climatización de sala; habitualmente CRAC utiliza expansión directa y CRAH agua refrigerada; también existen refrigeración en fila y refrigeración líquida.

Supervisión: temperatura de entrada, humedad, punto de rocío, fugas y caudal; recomendaciones ASHRAE. Detección temprana por aspiración y extinción según normativa.

NFPA 75 es una referencia de protección contra incendios de equipos de tecnología de la información. No existe una consigna universal obligatoria de 21 °C y 50 % de humedad relativa para todos los CPD.

![Filas de racks en pasillos fríos y calientes alternos, con flechas de entrada y salida de aire.](../../recursos/imagenes/cpd-pasillos-frio-caliente.svg)

### 8.4. Disponibilidad y eficiencia

| Nivel Uptime Institute | Característica |
| --- | --- |
| <mark>Tier I</mark> | <mark>Capacidad básica.</mark> |
| <mark>Tier II</mark> | <mark>Componentes de capacidad redundantes.</mark> |
| <mark>Tier III</mark> | <mark>Mantenimiento concurrente.</mark> |
| <mark>Tier IV</mark> | <mark>Tolerancia a fallos según criterios del estándar.</mark> |

<mark>Los niveles Tier describen topología de infraestructura y no garantizan porcentajes fijos de disponibilidad de aplicaciones. ANSI/TIA-942 y EN 50600 son referencias distintas de diseño de centros de datos.</mark>

<mark>PUE (Power Usage Effectiveness) = energía total del CPD / energía TI en el mismo periodo. Cuanto más próximo a 1, menor sobrecarga energética relativa.</mark>

| Indicador | Definición |
| --- | --- |
| DCiE (Data Center infrastructure Efficiency) | Inverso de PUE, expresado habitualmente en porcentaje. |
| CUE (Carbon Usage Effectiveness) | Emisiones de CO₂ equivalente asociadas a la energía por unidad de energía TI. |
| WUE (Water Usage Effectiveness) | Uso de agua por unidad de energía TI, según límites de medición. |
| ERE (Energy Reuse Effectiveness) | Energía total menos energía reutilizada, dividida por energía TI. |

DCiE = 100 / PUE; para PUE 1,5, DCiE 66,7 %. TIA-942 utiliza niveles Rated, distintos de Tier de Uptime Institute.

## 9. Sistemas de gestión de incidencias

### 9.1. Gestión de servicios

| Concepto | Significado |
| --- | --- |
| Evento | Cambio de estado relevante para la gestión. |
| Incidencia | Interrupción no planificada o reducción de calidad de un servicio. |
| Problema | Causa real o potencial de una o varias incidencias. |
| Solicitud de servicio | Petición normalizada de un usuario. |
| Cambio | Adición, modificación o retirada que puede afectar a servicios. |

<mark>ITIL proporciona prácticas de gestión de servicios; ISO/IEC 20000-1 establece requisitos para sistemas de gestión de servicios. La gestión de incidencias busca restaurar el servicio; la de problemas busca gestionar causas y reducir recurrencia.</mark>

### 9.2. Ciclo de vida

<mark>Prioridad: impacto y urgencia. Escalado funcional: especialistas; jerárquico: responsables. L1, L2 y L3: niveles organizativos.</mark>

Ticket: identificador, usuario, servicio, descripción, prioridad, estado, asignación, actuaciones y tiempos. SLA: compromiso de servicio; OLA: acuerdo interno. MTTR: tiempo medio de reparación, recuperación o resolución según definición.

| Herramienta | Orientación |
| --- | --- |
| GLPI | Gestión de servicios, tickets e inventario. |
| Jira Service Management / ServiceNow / Remedy | Gestión de servicios y flujos de trabajo. |
| Request Tracker / osTicket / Zammad | Seguimiento de solicitudes y tickets. |
| Redmine / Bugzilla / MantisBT / Trac | Seguimiento de defectos y tareas de proyectos. |
| OTRS | Gestión de servicios y solicitudes. |

Las funcionalidades dependen del producto y edición.

### 9.3. Incidentes de ciberseguridad

<mark>Un incidente de seguridad compromete o amenaza información o servicios. Ciclo operativo: preparación → detección y análisis → contención → erradicación → recuperación → aprendizaje. NIST SP 800-61 Rev. 3 (abril de 2025) integra respuesta a incidentes en CSF 2.0 y sustituye la revisión 2.</mark> Govern, Identify y Protect apoyan la preparación; Detect, Respond y Recover, la respuesta y recuperación.

| Elemento | Función |
| --- | --- |
| <mark>SOC (Security Operations Center)</mark> | <mark>Supervisión y operación de seguridad.</mark> |
| <mark>CSIRT (Computer Security Incident Response Team)</mark> | <mark>Coordinación y respuesta a incidentes.</mark> |
| <mark>SIEM (Security Information and Event Management)</mark> | <mark>Recogida, normalización y correlación de eventos de seguridad. Ejemplos: IBM QRadar y OSSIM.</mark> |
| <mark>SOAR (Security Orchestration, Automation and Response)</mark> | <mark>Orquestación y automatización de respuestas mediante flujos o playbooks.</mark> |
| <mark>CTI (Cyber Threat Intelligence)</mark> | <mark>Inteligencia sobre amenazas.</mark> |
| <mark>TIP (Threat Intelligence Platform)</mark> | <mark>Gestión y correlación de inteligencia.</mark> |
| <mark>CERT (Computer Emergency Response Team)</mark> | <mark>Denominación de equipos de respuesta.</mark> |
| <mark>STIX / TAXII</mark> | <mark>Representación e intercambio de inteligencia de amenazas, respectivamente.</mark> |

Elastic Stack puede utilizarse para centralizar y analizar registros. La preservación de evidencias requiere origen, integridad, acceso y cadena de custodia. La contención limita la propagación; la erradicación elimina la causa y la recuperación restablece el servicio. La notificación se realiza según el régimen aplicable, el ENS y los procedimientos del CCN-CERT. Ante ransomware: aislar sistemas afectados, preservar evidencias, coordinar respuesta y recuperar desde copias verificadas.

### 9.4. Soluciones de ciberseguridad del CCN

<mark>El Centro Criptológico Nacional (CCN) desarrolla y promueve soluciones para la gestión de la ciberseguridad.</mark>

| Área | Solución | Función |
| --- | --- | --- |
| <mark>Riesgos</mark> | <mark>PILAR / μPILAR</mark> | <mark>Análisis y gestión de riesgos.</mark> |
| Adecuación al ENS | AMPARO / INES | Apoyo a conformidad e información sobre el estado de seguridad. |
| Auditoría | ANA / ROCÍO | Evaluación de exposición, cumplimiento técnico y configuraciones según la solución. |
| Auditoría | CLARA | Comprobación de configuraciones y cumplimiento técnico ENS/STIC en Windows y Linux compatibles. |
| Exposición | ELSA | Identificación de superficie de ataque. |
| Malware | ADA | Análisis avanzado, estático y dinámico de código dañino; integra las capacidades de las antiguas soluciones MARÍA (análisis estático) y MARTA (análisis dinámico en sandbox). |
| Puestos | CLAUDIA / microCLAUDIA | Detección de amenazas y medidas de vacunación. |
| <mark>Red</mark> | <mark>CARMEN</mark> | <mark>Análisis del tráfico y detección de amenazas persistentes avanzadas.</mark> |
| <mark>Red</mark> | <mark>EMMA</mark> | <mark>Visibilidad y control de activos conectados, vigilancia y respuesta en la infraestructura de red.</mark> |
| Eventos | GLORIA | Gestión de registros para responder a incidentes y amenazas. |
| Eventos | MÓNICA | Gestión de eventos e información de seguridad. |
| <mark>Incidentes</mark> | <mark>LUCÍA</mark> | <mark>Coordinación y gestión federada de tickets de ciberincidentes.</mark> |
| Inteligencia | REYES | Intercambio de información sobre ciberamenazas. |
| Información | IRIS | Visualización de información sobre ciberseguridad. |
| Datos | CARLA / OLVIDO / metaOLVIDO | Protección y trazabilidad, borrado seguro y limpieza de metadatos, respectivamente. |
| Formación | ÁNGELES / ATENEA / VANESA | Formación, retos y recursos audiovisuales. |
| Simulación | ELENA | Simulador de técnicas de cibervigilancia. |
| Otros servicios | LORETO / CCNDroid | Almacenamiento y seguridad de dispositivos Android, respectivamente. |

LUCÍA coordina incidentes y sistemas de alerta temprana SAT-SARA y SAT-INET.

## 10. Control remoto de puestos de usuario

### 10.1. Tecnologías

| Tecnología | Característica |
| --- | --- |
| <mark>RDP (Remote Desktop Protocol)</mark> | <mark>Escritorio remoto Windows; habitualmente TCP 3389 y, según configuración, UDP 3389.</mark> |
| VNC (Virtual Network Computing) | Acceso gráfico mediante RFB; habitualmente TCP 5900 más número de pantalla. |
| SSH | Consola remota cifrada. |
| WinRM | Administración Windows mediante WS-Management; TCP 5985/5986 habitualmente. |
| Asistencia rápida | Soporte remoto con interacción y autorización del usuario. |
| RMM (Remote Monitoring and Management) | Supervisión y administración remota centralizada de puestos. |

<mark>Escritorio independiente y asistencia sobre sesión interactiva son distintos. VNC no garantiza cifrado. NLA (Network Level Authentication): autentica antes de establecer sesión RDP completa.</mark>

Asistencia remota: TeamViewer, AnyDesk, Chrome Remote Desktop y LogMeIn. Citrix: acceso a aplicaciones y escritorios virtuales.

### 10.2. Administración y protección

<mark>Soporte remoto: autorización, identidad individual, mínimo privilegio, cifrado, MFA y registro. No exponer directamente servicios administrativos a Internet sin controles adecuados.</mark>

| Comando | Función |
| --- | --- |
| `mstsc` | Cliente de escritorio remoto RDP. |
| `Test-NetConnection -Port 3389` | Comprueba conectividad TCP con un destino indicado. |
| `Enter-PSSession -ComputerName` | Sesión remota PowerShell interactiva. |
| `Invoke-Command -ComputerName` | Ejecuta comandos remotos autorizados. |
| `winrm enumerate winrm/config/listener` | Consulta listeners WinRM. |
| `ssh` / `sftp` | Consola segura / transferencia mediante SSH. |

La prueba TCP no comprueba autenticación.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Real Decreto 311/2022: Esquema Nacional de Seguridad](https://www.boe.es/eli/es/rd/2022/05/03/311).
- [CCN-CERT](https://www.ccn-cert.cni.es/).
- [Portal de Administración Electrónica: MAGERIT](https://administracionelectronica.gob.es/).
- [ISO: ISO/IEC 27001](https://www.iso.org/standard/27001).
- [NIST SP 800-30: evaluación de riesgos](https://csrc.nist.gov/pubs/sp/800/30/r1/final).
- [Common Criteria](https://www.commoncriteriaportal.org/).
- [OWASP](https://owasp.org/).
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework).
- [CVE](https://www.cve.org/).
- [CWE](https://cwe.mitre.org/).
- [FIRST: CVSS](https://www.first.org/cvss/).
- [FIRST: EPSS](https://www.first.org/epss/).
- [CISA: KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).
- [NIST FIPS 197: AES](https://csrc.nist.gov/pubs/fips/197/final).
- [NIST FIPS 186-5: firma digital](https://csrc.nist.gov/pubs/fips/186-5/final).
- [NIST FIPS 203: ML-KEM](https://csrc.nist.gov/pubs/fips/203/final).
- [NIST FIPS 204: ML-DSA](https://csrc.nist.gov/pubs/fips/204/final).
- [NIST FIPS 205: SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final).
- [RFC 9846: TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846).
- [RFC 5280: certificados X.509](https://www.rfc-editor.org/rfc/rfc5280).
- [RFC 6960: OCSP](https://www.rfc-editor.org/rfc/rfc6960).
- [RFC 3161: sellado de tiempo](https://www.rfc-editor.org/rfc/rfc3161).
- [Uptime Institute: Tier Standard](https://uptimeinstitute.com/tiers).
- [ASHRAE](https://www.ashrae.org/).
- [NIST SP 800-61 Rev. 3: respuesta a incidentes](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
- [Microsoft: administración remota](https://learn.microsoft.com/windows-server/remote/).
- [CCN-CERT: CARMEN](https://www.ccn-cert.cni.es/es/soluciones-seguridad/carmen?format=html).
- [CCN-CERT: vigilancia y control de red con EMMA](https://www.ccn-cert.cni.es/es/seguridad-al-dia/actualidad-ccn/10088-emma-medidas-complementarias-de-vigilancia-del-ccn-cert-2.html).
- [CCN-CERT: glosario CCN-STIC 401](https://www.ccn-cert.cni.es/es/pdf/guias/series-ccn-stic/400-guias-generales/976-ccn-cert-401-glosario-y-abreviaturas/file.html).
- [Federal Select Agent Program: seguridad física y control de acceso](https://www.selectagents.gov/compliance/guidance/security-plan/access.htm).
- [RFC 3058: uso de IDEA en CMS](https://www.rfc-editor.org/rfc/rfc3058).
- [CCN-CERT: CLARA](https://www.ccn-cert.cni.es/es/soluciones-seguridad/clara).
- [CCN-CERT: integración de MARTA en ADA](https://www.ccn-cert.cni.es/es/seguridad-al-dia/actualidad-ccn/11108-el-ccn-cert-integra-las-capacidades-de-la-solucion-marta-en-ada.html).
- [CCN-CERT: integración de MARÍA en ADA](https://www.ccn-cert.cni.es/es/seguridad-al-dia/actualidad-ccn/11910-el-ccn-cert-integra-las-capacidades-de-la-solucion-maria-en-ada.html).
- [NIST — National Vulnerability Database](https://nvd.nist.gov/).
- [CCN-STIC 807 — Criptología de empleo en el ENS](https://www.ccn-cert.cni.es/es/800-guia-esquema-nacional-de-seguridad/513-ccn-stic-807-criptologia-de-empleo-en-el-ens/file.html).
- [CCN-CERT — Soluciones de ciberseguridad](https://www.ccn-cert.cni.es/es/soluciones-seguridad?format=html).
- [NIST SP 800-207: Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final).
- [OWASP Top 10:2025](https://top10.owasp.org/2025/es/).
- [MITRE ATT&CK](https://attack.mitre.org/).
- [CISA: StopRansomware](https://www.cisa.gov/stopransomware/ransomware-guide).
- [NIST: migración a criptografía poscuántica](https://pages.nist.gov/nccoe-migration-post-quantum-cryptography/).
- [OpenSSL: documentación](https://docs.openssl.org/).
