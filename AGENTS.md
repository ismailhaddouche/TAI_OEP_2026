# AGENTS.md — Instrucciones obligatorias del proyecto TAI 2026

## 1. Propósito y alcance

Este repositorio contiene apuntes, tests, supuestos prácticos y fichas visuales para la preparación de las oposiciones al Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado. Estas instrucciones se aplican a agentes, colaboradores y automatizaciones que creen, revisen o mantengan contenido del repositorio.

## 2. Fuentes de autoridad

| Archivo | Función |
| --- | --- |
| [skills/contenido.md](skills/contenido.md) | Programa oficial de referencia: bloques, numeración y títulos. Archivo protegido e inmutable. |
| [skills/estilo.md](skills/estilo.md) | Norma editorial obligatoria: estructura, redacción, Markdown, tipografía, espaciado, sangrías, tablas, diagramas, código fuente, lenguajes, formatos técnicos, fórmulas, fuentes y control de calidad. |
| [skills/editar-y-exportar.md](skills/editar-y-exportar.md) | Estructura técnica, comandos, exportación desde un fork y GitHub Actions. |

Antes de crear, ampliar, corregir o revisar material de `apuntes/`, es obligatorio **leer íntegramente y aplicar `skills/estilo.md`**, incluido su apartado 21 si se trata de tests, supuestos o resúmenes. Consultar `skills/contenido.md` en modo de solo lectura. Para exportar o reorganizar los generadores, seguir `skills/editar-y-exportar.md`.

`skills/estilo.md` es la única fuente de criterios editoriales del proyecto. No debe sustituirse por convenciones genéricas, preferencias del agente, formatos de otros proyectos o configuraciones particulares de un tema. Si se solicita expresamente una modificación general del estilo, actualizar la guía y aplicarla de forma coherente; no introducir excepciones silenciosas. En caso de conflicto entre una convención histórica y la guía vigente, aplicar la guía vigente, sin alterar hechos ni el programa oficial.

## 3. Protección del programa oficial

`skills/contenido.md` es **INMUTABLE**. Está prohibido editar, sobrescribir, regenerar, renombrar, mover, eliminar o reordenar el archivo, incluso para corregir erratas o normalizar formatos. Su contenido únicamente se consulta para determinar qué materia desarrollar y cómo identificar cada tema.

Si se solicita un cambio incompatible con esta protección, detener esa operación y explicar la limitación. Las ampliaciones y correcciones académicas se realizan en los apuntes correspondientes, nunca en el programa canónico. Esta protección es una instrucción obligatoria del proyecto, no una regla de permisos técnicos de GitHub.

## 4. Procedimiento obligatorio de trabajo

1. **Consultar:** leer `skills/estilo.md`, comprobar el título y número en `skills/contenido.md` y revisar el archivo objetivo y los temas relacionados cuando existan.
2. **Preparar:** delimitar el alcance del cambio; priorizar la exactitud jurídica y técnica. Contrastar hechos, normas, versiones y referencias con fuentes oficiales cuando proceda. No inventar datos ni atribuir carácter oficial a materiales no verificados.
3. **Redactar y maquetar:** cumplir todas las convenciones de la guía vigente. Mantener una publicación coherente: un archivo por tema, jerarquía, estilo académico, espaciados, sangrías, énfasis, tablas y diagramas. Utilizar exactamente la configuración común de Mermaid cuando corresponda y aplicar las reglas específicas del apartado 8 de la guía para cada tipo de diagrama. Aplicar el apartado 7.6 para integrar iconos e imágenes técnicas dentro de los nodos Mermaid, reutilizar los recursos locales y preservar la compatibilidad del visor; no sustituir un diagrama Mermaid por una infografía estática. Respetar las notaciones de flujo, UML, ER/EER, sistemas, redes, direccionamiento IP y seguridad; utilizar formatos editables alternativos si Mermaid no reproduce los símbolos requeridos.
4. **Integrar materiales:** los documentos aportados por el usuario sirven para completar y contrastar contenido, no forman parte de la bibliografía. Mantener el apartado final de fuentes normativas y oficiales solo en los apuntes completos. No añadir apartados de fuentes a tests, supuestos ni fichas. Para la regulación vigente, usar la norma actual o retirar la referencia derogada sin sustitución; no añadir notas editoriales sobre el cambio. Está absolutamente prohibido incluir fechas editoriales de creación, elaboración, modificación, actualización, revisión, verificación, edición o consulta en cualquier parte de los apuntes, incluidos cabeceras, pies, metadatos y comentarios. Se conservan las fechas que pertenecen a la materia académica.
5. **Validar:** ejecutar el control de calidad del apartado final de `skills/estilo.md`. Revisar títulos, numeración, duplicidades, enlaces, fuentes, sintaxis y estructura visual. Comprobar especialmente las listas dentro de los nodos, los espacios inseparables, las continuaciones, las conexiones y la semántica de cada notación. Verificar los cálculos y la coherencia de direcciones, prefijos y subredes cuando proceda. En los bloques técnicos es obligatorio aplicar también el control específico de código, lenguajes, formatos, modelos, comandos, protocolos, magnitudes y ejemplos del apartado 19 de la guía; no sustituirlo por una comprobación genérica.
6. **Guardar y verificar:** limitar los cambios a los archivos autorizados, conservar el trabajo previo, comprobar el resultado guardado y comunicar los cambios y cualquier limitación. No afirmar que se ha comprobado el renderizado o la maquetación A4 si únicamente se ha inspeccionado el código.

La validación no es opcional. Si algún requisito no puede comprobarse por una limitación técnica, identificarlo explícitamente al informar al usuario. No presentar un resultado parcial como una comprobación completa.

## 5. Estructura del repositorio

- `README.md`: único README del repositorio. Contiene autoría, nota y recomendación del autor, mapa del material y acceso a los PDF. No crear README en subdirectorios.
- `apuntes/bloque-*/`: temas completos; `apuntes/tests/`: cuestionarios por tema; `apuntes/practico/`: supuestos de Desarrollo y claves; `apuntes/resumenes/`: 34 fichas JSON de dos páginas A4 por tema.
- `skills/`: programa protegido, norma editorial y guía de edición y exportación.
- `recursos/`: hoja CSS, recursos visuales y ejemplos editables.
- `scripts/pdf/`: un generador independiente por volumen (`apuntes.py`, `resumenes.py`, `supuestos.py` y `tests.py`); `todos.py` los invoca sin mezclar su lógica. El motor y el estilo compartidos permanecen separados.
- `requirements.txt`: dependencias de Python de los cuatro generadores. `dist/`: salida local de los PDF, no versionada.

Para exportar todo, usar `python -m scripts.pdf`. GitHub Actions ejecuta un único workflow que genera los cuatro PDF y publica cuatro artefactos independientes. Si cambia un generador, el motor o la maquetación, comprobar el resultado por el comando documentado. Los cambios exclusivamente documentales no requieren regenerar los PDF.

Conservar enlaces y estructura. No alterar otros materiales ni reorganizar rutas fuera del alcance autorizado.

## 6. Mantenimiento de las instrucciones

Los agentes deben seguir la versión vigente de `skills/estilo.md` en cada intervención, no una copia desactualizada ni una selección parcial de sus reglas. La guía puede modificarse por indicación expresa del usuario; cualquier modificación editorial debe preservar la coherencia del conjunto y la protección de `skills/contenido.md`.

No incorporar instrucciones editoriales alternativas a este archivo: las normas concretas de estilo pertenecen a `skills/estilo.md`.
