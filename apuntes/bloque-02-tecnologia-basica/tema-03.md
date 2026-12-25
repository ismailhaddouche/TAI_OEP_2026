# Tema 3. Tipos abstractos y estructuras de datos. Organizaciones de ficheros. Algoritmos. Formatos de información y ficheros.

**Bloque II. Tecnología básica**

## 1. Tipos abstractos y estructuras de datos

### 1.1. Concepto de tipo de dato y abstracción

<mark>Un <u>tipo de dato</u> define un conjunto de valores y sus operaciones. Puede ser simple, como un entero, o compuesto, como un registro que reúne varios campos.</mark>

<mark>Un <u>tipo abstracto de datos</u> (TAD, Abstract Data Type o ADT) define qué valores admite, qué operaciones ofrece y cómo se comportan.</mark> La **estructura de datos** organiza la información y el **algoritmo** especifica los pasos de cada operación. Por ejemplo, una pila extrae primero el último elemento introducido, tanto si usa un vector como si se implementa con una lista enlazada.

| TAD | Implementaciones habituales |
| --- | --- |
| <mark>Lista o secuencia</mark> | <mark>Vector dinámico, lista enlazada.</mark> |
| <mark>Pila, cola y bicola</mark> | <mark>Vector, lista enlazada.</mark> |
| <mark>Cola de prioridad</mark> | <mark>Montículo, árbol equilibrado.</mark> |
| <mark>Conjunto y multiconjunto</mark> | <mark>Tabla hash, árbol equilibrado.</mark> |
| <mark>Diccionario o mapa</mark> | <mark>Tabla hash, árbol de búsqueda.</mark> |
| <mark>Grafo</mark> | <mark>Matriz o listas de adyacencia.</mark> |

### 1.2. Clasificación de los tipos y estructuras

| Criterio | Clases |
| --- | --- |
| Organización lógica | Lineales, como vectores, listas, pilas y colas. No lineales, como árboles y grafos. |
| Capacidad | Fija o ampliable durante la ejecución. |
| Representación | Contigua, enlazada o combinada. |
| Persistencia | En memoria o persistentes en almacenamiento. |

### 1.3. Vectores, matrices y registros

<mark>Un <u>vector</u> (array unidimensional) almacena elementos, normalmente del mismo tipo, accesibles por índice en O(1). Buscar un valor en un vector sin ordenar puede requerir O(n).</mark>

<mark>En un vector contiguo con elementos de tamaño fijo e índices desde cero, la dirección es **base + índice × tamaño del elemento**.</mark> Con base 1000 y elementos de 4 B, el índice 2 está en 1008. Si la numeración empieza en otro índice, se resta ese índice inicial.

Para hallar la dirección de un elemento en una **matriz** contigua, se suma a la base el desplazamiento de la tabla. <mark>Los índices `i` (fila) y `j` (columna) empiezan en cero. La matriz tiene `m` filas, `n` columnas y elementos de tamaño `s`, sin relleno entre ellos.</mark>

| Organización contigua | Desplazamiento desde la base |
| --- | --- |
| <mark>Por filas</mark> | <mark>(i × n + j) × s</mark> |
| <mark>Por columnas</mark> | <mark>(j × m + i) × s</mark> |

Un **registro** agrupa campos con nombre, que pueden ser de distintos tipos. Por ejemplo, un registro de usuario puede contener un identificador entero y un nombre de texto.

Si un **vector dinámico** crece por un factor fijo, como el doble, añadir al final cuesta Θ(1) amortizado. La ampliación puntual copia los elementos y cuesta O(n).

### 1.4. Listas enlazadas

<mark>Una <u>lista</u> es una secuencia modificable según su interfaz. Cada nodo de una lista enlazada contiene datos y referencias a otros nodos.</mark>

![Lista enlazada con cabeza, campos de datos y referencias al siguiente nodo, terminada en null.](../../recursos/imagenes/lista-enlazada-nodos.svg)

| Operación | Función |
| --- | --- |
| `head` | Consultar el primer elemento. |
| `tail` | Obtener la lista restante, sin modificar necesariamente la original. |
| `isEmpty` | Comprobar si está vacía. |
| Inserción y eliminación | Modificar la secuencia en las posiciones admitidas. |

| Variante | Organización |
| --- | --- |
| <mark>Simple</mark> | <mark>Cada nodo contiene una referencia al siguiente.</mark> |
| <mark>Doble</mark> | <mark>Referencias al anterior y al siguiente.</mark> |
| <mark>Circular simple</mark> | <mark>El último nodo apunta al primero.</mark> |
| <mark>Circular doble</mark> | <mark>Enlaces en ambos sentidos y cierre circular.</mark> |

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
| <mark>Acceso por índice</mark> | <mark>O(1).</mark> | <mark>O(n).</mark> |
| <mark>Búsqueda sin ordenar</mark> | <mark>O(n).</mark> | <mark>O(n).</mark> |
| <mark>Insertar al principio</mark> | <mark>O(n).</mark> | <mark>O(1).</mark> |
| <mark>Insertar al final</mark> | <mark>O(1) amortizado.</mark> | <mark>O(1) con referencia al último.</mark> |
| <mark>Eliminar tras nodo conocido</mark> | <mark>O(n) por desplazamiento.</mark> | <mark>O(1).</mark> |

La tabla presupone que ya se conoce la posición o el nodo cuando hace falta. En una lista doblemente enlazada se puede eliminar un nodo conocido en Θ(1), actualizando sus dos vecinos y los extremos que corresponda. En una lista simple suele ser necesario localizar al predecesor del último nodo para eliminarlo.

Para insertar X después de A en una lista simple, primero se enlaza X con el antiguo sucesor de A y después A con X. Así se conserva enlazada la parte restante de la lista.

### 1.5. Pilas

<mark>Una <u>pila</u> es LIFO (Last In, First Out): último en entrar, primero en salir.</mark>

| Operación | Función |
| --- | --- |
| <mark>`push`</mark> | <mark>Insertar en la cima.</mark> |
| <mark>`pop`</mark> | <mark>Extraer y devolver la cima.</mark> |
| <mark>`peek` / `top`</mark> | <mark>Consultar la cima sin extraer.</mark> |
| <mark>`isEmpty`</mark> | <mark>Comprobar si la pila está vacía.</mark> |

El **underflow** se produce al intentar extraer de una pila vacía. El **overflow** se produce al intentar añadir a una pila de capacidad fija que está llena.

Usos: llamadas a funciones (retornos y variables locales), evaluación de expresiones, retroceso, deshacer y DFS.

### 1.6. Colas y bicolas

<mark>Una <u>cola</u> ordinaria es FIFO (First In, First Out): inserción por el final y extracción por el frente.</mark>

![Comparación espacial de una pila LIFO y una cola FIFO con los mismos tres elementos; salen C y A respectivamente.](../../recursos/imagenes/pila-cola-lifo-fifo.svg)

| Operación | Función |
| --- | --- |
| <mark>`enqueue`</mark> | <mark>Insertar por el final.</mark> |
| <mark>`dequeue`</mark> | <mark>Extraer por el frente.</mark> |
| <mark>`front` / `peek`</mark> | <mark>Consultar el frente.</mark> |
| <mark>`isEmpty`</mark> | <mark>Comprobar si está vacía.</mark> |

Una cola implementada con una lista que conserva sus extremos o con un vector circular permite insertar y extraer en O(1) si hay capacidad.

| Variante | Características |
| --- | --- |
| <mark>Deque (double-ended queue) o bicola</mark> | <mark>Admite inserción y extracción por ambos extremos.</mark> |
| <mark>Bicola de entrada restringida</mark> | <mark>Inserción por un extremo; extracción por ambos.</mark> |
| <mark>Bicola de salida restringida</mark> | <mark>Inserción por ambos extremos; extracción por uno.</mark> |

Las colas FIFO se usan para atender trabajos por orden de llegada.

#### 1.6.1. Cola circular

Una **cola circular** reutiliza el principio del vector al llegar al final. El índice de lectura señala el frente y el de escritura la próxima posición libre. Cada índice avanza con **(índice + 1) módulo capacidad**. Con capacidad 5, al avanzar desde el índice 4 se vuelve al 0. Un contador puede distinguir una cola vacía de una llena.

### 1.7. Árboles

<mark>Un <u>árbol</u> enraizado es una jerarquía con un único padre por nodo no raíz y un único camino desde la raíz.</mark>

| Término | Significado |
| --- | --- |
| <mark>Raíz</mark> | <mark>Nodo sin padre.</mark> |
| <mark>Hoja</mark> | <mark>Nodo sin hijos.</mark> |
| <mark>Nodo interno</mark> | <mark>Nodo con al menos un hijo.</mark> |
| <mark>Grado de un nodo</mark> | <mark>Número de hijos en un árbol enraizado.</mark> |
| <mark>Profundidad</mark> | <mark>Número de aristas desde la raíz al nodo. La raíz tiene profundidad 0.</mark> |
| <mark>Altura</mark> | <mark>Número de aristas del camino más largo del nodo a una hoja. Una hoja tiene altura 0.</mark> |
| <mark>Subárbol</mark> | <mark>Nodo y sus descendientes.</mark> |
| Orden o aridad máxima | Máximo número de hijos permitido por la clase de árbol. |
| Grado del árbol | Máximo grado real de sus nodos. |
| <mark>Tamaño o peso</mark> | <mark>Número total de nodos, en esta acepción.</mark> |
| <mark>Nivel</mark> | <mark>Profundidad del nodo si se numera desde cero.</mark> |

Un árbol no vacío de `n` nodos tiene `n − 1` aristas. Entre dos nodos hay un único camino simple.

#### 1.7.1. Árboles binarios y recorridos

Un <mark>**árbol binario** admite hasta dos hijos por nodo</mark>. En un <mark>**árbol binario de búsqueda**</mark> (ABB, Binary Search Tree o BST), las <mark>claves menores que la del nodo quedan en su subárbol izquierdo y las mayores en el derecho</mark>. El tratamiento de <mark>duplicados depende de la implementación</mark>.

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
| <mark>Estricto o lleno (full)</mark> | <mark>Cada nodo tiene cero o dos hijos.</mark> |
| <mark>Completo (complete)</mark> | <mark>Todos los niveles salvo el último están llenos; el último se ocupa de izquierda a derecha.</mark> |
| <mark>Perfecto</mark> | <mark>Todos los nodos internos tienen dos hijos y todas las hojas están a igual profundidad.</mark> |
| <mark>Degenerado</mark> | <mark>Los nodos internos tienen un único hijo, formando una cadena.</mark> |

En un árbol binario perfecto de altura `h` hay **2^(h+1) − 1 nodos** y **2^h hojas**. La altura se mide en aristas.

| Recorrido | Orden | Resultado del árbol anterior |
| --- | --- | --- |
| <mark>Preorden (RID)</mark> | <mark>Raíz, izquierda, derecha.</mark> | <mark>8, 4, 2, 6, 12, 10, 14</mark> |
| <mark>Inorden (IRD)</mark> | <mark>Izquierda, raíz, derecha.</mark> | <mark>2, 4, 6, 8, 10, 12, 14</mark> |
| <mark>Postorden (IDR)</mark> | <mark>Izquierda, derecha, raíz.</mark> | <mark>2, 6, 4, 10, 14, 12, 8</mark> |
| <mark>Por niveles</mark> | <mark>Anchura, de arriba abajo.</mark> | <mark>8, 4, 12, 2, 6, 10, 14</mark> |

<mark>El inorden de un ABB devuelve las claves en orden ascendente. Preorden, inorden y postorden son recorridos en profundidad. El recorrido por niveles usa una cola.</mark>

Búsqueda, inserción y eliminación dependen de la altura. Con `n` nodos, un ABB equilibrado permite O(log n) y uno degenerado puede exigir O(n). Insertar claves en orden creciente en un ABB vacío sin reequilibrio lo convierte en una cadena de altura `n − 1`.

Al borrar un nodo con dos hijos se puede usar su **sucesor inorden**, la clave menor de su subárbol derecho, o su predecesor, la mayor del izquierdo.

Con claves distintas, se puede reconstruir el árbol combinando inorden con preorden o postorden. La raíz aparece primero en preorden o al final en postorden. Su posición en inorden separa los dos subárboles.

#### 1.7.2. Árboles binarios equilibrados

<mark>Un **AVL** (Adelson-Velsky y Landis) es un ABB cuyas alturas izquierda y derecha difieren como máximo en 1 en cada nodo.</mark> Su factor de equilibrio es **altura izquierda − altura derecha** y puede valer −1, 0 o +1. Las rotaciones restauran el equilibrio y conservan el orden de las claves.

| Desequilibrio | Corrección |
| --- | --- |
| <mark>Izquierda–izquierda</mark> | <mark>Rotación simple a la derecha.</mark> |
| <mark>Derecha–derecha</mark> | <mark>Rotación simple a la izquierda.</mark> |
| <mark>Izquierda–derecha</mark> | <mark>Rotación izquierda del hijo y derecha del nodo.</mark> |
| <mark>Derecha–izquierda</mark> | <mark>Rotación derecha del hijo e izquierda del nodo.</mark> |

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

![Dos casos de desequilibrio AVL de tres nodos y sus rotaciones simples: derecha para izquierda-izquierda e izquierda para derecha-derecha.](../../recursos/imagenes/avl-rotaciones-simples.svg)

Un **árbol rojo-negro** mantiene una altura O(log n) mediante reglas de color y se ajusta con rotaciones y recoloreo. La raíz y las hojas externas NIL son negras. Los hijos de un nodo rojo son negros. Desde un nodo, todos los caminos a sus hojas NIL tienen el mismo número de nodos negros.

Otras variantes son el **árbol AA**, relacionado con el rojo-negro, y el **splay**, que reorganiza los nodos al acceder a ellos. Un **árbol de Fibonacci** es un AVL con el menor número de nodos posible para su altura.

#### 1.7.3. Árboles multivía y de prefijos

| Árbol | Características |
| --- | --- |
| <mark>B</mark> | <mark>Búsqueda equilibrada con varias claves por nodo y hojas a igual profundidad. Se usa cuando los datos se leen por bloques.</mark> |
| <mark>B+</mark> | <mark>Usa claves de separación en los nodos internos y guarda los datos o sus referencias en hojas enlazadas. Facilita las consultas por intervalo.</mark> |
| <mark>B*</mark> | <mark>Redistribuye entradas entre nodos vecinos para aumentar su ocupación.</mark> |
| <mark>Trie</mark> | <mark>Organiza claves por prefijos. Permite buscar todas las cadenas que empiezan igual.</mark> |

Cuando el <mark>**orden** de un árbol B significa el máximo número de hijos</mark> (`m`), un nodo admite <mark>hasta **`m − 1` claves**</mark>. Los <mark>árboles 2-3 y 2-3-4 admiten hasta 3 y 4 hijos por nodo</mark>, respectivamente.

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

### 1.8. Colas de prioridad y montículos

<mark>Una **cola de prioridad** extrae el elemento de mayor prioridad. Puede implementarse con un **montículo binario** (heap), un árbol binario completo.</mark>

<mark>En un **min-heap** cada padre es menor o igual que sus hijos y el mínimo está en la raíz.</mark> En un **max-heap** cada padre es mayor o igual que sus hijos y el máximo está en la raíz. La regla se aplica entre padres e hijos.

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

<mark>En un vector numerado desde cero, los hijos del nodo de índice `i` ocupan las posiciones **`2i + 1`** y **`2i + 2`**, si existen.</mark>

Consultar la raíz cuesta O(1). Insertar un elemento o extraer el extremo cuesta O(log n). Construir el montículo ajustando los nodos de abajo arriba cuesta Θ(n).

Insertar 1: añadir al final y ascender mientras sea menor que su padre.

| Operación | Vector del montículo |
| --- | --- |
| Inicial | [2, 5, 3, 9, 8, 7] |
| Añadir 1 | [2, 5, 3, 9, 8, 7, 1] |
| Intercambiar con 3 | [2, 5, 1, 9, 8, 7, 3] |
| Intercambiar con 2 | [1, 5, 2, 9, 8, 7, 3] |

Para extraer la raíz se mueve el último elemento a su lugar y se baja hasta recuperar el orden del montículo.

### 1.9. Grafos

<mark>Un <u>grafo</u> G = (V, E) consta de vértices y aristas; puede ser dirigido o no dirigido, y ponderado (con pesos) o no ponderado.</mark>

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
| <mark>Camino</mark> | <mark>Secuencia de vértices unidos por aristas.</mark> |
| <mark>Ciclo</mark> | <mark>Camino cerrado sin repetición de otros vértices, en su sentido habitual.</mark> |
| <mark>Grado</mark> | <mark>Número de incidencias de aristas en un vértice; un lazo no dirigido cuenta dos.</mark> |
| <mark>Grado de entrada/salida</mark> | <mark>Aristas entrantes/salientes en grafos dirigidos.</mark> |
| <mark>Conexo</mark> | <mark>Existe camino entre cualquier par de vértices de un grafo no dirigido.</mark> |
| <mark>Fuertemente conexo</mark> | <mark>En un grafo dirigido, hay caminos dirigidos en ambos sentidos entre cualquier par.</mark> |
| <mark>DAG</mark> | <mark>Grafo dirigido acíclico (Directed Acyclic Graph).</mark> |

El orden de un grafo es su número de vértices y el tamaño es su número de aristas. Un **multigrafo** admite aristas paralelas. Un **grafo simple** carece de aristas paralelas y lazos.

#### 1.9.1. Representación

<mark>Para el grafo anterior, la matriz de adyacencia binaria (sin los pesos) es:</mark>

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
| <mark>Matriz de adyacencia</mark> | <mark>O(V²).</mark> | <mark>O(1).</mark> |
| <mark>Listas de adyacencia</mark> | <mark>O(V + E).</mark> | <mark>O(grado del vértice) con lista simple.</mark> |
| <mark>Lista de aristas</mark> | <mark>O(E), más los vértices si se conservan aparte.</mark> | <mark>O(E).</mark> |

En las fórmulas, V y E son los números de vértices y aristas. Matriz: grafos densos; listas: dispersos.

#### 1.9.2. Recorridos

| Recorrido | Cómo avanza | Estructura auxiliar | Aplicación |
| --- | --- | --- | --- |
| <mark>BFS (Breadth-First Search), en anchura</mark> | <mark>Visita por niveles desde el origen.</mark> | <mark>Cola</mark> | <mark>Caminos con el menor número de aristas en grafos sin pesos.</mark> |
| <mark>DFS (Depth-First Search), en profundidad</mark> | <mark>Agota una rama antes de retroceder.</mark> | <mark>Pila o recursión</mark> | <mark>Detección de ciclos y ordenación topológica de grafos dirigidos acíclicos.</mark> |

Por ejemplo, con las aristas A–B, A–C y B–D, empezando en A y siguiendo el orden alfabético de vecinos, BFS visita A, B, C, D. DFS visita A, B, D, C. Ambos marcan los vértices visitados y, con listas de adyacencia, recorren el grafo en O(V + E).

#### 1.9.3. Recuento de aristas y caminos

Un grafo simple no dirigido de `n` vértices admite hasta **`n(n − 1)/2` aristas**, una por cada pareja de vértices. Por ejemplo, con 5 vértices admite hasta 10.

Un camino simple no repite vértices. Su longitud es el número de aristas; si las aristas tienen pesos, su coste es la suma de esos pesos. Por eso el camino con menos aristas no tiene por qué ser el de menor coste.

### 1.10. Conjuntos, diccionarios y tablas hash

Un **conjunto** guarda elementos distintos y permite comprobar pertenencia, unir conjuntos o calcular su intersección y diferencia. Un **multiconjunto** (multiset o bag) admite varias apariciones del mismo elemento. Un **diccionario** o **mapa** asocia cada clave a un valor. Claves distintas pueden compartir el mismo valor.

<mark>Una <u>tabla hash</u> usa una función de dispersión para convertir claves en índices de la tabla. Hay **colisión** cuando dos claves producen el mismo índice.</mark>

| Estrategia | Funcionamiento |
| --- | --- |
| <mark>Encadenamiento</mark> | <mark>Cada cubeta referencia una colección de elementos con el mismo índice.</mark> |
| <mark>Sondeo lineal</mark> | <mark>Explora posiciones consecutivas hasta localizar una disponible.</mark> |
| <mark>Sondeo cuadrático</mark> | <mark>Utiliza desplazamientos cuadráticos según la estrategia.</mark> |
| <mark>Doble dispersión</mark> | <mark>Una segunda función determina el incremento del sondeo.</mark> |

El **direccionamiento abierto** almacena los elementos en la tabla y busca posiciones alternativas mediante sondeo. El **factor de carga** es el número de elementos dividido por el número de posiciones. Con encadenamiento puede superar 1, ya que cada cubeta puede guardar varios elementos.

Buscar, insertar o eliminar cuesta O(1) de media con buena dispersión y carga controlada. En el peor caso puede costar O(n).

![Ejemplo de función hash módulo cinco y resolución de colisiones mediante encadenamiento.](../../recursos/imagenes/tabla-hash-colisiones.svg)

El diagrama muestra la colisión entre 12 y 17. <mark>Con encadenamiento, ambas claves quedan en la cubeta 2</mark>. <mark>Con sondeo lineal, 12 se queda en 2 y 17 pasa a 3</mark>. El factor de carga es 3/5 = 0,6.

## 2. Organizaciones de ficheros

### 2.1. Conceptos y niveles de organización

<mark>Un <u>fichero</u> contiene bytes o registros identificados y gestionados por un sistema de archivos o servicio de almacenamiento.</mark>

| Elemento | Función |
| --- | --- |
| <mark>Campo</mark> | <mark>Unidad de información dentro de un registro.</mark> |
| <mark>Registro lógico</mark> | <mark>Conjunto de campos que representa una unidad de información.</mark> |
| <mark>Clave</mark> | <mark>Campo o combinación de campos que identifica o permite localizar registros.</mark> |
| <mark>Bloque</mark> | <mark>Unidad de transferencia o agrupación física/lógica de datos.</mark> |

La organización de los registros dentro de un fichero no equivale al sistema de archivos (por ejemplo, FAT32, NTFS o ext4) que lo almacena.

### 2.2. Registros, claves y bloqueo

| Tipo de registro | Características |
| --- | --- |
| <mark>Longitud fija</mark> | <mark>Todos los registros ocupan el mismo número de bytes.</mark> |
| <mark>Longitud variable</mark> | <mark>El tamaño varía. Puede indicarse con un campo de longitud o un separador.</mark> |
| <mark>Delimitado</mark> | <mark>Usa caracteres separadores para marcar campos o registros.</mark> |

Si los <mark>registros son de longitud fija y se numeran desde cero</mark>, su posición es <mark>**tamaño de la cabecera + índice × longitud del registro**</mark>. Con cabecera de 80 B y registros de 100 B, el registro 12 empieza en `80 + 12 × 100 = 1280 B`.

Para acceder por número de orden a registros de longitud variable, una tabla de desplazamientos puede almacenar la posición de inicio de cada registro.

El **factor de bloqueo** indica cuántos registros caben en un bloque. Con registros de 100 B que deben almacenarse enteros y bloques de 4096 B sin metadatos, se divide `4096 / 100` y se redondea hacia abajo. Caben 40 registros por bloque. Para guardar 1000 registros se divide `1000 / 40`, con redondeo hacia arriba si hay resto. Hacen falta 25 bloques.

La organización **spanned** permite repartir un registro entre varios bloques, lo que aprovecha mejor el espacio. En **unspanned**, cada registro queda entero en un único bloque.

### 2.3. Organización y modos de acceso

<mark>La <u>organización del fichero</u> determina cómo se almacenan los registros. El **modo de acceso** determina cómo se consultan o modifican.</mark>

| Modo de acceso | Descripción |
| --- | --- |
| <mark>Secuencial</mark> | <mark>Procesamiento de registros en orden, uno tras otro.</mark> |
| <mark>Directo o aleatorio</mark> | <mark>Posicionamiento en un registro o ubicación sin recorrer necesariamente los anteriores.</mark> |
| <mark>Dinámico</mark> | <mark>Combina acceso secuencial y directo cuando la implementación lo admite.</mark> |

#### 2.3.1. Organización secuencial

<mark>Un fichero **secuencial** guarda los registros en orden de llegada o de clave. Con orden por clave, insertar en medio puede exigir reorganizar el fichero.</mark>

Un **fichero montón** (heap file) admite registros sin ordenar por clave y facilita añadirlos al final. Para localizar un registro sin índice puede ser necesario recorrer el fichero.

#### 2.3.2. Organización relativa y por dispersión

La organización **relativa** localiza cada registro por su número de posición. La organización **por dispersión** (hash) aplica una función a la clave para elegir una cubeta. La dispersión agiliza las búsquedas por igualdad. Los índices ordenados facilitan las búsquedas por intervalos.

#### 2.3.3. Organización indexada y secuencial indexada

<mark>En la organización **indexada**, un índice asocia claves a registros o bloques. La **secuencial indexada** mantiene los registros ordenados por clave y añade un índice. Permite recorrer el fichero en orden y localizar un registro por su clave.</mark>

| Tipo de índice | Característica |
| --- | --- |
| <mark>Denso</mark> | <mark>Contiene una entrada por valor de clave o registro, según el diseño.</mark> |
| <mark>Disperso</mark> | <mark>Contiene entradas para una parte de las claves; exige una organización que permita localizar las restantes.</mark> |
| <mark>Primario</mark> | <mark>Asociado habitualmente al orden principal del fichero.</mark> |
| <mark>Secundario</mark> | <mark>Proporciona acceso por una clave distinta del orden principal.</mark> |
| <mark>Multinivel</mark> | <mark>Indexa niveles de índices para reducir accesos.</mark> |

Si un índice disperso guarda las primeras claves de tres bloques (10, 30 y 50), se busca el registro 37 en el bloque que empieza en 30.

#### 2.3.4. ISAM, VSAM y MyISAM

<mark>**ISAM** (Indexed Sequential Access Method) es un método de acceso secuencial indexado. Utiliza áreas de desbordamiento para inserciones y puede requerir reorganización periódica.</mark>

**VSAM** (Virtual Storage Access Method) agrupa métodos de acceso de IBM z/OS.

| Organización VSAM | Característica |
| --- | --- |
| <mark>KSDS (Key-Sequenced Data Set)</mark> | <mark>Registros ordenados por clave, con índice.</mark> |
| <mark>ESDS (Entry-Sequenced Data Set)</mark> | <mark>Orden de incorporación de registros.</mark> |
| <mark>RRDS (Relative Record Data Set)</mark> | <mark>Acceso por número relativo de registro.</mark> |
| <mark>LDS (Linear Data Set)</mark> | <mark>Organización lineal de bytes sin estructura de registros VSAM ordinaria.</mark> |

**MyISAM** es un motor de MySQL que guarda los datos en `.MYD` y los índices en `.MYI`.

### 2.4. Operaciones y tipos de ficheros

Las operaciones habituales son abrir, leer, escribir, localizar, actualizar, eliminar registros y cerrar el fichero. El <mark>**borrado lógico** marca un registro como inactivo</mark> para excluirlo de las consultas. El <mark>**borrado físico** retira el registro y puede liberar su espacio o exigir una reorganización</mark>.

Clasificación funcional: maestros (datos estables), movimientos/transacciones (modificaciones), temporales (procesos intermedios), históricos (estados o eventos pasados).

## 3. Algoritmos

### 3.1. Definición y representación

<mark>Un <u>algoritmo</u> es una secuencia precisa de pasos para resolver un problema. Para cada entrada válida, termina y devuelve el resultado previsto. Un **programa** implementa uno o varios algoritmos en un lenguaje de programación.</mark>

| Representación | Utilidad |
| --- | --- |
| Lenguaje natural | Describe los pasos con palabras. |
| Pseudocódigo | Usa una notación estructurada, independiente del lenguaje de programación. |
| Diagrama de flujo | Muestra los pasos y decisiones de forma gráfica. |
| Código fuente | Expresa los pasos en un lenguaje de programación. |

La **especificación** indica las entradas y salidas. Las **precondiciones** deben cumplirse antes de ejecutar el algoritmo y las **postcondiciones** al terminar correctamente.

### 3.2. Estructuras de control y recursividad

<mark>La **programación estructurada** combina **secuencia** (ejecutar pasos en orden), **selección** (elegir una rama según una condición) e **iteración** (repetir pasos).</mark>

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

El diagrama suma los enteros de 1 a n. Con n = 4, el acumulador toma los valores 1, 3, 6 y 10. Con n = 0, el resultado es 0.

En la **recursividad**, un algoritmo se llama a sí mismo para resolver una versión más pequeña del problema. Para contar los elementos de una lista, el **caso base** devuelve 0 si está vacía. El **caso recursivo** devuelve 1 más el recuento desde el siguiente nodo. Las llamadas pendientes ocupan espacio en la pila.

### 3.3. Complejidad y eficiencia

<mark>La <u>complejidad temporal</u> mide cómo crece el número de operaciones con el tamaño de la entrada. La **complejidad espacial** mide cómo crece la memoria necesaria. El **espacio auxiliar** es la memoria adicional a la que ocupan los datos de entrada.</mark>

| Notación | Interpretación asintótica |
| --- | --- |
| <mark>O(g(n))</mark> | <mark>Cota superior del crecimiento.</mark> |
| <mark>Ω(g(n))</mark> | <mark>Cota inferior.</mark> |
| <mark>Θ(g(n))</mark> | <mark>Cota ajustada, superior e inferior.</mark> |

O, Ω y Θ pueden aplicarse al mejor, al medio y al peor caso. El **coste amortizado** reparte el coste total de una secuencia entre sus operaciones, como al añadir repetidamente elementos a un vector dinámico.

| Crecimiento | Denominación | Ejemplo |
| --- | --- | --- |
| <mark>O(1)</mark> | <mark>Constante</mark> | <mark>Acceso por índice.</mark> |
| <mark>O(log n)</mark> | <mark>Logarítmico</mark> | <mark>Búsqueda binaria.</mark> |
| <mark>O(n)</mark> | <mark>Lineal</mark> | <mark>Recorrido de elementos.</mark> |
| <mark>O(n log n)</mark> | <mark>Lineal-logarítmico (linealítmico)</mark> | <mark>Merge sort.</mark> |
| <mark>O(n²)</mark> | <mark>Cuadrático</mark> | <mark>Comparar pares.</mark> |
| <mark>O(n³)</mark> | <mark>Cúbico</mark> | <mark>Tres bucles anidados de n vueltas.</mark> |
| <mark>O(2^n)</mark> | <mark>Exponencial</mark> | <mark>Recorrer combinaciones binarias.</mark> |
| <mark>O(n!)</mark> | <mark>Factorial</mark> | <mark>Recorrer permutaciones.</mark> |

Cuando cada vuelta tiene coste constante, se puede identificar el crecimiento a partir del número de vueltas.

| Patrón | Número de vueltas o crecimiento |
| --- | --- |
| <mark>Dos bucles de n vueltas, uno tras otro</mark> | <mark>2n vueltas, Θ(n).</mark> |
| <mark>Dos bucles de n vueltas, uno dentro del otro</mark> | <mark>n² vueltas, Θ(n²).</mark> |
| <mark>El bucle interior recorre de 1 hasta el índice del exterior</mark> | <mark>1 + 2 + … + n = n(n+1)/2 vueltas, Θ(n²).</mark> |
| <mark>El valor empieza en 1 y se duplica hasta alcanzar n</mark> | <mark>Θ(log n).</mark> |

### 3.4. Algoritmos de búsqueda

| Algoritmo | Cómo busca | Requisito | Peor caso |
| --- | --- | --- | --- |
| <mark>Lineal o secuencial</mark> | <mark>Comprueba los elementos uno a uno hasta encontrar el valor o agotar la colección.</mark> | <mark>Admite datos sin ordenar.</mark> | <mark>O(n).</mark> |
| <mark>Binaria o dicotómica</mark> | <mark>Compara con el centro y descarta la mitad donde el valor ya no puede estar.</mark> | <mark>Datos ordenados y acceso eficiente por índice, como en un vector.</mark> | <mark>O(log n).</mark> |

<mark>Con datos en orden ascendente, se continúa a la derecha si el objetivo es mayor que el centro y a la izquierda si es menor. Con valores repetidos, la búsqueda habitual puede devolver cualquiera de las coincidencias.</mark>

![Búsqueda binaria del valor 23: primero compara con 15 y descarta la mitad izquierda; después encuentra 23 en el índice 5.](../../recursos/imagenes/busqueda-binaria-intervalos.svg)

Para un vector de `n` elementos con `n ≥ 1`, el máximo es **⌊log₂ n⌋ + 1 pasos** si cada comparación determina si el objetivo es menor, igual o mayor que el centro. Con 31 elementos, son 5 pasos como máximo.

### 3.5. Algoritmos de ordenación

Una <mark>ordenación **estable** mantiene el orden relativo de los elementos con la misma clave</mark>. Una <mark>ordenación **in situ** deja los elementos ordenados en el vector original sin crear otro vector proporcional al tamaño de la entrada</mark> para almacenar los elementos. Para calcular el espacio auxiliar total se incluye la pila de llamadas. Por ejemplo, la partición de Quicksort puede usar espacio constante y su versión recursiva directa llegar a necesitar O(n) de pila en el peor caso.

Por ejemplo, al ordenar `(2, A), (1, B), (2, C)` por su clave numérica, una ordenación estable mantiene `(2, A)` delante de `(2, C)`.

Por operación: intercambio (Exchange Sorts: burbuja, Quicksort, Cocktail sort), selección (Selection Sorts: selección directa, Heapsort), inserción (Insertion Sorts: inserción directa, Shell sort), mezcla (Merge Sorts: Merge sort) y distribución (Distribution Sorts: Counting sort, Radix sort, Bucket sort).

#### 3.5.1. Burbuja, selección e inserción

| Algoritmo | Operación característica |
| --- | --- |
| <mark>Burbuja (bubble sort)</mark> | <mark>Intercambia vecinos desordenados. En orden ascendente, cada pasada lleva el mayor al final del tramo. La versión optimizada acaba cuando una pasada no realiza intercambios.</mark> |
| <mark>Selección directa (selection sort)</mark> | <mark>Busca el menor de los elementos pendientes y lo intercambia con el primero de ese tramo.</mark> |
| <mark>Inserción directa (insertion sort)</mark> | <mark>Coloca el siguiente elemento en el tramo ya ordenado, desplazando los mayores. Conserva el orden relativo de las claves iguales.</mark> |

| Paso | Burbuja | Selección | Inserción |
| --- | --- | --- | --- |
| Inicial | [5, 2, 4, 1] | [5, 2, 4, 1] | [5, 2, 4, 1] |
| Primero | [2, 4, 1, 5] | [1, 2, 4, 5] | [2, 5, 4, 1] |
| Segundo | [2, 1, 4, 5] | [1, 2, 4, 5] | [2, 4, 5, 1] |
| Tercero | [1, 2, 4, 5] | [1, 2, 4, 5] | [1, 2, 4, 5] |

**Cocktail sort** es una variante de burbuja que alterna pasadas en ambos sentidos.

#### 3.5.2. Mezcla y ordenación rápida

**Merge sort** (ordenación por mezcla) divide los elementos en mitades, ordena cada una y las fusiona. Conserva la estabilidad si en los empates toma primero el elemento del tramo izquierdo.

![Descomposición de un vector de cuatro elementos en mitades y mezcla ordenada hasta obtener 1, 2, 5, 7.](../../recursos/imagenes/merge-sort-dividir-mezclar.svg)

**Quicksort** (ordenación rápida) elige un **pivote**, divide los elementos según su relación con él y ordena los tramos resultantes. El diagrama muestra la variante que agrupa los menores, los iguales y los mayores.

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

#### 3.5.3. Heapsort y Shell sort

**Heapsort** construye un montículo de máximos, coloca el mayor al final del tramo y restaura el montículo tras cada extracción.

<mark>**Shell sort** aplica inserción a elementos separados por un salto. Reduce el salto hasta llegar a 1. Su complejidad depende de los saltos elegidos.</mark>

#### 3.5.4. Ordenación por distribución

| Algoritmo | Principio |
| --- | --- |
| <mark>Counting sort</mark> | <mark>Cuenta las apariciones de claves enteras de un rango limitado. Para n elementos y k valores posibles, tarda Θ(n + k).</mark> |
| <mark>Radix sort</mark> | <mark>Ordena por las posiciones de la clave</mark>. <mark>LSD (Least Significant Digit) empieza por la menos significativa y necesita pasadas estables</mark>. <mark>MSD (Most Significant Digit) empieza por la más significativa</mark>. |
| <mark>Bucket sort (Bin sort)</mark> | <mark>Distribuye elementos en cubetas y ordena dentro de cada una.</mark> |

Ejemplo de Radix LSD. Para [21, 12, 11], la pasada por unidades deja [21, 11, 12] porque 21 y 11 conservan su orden. La pasada por decenas deja [11, 12, 21].

#### 3.5.5. Comparación de ordenaciones

| Algoritmo | Mejor caso | Caso medio | Peor caso | Estable | Espacio auxiliar |
| --- | --- | --- | --- | --- | --- |
| <mark>Burbuja optimizada</mark> | <mark>Θ(n)</mark> | <mark>Θ(n²)</mark> | <mark>Θ(n²)</mark> | <mark>Sí</mark> | <mark>O(1)</mark> |
| <mark>Selección</mark> | <mark>Θ(n²)</mark> | <mark>Θ(n²)</mark> | <mark>Θ(n²)</mark> | <mark>No</mark> | <mark>O(1)</mark> |
| <mark>Inserción</mark> | <mark>Θ(n)</mark> | <mark>Θ(n²)</mark> | <mark>Θ(n²)</mark> | <mark>Sí</mark> | <mark>O(1)</mark> |
| <mark>Merge sort</mark> | <mark>Θ(n log n)</mark> | <mark>Θ(n log n)</mark> | <mark>Θ(n log n)</mark> | <mark>Sí</mark> | <mark>O(n)</mark> |
| <mark>Quicksort con partición in situ y recursión directa</mark> | <mark>Θ(n log n)</mark> | <mark>Θ(n log n)</mark> | <mark>Θ(n²)</mark> | <mark>No</mark> | <mark>O(log n) esperado; O(n) peor por la pila</mark> |
| <mark>Heapsort iterativo</mark> | <mark>O(n log n)</mark> | <mark>O(n log n)</mark> | <mark>O(n log n)</mark> | <mark>No</mark> | <mark>O(1)</mark> |

La tabla describe implementaciones habituales sobre vectores con comparaciones de coste constante. Quicksort alcanza el peor caso cuando sus particiones quedan repetidamente muy desequilibradas.

#### 3.5.6. Ordenación interna y externa

<mark>La **ordenación interna** mantiene todos los datos en memoria. Si el fichero no cabe en ella, la **ordenación externa** crea tramos que sí caben, los ordena por separado y los fusiona de manera secuencial en almacenamiento auxiliar.</mark>

| Método de mezcla externa | Organización |
| --- | --- |
| Mezcla directa | Fusiona tramos de longitud prefijada que aumenta en cada pasada. |
| Mezcla natural | Detecta y aprovecha tramos que ya están ordenados. |

### 3.6. Estrategias de diseño de algoritmos

| Estrategia | Principio | Ejemplo |
| --- | --- | --- |
| <mark>Fuerza bruta</mark> | <mark>Explorar directamente las alternativas.</mark> | <mark>Búsqueda lineal.</mark> |
| <mark>Divide y vencerás</mark> | <mark>Dividir en subproblemas y combinar resultados.</mark> | <mark>Merge sort.</mark> |
| <mark>Voraz (greedy)</mark> | <mark>Elegir una alternativa localmente óptima en cada paso.</mark> | <mark>Kruskal.</mark> |
| <mark>Programación dinámica</mark> | <mark>Reutilizar soluciones de subproblemas solapados.</mark> | <mark>Mochila 0/1.</mark> |
| <mark>Vuelta atrás (backtracking)</mark> | <mark>Explorar candidatos y abandonar ramas incompatibles.</mark> | <mark>N reinas.</mark> |
| <mark>Ramificación y poda</mark> | <mark>Descartar ramas mediante cotas de una solución óptima.</mark> | <mark>Problemas de optimización combinatoria.</mark> |
| <mark>Aleatorización</mark> | <mark>Utilizar decisiones aleatorias.</mark> | <mark>Quicksort con pivote aleatorio.</mark> |

<mark>Los algoritmos **Monte Carlo** admiten una probabilidad de error. Los de **Las Vegas** producen un resultado correcto cuando terminan y su tiempo de ejecución puede variar.</mark> En programación dinámica, la **memoización** guarda los resultados cuando se necesitan por primera vez. La **tabulación** empieza por los casos simples y rellena la tabla hasta llegar a la solución.

### 3.7. Algoritmos sobre grafos

#### 3.7.1. Caminos mínimos

| Algoritmo | Aplicación | Condición |
| --- | --- | --- |
| <mark>Dijkstra</mark> | <mark>Distancias desde un origen.</mark> | <mark>Pesos no negativos.</mark> |
| <mark>Bellman-Ford</mark> | <mark>Distancias desde un origen.</mark> | <mark>Admite pesos negativos y detecta ciclos negativos alcanzables.</mark> |
| <mark>Floyd-Warshall</mark> | <mark>Distancias entre todos los pares.</mark> | <mark>Admite pesos negativos; las distancias finitas requieren ausencia de ciclos negativos en los caminos pertinentes.</mark> |
| <mark>A*</mark> | <mark>Camino hacia un objetivo.</mark> | <mark>Combina coste acumulado y heurística.</mark> |

**Dijkstra** parte del origen y elige en cada paso el vértice pendiente con menor distancia provisional. A partir de él revisa si encuentra un camino más corto a sus vecinos. En el grafo del apartado 1.9, el camino A–B–C–D cuesta 2 + 1 + 3 = 6. El camino A–C–D cuesta 5 + 3 = 8.

El algoritmo A* ordena los nodos pendientes por **f(v) = g(v) + h(v)**. `g(v)` es el coste acumulado hasta el nodo y `h(v)` estima lo que queda hasta el objetivo. **Floyd-Warshall** emplea programación dinámica y tarda O(V³) para V vértices.

#### 3.7.2. Árbol de expansión mínima

<mark>Un **árbol de expansión mínima** o **de recubrimiento mínimo** conecta todos los vértices de un grafo no dirigido, ponderado y conexo. Minimiza la suma de los pesos de las aristas que selecciona.</mark>

| Algoritmo | Selección de aristas |
| --- | --- |
| <mark>Prim</mark> | <mark>Amplía un árbol desde un vértice, eligiendo la arista de menor peso que conecta con un vértice aún no incluido.</mark> |
| <mark>Kruskal</mark> | <mark>Considera las aristas en orden creciente de peso y acepta las que no forman ciclos.</mark> |

En el grafo anterior, Prim puede seleccionar A–B (2), B–C (1) y C–D (3). Kruskal selecciona las mismas aristas en orden creciente de peso. El coste total es 6. <mark>Si el grafo no es conexo, se obtiene un bosque de expansión mínima</mark>.

### 3.8. Comprobación de algoritmos

<mark>La **corrección** indica que el resultado cumple la especificación cuando se respetan las precondiciones. Un **invariante de bucle** es una propiedad que se cumple antes de la primera iteración y se conserva al terminar cada vuelta.</mark> En la búsqueda binaria, si el objetivo está presente, alguna coincidencia permanece en el intervalo pendiente.

Las pruebas deben incluir casos normales y casos límite, como un vector vacío, un elemento en un extremo, valores repetidos o un objetivo ausente. Un vector en orden distinto al esperado incumple la precondición de la búsqueda binaria.

## 4. Formatos de información y ficheros

### 4.1. Concepto, identificación y codificación

<mark>Un <u>formato de fichero</u> define cómo se organizan y codifican los datos para que un programa pueda interpretarlos.</mark>

| Concepto | Función |
| --- | --- |
| <mark>Extensión</mark> | <mark>Sufijo convencional del nombre, como .pdf o .png.</mark> |
| <mark>Firma de fichero o número mágico (magic number)</mark> | <mark>Secuencia característica de bytes que ayuda a identificar ciertos formatos aunque cambie la extensión del fichero.</mark> |
| <mark>Tipo de medio (MIME, Multipurpose Internet Mail Extensions)</mark> | <mark>Identifica el tipo de contenido. IANA mantiene el registro de nombres como `application/json`.</mark> |
| <mark>Codificación</mark> | <mark>Representa valores o símbolos mediante bits. UTF-8, por ejemplo, codifica caracteres.</mark> |
| <mark>Contenedor</mark> | <mark>Estructura capaz de incluir distintos componentes o flujos.</mark> |
| <mark>Códec</mark> | <mark>Método de codificación y decodificación, a menudo con compresión.</mark> |

Un formato de **texto** representa el contenido mediante caracteres. Un formato **binario** asigna un significado a los bytes según su posición o estructura. En texto, el fin de línea puede marcarse con **LF** o **CRLF**. El **BOM** (Byte Order Mark) es una marca inicial que indica el orden de los bytes en determinadas codificaciones Unicode.

| Formato | Tipo de medio habitual | Firma inicial representativa |
| --- | --- | --- |
| PDF | `application/pdf` | `%PDF-` |
| PNG | `image/png` | `89 50 4E 47 0D 0A 1A 0A` en hexadecimal. |
| GIF | `image/gif` | `GIF87a` o `GIF89a` |
| JPEG | `image/jpeg` | `FF D8` en hexadecimal. |
| ZIP | `application/zip` | `50 4B 03 04` en hexadecimal (cabecera local habitual). |
| SVG | `image/svg+xml` | Sin firma binaria única obligatoria. |
| HTML | `text/html` | Sin firma binaria única obligatoria. |
| JavaScript | `text/javascript` | Sin firma binaria única obligatoria. |

DOCX, ODT, EPUB, JAR y APK suelen usar ZIP como paquete. Para distinguirlos, se examina su contenido interno.

### 4.2. Formatos de texto y datos estructurados

<mark>La **serialización** convierte una estructura de datos en una representación que se puede guardar o transmitir. La **deserialización** reconstruye los datos a partir de esa representación.</mark>

**TXT** identifica ficheros de texto plano. **INI** y **TOML** se usan para la configuración mediante pares clave-valor organizados en grupos.

#### 4.2.1. CSV

<mark>**CSV** (Comma-Separated Values) representa tablas en texto</mark>. El <mark>RFC 4180 describe la coma como separador, CRLF como salto de línea entre registros y la cabecera como opcional</mark>. <mark>Si un campo contiene comas, comillas dobles o un salto de línea, se encierra entre comillas dobles</mark>. Cada comilla doble del contenido se escribe dos veces. En **TSV**, el separador es el tabulador.

```csv
id,nombre,activo
1,Ana,true
```

#### 4.2.2. JSON

**JSON** (JavaScript Object Notation, RFC 8259) se usa para intercambiar datos, por ejemplo, en API. Admite objetos con nombres entre comillas dobles, arrays ordenados, números, cadenas, booleanos y `null`.

```json
[
  {
    "id": 1,
    "nombre": "Ana",
    "activo": true
  }
]
```

El estándar excluye los comentarios, las comas finales, `NaN` e `Infinity`, y exige UTF-8 para el intercambio entre sistemas abiertos. **JSON Schema** permite declarar las propiedades, tipos y restricciones esperados.

#### 4.2.3. XML

<mark>**XML** (Extensible Markup Language) es un lenguaje de marcado sensible a mayúsculas</mark>. Un documento <mark>**bien formado** respeta la sintaxis de XML</mark>. Un documento <mark>**válido** satisface además la DTD o el esquema aplicable</mark>. La [sintaxis de XML y sus espacios de nombres](../bloque-03-desarrollo-de-sistemas/tema-07.md#5-xml-sintaxis-y-namespaces) se aplican al desarrollo web.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<usuarios>
  <usuario id="1">
    <nombre>Ana</nombre>
    <activo>true</activo>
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

#### 4.2.4. YAML

**YAML** se usa en ficheros de configuración. Admite mapeos, secuencias y valores escalares. Usa espacios de sangría para representar la jerarquía.

```yaml
- id: 1
  nombre: Ana
  activo: true
```

### 4.3. Formatos documentales y ofimáticos

#### 4.3.1. Documentos y publicaciones

| Formato | Característica |
| --- | --- |
| <mark>RTF</mark> | <mark>Texto enriquecido mediante palabras y símbolos de control.</mark> |
| <mark>HTML</mark> | <mark>Marcado para documentos web, con estructura semántica.</mark> |
| <mark>Markdown</mark> | <mark>Marcado ligero para texto estructurado.</mark> |
| <mark>PDF (ISO 32000)</mark> | <mark>Conserva el diseño de página del documento.</mark> |
| <mark>EPUB</mark> | <mark>Publicaciones electrónicas empaquetadas, con contenido web y metadatos.</mark> |

| Variante de PDF | Finalidad |
| --- | --- |
| <mark>PDF/A (ISO 19005)</mark> | <mark>Archivo y conservación a largo plazo.</mark> |
| <mark>PDF/E (ISO 24517)</mark> | <mark>Intercambio de documentación de ingeniería.</mark> |
| <mark>PDF/UA (ISO 14289)</mark> | <mark>Accesibilidad.</mark> |
| <mark>PDF/X (ISO 15930)</mark> | <mark>Intercambio gráfico para la impresión profesional.</mark> |

#### 4.3.2. Formatos ofimáticos

| Familia | Documentos | Hojas de cálculo | Presentaciones |
| --- | --- | --- | --- |
| <mark>OpenDocument (ODF)</mark> | <mark>ODT</mark> | <mark>ODS</mark> | <mark>ODP</mark> |
| <mark>Office Open XML (OOXML)</mark> | <mark>DOCX</mark> | <mark>XLSX</mark> | <mark>PPTX</mark> |
| <mark>Formatos binarios históricos de Office</mark> | <mark>DOC</mark> | <mark>XLS</mark> | <mark>PPT</mark> |

ODF (ISO/IEC 26300) y OOXML (ISO/IEC 29500 y ECMA-376) suelen empaquetar documentos XML y otros recursos en ZIP. **DOCM**, **XLSM** y **PPTM** admiten macros.

| Familia | Otras extensiones |
| --- | --- |
| Word | DOTX (plantilla), DOTM (plantilla con macros). |
| Excel | XLTX (plantilla), XLTM (plantilla con macros), XLSB (libro binario). |
| PowerPoint | POTX/POTM (plantillas), PPSX/PPSM (presentaciones de ejecución directa, la segunda habilitada para macros). |
| OpenDocument | OTT (plantilla de texto), OTS (plantilla de hoja de cálculo), OTP (plantilla de presentación), ODG (dibujo), ODF (fórmula), ODB (base de datos), ODI (imagen), ODC (gráfico), OTH (plantilla HTML). |

Los formatos binarios históricos DOC, XLS y PPT suelen usar el contenedor OLE/CFB.

### 4.4. Formatos de imagen

<mark>Una imagen **rasterizada** se compone de píxeles. Una imagen **vectorial** describe formas mediante elementos geométricos y puede escalarse manteniendo sus contornos.</mark>

| Formato | Características |
| --- | --- |
| <mark>BMP</mark> | <mark>Imagen rasterizada, sin compresión o con variantes como RLE.</mark> |
| <mark>JPEG (Joint Photographic Experts Group) / JPG</mark> | <mark>Compresión normalmente con pérdida, adecuada para fotografía; JPEG 2000 admite pérdida o ausencia de pérdida.</mark> |
| <mark>PNG (Portable Network Graphics)</mark> | <mark>Compresión sin pérdida, transparencia alfa y animación mediante APNG (Animated PNG).</mark> |
| <mark>GIF</mark> | <mark>Paleta de hasta 256 colores por tabla; compresión LZW sin pérdida, animaciones y transparencia limitada.</mark> |
| <mark>TIFF</mark> | <mark>Formato flexible, multipágina y con diferentes métodos de compresión.</mark> |
| <mark>WebP</mark> | <mark>Admite compresión con o sin pérdida, transparencia y animación.</mark> |
| <mark>AVIF</mark> | <mark>Formato basado en codificación de imagen AV1; admite distintas profundidades y transparencia.</mark> |
| <mark>SVG (Scalable Vector Graphics)</mark> | <mark>Formato vectorial basado en XML, escalable.</mark> |

El modo habitual de **JPEG-1** (ISO/IEC 10918-1, UIT-T T.81) usa la transformada discreta del coseno (DCT) y descarta información al cuantificar. El estándar también contempla un modo sin pérdida.

**Exif** guarda metadatos de captura como la fecha, la cámara y, en ocasiones, la ubicación.

### 4.5. Formatos de audio y vídeo

<mark>Un archivo **MP4** puede contener vídeo codificado con H.264 y audio codificado con AAC. MP4 es el contenedor. H.264 y AAC son los códecs de sus pistas.</mark>

#### 4.5.1. Audio

| Formato de audio | Características |
| --- | --- |
| WAV | Contenedor RIFF de audio; frecuente con PCM sin compresión. |
| MP3 (MPEG-1/2 Audio Layer III) | Codificación de audio con pérdida. Las etiquetas ID3 guardan metadatos como el título o el intérprete. |
| AAC (Advanced Audio Coding) | Codificación de audio habitualmente con pérdida. |
| FLAC (Free Lossless Audio Codec) | Compresión de audio sin pérdida. |
| ALAC (Apple Lossless Audio Codec) | Compresión de audio sin pérdida. |
| AC-3 | Dolby Digital con pérdida; admite audio multicanal. |
| Opus y Vorbis | Códecs con pérdida, utilizados entre otros en contenedores Ogg. |
| Ogg | Contenedor que puede transportar Vorbis, Opus u otros flujos. |
| M4A | Extensión habitual de contenedores MPEG-4 de audio, con AAC o ALAC entre otros. |
| M4B | Extensión utilizada habitualmente para audiolibros en contenedor MPEG-4. |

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

Entre los códecs de vídeo están **H.264/AVC** (Advanced Video Coding), **H.265/HEVC** (High Efficiency Video Coding), **H.266/VVC** (Versatile Video Coding), **VP8**, **VP9** y **AV1**. DivX y Xvid se asocian históricamente con MPEG-4 Parte 2.

### 4.6. Compresión y empaquetado

<mark>La <u>compresión</u> busca reducir el tamaño. La compresión **sin pérdida** permite reconstruir el original. La compresión **con pérdida** descarta parte de la información. El **empaquetado** agrupa ficheros y el **cifrado** protege su confidencialidad.</mark>

| Técnica | Principio |
| --- | --- |
| <mark>RLE (Run-Length Encoding)</mark> | <mark>Representa repeticiones consecutivas mediante valor y longitud.</mark> |
| <mark>Huffman</mark> | <mark>Asigna códigos de longitud variable según frecuencias.</mark> |
| <mark>LZ77 / LZ78</mark> | <mark>Explotan secuencias repetidas mediante referencias o diccionarios.</mark> |
| <mark>LZW</mark> | <mark>Construye un diccionario de secuencias; derivado de LZ78.</mark> |
| <mark>DEFLATE</mark> | <mark>Combina referencias LZ77 y codificación Huffman.</mark> |

Por ejemplo, RLE representa `AAAABBBCC` como `(A, 4), (B, 3), (C, 2)`.

| Formato | Función |
| --- | --- |
| <mark>ZIP</mark> | <mark>Empaquetado de varios ficheros y compresión individual opcional.</mark> |
| <mark>TAR</mark> | <mark>Agrupación de archivos y metadatos; no comprime por sí mismo.</mark> |
| <mark>GZIP</mark> | <mark>Compresión de flujos, normalmente mediante DEFLATE.</mark> |
| <mark>TAR.GZ</mark> | <mark>Empaquetado TAR seguido de compresión GZIP.</mark> |
| <mark>7z</mark> | <mark>Contenedor de archivo con métodos de compresión como LZMA/LZMA2.</mark> |
| <mark>RAR</mark> | <mark>Formato de archivo comprimido con diferentes métodos.</mark> |
| <mark>XZ</mark> | <mark>Contenedor de compresión que habitualmente utiliza LZMA2.</mark> |

Si un fichero pasa de 100 MB a 25 MB, la razón de compresión es 4 a 1. El resultado ocupa el 25 % del tamaño original, una reducción del 75 %.

### 4.7. Formatos ejecutables, paquetes y datos binarios

#### 4.7.1. Ejecutables y código

| Formato | Uso |
| --- | --- |
| <mark>PE (Portable Executable)</mark> | <mark>Ejecutables y bibliotecas de Windows; .exe, .dll.</mark> |
| <mark>ELF (Executable and Linkable Format)</mark> | <mark>Ejecutables, objetos y bibliotecas en Linux y otros sistemas.</mark> |
| <mark>Mach-O</mark> | <mark>Ejecutables y bibliotecas en plataformas Apple.</mark> |
| <mark>JAR</mark> | <mark>Paquete ZIP de clases y recursos Java, con manifiesto cuando procede.</mark> |
| <mark>SWF</mark> | <mark>Formato histórico de contenido Flash; admite gráficos vectoriales, animaciones, imágenes rasterizadas, sonido y código ActionScript.</mark> |

Ejecutable: código, datos, enlace y metadatos. Script: intérprete; bytecode: posible máquina virtual.

#### 4.7.2. Paquetes de distribución e instalación

| Formato | Entorno y función |
| --- | --- |
| <mark>MSI</mark> | <mark>Paquete de Windows Installer.</mark> |
| <mark>PKG</mark> | <mark>Paquete de instalación de macOS.</mark> |
| <mark>DMG</mark> | <mark>Imagen de disco de macOS; puede contener instaladores o aplicaciones.</mark> |
| <mark>DEB</mark> | <mark>Paquete de Debian y derivados.</mark> |
| <mark>RPM</mark> | <mark>Paquete de software de la familia RPM.</mark> |
| <mark>APK</mark> | <mark>Paquete instalable de Android.</mark> |
| <mark>AAB</mark> | <mark>Android App Bundle; permite generar APK adecuados al dispositivo, pero no es directamente instalable.</mark> |
| <mark>IPA</mark> | <mark>Paquete de aplicaciones para iOS y plataformas compatibles.</mark> |

#### 4.7.3. Formatos de datos estructurados binarios

| Formato | Uso |
| --- | --- |
| SQLite | Fichero de base de datos relacional embebida. |
| Parquet | Formato columnar para datos analíticos. |
| Avro | Serialización de datos basada en esquemas. |
| Protocol Buffers | Serialización binaria basada en definiciones de mensajes. |

<mark>En un formato **por filas**, se guardan juntos los campos de cada registro. Un formato **columnar** agrupa los valores de un mismo campo y permite leer solo las columnas que necesita una consulta.</mark>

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
| CER / CRT | Extensiones habituales para almacenar un certificado X.509. |
| P12 / PFX | Contenedor PKCS #12. Puede reunir certificados y claves privadas, y admite protección por contraseña. |
| DER (Distinguished Encoding Rules) | Codificación binaria de estructuras ASN.1, utilizada, por ejemplo, en certificados. |
| PEM (Privacy-Enhanced Mail) | Representación de texto con delimitadores y datos Base64, habitual para certificados y claves. |

### 4.9. Formatos de información geográfica

<mark>Shapefile: formato geográfico vectorial; `.shp` geometría, `.shx` índice, `.dbf` atributos.</mark>

KML (Keyhole Markup Language): estándar XML de OGC (Open Geospatial Consortium) para puntos, trayectorias, polígonos y anotaciones. KMZ: KML en ZIP con recursos opcionales.

### 4.10. Interoperabilidad, integridad y conservación

<mark>Un **formato abierto** tiene una especificación accesible. Esto ayuda a que distintas aplicaciones puedan leerlo y facilita la conservación de los datos.</mark>

| Mecanismo | Objetivo |
| --- | --- |
| Validación de formato | Comprobar la estructura conforme a sus reglas. |
| Suma de comprobación / CRC | Detectar alteraciones accidentales según el mecanismo. |
| Resumen criptográfico | Generar una huella para comprobar integridad frente a un valor confiable. |
| Firma digital | Vincular datos a una clave de firma y permitir verificar autenticidad e integridad según el sistema. |
| Metadatos | Describir origen, estructura, características o gestión de los datos. |

**Base64** representa datos binarios como texto.

Conservación: formatos documentados, validación periódica, copias verificadas y migración controlada.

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
- [ISO — ISO 24517-1, PDF/E para documentación de ingeniería](https://www.iso.org/es/contents/data/standard/04/22/42274.html).
- [RFC Editor — RFC 1951, DEFLATE](https://www.rfc-editor.org/rfc/rfc1951).
- [RFC Editor — RFC 1952, GZIP](https://www.rfc-editor.org/rfc/rfc1952).
- [RFC Editor — RFC 4648, Base16, Base32 y Base64](https://www.rfc-editor.org/rfc/rfc4648).
- [Library of Congress — Sustainability of Digital Formats](https://www.loc.gov/preservation/digital/formats/).
- [Proyecto file — Manual de firmas de fichero (magic)](https://github.com/file/file/blob/master/doc/magic.man).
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
- [Microsoft Learn — Referencia de formatos de Office](https://learn.microsoft.com/en-us/office/compatibility/office-file-format-reference).
- [NIST — Ordenación in situ](https://xlinux.nist.gov/dads/HTML/inplacesort.html).
- [NIST — Radix sort](https://xlinux.nist.gov/dads/HTML/radixsort.html).
- [NIST: Dictionary of Algorithms and Data Structures, 2-3-4 tree](https://xlinux.nist.gov/dads/HTML/two34tree.html).
- [Esri: formato Shapefile](https://support.esri.com/es-es/gis-dictionary/shapefile).
- [NIST: Dictionary of Algorithms and Data Structures, double-ended queue](https://xlinux.nist.gov/dads/HTML/deque.html).
- [UIT-T — T.81, compresión de imágenes fijas](https://www.itu.int/itu-t/recommendations/rec.aspx?lang=es&rec=2633).
- [OGC — KML](https://www.ogc.org/standard/kml/).
- [MIT OpenCourseWare — Graph Theory III: recorridos y matrices de adyacencia](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/resources/lecture-10-graph-theory-iii/index.html).
