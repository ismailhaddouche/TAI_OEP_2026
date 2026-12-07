# Tema 4. Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.

**Bloque II. Tecnología básica**

## 1. Sistemas operativos

### 1.1. Concepto y funciones

Un <u>sistema operativo</u> (SO) administra recursos y ofrece servicios a aplicaciones y usuarios. Intermedia entre programas y hardware mediante abstracciones: procesos, memoria virtual, archivos y dispositivos.

| Función | Responsabilidad |
| --- | --- |
| Gestión del procesador | Planificar la ejecución de procesos e hilos. |
| Gestión de memoria | Asignar, proteger y recuperar memoria; traducir direcciones. |
| Gestión de entrada/salida | Coordinar dispositivos, controladores y transferencias. |
| Gestión de archivos | Organizar datos persistentes, directorios, accesos y permisos. |
| Seguridad | Identificar usuarios, controlar accesos y aislar procesos. |
| Comunicaciones | Proporcionar servicios de red y comunicación entre procesos. |
| Interfaz de usuario | Facilitar el uso mediante consola, interfaz gráfica o API. |

Capas: aplicaciones → bibliotecas/API → servicios y núcleo → controladores → hardware.

### 1.2. Clasificación

| Criterio | Tipos |
| --- | --- |
| Usuarios | Monousuario y multiusuario. |
| Tareas | Monotarea y multitarea. |
| Procesadores | Monoprocesador y multiprocesador. |
| Interacción | Por lotes, interactivos y de tiempo compartido. |
| Restricciones temporales | Tiempo real duro o blando. |
| Finalidad | Escritorio, servidor, móvil, empotrado y distribuido. |

Multiprogramación: varios programas disponibles para aprovechar CPU. Multitarea: ejecución alternada (concurrencia incluso con un núcleo). Multiprocesamiento: ejecución paralela en varios núcleos o procesadores.

Multitarea cooperativa: cesión voluntaria de CPU; preventiva o apropiativa: el SO puede interrumpir tareas. Tiempo compartido: intervalos de CPU entre usuarios/tareas. Tiempo real duro: incumplir un plazo constituye un fallo del sistema; blando: incumplirlo degrada el servicio.

Multiprocesamiento simétrico (SMP): procesadores comparten recursos y tareas distribuibles. Asimétrico (AMP): funciones diferenciadas. SMP puede coexistir con NUMA (Non-Uniform Memory Access): distinta latencia de memoria local y remota.

### 1.3. Elementos constitutivos

| Elemento | Función |
| --- | --- |
| Núcleo (kernel) | Planificación, memoria, interrupciones y mecanismos de protección. |
| Controladores (drivers) | Comunicación con dispositivos y abstracción del hardware. |
| Llamadas al sistema | Interfaz controlada para solicitar servicios al núcleo. |
| Bibliotecas | Funciones reutilizables que pueden invocar llamadas al sistema. |
| Servicios o demonios | Procesos que prestan funciones en segundo plano. |
| Sistema de archivos | Organización y acceso a archivos y directorios. |
| Shell | Intérprete de comandos y ejecución de programas. |
| Entorno gráfico | Ventanas, escritorio y mecanismos de interacción. |

Modo usuario: acceso restringido; modo núcleo: operaciones privilegiadas. Llamada al sistema: transición controlada al núcleo. Interrupción hardware: evento externo; excepción: surge al ejecutar instrucciones. No toda función de biblioteca requiere una llamada al sistema.

**Petición de un servicio al núcleo**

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
    A["Aplicación en modo usuario"] --> B["API o biblioteca"]
    B --> C["Llamada al sistema"]
    C --> D["Núcleo: comprobar y ejecutar"]
    D --> E["Resultado en modo usuario"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

### 1.4. Arquitecturas del núcleo

| Arquitectura | Característica | Ejemplos |
| --- | --- | --- |
| Monolítica | Numerosos servicios ejecutados en espacio de núcleo. | Linux, con módulos cargables. |
| Micronúcleo | Mantiene mecanismos básicos en el núcleo; desplaza servicios a procesos separados. | MINIX 3, QNX. |
| Híbrida | Combina ideas de micronúcleo y componentes ejecutados en espacio privilegiado. | Windows NT, XNU. |
| Por capas | Organiza responsabilidades en niveles de abstracción. | Modelo de diseño aplicable a distintos sistemas. |

Un núcleo monolítico modular admite módulos cargables en espacio privilegiado. La arquitectura no determina por sí sola seguridad ni rendimiento.

Cliente-servidor: servicios separados que reciben peticiones, habitual en micronúcleos. Virtualización: hipervisor para máquinas virtuales con SO invitados; tipo 1 sobre la plataforma, tipo 2 sobre un SO anfitrión.

### 1.5. Arranque

Arranque: firmware inicializa hardware y selecciona cargador; este carga núcleo y componentes de arranque; el núcleo inicializa recursos, accede a la raíz e inicia procesos y servicios.

## 2. Gestión de recursos

### 2.1. Procesos e hilos

Unix/Linux: `fork()` crea un hijo; devuelve su PID al padre y 0 al hijo. Error: −1 al padre, sin hijo. Copia lógica del espacio de direcciones, normalmente mediante copia en escritura (copy-on-write).

Programa: código pasivo. <u>Proceso</u>: instancia en ejecución con recursos, espacio de direcciones y control. Hilo: unidad de ejecución del proceso; comparte recursos y espacio de direcciones, con pila y contexto propios.

PCB (Process Control Block, bloque de control de proceso): PID, estado, prioridad, contexto de CPU, referencias a memoria y recursos abiertos. Representación según SO.

Estados específicos: hilos de Windows (4.2.1) y tareas de Linux (5.8.6).

**Modelo teórico de cinco estados de un proceso**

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
    A["Nuevo"] --> B["Preparado"]
    B -->|planificación| C["En ejecución"]
    C -->|fin de intervalo| B
    C -->|espera de E/S| D["Bloqueado"]
    D -->|evento completado| B
    C -->|finalización| E["Terminado"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Cambio de contexto: guarda y restaura estados de ejecución; tiene coste y puede producirse entre hilos del mismo proceso. Preparado: espera CPU; bloqueado: espera un evento.

| Región del espacio de direcciones | Contenido |
| --- | --- |
| Text | Instrucciones del programa. |
| Data / BSS | Datos estáticos inicializados o inicialmente a cero. |
| Heap | Memoria de asignación dinámica. |
| Stack | Pila de ejecución; llamadas, retornos y datos locales según ABI. |

TCB (Thread Control Block): TID, registros y estado de planificación. Modelos usuario/núcleo: muchos a uno (varios hilos de usuario por hilo del núcleo, sin paralelismo entre ellos), uno a uno (una entidad del núcleo por hilo) y muchos a muchos.

Suspendido: temporalmente no planificable; distinto de bloqueado. Puede asociarse al intercambio de memoria, sin exigir que todas sus páginas estén en disco.

### 2.2. Planificación del procesador

| Algoritmo | Funcionamiento |
| --- | --- |
| FCFS / FIFO | Atiende por orden de llegada; no preventivo en su forma clásica. |
| SJF | Elige el trabajo de menor duración estimada. |
| SRTF | Variante preventiva que selecciona el menor tiempo restante. |
| Round Robin | Asigna intervalos de CPU (quantum) de forma rotatoria. |
| Selfish Round Robin | Variante histórica que distingue procesos nuevos y aceptados; los nuevos acumulan prioridad hasta alcanzar el umbral de admisión y los aceptados se planifican por turno. |
| Prioridades | Selecciona según prioridad; puede ser preventivo o no. |
| Colas multinivel | Separa clases de tareas; con realimentación pueden cambiar de cola. |

| Nivel de planificación | Función |
| --- | --- |
| Largo plazo | Decide admisión de trabajos y grado de multiprogramación en modelos clásicos. |
| Medio plazo | Regula suspensión y reanudación, tradicionalmente vinculadas al intercambio. |
| Corto plazo | Selecciona una tarea preparada para ejecutarse. |

Dispatcher: materializa la planificación mediante cambio de contexto y transferencia de control. FCFS: posible efecto convoy; SJF: puede perjudicar tareas largas. Colas multinivel fijas: sin migración; con realimentación: permiten cambiar de cola.

Retorno = finalización − llegada; respuesta = primera ejecución − llegada; espera = retorno − tiempo de CPU (tareas sin E/S). Quantum pequeño: mejor respuesta, más cambios de contexto. Envejecimiento (aging): mitiga inanición por prioridades.

Ejemplo: A, B y C llegan en el instante 0, con ráfagas de 5, 3 y 1 unidades de tiempo. Sin coste de cambio de contexto:

| Política | Orden de ejecución | Espera media |
| --- | --- | --- |
| FCFS | A (0–5), B (5–8), C (8–9) | 13/3 ≈ 4,33 |
| SJF | C (0–1), B (1–4), A (4–9) | 5/3 ≈ 1,67 |

Para el mismo ejemplo, Round Robin con quantum 2 y cola inicial A, B, C produce:

| Intervalo | Proceso | CPU pendiente al terminar |
| --- | --- | ---: |
| 0–2 | A | 3 |
| 2–4 | B | 1 |
| 4–5 | C | 0 |
| 5–7 | A | 1 |
| 7–8 | B | 0 |
| 8–9 | A | 0 |

Finalización: A = 9, B = 8, C = 5. Esperas: 4, 5 y 4; media 13/3 ≈ 4,33. Respuestas: 0, 2 y 4; media 2.

### 2.3. Comunicación, sincronización e interbloqueo

IPC (Inter-Process Communication): memoria compartida, tuberías, sockets, colas de mensajes y señales. Sección crítica: código que accede a recursos compartidos y requiere coordinación.

| Mecanismo | Función |
| --- | --- |
| Mutex | Exclusión mutua con reglas de propiedad. |
| Semáforo | Contador de recursos o mecanismo de señalización. |
| Monitor | Encapsula recursos compartidos y sincronización. |
| Variable de condición | Permite esperar hasta que se cumpla una condición. |
| Barrera | Coordina la llegada de varios participantes a un punto. |

Condición de carrera: resultado dependiente de un orden de ejecución no controlado. <u>Interbloqueo</u> (deadlock): tareas que esperan indefinidamente recursos entre sí.

Condiciones de Coffman: exclusión mutua, retención y espera, ausencia de expropiación y espera circular. Impedir una evita el interbloqueo clásico por recursos. Inanición: espera indefinida mientras otras tareas progresan.

**Espera circular entre dos procesos**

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
    A["Proceso A"] -->|solicita| B["Recurso 2"]
    B -->|asignado a| C["Proceso B"]
    C -->|solicita| D["Recurso 1"]
    D -->|asignado a| A
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,C principal;
    class B,D categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Un semáforo binario admite los valores 0 y 1; un semáforo contador representa varias unidades disponibles. Las operaciones de espera y señalización son atómicas. Dekker, Peterson y el algoritmo de la panadería de Lamport son algoritmos clásicos de exclusión mutua. El algoritmo del banquero evita interbloqueos concediendo recursos solo si el sistema permanece en un estado seguro.

#### 2.3.1. Programación concurrente, multihilo y multiproceso

Concurrencia: progreso en intervalos solapados; paralelismo: ejecución simultánea. Multihilo: varias ejecuciones dentro de un proceso; multiproceso: procesos separados. Ambos admiten concurrencia sin paralelismo.

| Característica | Multiproceso | Multihilo |
| --- | --- | --- |
| Memoria | Espacios separados por defecto. | Memoria común dentro del proceso. |
| Comunicación | IPC: tuberías, sockets, memoria compartida explícita. | Variables compartidas y mecanismos de sincronización. |
| Aislamiento | Mayor separación de fallos y recursos. | Un fallo grave puede afectar al proceso completo. |
| Coste | Generalmente mayor en creación y comunicación. | Generalmente menor, según entorno. |

Asincronía: el llamador puede continuar sin esperar la operación; no exige hilo nuevo ni paralelismo. Pool: reutiliza trabajadores y reduce costes de creación. E/S: evitar bloqueos innecesarios; cálculo intensivo: aprovechar varios núcleos.

#### 2.3.2. Condiciones de carrera y progreso

contador = 0; dos hilos lo incrementan sin sincronización (lectura, cálculo y escritura).

| Paso | Hilo A | Hilo B | contador |
| --- | --- | --- | ---: |
| 1 | Lee 0. | — | 0 |
| 2 | — | Lee 0. | 0 |
| 3 | Escribe 1. | — | 1 |
| 4 | — | Escribe 1. | 1 |

Resultado 1 en vez de 2: actualización perdida. Solución: mutex para todo el incremento u operación atómica adecuada. Atomicidad individual ≠ atomicidad de una secuencia. Visibilidad según modelo de memoria y sincronización.

| Problema | Comportamiento |
| --- | --- |
| Race condition | El resultado depende del orden de ejecución. |
| Deadlock | Los participantes implicados no progresan porque esperan recursos entre sí. |
| Starvation (inanición) | Un participante espera indefinidamente mientras otros progresan. |
| Livelock | Los participantes siguen actuando, pero sus reacciones impiden el progreso útil. |
| Inversión de prioridad | Una tarea prioritaria espera un recurso de otra de menor prioridad; tareas intermedias pueden prolongar la espera. |

Equidad y aging mitigan inanición; herencia de prioridad mitiga inversión. Interbloqueo: prevención (romper condición de Coffman), evitación (estados seguros), detección y recuperación. Adquirir recursos en un orden total común elimina espera circular.

#### 2.3.3. Productor-consumidor y búfer limitado

Un productor deposita datos en un búfer compartido y un consumidor los extrae. Si el búfer está lleno, el productor espera; si está vacío, espera el consumidor. Un mutex protege el acceso al búfer y dos semáforos contadores representan los huecos libres (empty) y los elementos disponibles (full). En un búfer inicialmente vacío de capacidad N, los valores iniciales son empty = N, full = 0 y mutex = 1.

#### 2.3.4. Lectores y escritores

Varios lectores pueden consultar simultáneamente un recurso compartido. Un escritor necesita acceso exclusivo, sin otros escritores ni lectores activos. Una política que favorezca indefinidamente a un grupo puede causar inanición en el otro.

#### 2.3.5. Problema de los filósofos comensales

Cinco participantes comparten cinco recursos dispuestos en círculo. Cada uno necesita dos recursos contiguos. Si todos retienen uno y esperan el siguiente, se produce interbloqueo por espera circular. Adquirir los recursos en un orden común o concederlos conjuntamente permite evitar esa espera circular.

### 2.4. Gestión de memoria

| Técnica | Característica |
| --- | --- |
| Particiones fijas | Regiones de tamaño prefijado; posible fragmentación interna. |
| Particiones variables | Regiones ajustadas a necesidades; posible fragmentación externa. |
| Paginación | Divide espacio virtual y memoria física en páginas y marcos de tamaño fijo. |
| Segmentación | Divide el espacio lógico en regiones de longitud variable. |
| Memoria virtual | Abstrae el espacio de direcciones y permite cargar páginas según demanda. |

![Comparación de fragmentación interna, espacio libre dentro de unidades asignadas, y externa, huecos dispersos entre procesos.](../../recursos/imagenes/fragmentacion-memoria.svg)

La <u>fragmentación interna</u> aparece dentro de una unidad ya asignada: si la última página de 4 KiB solo necesita 3 KiB, se desaprovecha 1 KiB. La <u>fragmentación externa</u> aparece entre unidades asignadas: puede haber memoria libre suficiente en total, pero repartida en huecos demasiado pequeños para una región contigua. En la asignación ordinaria de marcos, la paginación evita la fragmentación externa, pero no la interna.

El SO administra las tablas de páginas de la MMU y trata las excepciones por páginas ausentes o accesos no válidos.

Con páginas de 4096 B, la dirección virtual 12300 corresponde a la página 3 y desplazamiento 12. Si la página está asignada al marco 7, la dirección física es 7 × 4096 + 12 = 28684 B.

![TLB con acierto para página 3 y fallo para página 4, consulta a tabla de páginas, conservación del desplazamiento y distinción respecto al fallo de página.](../../recursos/imagenes/tlb-aciertos-fallos-traduccion.svg)

| Reemplazo de páginas | Criterio |
| --- | --- |
| FIFO | Sustituye la página que lleva más tiempo cargada. |
| Óptimo | Sustituye la que se utilizará más tarde; referencia teórica. |
| LRU | Sustituye la menos recientemente utilizada. |
| Reloj (Clock) | Aproxima LRU mediante bits de referencia. |

Segmentación: número de segmento y desplazamiento. Tabla de segmentos: base y longitud. Si 0 ≤ desplazamiento < longitud, dirección física = base + desplazamiento (modelo simple). Segmentación paginada: cada segmento dividido en páginas.

![Segmentos de código, datos y pila ubicados en regiones físicas no contiguas, con tabla de base y longitud y traducción de ejemplo.](../../recursos/imagenes/segmentacion-memoria-base-limite.svg)

NRU (Not Recently Used) agrupa las páginas mediante bits R (referencia) y M (modificación). Prefiere la clase disponible de menor número:

| Clase | R | M |
| --- | ---: | ---: |
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 2 | 1 | 0 |
| 3 | 1 | 1 |

R se reinicia periódicamente según implementación. Página modificada: posible escritura. Anomalía de Belady: más marcos pueden causar más fallos con FIFO; no con LRU ni óptimo clásicos.

Swap: intercambio con almacenamiento auxiliar. Hiperpaginación (thrashing): exceso de fallos y transferencias de páginas. Memoria virtual ≠ caché.

![Correspondencia de cuatro páginas virtuales con marcos físicos no contiguos mediante una tabla de páginas implícita.](../../recursos/imagenes/paginacion-marcos.svg)

### 2.5. Entrada/salida y dispositivos

El SO ofrece interfaces uniformes y utiliza controladores específicos. Puede emplear sondeo, interrupciones y DMA.

El buffering, la caché y el spooling cumplen funciones distintas: acomodar ritmos, acelerar accesos y poner trabajos en cola.

## 3. Sistemas de archivos: fundamentos comunes

### 3.1. Organización lógica y física

Un <u>sistema de archivos</u> define estructuras y reglas de nombres, localización, almacenamiento y protección de archivos y directorios. No equivale a disco, partición ni formato documental.

Dispositivo → partición o volumen → sistema de archivos → directorios y archivos.

| Elemento | Concepto |
| --- | --- |
| Sector lógico | Unidad de direccionamiento que presenta el dispositivo. |
| Bloque o clúster | Unidad de asignación del sistema de archivos. |
| Partición | Región delimitada de un dispositivo. |
| Volumen | Unidad lógica de almacenamiento; puede abarcar varias regiones. |
| Metadatos | Nombre, tamaño, permisos, fechas, referencias a datos y otros atributos. |
| Directorio | Estructura que relaciona nombres con archivos o subdirectorios. |
| Formateo | Creación de las estructuras de un sistema de archivos. |
| Montaje | Incorporación de un sistema de archivos al espacio de nombres. |

Archivo de 5000 B, clústeres de 4096 B: 2 clústeres (8192 B), 3192 B sin utilizar, sin compresión, almacenamiento residente, dispersión u otras optimizaciones.

### 3.2. Asignación, espacio libre y recuperación

| Método | Características |
| --- | --- |
| Contigua | Bloques consecutivos; buen acceso directo, crecimiento complicado. |
| Enlazada | Cada bloque referencia al siguiente; favorece acceso secuencial. |
| Indexada | Una estructura de índices identifica bloques de datos. |
| Extensiones (extents) | Describen rangos consecutivos mediante inicio y longitud. |

![Bloques físicos de un archivo con asignación contigua, enlazada e indexada; se distinguen posiciones y referencias.](../../recursos/imagenes/asignacion-bloques-ficheros.svg)

Espacio libre: mapas de bits, listas u otras estructuras. Journaling: diario de cambios para recuperar consistencia, no garantiza conservar datos pendientes. Copy-on-write (CoW): escribe nuevas versiones en otras ubicaciones antes de actualizar referencias; facilita instantáneas en ciertos diseños.

Las instantáneas capturan un estado, la redundancia permite seguir funcionando ante ciertos fallos y las copias facilitan recuperar datos.

### 3.3. Rutas, enlaces y acceso

Ruta absoluta: desde raíz; relativa: desde directorio actual u otra base. Enlace duro: otro nombre del mismo archivo. Simbólico: referencia a ruta, puede quedar roto. Restricciones de directorios, volúmenes y permisos según SO.

| Característica | Windows | Unix/Linux |
| --- | --- | --- |
| Raíz habitual | Letra de unidad, punto de montaje o ruta UNC. | Raíz única /. |
| Separador habitual | Barra inversa. | Barra /. |
| Nombres | Habitualmente conserva mayúsculas y no distingue su uso; existen excepciones. | Habitualmente distingue mayúsculas; depende del sistema de archivos. |
| Ocultos | Atributo de archivo. | Convención de nombre iniciado por punto. |
| Extensiones | Asociaciones y convenciones de aplicaciones. | Convenciones; no determinan por sí solas ejecución. |

![Dos nombres para un mismo inodo en un enlace duro frente a enlace simbólico que apunta a una ruta; efecto de eliminar el destino.](../../recursos/imagenes/enlaces-duros-simbolicos-inodos.svg)

## 4. Sistemas Windows

### 4.1. Evolución y arquitectura

Windows 9x: familia histórica basada en DOS. Windows NT: base de clientes y servidores modernos; núcleo híbrido, multitarea preventiva, memoria virtual y protección de espacios de direcciones.

| Familia | Características |
| --- | --- |
| Windows 95, 98 y Me | Familia histórica vinculada a MS-DOS. |
| Windows NT, 2000 y XP | Evolución de la arquitectura NT; XP la extendió al mercado doméstico. |
| Windows Vista, 7, 8, 10 y 11 | Ediciones cliente de la familia NT. |
| Windows Server | Ediciones orientadas a servicios y administración de infraestructura. |

**Arquitectura funcional de Windows NT**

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
    A["Aplicaciones y servicios"]
    A --> B["API Win32 y bibliotecas"]
    B --> C["Interfaz de servicios nativos"]
    C --> D["Ejecutivo de Windows"]
    D --> E["Núcleo y controladores"]
    E --> F["HAL y hardware"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Ejecutivo: gestores de objetos, memoria, procesos/hilos, E/S y seguridad. Núcleo: mecanismos de bajo nivel, planificación e interrupciones. HAL (Hardware Abstraction Layer): abstracción del hardware. Win32: API, no núcleo.

| Interfaz o tecnología | Contexto |
| --- | --- |
| Luna | Interfaz de Windows XP. |
| Aero | Interfaz gráfica asociada a Windows Vista y 7. |
| Modern UI / Metro | Diseño de Windows 8 y Windows Phone. |
| Fluent Design / WinUI | Lenguaje de diseño y tecnología de interfaz de Windows moderno; no son el núcleo ni todo el escritorio. |
| WSL | Subsistema de Windows para ejecutar entornos Linux. |

WSL (Windows Subsystem for Linux) 1: traducción de llamadas Linux; WSL 2: núcleo Linux en máquina virtual ligera. `wsl -l -v`: distribuciones y versiones. HAL abstrae hardware; VFS, sistemas de archivos.

### 4.2. Arranque, procesos y servicios

UEFI: Windows Boot Manager lee BCD (Boot Configuration Data) y ejecuta el cargador, que carga núcleo y controladores de arranque. BIOS: mecanismo inicial distinto. Después se crean procesos del sistema, servicios y sesión.

| Componente | Función |
| --- | --- |
| `ntoskrnl.exe` | Núcleo y Ejecutivo. |
| `smss.exe` | Administrador de sesiones. |
| `csrss.exe` | Subsistema de ejecución cliente/servidor de Windows. |
| `wininit.exe` | Inicialización de la sesión del sistema. |
| `services.exe` | Administrador de control de servicios (SCM). |
| `lsass.exe` | Servicios de seguridad local y autenticación. |
| `winlogon.exe` | Gestión del inicio de sesión interactivo. |
| `explorer.exe` | Shell gráfico habitual del usuario. |

SCM (Service Control Manager): servicios automáticos, manuales o condicionados. Administrador de tareas: procesos y consumo. `pagefile.sys`: respaldo de memoria comprometida y diagnóstico; `hiberfil.sys`: hibernación e inicio rápido cuando procede.

NT anterior a Vista: NTLDR y `boot.ini`. Moderno: Boot Manager/BCD, `winload.exe` o `winload.efi` (carga), `winresume` (reanuda hibernación). `svchost.exe`: aloja servicios implementados como bibliotecas, en distintas instancias.

| Rol de Windows Server | Función |
| --- | --- |
| AD DS | Servicio de dominio e identidades. |
| DNS / DHCP | Resolución de nombres y asignación de configuración IP. |
| Hyper-V | Virtualización. |
| File and Storage Services | Archivos, volúmenes y recursos compartidos. |
| Print and Document Services | Servicios de impresión. |
| IIS | Servidor web y plataforma de alojamiento de aplicaciones. |

Server Core es una opción de instalación sin el escritorio completo. Nano Server se orienta actualmente a imágenes de contenedor, no a una instalación general equivalente a Server Core. Windows Server 2025 pertenece a la familia NT de servidor.

#### 4.2.1. Estados y planificación de hilos en Windows NT

Windows planifica hilos; los del mismo proceso pueden estar en estados distintos.

| Estado (`ThreadState` / ETW) | Código habitual | Significado |
| --- | ---: | --- |
| Initialized | 0 | Inicializado; aún no ha comenzado a ejecutarse. |
| Ready | 1 | Disponible para ejecución; espera CPU. |
| Running | 2 | Ejecutándose en un procesador lógico. |
| Standby | 3 | Seleccionado como próximo hilo para un procesador. |
| Terminated | 4 | Ha finalizado. |
| Waiting | 5 | Espera un evento o recurso. |
| Transition | 6 | Pendiente de un recurso necesario distinto de la CPU. |
| DeferredReady | 7 | Preparación diferida antes de completar la incorporación a la planificación. |

Códigos de diagnóstico Win32_Thread y ETW CSwitch, no enumeración exhaustiva de estados internos. Algunas API usan subconjuntos o nombres como Wait; DeferredReady está documentado en ETW.

**Windows NT: estados y transiciones de un hilo**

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
    A["Initialized<br/>Inicializado"] --> B["Ready<br/>Preparado para CPU"]
    B -->|selección| C["Standby<br/>Próximo hilo elegido"]
    C -->|asignación de CPU| D["Running<br/>En ejecución"]
    D -->|fin de quantum o expulsión| B
    D -->|espera de evento o recurso| E["Waiting<br/>En espera"]
    E -->|evento satisfecho| B
    D -->|finalización| F["Terminated<br/>Finalizado"]
    E -.->|posible estado transitorio| G["Transition<br/>Recurso pendiente"]
    E -.->|posible preparación diferida| H["DeferredReady<br/>Preparación diferida"]
    G -.->|recurso disponible| B
    H -.->|preparación completada| B
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,G,H categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Flechas continuas: ciclo principal; discontinuas: transiciones posibles. Planificación preventiva por prioridad de hilo; reparto de intervalos entre listos de igual prioridad. Suspensión mediante contador ≠ Standby/Transition. «No responde» no es un estado del planificador.

Consulta de estados de hilos con PowerShell y CIM en Windows:

```powershell
Get-CimInstance -ClassName Win32_Thread |
    Select-Object ProcessHandle, Handle, ThreadState, ThreadWaitReason
```

`ProcessHandle` identifica el proceso y `Handle` el hilo en esta clase. `ThreadWaitReason` es significativo cuando el hilo está en espera. Los valores pueden cambiar entre consultas.

### 4.3. Directorios y rutas de Windows

```text
C:\
├── Windows\
│   ├── System32\
│   ├── SysWOW64\
│   ├── WinSxS\
│   └── Temp\
├── Program Files\
├── Program Files (x86)\
├── ProgramData\
└── Users\
    ├── Public\
    └── usuario\
        ├── Desktop\
        ├── Documents\
        └── AppData\
            ├── Local\
            ├── LocalLow\
            └── Roaming\
```

Esquema habitual de una instalación de Windows de 64 bits; las ubicaciones, nombres mostrados y carpetas presentes pueden variar.

| Directorio | Finalidad |
| --- | --- |
| Windows | Archivos del sistema operativo. |
| `System32` | Binarios y bibliotecas nativos del sistema; en Windows x64 incluye componentes de 64 bits. |
| `SysWOW64` | Componentes de compatibilidad de 32 bits en Windows x64. WoW64 permite ejecutar aplicaciones de 32 bits, pero no cargar una DLL de arquitectura distinta dentro de un mismo proceso. Los procesos de arquitecturas diferentes pueden comunicarse mediante IPC o RPC. |
| `WinSxS` | Almacén de componentes del sistema. |
| `Program Files` | Aplicaciones; habitualmente nativas en Windows x64. |
| `Program Files (x86)` | Aplicaciones de 32 bits en Windows x64. |
| `ProgramData` | Datos compartidos por aplicaciones. |
| `Users` | Perfiles de usuarios. |
| `AppData\Local` | Datos locales del perfil, cachés y aplicaciones. |
| `AppData\Roaming` | Datos de perfil susceptibles de itinerancia según configuración. |
| `AppData\LocalLow` | Datos de aplicaciones que utilizan niveles de integridad bajos. |

| Variable CMD | Finalidad |
| --- | --- |
| `%SystemRoot%` | Directorio del sistema operativo. |
| `%SystemDrive%` | Unidad del sistema. |
| `%USERPROFILE%` | Directorio del perfil del usuario. |
| `%APPDATA%` | Ubicación de datos itinerantes del perfil. |
| `%LOCALAPPDATA%` | Datos locales del perfil. |
| `%TEMP%` | Directorio temporal configurado. |
| `%PATH%` | Directorios de búsqueda de ejecutables. |

En PowerShell se accede a las variables mediante expresiones como `$env:USERPROFILE`. Una ruta UNC (Universal Naming Convention) como `\\servidor\recurso\documento.txt` identifica un recurso compartido sin necesidad de asignar una letra. `C:\datos` es absoluta; `C:datos` es relativa al directorio actual de la unidad C.

### 4.4. Sistemas de archivos de Windows

#### 4.4.1. FAT y exFAT

FAT (File Allocation Table) registra la cadena de clústeres de cada archivo mediante una tabla de asignación. FAT12, FAT16 y FAT32 se distinguen principalmente por el ancho de sus entradas; en FAT32 solo 28 bits de cada entrada se utilizan para valores de clúster.

**Asignación enlazada mediante FAT**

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
    A["Entrada de directorio<br/>Archivo: primer clúster 5"] --> B["FAT: 5 apunta a 9"]
    B --> C["FAT: 9 apunta a 12"]
    C --> D["FAT: 12 indica fin"]
    B -.-> E["Clúster 5"]
    C -.-> F["Clúster 9"]
    D -.-> G["Clúster 12"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

FAT32 admite archivos de hasta **4 GiB − 1 B**. El límite de volumen depende del tamaño de clúster, sector, implementación y herramienta de formateo; no debe confundirse con el límite de archivo ni con una restricción de una utilidad concreta. FAT no proporciona las ACL ni el journaling de NTFS.

exFAT: almacenamiento extraíble e intercambio; mapa de asignación, archivos mayores que el límite FAT32. Volumen recomendado hasta aproximadamente 512 TB según tamaño de clúster y estructura; distinguir de límites teóricos y de implementación.

| Sistema de archivos | Windows | macOS | Linux |
| --- | --- | --- | --- |
| FAT32 | Lectura y escritura. | Lectura y escritura. | Lectura y escritura. |
| exFAT | Lectura y escritura. | Lectura y escritura nativas. | Lectura y escritura con controlador compatible. |
| NTFS | Lectura y escritura nativas. | Lectura nativa; escritura no habilitada de forma general por defecto. | Lectura y escritura con controlador compatible. |
| APFS | Sin soporte nativo ordinario. | Lectura y escritura nativas. | Soporte dependiente de herramientas externas. |

#### 4.4.2. NTFS

NTFS (New Technology File System): habitual en Windows moderno. MFT (Master File Table): registros con atributos de archivos y directorios.

**Estructuras principales de NTFS**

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
    A["Volumen NTFS"] --> B["MFT: registros de archivos"]
    A --> C["Metadatos del volumen"]
    B --> D["Atributos residentes"]
    B --> E["Atributos no residentes"]
    E --> F["Clústeres de datos"]
    C --> G["Mapa de ocupación y diario"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Estructura o función | Finalidad |
| --- | --- |
| `$MFT` | Registros de archivos y directorios. |
| `$MFTMirr` | Copia de registros iniciales esenciales de la MFT. |
| `$Bitmap` | Mapa de ocupación de clústeres. |
| `$LogFile` | Diario de operaciones de metadatos para recuperación. |
| `$Secure` | Almacena descriptores de seguridad compartidos. |
| Diario USN | Registra cambios de archivos para aplicaciones y servicios; no es el mismo diario que `$LogFile`. |
| ADS | Flujos de datos alternativos asociados a un archivo. |

NTFS admite listas de control de acceso, enlaces duros, puntos de reanálisis, archivos dispersos, compresión y EFS (Encrypting File System) según las características del entorno. EFS cifra archivos mediante claves vinculadas a usuarios; BitLocker cifra volúmenes y no sustituye los permisos de acceso.

Datos pequeños: atributos residentes en MFT; mayores: normalmente no residentes, con referencias a clústeres. Journaling: consistencia de metadatos, no copia de seguridad.

#### 4.4.3. ReFS y otros sistemas

ReFS (Resilient File System): integridad, escalabilidad y resiliencia. Sumas de comprobación de metadatos, flujos de integridad opcionales para datos; posible corrección con almacenamiento redundante compatible. Disponibilidad, arranque y funciones según edición/versión.

| Sistema | Uso habitual | Características |
| --- | --- | --- |
| FAT12 / FAT16 | Soportes antiguos o pequeños. | Tabla FAT; sin ACL de NTFS. |
| FAT32 | Intercambio y dispositivos compatibles. | Archivo máximo 4 GiB − 1 B. |
| exFAT | Memorias flash extraíbles. | Archivos grandes; sin ACL NTFS. |
| NTFS | Volúmenes Windows. | MFT, diario y seguridad detallada. |
| ReFS | Escenarios de datos compatibles. | Integridad y resiliencia. |
| ISO 9660 / CDFS | CD-ROM. | Organización de medios ópticos. |
| UDF | Medios ópticos y otros usos compatibles. | Formato de disco universal. |

### 4.5. Registro, usuarios y seguridad

<u>Registro de Windows</u>: base de datos jerárquica de configuración (claves, subclaves, valores). Hive: conjunto lógico de datos respaldado por archivos u otras fuentes.

| Raíz | Contenido |
| --- | --- |
| `HKEY_LOCAL_MACHINE` (HKLM) | Configuración del equipo. |
| `HKEY_CURRENT_USER` (HKCU) | Configuración del usuario actual. |
| `HKEY_USERS` (HKU) | Perfiles de usuarios cargados. |
| `HKEY_CLASSES_ROOT` (HKCR) | Vista combinada de asociaciones y registro de clases. |
| `HKEY_CURRENT_CONFIG` (HKCC) | Vista de configuración de hardware actual. |

Los tipos de valores incluyen `REG_SZ` (cadena), `REG_EXPAND_SZ` (cadena expandible), `REG_MULTI_SZ` (varias cadenas), `REG_DWORD`, `REG_QWORD` y `REG_BINARY`. La modificación del registro puede afectar al funcionamiento del sistema.

Un SID (Security Identifier) identifica usuarios, grupos y otras entidades de seguridad. El token de acceso representa identidad, grupos y privilegios. Un descriptor de seguridad contiene propietario y listas de control de acceso.

| Concepto | Función |
| --- | --- |
| DACL | Define permisos concedidos y denegados mediante entradas ACE. |
| SACL | Define auditoría y otros controles de seguridad según la ACE. |
| Herencia | Propaga entradas configuradas desde contenedores superiores. |
| UAC | Controla la elevación de privilegios administrativos. |
| EFS | Cifrado a nivel de archivo en NTFS. |
| BitLocker | Cifrado de volumen en ediciones y configuraciones compatibles. |

| Permiso NTFS básico | Alcance general |
| --- | --- |
| Control total | Incluye modificación de permisos y demás operaciones admitidas. |
| Modificar | Lectura, escritura y eliminación. |
| Lectura y ejecución | Lectura y ejecución de archivos, según objeto. |
| Mostrar contenido | Enumeración de carpetas. |
| Lectura | Consultar datos y atributos según permisos. |
| Escritura | Crear o modificar datos según permisos. |

Permisos efectivos: token, orden de ACE, herencia y privilegios. SMB: deben autorizar tanto el recurso compartido como el sistema de archivos. Una denegación explícita puede prevalecer según orden de evaluación de ACL.

Un grupo de trabajo gestiona cuentas localmente. Un dominio de Active Directory permite gestión centralizada de identidades, equipos y políticas. Active Directory Domain Services utiliza, entre otros mecanismos, LDAP, Kerberos y DNS.

#### 4.5.1. Active Directory y directivas de grupo

AD DS organiza objetos en dominios, árboles y bosques. Un controlador de dominio (DC) mantiene una réplica del directorio; `ntds.dit` es su base de datos. SAM almacena información de cuentas locales, incluidos hashes de contraseña; no es la base de datos de cuentas de dominio.

| Elemento | Función |
| --- | --- |
| Bosque | Conjunto de dominios con esquema y configuración comunes. |
| Árbol | Dominios con espacio de nombres DNS contiguo. |
| OU (unidad organizativa) | Contenedor para organizar objetos, delegar administración y vincular GPO. |
| Catálogo global | Réplica de todos los objetos del bosque con conjunto parcial de atributos de otros dominios. |
| Grupo global | Miembros principalmente del propio dominio; permite conceder permisos en dominios que confíen. |
| Grupo local de dominio | Se utiliza para asignar permisos a recursos de su dominio. |
| Grupo universal | Agrupa identidades de distintos dominios del bosque según reglas de pertenencia. |
| GPO | Objeto de directiva de grupo, con configuraciones de usuario y equipo. |

Confianza: autenticación entre dominios, no acceso automático a recursos. Grupos de seguridad: permisos; distribución: mensajes. GPO: orden local, sitio, dominio, OU (LSDOU), con excepciones de precedencia, herencia, filtrado y aplicación forzada.

| Rol FSMO | Ámbito y función |
| --- | --- |
| Maestro de esquema (Schema Master) | Bosque; cambios del esquema. |
| Maestro de nombres de dominio (Domain Naming Master) | Bosque; cambios en el espacio de nombres del bosque. |
| Maestro RID (RID Master) | Dominio; asigna bloques de identificadores relativos a los DC. |
| Emulador PDC (PDC Emulator) | Dominio; funciones de tiempo, contraseñas y compatibilidad. |
| Maestro de infraestructura (Infrastructure Master) | Dominio; actualiza determinadas referencias entre dominios. |

#### 4.5.2. Protección y administración

AppLocker: control de aplicaciones, no antivirus. Microsoft Defender Antivirus: protección frente a código malicioso; Windows Defender Firewall: tráfico de red. BitLocker: protectores TPM, PIN, clave de inicio o recuperación. UAC: consentimiento/credenciales para determinadas elevaciones, no toda escritura del registro.

Hives bajo HKLM: SAM, SYSTEM, SOFTWARE y SECURITY; `NTUSER.DAT` respalda gran parte de HKCU. .reg: importación/exportación. WMI (Windows Management Instrumentation): infraestructura administrativa, distinta de SNMP. WMIC: cliente histórico retirado de versiones modernas; preferir `Get-CimInstance`.

### 4.6. Herramientas gráficas de administración

| Herramienta | Función |
| --- | --- |
| Administrador de tareas | Procesos, rendimiento, inicio y consumo. |
| Administración de equipos (`compmgmt.msc`) | Consola que reúne herramientas administrativas. |
| Administración de discos (`diskmgmt.msc`) | Discos, particiones y volúmenes. |
| Administrador de dispositivos (`devmgmt.msc`) | Dispositivos y controladores. |
| Visor de eventos (`eventvwr.msc`) | Registros de aplicaciones, sistema y seguridad. |
| Servicios (`services.msc`) | Estado y configuración de servicios. |
| Programador de tareas (`taskschd.msc`) | Ejecución programada de tareas. |
| Editor del registro (`regedit.exe`) | Consulta y modificación de claves. |
| Directiva de grupo local (`gpedit.msc`) | Políticas locales, según edición. |
| Monitor de rendimiento (`perfmon.exe`) | Contadores y seguimiento de rendimiento. |
| Monitor de recursos (`resmon.exe`) | CPU, memoria, disco y red. |
| Información del sistema (`msinfo32.exe`) | Configuración de hardware y software. |

MMC (Microsoft Management Console) aloja complementos administrativos. No todas las consolas están disponibles en todas las ediciones.

### 4.7. Consola CMD

CMD (`cmd.exe`): intérprete de Windows, comandos internos y programas externos. Scripts .bat/.cmd. FOR: variables con %% en scripts, % en consola.

Cambios, reparaciones y borrados: verificar destino y disponer de autorización administrativa cuando proceda.

#### 4.7.1. Archivos y directorios

| Comando | Función y opciones relevantes |
| --- | --- |
| `dir` | Lista archivos; `/a` incluye los ocultos y de sistema, admite filtros por atributos; `/s` recorre subdirectorios. |
| `cd` / `chdir` | Cambia directorio; `/d` cambia también unidad. |
| `tree` | Árbol de directorios; `/f` incluye archivos. |
| `md` / `mkdir` | Crea directorios. |
| `rd` / `rmdir` | Elimina directorios; `/s` elimina el árbol y exige precaución. |
| `copy` | Copia archivos. |
| `xcopy` | Copia archivos y árboles; `/e` incluye subdirectorios vacíos. |
| `robocopy` | Copia robusta de directorios; `/e` incluye subdirectorios vacíos, `/l` solo enumera acciones. |
| `move` | Mueve archivos o directorios según contexto. |
| `ren` / `rename` | Cambia nombres. |
| `del` / `erase` | Elimina archivos sin pasar normalmente por la Papelera. |
| `type` | Muestra contenido textual. |
| `more` | Pagina texto. |
| `find` / `findstr` | Busca cadenas o patrones en texto. |
| `fc` | Compara archivos. |
| `attrib` | Consulta o modifica atributos; +h activa oculto, `-h` lo retira. |
| `where` | Localiza archivos o ejecutables según opciones y rutas. |
| `mklink` | Crea enlaces simbólicos; `/h` crea enlace duro, `/j` unión de directorio. |

```bat
dir /a "%USERPROFILE%"
tree "%USERPROFILE%\Documents" /f
where cmd
robocopy .\origen .\destino /e /l
```

La simulación de `robocopy` no copia ni elimina. `/mir` puede borrar elementos exclusivos del destino, a diferencia de `/e`.

#### 4.7.2. Discos y sistemas de archivos

| Comando | Función |
| --- | --- |
| `vol` | Muestra etiqueta y número de serie del volumen. |
| `label` | Consulta o cambia etiqueta de volumen. |
| `fsutil fsinfo` | Consulta información de sistemas de archivos; puede requerir elevación. |
| `chkdsk` | Comprueba volumen; `/f` corrige errores y `/r` busca sectores defectuosos e intenta recuperar datos legibles. |
| `diskpart` | Administración interactiva de discos, particiones y volúmenes. |
| `format` | Crea un sistema de archivos; destruye o invalida datos existentes según operación. |
| `convert` | Convierte volúmenes FAT/FAT32 a NTFS en escenarios admitidos. |
| `defrag` | Analiza u optimiza volúmenes según soporte y opciones. |
| `mountvol` | Lista o administra puntos de montaje de volúmenes. |
| `compact` | Consulta o administra compresión NTFS. |
| `cipher` | Consulta o administra EFS. |
| `manage-bde` | Administra y consulta BitLocker, según edición. |

```bat
vol C:
chkdsk C:
mountvol
manage-bde -status
```

CHKDSK sin modificadores de reparación realiza una comprobación; la reparación puede requerir desmontaje o reinicio. DiskPart incluye las órdenes list disk, list volume, select y detail; clean, delete y format pueden destruir estructuras o datos. No ejecutar estas últimas sobre discos reales sin una copia y verificación del destino.

#### 4.7.3. Procesos, servicios y sistema

| Procesos, servicios y sistema | Función |
| --- | --- |
| `tasklist` | Lista procesos; `/svc` muestra servicios asociados. |
| `taskkill` | Finaliza procesos por PID o nombre; `/f` fuerza. |
| `start` | Inicia un programa o una nueva ventana según sintaxis. |
| `sc query` | Consulta servicios y su estado. |
| `sc start` / `sc stop` | Inicia o detiene un servicio autorizado. |
| `net start` / `net stop` | Lista, inicia o detiene servicios. |
| `systeminfo` | Información del sistema y configuración. |
| `hostname` | Nombre del equipo. |
| `ver` | Versión informada por CMD. |
| `driverquery` | Lista controladores instalados. |
| `schtasks` | Consulta y administra tareas programadas. |
| `shutdown` | Apaga, reinicia o programa acciones de cierre. |
| `sfc` | Comprueba archivos protegidos del sistema; `/scannow` intenta repararlos. |
| `DISM` | Mantiene imágenes Windows y almacén de componentes. |
| `wevtutil` | Consulta y administra registros de eventos. |
| `reg query` | Consulta el registro; reg add y reg delete lo modifican. |
| `powercfg /a` | Consulta estados de suspensión disponibles. |
| `bcdedit /enum` | Consulta configuración de arranque; los cambios pueden impedir iniciar Windows. |

```bat
tasklist /svc
sc query
systeminfo
schtasks /query
sfc /verifyonly
```

SFC con `/verifyonly` verifica sin reparar y requiere una consola elevada. DISM `/Online` `/Cleanup-Image` `/CheckHealth` consulta si se ha marcado corrupción del almacén de componentes; `/ScanHealth` analiza y `/RestoreHealth` intenta repararlo.

#### 4.7.4. Usuarios, permisos y red

| Usuarios y permisos | Función |
| --- | --- |
| `whoami` | Identidad; `/all` muestra información del token. |
| `net user` | Consulta o administra cuentas locales o del dominio según opciones. |
| `net localgroup` | Consulta o administra grupos locales. |
| `net accounts` | Consulta políticas de cuentas; admite cambios con opciones autorizadas. |
| `icacls` | Consulta y modifica DACL de archivos y directorios. |
| `takeown` | Permite asumir propiedad con autorización; no concede automáticamente todos los permisos. |
| `runas` | Ejecuta un programa con otras credenciales; no equivale a elevación UAC. |
| `certutil` | Consulta certificados y realiza operaciones criptográficas, como `-hashfile`. |

| Directivas y Active Directory | Función |
| --- | --- |
| `gpresult` | Directivas aplicadas; `/r` resumen, `/scope` USER o COMPUTER, `/h` HTML, `/x` XML. |
| `gpupdate` | Actualiza directivas; `/force` reaplica, `/target` selecciona USER o COMPUTER. |
| `dsquery` / `dsget` | Consultan objetos y atributos de AD DS; requieren herramientas y permisos adecuados. |
| `dsadd` / `dsmod` / `dsmove` / `dsrm` | Crean, modifican, mueven y eliminan objetos de directorio. |
| `ntdsutil` | Administración avanzada de AD DS; cambios reservados a administradores autorizados. |
| `netdom query fsmo` | Consulta titulares de los roles FSMO. |

| Red y acceso remoto | Función |
| --- | --- |
| `ipconfig` | Configuración IP; `/all` detalle, `/displaydns` caché DNS, `/flushdns` la vacía; `/release` y `/renew` liberan y renuevan DHCP, pudiendo interrumpir la conexión. |
| `getmac` | Consulta direcciones MAC. |
| `ping` | Comprueba alcance mediante ICMP cuando se permite. |
| `tracert` | Traza saltos hasta un destino. |
| `pathping` | Combina análisis de ruta y estadísticas de pérdida. |
| `nslookup` | Consulta DNS. |
| `netstat` | Conexiones y puertos; `-ano` incluye PID y direcciones numéricas. |
| `route print` | Tabla de rutas. |
| `arp -a` | Caché ARP. |
| `arp -d 192.0.2.10` | Elimina la entrada ARP indicada en Windows, con permisos adecuados; puede aprenderse de nuevo al comunicarse. |
| `net use` | Conexiones a recursos compartidos. |
| `net accounts` | Consulta o modifica las directivas de contraseñas y de cuentas locales según opciones. |
| `net share` | Recursos compartidos del equipo. |
| `net session` | Consulta sesiones SMB del servidor, según permisos. |
| `netsh` | Consulta y configura componentes de red. |
| `mstsc` | Cliente de escritorio remoto. |
| `msg` | Envía mensajes a sesiones autorizadas. |

```bat
whoami /all
icacls "%USERPROFILE%\Documents"
ipconfig /all
netstat -ano
route print
```

En herramientas de AD DS, `dsquery user domainroot -disabled` consulta cuentas deshabilitadas. Las operaciones de administración de dominio requieren RSAT (Remote Server Administration Tools) o herramientas de Windows Server y permisos específicos. Los modificadores de `gpupdate` `/boot` y `/logoff` pueden provocar reinicio o cierre de sesión cuando sea necesario.

#### 4.7.5. Variables, operadores y redirecciones

| Expresión | Función |
| --- | --- |
| `set` | Consulta o establece variables del entorno de la consola. |
| `echo` | Escribe texto; echo off desactiva el eco de órdenes. |
| `cls` | Limpia pantalla. |
| `help` | Ayuda de comandos internos. |
| Comando seguido de `/?` | Ayuda de numerosas herramientas. |
| `>` y `>>` | Sobrescribe o añade salida estándar a un archivo. |
| `2>` | Redirige salida de error. |
| Pipe | Encadena salida textual con entrada de otro comando. |
| `&&` | Ejecuta la orden siguiente si la anterior tiene éxito. |
| `IF` / `FOR` | Condiciones y repeticiones en CMD. |

CMD expone el código de retorno mediante `ERRORLEVEL`; su interpretación depende del programa. Por ejemplo, `robocopy` utiliza códigos propios que no equivalen directamente a éxito o error.

### 4.8. PowerShell

PowerShell: shell y lenguaje de automatización orientado a objetos. Windows PowerShell 5.1: .NET Framework; PowerShell 7: .NET moderno, multiplataforma. Funciones y módulos según plataforma/versión.

Cmdlets: patrón Verb-Noun. Canalización de objetos entre cmdlets; comandos nativos intercambian texto o bytes según versión/contexto.

#### 4.8.1. Archivos, directorios y texto

| Cmdlet | Función |
| --- | --- |
| `Get-Location` / `Set-Location` | Consulta o cambia directorio. |
| `Get-ChildItem` | Lista elementos; `-Force` incluye ocultos, `-Recurse` recorre subdirectorios. |
| `Get-Item` | Obtiene un elemento concreto. |
| `New-Item` | Crea archivo, directorio u otro elemento del proveedor. |
| `Copy-Item` / `Move-Item` | Copia o mueve elementos. `Copy-Item -Path C:\Practica\Origen -Destination C:\Practica\Copia -Recurse` copia el árbol; el resultado depende de si el destino existe. Un comodín `Origen\*` selecciona su contenido; `-Force` permite incluir elementos ocultos cuando el proveedor lo admite, sin eludir permisos. |
| `Rename-Item` | Renombra elementos. |
| `Remove-Item` | Elimina elementos; `-Recurse` amplía el alcance. |
| `Get-Content` | Lee contenido; `-Tail` limita a últimas líneas. |
| `Set-Content` / `Add-Content` | Sustituye o añade contenido. |
| `Select-String` | Busca patrones en texto. |
| `Test-Path` | Comprueba existencia de una ruta. |
| `Get-FileHash` | Calcula una huella; SHA256 por defecto. |
| `Compress-Archive` / `Expand-Archive` | Empaqueta y extrae ZIP. |

```powershell
Get-ChildItem -Path . -File |
    Where-Object { $_.Length -gt 1MB } |
    Sort-Object -Property Length -Descending |
    Select-Object Name, Length
```

Archivos de más de 1 MiB del directorio actual; `1MB` = 1024² bytes en PowerShell.

#### 4.8.2. Administración del sistema

| Procesos, servicios y diagnóstico | Función |
| --- | --- |
| `Get-Process` | Consulta procesos. |
| `Start-Process` / `Stop-Process` | Inicia o termina procesos. |
| `Get-Service` | Consulta servicios. |
| `Start-Service` / `Stop-Service` | Inicia o detiene servicios. |
| `Get-CimInstance` | Consulta información mediante CIM. |
| `Get-WinEvent` | Consulta eventos de Windows. |
| `Get-ScheduledTask` | Consulta tareas programadas. |
| `Get-ComputerInfo` | Información del equipo Windows. |
| `Get-Date` / `Get-TimeZone` | Consulta fecha, hora y zona horaria. |
| `Get-AppxPackage` | Consulta paquetes de aplicaciones instalados. |
| `Get-WindowsFeature` | Consulta roles y características en Windows Server. |
| `Install-WindowsFeature` | Instala roles en Windows Server con autorización. |

| Almacenamiento y recuperación | Función |
| --- | --- |
| `Get-Disk` / `Get-Partition` / `Get-Volume` | Consulta dispositivos, particiones y volúmenes. |
| `Get-PSDrive` | Unidades de proveedores y unidades de archivos. |
| `New-VHD` / `Mount-VHD` | Crea o monta disco virtual; requiere herramientas Hyper-V compatibles. |
| `Initialize-Disk` / `New-Partition` / `Format-Volume` | Inicializa, particiona y formatea; verificar destino y practicar en discos virtuales aislados. |
| `Checkpoint-Computer` | Crea un punto de restauración en sistemas cliente compatibles. |
| `Get-ComputerRestorePoint` | Consulta puntos de restauración en entornos compatibles. |

| Identidades y configuración | Función |
| --- | --- |
| `Get-Acl` / `Set-Acl` | Consulta o aplica descriptores de seguridad. |
| `Get-LocalUser` / `Get-LocalGroup` | Consulta cuentas y grupos locales en entornos compatibles. |
| `New-LocalUser` / `Add-LocalGroupMember` | Crea usuarios locales y añade miembros a grupos. |
| `Get-ItemProperty` | Consulta propiedades de archivos o claves de registro. |

| Red y ejecución remota | Función |
| --- | --- |
| `Get-NetIPConfiguration` | Configuración de red. |
| `Get-NetAdapter` / `Get-DnsClientServerAddress` | Consulta adaptadores y servidores DNS configurados. |
| `New-NetIPAddress` / `Set-DnsClientServerAddress` | Cambia configuración IP o DNS; puede interrumpir conexiones. |
| `Get-NetTCPConnection` | Conexiones TCP. |
| `Resolve-DnsName` | Consulta DNS en Windows. |
| `Test-Connection` | Prueba conectividad, habitualmente mediante ICMP. |
| `Test-NetConnection` | Pruebas de conectividad; admite puertos TCP. |
| `Invoke-Command` | Ejecuta órdenes en una sesión local o remota autorizada. |
| `Invoke-RestMethod` | Consume servicios web y procesa respuestas según contenido. |

| Herramientas de sesión y objetos | Función |
| --- | --- |
| `Get-History` / `Get-Alias` | Historial de sesión y alias disponibles. |
| `Compare-Object` | Compara conjuntos de objetos. |

```powershell
Get-Volume
Get-Service
Get-CimInstance -ClassName Win32_OperatingSystem
Get-Acl -Path "$env:USERPROFILE\Documents"
Get-NetIPConfiguration
```

Los cmdlets dependen de los módulos disponibles, la edición y el entorno.

#### 4.8.3. Sintaxis y automatización

| Elemento | Uso |
| --- | --- |
| `Get-Command` | Descubre comandos disponibles. |
| `Get-Help` | Consulta documentación. |
| `Get-Member` | Examina propiedades y métodos de objetos. |
| `Where-Object` | Filtra objetos. |
| `Sort-Object` | Ordena objetos. |
| `Select-Object` | Selecciona propiedades u objetos. |
| `ForEach-Object` | Procesa objetos de una canalización. |
| `Measure-Object` | Cuenta y calcula agregaciones. |
| `Export-Csv` / `Import-Csv` | Intercambia objetos tabulares mediante CSV. |
| `ConvertTo-Json` / `ConvertFrom-Json` | Serialización JSON. |
| `-WhatIf` / `-Confirm` | Simula o solicita confirmación en comandos que admiten esos parámetros. |

Variables `$`; `$_`: objeto actual; `$env:`: entorno. Comparación: `-eq`, `-ne`, `-gt`, `-lt`, `-ge`, `-le`. Scripts .ps1. Política de ejecución: condiciones de ejecución, no frontera de seguridad completa.

#### 4.8.4. Administración de Active Directory y automatización

| Cmdlet del módulo ActiveDirectory | Función |
| --- | --- |
| `Get-ADUser` / `Get-ADComputer` | Consulta usuarios y equipos. |
| `New-ADUser` / `Set-ADUser` / `Remove-ADUser` | Crea, modifica y elimina cuentas de dominio. |
| `Enable-ADAccount` / `Disable-ADAccount` | Habilita o deshabilita cuentas. |
| `Search-ADAccount` | Busca cuentas bloqueadas, deshabilitadas o inactivas, entre otros estados. |
| `Get-ADGroup` / `Get-ADGroupMember` | Consulta grupos y miembros. |
| `New-ADGroup` / `Add-ADGroupMember` / `Remove-ADGroupMember` | Crea grupos y gestiona pertenencia. |
| `Get-ADOrganizationalUnit` / `New-ADOrganizationalUnit` | Consulta o crea OU. |
| `Get-ADDomain` / `Get-ADForest` | Consulta configuración del dominio y bosque. |
| `Get-ADDomainController` | Consulta controladores de dominio. |

Ejemplo de consulta, en un dominio autorizado con el módulo instalado:

```powershell
Get-ADUser -Filter 'Enabled -eq $true' -Properties Department |
    Select-Object SamAccountName, Department
Get-ADDomain | Select-Object PDCEmulator, RIDMaster, InfrastructureMaster
Get-ADForest | Select-Object SchemaMaster, DomainNamingMaster
```

La automatización masiva debe revisar primero las entradas y alcance. Un CSV de práctica puede contener únicamente las columnas Nombre y Departamento, sin contraseñas.

```powershell
$usuarios = Import-Csv -Path .\usuarios.csv
foreach ($usuario in $usuarios) {
    Write-Output "$($usuario.Nombre): $($usuario.Departamento)"
}
```

El script enumera los datos sin crear ni eliminar cuentas. Para crear usuarios de forma autorizada, se pueden emplear `New-ADUser` o `New-LocalUser` y solicitar la contraseña mediante `Read-Host` `-AsSecureString`. No se deben almacenar contraseñas en CSV ni deshabilitar la confirmación de cambios masivos como práctica ordinaria.

Los gestores de paquetes de Windows incluyen WinGet, Chocolatey y Scoop; se distinguen de Windows Installer y de los formatos MSI/MSIX. `winget list` consulta aplicaciones detectadas. Sysprep `/generalize` prepara una imagen Windows para reutilización eliminando información específica de la instalación.

## 5. Sistemas Unix y Linux

### 5.1. Origen, familias y arquitectura

Unix: multiusuario y multitarea. POSIX: interfaces y comportamientos portables; marca UNIX: certificaciones de The Open Group. Linux: núcleo tipo Unix, no derivado directamente de su código. Distribución: núcleo, utilidades, bibliotecas, gestor de paquetes y otros componentes.

| Familia | Características |
| --- | --- |
| Unix comerciales | AIX, HP-UX y Solaris, entre otros sistemas históricos o vigentes. |
| BSD | FreeBSD, OpenBSD y NetBSD; familia de sistemas de tipo Unix. |
| GNU/Linux | Núcleo Linux y espacio de usuario que frecuentemente incorpora herramientas GNU. |
| Debian / Ubuntu | Distribuciones de la familia DEB/APT. |
| RHEL / Fedora | Distribuciones de la familia RPM/DNF. |
| SUSE / openSUSE | Familia RPM con Zypper. |
| Arch Linux | Gestor `pacman`. |
| Linux Mint | Distribución de escritorio basada normalmente en Ubuntu; existe también LMDE, basada en Debian. |
| Trisquel | Distribución GNU/Linux basada en Ubuntu y orientada al software libre. |
| Manjaro | Distribución derivada de Arch Linux. |
| Alpine Linux | Distribución ligera, utiliza `apk`. |

**Arquitectura de un sistema GNU/Linux**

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
    A["Aplicaciones, shell y escritorio"] --> B["Bibliotecas y servicios"]
    B --> C["Llamadas al sistema"]
    C --> D["Núcleo Linux"]
    D --> E["Controladores y hardware"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Linux: núcleo monolítico modular; VFS (Virtual File System): interfaz común de sistemas de archivos. Espacio usuario: aplicaciones, bibliotecas, demonios. X11/Wayland: interacción gráfica; GNOME/KDE Plasma: escritorios.

macOS: Darwin/XNU; Finder, Aqua, Cocoa, llavero, FileVault (cifrado de volumen), Time Machine (copias). APFS sucedió a HFS+. Homebrew: gestor de terceros. Boot Camp: Mac Intel, no todos los Mac.

### 5.2. Arranque y servicios

**Arranque habitual de GNU/Linux**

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
    A["Firmware"] --> B["Cargador: GRUB u otro"]
    B --> C["Núcleo e initramfs"]
    C --> D["Montaje de raíz"]
    D --> E["Proceso inicial PID 1"]
    E --> F["Servicios e inicio de sesión"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

GRUB: cargador habitual, no obligatorio. Initramfs: sistema de archivos temporal para localizar raíz real mediante herramientas y controladores. PID 1: systemd en muchas distribuciones; alternativas SysVinit y OpenRC.

| Objetivo systemd | Función |
| --- | --- |
| `rescue.target` | Entorno de rescate. |
| `multi-user.target` | Sistema multiusuario sin exigir escritorio gráfico. |
| `graphical.target` | Entorno multiusuario con inicio gráfico. |
| `poweroff.target` / `reboot.target` | Apagado y reinicio. |

SysV: niveles 0 apagado, 1 monousuario, 6 reinicio; 2–5 según distribución. systemd: unidades .service, .socket, .timer, .mount, .target. Iniciar ≠ habilitar inicio futuro.

### 5.3. Jerarquía de directorios

FHS (Filesystem Hierarchy Standard): convenciones de ubicación. Árbol único con raíz `/`; sistemas adicionales mediante puntos de montaje.

```text
/
├── bin
├── boot
├── dev
├── etc
├── home
├── lib
├── media
├── mnt
├── opt
├── proc
├── root
├── run
├── sbin
├── srv
├── sys
├── tmp
├── usr
│   ├── bin
│   ├── lib
│   ├── local
│   ├── sbin
│   └── share
└── var
    ├── cache
    ├── lib
    ├── log
    ├── spool
    └── tmp
```

| Directorio | Finalidad |
| --- | --- |
| `/` | Raíz de la jerarquía. |
| `/bin` | Órdenes esenciales para usuarios. |
| `/sbin` | Órdenes esenciales de administración. |
| `/lib, /lib64` | Bibliotecas esenciales y, según organización, módulos del núcleo. |
| `/boot` | Núcleo, initramfs y archivos de arranque. |
| `/dev` | Nodos de dispositivos. |
| `/etc` | Configuración específica del equipo. |
| `/home` | Directorios personales ordinarios. |
| `/root` | Directorio personal del administrador root. |
| `/usr` | Programas, bibliotecas y datos compartibles instalados. |
| `/usr/local` | Software instalado localmente por el administrador. |
| `/opt` | Paquetes de aplicaciones adicionales. |
| `/srv` | Datos de servicios ofrecidos por el equipo. |
| `/var` | Datos variables: registros, colas, cachés y estado. |
| `/tmp` | Archivos temporales; no se garantiza persistencia. |
| `/var/tmp` | Temporales con expectativa de conservación más prolongada. |
| `/run` | Estado temporal desde el arranque. |
| `/mnt` | Punto de montaje temporal. |
| `/media` | Puntos de montaje de medios extraíbles. |
| `/proc` | Sistema virtual de procesos e información del núcleo. |
| `/sys` | Sistema virtual que expone objetos y dispositivos del núcleo. |

En distribuciones con usr-merge, `/bin`, `/sbin` y `/lib` pueden ser enlaces a ubicaciones bajo `/usr`. `/proc` y `/sys` no son directorios de archivos persistentes ordinarios.

### 5.4. Archivos de configuración fundamentales

| Archivo | Función |
| --- | --- |
| `/etc/passwd` | Cuentas, UID, GID, directorio personal y shell. |
| `/etc/shadow` | Hashes de contraseña y parámetros de caducidad; acceso restringido. |
| `/etc/group` | Grupos y miembros adicionales. |
| `/etc/gshadow` | Información protegida de grupos, cuando existe. |
| `/etc/fstab` | Sistemas de archivos y opciones de montaje declaradas. |
| `/etc/hosts` | Correspondencias estáticas de nombres y direcciones. |
| `/etc/hostname` | Nombre del equipo en muchas distribuciones. |
| `/etc/resolv.conf` | Configuración del resolvedor DNS; puede ser generada automáticamente. |
| `/etc/nsswitch.conf` | Orden de fuentes de información de nombres y cuentas. |
| `/etc/sudoers` | Reglas de delegación de privilegios; se edita con `visudo`. |
| `/etc/ssh/sshd_config` | Configuración del servidor OpenSSH cuando está instalado. |
| `/etc/os-release` | Identificación de la distribución mediante campos normalizados. |
| `/etc/redhat-release` | Identificación específica de Red Hat Enterprise Linux y distribuciones compatibles; `cat /etc/redhat-release` muestra su contenido. |
| `/etc/crontab` | Configuración de tareas periódicas del sistema con cron, si se utiliza. |

La información de cuentas también puede proceder de servicios de red. `/var/log` contiene registros persistentes cuando la configuración los almacena allí; systemd-journald puede usar almacenamiento persistente o volátil.

| Ámbito | Archivos y directorios relevantes |
| --- | --- |
| Inicio de sesión y shell | `/etc/profile`, `~/.profile`, `~/.bash_profile`, `~/.bashrc`, `~/.bash_history`; el archivo global bashrc depende de distribución. |
| Creación de usuarios | `/etc/skel`, `/etc/login.defs`, `/etc/default/useradd`; PASS_MAX_DAYS configura la duración máxima predeterminada de contraseñas de cuentas nuevas en herramientas compatibles. |
| Límites | `/etc/security/limits.conf`, `/etc/security/limits.d/`. |
| Paquetes Debian | `/etc/apt/sources.list`, `/etc/apt/sources.list.d/`, `/var/lib/apt/lists/`, `/var/cache/apt/archives/`. |
| Paquetes RPM | `/etc/yum.repos.d/`. |
| Arranque clásico | `/etc/inittab`, `/etc/init.d/`, directorios rcN.d según distribución. |
| systemd | `/etc/systemd/system/`, `/usr/lib/systemd/system/` o `/lib/systemd/system/`. |
| Tareas programadas | `/etc/cron.d/`, `/etc/cron.daily/`, `/etc/anacrontab`; las rutas de `crontab` de usuario dependen de implementación. |
| Red | `/etc/network/interfaces` (ifupdown), `/etc/netplan/` (Netplan), `/etc/NetworkManager/` (NetworkManager). |
| Parámetros del núcleo | `/etc/sysctl.conf` y `/etc/sysctl.d/`. |
| Cliente SSH | `/etc/ssh/ssh_config`, `~/.ssh/config`, `~/.ssh/known_hosts`. |
| Servidor SSH | `/etc/ssh/sshd_config`, `~/.ssh/authorized_keys` del usuario de destino. |
| Montajes actuales | `/proc/self/mounts` y, tradicionalmente, `/etc/mtab`. |

| Archivo virtual | Información o comportamiento |
| --- | --- |
| `/proc/cpuinfo` | Procesadores y características. |
| `/proc/meminfo` | Estadísticas de memoria. |
| `/proc/interrupts` | Interrupciones. |
| `/proc/filesystems` | Tipos de sistemas de archivos reconocidos. |
| `/proc/PID/fd/` | Descriptores abiertos del proceso correspondiente. |
| `/dev/null` | Descarta escrituras; las lecturas devuelven fin de archivo. |
| `/dev/zero` | Las lecturas generan bytes cero. |
| `/dev/random` y `/dev/urandom` | Fuentes de bytes aleatorios del núcleo. |

Las rutas de configuración de servicios específicos (Apache, bases de datos, Samba, Docker y automatización) dependen de la distribución. Las claves privadas SSH deben protegerse; authorized_keys contiene claves públicas autorizadas y known_hosts identifica servidores conocidos.

### 5.5. Sistemas de archivos Unix y Linux

#### 5.5.1. VFS, inodos y tipos de archivos

<u>Inodo</u> (Unix tradicional y muchos sistemas Linux): metadatos y referencias a bloques/extents. Directorio: nombres → números de inodo; nombre no necesariamente en inodo. Superbloque: características globales.

Enlaces duros: mismo inodo; `unlink` elimina un nombre, no los datos mientras existan otros enlaces o descriptores abiertos. Simbólico: identidad propia, apunta a ruta.

| Indicador en ls `-l` | Tipo |
| --- | --- |
| - | Archivo regular. |
| d | Directorio. |
| l | Enlace simbólico. |
| b | Dispositivo de bloques. |
| c | Dispositivo de caracteres. |
| p | Tubería con nombre (FIFO). |
| s | Socket. |

Descriptor: identificador de un recurso abierto por un proceso. 0 entrada estándar (stdin), 1 salida (stdout), 2 error (stderr).

| Marca temporal | Significado |
| --- | --- |
| `atime` | Último acceso, sujeto a opciones de montaje. |
| `mtime` | Última modificación de datos. |
| `ctime` | Último cambio de estado o metadatos del inodo; no es fecha de creación. |
| `btime` / `birth` | Fecha de creación, si el sistema la conserva y expone. |

Los enlaces duros ordinarios no cruzan sistemas de archivos y normalmente no se permiten sobre directorios. Los simbólicos sí pueden referenciar otras rutas o sistemas montados. `ls -li` muestra números de inodo y `stat` permite consultar metadatos y enlaces.

#### 5.5.2. Familia ext

| Sistema | Características |
| --- | --- |
| ext2 | Sin diario; diseño tradicional de grupos de bloques e inodos. |
| ext3 | Añade journaling a la familia ext. |
| ext4 | Extensiones, asignación retardada, mejoras de escalabilidad y diario. |

ext4: grupos de bloques, mapas de bits, tablas de inodos. Modos de diario: journal, ordered, writeback (distinto tratamiento de datos/metadatos). Ordered ordena determinadas escrituras de datos antes de confirmar metadatos.

**Organización simplificada de ext4**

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
    A["Sistema de archivos ext4"] --> B["Superbloque y descriptores"]
    A --> C["Grupos de bloques"]
    C --> D["Mapas de bloques e inodos"]
    C --> E["Tabla de inodos"]
    C --> F["Bloques de datos"]
    A --> G["Diario"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,G categoria;
    class D,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Límites de archivo/volumen según bloque, características, arquitectura e implementación.

#### 5.5.3. Otros sistemas locales

| Sistema | Características |
| --- | --- |
| XFS | Sistema con journaling de metadatos, extensiones y escalabilidad; habitual en servidores. |
| Btrfs | Copy-on-write, subvolúmenes, instantáneas, sumas de comprobación y perfiles de redundancia. |
| ZFS | Integra sistema de archivos y gestión de almacenamiento, CoW, sumas de comprobación, snapshots y pools; OpenZFS se instala por separado en Linux. |
| F2FS | Diseñado para almacenamiento flash. |
| JFS | Sistema con journaling de origen IBM. |
| ReiserFS | Sistema histórico con journaling; retirado de versiones recientes del kernel Linux. |
| UFS | Familia tradicional de sistemas de archivos Unix/BSD. |
| SquashFS | Sistema comprimido de solo lectura, habitual en imágenes de distribución. |
| ISO 9660 / UDF | Medios ópticos e imágenes compatibles. |
| vfat / exFAT | Intercambio con soportes FAT y exFAT. |
| NTFS | Acceso mediante controladores compatibles; las funciones varían según implementación. |

Las instantáneas de Btrfs y ZFS pueden depender del dispositivo o pool de origen; por ello no sustituyen una copia independiente.

#### 5.5.4. Sistemas virtuales, remotos y especiales

| Sistema | Uso |
| --- | --- |
| procfs | Información de procesos y parámetros del núcleo en `/proc`. |
| sysfs | Información de dispositivos y objetos del núcleo en `/sys`. |
| devtmpfs | Nodos de dispositivos, habitualmente combinado con udev. |
| tmpfs | Sistema temporal respaldado por memoria y, cuando procede, swap. |
| NFS | Acceso remoto a archivos mediante Network File System. |
| SMB/CIFS | Acceso a recursos compartidos; Samba proporciona implementaciones en Unix/Linux. |
| OverlayFS | Superposición de capas, frecuente en contenedores. |
| FUSE | Marco para implementar sistemas de archivos en espacio de usuario. |

Swap: intercambio de memoria, no sistema de archivos de documentos.

### 5.6. Dispositivos, particiones y montaje

| Nombre habitual | Interpretación |
| --- | --- |
| `/dev/sda` | Dispositivo de bloques presentado mediante la familia sd. |
| `/dev/sda1` | Primera partición de ese dispositivo. |
| `/dev/nvme0n1` | Espacio de nombres de un dispositivo NVMe. |
| `/dev/nvme0n1p1` | Primera partición de ese espacio de nombres. |
| `/dev/loop0` | Dispositivo de bucle asociado normalmente a un archivo. |
| `/dev/mapper/...` | Dispositivos gestionados por device mapper, entre otros LVM o cifrado. |

UUID/LABEL: identifican sistemas de archivos independientemente de cambios de nombre del dispositivo. PARTUUID: identifica partición, no sistema de archivos.

LVM (Logical Volume Manager): volúmenes físicos (PV) → grupos (VG) → volúmenes lógicos (LV) → sistemas de archivos → puntos de montaje.

El archivo `/etc/fstab` contiene seis campos: origen, punto de montaje, tipo, opciones, frecuencia dump y orden de comprobación `fsck`. Ejemplo ilustrativo, con UUID ficticio:

```text
UUID=11111111-2222-3333-4444-555555555555 /datos ext4 defaults 0 2
```

Último campo: 0 sin comprobación automática, 1 raíz, 2 otros sistemas compatibles. `defaults`: opciones por defecto; `ro`: lectura; `rw`: lectura/escritura. Montaje: origen y destino válidos.

En Linux, las particiones lógicas MBR suelen numerarse desde 5. GPT admite habitualmente 128 entradas, aunque depende de la configuración. `fdisk` moderno admite MBR y GPT; `gdisk` se orienta a GPT.

| Herramienta | Función |
| --- | --- |
| `fdisk -l` / `parted -l` | Consulta tablas de particiones con permisos adecuados. |
| `gdisk` | Administración GPT. |
| `mdadm` | Consulta y administración de RAID software Linux. |
| `pvdisplay` / `vgdisplay` / `lvdisplay` | Información detallada de capas LVM. |
| `mount -t tipo origen destino` | Montaje explícito según tipo. |
| `mount -a` | Monta entradas elegibles de fstab; no se recomienda probar sobre configuraciones desconocidas. |

La secuencia habitual de preparación de un disco nuevo es particionar si procede, crear el sistema de archivos y montarlo. Formatear, inicializar LVM o modificar una tabla de particiones puede destruir datos; las prácticas deben hacerse con dispositivos virtuales aislados.

![Disco con tabla de particiones, tres particiones, sistemas de archivos y puntos de montaje Linux /boot/efi, / y /home.](../../recursos/imagenes/particiones-montaje-linux.svg)

### 5.7. Usuarios, grupos y permisos

#### 5.7.1. Identidades y cuentas

Cuenta: UID, GID principal y grupos suplementarios. Root: UID 0, privilegios sujetos a capacidades, espacios de nombres y controles obligatorios.

Ejemplo de una entrada de `/etc/passwd`:

```text
ana:x:1000:1000:Ana:/home/ana:/bin/bash
```

Campos: nombre, marcador de contraseña, UID, GID, comentario, home, shell. `x`: información protegida en `/etc/shadow` en sistemas con shadow.

`/etc/shadow`: prefijo `!` bloquea normalmente autenticación por contraseña; `*` u otros valores inválidos también pueden impedirla. No bloquea necesariamente otros accesos (claves). Caducidad de contraseña ≠ caducidad de cuenta.

#### 5.7.2. Permisos ordinarios

Linux aplica permisos tradicionales al propietario (u), grupo (g) y otros (o).

| Permiso | Valor | Archivo | Directorio |
| --- | ---: | --- | --- |
| r | 4 | Leer contenido. | Enumerar nombres. |
| w | 2 | Modificar contenido. | Crear, renombrar o eliminar entradas si se cumplen los demás requisitos. |
| x | 1 | Ejecutar. | Atravesar y acceder a nombres conocidos. |

```text
-rw-r--r--
│├─┬┤├─┬┤├─┬┤
│  u   g   o
└ tipo de archivo
```

| Modo octal | Simbólico | Significado |
| --- | --- | --- |
| 600 | rw------- | Propietario lee y escribe. |
| 644 | rw-r--r-- | Propietario escribe; todos leen. |
| 640 | rw-r----- | Propietario lee y escribe; grupo lee. |
| 755 | rwxr-xr-x | Propietario tiene acceso completo; resto lee y ejecuta. |
| 750 | rwxr-x--- | Propietario completo; grupo lee y ejecuta. |
| 700 | rwx------ | Solo propietario tiene acceso completo. |

Ejemplo: `rw-r-x---` = (4 + 2), (4 + 1), 0 → modo 650.

Borrar un nombre: normalmente permisos del directorio contenedor, no escritura del archivo; considerar sticky bit, ACL y otros controles.

#### 5.7.3. Permisos especiales, umask y ACL

| Bit especial | Valor octal adicional | Efecto |
| --- | ---: | --- |
| SUID | 4000 | En ejecutables admitidos, ejecución con UID efectivo del propietario. |
| SGID | 2000 | En ejecutables, GID efectivo del grupo; en directorios, herencia habitual de grupo. |
| Sticky bit | 1000 | En directorios compartidos, restringe quién puede eliminar o renombrar entradas. |

Un directorio de temporales puede tener modo 1777; la escritura compartida no implica permiso para eliminar archivos ajenos. SUID y SGID se muestran como s o S; sticky como t o T, según exista el permiso de ejecución correspondiente.

Umask: elimina bits al crear, no añade permisos ni modifica existentes. Modo = solicitado AND NOT umask (no resta). Sin ACL predeterminadas, en octal: 0666 con 0003 → 0664, no 0663; con 0027, archivo 0666 → 0640 y directorio 0777 → 0750.

| Control de acceso obligatorio (MAC) | Características |
| --- | --- |
| SELinux | Políticas basadas en etiquetas. |
| AppArmor | Políticas basadas en perfiles. |

La máscara de una ACL limita los permisos efectivos de usuarios nombrados y grupos de la clase de grupo. Los permisos tradicionales (DAC) y las políticas obligatorias (MAC) son mecanismos complementarios.

### 5.8. Shell y comandos Unix/Linux

En Bash, `$PWD` contiene el directorio de trabajo actual y `pwd` muestra su ruta. `cat fichero` envía el contenido a la salida estándar; una tubería a `wc -l` cuenta los caracteres de fin de línea. `wc -l fichero` realiza directamente ese recuento. En GNU find, `find . -type f -mtime -3` selecciona archivos modificados hace menos de tres periodos completos de 24 horas; `find . -type d -perm -0002` selecciona directorios con el bit de escritura para otros activado, independientemente de los demás bits.

Shell: intérprete de órdenes. sh: interfaz histórica/POSIX según implementación; Bash, Dash, Zsh, Ksh y Fish difieren. Ejemplos con Bash/GNU/Linux; opciones GNU no universales en Unix/POSIX.

Sintaxis: comando, opciones, argumentos. Internos (p. ej., `cd`): shell; externos: programas localizados mediante `PATH`. Salida 0: éxito habitual. Consulta: `man`, `info`, `--help`.

Vi/Vim: editores modales. `i` inserción, Esc normal; `:w` guardar, `:q` salir sin cambios pendientes, `:wq` guardar y salir, `:q!` descartar cambios y salir. Esc y `ZZ`: guarda si hay cambios y sale. En modo normal: `dd` borrar línea, `u` deshacer.

#### 5.8.1. Navegación, archivos y directorios

| Comando | Función y opciones frecuentes |
| --- | --- |
| `pwd` | Muestra directorio actual. |
| `ls` | Lista archivos; `-l` detalle, `-a` ocultos, `-h` tamaños legibles, `-i` inodos, `-R` recursión, `-F` tipo, `-tr` orden temporal inverso. |
| `cd` | Cambia directorio; cd .. sube un nivel, cd sin argumentos va a `HOME`. |
| `tree` | Muestra árbol, si está instalado. |
| `mkdir` | Crea directorios; `-p` crea padres necesarios. |
| `rmdir` | Elimina directorios vacíos. |
| `touch` | Actualiza fechas o crea un archivo vacío; `-a` modifica atime, `-m` mtime y `-c` evita crear archivos. |
| `cp` | Copia; `-r` recursiva, `-a` conserva atributos según implementación, `-i` solicita confirmación antes de sobrescribir. |
| `mv` | Mueve o renombra; `-i` solicita confirmación antes de sobrescribir. |
| `rm` | Elimina nombres; `-r` recursivo, `-f` omite determinados avisos y errores, `-i` solicita confirmación. |
| `ln` | Crea enlace duro; `-s` crea simbólico. |
| `stat` | Consulta metadatos. |
| `file` | Intenta identificar el tipo de archivo. |
| `find` | Busca por `-name`, `-type`, `-user`, `-perm`, `-size`, `-mtime` y otros criterios. |
| `locate` | Busca en una base de datos de nombres si está disponible. |
| `which` / `command -v` | Localiza ejecutables o identifica órdenes; command `-v` incluye internos. |
| `basename` / `dirname` | Extrae nombre final o componente de directorio. |
| `realpath` | Resuelve una ruta absoluta según opciones. |
| `find -exec` | Ejecuta un comando por coincidencia o grupo de coincidencias; termina la expresión con `\;` o `+` según la forma utilizada. |
| `updatedb` | Actualiza el índice utilizado por locate, si está disponible. |
| `type` / `whereis` | Identifica clase de comando o localiza binarios y documentación. |
| `pushd` / `popd` / `dirs` | Gestiona la pila de directorios en Bash. |

```bash
mkdir -p ./practica
touch ./practica/informe.txt
cp ./practica/informe.txt ./practica/copia.txt
ls -lah ./practica
find ./practica -type f -name '*.txt'
```

El ejemplo crea dos archivos de práctica si no existen; cp puede sobrescribir la copia existente. No se emplea sudo. Evitar rm recursivo sobre rutas desconocidas; un borrado desde la terminal no suele pasar por la papelera.

En find, `-name` usa patrones glob; `-regex` utiliza expresiones regulares según implementación. Ejemplo no destructivo: `find ./practica -type f -name '*.txt' -exec stat {} \;`.

#### 5.8.2. Texto, búsqueda y filtrado

| Comando | Función |
| --- | --- |
| `cat` | Concatena o muestra contenido. |
| `tac` | Muestra las líneas de cada archivo en orden inverso; no invierte los caracteres de cada línea. |
| `less` / `more` | Lectura paginada. |
| `head` / `tail` | Primeras o últimas líneas; `-n` indica número. tail `-f` sigue cambios. |
| `grep` | Busca patrones; `-i` ignora mayúsculas, `-n` numera, `-c` cuenta líneas coincidentes, `-r` recorre, `-E` expresiones regulares extendidas, `-F` cadenas fijas. |
| `wc` | Cuenta líneas (`-l`), palabras (`-w`) o bytes (`-c`). |
| `sort` | Ordena líneas; `-n` orden numérico, `-r` inverso. |
| `uniq` | Detecta o elimina líneas repetidas consecutivas; `-c` cuenta. |
| `cut` | Extrae campos o posiciones. |
| `tr` | Traduce o elimina caracteres. |
| `sed` | Editor de flujos; `sed 's/antiguo/nuevo/g'` sustituye coincidencias sin modificar el archivo original (salvo `-i`). |
| `awk` | Procesamiento de registros, campos y patrones. |
| `diff` / `cmp` | Compara archivos por líneas o bytes. |
| `tee` | Duplica entrada hacia salida y archivo; `-a` añade. |
| `xargs` | Construye argumentos a partir de entrada; -0 admite delimitador nulo. |
| `nl` | Numera líneas; `-ba` incluye líneas vacías. |
| `paste` / `join` | Combina columnas o registros por un campo común (join requiere orden adecuado). |
| `split` | Divide archivos por líneas o tamaño. |
| `iconv` | Convierte codificaciones de caracteres. |
| `vi` | Editor modal: i inserta, Esc vuelve a modo normal, :wq guarda y sale, :q! sale sin guardar. |

```bash
printf '%s\n' rojo azul rojo |
    sort |
    uniq -c
```

Salida esperada:

```text
      1 azul
      2 rojo
```

El orden depende de la configuración regional; en una configuración habitual el resultado es el mostrado. uniq solo agrupa líneas consecutivas, por eso se ordena primero.

#### 5.8.3. Permisos y administración de cuentas

| Comando | Función |
| --- | --- |
| `id` | Identificadores y grupos de un usuario. |
| `whoami` | Nombre de la identidad efectiva. |
| `who` / `w` | Sesiones y actividad de usuarios. |
| `groups` | Grupos de pertenencia. |
| `passwd` | Cambia contraseña según autorización. |
| `useradd` / `usermod` / `userdel` | Crea, modifica o elimina cuentas locales. |
| `groupadd` / `groupmod` / `groupdel` | Administra grupos locales. |
| `chage` | Consulta y modifica caducidad de contraseñas en sistemas compatibles; `chage -l usuario` lista los datos de expiración. |
| `gpasswd -d usuario grupo` / `deluser usuario grupo` | Retira la pertenencia suplementaria a un grupo; la segunda forma corresponde a Debian y derivados. |
| `chmod` | Cambia permisos mediante modo simbólico u octal. |
| `chown` / `chgrp` | Cambia propietario o grupo autorizado. |
| `umask` | Consulta o cambia máscara de creación de la shell. |
| `getfacl` / `setfacl` | Consulta o configura ACL, si están disponibles. |
| `su` | Cambia identidad mediante autenticación según políticas. |
| `sudo` | Ejecuta órdenes autorizadas con otra identidad. |
| `visudo` | Edita y verifica sintaxis de sudoers. |
| `getent` | Consulta bases de datos según NSS. |

```bash
chmod 640 ./practica/informe.txt
chmod u+x ./practica/informe.txt
stat ./practica/informe.txt
id
getent passwd
```

El primer `chmod` establece rw-r-----; el segundo añade ejecución al propietario y resulta rwxr----- (740). Añadir el bit de ejecución no transforma un archivo de texto ordinario en un programa válido. Los cambios de propietario suelen requerir privilegios; usermod `-aG` añade grupos suplementarios sin sustituir los anteriores, a diferencia de `-G` sin `-a`.

`setfacl -m u:ana:r-- ./practica/informe.txt` concede una entrada ACL de lectura a la usuaria ana, si existe y el ejecutor tiene autorización. `getfacl` muestra el resultado efectivo; `setfacl -x u:ana ./practica/informe.txt` retira esa entrada y `-b` elimina las entradas extendidas. La opción `chmod` `--reference` copia el modo de otro archivo en GNU `chmod`, no todas sus ACL. Los cambios recursivos con `chmod` o `chown` deben delimitarse cuidadosamente.

#### 5.8.4. Discos, espacio y montaje

| Comando | Función |
| --- | --- |
| `lsblk` | Enumera dispositivos de bloques; `-f` muestra información de sistemas de archivos. |
| `blkid` | Identifica tipos y UUID; información completa puede requerir privilegios. |
| `df` | Espacio disponible en sistemas montados; `-h` tamaños legibles, `-i` inodos. |
| `du` | Estima ocupación de archivos y directorios; `-sh` resume. |
| `findmnt` | Muestra sistemas de archivos montados. |
| `mount` / `umount` | Monta o desmonta; requiere autorización según configuración. |
| `fdisk` / `parted` | Consulta y administra tablas de particiones. |
| `mkfs.ext4` / `mkfs.xfs` | Crea sistemas de archivos; operación destructiva sobre el destino. |
| `fsck` | Invoca comprobadores específicos según el tipo. |
| `e2fsck` | Comprueba ext2, ext3 y ext4; normalmente fuera de montaje. |
| `tune2fs` | Consulta y ajusta parámetros de ext. |
| `xfs_repair` | Repara XFS, normalmente desmontado. |
| `btrfs filesystem` / `btrfs subvolume` | Consulta y administra sistemas Btrfs y subvolúmenes. |
| `pvs` / `vgs` / `lvs` | Consulta volúmenes físicos, grupos y volúmenes lógicos LVM. |
| `swapon --show` | Muestra áreas de intercambio activas. |
| `sync` | Solicita escritura de datos pendientes en almacenamiento. |
| `dd` | Copia datos a bajo nivel; puede sobrescribir un dispositivo completo. |

```bash
lsblk -f
df -h
df -i
du -sh ./practica
findmnt
swapon --show
```

`df`: ocupación global; `du`: rutas recorridas. Diferencias: archivos borrados abiertos, instantáneas, metadatos, bloques reservados o dispersión. `fsck`: no usar indiscriminadamente sobre volúmenes montados en escritura; reparación según sistema.

#### 5.8.5. Compresión y copias

| Comando | Función |
| --- | --- |
| `tar` | Agrupa archivos; `-c` crea, `-t` lista, `-x` extrae, `-f` indica archivo. |
| `gzip` / `gunzip` | Comprime o descomprime flujos GZIP. |
| `bzip2` / `bunzip2` | Compresión BZIP2. |
| `xz` / `unxz` | Compresión XZ. |
| `zip` / `unzip` | Empaqueta o extrae ZIP. |
| `rsync` | Sincroniza archivos; `-a` modo archivo, `-n` simula, `-v` detalle. |
| `sha256sum` | Calcula o comprueba resúmenes SHA-256. |

```bash
tar -czf practica.tar.gz ./practica
tar -tzf practica.tar.gz
sha256sum practica.tar.gz
rsync -avn ./practica/ ./destino/
```

Las opciones tar `-z`, `-j` y `-J` seleccionan habitualmente GZIP, BZIP2 y XZ en GNU tar. El ejemplo `rsync` simula la copia; la barra final del origen indica copiar su contenido. `--delete` puede eliminar elementos del destino y requiere revisar el alcance.

#### 5.8.6. Procesos, memoria y rendimiento

`ps -ef` muestra procesos con formato completo; una tubería a `grep "$USER"` filtra las líneas que contienen el nombre del usuario, incluso coincidencias en otros campos. Para seleccionar procesos por identidad se utilizan `ps -u usuario` (usuario efectivo) o `ps -U usuario` (usuario real).

| Comando | Función |
| --- | --- |
| `ps` | Lista procesos; `ps` aux muestra una vista amplia estilo BSD. |
| `top` / `htop` | Monitor interactivo de recursos; htop puede requerir instalación. |
| `pstree` | Árbol de procesos, si está disponible. |
| `pgrep` / `pkill` | Busca o señaliza procesos por criterios. |
| `kill` | Envía señales por PID; por defecto SIGTERM. |
| `killall` | Señaliza por nombre en Linux; su semántica difiere en algunos Unix. |
| `jobs` | Trabajos de la shell actual. |
| `bg` / `fg` | Continúa en segundo plano o trae al primer plano. |
| `nohup` | Ejecuta con tratamiento de SIGHUP; no envía automáticamente al fondo. |
| `nice` / `renice` | Ajusta prioridad nice en tareas compatibles. |
| `free` | Información de memoria y swap. |
| `vmstat` | Estadísticas de procesos, memoria, E/S y CPU. |
| `uptime` | Tiempo activo y carga media. |
| `lscpu` / `lsusb` / `lspci` | Información de CPU y dispositivos; según utilidades instaladas. |
| `lsof` | Lista archivos y recursos abiertos, si está disponible. |

| Señal habitual | Función |
| --- | --- |
| SIGHUP (1 en Linux) | Desconexión de terminal o recarga según programa. |
| SIGINT (2) | Interrupción; habitualmente Ctrl+C. |
| SIGTERM (15) | Solicita terminación controlada. |
| SIGKILL (9) | Terminación forzada; no puede capturarse ni ignorarse. |
| SIGSTOP | Detiene el proceso; no puede capturarse ni ignorarse. |
| SIGCONT | Continúa un proceso detenido. |

Los nombres de señales son preferibles a números cuando se busca portabilidad. En Linux, el valor nice habitual va de −20 a +19; valores menores favorecen la prioridad relativa de planificación normal. Reducir nice suele requerir privilegios.

**Estados de tareas en Linux**

Linux: `task_struct` por tarea, planifica entidades de ejecución incluidos hilos. `ps` y `/proc`: estados observables, no todos los indicadores internos.

| Código | Estado | Significado |
| --- | --- | --- |
| R | Running / Runnable | En ejecución o listo en la cola de ejecución. |
| S | Interruptible sleep | Espera que puede finalizar por un evento o una señal pertinente. |
| D | Uninterruptible sleep | Espera no interrumpible, frecuentemente de E/S. |
| T | Stopped | Detenido por control de trabajos o señal de parada. |
| t | Tracing stop | Detenido durante depuración o trazado. |
| Z | Zombie | Ha finalizado, pero su estado de salida aún no se ha recogido. |
| I | Idle | Hilo inactivo del núcleo. |
| X | Dead | Estado de terminación raramente observable. |

**Linux: estados y transiciones de una tarea (vista de `ps`)**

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
    A["Creación de tarea"] --> B["R: Running / Runnable<br/>En ejecución o preparada"]
    B -->|espera interrumpible| C["S: sueño interrumpible"]
    C -->|evento o señal pertinente| B
    B -->|espera no interrumpible| D["D: sueño no interrumpible"]
    D -->|fin de espera| B
    B -->|SIGSTOP o control de trabajos| E["T: detenida"]
    E -->|SIGCONT| B
    B -->|parada por depuración| H["t: tracing stop"]
    H -->|reanudación por depurador| B
    B -->|finalización| F["Z: zombi<br/>Estado de salida pendiente"]
    F -->|wait o waitpid| G["Entrada eliminada"]
    B -.->|recogida automática| G
    subgraph O["Otros códigos observables"]
        I["I: hilo inactivo del núcleo"]
        X["X: dead, no habitual"]
    end
    style O fill:#FFFFFF,stroke:#000000,stroke-width:1px;
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E,H categoria;
    class F,G,I,X detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

T y t: paradas distintas; I y X no son etapas ordinarias de tareas de usuario. Flecha discontinua: recogida automática. Zombi: terminado, conserva información de salida hasta `wait`/`waitpid` o recogida automática. Huérfano: pierde padre, adoptado por PID 1 o subreaper; puede seguir ejecutándose.

`ps` R: ejecutándose o preparada. SIGKILL pendiente no garantiza terminación inmediata en espera no interrumpible.

```bash
ps -ef
free -h
uptime
vmstat 1 3
```

| Campo habitual | Interpretación |
| --- | --- |
| PID / PPID | Identificador de proceso y padre. |
| TID / LWP / NLWP | Identificador de hilo y número de hilos, según herramienta. |
| STAT | Estado y atributos del proceso. |
| VIRT / VSZ | Tamaño virtual. |
| RES / RSS | Memoria residente; puede incluir páginas compartidas. |
| SHR | Estimación de memoria compartida en top. |
| TIME / TIME+ | Tiempo acumulado de CPU. |

La columna STAT de `ps` puede añadir indicadores al código principal, como l (multihilo), s (líder de sesión) o + (grupo en primer plano). `ps -eo pid,ppid,stat,comm` consulta estados de procesos y `ps -eLo pid,tid,stat,comm` consulta los de hilos. `ps -eLf` incluye hilos; `lsof -p PID` consulta recursos abiertos de un proceso autorizado. Otras herramientas: watch (repite una consulta), time (mide duración), iostat (estadísticas de utilización de CPU y entrada/salida de dispositivos), lsmod (módulos cargados), modinfo (información de módulo), modprobe (carga o retira módulos con autorización), sysctl (consulta o cambia parámetros del núcleo).

#### 5.8.7. Servicios, registros y paquetes

| Comando | Función |
| --- | --- |
| `systemctl status` | Estado de una unidad systemd. |
| `systemctl list-units` | Unidades cargadas; `--type=service` filtra servicios. |
| `systemctl start` / `systemctl stop` | Inicia o detiene unidad. |
| `systemctl enable` / `systemctl disable` | Configura inicio según dependencias de instalación; no inicia o detiene por sí solo. |
| `systemctl restart` / `systemctl reload` | Reinicia o solicita recarga compatible. |
| `journalctl` | Consulta diario; `-u` filtra unidad, `-b` arranque actual. |
| `dmesg` | Mensajes del núcleo, sujeto a restricciones de acceso. |
| `crontab -l` | Lista tareas cron del usuario. |
| `crontab -e` | Edita tareas del usuario. |
| `at` / `atq` | Programa o lista tareas de una ejecución, si se admite. |
| `uname -a` | Información del núcleo y arquitectura. |
| `uname -r` | Versión de publicación del núcleo en ejecución (kernel release). |
| `uname -n` | Nombre del nodo de red del sistema. |

```bash
systemctl list-units --type=service
journalctl -b -n 20
uname -a
cat /etc/os-release
```

| Familia | Gestión de paquetes |
| --- | --- |
| Debian / Ubuntu | apt update refresca índices, apt install instala, apt upgrade actualiza paquetes; `dpkg` `-l` lista y `dpkg` `-i` instala un paquete local. |
| Fedora / RHEL | `dnf` search, install, upgrade y remove; `rpm` `-qa` consulta paquetes instalados. |
| SUSE | `zypper` refresh, install, update y remove. |
| Arch | `pacman` `-S` instala, `-Q` consulta, `-Syu` sincroniza y actualiza el sistema. |
| Alpine Linux | `apk update`, `apk add`, `apk upgrade` y `apk del`. |

Las órdenes de instalación o actualización requieren autorización y repositorios configurados. Los gestores de alto nivel resuelven dependencias; `dpkg` y `rpm` operan sobre paquetes con un alcance diferente. No se mezclan comandos de distintas distribuciones como si fueran equivalentes ejecutables en todas.

Un `crontab` de usuario contiene cinco campos de tiempo y la orden: minuto, hora, día del mes, mes y día de la semana. El `crontab` del sistema añade un campo de usuario. Ejemplo de usuario:

```text
30 8 * * 1-5 /usr/bin/date
```

Ejecuta date a las 08:30 de lunes a viernes según la zona horaria del cron. Se admiten listas, rangos y pasos en implementaciones habituales. En cron de tipo Vixie, si ambos campos de día están restringidos, basta que coincida el día del mes o el de la semana. anacron facilita tareas periódicas omitidas mientras el equipo estaba apagado; los temporizadores systemd ofrecen otra alternativa.

| Gestor complementario | Función |
| --- | --- |
| `apt-cache policy` / `apt search` | Consulta paquetes y versiones disponibles. |
| `apt-get` | Interfaz tradicional adecuada para muchos scripts de gestión de paquetes. |
| `yum` | Gestor histórico RPM; en sistemas recientes puede remitir a DNF. |
| `snap` / `flatpak` | Distribución de aplicaciones mediante paquetes y entornos de aislamiento propios. |

Los comandos de impresión CUPS incluyen lp o lpr (envío), lpstat o lpq (estado) y cancel o lprm (cancelación de trabajos autorizados).

#### 5.8.8. Redes

| Comando | Función |
| --- | --- |
| `ip addr` | Direcciones e interfaces. |
| `ip link` | Estado y características de enlaces. |
| `ip route` | Tabla de encaminamiento. |
| `ip route get 192.0.2.10` | Consulta la decisión de encaminamiento del núcleo hacia el destino: interfaz (`dev`), siguiente salto (`via`) si procede y dirección origen (`src`). No envía una sonda. |
| `ip neigh` | Tabla de vecinos ARP/NDP. |
| `ss -tuln` | Sockets TCP/UDP en escucha, numéricos. |
| `ping` | Comprueba alcance cuando ICMP está permitido. |
| `traceroute` / `tracepath` | Traza ruta, si están disponibles. |
| `dig` / `host` / `nslookup` | Consultas DNS según herramienta instalada. |
| `getent hosts` | Resolución mediante fuentes NSS. |
| `curl` / `wget` | Clientes para transferencias, según protocolo. |
| `ssh` | Sesión remota segura. |
| `scp` / `sftp` | Transferencia de archivos sobre mecanismos SSH compatibles. |
| `hostname` / `hostnamectl` | Consulta nombre o gestiona propiedades en entornos compatibles. |

En OpenSSH, `scp informe.txt alumno@servidor.example:/home/alumno/` copia un archivo local a un destino remoto con permisos adecuados. `scp alumno@origen.example:/tmp/informe.txt alumno@destino.example:/tmp/` copia entre dos equipos remotos; el recorrido de datos y el protocolo dependen de la versión y las opciones. `-r` copia directorios recursivamente. Desde OpenSSH 9.0 se utiliza SFTP por defecto y `-O` selecciona el protocolo SCP histórico.

ifconfig, route, arp y netstat son herramientas tradicionales de net-tools; en Linux moderno se prefieren ip y ss. `netstat -nr` presenta la tabla de encaminamiento con direcciones numéricas (`-n`) y rutas (`-r`). En los sistemas Linux que utilizan ifupdown o scripts de red históricos compatibles, `ifdown eth0` desactiva la interfaz y `ifup eth0` la activa; no son los comandos universales de NetworkManager. `iw dev wlan0 info` consulta información de la interfaz inalámbrica y `iw dev wlan0 link` consulta su estado de asociación. La configuración de red depende de distribución y gestor utilizado.

Netfilter es la infraestructura de filtrado de paquetes del núcleo Linux. `iptables` y `nft` administran reglas de filtrado; el segundo es la herramienta de nftables.

#### 5.8.9. Variables, redirecciones y scripts Bash

| Elemento | Uso |
| --- | --- |
| `HOME, PATH, USER, SHELL, PWD` | Variables habituales del entorno o shell. |
| `export` | Exporta una variable al entorno de procesos hijos. |
| `echo` / `printf` | Escribe texto; printf permite formato explícito. |
| `alias` | Define una abreviatura de comando en la shell. |
| `history` | Historial de órdenes en shells compatibles. |
| `source` / `.` | Ejecuta un archivo en la shell actual; source es propio de shells como Bash. |
| `>` / `>>` | Redirige salida sobrescribiendo o añadiendo. |
| `<` | Redirige entrada desde un archivo. |
| 2> / 2>&1 | Redirige error o lo dirige al destino actual de salida estándar. |
| Pipe | Conecta salida estándar con entrada de otra orden. |
| `&&` / `\|\|` | Ejecuta la siguiente orden si la anterior tiene éxito o falla, respectivamente. |
| `&` | Ejecuta una lista de órdenes de forma asíncrona. |
| `$?` | Código de salida de la última orden o pipeline. |
| `$0, $1, $#, $@` | Nombre, primer argumento, número de argumentos y argumentos del script. |

Las comillas simples impiden expansiones ordinarias; las dobles permiten determinadas expansiones de variables y sustituciones de comandos. Los patrones glob (*, ?, corchetes) son expandidos por la shell y no son expresiones regulares.

```bash
#!/bin/bash
directorio=./practica
if [ -d "$directorio" ]; then
    find "$directorio" -type f -name '*.txt'
else
    printf '%s\n' 'Directorio no encontrado'
fi
```

El script presupone Bash y no modifica datos. Los comandos pueden guardarse en un archivo .sh; la línea shebang indica el intérprete si se ejecuta directamente con permisos apropiados.

## 6. Comparación de Windows y Unix/Linux

| Tarea | Windows CMD | Linux Bash |
| --- | --- | --- |
| Listar | `dir` | `ls` |
| Directorio actual | `cd` | `pwd` |
| Cambiar directorio | `cd` | `cd` |
| Crear carpeta | `mkdir` | `mkdir` |
| Copiar | `copy` / `robocopy` | `cp` / `rsync` |
| Mover | `move` | `mv` |
| Eliminar archivo | `del` | `rm` |
| Mostrar contenido | `type` | `cat` |
| Buscar texto | `findstr` | `grep` |
| Buscar ejecutable | `where` | `command -v` |
| Listar procesos | `tasklist` | `ps` |
| Terminar proceso | `taskkill` | `kill` |
| Servicios | `sc` | `systemctl` (systemd) |
| Permisos | `icacls` | `chmod` / `getfacl` |
| Información IP | `ipconfig` | `ip addr` |
| Conexiones | `netstat` | `ss` |
| Rutas | `route print` | `ip route` |
| Comprobar volumen | `chkdsk` | `fsck` específico |
| Información del equipo | `systeminfo` | `uname` y `/etc/os-release` |

La tabla establece equivalencias funcionales, no sintácticas ni exactas. PowerShell dispone de cmdlets propios y algunos alias coincidentes con comandos Unix, pero no reproduce necesariamente sus opciones.

| Aspecto | Windows | Unix/Linux |
| --- | --- | --- |
| Núcleo | Windows NT, híbrido. | Linux monolítico modular; otros Unix tienen diseños propios. |
| Estados de ejecución | Ready y Running separados; estados de hilo adicionales. | R agrupa ejecutable y en ejecución; S y D distinguen esperas; Z identifica zombis. |
| Sistemas habituales | NTFS, FAT32, exFAT, ReFS. | ext4, XFS, Btrfs, entre otros. |
| Configuración | Registro y archivos de configuración. | Archivos, bases de datos y servicios de configuración. |
| Seguridad | SID, token, DACL, privilegios, UAC. | UID/GID, modos, ACL, capacidades y MAC. |
| Automatización | CMD, PowerShell y API. | Shells, scripts y herramientas de sistema. |
| Gestión de servicios | SCM. | systemd u otros sistemas de inicio. |

## 7. Sistemas operativos para dispositivos móviles

### 7.1. Características

SO móviles: pantallas táctiles, sensores, radio, autonomía, flash, ciclos de vida adaptados. Permisos, aislamiento, firma de código, servicios en segundo plano y distribución de aplicaciones.

| Aspecto | Particularidad |
| --- | --- |
| Energía | Suspensión, gestión de actividad y restricciones de segundo plano. |
| Comunicaciones | Redes móviles, Wi-Fi, Bluetooth y servicios de localización. |
| Seguridad | Aislamiento, permisos, arranque verificado y cifrado según dispositivo. |
| Interfaz | Entrada táctil, accesibilidad y adaptación de orientación. |
| Actualización | Distribución de componentes y sistema según fabricante y plataforma. |

### 7.2. Android

Android: núcleo Linux adaptado. AOSP (Android Open Source Project): base abierta; servicios comerciales de Google y otros componentes pueden ser propietarios. Personalizaciones: MIUI/HyperOS (Xiaomi), One UI (Samsung), OriginOS (vivo). PenPoint OS: SO independiente para dispositivos con lápiz; MeeGo: plataforma Linux móvil histórica. Android 4.1–4.3: Jelly Bean. Kotlin: lenguaje.

**Arquitectura simplificada de Android**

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
    A["Aplicaciones"] --> B["Framework de aplicaciones"]
    B --> C["ART y bibliotecas nativas"]
    C --> D["HAL"]
    D --> E["Núcleo Linux"]
    E --> F["Hardware"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Componente | Función |
| --- | --- |
| ART | Android Runtime; ejecuta código DEX mediante técnicas de compilación e interpretación. |
| Framework | API y servicios de aplicaciones. |
| Binder | Mecanismo de comunicación entre procesos de Android. |
| HAL | Abstracción de componentes de hardware. |
| Núcleo Linux | Procesos, memoria, red, dispositivos y protección. |

Dalvik: entorno histórico anterior a ART. Aplicaciones con identidad y espacio aislados; SELinux: controles obligatorios. Permisos peligrosos: posible autorización del usuario según versión/API. APK es un paquete instalable; AAB es un formato de publicación para generar APK.

| Ubicación conceptual | Función |
| --- | --- |
| `/system` | Componentes del sistema Android. |
| `/vendor` | Componentes específicos del proveedor. |
| `/data` | Datos de usuarios y aplicaciones. |
| `/storage/emulated/0` | Vista habitual de almacenamiento compartido del usuario principal. |

Particiones dinámicas posibles; ext4/F2FS según dispositivo, EROFS de solo lectura para imágenes del sistema. FBE (File-Based Encryption): datos disponibles antes/después del desbloqueo según configuración. Acceso privado y compartido sujeto a políticas.

ADB (Android Debug Bridge): desarrollo y diagnóstico en dispositivos autorizados. `adb devices`: lista dispositivos; `adb shell`: shell remota. Habilitar depuración solo cuando proceda.

| Componente de un APK | Finalidad |
| --- | --- |
| AndroidManifest.xml | Declara componentes, permisos y requisitos. |
| classes.dex / classes2.dex, etc. | Código DEX; puede existir más de un archivo. |
| res/ y resources.arsc | Recursos y tabla compilada de recursos. |
| assets/ | Archivos incluidos para acceso por la aplicación. |
| lib/ | Bibliotecas nativas por ABI, cuando existen. |

Android SDK: herramientas de desarrollo; Android Studio: IDE; Kotlin/Java: lenguajes; Jetpack Compose: interfaz declarativa. ADB autorizado: `adb install` APK, `adb push` ordenador → dispositivo, `adb pull` inverso. SQLite: base de datos embebida, no sistema de archivos.

NDK (Native Development Kit): componentes C/C++ y bibliotecas nativas por arquitectura; útil en juegos, simulaciones y cálculo intensivo. JNI (Java Native Interface): acceso a código nativo desde Java/Kotlin. NDK complementa al SDK.

### 7.3. iOS y iPadOS

iOS/iPadOS: Darwin y núcleo híbrido XNU (Mach, BSD, I/O Kit), frameworks propios, aislamiento, firma de código y permisos.

**Arquitectura conceptual de iOS e iPadOS**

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
    A["Aplicaciones"] --> B["Frameworks de interfaz"]
    B --> C["Servicios y frameworks del sistema"]
    C --> D["Darwin y núcleo XNU"]
    D --> E["Hardware"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    class E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

APFS: CoW de metadatos, instantáneas y espacio compartido entre volúmenes. Protección de datos: claves, clases de protección y mecanismos hardware. Aplicaciones sin acceso libre a toda la jerarquía.

UIKit/SwiftUI (declarativo): interfaces; Foundation: tipos y servicios básicos; Xcode: IDE y simulación; Swift/Objective-C: lenguajes. Multiplataforma: React Native, Flutter (Dart), .NET MAUI, híbridas WebView. Históricas: Xamarin, PhoneGap. PWA: web con posible instalación y uso sin conexión según navegador/aplicación.

### 7.4. Otras plataformas y administración móvil

| Plataforma | Características |
| --- | --- |
| Android | Núcleo Linux, ecosistema de fabricantes y aplicaciones APK. |
| iOS / iPadOS | XNU, APFS, integración de hardware y software Apple. |
| HarmonyOS | Familia de sistemas de Huawei cuya arquitectura y compatibilidad dependen de la generación y edición. |
| Windows Phone / Windows 10 Mobile | Plataformas históricas de Microsoft, ya fuera del desarrollo ordinario. |

MDM (Mobile Device Management): dispositivos/políticas; MAM (Mobile Application Management): aplicaciones/datos; MIM: información móvil; EMM: gestión empresarial integrada; UEM: distintas clases de terminales.

| Modelo | Propiedad y uso |
| --- | --- |
| BYOD | Dispositivo personal admitido por la organización. |
| CYOD | Elección entre dispositivos aprobados. |
| COPE | Dispositivo corporativo con uso personal permitido. |
| COBO | Dispositivo corporativo destinado solo al trabajo. |

La administración debe distinguir datos personales y corporativos y respetar los controles aplicables. Microsoft Intune y Samsung Knox son ejemplos de plataformas o familias de soluciones de gestión móvil. Symbian, BlackBerry OS, Windows Phone y Firefox OS son referencias históricas; Sailfish OS, KaiOS y otros sistemas responden a mercados y generaciones diferentes.

## 8. Recursos y funciones del sistema operativo

![Mosaico de fundamentos de sistemas operativos, procesos, planificación, memoria, sistemas de archivos, Windows, Unix/Linux y dispositivos móviles.](../../recursos/imagenes/resumen-visual-bloque-02-tema-04.svg)

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Microsoft Learn — Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/processes-and-threads).
- [Microsoft Learn — Win32_Thread](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-thread).
- [Microsoft Learn — ETW CSwitch](https://learn.microsoft.com/en-us/windows/win32/etw/cswitch).
- [Linux Kernel — The /proc Filesystem](https://docs.kernel.org/filesystems/proc.html).
- [Linux manual — ps(1), códigos de estado](https://man7.org/linux/man-pages/man1/ps.1.html).

- [The Open Group — POSIX, especificación de interfaces](https://pubs.opengroup.org/onlinepubs/9799919799/).
- [The Open Group — UNIX](https://www.opengroup.org/membership/forums/platform/unix).
- [Microsoft Learn — Windows kernel-mode architecture](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/windows-kernel-mode-architecture).
- [Microsoft Learn — File System Functionality Comparison](https://learn.microsoft.com/en-us/windows/win32/fileio/filesystem-functionality-comparison).
- [Microsoft Learn — ReFS overview](https://learn.microsoft.com/en-us/windows-server/storage/refs/refs-overview).
- [Microsoft Learn — exFAT specification](https://learn.microsoft.com/en-us/windows/win32/fileio/exfat-specification).
- [Microsoft Learn — Windows commands](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/windows-commands).
- [Microsoft Learn — Windows registry](https://learn.microsoft.com/en-us/windows/win32/sysinfo/registry).
- [Microsoft Learn — Access control](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control).
- [Microsoft Learn — BitLocker](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/).
- [Microsoft Learn — PowerShell](https://learn.microsoft.com/en-us/powershell/).
- [Microsoft Learn — PowerShell pipelines](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_pipelines).
- [Linux Foundation — Filesystem Hierarchy Standard 3.0](https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html).
- [Linux Kernel — Filesystems](https://docs.kernel.org/filesystems/).
- [Linux Kernel — Virtual File System](https://docs.kernel.org/filesystems/vfs.html).
- [Linux Kernel — ext4](https://docs.kernel.org/filesystems/ext4/index.html).
- [Linux Kernel — Memory management](https://docs.kernel.org/admin-guide/mm/index.html).
- [Btrfs — Documentación](https://btrfs.readthedocs.io/).
- [OpenZFS — Documentación](https://openzfs.github.io/openzfs-docs/).
- [GNU — Coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html).
- [GNU — Bash manual](https://www.gnu.org/software/bash/manual/bash.html).
- [GNU — Tar manual](https://www.gnu.org/software/tar/manual/).
- [systemd — Manuales](https://www.freedesktop.org/software/systemd/man/latest/).
- [Debian — Reference](https://www.debian.org/doc/manuals/debian-reference/).
- [Red Hat — Documentation](https://docs.redhat.com/).
- [Android Developers — Arquitectura de la plataforma](https://developer.android.com/guide/platform).
- [Android Open Source Project — Security](https://source.android.com/docs/security).
- [Android Open Source Project — File-based encryption](https://source.android.com/docs/security/features/encryption/file-based).
- [Apple — Platform Security](https://support.apple.com/guide/security/welcome/web).
- [Apple — File system formats](https://support.apple.com/guide/disk-utility/file-system-formats-dsku19ed921c/mac).
- [Microsoft Learn — Comparación de WSL 1 y WSL 2](https://learn.microsoft.com/en-us/windows/wsl/compare-versions/).
- [Microsoft Learn — Roles FSMO](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-fsmo-roles).
- [Microsoft Learn — Módulo ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/).
- [Microsoft Learn — Características retiradas de Windows](https://learn.microsoft.com/en-us/windows/whats-new/removed-features).
- [Microsoft Learn — WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget/).
- [Microsoft Learn — Sysprep](https://learn.microsoft.com/en-us/windows-hardware/manufacture/desktop/sysprep--system-preparation--overview).
- [Netfilter — nftables y puntos de procesamiento](https://wiki.netfilter.org/wiki-nftables/index.php/Netfilter_hooks).
- [Android Developers — APK Analyzer](https://developer.android.com/tools/apkanalyzer).
- [Android Developers: Native Development Kit](https://developer.android.com/ndk/guides).
- [GNU Coreutils: uname](https://www.gnu.org/software/coreutils/manual/html_node/uname-invocation.html).
- [Microsoft Learn: comandos Net](https://learn.microsoft.com/es-es/troubleshoot/windows-server/networking/net-commands-on-operating-systems).
- [Vim: órdenes de edición y salida](https://vimhelp.org/editing.txt.html).
- [The Open Group: fork](https://pubs.opengroup.org/onlinepubs/9799919799/functions/fork.html).
- [GNU Findutils: manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html).
- [GNU Grep: manual](https://www.gnu.org/software/grep/manual/grep.html).
- [GNU Bash: variables](https://www.gnu.org/software/bash/manual/html_node/Bash-Variables.html).
- [Microsoft Learn — Copy-Item](https://learn.microsoft.com/powershell/module/microsoft.powershell.management/copy-item).
- [Microsoft — Process interoperability](https://learn.microsoft.com/en-us/windows/win32/winprog64/process-interoperability).
