# Tema 6. Fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación. Uso responsable y riesgos. Inteligencia de negocio y cuadros de mando. OLTP y OLAP.

**Bloque II. Tecnología básica**

## 1. Fundamentos de inteligencia artificial

### 1.1. Concepto y clasificación

<mark>La <u>inteligencia artificial</u> (IA) comprende métodos computacionales capaces de inferir, aprender, percibir, generar contenido, recomendar o tomar decisiones. Un sistema de IA transforma entradas en resultados mediante reglas, modelos o combinaciones de técnicas.</mark>

| Concepto | Característica |
| --- | --- |
| IA simbólica | Conocimiento explícito, reglas e inferencia. |
| Aprendizaje automático (ML, Machine Learning) | Ajuste de modelos a partir de datos o experiencia. |
| Aprendizaje profundo (DL, Deep Learning) | Redes neuronales con múltiples capas. |
| IA generativa | Genera contenido a partir de patrones aprendidos. |
| IA discriminativa | Clasifica o predice resultados a partir de entradas. |
| IA estrecha o débil (ANI, Artificial Narrow Intelligence) | Especializada en tareas o ámbitos concretos. |
| IA general (AGI, Artificial General Intelligence) | Capacidad general para resolver tareas diversas; concepto distinto de un modelo de propósito general. |
| Superinteligencia (ASI, Artificial Superintelligence) | Capacidad hipotética superior a la humana en amplios ámbitos. |

IA fuerte: concepto histórico asociado a la posibilidad de auténtica comprensión o capacidades mentales; no es una propiedad demostrada por la generación de respuestas. ML es una familia de técnicas de IA; DL es una familia de ML. La IA generativa no se limita a redes neuronales.

Alan Turing propuso en 1950 el juego de imitación (prueba de Turing), basado en la capacidad de mantener una conversación indistinguible de la humana. John McCarthy impulsó la denominación Artificial Intelligence en la propuesta del encuentro de Dartmouth, celebrado en 1956.

### 1.2. Sistemas expertos, razonamiento y búsqueda

<mark>Un <u>sistema experto</u> clásico comprende base de conocimiento (reglas), base de hechos y motor de inferencia. Encadenamiento hacia delante: parte de hechos y aplica reglas; hacia atrás: parte de una hipótesis y busca hechos que la justifiquen.</mark>

| Técnica | Función |
| --- | --- |
| Búsqueda en espacio de estados | Explora estados y acciones para hallar soluciones. |
| Heurística | Orienta la búsqueda mediante estimaciones. |
| Lógica difusa (fuzzy logic) | Grados de pertenencia entre 0 y 1, distintos de probabilidades. |
| Algoritmo genético | Optimiza soluciones mediante selección, cruzamiento y mutación. |
| Redes bayesianas | Grafos dirigidos acíclicos que representan dependencias probabilísticas. |

## 2. Aprendizaje automático

### 2.1. Modalidades y tareas

| Modalidad | Señal de aprendizaje | Aplicación |
| --- | --- | --- |
| <mark>Supervisado</mark> | <mark>Ejemplos con resultado conocido.</mark> | <mark>Clasificación y regresión.</mark> |
| <mark>No supervisado</mark> | <mark>Sin etiquetas de objetivo.</mark> | <mark>Clustering y reducción dimensional.</mark> |
| <mark>Semisupervisado</mark> | <mark>Datos etiquetados y no etiquetados.</mark> | <mark>Clasificación con pocas etiquetas.</mark> |
| <mark>Autosupervisado</mark> | <mark>Objetivos derivados de los propios datos.</mark> | <mark>Preentrenamiento de modelos de lenguaje.</mark> |
| <mark>Por refuerzo (RL, Reinforcement Learning)</mark> | <mark>Recompensas por acciones en un entorno.</mark> | <mark>Aprendizaje de políticas de decisión.</mark> |

<mark>La clasificación predice una categoría (por ejemplo, correo deseado o no deseado); la regresión estima un valor numérico (por ejemplo, el tiempo de tramitación de una solicitud).</mark> El agrupamiento (clustering) reúne datos semejantes sin categorías predefinidas, mientras que la detección de anomalías identifica observaciones que se apartan del comportamiento habitual. En el aprendizaje por refuerzo, un agente observa el estado del entorno, elige una acción y recibe una recompensa. La política determina cómo selecciona las acciones.

![Nube de puntos: aprendizaje supervisado con clases conocidas representadas por círculos y cuadrados; clustering no supervisado con grupos inferidos.](../../recursos/imagenes/aprendizaje-clasificacion-clustering.svg)

### 2.2. Algoritmos representativos

| Algoritmo | Finalidad |
| --- | --- |
| Regresión lineal | Predicción numérica mediante una relación lineal. |
| Regresión logística | Clasificación mediante probabilidades; sigmoide en el caso binario. |
| Naive Bayes | Clasificación probabilística con hipótesis de independencia condicional de atributos. |
| Árbol de decisión | Decisiones sucesivas mediante condiciones sobre atributos. |
| Random Forest | Conjunto de árboles de decisión con aleatoriedad; combina predicciones. |
| SVM (Support Vector Machine) | Clasificación mediante separación de margen máximo; admite extensiones. |
| k-NN (k-Nearest Neighbors) | Clasifica o estima según los k vecinos más próximos. |
| k-means | Agrupa alrededor de k centroides. |
| DBSCAN (Density-Based Spatial Clustering of Applications with Noise) | Agrupa por densidad y detecta ruido sin fijar k. |
| PCA (Principal Component Analysis) | Reducción dimensional mediante componentes de máxima varianza. |

<mark>Bagging combina modelos entrenados sobre distintas muestras de los datos para reducir la variabilidad de las predicciones.</mark> Boosting construye modelos sucesivos que intentan corregir los errores de los anteriores. Random Forest combina árboles de decisión mediante muestreo y selección aleatoria de características; AdaBoost y gradient boosting son técnicas de boosting. Aunque sus nombres se parecen, k-NN utiliza vecinos etiquetados para predecir una clase o un valor, mientras que k-means agrupa datos sin etiquetas.

### 2.3. Ciclo de vida y evaluación

<mark>Ciclo de vida: definición de finalidad → preparación de datos → entrenamiento → validación y ajuste → prueba independiente → despliegue e inferencia → monitorización y, cuando proceda, revisión y reentrenamiento.</mark>

| Concepto | Función |
| --- | --- |
| Característica (feature) | Variable de entrada del modelo. |
| <mark>Etiqueta (label)</mark> | <mark>Resultado objetivo conocido.</mark> |
| Parámetro | Valor aprendido, como un peso. |
| Hiperparámetro | Configuración del entrenamiento o modelo, como tasa de aprendizaje o k. |
| <mark>Entrenamiento</mark> | <mark>Ajusta parámetros a partir de datos.</mark> |
| Validación | Selecciona configuraciones e hiperparámetros. |
| Prueba (test) | Evalúa el modelo final con datos independientes de su selección. |
| Inferencia | Aplica el modelo entrenado a nuevas entradas. |

Preparación de datos: limpieza, tratamiento de ausencias, codificación de categorías y escalado. Normalización min-max: lleva valores a un intervalo; estandarización: resta media y divide por desviación típica. Ajustar transformaciones con datos de entrenamiento.

Sobreajuste (overfitting): buen resultado en entrenamiento y mala generalización. La regularización limita la complejidad mediante restricciones o penalizaciones; la validación cruzada ayuda a detectar el sobreajuste. Infraajuste (underfitting): modelo insuficiente incluso en entrenamiento.

<mark>La <u>deriva de datos</u> (data drift) ocurre cuando cambia la distribución de las variables de entrada. En la <u>deriva de concepto</u> (concept drift) cambia la relación entre las entradas y el resultado que se quiere predecir.</mark> Por ejemplo, con expedientes de características similares, una reorganización puede cambiar la duración habitual de su tramitación.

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

<mark>Una <u>neurona artificial</u> calcula una suma de entradas ponderadas más un sesgo y aplica una función de activación. Perceptrón: unidad clásica de clasificación lineal con activación umbral. Una red combina capas de entrada, ocultas y salida; el aprendizaje profundo utiliza múltiples capas.</mark>

| Activación | Función |
| --- | --- |
| Umbral | Salida discreta según un límite. |
| Sigmoide (sigmoid) | Salida entre 0 y 1. |
| Tangente hiperbólica (tanh) | Salida entre −1 y 1. |
| ReLU (Rectified Linear Unit) | Máximo entre 0 y la entrada. |
| Softmax | Transforma un vector de puntuaciones en probabilidades normalizadas. |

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
| BERT (Bidirectional Encoder Representations from Transformers) | Codificador bidireccional; comprensión y representación de texto. |
| GPT (Generative Pre-trained Transformer) | Generación autorregresiva mediante decodificador causal. |
| Encoder-decoder | Codifica entrada y genera salida; ejemplo: T5. |
| MoE (Mixture of Experts) | Selecciona subconjuntos de expertos para procesar entradas. |
| Multimodal | Procesa o genera diferentes modalidades, como texto, imagen y audio. |
| Modelo de razonamiento | Optimizado para tareas de varios pasos mediante entrenamiento o inferencia específicos. |

<mark>El tokenizador divide el texto en unidades llamadas tokens y les asigna identificadores numéricos. Un token puede ser una palabra, una parte de ella o un símbolo.</mark> Un embedding es un vector numérico que representa información; permite comparar, por ejemplo, textos con significados semejantes. <mark>El Transformer utiliza mecanismos de atención para relacionar tokens y representa su posición en la secuencia.</mark> En la generación autorregresiva con atención causal, cada posición puede utilizar su propio contenido y el de las posiciones anteriores, pero no el de las posteriores.

![Ejemplo de división de texto en tokens, identificadores simbólicos y vectores de embeddings, sin asumir un vocabulario real.](../../recursos/imagenes/tokenizacion-embeddings.svg)

<mark>En el <u>preentrenamiento autorregresivo</u>, el modelo ve un fragmento, predice el token que le sigue y compara la predicción con el token real. La diferencia orienta el ajuste de los parámetros. Es autosupervisado porque el objetivo sale del propio texto, sin etiquetarlo a mano.</mark>

En la generación, el modelo asigna puntuaciones (logits) al vocabulario; softmax las transforma en probabilidades. El método de decodificación elige un token, lo añade al contexto y repite el paso hasta que se alcanza el fin o un límite. Producir una continuación probable no equivale a comprobar los hechos que contiene.

### 4.2. Adaptación, prompts y recuperación

| Técnica | Finalidad |
| --- | --- |
| Prompt | Instrucción y datos de entrada. |
| Zero-shot / few-shot | Resolver una tarea sin ejemplos o con pocos ejemplos en el contexto. |
| Fine-tuning | Ajuste adicional de parámetros de un modelo preentrenado. |
| Transfer learning | Reutiliza conocimiento de un modelo previamente entrenado. |
| LoRA (Low-Rank Adaptation) | Ajuste eficiente mediante matrices de bajo rango; conserva los pesos base. |
| RLHF (Reinforcement Learning from Human Feedback) | Aprendizaje por refuerzo a partir de preferencias humanas. |
| RAG (Retrieval-Augmented Generation) | Recupera información externa y la incorpora al contexto. |

<mark>RAG: consulta → recuperación de documentos o fragmentos (p. ej., mediante embeddings e índice vectorial) → contexto → generación. No exige reentrenar ni modificar pesos; tampoco garantiza exactitud.</mark>

![Arquitectura RAG: pregunta, búsqueda de fragmentos en un índice y generación con contexto recuperado; no requiere reentrenar el modelo.](../../recursos/imagenes/rag-recuperacion-contexto.svg)

### 4.3. Contexto, memoria y generación

<mark>Ventana de contexto: máximo de tokens procesables conjuntamente. Puede existir un presupuesto compartido de entrada y salida y un límite independiente de generación. Instrucciones, historial, documentos y resultados de herramientas consumen contexto. Un token no equivale a una cantidad fija de palabras.</mark>

![En una ventana conjunta, los tokens de instrucciones, historial, datos recuperados y entrada actual ocupan parte del presupuesto. El resto queda disponible para la salida.](../../recursos/imagenes/ventana-contexto-tokens.svg)

Ejemplo: ventana conjunta de 8 192 tokens; instrucciones 500, historial 2 000, documentos 4 000 → 1 692 tokens disponibles para generación y resto de contexto. Si se supera el límite, la aplicación puede rechazar, recortar, resumir o recuperar contenido seleccionado. Contexto extenso no garantiza recuperar todos los detalles. Fecha de corte del conocimiento: referencia temporal de la información aprendida durante el entrenamiento; distinta de la ventana de contexto y la memoria persistente. Incorporar datos al contexto no actualiza los pesos.

| Parámetro | Efecto |
| --- | --- |
| <mark>Decodificación voraz (greedy)</mark> | <mark>Selecciona el token de mayor probabilidad.</mark> |
| <mark>Temperatura</mark> | <mark>En el muestreo, divide los logits por un factor positivo antes de aplicar softmax. Al reducirlo, aumenta la probabilidad del token mejor puntuado si hay un máximo único.</mark> |
| Top-k | Restringe a los k tokens más probables. |
| Top-p | Conserva los tokens en orden de probabilidad decreciente hasta alcanzar el umbral acumulado. |
| Límite de salida | Restringe tokens generados. |
| Secuencia de parada | Finaliza al aparecer una secuencia definida, si se admite. |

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
| Objetivo e instrucciones | Finalidad y restricciones. |
| Modelo o mecanismo de decisión | Interpreta observaciones y propone acciones. |
| Planificación | Organiza pasos y dependencias. |
| <mark>Memoria de trabajo</mark> | <mark>Estado de la tarea, resultados y pasos pendientes.</mark> |
| Memoria persistente | Datos autorizados conservados entre sesiones. |
| Herramientas | Consultas y operaciones externas. |
| Agent harness | Entorno de ejecución: bucle, contexto, herramientas, permisos y verificación. |

Workflow: secuencia de etapas predeterminada. Agente: planificación parcialmente dinámica. Sistema multiagente: varios agentes coordinados mediante orquestación (gestión de tareas, dependencias, resultados y errores) y delegación. La autonomía admite distintos niveles de aprobación y límites de tiempo, pasos y recursos.

### 5.2. Herramientas, skills e instrucciones de proyecto

<mark>Tool calling o function calling: la aplicación presenta herramientas y esquemas de argumentos; el modelo propone una llamada; la aplicación valida argumentos y permisos, ejecuta la operación y devuelve el resultado. Una llamada estructurada no constituye ejecución ni autorización.</mark>

| Tecnología | Función |
| --- | --- |
| API (Application Programming Interface) | Interfaz de comunicación entre programas. |
| Skill | Procedimiento reutilizable con instrucciones y recursos especializados. |
| <mark>`SKILL.md`</mark> | <mark>Archivo obligatorio de Agent Skills; cabecera YAML con `name` y `description`.</mark> |
| `AGENTS.md` | Instrucciones de trabajo para agentes en un proyecto: estructura, pruebas y restricciones. |
| <mark>MCP (Model Context Protocol)</mark> | <mark>Conecta aplicaciones de IA con herramientas y fuentes de contexto.</mark> |
| A2A (Agent2Agent) | Comunicación y delegación entre sistemas agénticos independientes. |

Una skill puede incluir `references/`, `scripts/` y `assets/`. Carga progresiva: consultar metadatos primero e instrucciones y recursos cuando resulten necesarios. `AGENTS.md` puede concretar instrucciones por directorio según implementación. Estos archivos no conceden permisos.

### 5.3. Model Context Protocol (MCP)

<mark>Protocolo abierto cliente-servidor. Host: aplicación que administra clientes y controla acceso; cliente: mantiene conexión con un servidor; servidor: ofrece capacidades locales o remotas. Un servidor puede encapsular API, archivos o bases de datos.</mark>

| Capacidad del servidor | Función | Ejemplo |
| --- | --- | --- |
| Herramientas (tools) | Ejecutar una operación externa, con los permisos concedidos. | Registrar una solicitud. |
| Recursos (resources) | Proporcionar datos identificables para el contexto. | Leer el texto de un documento. |
| Plantillas de interacción (prompts) | Reutilizar instrucciones preparadas para una tarea. | Redactar un acta a partir de campos. |

Mensajes: JSON-RPC 2.0. En una sesión inicializada, `tools/list` solicita las herramientas anunciadas por el servidor. La respuesta a una petición conserva su `id` para que el cliente pueda correlacionarlas. Transportes principales: stdio (entrada y salida estándar) y Streamable HTTP. A2A complementa MCP en la comunicación entre agentes.

![Host de IA con dos clientes MCP conectados a servidores separados de herramientas y documentos; control de permisos en el host.](../../recursos/imagenes/mcp-host-clientes-servidores.svg)

## 6. Herramientas, infraestructura y despliegue

### 6.1. Bibliotecas y herramientas

| Tecnología | Función |
| --- | --- |
| NumPy | Cálculo numérico y matrices. |
| pandas | Manipulación de datos tabulares. |
| scikit-learn | Algoritmos ML, preprocesamiento y evaluación. |
| SciPy | Algoritmos de cálculo científico, por ejemplo estadística y optimización. |
| Matplotlib | Visualización de datos mediante gráficos. |
| Pillow | Lectura, transformación y guardado de imágenes. |
| <mark>TensorFlow</mark> | <mark>Cálculo y entrenamiento de modelos.</mark> |
| Keras | API de alto nivel para redes neuronales. |
| PyTorch | Tensores, diferenciación automática y redes neuronales. |
| Hugging Face | Repositorio y bibliotecas de modelos y datasets. |
| ONNX (Open Neural Network Exchange) | Formato de intercambio de modelos. |
| Ollama / llama.cpp | Ejecución de modelos compatibles, también local. |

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
| Local / on-premises | Inferencia en infraestructura propia; control directo, recursos y mantenimiento propios. |
| Nube | Inferencia remota; capacidad contratada, conectividad y condiciones del servicio. |
| Híbrida | Combina ejecución local y remota. |
| Edge AI | Inferencia cerca del origen de datos, con menor dependencia de red. |

<mark>Lugar de entrenamiento, inferencia y licencia son criterios independientes. Un agente local puede llamar a modelos remotos. IA local no garantiza confidencialidad si utiliza conexiones externas.</mark>

CPU: cálculo general; GPU: paralelismo; NPU (Neural Processing Unit) y TPU (Tensor Processing Unit): aceleración especializada. RAM/VRAM, precisión y contexto condicionan la inferencia. Cuantización: reduce bits por parámetro, con posible pérdida de calidad. Memoria ideal de pesos = parámetros × bits / 8. Para 7 000 millones de parámetros: 16 bits → 14 GB; 8 bits → 7 GB; 4 bits → 3,5 GB. Sin memoria auxiliar ni metadatos.

<mark>La caché KV (Key-Value) conserva resultados intermedios de la atención correspondientes a los tokens ya procesados. Reduce los cálculos repetidos al generar nuevos tokens, a cambio de ocupar memoria. TTFT (Time To First Token) mide el tiempo hasta recibir el primer token; los tokens por segundo indican la velocidad de generación y la latencia total mide el tiempo hasta completar la respuesta.</mark>

MLOps (Machine Learning Operations): automatización, versionado, despliegue, monitorización y mantenimiento de modelos.

### 6.3. Licencias y familias representativas

| Categoría | Característica |
| --- | --- |
| IA de código abierto (open source AI) | Libertades de uso, estudio, modificación y redistribución, con componentes necesarios. |
| Pesos disponibles (open weights) | Parámetros descargables; código, datos y derechos según licencia. |
| Propietaria | Componentes o derechos restringidos; acceso mediante API, aplicación o licencia. |

<mark>Open Source Initiative (OSI), definición Open Source AI 1.0: exige parámetros, código e información sobre datos suficiente para estudiar y modificar el sistema; no necesariamente todos los datos originales.</mark> Pesos descargables, licencia permisiva, gratuidad y código abierto no son equivalentes. Modelo frontera: situado entre los sistemas de capacidades más avanzadas de su momento; no es una clasificación permanente.

| Familia propietaria representativa | Desarrollador | País |
| --- | --- | --- |
| GPT | OpenAI | EE. UU. |
| Claude | Anthropic | EE. UU. |
| Gemini | Google DeepMind | Reino Unido / EE. UU. |
| <mark>Grok</mark> | <mark>xAI</mark> | <mark>EE. UU.</mark> |
| ERNIE | Baidu | China |
| Nova | Amazon (AWS) | EE. UU. |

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
| <mark>Salamandra</mark> | <mark>Barcelona Supercomputing Center (BSC-CNS)</mark> | <mark>España</mark> |

Las licencias dependen de la versión: gpt-oss y Salamandra tienen ejemplos Apache 2.0; DeepSeek-R1, MIT; Llama y Gemma, condiciones propias. Olmo publica pesos, código, datos y recetas de entrenamiento. Salamandra se relaciona con ALIA, iniciativa pública española de IA. ChatGPT es una aplicación; GPT, una familia de modelos. Google DeepMind combina equipos de origen británico y estadounidense.

## 7. Áreas de aplicación

| Área | Técnicas y usos |
| --- | --- |
| PLN/NLP (Natural Language Processing) | Clasificación de texto, traducción, resumen, análisis de sentimientos. |
| NER (Named Entity Recognition) | Identificación de entidades como personas, lugares u organizaciones. |
| Visión artificial | Clasificación, detección de objetos, segmentación de imágenes. |
| OCR (Optical Character Recognition) | Reconocimiento óptico de caracteres en documentos. |
| ASR (Automatic Speech Recognition) | Conversión de voz a texto. |
| TTS (Text To Speech) | Síntesis de voz a partir de texto. |
| Analítica predictiva | Previsión de demanda, duración o recursos. |
| Recomendación | Selección de elementos según contenido o patrones de usuarios. |
| Ciberseguridad | Detección de anomalías y análisis de alertas. |
| Robótica | Percepción, planificación y control. |
| RPA (Robotic Process Automation) | Automatiza operaciones predefinidas; no requiere ML. |

<mark>En la Administración: clasificación de solicitudes, OCR de documentos, accesibilidad, búsqueda de información, apoyo al personal, análisis de servicios y detección de incidencias. Apoyo a decisiones no equivale a sustitución automática de la competencia administrativa.</mark>

## 8. Uso responsable y riesgos

### 8.1. Riesgos y medidas de control

| Riesgo | Control |
| --- | --- |
| Sesgo y discriminación | Datos representativos y evaluación por grupos. |
| Alucinaciones (confabulación): generación de información falsa o inventada con apariencia plausible. | Verificar hechos, cálculos, citas y referencias. |
| Opacidad | Explicabilidad, documentación y trazabilidad. |
| Información desactualizada | Consultar fuentes vigentes y autorizadas. |
| Contexto limitado | Seleccionar información relevante; comprobar omisiones. |
| Privacidad y confidencialidad | Minimización, autorización, cifrado y acceso restringido. |
| Propiedad intelectual | Verificar licencias y derechos de uso. |
| Deepfakes | Verificar autenticidad, procedencia y contenido manipulado. |
| Envenenamiento de datos (data poisoning): manipulación maliciosa de los datos de entrenamiento. | Controlar integridad y procedencia de datos de aprendizaje. |
| Ataque adversario | Manipulación de entradas para provocar errores; validar y evaluar robustez. |
| Extracción de modelos | Limitar accesos y consultas abusivas. |
| Prompt injection | Separar instrucciones autorizadas de datos no confiables. |
| Dependencia excesiva | Supervisión y verificación humana efectiva. |
| Deriva de rendimiento | Monitorizar y reevaluar. |

<mark>XAI (Explainable Artificial Intelligence): técnicas para explicar resultados o comportamiento de sistemas. Una explicación generada no prueba que refleje el mecanismo interno. Una respuesta segura en apariencia no garantiza calibración ni exactitud. Los modelos requieren herramientas o información externa autorizada para consultar estados reales.</mark>

### 8.2. Seguridad de agentes y evaluación

| Riesgo | Control |
| --- | --- |
| Inyección indirecta desde documentos o web | Tratar datos recuperados como no confiables. |
| Acciones irreversibles o no autorizadas | Validar argumentos, permisos y aprobación previa. |
| Privilegios excesivos | Mínimo privilegio y separación lectura/escritura. |
| Herramientas o skills no confiables | Revisar procedencia y limitar capacidades. |
| Exfiltración | Restringir destinos y datos, proteger credenciales. |
| Bucles y errores encadenados | Límites de pasos, tiempo y recursos; condiciones de parada. |
| Falta de trazabilidad | Registro de operaciones y resultados, sin secretos innecesarios. |

<mark>HITL (Human-in-the-loop): intervención humana en decisiones, autorización o revisión. Guardrails: controles de entradas, salidas y acciones; sandbox: aislamiento de ejecución. Evaluación: exactitud factual, fidelidad a fuentes, argumentos y herramientas correctos, cumplimiento de permisos, tasa de éxito de tareas, latencia y recursos.</mark>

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

<mark>TPS corresponde al plano transaccional, mientras que MIS, DSS y EIS conforman la vertiente analítica apoyada en el almacén de datos (data warehouse, DWH), el procesamiento OLAP, la minería de datos y las herramientas de informes y cuadros de mando.</mark>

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
| Data warehouse (DWH) | Almacén integrado e histórico para análisis. |
| Data mart | Datos para un área o finalidad específica. |
| Data lake | Repositorio de datos de diversas estructuras y formatos. |
| Data lakehouse | Combina almacenamiento flexible de un lake con funciones de gestión y análisis propias de un warehouse. |
| ODS (Operational Data Store) | Datos operativos integrados y actuales. |
| Capa semántica | Medidas, dimensiones y reglas de negocio coherentes. |

Características clásicas del DWH según Bill Inmon: orientado a temas, integrado, variante en el tiempo y no volátil. Inmon: enfoque corporativo descendente (top-down); Ralph Kimball: integración de data marts dimensionales mediante dimensiones conformadas (bottom-up).

### 9.2. Integración y herramientas

<mark>ETL (Extract, Transform and Load): extraer, transformar, cargar. ELT (Extract, Load and Transform): extraer, cargar, transformar. Transformación: limpieza, deduplicación, unificación y calidad. Staging area: almacenamiento intermedio para preparar datos. CDC (Change Data Capture): captura cambios para sincronización incremental.</mark>

Minería de datos (data mining): descubre patrones mediante estadística y ML (árboles de decisión, redes neuronales, entre otras técnicas); OLAP explora y agrega datos por dimensiones. KDD (Knowledge Discovery in Databases): proceso de descubrimiento de conocimiento, incluida preparación, minería e interpretación.

| Herramienta | Función |
| --- | --- |
| Pentaho Data Integration (PDI / Kettle) | Herramienta ETL desarrollada en Java. |
| <mark>SSIS (SQL Server Integration Services)</mark> | <mark>Integración y transformación de datos.</mark> |
| SSAS (SQL Server Analysis Services) | Modelos analíticos tabulares y multidimensionales. |
| SSRS (SQL Server Reporting Services) | Informes. |
| Power BI | Conexión a DWH y modelos dimensionales para crear modelos semánticos, informes y cuadros de mando. |
| Power Query / lenguaje M | Conexión y transformación de datos. |
| DAX (Data Analysis Expressions) | Expresiones para medidas y cálculos analíticos. |
| Tableau / Qlik | Visualización y análisis de datos. |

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

<mark>Big Data: tratamiento de datos que requieren arquitecturas adecuadas por volumen, velocidad o diversidad. Cinco V: volumen (cantidad), velocidad (ritmo), variedad (formatos), veracidad (fiabilidad) y valor (utilidad). No exige IA ni un tamaño fijo.</mark>

| Tecnología | Función |
| --- | --- |
| <mark>Hadoop</mark> | <mark>Almacenamiento y procesamiento distribuido.</mark> |
| HDFS (Hadoop Distributed File System) | Ficheros en bloques distribuidos y replicados. |
| NameNode | Metadatos y espacio de nombres de HDFS. |
| DataNode | Almacena bloques de HDFS. |
| YARN (Yet Another Resource Negotiator) | Gestión de recursos y aplicaciones. |
| <mark>ResourceManager / NodeManager</mark> | <mark>Gestión global y por nodo en YARN.</mark> |
| <mark>MapReduce</mark> | <mark>Procesamiento distribuido por lotes.</mark> |
| <mark>Spark</mark> | <mark>Motor distribuido para lotes y flujos.</mark> |
| <mark>Spark SQL</mark> | <mark>Datos estructurados y consultas SQL.</mark> |
| Hive / HiveQL | Consulta sobre datos distribuidos mediante SQL. |
| <mark>Kafka</mark> | <mark>Transporte y almacenamiento distribuido de eventos.</mark> |
| <mark>Flink</mark> | <mark>Procesamiento distribuido de flujos y lotes.</mark> |
| Pig / Pig Latin | Procesamiento de datos; referencia histórica. |
| Mahout | Aprendizaje y cálculo distribuido. |
| Mesos | Gestión de recursos de clúster. |

HDFS: SecondaryNameNode realiza checkpoints de metadatos, no es sustituto automático del NameNode. En Spark, RDD (Resilient Distributed Dataset): colección distribuida tolerante a fallos; DataFrame: datos tabulares distribuidos.

### 10.2. MapReduce y tipos de procesamiento

<mark>Map: genera pares clave-valor; Shuffle: distribuye y agrupa por clave; Reduce: agrega o transforma grupos. Ejemplo: Informática, Personal, Informática → (Informática, 1), (Personal, 1), (Informática, 1) → Informática = 2, Personal = 1.</mark>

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
| <mark>WOLAP (Web OLAP)</mark> | <mark>Acceso a funciones OLAP mediante navegador y tecnologías web.</mark> |
| <mark>RTOLAP (Real-Time OLAP)</mark> | <mark>Análisis multidimensional con datos actualizados en tiempo real o casi real.</mark> |
| <mark>SOLAP (Spatial OLAP)</mark> | <mark>Análisis multidimensional combinado con datos geográficos y sistemas de información geográfica (SIG).</mark> |
| <mark>DOLAP (Desktop OLAP)</mark> | <mark>Análisis en el puesto de escritorio, habitualmente descargando un subconjunto de datos en local.</mark> |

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
