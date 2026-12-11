# Supuesto 14. Desarrollo de una aplicación para clasificar y localizar solicitudes pendientes

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

El equipo de desarrollo de un organismo de la Administración General del Estado debe crear una aplicación de apoyo a la tramitación de solicitudes. El módulo de asignación ordena las solicitudes pendientes según su prioridad, mantiene un historial de cambios y permite localizar registros mediante índices. Se prueban componentes en C11, Java SE 17 y Python 3.12. Los ejemplos son independientes y los índices empiezan en cero.

Las solicitudes S101, S102, S103 y S104 llegan en ese orden y sus prioridades respectivas son 3, 1, 2 y 1. Las cuatro entran en la cola inicialmente vacía antes de atender ninguna. El número más bajo tiene mayor prioridad; en caso de empate se respeta la llegada. En la pila del historial se insertan C1, C2 y C3 en ese orden. Para otras operaciones hay una lista simplemente enlazada con acceso directo a la cabeza.

### Índices y relaciones

Para localizar solicitudes por clave numérica se utiliza el árbol de búsqueda del diagrama. En el árbol se buscan las claves menores a la izquierda y las mayores a la derecha. Si no existe el hijo correspondiente, la búsqueda termina sin éxito. Los nodos sin descendientes dibujados no tienen hijos.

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
    N50["50"] -->|"Izq."| N30["30"]
    N50 -->|"Der."| N70["70"]
    N30 -->|"Izq."| N20["20"]
    N30 -->|"Der."| N40["40"]
    N70 -->|"Izq."| N60["60"]
    N70 -->|"Der."| N80["80"]
    classDef principal fill:#FFFFFF,stroke:#000000,color:#C00000,stroke-width:1.5px,font-weight:bold;
    classDef categoria fill:#FFFFFF,stroke:#000000,color:#174A9C,stroke-width:1px,font-weight:bold;
    classDef detalle fill:#FFFFFF,stroke:#000000,color:#000000,stroke-width:1px;
    class N50 principal;
    class N30,N70 categoria;
    class N20,N40,N60,N80 detalle;
    linkStyle default stroke:#000000,stroke-width:1px;
```

Para localizar unidades relacionadas con la tramitación se usa un grafo no dirigido. A se relaciona con B y C; B también con D y E; C también con E y F. No hay otras aristas. La búsqueda en anchura marca cada nodo al descubrirlo y examina sus vecinos por orden alfabético.

El vector ordenado de B1 es `[5, 9, 14, 22, 31, 48]`. El acceso por índice tiene coste constante y DIV es división entera. Para O1 se usa otro vector, `[5, 2, 4, 1]`, y se realiza una sola pasada de izquierda a derecha. R1 recibe enteros no negativos pequeños, sin desbordamientos ni agotamiento de la pila. Los programas se ejecutan por separado. El fichero de índice tiene registros consecutivos de 32 bytes, sin cabecera ni relleno.

## 2. Cuestionario

### 2.1. Pregunta 1

Se han añadido S101, S102, S103 y S104 por orden de llegada. ¿Qué muestra Java al ejecutar este código?

```java
var cola = new ArrayDeque<>(List.of("S101", "S102", "S103", "S104"));
cola.removeFirst();
cola.removeFirst();
System.out.println(cola.peekFirst());
```

- A) `S102`.
- B) `S104`.
- C) `null`.
- D) `S103`.

### 2.2. Pregunta 2

Tras cargar el historial Java con C1, C2 y C3 en ese orden, se hace un `pop()`, se registra C4 con `push("C4")` y se vuelve a hacer `pop()`. Señale los valores devueltos por las dos extracciones.

- A) `C3`, `C4`.
- B) `C1`, `C2`.
- C) `C3`, `C2`.
- D) `C4`, `C3`.

### 2.3. Pregunta 3

Si se utiliza una cola de prioridad que extrae el menor valor numérico y conserva el orden de llegada en empates, ¿qué orden de atención se obtiene?

- A) S101, S103, S102, S104.
- B) S104, S102, S103, S101.
- C) S101, S102, S103, S104.
- D) S102, S104, S103, S101.

### 2.4. Pregunta 4

En C se quiere insertar `nuevo` delante de `cabeza` sin perder los nodos anteriores. ¿Qué secuencia de asignaciones lo consigue?

- A) `cabeza = nuevo; nuevo->sig = cabeza;`
- B) `nuevo->sig = NULL; cabeza = nuevo;`
- C) `nuevo->sig = cabeza; cabeza = nuevo;`
- D) `cabeza->sig = nuevo; nuevo->sig = NULL;`

### 2.5. Pregunta 5

Con el árbol del diagrama, ¿qué secuencia imprime esta función Java al recibir la raíz?

```java
void listar(Nodo n) {
    if (n == null) return;
    listar(n.izq);
    System.out.print(n.clave + " ");
    listar(n.der);
}
```

- A) `50 30 20 40 70 60 80`.
- B) `80 70 60 50 40 30 20`.
- C) `20 40 30 60 80 70 50`.
- D) `20 30 40 50 60 70 80`.

### 2.6. Pregunta 6

Con el árbol del diagrama, ¿qué claves escribe esta búsqueda Java si recibe la raíz y `k = 65`?

```java
boolean buscar(Nodo n, int k) {
    if (n == null) return false;
    System.out.print(n.clave + " ");
    if (n.clave == k) return true;
    return buscar(k < n.clave ? n.izq : n.der, k);
}
```

- A) `50 70 60`.
- B) `50 70 80`.
- C) `50 30 40`.
- D) `50 70 60 65`.

### 2.7. Pregunta 7

Con el grafo del enunciado, ¿qué orden imprime este fragmento Python?

```python
from collections import deque
cola = deque(['A'])
vistos = {'A'}
while cola:
    actual = cola.popleft()
    print(actual, end=' ')
    for vecino in sorted(grafo[actual]):
        if vecino not in vistos:
            vistos.add(vecino)
            cola.append(vecino)
```

- A) `A C B F E D`.
- B) `A B D E C F`.
- C) `A B C D E F`.
- D) `A B C F E D`.

### 2.8. Pregunta 8

¿Qué índice devuelve el algoritmo B1 al buscar 31 en el vector indicado?

```text
funcion buscar(v, clave)
    izq ← 0
    der ← longitud(v) - 1

    mientras izq <= der
        medio ← izq + (der - izq) DIV 2

        si v[medio] = clave
            devolver medio
        si v[medio] < clave
            izq ← medio + 1
        si no
            der ← medio - 1
        fin si
    fin mientras

    devolver -1
fin funcion
```

- A) -1.
- B) 5.
- C) 3.
- D) 4.

### 2.9. Pregunta 9

Para comprobar cómo cambian los índices de B1 durante una ejecución Python, ¿qué comando inicia el programa bajo el depurador integrado?

- A) `python -m pip show busqueda`.
- B) `python -m pdb busqueda.py`.
- C) `python -m compileall busqueda.py`.
- D) `python -m venv busqueda.py`.

### 2.10. Pregunta 10

Si `v = [5, 2, 4, 1]`, ¿qué valor tiene al terminar esta pasada O1 en Python?

```python
for i in range(len(v) - 1):
    if v[i] > v[i + 1]:
        v[i], v[i + 1] = v[i + 1], v[i]
```

- A) `[1, 2, 4, 5]`.
- B) `[2, 4, 1, 5]`.
- C) `[2, 5, 4, 1]`.
- D) `[5, 4, 2, 1]`.

### 2.11. Pregunta 11

Desde el directorio del programa Java, ¿qué comando compila `Ejemplo.java` y genera los archivos `.class` sin ejecutar el programa?

- A) `java Ejemplo.java`.
- B) `javac Ejemplo.java`.
- C) `jar --list --file Ejemplo.java`.
- D) `javadoc Ejemplo.java`.

### 2.12. Pregunta 12

¿Qué imprime el programa C1?

```c
#include <stdio.h>

void cambiar(int n, int *p)
{
    n = 7;
    *p = n;
}

int main(void)
{
    int a = 3;
    int b = 4;

    cambiar(a, &b);
    printf("%d %d\n", a, b);
    return 0;
}
```

- A) `3 7`.
- B) `7 3`.
- C) `3 3`.
- D) `7 7`.

### 2.13. Pregunta 13

¿Qué imprime el programa C2?

```c
#include <stdio.h>

int main(void)
{
    int n = 7;
    int resultado = (n / 2) * 2 + n % 2 - 1;

    printf("%d\n", resultado);
    return 0;
}
```

- A) `12`.
- B) `8`.
- C) `6`.
- D) `4`.

### 2.14. Pregunta 14

¿Qué valor devuelve la función recursiva R1 para n = 4?

```c
int R1(int n)
{
    if (n == 0) {
        return 0;
    }
    return n + R1(n - 1);
}
```

- A) 24.
- B) 10.
- C) 16.
- D) 4.

### 2.15. Pregunta 15

Para depurar R1 se registra el valor de `n` al entrar en cada llamada. Al ejecutar `R1(4)`, señale la secuencia completa registrada, incluido el caso base.

Usa la función R1 de la pregunta 14.

- A) `4, 3, 2, 1, 0`.
- B) `4, 3, 2, 1`.
- C) `0, 1, 2, 3, 4`.
- D) `4, 2, 0`.

### 2.16. Pregunta 16

¿Qué imprime el programa Java J1?

```java
import java.util.ArrayList;
import java.util.List;

public class Ejemplo {
    public static void main(String[] args) {
        List<Integer> ids = new ArrayList<>();
        ids.add(10);
        ids.add(20);
        ids.add(30);

        ids.remove(0);
        ids.remove(Integer.valueOf(20));
        ids.add(40);

        System.out.println(ids);
    }
}
```

- A) `[30, 40]`.
- B) `[10, 30, 40]`.
- C) `[10, 20, 30, 40]`.
- D) `[10, 40]`.

### 2.17. Pregunta 17

¿Qué salida produce el programa Java J2?

```java
public class Ejemplo {
    public static void main(String[] args) {
        String a = new String("registro");
        String b = new String("registro");

        System.out.println(
            a.equals(b) + " " + (a == b)
        );
    }
}
```

- A) `true false`.
- B) `false true`.
- C) `false false`.
- D) `true true`.

### 2.18. Pregunta 18

¿Qué imprime el fragmento Python P1?

```python
a = [1, 3, 2]
b = a
b[0] = 8

print(a, b)
```

- A) `[1, 3, 2] [1, 3, 2]`.
- B) `[1, 3, 2] [8, 3, 2]`.
- C) `[8, 3, 2] [8, 3, 2]`.
- D) `[8, 3, 2] [1, 3, 2]`.

### 2.19. Pregunta 19

¿Qué imprime el fragmento Python P2?

```python
solicitudes = [101, 102, 101]
frecuencias = {}

for codigo in solicitudes:
    frecuencias[codigo] = frecuencias.get(codigo, 0) + 1

print(frecuencias)
```

- A) `{101: 1, 102: 1}`.
- B) `{101: 3, 102: 0}`.
- C) `{101: 2, 102: 1}`.
- D) `{101: 1, 102: 2}`.

### 2.20. Pregunta 20

Si el fichero de índice tiene registros de longitud fija de 32 bytes, sin cabecera, ¿en qué desplazamiento en bytes comienza el registro de índice 5?

- A) 128 bytes.
- B) 192 bytes.
- C) 160 bytes.
- D) 5 bytes.
