# Anexo explicativo de supuestos · Supuesto 9. Desarrollo de una aplicación para controlar el acceso a expedientes electrónicos

[Enunciado y cuestionario](../../practico/supuesto-09-enunciado.md) · [Solucionario](../../practico/supuesto-09-solucion.md)

## Pregunta 1 · C

Cada dígito hexadecimal codifica cuatro bits. La representación de 128 bits ocupa 32 posiciones si conserva los ceros iniciales. [Bloque II, tema 1, § 2.3](../../bloque-02-tecnologia-basica/tema-01.md#23-sistemas-de-numeración).

## Pregunta 2 · B

El documento de descubrimiento OIDC describe la configuración publicada por el proveedor. En él se consultan los endpoints de autorización y token y la URI del conjunto de claves. [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 3 · C

El cliente presenta en el canje el valor original en `code_verifier`. El servidor lo comprueba frente al desafío vinculado a la petición inicial. [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 4 · B

La declaración aud identifica a los destinatarios previstos. En A1 contiene api-expedientes, que la API debe comparar con su identificador. [Bloque III, tema 6, § 11.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#112-jwt).

## Pregunta 5 · B

La condición del enunciado exige una hora estrictamente anterior a exp. A la hora 1300 esa condición ya no se cumple. [Bloque III, tema 6, § 11.2](../../bloque-03-desarrollo-de-sistemas/tema-06.md#112-jwt).

## Pregunta 6 · C

La restricción UNIQUE se aplica a la columna correo con independencia de la clave primaria. Un correo no nulo repetido incumple la restricción aunque los identificadores difieran. [Bloque III, tema 3, § 2.2.1](../../bloque-03-desarrollo-de-sistemas/tema-03.md#221-tipos-sql-y-restricciones-de-integridad).

## Pregunta 7 · B

Argon2id deriva un verificador específico para contraseñas y admite un coste configurable. La sal individual hace que dos contraseñas iguales no tengan por qué producir el mismo verificador. [Bloque III, tema 8, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-08.md#64-autenticación-sesiones-y-datos).

## Pregunta 8 · D

El control de roles decide qué operaciones permite el servicio a una identidad autenticada. La operación administrativa se deniega si falta el rol requerido. [Bloque III, tema 8, § 6.4](../../bloque-03-desarrollo-de-sistemas/tema-08.md#64-autenticación-sesiones-y-datos).

## Pregunta 9 · A

`textContent` escribe el dato como texto del nodo. El navegador no interpreta ese valor como marcado. [Bloque III, tema 7, § 9.4](../../bloque-03-desarrollo-de-sistemas/tema-07.md#94-dom-y-eventos).

## Pregunta 10 · B

Un conjunto hash guarda claves únicas y permite comprobar pertenencia sin ordenar la colección. [Bloque II, tema 3, § 1.10](../../bloque-02-tecnologia-basica/tema-03.md#110-conjuntos-diccionarios-y-tablas-hash).

## Pregunta 11 · D

`fullmatch` exige que el patrón coincida con toda la cadena. La clase de caracteres permite solo letras ASCII mayúsculas y dígitos, y el cuantificador exige seis. [Bloque III, tema 2, § 10.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#103-corrección-pruebas-y-complejidad).

## Pregunta 12 · B

Keycloak proporciona gestión de identidades e inicio de sesión único. Admite OIDC y SAML 2.0 para integrar a las aplicaciones con el proveedor. [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 13 · A

OWASP Dependency-Check analiza la composición del software e identifica dependencias asociadas a vulnerabilidades conocidas. [Bloque III, tema 8, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-08.md#65-pruebas-debilidades-y-dependencias).

## Pregunta 14 · D

`git bisect` reduce por búsqueda binaria el intervalo entre el commit que funciona y el que falla. Con un defecto reproducible y persistente, el límite identifica el primer commit que falla. [Bloque III, tema 9, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-09.md#65-recuperación-y-conflictos).

## Pregunta 15 · A

En F1, el backend desempeña el papel de cliente confidencial. El backend canjea el código en el endpoint de token. [Bloque III, tema 6, § 11.1](../../bloque-03-desarrollo-de-sistemas/tema-06.md#111-identidad-autorización-y-transporte).

## Pregunta 16 · D

La identidad ya es válida y el servidor comprende la solicitud, pero deniega el acceso al recurso concreto. El contrato establece en ese caso el estado 403. [Bloque III, tema 6, § 6.3](../../bloque-03-desarrollo-de-sistemas/tema-06.md#63-códigos-de-estado).

## Pregunta 17 · D

El operador `and` cortocircuita cuando la comprobación de la izquierda resulta falsa. Si codigo vale None, la llamada de la derecha no se evalúa. [Bloque III, tema 2, § 3.3](../../bloque-03-desarrollo-de-sistemas/tema-02.md#33-precedencia-asociatividad-y-cortocircuito).

## Pregunta 18 · A

El hallazgo alto de SCA carece de excepción aprobada y activa el bloqueo de P1. Los hallazgos medios de SAST solo se registran según esa política. [Bloque III, tema 8, § 6.5](../../bloque-03-desarrollo-de-sistemas/tema-08.md#65-pruebas-debilidades-y-dependencias).

## Pregunta 19 · C

T1 comprueba una sola función aislada de sus posibles dependencias. Se trata de una prueba unitaria. [Bloque III, tema 9, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#52-niveles-y-tipos).

## Pregunta 20 · D

Repetir la prueba original confirma que el defecto se ha corregido. Las pruebas de regresión comprueban que el cambio ha preservado las operaciones que ya funcionaban. [Bloque III, tema 9, § 5.2](../../bloque-03-desarrollo-de-sistemas/tema-09.md#52-niveles-y-tipos).
