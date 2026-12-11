# Supuesto 9. Desarrollo de una aplicación para controlar el acceso a expedientes electrónicos

**Práctico. Tecnología básica y desarrollo de sistemas**

## 1. Enunciado

Un organismo de la Administración General del Estado necesita una aplicación web interna de consulta de expedientes, con operaciones de gestión reservadas a los administradores. El acceso se integra con un proveedor de identidad y la API comprueba los permisos sobre cada expediente. Se utiliza OpenID Connect 1.0 sobre OAuth 2.0, JWT, PostgreSQL 17, Python 3.12, JavaScript y Git. Se trabaja en un laboratorio aislado, sin credenciales reales.

### Autenticación y autorización (F1)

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
    actorBkg: '#FFFFFF'
    actorBorder: '#000000'
    actorTextColor: '#174A9C'
    actorLineColor: '#000000'
    signalColor: '#000000'
    signalTextColor: '#000000'
    labelBoxBkgColor: '#FFFFFF'
    labelBoxBorderColor: '#000000'
    labelTextColor: '#000000'
    loopTextColor: '#000000'
    activationBkgColor: '#FFFFFF'
    activationBorderColor: '#000000'
    fontFamily: 'Arial, sans-serif'
    fontSize: '15px'
  sequence:
    diagramMarginX: 28
    diagramMarginY: 20
    actorMargin: 28
    width: 150
    height: 60
    boxTextMargin: 10
    wrap: true
    wrapPadding: 12
    actorFontFamily: 'Arial, sans-serif'
    actorFontSize: 15
    messageFontFamily: 'Arial, sans-serif'
    messageFontSize: 15
    noteFontFamily: 'Arial, sans-serif'
    noteFontSize: 15
    useMaxWidth: true
---
sequenceDiagram
    actor U as Navegador
    participant C as Portal
    participant A as Proveedor
    participant R as API
    U->>C: iniciar acceso
    C-->>U: redireccion con desafio PKCE
    U->>A: solicitud de autorizacion
    A-->>U: redireccion con codigo
    U->>C: callback con codigo y state
    C->>A: código y verificador PKCE
    A-->>C: ID Token y access token
    C->>R: petición con access token
    R-->>C: respuesta autorizada
    C-->>U: vista
```

El portal es un cliente confidencial con backend. Usa Authorization Code con PKCE S256. El backend verifica `state` y valida el ID Token, incluido `nonce` si se envió. El verificador original no se envía en la solicitud de autorización. El ID Token se dirige al cliente; el token de acceso se presenta a la API. Para A1, la API exige que la hora sea estrictamente anterior a `exp`, sin tolerancia, y el resto de comprobaciones es correcto. Las operaciones administrativas requieren el rol ADMIN. El acceso al expediente concreto se verifica en cada petición.

El sistema representa identificadores de 128 bits en hexadecimal con ceros iniciales. El correo de `usuario` es obligatorio y no admite duplicados. La colección de revocaciones requiere comprobación de pertenencia sin orden y sin entradas repetidas. El proveedor de identidad utiliza sal individual y un coste adecuado para los verificadores de contraseñas.

W1 muestra el nombre recibido en un elemento existente, sin tratarlo como marcado. V1 valida códigos de seis caracteres ASCII, solo letras mayúsculas y dígitos. T1 evalúa V1 aisladamente, sin servidor ni base de datos.

En Git, `politica.py` ya está versionado y su modificación está en el índice. Se quiere retirar del índice sin perder la edición. En una operación independiente, `c3` de otra rama se puede aplicar a la rama actual sin conflictos ni cambios vacíos. Por último, el historial lineal de ocho commits tiene un fallo reproducible que persiste desde su introducción: `c1` funciona y `c8` falla.

La canalización construye el artefacto, ejecuta las pruebas y analiza el código, las dependencias y el portal en ejecución. La política P1 exige superar todas las pruebas obligatorias. Bloquea hallazgos de severidad alta o crítica sin una excepción aprobada; los medios se registran sin bloqueo automático. El artefacto ha superado las pruebas unitarias y de integración. SAST detecta dos hallazgos medios, SCA uno alto sin excepción y DAST ninguno.

## 2. Cuestionario

### 2.1. Pregunta 1

¿Cuántos dígitos hexadecimales necesita un identificador de 128 bits, incluidos los ceros iniciales?

- A) 64.
- B) 16.
- C) 32.
- D) 128.

### 2.2. Pregunta 2

Además de autorizar llamadas a la API, el backend necesita identificar al usuario que ha iniciado sesión sin usar el token de acceso como prueba de identidad. Señale el estándar que añade esa función al flujo de OAuth 2.0.

- A) SAML.
- B) JSON Web Key.
- C) OpenID Connect.
- D) PKCE.

### 2.3. Pregunta 3

En F1, ¿qué parámetro se presenta al endpoint de token para demostrar que el cliente conoce el verificador asociado al desafío PKCE?

- A) nonce.
- B) code_verifier.
- C) state.
- D) code_challenge.

### 2.4. Pregunta 4

La API ya ha validado la firma del token A1 y debe verificar ahora que figura entre sus destinatarios. ¿Qué valor de la declaración correspondiente debe comparar con el identificador de esta API?

```json
{
  "iss": "https://identidad.example.org",
  "sub": "usuario-101",
  "aud": "api-expedientes",
  "iat": 1000,
  "exp": 1300,
  "scope": "expedientes:leer"
}
```

- A) `usuario-101`.
- B) `1300`.
- C) `https://identidad.example.org`.
- D) `api-expedientes`.

### 2.5. Pregunta 5

¿Qué debe hacer la API con A1 cuando su reloj marca 1300, aplicando la política indicada?

Usa el token A1 de la pregunta 4.

- A) Renovarlo automáticamente sin consultar al emisor.
- B) Rechazarlo por expiración.
- C) Aceptarlo hasta 1400.
- D) Aceptarlo porque la firma es correcta.

### 2.6. Pregunta 6

¿Qué restricción impide que dos usuarios tengan el mismo correo no nulo, aunque sus identificadores sean distintos?

- A) CHECK que exige longitud positiva.
- B) Clave primaria sobre id.
- C) Índice no único sobre correo.
- D) UNIQUE sobre correo.

### 2.7. Pregunta 7

¿Qué técnica es apropiada para almacenar verificadores de contraseñas locales?

- A) SHA-256 sin sal ni factor de coste.
- B) Argon2id con sal aleatoria individual y parámetros de coste adecuados.
- C) Cifrado reversible con una clave fija incorporada al código.
- D) Codificación Base64.

### 2.8. Pregunta 8

¿Qué control impide que un usuario autenticado ejecute una operación administrativa para la que carece de rol?

- A) Ocultar el enlace de administración exclusivamente.
- B) Validar únicamente la firma del token.
- C) Comprobar el tipo de contenido de la solicitud.
- D) Comprobación de autorización en el servidor para esa operación.

### 2.9. Pregunta 9

¿Qué medida de W1 evita interpretar el nombre recibido como marcado HTML?

```javascript
const destino = document.getElementById("nombre");
destino.textContent = nombreRecibido;
```

- A) Asignarlo mediante textContent.
- B) Usar GET en la petición.
- C) Asignarlo mediante innerHTML.
- D) Aplicar decodeURIComponent antes de usar innerHTML.

### 2.10. Pregunta 10

¿Qué estructura permite comprobar pertenencia a una colección de revocaciones sin duplicados y sin requerir orden?

- A) Pila.
- B) Conjunto hash.
- C) Cola FIFO.
- D) Vector sin ordenar que admite duplicados.

### 2.11. Pregunta 11

¿Qué valor queda en `resultado` tras ejecutar V1?

```python
import re

def valido(codigo):
    return re.fullmatch(r"[A-Z0-9]{6}", codigo) is not None

entradas = ["AB1234", "AB123", "AB-234"]
resultado = [valido(c) for c in entradas]
```

- A) [False, True, True].
- B) [True, True, False].
- C) [True, False, True].
- D) [True, False, False].

### 2.12. Pregunta 12

¿Qué comando deshace la preparación de los cambios de `politica.py` sin perderlos en el directorio de trabajo?

- A) git commit --amend
- B) git restore --staged politica.py
- C) git restore politica.py
- D) git clean -f

### 2.13. Pregunta 13

¿Qué comando aplica a la rama actual los cambios del commit individual c3 de otra rama, creando un nuevo commit en el caso descrito?

- A) git cherry-pick c3
- B) git fetch origin
- C) git bisect start
- D) git tag c3

### 2.14. Pregunta 14

¿Qué herramienta de Git permite localizar mediante búsqueda binaria el primer commit que introduce un fallo reproducible en el historial lineal descrito?

- A) git bisect
- B) git stash
- C) git blame
- D) git reflog

### 2.15. Pregunta 15

Según F1, ¿qué componente debe canjear el código de autorización por tokens en este cliente confidencial?

- A) El backend del portal.
- B) El JavaScript de la página de expedientes.
- C) La base de datos de expedientes.
- D) El componente que dibuja el formulario de acceso.

### 2.16. Pregunta 16

El método que consulta un expediente recibe una identidad válida, pero el servicio deniega el acceso al registro. Si el contrato no oculta su existencia, ¿con qué estado debe responder el controlador?

- A) 401.
- B) 409.
- C) 500.
- D) 403.

### 2.17. Pregunta 17

El equipo añade una validación para que las entradas nulas no lleguen a `valido`. ¿Qué expresión Python aplica esa comprobación sin llamar a `valido` cuando `codigo` es `None`?

- A) `codigo is not None or valido(codigo)`
- B) `valido(codigo) and codigo is not None`
- C) `codigo is None and valido(codigo)`
- D) `codigo is not None and valido(codigo)`

### 2.18. Pregunta 18

Según la política P1, ¿se permite desplegar el artefacto con los resultados indicados?

- A) No; existe un hallazgo alto sin excepción aprobada.
- B) No; cualquier hallazgo medio bloquea por definición.
- C) Sí; no hay hallazgos críticos.
- D) Sí; las pruebas unitarias han pasado.

### 2.19. Pregunta 19

¿Qué tipo de prueba es T1, si evalúa la función de validación de forma aislada y sin servidor ni base de datos?

- A) Prueba de sistema.
- B) Prueba de integración con el proveedor de identidad.
- C) Prueba unitaria.
- D) Prueba de aceptación.

### 2.20. Pregunta 20

Tras corregir un defecto que permitía acceso sin el rol exigido, ¿qué estrategia comprueba la corrección y que las operaciones existentes siguen funcionando?

- A) Comprobar solo la compilación.
- B) Eliminar las pruebas previas de autorización.
- C) Realizar únicamente una prueba de rendimiento.
- D) Repetir la prueba del defecto y ejecutar pruebas de regresión de las operaciones afectadas.
