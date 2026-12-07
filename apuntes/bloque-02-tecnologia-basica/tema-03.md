# Tema 3. Tipos abstractos y estructuras de datos. Organizaciones de ficheros. Algoritmos. Formatos de información y ficheros.

**Bloque II. Tecnología básica**

## 1. Tipos abstractos y estructuras de datos

### 1.1. Concepto de tipo de dato y abstracción

Un <u>tipo de dato</u> define qué valores se pueden manejar y qué operaciones se pueden aplicar. Los tipos pueden ser elementales, como enteros y booleanos, o compuestos, cuando agrupan varios valores. La representación concreta depende del lenguaje y del entorno.

Un <u>tipo abstracto de datos</u> (TAD, Abstract Data Type o ADT) define valores, operaciones y comportamiento, sin imponer la representación. La estructura de datos concreta su implementación.

| Concepto | Ejemplo |
| --- | --- |
| Tipo abstracto | Pila: insertar, consultar y extraer por la cima. |
| Implementación | Pila mediante vector o lista enlazada. |
| Algoritmo | Secuencia de operaciones para insertar o extraer un elemento. |

El comportamiento de una pila no cambia si se implementa con un vector o con una lista enlazada: sale primero el último elemento introducido. Lo que puede cambiar es el coste de sus operaciones y la memoria que utiliza.

| TAD | Implementaciones habituales |
| --- | --- |
| Lista o secuencia | Vector dinámico, lista enlazada. |
| Pila, cola y bicola | Vector, lista enlazada. |
| Cola de prioridad | Montículo, árbol equilibrado. |
| Conjunto y multiconjunto | Tabla hash, árbol equilibrado. |
| Diccionario o mapa | Tabla hash, árbol de búsqueda. |
| Grafo | Matriz o listas de adyacencia. |

### 1.2. Clasificación de los tipos y estructuras

| Criterio | Clases |
| --- | --- |
| Composición | Simples o compuestos. |
| Organización lógica | Lineales y no lineales. |
| Capacidad | Fija o ampliable durante la ejecución. |
| Representación | Contigua, enlazada o combinada. |
| Persistencia | En memoria o persistentes en almacenamiento. |

Lineales: secuencias; no lineales: jerarquías o redes. Un vector dinámico puede ocupar memoria contigua.

Lineales: vectores, listas, pilas y colas; no lineales: árboles y grafos.

### 1.3. Vectores, matrices y registros

Un <u>vector</u> (array unidimensional) contiene elementos indexados, normalmente homogéneos. Si es contiguo y de elementos de tamaño fijo: dirección de i = base + (i − índice inicial) × tamaño del elemento.

| Índice | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Valor | 12 | 7 | 25 | 9 |

Ejemplo: base 1000, índice inicial 0 y elementos de 4 B; índice 2 → dirección 1008. Acceso por índice: O(1); búsqueda sin ordenar: O(n) en el peor caso.

Matriz: array de filas y columnas. Para m filas, n columnas, índices desde cero y elementos de tamaño s, sin relleno:

| Organización contigua | Dirección |
| --- | --- |
| Por filas | base + (i × n + j) × s |
| Por columnas | base + (j × m + i) × s |

| Matriz 2 × 3 | Columna 0 | Columna 1 | Columna 2 |
| --- | --- | --- | --- |
| Fila 0 | 2 | 4 | 6 |
| Fila 1 | 8 | 10 | 12 |

Por filas: 2, 4, 6, 8, 10, 12; por columnas: 2, 8, 4, 10, 6, 12.

Registro: campos con nombre, potencialmente heterogéneos (identificador entero, nombre de cadena, estado booleano). El relleno de alineación puede impedir su portabilidad.

| Estructura | Acceso | Característica |
| --- | --- | --- |
| Vector | Índice. | Elementos homogéneos. |
| Matriz | Varios índices. | Organización multidimensional. |
| Registro | Nombre de campo. | Campos potencialmente heterogéneos. |
| Vector de registros | Índice y campo. | Colección de entidades con igual estructura. |

Vector dinámico: reasignación al agotar capacidad. Con crecimiento geométrico, añadir al final cuesta O(1) amortizado; ampliar, O(n). Insertar en medio requiere desplazamientos.

### 1.4. Listas enlazadas

Una <u>lista</u> es una secuencia modificable según su interfaz. Cada nodo de una lista enlazada contiene datos y referencias a otros nodos.

![Lista enlazada con cabeza, campos de datos y referencias al siguiente nodo, terminada en null.](../../recursos/imagenes/lista-enlazada-nodos.svg)

| Operación | Función |
| --- | --- |
| `head` | Consultar el primer elemento. |
| `tail` | Obtener la lista restante, sin modificar necesariamente la original. |
| `isEmpty` | Comprobar si está vacía. |
| Inserción y eliminación | Modificar la secuencia en las posiciones admitidas. |

[12, 7, 25]: `head` → 12; `tail` → [7, 25]; `head(tail(tail(lista)))` → 25. Comportamiento en vacío según contrato; coste de acceso posicional (p. ej., `List` de Java) según implementación.

| Variante | Organización |
| --- | --- |
| Simple | Cada nodo contiene una referencia al siguiente. |
| Doble | Referencias al anterior y al siguiente. |
| Circular simple | El último nodo apunta al primero. |
| Circular doble | Enlaces en ambos sentidos y cierre circular. |

**Lista doblemente enlazada**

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
flowchart LR
    B["12"] --> A["Nulo"]
    B <-->|anterior y siguiente| C["7"]
    C <-->|anterior y siguiente| D["25"]
    D --> E["Nulo"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class B principal;
    class C,D categoria;
    class A,E detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

**Lista circular**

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
flowchart LR
    A["Cabeza: 12"] --> B["7"]
    B --> C["25"]
    C --> A
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Operación | Vector dinámico | Lista simple |
| --- | --- | --- |
| Acceso por índice | O(1). | O(n). |
| Búsqueda sin ordenar | O(n). | O(n). |
| Insertar al principio | O(n). | O(1). |
| Insertar al final | O(1) amortizado. | O(1) con referencia al último. |
| Eliminar tras nodo conocido | O(n) por desplazamiento. | O(1). |

Costes sin búsqueda previa, que puede ser O(n). Lista doble: eliminar nodo conocido O(1); lista simple: eliminar último exige generalmente buscar predecesor.

Lista simple: insertar X entre A y B: primero `X.siguiente = B`, después `A.siguiente = X`. Eliminar B: `A.siguiente = B.siguiente`. Actualizar extremos; liberar memoria solo si el nodo ya no se usa.

### 1.5. Pilas

Una <u>pila</u> es LIFO (Last In, First Out): último en entrar, primero en salir.

| Operación | Función |
| --- | --- |
| `push` | Insertar en la cima. |
| `pop` | Extraer y devolver la cima. |
| `peek` / `top` | Consultar la cima sin extraer. |
| `isEmpty` | Comprobar si la pila está vacía. |

10, 20, 30 → 30, 20, 10. Underflow: extracción en vacío, según contrato. Overflow: desbordamiento de capacidad fija.

Usos: llamadas a funciones (retornos y variables locales), evaluación de expresiones, retroceso, deshacer y DFS.

### 1.6. Colas y colas de prioridad

Una <u>cola</u> ordinaria es FIFO (First In, First Out): inserción por el final y extracción por el frente.

![Comparación espacial de una pila LIFO y una cola FIFO con los mismos tres elementos; salen C y A respectivamente.](../../recursos/imagenes/pila-cola-lifo-fifo.svg)

10, 20, 30 → extracción 10, 20, 30.

| Operación | Función |
| --- | --- |
| `enqueue` | Insertar por el final. |
| `dequeue` | Extraer por el frente. |
| `front` / `peek` | Consultar el frente. |
| `isEmpty` | Comprobar si está vacía. |

Implementación: lista con frente y final o vector circular. Inserción/extracción O(1) sin ampliación.

| Variante | Características |
| --- | --- |
| Cola circular | Reutiliza las posiciones libres del vector al alcanzar el extremo. |
| Deque (double-ended queue) o bicola | Admite inserción y extracción por ambos extremos. |
| Bicola de entrada restringida | Inserción por un extremo; extracción por ambos. |
| Bicola de salida restringida | Inserción por ambos extremos; extracción por uno. |
| Cola de prioridad | Extrae según prioridad, no necesariamente según orden de llegada. |

Cola de prioridad: heap (1.8); empates FIFO si se conserva el orden de llegada. Usos: planificación, impresión y BFS.

#### 1.6.1. Cola circular

Capacidad 5: escritura = próxima posición libre; lectura = frente. Avance módulo 5; contador para distinguir lleno/vacío.

| Operación | Lectura | Escritura | Elementos |
| --- | ---: | ---: | ---: |
| Cola vacía | 0 | 0 | 0 |
| Insertar 10, 20, 30 y 40 | 0 | 4 | 4 |
| Extraer 10 y 20 | 2 | 4 | 2 |
| Insertar 50 | 2 | 0 | 3 |
| Insertar 60 | 2 | 1 | 4 |

Vector final: [60, libre, 30, 40, 50]; orden lógico: 30, 40, 50, 60. El módulo evita desplazamientos.

### 1.7. Árboles

Un <u>árbol</u> enraizado es una jerarquía con un único padre por nodo no raíz y un único camino desde la raíz.

| Término | Significado |
| --- | --- |
| Raíz | Nodo sin padre. |
| Hoja | Nodo sin hijos. |
| Nodo interno | Nodo con al menos un hijo. |
| Grado de un nodo | Número de hijos en un árbol enraizado. |
| Profundidad | Número de aristas desde la raíz al nodo. |
| Altura | Longitud del camino más largo hasta una hoja, medida en aristas. |
| Subárbol | Nodo y sus descendientes. |
| Orden o aridad máxima | Máximo número de hijos permitido por la clase de árbol. |
| Grado del árbol | Máximo grado real de sus nodos. |
| Tamaño o peso | Número total de nodos, en esta acepción. |
| Nivel | Profundidad del nodo si se numera desde cero. |

Hoja: altura 0; raíz: profundidad 0. Árbol no vacío: n nodos, n − 1 aristas.

#### 1.7.1. Árboles binarios y recorridos

Árbol binario: hasta dos hijos. Árbol binario de búsqueda (ABB, Binary Search Tree o BST): menores a la izquierda, mayores a la derecha; política para duplicados.

**Árbol binario de búsqueda**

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
    A["8"] --- B["4"]
    A --- C["12"]
    B --- D["2"]
    B --- E["6"]
    C --- F["10"]
    C --- G["14"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E,F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Clase | Propiedad |
| --- | --- |
| Estricto o lleno (full) | Cada nodo tiene cero o dos hijos. |
| Completo (complete) | Todos los niveles salvo el último están llenos; el último se ocupa de izquierda a derecha. |
| Perfecto | Todos los nodos internos tienen dos hijos y todas las hojas están a igual profundidad. |
| Degenerado | Los nodos internos tienen un único hijo, formando una cadena. |

Binario perfecto de altura h: 2^(h+1) − 1 nodos (máximo) y 2^h hojas.

| Recorrido | Orden | Resultado del árbol anterior |
| --- | --- | --- |
| Preorden (RID) | Raíz, izquierda, derecha. | 8, 4, 2, 6, 12, 10, 14 |
| Inorden (IRD) | Izquierda, raíz, derecha. | 2, 4, 6, 8, 10, 12, 14 |
| Postorden (IDR) | Izquierda, derecha, raíz. | 2, 6, 4, 10, 14, 12, 8 |
| Por niveles | Anchura, de arriba abajo. | 8, 4, 12, 2, 6, 10, 14 |

Inorden de ABB: claves ordenadas. Preorden/inorden/postorden: profundidad; niveles: anchura con cola.

Búsqueda, inserción y eliminación en ABB: O(h); equilibrado O(log n), degenerado O(n). Eliminar nodo con dos hijos: copiar la clave del sucesor inorden (mínimo del subárbol derecho) o predecesor (máximo del izquierdo) y eliminar el nodo cuya clave se copió.

Reconstrucción con claves distintas: inorden + preorden o postorden. Raíz: primero en preorden, último en postorden; divide el inorden en subárboles. Repetir recursivamente. Solo preorden + postorden no basta en general.

Ejemplo: raíz 8; inorden separa [2, 4, 6] y [10, 12, 14]; raíces respectivas 4 y 12.

#### 1.7.2. Árboles binarios equilibrados

AVL (Adelson-Velsky y Landis): ABB con factor de equilibrio FE = altura izquierda − altura derecha ∈ {−1, 0, +1} en cada nodo; altura del árbol vacío = −1. Las rotaciones restauran el equilibrio tras inserciones o eliminaciones.

| Desequilibrio | Corrección |
| --- | --- |
| Izquierda–izquierda | Rotación simple a la derecha. |
| Derecha–derecha | Rotación simple a la izquierda. |
| Izquierda–derecha | Rotación izquierda del hijo y derecha del nodo. |
| Derecha–izquierda | Rotación derecha del hijo e izquierda del nodo. |

Insertar 30, 10, 20 → desequilibrio izquierda–derecha: rotación izquierda de 10 y derecha de 30.

**Rotación doble izquierda–derecha en AVL**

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
    A["Antes: 30"] --- B["10"]
    B --- C["20"]
    A -.->|rotación izquierda de 10| D["Intermedio: 30"]
    D --- E["20"]
    E --- F["10"]
    D -.->|rotación derecha de 30| G["Después: 20"]
    G --- H["10"]
    G --- I["30"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A,G principal;
    class B,D,E categoria;
    class C,F,H,I detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Las rotaciones modifican enlaces y conservan el inorden 10, 20, 30.

Rojo-negro: altura O(log n), no necesariamente AVL. Cada nodo rojo o negro; raíz y hojas NIL negras; hijos de nodos rojos negros; igual número de nodos negros en todos los caminos desde un nodo a sus hojas NIL. Equilibrio por rotaciones y recoloreo.

| Árbol | Características |
| --- | --- |
| AVL | Equilibrio estricto por alturas. |
| Rojo-negro | Equilibrio mediante invariantes de color. |
| AA | Variante de árbol equilibrado relacionado con los rojo-negro. |
| Splay | Reorganiza mediante rotaciones al acceder; coste amortizado logarítmico, no necesariamente por operación. |
| Fibonacci | Familia de árboles AVL con número mínimo de nodos para una altura dada. |

![Dos casos de desequilibrio AVL de tres nodos y sus rotaciones simples: derecha para izquierda-izquierda e izquierda para derecha-derecha.](../../recursos/imagenes/avl-rotaciones-simples.svg)

#### 1.7.3. Árboles multivía y de prefijos

| Árbol | Características |
| --- | --- |
| B | Búsqueda multivía equilibrada; adecuado para acceso por bloques. |
| B+ | Claves de separación en nodos internos; datos o referencias en hojas enlazadas. |
| B* | Redistribuye entradas entre vecinos para aumentar la ocupación, típicamente dos tercios en nodos no raíz. |
| Trie | Organiza claves por prefijos, frecuentemente cadenas; no es necesariamente equilibrado. |

Árbol B de orden m (máximo de hijos): hasta m − 1 claves; excepto raíz, mínimo ⌈m/2⌉ − 1 claves y ⌈m/2⌉ hijos si interno. El convenio de orden puede variar. B/B+: hojas a igual profundidad; 2-3: orden 3; 2-3-4: orden 4 (2–4 hijos, 1–3 claves en nodos internos ordinarios). Varias claves por nodo reducen altura y lecturas; B+ facilita intervalos.

**Índice B+: claves internas y hojas enlazadas**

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
    A["Separadores: 20 y 40"] --> B["Hoja: 5, 10, 15"]
    A --> C["Hoja: 20, 25, 30"]
    A --> D["Hoja: 40, 45, 50"]
    B -.->|siguiente| C
    C -.->|siguiente| D
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D categoria;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Separadores: menos de 20, de 20 a 39 (claves enteras) y desde 40; no determinan el orden del B+.

### 1.8. Montículos y colas de prioridad

Montículo binario (heap): árbol binario completo; min-heap, padre ≤ hijos; max-heap, padre ≥ hijos. No ordena entre subárboles como un ABB.

**Montículo mínimo binario**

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
    A["2"] --- B["5"]
    A --- C["3"]
    B --- D["9"]
    B --- E["8"]
    C --- F["7"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D,E,F detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Índices desde cero: hijos 2i+1 y 2i+2 si existen; padre ⌊(i−1)/2⌋ para i > 0.

Raíz (mínimo/máximo) O(1); insertar o extraer extremo O(log n); construir de abajo arriba O(n). Una clave arbitraria no tiene garantía de búsqueda logarítmica.

Insertar 1: añadir al final y ascender mientras sea menor que su padre.

| Operación | Vector del montículo |
| --- | --- |
| Inicial | [2, 5, 3, 9, 8, 7] |
| Añadir 1 | [2, 5, 3, 9, 8, 7, 1] |
| Intercambiar con 3 | [2, 5, 1, 9, 8, 7, 3] |
| Intercambiar con 2 | [1, 5, 2, 9, 8, 7, 3] |

Extraer 1: mover último (3) a raíz, eliminar última posición e intercambiar con hijo menor (2); vector inicial recuperado. Construcción por inserciones: O(n log n).

### 1.9. Grafos

Un <u>grafo</u> G = (V, E) consta de vértices y aristas; puede ser dirigido o no dirigido, y ponderado (con pesos) o no ponderado.

**Grafo no dirigido ponderado**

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
flowchart LR
    A["A"] ---|2| B["B"]
    A ---|5| C["C"]
    B ---|1| C
    C ---|3| D["D"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C categoria;
    class D detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

| Término | Significado |
| --- | --- |
| Camino | Secuencia de vértices unidos por aristas. |
| Ciclo | Camino cerrado sin repetición de otros vértices, en su sentido habitual. |
| Grado | Número de incidencias de aristas en un vértice; un lazo no dirigido cuenta dos. |
| Grado de entrada/salida | Aristas entrantes/salientes en grafos dirigidos. |
| Conexo | Existe camino entre cualquier par de vértices de un grafo no dirigido. |
| Fuertemente conexo | En un grafo dirigido, hay caminos dirigidos en ambos sentidos entre cualquier par. |
| DAG | Grafo dirigido acíclico (Directed Acyclic Graph). |

Orden: número de vértices; tamaño: aristas. Multigrafo: admite aristas paralelas; simple: sin paralelas ni lazos. No dirigido: suma de grados = 2E; dirigido: suma de entradas = suma de salidas = E.

#### 1.9.1. Representación

Para el grafo anterior, la matriz de adyacencia binaria (sin los pesos) es:

| Vértice | A | B | C | D |
| --- | --- | --- | --- | --- |
| A | 0 | 1 | 1 | 0 |
| B | 1 | 0 | 1 | 0 |
| C | 1 | 1 | 0 | 1 |
| D | 0 | 0 | 1 | 0 |

La matriz es simétrica porque el grafo es no dirigido. La representación mediante listas de adyacencia es:

```text
A: B, C
B: A, C
C: A, B, D
D: C
```

| Representación | Espacio | Consulta de arista |
| --- | --- | --- |
| Matriz de adyacencia | O(V²). | O(1). |
| Listas de adyacencia | O(V + E). | O(grado del vértice) con lista simple. |
| Lista de aristas | O(E), más los vértices si se conservan aparte. | O(E). |

En las fórmulas, V y E son los números de vértices y aristas. Matriz: grafos densos; listas: dispersos.

#### 1.9.2. Recorridos

BFS (Breadth-First Search): anchura con cola. DFS (Depth-First Search): profundidad con pila o recursión. Marcar visitados evita ciclos indefinidos.

Desde A, vecinos alfabéticos: ambos A, B, C, D. Con listas: O(V + E); reiniciar en no visitados si no conexo.

BFS: mínimo número de aristas (sin pesos o uniformes). DFS: detección de ciclos y ordenación topológica de DAG por orden inverso de finalización; no garantiza camino mínimo.

#### 1.9.3. Recuento de aristas y caminos

Un grafo simple no dirigido con n vértices tiene como máximo n(n − 1)/2 aristas: cada pareja distinta de vértices aporta como máximo una. Con 9 vértices, el máximo es 36. Un árbol con n vértices tiene n − 1 aristas y un único camino simple entre cada par de vértices.

Un camino simple no repite vértices. Su longitud es el número de aristas; si las aristas tienen pesos, su coste es la suma de esos pesos. Por eso el camino con menos aristas no tiene por qué ser el de menor coste.

### 1.10. Conjuntos, diccionarios y tablas hash

Conjunto: sin duplicados; pertenencia, inserción, eliminación, unión, intersección, diferencia. Multiconjunto (multiset/bag): multiplicidades, sin orden exigido. Mapa/diccionario: claves únicas, valores repetibles.

Una <u>tabla hash</u> transforma claves en índices o cubetas; dos claves con igual índice producen colisión.

| Estrategia | Funcionamiento |
| --- | --- |
| Encadenamiento | Cada cubeta referencia una colección de elementos con el mismo índice. |
| Sondeo lineal | Explora posiciones consecutivas hasta localizar una disponible. |
| Sondeo cuadrático | Utiliza desplazamientos cuadráticos según la estrategia. |
| Doble dispersión | Una segunda función determina el incremento del sondeo. |

Direccionamiento abierto: elementos en la tabla. Convención variable: hashing abierto = encadenamiento; cerrado = direccionamiento abierto. Carga α = n/m (elementos/posiciones); encadenamiento admite α > 1, direccionamiento abierto exige huecos.

Operaciones: O(1) medio con dispersión y carga adecuadas; O(n) peor. Redimensionar redistribuye claves; sin garantía de orden.

h(k) = k módulo 5: 7 y 12 colisionan en 2; 8 corresponde a 3. Resultado del sondeo:

| Índice | Encadenamiento | Sondeo lineal |
| ---: | --- | --- |
| 0 | Vacío | Vacío |
| 1 | Vacío | Vacío |
| 2 | 7 → 12 | 7 |
| 3 | 8 | 12 |
| 4 | Vacío | 8 |

α = 3/5 = 0,6. Direccionamiento abierto: marca de borrado para mantener el sondeo; borrar 12 en 3 no debe impedir hallar 8 en 4.

![Ejemplo de función hash módulo cinco y resolución de colisiones mediante encadenamiento.](../../recursos/imagenes/tabla-hash-colisiones.svg)

## 2. Organizaciones de ficheros

### 2.1. Conceptos y niveles de organización

Un <u>fichero</u> contiene bytes o registros identificados y gestionados por un sistema de archivos o servicio de almacenamiento.

| Elemento | Función |
| --- | --- |
| Campo | Unidad de información dentro de un registro. |
| Registro lógico | Conjunto de campos que representa una unidad de información. |
| Clave | Campo o combinación de campos que identifica o permite localizar registros. |
| Bloque | Unidad de transferencia o agrupación física/lógica de datos. |
| Fichero | Colección persistente de registros o bytes. |

La organización de los registros dentro de un fichero no equivale al sistema de archivos (por ejemplo, FAT32, NTFS o ext4) que lo almacena.

### 2.2. Registros, claves y bloqueo

| Tipo de registro | Características |
| --- | --- |
| Longitud fija | Todos los registros ocupan el mismo número de bytes. |
| Longitud variable | El tamaño varía; puede utilizar prefijos de longitud, delimitadores o directorios de posiciones. |
| Delimitado | Los campos o registros se separan mediante caracteres definidos por el formato. |

Registros fijos, índice i desde cero: desplazamiento = H + i × R (cabecera H, longitud R). Ejemplo sin cabecera: registro 12 de 100 B → 1200 B.

Factor de bloqueo f = ⌊B/R⌋ (bloque B, registro fijo R, sin metadatos y sin partir registros entre bloques). Bloques para N registros = ⌈N/f⌉, si f ≥ 1. Ejemplo: 4096/100 → 40 registros y 96 B libres; 1000 registros → 25 bloques.

Spanned: registros repartidos entre bloques; mejor aprovechamiento, posibles lecturas múltiples. Unspanned: registros enteros en un bloque.

### 2.3. Organización y modos de acceso

<u>Organización de ficheros</u>: disposición de registros. Modo de acceso: recuperación o modificación; varios por organización.

| Modo de acceso | Descripción |
| --- | --- |
| Secuencial | Procesamiento de registros en orden, uno tras otro. |
| Directo o aleatorio | Posicionamiento en un registro o ubicación sin recorrer necesariamente los anteriores. |
| Dinámico | Combina acceso secuencial y directo cuando la implementación lo admite. |

Soporte (cinta/disco) y organización de registros son conceptos distintos.

#### 2.3.1. Organización secuencial

Secuencia por llegada o clave; insertar conservando orden puede exigir reorganización o área auxiliar.

Ejemplo: 10 (Ana) → 20 (Luis) → 30 (Eva).

Montón (heap file, no montículo binario): registros sin ordenar, adición eficiente al final y búsqueda secuencial sin índice.

#### 2.3.2. Organización directa o relativa

Relativa: posición calculada (registros fijos). Dispersión: cubeta por clave y resolución de colisiones.

Ejemplo: registro 2, longitud 100 B, sin cabecera e índice inicial 0 → desplazamiento 200 B.

Acceso directo no garantiza O(1): colisiones, índices, lecturas múltiples.

#### 2.3.3. Organización indexada y secuencial indexada

Índice: claves → registros/bloques; varios niveles, B/B+ u otras estructuras.

Ejemplo: índice 10 → bloque 1, 30 → bloque 2; buscar 30 conduce al bloque 2 (30: Eva).

| Tipo de índice | Característica |
| --- | --- |
| Denso | Contiene una entrada por valor de clave o registro, según el diseño. |
| Disperso | Contiene entradas para una parte de las claves; exige una organización que permita localizar las restantes. |
| Primario | Asociado habitualmente al orden principal del fichero. |
| Secundario | Proporciona acceso por una clave distinta del orden principal. |
| Multinivel | Indexa niveles de índices para reducir accesos. |

Secuencial indexada: orden por clave e índice. ISAM (Indexed Sequential Access Method): áreas de desbordamiento, reorganización periódica. B+: divisiones y ajustes dinámicos.

Índice disperso con claves iniciales 10, 30, 50: buscar 37 en bloque 30; puede no existir.

#### 2.3.4. Métodos históricos de acceso

VSAM (Virtual Storage Access Method): métodos de acceso de IBM z/OS.

| Organización VSAM | Característica |
| --- | --- |
| KSDS (Key-Sequenced Data Set) | Registros ordenados por clave, con índice. |
| ESDS (Entry-Sequenced Data Set) | Orden de incorporación de registros. |
| RRDS (Relative Record Data Set) | Acceso por número relativo de registro. |
| LDS (Linear Data Set) | Organización lineal de bytes sin estructura de registros VSAM ordinaria. |

ISAM/VSAM: tecnologías concretas, no categorías universales. MyISAM (motor MySQL derivado de ISAM): ficheros separados de datos (.MYD) e índices (.MYI).

### 2.4. Comparación y mantenimiento

| Organización | Ventaja | Limitación |
| --- | --- | --- |
| Secuencial | Lectura masiva y procesamiento por lotes. | Búsquedas puntuales sin índice costosas. |
| Relativa | Posicionamiento directo por número. | Depende de una correspondencia entre número y posición. |
| Hash | Búsquedas por igualdad eficientes en promedio. | No favorece recorridos ordenados o por rango. |
| Indexada | Búsqueda por clave y, según índice, por intervalos. | Espacio y mantenimiento adicional del índice. |
| Secuencial indexada | Combina recorrido ordenado y localización por clave. | Gestión del índice y de las inserciones. |

Operaciones: abrir, leer, escribir, posicionar, actualizar, cerrar, eliminar. Apertura: lectura/escritura/adición según API. Borrado lógico: marca inactiva, posible compactación; físico: reorganización o liberación. Mantener orden puede exigir reescritura; en cinta, nueva generación.

Clasificación funcional: maestros (datos estables), movimientos/transacciones (modificaciones), temporales (procesos intermedios), históricos (estados o eventos pasados).

## 3. Algoritmos

### 3.1. Definición y representación

Un <u>algoritmo</u> es una secuencia definida de operaciones realizables que resuelve problemas; en cálculo ordinario satisface la especificación y termina para entradas válidas.

Programa: implementación en un lenguaje concreto. Pseudocódigo: notación independiente del lenguaje.

| Representación | Utilidad |
| --- | --- |
| Lenguaje natural | Descripción informal de pasos. |
| Pseudocódigo | Operaciones, condiciones y repeticiones con notación estructurada. |
| Diagrama de flujo | Representación gráfica de decisiones y ejecución. |
| Código fuente | Implementación en un lenguaje de programación. |
| Sistemas formales | Expresión mediante notación matemática y reglas formales. |

Especificación: entradas, salidas, precondiciones (antes de ejecutar) y postcondiciones (al finalizar correctamente).

### 3.2. Estructuras de control y recursividad

Programación estructurada: secuencia (orden), selección (rama según condición) e iteración (repetición condicionada o contada).

**Diagrama de flujo: suma de los primeros n enteros**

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
    A(["Inicio"]) --> B[/"Leer n entero no negativo"/]
    B --> C["suma = 0; i = 1"]
    C --> D{"¿i es menor o igual que n?"}
    D -->|Sí| E["suma = suma + i"]
    E --> F["i = i + 1"]
    F --> D
    D -->|No| G[/"Mostrar suma"/]
    G --> H(["Fin"])
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class C,D,E,F categoria;
    class B,G,H detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Pseudocódigo; entrada n entera no negativa, salida suma de 1 a n (0 si n = 0):

```text
FUNCIÓN sumar(n)
    suma ← 0
    PARA i DESDE 1 HASTA n
        suma ← suma + i
    FIN PARA
    DEVOLVER suma
FIN FUNCIÓN
```

n = 4: acumulados 1, 3, 6, 10. Tiempo O(n), auxiliar O(1) con aritmética constante. Fórmula n(n+1)/2: mismo resultado sin iterar.

Recursividad: llamadas al mismo algoritmo con instancias menores; caso base y avance hacia él. A menudo sustituible por iteración o pila explícita.

```text
FUNCIÓN factorial(n)
    SI n = 0
        DEVOLVER 1
    FIN SI
    DEVOLVER n × factorial(n - 1)
FIN FUNCIÓN
```

El dominio es n entero no negativo; 0! = 1. Para n = 4:

| Descenso | Retorno |
| --- | --- |
| factorial(4) | 4 × 6 = 24 |
| factorial(3) | 3 × 2 = 6 |
| factorial(2) | 2 × 1 = 2 |
| factorial(1) | 1 × 1 = 1 |
| factorial(0) | 1 (caso base) |

Factorial recursivo: O(n) llamadas y pila O(n) sin optimizaciones. Iterativo: auxiliar O(1), con aritmética de coste constante.

### 3.3. Complejidad y eficiencia

<u>Complejidad temporal</u>: crecimiento de operaciones según tamaño n. Espacial: memoria requerida, distinguiendo entrada y espacio auxiliar.

| Notación | Interpretación asintótica |
| --- | --- |
| O(g(n)) | Cota superior del crecimiento. |
| Ω(g(n)) | Cota inferior. |
| Θ(g(n)) | Cota ajustada, superior e inferior. |

O expresa cotas en cualquier caso (mejor, medio, peor). Caso medio: distribución de entradas. Amortizado: secuencia de operaciones, sin hipótesis probabilística.

| Crecimiento | Denominación | Ejemplo |
| --- | --- | --- |
| O(1) | Constante | Acceso por índice. |
| O(log n) | Logarítmico | Búsqueda binaria. |
| O(n) | Lineal | Recorrido de elementos. |
| O(n log n) | Lineal-logarítmico (linealítmico) | Merge sort. |
| O(n²) | Cuadrático | Comparar pares. |
| O(n³) | Cúbico | Tres bucles anidados. |
| O(2^n) | Exponencial | Recorrer combinaciones binarias. |
| O(n!) | Factorial | Recorrer permutaciones. |

Cuerpo de coste constante: dos bucles de n iteraciones consecutivos → Θ(n), anidados → Θ(n²). Interior j = 1…i, exterior i = 1…n: n(n+1)/2 → Θ(n²). Duplicar desde 1 hasta alcanzar o superar n, o dividir por 2 hasta 1: Θ(log n).

Duplicar n: n² × 4, log₂ n + 1. Enumerar puede añadir un factor por longitud de salida.

### 3.4. Algoritmos de búsqueda

#### 3.4.1. Búsqueda lineal

Recorre hasta hallar la clave o agotar la colección, sin exigir orden. Devuelve primera coincidencia (índice desde cero) o −1.

```text
FUNCIÓN buscarLineal(vector, objetivo)
    PARA i DESDE 0 HASTA longitud(vector) - 1
        SI vector[i] = objetivo
            DEVOLVER i
        FIN SI
    FIN PARA
    DEVOLVER -1
FIN FUNCIÓN
```

Vacío: −1 sin acceso. Mejor caso: una comparación; peor: n (O(n)). Auxiliar O(1).

#### 3.4.2. Búsqueda binaria

Requiere orden y acceso eficiente al centro; compara y descarta media secuencia.

**Búsqueda binaria en un vector ordenado**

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
    A(["Inicio"]) --> B["izq = 0<br/>der = n - 1"]
    B --> C{"¿izq es menor o igual que der?"}
    C -->|No| D[/"Resultado: -1"/]
    C -->|Sí| E["Calcular índice medio"]
    E --> F{"¿Valor medio = objetivo?"}
    F -->|Sí| G[/"Resultado: medio"/]
    F -->|No| H{"¿Valor medio menor que objetivo?"}
    H -->|Sí| I["izq = medio + 1"]
    H -->|No| J["der = medio - 1"]
    I --> C
    J --> C
    D --> K(["Fin"])
    G --> K
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,E,F,H,I,J categoria;
    class D,G,K detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

```text
FUNCIÓN buscarBinaria(vector, objetivo)
    izq ← 0
    der ← longitud(vector) - 1
    MIENTRAS izq <= der
        medio ← izq + parteEntera((der - izq) / 2)
        SI vector[medio] = objetivo
            DEVOLVER medio
        FIN SI
        SI vector[medio] < objetivo
            izq ← medio + 1
        SINO
            der ← medio - 1
        FIN SI
    FIN MIENTRAS
    DEVOLVER -1
FIN FUNCIÓN
```

Para el vector [3, 7, 11, 15, 19, 23, 27] y objetivo 19:

| Paso | Intervalo de índices | Valor central |
| --- | --- | --- |
| 1 | 0–6 | 15; buscar a la derecha. |
| 2 | 4–6 | 23; buscar a la izquierda. |
| 3 | 4–4 | 19; devolver índice 4. |

Iterativa: O(log n) peor, auxiliar O(1), cualquier coincidencia con duplicados. Máximo de iteraciones o comparaciones de tres vías (n ≥ 1): ⌊log₂ n⌋ + 1; n = 31 → 5. El pseudocódigo puede ejecutar dos comparaciones booleanas por iteración. Lista enlazada: acceder al centro puede impedir ese coste.

![Búsqueda binaria del valor 23: primero compara con 15 y descarta la mitad izquierda; después encuentra 23 en el índice 5.](../../recursos/imagenes/busqueda-binaria-intervalos.svg)

### 3.5. Algoritmos de ordenación

Ordenación estable: conserva orden relativo de claves iguales. In situ: espacio auxiliar pequeño, generalmente O(1) en operación principal; pila recursiva según convenio.

Ejemplo `(2, A), (1, B), (2, C)` → estable: `(1, B), (2, A), (2, C)`; no estable: `(1, B), (2, C), (2, A)`. Estabilidad, tiempo y memoria son independientes.

Por operación: intercambio (Exchange Sorts: burbuja, Quicksort, Cocktail sort), selección (Selection Sorts: selección directa, Heapsort), inserción (Insertion Sorts: inserción directa, Shell sort), mezcla (Merge Sorts: Merge sort) y distribución (Distribution Sorts: Counting sort, Radix sort, Bucket sort).

#### 3.5.1. Burbuja, selección e inserción

Burbuja (bubble sort): intercambia adyacentes desordenados; cada pasada ascendente lleva un máximo al final del tramo.

| Pasada | Estado del vector |
| --- | --- |
| Inicial | 5, 2, 4, 1 |
| 1 | 2, 4, 1, 5 |
| 2 | 2, 1, 4, 5 |
| 3 | 1, 2, 4, 5 |

Selección (selection sort): intercambia mínimo pendiente con el primero. Inserción (insertion sort): coloca el siguiente elemento en el prefijo ordenado desplazando los mayores.

| Paso | Selección | Inserción |
| --- | --- | --- |
| Inicial | 5, 2, 4, 1 | 5, 2, 4, 1 |
| 1 | 1, 2, 4, 5 | 2, 5, 4, 1 |
| 2 | 1, 2, 4, 5 | 2, 4, 5, 1 |
| 3 | 1, 2, 4, 5 | 1, 2, 4, 5 |

```text
PROCEDIMIENTO ordenarInsercion(vector)
    PARA i DESDE 1 HASTA longitud(vector) - 1
        clave ← vector[i]
        j ← i - 1
        MIENTRAS j >= 0
            SI vector[j] <= clave
                SALIR DEL BUCLE
            FIN SI
            vector[j + 1] ← vector[j]
            j ← j - 1
        FIN MIENTRAS
        vector[j + 1] ← clave
    FIN PARA
FIN PROCEDIMIENTO
```

Inserción estable: no desplaza iguales. Inserción binaria: menos comparaciones, desplazamientos cuadráticos en peor caso. Cocktail sort: burbuja bidireccional, peor O(n²).

#### 3.5.2. Mezcla y ordenación rápida

Merge sort (mezcla): divide en mitades, ordena recursivamente y fusiona.

Ejemplo: [5, 2, 4, 1] → [5, 2] y [4, 1] → [2, 5] y [1, 4] → [1, 2, 4, 5].

Empates: elegir izquierda conserva estabilidad. Acceso secuencial adecuado para ordenación externa.

Quicksort (ordenación rápida): pivote, partición y recursión; menores, iguales y mayores en la variante ilustrada.

**Quicksort: partición respecto al pivote 4**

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
    A["5, 2, 4, 1"] --> B["Pivote: 4"]
    B --> C["Menores: 2, 1"]
    B --> D["Iguales: 4"]
    B --> E["Mayores: 5"]
    C --> F["Ordenar: 1, 2"]
    F --> G["1, 2, 4, 5"]
    D --> G
    E --> G
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class A principal;
    class B,C,D,E categoria;
    class F,G detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Particiones desequilibradas: O(n²). Pivote aleatorio reduce dependencia del orden inicial, no elimina el riesgo. La partición no exige tres vectores.

![Descomposición de un vector de cuatro elementos en mitades y mezcla ordenada hasta obtener 1, 2, 5, 7.](../../recursos/imagenes/merge-sort-dividir-mezclar.svg)

#### 3.5.3. Heapsort y Shell sort

Heapsort: construye max-heap, coloca el mayor al final del tramo y restaura el montículo tras cada extracción.

Shell sort: inserciones con incrementos decrecientes hasta 1; complejidad según secuencia de incrementos.

#### 3.5.4. Ordenación por distribución

| Algoritmo | Principio |
| --- | --- |
| Counting sort | Cuenta apariciones de claves enteras de un rango limitado. |
| Radix sort | Procesa dígitos o componentes de la clave por posiciones. |
| Bucket sort (Bin sort) | Distribuye elementos en cubetas y ordena dentro de ellas. |

Counting sort: O(n + k), k = rango de claves; variante estable usa contadores y vector de salida.

Radix LSD (Least Significant Digit): dígito menos significativo primero, pasadas estables; O(d(n+k)) con d posiciones, base k y Counting sort. MSD (Most Significant Digit): más significativo primero, subdivide cubetas.

Bucket sort: O(n) esperado con distribución, número de cubetas y ordenación interna adecuados; peor caso O(n²) si todos caen en una cubeta en orden inverso y se utiliza inserción directa.

Ordenación por comparación de n claves distintas: Ω(n log n) comparaciones en peor caso. Distribución explota propiedades adicionales y evita ese límite.

Ejemplo LSD: enteros no negativos, ceros a la izquierda y pasadas estables.

| Pasada | Estado |
| --- | --- |
| Inicial | 170, 45, 75, 90, 802, 24, 2, 66 |
| Unidades | 170, 90, 802, 2, 24, 45, 75, 66 |
| Decenas | 802, 2, 24, 45, 66, 170, 75, 90 |
| Centenas | 2, 24, 45, 66, 75, 90, 170, 802 |

Tres pasadas decimales; negativos requieren adaptación.

#### 3.5.5. Comparación de ordenaciones

| Algoritmo | Mejor caso | Caso medio | Peor caso | Estable | Espacio auxiliar |
| --- | --- | --- | --- | --- | --- |
| Burbuja optimizada | Θ(n) | Θ(n²) | Θ(n²) | Sí | O(1) |
| Selección | Θ(n²) | Θ(n²) | Θ(n²) | No | O(1) |
| Inserción | Θ(n) | Θ(n²) | Θ(n²) | Sí | O(1) |
| Merge sort | Θ(n log n) | Θ(n log n) | Θ(n log n) | Sí | O(n) |
| Quicksort in situ | Θ(n log n) | Θ(n log n) | Θ(n²) | No | O(log n) esperado; O(n) peor |
| Heapsort iterativo | O(n log n) | O(n log n) | O(n log n) | No | O(1) |

Vectores, comparaciones constantes. Quicksort medio: pivotes aleatorios o distribución adecuada; peor espacio con recursión directa. Recursión en partición menor e iteración sobre mayor: pila O(log n). Burbuja optimizada termina sin intercambios; estabilidad según implementación.

#### 3.5.6. Ordenación interna y externa

Interna: datos en memoria. Externa: genera tramos ordenados que caben en memoria y los fusiona secuencialmente en almacenamiento auxiliar.

| Método de mezcla externa | Organización |
| --- | --- |
| Mezcla directa | Fusiona tramos de longitud prefijada que aumenta en cada pasada. |
| Mezcla natural | Detecta y aprovecha tramos ya ordenados de longitud variable. |

Adaptativa o natural: aprovecha orden previo; independiente de la estabilidad.

[2, 7, 9, 1, 4, 8, 3, 6]: fusionar los dos primeros tramos ascendentes, después el tercero.

Tramos: [2, 7, 9], [1, 4, 8], [3, 6] → primera mezcla [1, 2, 4, 7, 8, 9] → resultado [1, 2, 3, 4, 6, 7, 8, 9].

Mezcla: seleccionar el menor pendiente entre los tramos.

### 3.6. Estrategias de diseño de algoritmos

| Estrategia | Principio | Ejemplo |
| --- | --- | --- |
| Fuerza bruta | Explorar directamente las alternativas. | Búsqueda lineal. |
| Divide y vencerás | Dividir en subproblemas y combinar resultados. | Merge sort. |
| Voraz (greedy) | Elegir una alternativa localmente óptima en cada paso. | Kruskal. |
| Programación dinámica | Reutilizar soluciones de subproblemas solapados. | Mochila 0/1. |
| Vuelta atrás (backtracking) | Explorar candidatos y abandonar ramas incompatibles. | N reinas. |
| Ramificación y poda | Descartar ramas mediante cotas de una solución óptima. | Problemas de optimización combinatoria. |
| Aleatorización | Utilizar decisiones aleatorias. | Quicksort con pivote aleatorio. |

Los algoritmos Monte Carlo admiten una probabilidad de error; los de Las Vegas producen un resultado correcto cuando terminan, con tiempo de ejecución variable. La programación dinámica puede almacenar resultados de forma descendente (memoización) o calcularlos de forma ascendente (tabulación). Por ejemplo, almacenar los términos ya calculados de Fibonacci evita repetir cálculos.

### 3.7. Algoritmos sobre grafos

#### 3.7.1. Caminos mínimos

| Algoritmo | Aplicación | Condición |
| --- | --- | --- |
| Dijkstra | Distancias desde un origen. | Pesos no negativos. |
| Bellman-Ford | Distancias desde un origen. | Admite pesos negativos y detecta ciclos negativos alcanzables. |
| Floyd-Warshall | Distancias entre todos los pares. | Admite pesos negativos; las distancias finitas requieren ausencia de ciclos negativos en los caminos pertinentes. |
| A* | Camino hacia un objetivo. | Combina coste acumulado y heurística. |

Dijkstra elige el vértice pendiente con menor distancia provisional y comprueba si mejora las distancias a sus vecinos. En el grafo de ejemplo, A–B–C–D = 2 + 1 + 3 = 6 frente a A–C–D = 8.

| Paso | Vértice fijado | Distancias A, B, C, D |
| --- | --- | --- |
| Inicial | — | 0, ∞, ∞, ∞ |
| 1 | A | 0, 2, 5, ∞ |
| 2 | B | 0, 2, 3, ∞ |
| 3 | C | 0, 2, 3, 6 |
| 4 | D | 0, 2, 3, 6 |

A* prioriza cada nodo por el coste ya recorrido más una estimación del coste restante. Floyd-Warshall emplea programación dinámica y requiere tiempo O(V³), siendo V el número de vértices.

#### 3.7.2. Árbol de expansión mínima

Árbol de expansión mínima: conecta un grafo no dirigido, ponderado y conexo con peso total mínimo; no necesariamente distancias mínimas desde un origen.

| Algoritmo | Selección de aristas |
| --- | --- |
| Prim | Amplía un árbol desde un vértice, eligiendo la arista de menor peso que conecta con un vértice aún no incluido. |
| Kruskal | Considera las aristas en orden creciente de peso y acepta las que no forman ciclos. |

En el grafo anterior, Prim puede seleccionar A–B (2), B–C (1) y C–D (3). Kruskal selecciona las mismas aristas en orden creciente de peso. El coste total es 6. Si el grafo no es conexo, se obtiene un bosque de expansión mínima.

### 3.8. Comprobación de algoritmos

Corrección: resultado conforme a especificación y precondiciones. Invariante: propiedad conservada en cada iteración. Pruebas: casos normales y límite.

| Caso de búsqueda binaria | Entrada (vector; objetivo) | Resultado esperado |
| --- | --- | --- |
| Vacío | []; 7 | −1 |
| Un elemento presente | [7]; 7 | 0 |
| Un elemento ausente | [7]; 5 | −1 |
| Primer elemento | [3, 7, 11]; 3 | 0 |
| Último elemento | [3, 7, 11]; 11 | 2 |
| Duplicados | [3, 7, 7, 11]; 7 | 1 o 2 |
| Ausente | [3, 7, 11]; 8 | −1 |

Entrada desordenada: incumple precondición binaria. Las pruebas no demuestran corrección universal.

## 4. Formatos de información y ficheros

### 4.1. Concepto, identificación y codificación

<u>Formato de fichero</u>: organización y codificación de contenido, cabecera, versión, metadatos e integridad, interpretables por programas.

| Concepto | Función |
| --- | --- |
| Extensión | Sufijo convencional del nombre, como .pdf o .png. |
| Firma de fichero | Secuencia característica de bytes que ayuda a identificar ciertos formatos. |
| Tipo de medio (MIME) | Identifica una clase de contenido, por ejemplo `application/json`. |
| Codificación | Correspondencia entre valores o símbolos y secuencias de bits. |
| Contenedor | Estructura capaz de incluir distintos componentes o flujos. |
| Códec | Método de codificación y decodificación, a menudo con compresión. |

Cambiar extensión no convierte contenido. Firmas ausentes o falsificables: validar estructura. MIME (Multipurpose Internet Mail Extensions): tipo/subtipo, registrado por IANA (Internet Assigned Numbers Authority).

Texto: caracteres codificados; binario: campos/valores en bytes. UTF-8 es codificación, no formato documental.

Fin de línea: LF o CRLF. BOM (Byte Order Mark): orden de bytes en ciertas codificaciones Unicode; innecesario para ese fin en UTF-8, admisión según formato.

| Formato | Tipo de medio habitual | Firma inicial representativa |
| --- | --- | --- |
| PDF | `application/pdf` | %PDF- |
| PNG | `image/png` | 89 50 4E 47 0D 0A 1A 0A |
| GIF | `image/gif` | GIF87a o GIF89a |
| JPEG | `image/jpeg` | FF D8 |
| ZIP | `application/zip` | 50 4B 03 04 (cabecera local habitual). |
| SVG | `image/svg+xml` | Sin firma binaria única obligatoria. |
| HTML | `text/html` | Sin firma binaria única obligatoria. |
| JavaScript | `text/javascript` | Sin firma binaria única obligatoria. |

Firmas en hexadecimal. DOCX, ODT, EPUB, JAR y APK pueden compartir firma ZIP. Apache Tika: detección, análisis y metadatos en Java según bytes, nombre y estructura.

### 4.2. Formatos de texto y datos estructurados

Serialización: estructura a representación almacenable/transmisible; deserialización: reconstrucción.

| Formato | Organización | Aplicación |
| --- | --- | --- |
| TXT | Texto sin estructura universal. | Texto plano. |
| CSV / TSV | Filas y campos delimitados. | Intercambio tabular. |
| JSON | Objetos y arrays. | Intercambio de datos y API. |
| XML | Elementos y atributos. | Documentos e integración. |
| YAML | Mapeos y secuencias. | Configuración y serialización. |
| INI / TOML | Claves, valores y agrupaciones. | Configuración. |

#### 4.2.1. CSV

CSV (Comma-Separated Values): datos tabulares. RFC 4180: coma, comillas dobles, CRLF, cabecera opcional. Delimitador, codificación y nulos según dialecto/acuerdo.

```csv
id,nombre,activo
1,Ana,true
2,Luis,false
```

CSV no define tipos intrínsecos. Campo con coma: entrecomillado; comilla interna: duplicada.

#### 4.2.2. JSON

JSON (JavaScript Object Notation), RFC 8259: objetos, arrays, números, cadenas, booleanos, `null`. Nombres entre comillas dobles, preferiblemente únicos. Arrays ordenados; objetos nombre-valor sin orden semántico.

```json
[
  {
    "id": 1,
    "nombre": "Ana",
    "activo": true
  },
  {
    "id": 2,
    "nombre": "Luis",
    "activo": false
  }
]
```

JSON estricto: sin comentarios, comas finales, `NaN` ni `Infinity`; UTF-8 en intercambio abierto. JSON Schema: estructura y restricciones, no sustituye validación semántica.

#### 4.2.3. XML

XML (Extensible Markup Language), W3C: marcado extensible, sensible a mayúsculas. Bien formado: raíz única, anidación, cierre y atributos entre comillas.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<usuarios>
  <usuario id="1">
    <nombre>Ana</nombre>
    <activo>true</activo>
  </usuario>
  <usuario id="2">
    <nombre>Luis</nombre>
    <activo>false</activo>
  </usuario>
</usuarios>
```

| Tecnología | Función |
| --- | --- |
| DTD (Document Type Definition) | Declaración de estructura y restricciones gramaticales. |
| XSD (XML Schema Definition) | Esquemas con estructura y tipos de datos. |
| XPath | Selección de nodos y valores mediante expresiones. |
| XSLT (Extensible Stylesheet Language Transformations) | Transformación de documentos XML. |
| Espacios de nombres | Diferenciación de nombres mediante identificadores URI. |

Bien formado: sintaxis XML; válido: además, esquema o DTD aplicable. Tipos según interpretación o esquema.

#### 4.2.4. YAML

YAML: serialización con indentación significativa (sin tabuladores), mapeos, secuencias, escalares, anclas y alias.

```yaml
- id: 1
  nombre: Ana
  activo: true
- id: 2
  nombre: Luis
  activo: false
```

Deserialización no confiable: controlar la construcción de objetos y ejecución de funciones.

### 4.3. Formatos documentales y ofimáticos

#### 4.3.1. Documentos y publicaciones

| Formato | Característica |
| --- | --- |
| RTF | Texto enriquecido mediante palabras y símbolos de control. |
| HTML | Marcado para documentos web, con estructura semántica. |
| Markdown | Marcado ligero para texto estructurado. |
| PDF | Representación de documentos con diseño de página, texto, gráficos y otros elementos. |
| EPUB | Publicaciones electrónicas empaquetadas, con contenido web y metadatos. |

PDF: ISO 32000. PDF/A (ISO 19005): conservación; PDF/X (ISO 15930): intercambio gráfico para impresión; PDF/UA (ISO 14289): accesibilidad. Requisitos según variante, no tecnologías de impresora. PDF genérico no garantiza estas propiedades ni texto seleccionable.

#### 4.3.2. Formatos ofimáticos

| Familia | Documentos | Hojas de cálculo | Presentaciones |
| --- | --- | --- | --- |
| OpenDocument (ODF) | ODT | ODS | ODP |
| Office Open XML (OOXML) | DOCX | XLSX | PPTX |
| Formatos binarios históricos de Office | DOC | XLS | PPT |

ODF: ISO/IEC 26300; OOXML: ISO/IEC 29500 y ECMA-376. Paquetes XML y recursos, normalmente ZIP. DOCM, XLSM, PPTM: macros habilitadas; la extensión no garantiza seguridad.

| Familia | Otras extensiones |
| --- | --- |
| Word | DOTX (plantilla), DOTM (plantilla con macros). |
| Excel | XLTX (plantilla), XLTM (plantilla con macros), XLSB (libro binario). |
| PowerPoint | POTX/POTM (plantillas), PPSX/PPSM (presentaciones de ejecución directa, la segunda habilitada para macros). |
| OpenDocument | OTT (plantilla de texto), OTS (plantilla de hoja de cálculo), OTP (plantilla de presentación), ODG (dibujo), ODF (fórmula), ODB (base de datos), ODI (imagen), ODC (gráfico), OTH (plantilla HTML). |

DOC/XLS/PPT: habitualmente OLE/CFB; XLSB: paquete binario de libro.

### 4.4. Formatos de imagen

Raster: matriz de píxeles. Vectorial: geometría.

| Formato | Características |
| --- | --- |
| BMP | Imagen rasterizada, sin compresión o con variantes como RLE. |
| JPEG (Joint Photographic Experts Group) / JPG | Compresión normalmente con pérdida, adecuada para fotografía; JPEG 2000 admite pérdida o ausencia de pérdida. |
| PNG (Portable Network Graphics) | Compresión sin pérdida, transparencia alfa y animación mediante APNG (Animated PNG). |
| GIF | Paleta de hasta 256 colores por tabla; compresión LZW sin pérdida, animaciones y transparencia limitada. |
| TIFF | Formato flexible, multipágina y con diferentes métodos de compresión. |
| WebP | Admite compresión con o sin pérdida, transparencia y animación. |
| AVIF | Formato basado en codificación de imagen AV1; admite distintas profundidades y transparencia. |
| SVG (Scalable Vector Graphics) | Formato vectorial basado en XML, escalable. |

JPEG-1 (ISO/IEC 10918-1, UIT-T T.81): con o sin pérdida. Modo habitual con pérdida: bloques 8 × 8 → DCT (transformada discreta del coseno) → cuantificación (pérdida principal) → codificación sin pérdida. PNG: varias profundidades, no solo 24 bits.

Exif: metadatos de captura (fecha, cámara, posible ubicación), eliminables sin alterar necesariamente la imagen. SVG admite recursos raster y contenido activo según entorno.

### 4.5. Formatos de audio y vídeo

Contenedor ≠ códec: MP4 puede contener H.264 y AAC, subtítulos, metadatos y sincronización; la extensión no identifica los códecs.

#### 4.5.1. Audio

| Formato de audio | Características |
| --- | --- |
| WAV | Contenedor RIFF de audio; frecuente con PCM sin compresión. |
| MP3 | Codificación de audio con pérdida. |
| AAC (Advanced Audio Coding) | Codificación de audio habitualmente con pérdida. |
| FLAC (Free Lossless Audio Codec) | Compresión de audio sin pérdida. |
| ALAC (Apple Lossless Audio Codec) | Compresión de audio sin pérdida. |
| AC-3 | Dolby Digital con pérdida; admite audio multicanal. |
| Opus y Vorbis | Códecs con pérdida, utilizados entre otros en contenedores Ogg. |
| Ogg | Contenedor que puede transportar Vorbis, Opus u otros flujos. |
| M4A | Extensión habitual de contenedores MPEG-4 de audio, con AAC o ALAC entre otros. |
| M4B | Extensión utilizada habitualmente para audiolibros en contenedor MPEG-4. |

MP3: MPEG-1/2 Audio Layer III, codificación perceptual y transformaciones, no una simple transformada discreta de Fourier (DFT). ID3: título, autor, género y otros metadatos.

#### 4.5.2. Vídeo

| Contenedor de vídeo | Características |
| --- | --- |
| MP4 | Contenedor de la familia MPEG-4, admite diferentes códecs. |
| MKV | Matroska, permite múltiples flujos y subtítulos. |
| AVI | Contenedor multimedia basado en RIFF. |
| MOV | Contenedor QuickTime. |
| WebM | Contenedor basado en Matroska, orientado a multimedia web. |
| ASF | Contenedor de Microsoft, empleado con WMA y WMV, entre otros. |
| 3GP | Contenedor orientado originalmente a dispositivos móviles. |
| MPG/MPEG | Extensiones asociadas a flujos de sistemas MPEG, frecuentemente MPEG-1 o MPEG-2. |

Códecs: H.264/AVC (Advanced Video Coding), H.265/HEVC (High Efficiency Video Coding), H.266/VVC (Versatile Video Coding), VP8/VP9/AV1. DivX/Xvid: MPEG-4 Parte 2 histórico. WebM: VP8/VP9/AV1 y Vorbis/Opus. Tamaño/calidad según bitrate, resolución, fotogramas, contenido y compresión.

### 4.6. Compresión y empaquetado

<u>Compresión</u>: reduce bits; sin pérdida recupera el original, con pérdida descarta información.

| Técnica | Principio |
| --- | --- |
| RLE (Run-Length Encoding) | Representa repeticiones consecutivas mediante valor y longitud. |
| Huffman | Asigna códigos de longitud variable según frecuencias. |
| LZ77 / LZ78 | Explotan secuencias repetidas mediante referencias o diccionarios. |
| LZW | Construye un diccionario de secuencias; derivado de LZ78. |
| DEFLATE | Combina referencias LZ77 y codificación Huffman. |

RLE: AAAABBBCC → (A,4), (B,3), (C,2). Ahorro según coste de pares; no garantiza reducción.

| Formato | Función |
| --- | --- |
| ZIP | Empaquetado de varios ficheros y compresión individual opcional. |
| TAR | Agrupación de archivos y metadatos; no comprime por sí mismo. |
| GZIP | Compresión de flujos, normalmente mediante DEFLATE. |
| TAR.GZ | Empaquetado TAR seguido de compresión GZIP. |
| 7z | Contenedor de archivo con métodos de compresión como LZMA/LZMA2. |
| RAR | Formato de archivo comprimido con diferentes métodos. |
| XZ | Contenedor de compresión que habitualmente utiliza LZMA2. |

100 MB → 25 MB: razón 4:1; tamaño 25 %, reducción 75 %. Alta entropía o compresión previa pueden impedir ahorro.

Cifrado: confidencialidad; compresión: tamaño; empaquetado: agrupación. Combinables.

### 4.7. Formatos ejecutables, paquetes y datos binarios

#### 4.7.1. Ejecutables y código

| Formato | Uso |
| --- | --- |
| PE (Portable Executable) | Ejecutables y bibliotecas de Windows; .exe, .dll. |
| ELF (Executable and Linkable Format) | Ejecutables, objetos y bibliotecas en Linux y otros sistemas. |
| Mach-O | Ejecutables y bibliotecas en plataformas Apple. |
| JAR | Paquete ZIP de clases y recursos Java, con manifiesto cuando procede. |
| SWF | Formato histórico de contenido Flash; admite gráficos vectoriales, animaciones, imágenes rasterizadas, sonido y código ActionScript. |

Ejecutable: código, datos, enlace y metadatos. Script: intérprete; bytecode: posible máquina virtual.

#### 4.7.2. Paquetes de distribución e instalación

| Formato | Entorno y función |
| --- | --- |
| MSI | Paquete de Windows Installer. |
| PKG | Paquete de instalación de macOS. |
| DMG | Imagen de disco de macOS; puede contener instaladores o aplicaciones. |
| DEB | Paquete de Debian y derivados. |
| RPM | Paquete de software de la familia RPM. |
| APK | Paquete instalable de Android. |
| AAB | Android App Bundle; permite generar APK adecuados al dispositivo, pero no es directamente instalable. |
| IPA | Paquete de aplicaciones para iOS y plataformas compatibles. |

#### 4.7.3. Formatos de datos estructurados binarios

| Formato | Uso |
| --- | --- |
| SQLite | Fichero de base de datos relacional embebida. |
| Parquet | Formato columnar para datos analíticos. |
| Avro | Serialización de datos basada en esquemas. |
| Protocol Buffers | Serialización binaria basada en definiciones de mensajes. |

Por filas: valores de un registro; columnar: por atributo, favorece consultas parciales y compresión homogénea. No equivale a un sistema gestor de bases de datos (SGBD).

### 4.8. Formatos de correo, contactos y certificados

#### 4.8.1. Correo y contactos

| Formato | Función |
| --- | --- |
| VCF (vCard) | Intercambio de datos de contacto (RFC 6350). |
| EML | Mensaje de correo, habitualmente conforme a RFC 5322 y MIME. |
| MSG | Formato de mensaje o elemento de Outlook. |
| MBOX | Agrupación de mensajes de correo en un fichero; existen variantes (RFC 4155). |
| PST | Archivo de datos de Outlook. |
| OST | Archivo local de datos sin conexión de Outlook. |
| NSF | Base de datos de HCL Notes/Domino, que puede contener correo u otros documentos. |

#### 4.8.2. Certificados y claves

| Formato | Función |
| --- | --- |
| CER / CRT | Extensiones habituales de certificados X.509; no contienen por sí mismos la clave privada. |
| P12 / PFX | Contenedor PKCS #12 que puede incluir certificados y claves privadas. |
| PEM | Representación textual con delimitadores y datos Base64; puede contener certificados o claves. |

DER (Distinguished Encoding Rules): codificación binaria de ASN.1 (Abstract Syntax Notation One); PEM (Privacy-Enhanced Mail): representación textual habitual. Extensión no garantiza contenido ni codificación. PKCS #12: claves privadas opcionales, protegibles por contraseña.

### 4.9. Formatos de información geográfica

Shapefile: formato geográfico vectorial; `.shp` geometría, `.shx` índice, `.dbf` atributos.

KML (Keyhole Markup Language): estándar XML de OGC (Open Geospatial Consortium) para puntos, trayectorias, polígonos y anotaciones. KMZ: KML en ZIP con recursos opcionales.

### 4.10. Interoperabilidad, integridad y conservación

Criterios: finalidad, compatibilidad, estructura, calidad, tamaño, accesibilidad y conservación. Formato abierto: especificación accesible, no necesariamente software libre ni uso sin restricciones.

| Mecanismo | Objetivo |
| --- | --- |
| Validación de formato | Comprobar la estructura conforme a sus reglas. |
| Suma de comprobación / CRC | Detectar alteraciones accidentales según el mecanismo. |
| Resumen criptográfico | Generar una huella para comprobar integridad frente a un valor confiable. |
| Firma digital | Vincular datos a una clave de firma y permitir verificar autenticidad e integridad según el sistema. |
| Metadatos | Describir origen, estructura, características o gestión de los datos. |

Hash junto al fichero no prueba autenticidad si ambos son modificables. Base64 codifica: no cifra ni comprime.

Conservación: formatos documentados, validación periódica, copias verificadas y migración controlada.

## 5. Estructuras de datos, algoritmos y formatos

![Mosaico de referencias clave de estructuras de datos, organizaciones de ficheros, algoritmos y formatos de información.](../../recursos/imagenes/resumen-visual-bloque-02-tema-03.svg)

## Fuentes normativas y oficiales

- [Boletín Oficial del Estado, convocatoria del Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado, anexo V (BOE-A-2026-24839)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24839).
- [NIST — Dictionary of Algorithms and Data Structures](https://xlinux.nist.gov/dads/).
- [IBM — VSAM organization](https://www.ibm.com/docs/en/epfz/6.1.0?topic=sets-vsam-organization).
- [IBM — File organization and access mode](https://www.ibm.com/docs/en/cobol-zos/6.3.0?topic=files-choosing-file-organization-access-mode).
- [RFC Editor — RFC 4180, Common Format and MIME Type for CSV Files](https://www.rfc-editor.org/rfc/rfc4180).
- [RFC Editor — RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259).
- [W3C — XML 1.0](https://www.w3.org/TR/xml/).
- [W3C — XML Schema](https://www.w3.org/XML/Schema).
- [YAML — Especificación 1.2.2](https://yaml.org/spec/1.2.2/).
- [IANA — Registro de tipos de medios](https://www.iana.org/assignments/media-types/media-types.xhtml).
- [OASIS — OpenDocument Format](https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=office).
- [ECMA International — ECMA-376, Office Open XML](https://ecma-international.org/publications-and-standards/standards/ecma-376/).
- [W3C — PNG](https://www.w3.org/TR/png/).
- [W3C — SVG 2](https://www.w3.org/TR/SVG2/).
- [W3C — EPUB 3.3](https://www.w3.org/TR/epub-33/).
- [RFC Editor — RFC 1951, DEFLATE](https://www.rfc-editor.org/rfc/rfc1951).
- [RFC Editor — RFC 1952, GZIP](https://www.rfc-editor.org/rfc/rfc1952).
- [RFC Editor — RFC 4648, Base16, Base32 y Base64](https://www.rfc-editor.org/rfc/rfc4648).
- [Library of Congress — Sustainability of Digital Formats](https://www.loc.gov/preservation/digital/formats/).
- [Microsoft Learn — PE Format](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format).
- [SQLite — Database File Format](https://www.sqlite.org/fileformat.html).
- [Apache Parquet — Documentación del formato](https://parquet.apache.org/docs/file-format/).
- [Apache Avro — Especificaciones](https://avro.apache.org/docs/).
- [Protocol Buffers — Documentación](https://protobuf.dev/).
- [Oracle — Java Collections, interfaz List](https://docs.oracle.com/javase/tutorial/collections/interfaces/list.html).
- [MySQL — MyISAM Storage Engine](https://dev.mysql.com/doc/refman/8.4/en/myisam-storage-engine.html).
- [Android Developers — Android App Bundles](https://developer.android.com/guide/app-bundle/).
- [ITU-T — H.266, Versatile Video Coding](https://www.itu.int/rec/T-REC-H.266/en).
- [RFC Editor — RFC 5322, Internet Message Format](https://www.rfc-editor.org/rfc/rfc5322).
- [RFC Editor — RFC 4155, The application/mbox Media Type](https://www.rfc-editor.org/rfc/rfc4155).
- [RFC Editor — RFC 6350, vCard](https://www.rfc-editor.org/rfc/rfc6350).
- [RFC Editor — RFC 7292, PKCS #12](https://www.rfc-editor.org/rfc/rfc7292).
- [RFC Editor — RFC 7468, Textual Encodings of PKIX, PKCS, and CMS Structures](https://www.rfc-editor.org/rfc/rfc7468).
- [Apache Tika — Content Detection](https://tika.apache.org/3.1.0/detection.html).
- [Microsoft Learn — Referencia de formatos de Office](https://learn.microsoft.com/en-us/office/compatibility/office-file-format-reference).
- [NIST — Radix sort](https://xlinux.nist.gov/dads/HTML/radixsort.html).
- [NIST: Dictionary of Algorithms and Data Structures, 2-3-4 tree](https://xlinux.nist.gov/dads/HTML/two34tree.html).
- [Esri: formato Shapefile](https://support.esri.com/es-es/gis-dictionary/shapefile).
- [NIST: Dictionary of Algorithms and Data Structures, double-ended queue](https://xlinux.nist.gov/dads/HTML/deque.html).
- [UIT-T — T.81, compresión de imágenes fijas](https://www.itu.int/itu-t/recommendations/rec.aspx?lang=es&rec=2633).
- [OGC — KML](https://www.ogc.org/standard/kml/).
- [MIT OpenCourseWare — Graph Theory III: recorridos y matrices de adyacencia](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/lecture-10-graph-theory-iii/index.html).
- [NIST — Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric (SP 500-235)](https://www.nist.gov/publications/structured-testing-testing-methodology-using-cyclomatic-complexity-metric).
- [NIST — Quantities and Units for Software Product Measurements (IR 8289), apartado 6.4](https://doi.org/10.6028/NIST.IR.8289).
