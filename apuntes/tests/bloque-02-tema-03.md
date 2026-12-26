# Test II.3. Tipos abstractos y estructuras de datos. Organizaciones de ficheros. Algoritmos. Formatos de información y ficheros.

**Bloque II. Tecnología básica**

## 1. Cuestionario

**1.** Se desea validar que un XML respeta una estructura y que sus valores pertenecen a los tipos exigidos. Identifique la tecnología con la que se definen esas reglas.

- a) XSD.
- b) CSS.
- c) XSLT.
- d) XPath.

**2.** ¿Qué organización VSAM permite acceder a los registros mediante su número relativo?

- a) LDS.
- b) ESDS.
- c) RRDS.
- d) KSDS.

**3.** Un grafo no dirigido contiene las aristas A-B, A-C, B-D y C-E. Si BFS empieza en A y visita vecinos por orden alfabético, ¿qué secuencia obtiene?

- a) A, B, D, C, E.
- b) A, B, C, D, E.
- c) A, C, E, B, D.
- d) A, D, B, E, C.

**4.** ¿Cuál de los siguientes formatos de audio utiliza compresión sin pérdida?

- a) AAC.
- b) MP3.
- c) Opus.
- d) FLAC.

**5.** Un algoritmo separa el problema en otros más pequeños, resuelve cada uno recursivamente y combina las soluciones. Señale la estrategia utilizada.

- a) Sondeo lineal.
- b) Divide y vencerás.
- c) Voraz.
- d) Búsqueda lineal.

**6.** En A*, sea `g(v)` el coste acumulado hasta `v` y `h(v)` la estimación del coste restante. Indique la expresión con la que se ordena la frontera.

- a) f(v)=g(v)+h(v).
- b) f(v)=h(v)−g(v).
- c) f(v)=g(v)².
- d) f(v)=g(v)×h(v).

**7.** ¿Qué formato de datos está diseñado para almacenamiento columnar y consultas analíticas?

- a) PKCS #12.
- b) vCard.
- c) CSV como formato columnar binario.
- d) Apache Parquet.

**8.** ¿Cuál es la complejidad temporal en el peor caso de merge sort convencional?

- a) Θ(n log n).
- b) Θ(n²).
- c) Θ(log n).
- d) Θ(n).

**9.** Un escáner produce varias imágenes rasterizadas de un expediente. Se quiere guardarlas en un solo archivo de imagen con varias páginas y poder elegir el método de compresión. Seleccione el formato adecuado.

- a) JPEG/JFIF.
- b) TIFF.
- c) BMP.
- d) PNG.

**10.** En inserción directa ascendente, partiendo de [4, 7, 2, 6], ¿cuál es el estado tras insertar el elemento inicialmente situado en el índice 2 (numeración desde cero)?

- a) [2, 4, 7, 6].
- b) [4, 2, 7, 6].
- c) [2, 4, 6, 7].
- d) [4, 7, 6, 2].

**11.** Sobre una cola FIFO vacía se ejecuta enqueue(8), enqueue(3), dequeue(), enqueue(5), enqueue(1). ¿Qué devuelve la siguiente extracción?

- a) 1.
- b) 8.
- c) 5.
- d) 3.

**12.** En una cola circular de capacidad 8 con índices desde cero, el índice de escritura señala la posición libre 6. Si se insertan tres elementos sin desbordamiento, ¿qué índice de escritura queda?

- a) 0.
- b) 1.
- c) 2.
- d) 9.

**13.** Respecto a YAML, señale la respuesta correcta:

- a) Es un subconjunto binario de XML.
- b) La indentación es significativa y no se emplean tabuladores para indentar.
- c) Las claves se delimitan con comillas dobles igual que en JSON.
- d) No admite secuencias.

**14.** Dos registros quedan empatados al ordenar un fichero por clave. Indique qué garantiza una ordenación estable en este caso.

- a) Mantiene todos los registros en sus posiciones iniciales.
- b) Garantiza una complejidad O(n log n) en el peor caso.
- c) Conserva el orden relativo de registros con claves iguales.
- d) Garantiza un espacio auxiliar constante.

**15.** Al generar candidatos parciales, un algoritmo retrocede en cuanto la rama actual incumple una restricción. Identifique la técnica.

- a) Backtracking.
- b) Counting sort.
- c) Búsqueda binaria.
- d) Sondeo cuadrático.

**16.** En un grafo simple no dirigido con 9 vértices, ¿cuántas aristas puede haber como máximo?

- a) 72.
- b) 36.
- c) 81.
- d) 45.

**17.** ¿Qué formato raster utiliza compresión LZW sin pérdida y una tabla de hasta 256 colores?

- a) BMP sin comprimir.
- b) GIF.
- c) JPEG.
- d) PNG.

**18.** ¿Cuántos nodos tiene un árbol binario perfecto de altura 4, medida en aristas?

- a) 15.
- b) 31.
- c) 32.
- d) 16.

**19.** En el grafo no dirigido con AB=4, AC=2, CB=1, BD=3 y CD=7, ¿cuánto pesa un árbol de expansión mínima?

- a) 7.
- b) 9.
- c) 6.
- d) 10.

**20.** En relación con un archivo KMZ, señale la descripción correcta.

- a) Un ejecutable de Windows.
- b) Un formato de audio comprimido sin pérdida.
- c) Un paquete ZIP con un documento KML y posibles recursos asociados.
- d) Un índice binario de Shapefile.

**21.** Al recorrer un grafo por niveles con BFS, se necesita una estructura auxiliar para guardar los vértices descubiertos que quedan por visitar. Indique cuál.

- a) Pila LIFO.
- b) Cola FIFO.
- c) Tabla hash como sustituto de la frontera.
- d) Montículo máximo.

**22.** Una bicola de entrada restringida permite:

- a) Insertar por ambos extremos y extraer por uno.
- b) Insertar y extraer desde el mismo extremo, con el otro cerrado a ambas operaciones.
- c) Insertar por un extremo y extraer por ambos.
- d) Extraer por prioridad, independientemente del extremo de inserción.

**23.** En un árbol B de orden 6, definido como máximo número de hijos, ¿cuántas claves puede contener como máximo un nodo?

- a) 5.
- b) 3.
- c) 6.
- d) 12.

**24.** ¿Cuál es la cota temporal ajustada (Θ) de eliminar un nodo conocido de una lista doblemente enlazada, manteniendo las referencias necesarias a sus extremos?

- a) Θ(n).
- b) Θ(1).
- c) Θ(n log n).
- d) Θ(log n).

**25.** Señale la afirmación que describe qué especifica un tipo abstracto de datos frente a una estructura de datos concreta.

- a) Define la disposición física de los bytes con los que se representa cada elemento.
- b) Define el comportamiento de las operaciones sin imponer su representación interna.
- c) Exige una implementación mediante nodos enlazados.
- d) Es una estructura que carece de operaciones.

**26.** Para justificar la corrección de un bucle se formula un invariante. Señale la afirmación que lo describe.

- a) Una magnitud que disminuye en cada iteración y sirve para demostrar la terminación.
- b) Una condición que decide si se ejecuta otra iteración.
- c) Una condición que se comprueba al finalizar el bucle.
- d) Una propiedad que se cumple antes de la primera iteración y se conserva al terminar cada iteración.

**27.** En el ABB obtenido al insertar 20, 10, 30, 5, 15, 25, ¿cuál es el postorden?

- a) 5, 10, 15, 20, 25, 30.
- b) 20, 10, 30, 5, 15, 25.
- c) 5, 15, 10, 25, 30, 20.
- d) 20, 10, 5, 15, 30, 25.

**28.** ¿Qué extensión identifica habitualmente una presentación OpenDocument?

- a) .odg.
- b) .odt.
- c) .odp.
- d) .ods.

**29.** Se necesita almacenar registros sin ordenarlos por clave y poder incorporarlos al final. Indique la organización de fichero que responde a ese criterio.

- a) KSDS.
- b) Heap file.
- c) Secuencial indexada por clave.
- d) Árbol heap binario.

**30.** ¿Cuál es la cota temporal ajustada (Θ) de construir un montículo binario con n elementos mediante el ajuste de abajo arriba?

- a) Θ(log n).
- b) Θ(n).
- c) Θ(n²).
- d) Θ(1).

**31.** Un buscador debe recuperar las cadenas que comienzan por un prefijo dado. Entre las siguientes, seleccione la estructura más adecuada.

- a) Trie.
- b) Montículo máximo.
- c) Pila.
- d) Tabla hash sin índice adicional.

**32.** Un administrador quiere reunir varios ficheros en un archivo y comprimir después el flujo resultante. ¿Cómo se reparten ese trabajo TAR y GZIP?

- a) Ambos son formatos de ejecutables.
- b) TAR aplica DEFLATE a los datos y GZIP empaqueta su resultado.
- c) GZIP empaqueta directorios sin compresión; TAR cifra los ficheros.
- d) TAR empaqueta ficheros; GZIP comprime un flujo de datos.

**33.** Una matriz de 4 filas y 6 columnas se almacena por filas, sin relleno, con índices desde cero y elementos de 4 bytes. ¿Qué desplazamiento tiene A[2,3]?

- a) 56 bytes.
- b) 44 bytes.
- c) 72 bytes.
- d) 60 bytes.

**34.** Para obtener un árbol de expansión mínima se examinan las aristas de menor a mayor peso y se descartan las que cerrarían un ciclo. El algoritmo aplicado es:

- a) Dijkstra.
- b) Bellman-Ford.
- c) Kruskal.
- d) Ford-Fulkerson.

**35.** ¿Qué caracteriza un índice secundario?

- a) Contiene una entrada que apunta al comienzo del fichero.
- b) Indexa la clave de la que depende el orden de los registros.
- c) Proporciona acceso por una clave distinta del orden principal del fichero.
- d) Sustituye físicamente todos los registros del fichero.

**36.** Un algoritmo debe visitar los vértices alcanzables desde un origen en orden de distancia, medida en número de aristas. El grafo no está ponderado. ¿Qué método debe usar?

- a) Ordenación topológica.
- b) Recorrido en anchura (BFS).
- c) Recorrido en profundidad (DFS).
- d) Recorrido inorden.

**37.** Una búsqueda binaria iterativa sobre [2, 5, 9, 14, 18, 21, 29] busca 21, tomando el punto medio inferior. ¿Qué valores compara sucesivamente?

- a) 14, 21.
- b) 18, 21.
- c) 14, 18, 21.
- d) 9, 21.

**38.** Un árbol binario de búsqueda vacío recibe en este orden las claves 20, 10, 30, 5, 15 y 12. ¿En qué orden se visitan sus claves en preorden?

- a) 20, 10, 30, 5, 15, 12.
- b) 5, 12, 15, 10, 30, 20.
- c) 20, 10, 5, 15, 12, 30.
- d) 5, 10, 12, 15, 20, 30.

**39.** ¿Qué combinación de algoritmos caracteriza a DEFLATE?

- a) LZW y RSA.
- b) LZ77 y Huffman.
- c) RLE y SHA-256.
- d) AES y CRC-32.

**40.** Identifique el formato vectorial cuya representación se basa en XML.

- a) PNG.
- b) SVG.
- c) JPEG.
- d) GIF.

**41.** ¿Cuál de los siguientes es un contenedor multimedia y no un códec de vídeo?

- a) Matroska (MKV).
- b) AV1.
- c) H.264.
- d) VP9.

**42.** En un índice disperso con claves iniciales de bloque 100, 200 y 300, ¿qué bloque debe examinarse para buscar la clave 275?

- a) El asociado a 100.
- b) El asociado a 200.
- c) El asociado a 300.
- d) Ninguno, por no existir la clave exacta en el índice.

**43.** Un fichero tiene la firma hexadecimal 89 50 4E 47 0D 0A 1A 0A. ¿Qué formato indica esa firma?

- a) ZIP.
- b) JPEG.
- c) PNG.
- d) GIF.

**44.** En una tabla hash de tamaño 11 con h(k)=k módulo 11, se insertan 14, 25 y 36 mediante sondeo lineal sin borrados. ¿Dónde queda 36?

- a) 6.
- b) 3.
- c) 5.
- d) 4.

**45.** ¿Cuál es el máximo número de comparaciones con elementos en una búsqueda binaria convencional sobre un vector ordenado de 31 elementos, considerando una comparación de tres vías por iteración?

- a) 5.
- b) 6.
- c) 31.
- d) 4.

**46.** Un índice debe permitir localizar el primer expediente con una fecha dada y continuar recorriendo las entradas hasta otra fecha. Seleccione la característica de los árboles B+ que favorece esa consulta.

- a) Los datos están en la raíz y las hojas contienen las claves separadoras.
- b) Las hojas suelen estar enlazadas y contienen las entradas de datos o sus referencias.
- c) Las hojas se sitúan a profundidades diferentes.
- d) Los nodos se organizan por orden de inserción sin claves.

**47.** Un fichero debe ordenarse, pero su tamaño impide cargarlo completo en memoria. Señale la estrategia de ordenación externa adecuada.

- a) Aplicar búsqueda binaria sin ordenar.
- b) Generar tramos ordenados y fusionarlos secuencialmente.
- c) Utilizar una pila de tamaño fijo sin almacenamiento externo.
- d) Aplicar selección directa tras cargar el fichero completo en RAM.

**48.** Un AVL vacío recibe las claves 50, 30 y 40 en ese orden. ¿Qué operación restaura el equilibrio?

- a) Rotación izquierda en 30 y después derecha en 50.
- b) Rotación derecha simple en 50.
- c) Rotación derecha en 30 y después izquierda en 50.
- d) Rotación izquierda simple en 50.

**49.** Un fichero tiene una cabecera de 128 bytes y registros fijos de 80 bytes numerados desde cero. ¿Dónde comienza el registro 9?

- a) 800 bytes.
- b) 720 bytes.
- c) 928 bytes.
- d) 848 bytes.

**50.** Para obtener de menor a mayor las claves distintas de un árbol binario de búsqueda, debe utilizarse el recorrido:

- a) Inorden.
- b) Postorden.
- c) Por niveles.
- d) Preorden.

**51.** Se dispone de un fichero que resuelve búsquedas por igualdad mediante dispersión, pero ahora se necesita consultar rangos de claves ordenadas. Frente a un índice B+, indique la limitación relevante de esa organización.

- a) Las búsquedas por igualdad requieren leer todo el fichero en orden.
- b) Impide almacenar registros de longitud fija.
- c) No permite búsquedas por igualdad.
- d) No favorece consultas por intervalo de claves.

**52.** ¿Qué organización resulta adecuada para recorrer masivamente registros ordenados por clave sin mantener un índice adicional?

- a) Relativa con posiciones aleatorias.
- b) Secuencial ordenada.
- c) Montón sin orden.
- d) Por dispersión sin orden.

**53.** Aplique el primer paso de selección directa ascendente a `[8, 4, 6, 2, 5]`, intercambiando el mínimo con la primera posición. Seleccione el estado resultante.

- a) [4, 8, 6, 2, 5].
- b) [4, 6, 2, 5, 8].
- c) [2, 8, 4, 6, 5].
- d) [2, 4, 6, 8, 5].

**54.** ¿Qué extensión corresponde a una plantilla de hoja de cálculo Excel habilitada para macros?

- a) .xlsb.
- b) .xltm.
- c) .xlsx.
- d) .xltx.

**55.** Antes de realizar una búsqueda binaria convencional sobre un vector, indique la condición que debe cumplir el vector.

- a) Que esté ordenado según el criterio de comparación.
- b) Que todas las claves sean números enteros positivos.
- c) Que el número de elementos sea potencia de dos.
- d) Que no contenga elementos duplicados.

**56.** ¿Qué método histórico utiliza áreas de desbordamiento y puede requerir reorganización periódica tras inserciones?

- a) SANE.
- b) LDS.
- c) FIFO.
- d) ISAM.

**57.** ¿Cuál de los siguientes textos es JSON válido conforme a RFC 8259?

- a) `{"id":1,"activo":true}`
- b) `{"id":1,"activo":True}`
- c) `{'id':1,'activo':true}`
- d) `{"id":1,"activo":true,}`

**58.** ¿Qué significa que una organización de registros sea spanned?

- a) Los registros deben almacenarse en orden de clave.
- b) Cada bloque admite una sola clave de búsqueda.
- c) Un registro puede ocupar partes de varios bloques.
- d) Cada registro debe ocupar exactamente un bloque.

**59.** En cuanto al funcionamiento de Shell sort, señale la afirmación correcta.

- a) Distribuye claves mediante una función hash.
- b) Divide los datos en mitades y las fusiona una vez ordenadas.
- c) Selecciona pivotes aleatorios recursivamente.
- d) Realiza inserciones en subsecuencias separadas por incrementos decrecientes.

**60.** Según RFC 4180, ¿cómo se escribe un único campo CSV que contiene el texto `Madrid, "España"`, con la coma y las comillas tal como aparecen?

- a) `Madrid, ""España""`
- b) `"Madrid, ""España"""`
- c) `"Madrid, "España""`
- d) `'Madrid, "España"'`

**61.** Se elimina una clave de un ABB sustituyéndola por su sucesor inorden. Si el nodo tiene dos hijos, ¿qué clave se selecciona?

- a) La mínima del subárbol derecho.
- b) La raíz del árbol.
- c) La máxima del subárbol derecho.
- d) La mínima del subárbol izquierdo.

**62.** Un vector comienza en la dirección 2000, sus índices empiezan en 0 y cada elemento ocupa 8 bytes. ¿Dónde comienza el elemento de índice 7?

- a) 2048.
- b) 2007.
- c) 2064.
- d) 2056.

**63.** ¿Qué algoritmo de ordenación convencional sobre vectores tarda Θ(n) al recibir n claves distintas ya ordenadas de menor a mayor?

- a) Inserción directa.
- b) Selección directa clásica.
- c) Heapsort clásico.
- d) Merge sort clásico sin optimización.

**64.** En un min-heap representado por un vector con índices desde cero, ¿qué índices tienen los hijos del nodo de índice 4, si existen?

- a) 9 y 10.
- b) 8 y 9.
- c) 2 y 3.
- d) 10 y 11.

**65.** ¿Cuál es el factor de carga de una tabla hash con 60 entradas y 80 posiciones?

- a) 0,75.
- b) 0,60.
- c) 0,25.
- d) 1,33.

**66.** En memoria, los elementos de una matriz se almacenan columna a columna, sin huecos. La matriz tiene 4 filas, 6 columnas y valores de 4 bytes, con índices desde cero. ¿A cuántos bytes de la base se encuentra A[2,3]?

- a) 48 bytes.
- b) 64 bytes.
- c) 56 bytes.
- d) 60 bytes.

**67.** Indique la notación que expresa una cota asintótica ajustada, tanto superior como inferior.

- a) O.
- b) Ω.
- c) Θ.
- d) o.

**68.** ¿Qué extensión corresponde al índice de geometrías del conjunto básico Shapefile?

- a) .kml.
- b) .dbf.
- c) .shp.
- d) .shx.

**69.** Señale la afirmación INCORRECTA sobre árboles rojo-negro:

- a) Las hojas externas NIL se consideran de color negro.
- b) Su altura está acotada por un orden logarítmico.
- c) Los hijos de un nodo rojo son de color negro.
- d) La altura de sus subárboles difiere a lo sumo en uno en cada nodo.

**70.** En una inserción en un árbol AVL se recalculan los factores de equilibrio de los antecesores del nodo insertado. Tomando altura izquierda menos altura derecha, la condición que debe restablecerse en cada nodo es:

- a) Las dos alturas deben coincidir en cada nodo.
- b) El factor puede alcanzar ±2 sin reequilibrar.
- c) El factor coincide con la profundidad del nodo.
- d) El factor pertenece a {−1, 0, 1}.

**71.** En un fichero de registros de longitud variable se quiere ir directamente al registro 500 por su número de orden. ¿Qué estructura auxiliar permite localizar su comienzo sin leer los 499 anteriores?

- a) Una tabla con el tipo de cada campo del formato de registro.
- b) Una tabla con el desplazamiento de inicio de cada registro.
- c) Una cabecera con la longitud media de los registros.
- d) Una cabecera con el tamaño máximo reservado por campo.

**72.** En bloques de 4096 bytes sin metadatos se guardan registros de 120 bytes que no pueden partirse entre bloques. ¿Cuántos registros completos caben en cada bloque?

- a) 35.
- b) 34.
- c) 32.
- d) 36.

**73.** ¿Qué técnica evita recalcular subproblemas almacenando sus resultados, cuando se cumplen las propiedades pertinentes?

- a) Ordenación por selección.
- b) Backtracking sin memoria.
- c) Programación dinámica con memoización.
- d) Fuerza bruta sin almacenamiento.

**74.** Un bucle exterior recorre i de 1 a n y el interior j de 1 a i. ¿Cuántas veces se ejecuta su cuerpo interior?

- a) n² exactamente.
- b) 2n.
- c) n(n−1)/2.
- d) n(n+1)/2.

**75.** Se guardan 1024 registros de 120 bytes en bloques de 4096 bytes sin metadatos. Los registros pueden continuar en el bloque siguiente sin dejar huecos entre ellos. ¿Cuántos bloques hacen falta?

- a) 30.
- b) 29.
- c) 32.
- d) 31.

**76.** Un algoritmo de ordenación divide la entrada en particiones y puede tardar un tiempo cuadrático si estas son reiteradamente muy desequilibradas. Identifíquelo.

- a) Counting sort con rango fijo.
- b) Merge sort.
- c) Quicksort.
- d) Heapsort.

**77.** Un árbol enraizado no vacío tiene 43 nodos. ¿Cuántas aristas tiene?

- a) 42.
- b) 86.
- c) 44.
- d) 43.

**78.** Una variable comienza en 1 y se duplica mientras sea menor que n. ¿Cuál es la complejidad temporal ajustada, con operaciones de coste constante?

- a) Θ(n).
- b) Θ(log n).
- c) Θ(n log n).
- d) Θ(n²).

**79.** Una pasada completa de burbuja ascendente de izquierda a derecha sobre [6, 2, 5, 1] deja el vector:

- a) [2, 6, 1, 5].
- b) [1, 6, 2, 5].
- c) [2, 5, 1, 6].
- d) [1, 2, 5, 6].

**80.** Una versión de counting sort inicializa un vector de recuentos de k posiciones y ordena n elementos cuyas claves pertenecen a ese rango. ¿Cuál es la cota temporal ajustada (Θ) del algoritmo habitual?

- a) Θ(k²).
- b) Θ(n log k).
- c) Θ(nk).
- d) Θ(n + k).

**81.** Dados el preorden [8, 3, 5, 12] y el inorden [3, 5, 8, 12], ¿qué nodo es el hijo derecho de 3?

- a) 5.
- b) No tiene hijo derecho.
- c) 12.
- d) 8.

**82.** Se quiere implementar una cola de prioridad que extraiga el mínimo en tiempo logarítmico. Seleccione la estructura más adecuada.

- a) Vector desordenado con búsqueda lineal del mínimo.
- b) Pila LIFO.
- c) Cola FIFO ordinaria.
- d) Min-heap binario.

**83.** ¿Cuál de los siguientes algoritmos calcula caminos mínimos desde un origen admitiendo aristas negativas y detectando ciclos negativos alcanzables?

- a) Bellman-Ford.
- b) Prim.
- c) Kruskal.
- d) Dijkstra clásico.

**84.** Una extensión de fichero se ha modificado por error. ¿Qué elemento permite a un identificador de formatos comprobar si los bytes iniciales coinciden con un patrón propio del formato esperado?

- a) La firma binaria o número mágico.
- b) El tipo MIME asignado en la transferencia.
- c) La codificación de caracteres declarada.
- d) La extensión escrita en el nombre.

**85.** ¿Qué organización VSAM se basa en el orden de incorporación de los registros?

- a) KSDS.
- b) LDS.
- c) RRDS.
- d) ESDS.

**86.** Se requiere ordenar un vector por comparaciones en O(n log n) en el peor caso y con O(1) de espacio auxiliar total, incluida la pila. ¿Cuál de las siguientes variantes habituales reúne ambas condiciones?

- a) Inserción directa.
- b) Merge sort sobre vectores con fusión auxiliar.
- c) Heapsort con reajuste iterativo.
- d) Quicksort con partición in situ y recursión directa.

**87.** ¿Cuál es la cota temporal amortizada ajustada (Θ) de añadir un elemento al final de un vector dinámico cuya capacidad crece geométricamente?

- a) Θ(log n).
- b) Θ(n).
- c) Θ(n²).
- d) Θ(1).

**88.** ¿Qué organización VSAM dispone los registros por clave y utiliza un índice?

- a) ESDS.
- b) LDS.
- c) RRDS.
- d) KSDS.

**89.** ¿Qué formato de ejecutables se utiliza habitualmente en Windows?

- a) PE.
- b) ELF.
- c) Parquet.
- d) Mach-O.

**90.** Una aplicación representa un grafo de V vértices con una celda por cada par ordenado de vértices, exista o no una arista. ¿Cuál es el coste de almacenamiento de esa matriz de adyacencia?

- a) Θ(V²).
- b) Θ(E).
- c) Θ(V + E) en todos los grafos.
- d) Θ(log V).

**91.** En una lista simplemente enlazada se conoce el nodo A y se desea insertar X inmediatamente después. ¿Qué secuencia conserva el resto de la lista?

- a) `A.siguiente = X; X.siguiente = A.siguiente`
- b) `X.siguiente = A; A.siguiente = X`
- c) `A.siguiente = null; X.siguiente = A`
- d) `X.siguiente = A.siguiente; A.siguiente = X`

**92.** Sobre una pila vacía se ejecuta push(4), push(9), pop(), push(7), push(2), pop(). ¿Qué devuelve ahora peek()?

- a) 4.
- b) 9.
- c) 2.
- d) 7.

**93.** ¿Qué familia PDF se orienta a la conservación a largo plazo?

- a) PDF/UA.
- b) PDF/A.
- c) PDF como sinónimo obligatorio de PDF/A.
- d) PDF/X.

**94.** Se inserta la clave 2 en un min-heap [3, 8, 5, 12, 10]. Aplicando el ascenso habitual, ¿qué vector resulta?

- a) [2, 5, 3, 8, 10, 12].
- b) [3, 8, 2, 12, 10, 5].
- c) [2, 3, 5, 12, 10, 8].
- d) [2, 8, 3, 12, 10, 5].

**95.** ¿Qué algoritmo calcula distancias mínimas entre todos los pares mediante programación dinámica en O(V³)?

- a) Kruskal.
- b) Floyd-Warshall.
- c) Prim.
- d) BFS convencional desde un único origen.

**96.** Se insertan n claves distintas en orden estrictamente creciente en un árbol binario de búsqueda inicialmente vacío y sin reequilibrio. Si n ≥ 1, ¿cuál es su altura final en aristas?

- a) n.
- b) log₂ n exactamente.
- c) 1.
- d) n − 1.

**97.** En radix sort LSD se ordena sucesivamente por cada dígito. Indique la propiedad que deben cumplir esas ordenaciones parciales.

- a) Realizar un número cuadrático de operaciones por dígito.
- b) Ser estables.
- c) Procesar primero el dígito más significativo.
- d) Usar como espacio auxiliar un único elemento.

**98.** En un grafo no dirigido, AB pesa 3, AC pesa 6, CB pesa 2, BD pesa 7 y CD pesa 1. ¿Cuál es la distancia mínima de A a D?

- a) 9.
- b) 7.
- c) 10.
- d) 6.

**99.** ¿Qué diferencia existe entre la eliminación lógica y la física de registros?

- a) La lógica marca registros como inactivos; la física reorganiza o libera su almacenamiento.
- b) La lógica sobrescribe los bytes del registro para liberar espacio en el momento del borrado.
- c) Con la eliminación física, el registro queda marcado como borrado hasta la próxima consulta.
- d) Ambas obligan a borrar todo el fichero.

**100.** Dos bucles consecutivos ejecutan cada uno n iteraciones de coste constante. ¿Cuál es la complejidad temporal ajustada?

- a) Θ(n²).
- b) Θ(n).
- c) Θ(log n).
- d) Θ(1).

**101.** AV1 es un:

- a) Nuevo sistema de realidad aumentada.
- b) Nuevo sistema operativo para la IoT.
- c) Nuevo códec de vídeo.
- d) Nuevo estándar de seguridad para WiFi 6.

**102.** En teoría de grafos, el algoritmo para la determinación del camino más corto, dado un vértice origen, hacia el resto de los vértices en un grafo que tiene pesos en cada arista se denomina:

- a) Algoritmo de Kruskal.
- b) Algoritmo de Prim.
- c) Algoritmo de Dijkstra.
- d) Algoritmo de Floyd-Warshall.

**103.** Con respecto a los estándares PDF, señale que afirmación NO es correcta:

- a) PDF/UA Es el estándar global para la accesibilidad de PDF.
- b) PDF/A proporciona las especificaciones para crear, ver e imprimir documentos digitales para conservarlos a largo plazo.
- c) PDF/E proporciona especificaciones para crear, ver e imprimir documentos utilizados en flujos de trabajo de ingeniería.
- d) PDF/I proporciona especificaciones para crear, ver e imprimir páginas finales listas para imprimir o listas para la prensa.

**104.** Con respecto a los árboles 2-3-4, señale la respuesta correcta:

- a) Cumple las propiedades del árbol binario de búsqueda.
- b) Las hojas pueden estar a distinto nivel.
- c) Los nodos pueden tener 2, 3 o 4 hijos (2-nodo, 3-nodo o 4-nodo).
- d) Las reestructuraciones se realizan desde las hojas hacia la raíz.

**105.** Señale la respuesta correcta referente al tipo abstracto de datos (TAD) Cola:

- a) Basada en el principio LIFO (last-in, first-out).
- b) Es un tipo especial de lista en la que se pueden insertar y eliminar por cualquier extremo.
- c) Cada nodo tiene dos enlaces, uno al nodo siguiente, y otro al anterior.
- d) Se pude implementar usando una estructura dinámica.

**106.** Señale la respuesta INCORRECTA acerca de los tipos abstractos de datos (TAD):

- a) Es una colección de propiedades y operaciones que se definen mediante una especificación que es independiente de cualquier representación.
- b) Nos permiten diseñar nuestros propios tipos para encapsular lógica algorítmica y proveer abstracción a las capas de software de más alto nivel.
- c) Se pueden escribir usando lenguaje natural, usando pseudo-código o incluso algún lenguaje de programación.
- d) En JAVA, una estructura de datos (interface) debe implementar todas las operaciones definidas en su TAD (class).

**107.** En el formato de ficheros CSV, descrito en RFC 4180, ¿qué regla es correcta?

- a) Las comillas dobles están prohibidas, solo se permiten comillas simples.
- b) Cada registro va en una línea separada por CRLF; y los campos que contengan caracteres coma, comillas o saltos de línea deben ir con comillas dobles.
- c) Los campos nunca pueden contener comas, aunque estén delimitados por comillas dobles.
- d) El tipo MIME registrado para CSV es “application/csv”.

**108.** Según la definición estándar de JSON, RFC 8259, un valor JSON debe pertenecer a uno de estos tipos o literales. ¿Cuál es el conjunto correcto?

- a) object, array, number, string, date y undefined.
- b) object, array, number, string, boolean y function.
- c) object, array, number, string, true, false y null.
- d) object, array, number, string, boolean y NaN.

**109.** Señale la opción correcta en relación a los árboles rojo-negro:

- a) Un nodo negro puede tener más de 2 subárboles.
- b) Si un nodo es rojo, sus hijos son nodos rojos.
- c) Para cada nodo, el camino de ese nodo a las hojas descendientes contiene la misma cantidad de nodos rojos.
- d) La raíz es un nodo negro.

**110.** Para recorrer un árbol binario no vacío en preorden se deben realizar las siguientes operaciones recursivamente en cada nodo:

- a) Visitar el nodo raíz, recorrer el subárbol derecho y recorrer el subárbol izquierdo.
- b) Recorrer el subárbol izquierdo, visitar el nodo raíz y recorrer el subárbol derecho.
- c) Recorrer el subárbol izquierdo, recorrer el subárbol derecho y visitar el nodo raíz.
- d) Visitar el nodo raíz, recorrer el subárbol izquierdo y recorrer el subárbol derecho.

**111.** Considerando el nodo raíz como nivel 1, ¿cuál es el número máximo de nodos en un árbol binario que tiene 4 niveles?

- a) 15
- b) 9
- c) 16
- d) 10

**112.** Según el estándar JSON (RFC 8259), ¿cuál de las siguientes afirmaciones es correcta?

- a) Un objeto JSON mantiene el orden de inserción de sus elementos por definición.
- b) JSON permite definir tipos de datos personalizados.
- c) Un objeto JSON es una colección no ordenada de pares nombre/valor.
- d) JSON admite comentarios dentro de su sintaxis estándar.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | A | 29 | B | 57 | A | 85 | D |
| 2 | C | 30 | B | 58 | C | 86 | C |
| 3 | B | 31 | A | 59 | D | 87 | D |
| 4 | D | 32 | D | 60 | B | 88 | D |
| 5 | B | 33 | D | 61 | A | 89 | A |
| 6 | A | 34 | C | 62 | D | 90 | A |
| 7 | D | 35 | C | 63 | A | 91 | D |
| 8 | A | 36 | B | 64 | A | 92 | D |
| 9 | B | 37 | A | 65 | A | 93 | B |
| 10 | A | 38 | C | 66 | C | 94 | D |
| 11 | D | 39 | B | 67 | C | 95 | B |
| 12 | B | 40 | B | 68 | D | 96 | D |
| 13 | B | 41 | A | 69 | D | 97 | B |
| 14 | C | 42 | B | 70 | D | 98 | D |
| 15 | A | 43 | C | 71 | B | 99 | A |
| 16 | B | 44 | C | 72 | B | 100 | B |
| 17 | B | 45 | A | 73 | C | 101 | C |
| 18 | B | 46 | B | 74 | D | 102 | C |
| 19 | C | 47 | B | 75 | A | 103 | D |
| 20 | C | 48 | A | 76 | C | 104 | C |
| 21 | B | 49 | D | 77 | A | 105 | D |
| 22 | C | 50 | A | 78 | B | 106 | D |
| 23 | A | 51 | D | 79 | C | 107 | B |
| 24 | B | 52 | B | 80 | D | 108 | C |
| 25 | B | 53 | D | 81 | A | 109 | D |
| 26 | D | 54 | B | 82 | D | 110 | D |
| 27 | C | 55 | A | 83 | A | 111 | A |
| 28 | C | 56 | D | 84 | A | 112 | C |
