# Test III.1. Modelado de datos, metodologías y reglas. Entidades, atributos y relaciones. Diseño de bases de datos. Diseño lógico y físico. El modelo lógico relacional. Normalización.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** ¿Qué distingue la dependencia en existencia de la dependencia en identificación?

- a) La primera implica siempre una entidad débil en sentido estricto.
- b) La segunda permite identificar al dependiente sin la clave de la propietaria.
- c) La primera no exige que la clave de la entidad propietaria forme parte de la identificación de la dependiente.
- d) Ambas son necesariamente dependencias funcionales.

**2.** Un equipo que aplica MÉTRICA v3 quiere representar cómo se transforma la información y cómo circula entre procesos. Seleccione el diagrama adecuado.

- a) Diagrama de clases.
- b) Diagrama de flujo de datos (DFD).
- c) Modelo entidad-relación.
- d) Diagrama de componentes.

**3.** En el paso al esquema lógico, el identificador de una entidad se incorpora a otra para referenciarla. Ese identificador incorporado se denomina:

- a) Clave propagada o migrada.
- b) Atributo derivado necesariamente.
- c) Clave parcial necesariamente.
- d) Clave natural necesariamente.

**4.** Una relación se descompone en FNBC de manera que la reunión reconstruye el original sin pérdida. Señale la garantía que la descomposición no tiene por qué mantener.

- a) Reconstrucción sin pérdida.
- b) Existencia de claves candidatas.
- c) Integridad de los valores atómicos.
- d) Preservación de todas las dependencias funcionales.

**5.** Para que un esquema esté en la forma normal de dominio-clave (DKNF) se requiere:

- a) Que todas las claves sean artificiales.
- b) Que las restricciones sean consecuencia de dominios y claves.
- c) Que todas las dependencias de reunión sean multivaluadas.
- d) Que los dominios sean idénticos.

**6.** Los subtipos de una jerarquía se guardan en una única tabla. Identifique el elemento que permite distinguir a qué subtipo pertenece cada fila.

- a) Discriminador.
- b) Dominio externo.
- c) Índice de dispersión.
- d) Clave parcial necesariamente.

**7.** A partir de ciertas dependencias funcionales se quiere deducir otras sin inferir resultados incorrectos y con un sistema completo. Indique las reglas de inferencia aplicables.

- a) Reglas de Coffman.
- b) Leyes de De Morgan exclusivamente.
- c) Axiomas de Armstrong.
- d) Reglas de Chen.

**8.** En un DFD, el elemento que conserva información sin transformarla es el siguiente:

- a) Proceso primitivo.
- b) Flujo de control.
- c) Proceso de transformación.
- d) Almacén de datos.

**9.** Una relación ya cumple 1FN, pero un atributo no primo depende de solo una parte de una clave candidata compuesta. Identifique la primera forma normal que se incumple por esa dependencia.

- a) 2FN.
- b) 1FN.
- c) 5FN.
- d) 3FN.

**10.** El atributo `puntuación` solo admite números enteros entre cero y diez. Esta restricción corresponde a la integridad:

- a) De dominio.
- b) Referencial.
- c) De entidad exclusivamente.
- d) De concurrencia.

**11.** El equipo debe decidir los índices y la organización del almacenamiento de una base de datos. Indique a qué nivel de diseño pertenecen esas decisiones.

- a) Externo exclusivamente.
- b) Conceptual.
- c) Físico.
- d) De requisitos.

**12.** En un modelo ER, una asociación vincula tres tipos de entidad distintos. La propiedad que en este caso toma el valor tres es:

- a) Grado.
- b) Dominio.
- c) Participación mínima.
- d) Cardinalidad máxima.

**13.** ¿Qué pareja de reglas de Codd corresponde, respectivamente, a la independencia de integridad y de distribución?

- a) 9 y 12.
- b) 8 y 9.
- c) 10 y 11.
- d) 11 y 10.

**14.** ¿Qué operación conserva las tuplas sin correspondencia de ambas relaciones?

- a) Reunión interna.
- b) Reunión externa completa.
- c) Reunión externa izquierda exclusivamente.
- d) Intersección.

**15.** En el modelo EER, una relación ya existente se trata como una unidad para asociarla con una tercera entidad. Esta técnica se denomina:

- a) Especialización exclusivamente.
- b) Agregación.
- c) Normalización.
- d) Proyección.

**16.** ¿Qué operadores de conjuntos requieren compatibilidad de unión?

- a) Unión, intersección y diferencia.
- b) Selección, renombramiento y proyección.
- c) Producto cartesiano, selección y reunión theta.
- d) División, selección y renombramiento.

**17.** Los tipos `EmpleadoFijo` y `EmpleadoTemporal` se reúnen bajo un supertipo común `Empleado`. Seleccione el proceso de modelado EER que parte de los tipos particulares.

- a) Agregación.
- b) Especialización.
- c) Generalización.
- d) Descomposición vertical.

**18.** Un atributo `estado` está restringido a los valores `abierto`, `cerrado` o `archivado`. Ese conjunto de valores admisibles recibe el nombre de:

- a) Instancia.
- b) Tupla.
- c) Grado.
- d) Dominio.

**19.** En relación con las entidades débiles en sentido estricto, señale la afirmación correcta.

- a) Carece necesariamente de atributos.
- b) Su identificación depende de la clave de una entidad propietaria.
- c) Tiene siempre una clave independiente.
- d) No admite relaciones identificadoras.

**20.** En un modelo conceptual, `Dirección` se desglosa en `calle`, `número` y `municipio`. Clasifique el atributo por el hecho de estar formado por partes.

- a) Identificador.
- b) Compuesto.
- c) Multivalorado.
- d) Derivado.

**21.** ¿Qué forma normal exige que todo determinante de una dependencia funcional no trivial sea superclave, sin excepción por atributos primos?

- a) 2FN.
- b) 3FN exclusivamente.
- c) 1FN.
- d) FNBC.

**22.** Una entidad `Empleado` se relaciona consigo misma mediante la asociación «supervisa». Clasifique esa relación según el número de tipos de entidad distintos que intervienen.

- a) Ternaria.
- b) Binaria por definición.
- c) Recursiva o unaria.
- d) Identificadora necesariamente.

**23.** Un cliente puede tener varios números de teléfono en el modelo conceptual. Si se representan como un solo atributo, este se clasifica como:

- a) Primo necesariamente.
- b) Compuesto necesariamente.
- c) Simple necesariamente.
- d) Multivalorado.

**24.** Para documentar el significado, los valores admisibles y las restricciones de los datos se utiliza un:

- a) Plan de ejecución.
- b) Diagrama de despliegue.
- c) Registro de transacciones.
- d) Diccionario de datos.

**25.** Al modificar una clave referenciada deben actualizarse sus referencias, y al borrarla deben borrarse las filas dependientes. Seleccione la acción referencial que permite propagar cada operación.

- a) NO ACTION.
- b) RESTRICT.
- c) CASCADE.
- d) SET DEFAULT.

**26.** ¿Cómo se denomina la propiedad del álgebra relacional por la que cada operación produce otra relación?

- a) Independencia física.
- b) Cierre.
- c) Atomicidad.
- d) Durabilidad.

**27.** A partir de una relación de expedientes se quieren obtener únicamente las tuplas de los que están abiertos. Indique el operador del álgebra relacional que realiza ese filtrado.

- a) Selección (σ).
- b) División (÷).
- c) Renombramiento (ρ).
- d) Proyección (π).

**28.** ¿Qué diferencia el cálculo relacional de dominios del cálculo relacional de tuplas?

- a) No utiliza predicados ni cuantificadores.
- b) Utiliza únicamente variables que representan filas completas.
- c) Utiliza variables que representan valores de atributos.
- d) Describe la secuencia física de accesos.

**29.** En álgebra relacional se combinan `Persona(id, nombre)` y `Inscripción(id, fecha)` haciendo coincidir automáticamente el atributo común. El resultado contiene ese atributo una sola vez. Identifique la operación.

- a) Diferencia.
- b) Unión.
- c) Producto cartesiano.
- d) Reunión natural.

**30.** ¿Qué símbolo identifica un atributo multivalorado en Chen?

- a) Rombo doble.
- b) Rectángulo doble.
- c) Óvalo doble.
- d) Óvalo discontinuo.

**31.** En la transformación de una asociación binaria 1:N al modelo relacional, ¿en qué lado se incorpora habitualmente la FK?

- a) En ninguno de los lados.
- b) En el lado N.
- c) En el lado 1.
- d) En ambos lados obligatoriamente.

**32.** ¿Qué enfoque comienza por un núcleo de entidades y amplía el modelo alrededor de ellas?

- a) Bottom-up exclusivamente.
- b) Integración de vistas exclusivamente.
- c) Inside-out.
- d) Top-down exclusivamente.

**33.** ¿Qué regla de Codd establece la garantía de acceso por nombre de tabla, clave primaria y atributo?

- a) Regla 2.
- b) Regla 7.
- c) Regla 1.
- d) Regla 5.

**34.** No se puede registrar un empleado con un identificador de departamento inexistente. Indique el tipo de integridad que se está aplicando.

- a) De entidad exclusivamente.
- b) Física.
- c) Referencial.
- d) De distribución.

**35.** Según MÉTRICA v3, ¿cómo se denomina el DFD de nivel 0?

- a) Diagrama de estructura lógica.
- b) Diagrama de procesos primitivos.
- c) Diagrama de contexto.
- d) Diagrama 0 de primera descomposición.

**36.** ¿Qué regla de Codd exige un sublenguaje de datos completo?

- a) Regla 6.
- b) Regla 9.
- c) Regla 2.
- d) Regla 5.

**37.** ¿Qué tercer valor lógico contempla SQL además de verdadero y falso en las comparaciones ordinarias con NULL?

- a) Desconocido (UNKNOWN).
- b) Cero.
- c) Vacío.
- d) Indefinido como excepción obligatoria.

**38.** ¿Qué regla de Codd se refiere al tratamiento sistemático de los valores nulos?

- a) Regla 4.
- b) Regla 10.
- c) Regla 3.
- d) Regla 6.

**39.** ¿Quién formuló el modelo relacional de datos en 1970?

- a) Charles Bachman.
- b) Peter Chen.
- c) Edgar F. Codd.
- d) James Martin.

**40.** ¿Qué tipo de reunión admite una condición de comparación más general que la igualdad?

- a) Reunión natural exclusivamente.
- b) Unión compatible.
- c) Equirreunión exclusivamente.
- d) Theta-reunión.

**41.** Una tabla tiene dos claves candidatas y se elige una como primaria. La otra clave candidata se incluye entre las claves:

- a) Alternativas.
- b) Foráneas.
- c) Parciales.
- d) Secundarias de búsqueda necesariamente.

**42.** ¿Qué tipo de clave se crea para el sistema sin significado de negocio necesario?

- a) Artificial o subrogada.
- b) Parcial.
- c) Foránea necesariamente.
- d) Natural.

**43.** ¿Qué símbolo identifica un atributo derivado en Chen?

- a) Rombo simple.
- b) Óvalo de contorno discontinuo.
- c) Rectángulo doble.
- d) Óvalo doble.

**44.** Se necesita una clave candidata que identifique unívocamente las filas de una relación sin incorporar atributos innecesarios. Entre las siguientes, señale la caracterización correcta.

- a) Es una superclave mínima por inclusión.
- b) Contiene necesariamente un solo atributo.
- c) Es cualquier superclave, aunque tenga atributos redundantes.
- d) Es siempre la clave primaria elegida.

**45.** ¿Qué regla de Codd exige la actualización de todas las vistas teóricamente actualizables?

- a) Regla 7.
- b) Regla 11.
- c) Regla 6.
- d) Regla 3.

**46.** ¿Qué regla de Codd exige operaciones de inserción, modificación y borrado sobre conjuntos de filas?

- a) Regla 10.
- b) Regla 5.
- c) Regla 8.
- d) Regla 7.

**47.** ¿Qué regla de Codd exige un catálogo relacional accesible mediante el mismo lenguaje de datos?

- a) Regla 7.
- b) Regla 12.
- c) Regla 5.
- d) Regla 4.

**48.** ¿Qué regla de Codd exige que la información se represente lógicamente mediante valores en tablas?

- a) Regla 3.
- b) Regla 1.
- c) Regla 4.
- d) Regla 2.

**49.** ¿Cuáles son los tres axiomas básicos de Armstrong?

- a) Conmutatividad, distributividad y absorción.
- b) Atomicidad, consistencia y aislamiento.
- c) Reflexividad, aumento y transitividad.
- d) Unión, intersección y diferencia.

**50.** ¿Qué enfoque construye un esquema partiendo de atributos y datos elementales?

- a) Inside-out exclusivamente.
- b) Top-down.
- c) Prototipado físico.
- d) Bottom-up.

**51.** ¿Qué axioma de Armstrong permite añadir los mismos atributos a ambos lados de una dependencia funcional?

- a) Unión.
- b) Reflexividad.
- c) Descomposición.
- d) Aumento.

**52.** ¿Qué regla de Codd impide eludir las restricciones mediante una interfaz de bajo nivel?

- a) Regla 12.
- b) Regla 0.
- c) Regla 11.
- d) Regla 8.

**53.** ¿Qué término corresponde al conjunto de tuplas de una relación en un momento determinado?

- a) Catálogo de restricciones.
- b) Dominio de la clave.
- c) Instancia de la relación.
- d) Esquema de la relación.

**54.** ¿Cómo se distingue convencionalmente una clave parcial de entidad débil en Chen?

- a) Doble contorno del óvalo.
- b) Rombo doble alrededor del atributo.
- c) Círculo al final de la relación.
- d) Subrayado discontinuo del nombre del atributo.

**55.** En una jerarquía EER se exige que toda ocurrencia del supertipo pertenezca a algún subtipo. Identifique la restricción aplicada.

- a) Disyunción.
- b) Totalidad.
- c) Solapamiento.
- d) Parcialidad.

**56.** ¿Qué pareja identifica notaciones clásicas de diagramas de flujo de datos?

- a) Chen y Crow's Foot.
- b) Yourdon/DeMarco y Gane-Sarson.
- c) Nassi-Shneiderman y Warnier-Orr.
- d) Boyce-Codd y Armstrong.

**57.** ¿Qué denominación reciben los procesos del último nivel de descomposición de un DFD?

- a) Almacenes derivados.
- b) Procesos de contexto.
- c) Procesos primitivos.
- d) Entidades externas.

**58.** ¿Qué símbolo representa una entidad débil en Chen?

- a) Óvalo doble.
- b) Rombo doble.
- c) Rectángulo doble.
- d) Rectángulo simple.

**59.** Un diseño relacional declara un identificador de fila y, además, crea una estructura de acceso para agilizar consultas. Señale la distinción correcta entre clave primaria e índice.

- a) La clave primaria es exclusivamente una técnica de ordenación física.
- b) Ambos son necesariamente la misma estructura física.
- c) El índice impone siempre la integridad de entidad.
- d) La primera es una restricción lógica de identificación; el segundo, una estructura de acceso.

**60.** ¿Qué dependencia se produce cuando un subconjunto propio de una clave candidata determina un atributo no primo?

- a) Parcial.
- b) De reunión exclusivamente.
- c) Trivial necesariamente.
- d) Completa.

**61.** ¿Qué símbolo representa una relación identificadora en Chen?

- a) Rectángulo doble.
- b) Óvalo doble.
- c) Óvalo discontinuo.
- d) Rombo doble.

**62.** En el modelo relacional, indique la condición que define una dependencia funcional trivial `X → Y`.

- a) `X` e `Y` son conjuntos disjuntos.
- b) `Y` está contenido en `X`.
- c) `X` es una superclave.
- d) `Y` es un superconjunto propio de `X`.

**63.** Una relación consta de doscientas tuplas y cinco atributos. La propiedad del modelo relacional cuyo valor es doscientos se denomina:

- a) Grado.
- b) Aridad del atributo.
- c) Dominio.
- d) Cardinalidad.

**64.** ¿Qué nombre recibe el lado izquierdo de una dependencia funcional?

- a) Dominio.
- b) Determinante.
- c) Clave foránea necesariamente.
- d) Atributo primo necesariamente.

**65.** ¿Qué representa el cierre de un conjunto de atributos respecto de determinadas dependencias funcionales?

- a) Las dependencias funcionales no triviales exclusivamente.
- b) Todas las claves candidatas exclusivamente.
- c) Las tuplas que contienen valores nulos.
- d) Todos los atributos que dicho conjunto determina.

**66.** ¿Qué elemento de un DFD representa información que circula entre elementos del sistema?

- a) Proceso de control.
- b) Entidad externa.
- c) Almacén.
- d) Flujo de datos.

**67.** ¿Qué regla de Codd, adicional a las doce numeradas del 1 al 12, exige que el sistema gestione la base de datos mediante sus capacidades relacionales?

- a) Regla 12.
- b) Regla 0.
- c) Regla 1.
- d) Regla 13.

**68.** En el modelo relacional clásico, señale la forma normal de menor nivel que exige valores atómicos y excluye los grupos repetitivos.

- a) 2FN.
- b) 1FN.
- c) 3FN.
- d) 4FN.

**69.** Un atributo aparece en una clave candidata, aunque esa clave no sea la elegida como primaria. Según esa pertenencia el atributo es:

- a) Compuesto necesariamente.
- b) Primo.
- c) Multivalorado.
- d) No primo.

**70.** ¿Qué nivel de diseño transforma el modelo conceptual en relaciones, claves y restricciones?

- a) Lógico.
- b) Físico exclusivamente.
- c) De despliegue.
- d) De análisis de procesos.

**71.** ¿Qué término designa un ejemplar concreto de un tipo de entidad?

- a) Ocurrencia.
- b) Dominio.
- c) Grado.
- d) Cardinalidad máxima.

**72.** ¿Qué caracteriza una dependencia funcional completa de Y respecto de X?

- a) Cualquier subconjunto de X determina Y.
- b) X determina Y y ningún subconjunto propio de X determina Y.
- c) X tiene necesariamente un solo atributo.
- d) Y es necesariamente una clave candidata.

**73.** Una clave primaria no admite componentes nulos ni puede repetirse como identificador completo de una fila. Indique el tipo de integridad que exige esta regla.

- a) Referencial.
- b) De distribución.
- c) De acceso.
- d) De entidad.

**74.** ¿Qué significa la pata de gallo de Crow's Foot en el extremo de una asociación?

- a) Máximo muchos.
- b) Mínimo cero.
- c) Máximo uno.
- d) Dependencia en identificación.

**75.** ¿Qué símbolo de Crow's Foot representa mínimo cero?

- a) Dos barras.
- b) Rombo.
- c) Pata de gallo.
- d) Círculo.

**76.** En `matricula(id_alumno, id_curso, nombre_curso, nota)`, la única clave candidata es `(id_alumno, id_curso)` y el nombre del curso depende solo de `id_curso`. ¿Qué cambio elimina esa dependencia parcial sin perder la nota de cada matrícula?

- a) Añadir el nombre del curso a la clave de matrícula.
- b) Quitar el identificador de curso y conservar su nombre en matrícula.
- c) Crear una tabla de cursos y conservar también el nombre del curso en cada matrícula.
- d) Crear una tabla de cursos con su identificador y nombre, y dejar en matrícula los dos identificadores y la nota.

**77.** La edad de una persona puede calcularse a partir de su fecha de nacimiento. ¿Cómo se clasifica ese atributo por el hecho de obtenerse a partir de otro dato?

- a) Obligatorio.
- b) Derivado.
- c) Monovalorado.
- d) Almacenado necesariamente.

**78.** Según la numeración de MÉTRICA v3, ¿qué nombre recibe el DFD de nivel 1?

- a) Diagrama de clases.
- b) Diagrama 0.
- c) Diagrama de transición de estados.
- d) Diagrama de contexto.

**79.** ¿Qué caracteriza un recubrimiento mínimo de dependencias funcionales?

- a) Una única dependencia por relación.
- b) Inclusión obligatoria de todas las dependencias de su cierre.
- c) Equivalencia con el original, lados derechos unitarios y ausencia de atributos extraños o dependencias redundantes.
- d) Determinantes siempre unitarios.

**80.** ¿Qué pareja de reglas de Codd corresponde, respectivamente, a independencia física y lógica?

- a) 11 y 12.
- b) 9 y 8.
- c) 8 y 9.
- d) 10 y 11.

**81.** ¿Qué forma normal aborda específicamente las dependencias multivaluadas no triviales con determinante que no es superclave?

- a) 3FN.
- b) 5FN exclusivamente.
- c) 2FN.
- d) 4FN.

**82.** Se desea obtener de una relación solo los atributos seleccionados, sin tuplas repetidas. Indique la operación del álgebra relacional formal que lo permite.

- a) Unión.
- b) Selección.
- c) Proyección.
- d) Producto cartesiano.

**83.** ¿Qué nivel de diseño representa entidades y reglas de negocio con independencia del SGBD?

- a) Interno.
- b) De explotación.
- c) Conceptual.
- d) Físico.

**84.** Se descompone un proceso de un DFD en un diagrama más detallado, conservando los flujos que entran y salen por su frontera. Indique qué propiedad se está respetando.

- a) Generalización.
- b) Normalización.
- c) Balanceo.
- d) Encapsulación.

**85.** ¿Qué enfoques de desarrollo admite MÉTRICA Versión 3?

- a) Únicamente estructurado.
- b) Estructurado y orientado a objetos.
- c) Exclusivamente funcional.
- d) Únicamente orientado a objetos.

**86.** ¿Cuál de las siguientes conexiones necesita obligatoriamente un proceso intermediario en un DFD clásico?

- a) Proceso a almacén.
- b) Almacén a almacén.
- c) Proceso a proceso.
- d) Entidad externa a proceso.

**87.** ¿Qué enfoque de diseño parte de conceptos generales y los descompone progresivamente?

- a) Inside-out.
- b) Top-down.
- c) Bottom-up.
- d) Ingeniería inversa.

**88.** ¿Qué término del modelo relacional designa el número de atributos de una relación?

- a) Dominio.
- b) Instancia.
- c) Cardinalidad.
- d) Grado.

**89.** ¿A quién se atribuye la propuesta del modelo entidad-relación de 1976?

- a) Peter Chen.
- b) Donald Knuth.
- c) Edgar F. Codd.
- d) Michael Stonebraker.

**90.** En una relación uno a uno se implementa una clave foránea. Para que un mismo valor no nulo no aparezca en dos filas de la tabla dependiente, se añade la restricción:

- a) DEFAULT.
- b) CHECK de no nulidad exclusivamente.
- c) NOT NULL exclusivamente.
- d) UNIQUE.

**91.** ¿Qué acción referencial sustituye la referencia afectada por un valor predeterminado que debe satisfacer las restricciones?

- a) SET NULL.
- b) SET DEFAULT.
- c) RESTRICT.
- d) CASCADE.

**92.** ¿Qué restricción indica si una ocurrencia debe participar al menos una vez en una asociación?

- a) Participación mínima.
- b) Grado de la relación.
- c) Integridad de dominio.
- d) Cardinalidad máxima.

**93.** Al trasladar al modelo relacional la relación entre estudiantes y asignaturas, un estudiante puede cursar varias y cada asignatura admite varios estudiantes. Seleccione la estructura habitual para representar la relación.

- a) Tabla de asociación con claves foráneas.
- b) Índice sin relación asociada.
- c) Vista sin claves.
- d) Una única columna multivalorada.

**94.** ¿Qué operador devuelve las tuplas relacionadas con todos los valores de la relación divisora?

- a) División.
- b) Producto cartesiano.
- c) Intersección.
- d) Diferencia.

**95.** ¿Qué axioma de Armstrong establece que un conjunto de atributos determina cualquiera de sus subconjuntos?

- a) Reflexividad.
- b) Transitividad.
- c) Pseudotransitividad.
- d) Aumento.

**96.** ¿Qué restricción EER impide pertenecer simultáneamente a varios subtipos?

- a) Disyunción o exclusividad.
- b) Solapamiento.
- c) Totalidad.
- d) Participación parcial.

**97.** ¿Qué nombre alternativo recibe la quinta forma normal?

- a) Forma normal de proyección-reunión (PJNF).
- b) Forma normal de Boyce-Codd.
- c) Forma normal de dominio-clave (DKNF).
- d) Forma normal de dependencias parciales.

**98.** ¿Qué forma normal exige que, para cada dependencia funcional no trivial X → A, X sea superclave o A sea primo?

- a) 2FN.
- b) FNBC.
- c) 3FN.
- d) 4FN.

**99.** ¿En qué nivel ANSI/SPARC se describen las representaciones particulares de cada usuario?

- a) Físico.
- b) Externo.
- c) Conceptual.
- d) Interno.

**100.** ¿Qué operador del álgebra relacional cambia nombres de relaciones o atributos?

- a) Renombramiento.
- b) Proyección exclusivamente.
- c) Selección.
- d) Reunión.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | C | 26 | B | 51 | D | 76 | D |
| 2 | B | 27 | A | 52 | A | 77 | B |
| 3 | A | 28 | C | 53 | C | 78 | B |
| 4 | D | 29 | D | 54 | D | 79 | C |
| 5 | B | 30 | C | 55 | B | 80 | C |
| 6 | A | 31 | B | 56 | B | 81 | D |
| 7 | C | 32 | C | 57 | C | 82 | C |
| 8 | D | 33 | A | 58 | C | 83 | C |
| 9 | A | 34 | C | 59 | D | 84 | C |
| 10 | A | 35 | C | 60 | A | 85 | B |
| 11 | C | 36 | D | 61 | D | 86 | B |
| 12 | A | 37 | A | 62 | B | 87 | B |
| 13 | C | 38 | C | 63 | D | 88 | D |
| 14 | B | 39 | C | 64 | B | 89 | A |
| 15 | B | 40 | D | 65 | D | 90 | D |
| 16 | A | 41 | A | 66 | D | 91 | B |
| 17 | C | 42 | A | 67 | B | 92 | A |
| 18 | D | 43 | B | 68 | B | 93 | A |
| 19 | B | 44 | A | 69 | B | 94 | A |
| 20 | B | 45 | C | 70 | A | 95 | A |
| 21 | D | 46 | D | 71 | A | 96 | A |
| 22 | C | 47 | D | 72 | B | 97 | A |
| 23 | D | 48 | B | 73 | D | 98 | C |
| 24 | D | 49 | C | 74 | A | 99 | B |
| 25 | C | 50 | D | 75 | D | 100 | A |
