# Test III.9. Repositorios: estructura y actualización. Generación de código y documentación. Metodologías de desarrollo de aplicaciones: enfoques clásicos y ágiles. Modelos de integración continua: herramientas y aplicaciones. Pruebas. Programas para control de versiones. Plataformas de desarrollo colaborativo de software.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** ¿Qué variante ligera del proceso unificado está vinculada al proyecto Eclipse Process Framework?

- a) OpenUP.
- b) OpenJDK.
- c) OpenAPI.
- d) OpenGitOps.

**2.** Un sistema ya construido se instala en el entorno de producción y se realizan las actividades para que sea aceptado. Indique el proceso de MÉTRICA v3 al que corresponde ese trabajo.

- a) IAS.
- b) CSI exclusivamente.
- c) DSI.
- d) MSI.

**3.** ¿Cuántos valores y principios recoge el Manifiesto Ágil?

- a) Tres valores y cinco principios.
- b) Cinco valores y tres principios.
- c) Cuatro valores y doce principios.
- d) Doce valores y cuatro principios.

**4.** El equipo mantiene las ramas `main` y `develop` y utiliza ramas `feature`, `release` y `hotfix`. Seleccione la estrategia que emplea tradicionalmente esa organización.

- a) GitHub Flow.
- b) Forking workflow exclusivamente.
- c) Gitflow.
- d) Trunk-based development.

**5.** ¿Qué técnica de MÉTRICA v3 facilita la definición conjunta del sistema mediante sesiones de usuarios y técnicos?

- a) TDD.
- b) JRP exclusivamente.
- c) BPMN.
- d) JAD.

**6.** ¿Qué proceso de MÉTRICA v3 define la arquitectura y el diseño detallado del sistema?

- a) EVS.
- b) MSI.
- c) IAS.
- d) DSI.

**7.** Un proyecto en GitLab debe declarar el pipeline de integración continua en un archivo del repositorio. Señale el nombre habitual del archivo.

- a) `Jenkinsfile`
- b) `.gitlab-ci.yml`
- c) `package-lock.json`
- d) `azure-pipelines.json`

**8.** En una forja se crea un repositorio propio derivado de otro, separado del original pero vinculado a su procedencia. Identifique el término que designa esa operación.

- a) Commit.
- b) Branch.
- c) Fork.
- d) Clone local.

**9.** Durante todo el ciclo de vida se identifican elementos de configuración, se registran sus versiones y se controlan sus cambios. Indique la interfaz transversal correspondiente de MÉTRICA v3.

- a) Gestión de proyectos exclusivamente.
- b) Gestión de configuración.
- c) Seguridad exclusivamente.
- d) Aseguramiento de la calidad exclusivamente.

**10.** Un cambio defectuoso ya se compartió con el equipo. Se quiere deshacer su efecto mediante un commit nuevo, conservando el historial. Seleccione el comando de Git apropiado.

- a) `git revert`
- b) `git reset`
- c) `git restore`
- d) `git rebase`

**11.** ¿Qué enfoque ágil organiza su proceso alrededor de una lista de funcionalidades y el diseño y construcción por funcionalidad?

- a) RAD exclusivamente.
- b) TDD exclusivamente.
- c) BDD exclusivamente.
- d) FDD.

**12.** Además de gestionar el código, el equipo necesita registrar, asignar y seguir defectos. Seleccione la herramienta destinada al seguimiento de incidencias que no es un sistema de control de versiones.

- a) Mercurial.
- b) Apache Subversion.
- c) Git.
- d) MantisBT.

**13.** Para decidir si una prueba pasa, se compara el resultado obtenido con el esperado según una especificación. La fuente de ese resultado esperado se denomina:

- a) Driver exclusivamente.
- b) Oráculo de prueba.
- c) Mutante.
- d) Runner.

**14.** ¿Qué archivo declara habitualmente dependencias y scripts de un proyecto npm?

- a) `Gemfile`
- b) `pom.xml`
- c) `package.json`
- d) `composer.json`

**15.** ¿En qué año se publicó el Manifiesto para el Desarrollo Ágil de Software?

- a) 2010.
- b) 2005.
- c) 1995.
- d) 2001.

**16.** Se envía una pequeña fracción del tráfico a una versión nueva para observar sus métricas antes de ampliar el despliegue. Identifique la estrategia utilizada.

- a) Recreate.
- b) Canary.
- c) Blue-green con cambio total inmediato.
- d) Big bang.

**17.** Después de corregir un defecto se repite el caso que lo reproducía para comprobar que ya no aparece. Indique el tipo de prueba.

- a) Regresión.
- b) Estrés.
- c) Confirmación.
- d) Volumen.

**18.** Una misma prueba unas veces pasa y otras falla sin que haya cambios relevantes en el producto. Seleccione el término para este comportamiento.

- a) Smoke test.
- b) Flaky test.
- c) Mutation test.
- d) Contract test.

**19.** En un tablero Kanban se impide comenzar una tarea adicional cuando ya se ha alcanzado el máximo acordado de tareas en curso. Identifique la práctica.

- a) Control del WIP.
- b) Integración big bang.
- c) Timeboxing obligatorio de todos los elementos.
- d) Aumento ilimitado del backlog.

**20.** ¿Qué proceso de MÉTRICA v3 establece el modelo de requisitos y el análisis del sistema?

- a) PSI.
- b) IAS.
- c) CSI.
- d) ASI.

**21.** ¿Qué herramienta genera analizadores léxicos y sintácticos a partir de gramáticas?

- a) JaCoCo.
- b) JMeter.
- c) ANTLR.
- d) Sphinx.

**22.** Se quiere ver en el mismo gráfico la evolución de dos magnitudes: el trabajo completado y el alcance total. Indique el gráfico ágil adecuado.

- a) Burndown.
- b) Diagrama entidad-relación.
- c) Diagrama de flujo de datos.
- d) Burnup.

**23.** ¿Cuál es la duración máxima de un Sprint según la Guía Scrum 2020?

- a) Dos semanas.
- b) Tres meses.
- c) Un mes.
- d) Seis semanas.

**24.** ¿Qué biblioteca Java permite crear dobles de prueba y verificar interacciones con ellos?

- a) JaCoCo.
- b) Mockito.
- c) Maven.
- d) Javadoc.

**25.** Se escribe una prueba que falla, se realiza el cambio mínimo para hacerla pasar y, por último, se mejora la estructura del código. Este ciclo de TDD se conoce como:

- a) Given, when, then.
- b) Red, green, refactor.
- c) Plan, do, check, act exclusivamente.
- d) Build, release, deploy.

**26.** Al inspeccionar internamente un repositorio Git se encuentra un objeto que relaciona nombres de entradas, modos y referencias a otros objetos. Identifique su tipo.

- a) `blob`
- b) `tree`
- c) `tag`
- d) `commit exclusivamente`

**27.** En el plan de desarrollo, cada nivel de especificación y diseño se empareja con su nivel de pruebas correspondiente. Señale el modelo de ciclo de vida que representa esas correspondencias.

- a) Modelo en V.
- b) Modelo de prototipos exclusivamente.
- c) Modelo incremental exclusivamente.
- d) Big bang de integración.

**28.** ¿Qué herramienta mide cobertura de ejecución de código Java?

- a) PIT.
- b) JaCoCo.
- c) Javadoc.
- d) Checkstyle.

**29.** ¿Cuál es la duración máxima de la Sprint Review para un Sprint de un mes?

- a) Cuatro horas.
- b) Una hora.
- c) Tres horas.
- d) Ocho horas.

**30.** Un elemento de trabajo ya terminado se inició el lunes y finalizó el jueves. Indique la métrica de Kanban que mide el tiempo entre esos dos momentos.

- a) Throughput.
- b) WIP.
- c) Work item age.
- d) Cycle time.

**31.** ¿Qué categoría de herramientas CASE se orienta fundamentalmente a planificación, análisis y diseño?

- a) Lower CASE.
- b) Herramientas de observabilidad.
- c) Upper CASE.
- d) CASE de ejecución exclusivamente.

**32.** ¿Qué herramienta facilita las pruebas de contratos entre consumidores y proveedores de servicios?

- a) EGit.
- b) Pact.
- c) Checkstyle.
- d) JUnit exclusivamente.

**33.** ¿Qué herramienta permite gestionar repositorios de artefactos y paquetes de distintos ecosistemas?

- a) Selenium.
- b) Javadoc.
- c) Nexus Repository.
- d) JUnit.

**34.** En una prueba se sustituye una dependencia y, al terminar, se comprueba que recibió exactamente la llamada prevista. Seleccione el tipo de doble orientado a verificar interacciones.

- a) Dummy.
- b) Stub exclusivamente como proveedor de respuestas.
- c) Driver.
- d) Mock.

**35.** Se mantienen dos entornos y se prepara la versión nueva en el que no recibe tráfico. Cuando está lista, se redirige el tráfico a ese entorno. El patrón de despliegue es:

- a) Blue-green.
- b) Rolling update.
- c) Canary exclusivamente.
- d) Recreate.

**36.** ¿Cuáles son los cinco valores de Scrum según la guía de 2020?

- a) Compromiso, foco, apertura, respeto y coraje.
- b) Autonomía, calidad, rapidez, control y eficiencia.
- c) Simplicidad, comunicación, retroalimentación, coraje y respeto.
- d) Transparencia, inspección, adaptación, respeto y coraje.

**37.** El equipo aprueba un conjunto determinado de versiones y lo toma como referencia para evaluar modificaciones posteriores. Esa configuración aprobada recibe el nombre de:

- a) Fork.
- b) Working tree.
- c) Tag ligero necesariamente.
- d) Línea base (baseline).

**38.** ¿Cuáles son los tres grandes procesos o grupos de procesos de MÉTRICA versión 3?

- a) Planificación, desarrollo y mantenimiento de sistemas de información.
- b) Construcción, pruebas y retirada exclusivamente.
- c) Análisis, diseño y programación exclusivamente.
- d) Inicio, elaboración y transición.

**39.** ¿Qué herramienta se asocia a documentación técnica y referencia de API del ecosistema .NET?

- a) Jest.
- b) EGit.
- c) DocFX.
- d) Avocado.

**40.** ¿Qué herramienta realiza pruebas de mutación en Java?

- a) Sphinx.
- b) PIT.
- c) Checkstyle.
- d) JaCoCo exclusivamente.

**41.** La aplicación se mantiene bajo carga durante un periodo prolongado para observar fallos que no aparecen al principio. Indique el tipo de prueba.

- a) Spike testing.
- b) Smoke testing.
- c) Soak testing.
- d) Pruebas de confirmación.

**42.** ¿Qué siglas identifican el método estructurado de análisis y diseño de sistemas denominado Structured Systems Analysis and Design Method?

- a) SSADM.
- b) OOSE.
- c) FDD.
- d) OMT.

**43.** ¿Qué herramienta genera documentación a partir de declaraciones y comentarios del código Java?

- a) JConsole.
- b) JUnit.
- c) Javadoc.
- d) JaCoCo.

**44.** El código de una funcionalidad ya está instalado, pero el equipo quiere activarla más adelante sin realizar otro despliegue. Seleccione el mecanismo.

- a) Merge commit.
- b) Feature flags.
- c) Test fixtures.
- d) Git tag necesariamente.

**45.** ¿Qué registro de imágenes de contenedores puede instalarse en infraestructura propia?

- a) PyPI.
- b) Harbor.
- c) CPAN.
- d) Maven Central.

**46.** ¿Qué herramienta de Apache se utiliza para pruebas de carga y rendimiento?

- a) Maven.
- b) Ant.
- c) JMeter.
- d) Subversion.

**47.** Una prueba de JUnit Jupiter (JUnit 5) debe aceptar una excepción del tipo esperado o de un subtipo compatible. El método que comprueba esa condición es:

- a) `assertSame()`
- b) `assertNotNull()`
- c) `assertThrows()`
- d) `assertEquals()`

**48.** En Scrum, el artefacto que reúne el trabajo seleccionado y el plan del Sprint tiene un compromiso asociado. Identifique el compromiso del Sprint Backlog.

- a) Definition of Done.
- b) Definition of Ready.
- c) Product Goal.
- d) Sprint Goal.

**49.** ¿Qué sistema de control de versiones utiliza un modelo centralizado y se conoce por las siglas SVN?

- a) Git.
- b) Apache Subversion.
- c) Mercurial.
- d) Darcs.

**50.** A mitad de un Sprint, su objetivo queda obsoleto. Según la Guía Scrum, indique quién tiene autoridad para cancelarlo.

- a) Los Developers.
- b) El Product Owner.
- c) El Scrum Master.
- d) Los interesados externos al Scrum Team.

**51.** En un tablero Kanban se quiere conocer cuánto tiempo lleva iniciado un elemento que todavía sigue en curso. La métrica apropiada es:

- a) WIP.
- b) Throughput.
- c) Cycle time de elementos terminados.
- d) Work item age.

**52.** Las explicaciones técnicas se mantienen como texto en el repositorio, pasan revisión y se publican mediante una construcción automatizada. Identifique la práctica.

- a) Code on demand.
- b) Docs as code.
- c) Canary release.
- d) Test doubles.

**53.** ¿Qué responsabilidades diferenciadas forman el Scrum Team según la guía de 2020?

- a) Product Owner, Scrum Master y Developers.
- b) Scrum Master, arquitecto y gestor de configuración.
- c) Product Manager, Project Manager y Tester.
- d) Product Owner, Stakeholders y Scrum Master exclusivamente.

**54.** ¿Qué compromiso está asociado al Increment?

- a) Definition of Done.
- b) Product Goal.
- c) Definition of Ready.
- d) Sprint Goal.

**55.** ¿Qué herramienta comprueba convenciones de estilo del código fuente Java?

- a) Checkstyle.
- b) SoapUI.
- c) Pact.
- d) JMeter.

**56.** El pipeline debe detenerse si no se cumple un umbral de calidad verificable. Indique cómo se denomina la condición que controla ese avance.

- a) Trigger exclusivamente.
- b) Artifact.
- c) Runner.
- d) Quality gate.

**57.** ¿Qué lenguaje de especificación de escenarios se asocia con Cucumber y las palabras Given, When y Then?

- a) YAML exclusivamente.
- b) Gherkin.
- c) Groovy.
- d) XPath.

**58.** ¿Qué herramienta de análisis estático Java es sucesora de FindBugs?

- a) Pact.
- b) Selenium.
- c) SpotBugs.
- d) TestLink.

**59.** ¿Cuáles son los tres pilares del empirismo en Scrum según la Guía Scrum de 2020?

- a) Planificación, ejecución y control.
- b) Transparencia, inspección y adaptación.
- c) Eficacia, eficiencia y satisfacción.
- d) Compromiso, foco y apertura.

**60.** ¿A qué autor se atribuye el modelo de desarrollo en espiral orientado a riesgos?

- a) Ivar Jacobson.
- b) Kent Beck.
- c) Barry Boehm.
- d) Winston Royce.

**61.** ¿Qué plataforma de Microsoft integra Azure Repos, Boards, Pipelines, Test Plans y Artifacts?

- a) Bitbucket.
- b) SourceForge.
- c) GitHub Enterprise exclusivamente.
- d) Azure DevOps.

**62.** Se necesita aplicar a la rama actual el cambio de un commit concreto de otra rama, sin integrar todos los cambios de esa rama. Seleccione el comando de Git adecuado.

- a) `git cherry-pick`
- b) `git bisect`
- c) `git blame`
- d) `git reflog`

**63.** ¿Qué herramienta comercial de modelado UML permite generar código y recuperar modelos a partir de código en lenguajes compatibles?

- a) Altova UModel.
- b) EGit.
- c) MantisBT.
- d) Avocado.

**64.** Para observar la capacidad de entrega en Kanban se cuenta el número de elementos terminados cada semana. Indique la métrica que expresa ese recuento por unidad de tiempo.

- a) Throughput.
- b) Cycle time.
- c) WIP.
- d) Work item age.

**65.** ¿Qué proceso de desarrollo de MÉTRICA v3 evalúa alternativas y determina la viabilidad del sistema?

- a) DSI.
- b) ASI.
- c) EVS.
- d) CSI.

**66.** ¿Qué enfoque ágil se caracteriza por prácticas como programación por parejas, propiedad colectiva, diseño simple y pruebas primero?

- a) MÉTRICA v3.
- b) Extreme Programming (XP).
- c) RUP exclusivamente.
- d) SSADM.

**67.** Un equipo incorpora cambios frecuentes a una línea compartida y revisa cada integración con compilaciones y pruebas automatizadas. La práctica que describe este trabajo es:

- a) Ingeniería inversa.
- b) Despliegue manual exclusivamente.
- c) Entrega por lotes sin integración.
- d) Integración continua.

**68.** ¿Qué herramienta está especializada en entrega continua declarativa para Kubernetes mediante GitOps?

- a) Argo CD.
- b) JMeter.
- c) Gradle.
- d) JaCoCo.

**69.** ¿Qué archivo de una plataforma colaborativa permite definir responsables de revisión o propiedad de rutas del código?

- a) `LICENSE`
- b) `CHANGELOG.md`
- c) `CODEOWNERS`
- d) `package.json`

**70.** ¿Qué archivo define habitualmente un pipeline de Jenkins?

- a) `Jenkinsfile`
- b) `CODEOWNERS`
- c) `pom.xml`
- d) `.gitlab-ci.yml`

**71.** Un objeto interno de Git almacena el contenido de un archivo, pero ni su nombre ni su ruta. Indique su tipo.

- a) `commit`
- b) `blob`
- c) `tag`
- d) `tree`

**72.** ¿Qué enfoque ágil se denomina Dynamic Systems Development Method?

- a) SDLC.
- b) DSDM.
- c) DSM.
- d) SSADM.

**73.** ¿Qué modelo de ciclo de vida organiza fases principalmente secuenciales?

- a) XP.
- b) Kanban.
- c) Cascada.
- d) Espiral.

**74.** ¿Cuál es la duración de la Daily Scrum?

- a) 45 minutos.
- b) Una hora.
- c) 15 minutos.
- d) 30 minutos.

**75.** Un desarrollador quiere descargar los nuevos objetos del remoto y actualizar las referencias de seguimiento, sin que Git integre esos cambios en la rama actual. Seleccione el comando.

- a) `git pull`
- b) `git merge`
- c) `git push`
- d) `git fetch`

**76.** Se reestructura el código para hacerlo más mantenible sin cambiar su comportamiento observable. Indique el término que designa ese cambio.

- a) Ingeniería inversa exclusivamente.
- b) Despliegue continuo.
- c) Refactorización.
- d) Desnormalización necesariamente.

**77.** ¿Qué técnica de caja negra agrupa entradas en conjuntos que se espera que reciban un tratamiento equivalente?

- a) Análisis de flujo de datos interno.
- b) Cobertura de ramas.
- c) Pruebas de mutación.
- d) Partición de equivalencia.

**78.** ¿Qué fase de RUP se centra en estabilizar la arquitectura y abordar los principales riesgos?

- a) Transición.
- b) Elaboración.
- c) Construcción exclusivamente.
- d) Inicio exclusivamente.

**79.** Tras modificar un cálculo, se vuelven a ejecutar pruebas de funciones que ya existían para detectar efectos no deseados. Indique el tipo de pruebas.

- a) Carga.
- b) Confirmación exclusivamente.
- c) Regresión.
- d) Aceptación alfa exclusivamente.

**80.** ¿Qué distingue la entrega continua del despliegue continuo?

- a) Ambas excluyen el control de versiones.
- b) El despliegue continuo exige siempre una autorización manual de cada cambio.
- c) La entrega continua prohíbe automatizar pruebas.
- d) La entrega continua mantiene el software desplegable bajo demanda; el despliegue continuo lleva a producción automáticamente los cambios que superan los controles.

**81.** ¿Qué herramienta utiliza un modelo de objeto de proyecto denominado POM para gestionar construcción y dependencias Java?

- a) Maven.
- b) npm.
- c) Make exclusivamente.
- d) MSBuild.

**82.** ¿Qué rol clásico de XP realiza seguimiento de estimaciones y progreso?

- a) Release Train Engineer.
- b) Scrum Master.
- c) Tracker.
- d) Product Owner.

**83.** ¿En qué ruta se almacenan los archivos YAML de workflows de GitHub Actions?

- a) `.github/issues/`
- b) `.github/workflows/`
- c) `.git/objects/`
- d) `.git/hooks/`

**84.** ¿Cuáles son las fases de Rational Unified Process (RUP), en su orden habitual?

- a) Inicio, elaboración, construcción y transición.
- b) Análisis, codificación, instalación y retirada.
- c) Inicio, construcción, elaboración y transición.
- d) Planificación, operación, mantenimiento y retirada.

**85.** ¿Qué complemento del IDE Eclipse proporciona integración con Git?

- a) JGit como complemento de interfaz Eclipse.
- b) MantisBT.
- c) TestLink.
- d) EGit.

**86.** ¿Qué opción de git init crea un repositorio sin árbol de trabajo?

- a) `--bare`
- b) `--template`
- c) `--shared`
- d) `--quiet`

**87.** En SemVer 2.0.0, para una API pública estable, ¿qué componente aumenta al introducir funcionalidad compatible hacia atrás?

- a) Metadatos de construcción.
- b) MINOR.
- c) PATCH.
- d) MAJOR.

**88.** ¿Qué norma establece procesos del ciclo de vida del software?

- a) ISO/IEC 40500.
- b) ISO 9241-11.
- c) ISO/IEC/IEEE 12207.
- d) ISO/IEC 27001.

**89.** ¿Quién creó Git en 2005?

- a) Linus Torvalds.
- b) James Gosling.
- c) Brendan Eich.
- d) Guido van Rossum.

**90.** Una regla de negocio asigna acciones distintas al combinar varias condiciones, como el importe y el tipo de usuario. Para diseñar pruebas de caja negra se ordenan esas combinaciones en:

- a) Cobertura de sentencias.
- b) Revisión de código.
- c) Tablas de decisión.
- d) Análisis de mutaciones.

**91.** ¿Qué cuatro categorías distingue el marco de documentación Diátaxis?

- a) Requisitos, código, pruebas y binarios.
- b) Análisis, diseño, implementación y despliegue.
- c) Manual, incidencia, commit y etiqueta.
- d) Tutorial, guía práctica, referencia y explicación.

**92.** ¿Quién es responsable de maximizar el valor del producto y de la gestión eficaz del Product Backlog?

- a) Product Owner.
- b) Scrum Master.
- c) Developers exclusivamente.
- d) Patrocinador necesariamente.

**93.** ¿Qué metodología orientada a objetos se asocia especialmente al uso de casos de uso y a Ivar Jacobson?

- a) XP.
- b) SSADM.
- c) Merise.
- d) OOSE.

**94.** ¿Qué técnica recupera información de diseño a partir de una implementación existente?

- a) Despliegue continuo.
- b) Compilación incremental.
- c) Ingeniería directa.
- d) Ingeniería inversa.

**95.** ¿Qué medida de cobertura de caja blanca expresa la proporción de ramas del flujo de control ejercitadas por las pruebas?

- a) Cobertura de ramas.
- b) Pruebas de aceptación.
- c) Análisis de valores límite.
- d) Partición de equivalencia.

**96.** ¿Qué herramienta de automatización de pruebas se asocia especialmente con la validación de sistemas e infraestructura?

- a) Altova UModel.
- b) OneTrust.
- c) MantisBT.
- d) Avocado.

**97.** ¿Qué herramienta de Microsoft ejecuta procesos de construcción de proyectos .NET mediante archivos de proyecto y tareas?

- a) Javadoc.
- b) MSBuild.
- c) Doxygen.
- d) Gradle.

**98.** En el proceso CSI de MÉTRICA v3, ¿qué participante se atribuye a la tarea de elaboración de manuales de usuario?

- a) Equipo de Proyecto.
- b) Comité de Dirección exclusivamente.
- c) Usuarios finales exclusivamente.
- d) Responsable de Operación exclusivamente.

**99.** ¿Qué estándar de OMG facilita el intercambio de modelos y metadatos entre herramientas compatibles?

- a) OCL.
- b) BPMN exclusivamente.
- c) WSDL.
- d) XMI.

**100.** Para que otras construcciones instalen las mismas versiones, se guarda un archivo con la resolución exacta de las dependencias. Indique el tipo de archivo.

- a) Changelog.
- b) LICENSE.
- c) CODEOWNERS.
- d) Lockfile.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 26 | B | 51 | D | 76 | C |
| 2 | A | 27 | A | 52 | B | 77 | D |
| 3 | C | 28 | B | 53 | A | 78 | B |
| 4 | C | 29 | A | 54 | A | 79 | C |
| 5 | D | 30 | D | 55 | A | 80 | D |
| 6 | D | 31 | C | 56 | D | 81 | A |
| 7 | B | 32 | B | 57 | B | 82 | C |
| 8 | C | 33 | C | 58 | C | 83 | B |
| 9 | B | 34 | D | 59 | B | 84 | A |
| 10 | A | 35 | A | 60 | C | 85 | D |
| 11 | D | 36 | A | 61 | D | 86 | A |
| 12 | D | 37 | D | 62 | A | 87 | B |
| 13 | B | 38 | A | 63 | A | 88 | C |
| 14 | C | 39 | C | 64 | A | 89 | A |
| 15 | D | 40 | B | 65 | C | 90 | C |
| 16 | B | 41 | C | 66 | B | 91 | D |
| 17 | C | 42 | A | 67 | D | 92 | A |
| 18 | B | 43 | C | 68 | A | 93 | D |
| 19 | A | 44 | B | 69 | C | 94 | D |
| 20 | D | 45 | B | 70 | A | 95 | A |
| 21 | C | 46 | C | 71 | B | 96 | D |
| 22 | D | 47 | C | 72 | B | 97 | B |
| 23 | C | 48 | D | 73 | C | 98 | A |
| 24 | B | 49 | B | 74 | C | 99 | D |
| 25 | B | 50 | B | 75 | D | 100 | D |
