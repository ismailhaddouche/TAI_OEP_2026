# Supuesto 5. Desarrollo de una aplicación para importar y validar registros de inventario

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El servicio de informática de un organismo de la Administración General del Estado debe automatizar la incorporación al inventario de los registros remitidos por sus unidades. El importador lee los datos, los valida y localiza registros por identificador para evitar errores de actualización. Se prueban componentes en C11, C++17, Java SE 17 y Python 3.12. Los fragmentos son independientes; se presuponen las declaraciones y cabeceras necesarias. Los índices empiezan en cero y no se presupone una longitud específica de `int` en C.

El registro importado incluye un campo indicador que es un octeto con signo en complemento a dos. La importación recibe el valor binario `11110110`.

### Localización de registros

Se insertan 12, 17 y 22, en ese orden, en una tabla hash vacía de cinco posiciones. La función es `h(k) = k MOD 5`. Las colisiones se resuelven probando la siguiente posición y volviendo al índice cero al llegar al final. Para comprobar una matriz cuadrada de datos de inventario de tamaño `n`, se realiza trabajo constante una vez por celda.

El algoritmo A1 localiza el primer elemento igual al objetivo. Debe funcionar también cuando el vector está vacío.

![Proceso de búsqueda del primer registro coincidente](./diagramas/supuesto-05-flujo-busqueda.svg)

En C5 la función `obtener_indice` puede devolver cualquier entero representable por `int`. En J2 se evalúan las reglas estáticas de los genéricos, con independencia de que `List.of` produzca una lista no modificable.

Durante la importación, cada validador de la cadena puede resolver la petición o transferirla al siguiente, sin que el emisor necesite conocer al manejador concreto.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Qué valor decimal representa el octeto 11110110 en complemento a dos de 8 bits?

- A) -9.
- B) -10.
- C) 246.
- D) -118.

### 2.2. Pregunta 2

Con `int a[] = {4, 5, 6};` y `int *p = a;`, ¿qué instrucción C11 cambia únicamente el segundo elemento a 9?

- A) `*(p + 1) = 9;`
- B) `*p + 1 = 9;`
- C) `*(p + 2) = 9;`
- D) `p[0] = 9;`

### 2.3. Pregunta 3

Para acumular determinados campos de un registro, se ejecuta C2. ¿Qué valor se muestra?

```c
int a[] = {2, 3, 4, 5};
int suma = 0;

for (int i = 0; i < 4; i++) {
    if (i % 2 == 0) {
        continue;
    }
    suma += a[i];
}
printf("%d\n", suma);
```

- A) `8`.
- B) `6`.
- C) `10`.
- D) `4`.

### 2.4. Pregunta 4

La función R1 se aplica al indicador recibido. ¿Qué resultado devuelve para el argumento 13?

```c
int R1(unsigned int n)
{
    if (n == 0) {
        return 0;
    }
    return (int)(n % 2) + R1(n / 2);
}
```

- A) 4.
- B) 3.
- C) 13.
- D) 6.

### 2.5. Pregunta 5

¿En qué posición se almacena 17 tras insertar las tres claves del apartado «Localización de registros»?

- A) 4.
- B) 0.
- C) 3.
- D) 2.

### 2.6. Pregunta 6

Para un array local C11 de enteros `codigos` de cualquier longitud positiva conocida en su declaración (no un parámetro de función), ¿qué expresión calcula su número de elementos sin depender del tamaño en bytes de `int`?

- A) `sizeof codigos[0] / sizeof codigos`
- B) `sizeof codigos / sizeof codigos`
- C) `sizeof codigos / sizeof codigos[0]`
- D) `sizeof codigos[0]`

### 2.7. Pregunta 7

Un validador en C reserva un bloque dinámico y lo libera antes de leer el último campo. La lectura produce un diagnóstico de AddressSanitizer. ¿Qué cambio corrige el defecto sin omitir la lectura necesaria?

- A) Leer el campo antes de liberar el bloque reservado.
- B) Copiar el puntero, liberar el bloque y leer por la copia.
- C) Comprobar el puntero antes de liberarlo y leer después.
- D) Convertir el puntero a otro tipo y leer tras liberarlo.

### 2.8. Pregunta 8

Con una variable `int a = 3;`, ¿qué declaración C++17 crea una referencia lvalue a `a`, de modo que asignar después `r = 7` modifica `a`?

- A) `const int& r = a;`
- B) `int r = a;`
- C) `int& r = a;`
- D) `int* r = &a;`

### 2.9. Pregunta 9

En X2, ¿qué método se ejecuta al llamar a calcular a través de la referencia base?

```cpp
class Base {
public:
    virtual int calcular(int n) const {
        return n;
    }
    virtual ~Base() = default;
};

class Especial : public Base {
public:
    int calcular(int n) const override {
        return n + 2;
    }
};
```

```cpp
Especial objeto;
const Base& referencia = objeto;
std::cout << referencia.calcular(10) << '\n';
```

- A) `Base::calcular`, con resultado 12.
- B) `Especial::calcular`, con resultado 10.
- C) `Base::calcular`, con resultado 10.
- D) `Especial::calcular`, con resultado 12.

### 2.10. Pregunta 10

En el recorrido de una matriz cuadrada de tamaño `n`, ¿cuándo se incrementa `total` con este código C, si `a[i][j]` es un entero?

```c
if (i == j && a[i][j] > 0) {
    ++total;
}
```

- A) Al visitar cualquier celda positiva.
- B) Solo al visitar una celda positiva de la diagonal principal.
- C) Solo al visitar una celda positiva de la diagonal secundaria.
- D) Al visitar toda la diagonal principal, incluso con valores nulos o negativos.

### 2.11. Pregunta 11

El importador intenta convertir un código no numérico en Java. ¿Qué secuencia muestra J1?

```java
try {
    System.out.print("A");
    Integer.parseInt("x");
    System.out.print("B");
} catch (NumberFormatException e) {
    System.out.print("C");
} finally {
    System.out.print("F");
}
```

- A) `AC`.
- B) `ABF`.
- C) `ACF`.
- D) `ABC`.

### 2.12. Pregunta 12

En J2, ¿qué declaración de tipo permite leer un elemento como Number de la lista de Integer sin permitir añadir un Integer no nulo a través de esa referencia?

```java
List<Integer> codigos = List.of(10, 20, 30);
```

- A) `List<? extends Number>`.
- B) `List<? super Integer>`.
- C) `List<Number>`.
- D) `List<Object>`.

### 2.13. Pregunta 13

Con `Map<String, Integer> mapa = new HashMap<>();`, ¿qué instrucción Java asocia el valor 20 a la clave `A`, sustituyendo su valor si ya existe?

- A) `mapa.putIfAbsent("A", 20);`
- B) `mapa.put("A", 20);`
- C) `mapa.replace("A", 20);`
- D) `mapa.getOrDefault("A", 20);`

### 2.14. Pregunta 14

Con una lista Python `a` de enteros, ¿qué asignación crea una lista nueva con los mismos elementos, de modo que sustituir `a[0]` no modifique `b[0]`?

- A) `b = a.sort()`
- B) `b = a`
- C) `b = [a]`
- D) `b = a[:]`

### 2.15. Pregunta 15

En el cálculo de un indicador de control, ¿qué valor muestra P2?

```python
total = 0
for i in range(1, 6, 2):
    total += i + 1
print(total)
```

- A) 9.
- B) 12.
- C) 6.
- D) 15.

### 2.16. Pregunta 16

Dadas dos listas Python `a` y `b` de enteros de igual longitud, ¿qué expresión crea, para cualquier longitud, una lista con la suma de los elementos que ocupan la misma posición?

- A) `[x + y for x, y in enumerate(a)]`
- B) `[x + y for x in a for y in b]`
- C) `[x for x in zip(a, b)]`
- D) `[x + y for x, y in zip(a, b)]`

### 2.17. Pregunta 17

El equipo quiere inspeccionar `indice` justo antes de acceder al array del componente C, con un punto de interrupción. ¿Qué herramienta debe usar?

- A) GDB.
- B) GNU Make.
- C) Doxygen.
- D) GNU `ar`.

### 2.18. Pregunta 18

Según el diagrama del algoritmo A1, ¿qué valor se devuelve para el vector [4, 1, 3, 2] y objetivo 3?

- A) -1.
- B) 1.
- C) 2.
- D) 3.

### 2.19. Pregunta 19

¿Qué modificación previene el acceso fuera del array en el fragmento C5 cuando indice procede de una entrada externa?

```c
int datos[] = {10, 20, 30, 40};
int longitud = 4;
int indice = obtener_indice();
```

- A) `if (indice < longitud)` antes del acceso.
- B) `if (indice <= longitud)` antes del acceso.
- C) `if (indice >= 0 && indice < longitud)` antes del acceso.
- D) `if (indice >= 0 && indice <= longitud)` antes del acceso.

### 2.20. Pregunta 20

Se añade una prueba de límites de A1 con un vector vacío, y otra con el objetivo repetido en `[3, 8, 3]`. Buscando `3` en ambos casos, ¿qué par de resultados debe esperarse según el diagrama?

- A) `0` y `2`.
- B) `−1` y `2`.
- C) `0` y `0`.
- D) `−1` y `0`.
