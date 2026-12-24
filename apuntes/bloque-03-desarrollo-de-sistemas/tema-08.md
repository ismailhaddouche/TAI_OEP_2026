# Tema 8. Accesibilidad, diseño universal y usabilidad. Acceso y usabilidad de las tecnologías, productos y servicios relacionados con la sociedad de la información. Confidencialidad y disponibilidad de la información en puestos de usuario final. Conceptos de seguridad en el desarrollo de los sistemas.

**Bloque III. Desarrollo de sistemas**

## 1. Accesibilidad, diseño universal y usabilidad

### 1.1. Conceptos fundamentales

<mark>La <u>accesibilidad universal</u> es la condición que permite comprender y utilizar entornos, procesos, bienes, productos, servicios y dispositivos de forma segura, cómoda y autónoma. Comprende la accesibilidad cognitiva (art. 2.k del Real Decreto Legislativo 1/2013).</mark>

<mark>El <u>diseño universal o diseño para todas las personas</u> concibe productos, entornos, programas y servicios utilizables por todas las personas en la mayor medida posible desde su origen, sin adaptaciones especializadas. No excluye productos de apoyo cuando sean necesarios (art. 2.l).</mark>

<mark>La <u>usabilidad</u> mide la eficacia, eficiencia y satisfacción de usuarios concretos al alcanzar objetivos en un contexto de uso determinado (ISO 9241-11:2018).</mark>

ISO/IEC 25010:2023 describe la calidad del producto software. Dentro de ese modelo, la <u>capacidad de interacción</u> abarca propiedades como la facilidad de aprendizaje y la protección frente a errores de usuario.

| Concepto | Finalidad | Ejemplo |
| --- | --- | --- |
| Accesibilidad | Eliminar barreras. | Formulario operable por teclado. |
| Diseño universal | Prevenir barreras desde el origen. | Interfaz con varios modos de interacción. |
| Usabilidad | Facilitar el cumplimiento de objetivos. | Trámite sencillo y comprensible. |
| Interfaz de usuario (UI, User Interface) | Elementos de interacción, presentación y control. | Formularios, botones y menús. |
| Experiencia de usuario (UX, User Experience) | Considerar percepciones y respuestas derivadas del uso. | Confianza durante el trámite. |
| Ajuste razonable | Adaptación necesaria en un caso particular sin carga desproporcionada o indebida. | Formato alternativo accesible. |

Un formulario operable por teclado puede seguir siendo poco usable si no explica cómo corregir un error. El teclado elimina una barrera de acceso; el mensaje claro facilita completar el trámite. Diseñar ambas opciones desde el principio no excluye adaptar un caso particular.

### 1.2. Barreras y principios del diseño universal

| Barrera | Ejemplo | Medida |
| --- | --- | --- |
| Visual | Bajo contraste o texto diminuto. | Ampliación, contraste y alternativas textuales. |
| Auditiva | Aviso únicamente sonoro. | Subtítulos, transcripciones y avisos visuales. |
| Motora | Operación exclusiva mediante ratón. | Teclado, pulsadores y objetivos táctiles adecuados. |
| Cognitiva | Navegación impredecible. | Lenguaje claro, ayuda y estructura coherente. |
| Tecnológica | Conexión lenta o dispositivo antiguo. | Diseño adaptable, rendimiento y mejora progresiva. |

<mark>Las limitaciones pueden ser permanentes, temporales o situacionales. La accesibilidad cognitiva comprende lectura fácil, pictogramas y sistemas alternativos y aumentativos de comunicación. Lectura fácil no equivale simplemente a resumir.</mark>

<mark>El Center for Universal Design de la Universidad Estatal de Carolina del Norte formuló siete principios. En una interfaz pueden aplicarse a las barreras de la tabla anterior. El [régimen general de los derechos y la accesibilidad de las personas con discapacidad](../bloque-01-organizacion-del-estado-y-administracion-electronica/tema-05.md#61-derechos-y-accesibilidad) establece sus garantías jurídicas.</mark>

| Principio | Aplicación a las TIC |
| --- | --- |
| Uso equitativo | Acceso equivalente sin segregación innecesaria. |
| Flexibilidad de uso | Diferentes métodos de interacción. |
| Uso simple e intuitivo | Navegación comprensible. |
| Información perceptible | Alternativas sensoriales. |
| Tolerancia al error | Prevención, confirmación y recuperación. |
| Bajo esfuerzo físico | Reducir acciones y movimientos innecesarios. |
| Tamaño y espacio para aproximación y uso | Controles alcanzables y espacio suficiente. |

### 1.3. Productos de apoyo

| Tecnología | Función |
| --- | --- |
| <mark>Lectores de pantalla (NVDA, JAWS, VoiceOver, TalkBack, Orca)</mark> | <mark>Presentación mediante voz o salida braille. NVDA (NonVisual Desktop Access) es software libre y de código abierto para Windows; JAWS es una solución comercial.</mark> |
| Línea braille | Representación táctil de caracteres. |
| Magnificador (ZoomText) | Ampliación de contenido y ajuste visual. |
| Reconocimiento de voz | Dictado y control hablado. |
| Teclado en pantalla y pulsadores | Métodos alternativos de entrada. |
| Seguimiento ocular | Control mediante la mirada. |
| Subtitulado | Acceso textual al contenido sonoro. |

<mark>VoiceOver se integra en macOS e iOS; TalkBack se asocia a Android y Orca a entornos GNU/Linux. El licornio es un puntero o varilla sujeto a la cabeza para señalar o accionar elementos.</mark>

El árbol de accesibilidad del navegador o sistema operativo expone nombres, roles, estados y relaciones a los productos de apoyo mediante APIs; no es una copia literal del DOM.

## 2. Marco normativo de accesibilidad

### 2.1. Normas generales

| Norma | Objeto |
| --- | --- |
| Convención de la ONU sobre los derechos de las personas con discapacidad, artículo 9 | Accesibilidad a entornos, información y servicios. |
| <mark>Directiva (UE) 2016/2102</mark> | <mark>Sitios web y aplicaciones móviles del sector público.</mark> |
| <mark>Directiva (UE) 2019/882</mark> | <mark>Requisitos de accesibilidad de determinados productos y servicios.</mark> |
| Real Decreto Legislativo 1/2013 | Derechos, igualdad de oportunidades y accesibilidad universal. |
| Real Decreto 1494/2007 | Acceso a tecnologías y servicios de la sociedad de la información. |
| <mark>Real Decreto 1112/2018</mark> | <mark>Accesibilidad web y móvil del sector público.</mark> |
| Real Decreto 193/2023 | Accesibilidad y no discriminación en bienes y servicios disponibles al público. |
| Ley 11/2023, título I | Transposición de la Directiva (UE) 2019/882. |

<mark>El artículo 24 del Real Decreto Legislativo 1/2013 regula específicamente la accesibilidad y no discriminación en tecnologías, productos y servicios de la sociedad de la información y medios de comunicación social.</mark> El Real Decreto 1112/2018 transpone la Directiva (UE) 2016/2102, derogó los arts. 5, 6 y 7 del Reglamento del Real Decreto 1494/2007 y modificó su art. 9.

<mark>UNE 170001-1 establece los criterios DALCO (deambulación, aprehensión, localización y comunicación); UNE 170001-2, los requisitos del sistema de gestión de la accesibilidad universal. Son normas técnicas, no sustituyen obligaciones legales.</mark>

### 2.2. Real Decreto 1112/2018

<mark>El art. 2 incluye las Administraciones públicas, el sector público institucional, las asociaciones constituidas por entidades públicas y la Administración de Justicia.</mark> La disposición adicional segunda establece criterios para determinados órganos constitucionales y de control, en sus actividades sujetas al Derecho Administrativo y con sujeción a su normativa específica; el inciso que incluía las asambleas legislativas autonómicas fue anulado por la STC 100/2019. La disposición adicional primera contempla sitios y aplicaciones de servicios públicos, con financiación pública y de centros privados educativos sostenidos con fondos públicos.

Los sitios web y aplicaciones móviles deben ser perceptibles, operables, comprensibles y robustos. Incluye textos, imágenes, documentos, multimedia pregrabada, formularios, firma y pago electrónicos. La accesibilidad se integra en diseño, gestión y mantenimiento.

El art. 3 excluye, bajo condiciones, documentos ofimáticos antiguos, multimedia anterior a las fechas previstas o en directo, determinados mapas (con alternativa para información esencial de navegación), contenidos de terceros que el sujeto obligado no financia ni desarrolla y que no están bajo su control, y archivos sin contenido necesario para tareas administrativas activas que no se han actualizado ni editado desde la entrada en vigor. Las intranets y extranets anteriores al 23 de septiembre de 2019 quedan excluidas hasta su revisión sustancial. El art. 7 permite excepciones por carga desproporcionada, previa evaluación motivada por escrito y revisada al menos anualmente; falta de tiempo, prioridad o conocimientos no basta. Deben declararse las partes afectadas y ofrecer alternativas accesibles cuando proceda.

### 2.3. Declaración, comunicaciones y revisión

<mark>El art. 15 exige una declaración de accesibilidad clara, detallada, exhaustiva y accesible, actualizada **al menos una vez al año** o cada vez que se realice una revisión del art. 17. El modelo se establece en la Decisión de Ejecución (UE) 2018/1523. Se enlaza desde todas las páginas mediante «Accesibilidad» o equivalente.</mark> Identifica conformidad plena, parcial o nula, contenidos no accesibles, vías de comunicación y reclamación.

| Mecanismo | Finalidad |
| --- | --- |
| Comunicación (arts. 10–11) | Notificar incumplimientos, dificultades, consultas y sugerencias. |
| Solicitud de información accesible (art. 12) | Solicitar información excluida o exenta por carga desproporcionada. |
| Queja (art. 12) | Manifestar disconformidad con los requisitos de accesibilidad. |
| Reclamación (art. 13) | Oponerse a la respuesta, su insuficiencia o la ausencia de respuesta. |

<mark>En la AGE, el plazo ordinario de respuesta a solicitudes de información accesible y quejas (art. 12) es de **20 días hábiles**; reclamaciones (art. 13), **dos meses**.</mark> Puede suspenderse el plazo para requerir aclaraciones durante diez días hábiles. La falta de respuesta en plazo a la solicitud o queja permite reclamar; el silencio en la reclamación es desestimatorio. Cabe recurso administrativo conforme al art. 14. La STC 100/2019 delimitó el carácter básico de ciertos preceptos; los detalles procedimentales no se aplican necesariamente de forma uniforme a todas las comunidades autónomas.

**Tramitación de solicitudes y quejas**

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
    A(["Inicio"]) --> B["Solicitud de información<br/>accesible o queja"]
    B --> C["Tramitación por la entidad"]
    C --> D{"¿Respuesta satisfactoria<br/>en plazo?"}
    D -->|Sí| E(["Finalización"])
    D -->|No| F["Posible reclamación"]
    F --> G["Unidad responsable<br/>o superior jerárquico"]
    G --> H["Resolución y posibles recursos"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,F,G categoria;
    class E,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Las revisiones se realizan durante diseño, antes de puesta en funcionamiento y periódicamente durante mantenimiento. Las unidades responsables de accesibilidad (URA) coordinan cumplimiento, revisiones, comunicaciones, formación e informes. El Observatorio de Accesibilidad Web (OAW) proporciona guías y herramientas.

| Modalidad | Ámbito | Finalidad |
| --- | --- | --- |
| Simplificada | Sitios web. | Detectar incumplimientos mediante una muestra y comprobaciones simplificadas. |
| En profundidad | Sitios web y aplicaciones móviles. | Evaluar exhaustivamente los requisitos aplicables en la muestra seleccionada. |

La Decisión de Ejecución (UE) 2018/1524 regula seguimiento simplificado y en profundidad. Las URA elaboran informes anuales; el Estado informa a la Comisión Europea cada tres años. La certificación es voluntaria y no sustituye revisión ni declaración.

### 2.4. Accesibilidad de productos y servicios

<mark>La Directiva (UE) 2019/882, Acta Europea de Accesibilidad, se transpone mediante el título I de la Ley 11/2023, aplicable con carácter general desde el **28 de junio de 2025**, sin perjuicio de excepciones y transitorios.</mark>

| Productos comprendidos | Servicios comprendidos |
| --- | --- |
| Sistemas informáticos de uso general de consumo y sus sistemas operativos. | Determinados servicios de comunicaciones electrónicas. |
| Terminales de pago y determinados terminales de autoservicio. | Acceso a servicios de comunicación audiovisual. |
| Determinados equipos terminales de comunicaciones y acceso audiovisual. | Determinados elementos de transporte de viajeros. |
| Lectores electrónicos. | Banca de consumo, libros electrónicos y comercio electrónico. |

Fabricantes, importadores y distribuidores tienen obligaciones diferenciadas; para productos se prevén evaluación de conformidad, declaración UE y marcado CE cuando corresponda. Los prestadores informan y mantienen la conformidad. Existen exenciones para microempresas prestadoras de servicios y límites por modificación fundamental o carga desproporcionada; no son exenciones generales. El Real Decreto 193/2023 regula accesibilidad y no discriminación en bienes y servicios disponibles al público.

### 2.5. Estándar armonizado

<mark>EN 301 549 establece requisitos de accesibilidad TIC para sitios, software, documentos y hardware. El Portal de Administración Electrónica identifica **EN 301 549 V3.2.1 (2021-03)**, adoptada como UNE-EN 301549:2022, como referencia armonizada para la Directiva (UE) 2016/2102, tras la Decisión de Ejecución (UE) 2021/1339.</mark> Incorpora WCAG 2.1 A y AA para contenidos web y requisitos adicionales. WCAG 2.2 no sustituye automáticamente la norma armonizada a efectos jurídicos. ETSI publicó EN 301 549 V4.1.1 (2026-09), revisión destinada a apoyar el Acta Europea de Accesibilidad; su publicación técnica no implica por sí sola la sustitución de la referencia armonizada publicada en el DOUE.

## 3. Accesibilidad web y de interfaces

### 3.1. WAI y WCAG

<mark>La Web Accessibility Initiative (WAI) del W3C desarrolla directrices y recursos de accesibilidad. WCAG distingue principios, pautas, criterios verificables y técnicas informativas (suficientes o recomendables).</mark>

| Referencia | Finalidad |
| --- | --- |
| WCAG (Web Content Accessibility Guidelines) | Accesibilidad de contenidos web. |
| WAI-ARIA (Accessible Rich Internet Applications) | Semántica accesible de interfaces dinámicas. |
| ATAG 2.0 (Authoring Tool Accessibility Guidelines) | Parte A: accesibilidad de herramientas de autor; parte B: apoyo a la creación de contenido accesible. |
| UAAG 2.0 (User Agent Accessibility Guidelines) | Accesibilidad de agentes de usuario: percepción, operación, comprensión, acceso programático y conformidad con especificaciones. Es una nota del W3C. |
| ACT Rules Format 1.1 (Accessibility Conformance Testing) | Formato de reglas de comprobación reproducibles. |
| EARL 1.0 (Evaluation and Report Language) | Vocabulario basado en RDF para representar resultados de evaluación. |

| Versión | Principios | Pautas | Criterios | Evolución |
| --- | ---: | ---: | ---: | --- |
| <mark>WCAG 1.0 (1999)</mark> | <mark>—</mark> | <mark>14</mark> | <mark>—</mark> | <mark>Puntos de verificación por prioridad.</mark> |
| <mark>WCAG 2.0 (2008)</mark> | <mark>4</mark> | <mark>12</mark> | <mark>61</mark> | <mark>Criterios verificables; adoptada como ISO/IEC 40500:2012.</mark> |
| <mark>WCAG 2.1 (2018)</mark> | <mark>4</mark> | <mark>13</mark> | <mark>78</mark> | <mark>Móviles, baja visión y necesidades cognitivas.</mark> |
| <mark>WCAG 2.2 (2023)</mark> | <mark>4</mark> | <mark>13</mark> | <mark>86</mark> | <mark>Foco, interacción y autenticación accesible; ISO/IEC 40500:2025.</mark> |

<mark>POUR: perceptible, operable, comprensible y robusto (Perceivable, Operable, Understandable, Robust). WCAG 2.2 tiene cuatro principios, 13 pautas y 86 criterios (78 + 9 − 1).</mark>

| Principio | Pautas |
| --- | --- |
| Perceptible (1) | 1.1 Alternativas textuales; 1.2 Multimedia dependiente del tiempo; 1.3 Adaptable; 1.4 Distinguible. |
| Operable (2) | 2.1 Accesible por teclado; 2.2 Tiempo suficiente; 2.3 Convulsiones y reacciones físicas; 2.4 Navegable; 2.5 Modalidades de entrada. |
| Comprensible (3) | 3.1 Legible; 3.2 Predecible; 3.3 Ayuda a la entrada. |
| Robusto (4) | 4.1 Compatible. |

| Nivel | Condición |
| --- | --- |
| A | Cumplimiento de todos los criterios A. |
| AA | Cumplimiento de todos los criterios A y AA. |
| AAA | Cumplimiento de todos los criterios A, AA y AAA. |

La conformidad exige páginas y procesos completos, tecnologías compatibles con accesibilidad y ausencia de interferencias; puede emplearse una versión alternativa conforme. AAA no se recomienda como obligación general para sitios completos. Una declaración WCAG voluntaria no equivale a la declaración legal del RD 1112/2018.

### 3.2. Criterios de conformidad

| Criterio | Nivel | Requisito |
| --- | --- | --- |
| 1.1.1 Contenido no textual | A | Alternativas textuales. |
| 1.2.2 Subtítulos pregrabados | A | Subtítulos del audio sincronizado. |
| 1.2.4 Subtítulos en directo | AA | Subtítulos del audio en directo sincronizado. |
| 1.2.5 Audiodescripción pregrabada | AA | Descripción sonora de información visual relevante. |
| 1.3.1 Información y relaciones | A | Semántica identificable mediante software o texto. |
| <mark>1.4.1 Uso del color</mark> | <mark>A</mark> | <mark>Información no transmitida solo por color.</mark> |
| <mark>1.4.3 Contraste mínimo</mark> | <mark>AA</mark> | <mark>4,5:1 para texto normal; 3:1 para texto grande, salvo excepciones.</mark> |
| 1.4.4 Cambio de tamaño del texto | AA | Ampliación al 200 % sin pérdida, con excepciones. |
| 1.4.10 Reajuste del contenido | AA | Reflujo sin desplazamiento bidimensional en las condiciones del criterio. |
| 1.4.11 Contraste no textual | AA | 3:1 en información visual necesaria de controles y gráficos, con excepciones. |

<mark>Texto grande: 18 pt o 14 pt en negrita, o equivalente. El criterio AAA 1.4.6 exige contraste mejorado de 7:1 (normal) y 4,5:1 (grande), salvo excepciones.</mark> El criterio 1.4.10 Reflow se comprueba a ancho equivalente de 320 píxeles CSS o altura de 256 píxeles CSS, según dirección de desplazamiento.

| Criterio | Nivel | Requisito |
| --- | --- | --- |
| 2.1.1 Teclado | A | Funcionalidad operable por teclado, salvo funciones dependientes de trayectoria. |
| 2.1.2 Sin trampas de teclado | A | Posibilidad de abandonar los componentes. |
| 2.2.1 Tiempo ajustable | A | Ajuste, ampliación o desactivación de límites, salvo excepciones. |
| 2.3.1 Tres destellos o por debajo del umbral | A | Reducir riesgo de convulsiones. |
| 2.4.1 Evitar bloques | A | Saltar bloques repetidos. |
| <mark>2.4.3 Orden del foco</mark> | <mark>A</mark> | <mark>Secuencia de navegación coherente.</mark> |
| 2.4.7 Foco visible | AA | Indicador visible de foco. |
| 2.5.1 Gestos del puntero | A | Alternativa a gestos complejos, salvo cuando sean esenciales. |

| Criterio | Nivel | Requisito |
| --- | --- | --- |
| 3.1.1 Idioma de la página | A | Idioma principal identificable. |
| 3.1.6 Pronunciación | AAA | Mecanismo para identificar la pronunciación específica de palabras cuyo significado resulta ambiguo sin conocerla; criterio presente desde WCAG 2.0. |
| 3.2.3 Navegación coherente | AA | Orden relativo consistente de navegación. |
| 3.3.1 Identificación de errores | A | Error y elemento afectado descritos textualmente. |
| 3.3.2 Etiquetas o instrucciones | A | Información necesaria para introducir datos. |
| 3.3.3 Sugerencias ante errores | AA | Ayuda para corregirlos si no compromete seguridad o finalidad. |
| 3.3.4 Prevención de errores | AA | Revisión, confirmación o reversibilidad en determinados envíos legales, financieros o de datos. |
| <mark>4.1.2 Nombre, función, valor</mark> | <mark>A</mark> | <mark>Información accesible sobre componentes.</mark> |
| 4.1.3 Mensajes de estado | AA | Anuncio programático sin traslado obligatorio del foco. |

### 3.3. Novedades de WCAG 2.2

| Criterio añadido | Nivel | Finalidad |
| --- | --- | --- |
| 2.4.11 Foco no oculto (mínimo) | AA | Evitar la ocultación completa del elemento enfocado. |
| 2.4.12 Foco no oculto (mejorado) | AAA | Evitar la ocultación de cualquier parte del elemento. |
| 2.4.13 Apariencia del foco | AAA | Indicador suficientemente visible. |
| <mark>2.5.7 Movimientos de arrastre</mark> | <mark>AA</mark> | <mark>Alternativa al arrastre, salvo excepciones.</mark> |
| <mark>2.5.8 Tamaño del objetivo (mínimo)</mark> | <mark>AA</mark> | <mark>24 × 24 píxeles CSS o excepción aplicable.</mark> |
| <mark>3.2.6 Ayuda coherente</mark> | <mark>A</mark> | <mark>Orden relativo coherente de mecanismos repetidos de ayuda.</mark> |
| 3.3.7 Entrada redundante | A | No pedir de nuevo datos aportados en el mismo proceso, salvo excepciones. |
| 3.3.8 Autenticación accesible (mínimo) | AA | No exigir prueba cognitiva sin alternativa o asistencia admitida. |
| 3.3.9 Autenticación accesible (mejorada) | AAA | Condiciones más estrictas sobre pruebas cognitivas. |

<mark>WCAG 2.2 añade nueve criterios y elimina el 4.1.1 Procesamiento (Parsing). Continúa siendo necesario utilizar marcado semánticamente correcto.</mark>

### 3.4. HTML semántico y WAI-ARIA

<mark>WAI-ARIA aporta nombres, roles, estados y propiedades accesibles cuando HTML nativo no basta. Se prefieren elementos nativos: asignar un rol de botón a un elemento genérico no incorpora automáticamente comportamiento por teclado.</mark>

![Dos formularios comparados: campos sin etiquetas persistentes y error solo por color frente a etiquetas, error textual y foco visible.](../../recursos/imagenes/formulario-accesible.svg)

| Elemento o atributo | Función |
| --- | --- |
| `<main>`, `<nav>`, `<header>` | Regiones semánticas. |
| `<h1>`–`<h6>` | Jerarquía de encabezados. |
| `<label for="...">` | Asociación de etiqueta y campo. |
| `alt` | Alternativa textual de imágenes; vacío para imágenes decorativas. |
| `aria-label`, `aria-labelledby` | Nombre accesible cuando es necesario. |
| `aria-describedby` | Descripción adicional. |
| `aria-expanded`, `aria-pressed` | Estado de componentes. |
| `aria-live` | Anuncio de cambios dinámicos. |
| `role="status"` | Anuncio no urgente de cambios de estado, sin desplazar el foco. |
| `aria-hidden="true"` | Exclusión del árbol de accesibilidad; no debe usarse en elementos enfocados. |

`aria-labelledby` define el nombre accesible mediante identificadores; `aria-describedby` una descripción adicional mediante referencias a otros elementos. `aria-expanded` indica expansión o contracción; `aria-live="polite"` anuncia cambios en una oportunidad adecuada y `assertive` puede interrumpir. `tabindex="0"` incorpora al orden natural de tabulación; `-1` permite foco programático sin tabulación secuencial ordinaria. Evitar valores positivos. Landmarks como main, navigation, banner y search permiten navegar por regiones.

### 3.5. Documentos y dispositivos

| Medio | Medidas |
| --- | --- |
| <mark>Documentos y PDF</mark> | <mark>Encabezados, idioma, orden de lectura, alternativas, tablas y campos etiquetados. PDF/UA (ISO 14289) especifica requisitos de accesibilidad; OCR no aporta necesariamente estructura.</mark> |
| Multimedia | Subtítulos sincronizados (incluidos sonidos relevantes), transcripción y audiodescripción cuando corresponda. |
| Móviles | Lectores de pantalla, etiquetas, tamaño de texto adaptable y alternativas a gestos; no restringir injustificadamente orientación. |
| Hardware y terminales | Controles alcanzables e identificables, información por distintos canales y compatibilidad con ayudas. |

### 3.6. Evaluación de accesibilidad

<mark>WCAG-EM (Website Accessibility Conformance Evaluation Methodology) estructura la evaluación en cinco etapas: definir alcance, explorar el sitio, seleccionar muestra representativa, evaluar la muestra y documentar resultados. Incluye procesos completos cuando proceda.</mark>

| Método | Alcance |
| --- | --- |
| Herramientas automáticas (axe, WAVE, TAW, Lighthouse, QualWeb, eXaminator) | Detectan determinados incumplimientos verificables. QualWeb permite evaluar reglas de accesibilidad web de forma automática. |
| Inspección manual | Semántica, alternativas, contraste, foco y orden de lectura. |
| Navegación por teclado | Acceso, secuencia y ausencia de trampas. |
| Productos de apoyo | Nombres, roles, estados, anuncios e interacción real. |
| <mark>Pruebas con usuarios</mark> | <mark>Barreras en tareas y procesos completos.</mark> |

Lighthouse, integrado en Chrome DevTools, audita rendimiento, accesibilidad, buenas prácticas y optimización para motores de búsqueda (SEO).

Las herramientas automáticas no certifican toda la accesibilidad. El OAW ofrece diagnóstico en línea y el validador W3C comprueba sintaxis, no conformidad accesible completa. El informe identifica criterio, evidencia, impacto y corrección.

## 4. Usabilidad y servicios digitales inclusivos

### 4.1. Dimensiones y diseño centrado en las personas

| Dimensión | Indicador ilustrativo |
| --- | --- |
| Eficacia | Proporción de tareas completadas correctamente. |
| Eficiencia | Tiempo, esfuerzo o recursos empleados. |
| Satisfacción | Valoración de la experiencia. |
| Facilidad de aprendizaje | Esfuerzo inicial para adquirir competencia. |
| Memorización | Facilidad de retomar el uso tras un intervalo. |
| Errores | Frecuencia, gravedad y recuperación. |

<mark>Eficacia: exactitud y completitud al alcanzar objetivos. Eficiencia: relación entre recursos empleados y resultados. Satisfacción: respuesta del usuario al uso. ISO 9241-210:2019 establece el diseño centrado en las personas para sistemas interactivos.</mark>

**Ciclo de diseño centrado en las personas**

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
    A(["Planificar el diseño"]) --> B["Comprender el contexto de uso"]
    B --> C["Especificar requisitos"]
    C --> D["Producir soluciones de diseño"]
    D --> E["Evaluar las soluciones"]
    E --> F{"¿Satisface los requisitos?"}
    F -->|No| B
    F -->|Sí| G(["Solución evaluada"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F categoria;
    class G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

El diseño parte del conocimiento de usuarios, tareas y contextos; incorpora participación de usuarios, evaluación iterativa, experiencia completa y equipos multidisciplinares.

La ley de Hick-Hyman relaciona el tiempo de decisión con el número y la complejidad de las alternativas. Agrupar opciones relacionadas o mostrar primero las más útiles facilita encontrar la adecuada.

### 4.2. Heurísticas de Nielsen

Jakob Nielsen formuló diez heurísticas para evaluar interfaces:

| Heurística | Ejemplo |
| --- | --- |
| <mark>Visibilidad del estado del sistema</mark> | <mark>Confirmar el envío de una solicitud.</mark> |
| Correspondencia con el mundo real | Vocabulario conocido por el usuario. |
| Control y libertad | Cancelar o volver atrás. |
| Consistencia y estándares | Controles y denominaciones uniformes. |
| Prevención de errores | Revisar una operación irreversible. |
| <mark>Reconocimiento antes que recuerdo</mark> | <mark>Mostrar opciones y datos necesarios.</mark> |
| Flexibilidad y eficiencia | Atajos sin excluir a usuarios principiantes. |
| Diseño estético y minimalista | Eliminar información irrelevante. |
| Reconocimiento, diagnóstico y recuperación de errores | Explicar el problema y su solución. |
| Ayuda y documentación | Asistencia localizable y contextual. |

<mark>Son reglas generales de usabilidad, no criterios legales ni WCAG.</mark>

### 4.3. Evaluación y acceso

| Método | Finalidad |
| --- | --- |
| Evaluación heurística | Inspección por especialistas. |
| Recorrido cognitivo (cognitive walkthrough) | Facilidad de descubrir y ejecutar pasos de una tarea. |
| Pruebas de usabilidad | Usuarios representativos realizan tareas realistas. |
| <mark>System Usability Scale (SUS)</mark> | <mark>Diez ítems; puntuación de 0 a 100, no porcentaje de accesibilidad.</mark> |
| Pruebas A/B | Comparación de variantes mediante métricas. |
| Sirius | Metodología heurística de evaluación web. |
| <mark>WUEP (Web Usability Evaluation Process)</mark> | <mark>Integra evaluación en el desarrollo.</mark> |

<mark>Entrevistas, observación, prototipos, cuestionarios y analítica complementan la evaluación. Las guías HHS constituyen una referencia histórica. Una tasa de abandono no identifica por sí sola su causa.</mark>

La brecha digital comprende desigualdades de conexión, dispositivos, competencias y recursos. Se reduce mediante navegación coherente, lenguaje claro, diseño adaptable, formularios comprensibles, autenticación accesible y canales de ayuda. El art. 12 de la Ley 39/2015 regula asistencia en el uso de medios electrónicos, especialmente a quienes no estén obligados a relacionarse electrónicamente y la soliciten.

## 5. Seguridad en puestos de usuario final

### 5.1. Dimensiones, riesgos y amenazas

<mark>El puesto de usuario final comprende dispositivos, sistema operativo, aplicaciones, credenciales y canales de acceso, incluidos portátiles, móviles y escritorios virtuales.</mark>

| Dimensión | Propiedad |
| --- | --- |
| <mark>Confidencialidad</mark> | <mark>Información accesible solo a sujetos autorizados.</mark> |
| <mark>Integridad</mark> | <mark>Ausencia de alteraciones no autorizadas.</mark> |
| <mark>Disponibilidad</mark> | <mark>Información y servicios accesibles cuando se necesitan.</mark> |
| <mark>Autenticidad</mark> | <mark>Identidad u origen verificables.</mark> |
| <mark>Trazabilidad</mark> | <mark>Actuaciones atribuibles y reconstruibles.</mark> |

La tríada CIA es confidencialidad, integridad y disponibilidad; el ENS añade autenticidad y trazabilidad. Amenaza: causa potencial de daño; vulnerabilidad: debilidad aprovechable; riesgo: posibilidad y consecuencias de un incidente. Los controles pueden ser preventivos, detectivos o correctivos; físicos, técnicos u organizativos.

| Amenaza | Controles |
| --- | --- |
| Robo o pérdida | Cifrado de almacenamiento, bloqueo y gestión remota autorizada. |
| Phishing | Formación, autenticación multifactor y verificación de comunicaciones. |
| <mark>Malware y ransomware</mark> | <mark>Parches, protección del endpoint, privilegios limitados y copias aisladas.</mark> |
| Acceso físico | Bloqueo de pantalla, custodia y puesto despejado. |
| Fuga de datos | Clasificación, permisos, cifrado y prevención de pérdida. |
| Fallo de hardware o energía | Redundancia, copias y alimentación protegida. |
| Borrado accidental | Versionado y restauración. |

### 5.2. Identidad y acceso

<mark>La identificación consiste en declarar una identidad, por ejemplo mediante un nombre de usuario. La autenticación comprueba que quien la declara puede acreditarla.</mark> La autorización determina a qué recursos puede acceder esa identidad y qué operaciones puede realizar. La auditoría registra las actuaciones para permitir su revisión y trazabilidad.

| Factor | Ejemplo |
| --- | --- |
| Conocimiento | Contraseña o PIN. |
| Posesión | Llave criptográfica o autenticador. |
| Inherencia | Huella o característica biométrica. |

| Modelo | Criterio |
| --- | --- |
| DAC (Discretionary Access Control) | Permisos gestionados discrecionalmente por propietarios autorizados. |
| MAC (Mandatory Access Control) | Política obligatoria, habitualmente basada en etiquetas. |
| RBAC (Role-Based Access Control) | Permisos asociados a roles. |
| ABAC (Attribute-Based Access Control) | Decisiones basadas en atributos y contexto. |

<mark>MFA combina factores de distinta naturaleza; dos contraseñas no son dos factores. Passkeys basadas en FIDO2/WebAuthn emplean criptografía de clave pública y pueden resistir phishing. Se aplican mínimo privilegio, necesidad de conocer, separación de funciones y revisión de permisos.</mark>

### 5.3. Confidencialidad y disponibilidad

| Protección | Medidas |
| --- | --- |
| Confidencialidad | Cifrado en reposo (BitLocker en Windows, FileVault en macOS y LUKS en GNU/Linux) y en tránsito (TLS); clasificación, permisos, DLP (Data Loss Prevention), bloqueo, puesto despejado, custodia y destrucción segura. |
| Disponibilidad | Copias, versionado, redundancia, SAI, mantenimiento, continuidad y recuperación ante desastres. |

<mark>El cifrado de disco protege principalmente el volumen bloqueado, no contra malware que actúa con permisos de sesión. DLP identifica y previene transferencias no autorizadas de datos sensibles.</mark>

RPO (Recovery Point Objective): pérdida de datos tolerable expresada en tiempo. RTO (Recovery Time Objective): tiempo objetivo para restablecer el servicio. Estrategia 3-2-1: tres copias, dos tipos de soporte y una copia fuera de la ubicación principal. Se complementa con copias aisladas o inmutables, credenciales separadas y pruebas de restauración. RAID y sincronización no sustituyen backup.

### 5.4. Gestión del endpoint e incidentes

| Tecnología | Función |
| --- | --- |
| Antivirus o antimalware | Detección y tratamiento de software malicioso. |
| EPP (Endpoint Protection Platform) | Protección preventiva integrada. |
| EDR (Endpoint Detection and Response) | Telemetría, detección, investigación y respuesta. |
| XDR (Extended Detection and Response) | Correlación de señales de distintos ámbitos. |
| MDM (Mobile Device Management) | Gestión de dispositivos móviles. |
| <mark>UEM (Unified Endpoint Management)</mark> | <mark>Gestión unificada de distintos endpoints.</mark> |
| SIEM (Security Information and Event Management) | Recogida y correlación de eventos. |

<mark>Hardening reduce superficie de ataque mediante configuraciones seguras, parches, limitación de servicios y privilegios. BYOD (Bring Your Own Device) utiliza dispositivos personales para actividades de la organización conforme a sus políticas. El teletrabajo requiere equipos, servicios y acceso remoto autorizados.</mark>

La respuesta a incidentes comprende identificación, notificación, análisis, contención, erradicación, recuperación y aprendizaje; se preservan evidencias.

### 5.5. ENS y protección de datos

| Medida del anexo II del Real Decreto 311/2022 | Objeto |
| --- | --- |
| mp.per | Gestión del personal, deberes y formación. |
| mp.eq.1 | Puesto despejado. |
| mp.eq.2 | Bloqueo del puesto por inactividad. |
| mp.eq.3 | Protección de dispositivos portátiles. |
| mp.si | Protección de soportes. |
| mp.info.6 | Copias de seguridad. |
| op.acc | Control de acceso. |
| op.exp | Explotación segura del sistema. |

<mark>Las medidas y refuerzos dependen de la categoría y dimensiones. El deber de confidencialidad subsiste tras finalizar la relación con la organización. El art. 32 del RGPD exige medidas adecuadas al riesgo, incluidas cuando proceda cifrado, resiliencia, restauración de disponibilidad y evaluación periódica.</mark>

## 6. Seguridad en el desarrollo de sistemas

### 6.1. Diseño y ciclo de vida seguros

<mark>Security by design incorpora seguridad desde la concepción; secure by default aplica configuraciones iniciales seguras. El artículo 25 del RGPD regula protección de datos desde el diseño y por defecto.</mark>

| Principio | Aplicación |
| --- | --- |
| Mínimo privilegio | Permisos estrictamente necesarios. |
| Denegación por defecto | Acceso solo mediante autorización expresa. |
| Defensa en profundidad | Capas de control complementarias. |
| Separación de funciones | Evitar concentración de capacidades críticas. |
| Mínima superficie de ataque | Reducir interfaces y funciones expuestas. |
| <mark>Mediación completa</mark> | <mark>Verificar autorización en cada acceso relevante.</mark> |
| Fallo seguro | Evitar que un fallo habilite operaciones no autorizadas. |
| Diseño abierto | No basar la seguridad únicamente en el secreto del diseño. |

SSDLC (Secure Software Development Life Cycle) integra seguridad en todo el ciclo de vida. DevSecOps incorpora seguridad a desarrollo y operaciones; shift left anticipa comprobaciones a fases tempranas, sin suprimir monitorización posterior.

**Seguridad durante el ciclo de vida**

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
    A["Requisitos y riesgos"] --> B["Diseño y modelado<br/>de amenazas"]
    B --> C["Implementación segura<br/>y revisión de código"]
    C --> D["Pruebas de seguridad"]
    D --> E{"¿Supera los criterios<br/>de aceptación?"}
    E -->|No| C
    E -->|Sí| F["Despliegue controlado"]
    F --> G["Monitorización y mantenimiento"]
    G -->|Nuevos riesgos| A
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F categoria;
    class G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>NIST SP 800-218 define SSDF (Secure Software Development Framework) versión 1.1:</mark>

| Grupo | Finalidad |
| --- | --- |
| PO (Prepare the Organization) | Preparar la organización. |
| PS (Protect the Software) | Proteger el software. |
| PW (Produce Well-Secured Software) | Producir software bien protegido. |
| RV (Respond to Vulnerabilities) | Responder a vulnerabilidades. |

NIST publicó la revisión SP 800-218 Rev. 1 (SSDF 1.2) como borrador inicial el 17 de diciembre de 2025; no sustituye a la publicación final 1.1.

### 6.2. Modelado de amenazas

<mark>Identifica activos, flujos, puntos de entrada, límites de confianza, amenazas y mitigaciones. STRIDE clasifica amenazas:</mark>

| Categoría | Amenaza | Control orientativo |
| --- | --- | --- |
| S (Spoofing) | Suplantación. | Autenticación. |
| T (Tampering) | Manipulación. | Integridad y autorización. |
| R (Repudiation) | Repudio. | Registro fiable. |
| I (Information disclosure) | Revelación. | Cifrado y control de acceso. |
| D (Denial of service) | Denegación de servicio. | Límites y resiliencia. |
| E (Elevation of privilege) | Elevación de privilegios. | Mínimo privilegio. |

La prioridad depende de probabilidad, impacto, exposición y controles.

### 6.3. Vulnerabilidades y OWASP

<mark>OWASP (Open Worldwide Application Security Project) publica Top 10, documento de concienciación sobre riesgos, y ASVS (Application Security Verification Standard), requisitos verificables de seguridad de aplicaciones.</mark>

| Vulnerabilidad | Protección |
| --- | --- |
| Inyección SQL | Consultas parametrizadas y privilegios limitados. |
| <mark>XSS (Cross-Site Scripting)</mark> | <mark>Codificación de salida según contexto, sanitización de HTML admitido y CSP como defensa adicional.</mark> |
| CSRF (Cross-Site Request Forgery) | Tokens antifalsificación y cookies SameSite cuando proceda. |
| IDOR (Insecure Direct Object Reference) | Autorización sobre cada objeto y operación en servidor. |
| SSRF (Server-Side Request Forgery) | Restringir destinos, protocolos, redirecciones y conectividad saliente. |
| Recorrido de directorios | Restringir rutas, canonicalizar y verificar destino. |
| Desbordamiento de memoria | Comprobar límites y aplicar mecanismos de seguridad de memoria. |
| Deserialización insegura | Evitar instanciación arbitraria y validar estructuras. |
| Configuración insegura | Configuraciones restrictivas y revisión de exposición. |
| Componentes vulnerables | Inventario, actualización y análisis de dependencias. |

XSS interpreta contenido no confiable como script en otro navegador; CSRF induce una petición no deseada aprovechando sesiones o credenciales activas; SSRF induce solicitudes desde el servidor a destinos no previstos. IDOR permite acceder a objetos sin autorización adecuada. Validar entradas comprueba formato, tipo, longitud y reglas; codificar salidas evita interpretar datos como instrucciones; parametrizar separa datos e instrucciones. CSP (Content Security Policy) limita recursos y comportamientos del navegador y complementa las defensas frente a XSS.

**OWASP Top 10:2025**

| Categoría | Riesgo |
| --- | --- |
| A01:2025 | Fallos de control de acceso. |
| A02:2025 | Configuración de seguridad incorrecta. |
| A03:2025 | Fallos de la cadena de suministro de software. |
| A04:2025 | Fallos criptográficos. |
| A05:2025 | Inyección. |
| A06:2025 | Diseño inseguro. |
| A07:2025 | Fallos de autenticación. |
| A08:2025 | Fallos de integridad del software o los datos. |
| A09:2025 | Fallos de registro y alertas de seguridad. |
| <mark>A10:2025</mark> | <mark>Gestión incorrecta de condiciones excepcionales.</mark> |

En OWASP Top 10:2021, SSRF era A10 e inyección A03; no deben mezclarse numeraciones de ediciones diferentes.

### 6.4. Autenticación, sesiones y datos

<mark>Las contraseñas requieren funciones específicas con salt individual y parámetros adecuados (Argon2id, scrypt, bcrypt o PBKDF2), no texto claro ni hash rápido general como único mecanismo. Las sesiones requieren identificadores impredecibles, TLS, caducidad, renovación tras autenticación o cambio de privilegios e invalidación al finalizar.</mark>

| Atributo de cookie | Función |
| --- | --- |
| `Secure` | Restringe el envío a conexiones seguras. |
| `HttpOnly` | Impide acceso directo desde JavaScript. |
| `SameSite` | Limita determinados envíos entre sitios y ayuda a mitigar CSRF. |

Ocultar botones no sustituye autorización en servidor por recurso y operación. HTTP 401 indica falta de credenciales válidas; 403, rechazo de una solicitud comprendida; 404 puede ocultar la existencia del recurso. Limitar tamaño y frecuencia de peticiones, usar bibliotecas criptográficas consolidadas, gestionar claves y secretos fuera del código, minimizar datos y evitar registrar credenciales o divulgar detalles internos en errores.

### 6.5. Pruebas, debilidades y dependencias

| Técnica | Objeto |
| --- | --- |
| <mark>SAST (Static Application Security Testing)</mark> | <mark>Analiza código sin ejecutar la aplicación.</mark> |
| <mark>DAST (Dynamic Application Security Testing)</mark> | <mark>Examina una aplicación en ejecución desde el exterior.</mark> |
| <mark>IAST (Interactive Application Security Testing)</mark> | <mark>Combina ejecución e instrumentación interna.</mark> |
| <mark>SCA (Software Composition Analysis)</mark> | <mark>Identifica componentes y vulnerabilidades de dependencias.</mark> |
| <mark>Fuzzing</mark> | <mark>Introduce entradas variadas o inesperadas en un entorno controlado.</mark> |
| <mark>Revisión manual</mark> | <mark>Examina diseño, lógica y código.</mark> |
| <mark>Prueba de penetración autorizada</mark> | <mark>Evalúa exposición mediante pruebas de alcance definido.</mark> |

| Referencia | Función |
| --- | --- |
| <mark>CVE (Common Vulnerabilities and Exposures)</mark> | <mark>Identifica vulnerabilidades concretas divulgadas.</mark> |
| <mark>CWE (Common Weakness Enumeration)</mark> | <mark>Clasifica tipos de debilidades de software y hardware.</mark> |
| <mark>CVSS (Common Vulnerability Scoring System)</mark> | <mark>Mide severidad técnica; mantenido por FIRST; no equivale a riesgo organizativo.</mark> |
| <mark>NVD (National Vulnerability Database)</mark> | <mark>Base de datos del NIST que enriquece registros de vulnerabilidades.</mark> |
| <mark>SBOM (Software Bill of Materials)</mark> | <mark>Inventario de componentes y dependencias; formatos SPDX y CycloneDX.</mark> |

<mark>OWASP Dependency-Check aplica análisis de composición de software. Identifica dependencias y las coteja con información pública sobre vulnerabilidades conocidas.</mark>

Las pruebas incluyen casos negativos de autorización y se realizan con alcance autorizado. La cadena de suministro comprende dependencias, herramientas, repositorios, compilación y publicación. Se verifican componentes y artefactos, cambios, permisos de CI/CD, secretos y avisos. Se separan entornos y se bloquea el despliegue si no se cumplen criterios de aceptación.

### 6.6. Desarrollo seguro en el ENS

| Medida del anexo II | Categoría de aplicación |
| --- | --- |
| mp.sw.1 Desarrollo de aplicaciones | No aplica en básica; en media y alta se aplica con refuerzos R1–R4. |
| mp.sw.2 Aceptación y puesta en servicio | Aplica en básica; en media y alta se añade R1. |

<mark>`mp.sw.1` exige separación de desarrollo y producción; R1–R4 abarcan mínimo privilegio, metodología reconocida, seguridad desde el diseño y tratamiento de datos de pruebas. R5 contempla relación formal de componentes de terceros, sin ser refuerzo automático de la tabla.</mark>

`mp.sw.2` exige comprobar criterios de aceptación y no deteriorar seguridad de otros componentes; R1 exige pruebas en preproducción aislada. R2 contempla auditoría de código fuente, sin figurar como refuerzo automático.

### 6.7. Seguridad accesible y usable

| Situación | Solución |
| --- | --- |
| CAPTCHA visual o cognitivo | Alternativas accesibles y protección frente al abuso. |
| Autenticación compleja | MFA accesible, gestores de contraseñas y recuperación segura. |
| Caducidad de sesión | Avisos accesibles y ampliación cuando sea admisible. |
| Mensajes de error | Explicar el problema sin divulgar datos sensibles. |
| Productos de apoyo | Facilitar su uso autorizado con mínimo privilegio. |
| Operaciones críticas | Resumen comprensible, revisión y autenticación adicional si procede. |

<mark>La accesibilidad facilita el acceso legítimo y la adopción de controles sin suprimir la seguridad.</mark>

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Convención sobre los derechos de las personas con discapacidad](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-6963), art. 9.
- [Real Decreto Legislativo 1/2013, de 29 de noviembre](https://www.boe.es/buscar/act.php?id=BOE-A-2013-12632).
- [Directiva (UE) 2016/2102](https://eur-lex.europa.eu/eli/dir/2016/2102/oj).
- [Directiva (UE) 2019/882](https://eur-lex.europa.eu/eli/dir/2019/882/oj).
- [Decisión de Ejecución (UE) 2021/1339](https://eur-lex.europa.eu/eli/dec_impl/2021/1339/oj).
- [Real Decreto 1494/2007, de 12 de noviembre](https://www.boe.es/buscar/act.php?id=BOE-A-2007-19968).
- [Real Decreto 1112/2018, de 7 de septiembre](https://www.boe.es/buscar/act.php?id=BOE-A-2018-12699).
- [Real Decreto 193/2023, de 21 de marzo](https://www.boe.es/buscar/act.php?id=BOE-A-2023-7417).
- [Ley 11/2023, de 8 de mayo](https://www.boe.es/buscar/act.php?id=BOE-A-2023-11022), título I.
- [Ley 39/2015, de 1 de octubre](https://www.boe.es/buscar/act.php?id=BOE-A-2015-10565), art. 12.
- [Reglamento (UE) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj), arts. 25 y 32.
- [Real Decreto 311/2022, de 3 de mayo, por el que se regula el ENS](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191).
- [Portal de Administración Electrónica: estándares de aplicación](https://administracionelectronica.gob.es/estrategias/accesibilidad/implantacion-rd-1112-2018/estandares-aplicacion).
- [Observatorio de Accesibilidad Web](https://administracionelectronica.gob.es/estrategias/accesibilidad/observatorio).
- [Decisión de Ejecución (UE) 2018/1524: metodología de seguimiento](https://eur-lex.europa.eu/eli/dec_impl/2018/1524/oj).
- [Decisión de Ejecución (UE) 2018/1523: modelo de declaración de accesibilidad](https://eur-lex.europa.eu/eli/dec_impl/2018/1523/oj).
- [W3C: ACT Rules Format 1.1](https://www.w3.org/TR/act-rules-format/).
- [W3C: EARL 1.0 Schema](https://www.w3.org/TR/EARL10-Schema/).
- [W3C: WCAG-EM](https://www.w3.org/TR/WCAG-EM/).
- [Chrome DevTools: Lighthouse](https://developer.chrome.com/docs/devtools/lighthouse).
- [W3C: WCAG 2.1](https://www.w3.org/TR/WCAG21/).
- [W3C: WCAG 2.2](https://www.w3.org/TR/WCAG22/).
- [W3C: WAI-ARIA](https://www.w3.org/TR/wai-aria/).
- [W3C: ATAG 2.0](https://www.w3.org/TR/ATAG20/).
- [W3C: UAAG 2.0](https://www.w3.org/TR/UAAG20/).
- [Center for Universal Design: principios del diseño universal](https://design.ncsu.edu/research/center-for-universal-design/).
- [ISO 9241-11:2018](https://www.iso.org/standard/63500.html).
- [ISO/IEC 25010:2023 — Modelo de calidad del producto](https://www.iso.org/standard/78176.html).
- [ISO 9241-210:2019](https://www.iso.org/standard/77520.html).
- [Nielsen Norman Group: heurísticas de usabilidad](https://www.nngroup.com/articles/ten-usability-heuristics/).
- [OWASP Top 10:2025](https://top10.owasp.org/2025/).
- [OWASP ASVS](https://asvs.owasp.org/).
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/).
- [NIST SP 800-218: SSDF](https://csrc.nist.gov/pubs/sp/800/218/final).
- [MITRE: CWE](https://cwe.mitre.org/).
- [OWASP Dependency-Check](https://owasp.org/projects/dependency-check/).
- [CVE Program](https://www.cve.org/).
- [FIRST: CVSS](https://www.first.org/cvss/).
- [CEAPAT (IMSERSO): catálogo de productos de apoyo, punteros](https://catalogoceapat.imserso.es/productos/producto/241815215).
- [W3C: técnicas para WCAG 2.2](https://www.w3.org/WAI/WCAG22/Understanding/understanding-techniques).
- [UNE: Comité de accesibilidad universal y diseño para todos](https://revista.une.org/68/ctn-une-170-comite-une-de-accesibilidad-universal-y-diseno-p.html).
- [QualWeb — Motor de evaluación](https://github.com/qualweb/core).
- [W3C — WCAG 2.0](https://www.w3.org/TR/WCAG20/).
- [ISO/IEC 40500:2025, WCAG 2.2](https://www.iso.org/standard/91029.html).
- [ETSI: publicación de la cuarta edición de EN 301 549](https://www.etsi.org/newsroom/press-releases/etsi-advances-digital-accessibility-across-europe-with-two-standards/).
- [NIST: publicaciones SSDF, incluida revisión 1.2 en borrador](https://csrc.nist.gov/projects/ssdf/publications).
- [NIST: National Vulnerability Database](https://nvd.nist.gov/).
- [W. E. Hick: On the Rate of Gain of Information](https://doi.org/10.1080/17470215208416600).
