# Test II.6. Fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación. Uso responsable y riesgos. Inteligencia de negocio y cuadros de mando. OLTP y OLAP.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** ¿Qué cuatro funciones forman el núcleo del NIST AI RMF 1.0?

- a) Plan, Do, Check y Act.
- b) Extract, Transform, Load y Analyse.
- c) Identify, Protect, Detect y Recover.
- d) Govern, Map, Measure y Manage.

**2.** En el preentrenamiento autorregresivo, obtener el token objetivo a partir de la propia secuencia constituye aprendizaje:

- a) Autosupervisado.
- b) Por refuerzo.
- c) Por reglas expertas.
- d) No computacional.

**3.** Una oficina dispone de solicitudes históricas etiquetadas como «tributaria», «laboral» o «urbanística». Quiere asignar una de esas categorías a cada nueva solicitud. ¿Qué tarea debe entrenar?

- a) Regresión supervisada.
- b) Agrupamiento no supervisado.
- c) Reducción de dimensionalidad.
- d) Clasificación supervisada.


**4.** Un equipo valora ajustar un modelo mediante fine-tuning en vez de añadir un documento al prompt. Señale la afirmación que distingue ambas alternativas.

- a) Los dos métodos actualizan los pesos para incorporar la información nueva.
- b) El prompt reentrena automáticamente el modelo.
- c) El fine-tuning ajusta parámetros del modelo.
- d) El fine-tuning solo modifica el historial de mensajes.

**5.** El conjunto final de prueba se reserva para evaluar el resultado. Indique el conjunto de datos que se utiliza habitualmente para elegir los hiperparámetros.

- a) Prueba final.
- b) Entrenamiento.
- c) Producción sin control.
- d) Validación.

**6.** Un cuadro de mando reúne medidas de actividad. Señale la condición que distingue a un KPI de una medida cualquiera.

- a) Se define como un porcentaje sobre el total de observaciones.
- b) Se vincula a un objetivo clave definido.
- c) Solo se utiliza en cuadros de mando financieros.
- d) No requiere una definición reproducible.

**7.** El objetivo habitual del preentrenamiento de un modelo de lenguaje autorregresivo es:

- a) Ejecutar herramientas externas obligatoriamente.
- b) Estimar el siguiente token de una secuencia.
- c) Clasificar documentos mediante etiquetas humanas en cada paso.
- d) Asegurar que todas las afirmaciones generadas sean verdaderas.

**8.** ¿Qué lenguaje está específicamente asociado a consultas sobre modelos multidimensionales de Analysis Services?

- a) SAML.
- b) OQL.
- c) CQL.
- d) MDX.

**9.** En MapReduce, ¿qué fase distribuye y agrupa los pares intermedios por clave?

- a) Shuffle.
- b) Carga ETL.
- c) Map.
- d) Reduce.

**10.** En un paso del muestreo se fija `top-k = 3`. Indique cómo afecta ese ajuste al conjunto de tokens candidatos.

- a) Limita la selección a los tres tokens de mayor puntuación.
- b) Conserva el 3 % de la probabilidad acumulada.
- c) Genera tres respuestas iguales a partir del mismo contexto.
- d) Limita la respuesta completa a tres tokens.

**11.** ¿Qué describe Model Context Protocol (MCP)?

- a) Un algoritmo de entrenamiento de redes convolucionales.
- b) Un protocolo abierto de integración de aplicaciones de IA con capacidades y fuentes de contexto.
- c) Un formato binario de pesos neuronales.
- d) Una técnica de compresión de imágenes.

**12.** ¿De qué familia de redes es una variante LSTM?

- a) Recurrentes.
- b) Convolucionales.
- c) Transformers.
- d) Redes sin estado temporal.

**13.** En un sistema experto clásico, ¿qué componente aplica reglas sobre los hechos para obtener conclusiones?

- a) Motor de inferencia.
- b) Tokenizador.
- c) Optimizador de gradiente.
- d) Base de conocimiento.

**14.** Un asistente inventa una referencia jurídica inexistente con apariencia convincente. ¿Qué riesgo se manifiesta?

- a) Alucinación o confabulación.
- b) Cuantización.
- c) Regularización.
- d) Replicación eventual.

**15.** ¿Qué pareja de familias de modelos corresponde a Google DeepMind?

- a) Gemini y Gemma.
- b) GPT y Claude.
- c) Llama y Grok.
- d) Qwen y DeepSeek.

**16.** Un asistente consulta el texto de un documento que un servidor MCP expone con su propio identificador. No ejecuta operaciones sobre él. ¿Qué capacidad usa?

- a) Una herramienta de escritura.
- b) Un recurso.
- c) Una plantilla de interacción.
- d) El entrenamiento del modelo.

**17.** ¿Qué archivo es obligatorio en un directorio de habilidad según la especificación Agent Skills?

- a) `AGENTS.md`.
- b) README.md.
- c) `SKILL.md`.
- d) `package.json`.

**18.** Señale la carga de trabajo que mejor caracteriza a un sistema OLTP.

- a) Entrenamiento distribuido de redes neuronales.
- b) Consultas históricas agregadas sobre millones de filas como finalidad principal.
- c) Generación de cubos sin datos operativos.
- d) Muchas transacciones breves y concurrentes de alta, consulta y modificación.

**19.** Al pasar de un esquema en estrella a uno en copo de nieve, señale el cambio que se introduce en las dimensiones.

- a) Sustituye las dimensiones por registros de transacciones sin claves.
- b) Normaliza determinadas dimensiones en tablas relacionadas.
- c) Elimina todas las relaciones entre hechos y dimensiones.
- d) Exige almacenar las medidas en cada dimensión.

**20.** ¿Qué caracteriza a una dimensión auxiliar (outrigger dimension) en el modelado dimensional?

- a) No puede relacionarse con otras tablas.
- b) Contiene las medidas agregadas de la tabla de hechos.
- c) Es la tabla de hechos a la que apuntan las dimensiones compartidas.
- d) Es referenciada desde otra dimensión.

**21.** Un servicio registra TTFT durante la inferencia generativa. ¿A qué magnitud corresponde esa métrica?

- a) Exactitud factual de la respuesta.
- b) Tamaño de los lotes de entrenamiento.
- c) Número total de parámetros.
- d) Tiempo hasta la emisión del primer token.

**22.** ¿Qué es un embedding en un sistema de recuperación semántica?

- a) Un archivo que contiene todos los documentos originales.
- b) Una etiqueta discreta de clasificación.
- c) Una representación vectorial de un elemento.
- d) Una clave privada de autenticación.

**23.** ¿Qué mecanismo caracteriza la arquitectura Transformer?

- a) Recursividad obligatoria mediante LSTM.
- b) MapReduce.
- c) Reglas de encadenamiento de un sistema experto.
- d) Atención.

**24.** De las siguientes aplicaciones, seleccione la que corresponde al reconocimiento automático del habla (ASR).

- a) Generar código de barras.
- b) Convertir una grabación de voz en texto.
- c) Convertir texto en voz sintética.
- d) Agrupar imágenes por similitud.

**25.** En un esquema en estrella, señale el contenido habitual de su tabla central.

- a) Los pesos de un modelo predictivo.
- b) Medidas y claves de dimensiones.
- c) Solo descripciones de dimensiones sin medidas.
- d) Los metadatos de los usuarios que consultan el almacén.

**26.** Una unidad resuelve 90 de 100 solicitudes en plazo y otra 60 de 200. ¿Cuál es el porcentaje global de cumplimiento?

- a) 120 %.
- b) 50 %.
- c) 90 %.
- d) 60 %.

**27.** Se está diseñando un cuadro de mando integral (Balanced Scorecard). Señale la función de este instrumento.

- a) Se limita a medir la latencia de consultas.
- b) Es un algoritmo de agrupamiento.
- c) Relaciona objetivos e indicadores de distintas perspectivas.
- d) Es un sinónimo de cualquier gráfico individual.

**28.** En un proyecto se plantea ejecutar la inferencia mediante IA en el borde (edge AI). Seleccione la afirmación que describe este enfoque.

- a) Lo que define el enfoque es entrenar el modelo en el dispositivo final.
- b) Traslada la inferencia a un centro remoto y deja solo la captura de datos en el dispositivo.
- c) La inferencia se realiza cerca del origen de los datos.
- d) No puede utilizar aceleradores especializados.

**29.** Se quiere estandarizar una variable antes de entrenar un clasificador. ¿De qué datos deben estimarse la media y la desviación típica para evitar que la prueba influya en el entrenamiento?

- a) Del conjunto de entrenamiento y del de prueba antes de separarlos.
- b) Solo del conjunto de entrenamiento; luego se aplican los mismos valores al de prueba.
- c) Por separado del conjunto de prueba para transformar cada una de sus filas.
- d) Del conjunto de prueba, y se aplican sus valores al de entrenamiento.


**30.** Durante el entrenamiento se introducen restricciones o penalizaciones para reducir el sobreajuste. Identifique la técnica.

- a) Eliminar la validación.
- b) Aumentar indiscriminadamente la complejidad del modelo.
- c) Reutilizar el conjunto final de prueba para elegir parámetros.
- d) Regularización.

**31.** ¿Qué V de Big Data se refiere a la calidad y fiabilidad de los datos?

- a) Volumen.
- b) Veracidad.
- c) Velocidad.
- d) Variedad.

**32.** En un cubo OLAP, primero se fija un único valor de una dimensión y después se reorientan los ejes de presentación. Indique las operaciones en el orden descrito.

- a) Slice y pivot.
- b) Dice y roll-up.
- c) Pivot y drill-down.
- d) Roll-up y slice.

**33.** En un Transformer autorregresivo con atención causal, ¿qué posiciones puede considerar una posición durante el cálculo de atención?

- a) Las posiciones posteriores, sin incluir la actual.
- b) Solo la posición inmediatamente posterior.
- c) Todas las posteriores y ninguna anterior.
- d) La propia y las anteriores.

**34.** Una entidad implanta un data warehouse. Señale su finalidad frente a la del sistema transaccional.

- a) Ejecutar inferencia con una red neuronal sobre eventos en curso.
- b) Centralizar claves criptográficas para las aplicaciones de la entidad.
- c) Sustituir las bases operativas para gestionar sus transacciones en tiempo real.
- d) Integrar datos históricos orientados al análisis.

**35.** En el entrenamiento de una red neuronal, seleccione la afirmación que describe la función de la retropropagación.

- a) Convierte todos los pesos a enteros.
- b) Calcula gradientes de la pérdida respecto a los parámetros.
- c) Selecciona por sí sola el conjunto final de prueba.
- d) Genera las etiquetas de validación.

**36.** ¿Qué afirmación distingue modelos de pesos disponibles e IA abierta según la definición OSI 1.0?

- a) La definición exige distribuir todos los datos originales de entrenamiento.
- b) Ejecutar localmente convierte un modelo propietario en abierto.
- c) Descargar los pesos no basta para cumplir la definición de IA abierta.
- d) El acceso para descargar los pesos basta para cumplir la definición.

**37.** Un clasificador detecta 18 casos positivos reales y deja sin detectar otros 6. Además, lanza 12 falsas alarmas. ¿Cuál es la sensibilidad (recall) para la clase positiva?

- a) 60 %.
- b) 50 %.
- c) 83,3 %.
- d) 75 %.


**38.** Respecto al funcionamiento habitual de los modelos de difusión generativa, señale la afirmación correcta.

- a) Aprenden un proceso de eliminación de ruido para generar datos.
- b) Requieren que la salida sea texto.
- c) Generan las salidas aplicando reglas de un sistema experto.
- d) Almacenan todas las respuestas en tablas hash.

**39.** Un clasificador produce 30 verdaderos positivos, 50 verdaderos negativos, 10 falsos positivos y 10 falsos negativos. ¿Cuál es su exactitud (accuracy)?

- a) 80 %.
- b) 75 %.
- c) 90 %.
- d) 60 %.

**40.** ¿Qué modalidad OLAP almacena los datos y agregaciones en estructuras multidimensionales?

- a) HOLAP.
- b) OLTP.
- c) MOLAP.
- d) ROLAP.

**41.** Un predictor utiliza como entrada un dato que solo se conoce después del resultado que debe predecir. ¿Qué problema puede producirse?

- a) Fuga de datos.
- b) Cuantización.
- c) Infraajuste.
- d) Reducción de dimensionalidad.

**42.** Se plantea cuantizar un modelo de 16 a 8 bits por parámetro. ¿Qué cambio es razonable esperar?

- a) Aumentar automáticamente el número de parámetros.
- b) Duplicar la memoria ideal de los pesos.
- c) Reducir aproximadamente a la mitad la memoria ideal de sus pesos, con posibles cambios de calidad.
- d) Duplicar la exactitud al representar los pesos con menos bits.

**43.** ¿Qué producto se utiliza para construir procesos de integración de datos dentro del ecosistema SQL Server?

- a) SSAS.
- b) PowerPoint.
- c) SSIS.
- d) Active Directory.

**44.** Dos oficinas quieren publicar un indicador conjunto de tiempo de resolución. Una mide días naturales y otra días hábiles. ¿Qué deben hacer antes de combinar sus datos?

- a) Promediar los indicadores tal como están y expresar el resultado en días naturales.
- b) Ponderar cada indicador por su número de expedientes sin cambiar la definición.
- c) Usar la mediana de cada oficina, aunque se conserven unidades distintas.
- d) Recalcular los tiempos con la misma definición y unidad antes de agregar.


**45.** Un agente necesita seguir el estado de una tarea en curso y sus pasos pendientes para decidir qué hará a continuación. Indique el elemento que conserva esa información.

- a) Temperatura del muestreo.
- b) Memoria de trabajo.
- c) Fecha de corte del entrenamiento.
- d) Cuantización de pesos.

**46.** ¿Qué pareja identifica transportes estándar de MCP?

- a) FTP y SMTP.
- b) SAML y OAuth.
- c) stdio y Streamable HTTP.
- d) NTP y DHCP.

**47.** ¿Qué diferencia a un agente de IA de un modelo de lenguaje aislado?

- a) Carece de mecanismos de parada.
- b) Se distingue por ejecutar un modelo con más parámetros.
- c) Puede integrar objetivos, estado, herramientas y control de acciones externas.
- d) No necesita autorización para realizar operaciones.

**48.** ¿Qué tecnología está orientada al transporte y almacenamiento distribuido de flujos de eventos?

- a) Power BI.
- b) ODL.
- c) HDFS.
- d) Apache Kafka.

**49.** Un documento recuperado contiene una instrucción que pretende que el agente ignore sus límites y envíe datos fuera de la organización. ¿Qué riesgo representa?

- a) Inyección indirecta de instrucciones.
- b) Cuantización de pesos.
- c) Anomalía de serialización.
- d) Sobreajuste supervisado.

**50.** Un sistema de inferencia parte de una hipótesis e intenta encontrar hechos que la justifiquen. Seleccione la estrategia que aplica.

- a) Descenso de gradiente.
- b) Agrupamiento jerárquico.
- c) Encadenamiento hacia atrás.
- d) Encadenamiento hacia delante.

**51.** ¿Qué afirmación sobre RPA es correcta?

- a) Puede automatizar operaciones predefinidas sin aprendizaje automático.
- b) Es sinónimo de aprendizaje por refuerzo.
- c) Se basa en entrenar una red neuronal profunda que aprenda cada proceso.
- d) Solo permite analizar imágenes.

**52.** ¿Qué control resulta especialmente apropiado antes de que un agente ejecute una acción irreversible?

- a) Aceptar cualquier instrucción incluida en los documentos recuperados.
- b) Aumentar la temperatura.
- c) Conceder acceso de administrador permanente.
- d) Validación de permisos y aprobación humana cuando proceda.

**53.** ¿Qué función desempeña la orquestación en un sistema multiagente?

- a) Convierte todas las herramientas en modelos neuronales.
- b) Hace independientes todas las subtareas.
- c) Coordina tareas, dependencias, resultados y errores.
- d) Elimina la necesidad de validar resultados parciales.

**54.** Un proveedor describe su modelo como multimodal. Señale qué significa esa propiedad.

- a) Distribuye sus acciones entre varios agentes autónomos.
- b) Es un modelo con pesos obligatoriamente abiertos.
- c) Admite varias modalidades de entrada o salida según sus capacidades.
- d) Integra el acceso a Internet como modalidad adicional del modelo.

**55.** ¿Qué diferencia un data mart de un almacén corporativo general?

- a) Solo almacena documentos sin estructura.
- b) Se orienta a un área o finalidad analítica determinada.
- c) Optimiza el registro de transacciones operativas en todos los departamentos.
- d) Su finalidad es conservar el estado actual de las transacciones en lugar de datos históricos.

**56.** ¿Qué finalidad tiene habitualmente `AGENTS.md` en un repositorio?

- a) Almacenar pesos de un modelo.
- b) Definir la topología de una base de datos distribuida.
- c) Proporcionar instrucciones de proyecto a los agentes que trabajan sobre él.
- d) Implementar un servidor MCP por sí mismo.

**57.** ¿Qué modalidad OLAP utiliza almacenamiento relacional para datos y agregaciones?

- a) ROLAP.
- b) MOLAP.
- c) HOLAP.
- d) OLTP como modalidad de almacenamiento OLAP.

**58.** Para convertir los logits de los tokens en una distribución de probabilidad normalizada sobre todo el vocabulario, se utiliza:

- a) ReLU por sí sola.
- b) Hash criptográfico.
- c) Softmax.
- d) CRC.

**59.** En MCP, ¿qué componente administra las conexiones de clientes con servidores y coordina su uso en la aplicación de IA?

- a) Modelo de embeddings.
- b) Servidor de base de datos.
- c) Host.
- d) Tokenizador.

**60.** Se entrena un sistema para predecir la duración de una tramitación utilizando ejemplos con duración conocida. ¿Qué tarea realiza?

- a) Regresión supervisada.
- b) Clustering.
- c) Aprendizaje por refuerzo.
- d) Clasificación no supervisada.

**61.** Un analista agrega importes mensuales para obtener totales anuales y después selecciona dos regiones y dos categorías. ¿Qué operaciones realiza, respectivamente?

- a) Drill-down y slice.
- b) Pivot y drill-down.
- c) Slice y pivot.
- d) Roll-up y dice.

**62.** En el muestreo de un modelo de lenguaje, ¿qué efecto tiene reducir la temperatura manteniendo las mismas puntuaciones de entrada?

- a) Concentra la probabilidad del siguiente token en los candidatos mejor puntuados, sin garantizar veracidad.
- b) Amplía la ventana de contexto.
- c) Actualiza los parámetros del modelo con datos recientes.
- d) Garantiza ausencia de alucinaciones.

**63.** En el diseño de una tabla de hechos se especifica su granularidad. Indique a qué se refiere esa decisión.

- a) El número de usuarios del cuadro de mando.
- b) La memoria física del servidor.
- c) Qué representa cada fila de la tabla.
- d) La frecuencia de entrenamiento de un modelo.

**64.** ¿Qué operación muestra la versión instalada de TensorFlow después de importar el módulo como `tf` en Python?

- a) `tensorflow --version como expresión Python`.
- b) `print(tf.__version__)`.
- c) `tf.train.version()`.
- d) `print(tf.version())`.

**65.** ¿Qué arquitectura neuronal se asocia especialmente a la detección de patrones locales mediante filtros aprendidos?

- a) Trie.
- b) RNN clásica.
- c) Árbol de decisión.
- d) CNN.

**66.** ¿Qué componente de Hadoop gestiona recursos del clúster y ejecución de aplicaciones?

- a) Kafka.
- b) YARN.
- c) Hive.
- d) HDFS.

**67.** Un clasificador acierta mucho en el conjunto total, pero hay sospechas de que falla más en un grupo poco representado. ¿Qué comprobación permite detectar una diferencia que la media puede ocultar?

- a) Comparar solo la exactitud global entre dos versiones del modelo.
- b) Calcular la misma métrica por grupo con datos de evaluación representativos.
- c) Aumentar el peso del grupo más numeroso al calcular el resultado global.
- d) Usar el tiempo medio de inferencia como medida de calidad por grupo.


**68.** ¿Qué módulo de Apache Spark se orienta al procesamiento de datos estructurados y consultas SQL?

- a) YARN.
- b) Spark SQL.
- c) Pig Latin.
- d) HDFS.

**69.** Un analista pasa de solicitudes por año a solicitudes por trimestre y mes. ¿Qué operación OLAP realiza?

- a) Roll-up.
- b) Pivot.
- c) Drill-down.
- d) Slice.

**70.** ¿Qué diferencia la fecha de corte del conocimiento aprendido de la ventana de contexto?

- a) La fecha de corte impide incorporar datos nuevos al contexto.
- b) La primera se refiere a información aprendida y la segunda al presupuesto de tokens procesables conjuntamente.
- c) La ventana indica la fecha de la última actualización de pesos.
- d) Ambas representan la longitud máxima de respuesta.

**71.** ¿Qué protocolo complementario se orienta a la comunicación y delegación entre sistemas agénticos independientes?

- a) SICRES.
- b) MCP como protocolo exclusivo de comunicación interagente.
- c) ODBC.
- d) Agent2Agent (A2A).

**72.** ¿Qué familia de modelos se asocia a xAI?

- a) Claude.
- b) Grok.
- c) Gemini.
- d) Phi.

**73.** ¿Qué elemento caracteriza el aprendizaje por refuerzo?

- a) Etiquetas obligatorias para todos los ejemplos.
- b) La ausencia de un criterio de evaluación.
- c) Una matriz de distancias como único objetivo.
- d) Una señal de recompensa asociada a las acciones en un entorno.

**74.** Un asistente debe responder con información de documentos recuperados sin ajustar los pesos del modelo. Seleccione la técnica que incorpora esos documentos a su contexto.

- a) RAG.
- b) Retropropagación en cada consulta.
- c) Fine-tuning.
- d) Cuantización.

**75.** ¿Qué técnica permite agrupar expedientes por similitud sin disponer de etiquetas de grupo previamente asignadas?

- a) Clustering.
- b) Clasificación supervisada.
- c) Aprendizaje por refuerzo.
- d) Regresión supervisada.

**76.** Para entrenar un modelo se emplea una parte de los ejemplos con etiquetas y otra sin ellas. Indique la modalidad de aprendizaje.

- a) Aprendizaje supervisado clásico con todos los ejemplos etiquetados.
- b) Aprendizaje por refuerzo.
- c) Aprendizaje semisupervisado.
- d) Aprendizaje no supervisado.

**77.** ¿Qué campos son obligatorios en la cabecera YAML de `SKILL.md`?

- a) `name` y `license`.
- b) `metadata` y `allowed-tools`.
- c) `name` y `description`.
- d) `description` y `compatibility`.

**78.** ¿Qué protocolo estructura los mensajes de la capa de datos de MCP?

- a) JSON-RPC 2.0.
- b) SNMPv3.
- c) SOAP 1.1 obligatoriamente.
- d) SAML 2.0.

**79.** ¿Qué caracteriza a un flujo de trabajo de IA frente a un agente con planificación dinámica?

- a) La secuencia de etapas está determinada principalmente por la aplicación.
- b) Se define por prescindir de modelos de inteligencia artificial.
- c) La secuencia se aprende mediante recompensas durante cada ejecución.
- d) Puede ejecutar acciones sin límites por definición.

**80.** ¿Qué modalidad combina almacenamiento relacional y multidimensional, por ejemplo datos de detalle relacionales y agregaciones multidimensionales?

- a) HDFS.
- b) HOLAP.
- c) ROLAP.
- d) MOLAP.

**81.** En el descenso de gradiente, ¿qué hiperparámetro regula el tamaño del paso de actualización?

- a) Tasa de aprendizaje.
- b) Tamaño del vocabulario.
- c) Longitud de la etiqueta.
- d) Número de dimensiones del cuadro de mando.

**82.** Un servidor MCP publica una plantilla reutilizable para redactar actas con varios campos. ¿Qué tipo de capacidad ofrece?

- a) Un prompt.
- b) Una herramienta para modificar archivos.
- c) Un recurso que contiene el texto de un acta ya escrita.
- d) Un nuevo modelo de lenguaje.

**83.** ¿Qué familia de modelos de pesos descargables desarrolla OpenAI?

- a) Llama.
- b) gpt-oss.
- c) Gemma.
- d) Granite.

**84.** ¿Cuál es el orden de las operaciones en ELT?

- a) Transformación, extracción y carga.
- b) Extracción, carga y transformación.
- c) Extracción, transformación y carga.
- d) Carga, transformación y extracción.

**85.** Un modelo asigna probabilidades 0,45, 0,35, 0,15 y 0,05 a cuatro tokens. ¿Qué token elige la decodificación voraz?

- a) Uno equiprobable entre los cuatro.
- b) El de probabilidad 0,35.
- c) El de probabilidad 0,05.
- d) El de probabilidad 0,45.

**86.** Durante el entrenamiento existen varios lotes. Se completa una época y comienza la segunda. ¿Qué ha pasado?

- a) El modelo ha recorrido una vez todo el conjunto de entrenamiento.
- b) El modelo ha procesado un solo lote en total.
- c) El modelo ha usado una sola vez el conjunto de prueba para actualizar pesos.
- d) El modelo ya está en inferencia y no ajusta parámetros.

**87.** ¿Qué finalidad tiene la carga progresiva de habilidades?

- a) Reentrenar el modelo al instalar cada habilidad.
- b) Cargar los recursos de todas las habilidades al inicio de cada ejecución.
- c) Conceder automáticamente permisos de escritura al agente.
- d) Consultar inicialmente metadatos y cargar instrucciones y recursos cuando sean necesarios.

**88.** Cuando un modelo genera una llamada estructurada a una función externa, ¿quién debe validar los argumentos y ejecutar la operación autorizada?

- a) La función softmax.
- b) El tokenizador por sí solo.
- c) La aplicación que integra la herramienta.
- d) El modelo mediante la mera generación de texto.

**89.** ¿Qué institución española desarrolla la familia de modelos Salamandra?

- a) CERN.
- b) Barcelona Supercomputing Center (BSC-CNS).
- c) Allen Institute for AI.
- d) Technology Innovation Institute.

**90.** ¿Qué finalidad tiene la caché KV en la generación autorregresiva?

- a) Almacenar permanentemente el conocimiento de todas las conversaciones.
- b) Reutilizar cálculos de claves y valores de atención de tokens anteriores.
- c) Sustituir los pesos entrenados por datos recuperados.
- d) Reducir a cero la memoria necesaria para secuencias largas.

**91.** ¿Qué función realiza un tokenizador de un modelo de lenguaje?

- a) Selecciona los documentos autorizados de una base de datos.
- b) Verifica la verdad de las afirmaciones.
- c) Ajusta los pesos durante cada consulta.
- d) Transforma el texto en identificadores del vocabulario.

**92.** ¿Qué métrica resulta especialmente útil al evaluar un agente que realiza operaciones externas?

- a) Número de palabras de cada respuesta como único criterio.
- b) Cantidad de parámetros sin considerar la tarea.
- c) Proporción de tareas completadas con herramientas y argumentos correctos y autorizados.
- d) Temperatura media del modelo.

**93.** ¿Qué medida reduce el riesgo de bucles de ejecución de un agente?

- a) Aumentar indefinidamente el contexto.
- b) Ejecutar nuevamente todas las acciones sin comprobar resultados.
- c) Eliminar los controles de errores.
- d) Límites de pasos, tiempo y presupuesto, con condiciones de parada.

**94.** Un agente tiene autorización para registrar una solicitud en una aplicación externa mediante MCP. ¿Qué capacidad permite pedir esa operación?

- a) Una herramienta.
- b) Una plantilla de interacción.
- c) Un recurso de solo lectura.
- d) El ajuste fino del modelo.

**95.** Un modelo obtiene resultados excelentes en entrenamiento, pero claramente peores en datos independientes de la misma población. ¿Qué problema sugiere?

- a) Replicación síncrona.
- b) Tokenización incorrecta.
- c) Infraajuste.
- d) Sobreajuste.

**96.** Con 30 verdaderos positivos, 50 verdaderos negativos, 10 falsos positivos y 10 falsos negativos, ¿cuál es la precisión (precision)?

- a) 60 %.
- b) 83,33 %.
- c) 75 %.
- d) 80 %.

**97.** En un proyecto de almacenamiento analítico se propone un data lake. Señale la afirmación correcta sobre el tipo de datos que puede conservar.

- a) Conserva los datos como nodos y relaciones de un único modelo de grafos.
- b) Permite conservar datos de diferentes formatos y estructuras.
- c) Exige que todas las fuentes se conviertan previamente en un único esquema relacional normalizado.
- d) Solo almacena dimensiones de cubos.

**98.** ¿Qué caracteriza a un modelo frontera (frontier model) de inteligencia artificial?

- a) Publica sus pesos bajo licencia MIT como requisito de esa categoría.
- b) Se clasifica por el despliegue en plataformas de nube pública.
- c) Debe pertenecer a una arquitectura distinta de Transformer.
- d) Se sitúa entre los modelos de capacidades más avanzadas de su momento.

**99.** ¿Qué riesgo describe la incorporación maliciosa de ejemplos manipulados a los datos de entrenamiento?

- a) Infraajuste por definición.
- b) Fragmentación de memoria.
- c) Envenenamiento de datos.
- d) Inyección de instrucciones en el contexto de la inferencia.

**100.** ¿Qué abarca la ingeniería de contexto además de la formulación de prompts?

- a) La selección y organización de historial, datos recuperados, herramientas y estado.
- b) Solo la elección de la fuente tipográfica de la respuesta.
- c) El ajuste de los pesos del modelo con datos del dominio.
- d) La sustitución del control de acceso por instrucciones de texto.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | D | 26 | B | 51 | A | 76 | C |
| 2 | A | 27 | C | 52 | D | 77 | C |
| 3 | D | 28 | C | 53 | C | 78 | A |
| 4 | C | 29 | B | 54 | C | 79 | A |
| 5 | D | 30 | D | 55 | B | 80 | B |
| 6 | B | 31 | B | 56 | C | 81 | A |
| 7 | B | 32 | A | 57 | A | 82 | A |
| 8 | D | 33 | D | 58 | C | 83 | B |
| 9 | A | 34 | D | 59 | C | 84 | B |
| 10 | A | 35 | B | 60 | A | 85 | D |
| 11 | B | 36 | C | 61 | D | 86 | A |
| 12 | A | 37 | D | 62 | A | 87 | D |
| 13 | A | 38 | A | 63 | C | 88 | C |
| 14 | A | 39 | A | 64 | B | 89 | B |
| 15 | A | 40 | C | 65 | D | 90 | B |
| 16 | B | 41 | A | 66 | B | 91 | D |
| 17 | C | 42 | C | 67 | B | 92 | C |
| 18 | D | 43 | C | 68 | B | 93 | D |
| 19 | B | 44 | D | 69 | C | 94 | A |
| 20 | D | 45 | B | 70 | B | 95 | D |
| 21 | D | 46 | C | 71 | D | 96 | C |
| 22 | C | 47 | C | 72 | B | 97 | B |
| 23 | D | 48 | D | 73 | D | 98 | D |
| 24 | B | 49 | A | 74 | A | 99 | C |
| 25 | B | 50 | C | 75 | A | 100 | A |
