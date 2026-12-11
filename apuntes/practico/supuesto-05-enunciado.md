# Supuesto 5. Desarrollo de una aplicación para importar y validar registros de inventario

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El servicio de informática de un organismo de la Administración General del Estado debe automatizar la incorporación al inventario de los registros remitidos por sus unidades. El importador lee los datos, los valida y localiza registros por identificador para evitar errores de actualización. Se prueban componentes en C11, C++17, Java SE 17 y Python 3.12. Los fragmentos son independientes; se presuponen las declaraciones y cabeceras necesarias. Los índices empiezan en cero y no se presupone una longitud específica de `int` en C.

El registro importado incluye un campo indicador que es un octeto con signo en complemento a dos. La importación recibe el valor binario `11110110`.

### Localización de registros

Se insertan 12, 17 y 22, en ese orden, en una tabla hash vacía de cinco posiciones. La función es `h(k) = k MOD 5`. Las colisiones se resuelven probando la siguiente posición y volviendo al índice cero al llegar al final. Para comprobar una matriz cuadrada de datos de inventario de tamaño `n`, se realiza trabajo constante una vez por celda.

El algoritmo A1 localiza el primer elemento igual al objetivo. Debe funcionar también cuando el vector está vacío.

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: '#FFFFFF'
    primaryTextColor: '#000000'
    primaryBorderColor: '#000000'
    lineColor: '#000000'
    edgeLabelBackground: '#FFFFFF'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  flowchart:
    htmlLabels: false
    nodeSpacing: 14
    rankSpacing: 20
    padding: 8
    diagramPadding: 12
    useMaxWidth: true
    curve: linear
---
flowchart TD
    I(["Inicio"]) --> N["i = 0"]
    N --> Q{"¿Quedan elementos?"}
    Q -->|"Sí"| C{"¿Coincide v[i]?"}
    Q -->|"No"| M[/"Devolver -1"/]
    C -->|"Sí"| R[/"Devolver i"/]
    C -->|"No"| A["Incrementar i"]
    A --> Q
    M --> F(["Fin"])
    R --> F
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class I,F principal;
    class Q,C categoria;
    class N,M,R,A detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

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

El validador modifica un registro de inventario a través de un puntero. Indique la salida de C1.

```c
int a[] = {4, 5, 6};
int *p = a + 1;
*p = 9;
printf("%d %d %d\n", a[0], a[1], a[2]);
```

- A) `4 9 6`.
- B) `9 5 6`.
- C) `4 9 9`.
- D) `4 5 6`.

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

¿Qué imprime C3?

```c
int codigos[] = {10, 20, 30, 40};
size_t cantidad = sizeof codigos / sizeof codigos[0];
printf("%zu\n", cantidad);
```

- A) `3`.
- B) `8`.
- C) `4`.
- D) `5`.

### 2.7. Pregunta 7

Un validador en C reserva un bloque dinámico y lo libera antes de leer el último campo. La lectura produce un diagnóstico de AddressSanitizer. ¿Qué cambio corrige el defecto sin omitir la lectura necesaria?

- A) Leer el campo antes de liberar el bloque reservado.
- B) Copiar el puntero, liberar el bloque y leer por la copia.
- C) Comprobar el puntero antes de liberarlo y leer después.
- D) Convertir el puntero a otro tipo y leer tras liberarlo.

### 2.8. Pregunta 8

Se compara la asignación por valor con una referencia de C++. ¿Qué salida produce X1?

```cpp
int a = 3;
int b = a;
int& r = a;
r = 7;
std::cout << a << ' ' << b << '\n';
```

- A) `3 3`.
- B) `7 7`.
- C) `7 3`.
- D) `3 7`.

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

Para guardar los códigos por clave, se utiliza un mapa Java. ¿Qué tamaño imprime J3?

```java
Map<String, Integer> mapa = new HashMap<>();
mapa.put("A", 10);
mapa.put("A", 20);
mapa.put("B", 30);
System.out.println(mapa.size());
```

- A) `1`.
- B) `2`.
- C) `4`.
- D) `3`.

### 2.14. Pregunta 14

El validador conserva una copia de los datos antes de modificar el original. Indique la salida de P1.

```python
a = [1, 2]
b = a[:]
a[1] = 9
print(a, b)
```

- A) `[1, 9] [1, 9]`.
- B) `[1, 2] [1, 9]`.
- C) `[9, 2] [1, 2]`.
- D) `[1, 9] [1, 2]`.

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

Se combinan dos listas de valores del inventario mediante P3. ¿Qué lista se obtiene?

```python
a = [1, 2, 3]
b = [1, 3]
resultado = [x + y for x, y in zip(a, b)]
print(resultado)
```

- A) `[1, 4]`.
- B) `[1, 5]`.
- C) `[2, 4]`.
- D) `[2, 5]`.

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
