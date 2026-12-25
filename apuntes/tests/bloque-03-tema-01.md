# Test III.1. Modelado de datos, metodologías y reglas. Entidades, atributos y relaciones. Diseño de bases de datos. Diseño lógico y físico. El modelo lógico relacional. Normalización.

**Bloque III. Desarrollo de sistemas**

## 1. Cuestionario

**1.** ¿Qué distingue la dependencia en existencia de la dependencia en identificación?

- a) La primera exige incorporar la clave de la entidad propietaria a la clave de la dependiente.
- b) La primera no exige que la clave de la entidad propietaria forme parte de la identificación de la dependiente.
- c) Ambas expresan dependencias funcionales entre atributos de una misma relación.
- d) La segunda permite identificar al dependiente sin la clave de la propietaria.

**2.** Un equipo que aplica MÉTRICA v3 quiere representar cómo se transforma la información y cómo circula entre procesos. Seleccione el diagrama adecuado.

- a) Diagrama de flujo de datos (DFD).
- b) Diagrama de componentes.
- c) Diagrama de clases.
- d) Modelo entidad-relación.

**3.** En el paso al esquema lógico, el identificador de una entidad se incorpora a otra para referenciarla. Ese identificador incorporado se denomina:

- a) Clave natural.
- b) Clave propagada o migrada.
- c) Clave parcial.
- d) Atributo derivado.

**4.** Una relación se descompone en FNBC de manera que la reunión reconstruye el original sin pérdida. Señale la garantía que la descomposición no tiene por qué mantener.

- a) Integridad de los valores atómicos.
- b) Existencia de claves candidatas.
- c) Preservación de todas las dependencias funcionales.
- d) Reconstrucción sin pérdida.

**5.** Para que un esquema esté en la forma normal de dominio-clave (DKNF) se requiere:

- a) Que las restricciones sean consecuencia de dominios y claves.
- b) Que todas las dependencias de reunión sean multivaluadas.
- c) Que todas las claves sean artificiales.
- d) Que los dominios sean idénticos.

**6.** Los subtipos de una jerarquía se guardan en una única tabla. Identifique el elemento que permite distinguir a qué subtipo pertenece cada fila.

- a) Discriminador.
- b) Dominio externo.
- c) Clave parcial.
- d) Índice de dispersión.

**7.** A partir de ciertas dependencias funcionales se quiere deducir otras sin inferir resultados incorrectos y con un sistema completo. Indique las reglas de inferencia aplicables.

- a) Leyes de De Morgan.
- b) Reglas de Chen.
- c) Reglas de Coffman.
- d) Axiomas de Armstrong.

**8.** En un DFD, el elemento que conserva información sin transformarla es el siguiente:

- a) Proceso de transformación.
- b) Proceso primitivo.
- c) Flujo de control.
- d) Almacén de datos.

**9.** Una relación ya cumple 1FN, pero un atributo no primo depende de solo una parte de una clave candidata compuesta. Identifique la primera forma normal que se incumple por esa dependencia.

- a) 1FN.
- b) 5FN.
- c) 2FN.
- d) 3FN.

**10.** El atributo `puntuación` solo admite números enteros entre cero y diez. Esta restricción corresponde a la integridad:

- a) De dominio.
- b) De entidad.
- c) Referencial.
- d) De concurrencia.

**11.** El equipo debe decidir los índices y la organización del almacenamiento de una base de datos. Indique a qué nivel de diseño pertenecen esas decisiones.

- a) Conceptual.
- b) De requisitos.
- c) Físico.
- d) Externo.

**12.** En un modelo ER, una asociación vincula tres tipos de entidad distintos. La propiedad que en este caso toma el valor tres es:

- a) Participación mínima.
- b) Cardinalidad máxima.
- c) Dominio.
- d) Grado.

**13.** ¿Qué pareja de reglas de Codd corresponde, respectivamente, a la independencia de integridad y de distribución?

- a) 8 y 9.
- b) 10 y 11.
- c) 9 y 12.
- d) 11 y 10.

**14.** Se desea mostrar en una sola relación los centros y sus impresoras asignadas, incluyendo centros sin impresora e impresoras todavía sin centro. Seleccione la operación de álgebra relacional que conserva ambos tipos de fila sin correspondencia.

- a) Reunión externa completa.
- b) Reunión interna.
- c) Intersección.
- d) Reunión externa izquierda.

**15.** En el modelo EER, una relación ya existente se trata como una unidad para asociarla con una tercera entidad. Esta técnica se denomina:

- a) Especialización.
- b) Agregación.
- c) Proyección.
- d) Normalización.

**16.** Dos consultas devuelven relaciones que deben tener atributos correspondientes de tipos compatibles para operar como conjuntos. Señale las operaciones que imponen ese requisito.

- a) División, selección y renombramiento.
- b) Selección, renombramiento y proyección.
- c) Unión, intersección y diferencia.
- d) Producto cartesiano, selección y reunión theta.

**17.** Los tipos `EmpleadoFijo` y `EmpleadoTemporal` se reúnen bajo un supertipo común `Empleado`. Seleccione el proceso de modelado EER que parte de los tipos particulares.

- a) Descomposición vertical.
- b) Agregación.
- c) Generalización.
- d) Especialización.

**18.** Un atributo `estado` está restringido a los valores `abierto`, `cerrado` o `archivado`. Ese conjunto de valores admisibles recibe el nombre de:

- a) Dominio.
- b) Grado.
- c) Tupla.
- d) Instancia.

**19.** En relación con las entidades débiles en sentido estricto, señale la afirmación correcta.

- a) Tiene una clave que permite identificarla sin los atributos de la entidad propietaria.
- b) Se modela sin atributos propios, como un vínculo entre entidades propietarias.
- c) No admite relaciones identificadoras.
- d) Su identificación depende de la clave de una entidad propietaria.

**20.** En un modelo conceptual, `Dirección` se desglosa en `calle`, `número` y `municipio`. Clasifique el atributo por el hecho de estar formado por partes.

- a) Identificador.
- b) Derivado.
- c) Compuesto.
- d) Multivalorado.

**21.** Sea R(A,B,C), cuyas únicas claves candidatas son AB y AC. Entre sus dependencias funcionales figura C → B. La relación satisface la tercera forma normal, pero esa dependencia infringe la condición sobre los determinantes propia de:

- a) 3FN.
- b) 1FN.
- c) FNBC.
- d) 2FN.

**22.** Una entidad `Empleado` se relaciona consigo misma mediante la asociación «supervisa». Clasifique esa relación según el número de tipos de entidad distintos que intervienen.

- a) Binaria.
- b) Ternaria.
- c) Identificadora.
- d) Recursiva o unaria.

**23.** Un cliente puede tener varios números de teléfono en el modelo conceptual. ¿Cómo se clasifica el atributo «teléfono» según el número de valores que puede tomar para un mismo cliente?

- a) Monovalorado.
- b) Multivalorado.
- c) Primo.
- d) Calculado.

**24.** Para documentar el significado, los valores admisibles y las restricciones de los datos se utiliza un:

- a) Plan de ejecución.
- b) Diagrama de despliegue.
- c) Diccionario de datos.
- d) Registro de transacciones.

**25.** Al modificar una clave referenciada deben actualizarse sus referencias, y al borrarla deben borrarse las filas dependientes. Seleccione la acción referencial que permite propagar cada operación.

- a) RESTRICT.
- b) NO ACTION.
- c) CASCADE.
- d) SET DEFAULT.

**26.** ¿Cómo se denomina la propiedad del álgebra relacional por la que cada operación produce otra relación?

- a) Independencia física.
- b) Cierre.
- c) Atomicidad.
- d) Durabilidad.

**27.** A partir de una relación de expedientes se quieren obtener únicamente las tuplas de los que están abiertos. Indique el operador del álgebra relacional que realiza ese filtrado.

- a) División (÷).
- b) Renombramiento (ρ).
- c) Selección (σ).
- d) Proyección (π).

**28.** ¿Qué diferencia el cálculo relacional de dominios del cálculo relacional de tuplas?

- a) Sus variables representan filas completas, como unidades del cálculo.
- b) Utiliza variables que representan valores de atributos.
- c) No utiliza predicados ni cuantificadores.
- d) Describe la secuencia física de accesos.

**29.** En álgebra relacional se combinan `Persona(id, nombre)` y `Inscripción(id, fecha)` haciendo coincidir automáticamente el atributo común. El resultado contiene ese atributo una sola vez. Identifique la operación.

- a) Reunión natural.
- b) Unión.
- c) Producto cartesiano.
- d) Diferencia.

**30.** ¿Qué símbolo identifica un atributo multivalorado en Chen?

- a) Óvalo discontinuo.
- b) Rombo doble.
- c) Rectángulo doble.
- d) Óvalo doble.

**31.** En la transformación de una asociación binaria 1:N al modelo relacional, ¿en qué lado se incorpora habitualmente la FK?

- a) En el lado N.
- b) En los dos extremos de la asociación.
- c) En ninguno de los lados.
- d) En el lado 1.

**32.** El equipo no diseña todo el modelo a la vez. Arranca por las entidades centrales y amplía el esquema hacia la periferia. ¿Cómo se denomina este enfoque?

- a) Inside-out.
- b) Bottom-up.
- c) Top-down.
- d) Integración de vistas.

**33.** ¿Qué regla de Codd establece la garantía de acceso por nombre de tabla, clave primaria y atributo?

- a) Regla 5.
- b) Regla 7.
- c) Regla 1.
- d) Regla 2.

**34.** No se puede registrar un empleado con un identificador de departamento inexistente. Indique el tipo de integridad que se está aplicando.

- a) De distribución.
- b) Física.
- c) Referencial.
- d) De entidad.

**35.** Según MÉTRICA v3, ¿cómo se denomina el DFD de nivel 0?

- a) Diagrama de contexto.
- b) Diagrama de procesos primitivos.
- c) Diagrama de estructura lógica.
- d) Diagrama 0 de primera descomposición.

**36.** ¿Qué regla de Codd exige un sublenguaje de datos completo?

- a) Regla 6.
- b) Regla 9.
- c) Regla 2.
- d) Regla 5.

**37.** ¿Qué tercer valor lógico contempla SQL además de verdadero y falso en las comparaciones ordinarias con NULL?

- a) Vacío.
- b) Indefinido como excepción obligatoria.
- c) Cero.
- d) Desconocido (UNKNOWN).

**38.** ¿Qué regla de Codd se refiere al tratamiento sistemático de los valores nulos?

- a) Regla 6.
- b) Regla 3.
- c) Regla 4.
- d) Regla 10.

**39.** ¿Quién formuló el modelo relacional de datos en 1970?

- a) Edgar F. Codd.
- b) Peter Chen.
- c) James Martin.
- d) Charles Bachman.

**40.** Una consulta debe relacionar cada pedido con las tarifas cuyo importe sea menor que el suyo. En álgebra relacional, la reunión que permite usar esa comparación es la siguiente:

- a) Equirreunión.
- b) Unión compatible.
- c) Reunión natural.
- d) Theta-reunión.

**41.** Una tabla tiene dos claves candidatas y se elige una como primaria. La otra clave candidata se incluye entre las claves:

- a) Alternativas.
- b) Parciales.
- c) Secundarias de búsqueda.
- d) Foráneas.

**42.** Una aplicación asigna a cada expediente un entero generado que no representa la fecha, la provincia ni ningún otro dato del negocio. Se elige ese entero como clave. La clave así creada se clasifica como:

- a) Artificial o subrogada.
- b) Natural.
- c) Parcial.
- d) Foránea.

**43.** ¿Qué símbolo identifica un atributo derivado en Chen?

- a) Óvalo de contorno discontinuo.
- b) Rectángulo doble.
- c) Rombo simple.
- d) Óvalo doble.

**44.** Se necesita una clave candidata que identifique unívocamente las filas de una relación sin incorporar atributos innecesarios. Entre las siguientes, señale la caracterización correcta.

- a) Es cualquier superclave, aunque tenga atributos redundantes.
- b) Es el identificador que se ha seleccionado como clave primaria.
- c) Consta de un atributo con valores únicos.
- d) Es una superclave mínima por inclusión.

**45.** ¿Qué regla de Codd exige la actualización de todas las vistas teóricamente actualizables?

- a) Regla 3.
- b) Regla 11.
- c) Regla 6.
- d) Regla 7.

**46.** ¿Qué regla de Codd exige operaciones de inserción, modificación y borrado sobre conjuntos de filas?

- a) Regla 5.
- b) Regla 10.
- c) Regla 7.
- d) Regla 8.

**47.** ¿Qué regla de Codd exige un catálogo relacional accesible mediante el mismo lenguaje de datos?

- a) Regla 7.
- b) Regla 12.
- c) Regla 5.
- d) Regla 4.

**48.** ¿Qué regla de Codd exige que la información se represente lógicamente mediante valores en tablas?

- a) Regla 1.
- b) Regla 3.
- c) Regla 4.
- d) Regla 2.

**49.** ¿Cuáles son los tres axiomas básicos de Armstrong?

- a) Reflexividad, aumento y transitividad.
- b) Conmutatividad, distributividad y absorción.
- c) Atomicidad, consistencia y aislamiento.
- d) Unión, intersección y diferencia.

**50.** ¿Qué enfoque construye un esquema partiendo de atributos y datos elementales?

- a) Inside-out.
- b) Bottom-up.
- c) Prototipado físico.
- d) Top-down.

**51.** ¿Qué axioma de Armstrong permite añadir los mismos atributos a ambos lados de una dependencia funcional?

- a) Aumento.
- b) Descomposición.
- c) Unión.
- d) Reflexividad.

**52.** ¿Qué regla de Codd impide eludir las restricciones mediante una interfaz de bajo nivel?

- a) Regla 11.
- b) Regla 0.
- c) Regla 8.
- d) Regla 12.

**53.** ¿Qué término corresponde al conjunto de tuplas de una relación en un momento determinado?

- a) Instancia de la relación.
- b) Esquema de la relación.
- c) Dominio de la clave.
- d) Catálogo de restricciones.

**54.** ¿Cómo se distingue convencionalmente una clave parcial de entidad débil en Chen?

- a) Círculo al final de la relación.
- b) Subrayado discontinuo del nombre del atributo.
- c) Rombo doble alrededor del atributo.
- d) Doble contorno del óvalo.

**55.** En una jerarquía EER se exige que toda ocurrencia del supertipo pertenezca a algún subtipo. Identifique la restricción aplicada.

- a) Parcialidad.
- b) Totalidad.
- c) Solapamiento.
- d) Disyunción.

**56.** ¿Qué pareja identifica notaciones clásicas de diagramas de flujo de datos?

- a) Chen y Crow's Foot.
- b) Boyce-Codd y Armstrong.
- c) Nassi-Shneiderman y Warnier-Orr.
- d) Yourdon/DeMarco y Gane-Sarson.

**57.** ¿Qué denominación reciben los procesos del último nivel de descomposición de un DFD?

- a) Almacenes derivados.
- b) Procesos primitivos.
- c) Entidades externas.
- d) Procesos de contexto.

**58.** ¿Qué símbolo representa una entidad débil en Chen?

- a) Óvalo doble.
- b) Rectángulo doble.
- c) Rectángulo simple.
- d) Rombo doble.

**59.** Un diseño relacional declara un identificador de fila y, además, crea una estructura de acceso para agilizar consultas. Señale la distinción correcta entre clave primaria e índice.

- a) La primera es una restricción lógica de identificación; el segundo, una estructura de acceso.
- b) La clave primaria establece el orden físico de las páginas de datos.
- c) El índice impone la integridad de entidad sobre las filas que permite localizar.
- d) Ambos términos designan la estructura física que crea el gestor al declarar unicidad.

**60.** ¿Qué dependencia se produce cuando un subconjunto propio de una clave candidata determina un atributo no primo?

- a) Trivial.
- b) Parcial.
- c) De reunión.
- d) Completa.

**61.** ¿Qué símbolo representa una relación identificadora en Chen?

- a) Rombo doble.
- b) Óvalo discontinuo.
- c) Óvalo doble.
- d) Rectángulo doble.

**62.** En el modelo relacional, indique la condición que define una dependencia funcional trivial `X → Y`.

- a) `X` e `Y` son conjuntos disjuntos.
- b) `Y` está contenido en `X`.
- c) `Y` es un superconjunto propio de `X`.
- d) `X` es una superclave.

**63.** Una relación consta de doscientas tuplas y cinco atributos. La propiedad del modelo relacional cuyo valor es doscientos se denomina:

- a) Grado.
- b) Cardinalidad.
- c) Dominio.
- d) Aridad del atributo.

**64.** ¿Qué nombre recibe el lado izquierdo de una dependencia funcional?

- a) Dominio.
- b) Clave foránea.
- c) Determinante.
- d) Atributo primo.

**65.** Se parte de un conjunto de atributos y se aplican sucesivamente dependencias funcionales hasta que dejan de aparecer atributos nuevos. ¿Qué se obtiene?

- a) Todos los atributos que dicho conjunto determina.
- b) Todas las claves candidatas.
- c) Las dependencias funcionales no triviales.
- d) Las tuplas que contienen valores nulos.

**66.** ¿Qué elemento de un DFD representa información que circula entre elementos del sistema?

- a) Entidad externa.
- b) Proceso de control.
- c) Flujo de datos.
- d) Almacén.

**67.** ¿Qué regla de Codd, adicional a las doce numeradas del 1 al 12, exige que el sistema gestione la base de datos mediante sus capacidades relacionales?

- a) Regla 13.
- b) Regla 0.
- c) Regla 12.
- d) Regla 1.

**68.** En el modelo relacional clásico, señale la forma normal de menor nivel que exige valores atómicos y excluye los grupos repetitivos.

- a) 2FN.
- b) 3FN.
- c) 4FN.
- d) 1FN.

**69.** Un atributo aparece en una clave candidata, aunque esa clave no sea la elegida como primaria. Según esa pertenencia el atributo es:

- a) No primo.
- b) Primo.
- c) Compuesto.
- d) Multivalorado.

**70.** ¿Qué nivel de diseño transforma el modelo conceptual en relaciones, claves y restricciones?

- a) De análisis de procesos.
- b) Físico.
- c) De despliegue.
- d) Lógico.

**71.** ¿Qué término designa un ejemplar concreto de un tipo de entidad?

- a) Cardinalidad máxima.
- b) Grado.
- c) Ocurrencia.
- d) Dominio.

**72.** En una relación, el conjunto X = {A, B} determina Y = {C}, pero ni A ni B por separado determinan C. Suponiendo que C no sea constante, seleccione la definición de dependencia funcional completa que cumple este caso.

- a) Cualquier subconjunto de X determina Y.
- b) Y ha de ser una clave candidata de la relación.
- c) X determina Y y ningún subconjunto propio de X determina Y.
- d) X tiene que constar de un atributo.

**73.** Una clave primaria no admite componentes nulos ni puede repetirse como identificador completo de una fila. Indique el tipo de integridad que exige esta regla.

- a) De entidad.
- b) De acceso.
- c) De distribución.
- d) Referencial.

**74.** ¿Qué significa la pata de gallo de Crow's Foot en el extremo de una asociación?

- a) Dependencia en identificación.
- b) Máximo uno.
- c) Mínimo cero.
- d) Máximo muchos.

**75.** ¿Qué símbolo de Crow's Foot representa mínimo cero?

- a) Círculo.
- b) Pata de gallo.
- c) Dos barras.
- d) Rombo.

**76.** En `matricula(id_alumno, id_curso, nombre_curso, nota)`, la única clave candidata es `(id_alumno, id_curso)` y el nombre del curso depende solo de `id_curso`. ¿Qué cambio elimina esa dependencia parcial sin perder la nota de cada matrícula?

- a) Añadir el nombre del curso a la clave compuesta y conservar todos los atributos en matrícula.
- b) Guardar identificador y nombre en cursos y mantener los dos identificadores y la nota en matrícula.
- c) Crear una tabla de cursos y conservar su nombre también en cada fila de la matrícula.
- d) Sustituir el identificador de curso por su nombre y conservar la nota en la misma tabla.

**77.** La edad de una persona puede calcularse a partir de su fecha de nacimiento. ¿Cómo se clasifica ese atributo por el hecho de obtenerse a partir de otro dato?

- a) Monovalorado.
- b) Obligatorio.
- c) Almacenado.
- d) Derivado.

**78.** Según la numeración de MÉTRICA v3, ¿qué nombre recibe el DFD de nivel 1?

- a) Diagrama de transición de estados.
- b) Diagrama 0.
- c) Diagrama de contexto.
- d) Diagrama de clases.

**79.** ¿Qué caracteriza un recubrimiento mínimo de dependencias funcionales?

- a) Equivalencia con el original, una dependencia por relación y determinantes unitarios.
- b) Equivalencia con el original e inclusión de todas las dependencias de su cierre.
- c) Consecuentes unitarios y determinantes de un solo atributo aunque cambie el cierre.
- d) Equivalencia, consecuentes unitarios y ausencia de atributos o dependencias redundantes.

**80.** ¿Qué pareja de reglas de Codd corresponde, respectivamente, a independencia física y lógica?

- a) 8 y 9.
- b) 11 y 12.
- c) 9 y 8.
- d) 10 y 11.

**81.** ¿Qué forma normal aborda específicamente las dependencias multivaluadas no triviales con determinante que no es superclave?

- a) 3FN.
- b) 2FN.
- c) 5FN.
- d) 4FN.

**82.** Se desea obtener de una relación solo los atributos seleccionados, sin tuplas repetidas. Indique la operación del álgebra relacional formal que lo permite.

- a) Unión.
- b) Proyección.
- c) Selección.
- d) Producto cartesiano.

**83.** ¿Qué nivel de diseño representa entidades y reglas de negocio con independencia del SGBD?

- a) Físico.
- b) Conceptual.
- c) De explotación.
- d) Interno.

**84.** Se descompone un proceso de un DFD en un diagrama más detallado, conservando los flujos que entran y salen por su frontera. Indique qué propiedad se está respetando.

- a) Encapsulación.
- b) Generalización.
- c) Balanceo.
- d) Normalización.

**85.** ¿Qué combinación de enfoques de desarrollo admite MÉTRICA Versión 3?

- a) Estructurado y funcional.
- b) Estructurado y orientado a objetos.
- c) Orientado a objetos y orientado a aspectos.
- d) Funcional y orientado a componentes.

**86.** ¿Cuál de las siguientes conexiones necesita obligatoriamente un proceso intermediario en un DFD clásico?

- a) Almacén a almacén.
- b) Proceso a proceso.
- c) Proceso a almacén.
- d) Entidad externa a proceso.

**87.** ¿Qué enfoque de diseño parte de conceptos generales y los descompone progresivamente?

- a) Top-down.
- b) Inside-out.
- c) Bottom-up.
- d) Ingeniería inversa.

**88.** ¿Qué término del modelo relacional designa el número de atributos de una relación?

- a) Dominio.
- b) Instancia.
- c) Grado.
- d) Cardinalidad.

**89.** ¿A quién se atribuye la propuesta del modelo entidad-relación de 1976?

- a) Peter Chen.
- b) Donald Knuth.
- c) Edgar F. Codd.
- d) Michael Stonebraker.

**90.** En una relación uno a uno se implementa una clave foránea. Para que un mismo valor no nulo no aparezca en dos filas de la tabla dependiente, se añade la restricción:

- a) NOT NULL.
- b) CHECK de no nulidad.
- c) UNIQUE.
- d) DEFAULT.

**91.** En un SGBD que admite las cuatro acciones referenciales propuestas, al borrar una categoría se quiere conservar sus expedientes, asignándoles el identificador de otra categoría definida por defecto y que debe existir. Seleccione la acción referencial adecuada.

- a) SET DEFAULT.
- b) CASCADE.
- c) SET NULL.
- d) RESTRICT.

**92.** ¿Qué restricción indica si una ocurrencia debe participar al menos una vez en una asociación?

- a) Grado de la relación.
- b) Participación mínima.
- c) Cardinalidad máxima.
- d) Integridad de dominio.

**93.** Al trasladar al modelo relacional la relación entre estudiantes y asignaturas, un estudiante puede cursar varias y cada asignatura admite varios estudiantes. Seleccione la estructura habitual para representar la relación.

- a) Tabla de asociación con claves foráneas.
- b) Índice sin relación asociada.
- c) Vista sin claves.
- d) Una única columna multivalorada.

**94.** Una relación matricula alumnos en asignaturas y otra enumera todas las asignaturas obligatorias. Para identificar a los alumnos matriculados en cada una de las obligatorias se aplica el operador:

- a) División.
- b) Producto cartesiano.
- c) Diferencia.
- d) Intersección.

**95.** ¿Qué axioma de Armstrong establece que un conjunto de atributos determina cualquiera de sus subconjuntos?

- a) Transitividad.
- b) Pseudotransitividad.
- c) Aumento.
- d) Reflexividad.

**96.** ¿Qué restricción EER impide pertenecer simultáneamente a varios subtipos?

- a) Solapamiento.
- b) Participación parcial.
- c) Disyunción o exclusividad.
- d) Totalidad.

**97.** ¿Qué nombre alternativo recibe la quinta forma normal?

- a) Forma normal de dependencias parciales.
- b) Forma normal de proyección-reunión (PJNF).
- c) Forma normal de dominio-clave (DKNF).
- d) Forma normal de Boyce-Codd.

**98.** ¿Qué forma normal exige que, para cada dependencia funcional no trivial X → A, X sea superclave o A sea primo?

- a) 4FN.
- b) 2FN.
- c) FNBC.
- d) 3FN.

**99.** ¿En qué nivel ANSI/SPARC se describen las representaciones particulares de cada usuario?

- a) Físico.
- b) Externo.
- c) Conceptual.
- d) Interno.

**100.** ¿Qué operador del álgebra relacional cambia nombres de relaciones o atributos?

- a) Proyección.
- b) Renombramiento.
- c) Reunión.
- d) Selección.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 26 | B | 51 | A | 76 | B |
| 2 | A | 27 | C | 52 | D | 77 | D |
| 3 | B | 28 | B | 53 | A | 78 | B |
| 4 | C | 29 | A | 54 | B | 79 | D |
| 5 | A | 30 | D | 55 | B | 80 | A |
| 6 | A | 31 | A | 56 | D | 81 | D |
| 7 | D | 32 | A | 57 | B | 82 | B |
| 8 | D | 33 | D | 58 | B | 83 | B |
| 9 | C | 34 | C | 59 | A | 84 | C |
| 10 | A | 35 | A | 60 | B | 85 | B |
| 11 | C | 36 | D | 61 | A | 86 | A |
| 12 | D | 37 | D | 62 | B | 87 | A |
| 13 | B | 38 | B | 63 | B | 88 | C |
| 14 | A | 39 | A | 64 | C | 89 | A |
| 15 | B | 40 | D | 65 | A | 90 | C |
| 16 | C | 41 | A | 66 | C | 91 | A |
| 17 | C | 42 | A | 67 | B | 92 | B |
| 18 | A | 43 | A | 68 | D | 93 | A |
| 19 | D | 44 | D | 69 | B | 94 | A |
| 20 | C | 45 | C | 70 | D | 95 | D |
| 21 | C | 46 | C | 71 | C | 96 | C |
| 22 | D | 47 | D | 72 | C | 97 | B |
| 23 | B | 48 | A | 73 | A | 98 | D |
| 24 | C | 49 | A | 74 | D | 99 | B |
| 25 | C | 50 | B | 75 | A | 100 | B |
