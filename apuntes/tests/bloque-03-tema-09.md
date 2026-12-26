# Test III.9. Repositorios: estructura y actualización. Generación de código y documentación. Metodologías de desarrollo de aplicaciones: enfoques clásicos y ágiles. Modelos de integración continua: herramientas y aplicaciones. Pruebas. Programas para control de versiones. Plataformas de desarrollo colaborativo de software.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** ¿Qué variante ligera del proceso unificado está vinculada al proyecto Eclipse Process Framework?

- a) OpenAPI.
- b) OpenGitOps.
- c) OpenUP.
- d) OpenJDK.

**2.** Un sistema ya construido se instala en el entorno de producción y se realizan las actividades para que sea aceptado. Indique el proceso de MÉTRICA v3 al que corresponde ese trabajo.

- a) CSI.
- b) DSI.
- c) IAS.
- d) MSI.

**3.** ¿Cuántos valores y principios recoge el Manifiesto Ágil?

- a) Cuatro valores y doce principios.
- b) Cinco valores y tres principios.
- c) Doce valores y cuatro principios.
- d) Tres valores y cinco principios.

**4.** El equipo mantiene las ramas `main` y `develop` y utiliza ramas `feature`, `release` y `hotfix`. Seleccione la estrategia que emplea tradicionalmente esa organización.

- a) Gitflow.
- b) Forking workflow.
- c) GitHub Flow.
- d) Trunk-based development.

**5.** ¿Qué técnica de MÉTRICA v3 facilita la definición conjunta del sistema mediante sesiones de usuarios y técnicos?

- a) TDD.
- b) JRP.
- c) JAD.
- d) BPMN.

**6.** ¿Qué proceso de MÉTRICA v3 define la arquitectura y el diseño detallado del sistema?

- a) EVS.
- b) DSI.
- c) MSI.
- d) IAS.

**7.** Un proyecto en GitLab debe declarar el pipeline de integración continua en un archivo del repositorio. Señale el nombre habitual del archivo.

- a) `.gitlab-ci.yml`
- b) `package-lock.json`
- c) `Jenkinsfile`
- d) `azure-pipelines.json`

**8.** En una forja se crea un repositorio propio derivado de otro, separado del original pero vinculado a su procedencia. Identifique el término que designa esa operación.

- a) Fork.
- b) Branch.
- c) Clone local.
- d) Commit.

**9.** Durante todo el ciclo de vida se identifican elementos de configuración, se registran sus versiones y se controlan sus cambios. Indique la interfaz transversal correspondiente de MÉTRICA v3.

- a) Seguridad.
- b) Aseguramiento de la calidad.
- c) Gestión de proyectos.
- d) Gestión de configuración.

**10.** Un cambio defectuoso ya se compartió con el equipo. Se quiere deshacer su efecto mediante un commit nuevo, conservando el historial. Seleccione el comando de Git apropiado.

- a) `git revert`
- b) `git restore`
- c) `git rebase`
- d) `git reset`

**11.** ¿Qué enfoque ágil organiza su proceso alrededor de una lista de funcionalidades y el diseño y construcción por funcionalidad?

- a) BDD.
- b) TDD.
- c) FDD.
- d) RAD.

**12.** Además de gestionar el código, el equipo necesita registrar, asignar y seguir defectos. Seleccione la herramienta destinada al seguimiento de incidencias que no es un sistema de control de versiones.

- a) Apache Subversion.
- b) Mercurial.
- c) MantisBT.
- d) Git.

**13.** Para decidir si una prueba pasa, se compara el resultado obtenido con el esperado según una especificación. La fuente de ese resultado esperado se denomina:

- a) Runner.
- b) Oráculo de prueba.
- c) Mutante.
- d) Driver.

**14.** Un equipo incorpora una biblioteca npm y un comando de ejecución de pruebas al proyecto JavaScript. Seleccione el archivo en el que debe declarar ambos elementos para compartir la configuración con el equipo.

- a) `composer.json`
- b) `Gemfile`
- c) `pom.xml`
- d) `package.json`

**15.** ¿En qué año se publicó el Manifiesto para el Desarrollo Ágil de Software?

- a) 2001.
- b) 2005.
- c) 1995.
- d) 2010.

**16.** Se envía una pequeña fracción del tráfico a una versión nueva para observar sus métricas antes de ampliar el despliegue. Identifique la estrategia utilizada.

- a) Big bang.
- b) Recreate.
- c) Blue-green con cambio total inmediato.
- d) Canary.

**17.** Después de corregir un defecto se repite el caso que lo reproducía para comprobar que ya no aparece. Indique el tipo de prueba.

- a) Estrés.
- b) Regresión.
- c) Volumen.
- d) Confirmación.

**18.** Una misma prueba unas veces pasa y otras falla sin que haya cambios relevantes en el producto. Seleccione el término para este comportamiento.

- a) Contract test.
- b) Smoke test.
- c) Mutation test.
- d) Flaky test.

**19.** En un tablero Kanban se impide comenzar una tarea adicional cuando ya se ha alcanzado el máximo acordado de tareas en curso. Identifique la práctica.

- a) Timeboxing obligatorio de todos los elementos.
- b) Integración big bang.
- c) Aumento ilimitado del backlog.
- d) Control del WIP.

**20.** ¿Qué proceso de MÉTRICA v3 establece el modelo de requisitos y el análisis del sistema?

- a) CSI.
- b) ASI.
- c) PSI.
- d) IAS.

**21.** ¿Qué herramienta genera analizadores léxicos y sintácticos a partir de gramáticas?

- a) ANTLR.
- b) JaCoCo.
- c) Sphinx.
- d) JMeter.

**22.** Se quiere ver en el mismo gráfico la evolución de dos magnitudes: el trabajo completado y el alcance total. Indique el gráfico ágil adecuado.

- a) Diagrama entidad-relación.
- b) Burnup.
- c) Diagrama de flujo de datos.
- d) Burndown.

**23.** ¿Cuál es la duración máxima de un Sprint según la Guía Scrum 2020?

- a) Un mes.
- b) Seis semanas.
- c) Tres meses.
- d) Dos semanas.

**24.** Una prueba en Java debe sustituir un servicio y verificar el número de veces que se invocó su método. Seleccione la biblioteca concebida para crear y comprobar ese doble.

- a) Javadoc.
- b) JaCoCo.
- c) Maven.
- d) Mockito.

**25.** Se escribe una prueba que falla, se realiza el cambio mínimo para hacerla pasar y, por último, se mejora la estructura del código. Este ciclo de TDD se conoce como:

- a) Build, release, deploy.
- b) Red, green, refactor.
- c) Plan, do, check, act.
- d) Given, when, then.

**26.** Al inspeccionar internamente un repositorio Git se encuentra un objeto que relaciona nombres de entradas, modos y referencias a otros objetos. Identifique su tipo.

- a) `tag`
- b) `commit`
- c) `tree`
- d) `blob`

**27.** En el plan de desarrollo, cada nivel de especificación y diseño se empareja con su nivel de pruebas correspondiente. Señale el modelo de ciclo de vida que representa esas correspondencias.

- a) Modelo de prototipos.
- b) Modelo incremental.
- c) Modelo en V.
- d) Big bang de integración.

**28.** Después de ejecutar la batería de pruebas de un proyecto Java se necesita identificar qué partes del código se han ejecutado. Entre las herramientas siguientes, seleccione la adecuada para medir esa cobertura.

- a) Checkstyle.
- b) JaCoCo.
- c) PIT.
- d) Javadoc.

**29.** ¿Cuál es la duración máxima de la Sprint Review para un Sprint de un mes?

- a) Una hora.
- b) Cuatro horas.
- c) Ocho horas.
- d) Tres horas.

**30.** Un elemento de trabajo ya terminado se inició el lunes y finalizó el jueves. Indique la métrica de Kanban que mide el tiempo entre esos dos momentos.

- a) Work item age.
- b) Throughput.
- c) WIP.
- d) Cycle time.

**31.** ¿Qué categoría de herramientas CASE se orienta fundamentalmente a planificación, análisis y diseño?

- a) CASE de ejecución.
- b) Lower CASE.
- c) Upper CASE.
- d) Herramientas de observabilidad.

**32.** Dos equipos desarrollan de forma independiente el cliente y el servidor de una API y desean detectar incompatibilidades en el contrato antes de desplegar sus componentes. Seleccione la herramienta orientada a ese tipo de prueba.

- a) Pact.
- b) Checkstyle.
- c) JUnit.
- d) EGit.

**33.** ¿Qué herramienta permite gestionar repositorios de artefactos y paquetes de distintos ecosistemas?

- a) Nexus Repository.
- b) Selenium.
- c) JUnit.
- d) Javadoc.

**34.** En una prueba se sustituye una dependencia y, al terminar, se comprueba que recibió exactamente la llamada prevista. Seleccione el tipo de doble orientado a verificar interacciones.

- a) Mock.
- b) Driver.
- c) Stub.
- d) Dummy.

**35.** Se mantienen dos entornos y se prepara la versión nueva en el que no recibe tráfico. Cuando está lista, se redirige el tráfico a ese entorno. El patrón de despliegue es:

- a) Recreate.
- b) Blue-green.
- c) Rolling update.
- d) Canary.

**36.** ¿Cuáles son los cinco valores de Scrum según la guía de 2020?

- a) Compromiso, foco, apertura, respeto y coraje.
- b) Simplicidad, comunicación, retroalimentación, coraje y respeto.
- c) Transparencia, inspección, adaptación, respeto y coraje.
- d) Autonomía, calidad, rapidez, control y eficiencia.

**37.** El equipo aprueba un conjunto determinado de versiones y lo toma como referencia para evaluar modificaciones posteriores. Esa configuración aprobada recibe el nombre de:

- a) Línea base (baseline).
- b) Tag ligero.
- c) Fork.
- d) Working tree.

**38.** ¿Cuáles son los tres grandes procesos o grupos de procesos de MÉTRICA versión 3?

- a) Planificación, construcción y explotación.
- b) Planificación, desarrollo y mantenimiento.
- c) Análisis, diseño e implantación.
- d) Inicio, elaboración y transición.

**39.** ¿Qué herramienta se asocia a documentación técnica y referencia de API del ecosistema .NET?

- a) Jest.
- b) Avocado.
- c) EGit.
- d) DocFX.

**40.** Un proyecto Java dispone de muchas pruebas que pasan, pero se desea comprobar si detectan alteraciones deliberadas del comportamiento introducidas temporalmente en el código. Seleccione la herramienta destinada a esa evaluación.

- a) Checkstyle.
- b) PIT.
- c) JaCoCo.
- d) Sphinx.

**41.** La aplicación se mantiene bajo carga durante un periodo prolongado para observar fallos que no aparecen al principio. Indique el tipo de prueba.

- a) Soak testing.
- b) Pruebas de confirmación.
- c) Spike testing.
- d) Smoke testing.

**42.** ¿Qué siglas identifican el método estructurado de análisis y diseño de sistemas denominado Structured Systems Analysis and Design Method?

- a) FDD.
- b) SSADM.
- c) OMT.
- d) OOSE.

**43.** ¿Qué herramienta genera documentación a partir de declaraciones y comentarios del código Java?

- a) JUnit.
- b) JaCoCo.
- c) Javadoc.
- d) JConsole.

**44.** El código de una funcionalidad ya está instalado, pero el equipo quiere activarla más adelante sin realizar otro despliegue. Seleccione el mecanismo.

- a) Feature flags.
- b) Test fixtures.
- c) Git tag.
- d) Merge commit.

**45.** Antes de crear un commit, una desarrolladora quiere revisar las diferencias exactas entre el índice de Git y `HEAD`. Tiene también cambios sin preparar en el mismo archivo. ¿Qué orden muestra solo lo preparado?

- a) `git diff`.
- b) `git diff --cached`.
- c) `git diff HEAD`.
- d) `git show HEAD`.

**46.** Un equipo simula numerosas peticiones concurrentes y mide tiempos de respuesta. Entre las herramientas de Apache indicadas, ¿cuál se orienta a esa prueba de carga?

- a) Subversion.
- b) Ant.
- c) Maven.
- d) JMeter.

**47.** Una prueba de JUnit Jupiter (JUnit 5) debe aceptar una excepción del tipo esperado o de un subtipo compatible. El método que comprueba esa condición es:

- a) `assertNotNull()`
- b) `assertThrows()`
- c) `assertEquals()`
- d) `assertSame()`

**48.** En Scrum, el artefacto que reúne el trabajo seleccionado y el plan del Sprint tiene un compromiso asociado. Identifique el compromiso del Sprint Backlog.

- a) Definition of Ready.
- b) Product Goal.
- c) Sprint Goal.
- d) Definition of Done.

**49.** ¿Qué sistema de control de versiones utiliza un modelo centralizado y se conoce por las siglas SVN?

- a) Git.
- b) Apache Subversion.
- c) Darcs.
- d) Mercurial.

**50.** A mitad de un Sprint, su objetivo queda obsoleto. Según la Guía Scrum, indique quién tiene autoridad para cancelarlo.

- a) El Scrum Master.
- b) El Product Owner.
- c) Los interesados externos al Scrum Team.
- d) Los Developers.

**51.** En un tablero Kanban se quiere conocer cuánto tiempo lleva iniciado un elemento que todavía sigue en curso. La métrica apropiada es:

- a) Work item age.
- b) Throughput.
- c) WIP.
- d) Cycle time de elementos terminados.

**52.** Las explicaciones técnicas se mantienen como texto en el repositorio, pasan revisión y se publican mediante una construcción automatizada. Identifique la práctica.

- a) Docs as code.
- b) Test doubles.
- c) Canary release.
- d) Code on demand.

**53.** ¿Qué responsabilidades diferenciadas forman el Scrum Team según la guía de 2020?

- a) Product Owner, Stakeholders y Scrum Master.
- b) Product Owner, Scrum Master y Developers.
- c) Product Manager, Project Manager y Tester.
- d) Scrum Master, arquitecto y gestor de configuración.

**54.** En Scrum, un incremento contiene una funcionalidad terminada, pero incumple una condición de calidad acordada para el producto. Identifique el compromiso del incremento con el que hay que comprobar su conformidad.

- a) Sprint Goal.
- b) Product Goal.
- c) Definition of Done.
- d) Definition of Ready.

**55.** ¿Qué herramienta comprueba convenciones de estilo del código fuente Java?

- a) Pact.
- b) JMeter.
- c) Checkstyle.
- d) SoapUI.

**56.** El pipeline debe detenerse si no se cumple un umbral de calidad verificable. Indique cómo se denomina la condición que controla ese avance.

- a) Runner.
- b) Trigger.
- c) Artifact.
- d) Quality gate.

**57.** ¿Qué lenguaje de especificación de escenarios se asocia con Cucumber y las palabras Given, When y Then?

- a) YAML.
- b) Groovy.
- c) Gherkin.
- d) XPath.

**58.** El equipo sustituye FindBugs y quiere seguir usando su línea de análisis estático para Java. Indique el proyecto que continuó esa herramienta.

- a) SpotBugs.
- b) Pact.
- c) TestLink.
- d) Selenium.

**59.** ¿Cuáles son los tres pilares del empirismo en Scrum según la Guía Scrum de 2020?

- a) Compromiso, foco y apertura.
- b) Transparencia, inspección y adaptación.
- c) Planificación, ejecución y control.
- d) Eficacia, eficiencia y satisfacción.

**60.** ¿A qué autor se atribuye el modelo de desarrollo en espiral orientado a riesgos?

- a) Barry Boehm.
- b) Ivar Jacobson.
- c) Winston Royce.
- d) Kent Beck.

**61.** ¿Qué plataforma de Microsoft integra Azure Repos, Boards, Pipelines, Test Plans y Artifacts?

- a) GitHub Enterprise.
- b) SourceForge.
- c) Azure DevOps.
- d) Bitbucket.

**62.** Se necesita aplicar a la rama actual el cambio de un commit concreto de otra rama, sin integrar todos los cambios de esa rama. Seleccione el comando de Git adecuado.

- a) `git bisect`
- b) `git blame`
- c) `git cherry-pick`
- d) `git reflog`

**63.** ¿Qué herramienta comercial de modelado UML permite generar código y recuperar modelos a partir de código en lenguajes compatibles?

- a) MantisBT.
- b) Altova UModel.
- c) Avocado.
- d) EGit.

**64.** Para observar la capacidad de entrega en Kanban se cuenta el número de elementos terminados cada semana. Indique la métrica que expresa ese recuento por unidad de tiempo.

- a) Throughput.
- b) Work item age.
- c) WIP.
- d) Cycle time.

**65.** ¿Qué proceso de desarrollo de MÉTRICA v3 evalúa alternativas y determina la viabilidad del sistema?

- a) CSI.
- b) DSI.
- c) EVS.
- d) ASI.

**66.** ¿Qué enfoque ágil se caracteriza por prácticas como programación por parejas, propiedad colectiva, diseño simple y pruebas primero?

- a) MÉTRICA v3.
- b) Extreme Programming (XP).
- c) RUP.
- d) SSADM.

**67.** Un equipo incorpora cambios frecuentes a una línea compartida y revisa cada integración con compilaciones y pruebas automatizadas. La práctica que describe este trabajo es:

- a) Despliegue manual.
- b) Entrega por lotes sin integración.
- c) Integración continua.
- d) Ingeniería inversa.

**68.** ¿Qué herramienta está especializada en entrega continua declarativa para Kubernetes mediante GitOps?

- a) Gradle.
- b) JaCoCo.
- c) Argo CD.
- d) JMeter.

**69.** Al abrir una solicitud de cambios que afecta a una ruta concreta, la plataforma debe identificar a quién solicitar su revisión. El archivo que declara esos responsables es el siguiente:

- a) `CODEOWNERS`
- b) `package.json`
- c) `LICENSE`
- d) `CHANGELOG.md`

**70.** ¿Qué archivo define habitualmente un pipeline de Jenkins?

- a) `.gitlab-ci.yml`
- b) `Jenkinsfile`
- c) `pom.xml`
- d) `CODEOWNERS`

**71.** Un objeto interno de Git almacena el contenido de un archivo, pero ni su nombre ni su ruta. Indique su tipo.

- a) `tag`
- b) `blob`
- c) `tree`
- d) `commit`

**72.** ¿Qué enfoque ágil se denomina Dynamic Systems Development Method?

- a) DSDM.
- b) SSADM.
- c) DSM.
- d) SDLC.

**73.** ¿Qué modelo de ciclo de vida organiza fases principalmente secuenciales?

- a) Espiral.
- b) Kanban.
- c) Cascada.
- d) XP.

**74.** ¿Cuál es la duración de la Daily Scrum?

- a) 30 minutos.
- b) 15 minutos.
- c) 45 minutos.
- d) Una hora.

**75.** Un desarrollador quiere descargar los nuevos objetos del remoto y actualizar las referencias de seguimiento, sin que Git integre esos cambios en la rama actual. Seleccione el comando.

- a) `git push`
- b) `git merge`
- c) `git fetch`
- d) `git pull`

**76.** Se reestructura el código para hacerlo más mantenible sin cambiar su comportamiento observable. Indique el término que designa ese cambio.

- a) Despliegue continuo.
- b) Desnormalización.
- c) Ingeniería inversa.
- d) Refactorización.

**77.** Un formulario acepta categorías de valores que, dentro de cada categoría, deben recibir el mismo tratamiento. Se decide usar representantes de cada conjunto válido o inválido para reducir pruebas redundantes. Identifique la técnica de caja negra aplicada.

- a) Análisis de flujo de datos interno.
- b) Partición de equivalencia.
- c) Cobertura de ramas.
- d) Pruebas de mutación.

**78.** En un proyecto RUP ya se conocen los objetivos y el alcance iniciales. Antes de construir la mayor parte del sistema se quiere estabilizar su arquitectura y reducir los riesgos principales. ¿En qué fase se concentra ese trabajo?

- a) Elaboración.
- b) Construcción.
- c) Transición.
- d) Inicio.

**79.** Tras modificar un cálculo, se vuelven a ejecutar pruebas de funciones que ya existían para detectar efectos no deseados. Indique el tipo de pruebas.

- a) Aceptación alfa.
- b) Confirmación.
- c) Regresión.
- d) Carga.

**80.** ¿Qué distingue la entrega continua del despliegue continuo?

- a) La entrega continua prepara una versión sin ejecutar pruebas. El despliegue continuo incorpora las pruebas antes de publicarla.
- b) La entrega continua mantiene cambios listos para publicar. El despliegue continuo los publica al superar los controles.
- c) La entrega continua lleva a producción los cambios tras validar. El despliegue continuo los deja preparados para publicar.
- d) La entrega continua prepara artefactos y los publica. El despliegue continuo introduce una autorización manual de cada cambio.

**81.** ¿Qué herramienta utiliza un modelo de objeto de proyecto denominado POM para gestionar construcción y dependencias Java?

- a) Maven.
- b) npm.
- c) Make.
- d) MSBuild.

**82.** ¿Qué rol clásico de XP realiza seguimiento de estimaciones y progreso?

- a) Release Train Engineer.
- b) Tracker.
- c) Product Owner.
- d) Scrum Master.

**83.** ¿En qué ruta se almacenan los archivos YAML de workflows de GitHub Actions?

- a) `.git/objects/`
- b) `.github/issues/`
- c) `.git/hooks/`
- d) `.github/workflows/`

**84.** ¿Cuáles son las fases de Rational Unified Process (RUP), en su orden habitual?

- a) Análisis, codificación, instalación y retirada.
- b) Inicio, elaboración, construcción y transición.
- c) Planificación, operación, mantenimiento y retirada.
- d) Inicio, construcción, elaboración y transición.

**85.** ¿Qué complemento del IDE Eclipse proporciona integración con Git?

- a) MantisBT.
- b) TestLink.
- c) JGit como complemento de interfaz Eclipse.
- d) EGit.

**86.** Un equipo prepara en su servidor Git un repositorio central que recibirá los cambios sin necesitar una copia de trabajo donde editar archivos. Seleccione la opción de `git init` que crea ese tipo de repositorio.

- a) `--bare`
- b) `--shared`
- c) `--template`
- d) `--quiet`

**87.** En SemVer 2.0.0, para una API pública estable, ¿qué componente aumenta al introducir funcionalidad compatible hacia atrás?

- a) MINOR.
- b) PATCH.
- c) Metadatos de construcción.
- d) MAJOR.

**88.** ¿Qué norma establece procesos del ciclo de vida del software?

- a) ISO/IEC 40500.
- b) ISO/IEC 27001.
- c) ISO 9241-11.
- d) ISO/IEC/IEEE 12207.

**89.** ¿Quién creó Git en 2005?

- a) Brendan Eich.
- b) Guido van Rossum.
- c) Linus Torvalds.
- d) James Gosling.

**90.** Una regla de negocio asigna acciones distintas al combinar varias condiciones, como el importe y el tipo de usuario. Para diseñar pruebas de caja negra se ordenan esas combinaciones en:

- a) Cobertura de sentencias.
- b) Revisión de código.
- c) Análisis de mutaciones.
- d) Tablas de decisión.

**91.** ¿Qué cuatro categorías distingue el marco de documentación Diátaxis?

- a) Análisis, diseño, implementación y despliegue.
- b) Tutorial, guía práctica, referencia y explicación.
- c) Manual, incidencia, commit y etiqueta.
- d) Requisitos, código, pruebas y binarios.

**92.** ¿Quién es responsable de maximizar el valor del producto y de la gestión eficaz del Product Backlog?

- a) Patrocinador.
- b) Developers.
- c) Scrum Master.
- d) Product Owner.

**93.** ¿Qué metodología orientada a objetos se asocia especialmente al uso de casos de uso y a Ivar Jacobson?

- a) XP.
- b) OOSE.
- c) SSADM.
- d) Merise.

**94.** ¿Qué técnica recupera información de diseño a partir de una implementación existente?

- a) Ingeniería directa.
- b) Despliegue continuo.
- c) Ingeniería inversa.
- d) Compilación incremental.

**95.** ¿Qué medida de cobertura de caja blanca expresa la proporción de ramas del flujo de control ejercitadas por las pruebas?

- a) Partición de equivalencia.
- b) Cobertura de ramas.
- c) Pruebas de aceptación.
- d) Análisis de valores límite.

**96.** ¿Qué herramienta de automatización de pruebas se asocia especialmente con la validación de sistemas e infraestructura?

- a) Altova UModel.
- b) MantisBT.
- c) Avocado.
- d) OneTrust.

**97.** ¿Qué herramienta de Microsoft ejecuta procesos de construcción de proyectos .NET mediante archivos de proyecto y tareas?

- a) MSBuild.
- b) Gradle.
- c) Javadoc.
- d) Doxygen.

**98.** En la matriz RACI de un proyecto, una persona ejecuta la construcción de un módulo y otra responde por su resultado final. ¿Qué rol corresponde a esta segunda persona?

- a) Consulted.
- b) Accountable.
- c) Responsible.
- d) Informed.

**99.** ¿Qué estándar de OMG facilita el intercambio de modelos y metadatos entre herramientas compatibles?

- a) BPMN.
- b) XMI.
- c) OCL.
- d) WSDL.

**100.** Para que otras construcciones instalen las mismas versiones, se guarda un archivo con la resolución exacta de las dependencias. Indique el tipo de archivo.

- a) CODEOWNERS.
- b) Lockfile.
- c) Changelog.
- d) LICENSE.

**101.** Según Métrica v3, ¿qué tipo de pruebas consiste en determinar que los tiempos de respuesta están dentro de los intervalos establecidos en las especificaciones del sistema?

- a) Pruebas de respuesta.
- b) Pruebas de sobrecarga.
- c) Pruebas de rendimiento.
- d) Pruebas de tiempo.

**102.** En el software para control de versiones GIT, hacer un 'commit' es:

- a) La acción de introducir comentarios iterativos entre versiones.
- b) La acción de establecer un compromiso de uso (commitment) entre ambas partes.
- c) La acción de descargar la rama de trabajo del repositorio central.
- d) La acción de almacenar una nueva instantánea (snapshot) del estado del proyecto en el historial de GIT.

**103.** Señale cuál de las siguientes herramientas de software libre se utiliza para realizar pruebas de carga y de estrés, permitiendo simular escenarios de concurrencia de usuarios:

- a) Cactus
- b) Mockito
- c) JMeter
- d) Foglight

**104.** Según establece METRICA v3, ¿qué participantes están presentes en la tarea de “Elaboración de los Manuales de Usuario”?

- a) Usuarios Expertos.
- b) Consultor de Sistemas de Información.
- c) Equipo de Formación.
- d) Equipo de Proyecto.

**105.** ¿Cuál de las siguientes herramientas NO es un software para el control de versiones?

- a) JMeter
- b) Subversion
- c) Mercurial
- d) GIT

**106.** ¿Cuál de las siguientes opciones se utilizan para el control de versiones?

- a) Mercurial, CVS y Selenium.
- b) GitLab, GitHub y Apache Subversion.
- c) SVN, Git y Cucumber.
- d) Selenium, Cucumber y GitLab.

**107.** Según establece Métrica V3, en la construcción de un sistema de información, las pruebas que permiten verificar que los componentes o subsistemas interactúan correctamente a través de sus interfaces, tanto internas como externas, cubren la funcionalidad establecida y se ajustan a los requisitos especificados en las verificaciones correspondientes son:

- a) Pruebas unitarias.
- b) Pruebas de integración.
- c) Pruebas del sistema.
- d) Pruebas de migración.

**108.** ¿Cuál de los siguientes NO es un producto orientado a las pruebas de software?

- a) Avocado.
- b) Cucumber.
- c) TestLink.
- d) OneTrust.

**109.** En el contexto de una plataforma de desarrollo colaborativo, ¿qué describe mejor una “pull request”?

- a) Un comando de Git que obtiene cambios remotos y los integra en la rama local actual.
- b) Una propuesta para fusionar un conjunto de cambios de una rama en otra.
- c) Un mecanismo de Git para crear una etiqueta que marque un punto concreto del historial.
- d) Un mecanismo para que un desarrollador solicite retirar (“pull”) la versión de código actualmente en producción y volver a la versión anterior estable.

**110.** Señala la respuesta correcta acerca de las pruebas de software:

- a) Las pruebas de regresión comprueban que los cambios sobre un componente de un sistema de información no introducen un comportamiento no deseado o errores adicionales en otros componentes no modificados.
- b) Las pruebas de tipo “caja blanca” consideran exclusivamente las entradas y salidas del sistema sin preocuparse por la estructura interna del mismo.
- c) Las pruebas unitarias sirven para que el usuario del sistema determine su aceptación final, desde el punto de vista de su funcionalidad y rendimiento.
- d) Las pruebas circunstanciales examinan las interfaces entre grupos de componentes o subsistemas para asegurar que son llamados en las circunstancias adecuadas y que los datos o mensajes que se transmiten son los requeridos.

**111.** ¿Qué significan las siglas que dan nombre a una matriz RACI?

- a) Reliable Algorithm for Confidential Information.
- b) Reasonably Allocated and Centrally Implemented.
- c) Responsible, Accountable, Consulted, Informed.
- d) Random, Asignated, Controlled, Isolated.

**112.** En Git, ¿qué significa el estado 'Staged'?

- a) Que el archivo tiene conflictos de fusión y no se puede compilar.
- b) Que los cambios han sido marcados para ser incluidos en el próximo 'commit'.
- c) Que los cambios han sido subidos al servidor remoto con éxito.
- d) Que se ha modificado el archivo pero todavía no se ha hecho 'commit' en la base de datos.

**113.** En Git, ¿qué comando se utiliza para guardar en el repositorio local una instantánea de los cambios previamente preparados?

- a) git push
- b) git clone
- c) git commit
- d) git status

**114.** De acuerdo con la Guía de Scrum, ¿cuál de los siguientes es uno de los roles que compone el Equipo de Scrum?

- a) Sprint Owner.
- b) Scrum Planner.
- c) Scrum Master.
- d) Stakeholder.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 30 | D | 59 | B | 88 | D |
| 2 | C | 31 | C | 60 | A | 89 | C |
| 3 | A | 32 | A | 61 | C | 90 | D |
| 4 | A | 33 | A | 62 | C | 91 | B |
| 5 | C | 34 | A | 63 | B | 92 | D |
| 6 | B | 35 | B | 64 | A | 93 | B |
| 7 | A | 36 | A | 65 | C | 94 | C |
| 8 | A | 37 | A | 66 | B | 95 | B |
| 9 | D | 38 | B | 67 | C | 96 | C |
| 10 | A | 39 | D | 68 | C | 97 | A |
| 11 | C | 40 | B | 69 | A | 98 | B |
| 12 | C | 41 | A | 70 | B | 99 | B |
| 13 | B | 42 | B | 71 | B | 100 | B |
| 14 | D | 43 | C | 72 | A | 101 | C |
| 15 | A | 44 | A | 73 | C | 102 | D |
| 16 | D | 45 | B | 74 | B | 103 | C |
| 17 | D | 46 | D | 75 | C | 104 | D |
| 18 | D | 47 | B | 76 | D | 105 | A |
| 19 | D | 48 | C | 77 | B | 106 | B |
| 20 | B | 49 | B | 78 | A | 107 | B |
| 21 | A | 50 | B | 79 | C | 108 | D |
| 22 | B | 51 | A | 80 | B | 109 | B |
| 23 | A | 52 | A | 81 | A | 110 | A |
| 24 | D | 53 | B | 82 | B | 111 | C |
| 25 | B | 54 | C | 83 | D | 112 | B |
| 26 | C | 55 | C | 84 | B | 113 | C |
| 27 | C | 56 | D | 85 | D | 114 | C |
| 28 | B | 57 | C | 86 | A |  |  |
| 29 | B | 58 | A | 87 | A |  |  |
