# Tema 6. Fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación. Uso responsable y riesgos. Inteligencia de negocio y cuadros de mando. OLTP y OLAP.

**Bloque II. Tecnología básica**

## 1. Fundamentos de inteligencia artificial

### 1.1. Concepto y clasificación

<mark>La <u>inteligencia artificial</u> (IA) comprende métodos computacionales capaces de inferir, aprender, percibir, generar contenido, recomendar o tomar decisiones. Un sistema de IA transforma entradas en resultados mediante reglas, modelos o combinaciones de técnicas.</mark>

| Concepto | Característica |
| --- | --- |
| <mark>IA simbólica</mark> | <mark>Conocimiento explícito, reglas e inferencia.</mark> |
| <mark>Aprendizaje automático (ML, Machine Learning)</mark> | <mark>Ajuste de modelos a partir de datos o experiencia.</mark> |
| <mark>Aprendizaje profundo (DL, Deep Learning)</mark> | <mark>Redes neuronales con múltiples capas.</mark> |
| <mark>IA generativa</mark> | <mark>Genera contenido a partir de patrones aprendidos.</mark> |
| <mark>IA discriminativa</mark> | <mark>Clasifica o predice resultados a partir de entradas.</mark> |
| <mark>IA estrecha o débil (ANI, Artificial Narrow Intelligence)</mark> | <mark>Especializada en tareas o ámbitos concretos.</mark> |
| <mark>IA general (AGI, Artificial General Intelligence)</mark> | <mark>Capacidad general para resolver tareas diversas; concepto distinto de un modelo de propósito general.</mark> |
| <mark>Superinteligencia (ASI, Artificial Superintelligence)</mark> | <mark>Capacidad hipotética superior a la humana en amplios ámbitos.</mark> |

IA fuerte: concepto histórico asociado a la posibilidad de auténtica comprensión o capacidades mentales; no es una propiedad demostrada por la generación de respuestas. ML es una familia de técnicas de IA; DL es una familia de ML. La IA generativa no se limita a redes neuronales.

Alan Turing propuso en 1950 el juego de imitación (prueba de Turing), basado en la capacidad de mantener una conversación indistinguible de la humana. John McCarthy impulsó la denominación Artificial Intelligence en la propuesta del encuentro de Dartmouth, celebrado en 1956.

### 1.2. Sistemas expertos, razonamiento y búsqueda

Un <mark><u>sistema experto</u></mark> clásico comprende <mark>base de conocimiento (reglas), base de hechos y motor de inferencia</mark>. <mark>Encadenamiento hacia delante: parte de hechos y aplica reglas</mark>; <mark>hacia atrás: parte de una hipótesis y busca hechos que la justifiquen</mark>.

| Técnica | Función |
| --- | --- |
| <mark>Búsqueda en espacio de estados</mark> | <mark>Explora estados y acciones para hallar soluciones.</mark> |
| <mark>Heurística</mark> | <mark>Orienta la búsqueda mediante estimaciones.</mark> |
| <mark>Lógica difusa (fuzzy logic)</mark> | <mark>Grados de pertenencia entre 0 y 1, distintos de probabilidades.</mark> |
| <mark>Algoritmo genético</mark> | <mark>Optimiza soluciones mediante selección, cruzamiento y mutación.</mark> |
| <mark>Redes bayesianas</mark> | <mark>Grafos dirigidos acíclicos que representan dependencias probabilísticas.</mark> |

## 2. Aprendizaje automático

### 2.1. Modalidades y tareas

| Modalidad | Señal de aprendizaje | Aplicación |
| --- | --- | --- |
| <mark>Supervisado</mark> | <mark>Ejemplos con resultado conocido.</mark> | <mark>Clasificación y regresión.</mark> |
| <mark>No supervisado</mark> | <mark>Sin etiquetas de objetivo.</mark> | <mark>Clustering y reducción dimensional.</mark> |
| <mark>Semisupervisado</mark> | <mark>Datos etiquetados y no etiquetados.</mark> | <mark>Clasificación con pocas etiquetas.</mark> |
| <mark>Autosupervisado</mark> | <mark>Objetivos derivados de los propios datos.</mark> | <mark>Preentrenamiento de modelos de lenguaje.</mark> |
| <mark>Por refuerzo (RL, Reinforcement Learning)</mark> | <mark>Recompensas por acciones en un entorno.</mark> | <mark>Aprendizaje de políticas de decisión.</mark> |

<mark>La clasificación predice una categoría</mark> (por ejemplo, correo deseado o no deseado); <mark>la regresión estima un valor numérico</mark> (por ejemplo, el tiempo de tramitación de una solicitud). El agrupamiento (clustering) reúne datos semejantes sin categorías predefinidas, mientras que la detección de anomalías identifica observaciones que se apartan del comportamiento habitual. En el aprendizaje por refuerzo, un agente observa el estado del entorno, elige una acción y recibe una recompensa. La política determina cómo selecciona las acciones.

![Nube de puntos: aprendizaje supervisado con clases conocidas representadas por círculos y cuadrados; clustering no supervisado con grupos inferidos.](../../recursos/imagenes/aprendizaje-clasificacion-clustering.svg)

### 2.2. Algoritmos representativos

| Algoritmo | Finalidad |
| --- | --- |
| <mark>Regresión lineal</mark> | <mark>Predicción numérica mediante una relación lineal.</mark> |
| <mark>Regresión logística</mark> | <mark>Clasificación mediante probabilidades; sigmoide en el caso binario.</mark> |
| <mark>Naive Bayes</mark> | <mark>Clasificación probabilística con hipótesis de independencia condicional de atributos.</mark> |
| <mark>Árbol de decisión</mark> | <mark>Decisiones sucesivas mediante condiciones sobre atributos.</mark> |
| <mark>Random Forest</mark> | <mark>Conjunto de árboles de decisión con aleatoriedad; combina predicciones.</mark> |
| <mark>SVM (Support Vector Machine)</mark> | <mark>Clasificación mediante separación de margen máximo; admite extensiones.</mark> |
| <mark>k-NN (k-Nearest Neighbors)</mark> | <mark>Clasifica o estima según los k vecinos más próximos.</mark> |
| <mark>k-means</mark> | <mark>Agrupa alrededor de k centroides.</mark> |
| <mark>DBSCAN (Density-Based Spatial Clustering of Applications with Noise)</mark> | <mark>Agrupa por densidad y detecta ruido sin fijar k.</mark> |
| <mark>PCA (Principal Component Analysis)</mark> | <mark>Reducción dimensional mediante componentes de máxima varianza.</mark> |

<mark>Bagging combina modelos entrenados sobre distintas muestras de los datos para reducir la variabilidad de las predicciones.</mark> Boosting construye modelos sucesivos que intentan corregir los errores de los anteriores. Random Forest combina árboles de decisión mediante muestreo y selección aleatoria de características; AdaBoost y gradient boosting son técnicas de boosting. Aunque sus nombres se parecen, k-NN utiliza vecinos etiquetados para predecir una clase o un valor, mientras que k-means agrupa datos sin etiquetas.

### 2.3. Ciclo de vida y evaluación

<mark>Ciclo de vida: definición de finalidad → preparación de datos → entrenamiento → validación y ajuste → prueba independiente → despliegue e inferencia → monitorización y, cuando proceda, revisión y reentrenamiento.</mark>

| Concepto | Función |
| --- | --- |
| <mark>Característica (feature)</mark> | <mark>Variable de entrada del modelo.</mark> |
| <mark>Etiqueta (label)</mark> | <mark>Resultado objetivo conocido.</mark> |
| <mark>Parámetro</mark> | <mark>Valor aprendido, como un peso.</mark> |
| <mark>Hiperparámetro</mark> | <mark>Configuración del entrenamiento o modelo, como tasa de aprendizaje o k.</mark> |
| <mark>Entrenamiento</mark> | <mark>Ajusta parámetros a partir de datos.</mark> |
| <mark>Validación</mark> | <mark>Selecciona configuraciones e hiperparámetros.</mark> |
| <mark>Prueba (test)</mark> | <mark>Evalúa el modelo final con datos independientes de su selección.</mark> |
| <mark>Inferencia</mark> | <mark>Aplica el modelo entrenado a nuevas entradas.</mark> |

Preparación de datos: limpieza, tratamiento de ausencias, codificación de categorías y escalado. Normalización min-max: lleva valores a un intervalo; estandarización: resta media y divide por desviación típica. Ajustar transformaciones con datos de entrenamiento.

Sobreajuste (overfitting): buen resultado en entrenamiento y mala generalización. La regularización limita la complejidad mediante restricciones o penalizaciones; la validación cruzada ayuda a detectar el sobreajuste. Infraajuste (underfitting): modelo insuficiente incluso en entrenamiento.

La <mark><u>deriva de datos</u> (data drift)</mark> ocurre cuando <mark>cambia la distribución de las variables de entrada</mark>. En la <mark><u>deriva de concepto</u> (concept drift)</mark> <mark>cambia la relación entre las entradas y el resultado</mark> que se quiere predecir. Por ejemplo, con expedientes de características similares, una reorganización puede cambiar la duración habitual de su tramitación.

La <u>fuga de datos</u> (data leakage) aparece cuando el ajuste aprovecha información que debería quedar fuera. Puede ocurrir si se emplea como entrada un dato posterior al resultado que se quiere predecir o si se calculan parámetros de preprocesamiento con el conjunto de prueba. Por ejemplo, al estandarizar variables se calculan la media y la desviación típica solo en entrenamiento y se aplican esos mismos valores a validación y prueba.

### 2.4. Métricas

<mark>En un filtro de correo, un verdadero positivo es un mensaje no deseado detectado; un falso positivo, un correo legítimo que se bloquea; un falso negativo, un mensaje no deseado que se deja pasar. Un verdadero negativo es un correo legítimo que se entrega.</mark>

| Métrica | Qué mide |
| --- | --- |
| <mark>Exactitud (accuracy)</mark> | <mark>Aciertos entre todos los casos.</mark> |
| <mark>Precisión (precision)</mark> | <mark>Aciertos entre los casos marcados como positivos.</mark> |
| <mark>Sensibilidad (recall)</mark> | <mark>Positivos detectados entre todos los positivos reales.</mark> |
| <mark>Especificidad</mark> | <mark>Negativos bien identificados entre todos los negativos reales.</mark> |
| <mark>F1</mark> | <mark>Media armónica de precisión y sensibilidad; penaliza que una de ellas sea baja.</mark> |

Si hay 10 mensajes no deseados y el filtro marca 12, de los que 9 lo son, la precisión es 9/12 (75 %) y la sensibilidad es 9/10 (90 %). Un sistema que no marca ninguno puede tener una exactitud alta si el correo no deseado es poco frecuente, pero su sensibilidad será cero si existe al menos un positivo real.

La curva ROC compara sensibilidad y tasa de falsos positivos al variar el umbral; el área bajo la curva (AUC) resume la discriminación. En regresión, MAE promedia errores absolutos; MSE promedia errores al cuadrado y RMSE devuelve el resultado a las unidades de la variable.

## 3. Redes neuronales y deep learning

### 3.1. Neurona y arquitectura

Una <mark><u>neurona artificial</u></mark> calcula una <mark>suma de entradas ponderadas más un sesgo</mark> y aplica una <mark>función de activación</mark>. <mark>Perceptrón: unidad clásica de clasificación lineal</mark> con activación umbral. Una red combina <mark>capas de entrada, ocultas y salida</mark>; el <mark>aprendizaje profundo utiliza múltiples capas</mark>.

| Activación | Función |
| --- | --- |
| <mark>Umbral</mark> | <mark>Salida discreta según un límite.</mark> |
| <mark>Sigmoide (sigmoid)</mark> | <mark>Salida entre 0 y 1.</mark> |
| <mark>Tangente hiperbólica (tanh)</mark> | <mark>Salida entre −1 y 1.</mark> |
| <mark>ReLU (Rectified Linear Unit)</mark> | <mark>Máximo entre 0 y la entrada.</mark> |
| <mark>Softmax</mark> | <mark>Transforma un vector de puntuaciones en probabilidades normalizadas.</mark> |

Ejemplo: si la suma ponderada más el sesgo vale −2, ReLU devuelve 0; si vale 2, devuelve 2.

![Red neuronal densa ilustrativa con tres entradas, dos capas ocultas y dos salidas; las conexiones representan pesos.](../../recursos/imagenes/red-neuronal-capas.svg)

### 3.2. Entrenamiento e inferencia

1. <mark>Propagación hacia delante: calcula predicciones.</mark>
2. Función de pérdida: mide discrepancia respecto al objetivo.
3. <mark>Retropropagación (backpropagation): calcula los gradientes: indican cómo cambia la pérdida al variar los parámetros. No actualiza los pesos por sí sola.</mark>
4. Optimizador: actualiza pesos y sesgos; la tasa de aprendizaje (learning rate) controla el tamaño del paso.

<mark>Lote (batch): conjunto de ejemplos procesados en una iteración. Época (epoch): recorrido completo por los datos de entrenamiento. Inferencia: utiliza los parámetros entrenados sin ajustarlos ordinariamente.</mark>

SGD (Stochastic Gradient Descent): descenso de gradiente estocástico; Adam: optimizador con tasas adaptativas. Dropout: desactiva aleatoriamente unidades durante el entrenamiento para regularizar.

### 3.3. Familias de redes

| Arquitectura | Característica |
| --- | --- |
| <mark>MLP (Multilayer Perceptron)</mark> | <mark>Red de capas conectadas para transformar entradas.</mark> |
| <mark>CNN (Convolutional Neural Network)</mark> | <mark>Filtros aprendidos, detección de patrones locales.</mark> |
| <mark>RNN (Recurrent Neural Network)</mark> | <mark>Secuencias mediante estado recurrente.</mark> |
| <mark>LSTM (Long Short-Term Memory)</mark> | <mark>Variante recurrente con mecanismos de memoria y compuertas.</mark> |
| <mark>Transformer</mark> | <mark>Atención entre posiciones de una secuencia.</mark> |
| <mark>Autoencoder</mark> | <mark>Codifica y reconstruye datos; aprende representaciones.</mark> |
| <mark>GAN (Generative Adversarial Network)</mark> | <mark>Generador y discriminador entrenados de forma adversaria.</mark> |
| <mark>Difusión</mark> | <mark>Generación mediante eliminación progresiva de ruido aprendido.</mark> |

## 4. IA generativa y modelos de lenguaje

### 4.1. Modelos y arquitectura

Un <u>modelo de lenguaje de gran tamaño</u> (LLM, Large Language Model) aprende patrones lingüísticos. Los modelos fundacionales se preentrenan sobre grandes conjuntos de datos y pueden adaptarse a múltiples tareas. Los modelos pequeños de lenguaje (SLM, Small Language Model) suelen requerir menos recursos; no existe un umbral universal.

| Familia o técnica | Característica |
| --- | --- |
| <mark>BERT (Bidirectional Encoder Representations from Transformers)</mark> | <mark>Codificador bidireccional; comprensión y representación de texto.</mark> |
| <mark>GPT (Generative Pre-trained Transformer)</mark> | <mark>Generación autorregresiva mediante decodificador causal.</mark> |
| <mark>Encoder-decoder</mark> | <mark>Codifica entrada y genera salida; ejemplo: T5.</mark> |
| <mark>MoE (Mixture of Experts)</mark> | <mark>Activa un subconjunto de expertos por entrada mediante un enrutador.</mark> |
| <mark>Multimodal</mark> | <mark>Procesa o genera diferentes modalidades, como texto, imagen y audio.</mark> |
| <mark>Modelo de razonamiento</mark> | <mark>Optimizado para tareas de varios pasos mediante entrenamiento o inferencia específicos.</mark> |

<mark>El tokenizador divide el texto en unidades llamadas tokens y les asigna identificadores numéricos. Un token puede ser una palabra, una parte de ella o un símbolo.</mark> Un embedding es un vector numérico que representa información; permite comparar, por ejemplo, textos con significados semejantes. <mark>El Transformer utiliza mecanismos de atención para relacionar tokens y representa su posición en la secuencia.</mark> En la generación autorregresiva con atención causal, cada posición puede utilizar su propio contenido y el de las posiciones anteriores, pero no el de las posteriores.

![Ejemplo de división de texto en tokens, identificadores simbólicos y vectores de embeddings, sin asumir un vocabulario real.](../../recursos/imagenes/tokenizacion-embeddings.svg)

La atención calcula tres representaciones: <mark>consulta (Q, query), clave (K, key) y valor (V, value)</mark>. La consulta de una posición se compara con las claves de las posiciones permitidas para asignar pesos; <mark>los valores se combinan según esos pesos</mark>. Así se incorpora información relevante del contexto a cada posición.

En una mezcla dispersa de expertos (MoE), un enrutador aprendido selecciona uno o varios expertos para cada token. <mark>Los parámetros activos por token son menos que los totales</mark>, lo que puede reducir el cómputo respecto a un modelo denso de tamaño similar. El ahorro de memoria no es equivalente: deben almacenarse o mantenerse accesibles también los expertos no seleccionados.

En el <mark><u>preentrenamiento autorregresivo</u></mark>, el modelo ve un fragmento, <mark>predice el token que le sigue y compara la predicción con el token real.</mark> La diferencia orienta el ajuste de los parámetros. <mark>Es autosupervisado porque el objetivo sale del propio texto</mark>, sin etiquetarlo a mano.

En la generación, el modelo asigna puntuaciones (logits) al vocabulario; softmax las transforma en probabilidades. El método de decodificación elige un token, lo añade al contexto y repite el paso hasta que se alcanza el fin o un límite. Producir una continuación probable no equivale a comprobar los hechos que contiene.

### 4.2. Adaptación, prompts y recuperación

| Técnica | Finalidad |
| --- | --- |
| <mark>Prompt</mark> | <mark>Instrucción y datos de entrada.</mark> |
| <mark>Prompt de sistema (system prompt)</mark> | <mark>Instrucciones generales de la aplicación: rol, reglas y formato de respuesta.</mark> |
| <mark>Zero-shot / few-shot</mark> | <mark>Resolver una tarea sin ejemplos o con pocos ejemplos en el contexto.</mark> |
| <mark>Fine-tuning</mark> | <mark>Ajuste adicional de parámetros de un modelo preentrenado.</mark> |
| <mark>Transfer learning</mark> | <mark>Reutiliza conocimiento de un modelo previamente entrenado.</mark> |
| <mark>LoRA (Low-Rank Adaptation)</mark> | <mark>Ajuste eficiente mediante matrices de bajo rango; conserva los pesos base.</mark> |
| <mark>RLHF (Reinforcement Learning from Human Feedback)</mark> | <mark>Aprendizaje por refuerzo a partir de preferencias humanas.</mark> |
| <mark>Destilación de conocimiento (knowledge distillation)</mark> | <mark>Entrena un modelo estudiante para imitar las respuestas o representaciones de un modelo maestro.</mark> |
| <mark>RAG (Retrieval-Augmented Generation)</mark> | <mark>Recupera información externa y la incorpora al contexto.</mark> |

El prompt de sistema establece el comportamiento general, mientras que el mensaje del usuario plantea la tarea concreta. En aplicaciones con jerarquía de instrucciones, <mark>las instrucciones de sistema tienen prioridad sobre las del usuario</mark>; esa prioridad no constituye por sí sola un control de seguridad. La <mark>cadena de pensamiento (CoT, Chain of Thought)</mark> es una técnica que favorece la <mark>resolución mediante pasos intermedios</mark> antes del resultado. Puede ayudar en problemas de varios pasos, pero no garantiza aciertos ni que la explicación refleje el proceso interno real.

En la destilación, el estudiante suele ser más ligero que el maestro. Puede aprender de su distribución de probabilidades y no solo de la clase más probable, con el objetivo de conservar parte de su capacidad y reducir el coste de inferencia. <mark>La destilación implica entrenamiento; la cuantización reduce la precisión numérica</mark> y el RAG incorpora información al contexto sin necesidad de reentrenar.

<mark>RAG: consulta → recuperación de documentos o fragmentos (p. ej., mediante embeddings e índice vectorial) → contexto → generación. No exige reentrenar ni modificar pesos; tampoco garantiza exactitud.</mark>

![Arquitectura RAG: pregunta, búsqueda de fragmentos en un índice y generación con contexto recuperado; no requiere reentrenar el modelo.](../../recursos/imagenes/rag-recuperacion-contexto.svg)

### 4.3. Contexto, memoria y generación

<mark>Ventana de contexto: máximo de tokens procesables conjuntamente.</mark> Puede existir un presupuesto compartido de entrada y salida y un límite independiente de generación. <mark>Instrucciones, historial, documentos y resultados de herramientas consumen contexto.</mark> Un token no equivale a una cantidad fija de palabras.

![En una ventana conjunta, los tokens de instrucciones, historial, datos recuperados y entrada actual ocupan parte del presupuesto. El resto queda disponible para la salida.](../../recursos/imagenes/ventana-contexto-tokens.svg)

Ejemplo: ventana conjunta de 8 192 tokens; instrucciones 500, historial 2 000, documentos 4 000 → 1 692 tokens disponibles para generación y resto de contexto. Si se supera el límite, la aplicación puede rechazar, recortar, resumir o recuperar contenido seleccionado. Contexto extenso no garantiza recuperar todos los detalles. Fecha de corte del conocimiento: referencia temporal de la información aprendida durante el entrenamiento; distinta de la ventana de contexto y la memoria persistente. Incorporar datos al contexto no actualiza los pesos.

| Parámetro | Efecto |
| --- | --- |
| <mark>Decodificación voraz (greedy)</mark> | <mark>Selecciona el token de mayor probabilidad.</mark> |
| <mark>Temperatura</mark> | <mark>En el muestreo, divide los logits por un factor positivo antes de aplicar softmax. Al reducirlo, aumenta la probabilidad del token mejor puntuado si hay un máximo único.</mark> |
| <mark>Top-k</mark> | <mark>Restringe a los k tokens más probables.</mark> |
| <mark>Top-p</mark> | <mark>Conserva los tokens en orden de probabilidad decreciente hasta alcanzar el umbral acumulado.</mark> |
| <mark>Límite de salida</mark> | <mark>Restringe tokens generados.</mark> |
| <mark>Secuencia de parada</mark> | <mark>Finaliza al aparecer una secuencia definida, si se admite.</mark> |

Temperatura baja no garantiza verdad ni reproducibilidad absoluta. Ingeniería de prompts: formulación de entradas e instrucciones. Ingeniería de contexto: selección y organización de instrucciones, historial, datos recuperados, resultados y estado.

## 5. Agentes y tecnologías asociadas

### 5.1. Componentes, autonomía y memoria

<mark>Un <u>agente de IA</u> percibe un entorno, selecciona acciones orientadas a un objetivo y adapta su ejecución según resultados. Puede integrar reglas, búsqueda, ML o LLM. El modelo no es el agente completo.</mark>

**Ciclo de decisión y actuación de un agente**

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
    A["Objetivo y contexto"] --> B["Agente: observa y planifica"]
    B --> C{"¿Objetivo alcanzado?"}
    C -->|Sí| G["Resultado verificado"]
    C -->|No| D["Selecciona una acción"]
    D --> E{"¿Acción autorizada?"}
    E -->|No| H["Solicita autorización o se detiene"]
    E -->|Sí| F["Ejecuta y observa el resultado"]
    F --> B
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,F categoria;
    class G,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Componente | Función |
| --- | --- |
| <mark>Objetivo e instrucciones</mark> | <mark>Finalidad y restricciones.</mark> |
| <mark>Modelo o mecanismo de decisión</mark> | <mark>Interpreta observaciones y propone acciones.</mark> |
| <mark>Planificación</mark> | <mark>Organiza pasos y dependencias.</mark> |
| <mark>Memoria de trabajo</mark> | <mark>Estado de la tarea, resultados y pasos pendientes.</mark> |
| <mark>Memoria persistente</mark> | <mark>Datos autorizados conservados entre sesiones.</mark> |
| <mark>Herramientas</mark> | <mark>Consultas y operaciones externas.</mark> |
| <mark>Agent harness</mark> | <mark>Entorno de ejecución: bucle, contexto, herramientas, permisos y verificación.</mark> |

Workflow: secuencia de etapas predeterminada. Agente: planificación parcialmente dinámica. Sistema multiagente: varios agentes coordinados mediante orquestación (gestión de tareas, dependencias, resultados y errores) y delegación. La autonomía admite distintos niveles de aprobación y límites de tiempo, pasos y recursos.

### 5.2. Herramientas, skills e instrucciones de proyecto

<mark>Tool calling o function calling:</mark> la aplicación presenta herramientas y esquemas de argumentos; <mark>el modelo propone una llamada; la aplicación valida argumentos y permisos, ejecuta la operación y devuelve el resultado.</mark> Una llamada estructurada no constituye ejecución ni autorización.

| Tecnología | Función |
| --- | --- |
| <mark>API (Application Programming Interface)</mark> | <mark>Interfaz de comunicación entre programas.</mark> |
| <mark>Skill</mark> | <mark>Procedimiento reutilizable con instrucciones y recursos especializados.</mark> |
| <mark>`SKILL.md`</mark> | <mark>Archivo obligatorio de Agent Skills; cabecera YAML con `name` y `description`.</mark> |
| <mark>`AGENTS.md`</mark> | <mark>Instrucciones de trabajo para agentes en un proyecto: estructura, pruebas y restricciones.</mark> |
| <mark>MCP (Model Context Protocol)</mark> | <mark>Conecta aplicaciones de IA con herramientas y fuentes de contexto.</mark> |
| <mark>A2A (Agent2Agent)</mark> | <mark>Comunicación y delegación entre sistemas agénticos independientes.</mark> |

Una skill puede incluir `references/`, `scripts/` y `assets/`. Carga progresiva: consultar metadatos primero e instrucciones y recursos cuando resulten necesarios. `AGENTS.md` puede concretar instrucciones por directorio según implementación. Estos archivos no conceden permisos.

### 5.3. Model Context Protocol (MCP)

<mark>Protocolo abierto cliente-servidor. Host: aplicación que administra clientes y controla acceso; cliente: mantiene conexión con un servidor; servidor: ofrece capacidades locales o remotas.</mark> Un servidor puede encapsular API, archivos o bases de datos.

| Capacidad del servidor | Función | Ejemplo |
| --- | --- | --- |
| <mark>Herramientas (tools)</mark> | <mark>Ejecutar una operación externa, con los permisos concedidos.</mark> | <mark>Registrar una solicitud.</mark> |
| <mark>Recursos (resources)</mark> | <mark>Proporcionar datos identificables para el contexto.</mark> | <mark>Leer el texto de un documento.</mark> |
| <mark>Plantillas de interacción (prompts)</mark> | <mark>Reutilizar instrucciones preparadas para una tarea.</mark> | <mark>Redactar un acta a partir de campos.</mark> |

Mensajes: JSON-RPC 2.0. En una sesión inicializada, `tools/list` solicita las herramientas anunciadas por el servidor. La respuesta a una petición conserva su `id` para que el cliente pueda correlacionarlas. Transportes principales: stdio (entrada y salida estándar) y Streamable HTTP. A2A complementa MCP en la comunicación entre agentes.

![Host de IA con dos clientes MCP conectados a servidores separados de herramientas y documentos; control de permisos en el host.](../../recursos/imagenes/mcp-host-clientes-servidores.svg)

## 6. Herramientas, infraestructura y despliegue

### 6.1. Bibliotecas y herramientas

| Tecnología | Función |
| --- | --- |
| <mark>NumPy</mark> | <mark>Cálculo numérico y matrices.</mark> |
| <mark>pandas</mark> | <mark>Manipulación de datos tabulares.</mark> |
| <mark>scikit-learn</mark> | <mark>Algoritmos ML, preprocesamiento y evaluación.</mark> |
| <mark>SciPy</mark> | <mark>Algoritmos de cálculo científico, por ejemplo estadística y optimización.</mark> |
| <mark>Matplotlib</mark> | <mark>Visualización de datos mediante gráficos.</mark> |
| <mark>Pillow</mark> | <mark>Lectura, transformación y guardado de imágenes.</mark> |
| <mark>TensorFlow</mark> | <mark>Cálculo y entrenamiento de modelos.</mark> |
| <mark>Keras</mark> | <mark>API de alto nivel para redes neuronales.</mark> |
| <mark>PyTorch</mark> | <mark>Tensores, diferenciación automática y redes neuronales.</mark> |
| <mark>Hugging Face</mark> | <mark>Repositorio y bibliotecas de modelos y datasets.</mark> |
| <mark>ONNX (Open Neural Network Exchange)</mark> | <mark>Formato de intercambio de modelos.</mark> |
| <mark>Ollama / llama.cpp</mark> | <mark>Ejecución de modelos compatibles, también local.</mark> |

<mark>TensorFlow: instalación mediante `python -m pip install tensorflow` en entorno Python compatible.</mark>

```python
import tensorflow as tf

print(tf.__version__)
```

| Herramienta agéntica | Desarrollador |
| --- | --- |
| Codex | OpenAI. |
| Claude Code | Anthropic. |
| GitHub Copilot | GitHub (Microsoft). |
| Cursor | Anysphere. |
| OpenCode | Proyecto OpenCode. |

Agentes de programación: analizan repositorios, generan código y utilizan herramientas autorizadas. Ollama pertenece a la capa de inferencia, no es una familia de modelos.

### 6.2. Despliegue y recursos

| Modalidad | Característica |
| --- | --- |
| <mark>Local / on-premises</mark> | <mark>Inferencia en infraestructura propia; control directo, recursos y mantenimiento propios.</mark> |
| <mark>Nube</mark> | <mark>Inferencia remota; capacidad contratada, conectividad y condiciones del servicio.</mark> |
| <mark>Híbrida</mark> | <mark>Combina ejecución local y remota.</mark> |
| <mark>Edge AI</mark> | <mark>Inferencia cerca del origen de datos, con menor dependencia de red.</mark> |

<mark>Lugar de entrenamiento, inferencia y licencia son criterios independientes. Un agente local puede llamar a modelos remotos. IA local no garantiza confidencialidad si utiliza conexiones externas.</mark>

CPU: cálculo general; GPU: paralelismo; NPU (Neural Processing Unit) y TPU (Tensor Processing Unit): aceleración especializada. RAM/VRAM, precisión y contexto condicionan la inferencia. Cuantización: reduce bits por parámetro, con posible pérdida de calidad. Memoria ideal de pesos = parámetros × bits / 8. Para 7 000 millones de parámetros: 16 bits → 14 GB; 8 bits → 7 GB; 4 bits → 3,5 GB. Sin memoria auxiliar ni metadatos.

<mark>La caché KV (Key-Value) conserva las claves y los valores de atención de los tokens ya procesados. Reduce los cálculos repetidos al generar nuevos tokens, a cambio de ocupar memoria. TTFT (Time To First Token) mide el tiempo hasta recibir el primer token; los tokens por segundo indican la velocidad de generación y la latencia total mide el tiempo hasta completar la respuesta.</mark> La memoria de una caché KV convencional aumenta con la longitud de la secuencia y el número de secuencias simultáneas.

MLOps (Machine Learning Operations): automatización, versionado, despliegue, monitorización y mantenimiento de modelos.

### 6.3. Licencias y familias representativas

| Categoría | Característica |
| --- | --- |
| <mark>IA de código abierto (open source AI)</mark> | <mark>Libertades de uso, estudio, modificación y redistribución, con componentes necesarios.</mark> |
| <mark>Pesos disponibles (open weights)</mark> | <mark>Parámetros descargables; código, datos y derechos según licencia.</mark> |
| <mark>Propietaria</mark> | <mark>Componentes o derechos restringidos; acceso mediante API, aplicación o licencia.</mark> |

<mark>Open Source Initiative (OSI), definición Open Source AI 1.0: exige parámetros, código e información sobre datos suficiente para estudiar y modificar el sistema; no necesariamente todos los datos originales.</mark> Pesos descargables, licencia permisiva, gratuidad y código abierto no son equivalentes. Modelo frontera: situado entre los sistemas de capacidades más avanzadas de su momento; no es una clasificación permanente.

| Familia propietaria representativa | Desarrollador | País |
| --- | --- | --- |
| <mark>GPT</mark> | <mark>OpenAI</mark> | <mark>EE. UU.</mark> |
| <mark>Claude</mark> | <mark>Anthropic</mark> | <mark>EE. UU.</mark> |
| <mark>Gemini</mark> | <mark>Google DeepMind</mark> | <mark>Reino Unido / EE. UU.</mark> |
| <mark>Grok</mark> | <mark>xAI</mark> | <mark>EE. UU.</mark> |
| <mark>ERNIE</mark> | <mark>Baidu</mark> | <mark>China</mark> |
| <mark>Nova</mark> | <mark>Amazon (AWS)</mark> | <mark>EE. UU.</mark> |

| Familia con ejemplos de pesos disponibles | Desarrollador | País |
| --- | --- | --- |
| gpt-oss | OpenAI | EE. UU. |
| Llama | Meta | EE. UU. |
| Gemma | Google DeepMind | Reino Unido / EE. UU. |
| DeepSeek | DeepSeek | China |
| Qwen | Alibaba | China |
| GLM | Z.ai | China |
| Kimi | Moonshot AI | China |
| Mistral / Mixtral | Mistral AI | Francia |
| Phi | Microsoft | EE. UU. |
| Granite | IBM | EE. UU. |
| Command | Cohere | Canadá |
| Olmo | Allen Institute for AI (Ai2) | EE. UU. |
| Falcon | Technology Innovation Institute | Emiratos Árabes Unidos |
| Salamandra | Barcelona Supercomputing Center (BSC-CNS) | España |

Las licencias dependen de la versión: gpt-oss y Salamandra tienen ejemplos Apache 2.0; DeepSeek-R1, MIT; Llama y Gemma, condiciones propias. Olmo publica pesos, código, datos y recetas de entrenamiento. Salamandra se relaciona con ALIA, iniciativa pública española de IA. ChatGPT es una aplicación; GPT, una familia de modelos. Google DeepMind combina equipos de origen británico y estadounidense.

## 7. Áreas de aplicación

| Área | Técnicas y usos |
| --- | --- |
| <mark>PLN/NLP (Natural Language Processing)</mark> | <mark>Clasificación de texto, traducción, resumen, análisis de sentimientos.</mark> |
| <mark>NER (Named Entity Recognition)</mark> | <mark>Identificación de entidades como personas, lugares u organizaciones.</mark> |
| <mark>Visión artificial</mark> | <mark>Clasificación, detección de objetos, segmentación de imágenes.</mark> |
| <mark>OCR (Optical Character Recognition)</mark> | <mark>Reconocimiento óptico de caracteres en documentos.</mark> |
| <mark>ASR (Automatic Speech Recognition)</mark> | <mark>Conversión de voz a texto.</mark> |
| <mark>TTS (Text To Speech)</mark> | <mark>Síntesis de voz a partir de texto.</mark> |
| Analítica predictiva | Previsión de demanda, duración o recursos. |
| Recomendación | Selección de elementos según contenido o patrones de usuarios. |
| Ciberseguridad | Detección de anomalías y análisis de alertas. |
| Robótica | Percepción, planificación y control. |
| RPA (Robotic Process Automation) | Automatiza operaciones predefinidas; no requiere ML. |

En la Administración: clasificación de solicitudes, OCR de documentos, accesibilidad, búsqueda de información, apoyo al personal, análisis de servicios y detección de incidencias. <mark>Apoyo a decisiones no equivale a sustitución automática de la competencia administrativa.</mark>

## 8. Uso responsable y riesgos

### 8.1. Riesgos y medidas de control

| Riesgo | Control |
| --- | --- |
| <mark>Sesgo y discriminación</mark> | <mark>Datos representativos y evaluación por grupos.</mark> |
| <mark>Alucinaciones (confabulación): generación de información falsa o inventada con apariencia plausible.</mark> | <mark>Verificar hechos, cálculos, citas y referencias.</mark> |
| <mark>Opacidad</mark> | <mark>Explicabilidad, documentación y trazabilidad.</mark> |
| <mark>Información desactualizada</mark> | <mark>Consultar fuentes vigentes y autorizadas.</mark> |
| <mark>Contexto limitado</mark> | <mark>Seleccionar información relevante; comprobar omisiones.</mark> |
| <mark>Privacidad y confidencialidad</mark> | <mark>Minimización, autorización, cifrado y acceso restringido.</mark> |
| <mark>Propiedad intelectual</mark> | <mark>Verificar licencias y derechos de uso.</mark> |
| Deepfakes | Verificar autenticidad, procedencia y contenido manipulado. |
| Envenenamiento de datos (data poisoning): manipulación maliciosa de los datos de entrenamiento. | Controlar integridad y procedencia de datos de aprendizaje. |
| Ataque adversario | Manipulación de entradas para provocar errores; validar y evaluar robustez. |
| Extracción de modelos | Limitar accesos y consultas abusivas. |
| <mark>Inyección de instrucciones (prompt injection): entradas manipuladas para desviar el comportamiento previsto del sistema.</mark> | <mark>Separar instrucciones autorizadas de datos no confiables.</mark> |
| Dependencia excesiva | Supervisión y verificación humana efectiva. |
| Deriva de rendimiento | Monitorizar y reevaluar. |

<mark>XAI (Explainable Artificial Intelligence): técnicas para explicar resultados o comportamiento de sistemas. Una explicación generada no prueba que refleje el mecanismo interno. Una respuesta segura en apariencia no garantiza calibración ni exactitud. Los modelos requieren herramientas o información externa autorizada para consultar estados reales.</mark>

### 8.2. Seguridad de agentes y evaluación

| Riesgo | Control |
| --- | --- |
| <mark>Inyección directa a través de la petición del usuario</mark> | <mark>Validar entradas y aplicar restricciones fuera del modelo.</mark> |
| <mark>Inyección indirecta desde documentos, web o resultados de herramientas</mark> | <mark>Tratar datos recuperados como no confiables.</mark> |
| <mark>Acciones irreversibles o no autorizadas</mark> | <mark>Validar argumentos, permisos y aprobación previa.</mark> |
| <mark>Privilegios excesivos</mark> | <mark>Mínimo privilegio y separación lectura/escritura.</mark> |
| <mark>Herramientas o skills no confiables</mark> | <mark>Revisar procedencia y limitar capacidades.</mark> |
| <mark>Exfiltración</mark> | <mark>Restringir destinos y datos, proteger credenciales.</mark> |
| <mark>Bucles y errores encadenados</mark> | <mark>Límites de pasos, tiempo y recursos; condiciones de parada.</mark> |
| <mark>Falta de trazabilidad</mark> | <mark>Registro de operaciones y resultados, sin secretos innecesarios.</mark> |

Las evaluaciones de IA generativa (evals) aplican casos de prueba representativos y criterios definidos de antemano. Se repiten tras cambios en instrucciones, modelos, herramientas o datos para detectar regresiones de calidad y seguridad.

<mark>HITL (Human-in-the-loop): intervención humana</mark> en decisiones, autorización o revisión. <mark>Guardrails: controles de entradas, salidas y acciones; sandbox: aislamiento de ejecución.</mark> Evaluación: exactitud factual, fidelidad a fuentes, argumentos y herramientas correctos, cumplimiento de permisos, tasa de éxito de tareas, latencia y recursos.

### 8.3. Gestión organizativa

<mark>NIST AI RMF (Artificial Intelligence Risk Management Framework) 1.0: Govern (gobernar), Map (contextualizar), Measure (medir) y Manage (gestionar). Marco técnico voluntario, distinto de obligaciones legales.</mark>

Uso responsable: seguridad, equidad, transparencia, responsabilidad, privacidad y supervisión humana. Establecer finalidades, herramientas autorizadas y controles de datos. Los resultados generados no son automáticamente hechos verificados ni decisiones administrativas válidas.

## 9. Inteligencia de negocio y cuadros de mando

### 9.1. Sistemas de información y arquitectura BI

<mark>La <u>inteligencia de negocio</u> (BI, Business Intelligence) integra, transforma, analiza y presenta datos para apoyar decisiones. No requiere IA necesariamente.</mark>

| Sistema | Finalidad |
| --- | --- |
| <mark>TPS (Transaction Processing System)</mark> | <mark>Nivel operativo: operaciones cotidianas y transacciones (OLTP).</mark> |
| <mark>MIS (Management Information System)</mark> | <mark>Nivel de gestión: informes periódicos y seguimiento operativo-táctico.</mark> |
| <mark>DSS (Decision Support System)</mark> | <mark>Nivel táctico (corto y medio plazo): apoyo a decisiones mediante modelos, análisis y OLAP.</mark> |
| <mark>EIS (Executive Information System)</mark> | <mark>Nivel estratégico (medio y largo plazo): información agregada, cuadros de mando, estadística y ML.</mark> |

<mark>TPS corresponde al plano transaccional, mientras que MIS, DSS y EIS conforman la vertiente analítica</mark> apoyada en el almacén de datos (data warehouse, DWH), el procesamiento OLAP, la minería de datos y las herramientas de informes y cuadros de mando.

**Flujo de información operativa y analítica**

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
    A[("Sistemas OLTP<br/>Datos operativos")] --> B["Extracción e integración<br/>ETL o ELT"]
    B --> C[("Almacén de datos<br/>Datos integrados e históricos")]
    C --> D["OLAP<br/>Consultas y agregaciones"]
    C --> E["Minería de datos<br/>Búsqueda de patrones"]
    D --> F["Informes e indicadores"]
    E --> F
    F --> G["Apoyo a decisiones"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Elemento | Función |
| --- | --- |
| <mark>Data warehouse (DWH)</mark> | <mark>Almacén integrado e histórico para análisis.</mark> |
| <mark>Data mart</mark> | <mark>Datos para un área o finalidad específica.</mark> |
| <mark>Data lake</mark> | <mark>Repositorio de datos de diversas estructuras y formatos.</mark> |
| <mark>Data lakehouse</mark> | <mark>Combina almacenamiento flexible de un lake con funciones de gestión y análisis propias de un warehouse.</mark> |
| <mark>ODS (Operational Data Store)</mark> | <mark>Datos operativos integrados y actuales.</mark> |
| <mark>Capa semántica</mark> | <mark>Medidas, dimensiones y reglas de negocio coherentes.</mark> |

Características clásicas del DWH según Bill Inmon: orientado a temas, integrado, variante en el tiempo y no volátil. Inmon: enfoque corporativo descendente (top-down); Ralph Kimball: integración de data marts dimensionales mediante dimensiones conformadas (bottom-up).

### 9.2. Integración y herramientas

<mark>ETL (Extract, Transform and Load): extraer, transformar, cargar.</mark> <mark>ELT (Extract, Load and Transform): extraer, cargar, transformar.</mark> Transformación: limpieza, deduplicación, unificación y calidad. <mark>Staging area: almacenamiento intermedio</mark> para preparar datos. <mark>CDC (Change Data Capture): captura cambios</mark> para sincronización incremental.

Minería de datos (data mining): descubre patrones mediante estadística y ML (árboles de decisión, redes neuronales, entre otras técnicas); OLAP explora y agrega datos por dimensiones. KDD (Knowledge Discovery in Databases): proceso de descubrimiento de conocimiento, incluida preparación, minería e interpretación.

| Herramienta | Función |
| --- | --- |
| <mark>Pentaho Data Integration (PDI / Kettle)</mark> | <mark>Herramienta ETL desarrollada en Java.</mark> |
| <mark>SSIS (SQL Server Integration Services)</mark> | <mark>Integración y transformación de datos.</mark> |
| <mark>SSAS (SQL Server Analysis Services)</mark> | <mark>Modelos analíticos tabulares y multidimensionales.</mark> |
| <mark>SSRS (SQL Server Reporting Services)</mark> | <mark>Informes.</mark> |
| <mark>SQL Server Machine Learning Services</mark> | Ejecuta <mark>scripts de Python y R sobre datos relacionales</mark>, para preparar datos y entrenar o aplicar modelos. |
| <mark>Power BI</mark> | <mark>Conexión a DWH y modelos dimensionales para crear modelos semánticos, informes y cuadros de mando.</mark> |
| <mark>Power Query / lenguaje M</mark> | <mark>Conexión y transformación de datos.</mark> |
| <mark>DAX (Data Analysis Expressions)</mark> | <mark>Expresiones para medidas y cálculos analíticos.</mark> |
| <mark>Tableau / Qlik</mark> | <mark>Visualización y análisis de datos.</mark> |

En Machine Learning Services, el paquete <mark>RevoScaleR</mark> de R aporta <mark>transformaciones, resúmenes estadísticos, visualización y modelado</mark> con procesamiento paralelo y por bloques de datos. El paquete revoscalepy es su equivalente para Python; MicrosoftML añade algoritmos de aprendizaje y sqlrutils permite usar scripts R en procedimientos SQL. Machine Learning Services cumple una función distinta de SSIS (integración), SSAS (análisis de modelos) y SSRS (informes).

### 9.3. Modelado dimensional

<mark>Tabla de hechos: medidas y claves de dimensiones. Tabla de dimensiones: atributos descriptivos, filtros y jerarquías. Granularidad: qué representa una fila de hechos.</mark>

**Modelo dimensional en estrella**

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
    A["Hechos: solicitudes<br/>Número, duración"] --- B["Dimensión tiempo"]
    A --- C["Dimensión servicio"]
    A --- D["Dimensión territorio"]
    A --- E["Dimensión canal"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Esquema | Característica |
| --- | --- |
| <mark>Estrella (star)</mark> | <mark>Hechos centrales y dimensiones generalmente desnormalizadas.</mark> |
| <mark>Copo de nieve (snowflake)</mark> | <mark>Dimensiones normalizadas en tablas relacionadas.</mark> |
| <mark>Constelación (galaxy)</mark> | <mark>Varias tablas de hechos con dimensiones compartidas.</mark> |
| <mark>Dimensión auxiliar (outrigger)</mark> | <mark>Referenciada desde otra dimensión, no directamente desde los hechos.</mark> |

Medidas aditivas: sumables en todas las dimensiones pertinentes; semiaditivas: sumables solo en algunas (p. ej., saldo no sumable a través del tiempo); no aditivas: porcentajes y razones que deben recalcularse. SCD (Slowly Changing Dimensions): gestión de cambios históricos en dimensiones; tipo 1 sobrescribe, tipo 2 conserva versiones en nuevas filas, tipo 3 guarda información anterior limitada.

### 9.4. Indicadores y cuadros de mando

<mark>KPI (Key Performance Indicator): indicador clave vinculado a un objetivo. Un dashboard muestra información relevante y permite seguimiento operativo, táctico o estratégico. Elementos: indicador, objetivo, umbral, periodicidad, dimensiones, filtros, fuente y responsable.</mark>

<mark>Ejemplo: 920 solicitudes en plazo de 1 000 evaluables → 92 %. Dos unidades con 90/100 y 60/200 → total 150/300 = 50 %, no media simple de porcentajes. Líneas: evolución temporal; barras: comparación; tablas: detalle.</mark>

BSC (Balanced Scorecard), cuadro de mando integral de Kaplan y Norton: relaciona estrategia, objetivos e indicadores de cuatro perspectivas clásicas: financiera, clientes, procesos internos, aprendizaje y crecimiento. En el sector público se adapta a misión, ciudadanía y recursos. No todo dashboard constituye un BSC.

## 10. Big Data y procesamiento distribuido

### 10.1. Características y tecnologías

Big Data: tratamiento de datos que requieren arquitecturas adecuadas por volumen, velocidad o diversidad. <mark>Cinco V: volumen (cantidad), velocidad (ritmo), variedad (formatos), veracidad (fiabilidad) y valor (utilidad).</mark> No exige IA ni un tamaño fijo.

| Tecnología | Función |
| --- | --- |
| <mark>Hadoop</mark> | <mark>Almacenamiento y procesamiento distribuido.</mark> |
| <mark>HDFS (Hadoop Distributed File System)</mark> | <mark>Ficheros en bloques distribuidos y replicados.</mark> |
| <mark>NameNode</mark> | <mark>Metadatos y espacio de nombres de HDFS.</mark> |
| <mark>DataNode</mark> | <mark>Almacena bloques de HDFS.</mark> |
| <mark>YARN (Yet Another Resource Negotiator)</mark> | <mark>Gestión de recursos y aplicaciones.</mark> |
| <mark>ResourceManager / NodeManager</mark> | <mark>Gestión global y por nodo en YARN.</mark> |
| <mark>MapReduce</mark> | <mark>Procesamiento distribuido por lotes.</mark> |
| <mark>Spark</mark> | <mark>Motor distribuido para lotes y flujos.</mark> |
| <mark>Spark SQL</mark> | <mark>Datos estructurados y consultas SQL.</mark> |
| <mark>Hive / HiveQL</mark> | <mark>Consulta sobre datos distribuidos mediante SQL.</mark> |
| Kafka | Transporte y almacenamiento distribuido de eventos. |
| Flink | Procesamiento distribuido de flujos y lotes. |
| Pig / Pig Latin | Procesamiento de datos; referencia histórica. |
| Mahout | Aprendizaje y cálculo distribuido. |
| Mesos | Gestión de recursos de clúster. |

HDFS: SecondaryNameNode realiza checkpoints de metadatos, no es sustituto automático del NameNode. En Spark, RDD (Resilient Distributed Dataset): colección distribuida tolerante a fallos; DataFrame: datos tabulares distribuidos.

### 10.2. MapReduce y tipos de procesamiento

<mark>Map: genera pares clave-valor; Shuffle: distribuye y agrupa por clave; Reduce: agrega o transforma grupos.</mark> Ejemplo: Informática, Personal, Informática → (Informática, 1), (Personal, 1), (Informática, 1) → Informática = 2, Personal = 1.

Batch: conjuntos delimitados (estadísticas diarias). Streaming: procesamiento de eventos conforme llegan. Kafka conecta productores y consumidores; Spark o Flink procesan datos. NoSQL, almacenamiento distribuido y motores de procesamiento cumplen funciones diferentes.

## 11. OLTP y OLAP

### 11.1. Características

<mark>El <u>procesamiento transaccional en línea</u> (OLTP, Online Transaction Processing) gestiona la operativa cotidiana de un sistema de información mediante transacciones breves, frecuentes y concurrentes.</mark> El <u>procesamiento analítico en línea</u> (OLAP, Online Analytical Processing) consulta grandes volúmenes de datos históricos e integrados para analizar tendencias, comparar indicadores y apoyar la toma de decisiones.

| Aspecto | OLTP | OLAP |
| --- | --- | --- |
| <mark>Finalidad</mark> | <mark>Registrar y actualizar transacciones operativas.</mark> | <mark>Analizar datos históricos, tendencias y agregaciones.</mark> |
| <mark>Usuarios</mark> | <mark>Personal operativo, ciudadanía y aplicaciones de gestión.</mark> | <mark>Analistas, gestores y dirección.</mark> |
| <mark>Datos</mark> | <mark>Actuales, detallados y volátiles.</mark> | <mark>Integrados, históricos, detallados o agregados, no volátiles.</mark> |
| <mark>Operaciones</mark> | <mark>Lecturas y escrituras breves (alta, baja, modificación), muy concurrentes.</mark> | <mark>Lecturas masivas, consultas complejas y agregaciones multidimensionales.</mark> |
| <mark>Volumen por consulta</mark> | <mark>Pocos registros por transacción.</mark> | <mark>Miles o millones de registros agregados.</mark> |
| <mark>Diseño y modelo</mark> | <mark>Normalizado (habitualmente hasta 3FN) para evitar anomalías de actualización.</mark> | <mark>Dimensional (estrella, copo de nieve) o desnormalizado para reducir uniones.</mark> |
| <mark>Integridad y rendimiento</mark> | <mark>Propiedades ACID, baja latencia de escritura, bloqueo fino o control multiversión.</mark> | <mark>Cargas periódicas o incrementales, escaneo masivo y almacenamiento columnar o precalculado.</mark> |
| <mark>Ejemplo</mark> | <mark>Alta o modificación de una solicitud.</mark> | <mark>Solicitudes resueltas por servicio, provincia y año.</mark> |

En producción, las cargas OLTP y OLAP suelen separarse porque las consultas analíticas pesadas consumen memoria, entrada/salida y bloqueos que degradarían la latencia transaccional. Los sistemas OLTP alimentan al almacén analítico mediante procesos ETL, ELT o captura de cambios (CDC), descritos en el apartado 9.2. No obstante, existen arquitecturas HTAP (Hybrid Transactional/Analytical Processing) que combinan ambas cargas sobre datos recientes para reducir el retardo del análisis sin depender exclusivamente de cargas por lotes.

El análisis OLAP se apoya en el <u>cubo OLAP</u> (o hipercubo cuando supera tres dimensiones), una abstracción lógica que organiza <u>medidas</u> numéricas cuantificables (como número de solicitudes o importe) según <u>dimensiones</u> de análisis (como tiempo, servicio o territorio). <mark>En un modelo dimensional subyacente, las medidas proceden de la tabla de hechos y los ejes de segmentación de las tablas de dimensiones (como fechas, zonas geográficas o tipos de usuario).</mark> Cada dimensión contiene miembros concretos y puede estructurarse en jerarquías de agregación (por ejemplo, año → trimestre → mes → día). El cubo es una representación lógica y no exige almacenamiento físico multidimensional.

### 11.2. Modalidades

<mark>Las modalidades de almacenamiento OLAP se diferencian según dónde residen los datos de detalle y las agregaciones precalculadas.</mark>

| Modalidad | Significado y característica |
| --- | --- |
| <mark>MOLAP (Multidimensional OLAP)</mark> | <mark>Copia el detalle y almacena las agregaciones en estructuras multidimensionales propias.</mark> |
| <mark>ROLAP (Relational OLAP)</mark> | <mark>Mantiene el detalle en un SGBD relacional y, si materializa agregaciones, las guarda en tablas o vistas relacionales.</mark> |
| <mark>HOLAP (Hybrid OLAP)</mark> | <mark>Combina ambos almacenamientos; en Analysis Services conserva el detalle en el origen relacional y las agregaciones en estructuras multidimensionales.</mark> |
| WOLAP (Web OLAP) | Acceso a funciones OLAP mediante navegador y tecnologías web. |
| RTOLAP (Real-Time OLAP) | Análisis multidimensional con datos actualizados en tiempo real o casi real. |
| SOLAP (Spatial OLAP) | Análisis multidimensional combinado con datos geográficos y sistemas de información geográfica (SIG). |
| DOLAP (Desktop OLAP) | Análisis en el puesto de escritorio, habitualmente descargando un subconjunto de datos en local. |

MOLAP ofrece tiempos de respuesta muy rápidos en consultas complejas al precalcular y comprimir las agregaciones, aunque exige un procesamiento previo, escala peor con volúmenes masivos de detalle y puede sufrir un crecimiento desproporcionado en cubos muy dispersos. ROLAP aprovecha la escalabilidad del SGBD relacional (esquemas en estrella o copo de nieve, índices y particionado) sin duplicar toda la base, a costa de mayor latencia cuando resuelve uniones y agregaciones en tiempo de ejecución. HOLAP equilibra ambos enfoques al evitar la duplicación completa del detalle sin renunciar a agregaciones multidimensionales rápidas, aunque añade complejidad de administración y sincronización.

Las cuatro últimas modalidades (WOLAP, RTOLAP, SOLAP y DOLAP) describen características de acceso, actualidad, naturaleza espacial o despliegue compatibles con los modelos de almacenamiento principales. En plataformas modernas como Power BI o Analysis Services en modo tabular, el almacenamiento columnar comprimido en memoria RAM permite obtener respuestas rápidas directamente sobre modelos tabulares relacionales.

### 11.3. Operaciones y lenguajes

| Operación | Función |
| --- | --- |
| <mark>Drill-down</mark> | <mark>Descender a mayor detalle dentro de una jerarquía (año → trimestre → mes).</mark> |
| <mark>Roll-up / drill-up</mark> | <mark>Agregar a un nivel superior de la jerarquía.</mark> |
| <mark>Slice</mark> | <mark>Fijar un único valor en una dimensión para obtener un corte del cubo.</mark> |
| <mark>Dice</mark> | <mark>Seleccionar un subconjunto de varios valores o rangos en varias dimensiones.</mark> |
| <mark>Pivot</mark> | <mark>Reorientar los ejes de presentación del análisis.</mark> |
| <mark>Drill-through</mark> | <mark>Acceder a los registros individuales subyacentes a un valor agregado.</mark> |

![Cubo conceptual con dimensiones producto, tiempo y región, y corte slice para un producto que conserva tiempo y región.](../../recursos/imagenes/olap-cubo-slice.svg)

Ejemplo numérico: ventas trimestrales de 12, 18, 15 y 25 unidades. Roll-up calcula el total anual de 70 unidades; drill-down recupera los cuatro valores trimestrales originales, si se conserva ese detalle. En el ejemplo gráfico, un slice fija un producto concreto y reduce la vista a tiempo y región; un dice restringe simultáneamente varios productos, trimestres y regiones. A diferencia de drill-down, que navega por niveles de una jerarquía, drill-through salta del dato agregado a las filas detalladas de la tabla de hechos o del origen. <mark>Cuando se combinan medidas de distintas tablas de hechos mediante dimensiones conformadas se habla de drill-across.</mark>

Para consultar datos analíticos se utilizan extensiones de SQL y lenguajes especializados. En SQL estándar, la cláusula `GROUP BY` admite `ROLLUP` (subtotales jerárquicos y total general), `CUBE` (todas las combinaciones de subtotales) y `GROUPING SETS`, además de funciones ventana con `OVER` para acumulados y clasificaciones sin colapsar filas.

```sql
SELECT servicio, anio, COUNT(*) AS total_solicitudes
FROM hechos_solicitudes
GROUP BY ROLLUP (servicio, anio);
```

MDX (Multidimensional Expressions) es el lenguaje de consulta orientado a navegar por cubos multidimensionales mediante una sintaxis inspirada en SQL, pero con operadores propios para ejes, tuplas y conjuntos de miembros. DAX (Data Analysis Expressions) se utiliza para definir medidas y consultas analíticas en modelos tabulares de Analysis Services, Power BI y Power Pivot, apoyándose en el contexto de fila y el contexto de filtro. OLTP y OLAP describen cargas de trabajo complementarias y no categorías excluyentes de SGBD.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Google for Developers — Redes neuronales y entrenamiento mediante retropropagación](https://developers.google.com/machine-learning/crash-course/neural-networks/backpropagation).
- [Google for Developers — Modelos de lenguaje de gran tamaño y Transformers](https://developers.google.com/machine-learning/crash-course/llm/transformers).
- [Hugging Face — Estrategias de generación de texto](https://huggingface.co/docs/transformers/v4.42.4/en/generation_strategies).
- [NIST — AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework).
- [Reglamento (UE) 2024/1689, texto consolidado](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX%3A02024R1689-20260727).
- [Reglamento (UE) 2026/1744, ómnibus digital sobre IA](https://boe.es/buscar/doc.php?id=DOUE-L-2026-81147).
- [Microsoft Learn — Modelos multidimensionales y OLAP](https://learn.microsoft.com/es-es/analysis-services/multidimensional-models/multidimensional-models-ssas).
- [Microsoft Learn — SQL Server Machine Learning Services](https://learn.microsoft.com/en-us/sql/machine-learning/sql-server-machine-learning-services).
- [Microsoft Learn — Paquete RevoScaleR](https://learn.microsoft.com/en-us/sql/machine-learning/r/ref-r-revoscaler).
- [Microsoft Learn — Modos de almacenamiento OLAP](https://learn.microsoft.com/es-es/analysis-services/multidimensional-models-olap-logical-cube-objects/partitions-partition-storage-modes-and-processing).
- [Microsoft Learn — Esquema en estrella y Power BI](https://learn.microsoft.com/es-es/power-bi/guidance/star-schema).
- [Agent Skills — Especificación del formato](https://agentskills.io/specification).
- [AGENTS.md — Formato abierto de instrucciones para agentes](https://agents.md/).
- [Model Context Protocol — Arquitectura y capacidades](https://modelcontextprotocol.io/docs/learn/architecture).
- [Agent2Agent Protocol — Relación entre A2A y MCP](https://a2a-protocol.org/latest/topics/a2a-and-mcp/).
- [OpenAI — Guía de construcción de agentes](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/).
- [OpenAI — Function calling](https://developers.openai.com/api/docs/guides/function-calling).
- [OpenAI — Seguridad en sistemas agénticos](https://developers.openai.com/api/docs/guides/agent-builder-safety).
- [Open Source Initiative — Open Source AI Definition 1.0](https://opensource.org/ai/open-source-ai-definition).
- [Hugging Face — Parámetros de generación](https://huggingface.co/docs/transformers/main_classes/text_generation).
- [Hugging Face — Optimización de la inferencia](https://huggingface.co/docs/transformers/main/llm_optims).
- [Hugging Face — Estrategias de caché KV](https://huggingface.co/docs/transformers/main/kv_cache).
- [Vaswani et al. — Attention Is All You Need](https://arxiv.org/abs/1706.03762).
- [Hugging Face — Mixture of Experts](https://huggingface.co/docs/transformers/experts_interface).
- [Wei et al. — Chain-of-Thought Prompting](https://arxiv.org/abs/2201.11903).
- [Wallace et al. — The Instruction Hierarchy](https://arxiv.org/abs/2404.13208).
- [PyTorch — Destilación de conocimiento](https://docs.pytorch.org/tutorials/beginner/knowledge_distillation_tutorial.html).
- [OWASP — Prompt injection](https://genai.owasp.org/glossary/prompt-injection/).
- [NIST — Generative Artificial Intelligence Profile (NIST AI 600-1)](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence).
- [Apache Hadoop — Documentación](https://hadoop.apache.org/docs/current/).
- [Apache Spark — Spark SQL](https://spark.apache.org/docs/latest/sql-programming-guide.html).
- [Apache Kafka — Documentación](https://kafka.apache.org/documentation/).
- [Apache Hive — Documentación](https://hive.apache.org/).
- [TensorFlow — Instalación mediante pip](https://www.tensorflow.org/install/pip).
- [OpenAI — GPT-6.2 Astra y Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/).
- [Anthropic — Catálogo y anuncios de modelos Claude](https://www.anthropic.com/news/models).
- [Google — Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/).
- [xAI — Modelos Grok](https://docs.x.ai/developers/models).
- [Baidu — ERNIE 5.1](https://ernie.baidu.com/research/posts/ernie-5.1-0508-release).
- [AWS — Amazon Nova 2](https://docs.aws.amazon.com/nova/latest/nova2-userguide/).
- [OpenAI — Modelos gpt-oss](https://openai.com/index/introducing-gpt-oss/).
- [DeepSeek — DeepSeek-R1](https://deepseek.com/en/news/deepseek-r1/).
- [DeepSeek — Ficha de DeepSeek-V4-Flash](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash).
- [Alibaba — Ficha de Qwen3.5-27B](https://huggingface.co/Qwen/Qwen3.5-27B).
- [Z.ai — Ficha de GLM-5](https://huggingface.co/zai-org/GLM-5).
- [Mistral AI — Mistral 3](https://mistral.ai/news/mistral-3/).
- [Mistral AI — Mistral Large 4 y licencia de pesos abiertos](https://mistral.ai/news/mistral-large-4-oss/).
- [Microsoft — Ficha de Phi-4](https://huggingface.co/microsoft/phi-4).
- [IBM — Granite 4.2](https://www.ibm.com/granite/docs/).
- [Cohere — Command A+](https://docs.cohere.com/docs/command-a-plus).
- [Allen Institute for AI — Olmo](https://docs.allenai.org/models/olmo/index.html).
- [BSC-CNS — Ficha de Salamandra](https://huggingface.co/BSC-LT/salamandra-7b).
- [Meta — Descarga y licencias Llama](https://ai.meta.com/resources/models-and-libraries/llama-downloads/).
- [Google — Condiciones de uso de Gemma](https://ai.google.dev/gemma/terms).
- [Moonshot AI — Ficha y licencia Kimi K2.5](https://huggingface.co/moonshotai/Kimi-K2.5).
- [TII — Falcon H1](https://www.tii.ae/news/middle-easts-leading-ai-powerhouse-tii-launches-two-new-ai-models-falcon-arabic-first-arabic).
- [Google Cloud — Concepto de agent harness](https://cloud.google.com/discover/agent-harness).
- [OpenCode — Documentación](https://opencode.ai/docs/).
- [OpenAI — Codex como plataforma y agent harness](https://developers.openai.com/blog/codex-as-a-platform).
- [Anthropic — Claude Code](https://code.claude.com/docs/en/overview).
- [GitHub — Documentación de Copilot](https://docs.github.com/en/copilot).
- [Cursor — Documentación](https://cursor.com/docs).
- [Ollama — Documentación](https://docs.ollama.com/).
- [Ollama — Integración con OpenCode](https://github.com/ollama/ollama/blob/main/docs/integrations/opencode.mdx).
- [Google for Developers — Fundamentos de aprendizaje automático](https://developers.google.com/machine-learning/crash-course/).
- [scikit-learn — Guía de usuario](https://scikit-learn.org/stable/user_guide.html).
- [scikit-learn — Prevención de fugas de datos](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage).
- [IBM — Deriva de datos y de concepto en la monitorización de modelos](https://www.ibm.com/think/insights/monitoring-machine-learning).
- [IBM — Almacenes de datos](https://www.ibm.com/es-es/think/topics/data-warehouse).
- [IBM — Procesamiento OLAP](https://www.ibm.com/es-es/think/topics/olap).
- [Apache Hadoop — Configuración de clúster](https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-common/ClusterSetup.html).
- [Pentaho — Repositorio oficial de Pentaho Data Integration (Kettle)](https://github.com/pentaho/pentaho-kettle).
- [IBM — Minería de datos y técnicas de análisis](https://www.ibm.com/think/topics/data-mining).
- [SciPy: documentación](https://docs.scipy.org/doc/scipy/).
- [Matplotlib: documentación](https://matplotlib.org/stable/).
- [Pillow: documentación](https://pillow.readthedocs.io/en/stable/).
