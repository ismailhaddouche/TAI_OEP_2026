# Tema 4. Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles.

**Bloque II. Tecnología básica**

## 1. Sistemas operativos

### 1.1. Concepto y funciones

<mark>Un <u>sistema operativo</u> (SO) administra recursos y ofrece servicios a aplicaciones y usuarios. Intermedia entre programas y hardware mediante abstracciones: procesos, memoria virtual, archivos y dispositivos.</mark>

| Función | Responsabilidad |
| --- | --- |
| <mark>Gestión del procesador</mark> | <mark>Planificar la ejecución de procesos e hilos.</mark> |
| <mark>Gestión de memoria</mark> | <mark>Asignar, proteger y recuperar memoria; traducir direcciones.</mark> |
| <mark>Gestión de entrada/salida</mark> | <mark>Coordinar dispositivos, controladores y transferencias.</mark> |
| <mark>Gestión de archivos</mark> | <mark>Organizar datos persistentes, directorios, accesos y permisos.</mark> |
| <mark>Seguridad</mark> | <mark>Identificar usuarios, controlar accesos y aislar procesos.</mark> |
| <mark>Comunicaciones</mark> | <mark>Proporcionar servicios de red y comunicación entre procesos.</mark> |
| <mark>Interfaz de usuario</mark> | <mark>Facilitar el uso mediante consola, interfaz gráfica o API.</mark> |

Capas: aplicaciones → bibliotecas/API → servicios y núcleo → controladores → hardware.

### 1.2. Clasificación

| Criterio | Tipos |
| --- | --- |
| <mark>Usuarios</mark> | <mark>Monousuario y multiusuario.</mark> |
| <mark>Tareas</mark> | <mark>Monotarea y multitarea.</mark> |
| <mark>Procesadores</mark> | <mark>Monoprocesador y multiprocesador.</mark> |
| <mark>Interacción</mark> | <mark>Por lotes, interactivos y de tiempo compartido.</mark> |
| <mark>Restricciones temporales</mark> | <mark>Tiempo real duro o blando.</mark> |
| <mark>Finalidad</mark> | <mark>Escritorio, servidor, móvil, empotrado y distribuido.</mark> |

<mark>Multiprogramación: varios programas disponibles para aprovechar CPU. Multitarea: ejecución alternada (concurrencia incluso con un núcleo). Multiprocesamiento: ejecución paralela en varios núcleos o procesadores.</mark>

<mark>Multitarea cooperativa: cesión voluntaria de CPU</mark>; <mark>preventiva o apropiativa: el SO puede interrumpir tareas</mark>. <mark>Tiempo compartido: intervalos de CPU entre usuarios/tareas</mark>. <mark>Tiempo real duro: incumplir un plazo constituye un fallo del sistema</mark>; <mark>blando: incumplirlo degrada el servicio</mark>.

Multiprocesamiento simétrico (SMP): procesadores comparten recursos y tareas distribuibles. Asimétrico (AMP): funciones diferenciadas. SMP puede coexistir con NUMA (Non-Uniform Memory Access): distinta latencia de memoria local y remota.

### 1.3. Elementos constitutivos

| Elemento | Función |
| --- | --- |
| <mark>Núcleo (kernel)</mark> | <mark>Planificación, memoria, interrupciones y mecanismos de protección.</mark> |
| <mark>Controladores (drivers)</mark> | <mark>Comunicación con dispositivos y abstracción del hardware.</mark> |
| <mark>Llamadas al sistema</mark> | <mark>Interfaz controlada para solicitar servicios al núcleo.</mark> |
| <mark>Bibliotecas</mark> | <mark>Funciones reutilizables que pueden invocar llamadas al sistema.</mark> |
| <mark>Servicios o demonios</mark> | <mark>Procesos que prestan funciones en segundo plano.</mark> |
| <mark>Sistema de archivos</mark> | <mark>Organización y acceso a archivos y directorios.</mark> |
| <mark>Shell</mark> | <mark>Intérprete de comandos y ejecución de programas.</mark> |
| <mark>Entorno gráfico</mark> | <mark>Ventanas, escritorio y mecanismos de interacción.</mark> |

<mark>Modo usuario: acceso restringido</mark>; <mark>modo núcleo: operaciones privilegiadas</mark>. <mark>Llamada al sistema: transición controlada al núcleo</mark>. <mark>Interrupción hardware: evento externo</mark>; <mark>excepción: surge al ejecutar instrucciones</mark>. <mark>No toda función de biblioteca requiere una llamada al sistema</mark>.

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
| <mark>Monolítica</mark> | <mark>Numerosos servicios ejecutados en espacio de núcleo.</mark> | <mark>Linux, con módulos cargables.</mark> |
| <mark>Micronúcleo</mark> | <mark>Mantiene mecanismos básicos en el núcleo; desplaza servicios a procesos separados.</mark> | <mark>MINIX 3, QNX.</mark> |
| <mark>Híbrida</mark> | <mark>Combina ideas de micronúcleo y componentes ejecutados en espacio privilegiado.</mark> | <mark>Windows NT, XNU.</mark> |
| <mark>Por capas</mark> | <mark>Organiza responsabilidades en niveles de abstracción.</mark> | <mark>Modelo de diseño aplicable a distintos sistemas.</mark> |

<mark>Un núcleo monolítico modular admite módulos cargables en espacio privilegiado. La arquitectura no determina por sí sola seguridad ni rendimiento.</mark>

Cliente-servidor: servicios separados que reciben peticiones, habitual en micronúcleos. Virtualización: hipervisor para máquinas virtuales con SO invitados; tipo 1 sobre la plataforma, tipo 2 sobre un SO anfitrión.

### 1.5. Arranque

<mark>Arranque: firmware inicializa hardware y selecciona cargador; este carga núcleo y componentes de arranque; el núcleo inicializa recursos, accede a la raíz e inicia procesos y servicios.</mark>

## 2. Gestión de recursos

<mark>La gestión de recursos determina cuándo puede ejecutarse una tarea, qué memoria puede utilizar y cómo accede a los dispositivos. Al terminar la tarea, el sistema recupera los recursos que dejan de estar en uso.</mark>

### 2.1. Procesos e hilos

Un <mark><u>programa</u> contiene instrucciones y datos</mark>. Un <mark><u>proceso</u> es una instancia de un programa</mark> que el sistema ha puesto en marcha, con un <mark>espacio de direcciones y recursos asociados</mark>. Un <mark><u>hilo</u> es una secuencia de ejecución dentro de un proceso</mark>. Los hilos de un mismo proceso <mark>comparten su espacio de direcciones y sus recursos abiertos</mark>, y <mark>cada uno conserva su pila y su contexto de CPU</mark>.

En el modelo general, el bloque de control de proceso (PCB, Process Control Block) reúne datos como el identificador de proceso (PID), el estado, la prioridad, la información de contexto de CPU y las referencias a memoria y recursos abiertos. <mark>El sistema utiliza estos datos para gestionar el proceso y reanudar su ejecución.</mark>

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

<mark>Cambio de contexto: guarda y restaura estados de ejecución; tiene coste y puede producirse entre hilos del mismo proceso. Preparado: espera CPU; bloqueado: espera un evento.</mark>

| Región del espacio de direcciones | Contenido |
| --- | --- |
| <mark>Código (text)</mark> | <mark>Instrucciones del programa.</mark> |
| <mark>Datos estáticos (data y BSS)</mark> | <mark>Datos con valores iniciales y datos que se inicializan a cero.</mark> |
| <mark>Memoria dinámica (heap)</mark> | <mark>Espacio para asignaciones de memoria durante la ejecución.</mark> |
| <mark>Pilas (stack)</mark> | <mark>Información de llamadas, retornos y datos locales de cada hilo.</mark> |

TCB (Thread Control Block): TID, registros y estado de planificación. Modelos usuario/núcleo: muchos a uno (varios hilos de usuario por hilo del núcleo, sin paralelismo entre ellos), uno a uno (una entidad del núcleo por hilo) y muchos a muchos.

Suspendido: temporalmente no planificable; distinto de bloqueado. Puede asociarse al intercambio de memoria, sin exigir que todas sus páginas estén en disco.

Los estados concretos de ejecución se desarrollan en [4.2.1. Estados y planificación de hilos en Windows NT](#421-estados-y-planificación-de-hilos-en-windows-nt) y [5.8.6. Procesos, memoria y rendimiento en Unix/Linux](#586-procesos-memoria-y-rendimiento).

### 2.2. Planificación del procesador

| Algoritmo | Funcionamiento |
| --- | --- |
| <mark>FCFS / FIFO</mark> | <mark>Atiende por orden de llegada; no preventivo en su forma clásica.</mark> |
| <mark>SJF</mark> | <mark>Elige el trabajo de menor duración estimada.</mark> |
| <mark>SRTF</mark> | <mark>Variante preventiva que selecciona el menor tiempo restante.</mark> |
| <mark>Round Robin</mark> | <mark>Asigna intervalos de CPU (quantum) de forma rotatoria.</mark> |
| <mark>Selfish Round Robin</mark> | <mark>Variante histórica que distingue procesos nuevos y aceptados; los nuevos acumulan prioridad hasta alcanzar el umbral de admisión y los aceptados se planifican por turno.</mark> |
| <mark>Prioridades</mark> | <mark>Selecciona según prioridad; puede ser preventivo o no.</mark> |
| <mark>Colas multinivel</mark> | <mark>Separa clases de tareas. Las colas fijas mantienen la asignación y las de realimentación permiten cambiar de cola.</mark> |

| Nivel de planificación | Función |
| --- | --- |
| <mark>Largo plazo</mark> | <mark>Decide admisión de trabajos y grado de multiprogramación en modelos clásicos.</mark> |
| <mark>Medio plazo</mark> | <mark>Regula suspensión y reanudación, tradicionalmente vinculadas al intercambio.</mark> |
| <mark>Corto plazo</mark> | <mark>Selecciona una tarea preparada para ejecutarse.</mark> |

<mark>Dispatcher: materializa la planificación mediante cambio de contexto y transferencia de control. FCFS: posible efecto convoy; SJF: puede perjudicar tareas largas. El envejecimiento (aging) aumenta gradualmente la prioridad de las tareas que llevan tiempo esperando.</mark>

<mark>Retorno = finalización − llegada; respuesta = primera ejecución − llegada; espera = retorno − tiempo de CPU (tareas sin E/S). Quantum pequeño: mejor respuesta, más cambios de contexto.</mark>

Ejemplo: A, B y C llegan en el instante 0, con ráfagas de 5, 3 y 1 unidades de tiempo. Sin coste de cambio de contexto:

| Política | Orden de ejecución | Espera media |
| --- | --- | --- |
| FCFS | A (0–5), B (5–8), C (8–9) | 13/3 ≈ 4,33 |
| SJF | C (0–1), B (1–4), A (4–9) | 5/3 ≈ 1,67 |

<mark>Para el mismo ejemplo, Round Robin con quantum 2 y cola inicial A, B, C produce:</mark>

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

#### 2.3.1. Concurrencia y comunicación entre procesos

<mark>La <u>concurrencia</u> permite que varias tareas progresen en intervalos solapados. En un único núcleo, el sistema operativo puede alternarlas mediante cambios de contexto. El <u>paralelismo</u> requiere que se ejecuten simultáneamente, por ejemplo, en núcleos distintos.</mark>

En la <mark>ejecución multihilo, los hilos del mismo proceso comparten el espacio de direcciones</mark>. En la <mark>ejecución multiproceso, cada proceso dispone de su propio espacio</mark> y puede intercambiar datos mediante <mark><u>comunicación entre procesos</u> (IPC, Inter-Process Communication)</mark>. Son mecanismos de IPC las <mark>tuberías, las colas de mensajes, los sockets y la memoria compartida</mark>. En esta última, el sistema permite que varios procesos accedan a la misma región desde sus respectivos espacios de direcciones.

#### 2.3.2. Sincronización y espera por recursos

Una <u>sección crítica</u> es una parte del código que accede a un recurso compartido y requiere coordinación. Un mutex da acceso exclusivo a quien lo posee y un semáforo contador gestiona los permisos disponibles. Si una tarea debe esperar a que se libere un recurso, el sistema puede bloquearla y volver a dejarla preparada cuando se cumpla la condición de espera.

| Problema | Efecto |
| --- | --- |
| <mark>Condición de carrera (race condition)</mark> | <mark>El resultado depende del orden de accesos concurrentes sin coordinar.</mark> |
| <mark>Interbloqueo (deadlock)</mark> | <mark>Las tareas quedan esperando recursos retenidos por otras tareas que también esperan.</mark> |
| <mark>Inanición (starvation)</mark> | <mark>Una tarea espera indefinidamente mientras otras siguen progresando.</mark> |
| <mark>Bloqueo activo (livelock)</mark> | <mark>Las tareas siguen actuando, pero su actividad no produce progreso útil.</mark> |
| <mark>Inversión de prioridad</mark> | <mark>Una tarea prioritaria espera un recurso retenido por otra de menor prioridad. La herencia de prioridad puede elevar temporalmente la prioridad de quien retiene el recurso.</mark> |

<mark>Las **condiciones de Coffman** para el interbloqueo por recursos son exclusión mutua, retención y espera, ausencia de expropiación y espera circular.</mark> Adquirir siempre los recursos en un orden común elimina la espera circular. El algoritmo del banquero es un modelo de evitación que comprueba si conceder una petición mantiene un estado seguro.

La coordinación en aplicaciones se desarrolla en los apartados de [concurrencia en Java](../bloque-03-desarrollo-de-sistemas/tema-05.md#16-concurrencia-y-tareas) y [concurrencia en .NET](../bloque-03-desarrollo-de-sistemas/tema-05.md#67-delegados-eventos-y-concurrencia).

### 2.4. Gestión de memoria

| Técnica | Característica |
| --- | --- |
| <mark>Particiones fijas</mark> | <mark>Regiones de tamaño prefijado; posible fragmentación interna.</mark> |
| <mark>Particiones variables</mark> | <mark>Regiones ajustadas a necesidades; posible fragmentación externa.</mark> |
| <mark>Paginación</mark> | <mark>Divide espacio virtual y memoria física en páginas y marcos de tamaño fijo.</mark> |
| <mark>Segmentación</mark> | <mark>Divide el espacio lógico en regiones de longitud variable.</mark> |
| <mark>Memoria virtual</mark> | <mark>Abstrae el espacio de direcciones y permite cargar páginas según demanda.</mark> |

![Comparación de fragmentación interna, espacio libre dentro de unidades asignadas, y externa, huecos dispersos entre procesos.](../../recursos/imagenes/fragmentacion-memoria.svg)

<mark>La <u>fragmentación interna</u> aparece dentro de una unidad ya asignada: si la última página de 4 KiB solo necesita 3 KiB, se desaprovecha 1 KiB.</mark> La <u>fragmentación externa</u> aparece entre unidades asignadas: puede haber memoria libre suficiente en total, pero repartida en huecos demasiado pequeños para una región contigua. En la asignación ordinaria de marcos, la paginación evita la fragmentación externa, pero no la interna.

El SO administra las tablas de páginas de la MMU y trata las excepciones por páginas ausentes o accesos no válidos.

<mark>Con páginas de 4096 B, la dirección virtual 12300 corresponde a la página 3 y desplazamiento 12. Si la página está asignada al marco 7, la dirección física es 7 × 4096 + 12 = 28684 B.</mark>

<mark>Un fallo de página provoca una excepción que atiende el sistema operativo. Si el acceso es válido y la página aún no está en memoria, el sistema la carga en un marco y actualiza la tabla de páginas.</mark> La [traducción de direcciones y la TLB](tema-01.md#63-direccionamiento-y-memoria-virtual) describen el papel de la MMU en ese acceso.

| Reemplazo de páginas | Criterio |
| --- | --- |
| <mark>FIFO</mark> | <mark>Sustituye la página que lleva más tiempo cargada.</mark> |
| <mark>Óptimo</mark> | <mark>Sustituye la que se utilizará más tarde; referencia teórica.</mark> |
| <mark>LRU</mark> | <mark>Sustituye la menos recientemente utilizada.</mark> |
| <mark>LFU (Least Frequently Used)</mark> | <mark>Sustituye la página con menos referencias acumuladas.</mark> |
| <mark>NFU (Not Frequently Used)</mark> | <mark>Aproxima la frecuencia muestreando periódicamente el bit de referencia; sustituye la página con menor contador.</mark> |
| <mark>Reloj (Clock)</mark> | <mark>Aproxima LRU mediante bits de referencia.</mark> |

NFU contabiliza intervalos con algún acceso, no cada acceso individual. Una variante con envejecimiento reduce el peso de los intervalos antiguos.

Segmentación: número de segmento y desplazamiento. Tabla de segmentos: base y longitud. Si 0 ≤ desplazamiento < longitud, dirección física = base + desplazamiento (modelo simple). Segmentación paginada: cada segmento dividido en páginas.

![Segmentos de código, datos y pila ubicados en regiones físicas no contiguas, con tabla de base y longitud y traducción de ejemplo.](../../recursos/imagenes/segmentacion-memoria-base-limite.svg)

<mark>NRU (Not Recently Used) agrupa las páginas mediante bits R (referencia) y M (modificación). Prefiere la clase disponible de menor número:</mark>

| Clase | R | M |
| --- | ---: | ---: |
| 0 | 0 | 0 |
| 1 | 0 | 1 |
| 2 | 1 | 0 |
| 3 | 1 | 1 |

<mark>R se reinicia periódicamente según implementación. Página modificada: posible escritura. Anomalía de Belady: más marcos pueden causar más fallos con FIFO; no con LRU ni óptimo clásicos.</mark>

El sistema puede utilizar almacenamiento auxiliar como respaldo de algunas páginas y recuperarlas cuando se necesiten. <mark>La <u>hiperpaginación</u> (thrashing) ocurre cuando el exceso de fallos y transferencias de páginas reduce el tiempo dedicado a trabajo útil.</mark> La memoria virtual organiza y protege espacios de direcciones. Una caché conserva datos reutilizables para acelerar accesos posteriores.

![Correspondencia de cuatro páginas virtuales con marcos físicos no contiguos mediante una tabla de páginas implícita.](../../recursos/imagenes/paginacion-marcos.svg)

### 2.5. Entrada/salida y dispositivos

<mark>El SO ofrece interfaces uniformes y utiliza controladores específicos. Puede emplear sondeo, interrupciones y DMA.</mark>

El buffering, la caché y el spooling cumplen funciones distintas: acomodar ritmos, acelerar accesos y poner trabajos en cola.

## 3. Sistemas de archivos: fundamentos comunes

### 3.1. Organización lógica y física

<mark>Un <u>sistema de archivos</u> define estructuras y reglas de nombres, localización, almacenamiento y protección de archivos y directorios. No equivale a disco, partición ni formato documental.</mark>

<mark>Dispositivo → partición o volumen → sistema de archivos → directorios y archivos.</mark>

| Elemento | Concepto |
| --- | --- |
| <mark>Sector lógico</mark> | <mark>Unidad de direccionamiento que presenta el dispositivo.</mark> |
| <mark>Bloque o clúster</mark> | <mark>Unidad de asignación del sistema de archivos.</mark> |
| <mark>Partición</mark> | <mark>Región delimitada de un dispositivo.</mark> |
| <mark>Volumen</mark> | <mark>Unidad lógica de almacenamiento; puede abarcar varias regiones.</mark> |
| <mark>Metadatos</mark> | <mark>Nombre, tamaño, permisos, fechas, referencias a datos y otros atributos.</mark> |
| <mark>Directorio</mark> | <mark>Estructura que relaciona nombres con archivos o subdirectorios.</mark> |
| <mark>Formateo</mark> | <mark>Creación de las estructuras de un sistema de archivos.</mark> |
| <mark>Montaje</mark> | <mark>Incorporación de un sistema de archivos al espacio de nombres.</mark> |

Archivo de 5000 B, clústeres de 4096 B: 2 clústeres (8192 B), 3192 B sin utilizar, sin compresión, almacenamiento residente, dispersión u otras optimizaciones.

### 3.2. Asignación, espacio libre y recuperación

| Método | Características |
| --- | --- |
| <mark>Contigua</mark> | <mark>Bloques consecutivos; buen acceso directo, crecimiento complicado.</mark> |
| <mark>Enlazada</mark> | <mark>Cada bloque referencia al siguiente; favorece acceso secuencial.</mark> |
| <mark>Indexada</mark> | <mark>Una estructura de índices identifica bloques de datos.</mark> |
| <mark>Extensiones (extents)</mark> | <mark>Describen rangos consecutivos mediante inicio y longitud.</mark> |

![Bloques físicos de un archivo con asignación contigua, enlazada e indexada; se distinguen posiciones y referencias.](../../recursos/imagenes/asignacion-bloques-ficheros.svg)

<mark>Espacio libre: mapas de bits, listas u otras estructuras. Journaling: diario de cambios para recuperar consistencia, no garantiza conservar datos pendientes. Copy-on-write (CoW): escribe nuevas versiones en otras ubicaciones antes de actualizar referencias; facilita instantáneas en ciertos diseños.</mark>

Las instantáneas capturan un estado, la redundancia permite seguir funcionando ante ciertos fallos y las copias facilitan recuperar datos.

### 3.3. Rutas, enlaces y acceso

<mark>Ruta absoluta: desde raíz; relativa: desde directorio actual u otra base. Enlace duro: otro nombre del mismo archivo. Simbólico: referencia a ruta, puede quedar roto. Restricciones de directorios, volúmenes y permisos según SO.</mark>

| Característica | Windows | Unix/Linux |
| --- | --- | --- |
| <mark>Raíz habitual</mark> | <mark>Letra de unidad, punto de montaje o ruta UNC.</mark> | <mark>Raíz única /.</mark> |
| <mark>Separador habitual</mark> | <mark>Barra inversa.</mark> | <mark>Barra /.</mark> |
| <mark>Nombres</mark> | <mark>Habitualmente conserva mayúsculas y no distingue su uso; existen excepciones.</mark> | <mark>Habitualmente distingue mayúsculas; depende del sistema de archivos.</mark> |
| <mark>Ocultos</mark> | <mark>Atributo de archivo.</mark> | <mark>Convención de nombre iniciado por punto.</mark> |
| <mark>Extensiones</mark> | <mark>Asociaciones y convenciones de aplicaciones.</mark> | <mark>Convenciones; no determinan por sí solas ejecución.</mark> |

![Dos nombres para un mismo inodo en un enlace duro frente a enlace simbólico que apunta a una ruta; efecto de eliminar el destino.](../../recursos/imagenes/enlaces-duros-simbolicos-inodos.svg)

## 4. Sistemas Windows

### 4.1. Evolución y arquitectura

<mark>Windows NT es la base de clientes y servidores modernos de Windows. Su núcleo es híbrido y utiliza multitarea preventiva, memoria virtual y protección de espacios de direcciones.</mark>

| Familia | Características |
| --- | --- |
| <mark>Windows 95, 98 y Me</mark> | <mark>Familia histórica vinculada a MS-DOS.</mark> |
| <mark>Windows NT, 2000 y XP</mark> | <mark>Evolución de la arquitectura NT; XP la extendió al mercado doméstico.</mark> |
| <mark>Windows Vista, 7, 8, 10 y 11</mark> | <mark>Ediciones cliente de la familia NT.</mark> |
| <mark>Windows Server</mark> | <mark>Ediciones orientadas a servicios y administración de infraestructura.</mark> |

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
    C --> D["Capa ejecutiva<br/>(Windows Executive)"]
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

<mark>La <u>capa ejecutiva</u> (Windows Executive) agrupa los gestores de objetos, memoria, procesos e hilos, E/S y seguridad.</mark> El núcleo de bajo nivel se encarga de la planificación de hilos y las interrupciones. Ambos forman parte de `ntoskrnl.exe`. Los controladores en modo núcleo y la HAL (Hardware Abstraction Layer) no pertenecen a la capa ejecutiva. La HAL abstrae el hardware; Win32 es una API, no el núcleo.

| Interfaz o tecnología | Contexto |
| --- | --- |
| Luna | Interfaz de Windows XP. |
| Aero | Interfaz gráfica asociada a Windows Vista y 7. |
| Modern UI / Metro | Diseño de Windows 8 y Windows Phone. |
| Fluent Design / WinUI | Lenguaje de diseño y tecnología de interfaz de Windows moderno; no son el núcleo ni todo el escritorio. |
| WSL | Subsistema de Windows para ejecutar entornos Linux. |

<mark>WSL (Windows Subsystem for Linux) 1 traduce llamadas al sistema de Linux. WSL 2 ejecuta un núcleo Linux en una máquina virtual ligera. `wsl -l -v` muestra las distribuciones instaladas y sus versiones de WSL.</mark>

### 4.2. Arranque, procesos y servicios

<mark>En el arranque moderno, Windows Boot Manager lee la configuración de BCD (Boot Configuration Data) y ejecuta `winload.efi` en UEFI o `winload.exe` en BIOS. Este programa carga el núcleo y los controladores de arranque. Después arrancan los procesos y servicios del sistema.</mark>

| Componente | Función |
| --- | --- |
| <mark>`ntoskrnl.exe`</mark> | <mark>Núcleo de bajo nivel y capa ejecutiva.</mark> |
| <mark>`smss.exe`</mark> | <mark>Administrador de sesiones.</mark> |
| <mark>`csrss.exe`</mark> | <mark>Subsistema de ejecución cliente/servidor de Windows.</mark> |
| <mark>`wininit.exe`</mark> | <mark>Inicialización de la sesión del sistema.</mark> |
| <mark>`services.exe`</mark> | <mark>Administrador de control de servicios (SCM).</mark> |
| <mark>`lsass.exe`</mark> | <mark>Servicios de seguridad local y autenticación.</mark> |
| <mark>`winlogon.exe`</mark> | <mark>Gestión del inicio de sesión interactivo.</mark> |
| <mark>`explorer.exe`</mark> | <mark>Shell gráfico habitual del usuario.</mark> |

SCM (Service Control Manager): servicios automáticos, manuales o condicionados. Administrador de tareas: procesos y consumo. `hiberfil.sys`: hibernación e inicio rápido cuando procede.

Las versiones de Windows NT anteriores a Vista utilizaban NTLDR y `boot.ini`. `winresume` reanuda el equipo tras hibernar y `svchost.exe` aloja servicios implementados como bibliotecas.

| Rol de Windows Server | Función |
| --- | --- |
| AD DS | Servicio de dominio e identidades. |
| DNS / DHCP | Resolución de nombres y asignación de configuración IP. |
| Hyper-V | Virtualización. |
| File and Storage Services | Archivos, volúmenes y recursos compartidos. |
| Print and Document Services | Servicios de impresión. |
| IIS | Servidor web y plataforma de alojamiento de aplicaciones. |

Server Core es una opción de instalación sin el escritorio completo. Nano Server se orienta a imágenes de contenedor.

#### 4.2.1. Estados y planificación de hilos en Windows NT

<mark>Windows planifica hilos; los del mismo proceso pueden estar en estados distintos.</mark>

| Estado (`ThreadState` / ETW) | Código habitual | Significado |
| --- | ---: | --- |
| <mark>Initialized</mark> | <mark>0</mark> | <mark>Inicializado; aún no ha comenzado a ejecutarse.</mark> |
| <mark>Ready</mark> | <mark>1</mark> | <mark>Disponible para ejecución; espera CPU.</mark> |
| <mark>Running</mark> | <mark>2</mark> | <mark>Ejecutándose en un procesador lógico.</mark> |
| <mark>Standby</mark> | <mark>3</mark> | <mark>Seleccionado como próximo hilo para un procesador.</mark> |
| <mark>Terminated</mark> | <mark>4</mark> | <mark>Ha finalizado.</mark> |
| <mark>Waiting</mark> | <mark>5</mark> | <mark>Espera un evento o recurso.</mark> |
| <mark>Transition</mark> | <mark>6</mark> | <mark>Pendiente de un recurso necesario distinto de la CPU.</mark> |
| <mark>DeferredReady</mark> | <mark>7</mark> | <mark>Preparación diferida antes de completar la incorporación a la planificación.</mark> |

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

<mark>Flechas continuas: ciclo principal; discontinuas: transiciones posibles. Planificación preventiva por prioridad de hilo; reparto de intervalos entre listos de igual prioridad. Suspensión mediante contador ≠ Standby/Transition. «No responde» no es un estado del planificador.</mark>

#### 4.2.2. Creación de procesos y memoria en Windows

La API Win32 <mark>`CreateProcess` crea un proceso nuevo para el ejecutable indicado, junto con su hilo principal</mark>. <mark>Devuelve identificadores y manejadores del proceso y del hilo</mark>. Objetos de sincronización de Win32 como los <mark>eventos, los mutex y los semáforos</mark> permiten coordinar hilos y procesos.

<mark>El archivo de paginación `pagefile.sys` sirve de respaldo para determinadas páginas modificadas, amplía el límite de memoria comprometida del sistema y puede utilizarse para volcados de diagnóstico, según la configuración.</mark>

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

<mark>Esquema habitual de una instalación de Windows de 64 bits; las ubicaciones, nombres mostrados y carpetas presentes pueden variar.</mark>

| Directorio | Finalidad |
| --- | --- |
| <mark>Windows</mark> | <mark>Archivos del sistema operativo.</mark> |
| <mark>`System32`</mark> | <mark>Binarios y bibliotecas nativos del sistema; en Windows x64 incluye componentes de 64 bits.</mark> |
| <mark>`SysWOW64`</mark> | <mark>Componentes de 32 bits de la capa de compatibilidad WoW64 en Windows x64.</mark> |
| `WinSxS` | Almacén de componentes del sistema. |
| <mark>`Program Files`</mark> | <mark>Aplicaciones; habitualmente nativas en Windows x64.</mark> |
| <mark>`Program Files (x86)`</mark> | <mark>Aplicaciones de 32 bits en Windows x64.</mark> |
| <mark>`ProgramData`</mark> | <mark>Datos compartidos por aplicaciones.</mark> |
| <mark>`Users`</mark> | <mark>Perfiles de usuarios.</mark> |
| <mark>`AppData\Local`</mark> | <mark>Datos locales del perfil, cachés y aplicaciones.</mark> |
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

<mark>FAT32 admite archivos de hasta **4 GiB − 1 B**. El límite de volumen depende del tamaño de clúster, sector, implementación y herramienta de formateo; no debe confundirse con el límite de archivo ni con una restricción de una utilidad concreta.</mark> FAT no proporciona las ACL ni el journaling de NTFS.

exFAT se usa en almacenamiento extraíble e intercambio de archivos. Utiliza un mapa de asignación y admite archivos que superan el límite de FAT32.

| Sistema de archivos | Windows | macOS | Linux |
| --- | --- | --- | --- |
| <mark>FAT32</mark> | <mark>Lectura y escritura.</mark> | <mark>Lectura y escritura.</mark> | <mark>Lectura y escritura.</mark> |
| <mark>exFAT</mark> | <mark>Lectura y escritura.</mark> | <mark>Lectura y escritura nativas.</mark> | <mark>Lectura y escritura con controlador compatible.</mark> |
| <mark>NTFS</mark> | <mark>Lectura y escritura nativas.</mark> | <mark>Lectura nativa; escritura no habilitada de forma general por defecto.</mark> | <mark>Lectura y escritura con controlador compatible.</mark> |
| <mark>APFS</mark> | <mark>Sin soporte nativo ordinario.</mark> | <mark>Lectura y escritura nativas.</mark> | <mark>Soporte dependiente de herramientas externas.</mark> |

#### 4.4.2. NTFS

<mark>NTFS (New Technology File System): habitual en Windows moderno. MFT (Master File Table): registros con atributos de archivos y directorios.</mark>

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

Los datos pequeños pueden estar en atributos residentes de la MFT. Los mayores se suelen almacenar fuera de ella, con referencias a sus clústeres.

#### 4.4.3. ReFS y otros sistemas

ReFS (Resilient File System): integridad, escalabilidad y resiliencia. Sumas de comprobación de metadatos, flujos de integridad opcionales para datos; posible corrección con almacenamiento redundante compatible. Disponibilidad, arranque y funciones según edición/versión.

| Sistema | Uso habitual | Características |
| --- | --- | --- |
| <mark>FAT12 / FAT16</mark> | <mark>Soportes antiguos o pequeños.</mark> | <mark>Tabla FAT; sin ACL de NTFS.</mark> |
| <mark>FAT32</mark> | <mark>Intercambio y dispositivos compatibles.</mark> | <mark>Archivo máximo 4 GiB − 1 B.</mark> |
| <mark>exFAT</mark> | <mark>Memorias flash extraíbles.</mark> | <mark>Archivos grandes; sin ACL NTFS.</mark> |
| <mark>NTFS</mark> | <mark>Volúmenes Windows.</mark> | <mark>MFT, diario y seguridad detallada.</mark> |
| <mark>ReFS</mark> | <mark>Escenarios de datos compatibles.</mark> | <mark>Integridad y resiliencia.</mark> |
| ISO 9660 / CDFS | CD-ROM. | Organización de medios ópticos. |
| UDF | Medios ópticos y otros usos compatibles. | Formato de disco universal. |

### 4.5. Registro, usuarios y seguridad

<mark><u>Registro de Windows</u>: base de datos jerárquica de configuración (claves, subclaves, valores). Hive: conjunto lógico de datos respaldado por archivos u otras fuentes.</mark>

| Raíz | Contenido |
| --- | --- |
| <mark>`HKEY_LOCAL_MACHINE` (HKLM)</mark> | <mark>Configuración del equipo.</mark> |
| <mark>`HKEY_CURRENT_USER` (HKCU)</mark> | <mark>Configuración del usuario actual.</mark> |
| <mark>`HKEY_USERS` (HKU)</mark> | <mark>Perfiles de usuarios cargados.</mark> |
| <mark>`HKEY_CLASSES_ROOT` (HKCR)</mark> | <mark>Vista combinada de asociaciones y registro de clases.</mark> |
| <mark>`HKEY_CURRENT_CONFIG` (HKCC)</mark> | <mark>Vista de configuración de hardware actual.</mark> |

Los tipos de valores incluyen `REG_SZ` (cadena), `REG_EXPAND_SZ` (cadena expandible), `REG_MULTI_SZ` (varias cadenas), `REG_DWORD`, `REG_QWORD` y `REG_BINARY`. La modificación del registro puede afectar al funcionamiento del sistema.

Un SID (Security Identifier) identifica usuarios, grupos y otras entidades de seguridad. El token de acceso representa identidad, grupos y privilegios. Un descriptor de seguridad contiene propietario y listas de control de acceso.

| Concepto | Función |
| --- | --- |
| <mark>DACL</mark> | <mark>Define permisos concedidos y denegados mediante entradas ACE.</mark> |
| <mark>SACL</mark> | <mark>Define auditoría y otros controles de seguridad según la ACE.</mark> |
| <mark>Herencia</mark> | <mark>Propaga entradas configuradas desde contenedores superiores.</mark> |
| <mark>UAC</mark> | <mark>Controla la elevación de privilegios administrativos.</mark> |
| <mark>EFS</mark> | <mark>Cifrado a nivel de archivo en NTFS.</mark> |
| <mark>BitLocker</mark> | <mark>Cifrado de volumen en ediciones y configuraciones compatibles.</mark> |

| Permiso NTFS básico | Alcance general |
| --- | --- |
| Control total | Incluye modificación de permisos y demás operaciones admitidas. |
| Modificar | Lectura, escritura y eliminación. |
| Lectura y ejecución | Lectura y ejecución de archivos, según objeto. |
| Mostrar contenido | Enumeración de carpetas. |
| Lectura | Consultar datos y atributos según permisos. |
| Escritura | Crear o modificar datos según permisos. |

Permisos efectivos: token, orden de ACE, herencia y privilegios. SMB: deben autorizar tanto el recurso compartido como el sistema de archivos. Una denegación explícita puede prevalecer según orden de evaluación de ACL.

#### 4.5.1. Active Directory y directivas de grupo

<mark>En un grupo de trabajo, cada equipo gestiona sus cuentas locales. El hive `SAM` almacena la información de esas cuentas, incluidos los hashes de contraseña. En un dominio, las identidades se administran de forma centralizada mediante [Active Directory Domain Services](../bloque-04-sistemas-y-comunicaciones/tema-04.md#32-active-directory-domain-services).</mark>

#### 4.5.2. Protección y administración

AppLocker: control de aplicaciones, no antivirus. Microsoft Defender Antivirus: protección frente a código malicioso; Windows Defender Firewall: tráfico de red. BitLocker: protectores TPM, PIN, clave de inicio o recuperación. UAC: consentimiento/credenciales para determinadas elevaciones, no toda escritura del registro.

Hives bajo HKLM: SAM, SYSTEM, SOFTWARE y SECURITY; `NTUSER.DAT` respalda gran parte de HKCU. .reg: importación/exportación. WMI (Windows Management Instrumentation): infraestructura administrativa, distinta de SNMP. WMIC: cliente histórico retirado de versiones modernas; preferir `Get-CimInstance`.

### 4.6. Herramientas gráficas de administración

| Herramienta | Función |
| --- | --- |
| <mark>Administrador de tareas</mark> | <mark>Procesos, rendimiento, inicio y consumo.</mark> |
| <mark>Administración de equipos (`compmgmt.msc`)</mark> | <mark>Consola que reúne herramientas administrativas.</mark> |
| <mark>Administración de discos (`diskmgmt.msc`)</mark> | <mark>Discos, particiones y volúmenes.</mark> |
| <mark>Administrador de dispositivos (`devmgmt.msc`)</mark> | <mark>Dispositivos y controladores.</mark> |
| <mark>Visor de eventos (`eventvwr.msc`)</mark> | <mark>Registros de aplicaciones, sistema y seguridad.</mark> |
| <mark>Servicios (`services.msc`)</mark> | <mark>Estado y configuración de servicios.</mark> |
| Programador de tareas (`taskschd.msc`) | Ejecución programada de tareas. |
| Editor del registro (`regedit.exe`) | Consulta y modificación de claves. |
| Directiva de grupo local (`gpedit.msc`) | Políticas locales, según edición. |
| Monitor de rendimiento (`perfmon.exe`) | Contadores y seguimiento de rendimiento. |
| Monitor de recursos (`resmon.exe`) | CPU, memoria, disco y red. |
| Información del sistema (`msinfo32.exe`) | Configuración de hardware y software. |

<mark>MMC (Microsoft Management Console) aloja complementos administrativos. No todas las consolas están disponibles en todas las ediciones.</mark>

### 4.7. Consola CMD

<mark>CMD (`cmd.exe`): intérprete de Windows, comandos internos y programas externos. Scripts .bat/.cmd. FOR: variables con %% en scripts, % en consola.</mark>

Cambios, reparaciones y borrados: verificar destino y disponer de autorización administrativa cuando proceda.

#### 4.7.1. Archivos y directorios

| Comando | Función y opciones relevantes |
| --- | --- |
| <mark>`dir`</mark> | <mark>Lista archivos; `/a` incluye los ocultos y de sistema, admite filtros por atributos; `/s` recorre subdirectorios.</mark> |
| <mark>`cd` / `chdir`</mark> | <mark>Cambia directorio; `/d` cambia también unidad.</mark> |
| <mark>`tree`</mark> | <mark>Árbol de directorios; `/f` incluye archivos.</mark> |
| <mark>`md` / `mkdir`</mark> | <mark>Crea directorios.</mark> |
| <mark>`rd` / `rmdir`</mark> | <mark>Elimina directorios; `/s` elimina el árbol y exige precaución.</mark> |
| <mark>`copy`</mark> | <mark>Copia archivos.</mark> |
| <mark>`xcopy`</mark> | <mark>Copia archivos y árboles; `/e` incluye subdirectorios vacíos.</mark> |
| <mark>`robocopy`</mark> | <mark>Copia robusta de directorios; `/e` incluye subdirectorios vacíos, `/l` solo enumera acciones.</mark> |
| <mark>`move`</mark> | <mark>Mueve archivos o directorios según contexto.</mark> |
| <mark>`ren` / `rename`</mark> | <mark>Cambia nombres.</mark> |
| <mark>`del` / `erase`</mark> | <mark>Elimina archivos sin pasar normalmente por la Papelera.</mark> |
| <mark>`type`</mark> | <mark>Muestra contenido textual.</mark> |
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
| <mark>`chkdsk`</mark> | <mark>Comprueba volumen; `/f` corrige errores y `/r` busca sectores defectuosos e intenta recuperar datos legibles.</mark> |
| <mark>`diskpart`</mark> | <mark>Administración interactiva de discos, particiones y volúmenes.</mark> |
| <mark>`format`</mark> | <mark>Crea un sistema de archivos; destruye o invalida datos existentes según operación.</mark> |
| <mark>`convert`</mark> | <mark>Convierte volúmenes FAT/FAT32 a NTFS en escenarios admitidos.</mark> |
| <mark>`defrag`</mark> | <mark>Analiza u optimiza volúmenes según soporte y opciones.</mark> |
| `mountvol` | Lista o administra puntos de montaje de volúmenes. |
| `compact` | Consulta o administra compresión NTFS. |
| <mark>`cipher`</mark> | <mark>Consulta o administra EFS.</mark> |
| <mark>`manage-bde`</mark> | <mark>Administra y consulta BitLocker, según edición.</mark> |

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
| <mark>`tasklist`</mark> | <mark>Lista procesos; `/svc` muestra servicios asociados.</mark> |
| <mark>`taskkill`</mark> | <mark>Finaliza procesos por PID o nombre; `/f` fuerza.</mark> |
| <mark>`start`</mark> | <mark>Inicia un programa o una nueva ventana según sintaxis.</mark> |
| <mark>`sc query`</mark> | <mark>Consulta servicios y su estado.</mark> |
| <mark>`sc start` / `sc stop`</mark> | <mark>Inicia o detiene un servicio autorizado.</mark> |
| <mark>`net start` / `net stop`</mark> | <mark>Lista, inicia o detiene servicios.</mark> |
| <mark>`systeminfo`</mark> | <mark>Información del sistema y configuración.</mark> |
| `hostname` | Nombre del equipo. |
| `ver` | Versión informada por CMD. |
| `driverquery` | Lista controladores instalados. |
| <mark>`schtasks`</mark> | <mark>Consulta y administra tareas programadas.</mark> |
| <mark>`shutdown`</mark> | <mark>Apaga, reinicia o programa acciones de cierre.</mark> |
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
| <mark>`whoami`</mark> | <mark>Identidad; `/all` muestra información del token.</mark> |
| <mark>`net user`</mark> | <mark>Consulta o administra cuentas locales o del dominio según opciones.</mark> |
| <mark>`net localgroup`</mark> | <mark>Consulta o administra grupos locales.</mark> |
| <mark>`net accounts`</mark> | <mark>Consulta políticas de cuentas; admite cambios con opciones autorizadas.</mark> |
| <mark>`icacls`</mark> | <mark>Consulta y modifica DACL de archivos y directorios.</mark> |
| <mark>`takeown`</mark> | <mark>Permite asumir propiedad con autorización; no concede automáticamente todos los permisos.</mark> |
| <mark>`runas`</mark> | <mark>Ejecuta un programa con otras credenciales; no equivale a elevación UAC.</mark> |
| <mark>`certutil`</mark> | <mark>Consulta certificados y realiza operaciones criptográficas, como `-hashfile`.</mark> |

| Red y acceso remoto | Función |
| --- | --- |
| <mark>`ipconfig`</mark> | <mark>Configuración IP; `/all` detalle, `/displaydns` caché DNS, `/flushdns` la vacía; `/release` y `/renew` liberan y renuevan DHCP, pudiendo interrumpir la conexión.</mark> |
| <mark>`getmac`</mark> | <mark>Consulta direcciones MAC.</mark> |
| <mark>`ping`</mark> | <mark>Comprueba alcance mediante ICMP cuando se permite.</mark> |
| <mark>`tracert`</mark> | <mark>Traza saltos hasta un destino.</mark> |
| <mark>`pathping`</mark> | <mark>Combina análisis de ruta y estadísticas de pérdida.</mark> |
| <mark>`nslookup`</mark> | <mark>Consulta DNS.</mark> |
| <mark>`netstat`</mark> | <mark>Conexiones y puertos; `-ano` incluye PID y direcciones numéricas.</mark> |
| <mark>`route print`</mark> | <mark>Tabla de rutas.</mark> |
| <mark>`arp -a`</mark> | <mark>Caché ARP.</mark> |
| `arp -d 192.0.2.10` | Elimina la entrada ARP indicada en Windows, con permisos adecuados; puede aprenderse de nuevo al comunicarse. |
| <mark>`net use`</mark> | <mark>Conexiones a recursos compartidos.</mark> |
| <mark>`net share`</mark> | <mark>Recursos compartidos del equipo.</mark> |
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

#### 4.7.5. Variables, operadores y redirecciones

| Expresión | Función |
| --- | --- |
| <mark>`set`</mark> | <mark>Consulta o establece variables del entorno de la consola.</mark> |
| `echo` | Escribe texto; echo off desactiva el eco de órdenes. |
| `cls` | Limpia pantalla. |
| `help` | Ayuda de comandos internos. |
| <mark>Comando seguido de `/?`</mark> | <mark>Ayuda de numerosas herramientas.</mark> |
| <mark>`>` y `>>`</mark> | <mark>Sobrescribe o añade salida estándar a un archivo.</mark> |
| <mark>`2>`</mark> | <mark>Redirige salida de error.</mark> |
| <mark>Pipe</mark> | <mark>Encadena salida textual con entrada de otro comando.</mark> |
| <mark>`&&`</mark> | <mark>Ejecuta la orden siguiente si la anterior tiene éxito.</mark> |
| <mark>`IF` / `FOR`</mark> | <mark>Condiciones y repeticiones en CMD.</mark> |

CMD expone el código de retorno mediante `ERRORLEVEL`; su interpretación depende del programa. Por ejemplo, `robocopy` utiliza códigos propios que no equivalen directamente a éxito o error.

### 4.8. PowerShell

<mark>PowerShell: shell y lenguaje de automatización orientado a objetos. Windows PowerShell 5.1: .NET Framework; PowerShell 7: .NET moderno, multiplataforma. Funciones y módulos según plataforma/versión.</mark>

<mark>Cmdlets: patrón Verb-Noun. Canalización de objetos entre cmdlets; comandos nativos intercambian texto o bytes según versión/contexto.</mark>

#### 4.8.1. Archivos, directorios y texto

| Cmdlet | Función |
| --- | --- |
| <mark>`Get-Location` / `Set-Location`</mark> | <mark>Consulta o cambia directorio.</mark> |
| <mark>`Get-ChildItem`</mark> | <mark>Lista elementos; `-Force` incluye ocultos, `-Recurse` recorre subdirectorios.</mark> |
| <mark>`Get-Item`</mark> | <mark>Obtiene un elemento concreto.</mark> |
| <mark>`New-Item`</mark> | <mark>Crea archivo, directorio u otro elemento del proveedor.</mark> |
| <mark>`Copy-Item` / `Move-Item`</mark> | <mark>Copia o mueve elementos</mark>. <mark>`Copy-Item -Path C:\Practica\Origen -Destination C:\Practica\Copia -Recurse`</mark> copia el árbol; el resultado depende de si el destino existe. Un comodín `Origen\*` selecciona su contenido; <mark>`-Force` permite incluir elementos ocultos</mark> cuando el proveedor lo admite, <mark>sin eludir permisos</mark>. |
| <mark>`Rename-Item`</mark> | <mark>Renombra elementos.</mark> |
| <mark>`Remove-Item`</mark> | <mark>Elimina elementos; `-Recurse` amplía el alcance.</mark> |
| <mark>`Get-Content`</mark> | <mark>Lee contenido; `-Tail` limita a últimas líneas.</mark> |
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

<mark>Archivos de más de 1 MiB del directorio actual; `1MB` = 1024² bytes en PowerShell.</mark>

#### 4.8.2. Administración del sistema

| Procesos, servicios y diagnóstico | Función |
| --- | --- |
| <mark>`Get-Process`</mark> | <mark>Consulta procesos.</mark> |
| <mark>`Start-Process` / `Stop-Process`</mark> | <mark>Inicia o termina procesos.</mark> |
| <mark>`Get-Service`</mark> | <mark>Consulta servicios.</mark> |
| <mark>`Start-Service` / `Stop-Service`</mark> | <mark>Inicia o detiene servicios.</mark> |
| <mark>`Get-CimInstance`</mark> | <mark>Consulta información mediante CIM.</mark> |
| <mark>`Get-WinEvent`</mark> | <mark>Consulta eventos de Windows.</mark> |
| <mark>`Get-ScheduledTask`</mark> | <mark>Consulta tareas programadas.</mark> |
| <mark>`Get-ComputerInfo`</mark> | <mark>Información del equipo Windows.</mark> |
| `Get-Date` / `Get-TimeZone` | Consulta fecha, hora y zona horaria. |
| `Get-AppxPackage` | Consulta paquetes de aplicaciones instalados. |
| `Get-WindowsFeature` | Consulta roles y características en Windows Server. |
| `Install-WindowsFeature` | Instala roles en Windows Server con autorización. |

| Almacenamiento y recuperación | Función |
| --- | --- |
| <mark>`Get-Disk` / `Get-Partition` / `Get-Volume`</mark> | <mark>Consulta dispositivos, particiones y volúmenes.</mark> |
| <mark>`Get-PSDrive`</mark> | <mark>Unidades de proveedores y unidades de archivos.</mark> |
| <mark>`New-VHD` / `Mount-VHD`</mark> | <mark>Crea o monta disco virtual; requiere herramientas Hyper-V compatibles.</mark> |
| <mark>`Initialize-Disk` / `New-Partition` / `Format-Volume`</mark> | <mark>Inicializa, particiona y formatea; verificar destino y practicar en discos virtuales aislados.</mark> |
| <mark>`Checkpoint-Computer`</mark> | <mark>Crea un punto de restauración en sistemas cliente compatibles.</mark> |
| <mark>`Get-ComputerRestorePoint`</mark> | <mark>Consulta puntos de restauración en entornos compatibles.</mark> |

| Identidades y configuración | Función |
| --- | --- |
| <mark>`Get-Acl` / `Set-Acl`</mark> | <mark>Consulta o aplica descriptores de seguridad.</mark> |
| <mark>`Get-LocalUser` / `Get-LocalGroup`</mark> | <mark>Consulta cuentas y grupos locales en entornos compatibles.</mark> |
| <mark>`New-LocalUser` / `Add-LocalGroupMember`</mark> | <mark>Crea usuarios locales y añade miembros a grupos.</mark> |
| <mark>`Get-ItemProperty`</mark> | <mark>Consulta propiedades de archivos o claves de registro.</mark> |

| Red y ejecución remota | Función |
| --- | --- |
| <mark>`Get-NetIPConfiguration`</mark> | <mark>Configuración de red.</mark> |
| <mark>`Get-NetAdapter` / `Get-DnsClientServerAddress`</mark> | <mark>Consulta adaptadores y servidores DNS configurados.</mark> |
| <mark>`New-NetIPAddress` / `Set-DnsClientServerAddress`</mark> | <mark>Cambia configuración IP o DNS; puede interrumpir conexiones.</mark> |
| <mark>`Get-NetTCPConnection`</mark> | <mark>Conexiones TCP.</mark> |
| <mark>`Resolve-DnsName`</mark> | <mark>Consulta DNS en Windows.</mark> |
| <mark>`Test-Connection`</mark> | <mark>Prueba conectividad, habitualmente mediante ICMP.</mark> |
| <mark>`Test-NetConnection`</mark> | <mark>Pruebas de conectividad; admite puertos TCP.</mark> |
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

Los gestores de paquetes de Windows incluyen WinGet, Chocolatey y Scoop. `winget list` consulta las aplicaciones detectadas.

#### 4.8.3. Sintaxis y automatización

| Elemento | Uso |
| --- | --- |
| <mark>`Get-Command`</mark> | <mark>Descubre comandos disponibles.</mark> |
| <mark>`Get-Help`</mark> | <mark>Consulta documentación.</mark> |
| <mark>`Get-Member`</mark> | <mark>Examina propiedades y métodos de objetos.</mark> |
| <mark>`Where-Object`</mark> | <mark>Filtra objetos.</mark> |
| <mark>`Sort-Object`</mark> | <mark>Ordena objetos.</mark> |
| <mark>`Select-Object`</mark> | <mark>Selecciona propiedades u objetos.</mark> |
| <mark>`ForEach-Object`</mark> | <mark>Procesa objetos de una canalización.</mark> |
| <mark>`Measure-Object`</mark> | <mark>Cuenta y calcula agregaciones.</mark> |
| `Export-Csv` / `Import-Csv` | Intercambia objetos tabulares mediante CSV. |
| `ConvertTo-Json` / `ConvertFrom-Json` | Serialización JSON. |
| `-WhatIf` / `-Confirm` | Simula o solicita confirmación en comandos que admiten esos parámetros. |

Variables `$`; `$_`: objeto actual; `$env:`: entorno. Comparación: `-eq`, `-ne`, `-gt`, `-lt`, `-ge`, `-le`. Scripts .ps1. Política de ejecución: condiciones de ejecución, no frontera de seguridad completa.

## 5. Sistemas Unix y Linux

### 5.1. Origen, familias y arquitectura

<mark>Unix: multiusuario y multitarea. POSIX: interfaces y comportamientos portables; marca UNIX: certificaciones de The Open Group. Linux: núcleo tipo Unix, no derivado directamente de su código. Distribución: núcleo, utilidades, bibliotecas, gestor de paquetes y otros componentes.</mark>

| Familia | Características |
| --- | --- |
| <mark>Unix comerciales</mark> | <mark>AIX, HP-UX y Solaris, entre otros sistemas históricos o vigentes.</mark> |
| <mark>BSD</mark> | <mark>FreeBSD, OpenBSD y NetBSD; familia de sistemas de tipo Unix.</mark> |
| <mark>GNU/Linux</mark> | <mark>Núcleo Linux y espacio de usuario que frecuentemente incorpora herramientas GNU.</mark> |
| <mark>Debian / Ubuntu</mark> | <mark>Distribuciones de la familia DEB/APT.</mark> |
| <mark>RHEL / Fedora</mark> | <mark>Distribuciones de la familia RPM/DNF.</mark> |
| <mark>SUSE / openSUSE</mark> | <mark>Familia RPM con Zypper.</mark> |
| <mark>Arch Linux</mark> | <mark>Gestor `pacman`.</mark> |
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

<mark>En macOS, el Monitor de Actividad muestra la presión de memoria, la memoria comprimida y el espacio de intercambio utilizado. El sistema puede comprimir datos en RAM para dejar espacio libre a otras aplicaciones.</mark>

#### 5.1.1. Creación de procesos y memoria en Unix y Linux

<mark>En sistemas Unix y compatibles con POSIX, `fork()` crea un proceso hijo. Si la llamada tiene éxito, el padre recibe el PID del hijo y el hijo recibe 0. Si falla, devuelve −1 al padre y la creación se cancela.</mark> En Linux, la copia en escritura (copy-on-write) permite compartir inicialmente páginas privadas y copiarlas cuando se modifican.

<mark>Una llamada exitosa a `execve()` sustituye la imagen del proceso por la de otro programa y conserva el PID. Cuando un hijo termina, el padre puede recoger su estado de salida con `wait()` o `waitpid()`.</mark> El hijo terminado permanece como proceso zombi mientras el sistema conserva ese estado pendiente de recogida. Las señales notifican eventos a los procesos, como una petición de terminación.

En Linux, un archivo o una partición de intercambio (swap) permite respaldar páginas de memoria que el sistema retira de la RAM. La prioridad relativa y los estados de las tareas se explican en [5.8.6. Procesos, memoria y rendimiento](#586-procesos-memoria-y-rendimiento).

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

<mark>GRUB: cargador habitual, no obligatorio. Initramfs: sistema de archivos temporal para localizar raíz real mediante herramientas y controladores. PID 1: systemd en muchas distribuciones; alternativas SysVinit y OpenRC.</mark>

| Objetivo systemd | Función |
| --- | --- |
| <mark>`rescue.target`</mark> | <mark>Entorno de rescate.</mark> |
| <mark>`multi-user.target`</mark> | <mark>Sistema multiusuario sin exigir escritorio gráfico.</mark> |
| <mark>`graphical.target`</mark> | <mark>Entorno multiusuario con inicio gráfico.</mark> |
| <mark>`poweroff.target` / `reboot.target`</mark> | <mark>Apagado y reinicio.</mark> |

SysV: niveles 0 apagado, 1 monousuario, 6 reinicio; 2–5 según distribución. systemd: unidades .service, .socket, .timer, .mount, .target. Iniciar ≠ habilitar inicio futuro.

### 5.3. Jerarquía de directorios

<mark>FHS (Filesystem Hierarchy Standard): convenciones de ubicación. Árbol único con raíz `/`; sistemas adicionales mediante puntos de montaje.</mark>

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
| <mark>`/`</mark> | <mark>Raíz de la jerarquía.</mark> |
| <mark>`/bin`</mark> | <mark>Órdenes esenciales para usuarios.</mark> |
| <mark>`/sbin`</mark> | <mark>Órdenes esenciales de administración.</mark> |
| <mark>`/lib, /lib64`</mark> | <mark>Bibliotecas esenciales y, según organización, módulos del núcleo.</mark> |
| <mark>`/boot`</mark> | <mark>Núcleo, initramfs y archivos de arranque.</mark> |
| <mark>`/dev`</mark> | <mark>Nodos de dispositivos.</mark> |
| <mark>`/etc`</mark> | <mark>Configuración específica del equipo.</mark> |
| <mark>`/home`</mark> | <mark>Directorios personales ordinarios.</mark> |
| <mark>`/root`</mark> | <mark>Directorio personal del administrador root.</mark> |
| <mark>`/usr`</mark> | <mark>Programas, bibliotecas y datos compartibles instalados.</mark> |
| `/usr/local` | Software instalado localmente por el administrador. |
| `/opt` | Paquetes de aplicaciones adicionales. |
| `/srv` | Datos de servicios ofrecidos por el equipo. |
| <mark>`/var`</mark> | <mark>Datos variables: registros, colas, cachés y estado.</mark> |
| <mark>`/tmp`</mark> | <mark>Archivos temporales; no se garantiza persistencia.</mark> |
| <mark>`/var/tmp`</mark> | <mark>Temporales con expectativa de conservación más prolongada.</mark> |
| <mark>`/run`</mark> | <mark>Estado temporal desde el arranque.</mark> |
| `/mnt` | Punto de montaje temporal. |
| `/media` | Puntos de montaje de medios extraíbles. |
| `/proc` | Sistema virtual de procesos e información del núcleo. |
| `/sys` | Sistema virtual que expone objetos y dispositivos del núcleo. |

En distribuciones con usr-merge, `/bin`, `/sbin` y `/lib` pueden ser enlaces a ubicaciones bajo `/usr`. `/proc` y `/sys` no son directorios de archivos persistentes ordinarios.

### 5.4. Archivos de configuración fundamentales

| Archivo | Función |
| --- | --- |
| <mark>`/etc/passwd`</mark> | <mark>Cuentas, UID, GID, directorio personal y shell.</mark> |
| <mark>`/etc/shadow`</mark> | <mark>Hashes de contraseña y parámetros de caducidad; acceso restringido.</mark> |
| <mark>`/etc/group`</mark> | <mark>Grupos y miembros adicionales.</mark> |
| <mark>`/etc/gshadow`</mark> | <mark>Información protegida de grupos, cuando existe.</mark> |
| <mark>`/etc/fstab`</mark> | <mark>Sistemas de archivos y opciones de montaje declaradas.</mark> |
| <mark>`/etc/hosts`</mark> | <mark>Correspondencias estáticas de nombres y direcciones.</mark> |
| <mark>`/etc/hostname`</mark> | <mark>Nombre del equipo en muchas distribuciones.</mark> |
| <mark>`/etc/resolv.conf`</mark> | <mark>Configuración del resolvedor DNS; puede ser generada automáticamente.</mark> |
| <mark>`/etc/nsswitch.conf`</mark> | <mark>Orden de fuentes de información de nombres y cuentas.</mark> |
| <mark>`/etc/sudoers`</mark> | <mark>Reglas de delegación de privilegios; se edita con `visudo`.</mark> |
| `/etc/ssh/sshd_config` | Configuración del servidor OpenSSH cuando está instalado. |
| `/etc/os-release` | Identificación de la distribución mediante campos normalizados. |
| `/etc/redhat-release` | Identificación específica de Red Hat Enterprise Linux y distribuciones compatibles; `cat /etc/redhat-release` muestra su contenido. |
| `/etc/crontab` | Configuración de tareas periódicas del sistema con cron, si se utiliza. |

<mark>La información de cuentas también puede proceder de servicios de red. `/var/log` contiene registros persistentes cuando la configuración los almacena allí; systemd-journald puede usar almacenamiento persistente o volátil.</mark>

| Ámbito | Archivos y directorios relevantes |
| --- | --- |
| Inicio de sesión y shell | `/etc/profile`, `~/.profile`, `~/.bash_profile`, `~/.bashrc`, `~/.bash_history`; el archivo global bashrc depende de distribución. |
| Creación de usuarios | `/etc/skel`, `/etc/login.defs`, `/etc/default/useradd`; PASS_MAX_DAYS configura la duración máxima predeterminada de contraseñas de cuentas nuevas en herramientas compatibles. |
| Límites | `/etc/security/limits.conf`, `/etc/security/limits.d/`. |
| Repositorios APT | `/etc/apt/sources.list`, `/etc/apt/sources.list.d/`. |
| Paquetes RPM | `/etc/yum.repos.d/`. |
| Arranque clásico | `/etc/inittab`, `/etc/init.d/`, directorios rcN.d según distribución. |
| systemd | `/etc/systemd/system/`, `/usr/lib/systemd/system/` o `/lib/systemd/system/`. |
| Tareas programadas | `/etc/cron.d/`, `/etc/cron.daily/`, `/etc/anacrontab`; las rutas de `crontab` de usuario dependen de implementación. |
| Red | `/etc/network/interfaces` (ifupdown), `/etc/netplan/` (Netplan), `/etc/NetworkManager/` (NetworkManager). |
| Parámetros del núcleo | `/etc/sysctl.conf` y `/etc/sysctl.d/`. |
| Cliente SSH | `/etc/ssh/ssh_config`, `~/.ssh/config` y `~/.ssh/known_hosts` para identificar servidores conocidos. |
| Acceso SSH por clave | `~/.ssh/authorized_keys` del usuario de destino contiene las claves públicas autorizadas. |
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

### 5.5. Sistemas de archivos Unix y Linux

#### 5.5.1. VFS, inodos y tipos de archivos

<mark><u>Inodo</u> (Unix tradicional y muchos sistemas Linux): metadatos y referencias a bloques/extents. Directorio: nombres → números de inodo; nombre no necesariamente en inodo. Superbloque: características globales.</mark>

<mark>Enlaces duros: mismo inodo; `unlink` elimina un nombre, no los datos mientras existan otros enlaces o descriptores abiertos. Simbólico: identidad propia, apunta a ruta.</mark>

| Indicador en ls `-l` | Tipo |
| --- | --- |
| <mark>-</mark> | <mark>Archivo regular.</mark> |
| <mark>d</mark> | <mark>Directorio.</mark> |
| <mark>l</mark> | <mark>Enlace simbólico.</mark> |
| <mark>b</mark> | <mark>Dispositivo de bloques.</mark> |
| <mark>c</mark> | <mark>Dispositivo de caracteres.</mark> |
| <mark>p</mark> | <mark>Tubería con nombre (FIFO).</mark> |
| <mark>s</mark> | <mark>Socket.</mark> |

Descriptor: identificador de un recurso abierto por un proceso. 0 entrada estándar (stdin), 1 salida (stdout), 2 error (stderr).

| Marca temporal | Significado |
| --- | --- |
| <mark>`atime`</mark> | <mark>Último acceso, sujeto a opciones de montaje.</mark> |
| <mark>`mtime`</mark> | <mark>Última modificación de datos.</mark> |
| <mark>`ctime`</mark> | <mark>Último cambio de estado o metadatos del inodo; no es fecha de creación.</mark> |
| <mark>`btime` / `birth`</mark> | <mark>Fecha de creación, si el sistema la conserva y expone.</mark> |

Los enlaces duros ordinarios no cruzan sistemas de archivos y normalmente no se permiten sobre directorios. Los simbólicos sí pueden referenciar otras rutas o sistemas montados. `ls -li` muestra números de inodo y `stat` permite consultar metadatos y enlaces.

#### 5.5.2. Familia ext

| Sistema | Características |
| --- | --- |
| <mark>ext2</mark> | <mark>Sin diario; diseño tradicional de grupos de bloques e inodos.</mark> |
| <mark>ext3</mark> | <mark>Añade journaling a la familia ext.</mark> |
| <mark>ext4</mark> | <mark>Extensiones, asignación retardada, mejoras de escalabilidad y diario.</mark> |

ext4 organiza el espacio en grupos de bloques con mapas de bits y tablas de inodos.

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
| <mark>XFS</mark> | <mark>Sistema con journaling de metadatos, extensiones y escalabilidad; habitual en servidores.</mark> |
| <mark>Btrfs</mark> | <mark>Copy-on-write, subvolúmenes, instantáneas, sumas de comprobación y perfiles de redundancia.</mark> |
| <mark>ZFS</mark> | <mark>Integra sistema de archivos y gestión de almacenamiento, CoW, sumas de comprobación, snapshots y pools; OpenZFS se instala por separado en Linux.</mark> |
| <mark>F2FS</mark> | <mark>Diseñado para almacenamiento flash.</mark> |
| <mark>JFS</mark> | <mark>Sistema con journaling de origen IBM.</mark> |
| ReiserFS | Sistema histórico con journaling; retirado de versiones recientes del kernel Linux. |
| UFS | Familia tradicional de sistemas de archivos Unix/BSD. |
| SquashFS | Sistema comprimido de solo lectura, habitual en imágenes de distribución. |
| ISO 9660 / UDF | Medios ópticos e imágenes compatibles. |
| <mark>vfat / exFAT</mark> | <mark>Intercambio con soportes FAT y exFAT.</mark> |
| <mark>NTFS</mark> | <mark>Acceso mediante controladores compatibles; las funciones varían según implementación.</mark> |

Las instantáneas de Btrfs y ZFS pueden depender del dispositivo o pool de origen; por ello no sustituyen una copia independiente.

#### 5.5.4. Sistemas virtuales, remotos y especiales

| Sistema | Uso |
| --- | --- |
| <mark>procfs</mark> | <mark>Información de procesos y parámetros del núcleo en `/proc`.</mark> |
| <mark>sysfs</mark> | <mark>Información de dispositivos y objetos del núcleo en `/sys`.</mark> |
| <mark>devtmpfs</mark> | <mark>Nodos de dispositivos, habitualmente combinado con udev.</mark> |
| <mark>tmpfs</mark> | <mark>Sistema temporal respaldado por memoria y, cuando procede, swap.</mark> |
| <mark>NFS</mark> | <mark>Acceso remoto a archivos mediante Network File System.</mark> |
| <mark>SMB/CIFS</mark> | <mark>Acceso a recursos compartidos; Samba proporciona implementaciones en Unix/Linux.</mark> |
| OverlayFS | Superposición de capas, frecuente en contenedores. |
| FUSE | Marco para implementar sistemas de archivos en espacio de usuario. |

<mark>Swap: intercambio de memoria, no sistema de archivos de documentos.</mark>

### 5.6. Dispositivos, particiones y montaje

| Nombre habitual | Interpretación |
| --- | --- |
| <mark>`/dev/sda`</mark> | <mark>Dispositivo de bloques presentado mediante la familia sd.</mark> |
| <mark>`/dev/sda1`</mark> | <mark>Primera partición de ese dispositivo.</mark> |
| <mark>`/dev/nvme0n1`</mark> | <mark>Espacio de nombres de un dispositivo NVMe.</mark> |
| <mark>`/dev/nvme0n1p1`</mark> | <mark>Primera partición de ese espacio de nombres.</mark> |
| <mark>`/dev/loop0`</mark> | <mark>Dispositivo de bucle asociado normalmente a un archivo.</mark> |
| <mark>`/dev/mapper/...`</mark> | <mark>Dispositivos gestionados por device mapper, entre otros LVM o cifrado.</mark> |

<mark>UUID/LABEL: identifican sistemas de archivos independientemente de cambios de nombre del dispositivo. PARTUUID: identifica partición, no sistema de archivos.</mark>

Un volumen lógico de LVM puede alojar un sistema de archivos que se incorpora al árbol de directorios mediante un punto de montaje. La [administración de volúmenes LVM](../bloque-04-sistemas-y-comunicaciones/tema-01.md#34-discos-y-sistemas-de-archivos) incluye la gestión de sus capas y la ampliación de un volumen.

El archivo `/etc/fstab` contiene seis campos: origen, punto de montaje, tipo, opciones, frecuencia dump y orden de comprobación `fsck`. Ejemplo ilustrativo, con UUID ficticio:

```text
UUID=11111111-2222-3333-4444-555555555555 /datos ext4 defaults 0 2
```

Último campo: 0 sin comprobación automática, 1 raíz, 2 otros sistemas compatibles. `defaults`: opciones por defecto; `ro`: lectura; `rw`: lectura/escritura. Montaje: origen y destino válidos.

En Linux, las particiones lógicas MBR suelen numerarse desde 5. GPT admite habitualmente 128 entradas, aunque depende de la configuración. `fdisk` moderno admite MBR y GPT; `gdisk` se orienta a GPT.

| Herramienta | Función |
| --- | --- |
| <mark>`fdisk -l` / `parted -l`</mark> | <mark>Consulta tablas de particiones con permisos adecuados.</mark> |
| <mark>`gdisk`</mark> | <mark>Administración GPT.</mark> |
| <mark>`mdadm`</mark> | <mark>Consulta y administración de RAID software Linux.</mark> |
| <mark>`mount -t tipo origen destino`</mark> | <mark>Montaje explícito según tipo.</mark> |
| <mark>`mount -a`</mark> | <mark>Monta entradas elegibles de fstab; no se recomienda probar sobre configuraciones desconocidas.</mark> |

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

<mark>Linux aplica permisos tradicionales al propietario (u), grupo (g) y otros (o).</mark>

| Permiso | Valor | Archivo | Directorio |
| --- | ---: | --- | --- |
| <mark>r</mark> | <mark>4</mark> | <mark>Leer contenido.</mark> | <mark>Enumerar nombres.</mark> |
| <mark>w</mark> | <mark>2</mark> | <mark>Modificar contenido.</mark> | <mark>Crear, renombrar o eliminar entradas si se cumplen los demás requisitos.</mark> |
| <mark>x</mark> | <mark>1</mark> | <mark>Ejecutar.</mark> | <mark>Atravesar y acceder a nombres conocidos.</mark> |

```text
-rw-r--r--
│├─┬┤├─┬┤├─┬┤
│  u   g   o
└ tipo de archivo
```

| Modo octal | Simbólico | Significado |
| --- | --- | --- |
| <mark>600</mark> | <mark>rw-------</mark> | <mark>Propietario lee y escribe.</mark> |
| <mark>644</mark> | <mark>rw-r--r--</mark> | <mark>Propietario escribe; todos leen.</mark> |
| <mark>640</mark> | <mark>rw-r-----</mark> | <mark>Propietario lee y escribe; grupo lee.</mark> |
| <mark>755</mark> | <mark>rwxr-xr-x</mark> | <mark>Propietario tiene acceso completo; resto lee y ejecuta.</mark> |
| <mark>750</mark> | <mark>rwxr-x---</mark> | <mark>Propietario completo; grupo lee y ejecuta.</mark> |
| <mark>700</mark> | <mark>rwx------</mark> | <mark>Solo propietario tiene acceso completo.</mark> |

Ejemplo: `rw-r-x---` = (4 + 2), (4 + 1), 0 → modo 650.

Borrar un nombre: normalmente permisos del directorio contenedor, no escritura del archivo; considerar sticky bit, ACL y otros controles.

#### 5.7.3. Permisos especiales, umask y ACL

| Bit especial | Valor octal adicional | Efecto |
| --- | ---: | --- |
| <mark>SUID</mark> | <mark>4000</mark> | <mark>En ejecutables admitidos, ejecución con UID efectivo del propietario.</mark> |
| <mark>SGID</mark> | <mark>2000</mark> | <mark>En ejecutables, GID efectivo del grupo; en directorios, herencia habitual de grupo.</mark> |
| <mark>Sticky bit</mark> | <mark>1000</mark> | <mark>En directorios compartidos, restringe quién puede eliminar o renombrar entradas.</mark> |

<mark>Un directorio de temporales puede tener modo 1777; la escritura compartida no implica permiso para eliminar archivos ajenos. SUID y SGID se muestran como s o S; sticky como t o T, según exista el permiso de ejecución correspondiente.</mark>

<mark>Sin ACL predeterminada en el directorio padre, la umask elimina bits del modo solicitado al crear un archivo o directorio.</mark> Se calcula con una operación AND con la máscara complementada. Con umask 0027, un archivo solicitado con 0666 queda en 0640 y un directorio solicitado con 0777 queda en 0750.

<mark>Si el directorio padre tiene una ACL predeterminada, Linux hereda esa ACL y elimina los permisos que el modo solicitado excluye. En ese caso, la umask no interviene. El modo solicitado sigue marcando el máximo de permisos en la creación.</mark>

| Control de acceso obligatorio (MAC) | Características |
| --- | --- |
| <mark>SELinux</mark> | <mark>Políticas basadas en etiquetas.</mark> |
| <mark>AppArmor</mark> | <mark>Políticas basadas en perfiles.</mark> |

<mark>La máscara de una ACL limita los permisos efectivos de usuarios nombrados y grupos de la clase de grupo. Los permisos tradicionales (DAC) y las políticas obligatorias (MAC) son mecanismos complementarios.</mark>

### 5.8. Shell y comandos Unix/Linux

<mark>En Bash, `$PWD` contiene la ruta del directorio de trabajo actual y `pwd` la muestra. `wc -l fichero` cuenta directamente los caracteres de fin de línea, al igual que `cat fichero | wc -l`.</mark>

Shell: intérprete de órdenes. sh: interfaz histórica/POSIX según implementación; Bash, Dash, Zsh, Ksh y Fish difieren. Ejemplos con Bash/GNU/Linux; opciones GNU no universales en Unix/POSIX.

Sintaxis: comando, opciones, argumentos. Internos (p. ej., `cd`): shell; externos: programas localizados mediante `PATH`. Salida 0: éxito habitual. Consulta: `man`, `info`, `--help`.

Vi/Vim: editores modales. `i` inserción, Esc normal; `:w` guardar, `:q` salir sin cambios pendientes, `:wq` guardar y salir, `:q!` descartar cambios y salir. Esc y `ZZ`: guarda si hay cambios y sale. En modo normal: `dd` borrar línea, `u` deshacer.

#### 5.8.1. Navegación, archivos y directorios

| Comando | Función y opciones frecuentes |
| --- | --- |
| <mark>`pwd`</mark> | <mark>Muestra directorio actual.</mark> |
| <mark>`ls`</mark> | <mark>Lista archivos; `-l` detalle, `-a` ocultos, `-h` tamaños legibles, `-i` inodos, `-R` recursión, `-F` tipo, `-tr` orden temporal inverso.</mark> |
| <mark>`cd`</mark> | <mark>Cambia directorio; cd .. sube un nivel, cd sin argumentos va a `HOME`.</mark> |
| <mark>`tree`</mark> | <mark>Muestra árbol, si está instalado.</mark> |
| <mark>`mkdir`</mark> | <mark>Crea directorios; `-p` crea padres necesarios.</mark> |
| <mark>`rmdir`</mark> | <mark>Elimina directorios vacíos.</mark> |
| <mark>`touch`</mark> | <mark>Actualiza fechas o crea un archivo vacío; `-a` modifica atime, `-m` mtime y `-c` evita crear archivos.</mark> |
| <mark>`cp`</mark> | <mark>Copia; `-r` recursiva, `-a` conserva atributos según implementación, `-i` solicita confirmación antes de sobrescribir.</mark> |
| <mark>`mv`</mark> | <mark>Mueve o renombra; `-i` solicita confirmación antes de sobrescribir.</mark> |
| <mark>`rm`</mark> | <mark>Elimina nombres; `-r` recursivo, `-f` omite determinados avisos y errores, `-i` solicita confirmación.</mark> |
| <mark>`ln`</mark> | <mark>Crea enlace duro; `-s` crea simbólico.</mark> |
| <mark>`stat`</mark> | <mark>Consulta metadatos.</mark> |
| <mark>`file`</mark> | <mark>Intenta identificar el tipo de archivo.</mark> |
| <mark>`find`</mark> | <mark>Busca por `-name`, `-type`, `-user`, `-perm`, `-size`, `-mtime` y otros criterios.</mark> |
| `locate` | Busca en una base de datos de nombres si está disponible. |
| <mark>`which` / `command -v`</mark> | <mark>Localiza ejecutables o identifica órdenes; command `-v` incluye internos.</mark> |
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

<mark>En `find`, `-name` usa patrones glob y `-regex` utiliza expresiones regulares según la implementación. `find ./practica -type f -name '*.txt' -exec stat {} \;` muestra los metadatos de cada archivo de texto encontrado.</mark>

<mark>En GNU `find`, `find . -type f -mtime -3` selecciona archivos modificados hace menos de tres periodos completos de 24 horas. `find . -type d -perm -0002` selecciona directorios con el bit de escritura para otros activado, independientemente de los demás bits.</mark>

#### 5.8.2. Texto, búsqueda y filtrado

| Comando | Función |
| --- | --- |
| <mark>`cat`</mark> | <mark>Concatena o muestra contenido.</mark> |
| <mark>`tac`</mark> | <mark>Muestra las líneas de cada archivo en orden inverso; no invierte los caracteres de cada línea.</mark> |
| <mark>`less` / `more`</mark> | <mark>Lectura paginada.</mark> |
| <mark>`head` / `tail`</mark> | <mark>Primeras o últimas líneas; `-n` indica número. tail `-f` sigue cambios.</mark> |
| <mark>`grep`</mark> | <mark>Busca patrones; `-i` ignora mayúsculas, `-n` numera, `-c` cuenta líneas coincidentes, `-r` recorre, `-E` expresiones regulares extendidas, `-F` cadenas fijas.</mark> |
| <mark>`wc`</mark> | <mark>Cuenta líneas (`-l`), palabras (`-w`) o bytes (`-c`).</mark> |
| <mark>`sort`</mark> | <mark>Ordena líneas; `-n` orden numérico, `-r` inverso.</mark> |
| <mark>`uniq`</mark> | <mark>Detecta o elimina líneas repetidas consecutivas; `-c` cuenta.</mark> |
| <mark>`cut`</mark> | <mark>Extrae campos o posiciones.</mark> |
| <mark>`tr`</mark> | <mark>Traduce o elimina caracteres.</mark> |
| <mark>`sed`</mark> | <mark>Editor de flujos; `sed 's/antiguo/nuevo/g'` sustituye coincidencias sin modificar el archivo original (salvo `-i`).</mark> |
| <mark>`awk`</mark> | <mark>Procesamiento de registros, campos y patrones.</mark> |
| <mark>`diff` / `cmp`</mark> | <mark>Compara archivos por líneas o bytes.</mark> |
| <mark>`tee`</mark> | <mark>Duplica entrada hacia salida y archivo; `-a` añade.</mark> |
| <mark>`xargs`</mark> | <mark>Construye argumentos a partir de entrada; -0 admite delimitador nulo.</mark> |
| `nl` | Numera líneas; `-ba` incluye líneas vacías. |
| `paste` / `join` | Combina columnas o registros por un campo común (join requiere orden adecuado). |
| `split` | Divide archivos por líneas o tamaño. |
| `iconv` | Convierte codificaciones de caracteres. |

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
| <mark>`id`</mark> | <mark>Identificadores y grupos de un usuario.</mark> |
| <mark>`whoami`</mark> | <mark>Nombre de la identidad efectiva.</mark> |
| <mark>`who` / `w`</mark> | <mark>Sesiones y actividad de usuarios.</mark> |
| <mark>`groups`</mark> | <mark>Grupos de pertenencia.</mark> |
| <mark>`passwd`</mark> | <mark>Cambia contraseña según autorización.</mark> |
| <mark>`useradd` / `usermod` / `userdel`</mark> | <mark>Crea, modifica o elimina cuentas locales.</mark> |
| <mark>`groupadd` / `groupmod` / `groupdel`</mark> | <mark>Administra grupos locales.</mark> |
| <mark>`chage`</mark> | <mark>Consulta y modifica caducidad de contraseñas en sistemas compatibles; `chage -l usuario` lista los datos de expiración.</mark> |
| `gpasswd -d usuario grupo` / `deluser usuario grupo` | Retira la pertenencia suplementaria a un grupo; la segunda forma corresponde a Debian y derivados. |
| <mark>`chmod`</mark> | <mark>Cambia permisos mediante modo simbólico u octal.</mark> |
| <mark>`chown` / `chgrp`</mark> | <mark>Cambia propietario o grupo autorizado.</mark> |
| <mark>`umask`</mark> | <mark>Consulta o cambia máscara de creación de la shell.</mark> |
| <mark>`getfacl` / `setfacl`</mark> | <mark>Consulta o configura ACL, si están disponibles.</mark> |
| <mark>`su`</mark> | <mark>Cambia identidad mediante autenticación según políticas.</mark> |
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

<mark>El primer `chmod` establece rw-r-----; el segundo añade ejecución al propietario y resulta rwxr----- (740).</mark> Añadir el bit de ejecución no transforma un archivo de texto ordinario en un programa válido. <mark>Los cambios de propietario suelen requerir privilegios; usermod `-aG` añade grupos suplementarios sin sustituir los anteriores, a diferencia de `-G` sin `-a`.</mark>

`setfacl -m u:ana:r-- ./practica/informe.txt` concede una entrada ACL de lectura a la usuaria ana, si existe y el ejecutor tiene autorización. `getfacl` muestra el resultado efectivo; `setfacl -x u:ana ./practica/informe.txt` retira esa entrada y `-b` elimina las entradas extendidas. La opción `chmod` `--reference` copia el modo de otro archivo en GNU `chmod`, no todas sus ACL. Los cambios recursivos con `chmod` o `chown` deben delimitarse cuidadosamente.

#### 5.8.4. Discos, espacio y montaje

| Comando | Función |
| --- | --- |
| <mark>`lsblk`</mark> | <mark>Enumera dispositivos de bloques; `-f` muestra información de sistemas de archivos.</mark> |
| <mark>`blkid`</mark> | <mark>Identifica tipos y UUID; información completa puede requerir privilegios.</mark> |
| <mark>`df`</mark> | <mark>Espacio disponible en sistemas montados; `-h` tamaños legibles, `-i` inodos.</mark> |
| <mark>`du`</mark> | <mark>Estima ocupación de archivos y directorios; `-sh` resume.</mark> |
| <mark>`findmnt`</mark> | <mark>Muestra sistemas de archivos montados.</mark> |
| <mark>`mount` / `umount`</mark> | <mark>Monta o desmonta; requiere autorización según configuración.</mark> |
| <mark>`fdisk` / `parted`</mark> | <mark>Consulta y administra tablas de particiones.</mark> |
| <mark>`mkfs.ext4` / `mkfs.xfs`</mark> | <mark>Crea sistemas de archivos; operación destructiva sobre el destino.</mark> |
| <mark>`fsck`</mark> | <mark>Invoca comprobadores específicos según el tipo.</mark> |
| <mark>`e2fsck`</mark> | <mark>Comprueba ext2, ext3 y ext4; normalmente fuera de montaje.</mark> |
| `tune2fs` | Consulta y ajusta parámetros de ext. |
| `xfs_repair` | Repara XFS, normalmente desmontado. |
| `btrfs filesystem` / `btrfs subvolume` | Consulta y administra sistemas Btrfs y subvolúmenes. |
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
| <mark>`tar`</mark> | <mark>Agrupa archivos; `-c` crea, `-t` lista, `-x` extrae, `-f` indica archivo.</mark> |
| <mark>`gzip` / `gunzip`</mark> | <mark>Comprime o descomprime flujos GZIP.</mark> |
| <mark>`bzip2` / `bunzip2`</mark> | <mark>Compresión BZIP2.</mark> |
| <mark>`xz` / `unxz`</mark> | <mark>Compresión XZ.</mark> |
| <mark>`zip` / `unzip`</mark> | <mark>Empaqueta o extrae ZIP.</mark> |
| <mark>`rsync`</mark> | <mark>Sincroniza archivos; `-a` modo archivo, `-n` simula, `-v` detalle.</mark> |
| <mark>`sha256sum`</mark> | <mark>Calcula o comprueba resúmenes SHA-256.</mark> |

```bash
tar -czf practica.tar.gz ./practica
tar -tzf practica.tar.gz
sha256sum practica.tar.gz
rsync -avn ./practica/ ./destino/
```

<mark>Las opciones tar `-z`, `-j` y `-J` seleccionan habitualmente GZIP, BZIP2 y XZ en GNU tar. El ejemplo `rsync` simula la copia; la barra final del origen indica copiar su contenido. `--delete` puede eliminar elementos del destino y requiere revisar el alcance.</mark>

#### 5.8.6. Procesos, memoria y rendimiento

<mark>`ps -ef` muestra procesos con formato completo</mark>; una tubería a <mark>`grep "$USER"` filtra las líneas que contienen el nombre del usuario, incluso coincidencias en otros campos</mark>. Para seleccionar procesos por identidad se utilizan <mark>`ps -u usuario` (usuario efectivo) o `ps -U usuario` (usuario real)</mark>.

| Comando | Función |
| --- | --- |
| <mark>`ps`</mark> | <mark>Lista procesos; `ps` aux muestra una vista amplia estilo BSD.</mark> |
| <mark>`top` / `htop`</mark> | <mark>Monitor interactivo de recursos; htop puede requerir instalación.</mark> |
| <mark>`pstree`</mark> | <mark>Árbol de procesos, si está disponible.</mark> |
| <mark>`pgrep` / `pkill`</mark> | <mark>Busca o señaliza procesos por criterios.</mark> |
| <mark>`kill`</mark> | <mark>Envía señales por PID; por defecto SIGTERM.</mark> |
| <mark>`killall`</mark> | <mark>Señaliza por nombre en Linux; su semántica difiere en algunos Unix.</mark> |
| <mark>`jobs`</mark> | <mark>Trabajos de la shell actual.</mark> |
| <mark>`bg` / `fg`</mark> | <mark>Continúa en segundo plano o trae al primer plano.</mark> |
| <mark>`nohup`</mark> | <mark>Ejecuta con tratamiento de SIGHUP; no envía automáticamente al fondo.</mark> |
| <mark>`nice` / `renice`</mark> | <mark>Ajusta prioridad nice en tareas compatibles.</mark> |
| <mark>`free`</mark> | <mark>Información de memoria y swap.</mark> |
| <mark>`vmstat`</mark> | <mark>Estadísticas de procesos, memoria, E/S y CPU.</mark> |
| `uptime` | Tiempo activo y carga media. |
| `lscpu` / `lsusb` / `lspci` | Información de CPU y dispositivos; según utilidades instaladas. |
| `lsof` | Lista archivos y recursos abiertos, si está disponible. |

| Señal habitual | Función |
| --- | --- |
| <mark>SIGHUP (1 en Linux)</mark> | <mark>Desconexión de terminal o recarga según programa.</mark> |
| <mark>SIGINT (2)</mark> | <mark>Interrupción; habitualmente Ctrl+C.</mark> |
| <mark>SIGTERM (15)</mark> | <mark>Solicita terminación controlada.</mark> |
| <mark>SIGKILL (9)</mark> | <mark>Terminación forzada; no puede capturarse ni ignorarse.</mark> |
| <mark>SIGSTOP</mark> | <mark>Detiene el proceso; no puede capturarse ni ignorarse.</mark> |
| <mark>SIGCONT</mark> | <mark>Continúa un proceso detenido.</mark> |

<mark>Los nombres de señales son preferibles a números cuando se busca portabilidad. En Linux, el valor nice habitual va de −20 a +19; valores menores favorecen la prioridad relativa de planificación normal. Reducir nice suele requerir privilegios.</mark>

**Estados de tareas en Linux**

Linux: `task_struct` por tarea, planifica entidades de ejecución incluidos hilos. `ps` y `/proc`: estados observables, no todos los indicadores internos.

| Código | Estado | Significado |
| --- | --- | --- |
| <mark>R</mark> | <mark>Running / Runnable</mark> | <mark>En ejecución o listo en la cola de ejecución.</mark> |
| <mark>S</mark> | <mark>Interruptible sleep</mark> | <mark>Espera que puede finalizar por un evento o una señal pertinente.</mark> |
| <mark>D</mark> | <mark>Uninterruptible sleep</mark> | <mark>Espera no interrumpible, frecuentemente de E/S.</mark> |
| <mark>T</mark> | <mark>Stopped</mark> | <mark>Detenido por control de trabajos o señal de parada.</mark> |
| <mark>t</mark> | <mark>Tracing stop</mark> | <mark>Detenido durante depuración o trazado.</mark> |
| <mark>Z</mark> | <mark>Zombie</mark> | <mark>Ha finalizado, pero su estado de salida aún no se ha recogido.</mark> |
| <mark>I</mark> | <mark>Idle</mark> | <mark>Hilo inactivo del núcleo.</mark> |
| <mark>X</mark> | <mark>Dead</mark> | <mark>Estado de terminación raramente observable.</mark> |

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

<mark>T y t: paradas distintas</mark>; <mark>I y X no son etapas ordinarias de tareas de usuario</mark>. Flecha discontinua: recogida automática. <mark>Zombi: terminado, conserva información de salida hasta `wait`/`waitpid` o recogida automática</mark>. <mark>Huérfano: pierde padre, adoptado por PID 1 o subreaper; puede seguir ejecutándose</mark>.

SIGKILL pendiente no garantiza terminación inmediata en espera no interrumpible.

```bash
ps -ef
free -h
uptime
vmstat 1 3
```

| Campo habitual | Interpretación |
| --- | --- |
| <mark>PID / PPID</mark> | <mark>Identificador de proceso y padre.</mark> |
| TID / LWP / NLWP | Identificador de hilo y número de hilos, según herramienta. |
| <mark>STAT</mark> | <mark>Estado y atributos del proceso.</mark> |
| <mark>VIRT / VSZ</mark> | <mark>Tamaño virtual.</mark> |
| <mark>RES / RSS</mark> | <mark>Memoria residente; puede incluir páginas compartidas.</mark> |
| <mark>SHR</mark> | <mark>Estimación de memoria compartida en top.</mark> |
| TIME / TIME+ | Tiempo acumulado de CPU. |

En `ps`, la columna STAT puede añadir indicadores al código principal. `ps -eo pid,ppid,stat,comm` muestra los estados de los procesos y `ps -eLo pid,tid,stat,comm` los de sus hilos. `watch` repite consultas, `time` mide su duración e `iostat` muestra estadísticas de CPU y E/S. `lsmod` lista módulos del núcleo, `modinfo` muestra sus datos, `modprobe` permite cargarlos o retirarlos y `sysctl` consulta o configura parámetros del núcleo.

#### 5.8.7. Servicios, registros y paquetes

| Comando | Función |
| --- | --- |
| <mark>`systemctl status`</mark> | <mark>Estado de una unidad systemd.</mark> |
| <mark>`systemctl list-units`</mark> | <mark>Unidades cargadas; `--type=service` filtra servicios.</mark> |
| <mark>`systemctl start` / `systemctl stop`</mark> | <mark>Inicia o detiene unidad.</mark> |
| <mark>`systemctl enable` / `systemctl disable`</mark> | <mark>Configura inicio según dependencias de instalación; no inicia o detiene por sí solo.</mark> |
| <mark>`systemctl restart` / `systemctl reload`</mark> | <mark>Reinicia o solicita recarga compatible.</mark> |
| <mark>`journalctl`</mark> | <mark>Consulta diario; `-u` filtra unidad, `-b` arranque actual.</mark> |
| <mark>`dmesg`</mark> | <mark>Mensajes del núcleo, sujeto a restricciones de acceso.</mark> |
| <mark>`crontab -l`</mark> | <mark>Lista tareas cron del usuario.</mark> |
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
| <mark>Debian / Ubuntu</mark> | <mark>apt update refresca índices, apt install instala, apt upgrade actualiza paquetes; `dpkg` `-l` lista y `dpkg` `-i` instala un paquete local.</mark> |
| <mark>Fedora / RHEL</mark> | <mark>`dnf` search, install, upgrade y remove; `rpm` `-qa` consulta paquetes instalados.</mark> |
| <mark>SUSE</mark> | <mark>`zypper` refresh, install, update y remove.</mark> |
| <mark>Arch</mark> | <mark>`pacman` `-S` instala, `-Q` consulta, `-Syu` sincroniza y actualiza el sistema.</mark> |
| <mark>Alpine Linux</mark> | <mark>`apk update`, `apk add`, `apk upgrade` y `apk del`.</mark> |

Las órdenes de instalación o actualización requieren autorización y repositorios configurados. Los gestores de alto nivel resuelven dependencias; `dpkg` y `rpm` operan sobre paquetes con un alcance diferente. No se mezclan comandos de distintas distribuciones como si fueran equivalentes ejecutables en todas.

<mark>Un `crontab` de usuario contiene cinco campos de tiempo y la orden: minuto, hora, día del mes, mes y día de la semana. El `crontab` del sistema añade un campo de usuario. Ejemplo de usuario:</mark>

```text
30 8 * * 1-5 /usr/bin/date
```

Ejecuta date a las 08:30 de lunes a viernes según la zona horaria del cron. Se admiten listas, rangos y pasos en implementaciones habituales. En cron de tipo Vixie, si ambos campos de día están restringidos, basta que coincida el día del mes o el de la semana. anacron facilita tareas periódicas omitidas mientras el equipo estaba apagado; los temporizadores systemd ofrecen otra alternativa.

| Gestor complementario | Función |
| --- | --- |
| <mark>`apt-cache policy` / `apt search`</mark> | <mark>Consulta paquetes y versiones disponibles.</mark> |
| <mark>`apt-get`</mark> | <mark>Interfaz tradicional adecuada para muchos scripts de gestión de paquetes.</mark> |
| <mark>`yum`</mark> | <mark>Gestor histórico RPM; en sistemas recientes puede remitir a DNF.</mark> |
| <mark>`snap` / `flatpak`</mark> | <mark>Distribución de aplicaciones mediante paquetes y entornos de aislamiento propios.</mark> |

Los comandos de impresión CUPS incluyen lp o lpr (envío), lpstat o lpq (estado) y cancel o lprm (cancelación de trabajos autorizados).

#### 5.8.8. Redes

| Comando | Función |
| --- | --- |
| <mark>`ip addr`</mark> | <mark>Direcciones e interfaces.</mark> |
| <mark>`ip link`</mark> | <mark>Estado y características de enlaces.</mark> |
| <mark>`ip route`</mark> | <mark>Tabla de encaminamiento.</mark> |
| <mark>`ip route get 192.0.2.10`</mark> | <mark>Consulta la decisión de encaminamiento del núcleo hacia el destino: interfaz (`dev`), siguiente salto (`via`) si procede y dirección origen (`src`). No envía una sonda.</mark> |
| <mark>`ip neigh`</mark> | <mark>Tabla de vecinos ARP/NDP.</mark> |
| <mark>`ss -tuln`</mark> | <mark>Sockets TCP/UDP en escucha, numéricos.</mark> |
| <mark>`ping`</mark> | <mark>Comprueba alcance cuando ICMP está permitido.</mark> |
| <mark>`traceroute` / `tracepath`</mark> | <mark>Traza ruta, si están disponibles.</mark> |
| <mark>`dig` / `host` / `nslookup`</mark> | <mark>Consultas DNS según herramienta instalada.</mark> |
| `getent hosts` | Resolución mediante fuentes NSS. |
| `curl` / `wget` | Clientes para transferencias, según protocolo. |
| `ssh` | Sesión remota segura. |
| `scp` / `sftp` | Transferencia de archivos sobre mecanismos SSH compatibles. |
| `hostname` / `hostnamectl` | Consulta nombre o gestiona propiedades en entornos compatibles. |

En OpenSSH, `scp informe.txt alumno@servidor.example:/home/alumno/` copia un archivo local a un destino remoto con permisos adecuados. `-r` copia directorios recursivamente. Desde OpenSSH 9.0, `scp` utiliza SFTP por defecto.

ifconfig, route, arp y netstat son herramientas tradicionales de net-tools; en Linux moderno se prefieren ip y ss. `netstat -nr` presenta la tabla de encaminamiento con direcciones numéricas (`-n`) y rutas (`-r`). En los sistemas Linux que utilizan ifupdown o scripts de red históricos compatibles, `ifdown eth0` desactiva la interfaz y `ifup eth0` la activa; no son los comandos universales de NetworkManager. `iw dev wlan0 info` consulta información de la interfaz inalámbrica y `iw dev wlan0 link` consulta su estado de asociación. La configuración de red depende de distribución y gestor utilizado.

Netfilter es la infraestructura de filtrado de paquetes del núcleo Linux. `iptables` y `nft` administran reglas de filtrado; el segundo es la herramienta de nftables.

#### 5.8.9. Variables, redirecciones y scripts Bash

| Elemento | Uso |
| --- | --- |
| <mark>`HOME, PATH, USER, SHELL, PWD`</mark> | <mark>Variables habituales del entorno o shell.</mark> |
| <mark>`export`</mark> | <mark>Exporta una variable al entorno de procesos hijos.</mark> |
| <mark>`echo` / `printf`</mark> | <mark>Escribe texto; printf permite formato explícito.</mark> |
| <mark>`alias`</mark> | <mark>Define una abreviatura de comando en la shell.</mark> |
| <mark>`history`</mark> | <mark>Historial de órdenes en shells compatibles.</mark> |
| <mark>`source` / `.`</mark> | <mark>Ejecuta un archivo en la shell actual; source es propio de shells como Bash.</mark> |
| <mark>`>` / `>>`</mark> | <mark>Redirige salida sobrescribiendo o añadiendo.</mark> |
| <mark>`<`</mark> | <mark>Redirige entrada desde un archivo.</mark> |
| <mark>2> / 2>&1</mark> | <mark>Redirige error o lo dirige al destino actual de salida estándar.</mark> |
| <mark>Pipe</mark> | <mark>Conecta salida estándar con entrada de otra orden.</mark> |
| <mark>`&&` / `\|\|`</mark> | <mark>Ejecuta la siguiente orden si la anterior tiene éxito o falla, respectivamente.</mark> |
| <mark>`&`</mark> | <mark>Ejecuta una lista de órdenes de forma asíncrona.</mark> |
| <mark>`$?`</mark> | <mark>Código de salida de la última orden o pipeline.</mark> |
| <mark>`$0, $1, $#, $@`</mark> | <mark>Nombre, primer argumento, número de argumentos y argumentos del script.</mark> |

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
| <mark>Listar</mark> | <mark>`dir`</mark> | <mark>`ls`</mark> |
| <mark>Directorio actual</mark> | <mark>`cd`</mark> | <mark>`pwd`</mark> |
| <mark>Cambiar directorio</mark> | <mark>`cd`</mark> | <mark>`cd`</mark> |
| <mark>Crear carpeta</mark> | <mark>`mkdir`</mark> | <mark>`mkdir`</mark> |
| <mark>Copiar</mark> | <mark>`copy` / `robocopy`</mark> | <mark>`cp` / `rsync`</mark> |
| <mark>Mover</mark> | <mark>`move`</mark> | <mark>`mv`</mark> |
| <mark>Eliminar archivo</mark> | <mark>`del`</mark> | <mark>`rm`</mark> |
| <mark>Mostrar contenido</mark> | <mark>`type`</mark> | <mark>`cat`</mark> |
| <mark>Buscar texto</mark> | <mark>`findstr`</mark> | <mark>`grep`</mark> |
| <mark>Buscar ejecutable</mark> | <mark>`where`</mark> | <mark>`command -v`</mark> |
| <mark>Listar procesos</mark> | <mark>`tasklist`</mark> | <mark>`ps`</mark> |
| <mark>Terminar proceso</mark> | <mark>`taskkill`</mark> | <mark>`kill`</mark> |
| Servicios | `sc` | `systemctl` (systemd) |
| Permisos | `icacls` | `chmod` / `getfacl` |
| Información IP | `ipconfig` | `ip addr` |
| Conexiones | `netstat` | `ss` |
| Rutas | `route print` | `ip route` |
| Comprobar volumen | `chkdsk` | `fsck` específico |
| Información del equipo | `systeminfo` | `uname` y `/etc/os-release` |

<mark>La tabla establece equivalencias funcionales, no sintácticas ni exactas. PowerShell dispone de cmdlets propios y algunos alias coincidentes con comandos Unix, pero no reproduce necesariamente sus opciones.</mark>

| Aspecto | Windows | Unix/Linux |
| --- | --- | --- |
| <mark>Núcleo</mark> | <mark>Windows NT, híbrido.</mark> | <mark>Linux monolítico modular; otros Unix tienen diseños propios.</mark> |
| <mark>Estados de ejecución</mark> | <mark>Ready y Running separados; estados de hilo adicionales.</mark> | <mark>R agrupa ejecutable y en ejecución; S y D distinguen esperas; Z identifica zombis.</mark> |
| <mark>Sistemas habituales</mark> | <mark>NTFS, FAT32, exFAT, ReFS.</mark> | <mark>ext4, XFS, Btrfs, entre otros.</mark> |
| <mark>Configuración</mark> | <mark>Registro y archivos de configuración.</mark> | <mark>Archivos, bases de datos y servicios de configuración.</mark> |
| <mark>Seguridad</mark> | <mark>SID, token, DACL, privilegios, UAC.</mark> | <mark>UID/GID, modos, ACL, capacidades y MAC.</mark> |
| <mark>Automatización</mark> | <mark>CMD, PowerShell y API.</mark> | <mark>Shells, scripts y herramientas de sistema.</mark> |
| <mark>Gestión de servicios</mark> | <mark>SCM.</mark> | <mark>systemd u otros sistemas de inicio.</mark> |

## 7. Sistemas operativos para dispositivos móviles

### 7.1. Características

<mark>SO móviles: pantallas táctiles, sensores, radio, autonomía, flash, ciclos de vida adaptados. Permisos, aislamiento, firma de código, servicios en segundo plano y distribución de aplicaciones.</mark>

| Aspecto | Particularidad |
| --- | --- |
| Energía | Suspensión, gestión de actividad y restricciones de segundo plano. |
| Comunicaciones | Redes móviles, Wi-Fi, Bluetooth y servicios de localización. |
| Seguridad | Aislamiento, permisos, arranque verificado y cifrado según dispositivo. |
| Interfaz | Entrada táctil, accesibilidad y adaptación de orientación. |
| Actualización | Distribución de componentes y sistema según fabricante y plataforma. |

### 7.2. Android

<mark>Android: núcleo Linux adaptado. AOSP (Android Open Source Project): base abierta; servicios comerciales de Google y otros componentes pueden ser propietarios.</mark> Personalizaciones: MIUI/HyperOS (Xiaomi), One UI (Samsung), OriginOS (vivo). PenPoint OS: SO independiente para dispositivos con lápiz; MeeGo: plataforma Linux móvil histórica. Android 4.1–4.3: Jelly Bean. Kotlin: lenguaje.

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
| <mark>ART</mark> | <mark>Android Runtime; ejecuta código DEX mediante técnicas de compilación e interpretación.</mark> |
| <mark>Framework</mark> | <mark>API y servicios de aplicaciones.</mark> |
| <mark>Binder</mark> | <mark>Mecanismo de comunicación entre procesos de Android.</mark> |
| <mark>HAL</mark> | <mark>Abstracción de componentes de hardware.</mark> |
| <mark>Núcleo Linux</mark> | <mark>Procesos, memoria, red, dispositivos y protección.</mark> |

El framework Wi-Fi dispone de tres interfaces HAL: <mark>HAL de proveedor (Vendor), HAL de Supplicant (conexión como cliente) y HAL de Hostapd (modo punto de acceso)</mark>. Desde Android 14, las tres están disponibles como paquetes AIDL (Android Interface Definition Language) estables.

<mark>Dalvik: entorno histórico anterior a ART. Android asigna por defecto un identificador de usuario Linux (UID) a cada aplicación para aislar sus recursos.</mark> SELinux añade controles obligatorios. Los permisos peligrosos pueden requerir autorización del usuario según la versión y la API. APK es un paquete instalable. AAB es un formato de publicación para generar APK.

<mark>Android clasifica los procesos según su importancia para el usuario. Protege los procesos de primer plano y puede finalizar los procesos que mantiene en caché para liberar memoria cuando la necesitan aplicaciones activas.</mark>

| Ubicación conceptual | Función |
| --- | --- |
| `/system` | Componentes del sistema Android. |
| `/vendor` | Componentes específicos del proveedor. |
| `/data` | Datos de usuarios y aplicaciones. |
| `/storage/emulated/0` | Vista habitual de almacenamiento compartido del usuario principal. |

Android puede usar ext4 y F2FS según el dispositivo. El cifrado basado en archivos (FBE) permite proteger datos con claves distintas, algunas disponibles solo tras el desbloqueo.

<mark>ADB (Android Debug Bridge) permite desarrollar y diagnosticar aplicaciones en dispositivos autorizados</mark>. <mark>`adb devices` lista dispositivos, `adb shell` abre una shell remota y `adb install` instala un APK</mark>. <mark>`adb push` copia del ordenador al dispositivo y `adb pull` del dispositivo al ordenador</mark>.

| Componente de un APK | Finalidad |
| --- | --- |
| <mark>AndroidManifest.xml</mark> | <mark>Declara componentes, permisos y requisitos.</mark> |
| <mark>classes.dex</mark> | <mark>Código DEX de la aplicación.</mark> |
| <mark>res/ y resources.arsc</mark> | <mark>Recursos y tabla compilada de recursos.</mark> |
| <mark>assets/</mark> | <mark>Archivos incluidos para acceso por la aplicación.</mark> |
| <mark>lib/</mark> | <mark>Bibliotecas nativas, si la aplicación las incluye.</mark> |

Android SDK reúne las herramientas de desarrollo. Android Studio es el IDE habitual y Kotlin y Java son lenguajes de desarrollo. Jetpack Compose se utiliza para interfaces declarativas y SQLite para bases de datos embebidas.

NDK (Native Development Kit) complementa al SDK con herramientas para desarrollar componentes nativos en C y C++. JNI (Java Native Interface) permite llamar a ese código desde Java o Kotlin.

### 7.3. iOS y iPadOS

<mark>iOS/iPadOS: Darwin y núcleo híbrido XNU (Mach, BSD, I/O Kit), frameworks propios, aislamiento, firma de código y permisos.</mark>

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

APFS: CoW de metadatos e instantáneas. Los volúmenes de un contenedor APFS comparten el espacio disponible, sujeto a las reservas y cuotas que se configuren. La protección de datos utiliza claves, clases de protección y mecanismos hardware. Las aplicaciones tienen acceso restringido a la jerarquía de archivos.

<mark>iOS y iPadOS pueden avisar a las aplicaciones de que hay poca memoria para que liberen recursos. Si la presión de memoria persiste, el sistema puede terminar una aplicación para recuperar memoria e identificarlo en un informe jetsam.</mark>

UIKit/SwiftUI (declarativo): interfaces; Foundation: tipos y servicios básicos; Xcode: IDE y simulación; Swift/Objective-C: lenguajes. Multiplataforma: React Native, Flutter (Dart), .NET MAUI, híbridas WebView. Históricas: Xamarin, PhoneGap. PWA: web con posible instalación y uso sin conexión según navegador/aplicación.

### 7.4. Otras plataformas y administración móvil

| Plataforma | Características |
| --- | --- |
| HarmonyOS | Familia de sistemas de Huawei cuya arquitectura y compatibilidad dependen de la generación y edición. |
| Windows Phone / Windows 10 Mobile | Plataformas históricas de Microsoft, ya fuera del desarrollo ordinario. |

<mark>MDM (Mobile Device Management): dispositivos/políticas; MAM (Mobile Application Management): aplicaciones/datos; MIM: información móvil; EMM: gestión empresarial integrada; UEM: distintas clases de terminales.</mark>

| Modelo | Propiedad y uso |
| --- | --- |
| <mark>BYOD</mark> | <mark>Dispositivo personal admitido por la organización.</mark> |
| <mark>CYOD</mark> | <mark>Elección entre dispositivos aprobados.</mark> |
| <mark>COPE</mark> | <mark>Dispositivo corporativo con uso personal permitido.</mark> |
| <mark>COBO</mark> | <mark>Dispositivo corporativo destinado solo al trabajo.</mark> |

La administración debe distinguir datos personales y corporativos y respetar los controles aplicables. Microsoft Intune y Samsung Knox son ejemplos de plataformas o familias de soluciones de gestión móvil. Symbian, BlackBerry OS y Firefox OS son referencias históricas; Sailfish OS y KaiOS son otras plataformas móviles.

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [Microsoft Learn — Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/processes-and-threads).
- [Microsoft Learn — Creación de procesos](https://learn.microsoft.com/en-us/windows/win32/procthread/creating-processes).
- [Microsoft Learn — Objetos de sincronización de Win32](https://learn.microsoft.com/en-us/windows/desktop/Sync/synchronization-objects).
- [Microsoft Learn — Archivo de paginación](https://learn.microsoft.com/en-us/windows/client-management/introduction-page-file).
- [Microsoft Learn — Win32_Thread](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-thread).
- [Microsoft Learn — ETW CSwitch](https://learn.microsoft.com/en-us/windows/win32/etw/cswitch).
- [Linux Kernel — The /proc Filesystem](https://docs.kernel.org/filesystems/proc.html).
- [Linux manual — ps(1), códigos de estado](https://man7.org/linux/man-pages/man1/ps.1.html).

- [The Open Group — POSIX, especificación de interfaces](https://pubs.opengroup.org/onlinepubs/9799919799/).
- [The Open Group — UNIX](https://www.opengroup.org/membership/forums/platform/unix).
- [Microsoft Learn — Windows kernel-mode architecture](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/windows-kernel-mode-architecture).
- [Microsoft Learn — Capa ejecutiva en modo núcleo de Windows](https://learn.microsoft.com/es-es/windows-hardware/drivers/kernel/windows-kernel-mode-executive-support-library).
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
- [Linux Kernel — Conceptos de gestión de memoria](https://docs.kernel.org/admin-guide/mm/concepts.html).
- [Btrfs — Documentación](https://btrfs.readthedocs.io/).
- [OpenZFS — Documentación](https://openzfs.github.io/openzfs-docs/).
- [GNU — Coreutils manual](https://www.gnu.org/software/coreutils/manual/coreutils.html).
- [GNU — Bash manual](https://www.gnu.org/software/bash/manual/bash.html).
- [GNU — Tar manual](https://www.gnu.org/software/tar/manual/).
- [systemd — Manuales](https://www.freedesktop.org/software/systemd/man/latest/).
- [Debian — Reference](https://www.debian.org/doc/manuals/debian-reference/).
- [Red Hat — Documentation](https://docs.redhat.com/).
- [Android Developers — Arquitectura de la plataforma](https://developer.android.com/guide/platform).
- [Android Developers — Procesos y ciclo de vida de aplicaciones](https://developer.android.com/guide/components/activities/process-lifecycle).
- [Android Open Source Project — Security](https://source.android.com/docs/security).
- [Android Open Source Project — File-based encryption](https://source.android.com/docs/security/features/encryption/file-based).
- [Apple — Platform Security](https://support.apple.com/guide/security/welcome/web).
- [Apple — Uso de memoria en Monitor de Actividad](https://support.apple.com/es-es/guide/activity-monitor/-actmntr1004/mac).
- [Apple Developer — Presión de memoria e informes jetsam](https://developer.apple.com/documentation/xcode/identifying-high-memory-use-with-jetsam-event-reports).
- [Apple — File system formats](https://support.apple.com/guide/disk-utility/file-system-formats-dsku19ed921c/mac).
- [Microsoft Learn — Comparación de WSL 1 y WSL 2](https://learn.microsoft.com/en-us/windows/wsl/compare-versions/).
- [Linux manual — execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html).
- [Linux manual — fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html).
- [Linux manual — wait(2) y waitpid(2)](https://man7.org/linux/man-pages/man2/wait.2.html).
- [Linux manual — umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html).
- [Microsoft Learn — Características retiradas de Windows](https://learn.microsoft.com/en-us/windows/whats-new/removed-features).
- [Microsoft Learn — WinGet](https://learn.microsoft.com/en-us/windows/package-manager/winget/).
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
- [NYU: sustitución de páginas y NFU](https://cs.nyu.edu/~gottlieb/courses/2000s/2007-08-spring/os/lectures/lecture-08.html).
- [Android Open Source Project — Interfaces HAL de Wi-Fi](https://source.android.com/docs/core/connect/wifi-hal).
