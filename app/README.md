# App de autoevaluación TAI

App web estática (HTML + CSS + JS vanilla, sin frameworks ni paso de build) para
practicar los tests de la oposición en `apuntes/tests/*.md`.

No modifica ni mueve los archivos fuente de `apuntes/`; solo los lee para generar
los datos de la app.

## Estructura

- `build_data.py`: parser que lee `apuntes/tests/bloque-NN-tema-NN.md` y genera
  `data/preguntas.json` (preguntas, opciones y respuesta correcta).
- `data/preguntas.json`: datos generados (versionado para no requerir Python en
  tiempo de uso de la app).
- `index.html`, `app.js`, `styles.css`: interfaz de usuario.

## Regenerar los datos

Si editas algún test en `apuntes/tests/`, regenera el JSON con:

```powershell
py app/build_data.py
```

(en Linux/macOS: `python3 app/build_data.py`). El script valida que cada tema
tenga exactamente 100 preguntas y que todas tengan respuesta en el solucionario.

## Uso local

Es una app estática: sirve la carpeta `app/` con cualquier servidor HTTP simple,
por ejemplo:

```powershell
cd app
py -m http.server 8000
```

y abre `http://localhost:8000/` en el navegador. No puede abrirse con `file://`
directamente porque usa `fetch` para cargar `data/preguntas.json`.

## Funcionamiento

1. Elige un bloque (o todos) y los temas que quieras practicar.
2. Elige el número de preguntas del test.
3. Responde cada pregunta; puedes navegar entre preguntas antes de finalizar.
4. Al terminar (o pulsar "Terminar ahora"), se muestra la puntuación con el
   criterio del examen oficial: acierto +1, error -1/3, en blanco 0; y un
   repaso de las preguntas falladas o en blanco con la respuesta correcta.
