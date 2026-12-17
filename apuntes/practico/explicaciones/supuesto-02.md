# Anexo explicativo de supuestos · Supuesto 2. Desarrollo de una aplicación para gestionar préstamos de equipamiento

[Enunciado y cuestionario](../supuesto-02-enunciado.md) · [Solucionario](../supuesto-02-solucion.md)

## Pregunta 1 · A

En UTF-8, `A` ocupa un byte y `€`, cuyo punto de código es U+20AC, ocupa tres. El campo utiliza cuatro bytes. [Bloque II, tema 1, § 2.7](../../bloque-02-tecnologia-basica/tema-01.md#27-codificación-de-caracteres).

## Pregunta 2 · D

La implementación debe conservar los parámetros `(int)`, devolver el mismo primitivo `int` y respetar la visibilidad pública. La anotación `@Override` permite comprobar la sobrescritura. [Bloque III, tema 4, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-04.md#35-sobrescritura-overriding-y-polimorfismo-por-subtipos).

## Pregunta 3 · B

Cambiar el parámetro de `int` a `String` crea una firma distinta. El tipo de retorno, el nombre del parámetro, la visibilidad o una cláusula `throws` no crean otra sobrecarga por sí solos. [Bloque III, tema 4, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-04.md#34-sobrecarga-overloading).

## Pregunta 4 · B

La cola FIFO inserta por un extremo y extrae por el otro. La primera solicitud pendiente que entró es la primera que sale. [Bloque II, tema 3, § 1.6](../../bloque-02-tecnologia-basica/tema-03.md#16-colas-y-bicolas).

## Pregunta 5 · B

El filtro descarta `A`, `distinct()` conserva la primera aparición de cada valor de un flujo ordenado y `toList()` materializa los valores restantes según ese orden. [Bloque III, tema 5, § 1.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#14-colecciones-genéricos-y-stream).

## Pregunta 6 · C

El contenedor agrega ambos valores y coloca primero el de la consulta. `getParameter("codigo")` devuelve `"Q"` y `getParameterValues("codigo")` devuelve los dos valores en el orden `"Q"`, `"F"`. [Jakarta Servlet 6.0, § 3.1](https://jakarta.ee/specifications/servlet/6.0/jakarta-servlet-spec-6.0) · [Bloque III, tema 5, § 4.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#41-servlet-filtros-y-sesiones).

## Pregunta 7 · B

El servicio de préstamos es el componente que comparten el servlet y el recurso REST. Centralizar ahí la llamada al avisador conserva el mismo comportamiento para ambos puntos de entrada. [Bloque III, tema 5, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-05.md#22-capas-y-contenedores).

## Pregunta 8 · A

Maven lee el modelo de proyecto declarado en `pom.xml` y ejecuta fases del ciclo de construcción como compilación, pruebas y empaquetado. [Bloque III, tema 9, § 2.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#22-construcción-y-dependencias).

## Pregunta 9 · C

El contenedor CDI selecciona el bean por tipo y calificadores. `@Correo` delimita qué implementación de `Avisador` es elegible para ese punto de inyección. [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans).

## Pregunta 10 · D

`mappedBy = "ejemplar"` declara el lado inverso en `Ejemplar`. El atributo `Prestamo.ejemplar` escribe la clave foránea a través de `@JoinColumn` y posee la asociación. [Bloque III, tema 5, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-05.md#33-relaciones-carga-y-cascadas).

## Pregunta 11 · A

Postman ofrece un cliente HTTP gráfico que agrupa peticiones en colecciones e introduce valores mediante variables de entorno. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).

## Pregunta 12 · C

`merge` copia el estado de la entidad separada a una instancia gestionada y devuelve esa instancia en `copia`. La referencia original `p` permanece separada. [Bloque III, tema 5, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#34-entitymanager-estados-y-consultas).

## Pregunta 13 · A

JPQL consulta el nombre de entidad y sus atributos. `p.id` proyecta únicamente el identificador, el predicado conserva los préstamos abiertos y `ORDER BY p.id` los ordena de forma ascendente. [Bloque III, tema 5, § 3.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#34-entitymanager-estados-y-consultas).

## Pregunta 14 · A

El proveedor utiliza el valor de `@Version` para comprobar si otra transacción modificó la entidad desde que fue leída. Un conflicto impide sobrescribir silenciosamente el cambio ajeno. [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 15 · B

El atributo `REQUIRED` reutiliza la transacción activa del invocador cuando el método se ejecuta a través del contenedor. [Bloque III, tema 5, § 3.5](../../bloque-03-desarrollo-de-sistemas/tema-05.md#35-unidades-de-persistencia-y-transacciones).

## Pregunta 16 · D

`@Stateful` mantiene estado conversacional para un cliente concreto entre llamadas a un bean de sesión. [Bloque III, tema 5, § 2.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#24-cdi-javabeans-y-enterprise-beans).

## Pregunta 17 · C

La ruta combina `@ApplicationPath("/api")`, el `@Path` de la clase `/prestamos` y el parámetro concreto 101 del método GET. [Bloque III, tema 5, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#44-jakarta-rest-y-servicios-web).

## Pregunta 18 · B

`Response.created(uri)` construye la respuesta de creación con código 201 y cabecera `Location` a partir de `uri`. `build()` devuelve la respuesta. [Bloque III, tema 5, § 4.4](../../bloque-03-desarrollo-de-sistemas/tema-05.md#44-jakarta-rest-y-servicios-web) y [Bloque III, tema 6, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-06.md#64-cabeceras-caché-y-negociación).

## Pregunta 19 · A

El contenedor comprueba `@RolesAllowed("GESTOR")` antes de invocar el método de negocio. La identidad autenticada carece del rol exigido y se deniega la invocación. [Bloque III, tema 5, § 5.1](../../bloque-03-desarrollo-de-sistemas/tema-05.md#51-autenticación-y-autorización).

## Pregunta 20 · D

La verificación combina el doble inyectado, una sola invocación y el argumento 101. Cambiar la cantidad esperada o el argumento verifica una interacción diferente. [Bloque III, tema 9, § 5.6](../../bloque-03-desarrollo-de-sistemas/tema-09.md#56-herramientas).
