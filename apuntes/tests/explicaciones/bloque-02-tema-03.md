# Anexo explicativo de tests · II.3. Tipos abstractos y estructuras de datos. Organizaciones de ficheros. Algoritmos. Formatos de información y ficheros.

[Cuestionario y solucionario](../bloque-02-tema-03.md)

## Pregunta 1 · A

XSD especifica qué elementos y atributos puede contener un documento XML, en qué orden pueden aparecer y qué tipos admiten sus valores. Un validador comprueba el documento frente a ese esquema. [W3C, XML Schema](https://www.w3.org/XML/Schema) · [Bloque II, tema 3, § 4.2](../../bloque-02-tecnologia-basica/tema-03.md#42-formatos-de-texto-y-datos-estructurados).

## Pregunta 2 · C

En un RRDS de VSAM, cada registro se identifica por su número de registro relativo. El acceso puede solicitar esa posición relativa directamente. [IBM, tipos de conjuntos de datos VSAM](https://www.ibm.com/docs/en/zos/3.2.0?topic=types-summary-vsam-data-set) · [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 3 · B

BFS descubre primero a B y C desde A. Al procesarlos por orden de llegada, descubre a D desde B y a E desde C, de modo que el recorrido es A, B, C, D, E. [Bloque II, tema 3, § 1.9](../../bloque-02-tecnologia-basica/tema-03.md#19-grafos) · [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 4 · D

FLAC comprime audio sin pérdida, de modo que el decodificador puede reconstruir las muestras PCM originales con exactitud. [RFC 9639, Free Lossless Audio Codec](https://datatracker.ietf.org/doc/html/rfc9639) · [Bloque II, tema 3, § 4.5](../../bloque-02-tecnologia-basica/tema-03.md#45-formatos-de-audio-y-vídeo).

## Pregunta 5 · B

Divide y vencerás resuelve instancias más pequeñas del mismo problema. Después combina sus soluciones parciales para obtener la del problema inicial, como al fusionar los tramos de merge sort. [NIST, divide and conquer](https://xlinux.nist.gov/dads/HTML/divideAndConquer.html) · [Bloque II, tema 3, § 3.2](../../bloque-02-tecnologia-basica/tema-03.md#32-estructuras-de-control-y-recursividad) · [Bloque II, tema 3, § 3.6](../../bloque-02-tecnologia-basica/tema-03.md#36-estrategias-de-diseño-de-algoritmos).

## Pregunta 6 · A

A* ordena la frontera por f(v) = g(v) + h(v). La suma combina el coste acumulado desde el origen con la estimación del coste que falta hasta la meta. [UC Berkeley, búsqueda A*](https://inst.eecs.berkeley.edu/~cs188/archive/su24/assets/lectures/cs188-su24-lec26.pdf#page=78) · [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 7 · D

Apache Parquet agrupa los valores por columnas dentro de grupos de filas. Ese diseño permite leer las columnas requeridas por una consulta analítica y aplicar técnicas de codificación y compresión adecuadas a cada tipo de dato. [Apache Parquet, formato de archivo](https://parquet.apache.org/docs/file-format/) · [Bloque II, tema 3, § 4.2](../../bloque-02-tecnologia-basica/tema-03.md#42-formatos-de-texto-y-datos-estructurados).

## Pregunta 8 · A

Merge sort convencional genera Θ(log n) niveles al dividir repetidamente la entrada en mitades. La fusión procesa Θ(n) elementos por nivel, así que el peor caso es Θ(n log n). [NIST, merge sort](https://xlinux.nist.gov/dads/HTML/mergesort.html) · [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 9 · B

TIFF admite varias páginas y distintos métodos de compresión en un mismo archivo, características útiles al archivar documentos digitalizados. [Bloque II, tema 3, § 4.4](../../bloque-02-tecnologia-basica/tema-03.md#44-formatos-de-imagen).

## Pregunta 10 · A

Al llegar al índice 2, el prefijo [4, 7] ya está ordenado. El 2 desplaza a ambos elementos a la derecha y el 6 queda por procesar, de modo que resulta [2, 4, 7, 6]. [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 11 · D

La primera extracción elimina el 8. Tras insertar 5 y 1, la cola contiene [3, 5, 1] desde el frente, por lo que la siguiente extracción devuelve 3. [Bloque II, tema 3, § 1.6](../../bloque-02-tecnologia-basica/tema-03.md#16-colas-y-bicolas).

## Pregunta 12 · B

El índice de escritura avanza una posición circular por inserción. Tras ocupar las posiciones 6, 7 y 0, apunta a (6 + 3) módulo 8 = 1. [Bloque II, tema 3, § 1.6](../../bloque-02-tecnologia-basica/tema-03.md#16-colas-y-bicolas).

## Pregunta 13 · B

YAML usa la indentación para expresar la estructura de sus colecciones en bloque. Las sangrías se escriben con espacios, conforme a su especificación. [Especificación YAML 1.2.2](https://yaml.org/spec/1.2.2/) · [Bloque II, tema 3, § 4.2](../../bloque-02-tecnologia-basica/tema-03.md#42-formatos-de-texto-y-datos-estructurados).

## Pregunta 14 · C

Una ordenación estable conserva el orden de entrada de los registros comparados como iguales. Si dos registros tienen la misma clave, aparece primero el que ya iba antes en el fichero. [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 15 · A

El backtracking construye candidatos por etapas. Cuando la solución parcial incumple una condición, retrocede para probar otra elección sin seguir desarrollando esa rama. [Bloque II, tema 3, § 3.6](../../bloque-02-tecnologia-basica/tema-03.md#36-estrategias-de-diseño-de-algoritmos).

## Pregunta 16 · B

Cada arista de un grafo simple no dirigido une un par distinto de vértices. Con nueve vértices caben 9 × 8 ÷ 2 = 36 pares. [Bloque II, tema 3, § 1.9](../../bloque-02-tecnologia-basica/tema-03.md#19-grafos).

## Pregunta 17 · B

GIF utiliza compresión LZW sin pérdida para sus índices de color. La tabla de color de una imagen puede contener como máximo 256 entradas. [GIF89a, especificación](https://www.w3.org/Graphics/GIF/spec-gif89a.txt) · [Bloque II, tema 3, § 4.4](../../bloque-02-tecnologia-basica/tema-03.md#44-formatos-de-imagen).

## Pregunta 18 · B

Una altura de cuatro aristas comprende cinco niveles, contando la raíz. En un árbol binario perfecto suman 1 + 2 + 4 + 8 + 16 = 31 nodos. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 19 · C

Kruskal selecciona CB (1), AC (2) y BD (3). Las tres aristas conectan los cuatro vértices sin ciclos y su peso total es 6. [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 20 · C

KMZ empaqueta en ZIP el documento KML y los recursos que necesita, como iconos o imágenes. El paquete permite distribuir juntos esos ficheros asociados. [Google, documentación de archivos KMZ](https://developers.google.com/kml/documentation/kmzarchives) · [Bloque II, tema 3, § 4.9](../../bloque-02-tecnologia-basica/tema-03.md#49-formatos-de-información-geográfica).

## Pregunta 21 · B

BFS guarda los vértices descubiertos en una cola FIFO. Procesar primero los que se descubrieron antes garantiza que se complete un nivel antes de avanzar al siguiente. [Bloque II, tema 3, § 1.6](../../bloque-02-tecnologia-basica/tema-03.md#16-colas-y-bicolas) · [Bloque II, tema 3, § 1.9](../../bloque-02-tecnologia-basica/tema-03.md#19-grafos).

## Pregunta 22 · C

En una bicola de entrada restringida, todos los elementos se insertan por el mismo extremo. Se pueden retirar tanto por ese extremo como por el opuesto. [NIST, deque](https://xlinux.nist.gov/dads/HTML/deque.html) · [Bloque II, tema 3, § 1.6](../../bloque-02-tecnologia-basica/tema-03.md#16-colas-y-bicolas).

## Pregunta 23 · A

En un nodo de árbol B, las claves separan intervalos correspondientes a sus hijos. Si admite como máximo seis hijos, puede almacenar hasta cinco claves separadoras. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 24 · B

Con el nodo ya localizado, se ajustan las referencias de sus dos vecinos y, si procede, las de cabeza o cola. El número de operaciones es fijo, de modo que el coste es Θ(1). [Bloque II, tema 3, § 1.4](../../bloque-02-tecnologia-basica/tema-03.md#14-listas-enlazadas).

## Pregunta 25 · B

Un tipo abstracto de datos define las operaciones disponibles y las garantías sobre sus resultados. Una estructura de datos concreta establece cómo se representan y manejan internamente. [Bloque II, tema 3, § 1.1](../../bloque-02-tecnologia-basica/tema-03.md#11-concepto-de-tipo-de-dato-y-abstracción).

## Pregunta 26 · D

Un invariante se cumple antes de comenzar el bucle y se conserva al completar cada iteración. Al terminar, se usa junto con la condición de salida para justificar el resultado. [Bloque II, tema 3, § 3.8](../../bloque-02-tecnologia-basica/tema-03.md#38-comprobación-de-algoritmos).

## Pregunta 27 · C

El postorden visita primero el subárbol izquierdo, luego el derecho y finalmente la raíz. Se recorren [5, 15, 10] y [25, 30], y se añade al final el 20. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 28 · C

`.odp` identifica habitualmente una presentación OpenDocument. Corresponde al tipo de documento de presentaciones definido en la familia ODF. [OASIS, especificación OpenDocument](https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=office) · [Bloque II, tema 3, § 4.3](../../bloque-02-tecnologia-basica/tema-03.md#43-formatos-documentales-y-ofimáticos).

## Pregunta 29 · B

Un heap file almacena registros sin mantener un orden por clave. Puede incorporar registros al final o reutilizar espacio libre según la implementación. [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 30 · B

El ajuste de abajo arriba parte de los nodos internos y hunde cada elemento donde corresponda. Hay muchos nodos cerca de las hojas que requieren pocos pasos, de modo que el coste total es lineal. [MIT, construcción lineal de un montículo](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/40d4851e550507ca14dc778b9b2266cc_MIT6_006S20_lec8.pdf#page=6) · [Bloque II, tema 3, § 1.8](../../bloque-02-tecnologia-basica/tema-03.md#18-colas-de-prioridad-y-montículos).

## Pregunta 31 · A

Un trie organiza las cadenas por sus prefijos. Tras seguir los caracteres del prefijo buscado, el subárbol alcanzado contiene las cadenas que lo comparten. [NIST, trie](https://xlinux.nist.gov/dads/HTML/trie.html) · [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 32 · D

TAR reúne archivos y metadatos en un único flujo. GZIP comprime ese flujo, por lo que la combinación permite distribuir varios ficheros en un archivo `.tar.gz`. [GNU, manual de TAR](https://www.gnu.org/software/tar/manual/) · [Bloque II, tema 3, § 4.6](../../bloque-02-tecnologia-basica/tema-03.md#46-compresión-y-empaquetado).

## Pregunta 33 · D

En el almacenamiento por filas, antes de A[2,3] hay dos filas de seis elementos y tres elementos de su propia fila. El desplazamiento es (2 × 6 + 3) × 4 = 60 bytes. [Bloque II, tema 3, § 1.3](../../bloque-02-tecnologia-basica/tema-03.md#13-vectores-matrices-y-registros).

## Pregunta 34 · C

Kruskal considera las aristas en orden creciente de peso. Añade una arista cuando conecta dos componentes distintos, con lo que evita los ciclos. [NIST, algoritmo de Kruskal](https://xlinux.nist.gov/dads/HTML/kruskalsalgo.html) · [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 35 · C

Un índice secundario ofrece una vía de acceso por un criterio distinto del que organiza el fichero. Sus entradas localizan los registros o bloques a partir de esa otra clave. [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 36 · B

En un grafo sin pesos, BFS visita primero los vértices a una arista del origen y después los de niveles sucesivos. El primer descubrimiento corresponde a una distancia mínima en número de aristas. [NIST, búsqueda en anchura](https://xlinux.nist.gov/dads/HTML/breadthfirst.html) · [Bloque II, tema 3, § 1.9](../../bloque-02-tecnologia-basica/tema-03.md#19-grafos) · [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 37 · A

La primera posición media del vector es el índice 3, con valor 14. La búsqueda continúa entre los índices 4 y 6 y compara su elemento central, 21, que coincide. [Bloque II, tema 3, § 3.4](../../bloque-02-tecnologia-basica/tema-03.md#34-algoritmos-de-búsqueda).

## Pregunta 38 · C

En preorden se visita la raíz antes del subárbol izquierdo y del derecho. La clave 12 queda como hija izquierda de 15, por lo que la secuencia es 20, 10, 5, 15, 12 y 30. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 39 · B

DEFLATE representa repeticiones mediante referencias de tipo LZ77. Esas referencias y los símbolos literales se codifican con Huffman. [RFC 1951, DEFLATE](https://www.rfc-editor.org/rfc/rfc1951) · [Bloque II, tema 3, § 4.6](../../bloque-02-tecnologia-basica/tema-03.md#46-compresión-y-empaquetado).

## Pregunta 40 · B

SVG describe formas, texto y otras propiedades gráficas mediante elementos XML. Las formas se representan como geometría escalable. [W3C, SVG 2](https://www.w3.org/TR/SVG2/) · [Bloque II, tema 3, § 4.4](../../bloque-02-tecnologia-basica/tema-03.md#44-formatos-de-imagen).

## Pregunta 41 · A

Matroska es un contenedor que puede reunir pistas de vídeo, audio y subtítulos, junto con metadatos. Cada pista utiliza su propio formato o códec. [RFC 9559, Matroska Media Container](https://www.rfc-editor.org/rfc/rfc9559) · [Bloque II, tema 3, § 4.5](../../bloque-02-tecnologia-basica/tema-03.md#45-formatos-de-audio-y-vídeo).

## Pregunta 42 · B

Un índice disperso con claves mínimas de bloque permite buscar hacia atrás el mayor límite inferior que no supera la clave solicitada. Para 275, ese límite es 200; el bloque siguiente empieza en 300. [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 43 · C

Los ocho octetos 89 50 4E 47 0D 0A 1A 0A constituyen la firma que identifica el comienzo de un fichero PNG. [W3C, especificación PNG](https://www.w3.org/TR/png/) · [Bloque II, tema 3, § 4.1](../../bloque-02-tecnologia-basica/tema-03.md#41-concepto-identificación-y-codificación) · [Bloque II, tema 3, § 4.4](../../bloque-02-tecnologia-basica/tema-03.md#44-formatos-de-imagen).

## Pregunta 44 · C

Las tres claves dan resto 3 módulo 11. El sondeo sitúa 14 en 3 y 25 en 4; al encontrar ambas ocupadas, 36 queda en la posición 5. [Bloque II, tema 3, § 1.10](../../bloque-02-tecnologia-basica/tema-03.md#110-conjuntos-diccionarios-y-tablas-hash).

## Pregunta 45 · A

Después de cada comparación de tres vías se conserva, como máximo, una mitad del intervalo restante. Con 31 elementos, el camino más largo examina intervalos de 31, 15, 7, 3 y 1: cinco comparaciones. [Bloque II, tema 3, § 3.4](../../bloque-02-tecnologia-basica/tema-03.md#34-algoritmos-de-búsqueda).

## Pregunta 46 · B

En un árbol B+ se baja por los nodos internos hasta la primera hoja pertinente. Las hojas enlazadas permiten continuar en orden de clave y recorrer el intervalo de datos o referencias sin repetir la bajada por cada entrada. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles) · [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 47 · B

La ordenación externa por mezcla carga partes que caben en memoria y crea tramos ordenados. Posteriormente fusiona esos tramos leyendo sus datos de manera secuencial. [NIST, ordenación externa](https://xlinux.nist.gov/dads/HTML/externalsort.html) · [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 48 · A

El 40 se inserta en la rama derecha del hijo izquierdo de 50. El caso izquierda-derecha se corrige girando primero a la izquierda en 30 y luego a la derecha en 50, con 40 como nueva raíz. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 49 · D

El índice 9 indica que hay nueve registros completos antes del solicitado. Sumando la cabecera se obtiene 128 + 9 × 80 = 848 bytes desde el inicio del fichero. [Bloque II, tema 3, § 2.2](../../bloque-02-tecnologia-basica/tema-03.md#22-registros-claves-y-bloqueo).

## Pregunta 50 · A

El inorden visita primero el subárbol izquierdo, luego la raíz y después el derecho. En un ABB con claves distintas, ese orden coincide con el de menor a mayor. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles) · [Bloque II, tema 3, § 3.4](../../bloque-02-tecnologia-basica/tema-03.md#34-algoritmos-de-búsqueda).

## Pregunta 51 · D

La dispersión agrupa las claves por el resultado de la función hash. Las claves cercanas pueden quedar separadas y una consulta por intervalo resulta más directa en una estructura que conserva el orden. [Bloque II, tema 3, § 1.10](../../bloque-02-tecnologia-basica/tema-03.md#110-conjuntos-diccionarios-y-tablas-hash) · [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 52 · B

Un fichero secuencial ordenado guarda los registros en el orden de su clave principal. Basta leerlos uno tras otro para producir el recorrido solicitado. [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 53 · D

El mínimo del vector inicial es 2, situado en el índice 3. Al intercambiar ese elemento con el 8 de la primera posición, el vector queda [2, 4, 6, 8, 5]. [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 54 · B

`.xltm` es el formato de plantilla de Excel habilitada para macros. El formato habitual de libro habilitado para macros utiliza `.xlsm`. [Microsoft Learn, formatos de Office](https://learn.microsoft.com/en-us/office/compatibility/office-file-format-reference) · [Bloque II, tema 3, § 4.3](../../bloque-02-tecnologia-basica/tema-03.md#43-formatos-documentales-y-ofimáticos).

## Pregunta 55 · A

El vector debe estar ordenado según el mismo criterio usado para comparar la clave buscada. Solo así una comparación puede descartar con seguridad una mitad del intervalo. [NIST, búsqueda binaria](https://xlinux.nist.gov/dads/HTML/binarySearch.html) · [Bloque II, tema 3, § 3.4](../../bloque-02-tecnologia-basica/tema-03.md#34-algoritmos-de-búsqueda).

## Pregunta 56 · D

ISAM utiliza acceso secuencial indexado y áreas de desbordamiento para atender inserciones que no caben en el área principal. La acumulación de desbordamientos puede justificar una reorganización del fichero. [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 57 · A

El objeto emplea comillas dobles para los nombres de sus miembros, separa los pares con coma y usa `true` en minúsculas como literal booleano. Es una representación JSON válida. [RFC 8259, JSON](https://www.rfc-editor.org/rfc/rfc8259) · [Bloque II, tema 3, § 4.2](../../bloque-02-tecnologia-basica/tema-03.md#42-formatos-de-texto-y-datos-estructurados).

## Pregunta 58 · C

Un registro spanned puede comenzar en un bloque y continuar en otro. La implementación conserva la información necesaria para reconstruir sus fragmentos. [Bloque II, tema 3, § 2.2](../../bloque-02-tecnologia-basica/tema-03.md#22-registros-claves-y-bloqueo).

## Pregunta 59 · D

Shell sort realiza inserción dentro de subsecuencias cuyos elementos están separados por un salto. El salto disminuye hasta uno, cuando se completa una inserción ordinaria sobre el conjunto. [NIST, Shell sort](https://xlinux.nist.gov/dads/HTML/shellsort.html) · [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 60 · B

El campo contiene una coma, así que se encierra completo entre comillas dobles. Cada comilla del texto se duplica y se obtiene `"Madrid, ""España"""`. [RFC 4180, reglas de CSV](https://www.rfc-editor.org/rfc/rfc4180) · [Bloque II, tema 3, § 4.2](../../bloque-02-tecnologia-basica/tema-03.md#42-formatos-de-texto-y-datos-estructurados).

## Pregunta 61 · A

El sucesor inorden de un nodo con dos hijos es la primera clave mayor del ABB. Se encuentra siguiendo la rama derecha y después bajando a la izquierda hasta su mínimo. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 62 · D

Con índices desde cero, se acumulan siete elementos previos de ocho bytes. La dirección del elemento es 2000 + 7 × 8 = 2056. [Bloque II, tema 3, § 1.3](../../bloque-02-tecnologia-basica/tema-03.md#13-vectores-matrices-y-registros).

## Pregunta 63 · A

En un vector ascendente, cada clave nueva ya está después de su predecesora. La inserción directa comprueba el límite ordenado sin desplazar elementos, de modo que tarda Θ(n). [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 64 · A

Con índices desde cero, los hijos de la posición i están en 2i + 1 y 2i + 2, si existen. Con i = 4 corresponden a las posiciones 9 y 10. [Bloque II, tema 3, § 1.8](../../bloque-02-tecnologia-basica/tema-03.md#18-colas-de-prioridad-y-montículos).

## Pregunta 65 · A

El factor de carga divide el número de entradas entre el número de posiciones de la tabla. Para 60 entradas y 80 posiciones vale 60 ÷ 80 = 0,75. [Bloque II, tema 3, § 1.10](../../bloque-02-tecnologia-basica/tema-03.md#110-conjuntos-diccionarios-y-tablas-hash).

## Pregunta 66 · C

Por columnas se recorren primero tres columnas completas de cuatro filas y después dos posiciones de la columna elegida. El desplazamiento es (3 × 4 + 2) × 4 = 56 bytes. [Bloque II, tema 3, § 1.3](../../bloque-02-tecnologia-basica/tema-03.md#13-vectores-matrices-y-registros).

## Pregunta 67 · C

Θ expresa una cota ajustada: a partir de cierto tamaño, la función queda acotada por debajo y por encima mediante múltiplos positivos de la misma función de referencia. [Bloque II, tema 3, § 3.3](../../bloque-02-tecnologia-basica/tema-03.md#33-complejidad-y-eficiencia).

## Pregunta 68 · D

`.shx` almacena el índice que localiza los registros de geometría del fichero `.shp`. Los atributos tabulares del conjunto básico se conservan en `.dbf`. [Esri, descripción técnica de Shapefile](https://www.esri.com/library/whitepapers/pdfs/shapefile.pdf) · [Bloque II, tema 3, § 4.9](../../bloque-02-tecnologia-basica/tema-03.md#49-formatos-de-información-geográfica).

## Pregunta 69 · D

Los rojo-negro controlan su altura mediante reglas de color y un mismo recuento de nodos negros en los caminos correspondientes. La exigencia de un factor de equilibrio por nodo en {−1, 0, 1} caracteriza a los AVL. [NIST, árbol rojo-negro](https://xlinux.nist.gov/dads/HTML/redblack.html) · [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 70 · D

En un AVL, las alturas de los subárboles izquierdo y derecho difieren como máximo en uno. Al restar derecha de izquierda, los únicos factores permitidos son −1, 0 y 1. [NIST, árbol AVL](https://xlinux.nist.gov/dads/HTML/avltree.html) · [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 71 · B

Las longitudes variables impiden calcular el comienzo con un salto fijo. Una tabla de desplazamientos permite acceder al registro por su posición. [Bloque II, tema 3, § 2.2](../../bloque-02-tecnologia-basica/tema-03.md#22-registros-claves-y-bloqueo).

## Pregunta 72 · B

34 registros ocupan 34 × 120 = 4080 bytes y dejan 16 libres. Un registro más superaría los 4096 bytes y el enunciado prohíbe partirlo. [Bloque II, tema 3, § 2.2](../../bloque-02-tecnologia-basica/tema-03.md#22-registros-claves-y-bloqueo).

## Pregunta 73 · C

La memoización guarda el resultado de cada subproblema resuelto y lo reutiliza cuando el subproblema reaparece. Es útil en programación dinámica cuando hay subproblemas solapados. [Bloque II, tema 3, § 3.6](../../bloque-02-tecnologia-basica/tema-03.md#36-estrategias-de-diseño-de-algoritmos).

## Pregunta 74 · D

Para cada valor fijo de i, el cuerpo interior se ejecuta i veces. El total es la suma 1 + 2 + … + n = n(n+1)/2. [Bloque II, tema 3, § 3.3](../../bloque-02-tecnologia-basica/tema-03.md#33-complejidad-y-eficiencia).

## Pregunta 75 · A

Los registros ocupan 122 880 bytes, que llenan exactamente treinta bloques de 4096 bytes. Si se exigiera mantener cada registro entero en un bloque, cabrían 34 por bloque y harían falta 31 bloques. [Bloque II, tema 3, § 2.2](../../bloque-02-tecnologia-basica/tema-03.md#22-registros-claves-y-bloqueo).

## Pregunta 76 · C

Quicksort particiona alrededor de un pivote y ordena las particiones resultantes. Si se separa reiteradamente un solo elemento del resto, los tamaños recorridos suman trabajo cuadrático. [NIST, Quicksort](https://xlinux.nist.gov/dads/HTML/quicksort.html) · [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 77 · A

En un árbol enraizado cada nodo distinto de la raíz tiene exactamente una arista que lo une a su padre. Para 43 nodos, eso da 42 aristas. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles) · [Bloque II, tema 3, § 1.9](../../bloque-02-tecnologia-basica/tema-03.md#19-grafos).

## Pregunta 78 · B

Tras k duplicaciones, la variable vale 2 elevado a k. El bucle termina al alcanzar n y, por tanto, el número de iteraciones crece como Θ(log n). [Bloque II, tema 3, § 3.3](../../bloque-02-tecnologia-basica/tema-03.md#33-complejidad-y-eficiencia).

## Pregunta 79 · C

Se intercambia 6 con 2, después con 5 y finalmente con 1. La pasada deja [2, 5, 1, 6], con el mayor valor al final. [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 80 · D

Counting sort inicializa y recorre el vector de recuentos de k posiciones. También recorre los n elementos para contar y construir la salida, con un coste ajustado Θ(n + k). [NIST, counting sort](https://xlinux.nist.gov/dads/HTML/countingsort.html) · [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 81 · A

El preorden identifica a 8 como raíz y el inorden sitúa [3, 5] en su subárbol izquierdo. Dentro de ese tramo, 3 es la raíz y 5 aparece después, por lo que es su hijo derecho. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 82 · D

Un min-heap binario coloca el mínimo en la raíz. Al extraerlo, sustituye ese nodo y reajusta por un camino de longitud logarítmica. [NIST, montículo binario](https://xlinux.nist.gov/dads/HTML/binaryheap.html) · [Bloque II, tema 3, § 1.8](../../bloque-02-tecnologia-basica/tema-03.md#18-colas-de-prioridad-y-montículos).

## Pregunta 83 · A

Bellman-Ford relaja todas las aristas hasta V − 1 veces. Si posteriormente aún se puede mejorar una distancia alcanzable desde el origen, detecta un ciclo de peso negativo alcanzable. [NIST, Bellman-Ford](https://xlinux.nist.gov/dads/HTML/bellmanford.html) · [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 84 · A

El número mágico es un patrón de bytes empleado para reconocer formatos a partir del contenido. Una extensión o un tipo MIME declarado puede ser incorrecto. [Bloque II, tema 3, § 4.1](../../bloque-02-tecnologia-basica/tema-03.md#41-concepto-identificación-y-codificación).

## Pregunta 85 · D

ESDS almacena los registros en su orden de entrada. Su posición física refleja la secuencia en la que se incorporaron al conjunto VSAM. [IBM, tipos de conjuntos de datos VSAM](https://www.ibm.com/docs/en/zos/3.2.0?topic=types-summary-vsam-data-set) · [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 86 · C

Heapsort construye el montículo en el propio vector y coloca repetidamente su extremo en la zona ya ordenada. Con reajustes iterativos, el total es O(n log n) en tiempo y O(1) en espacio auxiliar. Quicksort con la recursión directa puede acumular un número lineal de llamadas y tardar tiempo cuadrático en el peor caso. [NIST, Heapsort](https://xlinux.nist.gov/dads/HTML/heapSort.html) · [Bloque II, tema 3, § 1.8](../../bloque-02-tecnologia-basica/tema-03.md#18-colas-de-prioridad-y-montículos) · [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 87 · D

Con crecimiento geométrico, las copias de las realocaciones suman una serie geométrica de coste lineal a lo largo de n inserciones. Al repartir ese coste entre todas ellas, añadir al final cuesta Θ(1) amortizado. [Bloque II, tema 3, § 1.3](../../bloque-02-tecnologia-basica/tema-03.md#13-vectores-matrices-y-registros) · [Bloque II, tema 3, § 3.3](../../bloque-02-tecnologia-basica/tema-03.md#33-complejidad-y-eficiencia).

## Pregunta 88 · D

KSDS mantiene el acceso por una clave principal y utiliza un índice para localizar los registros. Es la organización por clave de VSAM. [IBM, tipos de conjuntos de datos VSAM](https://www.ibm.com/docs/en/zos/3.2.0?topic=types-summary-vsam-data-set) · [Bloque II, tema 3, § 2.3](../../bloque-02-tecnologia-basica/tema-03.md#23-organización-y-modos-de-acceso).

## Pregunta 89 · A

PE significa Portable Executable y es el formato que Windows utiliza habitualmente para ejecutables y bibliotecas. Define cabeceras y secciones que el cargador interpreta. [Microsoft Learn, formato PE](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format) · [Bloque II, tema 3, § 4.7](../../bloque-02-tecnologia-basica/tema-03.md#47-formatos-ejecutables-paquetes-y-datos-binarios).

## Pregunta 90 · A

La matriz de adyacencia tiene una fila y una columna por vértice, independientemente de cuántas aristas existan. Sus V × V posiciones requieren Θ(V²) de almacenamiento. [Bloque II, tema 3, § 1.9](../../bloque-02-tecnologia-basica/tema-03.md#19-grafos).

## Pregunta 91 · D

Primero se guarda el antiguo sucesor de A mediante `X.siguiente = A.siguiente`. Después se asigna `A.siguiente = X`, con lo que X ocupa la nueva posición sin perder la continuación de la lista. [Bloque II, tema 3, § 1.4](../../bloque-02-tecnologia-basica/tema-03.md#14-listas-enlazadas).

## Pregunta 92 · D

El primer `pop()` retira 9 y el segundo retira 2. La pila queda [4, 7] desde la base, por lo que `peek()` devuelve 7. [Bloque II, tema 3, § 1.5](../../bloque-02-tecnologia-basica/tema-03.md#15-pilas).

## Pregunta 93 · B

PDF/A es la familia ISO 19005 orientada a la conservación de documentos a largo plazo. Impone requisitos destinados a que el documento pueda reproducirse de forma autónoma en el futuro. [Library of Congress, familia PDF/A](https://www.loc.gov/preservation/digital/formats/fdd/fdd000318.shtml) · [Bloque II, tema 3, § 4.3](../../bloque-02-tecnologia-basica/tema-03.md#43-formatos-documentales-y-ofimáticos) · [Bloque II, tema 3, § 4.10](../../bloque-02-tecnologia-basica/tema-03.md#410-interoperabilidad-integridad-y-conservación).

## Pregunta 94 · D

El 2 se inserta al final y sube sobre su padre, 5. Después sube sobre el 3 de la raíz y queda [2, 8, 3, 12, 10, 5]. [Bloque II, tema 3, § 1.8](../../bloque-02-tecnologia-basica/tema-03.md#18-colas-de-prioridad-y-montículos).

## Pregunta 95 · B

Floyd-Warshall actualiza la distancia de cada par pasando, cuando conviene, por un vértice intermedio. Recorrer todos los intermedios y todos los pares tiene coste O(V³). [NIST, Floyd-Warshall](https://xlinux.nist.gov/dads/HTML/floydWarshall.html) · [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 96 · D

Cada clave nueva es mayor que todas las anteriores y queda como hijo derecho de la última. Se forma una cadena de n nodos cuya altura es n − 1 aristas. [Bloque II, tema 3, § 1.7](../../bloque-02-tecnologia-basica/tema-03.md#17-árboles).

## Pregunta 97 · B

En radix sort LSD se empieza por el dígito menos significativo. La estabilidad conserva, entre claves empatadas en el dígito actual, el orden conseguido con los dígitos menos significativos anteriores. [NIST, radix sort](https://xlinux.nist.gov/dads/HTML/radixsort.html) · [Bloque II, tema 3, § 3.5](../../bloque-02-tecnologia-basica/tema-03.md#35-algoritmos-de-ordenación).

## Pregunta 98 · D

La ruta A–B–C–D tiene coste 3 + 2 + 1 = 6. A–C–D cuesta 7 y A–B–D cuesta 10, de modo que el mínimo es 6. [Bloque II, tema 3, § 3.7](../../bloque-02-tecnologia-basica/tema-03.md#37-algoritmos-sobre-grafos).

## Pregunta 99 · A

La eliminación lógica registra una marca de inactividad en el registro. La eliminación física retira el registro o recupera el espacio que ocupaba, según la organización del fichero. [Bloque II, tema 3, § 2.4](../../bloque-02-tecnologia-basica/tema-03.md#24-operaciones-y-tipos-de-ficheros).

## Pregunta 100 · B

Los bucles son consecutivos, así que sus costes se suman. Las 2n iteraciones de coste fijo siguen teniendo una cota ajustada Θ(n). [Bloque II, tema 3, § 3.3](../../bloque-02-tecnologia-basica/tema-03.md#33-complejidad-y-eficiencia).

## Pregunta 101 · C

AV1 es un códec de compresión de vídeo; no es un sistema operativo ni una tecnología de realidad aumentada. [Bloque II, tema 3, § 4](../../bloque-02-tecnologia-basica/tema-03.md#4-formatos-de-información-y-ficheros) · [INAP · 2021-11-06 · pregunta 29](../../examenes/tai-l-2021.json).

## Pregunta 102 · C

Dijkstra obtiene caminos de coste mínimo desde un origen cuando los pesos no son negativos. [Bloque II, tema 3, § 3](../../bloque-02-tecnologia-basica/tema-03.md#3-algoritmos) · [INAP · 2023-09-17 · pregunta 29](../../examenes/tai-l-2023.json).

## Pregunta 103 · D

PDF/X es la familia orientada al intercambio de artes gráficas para impresión; PDF/I no es esa variante. [Bloque II, tema 3, § 4](../../bloque-02-tecnologia-basica/tema-03.md#4-formatos-de-información-y-ficheros) · [INAP · 2023-09-17 · pregunta 30](../../examenes/tai-l-2023.json).

## Pregunta 104 · C

Los árboles 2-3-4 son árboles equilibrados multiway, cuyos nodos internos pueden tener 2, 3 o 4 hijos. [Bloque II, tema 3, § 1](../../bloque-02-tecnologia-basica/tema-03.md#1-tipos-abstractos-y-estructuras-de-datos) · [INAP · 2024-12-14 · pregunta 23](../../examenes/tai-l-2024-a.json).

## Pregunta 105 · D

Una cola FIFO puede implementarse con una lista enlazada dinámica o con un array circular. [Bloque II, tema 3, § 1](../../bloque-02-tecnologia-basica/tema-03.md#1-tipos-abstractos-y-estructuras-de-datos) · [INAP · 2024-12-14 · pregunta 24](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · D

El TAD define operaciones abstractas y la implementación las concreta; en Java una clase implementa una interfaz, no a la inversa. [Bloque II, tema 3, § 1](../../bloque-02-tecnologia-basica/tema-03.md#1-tipos-abstractos-y-estructuras-de-datos) · [INAP · 2024-12-14 · pregunta 25](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · B

RFC 4180 define registros separados por CRLF y comillas para campos con comas, comillas o saltos de línea. [Bloque II, tema 3, § 4](../../bloque-02-tecnologia-basica/tema-03.md#4-formatos-de-información-y-ficheros) · [INAP · 2026-05-23 · pregunta 29](../../examenes/tai-l-2026-a.json).

## Pregunta 108 · C

JSON admite objetos, arrays, números, cadenas y literales true, false y null; no existe un tipo fecha propio. [Bloque II, tema 3, § 4](../../bloque-02-tecnologia-basica/tema-03.md#4-formatos-de-información-y-ficheros) · [INAP · 2026-05-23 · pregunta 30](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · D

En la formulación habitual de árbol rojo-negro, la raíz es negra y todos los caminos hacia hojas NIL tienen igual altura negra. [Bloque II, tema 3, § 1](../../bloque-02-tecnologia-basica/tema-03.md#1-tipos-abstractos-y-estructuras-de-datos) · [INAP · 2026-05-23 · pregunta 41](../../examenes/tai-l-2026-a.json).

## Pregunta 110 · D

El recorrido preorden procesa primero la raíz, después izquierda y finalmente derecha. [Bloque II, tema 3, § 1](../../bloque-02-tecnologia-basica/tema-03.md#1-tipos-abstractos-y-estructuras-de-datos) · [INAP · 2026-07-24 · pregunta 22](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 111 · A

Con raíz en nivel 1, cuatro niveles completos permiten 1+2+4+8=15 nodos. [Bloque II, tema 3, § 1](../../bloque-02-tecnologia-basica/tema-03.md#1-tipos-abstractos-y-estructuras-de-datos) · [INAP · 2026-07-24 · pregunta 26](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 112 · C

RFC 8259 distingue objetos (colecciones no ordenadas de pares) de arrays (secuencias ordenadas). [Bloque II, tema 3, § 4](../../bloque-02-tecnologia-basica/tema-03.md#4-formatos-de-información-y-ficheros) · [INAP · 2026-07-24 · pregunta 28](../../examenes/tai-l-2026-extraordinario.json).
