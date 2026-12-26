# Anexo explicativo de tests · III.9. Repositorios: estructura y actualización. Generación de código y documentación. Metodologías de desarrollo de aplicaciones: enfoques clásicos y ágiles. Modelos de integración continua: herramientas y aplicaciones. Pruebas. Programas para control de versiones. Plataformas de desarrollo colaborativo de software.

[Cuestionario y solucionario](../bloque-03-tema-09.md)

## Pregunta 1 · C

OpenUP es una variante ligera del proceso unificado desarrollada en el proyecto Eclipse Process Framework. Conserva el trabajo iterativo y ajusta prácticas y artefactos a equipos pequeños. [Eclipse Process Framework, OpenUP](https://www.eclipse.org/lists/epf-dev/msg01383.html) · [Bloque III, tema 9, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#32-proceso-unificado).

## Pregunta 2 · C

Implantación y Aceptación del Sistema (IAS) comprende instalar el sistema, ejecutar las comprobaciones de implantación y realizar las actividades de aceptación previstas. [PAe, MÉTRICA v3](https://administracionelectronica.gob.es/documentacion/metodologias-guias/pae-metrica-v3) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 3 · A

El Manifiesto Ágil enuncia cuatro valores. Sus doce principios complementarios describen prácticas como la entrega frecuente, la cooperación y la mejora continua. [Manifiesto para el Desarrollo Ágil de Software](https://agilemanifesto.org/iso/es/manifesto.html) · [Bloque III, tema 9, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-09.md#34-desarrollo-ágil).

## Pregunta 4 · A

Gitflow distingue ramas permanentes como `main` y `develop` y ramas de trabajo para funcionalidades, versiones y correcciones urgentes. Las ramas temporales se integran según el propósito de cada cambio. [Atlassian, Gitflow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow) · [Bloque III, tema 9, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#66-estrategias-y-versionado).

## Pregunta 5 · C

JAD (Joint Application Design) reúne a usuarios y técnicos en sesiones de trabajo para acordar requisitos y definir el sistema de forma conjunta. [MÉTRICA v3, técnicas](https://administracionelectronica.gob.es/content/dam/pae/pae-home/documentos/documentacion/metodologias-y-guias/metricav3/METRICA_V3_Tecnicas.pdf) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 6 · B

Diseño del Sistema de Información (DSI) transforma el análisis en una arquitectura y un diseño detallado. Esos resultados orientan la posterior construcción y las pruebas. [MÉTRICA v3, Diseño del Sistema de Información](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3A7f366cd1-6759-42d9-9e0b-31edce0256d9/METRICA_V3_Diseno_del_Sistema_de_Informacion.pdf) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 7 · A

GitLab CI/CD utiliza normalmente `.gitlab-ci.yml` en la raíz del repositorio. Allí se declaran los trabajos, etapas y condiciones que forman el pipeline. [GitLab, referencia de .gitlab-ci.yml](https://docs.gitlab.com/ci/yaml/) · [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue) · [Bloque III, tema 9, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#73-automatización-y-publicación).

## Pregunta 8 · A

Un fork crea un repositorio propio en la plataforma colaborativa manteniendo el vínculo con el repositorio de origen. Se puede trabajar en él y proponer la integración de cambios de vuelta al original. [GitHub, trabajo con forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks) · [Bloque III, tema 9, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#71-forjas-herramientas-y-colaboración) · [Bloque III, tema 9, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#72-ejemplo-de-flujo-colaborativo).

## Pregunta 9 · D

La gestión de configuración identifica los elementos que se controlan, mantiene sus versiones y registra cambios. MÉTRICA v3 la aplica como interfaz transversal. [MÉTRICA v3, gestión de configuración](https://administracionelectronica.gob.es/content/dam/pae/pae-home/documentos/documentacion/metodologias-y-guias/metricav3/METRICA_V3_Gestion_de_Configuracion.pdf) · [Bloque III, tema 9, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#12-gestión-de-configuración) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 10 · A

`git revert` genera normalmente un commit que aplica el efecto inverso de otro commit. El cambio original sigue registrado en el historial compartido. [Git, git revert](https://git-scm.com/docs/git-revert) · [Bloque III, tema 9, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#65-recuperación-y-conflictos).

## Pregunta 11 · C

Feature-Driven Development (FDD) organiza el trabajo a partir de una lista de funcionalidades. La planificación, el diseño y la construcción avanzan por funcionalidad. [Feature-Driven Development, procesos](https://www.featuredrivendevelopment.com/files/fddprocessesA4.pdf) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 12 · C

MantisBT permite registrar, asignar y seguir defectos mediante incidencias. Complementa el repositorio que conserva las versiones del código. [MantisBT, documentación](https://www.mantisbt.org/documentation.php) · [Bloque III, tema 9, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#71-forjas-herramientas-y-colaboración).

## Pregunta 13 · B

El oráculo de prueba proporciona el resultado esperado contra el que se compara el obtenido. Puede proceder de una regla de negocio, una especificación o una referencia comprobada. [ISTQB, glosario de pruebas](https://glossary.istqb.org/) · [Bloque III, tema 9, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#51-fundamentos-y-principios).

## Pregunta 14 · D

`package.json` declara metadatos de un proyecto npm, sus dependencias y los scripts que se pueden invocar. El archivo de bloqueo guarda por separado la resolución exacta de versiones. [npm, package.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-json/) · [Bloque III, tema 9, § 1.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#11-tipos-y-organización).

## Pregunta 15 · A

El Manifiesto para el Desarrollo Ágil de Software se publicó en 2001. Reúne cuatro preferencias de trabajo y sus doce principios complementarios. [Manifiesto para el Desarrollo Ágil de Software](https://agilemanifesto.org/iso/es/manifesto.html) · [Bloque III, tema 9, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-09.md#34-desarrollo-ágil).

## Pregunta 16 · D

Un despliegue canary empieza dirigiendo solo una parte del tráfico a la versión nueva. Se observan sus indicadores antes de aumentar la exposición o revertir la asignación. [Martin Fowler, Canary Release](https://martinfowler.com/bliki/CanaryRelease.html) · [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue).

## Pregunta 17 · D

La prueba de confirmación repite el caso que evidenció el defecto para verificar que la corrección funciona. Su foco es el defecto concreto que se ha corregido. [ISTQB, Certified Tester Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level/) · [Bloque III, tema 9, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#52-niveles-y-tipos).

## Pregunta 18 · D

Una flaky test presenta resultados inconsistentes con el mismo código y entradas relevantes. Las esperas temporales o el estado compartido son causas que pueden hacer fallar la prueba de forma intermitente. [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas).

## Pregunta 19 · D

Controlar el WIP impide iniciar más trabajo cuando hay tantos elementos en curso como admite la política del flujo. El equipo libera capacidad completando lo que ya ha empezado. [Guía Kanban](https://kanbanguides.org/es-es/the-kanban-guide/2020.12/) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 20 · B

Análisis del Sistema de Información (ASI) identifica requisitos y produce el modelo de análisis sobre el que se apoyará el diseño. [PAe, MÉTRICA v3](https://administracionelectronica.gob.es/documentacion/metodologias-guias/pae-metrica-v3) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 21 · A

ANTLR genera analizadores a partir de una gramática. Puede producir el analizador léxico que reconoce tokens y el sintáctico que reconoce su estructura. [Proyecto ANTLR](https://www.antlr.org/) · [Bloque III, tema 9, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#21-generación-ingeniería-y-herramientas-case).

## Pregunta 22 · B

Un burnup muestra el trabajo acumulado que se ha completado y el alcance total. Al separar las dos magnitudes, permite distinguir avance y cambios de alcance. [Bloque III, tema 9, § 3.7](../../bloque-03-desarrollo-de-sistemas/tema-09.md#37-planificación-ágil).

## Pregunta 23 · A

La Guía Scrum 2020 define el Sprint como un evento de duración fija de un mes o menos. La duración puede ser menor para obtener retroalimentación más frecuente. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 24 · D

Mockito crea dobles de objetos Java y permite verificar interacciones. `verify` se puede combinar con un modo de verificación para comprobar el número de invocaciones. [Mockito, modos de verificación](https://javadoc.io/static/org.mockito/mockito-core/5.2.0/org/mockito/verification/VerificationMode.html) · [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 25 · B

En TDD, red es el fallo inicial de la prueba, green es el cambio mínimo que la hace pasar y refactor es la mejora del diseño mientras se mantienen las pruebas en verde. [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas).

## Pregunta 26 · C

Un objeto `tree` representa un nivel de directorio. Registra el nombre, modo y referencia de cada entrada, que puede apuntar a un blob, un árbol subordinado u otro tipo admitido. [Git, modelo de datos](https://git-scm.com/docs/gitdatamodel) · [Bloque III, tema 9, § 1.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#11-tipos-y-organización) · [Bloque III, tema 9, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#61-modelos-y-git).

## Pregunta 27 · C

El modelo en V vincula etapas de especificación y diseño con niveles de prueba que verifican sus resultados. Hace visible esa correspondencia ya en la planificación. [Bloque III, tema 9, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#31-ciclo-de-vida-y-modelos-clásicos) · [Bloque III, tema 9, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#52-niveles-y-tipos).

## Pregunta 28 · B

JaCoCo mide qué instrucciones y ramas de aplicaciones Java se ejecutan durante las pruebas. Sus informes muestran la cobertura registrada. [JaCoCo, contadores de cobertura](https://www.jacoco.org/jacoco/trunk/doc/counters.html) · [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 29 · B

Según la Guía Scrum 2020, la Sprint Review dura como máximo cuatro horas en un Sprint de un mes. Para Sprints más cortos, el evento suele durar menos. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 30 · D

El cycle time mide el intervalo entre el inicio y la finalización de un elemento. En el enunciado, los límites del intervalo son el inicio del lunes y la finalización del jueves. [Guía Kanban](https://kanbanguides.org/es-es/the-kanban-guide/2020.12/) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 31 · C

Upper CASE agrupa herramientas de apoyo a las fases iniciales, como planificación, análisis y diseño. Su foco es la definición y el modelado del sistema. [Bloque III, tema 9, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#21-generación-ingeniería-y-herramientas-case).

## Pregunta 32 · A

Pact permite que un consumidor exprese las interacciones que espera de un servicio. Las pruebas del proveedor comprueban que su implementación sigue satisfaciendo ese contrato. [Pact, pruebas de contrato](https://docs.pact.io/) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 33 · A

Nexus Repository hospeda y distribuye artefactos y paquetes. Puede gestionar en un mismo producto varios formatos de repositorio, como Maven o npm. [Sonatype, Nexus Repository](https://help.sonatype.com/en/sonatype-nexus-repository.html) · [Bloque III, tema 9, § 1.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#11-tipos-y-organización).

## Pregunta 34 · A

Un mock se utiliza para verificar las interacciones esperadas con una dependencia. En el ejemplo permite comprobar si se produjo la llamada prevista y con qué argumentos. [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas).

## Pregunta 35 · B

Blue-green mantiene dos entornos y prepara la versión nueva en el que aún no sirve tráfico. Cuando se valida, el tráfico pasa al nuevo y el anterior queda disponible para una posible vuelta atrás. [Martin Fowler, Blue-Green Deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html) · [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue).

## Pregunta 36 · A

La Guía Scrum 2020 recoge compromiso, foco, apertura, respeto y coraje. Estos valores orientan la actuación del Scrum Team. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 37 · A

Una línea base es una configuración revisada y aprobada que sirve de referencia. Los cambios posteriores pueden compararse con ella y tramitarse bajo control de configuración. [MÉTRICA v3, gestión de configuración](https://administracionelectronica.gob.es/content/dam/pae/pae-home/documentos/documentacion/metodologias-y-guias/metricav3/METRICA_V3_Gestion_de_Configuracion.pdf) · [Bloque III, tema 9, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#12-gestión-de-configuración).

## Pregunta 38 · B

MÉTRICA v3 agrupa su trabajo en planificación, desarrollo y mantenimiento de sistemas de información. Dentro del desarrollo se distinguen procesos desde la viabilidad hasta la implantación. [PAe, MÉTRICA v3](https://administracionelectronica.gob.es/documentacion/metodologias-guias/pae-metrica-v3) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 39 · D

DocFX construye sitios de documentación técnica a partir de contenido descriptivo y referencias de API. Admite generar documentación a partir del código .NET. [DocFX, documentación](https://dotnet.github.io/docfx/) · [Bloque III, tema 9, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#23-documentación).

## Pregunta 40 · B

PIT modifica de manera controlada el código Java para generar mutantes. Después ejecuta las pruebas para comprobar si detectan las diferencias introducidas. [PIT, pruebas de mutación](https://pitest.org/) · [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 41 · A

Soak testing mantiene el sistema bajo carga durante un periodo prolongado. Permite observar degradaciones que solo aparecen con el tiempo, como el consumo creciente de recursos. [Bloque III, tema 9, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-09.md#54-pruebas-no-funcionales).

## Pregunta 42 · B

SSADM significa Structured Systems Analysis and Design Method. Organiza el análisis y el diseño de sistemas mediante técnicas de modelado estructurado. [Bloque III, tema 9, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#31-ciclo-de-vida-y-modelos-clásicos).

## Pregunta 43 · C

Javadoc analiza declaraciones de Java y sus comentarios de documentación. Puede generar una referencia HTML navegable de clases, métodos y otros elementos. [JDK, herramienta javadoc](https://docs.oracle.com/en/java/javase/17/docs/specs/man/javadoc.html) · [Bloque III, tema 9, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#23-documentación).

## Pregunta 44 · A

Una feature flag controla si una capacidad ya desplegada está activa para sus usuarios previstos. Cambiar su estado permite separar el despliegue del código de la activación funcional. [Martin Fowler, Feature Toggles](https://martinfowler.com/articles/feature-toggles.html) · [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue).

## Pregunta 45 · B

`git diff --cached` compara el índice con `HEAD` de forma predeterminada. `git diff` compara el árbol de trabajo con el índice, mientras que `git diff HEAD` compara el árbol de trabajo con `HEAD`. [Git, documentación de git diff](https://git-scm.com/docs/git-diff) · [Bloque III, tema 9, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#63-comandos-principales).

## Pregunta 46 · D

Apache JMeter genera carga al ejecutar peticiones desde usuarios virtuales. Recoge métricas de respuesta y resultados para evaluar el comportamiento bajo concurrencia. [Apache JMeter](https://jmeter.apache.org/) · [Bloque III, tema 9, § 5.4](../../bloque-03-desarrollo-de-sistemas/tema-09.md#54-pruebas-no-funcionales) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 47 · B

`assertThrows()` en JUnit Jupiter acepta una excepción del tipo esperado o de un subtipo. `assertThrowsExactly()` comprueba la coincidencia del tipo exacto. [JUnit 5, guía de usuario](https://junit.org/junit5/docs/current/user-guide/) · [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 48 · C

El Sprint Goal es el compromiso del Sprint Backlog. Da un objetivo común al trabajo seleccionado y al plan para llevarlo a cabo. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 49 · B

Apache Subversion (SVN) conserva el historial en un repositorio central. Las copias de trabajo recuperan y confirman cambios respecto a ese repositorio. [Apache Subversion](https://subversion.apache.org/) · [Bloque III, tema 9, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#61-modelos-y-git).

## Pregunta 50 · B

La autoridad para cancelar un Sprint corresponde al Product Owner. La Guía Scrum indica que puede cancelarse cuando el Sprint Goal queda obsoleto. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 51 · A

Work item age mide cuánto tiempo ha pasado desde que comenzó un elemento que sigue en curso. El final del intervalo es el momento de la observación. [Guía Kanban](https://kanbanguides.org/es-es/the-kanban-guide/2020.12/) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 52 · A

Docs as code aplica a la documentación los mecanismos de control de versiones, revisión de cambios y construcción automatizada que se usan para el código. [Bloque III, tema 9, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#23-documentación) · [Bloque III, tema 9, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#73-automatización-y-publicación).

## Pregunta 53 · B

El Scrum Team reúne las responsabilidades de Product Owner, Scrum Master y Developers. La Guía Scrum 2020 las define dentro de un único equipo. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 54 · C

La Definition of Done es el compromiso del Increment. Describe las condiciones de calidad que debe cumplir el trabajo para formar parte de un incremento utilizable. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 55 · C

Checkstyle analiza código fuente Java y comprueba reglas de estilo configurable, como convenciones de nombres y organización de las declaraciones. [Proyecto Checkstyle](https://checkstyle.org/) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 56 · D

Un quality gate decide si un cambio puede avanzar según condiciones medibles de calidad. Si el resultado queda por debajo de un umbral exigido, el pipeline puede bloquear su promoción. [Bloque III, tema 9, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#41-cicd-y-pipelines) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 57 · C

Gherkin expresa el contexto, la acción y el resultado esperado de un escenario mediante `Given`, `When` y `Then`. Cucumber puede vincular esos pasos con código que ejecuta la prueba. [Cucumber, referencia de Gherkin](https://cucumber.io/docs/gherkin/reference/) · [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas).

## Pregunta 58 · A

SpotBugs es el proyecto que continuó FindBugs. Analiza bytecode de Java para detectar patrones asociados a posibles defectos. [Proyecto SpotBugs](https://spotbugs.github.io/) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 59 · B

Transparencia, inspección y adaptación son los tres pilares del empirismo en Scrum. Se hace visible el trabajo, se observan los resultados y se modifica el plan o el proceso cuando hace falta. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 60 · A

Barry Boehm propuso el modelo en espiral. En cada vuelta se determinan objetivos y alternativas y se aborda el riesgo antes de comprometer el siguiente trabajo. [Barry Boehm, modelo en espiral](https://doi.org/10.1109/2.59) · [Bloque III, tema 9, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#31-ciclo-de-vida-y-modelos-clásicos).

## Pregunta 61 · C

Azure DevOps agrupa servicios de Microsoft para repositorios, seguimiento del trabajo, pipelines, pruebas y artefactos. En el enunciado se enumeran esos servicios integrados. [Microsoft Learn, Azure DevOps](https://learn.microsoft.com/en-us/azure/devops/user-guide/what-is-azure-devops) · [Bloque III, tema 9, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#71-forjas-herramientas-y-colaboración).

## Pregunta 62 · C

`git cherry-pick` aplica el cambio introducido por un commit seleccionado sobre la rama actual. En el uso habitual registra un commit nuevo con ese cambio. [Git, git cherry-pick](https://git-scm.com/docs/git-cherry-pick) · [Bloque III, tema 9, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#63-comandos-principales) · [Bloque III, tema 9, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-09.md#64-ramas-e-integración).

## Pregunta 63 · B

Altova UModel es una herramienta comercial de modelado UML. En los lenguajes compatibles puede generar código a partir del modelo o reconstruir un modelo desde el código existente. [Altova, UModel](https://www.altova.com/umodel) · [Bloque III, tema 9, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#21-generación-ingeniería-y-herramientas-case).

## Pregunta 64 · A

Throughput cuenta los elementos terminados por unidad de tiempo. En el ejemplo se mide cuántos elementos se completan cada semana. [Guía Kanban](https://kanbanguides.org/es-es/the-kanban-guide/2020.12/) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 65 · C

El Estudio de Viabilidad del Sistema (EVS) examina alternativas y sus restricciones para determinar si el proyecto es viable. Sus resultados orientan la selección de una solución. [PAe, MÉTRICA v3](https://administracionelectronica.gob.es/documentacion/metodologias-guias/pae-metrica-v3) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 66 · B

Extreme Programming reúne prácticas técnicas como programación por parejas, propiedad colectiva, pruebas primero y diseño simple. Busca ciclos cortos de retroalimentación sobre el código. [Agile Alliance, Extreme Programming](https://agilealliance.org/glossary/xp/) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 67 · C

La integración continua exige incorporar cambios frecuentes a una base compartida y comprobar cada integración con construcciones y pruebas automatizadas. Así, los problemas se detectan cerca del momento en que se introducen. [Bloque III, tema 9, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#41-cicd-y-pipelines).

## Pregunta 68 · C

Argo CD es una herramienta declarativa de entrega continua para Kubernetes. Compara el estado desplegado con el estado deseado declarado en Git y permite sincronizarlos. [Argo CD, documentación](https://argo-cd.readthedocs.io/en/stable/) · [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue).

## Pregunta 69 · A

`CODEOWNERS` asocia patrones de rutas con sus responsables. GitHub utiliza esas asignaciones para solicitar automáticamente su revisión cuando una solicitud de cambios afecta a las rutas correspondientes. [GitHub, propietarios de código](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners) · [Bloque III, tema 9, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#73-automatización-y-publicación).

## Pregunta 70 · B

`Jenkinsfile` describe un pipeline de Jenkins como código. Puede versionarse en el repositorio con las etapas y acciones que deben ejecutarse. [Jenkins, uso de Jenkinsfile](https://www.jenkins.io/doc/book/pipeline/jenkinsfile/) · [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue).

## Pregunta 71 · B

Un `blob` almacena el contenido de un archivo. Su nombre y su relación con el directorio quedan registrados en el objeto `tree` correspondiente. [Git, modelo de datos](https://git-scm.com/docs/gitdatamodel) · [Bloque III, tema 9, § 1.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#11-tipos-y-organización) · [Bloque III, tema 9, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#61-modelos-y-git).

## Pregunta 72 · A

DSDM corresponde a Dynamic Systems Development Method. Promueve el desarrollo iterativo, las entregas frecuentes y la colaboración con representantes del negocio. [Agile Business Consortium, DSDM](https://www.agilebusiness.org/dsdm-project-framework.html) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 73 · C

El modelo en cascada planifica el desarrollo mediante fases principalmente secuenciales. Los resultados de una fase sirven como entrada para la siguiente. [Bloque III, tema 9, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#31-ciclo-de-vida-y-modelos-clásicos).

## Pregunta 74 · B

La Daily Scrum es un evento de 15 minutos para que los Developers inspeccionen su avance hacia el Sprint Goal y adapten el plan de trabajo. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 75 · C

`git fetch` descarga los objetos y actualiza las referencias locales de seguimiento que correspondan a la configuración del remoto. La integración con la rama actual es una operación posterior. [Git, git fetch](https://git-scm.com/docs/git-fetch) · [Bloque III, tema 9, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#63-comandos-principales).

## Pregunta 76 · D

Refactorizar consiste en mejorar la estructura interna del código conservando su comportamiento observable. Las pruebas ayudan a comprobar que esa reestructuración no altera sus resultados. [Martin Fowler, refactorización](https://refactoring.com/) · [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques) · [Bloque III, tema 9, § 5.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#55-automatización-y-desarrollo-guiado-por-pruebas).

## Pregunta 77 · B

La partición de equivalencia agrupa entradas que se espera que reciban el mismo tratamiento. Se eligen valores representativos de cada partición válida o no válida para probar el comportamiento. [ISTQB, Certified Tester Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level/) · [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).

## Pregunta 78 · A

La fase de elaboración de RUP estabiliza la arquitectura y aborda los riesgos principales. Con ello prepara la base sobre la que se construirá la mayor parte del sistema. [Bloque III, tema 9, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#32-proceso-unificado).

## Pregunta 79 · C

La regresión comprueba si un cambio ha perjudicado funciones que ya existían. Volver a ejecutar sus pruebas permite buscar efectos secundarios ajenos al cálculo modificado. [ISTQB, Certified Tester Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level/) · [Bloque III, tema 9, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#52-niveles-y-tipos).

## Pregunta 80 · B

La entrega continua mantiene cambios validados y listos para publicar cuando se decida. En el despliegue continuo, los cambios que superan los controles pasan automáticamente a producción. [Bloque III, tema 9, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#41-cicd-y-pipelines).

## Pregunta 81 · A

Maven lee el POM, que declara la identidad, las dependencias y la configuración de construcción de un proyecto. La declaración habitual se guarda en `pom.xml`. [Apache Maven, POM](https://maven.apache.org/pom.html) · [Bloque III, tema 9, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#22-construcción-y-dependencias).

## Pregunta 82 · B

En los roles clásicos de Extreme Programming, el Tracker sigue estimaciones y progreso. Compara las previsiones con lo observado para que el equipo pueda mejorar sus estimaciones. [Bloque III, tema 9, § 3.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#36-kanban-xp-y-otros-enfoques).

## Pregunta 83 · D

GitHub Actions reconoce los archivos YAML de workflows guardados en `.github/workflows/` dentro del repositorio. Cada archivo define los eventos y trabajos de un flujo. [GitHub Actions, sintaxis de workflows](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions) · [Bloque III, tema 9, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#42-herramientas-y-despliegue) · [Bloque III, tema 9, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#73-automatización-y-publicación).

## Pregunta 84 · B

RUP recorre inicio, elaboración, construcción y transición, en ese orden. Una fase puede contener varias iteraciones antes de pasar a la siguiente. [Bloque III, tema 9, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#32-proceso-unificado).

## Pregunta 85 · D

EGit integra Git en Eclipse. Ofrece desde el IDE operaciones de repositorio, confirmación de cambios, ramas y sincronización con remotos. [Eclipse, EGit](https://eclipse.dev/egit/) · [Bloque III, tema 9, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#61-modelos-y-git) · [Bloque III, tema 9, § 7.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#71-forjas-herramientas-y-colaboración).

## Pregunta 86 · A

`git init --bare` crea un repositorio que conserva los objetos y referencias de Git pero carece de árbol de trabajo. Es adecuado cuando se necesita alojar el historial sin editar archivos en ese directorio. [Git, git init](https://git-scm.com/docs/git-init) · [Bloque III, tema 9, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#61-modelos-y-git) · [Bloque III, tema 9, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#63-comandos-principales).

## Pregunta 87 · A

SemVer 2.0.0 aumenta MINOR cuando añade funcionalidad compatible hacia atrás a una API pública estable. PATCH se reinicia a cero al aumentar MINOR. [Versionado semántico 2.0.0](https://semver.org/lang/es/) · [Bloque III, tema 9, § 6.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#66-estrategias-y-versionado).

## Pregunta 88 · D

ISO/IEC/IEEE 12207 establece un marco común de procesos del ciclo de vida del software. Sirve para describir actividades de adquisición, desarrollo, operación, mantenimiento y retirada, entre otras. [ISO/IEC/IEEE 12207, ciclo de vida del software](https://www.iso.org/standard/90219.html) · [Bloque III, tema 9, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#31-ciclo-de-vida-y-modelos-clásicos).

## Pregunta 89 · C

Linus Torvalds inició Git en 2005 para cubrir las necesidades de control de versiones del desarrollo del kernel Linux. [Pro Git, historia de Git](https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git) · [Bloque III, tema 9, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#61-modelos-y-git).

## Pregunta 90 · D

Las tablas de decisión cruzan combinaciones de condiciones con las acciones esperadas. Cada regla permite seleccionar casos de prueba para comprobar una situación de negocio. [ISTQB, Certified Tester Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level/) · [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).

## Pregunta 91 · B

Diátaxis distingue tutoriales, guías prácticas, referencia y explicaciones. Responden respectivamente a necesidades de aprendizaje, ejecución de tareas, consulta y comprensión. [Diátaxis, marco de documentación](https://diataxis.fr/) · [Bloque III, tema 9, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#23-documentación).

## Pregunta 92 · D

El Product Owner responde de maximizar el valor del producto y de gestionar eficazmente el Product Backlog. Puede delegar trabajos concretos, pero conserva la responsabilidad. [Guía Scrum 2020](https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf) · [Bloque III, tema 9, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#35-scrum).

## Pregunta 93 · B

Object-Oriented Software Engineering (OOSE), asociado a Ivar Jacobson, usa casos de uso para capturar cómo interactúan los actores con el sistema. Esa perspectiva orienta su análisis y diseño. [OMG, orígenes de UML y OOSE](https://www.omg.org/uml/why-uml-is-important.htm) · [Bloque III, tema 9, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#31-ciclo-de-vida-y-modelos-clásicos).

## Pregunta 94 · C

La ingeniería inversa parte de un sistema implementado para obtener información sobre su estructura o diseño. Puede reconstruir un modelo que ayude a comprender el software existente. [Bloque III, tema 9, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#21-generación-ingeniería-y-herramientas-case).

## Pregunta 95 · B

La cobertura de ramas divide las ramas del flujo de control ejercitadas entre el total considerado. Permite comprobar si las pruebas han recorrido las distintas alternativas de ejecución. [ISTQB, Certified Tester Foundation Level](https://www.istqb.org/certifications/certified-tester-foundation-level/) · [Bloque III, tema 9, § 5.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#53-técnicas-de-prueba).

## Pregunta 96 · C

Avocado es un marco de automatización que organiza, ejecuta y registra pruebas. Se utiliza especialmente para validar sistemas e infraestructura. [Avocado, documentación](https://avocado-framework.readthedocs.io/) · [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 97 · A

MSBuild lee archivos de proyecto que declaran propiedades, tareas y objetivos. Con ellos organiza la compilación, el empaquetado y otras operaciones de construcción de proyectos .NET. [Microsoft Learn, MSBuild](https://learn.microsoft.com/visualstudio/msbuild/msbuild) · [Bloque III, tema 9, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#22-construcción-y-dependencias).

## Pregunta 98 · B

En la Construcción del Sistema de Información, MÉTRICA v3 atribuye al Equipo de Proyecto la tarea CSI 6.1, dedicada a elaborar los manuales de usuario. [MÉTRICA v3, tarea CSI 6.1](https://administracionelectronica.gob.es/content/dam/pae/pae-home/documentos/documentacion/metodologias-y-guias/metricav3/METRICA_V3_Construccion_del_Sistema_de_Informacion.pdf#page=15) · [Bloque III, tema 9, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#33-métrica-versión-3).

## Pregunta 99 · B

XMI es el estándar de OMG que serializa modelos y metadatos basados en MOF. Permite que herramientas compatibles intercambien esa representación. [OMG, XML Metadata Interchange](https://www.omg.org/spec/XMI/) · [Bloque III, tema 9, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#21-generación-ingeniería-y-herramientas-case).

## Pregunta 100 · B

Un lockfile registra el resultado exacto de resolver las dependencias, incluidas las transitivas cuando el gestor las recoge. Las construcciones posteriores pueden instalar la misma resolución. [npm, package-lock.json](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/) · [Bloque III, tema 9, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#22-construcción-y-dependencias) · [Bloque III, tema 9, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-09.md#41-cicd-y-pipelines).

## Pregunta 101 · C

Las pruebas de rendimiento comprueban tiempos de respuesta y comportamiento bajo condiciones de carga. [Bloque III, tema 9, § 5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#5-pruebas-de-software) · [INAP · 2021-11-06 · pregunta 55](../../examenes/tai-l-2021.json).

## Pregunta 102 · D

Un commit registra una instantánea del estado preparado y sus metadatos en el historial Git. [Bloque III, tema 9, § 6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#6-programas-para-control-de-versiones) · [INAP · 2021-11-06 · pregunta 56](../../examenes/tai-l-2021.json).

## Pregunta 103 · C

Apache JMeter genera carga y permite medir rendimiento y concurrencia; no es un control de versiones. [Bloque III, tema 9, § 5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#5-pruebas-de-software) · [INAP · 2021-11-06 · pregunta 57](../../examenes/tai-l-2021.json).

## Pregunta 104 · D

El equipo de proyecto participa en la elaboración de manuales de usuario durante la construcción del sistema. [Bloque III, tema 9, § 2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#2-generación-de-código-y-documentación) · [INAP · 2023-09-17 · pregunta 59](../../examenes/tai-l-2023.json).

## Pregunta 105 · A

JMeter sirve para pruebas de carga, no para el control de versiones; Git y Subversion sí. [Bloque III, tema 9, § 6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#6-programas-para-control-de-versiones) · [INAP · 2023-09-17 · pregunta 60](../../examenes/tai-l-2023.json).

## Pregunta 106 · B

GitHub y GitLab alojan repositorios Git; Subversion es un sistema centralizado de control de versiones. [Bloque III, tema 9, § 6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#6-programas-para-control-de-versiones) · [INAP · 2024-12-14 · pregunta 53](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · B

Las pruebas de integración verifican el ensamblaje e interacción entre componentes, no únicamente cada unidad. [Bloque III, tema 9, § 5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#5-pruebas-de-software) · [INAP · 2024-12-14 · pregunta 54](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · D

OneTrust se orienta a privacidad y cumplimiento; las otras herramientas se usan para pruebas de software. [Bloque III, tema 9, § 5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#5-pruebas-de-software) · [INAP · 2026-05-23 · pregunta 56](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · B

Una pull request propone integrar cambios de una rama en otra, facilitando revisión y comprobaciones previas. [Bloque III, tema 9, § 7](../../bloque-03-desarrollo-de-sistemas/tema-09.md#7-plataformas-de-desarrollo-colaborativo) · [INAP · 2026-05-23 · pregunta 57](../../examenes/tai-l-2026-a.json).

## Pregunta 110 · A

Regresión verifica que cambios nuevos no deterioran funcionalidades previamente correctas. [Bloque III, tema 9, § 5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#5-pruebas-de-software) · [INAP · 2026-05-23 · pregunta 58](../../examenes/tai-l-2026-a.json).

## Pregunta 111 · C

RACI identifica a quien ejecuta (Responsible), responde por el resultado (Accountable), es consultado (Consulted) y es informado (Informed). [Bloque III, tema 9, § 3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#3-metodologías-de-desarrollo) · [Fuente oficial](https://www.finance-ni.gov.uk/articles/programme-and-project-management-tools-and-techniques) · [INAP · 2026-07-24 · pregunta 51](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 112 · B

Staged significa que los cambios están en el área de preparación (index) y se incluirán en el siguiente commit. [Bloque III, tema 9, § 6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#6-programas-para-control-de-versiones) · [INAP · 2026-07-24 · pregunta 55](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 113 · C

git commit registra una instantánea del contenido preparado en el repositorio local. [Bloque III, tema 9, § 6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#6-programas-para-control-de-versiones) · [INAP · 2026-07-24 · pregunta 56](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 114 · C

El Scrum Team está formado por Product Owner, Scrum Master y Developers; el Scrum Master facilita la efectividad del equipo. [Bloque III, tema 9, § 3](../../bloque-03-desarrollo-de-sistemas/tema-09.md#3-metodologías-de-desarrollo) · [INAP · 2026-07-24 · pregunta 57](../../examenes/tai-l-2026-extraordinario.json).
