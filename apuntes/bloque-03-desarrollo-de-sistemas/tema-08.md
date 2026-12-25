# Tema 8. Accesibilidad, diseño universal y usabilidad. Acceso y usabilidad de las tecnologías, productos y servicios relacionados con la sociedad de la información. Confidencialidad y disponibilidad de la información en puestos de usuario final. Conceptos de seguridad en el desarrollo de los sistemas.

**Bloque III. Desarrollo de sistemas**

## 1. Accesibilidad, diseño universal y usabilidad

### 1.1. Conceptos fundamentales

La <mark><u>accesibilidad universal</u></mark> es la condición que permite <mark>comprender y utilizar entornos, procesos, bienes, productos, servicios y dispositivos</mark> de forma <mark>segura, cómoda y autónoma</mark>. <mark>Comprende la accesibilidad cognitiva</mark> (art. 2.k del Real Decreto Legislativo 1/2013).

El <mark><u>diseño universal o diseño para todas las personas</u></mark> concibe productos, entornos, programas y servicios <mark>utilizables por todas las personas en la mayor medida posible desde su origen</mark>, <mark>sin adaptaciones especializadas</mark>. <mark>No excluye productos de apoyo</mark> cuando sean necesarios (art. 2.l).

<mark>La <u>usabilidad</u> mide la eficacia, eficiencia y satisfacción de usuarios concretos al alcanzar objetivos en un contexto de uso determinado (ISO 9241-11:2018).</mark>

ISO/IEC 25010:2023 describe la calidad del producto software. Dentro de ese modelo, la <u>capacidad de interacción</u> abarca propiedades como la facilidad de aprendizaje y la protección frente a errores de usuario.

| Concepto | Finalidad | Ejemplo |
| --- | --- | --- |
| <mark>Accesibilidad</mark> | <mark>Eliminar barreras.</mark> | <mark>Formulario operable por teclado.</mark> |
| <mark>Diseño universal</mark> | <mark>Prevenir barreras desde el origen.</mark> | <mark>Interfaz con varios modos de interacción.</mark> |
| <mark>Usabilidad</mark> | <mark>Facilitar el cumplimiento de objetivos.</mark> | <mark>Trámite sencillo y comprensible.</mark> |
| <mark>Interfaz de usuario (UI, User Interface)</mark> | <mark>Elementos de interacción, presentación y control.</mark> | <mark>Formularios, botones y menús.</mark> |
| <mark>Experiencia de usuario (UX, User Experience)</mark> | <mark>Considerar percepciones y respuestas derivadas del uso.</mark> | <mark>Confianza durante el trámite.</mark> |
| <mark>Ajuste razonable</mark> | <mark>Adaptación necesaria en un caso particular sin carga desproporcionada o indebida.</mark> | <mark>Formato alternativo accesible.</mark> |

Un formulario operable por teclado puede seguir siendo poco usable si no explica cómo corregir un error. El teclado elimina una barrera de acceso; el mensaje claro facilita completar el trámite. Diseñar ambas opciones desde el principio no excluye adaptar un caso particular.

### 1.2. Barreras y principios del diseño universal

| Barrera | Ejemplo | Medida |
| --- | --- | --- |
| <mark>Visual</mark> | <mark>Bajo contraste o texto diminuto.</mark> | <mark>Ampliación, contraste y alternativas textuales.</mark> |
| <mark>Auditiva</mark> | <mark>Aviso únicamente sonoro.</mark> | <mark>Subtítulos, transcripciones y avisos visuales.</mark> |
| <mark>Motora</mark> | <mark>Operación exclusiva mediante ratón.</mark> | <mark>Teclado, pulsadores y objetivos táctiles adecuados.</mark> |
| <mark>Cognitiva</mark> | <mark>Navegación impredecible.</mark> | <mark>Lenguaje claro, ayuda y estructura coherente.</mark> |
| <mark>Tecnológica</mark> | <mark>Conexión lenta o dispositivo antiguo.</mark> | <mark>Diseño adaptable, rendimiento y mejora progresiva.</mark> |

<mark>Las limitaciones pueden ser permanentes, temporales o situacionales. La accesibilidad cognitiva comprende lectura fácil, pictogramas y sistemas alternativos y aumentativos de comunicación. Lectura fácil no equivale simplemente a resumir.</mark>

El <mark>Center for Universal Design de la Universidad Estatal de Carolina del Norte formuló siete principios</mark>. En una interfaz pueden aplicarse a las barreras de la tabla anterior. El [régimen general de los derechos y la accesibilidad de las personas con discapacidad](../bloque-01-organizacion-del-estado-y-administracion-electronica/tema-05.md#61-derechos-y-accesibilidad) establece sus garantías jurídicas.

| Principio | Aplicación a las TIC |
| --- | --- |
| <mark>Uso equitativo</mark> | <mark>Acceso equivalente sin segregación innecesaria.</mark> |
| <mark>Flexibilidad de uso</mark> | <mark>Diferentes métodos de interacción.</mark> |
| <mark>Uso simple e intuitivo</mark> | <mark>Navegación comprensible.</mark> |
| <mark>Información perceptible</mark> | <mark>Alternativas sensoriales.</mark> |
| <mark>Tolerancia al error</mark> | <mark>Prevención, confirmación y recuperación.</mark> |
| <mark>Bajo esfuerzo físico</mark> | <mark>Reducir acciones y movimientos innecesarios.</mark> |
| <mark>Tamaño y espacio para aproximación y uso</mark> | <mark>Controles alcanzables y espacio suficiente.</mark> |

### 1.3. Productos de apoyo

| Tecnología | Función |
| --- | --- |
| <mark>Lectores de pantalla (NVDA, JAWS, VoiceOver, TalkBack, Orca)</mark> | <mark>Presentación mediante voz o salida braille. NVDA (NonVisual Desktop Access) es software libre y de código abierto para Windows; JAWS es una solución comercial.</mark> |
| <mark>Línea braille</mark> | <mark>Representación táctil de caracteres.</mark> |
| <mark>Magnificador (ZoomText)</mark> | <mark>Ampliación de contenido y ajuste visual.</mark> |
| <mark>Reconocimiento de voz</mark> | <mark>Dictado y control hablado.</mark> |
| <mark>Teclado en pantalla y pulsadores</mark> | <mark>Métodos alternativos de entrada.</mark> |
| <mark>Seguimiento ocular</mark> | <mark>Control mediante la mirada.</mark> |
| <mark>Subtitulado</mark> | <mark>Acceso textual al contenido sonoro.</mark> |

<mark>VoiceOver se integra en macOS e iOS; TalkBack se asocia a Android y Orca a entornos GNU/Linux. El licornio es un puntero o varilla sujeto a la cabeza para señalar o accionar elementos.</mark>

El árbol de accesibilidad del navegador o sistema operativo expone nombres, roles, estados y relaciones a los productos de apoyo mediante APIs; no es una copia literal del DOM.

## 2. Marco normativo de accesibilidad

### 2.1. Normas generales

| Norma | Objeto |
| --- | --- |
| <mark>Convención de la ONU sobre los derechos de las personas con discapacidad, artículo 9</mark> | <mark>Accesibilidad a entornos, información y servicios.</mark> |
| <mark>Directiva (UE) 2016/2102</mark> | <mark>Sitios web y aplicaciones móviles del sector público.</mark> |
| <mark>Directiva (UE) 2019/882</mark> | <mark>Requisitos de accesibilidad de determinados productos y servicios.</mark> |
| <mark>Real Decreto Legislativo 1/2013</mark> | <mark>Derechos, igualdad de oportunidades y accesibilidad universal.</mark> |
| <mark>Real Decreto 1494/2007</mark> | <mark>Acceso a tecnologías y servicios de la sociedad de la información.</mark> |
| <mark>Real Decreto 1112/2018</mark> | <mark>Accesibilidad web y móvil del sector público.</mark> |
| <mark>Real Decreto 193/2023</mark> | <mark>Accesibilidad y no discriminación en bienes y servicios disponibles al público.</mark> |
| <mark>Ley 11/2023, título I</mark> | <mark>Transposición de la Directiva (UE) 2019/882.</mark> |

<mark>El artículo 24 del Real Decreto Legislativo 1/2013 regula específicamente la accesibilidad y no discriminación en tecnologías, productos y servicios de la sociedad de la información y medios de comunicación social.</mark> El Real Decreto 1112/2018 transpone la Directiva (UE) 2016/2102, derogó los arts. 5, 6 y 7 del Reglamento del Real Decreto 1494/2007 y modificó su art. 9.

<mark>UNE 170001-1 establece los criterios DALCO (deambulación, aprehensión, localización y comunicación); UNE 170001-2, los requisitos del sistema de gestión de la accesibilidad universal. Son normas técnicas, no sustituyen obligaciones legales.</mark>

### 2.2. Real Decreto 1112/2018

<mark>El art. 2 incluye las Administraciones públicas, el sector público institucional, las asociaciones constituidas por entidades públicas y la Administración de Justicia.</mark> La disposición adicional segunda establece criterios para determinados órganos constitucionales y de control, en sus actividades sujetas al Derecho Administrativo y con sujeción a su normativa específica; el inciso que incluía las asambleas legislativas autonómicas fue anulado por la STC 100/2019. La disposición adicional primera contempla sitios y aplicaciones de servicios públicos, con financiación pública y de centros privados educativos sostenidos con fondos públicos.

Los sitios web y aplicaciones móviles deben ser perceptibles, operables, comprensibles y robustos. Incluye textos, imágenes, documentos, multimedia pregrabada, formularios, firma y pago electrónicos. La accesibilidad se integra en diseño, gestión y mantenimiento.

El art. 3 excluye, bajo condiciones, documentos ofimáticos antiguos, multimedia anterior a las fechas previstas o en directo, determinados mapas (con alternativa para información esencial de navegación), contenidos de terceros que el sujeto obligado no financia ni desarrolla y que no están bajo su control, y archivos sin contenido necesario para tareas administrativas activas que no se han actualizado ni editado desde la entrada en vigor. Las intranets y extranets anteriores al 23 de septiembre de 2019 quedan excluidas hasta su revisión sustancial. El art. 7 permite excepciones por carga desproporcionada, previa evaluación motivada por escrito y revisada al menos anualmente; falta de tiempo, prioridad o conocimientos no basta. Deben declararse las partes afectadas y ofrecer alternativas accesibles cuando proceda.

### 2.3. Declaración, comunicaciones y revisión

El art. 15 exige una <mark>declaración de accesibilidad clara, detallada, exhaustiva y accesible</mark>, actualizada <mark>**al menos una vez al año** o cada vez que se realice una revisión del art. 17</mark>. El modelo se establece en la <mark>Decisión de Ejecución (UE) 2018/1523</mark>. Se enlaza <mark>desde todas las páginas mediante «Accesibilidad» o equivalente</mark>. Identifica conformidad plena, parcial o nula, contenidos no accesibles, vías de comunicación y reclamación.

| Mecanismo | Finalidad |
| --- | --- |
| <mark>Comunicación (arts. 10–11)</mark> | <mark>Notificar incumplimientos, dificultades, consultas y sugerencias.</mark> |
| <mark>Solicitud de información accesible (art. 12)</mark> | <mark>Solicitar información excluida o exenta por carga desproporcionada.</mark> |
| <mark>Queja (art. 12)</mark> | <mark>Manifestar disconformidad con los requisitos de accesibilidad.</mark> |
| <mark>Reclamación (art. 13)</mark> | <mark>Oponerse a la respuesta, su insuficiencia o la ausencia de respuesta.</mark> |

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
| <mark>Simplificada</mark> | <mark>Sitios web.</mark> | <mark>Detectar incumplimientos mediante una muestra y comprobaciones simplificadas.</mark> |
| <mark>En profundidad</mark> | <mark>Sitios web y aplicaciones móviles.</mark> | <mark>Evaluar exhaustivamente los requisitos aplicables en la muestra seleccionada.</mark> |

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

<mark>EN 301 549 establece requisitos de accesibilidad TIC para sitios, software, documentos y hardware</mark>. El Portal de Administración Electrónica identifica <mark>**EN 301 549 V3.2.1 (2021-03)**, adoptada como UNE-EN 301549:2022</mark>, como <mark>referencia armonizada para la Directiva (UE) 2016/2102</mark>, tras la Decisión de Ejecución (UE) 2021/1339. Incorpora WCAG 2.1 A y AA para contenidos web y requisitos adicionales. WCAG 2.2 no sustituye automáticamente la norma armonizada a efectos jurídicos. ETSI publicó EN 301 549 V4.1.1 (2026-09), revisión destinada a apoyar el Acta Europea de Accesibilidad; su publicación técnica no implica por sí sola la sustitución de la referencia armonizada publicada en el DOUE.

## 3. Accesibilidad web y de interfaces

### 3.1. WAI y WCAG

<mark>La Web Accessibility Initiative (WAI) del W3C desarrolla directrices y recursos de accesibilidad. WCAG distingue principios, pautas, criterios verificables y técnicas informativas (suficientes o recomendables).</mark>

| Referencia | Finalidad |
| --- | --- |
| <mark>WCAG (Web Content Accessibility Guidelines)</mark> | <mark>Accesibilidad de contenidos web.</mark> |
| <mark>WAI-ARIA (Accessible Rich Internet Applications)</mark> | <mark>Semántica accesible de interfaces dinámicas.</mark> |
| <mark>ATAG 2.0 (Authoring Tool Accessibility Guidelines)</mark> | <mark>Parte A: accesibilidad de herramientas de autor; parte B: apoyo a la creación de contenido accesible.</mark> |
| <mark>UAAG 2.0 (User Agent Accessibility Guidelines)</mark> | <mark>Accesibilidad de agentes de usuario: percepción, operación, comprensión, acceso programático y conformidad con especificaciones. Es una nota del W3C.</mark> |
| <mark>ACT Rules Format 1.1 (Accessibility Conformance Testing)</mark> | <mark>Formato de reglas de comprobación reproducibles.</mark> |
| <mark>EARL 1.0 (Evaluation and Report Language)</mark> | <mark>Vocabulario basado en RDF para representar resultados de evaluación.</mark> |

| Versión | Principios | Pautas | Criterios | Evolución |
| --- | ---: | ---: | ---: | --- |
| <mark>WCAG 1.0 (1999)</mark> | <mark>—</mark> | <mark>14</mark> | <mark>—</mark> | <mark>Puntos de verificación por prioridad.</mark> |
| <mark>WCAG 2.0 (2008)</mark> | <mark>4</mark> | <mark>12</mark> | <mark>61</mark> | <mark>Criterios verificables; adoptada como ISO/IEC 40500:2012.</mark> |
| <mark>WCAG 2.1 (2018)</mark> | <mark>4</mark> | <mark>13</mark> | <mark>78</mark> | <mark>Móviles, baja visión y necesidades cognitivas.</mark> |
| <mark>WCAG 2.2 (2023)</mark> | <mark>4</mark> | <mark>13</mark> | <mark>86</mark> | <mark>Foco, interacción y autenticación accesible; ISO/IEC 40500:2025.</mark> |

<mark>POUR: perceptible, operable, comprensible y robusto (Perceivable, Operable, Understandable, Robust). WCAG 2.2 tiene cuatro principios, 13 pautas y 86 criterios (78 + 9 − 1).</mark>

| Principio | Pautas |
| --- | --- |
| <mark>Perceptible (1)</mark> | <mark>1.1 Alternativas textuales; 1.2 Multimedia dependiente del tiempo; 1.3 Adaptable; 1.4 Distinguible.</mark> |
| <mark>Operable (2)</mark> | <mark>2.1 Accesible por teclado; 2.2 Tiempo suficiente; 2.3 Convulsiones y reacciones físicas; 2.4 Navegable; 2.5 Modalidades de entrada.</mark> |
| <mark>Comprensible (3)</mark> | <mark>3.1 Legible; 3.2 Predecible; 3.3 Ayuda a la entrada.</mark> |
| <mark>Robusto (4)</mark> | <mark>4.1 Compatible.</mark> |

| Nivel | Condición |
| --- | --- |
| <mark>A</mark> | <mark>Cumplimiento de todos los criterios A.</mark> |
| <mark>AA</mark> | <mark>Cumplimiento de todos los criterios A y AA.</mark> |
| <mark>AAA</mark> | <mark>Cumplimiento de todos los criterios A, AA y AAA.</mark> |

La conformidad exige páginas y procesos completos, tecnologías compatibles con accesibilidad y ausencia de interferencias; puede emplearse una versión alternativa conforme. AAA no se recomienda como obligación general para sitios completos. Una declaración WCAG voluntaria no equivale a la declaración legal del RD 1112/2018.

### 3.2. Criterios de conformidad

| Criterio | Nivel | Requisito |
| --- | --- | --- |
| <mark>1.1.1 Contenido no textual</mark> | <mark>A</mark> | <mark>Alternativas textuales.</mark> |
| <mark>1.2.2 Subtítulos pregrabados</mark> | <mark>A</mark> | <mark>Subtítulos del audio sincronizado.</mark> |
| <mark>1.2.4 Subtítulos en directo</mark> | <mark>AA</mark> | <mark>Subtítulos del audio en directo sincronizado.</mark> |
| <mark>1.2.5 Audiodescripción pregrabada</mark> | <mark>AA</mark> | <mark>Descripción sonora de información visual relevante.</mark> |
| <mark>1.3.1 Información y relaciones</mark> | <mark>A</mark> | <mark>Semántica identificable mediante software o texto.</mark> |
| <mark>1.4.1 Uso del color</mark> | <mark>A</mark> | <mark>Información no transmitida solo por color.</mark> |
| <mark>1.4.3 Contraste mínimo</mark> | <mark>AA</mark> | <mark>4,5:1 para texto normal; 3:1 para texto grande, salvo excepciones.</mark> |
| <mark>1.4.4 Cambio de tamaño del texto</mark> | <mark>AA</mark> | <mark>Ampliación al 200 % sin pérdida, con excepciones.</mark> |
| <mark>1.4.10 Reajuste del contenido</mark> | <mark>AA</mark> | <mark>Reflujo sin desplazamiento bidimensional en las condiciones del criterio.</mark> |
| <mark>1.4.11 Contraste no textual</mark> | <mark>AA</mark> | <mark>3:1 en información visual necesaria de controles y gráficos, con excepciones.</mark> |

<mark>Texto grande: 18 pt o 14 pt en negrita, o equivalente. El criterio AAA 1.4.6 exige contraste mejorado de 7:1 (normal) y 4,5:1 (grande), salvo excepciones.</mark> El criterio 1.4.10 Reflow se comprueba a ancho equivalente de 320 píxeles CSS o altura de 256 píxeles CSS, según dirección de desplazamiento.

| Criterio | Nivel | Requisito |
| --- | --- | --- |
| <mark>2.1.1 Teclado</mark> | <mark>A</mark> | <mark>Funcionalidad operable por teclado, salvo funciones dependientes de trayectoria.</mark> |
| <mark>2.1.2 Sin trampas de teclado</mark> | <mark>A</mark> | <mark>Posibilidad de abandonar los componentes.</mark> |
| <mark>2.2.1 Tiempo ajustable</mark> | <mark>A</mark> | <mark>Ajuste, ampliación o desactivación de límites, salvo excepciones.</mark> |
| <mark>2.3.1 Tres destellos o por debajo del umbral</mark> | <mark>A</mark> | <mark>Reducir riesgo de convulsiones.</mark> |
| <mark>2.4.1 Evitar bloques</mark> | <mark>A</mark> | <mark>Saltar bloques repetidos.</mark> |
| <mark>2.4.3 Orden del foco</mark> | <mark>A</mark> | <mark>Secuencia de navegación coherente.</mark> |
| <mark>2.4.7 Foco visible</mark> | <mark>AA</mark> | <mark>Indicador visible de foco.</mark> |
| <mark>2.5.1 Gestos del puntero</mark> | <mark>A</mark> | <mark>Alternativa a gestos complejos, salvo cuando sean esenciales.</mark> |

| Criterio | Nivel | Requisito |
| --- | --- | --- |
| <mark>3.1.1 Idioma de la página</mark> | <mark>A</mark> | <mark>Idioma principal identificable.</mark> |
| <mark>3.1.6 Pronunciación</mark> | <mark>AAA</mark> | <mark>Mecanismo para identificar la pronunciación específica de palabras cuyo significado resulta ambiguo sin conocerla; criterio presente desde WCAG 2.0.</mark> |
| <mark>3.2.3 Navegación coherente</mark> | <mark>AA</mark> | <mark>Orden relativo consistente de navegación.</mark> |
| <mark>3.3.1 Identificación de errores</mark> | <mark>A</mark> | <mark>Error y elemento afectado descritos textualmente.</mark> |
| <mark>3.3.2 Etiquetas o instrucciones</mark> | <mark>A</mark> | <mark>Información necesaria para introducir datos.</mark> |
| <mark>3.3.3 Sugerencias ante errores</mark> | <mark>AA</mark> | <mark>Ayuda para corregirlos si no compromete seguridad o finalidad.</mark> |
| <mark>3.3.4 Prevención de errores</mark> | <mark>AA</mark> | <mark>Revisión, confirmación o reversibilidad en determinados envíos legales, financieros o de datos.</mark> |
| <mark>4.1.2 Nombre, función, valor</mark> | <mark>A</mark> | <mark>Información accesible sobre componentes.</mark> |
| <mark>4.1.3 Mensajes de estado</mark> | <mark>AA</mark> | <mark>Anuncio programático sin traslado obligatorio del foco.</mark> |

### 3.3. Novedades de WCAG 2.2

| Criterio añadido | Nivel | Finalidad |
| --- | --- | --- |
| <mark>2.4.11 Foco no oculto (mínimo)</mark> | <mark>AA</mark> | <mark>Evitar la ocultación completa del elemento enfocado.</mark> |
| <mark>2.4.12 Foco no oculto (mejorado)</mark> | <mark>AAA</mark> | <mark>Evitar la ocultación de cualquier parte del elemento.</mark> |
| <mark>2.4.13 Apariencia del foco</mark> | <mark>AAA</mark> | <mark>Indicador suficientemente visible.</mark> |
| <mark>2.5.7 Movimientos de arrastre</mark> | <mark>AA</mark> | <mark>Alternativa al arrastre, salvo excepciones.</mark> |
| <mark>2.5.8 Tamaño del objetivo (mínimo)</mark> | <mark>AA</mark> | <mark>24 × 24 píxeles CSS o excepción aplicable.</mark> |
| <mark>3.2.6 Ayuda coherente</mark> | <mark>A</mark> | <mark>Orden relativo coherente de mecanismos repetidos de ayuda.</mark> |
| <mark>3.3.7 Entrada redundante</mark> | <mark>A</mark> | <mark>No pedir de nuevo datos aportados en el mismo proceso, salvo excepciones.</mark> |
| <mark>3.3.8 Autenticación accesible (mínimo)</mark> | <mark>AA</mark> | <mark>No exigir prueba cognitiva sin alternativa o asistencia admitida.</mark> |
| <mark>3.3.9 Autenticación accesible (mejorada)</mark> | <mark>AAA</mark> | <mark>Condiciones más estrictas sobre pruebas cognitivas.</mark> |

<mark>WCAG 2.2 añade nueve criterios y elimina el 4.1.1 Procesamiento (Parsing). Continúa siendo necesario utilizar marcado semánticamente correcto.</mark>

### 3.4. HTML semántico y WAI-ARIA

<mark>WAI-ARIA aporta nombres, roles, estados y propiedades accesibles cuando HTML nativo no basta. Se prefieren elementos nativos: asignar un rol de botón a un elemento genérico no incorpora automáticamente comportamiento por teclado.</mark>

![Dos formularios comparados: campos sin etiquetas persistentes y error solo por color frente a etiquetas, error textual y foco visible.](../../recursos/imagenes/formulario-accesible.svg)

| Elemento o atributo | Función |
| --- | --- |
| <mark>`<main>`, `<nav>`, `<header>`</mark> | <mark>Regiones semánticas.</mark> |
| <mark>`<h1>`–`<h6>`</mark> | <mark>Jerarquía de encabezados.</mark> |
| <mark>`<label for="...">`</mark> | <mark>Asociación de etiqueta y campo.</mark> |
| <mark>`alt`</mark> | <mark>Alternativa textual de imágenes; vacío para imágenes decorativas.</mark> |
| <mark>`aria-label`, `aria-labelledby`</mark> | <mark>Nombre accesible cuando es necesario.</mark> |
| <mark>`aria-describedby`</mark> | <mark>Descripción adicional.</mark> |
| <mark>`aria-expanded`, `aria-pressed`</mark> | <mark>Estado de componentes.</mark> |
| <mark>`aria-live`</mark> | <mark>Anuncio de cambios dinámicos.</mark> |
| <mark>`role="status"`</mark> | <mark>Anuncio no urgente de cambios de estado, sin desplazar el foco.</mark> |
| <mark>`aria-hidden="true"`</mark> | <mark>Exclusión del árbol de accesibilidad; no debe usarse en elementos enfocados.</mark> |

`aria-labelledby` define el nombre accesible mediante identificadores; `aria-describedby` una descripción adicional mediante referencias a otros elementos. `aria-expanded` indica expansión o contracción; `aria-live="polite"` anuncia cambios en una oportunidad adecuada y `assertive` puede interrumpir. `tabindex="0"` incorpora al orden natural de tabulación; `-1` permite foco programático sin tabulación secuencial ordinaria. Evitar valores positivos. Landmarks como main, navigation, banner y search permiten navegar por regiones.

### 3.5. Documentos y dispositivos

| Medio | Medidas |
| --- | --- |
| Documentos y PDF | Encabezados, idioma, orden de lectura, alternativas, tablas y campos etiquetados. PDF/UA (ISO 14289) especifica requisitos de accesibilidad; OCR no aporta necesariamente estructura. |
| Multimedia | Subtítulos sincronizados (incluidos sonidos relevantes), transcripción y audiodescripción cuando corresponda. |
| Móviles | Lectores de pantalla, etiquetas, tamaño de texto adaptable y alternativas a gestos; no restringir injustificadamente orientación. |
| Hardware y terminales | Controles alcanzables e identificables, información por distintos canales y compatibilidad con ayudas. |

### 3.6. Evaluación de accesibilidad

<mark>WCAG-EM (Website Accessibility Conformance Evaluation Methodology) estructura la evaluación en cinco etapas: definir alcance, explorar el sitio, seleccionar muestra representativa, evaluar la muestra y documentar resultados. Incluye procesos completos cuando proceda.</mark>

| Método | Alcance |
| --- | --- |
| <mark>Herramientas automáticas (axe, WAVE, TAW, Lighthouse, QualWeb, eXaminator)</mark> | <mark>Detectan determinados incumplimientos verificables. QualWeb permite evaluar reglas de accesibilidad web de forma automática.</mark> |
| <mark>Inspección manual</mark> | <mark>Semántica, alternativas, contraste, foco y orden de lectura.</mark> |
| <mark>Navegación por teclado</mark> | <mark>Acceso, secuencia y ausencia de trampas.</mark> |
| <mark>Productos de apoyo</mark> | <mark>Nombres, roles, estados, anuncios e interacción real.</mark> |
| <mark>Pruebas con usuarios</mark> | <mark>Barreras en tareas y procesos completos.</mark> |

Lighthouse, integrado en Chrome DevTools, audita rendimiento, accesibilidad, buenas prácticas y optimización para motores de búsqueda (SEO).

Las herramientas automáticas no certifican toda la accesibilidad. El OAW ofrece diagnóstico en línea y el validador W3C comprueba sintaxis, no conformidad accesible completa. El informe identifica criterio, evidencia, impacto y corrección.

## 4. Usabilidad y servicios digitales inclusivos

### 4.1. Dimensiones y diseño centrado en las personas

| Dimensión | Indicador ilustrativo |
| --- | --- |
| <mark>Eficacia</mark> | <mark>Proporción de tareas completadas correctamente.</mark> |
| <mark>Eficiencia</mark> | <mark>Tiempo, esfuerzo o recursos empleados.</mark> |
| <mark>Satisfacción</mark> | <mark>Valoración de la experiencia.</mark> |
| <mark>Facilidad de aprendizaje</mark> | <mark>Esfuerzo inicial para adquirir competencia.</mark> |
| <mark>Memorización</mark> | <mark>Facilidad de retomar el uso tras un intervalo.</mark> |
| <mark>Errores</mark> | <mark>Frecuencia, gravedad y recuperación.</mark> |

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
| <mark>Correspondencia con el mundo real</mark> | <mark>Vocabulario conocido por el usuario.</mark> |
| <mark>Control y libertad</mark> | <mark>Cancelar o volver atrás.</mark> |
| <mark>Consistencia y estándares</mark> | <mark>Controles y denominaciones uniformes.</mark> |
| <mark>Prevención de errores</mark> | <mark>Revisar una operación irreversible.</mark> |
| <mark>Reconocimiento antes que recuerdo</mark> | <mark>Mostrar opciones y datos necesarios.</mark> |
| <mark>Flexibilidad y eficiencia</mark> | <mark>Atajos sin excluir a usuarios principiantes.</mark> |
| <mark>Diseño estético y minimalista</mark> | <mark>Eliminar información irrelevante.</mark> |
| <mark>Reconocimiento, diagnóstico y recuperación de errores</mark> | <mark>Explicar el problema y su solución.</mark> |
| <mark>Ayuda y documentación</mark> | <mark>Asistencia localizable y contextual.</mark> |

<mark>Son reglas generales de usabilidad, no criterios legales ni WCAG.</mark>

### 4.3. Evaluación y acceso

| Método | Finalidad |
| --- | --- |
| <mark>Evaluación heurística</mark> | <mark>Inspección por especialistas.</mark> |
| <mark>Recorrido cognitivo (cognitive walkthrough)</mark> | <mark>Facilidad de descubrir y ejecutar pasos de una tarea.</mark> |
| <mark>Pruebas de usabilidad</mark> | <mark>Usuarios representativos realizan tareas realistas.</mark> |
| <mark>System Usability Scale (SUS)</mark> | <mark>Diez ítems; puntuación de 0 a 100, no porcentaje de accesibilidad.</mark> |
| <mark>Pruebas A/B</mark> | <mark>Comparación de variantes mediante métricas.</mark> |
| <mark>Sirius</mark> | <mark>Metodología heurística de evaluación web.</mark> |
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
| <mark>Robo o pérdida</mark> | <mark>Cifrado de almacenamiento, bloqueo y gestión remota autorizada.</mark> |
| <mark>Phishing</mark> | <mark>Formación, autenticación multifactor y verificación de comunicaciones.</mark> |
| <mark>Malware y ransomware</mark> | <mark>Parches, protección del endpoint, privilegios limitados y copias aisladas.</mark> |
| <mark>Acceso físico</mark> | <mark>Bloqueo de pantalla, custodia y puesto despejado.</mark> |
| <mark>Fuga de datos</mark> | <mark>Clasificación, permisos, cifrado y prevención de pérdida.</mark> |
| <mark>Fallo de hardware o energía</mark> | <mark>Redundancia, copias y alimentación protegida.</mark> |
| <mark>Borrado accidental</mark> | <mark>Versionado y restauración.</mark> |

### 5.2. Identidad y acceso

<mark>La identificación consiste en declarar una identidad, por ejemplo mediante un nombre de usuario. La autenticación comprueba que quien la declara puede acreditarla.</mark> La autorización determina a qué recursos puede acceder esa identidad y qué operaciones puede realizar. La auditoría registra las actuaciones para permitir su revisión y trazabilidad.

| Factor | Ejemplo |
| --- | --- |
| <mark>Conocimiento</mark> | <mark>Contraseña o PIN.</mark> |
| <mark>Posesión</mark> | <mark>Llave criptográfica o autenticador.</mark> |
| <mark>Inherencia</mark> | <mark>Huella o característica biométrica.</mark> |

| Modelo | Criterio |
| --- | --- |
| <mark>DAC (Discretionary Access Control)</mark> | <mark>Permisos gestionados discrecionalmente por propietarios autorizados.</mark> |
| <mark>MAC (Mandatory Access Control)</mark> | <mark>Política obligatoria, habitualmente basada en etiquetas.</mark> |
| <mark>RBAC (Role-Based Access Control)</mark> | <mark>Permisos asociados a roles.</mark> |
| <mark>ABAC (Attribute-Based Access Control)</mark> | <mark>Decisiones basadas en atributos y contexto.</mark> |

<mark>MFA combina factores de distinta naturaleza; dos contraseñas no son dos factores. Passkeys basadas en FIDO2/WebAuthn emplean criptografía de clave pública y pueden resistir phishing. Se aplican mínimo privilegio, necesidad de conocer, separación de funciones y revisión de permisos.</mark>

### 5.3. Confidencialidad y disponibilidad

| Protección | Medidas |
| --- | --- |
| <mark>Confidencialidad</mark> | <mark>Cifrado en reposo (BitLocker en Windows, FileVault en macOS y LUKS en GNU/Linux) y en tránsito (TLS); clasificación, permisos, DLP (Data Loss Prevention), bloqueo, puesto despejado, custodia y destrucción segura.</mark> |
| <mark>Disponibilidad</mark> | <mark>Copias, versionado, redundancia, SAI, mantenimiento, continuidad y recuperación ante desastres.</mark> |

<mark>El cifrado de disco protege principalmente el volumen bloqueado, no contra malware que actúa con permisos de sesión. DLP identifica y previene transferencias no autorizadas de datos sensibles.</mark>

RPO (Recovery Point Objective): pérdida de datos tolerable expresada en tiempo. RTO (Recovery Time Objective): tiempo objetivo para restablecer el servicio. Estrategia 3-2-1: tres copias, dos tipos de soporte y una copia fuera de la ubicación principal. Se complementa con copias aisladas o inmutables, credenciales separadas y pruebas de restauración. RAID y sincronización no sustituyen backup.

### 5.4. Gestión del endpoint e incidentes

| Tecnología | Función |
| --- | --- |
| <mark>Antivirus o antimalware</mark> | <mark>Detección y tratamiento de software malicioso.</mark> |
| <mark>EPP (Endpoint Protection Platform)</mark> | <mark>Protección preventiva integrada.</mark> |
| <mark>EDR (Endpoint Detection and Response)</mark> | <mark>Telemetría, detección, investigación y respuesta.</mark> |
| <mark>XDR (Extended Detection and Response)</mark> | <mark>Correlación de señales de distintos ámbitos.</mark> |
| <mark>MDM (Mobile Device Management)</mark> | <mark>Gestión de dispositivos móviles.</mark> |
| <mark>UEM (Unified Endpoint Management)</mark> | <mark>Gestión unificada de distintos endpoints.</mark> |
| <mark>SIEM (Security Information and Event Management)</mark> | <mark>Recogida y correlación de eventos.</mark> |

<mark>Hardening reduce superficie de ataque mediante configuraciones seguras, parches, limitación de servicios y privilegios</mark>. <mark>BYOD (Bring Your Own Device) utiliza dispositivos personales para actividades de la organización conforme a sus políticas</mark>. El teletrabajo requiere equipos, servicios y acceso remoto autorizados.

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

Las <mark>medidas y refuerzos dependen de la categoría y dimensiones</mark>. El <mark>deber de confidencialidad subsiste tras finalizar la relación con la organización</mark>. El <mark>art. 32 del RGPD exige medidas adecuadas al riesgo</mark>, incluidas cuando proceda <mark>cifrado, resiliencia, restauración de disponibilidad y evaluación periódica</mark>.

## 6. Seguridad en el desarrollo de sistemas

### 6.1. Diseño y ciclo de vida seguros

<mark>Security by design incorpora seguridad desde la concepción; secure by default aplica configuraciones iniciales seguras. El artículo 25 del RGPD regula protección de datos desde el diseño y por defecto.</mark>

| Principio | Aplicación |
| --- | --- |
| <mark>Mínimo privilegio</mark> | <mark>Permisos estrictamente necesarios.</mark> |
| <mark>Denegación por defecto</mark> | <mark>Acceso solo mediante autorización expresa.</mark> |
| <mark>Defensa en profundidad</mark> | <mark>Capas de control complementarias.</mark> |
| <mark>Separación de funciones</mark> | <mark>Evitar concentración de capacidades críticas.</mark> |
| <mark>Mínima superficie de ataque</mark> | <mark>Reducir interfaces y funciones expuestas.</mark> |
| <mark>Mediación completa</mark> | <mark>Verificar autorización en cada acceso relevante.</mark> |
| <mark>Fallo seguro</mark> | <mark>Evitar que un fallo habilite operaciones no autorizadas.</mark> |
| <mark>Diseño abierto</mark> | <mark>No basar la seguridad únicamente en el secreto del diseño.</mark> |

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
| <mark>S (Spoofing)</mark> | <mark>Suplantación.</mark> | <mark>Autenticación.</mark> |
| <mark>T (Tampering)</mark> | <mark>Manipulación.</mark> | <mark>Integridad y autorización.</mark> |
| <mark>R (Repudiation)</mark> | <mark>Repudio.</mark> | <mark>Registro fiable.</mark> |
| <mark>I (Information disclosure)</mark> | <mark>Revelación.</mark> | <mark>Cifrado y control de acceso.</mark> |
| <mark>D (Denial of service)</mark> | <mark>Denegación de servicio.</mark> | <mark>Límites y resiliencia.</mark> |
| <mark>E (Elevation of privilege)</mark> | <mark>Elevación de privilegios.</mark> | <mark>Mínimo privilegio.</mark> |

La prioridad depende de probabilidad, impacto, exposición y controles.

### 6.3. Vulnerabilidades y OWASP

<mark>OWASP (Open Worldwide Application Security Project) publica Top 10, documento de concienciación sobre riesgos, y ASVS (Application Security Verification Standard), requisitos verificables de seguridad de aplicaciones.</mark>

| Vulnerabilidad | Protección |
| --- | --- |
| <mark>Inyección SQL</mark> | <mark>Consultas parametrizadas y privilegios limitados.</mark> |
| <mark>XSS (Cross-Site Scripting)</mark> | <mark>Codificación de salida según contexto, sanitización de HTML admitido y CSP como defensa adicional.</mark> |
| <mark>CSRF (Cross-Site Request Forgery)</mark> | <mark>Tokens antifalsificación y cookies SameSite cuando proceda.</mark> |
| <mark>IDOR (Insecure Direct Object Reference)</mark> | <mark>Autorización sobre cada objeto y operación en servidor.</mark> |
| <mark>SSRF (Server-Side Request Forgery)</mark> | <mark>Restringir destinos, protocolos, redirecciones y conectividad saliente.</mark> |
| <mark>Recorrido de directorios</mark> | <mark>Restringir rutas, canonicalizar y verificar destino.</mark> |
| <mark>Desbordamiento de memoria</mark> | <mark>Comprobar límites y aplicar mecanismos de seguridad de memoria.</mark> |
| <mark>Deserialización insegura</mark> | <mark>Evitar instanciación arbitraria y validar estructuras.</mark> |
| <mark>Configuración insegura</mark> | <mark>Configuraciones restrictivas y revisión de exposición.</mark> |
| <mark>Componentes vulnerables</mark> | <mark>Inventario, actualización y análisis de dependencias.</mark> |

XSS interpreta contenido no confiable como script en otro navegador; CSRF induce una petición no deseada aprovechando sesiones o credenciales activas; SSRF induce solicitudes desde el servidor a destinos no previstos. IDOR permite acceder a objetos sin autorización adecuada. Validar entradas comprueba formato, tipo, longitud y reglas; codificar salidas evita interpretar datos como instrucciones; parametrizar separa datos e instrucciones. CSP (Content Security Policy) limita recursos y comportamientos del navegador y complementa las defensas frente a XSS.

**OWASP Top 10:2025**

| Categoría | Riesgo |
| --- | --- |
| <mark>A01:2025</mark> | <mark>Fallos de control de acceso.</mark> |
| <mark>A02:2025</mark> | <mark>Configuración de seguridad incorrecta.</mark> |
| <mark>A03:2025</mark> | <mark>Fallos de la cadena de suministro de software.</mark> |
| <mark>A04:2025</mark> | <mark>Fallos criptográficos.</mark> |
| <mark>A05:2025</mark> | <mark>Inyección.</mark> |
| <mark>A06:2025</mark> | <mark>Diseño inseguro.</mark> |
| <mark>A07:2025</mark> | <mark>Fallos de autenticación.</mark> |
| <mark>A08:2025</mark> | <mark>Fallos de integridad del software o los datos.</mark> |
| <mark>A09:2025</mark> | <mark>Fallos de registro y alertas de seguridad.</mark> |
| <mark>A10:2025</mark> | <mark>Gestión incorrecta de condiciones excepcionales.</mark> |

En OWASP Top 10:2021, SSRF era A10 e inyección A03; no deben mezclarse numeraciones de ediciones diferentes.

### 6.4. Autenticación, sesiones y datos

Las <mark>contraseñas requieren funciones específicas con salt individual y parámetros adecuados (Argon2id, scrypt, bcrypt o PBKDF2), no texto claro ni hash rápido general como único mecanismo</mark>. Las <mark>sesiones requieren identificadores impredecibles, TLS, caducidad, renovación tras autenticación o cambio de privilegios e invalidación al finalizar</mark>.

| Atributo de cookie | Función |
| --- | --- |
| <mark>`Secure`</mark> | <mark>Restringe el envío a conexiones seguras.</mark> |
| <mark>`HttpOnly`</mark> | <mark>Impide acceso directo desde JavaScript.</mark> |
| <mark>`SameSite`</mark> | <mark>Limita determinados envíos entre sitios y ayuda a mitigar CSRF.</mark> |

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
| CVE (Common Vulnerabilities and Exposures) | Identifica vulnerabilidades concretas divulgadas. |
| CWE (Common Weakness Enumeration) | Clasifica tipos de debilidades de software y hardware. |
| CVSS (Common Vulnerability Scoring System) | Mide severidad técnica; mantenido por FIRST; no equivale a riesgo organizativo. |
| NVD (National Vulnerability Database) | Base de datos del NIST que enriquece registros de vulnerabilidades. |
| SBOM (Software Bill of Materials) | Inventario de componentes y dependencias; formatos SPDX y CycloneDX. |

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
