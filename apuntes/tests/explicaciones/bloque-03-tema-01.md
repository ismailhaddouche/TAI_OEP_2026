# Anexo explicativo de tests · III.1. Modelado de datos, metodologías y reglas. Entidades, atributos y relaciones. Diseño de bases de datos. Diseño lógico y físico. El modelo lógico relacional. Normalización.

[Cuestionario y solucionario](../bloque-03-tema-01.md)

## Pregunta 1 · B

Una entidad puede necesitar una propietaria para existir y disponer de un identificador propio. En la dependencia de identificación, la clave de la propietaria interviene en la identificación de la dependiente. [Bloque III, tema 1, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#45-entidades-débiles-relaciones-recursivas-y-ternarias).

## Pregunta 2 · A

El DFD representa los procesos que transforman información y los flujos que la transportan entre procesos, almacenes y entidades externas. [MÉTRICA v3, técnicas y prácticas](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf) · [Bloque III, tema 1, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#14-métrica-versión-3-y-técnicas-de-análisis) · [Bloque III, tema 1, § 1.5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#151-concepto-y-elementos).

## Pregunta 3 · B

La clave se propaga al pasar del modelo conceptual al relacional. En la tabla que la recibe permite identificar la fila de origen mediante una clave foránea. [Bloque III, tema 1, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves) · [Bloque III, tema 1, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#42-transformación-de-una-relación-1n).

## Pregunta 4 · C

La reunión sin pérdida garantiza que se reconstruyan exactamente las tuplas originales. Comprobar cada dependencia en las tablas resultantes es una garantía distinta que la descomposición en FNBC puede perder. [Bloque III, tema 1, § 7.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#75-forma-normal-de-boyce-codd-fnbc) · [Bloque III, tema 1, § 7.8](../../bloque-03-desarrollo-de-sistemas/tema-01.md#78-descomposición-sin-pérdida-y-preservación-de-dependencias).

## Pregunta 5 · A

La DKNF exige que las restantes restricciones del esquema puedan deducirse de los dominios admitidos y de las claves. [Bloque III, tema 1, § 7.7](../../bloque-03-desarrollo-de-sistemas/tema-01.md#77-quinta-forma-normal-5fn-y-formas-adicionales).

## Pregunta 6 · A

Al guardar la jerarquía en una tabla, un discriminador indica el subtipo que corresponde a la fila. Su valor permite aplicar las reglas propias de ese subtipo. [Bloque III, tema 1, § 4.6](../../bloque-03-desarrollo-de-sistemas/tema-01.md#46-transformación-de-generalizaciones-y-especializaciones).

## Pregunta 7 · D

Reflexividad, aumento y transitividad son los axiomas de Armstrong. Permiten deducir únicamente dependencias válidas y obtener todas las que se siguen de las dependencias de partida. [Bloque III, tema 1, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#63-axiomas-de-armstrong).

## Pregunta 8 · D

El almacén es el elemento pasivo del DFD que conserva la información. Los procesos son los que la transforman. [MÉTRICA v3, técnicas y prácticas](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf) · [Bloque III, tema 1, § 1.5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#151-concepto-y-elementos).

## Pregunta 9 · C

La segunda forma normal exige que cada atributo no primo dependa completamente de cada clave candidata. Depender solo de una parte de la clave compuesta infringe esa condición. [Bloque III, tema 1, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#62-dependencias-completas-parciales-y-transitivas) · [Bloque III, tema 1, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#73-segunda-forma-normal-2fn).

## Pregunta 10 · A

El tipo entero y el intervalo de 0 a 10 delimitan los valores admisibles de `puntuación`. Ambas condiciones pertenecen al dominio del atributo. [Bloque III, tema 1, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#22-atributos-y-dominios) · [Bloque III, tema 1, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#33-restricciones-de-integridad-y-valores-nulos).

## Pregunta 11 · C

Los índices y la organización del almacenamiento determinan cómo se guardan y localizan los datos. Son decisiones del diseño físico. [Bloque III, tema 1, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#12-niveles-de-abstracción) · [Bloque III, tema 1, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#84-índices-y-organización-de-almacenamiento).

## Pregunta 12 · D

El grado de una asociación cuenta los tipos de entidad que intervienen. Si intervienen tres tipos, la asociación es ternaria. [Bloque III, tema 1, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#23-relaciones-grado-y-roles).

## Pregunta 13 · B

La regla 10 exige que las restricciones de integridad se definan en el gestor. La regla 11 exige que el acceso lógico sea independiente de la distribución de los datos. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 14 · A

La reunión externa completa conserva las coincidencias y también las tuplas sin pareja de los dos lados. Los atributos del lado ausente se completan con valores nulos. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 15 · B

La agregación convierte una asociación y las entidades que participan en ella en una unidad de abstracción. Esa unidad puede intervenir en otra asociación con la tercera entidad. [Bloque III, tema 1, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-01.md#26-modelo-entidad-relación-extendido-eer).

## Pregunta 16 · C

Unión, intersección y diferencia comparan tuplas por posición. Requieren el mismo número de atributos y dominios compatibles en las posiciones correspondientes. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 17 · C

La generalización parte de tipos particulares y reúne lo común en un supertipo. Aquí `Empleado` recoge lo que comparten `EmpleadoFijo` y `EmpleadoTemporal`. [Bloque III, tema 1, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-01.md#26-modelo-entidad-relación-extendido-eer).

## Pregunta 18 · A

El dominio define los valores válidos de un atributo. En este caso, `estado` solo admite `abierto`, `cerrado` y `archivado`. [Bloque III, tema 1, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#22-atributos-y-dominios).

## Pregunta 19 · D

Una entidad débil en sentido estricto carece de un identificador completo propio. La clave de la propietaria se combina con la clave parcial para distinguir sus ocurrencias. [Bloque III, tema 1, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#25-notación-de-chen) · [Bloque III, tema 1, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#45-entidades-débiles-relaciones-recursivas-y-ternarias).

## Pregunta 20 · C

Un atributo compuesto se puede desglosar en componentes con significado propio. Los componentes de `Dirección` son `calle`, `número` y `municipio`. [Bloque III, tema 1, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#22-atributos-y-dominios).

## Pregunta 21 · C

C no es superclave, aunque B es primo por pertenecer a la clave candidata AB. La dependencia C → B se admite en 3FN, pero FNBC exige que todo determinante de una dependencia no trivial sea superclave. [Bloque III, tema 1, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#74-tercera-forma-normal-3fn) · [Bloque III, tema 1, § 7.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#75-forma-normal-de-boyce-codd-fnbc).

## Pregunta 22 · D

En «supervisa» interviene un único tipo de entidad, `Empleado`. La relación es unaria aunque en ella se distingan los roles de supervisor y supervisado. [Bloque III, tema 1, § 2.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#23-relaciones-grado-y-roles) · [Bloque III, tema 1, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#45-entidades-débiles-relaciones-recursivas-y-ternarias).

## Pregunta 23 · B

Un atributo multivalorado admite varios valores para la misma ocurrencia. El conjunto de teléfonos puede contener más de un número por cliente. [Bloque III, tema 1, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#22-atributos-y-dominios).

## Pregunta 24 · C

El diccionario de datos documenta el significado y la estructura de los elementos de información. En sus entradas se registran los valores admisibles y las restricciones que los afectan. [MÉTRICA v3, técnicas y prácticas](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf) · [Bloque III, tema 1, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#13-metodologías-de-diseño-y-reglas-de-negocio).

## Pregunta 25 · C

En un motor que ofrece ambas acciones, `ON UPDATE CASCADE` propaga un cambio de la clave referenciada y `ON DELETE CASCADE` borra las filas que la referencian. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 1, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#33-restricciones-de-integridad-y-valores-nulos) · [Bloque III, tema 1, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#82-tipos-de-datos-y-restricciones).

## Pregunta 26 · B

El cierre significa que los operandos y el resultado de cada operación son relaciones. Por eso se puede usar un resultado como entrada de la operación siguiente. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 27 · C

La selección σ aplica un predicado sobre las tuplas y conserva las que lo satisfacen. Aquí se conservan los expedientes abiertos con todos sus atributos. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 28 · B

En el cálculo de dominios, una variable representa el valor de un atributo. En el cálculo de tuplas, cada variable representa una tupla completa. [Bloque III, tema 1, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#52-cálculo-relacional).

## Pregunta 29 · A

La reunión natural compara por igualdad los atributos de igual nombre. Para `Persona` e `Inscripción` utiliza `id` y lo conserva una sola vez en el resultado. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 30 · D

En Chen se usa un óvalo doble para señalar que una misma ocurrencia puede tener varios valores de ese atributo. [Bloque III, tema 1, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#25-notación-de-chen).

## Pregunta 31 · A

Cada fila del lado N guarda la clave de su fila asociada del lado 1. La misma referencia puede aparecer en las distintas filas del lado N vinculadas a ella. [Bloque III, tema 1, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#42-transformación-de-una-relación-1n).

## Pregunta 32 · A

El diseño `inside-out` empieza por las entidades centrales y amplía el modelo hacia las que se relacionan con ellas. [Bloque III, tema 1, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#13-metodologías-de-diseño-y-reglas-de-negocio).

## Pregunta 33 · D

La regla 2 garantiza el acceso a un valor identificando la tabla, la fila por su clave primaria y la columna por su nombre. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 34 · C

La integridad referencial exige que un identificador de departamento almacenado en el empleado corresponda a un departamento existente. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 1, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#33-restricciones-de-integridad-y-valores-nulos) · [Bloque III, tema 1, § 4.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#42-transformación-de-una-relación-1n).

## Pregunta 35 · A

En la numeración de MÉTRICA v3, el nivel 0 es el diagrama de contexto. Resume el sistema en un proceso y muestra sus intercambios con el exterior. [MÉTRICA v3, descomposición del DFD](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf#page=45) · [Bloque III, tema 1, § 1.5.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#152-descomposición-y-balanceo).

## Pregunta 36 · D

La regla 5 exige un sublenguaje que cubra la definición, la consulta y la modificación de datos, así como la integridad, la autorización y las transacciones. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 37 · D

Una comparación ordinaria que incluye `NULL` devuelve `UNKNOWN`. Para comprobar si falta un valor se utiliza `IS NULL`. [Bloque III, tema 1, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#33-restricciones-de-integridad-y-valores-nulos).

## Pregunta 38 · B

La regla 3 establece un tratamiento sistemático de los valores nulos para representar información ausente o inaplicable con independencia del tipo de dato. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 39 · A

Edgar F. Codd formuló el modelo relacional en 1970. En él, las relaciones sirven para representar los datos con independencia de su almacenamiento. [Publicación de Codd, 1970](https://research.ibm.com/publications/a-relational-model-of-data-for-large-shared-data-banks) · [Bloque III, tema 1, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#31-relación-tupla-atributo-esquema-e-instancia) · [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 40 · D

La theta-reunión permite un predicado de comparación como «importe de la tarifa menor que importe del pedido». La equirreunión se limita a comparaciones de igualdad. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 41 · A

La clave alternativa satisface las mismas condiciones de unicidad y minimalidad que cualquier candidata. Se denomina alternativa porque se ha elegido otra como primaria. [Bloque III, tema 1, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves).

## Pregunta 42 · A

La clave artificial o subrogada se crea para identificar filas en el sistema. Un número generado puede servir como clave aunque carezca de significado en el negocio. [Bloque III, tema 1, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves).

## Pregunta 43 · A

El óvalo de contorno discontinuo indica que el valor se obtiene a partir de otros datos. Es la representación en Chen de un atributo derivado. [Bloque III, tema 1, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#25-notación-de-chen).

## Pregunta 44 · D

Una superclave identifica unívocamente las filas. Es candidata si, al retirar cualquiera de sus atributos, pierde esa capacidad. [Bloque III, tema 1, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves) · [Bloque III, tema 1, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#64-cierre-de-atributos-y-obtención-de-claves-candidatas).

## Pregunta 45 · C

La regla 6 exige que el sistema permita actualizar las vistas que son teóricamente actualizables. La condición se refiere a aquellas cuyas modificaciones pueden trasladarse a las tablas base. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 46 · C

La regla 7 exige que las operaciones de inserción, actualización y borrado puedan actuar sobre conjuntos de filas en una sola operación lógica. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 47 · D

La regla 4 exige que los metadatos se representen de forma relacional y puedan consultarse mediante el mismo lenguaje que los demás datos. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 48 · A

La regla 1 establece que toda información se representa en el nivel lógico como valores de atributos en tablas. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 49 · A

La reflexividad permite determinar subconjuntos, el aumento añade atributos a ambos lados y la transitividad encadena dependencias. Los tres constituyen la base de Armstrong. [Bloque III, tema 1, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#63-axiomas-de-armstrong).

## Pregunta 50 · B

El enfoque `bottom-up` parte de atributos y datos elementales. A partir de ellos forma agrupaciones y construye el esquema. [Bloque III, tema 1, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#13-metodologías-de-diseño-y-reglas-de-negocio).

## Pregunta 51 · A

Por aumento, de X → Y se deduce XZ → YZ, donde XZ e YZ representan las uniones con el mismo conjunto Z. [Bloque III, tema 1, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#63-axiomas-de-armstrong).

## Pregunta 52 · D

La regla 12 exige que el acceso de bajo nivel respete las restricciones de integridad aplicadas por el sistema relacional. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 53 · A

La instancia de una relación es el conjunto de tuplas que contiene en un instante. El esquema define su estructura y sigue siendo el mismo aunque cambien esas tuplas. [Bloque III, tema 1, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#31-relación-tupla-atributo-esquema-e-instancia).

## Pregunta 54 · B

En Chen se subraya de forma discontinua el nombre de la clave parcial. Para identificar una ocurrencia se combina su valor con la clave de la propietaria. [Bloque III, tema 1, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#25-notación-de-chen) · [Bloque III, tema 1, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#45-entidades-débiles-relaciones-recursivas-y-ternarias).

## Pregunta 55 · B

La totalidad obliga a que toda ocurrencia del supertipo figure en al menos un subtipo. La posibilidad de pertenecer a varios depende de otra restricción, la disyunción. [Bloque III, tema 1, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-01.md#26-modelo-entidad-relación-extendido-eer).

## Pregunta 56 · D

Yourdon/DeMarco y Gane-Sarson son dos notaciones clásicas para DFD. Entre ambas cambia la apariencia gráfica de procesos y almacenes. [Bloque III, tema 1, § 1.5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#151-concepto-y-elementos).

## Pregunta 57 · B

Los procesos primitivos se sitúan en el último nivel de descomposición. Su detalle ya permite redactar la especificación del proceso. [MÉTRICA v3, descomposición del DFD](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf#page=45) · [Bloque III, tema 1, § 1.5.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#152-descomposición-y-balanceo).

## Pregunta 58 · B

El rectángulo doble distingue en Chen a la entidad débil. El rombo doble se reserva para la relación que la identifica a través de su propietaria. [Bloque III, tema 1, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#25-notación-de-chen) · [Bloque III, tema 1, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#45-entidades-débiles-relaciones-recursivas-y-ternarias).

## Pregunta 59 · A

La clave primaria impone la identificación única y obligatoria de las filas. El índice es una estructura de acceso que puede ayudar a comprobar la restricción y agilizar búsquedas. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 1, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves) · [Bloque III, tema 1, § 8.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#84-índices-y-organización-de-almacenamiento).

## Pregunta 60 · B

Una dependencia es parcial cuando un subconjunto propio de la clave candidata ya determina el atributo. Al afectar a un atributo no primo, impide cumplir 2FN. [Bloque III, tema 1, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#62-dependencias-completas-parciales-y-transitivas) · [Bloque III, tema 1, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#73-segunda-forma-normal-2fn).

## Pregunta 61 · A

El rombo doble marca la relación identificadora en Chen. Esa relación conecta la entidad débil con su propietaria y aporta parte de su identificación. [Bloque III, tema 1, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#25-notación-de-chen) · [Bloque III, tema 1, § 4.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#45-entidades-débiles-relaciones-recursivas-y-ternarias).

## Pregunta 62 · B

La dependencia X → Y es trivial cuando cada atributo de Y pertenece a X. Dos tuplas que coinciden en X coinciden necesariamente en Y. [Bloque III, tema 1, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#61-definición-y-significado) · [Bloque III, tema 1, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#63-axiomas-de-armstrong).

## Pregunta 63 · B

La cardinalidad de una relación cuenta sus tuplas, que en este caso son 200. Los cinco atributos corresponden a su grado. [Bloque III, tema 1, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#31-relación-tupla-atributo-esquema-e-instancia).

## Pregunta 64 · C

El conjunto de atributos situado a la izquierda de X → Y es el determinante. Sus valores fijan los de los atributos situados a la derecha. [Bloque III, tema 1, § 6.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#61-definición-y-significado).

## Pregunta 65 · A

El proceso calcula el cierre del conjunto inicial respecto de las dependencias funcionales. Al estabilizarse, el resultado incluye todos los atributos que ese conjunto determina, incluidos los iniciales. [Bloque III, tema 1, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#64-cierre-de-atributos-y-obtención-de-claves-candidatas).

## Pregunta 66 · C

El flujo de datos representa la información en tránsito. La flecha indica su dirección y el rótulo identifica el contenido transportado. [MÉTRICA v3, técnicas y prácticas](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf) · [Bloque III, tema 1, § 1.5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#151-concepto-y-elementos).

## Pregunta 67 · B

La regla 0 es el criterio fundamental de Codd. Exige que un gestor que se presenta como relacional pueda gestionar la base mediante sus capacidades relacionales. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 68 · D

La primera forma normal exige un único valor de su dominio por atributo y tupla. Los grupos repetitivos deben representarse en filas o relaciones separadas. [IBM Db2, normalización](https://www.ibm.com/docs/en/db2-for-zos/12.0.0?topic=modeling-normalization-in-database-design) · [Bloque III, tema 1, § 7.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#72-primera-forma-normal-1fn).

## Pregunta 69 · B

Es primo cualquier atributo que forme parte de al menos una clave candidata. La elección de la clave primaria no modifica esa clasificación. [Bloque III, tema 1, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves) · [Bloque III, tema 1, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#74-tercera-forma-normal-3fn).

## Pregunta 70 · D

El diseño lógico transforma entidades y asociaciones en relaciones, claves y restricciones. Es la etapa que precede a las decisiones de almacenamiento físico. [Bloque III, tema 1, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#12-niveles-de-abstracción) · [Bloque III, tema 1, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#41-transformación-de-entidades-y-atributos).

## Pregunta 71 · C

Una ocurrencia es un ejemplar concreto de un tipo de entidad. Por ejemplo, un expediente individual es una ocurrencia del tipo `Expediente`. [Bloque III, tema 1, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#21-entidades-e-instancias).

## Pregunta 72 · C

La dependencia de Y respecto de X es completa si X determina Y y retirar cualquier atributo de X hace que deje de determinarlo. [Bloque III, tema 1, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#62-dependencias-completas-parciales-y-transitivas).

## Pregunta 73 · A

La integridad de entidad obliga a identificar todas las filas. La clave primaria debe ser única y ninguno de sus componentes puede ser nulo. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 1, § 3.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#32-claves) · [Bloque III, tema 1, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#33-restricciones-de-integridad-y-valores-nulos).

## Pregunta 74 · D

La pata de gallo expresa cardinalidad máxima «muchos» en ese extremo. El símbolo que la acompaña por el interior indica el mínimo. [Mermaid, cardinalidad en diagramas ER](https://mermaid.js.org/syntax/entityRelationshipDiagram.html#relationship-syntax) · [Bloque III, tema 1, § 2.7](../../bloque-03-desarrollo-de-sistemas/tema-01.md#27-notación-de-pata-de-gallo).

## Pregunta 75 · A

El círculo de Crow’s Foot indica participación mínima cero. Permite distinguir una asociación opcional de otra obligatoria. [Mermaid, cardinalidad en diagramas ER](https://mermaid.js.org/syntax/entityRelationshipDiagram.html#relationship-syntax) · [Bloque III, tema 1, § 2.7](../../bloque-03-desarrollo-de-sistemas/tema-01.md#27-notación-de-pata-de-gallo).

## Pregunta 76 · B

Se guarda `nombre_curso` junto a `id_curso` en `curso` y se deja `nota` en `matricula`. La nota sigue dependiendo de la pareja alumno–curso y el nombre se recupera mediante la referencia. [Bloque III, tema 1, § 6.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#62-dependencias-completas-parciales-y-transitivas) · [Bloque III, tema 1, § 7.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#73-segunda-forma-normal-2fn).

## Pregunta 77 · D

La edad se obtiene de la fecha de nacimiento y de la fecha de referencia del cálculo. Por depender de otros datos, es un atributo derivado. [Bloque III, tema 1, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#22-atributos-y-dominios).

## Pregunta 78 · B

MÉTRICA v3 denomina «diagrama 0» al nivel 1. Es la primera descomposición del proceso único que se muestra en el diagrama de contexto. [MÉTRICA v3, descomposición del DFD](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf#page=45) · [Bloque III, tema 1, § 1.5.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#152-descomposición-y-balanceo).

## Pregunta 79 · D

Un recubrimiento mínimo implica las mismas dependencias que el conjunto original. Tiene un atributo por lado derecho, determinantes sin atributos extraños y ninguna dependencia redundante. [Bloque III, tema 1, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#65-recubrimiento-mínimo).

## Pregunta 80 · A

La regla 8 separa el acceso lógico de los cambios en el almacenamiento. La regla 9 protege las aplicaciones frente a cambios compatibles en el propio esquema lógico. [Bloque III, tema 1, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#34-las-reglas-de-codd).

## Pregunta 81 · D

La 4FN exige que el determinante de cada dependencia multivaluada no trivial sea superclave. Así se evitan combinaciones redundantes de valores independientes. [Bloque III, tema 1, § 7.6](../../bloque-03-desarrollo-de-sistemas/tema-01.md#76-cuarta-forma-normal-4fn).

## Pregunta 82 · B

La proyección conserva únicamente los atributos seleccionados. En el álgebra relacional las tuplas forman un conjunto, de modo que las repeticiones se eliminan. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 83 · B

El modelo conceptual describe entidades, asociaciones y reglas del negocio con independencia del sistema gestor que se elija para la implementación. [Bloque III, tema 1, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#12-niveles-de-abstracción) · [Bloque III, tema 1, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#13-metodologías-de-diseño-y-reglas-de-negocio).

## Pregunta 84 · C

El balanceo conserva los flujos de entrada y salida que cruzan el límite del proceso. El nivel inferior puede introducir nuevos flujos que permanezcan dentro de ese límite. [MÉTRICA v3, descomposición del DFD](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf#page=45) · [Bloque III, tema 1, § 1.5.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#152-descomposición-y-balanceo).

## Pregunta 85 · B

MÉTRICA v3 contempla un enfoque estructurado y otro orientado a objetos. Sus técnicas incluyen DFD en el primero y diagramas UML en el segundo. [PAe, MÉTRICA v3](https://administracionelectronica.gob.es/pae_Home/pae_Documentacion/pae_Metodolog/pae_Metrica_v3.html) · [Bloque III, tema 1, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#14-métrica-versión-3-y-técnicas-de-análisis).

## Pregunta 86 · A

En un DFD clásico, los almacenes son pasivos. El traslado de datos de un almacén a otro se representa mediante un proceso que lee de uno y escribe en el otro. [MÉTRICA v3, técnicas y prácticas](https://administracionelectronica.gob.es/pae_Home/dam/jcr%3Ada7d91fa-d6bd-467c-be32-a72e27c603b3/METRICA_V3_Tecnicas.pdf) · [Bloque III, tema 1, § 1.5.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#153-reglas-de-construcción-y-tipos-de-flujo).

## Pregunta 87 · A

El enfoque `top-down` empieza por la visión más general. La descompone sucesivamente hasta identificar entidades y elementos más concretos. [Bloque III, tema 1, § 1.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#13-metodologías-de-diseño-y-reglas-de-negocio).

## Pregunta 88 · C

El grado de una relación es el número de atributos de su esquema. El número de tuplas corresponde a la cardinalidad. [Bloque III, tema 1, § 3.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#31-relación-tupla-atributo-esquema-e-instancia).

## Pregunta 89 · A

Peter P. Chen publicó en 1976 la propuesta del modelo entidad–relación, en la que distingue los objetos de interés y las asociaciones entre ellos. [Publicación de Chen, 1976](https://doi.org/10.1145/320434.320440) · [Bloque III, tema 1, § 2.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#21-entidades-e-instancias) · [Bloque III, tema 1, § 2.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#25-notación-de-chen).

## Pregunta 90 · C

La restricción `UNIQUE` impide repetir un mismo valor no nulo de la clave foránea. Cada fila referenciada puede quedar vinculada como máximo a una fila dependiente. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 1, § 4.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#43-transformación-de-una-relación-11) · [Bloque III, tema 1, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#82-tipos-de-datos-y-restricciones).

## Pregunta 91 · A

La acción `SET DEFAULT` asigna a la clave foránea el valor predeterminado. Si la referencia resultante incumple las restricciones, la acción no puede completarse. [PostgreSQL 18, restricciones](https://www.postgresql.org/docs/18/ddl-constraints.html) · [Bloque III, tema 1, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#33-restricciones-de-integridad-y-valores-nulos) · [Bloque III, tema 1, § 8.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#82-tipos-de-datos-y-restricciones).

## Pregunta 92 · B

La participación mínima indica si una ocurrencia puede quedar sin vincular. Un mínimo de uno obliga a que intervenga al menos una vez en la asociación. [Bloque III, tema 1, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#24-cardinalidad-y-participación).

## Pregunta 93 · A

La tabla de asociación guarda una referencia al estudiante y otra a la asignatura por cada vínculo. Las filas de esa tabla permiten las múltiples asociaciones en ambos sentidos. [Bloque III, tema 1, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#44-transformación-de-una-relación-muchos-a-muchos-nm).

## Pregunta 94 · A

La división selecciona los valores del dividendo que están asociados con cada tupla del divisor. Expresa una condición universal. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 95 · D

La reflexividad establece que si Y está contenido en X, entonces X → Y. Conocer los valores de todos los atributos de X permite conocer los de cualquier subconjunto suyo. [Bloque III, tema 1, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#63-axiomas-de-armstrong).

## Pregunta 96 · C

La disyunción obliga a que una ocurrencia pertenezca como máximo a un subtipo. La totalidad decide por separado si la pertenencia a algún subtipo es obligatoria. [Bloque III, tema 1, § 2.6](../../bloque-03-desarrollo-de-sistemas/tema-01.md#26-modelo-entidad-relación-extendido-eer).

## Pregunta 97 · B

PJNF significa forma normal de proyección-reunión. En 5FN, toda dependencia de reunión no trivial se deduce de las claves candidatas. [Bloque III, tema 1, § 7.7](../../bloque-03-desarrollo-de-sistemas/tema-01.md#77-quinta-forma-normal-5fn-y-formas-adicionales).

## Pregunta 98 · D

La tercera forma normal admite una dependencia funcional no trivial X → A si X es superclave o si A pertenece a alguna clave candidata. FNBC solo admite la primera condición. [Bloque III, tema 1, § 7.4](../../bloque-03-desarrollo-de-sistemas/tema-01.md#74-tercera-forma-normal-3fn) · [Bloque III, tema 1, § 7.5](../../bloque-03-desarrollo-de-sistemas/tema-01.md#75-forma-normal-de-boyce-codd-fnbc).

## Pregunta 99 · B

El nivel externo de ANSI/SPARC recoge las vistas particulares de usuarios o aplicaciones. Cada vista expone la parte de los datos que ese usuario o aplicación necesita. [Bloque III, tema 1, § 1.2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#12-niveles-de-abstracción).

## Pregunta 100 · B

El operador de renombramiento ρ cambia el nombre de una relación o de sus atributos sin modificar las tuplas. Permite distinguir, por ejemplo, dos usos de la misma relación en una reunión. [Bloque III, tema 1, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#51-álgebra-relacional).

## Pregunta 101 · B

En DFD de MÉTRICA v3 los procesos de control coordinan y sincronizan procesos sin representar una transformación ordinaria de datos. [Bloque III, tema 1, § 1](../../bloque-03-desarrollo-de-sistemas/tema-01.md#1-fundamentos-del-modelado-de-datos) · [INAP · 2021-11-06 · pregunta 35](../../examenes/tai-l-2021.json).

## Pregunta 102 · B

La formulación clásica de 3FN elimina dependencias transitivas de atributos no clave; formalmente cada dependencia no trivial requiere determinante superclave o atributo primo. [Bloque III, tema 1, § 7](../../bloque-03-desarrollo-de-sistemas/tema-01.md#7-normalización) · [INAP · 2021-11-06 · pregunta 36](../../examenes/tai-l-2021.json).

## Pregunta 103 · B

X determina funcionalmente Y si dos tuplas con el mismo X necesariamente tienen el mismo Y. [Bloque III, tema 1, § 6](../../bloque-03-desarrollo-de-sistemas/tema-01.md#6-dependencias-funcionales) · [INAP · 2021-11-06 · pregunta 37](../../examenes/tai-l-2021.json).

## Pregunta 104 · C

Una entidad representa un objeto real o abstracto del que interesa almacenar información. [Bloque III, tema 1, § 2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#2-modelo-entidad-relación) · [INAP · 2023-09-17 · pregunta 36](../../examenes/tai-l-2023.json).

## Pregunta 105 · B

La cardinalidad o multiplicidad expresa cuántas ocurrencias pueden participar en la relación. [Bloque III, tema 1, § 2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#2-modelo-entidad-relación) · [INAP · 2024-12-14 · pregunta 31](../../examenes/tai-l-2024-a.json).

## Pregunta 106 · C

En 2FN los atributos no primos dependen completamente de cada clave candidata, sin dependencias parciales. [Bloque III, tema 1, § 7](../../bloque-03-desarrollo-de-sistemas/tema-01.md#7-normalización) · [INAP · 2024-12-14 · pregunta 32](../../examenes/tai-l-2024-a.json).

## Pregunta 107 · A

Una asociación vincula ocurrencias de entidades que participan en una relación; no implica herencia por sí sola. [Bloque III, tema 1, § 2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#2-modelo-entidad-relación) · [INAP · 2024-12-14 · pregunta 33](../../examenes/tai-l-2024-a.json).

## Pregunta 108 · A

El grado es el número de atributos o columnas y la cardinalidad el número de tuplas o filas. [Bloque III, tema 1, § 3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#3-fundamentos-del-modelo-lógico-relacional) · [INAP · 2026-05-23 · pregunta 38](../../examenes/tai-l-2026-a.json).

## Pregunta 109 · D

En la notación E/R de Chen una elipse discontinua identifica un atributo derivado, calculable a partir de otros. [Bloque III, tema 1, § 2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#2-modelo-entidad-relación) · [INAP · 2026-05-23 · pregunta 39](../../examenes/tai-l-2026-a.json).

## Pregunta 110 · C

Un atributo describe una propiedad asociada a una entidad, como nombre o fecha. [Bloque III, tema 1, § 2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#2-modelo-entidad-relación) · [INAP · 2026-07-24 · pregunta 35](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 111 · C

La agregación en E/R extendido permite tratar una relación y sus entidades participantes como una unidad a mayor nivel de abstracción. [Bloque III, tema 1, § 2](../../bloque-03-desarrollo-de-sistemas/tema-01.md#2-modelo-entidad-relación) · [INAP · 2026-07-24 · pregunta 36](../../examenes/tai-l-2026-extraordinario.json).

## Pregunta 112 · C

Una clave foránea referencia una clave candidata de otra relación, habitualmente primaria. [Bloque III, tema 1, § 3](../../bloque-03-desarrollo-de-sistemas/tema-01.md#3-fundamentos-del-modelo-lógico-relacional) · [INAP · 2026-07-24 · pregunta 37](../../examenes/tai-l-2026-extraordinario.json).
