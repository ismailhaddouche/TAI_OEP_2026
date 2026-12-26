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

**15.** En una organización, algunos técnicos pueden estar asignados a investigación, a docencia, a ambas actividades o a ninguna de ellas. ¿Qué restricciones definen esta especialización EER?

- a) Total y exclusiva.
- b) Parcial y solapada.
- c) Total y solapada.
- d) Parcial y exclusiva.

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

**101.** Indique la definición correcta en referencia a los diagramas de flujo de datos de Métrica v3:

- a) Almacén de datos: representa la información en movimiento utilizada por el sistema.
- b) Proceso de control: representa procesos que coordinan y sincronizan las actividades de otros procesos del diagrama de flujo de datos.
- c) Flujo de control: representa el flujo entre dos procesos de control.
- d) Flujo de datos: representa el movimiento de los datos, y establece la comunicación entre dos almacenes.

**102.** Una tabla se encuentra en Tercera Forma Normal (3FN) si:

- a) Está en 2FN y todo atributo que no forma parte de una clave candidata depende de ella al completo.
- b) Está en 2FN y no existe ninguna dependencia transitiva de atributos no principales respecto de las claves.
- c) Está en 2FN y no existen relaciones de dependencia de reunión no triviales que no se generen desde las claves.
- d) Está en 2FN y los atributos que no forman parte de ninguna clave dependen de la clave principal.

**103.** Según Métrica v3, en la teoría de la normalización se define el término de Dependencia Funcional como:

- a) Un atributo Y depende funcionalmente respecto de otro X, si depende funcionalmente de él en su totalidad, es decir, no depende de ninguno de los posibles atributos que formen parte de X.
- b) Un atributo Y se dice que depende funcionalmente de otro X si, y sólo si, a cada valor de X le corresponde un único valor de Y.
- c) Un atributo depende funcionalmente de otro si, y sólo si, depende de él a través de otro atributo.
- d) Un atributo X sólo puede tomar un único valor de dominio simple.

**104.** Señale la respuesta correcta relativa al Modelo Entidad/Relación Extendido según establece METRICA v3:

- a) Un atributo se define sobre diversos dominios.
- b) El dominio no tiene existencia propia y depende de las entidades, las relaciones o los atributos.
- c) La entidad es aquel objeto, real o abstracto, acerca del cual se desea almacenar información en la base de datos.
- d) La clave candidata es el conjunto de atributos que garantizan la unicidad de las ocurrencias e identifican la ocurrencia unívocamente.

**105.** De acuerdo con Métrica v3, en el Modelo Entidad/Relación Extendido, ¿cuál es el término que representa la participación en la relación de cada una de las entidades afectadas?

- a) Atributo.
- b) Cardinalidad.
- c) Tipo de Correspondencia.
- d) Dominio.

**106.** Señale la respuesta correcta sobre la normalización de bases de datos en Métrica v3:

- a) Un atributo tiene dependencia funcional completa de otro si, y sólo si, depende de él a través de otro atributo.
- b) Una entidad está en 1FN si tiene grupos repetitivos, es decir, un atributo puede tomar varios valores de un dominio simple.
- c) Una entidad está en 2FN si está en 1FN y todos los atributos que no forman parte de las claves candidatas tienen dependencia funcional completa respecto de éstas.
- d) Una relación en 3FN estará también en 2FN, pero no en 1FN.

**107.** Señale, de entre las siguientes opciones, el mecanismo en el Modelo Entidad/Relación Extendido que recoge Métrica v3 consistente en relacionar dos tipos de entidades que normalmente son de dominios independientes, pero coyunturalmente se asocian:

- a) Asociación.
- b) Generalización.
- c) PERT.
- d) Regresión.

**108.** En una entidad de base de datos con 4 columnas y 7 filas:

- a) El grado es 4 y la cardinalidad 7.
- b) La cardinalidad es 4 y el grado 7.
- c) El grado es 4 y el dominio 7.
- d) El dominio es 4 y la cardinalidad 7.

**109.** Un atributo representado con una elipse discontinua en un diagrama entidad-relación significa que es un atributo:

- a) Clave primaria.
- b) Compuesto.
- c) Multivaluado.
- d) Derivado.

**110.** En el diseño conceptual de bases de datos, un atributo es:

- a) Un objeto, real o abstracto, distinguible de otros objetos.
- b) Una conexión semántica entre dos, o más, conjuntos de entidades.
- c) Una propiedad asociada a un conjunto de entidades.
- d) Una asociación que se establece entre tipos de entidad.

**111.** Indique cuál de las siguientes definiciones es correcta respecto al modelo Entidad/Relación extendido.

- a) La generalización permite abstraer un tipo de entidad de nivel inferior (subtipo) a partir de varios tipos de entidad (supertipos).
- b) En la especialización, un subtipo se descompone en uno o varios supertipos, los cuales heredan todos los atributos y relaciones del subtipo, además de tener los suyos propios.
- c) La agregación consiste en construir un nuevo tipo de entidad como composición de otros y su tipo de relación y así poder manejarlo en un nivel de abstracción mayor.
- d) En una asociación se relacionan dos tipos de entidades independientes que pertenecen al mismo dominio y que coyunturalmente no se asocian.

**112.** En el contexto de las bases de datos relacionales, ¿cómo se denomina a una columna o grupo de columnas de una tabla que contiene valores que coinciden con la clave primaria de otra tabla?

- a) Clave primaria externa.
- b) Clave referencia.
- c) Clave foránea.
- d) Clave compuesta.

## 2. Solucionario

| Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta | Pregunta | Respuesta |
| ---: | :---: | ---: | :---: | ---: | :---: | ---: | :---: |
| 1 | B | 29 | A | 57 | B | 85 | B |
| 2 | A | 30 | D | 58 | B | 86 | A |
| 3 | B | 31 | A | 59 | A | 87 | A |
| 4 | C | 32 | A | 60 | B | 88 | C |
| 5 | A | 33 | D | 61 | A | 89 | A |
| 6 | A | 34 | C | 62 | B | 90 | C |
| 7 | D | 35 | A | 63 | B | 91 | A |
| 8 | D | 36 | D | 64 | C | 92 | B |
| 9 | C | 37 | D | 65 | A | 93 | A |
| 10 | A | 38 | B | 66 | C | 94 | A |
| 11 | C | 39 | A | 67 | B | 95 | D |
| 12 | D | 40 | D | 68 | D | 96 | C |
| 13 | B | 41 | A | 69 | B | 97 | B |
| 14 | A | 42 | A | 70 | D | 98 | D |
| 15 | B | 43 | A | 71 | C | 99 | B |
| 16 | C | 44 | D | 72 | C | 100 | B |
| 17 | C | 45 | C | 73 | A | 101 | B |
| 18 | A | 46 | C | 74 | D | 102 | B |
| 19 | D | 47 | D | 75 | A | 103 | B |
| 20 | C | 48 | A | 76 | B | 104 | C |
| 21 | C | 49 | A | 77 | D | 105 | B |
| 22 | D | 50 | B | 78 | B | 106 | C |
| 23 | B | 51 | A | 79 | D | 107 | A |
| 24 | C | 52 | D | 80 | A | 108 | A |
| 25 | C | 53 | A | 81 | D | 109 | D |
| 26 | B | 54 | B | 82 | B | 110 | C |
| 27 | C | 55 | B | 83 | B | 111 | C |
| 28 | B | 56 | D | 84 | C | 112 | C |
