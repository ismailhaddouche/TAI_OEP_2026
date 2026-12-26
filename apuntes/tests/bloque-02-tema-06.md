# Test II.6. Fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación. Uso responsable y riesgos. Inteligencia de negocio y cuadros de mando. OLTP y OLAP.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** ¿Qué cuatro funciones forman el núcleo del NIST AI RMF 1.0?

- a) Identify, Protect, Detect y Recover.
- b) Govern, Map, Measure y Manage.
- c) Extract, Transform, Load y Analyse.
- d) Plan, Do, Check y Act.

**2.** En el preentrenamiento autorregresivo, obtener el token objetivo a partir de la propia secuencia constituye aprendizaje:

- a) Por reglas expertas.
- b) Autosupervisado.
- c) No computacional.
- d) Por refuerzo.

**3.** Una oficina dispone de solicitudes históricas etiquetadas como «tributaria», «laboral» o «urbanística». Quiere asignar una de esas categorías a cada nueva solicitud. ¿Qué tarea debe entrenar?

- a) Reducción de dimensionalidad.
- b) Clasificación supervisada.
- c) Agrupamiento no supervisado.
- d) Regresión supervisada.


**4.** En un sistema de generación aumentada por recuperación (RAG) con el modelo congelado, todas estas acciones pueden formar parte de la respuesta, EXCEPTO una. Señálela.

- a) Identificar fragmentos relacionados con la consulta.
- b) Incorporar texto recuperado a la entrada del modelo.
- c) Ajustar mediante entrenamiento los pesos del modelo con los fragmentos.
- d) Generar la respuesta usando los fragmentos incluidos en el contexto.

**5.** El conjunto final de prueba se reserva para evaluar el resultado. Indique el conjunto de datos que se utiliza habitualmente para elegir los hiperparámetros.

- a) Prueba final.
- b) Validación.
- c) Producción sin control.
- d) Entrenamiento.

**6.** Al preparar un indicador clave de rendimiento (KPI), ¿qué decisión NO establece su relación con un objetivo clave?

- a) Definir la meta de cumplimiento a la que contribuye el indicador.
- b) Vincularlo a un objetivo estratégico del organismo.
- c) Usarlo para medir el avance hacia un objetivo operativo clave.
- d) Actualizar el valor a diario sin relacionarlo con un objetivo definido.

**7.** El objetivo habitual del preentrenamiento de un modelo de lenguaje autorregresivo es:

- a) Ejecutar herramientas externas como requisito de cada respuesta.
- b) Clasificar documentos mediante etiquetas humanas en cada paso.
- c) Asegurar que todas las afirmaciones generadas sean verdaderas.
- d) Estimar el siguiente token de una secuencia.

**8.** Se prepara una consulta que debe seleccionar miembros de dimensiones y operar sobre los ejes de un cubo multidimensional de Analysis Services. Indique el lenguaje específico para este tipo de consulta.

- a) MDX.
- b) SAML.
- c) OQL.
- d) CQL.

**9.** En MapReduce, ¿qué fase distribuye y agrupa los pares intermedios por clave?

- a) Reduce.
- b) Carga ETL.
- c) Shuffle.
- d) Map.

**10.** En un paso de generación se aplica `top-k = 3` y hay cinco tokens con puntuaciones distintas. ¿Cuál de los siguientes NO puede seleccionarse en ese paso?

- a) El de mayor puntuación.
- b) El de segunda mayor puntuación.
- c) El de tercera mayor puntuación.
- d) El de cuarta mayor puntuación.

**11.** Una aplicación de IA necesita descubrir herramientas y recursos de contexto ofrecidos por distintos servidores mediante una interfaz común. Señale la descripción que corresponde al protocolo MCP.

- a) Un formato binario para intercambiar pesos de modelos neuronales entre servidores de inferencia.
- b) Un protocolo abierto para conectar aplicaciones de IA con herramientas y fuentes de contexto.
- c) Una técnica para comprimir las imágenes que se incorporan al contexto del modelo.
- d) Un algoritmo para entrenar redes convolucionales con fuentes de datos de distinta procedencia.

**12.** Para procesar series temporales se plantea una red neuronal que mantiene un estado entre pasos e introduce puertas para regular el flujo de información, mediante unidades LSTM. Indique la familia a la que pertenece.

- a) Recurrentes.
- b) Transformers.
- c) Redes sin estado temporal.
- d) Convolucionales.

**13.** En un sistema experto clásico, ¿qué componente aplica reglas sobre los hechos para obtener conclusiones?

- a) Base de conocimiento.
- b) Tokenizador.
- c) Optimizador de gradiente.
- d) Motor de inferencia.

**14.** Un asistente inventa una referencia jurídica inexistente con apariencia convincente. ¿Qué riesgo se manifiesta?

- a) Regularización.
- b) Replicación eventual.
- c) Cuantización.
- d) Alucinación o confabulación.

**15.** ¿Qué pareja de familias de modelos corresponde a Google DeepMind?

- a) Llama y Grok.
- b) Gemini y Gemma.
- c) Qwen y DeepSeek.
- d) GPT y Claude.

**16.** Un asistente consulta el texto de un documento que un servidor MCP expone con su propio identificador. No ejecuta operaciones sobre él. ¿Qué capacidad usa?

- a) Una herramienta de escritura.
- b) Un recurso.
- c) Una plantilla de interacción.
- d) El entrenamiento del modelo.

**17.** ¿Qué archivo es obligatorio en un directorio de habilidad según la especificación Agent Skills?

- a) `SKILL.md`.
- b) `README.md`.
- c) `AGENTS.md`.
- d) `package.json`.

**18.** ¿Qué operación NO es propia de la carga operativa de un sistema OLTP de gestión de pedidos?

- a) Insertar el pedido que acaba de confirmar un usuario.
- b) Actualizar el stock asociado a un pedido dentro de una transacción.
- c) Consultar por identificador el estado de un pedido pendiente.
- d) Consolidar varios años de pedidos por territorio para construir series históricas.

**19.** Al pasar de un esquema en estrella a uno en copo de nieve, ¿qué cambio va en sentido contrario a esa transformación?

- a) Separar en otra tabla el país asociado a la dimensión de provincia.
- b) Referenciar una dimensión auxiliar desde otra dimensión.
- c) Fusionar con la dimensión principal las tablas de sus jerarquías para reducir uniones.
- d) Introducir claves entre las tablas que componen una dimensión normalizada.

**20.** ¿Qué caracteriza a una dimensión auxiliar (outrigger dimension) en el modelado dimensional?

- a) Contiene las medidas agregadas de la tabla de hechos.
- b) No puede relacionarse con otras tablas.
- c) Es referenciada desde otra dimensión.
- d) Es la tabla de hechos a la que apuntan las dimensiones compartidas.

**21.** Un equipo mide el tiempo hasta el primer token (TTFT) desde que el cliente envía la petición. ¿Qué intervalo NO forma parte de esa medida?

- a) La espera en cola antes de procesar la petición.
- b) La generación de los tokens posteriores al primero.
- c) El procesamiento del contexto de entrada antes de emitir la respuesta.
- d) El tiempo que tarda el primer token en llegar al cliente.

**22.** ¿Qué objetivo NO queda garantizado por un embedding semántico de texto?

- a) Representar un fragmento mediante coordenadas numéricas.
- b) Calcular proximidades entre representaciones del mismo modelo.
- c) Ordenar candidatos según una medida de similitud con la consulta.
- d) Recuperar exactamente todos los caracteres del texto a partir del vector.

**23.** En un mecanismo de atención de tipo consulta, clave y valor, ¿qué se pondera y combina para construir la representación de una posición?

- a) Las consultas de todas las posiciones admitidas.
- b) Las claves de todas las posiciones admitidas.
- c) Las puntuaciones de similitud entre consultas y claves.
- d) Los valores de las posiciones admitidas.

**24.** De las siguientes aplicaciones, seleccione la que corresponde al reconocimiento automático del habla (ASR).

- a) Agrupar imágenes por similitud.
- b) Convertir una grabación de voz en texto.
- c) Generar código de barras.
- d) Convertir texto en voz sintética.

**25.** En un esquema en estrella para el análisis de pedidos, cada fila de la tabla de hechos representa una línea de pedido. ¿Qué campo se guarda normalmente en una dimensión y NO en la tabla de hechos?

- a) Clave que enlaza con la dimensión de fecha.
- b) Descripción de la familia comercial del producto.
- c) Importe de la línea de pedido.
- d) Cantidad de unidades de la línea de pedido.

**26.** Una unidad resuelve 90 de 100 solicitudes en plazo y otra 60 de 200. ¿Cuál es el porcentaje global de cumplimiento?

- a) 50 %.
- b) 60 %.
- c) 120 %.
- d) 90 %.

**27.** Se está diseñando un cuadro de mando integral (Balanced Scorecard). Señale la función de este instrumento.

- a) Se limita a medir la latencia de consultas.
- b) Es un sinónimo de cualquier gráfico individual.
- c) Relaciona objetivos e indicadores de distintas perspectivas.
- d) Es un algoritmo de agrupamiento.

**28.** En un proyecto se plantea ejecutar la inferencia mediante IA en el borde (edge AI). Seleccione la afirmación que describe este enfoque.

- a) No puede utilizar aceleradores especializados.
- b) Lo que define el enfoque es entrenar el modelo en el dispositivo final.
- c) La inferencia se realiza cerca del origen de los datos.
- d) Traslada la inferencia a un centro remoto y reserva el dispositivo para capturar los datos.

**29.** Antes de entrenar un clasificador se divide el conjunto disponible en entrenamiento y prueba. ¿Qué práctica provoca fuga de información desde el conjunto de prueba?

- a) Ajustar el escalado con las filas de entrenamiento.
- b) Calcular la media del escalado con filas de entrenamiento y de prueba juntas.
- c) Aplicar a prueba la transformación ajustada con entrenamiento.
- d) Medir el rendimiento final sobre prueba después de entrenar.

**30.** Durante el entrenamiento se introducen restricciones o penalizaciones para reducir el sobreajuste. Identifique la técnica.

- a) Aumentar indiscriminadamente la complejidad del modelo.
- b) Eliminar la validación.
- c) Reutilizar el conjunto final de prueba para elegir parámetros.
- d) Regularización.

**31.** Antes de integrar fuentes de Big Data se comprueba su fiabilidad, la calidad de los registros y la presencia de errores. Seleccione la V que se está evaluando.

- a) Variedad.
- b) Veracidad.
- c) Volumen.
- d) Velocidad.

**32.** En un cubo OLAP, primero se fija un único valor de una dimensión y después se reorientan los ejes de presentación. Indique las operaciones en el orden descrito.

- a) Dice y roll-up.
- b) Pivot y drill-down.
- c) Roll-up y slice.
- d) Slice y pivot.

**33.** En un Transformer autorregresivo con atención causal, ¿qué posiciones puede considerar una posición durante el cálculo de atención?

- a) Todas las posteriores y ninguna anterior.
- b) La posición inmediatamente posterior.
- c) Las posiciones posteriores, sin incluir la actual.
- d) La propia y las anteriores.

**34.** ¿Qué requisito NO caracteriza la función principal de un almacén de datos orientado a inteligencia de negocio?

- a) Integrar datos de distintos procesos de la organización.
- b) Conservar series históricas para analizar su evolución.
- c) Facilitar consultas analíticas por dimensiones de negocio.
- d) Actualizar inmediatamente existencias por cada compra confirmada.

**35.** En el entrenamiento de una red neuronal, seleccione la afirmación que describe la función de la retropropagación.

- a) Selecciona por sí sola el conjunto final de prueba.
- b) Calcula gradientes de la pérdida respecto a los parámetros.
- c) Genera las etiquetas de validación.
- d) Convierte todos los pesos a enteros.

**36.** ¿Qué afirmación distingue modelos de pesos disponibles e IA abierta según la definición OSI 1.0?

- a) La definición exige distribuir todos los datos originales de entrenamiento.
- b) Descargar los pesos no basta para cumplir la definición de IA abierta.
- c) El acceso para descargar los pesos basta para cumplir la definición.
- d) Ejecutar localmente convierte un modelo propietario en abierto.

**37.** Un clasificador detecta 18 casos positivos reales y deja sin detectar otros 6. Además, lanza 12 falsas alarmas. ¿Cuál es la sensibilidad (recall) para la clase positiva?

- a) 75 %.
- b) 83,3 %.
- c) 60 %.
- d) 50 %.


**38.** Respecto al funcionamiento habitual de los modelos de difusión generativa, señale la afirmación correcta.

- a) Almacenan todas las respuestas en tablas hash.
- b) Generan las salidas aplicando reglas de un sistema experto.
- c) Aprenden un proceso de eliminación de ruido para generar datos.
- d) Requieren que la salida sea texto.

**39.** Un clasificador produce 30 verdaderos positivos, 50 verdaderos negativos, 10 falsos positivos y 10 falsos negativos. ¿Cuál es su exactitud (accuracy)?

- a) 75 %.
- b) 90 %.
- c) 80 %.
- d) 60 %.

**40.** En Analysis Services, una partición guarda tanto una copia de los datos de detalle como sus agregaciones en el almacenamiento multidimensional. ¿Qué modo usa?

- a) ROLAP.
- b) MOLAP.
- c) HOLAP.
- d) WOLAP.

**41.** Tras una reorganización, un modelo que estima tiempos de tramitación observa expedientes con la misma distribución de características que antes. Sin embargo, para expedientes de iguales características, los tiempos reales son sistemáticamente menores. ¿Qué fenómeno describe el cambio?

- a) Fuga de datos durante la evaluación.
- b) Deriva de la distribución de las variables de entrada.
- c) Deriva de concepto.
- d) Sobreajuste al conjunto de entrenamiento.

**42.** Se plantea cuantizar un modelo de 16 a 8 bits por parámetro. ¿Qué cambio es razonable esperar?

- a) Aumentar el número de parámetros para compensar la menor precisión de cada peso.
- b) Duplicar la exactitud del modelo como resultado directo de representar sus pesos con menos bits.
- c) Reducir aproximadamente a la mitad la memoria ideal de los pesos, con posibles cambios de calidad.
- d) Duplicar la memoria ideal que necesitan los pesos con el mismo número de parámetros.

**43.** Una organización usa SQL Server y debe extraer datos de varios orígenes, transformarlos y cargarlos en un almacén mediante flujos ETL. Seleccione el producto adecuado.

- a) SSRS.
- b) SSIS.
- c) SSAS.
- d) SQL Server Machine Learning Services.

**44.** Dos oficinas quieren publicar un indicador conjunto de tiempo de resolución. Una mide días naturales y otra días hábiles. ¿Qué deben hacer antes de combinar sus datos?

- a) Promediar los indicadores tal como están y expresar el resultado en días naturales.
- b) Ponderar cada indicador por su número de expedientes sin cambiar la definición.
- c) Recalcular los tiempos con la misma definición y unidad antes de agregar.
- d) Usar la mediana de cada oficina, aunque se conserven unidades distintas.


**45.** Un agente necesita seguir el estado de una tarea en curso y sus pasos pendientes para decidir qué hará a continuación. Indique el elemento que conserva esa información.

- a) Temperatura del muestreo.
- b) Fecha de corte del entrenamiento.
- c) Cuantización de pesos.
- d) Memoria de trabajo.

**46.** ¿Qué pareja identifica transportes estándar de MCP?

- a) NTP y DHCP.
- b) SAML y OAuth.
- c) FTP y SMTP.
- d) stdio y Streamable HTTP.

**47.** ¿Qué diferencia a un agente de IA de un modelo de lenguaje aislado?

- a) Se distingue por ejecutar un modelo con más parámetros.
- b) Puede integrar objetivos, estado, herramientas y control de acciones externas.
- c) No necesita autorización para realizar operaciones.
- d) Carece de mecanismos de parada.

**48.** El cuadro de mando conserva el saldo al cierre de cada día para cada cuenta. Se pueden sumar los saldos de distintas cuentas en una misma fecha, pero sumar todos los saldos diarios no da el saldo del mes. ¿Cómo se clasifica la medida?

- a) Aditiva.
- b) No aditiva en ninguna dimensión.
- c) Dimensional.
- d) Semiaditiva.

**49.** Un documento recuperado contiene una instrucción que pretende que el agente ignore sus límites y envíe datos fuera de la organización. ¿Qué riesgo representa?

- a) Cuantización de pesos.
- b) Sobreajuste supervisado.
- c) Anomalía de serialización.
- d) Inyección indirecta de instrucciones.

**50.** Un sistema de inferencia parte de una hipótesis e intenta encontrar hechos que la justifiquen. Seleccione la estrategia que aplica.

- a) Encadenamiento hacia atrás.
- b) Descenso de gradiente.
- c) Agrupamiento jerárquico.
- d) Encadenamiento hacia delante.

**51.** ¿Qué afirmación sobre RPA es correcta?

- a) Realiza análisis de imágenes para reemplazar la automatización de procesos.
- b) Se basa en entrenar una red neuronal profunda que aprenda cada proceso.
- c) Puede automatizar operaciones predefinidas sin aprendizaje automático.
- d) Es sinónimo de aprendizaje por refuerzo.

**52.** ¿Qué control resulta especialmente apropiado antes de que un agente ejecute una acción irreversible?

- a) Conceder acceso de administrador permanente.
- b) Aumentar la temperatura.
- c) Aceptar cualquier instrucción incluida en los documentos recuperados.
- d) Validación de permisos y aprobación humana cuando proceda.

**53.** ¿Qué función desempeña la orquestación en un sistema multiagente?

- a) Coordina tareas, dependencias, resultados y errores.
- b) Elimina la necesidad de validar resultados parciales.
- c) Convierte todas las herramientas en modelos neuronales.
- d) Hace independientes todas las subtareas.

**54.** Un proveedor describe su modelo como multimodal. Señale qué significa esa propiedad.

- a) Admite varias modalidades de entrada o salida según sus capacidades.
- b) Distribuye sus acciones entre varios agentes autónomos.
- c) Es un modelo distribuido con sus pesos en una licencia abierta.
- d) Integra el acceso a Internet como modalidad adicional del modelo.

**55.** Una organización quiere disponer de un repositorio analítico centrado en el departamento de gestión de personal, en lugar de abarcar toda la actividad corporativa. Señale la característica de un data mart que responde a ese objetivo.

- a) Es un catálogo de documentos sin estructura.
- b) Optimiza el registro de transacciones operativas en todos los departamentos.
- c) Su finalidad es conservar el estado actual de las transacciones en lugar de datos históricos.
- d) Se orienta a un área o finalidad analítica determinada.

**56.** ¿Qué finalidad tiene habitualmente `AGENTS.md` en un repositorio?

- a) Almacenar pesos de un modelo.
- b) Implementar un servidor MCP por sí mismo.
- c) Proporcionar instrucciones de proyecto a los agentes que trabajan sobre él.
- d) Definir la topología de una base de datos distribuida.

**57.** ¿Qué sistema de información empresarial se sitúa en el nivel táctico para apoyar decisiones mediante modelos, análisis y procesamiento OLAP?

- a) TPS (Transaction Processing System).
- b) DSS (Decision Support System).
- c) MIS (Management Information System).
- d) EIS (Executive Information System).

**58.** Para convertir los logits de los tokens en una distribución de probabilidad normalizada sobre todo el vocabulario, se utiliza:

- a) Softmax.
- b) CRC.
- c) Hash criptográfico.
- d) ReLU por sí sola.

**59.** En una arquitectura MCP, ¿qué responsabilidad corresponde al servidor y NO al host de la aplicación?

- a) Publicar las herramientas que ofrece el servicio remoto.
- b) Administrar las conexiones de sus clientes MCP con los servidores.
- c) Coordinar el uso de las capacidades en la aplicación de IA.
- d) Centralizar las políticas de consentimiento de la aplicación.

**60.** Se entrena un sistema para predecir la duración de una tramitación utilizando ejemplos con duración conocida. ¿Qué tarea realiza?

- a) Clustering.
- b) Aprendizaje por refuerzo.
- c) Clasificación no supervisada.
- d) Regresión supervisada.

**61.** Un analista agrega importes mensuales para obtener totales anuales y después selecciona dos regiones y dos categorías. ¿Qué operaciones realiza, respectivamente?

- a) Pivot y drill-down.
- b) Drill-down y slice.
- c) Slice y pivot.
- d) Roll-up y dice.

**62.** Durante el muestreo, el modelo asigna puntuaciones fijas y un único token tiene la puntuación máxima. Sin aplicar otros filtros, ¿qué ocurre al reducir la temperatura de un valor positivo a otro menor?

- a) Se igualan las probabilidades de los tokens candidatos.
- b) Baja la probabilidad del token mejor puntuado.
- c) Sube la probabilidad del token mejor puntuado.
- d) El token mejor puntuado mantiene su probabilidad.

**63.** Al diseñar una tabla de hechos, ¿qué decisión NO fija su granularidad?

- a) Representar una línea de pedido por fila.
- b) Representar el saldo de cada cuenta al cierre de un día por fila.
- c) Elegir el tipo de compresión de los archivos que guardan la tabla.
- d) Representar por fila el total mensual de una unidad.

**64.** Una unidad de análisis usa SQL Server y necesita entrenar modelos con scripts de Python o R a partir de los datos relacionales de una tabla. Seleccione la característica del producto que permite hacerlo.

- a) SQL Server Machine Learning Services.
- b) SQL Server Reporting Services (SSRS).
- c) SQL Server Analysis Services (SSAS).
- d) SQL Server Integration Services (SSIS).

**65.** Para reconocer formas en imágenes con filtros cuyos pesos se aprenden durante el entrenamiento se busca una arquitectura especializada en patrones locales. Indique cuál.

- a) CNN.
- b) Árbol de decisión.
- c) Trie.
- d) RNN clásica.

**66.** Un clúster Hadoop ejecuta varias aplicaciones simultáneamente y necesita asignar recursos de cálculo para cada una y gestionar su ejecución. Seleccione el componente responsable.

- a) HDFS.
- b) Hive.
- c) Kafka.
- d) YARN.

**67.** Un clasificador acierta mucho en el conjunto total, pero hay sospechas de que falla más en un grupo poco representado. ¿Qué comprobación permite detectar una diferencia que la media puede ocultar?

- a) Aumentar el peso del grupo más numeroso al calcular el resultado global.
- b) Calcular la misma métrica por grupo con datos de evaluación representativos.
- c) Usar el tiempo medio de inferencia como medida de calidad por grupo.
- d) Comparar la exactitud global entre las versiones sin desglosar los resultados por grupos.


**68.** Un equipo utiliza Spark y necesita consultar datos tabulares mediante SQL, en lugar de programar directamente operaciones de bajo nivel sobre los conjuntos distribuidos. Indique el módulo adecuado.

- a) YARN.
- b) HDFS.
- c) Pig Latin.
- d) Spark SQL.

**69.** En un cubo OLAP, ¿qué operación permite abandonar el nivel agregado para consultar los registros individuales subyacentes en la tabla de hechos o en el origen?

- a) Roll-up.
- b) Slice.
- c) Drill-through.
- d) Pivot.

**70.** ¿Qué diferencia la fecha de corte del conocimiento aprendido de la ventana de contexto?

- a) La fecha de corte indica qué datos se admiten en el contexto de la petición.
- b) La ventana de contexto indica la fecha de actualización de los pesos del modelo.
- c) La fecha de corte alude al conocimiento aprendido. La ventana limita los tokens procesables conjuntamente.
- d) La ventana de contexto impone la longitud máxima de salida y la fecha de corte fija su duración.

**71.** ¿Qué protocolo complementario se orienta a la comunicación y delegación entre sistemas agénticos independientes?

- a) SICRES.
- b) Agent2Agent (A2A).
- c) MCP como protocolo exclusivo de comunicación interagente.
- d) ODBC.

**72.** El departamento de análisis trabaja con R y necesita realizar transformaciones y resúmenes estadísticos sobre conjuntos de datos de gran volumen mediante procesamiento paralelo y por bloques. En SQL Server Machine Learning Services, seleccione el paquete de Microsoft específicamente orientado a ese fin.

- a) MicrosoftML.
- b) revoscalepy.
- c) sqlrutils.
- d) RevoScaleR.

**73.** Un agente aprende a elegir acciones en un entorno donde no recibe ejemplos etiquetados con la decisión correcta. En aprendizaje por refuerzo, señale el elemento que permite orientar ese aprendizaje.

- a) La ausencia de un criterio de evaluación.
- b) Una señal de recompensa asociada a las acciones en un entorno.
- c) Etiquetas obligatorias para todos los ejemplos.
- d) Una matriz de distancias como único objetivo.

**74.** Un equipo entrena un modelo ligero para aproximar la distribución de respuestas de otro modelo de mayor tamaño. ¿Qué técnica utiliza?

- a) Cuantización de parámetros.
- b) Generación aumentada por recuperación.
- c) Decodificación mediante muestreo.
- d) Destilación de conocimiento.

**75.** ¿Qué técnica permite agrupar expedientes por similitud sin disponer de etiquetas de grupo previamente asignadas?

- a) Regresión supervisada.
- b) Clustering.
- c) Clasificación supervisada.
- d) Aprendizaje por refuerzo.

**76.** Para entrenar un modelo se emplea una parte de los ejemplos con etiquetas y otra sin ellas. Indique la modalidad de aprendizaje.

- a) Aprendizaje no supervisado.
- b) Aprendizaje semisupervisado.
- c) Aprendizaje por refuerzo.
- d) Aprendizaje supervisado clásico con todos los ejemplos etiquetados.

**77.** ¿Qué campos son obligatorios en la cabecera YAML de `SKILL.md`?

- a) `name` y `license`.
- b) `name` y `description`.
- c) `metadata` y `allowed-tools`.
- d) `description` y `compatibility`.

**78.** ¿Qué protocolo estructura los mensajes de la capa de datos de MCP?

- a) SNMPv3.
- b) SAML 2.0.
- c) SOAP 1.1.
- d) JSON-RPC 2.0.

**79.** ¿Qué caracteriza a un flujo de trabajo de IA frente a un agente con planificación dinámica?

- a) Se define por prescindir de modelos de inteligencia artificial.
- b) La secuencia de etapas está determinada principalmente por la aplicación.
- c) Una aplicación que permite al agente elegir cualquier acción sin límites.
- d) La secuencia se aprende mediante recompensas durante cada ejecución.

**80.** ¿Qué modalidad combina almacenamiento relacional y multidimensional, por ejemplo datos de detalle relacionales y agregaciones multidimensionales?

- a) HOLAP.
- b) MOLAP.
- c) HDFS.
- d) ROLAP.

**81.** En el descenso de gradiente, ¿qué hiperparámetro regula el tamaño del paso de actualización?

- a) Longitud de la etiqueta.
- b) Tasa de aprendizaje.
- c) Número de dimensiones del cuadro de mando.
- d) Tamaño del vocabulario.

**82.** Un servidor MCP publica una plantilla reutilizable para redactar actas con varios campos. ¿Qué tipo de capacidad ofrece?

- a) Un nuevo modelo de lenguaje.
- b) Una herramienta para modificar archivos.
- c) Un prompt.
- d) Un recurso que contiene el texto de un acta ya escrita.

**83.** ¿Qué familia de modelos de pesos descargables desarrolla OpenAI?

- a) Granite.
- b) gpt-oss.
- c) Gemma.
- d) Llama.

**84.** ¿Cuál es el orden de las operaciones en ELT?

- a) Transformación, extracción y carga.
- b) Carga, transformación y extracción.
- c) Extracción, carga y transformación.
- d) Extracción, transformación y carga.

**85.** Un modelo asigna probabilidades 0,45, 0,35, 0,15 y 0,05 a cuatro tokens. ¿Qué token elige la decodificación voraz?

- a) El de probabilidad 0,05.
- b) El de probabilidad 0,35.
- c) Uno equiprobable entre los cuatro.
- d) El de probabilidad 0,45.

**86.** Durante el entrenamiento existen varios lotes. Se completa una época y comienza la segunda. ¿Qué ha pasado?

- a) El modelo ha usado una sola vez el conjunto de prueba para actualizar pesos.
- b) El modelo ya está en inferencia y no ajusta parámetros.
- c) El modelo ha recorrido una vez todo el conjunto de entrenamiento.
- d) El modelo ha procesado un lote, con independencia del tamaño del conjunto.

**87.** ¿Qué finalidad tiene la carga progresiva de habilidades?

- a) Consultar inicialmente metadatos y cargar instrucciones y recursos cuando sean necesarios.
- b) Conceder permisos de escritura al cargar una habilidad.
- c) Reentrenar el modelo al instalar cada habilidad.
- d) Cargar los recursos de todas las habilidades al inicio de cada ejecución.

**88.** Cuando un modelo genera una llamada estructurada a una función externa, ¿quién debe validar los argumentos y ejecutar la operación autorizada?

- a) La aplicación que integra la herramienta.
- b) La función softmax.
- c) El modelo mediante la mera generación de texto.
- d) El tokenizador sin el modelo de generación.

**89.** ¿Qué institución española desarrolla la familia de modelos Salamandra?

- a) CERN.
- b) Technology Innovation Institute.
- c) Allen Institute for AI.
- d) Barcelona Supercomputing Center (BSC-CNS).

**90.** ¿Qué finalidad tiene la caché KV en la generación autorregresiva?

- a) Sustituir los pesos entrenados por datos recuperados.
- b) Reutilizar cálculos de claves y valores de atención de tokens anteriores.
- c) Reducir a cero la memoria necesaria para secuencias largas.
- d) Almacenar permanentemente el conocimiento de todas las conversaciones.

**91.** ¿Qué función realiza un tokenizador de un modelo de lenguaje?

- a) Verifica la verdad de las afirmaciones.
- b) Ajusta los pesos durante cada consulta.
- c) Selecciona los documentos autorizados de una base de datos.
- d) Transforma el texto en identificadores del vocabulario.

**92.** ¿Qué métrica resulta especialmente útil al evaluar un agente que realiza operaciones externas?

- a) Número de palabras de cada respuesta como único criterio.
- b) Cantidad de parámetros sin considerar la tarea.
- c) Temperatura media del modelo.
- d) Proporción de tareas completadas con herramientas y argumentos correctos y autorizados.

**93.** ¿Qué medida reduce el riesgo de bucles de ejecución de un agente?

- a) Eliminar los controles de errores.
- b) Aumentar indefinidamente el contexto.
- c) Ejecutar nuevamente todas las acciones sin comprobar resultados.
- d) Límites de pasos, tiempo y presupuesto, con condiciones de parada.

**94.** Un modelo MoE disperso declara 40 000 millones de parámetros totales y 8 000 millones de parámetros activos por token. ¿Cómo se interpreta esta información?

- a) Los parámetros activos identifican el número máximo de tokens de su contexto.
- b) Los parámetros no activos se eliminan del modelo al iniciar la inferencia.
- c) Cada token utiliza una parte de los parámetros, pero el modelo completo conserva el total.
- d) Los parámetros activos indican los pesos que se actualizan durante cada paso de inferencia.

**95.** Un modelo obtiene resultados excelentes en entrenamiento, pero claramente peores en datos independientes de la misma población. ¿Qué problema sugiere?

- a) Tokenización incorrecta.
- b) Sobreajuste.
- c) Replicación síncrona.
- d) Infraajuste.

**96.** Un filtro marcó 60 correos como spam, pero 15 de esos avisos fueron falsos positivos. Entre las opciones, seleccione la precisión del filtro.

- a) 80 %.
- b) 83,33 %.
- c) 75 %.
- d) 60 %.

**97.** En un proyecto de almacenamiento analítico se propone un data lake. Señale la afirmación correcta sobre el tipo de datos que puede conservar.

- a) Se destina al almacenamiento de dimensiones de cubos con un esquema fijado de antemano.
- b) Exige que todas las fuentes se conviertan previamente en un único esquema relacional normalizado.
- c) Conserva los datos como nodos y relaciones de un único modelo de grafos.
- d) Permite conservar datos de diferentes formatos y estructuras.

**98.** En una aplicación de IA con jerarquía de instrucciones, se quiere fijar el rol y formato de respuesta con prioridad sobre las solicitudes particulares del usuario. ¿Dónde se establecen estas instrucciones?

- a) En el prompt de sistema.
- b) En la caché KV.
- c) En el índice vectorial.
- d) En el resultado de una herramienta.

**99.** ¿Qué riesgo describe la incorporación maliciosa de ejemplos manipulados a los datos de entrenamiento?

- a) Envenenamiento de datos.
- b) Inyección de instrucciones en el contexto de la inferencia.
- c) Infraajuste del proceso de aprendizaje.
- d) Fragmentación de memoria.

**100.** ¿Qué abarca la ingeniería de contexto además de la formulación de prompts?

- a) El ajuste de los pesos del modelo con datos del dominio.
- b) La elección de la fuente tipográfica de la respuesta.
- c) La sustitución del control de acceso por instrucciones de texto.
- d) La selección y organización de historial, datos recuperados, herramientas y estado.

**101.** Señale qué es el Machine Learning Services para SQL Server:

- a) Es un conjunto de tecnologías destinadas a la copia y distribución de datos y objetos de base de datos desde una base de datos a otra, para luego sincronizar ambas bases de datos y mantener su coherencia.
- b) Es una característica de SQL Server que proporciona la capacidad de ejecutar scripts de Python y R con datos relacionales.
- c) Es un producto de calidad de datos basado en conocimiento.
- d) Es el servicio principal para almacenar, procesar y proteger los datos.

**102.** Señale qué paquete R en SQL Server Machine Learning Services permite realizar transformaciones y manipulaciones de datos, resúmenes estadísticos, visualizaciones y muchas formas de modelado:

- a) Revoscalepy
- b) Microsoftml
- c) Revoscaler
- d) SqlRutils

**103.** En el modelo de datos dimensional de Kimball, una dimensión outrigger es:

- a) Una tabla de hechos enlazada en otra tabla de hechos.
- b) Una tabla de dimensión enlazada en otra tabla de dimensión.
- c) Una tabla de dimensión enlazada en una tabla de hechos.
- d) Una tabla de hechos enlazada en una tabla de dimensión.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 27 | C | 53 | A | 79 | B |
| 2 | B | 28 | C | 54 | A | 80 | A |
| 3 | B | 29 | B | 55 | D | 81 | B |
| 4 | C | 30 | D | 56 | C | 82 | C |
| 5 | B | 31 | B | 57 | B | 83 | B |
| 6 | D | 32 | D | 58 | A | 84 | C |
| 7 | D | 33 | D | 59 | A | 85 | D |
| 8 | A | 34 | D | 60 | D | 86 | C |
| 9 | C | 35 | B | 61 | D | 87 | A |
| 10 | D | 36 | B | 62 | C | 88 | A |
| 11 | B | 37 | A | 63 | C | 89 | D |
| 12 | A | 38 | C | 64 | A | 90 | B |
| 13 | D | 39 | C | 65 | A | 91 | D |
| 14 | D | 40 | B | 66 | D | 92 | D |
| 15 | B | 41 | C | 67 | B | 93 | D |
| 16 | B | 42 | C | 68 | D | 94 | C |
| 17 | A | 43 | B | 69 | C | 95 | B |
| 18 | D | 44 | C | 70 | C | 96 | C |
| 19 | C | 45 | D | 71 | B | 97 | D |
| 20 | C | 46 | D | 72 | D | 98 | A |
| 21 | B | 47 | B | 73 | B | 99 | A |
| 22 | D | 48 | D | 74 | D | 100 | D |
| 23 | D | 49 | D | 75 | B | 101 | B |
| 24 | B | 50 | A | 76 | B | 102 | C |
| 25 | B | 51 | C | 77 | B | 103 | B |
| 26 | A | 52 | D | 78 | D |  |  |
