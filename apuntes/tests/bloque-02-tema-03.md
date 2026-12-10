# Test II.3. Tipos abstractos y estructuras de datos. Organizaciones de ficheros. Algoritmos. Formatos de información y ficheros.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** Se desea validar que un XML respeta una estructura y que sus valores pertenecen a los tipos exigidos. Identifique la tecnología con la que se definen esas reglas.

- a) XPath.
- b) CSS.
- c) XSD.
- d) XSLT.

**2.** ¿Qué organización VSAM permite acceder a los registros mediante su número relativo?

- a) RRDS.
- b) ESDS.
- c) KSDS.
- d) LDS.

**3.** Un grafo no dirigido contiene las aristas A-B, A-C, B-D y C-E. Si BFS empieza en A y visita vecinos por orden alfabético, ¿qué secuencia obtiene?

- a) A, B, D, C, E.
- b) A, D, B, E, C.
- c) A, B, C, D, E.
- d) A, C, E, B, D.

**4.** ¿Cuál de los siguientes formatos de audio utiliza compresión sin pérdida?

- a) MP3.
- b) Opus.
- c) AAC.
- d) FLAC.

**5.** Un algoritmo separa el problema en otros más pequeños, resuelve cada uno recursivamente y combina las soluciones. Señale la estrategia utilizada.

- a) Voraz.
- b) Búsqueda lineal.
- c) Sondeo lineal.
- d) Divide y vencerás.

**6.** En A*, sea `g(v)` el coste acumulado hasta `v` y `h(v)` la estimación del coste restante. Indique la expresión con la que se ordena la frontera.

- a) f(v)=g(v)+h(v).
- b) f(v)=g(v)².
- c) f(v)=h(v)−g(v).
- d) f(v)=g(v)×h(v).

**7.** ¿Qué formato de datos está diseñado para almacenamiento columnar y consultas analíticas?

- a) PKCS #12.
- b) Apache Parquet.
- c) vCard.
- d) CSV como formato columnar binario.

**8.** ¿Cuál es la complejidad temporal en el peor caso de merge sort convencional?

- a) Θ(log n).
- b) Θ(n log n).
- c) Θ(n²).
- d) Θ(n).

**9.** Para guardar certificados junto con sus claves privadas en un contenedor protegido, habitualmente `.p12` o `.pfx`, se utiliza:

- a) CSV.
- b) DER como contenedor obligatorio de varias claves privadas.
- c) PKCS #10.
- d) PKCS #12.

**10.** En inserción directa ascendente, partiendo de [4, 7, 2, 6], ¿cuál es el estado tras insertar el elemento inicialmente situado en el índice 2 (numeración desde cero)?

- a) [4, 2, 7, 6].
- b) [2, 4, 7, 6].
- c) [4, 7, 6, 2].
- d) [2, 4, 6, 7].

**11.** Sobre una cola FIFO vacía se ejecuta enqueue(8), enqueue(3), dequeue(), enqueue(5), enqueue(1). ¿Qué devuelve la siguiente extracción?

- a) 5.
- b) 1.
- c) 3.
- d) 8.

**12.** En una cola circular de capacidad 8 con índices desde cero, el índice de escritura señala la posición libre 6. Si se insertan tres elementos sin desbordamiento, ¿qué índice de escritura queda?

- a) 0.
- b) 1.
- c) 2.
- d) 9.

**13.** Respecto a YAML, señale la respuesta correcta:

- a) No admite secuencias.
- b) Es un subconjunto binario de XML.
- c) Las claves se escriben obligatoriamente entre comillas dobles.
- d) La indentación es significativa y no se emplean tabuladores para indentar.

**14.** Dos registros quedan empatados al ordenar un fichero por clave. Indique qué garantiza una ordenación estable en este caso.

- a) Mantiene todos los registros en sus posiciones iniciales.
- b) Garantiza un espacio auxiliar constante.
- c) Garantiza una complejidad O(n log n) en el peor caso.
- d) Conserva el orden relativo de registros con claves iguales.

**15.** Al generar candidatos parciales, un algoritmo retrocede en cuanto la rama actual incumple una restricción. Identifique la técnica.

- a) Búsqueda binaria.
- b) Counting sort.
- c) Backtracking.
- d) Sondeo cuadrático.

**16.** En un grafo simple no dirigido con 9 vértices, ¿cuántas aristas puede haber como máximo?

- a) 72.
- b) 36.
- c) 81.
- d) 45.

**17.** ¿Qué formato raster utiliza compresión LZW sin pérdida y una tabla de hasta 256 colores?

- a) GIF.
- b) JPEG.
- c) BMP sin comprimir.
- d) PNG.

**18.** ¿Cuántos nodos tiene un árbol binario perfecto de altura 4, medida en aristas?

- a) 16.
- b) 32.
- c) 15.
- d) 31.

**19.** En el grafo no dirigido con AB=4, AC=2, CB=1, BD=3 y CD=7, ¿cuánto pesa un árbol de expansión mínima?

- a) 10.
- b) 6.
- c) 9.
- d) 7.

**20.** En relación con un archivo KMZ, señale la descripción correcta.

- a) Un paquete ZIP con un documento KML y posibles recursos asociados.
- b) Un ejecutable de Windows.
- c) Un índice binario de Shapefile.
- d) Un formato de audio comprimido sin pérdida.

**21.** Al recorrer un grafo por niveles con BFS, se necesita una estructura auxiliar para guardar los vértices descubiertos que quedan por visitar. Indique cuál.

- a) Montículo máximo.
- b) Tabla hash como sustituto de la frontera.
- c) Pila LIFO.
- d) Cola FIFO.

**22.** Una bicola de entrada restringida permite:

- a) Insertar por un extremo y extraer por ambos.
- b) Insertar y extraer desde el mismo extremo, con el otro cerrado a ambas operaciones.
- c) Insertar por ambos extremos y extraer por uno.
- d) Extraer por prioridad, independientemente del extremo de inserción.

**23.** En un árbol B de orden 6, definido como máximo número de hijos, ¿cuántas claves puede contener como máximo un nodo?

- a) 5.
- b) 12.
- c) 6.
- d) 3.

**24.** ¿Cuál es la cota temporal ajustada (Θ) de eliminar un nodo conocido de una lista doblemente enlazada, manteniendo las referencias necesarias a sus extremos?

- a) Θ(log n).
- b) Θ(n log n).
- c) Θ(1).
- d) Θ(n).

**25.** Señale la afirmación que describe qué especifica un tipo abstracto de datos frente a una estructura de datos concreta.

- a) Es una estructura que carece de operaciones.
- b) Define el comportamiento de las operaciones sin imponer su representación interna.
- c) Exige una implementación mediante nodos enlazados.
- d) Define la disposición física de los bytes con los que se representa cada elemento.

**26.** Para justificar la corrección de un bucle se formula un invariante. Señale la afirmación que lo describe.

- a) Una condición que se comprueba al finalizar el bucle.
- b) Una propiedad que se cumple antes de la primera iteración y se conserva al terminar cada iteración.
- c) Una magnitud que disminuye en cada iteración y sirve para demostrar la terminación.
- d) Una condición que decide si se ejecuta otra iteración.

**27.** En el ABB obtenido al insertar 20, 10, 30, 5, 15, 25, ¿cuál es el postorden?

- a) 5, 10, 15, 20, 25, 30.
- b) 20, 10, 30, 5, 15, 25.
- c) 5, 15, 10, 25, 30, 20.
- d) 20, 10, 5, 15, 30, 25.

**28.** ¿Qué extensión identifica habitualmente una presentación OpenDocument?

- a) .odg.
- b) .ods.
- c) .odp.
- d) .odt.

**29.** Se necesita almacenar registros sin ordenarlos por clave y poder incorporarlos al final. Indique la organización de fichero que responde a ese criterio.

- a) Heap file.
- b) Secuencial indexada por clave.
- c) KSDS.
- d) Árbol heap binario.

**30.** ¿Cuál es la cota temporal ajustada (Θ) de construir un montículo binario con n elementos mediante el ajuste de abajo arriba?

- a) Θ(1).
- b) Θ(n²).
- c) Θ(log n).
- d) Θ(n).

**31.** Un buscador debe recuperar las cadenas que comienzan por un prefijo dado. Entre las siguientes, seleccione la estructura más adecuada.

- a) Pila.
- b) Tabla hash sin índice adicional.
- c) Montículo máximo.
- d) Trie.

**32.** ¿Qué diferencia existe entre TAR y GZIP?

- a) GZIP empaqueta directorios sin compresión; TAR cifra los ficheros.
- b) Ambos son formatos de ejecutables.
- c) TAR empaqueta ficheros; GZIP comprime un flujo de datos.
- d) TAR aplica DEFLATE a los datos y GZIP empaqueta su resultado.

**33.** Una matriz de 4 filas y 6 columnas se almacena por filas, sin relleno, con índices desde cero y elementos de 4 bytes. ¿Qué desplazamiento tiene A[2,3]?

- a) 56 bytes.
- b) 72 bytes.
- c) 44 bytes.
- d) 60 bytes.

**34.** Para obtener un árbol de expansión mínima se examinan las aristas de menor a mayor peso y se descartan las que cerrarían un ciclo. El algoritmo aplicado es:

- a) Dijkstra.
- b) Ford-Fulkerson.
- c) Bellman-Ford.
- d) Kruskal.

**35.** ¿Qué caracteriza un índice secundario?

- a) Sustituye físicamente todos los registros del fichero.
- b) Indexa la clave de la que depende el orden de los registros.
- c) Proporciona acceso por una clave distinta del orden principal del fichero.
- d) Solo puede tener una entrada.

**36.** Un algoritmo debe visitar los vértices alcanzables desde un origen en orden de distancia, medida en número de aristas. El grafo no está ponderado. ¿Qué método debe usar?

- a) Recorrido en profundidad (DFS).
- b) Ordenación topológica.
- c) Recorrido inorden.
- d) Recorrido en anchura (BFS).

**37.** Una búsqueda binaria iterativa sobre [2, 5, 9, 14, 18, 21, 29] busca 21, tomando el punto medio inferior. ¿Qué valores compara sucesivamente?

- a) 14, 18, 21.
- b) 18, 21.
- c) 14, 21.
- d) 9, 21.

**38.** Un ABB vacío recibe, por orden, las claves 20, 10, 30, 5, 15, 25. ¿Cuál es su preorden?

- a) 5, 15, 10, 25, 30, 20.
- b) 5, 10, 15, 20, 25, 30.
- c) 20, 10, 30, 5, 15, 25.
- d) 20, 10, 5, 15, 30, 25.

**39.** ¿Qué combinación de algoritmos caracteriza a DEFLATE?

- a) AES y CRC-32.
- b) LZ77 y Huffman.
- c) RLE y SHA-256.
- d) LZW y RSA.

**40.** Identifique el formato vectorial cuya representación se basa en XML.

- a) SVG.
- b) JPEG.
- c) PNG.
- d) GIF.

**41.** ¿Cuál de los siguientes es un contenedor multimedia y no un códec de vídeo?

- a) H.264.
- b) Matroska (MKV).
- c) VP9.
- d) AV1.

**42.** En un índice disperso con claves iniciales de bloque 100, 200 y 300, ¿qué bloque debe examinarse para buscar la clave 275?

- a) El asociado a 200.
- b) Ninguno, por no existir la clave exacta en el índice.
- c) El asociado a 100.
- d) El asociado a 300.

**43.** Un fichero tiene la firma hexadecimal 89 50 4E 47 0D 0A 1A 0A. ¿Qué formato indica esa firma?

- a) GIF.
- b) ZIP.
- c) JPEG.
- d) PNG.

**44.** En una tabla hash de tamaño 11 con h(k)=k módulo 11, se insertan 14, 25 y 36 mediante sondeo lineal sin borrados. ¿Dónde queda 36?

- a) 4.
- b) 6.
- c) 5.
- d) 3.

**45.** ¿Cuál es el máximo número de comparaciones con elementos en una búsqueda binaria convencional sobre un vector ordenado de 31 elementos, considerando una comparación de tres vías por iteración?

- a) 31.
- b) 5.
- c) 6.
- d) 4.

**46.** ¿Qué característica de los árboles B+ facilita las búsquedas por intervalos?

- a) Los datos están en la raíz y las hojas contienen las claves separadoras.
- b) Los nodos se organizan por orden de inserción sin claves.
- c) Las hojas se sitúan a profundidades diferentes.
- d) Las hojas suelen estar enlazadas y contienen las entradas de datos o sus referencias.

**47.** Un fichero debe ordenarse, pero su tamaño impide cargarlo completo en memoria. Señale la estrategia de ordenación externa adecuada.

- a) Generar tramos ordenados y fusionarlos secuencialmente.
- b) Utilizar una pila de tamaño fijo sin almacenamiento externo.
- c) Aplicar búsqueda binaria sin ordenar.
- d) Aplicar selección directa tras cargar el fichero completo en RAM.

**48.** Un AVL vacío recibe las claves 50, 30 y 40 en ese orden. ¿Qué operación restaura el equilibrio?

- a) Rotación izquierda en 30 y después derecha en 50.
- b) Rotación derecha simple en 50.
- c) Rotación derecha en 30 y después izquierda en 50.
- d) Rotación izquierda simple en 50.

**49.** Un fichero tiene una cabecera de 128 bytes y registros fijos de 80 bytes numerados desde cero. ¿Dónde comienza el registro 9?

- a) 800 bytes.
- b) 720 bytes.
- c) 848 bytes.
- d) 928 bytes.

**50.** Para obtener de menor a mayor las claves distintas de un árbol binario de búsqueda, debe utilizarse el recorrido:

- a) Postorden.
- b) Inorden.
- c) Por niveles.
- d) Preorden.

**51.** ¿Qué inconveniente caracteriza a una organización por dispersión frente a un índice ordenado B+?

- a) Impide almacenar registros de longitud fija.
- b) No favorece consultas por intervalo de claves.
- c) Las búsquedas por igualdad requieren leer todo el fichero en orden.
- d) No permite búsquedas por igualdad.

**52.** ¿Qué organización resulta adecuada para recorrer masivamente registros ordenados por clave sin mantener un índice adicional?

- a) Montón sin orden.
- b) Por dispersión sin orden.
- c) Relativa con posiciones aleatorias.
- d) Secuencial ordenada.

**53.** Aplique el primer paso de selección directa ascendente a `[8, 4, 6, 2, 5]`, intercambiando el mínimo con la primera posición. Seleccione el estado resultante.

- a) [2, 4, 6, 8, 5].
- b) [4, 8, 6, 2, 5].
- c) [2, 8, 4, 6, 5].
- d) [4, 6, 2, 5, 8].

**54.** ¿Qué extensión corresponde a una plantilla de hoja de cálculo Excel habilitada para macros?

- a) .xlsx.
- b) .xltm.
- c) .xlsb.
- d) .xltx.

**55.** Antes de realizar una búsqueda binaria convencional sobre un vector, indique la condición que debe cumplir el vector.

- a) Que esté ordenado según el criterio de comparación.
- b) Que el número de elementos sea potencia de dos.
- c) Que no contenga elementos duplicados.
- d) Que todas las claves sean números enteros positivos.

**56.** ¿Qué método histórico utiliza áreas de desbordamiento y puede requerir reorganización periódica tras inserciones?

- a) ISAM.
- b) LDS.
- c) FIFO.
- d) SANE.

**57.** ¿Cuál de los siguientes textos es JSON válido conforme a RFC 8259?

- a) `{"id":1,"activo":true,}`
- b) `{"id":1,"activo":true}`
- c) `{'id':1,'activo':true}`
- d) `{"id":1,"activo":True}`

**58.** ¿Qué significa que una organización de registros sea spanned?

- a) Cada registro debe ocupar exactamente un bloque.
- b) Los registros deben almacenarse en orden de clave.
- c) Un registro puede ocupar partes de varios bloques.
- d) Cada bloque admite una sola clave de búsqueda.

**59.** En cuanto al funcionamiento de Shell sort, señale la afirmación correcta.

- a) Distribuye claves mediante una función hash.
- b) Selecciona pivotes aleatorios recursivamente.
- c) Divide los datos en mitades y las fusiona una vez ordenadas.
- d) Realiza inserciones en subsecuencias separadas por incrementos decrecientes.

**60.** Según RFC 4180, ¿cómo se escribe un único campo CSV que contiene el texto `Madrid, "España"`, con la coma y las comillas tal como aparecen?

- a) `"Madrid, "España""`
- b) `Madrid, ""España""`
- c) `'Madrid, "España"'`
- d) `"Madrid, ""España"""`

**61.** Se elimina una clave de un ABB sustituyéndola por su sucesor inorden. Si el nodo tiene dos hijos, ¿qué clave se selecciona?

- a) La raíz del árbol.
- b) La máxima del subárbol derecho.
- c) La mínima del subárbol izquierdo.
- d) La mínima del subárbol derecho.

**62.** Un vector comienza en la dirección 2000, sus índices empiezan en 0 y cada elemento ocupa 8 bytes. ¿Dónde comienza el elemento de índice 7?

- a) 2064.
- b) 2007.
- c) 2048.
- d) 2056.

**63.** ¿Qué algoritmo de ordenación convencional sobre vectores tarda Θ(n) al recibir n claves distintas ya ordenadas de menor a mayor?

- a) Inserción directa.
- b) Merge sort clásico sin optimización.
- c) Heapsort clásico.
- d) Selección directa clásica.

**64.** En un min-heap representado por un vector con índices desde cero, ¿qué índices tienen los hijos del nodo de índice 4, si existen?

- a) 8 y 9.
- b) 10 y 11.
- c) 2 y 3.
- d) 9 y 10.

**65.** ¿Cuál es el factor de carga de una tabla hash con 60 entradas y 80 posiciones?

- a) 0,60.
- b) 0,75.
- c) 1,33.
- d) 0,25.

**66.** Una matriz de 4 filas y 6 columnas se almacena por columnas, sin relleno, con índices desde cero y elementos de 4 bytes. ¿Qué desplazamiento tiene A[2,3]?

- a) 56 bytes.
- b) 60 bytes.
- c) 48 bytes.
- d) 64 bytes.

**67.** Indique la notación que expresa una cota asintótica ajustada, tanto superior como inferior.

- a) Θ.
- b) Ω.
- c) o.
- d) O.

**68.** ¿Qué extensión corresponde al índice de geometrías del conjunto básico Shapefile?

- a) .dbf.
- b) .shp.
- c) .shx.
- d) .kml.

**69.** Señale la afirmación INCORRECTA sobre árboles rojo-negro:

- a) Todo nodo debe satisfacer exactamente el factor de equilibrio de un AVL.
- b) Mantienen altura O(log n).
- c) Los hijos de un nodo rojo son negros.
- d) Las hojas externas NIL son negras.

**70.** ¿Qué condición mantiene un AVL en cada nodo, tomando el factor de equilibrio como altura izquierda menos altura derecha?

- a) Las dos alturas deben coincidir en cada nodo.
- b) El factor pertenece a {−1, 0, 1}.
- c) El factor coincide con la profundidad del nodo.
- d) El factor puede alcanzar ±2 sin reequilibrar.

**71.** En MyISAM, ¿qué extensiones corresponden a los ficheros de datos e índices, respectivamente?

- a) .MYD y .MYI.
- b) .DBF y .SHX.
- c) .MYI y .MYD.
- d) .IBD y .FRM.

**72.** En bloques de 4096 bytes sin metadatos se guardan registros de 120 bytes que no pueden partirse entre bloques. ¿Cuántos registros completos caben en cada bloque?

- a) 35.
- b) 32.
- c) 36.
- d) 34.

**73.** ¿Qué técnica evita recalcular subproblemas almacenando sus resultados, cuando se cumplen las propiedades pertinentes?

- a) Backtracking sin memoria.
- b) Ordenación por selección.
- c) Programación dinámica con memoización.
- d) Fuerza bruta sin almacenamiento.

**74.** Un bucle exterior recorre i de 1 a n y el interior j de 1 a i. ¿Cuántas veces se ejecuta su cuerpo interior?

- a) n(n+1)/2.
- b) n(n−1)/2.
- c) n² exactamente.
- d) 2n.

**75.** Con bloques de 4096 bytes y registros no fragmentados de 120 bytes, ¿cuántos bloques se necesitan para 1000 registros, sin metadatos?

- a) 30.
- b) 29.
- c) 34.
- d) 25.

**76.** Un algoritmo de ordenación divide la entrada en particiones y puede tardar un tiempo cuadrático si estas son reiteradamente muy desequilibradas. Identifíquelo.

- a) Merge sort.
- b) Counting sort con rango fijo.
- c) Quicksort.
- d) Heapsort.

**77.** Un árbol enraizado no vacío tiene 43 nodos. ¿Cuántas aristas tiene?

- a) 44.
- b) 42.
- c) 43.
- d) 86.

**78.** Una variable comienza en 1 y se duplica mientras sea menor que n. ¿Cuál es la complejidad temporal ajustada, con operaciones de coste constante?

- a) Θ(n).
- b) Θ(n log n).
- c) Θ(log n).
- d) Θ(n²).

**79.** Una pasada completa de burbuja ascendente de izquierda a derecha sobre [6, 2, 5, 1] deja el vector:

- a) [1, 6, 2, 5].
- b) [2, 6, 1, 5].
- c) [2, 5, 1, 6].
- d) [1, 2, 5, 6].

**80.** Una versión de counting sort inicializa un vector de recuentos de k posiciones y ordena n elementos cuyas claves pertenecen a ese rango. ¿Cuál es la cota temporal ajustada (Θ) del algoritmo habitual?

- a) Θ(n log k).
- b) Θ(nk).
- c) Θ(k²).
- d) Θ(n + k).

**81.** Dados el preorden [8, 3, 5, 12] y el inorden [3, 5, 8, 12], ¿qué nodo es el hijo derecho de 3?

- a) 12.
- b) 8.
- c) 5.
- d) No tiene hijo derecho.

**82.** Se quiere implementar una cola de prioridad que extraiga el mínimo en tiempo logarítmico. Seleccione la estructura más adecuada.

- a) Pila LIFO.
- b) Vector desordenado con búsqueda lineal del mínimo.
- c) Cola FIFO ordinaria.
- d) Min-heap binario.

**83.** ¿Cuál de los siguientes algoritmos calcula caminos mínimos desde un origen admitiendo aristas negativas y detectando ciclos negativos alcanzables?

- a) Prim.
- b) Bellman-Ford.
- c) Kruskal.
- d) Dijkstra clásico.

**84.** ¿Cuál de los siguientes elementos es obligatorio para que un documento XML esté bien formado?

- a) Una DTD externa.
- b) Una declaración XML con codificación UTF-16.
- c) Un único elemento raíz.
- d) Un esquema XSD asociado.

**85.** ¿Qué organización VSAM se basa en el orden de incorporación de los registros?

- a) ESDS.
- b) KSDS.
- c) LDS.
- d) RRDS.

**86.** ¿Qué algoritmo de comparación garantiza O(n log n) en el peor caso y puede ordenar un vector con espacio auxiliar O(1), usando ajuste iterativo del montículo?

- a) Quicksort convencional.
- b) Heapsort.
- c) Merge sort convencional sobre vectores.
- d) Inserción directa.

**87.** ¿Cuál es la cota temporal amortizada ajustada (Θ) de añadir un elemento al final de un vector dinámico cuya capacidad crece geométricamente?

- a) Θ(n²).
- b) Θ(n).
- c) Θ(1).
- d) Θ(log n).

**88.** ¿Qué organización VSAM dispone los registros por clave y utiliza un índice?

- a) LDS.
- b) KSDS.
- c) RRDS.
- d) ESDS.

**89.** ¿Qué formato de ejecutables se utiliza habitualmente en Windows?

- a) ELF.
- b) PE.
- c) Mach-O.
- d) Parquet.

**90.** ¿Qué coste de almacenamiento requiere una matriz de adyacencia de un grafo con V vértices?

- a) Θ(log V).
- b) Θ(V + E) en todos los grafos.
- c) Θ(V²).
- d) Θ(E) independientemente de V.

**91.** En una lista simplemente enlazada se conoce el nodo A y se desea insertar X inmediatamente después. ¿Qué secuencia conserva el resto de la lista?

- a) `X.siguiente = A.siguiente; A.siguiente = X`
- b) `X.siguiente = A; A.siguiente = X`
- c) `A.siguiente = X; X.siguiente = A.siguiente`
- d) `A.siguiente = null; X.siguiente = A`

**92.** Sobre una pila vacía se ejecuta push(4), push(9), pop(), push(7), push(2), pop(). ¿Qué devuelve ahora peek()?

- a) 9.
- b) 2.
- c) 7.
- d) 4.

**93.** ¿Qué familia PDF se orienta a la conservación a largo plazo?

- a) PDF como sinónimo obligatorio de PDF/A.
- b) PDF/A.
- c) PDF/X.
- d) PDF/UA.

**94.** Se inserta la clave 2 en un min-heap [3, 8, 5, 12, 10]. Aplicando el ascenso habitual, ¿qué vector resulta?

- a) [3, 8, 2, 12, 10, 5].
- b) [2, 8, 3, 12, 10, 5].
- c) [2, 5, 3, 8, 10, 12].
- d) [2, 3, 5, 12, 10, 8].

**95.** ¿Qué algoritmo calcula distancias mínimas entre todos los pares mediante programación dinámica en O(V³)?

- a) Floyd-Warshall.
- b) Kruskal.
- c) BFS convencional desde un único origen.
- d) Prim.

**96.** En un árbol binario de búsqueda sin equilibrio se insertan n claves distintas en orden estrictamente creciente. ¿Cuál es su altura final en aristas?

- a) n.
- b) n − 1.
- c) log₂ n exactamente.
- d) 1.

**97.** En radix sort LSD se ordena sucesivamente por cada dígito. Indique la propiedad que deben cumplir esas ordenaciones parciales.

- a) Ser estables.
- b) Usar como espacio auxiliar un único elemento.
- c) Realizar un número cuadrático de operaciones por dígito.
- d) Procesar primero el dígito más significativo.

**98.** En un grafo no dirigido, AB pesa 3, AC pesa 6, CB pesa 2, BD pesa 7 y CD pesa 1. ¿Cuál es la distancia mínima de A a D?

- a) 9.
- b) 10.
- c) 6.
- d) 7.

**99.** ¿Qué diferencia existe entre la eliminación lógica y la física de registros?

- a) Ambas obligan a borrar todo el fichero.
- b) La lógica sobrescribe los bytes del registro para liberar espacio en el momento del borrado.
- c) Con la eliminación física, el registro queda marcado como borrado hasta la próxima consulta.
- d) La lógica marca registros como inactivos; la física reorganiza o libera su almacenamiento.

**100.** Dos bucles consecutivos ejecutan cada uno n iteraciones de coste constante. ¿Cuál es la complejidad temporal ajustada?

- a) Θ(n²).
- b) Θ(1).
- c) Θ(n).
- d) Θ(log n).

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 26 | B | 51 | B | 76 | C |
| 2 | A | 27 | C | 52 | D | 77 | B |
| 3 | C | 28 | C | 53 | A | 78 | C |
| 4 | D | 29 | A | 54 | B | 79 | C |
| 5 | D | 30 | D | 55 | A | 80 | D |
| 6 | A | 31 | D | 56 | A | 81 | C |
| 7 | B | 32 | C | 57 | B | 82 | D |
| 8 | B | 33 | D | 58 | C | 83 | B |
| 9 | D | 34 | D | 59 | D | 84 | C |
| 10 | B | 35 | C | 60 | D | 85 | A |
| 11 | C | 36 | D | 61 | D | 86 | B |
| 12 | B | 37 | C | 62 | D | 87 | C |
| 13 | D | 38 | D | 63 | A | 88 | B |
| 14 | D | 39 | B | 64 | D | 89 | B |
| 15 | C | 40 | A | 65 | B | 90 | C |
| 16 | B | 41 | B | 66 | A | 91 | A |
| 17 | A | 42 | A | 67 | A | 92 | C |
| 18 | D | 43 | D | 68 | C | 93 | B |
| 19 | B | 44 | C | 69 | A | 94 | B |
| 20 | A | 45 | B | 70 | B | 95 | A |
| 21 | D | 46 | D | 71 | A | 96 | B |
| 22 | A | 47 | A | 72 | D | 97 | A |
| 23 | A | 48 | A | 73 | C | 98 | C |
| 24 | C | 49 | C | 74 | A | 99 | D |
| 25 | B | 50 | B | 75 | A | 100 | C |
