# Tema 9. Repositorios: estructura y actualización. Generación de código y documentación. Metodologías de desarrollo de aplicaciones: enfoques clásicos y ágiles. Modelos de integración continua: herramientas y aplicaciones. Pruebas. Programas para control de versiones. Plataformas de desarrollo colaborativo de software.

**Bloque III. Desarrollo de sistemas**

## 1. Repositorios: estructura y actualización

### 1.1. Tipos y organización

<mark>Un <u>repositorio</u> almacena y organiza elementos de un proyecto. El control de versiones añade historial, identificación de cambios y relaciones entre versiones.</mark>

| Tipo | Contenido |
| --- | --- |
| <mark>Código fuente</mark> | <mark>Programas, pruebas, configuración y documentación versionada.</mark> |
| <mark>Artefactos</mark> | <mark>Binarios, bibliotecas y paquetes construidos.</mark> |
| <mark>Registro de imágenes</mark> | <mark>Imágenes de contenedores y sus metadatos.</mark> |
| <mark>Modelos y metadatos</mark> | <mark>Modelos de diseño, esquemas, diccionarios de datos y trazabilidad.</mark> |
| <mark>Documentación</mark> | <mark>Manuales, especificaciones y referencias técnicas.</mark> |

<mark>npm, PyPI, Maven Central y NuGet distribuyen dependencias. Nexus Repository y JFrog Artifactory gestionan repositorios de artefactos y paquetes; Harbor es un registro de imágenes de contenedores instalable en infraestructura propia.</mark>

| Elemento | Función |
| --- | --- |
| Código fuente | Implementación mantenida por el equipo. |
| Pruebas | Casos automatizados y datos de prueba. |
| README.md | Finalidad, requisitos y uso del proyecto. |
| LICENSE | Condiciones de utilización y distribución. |
| Manifiesto de dependencias | Declaración de paquetes y configuración de construcción. |
| Archivo de bloqueo (lockfile) | Versiones resueltas de dependencias, según el gestor. |
| .gitignore | Patrones de archivos no rastreados que deben ignorarse. |
| Configuración CI | Definición de procesos automatizados. |

| Organización | Características |
| --- | --- |
| <mark>Monorepo</mark> | <mark>Varios componentes en un repositorio; facilita cambios coordinados.</mark> |
| <mark>Multirepo</mark> | <mark>Repositorios independientes; favorece autonomía y permisos separados.</mark> |

En un proyecto, `src/`, `tests/` y `docs/` separan código, pruebas y documentación. En npm, `package.json` declara dependencias y scripts; `package-lock.json` fija sus versiones resueltas. `.gitignore` no deja de rastrear archivos ya versionados. El repositorio no debe contener secretos ni datos de producción.

### 1.2. Gestión de configuración

<mark>La gestión de configuración identifica elementos, establece una línea base (baseline), configuración aprobada de referencia, controla cambios, registra su estado y verifica la configuración.</mark> Actualizar supone recuperar cambios, resolver incompatibilidades, revisar dependencias y comprobar pruebas. La trazabilidad vincula requisitos, incidencias, commits, pruebas y entregas. La reproducibilidad exige controlar versiones del código, dependencias, herramientas y configuración. El historial no sustituye las copias de seguridad.

## 2. Generación de código y documentación

### 2.1. Generación, ingeniería y herramientas CASE

<mark>La generación de código transforma modelos, especificaciones o plantillas en implementación. El scaffolding crea una estructura inicial modificable; la regeneración puede sobrescribir archivos, por lo que se separa código generado de extensiones manuales.</mark>

| Técnica | Ejemplo |
| --- | --- |
| Plantillas y scaffolding | Estructura inicial de una aplicación. |
| Generación desde esquemas | Clases a partir de XSD o esquemas de datos. |
| Generación desde contratos | Clientes y servidores a partir de OpenAPI. |
| Generación de analizadores | ANTLR a partir de una gramática. |
| Desarrollo dirigido por modelos | Transformaciones de modelos en código. |

| Técnica | Finalidad |
| --- | --- |
| <mark>Ingeniería directa</mark> | <mark>De requisitos y modelos a implementación.</mark> |
| <mark>Ingeniería inversa</mark> | <mark>Recuperar información de diseño a partir de una implementación existente.</mark> |
| <mark>Reingeniería</mark> | <mark>Transformar un sistema existente para mejorarlo o adaptarlo.</mark> |
| <mark>Refactorización</mark> | <mark>Mejorar estructura interna conservando comportamiento observable.</mark> |

CASE (Computer-Aided Software Engineering) apoya actividades del ciclo de vida.

| Tipo | Ámbito |
| --- | --- |
| <mark>Upper CASE</mark> | <mark>Planificación, análisis y diseño.</mark> |
| <mark>Lower CASE</mark> | <mark>Implementación, pruebas y mantenimiento.</mark> |
| <mark>Integrated CASE</mark> | <mark>Integración de actividades y modelos del ciclo de vida.</mark> |

Altova UModel es una herramienta comercial UML con generación de código e ingeniería inversa. MDA (Model Driven Architecture, OMG) distingue CIM (independiente de computación), PIM (independiente de plataforma) y PSM (específico de plataforma). XMI (XML Metadata Interchange, OMG) intercambia modelos y metadatos. UML es lenguaje de modelado, no metodología.

### 2.2. Construcción y dependencias

<mark>Compilar traduce código; construir (build) puede incluir generación, compilación, pruebas y empaquetado. Un artefacto es un resultado identificable.</mark>

| Herramienta | Función principal |
| --- | --- |
| <mark>Make</mark> | <mark>Automatización de tareas mediante reglas y dependencias.</mark> |
| <mark>CMake</mark> | <mark>Generación de sistemas de construcción como Makefiles o Ninja a partir de una configuración común.</mark> |
| <mark>Maven</mark> | <mark>Construcción y dependencias de proyectos Java mediante POM.</mark> |
| <mark>Gradle</mark> | <mark>Automatización de construcción mediante scripts y tareas.</mark> |
| <mark>MSBuild</mark> | <mark>Construcción de proyectos del ecosistema .NET.</mark> |
| <mark>npm</mark> | <mark>Gestión de paquetes y ejecución de scripts JavaScript.</mark> |

POM (Project Object Model) de Maven se declara en `pom.xml`; Gradle emplea scripts de construcción; MSBuild utiliza archivos de proyecto y tareas. Un lockfile fija las dependencias resueltas para favorecer reproducibilidad.

### 2.3. Documentación

| Documento | Finalidad |
| --- | --- |
| <mark>Requisitos</mark> | <mark>Necesidades, restricciones y criterios de aceptación.</mark> |
| <mark>Diseño y manual técnico</mark> | <mark>Arquitectura, componentes, decisiones, mantenimiento y diagnóstico.</mark> |
| <mark>Referencia API</mark> | <mark>Contratos, operaciones, parámetros y resultados.</mark> |
| <mark>Manual de usuario</mark> | <mark>Uso de la aplicación.</mark> |
| <mark>Instalación y configuración</mark> | <mark>Requisitos previos, instalación y parámetros.</mark> |
| <mark>Administración y operación</mark> | <mark>Permisos, monitorización, copias, recuperación y runbooks.</mark> |
| <mark>Guía del desarrollador / contribución</mark> | <mark>Entorno, construcción, pruebas y procedimiento de cambios.</mark> |
| <mark>Quick Start / FAQ</mark> | <mark>Primer resultado útil / preguntas frecuentes.</mark> |
| <mark>Pruebas</mark> | <mark>Planes, casos, resultados y defectos.</mark> |
| <mark>Changelog y notas de versión</mark> | <mark>Cambios relevantes y novedades.</mark> |
| <mark>Guía de migración</mark> | <mark>Actualización, compatibilidad y recuperación.</mark> |

<mark>Diátaxis distingue cuatro categorías: tutorial, guía práctica, referencia y explicación. Sus objetivos son, respectivamente, aprender, resolver tareas, consultar y comprender. Docs as code (documentación como código) utiliza texto versionado, revisiones y construcción automatizada.</mark>

| Herramienta | Aplicación |
| --- | --- |
| <mark>Javadoc</mark> | <mark>Documentación de declaraciones Java.</mark> |
| <mark>Doxygen</mark> | <mark>Documentación de código en diversos lenguajes.</mark> |
| <mark>Sphinx</mark> | <mark>Generación de documentación técnica, frecuente en Python.</mark> |
| <mark>MkDocs</mark> | <mark>Sitios de documentación a partir de Markdown.</mark> |
| <mark>OpenAPI y Swagger UI</mark> | <mark>Descripción de API HTTP y presentación interactiva del contrato.</mark> |
| <mark>TypeDoc</mark> | <mark>Referencia de código TypeScript.</mark> |
| <mark>DocFX</mark> | <mark>Documentación técnica y referencia de API, especialmente .NET.</mark> |
| <mark>Asciidoctor</mark> | <mark>Transformación de AsciiDoc en documentación publicable.</mark> |
| <mark>GitHub Pages</mark> | <mark>Publicación de sitios estáticos de documentación.</mark> |

Javadoc genera documentación desde declaraciones y comentarios Java. Sphinx puede extraer los docstrings de módulos Python mediante la extensión `autodoc`. OpenAPI describe API HTTP. Swagger UI presenta el contrato y OpenAPI Generator lo usa para generar clientes y otros artefactos en distintos lenguajes.

### 2.4. Generación asistida por IA

<mark>Los asistentes y agentes pueden proponer código, documentación, pruebas y refactorizaciones. Se revisan resultados, seguridad, dependencias, licencias y tratamiento de información confidencial.</mark>

## 3. Metodologías de desarrollo

Como técnica de gestión de proyectos, la <mark><u>matriz RACI</u> asigna responsabilidades por actividad: Responsible (ejecuta), Accountable (responde por el resultado), Consulted (es consultado) e Informed (recibe información)</mark>.

### 3.1. Ciclo de vida y modelos clásicos

<mark>ISO/IEC/IEEE 12207 establece procesos del ciclo de vida del software: desde concepción hasta retirada. Un modelo organiza las actividades; una metodología define procedimientos, técnicas y productos; un framework proporciona una estructura adaptable.</mark>

| Modelo | Características |
| --- | --- |
| <mark>Cascada</mark> | <mark>Fases principalmente secuenciales: requisitos, diseño, implementación, pruebas, implantación y mantenimiento.</mark> |
| <mark>Modelo en V</mark> | <mark>Relaciona especificaciones y diseño con niveles de prueba; planifica pruebas tempranamente.</mark> |
| <mark>Iterativo</mark> | <mark>Revisa y mejora una solución en ciclos.</mark> |
| <mark>Incremental</mark> | <mark>Añade funcionalidades utilizables en sucesivas entregas.</mark> |
| <mark>Prototipos</mark> | <mark>Explora requisitos; desechable o evolutivo.</mark> |
| <mark>RAD (Rapid Application Development)</mark> | <mark>Desarrollo rápido, prototipos y reutilización.</mark> |
| <mark>Espiral</mark> | <mark>Barry Boehm; ciclos de objetivos, alternativas, análisis de riesgos, desarrollo/verificación y planificación.</mark> |

Iterativo e incremental son compatibles. Cascada facilita planificación con requisitos estables, pero dificulta cambios tardíos; espiral se orienta a incertidumbre y riesgos.

**Modelo en V**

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
    A["Necesidades de usuario"] --> B["Requisitos del sistema"]
    B --> C["Diseño de arquitectura"]
    C --> D["Diseño de componentes"]
    D --> E["Implementación"]
    E --> F["Pruebas unitarias"]
    F --> G["Pruebas de integración"]
    G --> H["Pruebas de sistema"]
    H --> I["Pruebas de aceptación"]
    A -.- I
    B -.- H
    C -.- G
    D -.- F
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class E principal;
    class A,B,C,D categoria;
    class F,G,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Las líneas discontinuas relacionan especificaciones y pruebas, no indican orden temporal.

| Enfoque | Características y ejemplos |
| --- | --- |
| <mark>Estructurado</mark> | <mark>Descomposición funcional, flujos de datos y modelos de información. SSADM (Structured Systems Analysis and Design Method) y Merise.</mark> |
| <mark>Orientado a objetos</mark> | <mark>Objetos, clases, responsabilidades y relaciones. Método Booch, OMT (Object Modeling Technique) y OOSE (Object-Oriented Software Engineering).</mark> |

Booch enfatiza diseño, OMT (James Rumbaugh) análisis y modelado, y OOSE (Ivar Jacobson) casos de uso. Confluyeron en UML.

### 3.2. Proceso unificado

<mark>RUP (Rational Unified Process) es iterativo e incremental, dirigido por casos de uso, centrado en arquitectura y orientado a riesgos.</mark>

| Fase | Finalidad |
| --- | --- |
| <mark>Inicio (Inception)</mark> | <mark>Delimitar alcance, viabilidad y objetivos.</mark> |
| <mark>Elaboración (Elaboration)</mark> | <mark>Estabilizar la arquitectura de referencia y abordar riesgos principales.</mark> |
| <mark>Construcción (Construction)</mark> | <mark>Completar funcionalidades mediante incrementos.</mark> |
| <mark>Transición (Transition)</mark> | <mark>Entregar el sistema a usuarios y ajustar su implantación.</mark> |

Las fases siguen el orden inicio, elaboración, construcción y transición. Cada fase admite varias iteraciones. OpenUP, vinculado a Eclipse Process Framework (EPF), y AUP (Agile Unified Process) son variantes ligeras.

### 3.3. MÉTRICA versión 3

<mark>Metodología de la Administración española para planificación, desarrollo y mantenimiento de sistemas de información. Sus tres grandes grupos son PSI, Desarrollo de Sistemas de Información y MSI.</mark>

| Proceso | Finalidad |
| --- | --- |
| <mark>PSI: Planificación de Sistemas de Información</mark> | <mark>Marco estratégico y necesidades de información.</mark> |
| <mark>Desarrollo de Sistemas de Información</mark> | <mark>Obtención e implantación del sistema.</mark> |
| <mark>MSI: Mantenimiento de Sistemas de Información</mark> | <mark>Gestión de cambios y evolución.</mark> |

| Proceso de desarrollo | Finalidad |
| --- | --- |
| <mark>EVS: Estudio de Viabilidad del Sistema</mark> | <mark>Evaluar alternativas y viabilidad.</mark> |
| <mark>ASI: Análisis del Sistema de Información</mark> | <mark>Requisitos y modelo de análisis.</mark> |
| <mark>DSI: Diseño del Sistema de Información</mark> | <mark>Arquitectura y diseño detallado.</mark> |
| <mark>CSI: Construcción del Sistema de Información</mark> | <mark>Construcción, pruebas y manuales.</mark> |
| <mark>IAS: Implantación y Aceptación del Sistema</mark> | <mark>Instalación, pruebas de implantación y aceptación.</mark> |

Procesos → actividades → tareas, con productos de entrada/salida, participantes y técnicas. La elaboración de manuales de usuario en CSI corresponde al Equipo de Proyecto.

| Perfil | Responsabilidad general |
| --- | --- |
| <mark>Directivo</mark> | <mark>Dirección, decisiones estratégicas y participación de usuarios expertos.</mark> |
| <mark>Jefe de proyecto</mark> | <mark>Planificación, coordinación y seguimiento.</mark> |
| <mark>Consultor</mark> | <mark>Asesoramiento especializado y apoyo técnico.</mark> |
| <mark>Analista</mark> | <mark>Análisis, diseño y otras actividades técnicas según su especialidad.</mark> |
| <mark>Programador</mark> | <mark>Construcción y comprobación de componentes.</mark> |

| Sesión | Finalidad |
| --- | --- |
| Entrevista | Obtener información individual. |
| Reunión | Intercambiar, contrastar y depurar información colectiva. |
| JAD (Joint Application Design) | Facilitar la definición conjunta del sistema con usuarios y técnicos. |
| JRP (Joint Requirements Planning) | Identificar necesidades y prioridades con participación de responsables de negocio y dirección. |

Las cuatro interfaces transversales son <mark>gestión de proyectos, seguridad, aseguramiento de la calidad y gestión de configuración</mark> (identificación y control de cambios de elementos de configuración). <mark>Pruebas: unitarias, integración, sistema, implantación, aceptación y regresión</mark>.

### 3.4. Desarrollo ágil

El <mark>Manifiesto Ágil (2001)</mark> recoge <mark>cuatro valores y doce principios</mark>. Valores: <mark>individuos e interacciones sobre procesos y herramientas</mark>; <mark>software funcionando sobre documentación extensiva</mark>; <mark>colaboración con el cliente sobre negociación contractual</mark>; <mark>respuesta ante el cambio sobre seguimiento de un plan</mark>. <mark>Los elementos de la derecha también tienen valor</mark>.

| Principios | Contenido |
| --- | --- |
| <mark>1–3</mark> | <mark>Entrega temprana y continua de valor; aceptar cambios; entregar software frecuentemente.</mark> |
| <mark>4–6</mark> | <mark>Colaboración diaria negocio-desarrollo; equipos motivados y apoyados; comunicación directa.</mark> |
| <mark>7–9</mark> | <mark>Software funcionando como medida de progreso; ritmo sostenible; excelencia técnica y buen diseño.</mark> |
| <mark>10–12</mark> | <mark>Simplicidad; equipos autoorganizados; reflexión periódica y adaptación.</mark> |

### 3.5. Scrum

Scrum es un marco de trabajo ligero basado en <mark>empirismo y pensamiento Lean</mark>. Guía Scrum 2020: <mark>tres pilares (transparencia, inspección y adaptación)</mark> y <mark>cinco valores (compromiso, foco, apertura, respeto y coraje)</mark>. <mark>Scrum Team multifuncional, autogestionado y normalmente de diez personas o menos</mark>: <mark>Product Owner, Scrum Master y Developers</mark>.

| Responsabilidad | Función |
| --- | --- |
| <mark>Product Owner</mark> | <mark>Maximizar valor y gestionar eficazmente el Product Backlog.</mark> |
| <mark>Scrum Master</mark> | <mark>Establecer Scrum y favorecer la eficacia del equipo.</mark> |
| <mark>Developers</mark> | <mark>Crear un incremento utilizable y adaptar el plan de trabajo.</mark> |

| Evento | Duración máxima para Sprint de un mes |
| --- | --- |
| <mark>Sprint</mark> | <mark>Un mes o menos.</mark> |
| <mark>Sprint Planning</mark> | <mark>8 horas.</mark> |
| <mark>Daily Scrum</mark> | <mark>15 minutos.</mark> |
| <mark>Sprint Review</mark> | <mark>Cuatro horas.</mark> |
| <mark>Sprint Retrospective</mark> | <mark>3 horas.</mark> |

| Artefacto | Compromiso |
| --- | --- |
| <mark>Product Backlog: lista ordenada y emergente de trabajo.</mark> | <mark>Product Goal.</mark> |
| <mark>Sprint Backlog: objetivo, elementos seleccionados y plan.</mark> | <mark>Sprint Goal.</mark> |
| <mark>Increment: resultado utilizable integrado con los anteriores.</mark> | <mark>Definition of Done.</mark> |

El Sprint contiene los demás eventos. Planning determina por qué, qué y cómo; Daily Scrum permite a Developers inspeccionar progreso hacia Sprint Goal; Review inspecciona el resultado con interesados; Retrospective mejora calidad y eficacia. Solo Product Owner puede cancelar un Sprint si su objetivo queda obsoleto. Refinamiento del Product Backlog es actividad continua, no evento formal. Definition of Done define calidad del incremento; Review no es una puerta obligatoria para liberar valor.

**Ciclo de Scrum**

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
    A["Product Backlog"] --> B["Sprint Planning"]
    B --> C["Sprint Backlog"]
    C --> D["Desarrollo durante el Sprint"]
    E["Daily Scrum"] -.-> D
    D --> F["Incremento utilizable"]
    F --> G["Sprint Review"]
    G --> H["Sprint Retrospective"]
    G -.-> A
    H --> B
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,G,H categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 3.6. Kanban, XP y otros enfoques

<mark>Kanban visualiza el flujo, establece políticas explícitas y mejora con datos. El control del WIP (Work in Progress) limita elementos iniciados y no terminados. Un sistema pull inicia trabajo cuando existe capacidad.</mark>

| Métrica de flujo | Significado |
| --- | --- |
| <mark>WIP</mark> | <mark>Elementos iniciados y no terminados.</mark> |
| <mark>Cycle time</mark> | <mark>Tiempo desde el inicio hasta la finalización de un elemento.</mark> |
| <mark>Throughput</mark> | <mark>Elementos terminados por unidad de tiempo.</mark> |
| <mark>Work item age</mark> | <mark>Tiempo transcurrido desde el inicio de un elemento aún abierto.</mark> |
| <mark>Lead time</mark> | <mark>Tiempo desde la solicitud hasta la entrega, según los límites definidos.</mark> |

Extreme Programming (XP) prioriza programación por parejas, pruebas primero, propiedad colectiva, integración continua, refactorización, diseño simple y entregas pequeñas. Valores: comunicación, simplicidad, retroalimentación, coraje y respeto. Roles clásicos: cliente (prioriza), programador (estima y construye), tester, tracker (seguimiento de estimaciones y progreso), coach, consultor y gestor.

| Enfoque | Características |
| --- | --- |
| <mark>FDD (Feature-Driven Development)</mark> | <mark>Modelo global, lista de funcionalidades, planificación, diseño y construcción por funcionalidad.</mark> |
| <mark>Lean Software Development</mark> | <mark>Eliminar desperdicio, aprender, entregar pronto, incorporar calidad y optimizar el conjunto.</mark> |
| <mark>DSDM (Dynamic Systems Development Method)</mark> | <mark>Desarrollo iterativo, entregas frecuentes y participación del negocio.</mark> |
| <mark>Crystal</mark> | <mark>Familia de métodos adaptados al tamaño y criticidad del proyecto.</mark> |

### 3.7. Planificación ágil

Historia de usuario: <mark>«Como [rol], quiero [capacidad], para [beneficio]»</mark>. Los <mark>criterios de aceptación son condiciones verificables</mark>. <mark>Planning Poker estima colectivamente</mark>; <mark>puntos de historia expresan esfuerzo relativo</mark>; <mark>velocidad, puntos completados por iteración</mark> (no productividad universal). <mark>Burndown muestra trabajo restante</mark>; <mark>burnup, trabajo completado y alcance total</mark>.

## 4. Integración continua

### 4.1. CI/CD y pipelines

<mark>La <u>integración continua</u> (CI, Continuous Integration) integra cambios frecuentes en una línea compartida y los verifica con construcción y pruebas automatizadas.</mark>

| Práctica | Resultado |
| --- | --- |
| <mark>Integración continua</mark> | <mark>Cambios integrados y verificados.</mark> |
| <mark>Entrega continua (Continuous Delivery)</mark> | <mark>Software preparado para desplegar bajo demanda.</mark> |
| <mark>Despliegue continuo (Continuous Deployment)</mark> | <mark>Cambios que superan controles desplegados automáticamente en producción.</mark> |

| Concepto | Función |
| --- | --- |
| <mark>Trigger</mark> | <mark>Evento que inicia una ejecución.</mark> |
| <mark>Job</mark> | <mark>Unidad de trabajo ejecutable.</mark> |
| <mark>Step</mark> | <mark>Operación dentro de un trabajo.</mark> |
| <mark>Caché</mark> | <mark>Reutilización de datos para acelerar ejecuciones.</mark> |
| <mark>Artefacto</mark> | <mark>Resultado conservado de una ejecución.</mark> |
| <mark>Quality gate</mark> | <mark>Condición que determina si se permite continuar.</mark> |
| <mark>Webhook</mark> | <mark>Notificación HTTP de un evento a otro sistema.</mark> |

<mark>CD puede significar entrega o despliegue continuos. La entrega continua mantiene el software desplegable bajo demanda; el despliegue continuo publica automáticamente los cambios que superan los controles.</mark> DevOps integra desarrollo y operaciones. Un pipeline encadena tareas con dependencias y condiciones; runner o agente ejecuta jobs y un orquestador coordina resultados. Se promociona el mismo artefacto validado entre entornos.

**Pipeline de integración y entrega**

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
    A["Cambio en el repositorio"] --> B["Construir"]
    B --> C["Pruebas y análisis"]
    C --> D{"¿Controles superados?"}
    D -->|No| E["Notificar fallo"]
    E --> F(["Corregir cambio"])
    D -->|Sí| G["Empaquetar y publicar"]
    G --> H["Desplegar en pruebas"]
    H --> I{"¿Aceptación superada?"}
    I -->|No| E
    I -->|Sí| J["Artefacto listo<br/>para producción"]
    J --> K["Despliegue según política"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,G,H,I categoria;
    class E,F,J,K detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 4.2. Herramientas y despliegue

| Herramienta | Característica |
| --- | --- |
| <mark>Jenkins</mark> | <mark>Servidor de automatización. Un pipeline declarativo de Jenkinsfile usa bloques como `pipeline`, `agent`, `stages` y `steps`.</mark> |
| <mark>GitHub Actions</mark> | <mark>Workflows YAML asociados a eventos de GitHub.</mark> |
| <mark>AWS CodePipeline, CodeBuild y CodeDeploy</mark> | <mark>Coordinan el pipeline, compilan y prueban, y automatizan el despliegue, respectivamente.</mark> |
| <mark>GitLab CI/CD</mark> | <mark>Pipelines definidos habitualmente en .gitlab-ci.yml.</mark> |
| <mark>Azure Pipelines</mark> | <mark>Automatización de construcción, pruebas y despliegue.</mark> |
| <mark>CircleCI</mark> | <mark>Servicio de automatización de pipelines.</mark> |
| <mark>SonarQube</mark> | <mark>Análisis de calidad y seguridad del código y evaluación mediante umbrales de aceptación (quality gates).</mark> |
| <mark>Argo CD</mark> | <mark>Entrega continua declarativa para Kubernetes mediante GitOps.</mark> |

Los <mark>workflows de GitHub Actions se definen en `.github/workflows/`</mark>. <mark>TeamCity, Bamboo y Travis CI son otras herramientas CI/CD</mark>. <mark>GitOps declara y versiona el estado deseado y lo reconcilia automáticamente; Argo CD lo aplica a Kubernetes</mark>.

| Estrategia | Funcionamiento |
| --- | --- |
| Recreate | Sustituir la versión anterior, con posible interrupción. |
| Rolling update | Sustituir instancias progresivamente. |
| Blue-green | Mantener dos entornos y cambiar el tráfico al nuevo. |
| Canary | Exponer la nueva versión inicialmente a una parte del tráfico. |
| Feature flags | Activar funcionalidades independientemente del despliegue. |

![Comparación de sustitución gradual rolling, cambio de entorno blue-green y envío de una fracción de tráfico a una versión canary.](../../recursos/imagenes/despliegue-rolling-bluegreen-canary.svg)

Rollback restaura una versión anterior cuando es viable; roll-forward corrige mediante nueva versión. Las migraciones de datos requieren considerar compatibilidad y recuperación.

## 5. Pruebas de software

### 5.1. Fundamentos y principios

<mark>La verificación comprueba que el producto cumple los requisitos especificados. La validación comprueba que satisface las necesidades del usuario y el uso previsto.</mark> Un error humano puede introducir un defecto en el código o en otro producto del desarrollo; ese defecto puede provocar un fallo observable cuando concurren determinadas condiciones durante la ejecución.

ISTQB establece siete principios: las pruebas muestran presencia de defectos, no su ausencia; prueba exhaustiva imposible salvo casos triviales; pruebas tempranas ahorran coste; los defectos se agrupan; las pruebas pierden eficacia si no evolucionan; dependen del contexto; ausencia de defectos no garantiza satisfacer necesidades.

Proceso: planificación, monitorización y control, análisis, diseño, implementación, ejecución y finalización. Un caso de prueba contiene precondiciones, entradas, acciones, resultado esperado y posibles postcondiciones; test suite agrupa casos. Oráculo de prueba: fuente para determinar resultado esperado.

### 5.2. Niveles y tipos

| Nivel | Objeto |
| --- | --- |
| <mark>Componentes o unitarias</mark> | <mark>Unidades aisladas.</mark> |
| <mark>Integración de componentes</mark> | <mark>Interfaces entre componentes.</mark> |
| <mark>Sistema</mark> | <mark>Comportamiento del sistema completo.</mark> |
| <mark>Integración de sistemas</mark> | <mark>Interfaces con otros sistemas.</mark> |
| <mark>Aceptación</mark> | <mark>Adecuación a necesidades y criterios de aceptación.</mark> |

| Tipo | Objetivo |
| --- | --- |
| <mark>Funcional</mark> | <mark>Comprobar qué hace el sistema.</mark> |
| <mark>No funcional</mark> | <mark>Evaluar rendimiento, seguridad, accesibilidad u otras propiedades.</mark> |
| <mark>Confirmación</mark> | <mark>Verificar que un defecto concreto se ha corregido.</mark> |
| <mark>Regresión</mark> | <mark>Detectar efectos adversos de cambios en funciones existentes.</mark> |
| <mark>Smoke</mark> | <mark>Comprobar de forma amplia y superficial las funciones esenciales antes de pruebas más profundas.</mark> |
| <mark>Sanity</mark> | <mark>Comprobación rápida y focalizada de un área modificada antes de ampliar las pruebas.</mark> |

<mark>E2E (End-to-End) comprueba flujos completos; pruebas de contrato verifican acuerdos consumidor-proveedor</mark>. <mark>UAT (User Acceptance Testing) verifica necesidades de negocio</mark>; aceptación también puede ser operativa, contractual o reglamentaria. <mark>Alfa: entorno controlado del desarrollador; beta: usuarios externos en contextos representativos</mark>.

Integración top-down (arriba abajo), bottom-up (abajo arriba), combinada o big bang (simultánea). Stub sustituye componente llamado; driver simula llamante.

### 5.3. Técnicas de prueba

<mark>Revisar el código sin ejecutarlo es una prueba estática; ejecutarlo es una prueba dinámica</mark>. Para comprobar un requisito que admite usuarios desde los 18 años, <mark>caja negra elige edades a partir del requisito (17, 18 y 19); caja blanca examina el código y busca ejecutar ambos resultados de su condición</mark>. Caja gris parte de la perspectiva externa con conocimiento parcial del interior. Las técnicas basadas en la experiencia incluyen exploración, predicción de errores y listas de comprobación.

| Caja negra | Finalidad |
| --- | --- |
| <mark>Partición de equivalencia</mark> | <mark>Agrupar entradas con tratamiento equivalente.</mark> |
| <mark>Valores límite</mark> | <mark>Probar bordes de particiones.</mark> |
| <mark>Tablas de decisión</mark> | <mark>Combinar condiciones y acciones.</mark> |
| <mark>Transiciones de estado</mark> | <mark>Evaluar estados, eventos y transiciones.</mark> |

![Pruebas de caja negra basadas en requisitos, caja blanca basada en estructura y ejemplo de valores límite 17, 18 y 19.](../../recursos/imagenes/pruebas-caja-negra-blanca-limites.svg)

Caja blanca: cobertura de sentencias, cobertura de ramas y caminos de control. Cobertura de ramas mide proporción de ramas ejercitadas; una cobertura alta no garantiza corrección. Mutación introduce cambios artificiales para comprobar si las pruebas detectan el defecto; un mutante detectado se elimina y los equivalentes no son distinguibles por comportamiento.

#### 5.3.1. Complejidad ciclomática

La <u>complejidad ciclomática de McCabe</u> mide cuántos caminos independientes forman una base del flujo de un programa. Se usa para preparar pruebas de sus ramas; no cuenta todas las combinaciones posibles.

Si un flujo conectado tiene una entrada, una salida y todas las decisiones son binarias, se cuenta **una unidad más que el número de decisiones**. En el dibujo hay dos decisiones, A y D: la complejidad es **3**, aunque se puedan combinar las respuestas de ambas de cuatro maneras.

![Dos decisiones sucesivas en A y D. Cada decisión abre dos ramas que vuelven a unirse.](../../recursos/imagenes/grafo-flujo-regiones-mccabe.svg)

### 5.4. Pruebas no funcionales

| Prueba | Finalidad |
| --- | --- |
| <mark>Carga</mark> | <mark>Comportamiento bajo demanda prevista.</mark> |
| <mark>Estrés</mark> | <mark>Comportamiento al superar límites normales.</mark> |
| <mark>Resistencia (soak testing)</mark> | <mark>Comportamiento bajo carga durante periodos prolongados.</mark> |
| <mark>Picos (spike)</mark> | <mark>Respuesta ante aumentos o descensos bruscos de demanda.</mark> |
| <mark>Volumen</mark> | <mark>Comportamiento con grandes cantidades de datos.</mark> |
| <mark>Escalabilidad</mark> | <mark>Capacidad de adaptación al aumento de recursos o demanda.</mark> |
| <mark>Usabilidad y accesibilidad</mark> | <mark>Facilidad de uso y eliminación de barreras.</mark> |
| <mark>Recuperación</mark> | <mark>Restablecimiento tras fallos.</mark> |
| <mark>Compatibilidad</mark> | <mark>Funcionamiento en distintos entornos o junto con otros productos.</mark> |
| <mark>Seguridad</mark> | <mark>Evaluación de las propiedades de seguridad del sistema.</mark> |

### 5.5. Automatización y desarrollo guiado por pruebas

<mark>TDD (Test-Driven Development) sigue el ciclo red, green, refactor: escribir una prueba que falla, implementar lo mínimo para superarla y refactorizar sin cambiar comportamiento.</mark> BDD (Behavior-Driven Development) especifica ejemplos de comportamiento, habitualmente mediante Gherkin (Given, When, Then). ATDD (Acceptance Test-Driven Development) define pruebas de aceptación colaborativamente antes de implementar.

Una pirámide de pruebas propone muchas unitarias rápidas, menos de integración y pocas E2E; no prescribe proporción fija. Las pruebas manuales y automatizadas se complementan. Flaky test: prueba que pasa o falla inconsistentemente sin cambios relevantes. Shift-left adelanta calidad; shift-right incorpora observación y comprobaciones controladas en operación.

AAA (Arrange, Act, Assert): preparación, ejecución y comprobación. Fixtures preparan y limpian entorno; pruebas parametrizadas reutilizan comprobaciones con distintos datos. Una prueba unitaria debe ser rápida, independiente, repetible y determinista.

```python
import unittest

class TestSuma(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(2 + 3, 5)
```

`python -m unittest discover -s tests` descubre pruebas en el directorio indicado, si el archivo se guarda allí con nombre compatible.

<mark>En JUnit Jupiter (JUnit 5), `assertEquals` compara valores y `assertThrows` comprueba excepción del tipo indicado o compatible:</mark>

```java
assertThrows(NumberFormatException.class,
             () -> Integer.parseInt("texto"));
```

| Doble | Función |
| --- | --- |
| <mark>Dummy</mark> | <mark>Completa parámetro requerido sin usarse.</mark> |
| <mark>Fake</mark> | <mark>Implementación simplificada.</mark> |
| <mark>Stub</mark> | <mark>Respuestas predefinidas.</mark> |
| <mark>Mock</mark> | <mark>Verifica interacciones esperadas.</mark> |
| <mark>Spy</mark> | <mark>Registra llamadas; puede ejecutar comportamiento real.</mark> |

### 5.6. Herramientas

| Herramienta | Aplicación |
| --- | --- |
| <mark>JUnit y TestNG</mark> | <mark>Pruebas Java.</mark> |
| <mark>NUnit y xUnit.net</mark> | <mark>Pruebas .NET.</mark> |
| <mark>pytest y unittest</mark> | <mark>Pruebas Python.</mark> |
| <mark>Jest</mark> | <mark>Pruebas JavaScript.</mark> |
| <mark>Selenium y Playwright</mark> | <mark>Automatización de navegadores.</mark> |
| <mark>Apache JMeter y LoadRunner</mark> | <mark>Pruebas de carga y rendimiento.</mark> |
| <mark>SoapUI</mark> | <mark>Pruebas de servicios y API.</mark> |
| <mark>Postman</mark> | <mark>Ejecución manual de peticiones HTTP, agrupadas en colecciones con variables de entorno.</mark> |
| <mark>PMD</mark> | <mark>Análisis estático y detección de problemas de código.</mark> |
| <mark>Checkstyle</mark> | <mark>Comprobación de convenciones de código Java.</mark> |
| <mark>SpotBugs</mark> | <mark>Detección estática de patrones de defectos en Java; sucesor de FindBugs.</mark> |
| <mark>Cucumber</mark> | <mark>Escenarios de comportamiento mediante Gherkin.</mark> |
| Avocado | Marco de automatización y ejecución de pruebas, especialmente utilizado en entornos de sistemas. |
| TestLink | Gestión de casos, planes, ejecuciones y resultados de pruebas. |
| OneTrust | Plataforma de privacidad, gestión de riesgos y cumplimiento; no es un marco general de ejecución de pruebas de software. |
| Mockito | Dobles de prueba en Java. |
| Pact | Pruebas de contratos entre servicios. |
| PIT | Pruebas de mutación en Java. |
| k6 | Pruebas de carga y rendimiento. |
| JaCoCo | Medición de cobertura de código Java. |
| Testcontainers | Gestión de contenedores temporales para dependencias de las pruebas de integración. |
| Docker Compose | Definición en YAML y gestión conjunta de servicios en contenedores. |

<mark>En Mockito, `when(doble.consultar()).thenReturn(valor)` configura el resultado de una llamada al doble. `verify(doble, times(1)).operacion(valor)` comprueba una invocación con ese argumento y `never()` exige cero invocaciones que coincidan.</mark>

En pytest, `@pytest.fixture` declara una fixture. Una función de prueba puede solicitarla usando su nombre como parámetro.

## 6. Programas para control de versiones

### 6.1. Modelos y Git

<mark>Un <u>VCS</u> (Version Control System) registra cambios, recupera estados y facilita colaboración. SCM puede significar Source Code Management o Software Configuration Management; CMS suele significar Content Management System.</mark>

| Modelo | Ejemplos | Característica |
| --- | --- | --- |
| <mark>Local</mark> | <mark>RCS</mark> | <mark>Historial en el equipo local.</mark> |
| <mark>Centralizado</mark> | <mark>CVS, Apache Subversion (SVN), TFVC</mark> | <mark>Repositorio central como referencia.</mark> |
| <mark>Distribuido</mark> | <mark>Git, Mercurial, Bazaar, Darcs, BitKeeper</mark> | <mark>Repositorios locales con historial y operaciones autónomas.</mark> |

SVN representa ramas mediante copias económicas de rutas; Git mediante referencias a commits. Git, creado por Linus Torvalds en 2005, es distribuido y representa instantáneas mediante objetos identificados por contenido (SHA-1 tradicional; también SHA-256). Una clonación superficial puede contener parte del historial.

| Objeto Git | Contenido |
| --- | --- |
| <mark>Blob</mark> | <mark>Contenido de archivo, sin nombre ni ruta.</mark> |
| <mark>Tree</mark> | <mark>Nombres, modos y referencias a objetos.</mark> |
| <mark>Commit</mark> | <mark>Árbol raíz, padres y metadatos.</mark> |
| <mark>Tag anotado</mark> | <mark>Referencia a un objeto con metadatos.</mark> |

Una rama es una referencia móvil a un commit; HEAD normalmente identifica la rama actual (detached HEAD: apunta directamente a commit). Una etiqueta ligera es una referencia. `.git` almacena `objects/`, `refs/`, `HEAD`, `config` e `index` cuando existe. Reflogs registran localmente cambios de referencias. Bare: repositorio sin árbol de trabajo, habitual como remoto.

### 6.2. Áreas, estados y protocolos

| Concepto | Significado |
| --- | --- |
| <mark>Working tree</mark> | <mark>Archivos que se editan en el equipo.</mark> |
| <mark>Stage, staging area o índice</mark> | <mark>Selección del contenido que se registrará en el siguiente commit.</mark> |
| <mark>Add</mark> | <mark>Copia al índice el contenido seleccionado; no crea un commit.</mark> |
| <mark>Commit</mark> | <mark>Registra una instantánea del índice en el repositorio local.</mark> |
| <mark>Push</mark> | <mark>Envía objetos y solicita actualizar referencias del remoto. No incluye cambios sin commit.</mark> |
| <mark>Fetch</mark> | <mark>Descarga objetos y actualiza referencias según la configuración, sin modificar por sí mismo el árbol de trabajo.</mark> |
| <mark>Pull</mark> | <mark>Recupera e integra cambios en la rama actual mediante merge, rebase u otra política configurada.</mark> |

| Estado | Significado |
| --- | --- |
| <mark>Untracked</mark> | <mark>Archivo no rastreado.</mark> |
| <mark>Unmodified</mark> | <mark>Archivo rastreado sin cambios respecto al estado registrado.</mark> |
| <mark>Modified</mark> | <mark>Cambios en el árbol de trabajo.</mark> |
| <mark>Staged</mark> | <mark>Contenido preparado para el próximo commit.</mark> |

**Áreas de trabajo y sincronización**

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
    A["Árbol de trabajo"] -->|git add| B["Índice"]
    B -->|git commit| C[("Repositorio local")]
    C -->|git push| D[("Repositorio remoto")]
    D -->|git fetch| C
    C -->|git switch| A
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

<mark>Si se edita un archivo, se ejecuta `git add` y luego se vuelve a editar, el índice conserva la versión preparada.</mark> El `commit` registra esa versión; la segunda edición permanece en el árbol de trabajo hasta volver a prepararla. `origin` es el nombre convencional de un remoto; `origin/main` es una referencia local de seguimiento remoto. Un repositorio puede tener varios remotos.

| Protocolo | Característica |
| --- | --- |
| Local | Acceso a un repositorio mediante el sistema de archivos. |
| HTTPS | Transporte HTTP protegido mediante TLS. |
| SSH | Transporte autenticado y cifrado. |
| Git nativo | Habitualmente puerto TCP 9418; sin autenticación ni cifrado propios. |

### 6.3. Comandos principales

| Comando | Función |
| --- | --- |
| <mark>`git init`</mark> | <mark>Inicializar un repositorio con árbol de trabajo por defecto.</mark> |
| `git init --bare` | Inicializar un repositorio sin árbol de trabajo. |
| <mark>`git clone`</mark> | <mark>Clonar un repositorio.</mark> |
| <mark>`git status`</mark> | <mark>Mostrar estado del árbol de trabajo y del índice.</mark> |
| <mark>`git add archivo.txt`</mark> | <mark>Preparar el contenido actual de un archivo.</mark> |
| <mark>`git add .`</mark> | <mark>Preparar cambios bajo el directorio actual, incluidas eliminaciones.</mark> |
| <mark>`git add -p`</mark> | <mark>Seleccionar fragmentos de cambios interactivamente.</mark> |
| <mark>`git restore --staged archivo.txt`</mark> | <mark>Retirar del índice los cambios respecto a HEAD, conservando el árbol de trabajo.</mark> |
| <mark>`git commit -m "Mensaje"`</mark> | <mark>Registrar una instantánea del índice con un mensaje.</mark> |
| <mark>`git commit -am "Mensaje"`</mark> | <mark>Preparar modificaciones y eliminaciones de archivos rastreados y registrar el commit; no añade archivos nuevos sin rastrear.</mark> |
| `git log` | Consultar historial. |
| <mark>`git diff`</mark> | <mark>Comparar cambios no preparados.</mark> |
| <mark>`git diff --cached`</mark> | <mark>Comparar contenido preparado con HEAD.</mark> |
| <mark>`git fetch`</mark> | <mark>Recuperar objetos y referencias.</mark> |
| <mark>`git pull`</mark> | <mark>Recuperar e integrar.</mark> |
| <mark>`git push`</mark> | <mark>Publicar referencias y objetos según la configuración.</mark> |
| <mark>`git push -u origin mejora`</mark> | <mark>Publicar la rama mejora y configurar su seguimiento remoto si se realiza correctamente.</mark> |
| <mark>`git pull --ff-only`</mark> | <mark>Integrar únicamente si es posible avanzar sin divergencia.</mark> |
| `git show HEAD` | Mostrar información y cambios del último commit de la referencia actual. |
| <mark>`git remote -v`</mark> | <mark>Consultar remotos y sus URL.</mark> |
| <mark>`git config user.name "Autor"`</mark> | <mark>Configurar nombre de autor en el repositorio.</mark> |
| <mark>`git config user.email "autor@example.org"`</mark> | <mark>Configurar correo de autor, no credenciales.</mark> |
| <mark>`git blame archivo.txt`</mark> | <mark>Mostrar atribución de líneas a commits.</mark> |
| <mark>`git log --graph --oneline --all`</mark> | <mark>Mostrar historial resumido de referencias.</mark> |
| <mark>`git fetch --all`</mark> | <mark>Recuperar cambios de los remotos configurados según sus refspecs y opciones.</mark> |
| <mark>`git commit --amend`</mark> | <mark>Sustituir el último commit por otro.</mark> |

<mark>`git config --global` aplica configuración de usuario, no credenciales de autenticación remota.</mark>

### 6.4. Ramas e integración

| Comando | Función |
| --- | --- |
| <mark>`git branch`</mark> | <mark>Listar ramas locales.</mark> |
| <mark>`git branch mejora`</mark> | <mark>Crear una rama sin cambiar a ella.</mark> |
| <mark>`git branch -a`</mark> | <mark>Listar ramas locales y referencias de seguimiento remoto.</mark> |
| <mark>`git branch -d mejora`</mark> | <mark>Eliminar una rama local cuando Git considera que está integrada.</mark> |
| <mark>`git checkout -b mejora`</mark> | <mark>Alternativa clásica a switch -c.</mark> |
| <mark>`git switch -c mejora`</mark> | <mark>Crear una rama y cambiar a ella.</mark> |
| <mark>`git switch main`</mark> | <mark>Cambiar a la rama main.</mark> |
| <mark>`git merge mejora`</mark> | <mark>Integrar la rama mejora en la actual.</mark> |
| <mark>`git rebase main`</mark> | <mark>Reaplicar commits de la rama actual sobre main.</mark> |
| <mark>`git cherry-pick`</mark> | <mark>Aplicar cambios de commits seleccionados.</mark> |
| <mark>`git tag`</mark> | <mark>Gestionar etiquetas.</mark> |

<mark>Fast-forward mueve una referencia si su commit es antecesor del destino. Merge no fast-forward puede crear un commit con varios padres; `--no-ff` fuerza commit de integración aunque sea posible avanzar directamente.</mark> Rebase reaplica commits, normalmente creando nuevos identificadores; no reescribir historial compartido sin coordinación. `git rebase -i HEAD~3` permite editar, reordenar o combinar los últimos tres commits en un historial lineal adecuado.

![Comparación de merge no fast-forward con commit de unión M y rebase de D y E sobre C, que crea D prima y E prima.](../../recursos/imagenes/git-merge-rebase-historial.svg)

### 6.5. Recuperación y conflictos

| Comando | Efecto |
| --- | --- |
| <mark>`git restore`</mark> | <mark>Restaurar contenido del árbol de trabajo o del índice según opciones.</mark> |
| <mark>`git reset`</mark> | <mark>Cambiar el índice y, según modo, referencias o árbol de trabajo.</mark> |
| <mark>`git revert`</mark> | <mark>Crear un commit que invierte cambios de otro.</mark> |
| <mark>`git stash`</mark> | <mark>Guardar temporalmente cambios locales.</mark> |
| <mark>`git reflog`</mark> | <mark>Consultar movimientos de referencias registrados localmente.</mark> |
| <mark>`git bisect`</mark> | <mark>Localizar mediante búsqueda binaria un cambio asociado a un defecto.</mark> |

| Modo de reset | Referencia / índice / árbol de trabajo |
| --- | --- |
| <mark>soft</mark> | <mark>Actualiza referencia; conserva índice y árbol.</mark> |
| <mark>mixed (predeterminado)</mark> | <mark>Actualiza referencia e índice; conserva árbol.</mark> |
| <mark>hard</mark> | <mark>Actualiza los tres; puede destruir cambios locales.</mark> |

<mark>`git reset --soft HEAD~1` retrocede un commit (si existe padre) conservando índice y árbol. `git revert HEAD` crea un nuevo commit que invierte los cambios de un commit ordinario y conserva el historial previo.</mark> Para revertir un commit de fusión se indica con `-m` el número de su padre principal, empezando en 1. Git invierte la diferencia entre el commit de fusión y ese padre. Por ejemplo, `git revert -m 1 M` deshace el efecto de integrar otra rama en la rama que aporta el primer padre de M. En conflictos se resuelven las diferencias, se preparan los archivos y se completa o cancela la operación.

### 6.6. Estrategias y versionado

| Estrategia | Organización |
| --- | --- |
| <mark>Trunk-based development</mark> | <mark>Integración frecuente en una línea principal, con ramas breves cuando proceda.</mark> |
| <mark>GitHub Flow</mark> | <mark>Ramas de trabajo, revisión mediante pull request e integración en la principal.</mark> |
| <mark>Gitflow</mark> | <mark>Ramas main y develop, junto con ramas feature, release y hotfix.</mark> |

<mark>SemVer 2.0.0 (API pública declarada): MAJOR.MINOR.PATCH. MAJOR: incompatibilidad; MINOR: funcionalidad compatible; PATCH: corrección compatible. Admite prelanzamiento y metadatos de construcción; versión mayor cero indica desarrollo inicial, API no estable.</mark>

## 7. Plataformas de desarrollo colaborativo

### 7.1. Forjas, herramientas y colaboración

<mark>Una forja aloja repositorios y ofrece incidencias, revisión, automatización y permisos</mark>. <mark>Git es VCS; GitHub es plataforma</mark>. <mark>Jira, Redmine y MantisBT gestionan incidencias (no VCS)</mark>; <mark>Sourcetree y TortoiseSVN son clientes gráficos; EGit integra Git en Eclipse</mark>.

| Plataforma | Características |
| --- | --- |
| GitHub | Repositorios Git, Issues, pull requests, Actions y Releases. |
| GitLab | Repositorios Git, merge requests y CI/CD integrado. |
| Bitbucket | Repositorios Git, pull requests e integración con herramientas Atlassian. |
| Azure DevOps | Repos, Boards, Pipelines, Test Plans y Artifacts. |
| Gitea y Forgejo | Forjas Git que pueden instalarse en infraestructura propia. |
| SourceForge | Forja histórica de proyectos de software. |

| Concepto | Diferencia |
| --- | --- |
| <mark>Rama (branch)</mark> | <mark>Referencia a una línea de desarrollo dentro de un repositorio.</mark> |
| <mark>Fork</mark> | <mark>Repositorio independiente creado en una plataforma a partir de otro, con relación de procedencia.</mark> |
| <mark>Clon (clone)</mark> | <mark>Copia local de un repositorio mediante Git, normalmente con historial y remoto configurado.</mark> |
| <mark>Pull request (PR)</mark> | <mark>Propuesta de integración entre ramas, incluso de repositorios relacionados mediante fork.</mark> |

Issue registra necesidad, defecto o tarea; pull request (PR) o merge request (MR) propone integración y permite revisión y controles CI. Fork no es comando Git.

**Colaboración mediante fork**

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
    A["Repositorio original"] -->|Fork en GitHub| B["Fork del colaborador"]
    B -->|git clone| C["Repositorio local"]
    C -->|Crear rama y editar| D["Rama de trabajo local"]
    D -->|add y commit| E["Commits locales"]
    E -->|git push| B
    B -->|Pull request| A
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 7.2. Ejemplo de flujo colaborativo

En repositorio clonado con remoto origin y rama main:

```bash
git switch main
git pull --ff-only
git switch -c mejora
# Editar README.md.
git add README.md
git diff --cached
git commit -m "Mejorar documentación"
git push -u origin mejora
```

<mark>Se abre una PR desde mejora hacia main. En colaboración mediante fork, origin suele identificar el fork y upstream el original añadido mediante `git remote add upstream URL`; `git fetch upstream` recupera sus cambios.</mark> Las ramas protegidas pueden exigir revisiones y controles satisfactorios; la aprobación no sustituye las pruebas.

### 7.3. Automatización y publicación

`.github/workflows/pruebas.yml`:

```yaml
name: Pruebas
on: [push, pull_request]
permissions:
  contents: read
jobs:
  pruebas:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.12'
      - run: python -m unittest discover -s tests
```

El <mark>workflow ejecuta pruebas Python en push y pull request</mark>; requiere los casos de prueba en el directorio tests/. Las etiquetas de versiones mayores de acciones pueden cambiar; <mark>reproducibilidad estricta requiere fijar identificadores inmutables verificados</mark>. Los <mark>fallos devuelven estado de ejecución incorrecto</mark>.

<mark>Release identifica entrega y puede asociar etiquetas, notas y artefactos. CHANGELOG registra cambios; CONTRIBUTING.md documenta contribuciones y CODEOWNERS responsables de rutas y revisión.</mark> Revisar dependencias, proteger secretos y aplicar permisos mínimos. Heroku, Google App Engine y AWS Elastic Beanstalk son plataformas de despliegue; OpenShift se basa en Kubernetes. No equivalen a forjas.

## Fuentes normativas y oficiales

- [NIST SP 500-235 — Pruebas estructurales y complejidad ciclomática](https://doi.org/10.6028/NIST.SP.500-235).
- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [ISO: catálogo de estándares de ingeniería de software](https://www.iso.org/standards.html).
- [Diátaxis: marco de documentación técnica](https://diataxis.fr/).
- [GitHub: colaboración mediante forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks).
- [OMG: XML Metadata Interchange](https://www.omg.org/spec/XMI/).
- [Eclipse: OpenUP](https://www.eclipse.org/epf/).
- [OMG: Model Driven Architecture](https://www.omg.org/mda/).
- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html).
- [Apache Maven: documentación](https://maven.apache.org/guides/).
- [Mockito: modos de verificación](https://javadoc.io/static/org.mockito/mockito-core/5.2.0/org/mockito/verification/VerificationMode.html).
- [Postman: colecciones de peticiones HTTP](https://learning.postman.com/v11/docs/use/use-collections/manage-collections).
- [Gradle: documentación](https://docs.gradle.org/).
- [Microsoft: MSBuild](https://learn.microsoft.com/visualstudio/msbuild/msbuild).
- [Oracle: Javadoc](https://docs.oracle.com/en/java/javase/).
- [Doxygen: manual](https://www.doxygen.nl/manual/).
- [Sphinx: documentación](https://www.sphinx-doc.org/).
- [pytest: fixtures](https://docs.pytest.org/en/stable/how-to/fixtures.html).
- [Testcontainers: catálogo de módulos](https://testcontainers.com/modules/).
- [Docker: documentación de Compose](https://docs.docker.com/compose/).
- [OpenAPI Generator: documentación](https://openapi-generator.tech/).
- [MkDocs: documentación](https://www.mkdocs.org/).
- [Portal de Administración Electrónica](https://administracionelectronica.gob.es/).
- [Manifiesto para el desarrollo ágil de software](https://agilemanifesto.org/iso/es/manifesto.html).
- [Guía Scrum](https://scrumguides.org/).
- [The Kanban Guide](https://kanbanguides.org/).
- [Agile Alliance: Extreme Programming](https://agilealliance.org/glossary/xp/).
- [Jenkins: documentación](https://www.jenkins.io/doc/).
- [CMake: generadores](https://cmake.org/cmake/help/latest/manual/cmake-generators.7.html).
- [GitHub Actions: documentación](https://docs.github.com/actions).
- [GitLab CI/CD: documentación](https://docs.gitlab.com/ci/).
- [OpenGitOps: principios](https://opengitops.dev/).
- [ISTQB: Certified Tester Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level/).
- [Pact: documentación](https://docs.pact.io/).
- [PIT: pruebas de mutación](https://pitest.org/).
- [JaCoCo: documentación](https://www.jacoco.org/jacoco/).
- [Python: unittest](https://docs.python.org/3/library/unittest.html).
- [JUnit: documentación](https://junit.org/).
- [Selenium: documentación](https://www.selenium.dev/documentation/).
- [PMD: documentación](https://pmd.github.io/).
- [Checkstyle](https://checkstyle.org/).
- [SpotBugs](https://spotbugs.github.io/).
- [Apache JMeter: documentación](https://jmeter.apache.org/).
- [Git: documentación y Pro Git](https://git-scm.com/doc).
- [Apache Subversion](https://subversion.apache.org/).
- [Mercurial](https://www.mercurial-scm.org/).
- [Versionado semántico 2.0.0](https://semver.org/lang/es/).
- [GitHub: documentación](https://docs.github.com/).
- [GitLab: documentación](https://docs.gitlab.com/).
- [Atlassian: Bitbucket](https://support.atlassian.com/bitbucket-cloud/).
- [Microsoft: Azure DevOps](https://learn.microsoft.com/azure/devops/).
- [Gitea: documentación](https://docs.gitea.com/).
- [Forgejo: documentación](https://forgejo.org/docs/).
- [Git: git-revert y selección del padre principal](https://git-scm.com/docs/git-revert).
- [Git: git-init y opción --bare](https://git-scm.com/docs/git-init).
- [Eclipse EGit](https://eclipse.dev/egit/).
- [MantisBT: documentación](https://mantisbt.org/documentation.php).
- [Altova: UModel](https://www.altova.com/umodel).
- [Avocado — Documentación](https://avocado-framework.readthedocs.io/).
- [Git — Modelo de datos](https://git-scm.com/docs/gitdatamodel).
- [JUnit 5 — User Guide](https://junit.org/junit5/docs/current/user-guide/).
- [AWS: casos de uso de CodePipeline](https://docs.aws.amazon.com/es_es/codepipeline/latest/userguide/best-practices.html).
- [Department of Finance de Irlanda del Norte — Matriz RACI y técnicas de gestión de proyectos](https://www.finance-ni.gov.uk/articles/programme-and-project-management-tools-and-techniques).
