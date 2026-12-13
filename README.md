# Apuntes TAI 2026

Material independiente para preparar el ingreso libre en el Cuerpo de Técnicos Auxiliares de Informática de la Administración del Estado. No es material oficial. Los supuestos están orientados a la opción de Desarrollo.

## Autoría

**Producto colaborativo del grupo TAI AGE**

© 2026 Grupo TAI AGE.

- [Web del grupo TAI AGE](https://sites.google.com/view/preparataiage/inicio)
- [TAI AGE TELEGRAM](https://t.me/+a6PXipLM0B1mNGJk)

### Licencia de uso del material

El material de estudio original (Apuntes, Test, Supuestos prácticos, Resúmenes y Flashcards) se ofrece bajo [Creative Commons Atribución-NoComercial-CompartirIgual 4.0 Internacional (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/). Puedes compartirlo y adaptarlo para fines no comerciales con atribución. Si compartes una adaptación, indica los cambios y distribúyela bajo la misma licencia o una compatible.

La [licencia MIT](LICENSE) se aplica al código de los generadores, no al material de estudio. Los elementos de terceros siguen sujetos a las condiciones de sus titulares.

## Material

| Volumen | Contenido | Archivos |
| --- | --- | --- |
| Apuntes | Temario completo: 34 temas de los cuatro bloques. | [Bloque I](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/) · [Bloque II](apuntes/bloque-02-tecnologia-basica/) · [Bloque III](apuntes/bloque-03-desarrollo-de-sistemas/) · [Bloque IV](apuntes/bloque-04-sistemas-y-comunicaciones/) |
| Resúmenes | 34 fichas visuales de dos páginas por tema. No sustituyen al temario completo. | [Carpeta de resúmenes](apuntes/resumenes/) |
| Test | 34 cuestionarios de 100 preguntas, con cuatro alternativas y una respuesta válida. | [Carpeta de tests](apuntes/tests/) |
| Supuestos prácticos | 15 casos de Desarrollo: 20 preguntas por caso, dos de Tecnología básica aplicadas al ejercicio. Clave de letras sin explicación. | [Carpeta de supuestos](apuntes/practico/) |
| Flashcards | 3.400 tarjetas de memorización: 100 por tema, con una página blanca de pregunta y otra verde de respuesta. | [Carpeta de flashcards](apuntes/flashcards/) |

El [programa oficial](skills/contenido.md) es la referencia de los 34 temas (9 + 6 + 9 + 10). Los apuntes desarrollan el programa; las fichas sintetizan sus conceptos, las flashcards permiten memorizarlos mediante recuperación activa y los tests y supuestos permiten comprobar su comprensión. Los casos prácticos se centran en Desarrollo, no en la opción de Sistemas.

## Descargar los cinco PDF

- [Descargar Apuntes](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Apuntes-TAI-2026.pdf)
- [Descargar Resúmenes](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Resumenes-TAI-2026.pdf)
- [Descargar Test](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Test-TAI-2026.pdf)
- [Descargar Supuestos prácticos](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Supuestos-practicos-TAI-2026.pdf)
- [Descargar Flashcards](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest/download/Flashcards-TAI-2026.pdf)

Los enlaces apuntan a la [última versión publicada](https://github.com/ismailhaddouche/TAI_OEP_2026/releases/latest) y funcionan sin iniciar sesión.

## Generar los PDF

GitHub Actions valida las fuentes y genera los PDF con cada push a `main` del repositorio original. La versión anterior sigue disponible hasta que se publican juntos los cinco PDF nuevos. La [guía de exportación](skills/editar-y-exportar.md#en-github) explica cómo ejecutar el workflow manualmente.

En local, desde la raíz y con las dependencias de la [guía de edición y exportación](skills/editar-y-exportar.md) instaladas:

```bash
python -m scripts.pdf
```

El [lanzador](scripts/pdf/todos.py) invoca los cinco generadores independientes. Los PDF salen en `dist/`. Usa `--directorio-salida ruta` para cambiar la carpeta o `--sin-nota-portada` para omitir el subtítulo. Los cinco volúmenes tienen numeración propia. Resúmenes no tiene índice. Flashcards contiene una portada y 6.800 páginas de tarjetas (6.801 páginas en total), con marcadores por bloque y tema para navegar en el visor PDF. Avanza una página para revelar cada respuesta y otra para continuar con la siguiente pregunta.

## Validar las fuentes sin generar PDF

Desde la raíz, con Python 3.12 y sin instalar las dependencias de exportación:

```bash
python -m scripts.pdf.validar_fuentes
```

Comprueba el inventario, las cabeceras de los apuntes y las estructuras de los tests, fichas, flashcards y supuestos con sus claves. No certifica la exactitud de las respuestas ni la maquetación. Para validar solo el banco de tests, usa `python -m scripts.pdf.validar_tests`; para los mazos de tarjetas, `python -m scripts.pdf.validar_flashcards`.

## Adaptar el proyecto

Consulta la [guía de edición y exportación](skills/editar-y-exportar.md) para trabajar desde un fork autorizado, cambiar el diseño y generar cada PDF por separado. La [norma editorial](skills/estilo.md) rige la edición. La posibilidad de hacer un fork no modifica las condiciones de uso del material de estudio.

El diseño usa la [hoja común](recursos/estilo.css) y los [recursos gráficos editables](recursos/), incluidos el [paquete de iconos](recursos/iconos/tai.json) y el [ejemplo Mermaid](recursos/ejemplos/raid-1.mmd).

## Material por tema

En cada fila están los apuntes, las preguntas, su solucionario, la ficha de repaso y las 100 flashcards del tema. Como puntuación de entrenamiento, resta un tercio por cada error; las respuestas en blanco no penalizan.

### Bloque I. Organización del Estado y Administración electrónica

| Tema | Apuntes | Test | Solucionario | Resumen | Flashcards |
| --- | --- | --- | --- | --- | --- |
| I.1. La Constitución Española de 1978. Derechos y deberes fundamentales. Su garantía y suspensión. La Corona: funciones constitucionales del Rey. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-01.md) | [Preguntas](apuntes/tests/bloque-01-tema-01.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-01.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-01.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-01.json) |
| I.2. Las Cortes Generales: atribuciones del Congreso de los Diputados y del Senado. El Tribunal Constitucional: composición y atribuciones. El Defensor del Pueblo. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-02.md) | [Preguntas](apuntes/tests/bloque-01-tema-02.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-02.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-02.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-02.json) |
| I.3. El Gobierno: composición, nombramiento y cese. Las funciones del Gobierno. Relaciones entre el Gobierno y las Cortes Generales. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-03.md) | [Preguntas](apuntes/tests/bloque-01-tema-03.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-03.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-03.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-03.json) |
| I.4. El texto refundido del Estatuto Básico del Empleado Público y demás normativa de aplicación: derechos y deberes, formas de provisión de puestos, promoción interna y carrera profesional; situaciones administrativas, incompatibilidades y régimen sancionador. La Ley 19/2013, de 9 de diciembre, de transparencia, acceso a la información pública y buen gobierno. La Agenda 2030 y los Objetivos de Desarrollo Sostenible. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-04.md) | [Preguntas](apuntes/tests/bloque-01-tema-04.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-04.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-04.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-04.json) |
| I.5. Políticas de igualdad y contra la violencia de género. Políticas de igualdad de trato y no discriminación de las personas LGTBI. Discapacidad y dependencia: régimen jurídico. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-05.md) | [Preguntas](apuntes/tests/bloque-01-tema-05.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-05.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-05.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-05.json) |
| I.6. La sociedad de la información. Identidad y firma electrónica: régimen jurídico. El DNI electrónico. La Agenda Digital para España. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-06.md) | [Preguntas](apuntes/tests/bloque-01-tema-06.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-06.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-06.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-06.json) |
| I.7. La protección de datos personales y su régimen jurídico: principios, derechos y obligaciones. Derechos digitales. Reglamento europeo de inteligencia artificial y su adaptación al ordenamiento jurídico español. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-07.md) | [Preguntas](apuntes/tests/bloque-01-tema-07.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-07.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-07.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-07.json) |
| I.8. Acceso electrónico de los ciudadanos a los servicios públicos y normativa de desarrollo. La gestión electrónica de los procedimientos administrativos: registros, notificaciones y uso de medios electrónicos. Esquema Nacional de Seguridad y de Interoperabilidad. Guías CCN-STIC 800. Normas técnicas de Interoperabilidad. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-08.md) | [Preguntas](apuntes/tests/bloque-01-tema-08.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-08.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-08.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-08.json) |
| I.9. Instrumentos para el acceso electrónico a las Administraciones públicas: sedes electrónicas, canales y puntos de acceso, identificación y autenticación. Infraestructuras y servicios comunes en materia de administración electrónica. | [Apuntes](apuntes/bloque-01-organizacion-del-estado-y-administracion-electronica/tema-09.md) | [Preguntas](apuntes/tests/bloque-01-tema-09.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-01-tema-09.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-01/tema-09.json) | [Flashcards](apuntes/flashcards/bloque-01-tema-09.json) |

### Bloque II. Tecnología básica

| Tema | Apuntes | Test | Solucionario | Resumen | Flashcards |
| --- | --- | --- | --- | --- | --- |
| II.1. Informática básica. Representación y comunicación de la información: elementos constitutivos de un sistema de información. Características y funciones. Arquitectura de ordenadores. Componentes internos de los equipos microinformáticos. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-01.md) | [Preguntas](apuntes/tests/bloque-02-tema-01.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-02-tema-01.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-02/tema-01.json) | [Flashcards](apuntes/flashcards/bloque-02-tema-01.json) |
| II.2. Periféricos: conectividad y administración. Elementos de impresión. Elementos de almacenamiento. Elementos de visualización y digitalización. Elementos de videoconferencia. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-02.md) | [Preguntas](apuntes/tests/bloque-02-tema-02.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-02-tema-02.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-02/tema-02.json) | [Flashcards](apuntes/flashcards/bloque-02-tema-02.json) |
| II.3. Tipos abstractos y estructuras de datos. Organizaciones de ficheros. Algoritmos. Formatos de información y ficheros. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-03.md) | [Preguntas](apuntes/tests/bloque-02-tema-03.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-02-tema-03.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-02/tema-03.json) | [Flashcards](apuntes/flashcards/bloque-02-tema-03.json) |
| II.4. Sistemas operativos. Características y elementos constitutivos. Sistemas Windows. Sistemas Unix y Linux. Sistemas operativos para dispositivos móviles. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-04.md) | [Preguntas](apuntes/tests/bloque-02-tema-04.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-02-tema-04.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-02/tema-04.json) | [Flashcards](apuntes/flashcards/bloque-02-tema-04.json) |
| II.5. Sistemas de gestión de bases de datos relacionales, orientados a objetos y NoSQL: características y componentes. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-05.md) | [Preguntas](apuntes/tests/bloque-02-tema-05.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-02-tema-05.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-02/tema-05.json) | [Flashcards](apuntes/flashcards/bloque-02-tema-05.json) |
| II.6. Fundamentos de inteligencia artificial, tecnologías asociadas y áreas de aplicación. Uso responsable y riesgos. Inteligencia de negocio y cuadros de mando. OLTP y OLAP. | [Apuntes](apuntes/bloque-02-tecnologia-basica/tema-06.md) | [Preguntas](apuntes/tests/bloque-02-tema-06.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-02-tema-06.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-02/tema-06.json) | [Flashcards](apuntes/flashcards/bloque-02-tema-06.json) |

### Bloque III. Desarrollo de sistemas

| Tema | Apuntes | Test | Solucionario | Resumen | Flashcards |
| --- | --- | --- | --- | --- | --- |
| III.1. Modelado de datos, metodologías y reglas. Entidades, atributos y relaciones. Diseño de bases de datos. Diseño lógico y físico. El modelo lógico relacional. Normalización. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-01.md) | [Preguntas](apuntes/tests/bloque-03-tema-01.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-01.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-01.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-01.json) |
| III.2. Lenguajes de programación. Representación de tipos de datos. Operadores. Instrucciones condicionales. Bucles y recursividad. Procedimientos, funciones y parámetros. Vectores y registros. Estructura de un programa. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-02.md) | [Preguntas](apuntes/tests/bloque-03-tema-02.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-02.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-02.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-02.json) |
| III.3. Lenguajes de interrogación de bases de datos. Estándar ANSI SQL. Procedimientos almacenados. Eventos y disparadores. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-03.md) | [Preguntas](apuntes/tests/bloque-03-tema-03.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-03.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-03.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-03.json) |
| III.4. Diseño y programación orientada a objetos. Elementos y componentes software: objetos, clases, herencia, métodos, sobrecarga. Ventajas e inconvenientes. Patrones de diseño y lenguaje de modelado unificado (UML). | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-04.md) | [Preguntas](apuntes/tests/bloque-03-tema-04.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-04.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-04.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-04.json) |
| III.5. Arquitectura Java EE/Jakarta EE y plataforma.NET: componentes, persistencia y seguridad. Características, elementos, lenguajes y funciones en ambos entornos. Desarrollo de interfaces. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-05.md) | [Preguntas](apuntes/tests/bloque-03-tema-05.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-05.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-05.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-05.json) |
| III.6. Arquitectura de sistemas cliente/servidor y multicapas: componentes y operación. Arquitecturas de servicios web y protocolos asociados. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-06.md) | [Preguntas](apuntes/tests/bloque-03-tema-06.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-06.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-06.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-06.json) |
| III.7. Aplicaciones web. Desarrollo web front-end y en servidor, multiplataforma y multidispositivo. Lenguajes: HTML, XML y sus derivaciones. Navegadores y lenguajes de programación web. Lenguajes de script. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-07.md) | [Preguntas](apuntes/tests/bloque-03-tema-07.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-07.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-07.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-07.json) |
| III.8. Accesibilidad, diseño universal y usabilidad. Acceso y usabilidad de las tecnologías, productos y servicios relacionados con la sociedad de la información. Confidencialidad y disponibilidad de la información en puestos de usuario final. Conceptos de seguridad en el desarrollo de los sistemas. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-08.md) | [Preguntas](apuntes/tests/bloque-03-tema-08.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-08.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-08.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-08.json) |
| III.9. Repositorios: estructura y actualización. Generación de código y documentación. Metodologías de desarrollo de aplicaciones: enfoques clásicos y ágiles. Modelos de integración continua: herramientas y aplicaciones. Pruebas. Programas para control de versiones. Plataformas de desarrollo colaborativo de software. | [Apuntes](apuntes/bloque-03-desarrollo-de-sistemas/tema-09.md) | [Preguntas](apuntes/tests/bloque-03-tema-09.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-03-tema-09.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-03/tema-09.json) | [Flashcards](apuntes/flashcards/bloque-03-tema-09.json) |

### Bloque IV. Sistemas y comunicaciones

| Tema | Apuntes | Test | Solucionario | Resumen | Flashcards |
| --- | --- | --- | --- | --- | --- |
| IV.1. Administración del sistema operativo y software de base. Actualización, mantenimiento y reparación del sistema operativo. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-01.md) | [Preguntas](apuntes/tests/bloque-04-tema-01.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-01.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-01.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-01.json) |
| IV.2. Administración de bases de datos. Sistemas de almacenamiento y su virtualización. Políticas, sistemas y procedimientos de backup y su recuperación. Backup de sistemas físicos y virtuales. Virtualización de sistemas y virtualización de puestos de usuario. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-02.md) | [Preguntas](apuntes/tests/bloque-04-tema-02.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-02.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-02.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-02.json) |
| IV.3. Administración de servidores de correo electrónico y sus protocolos. Administración de contenedores y microservicios. Cloud Computing. IaaS, PaaS, SaaS. Nubes privadas, públicas e híbridas. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-03.md) | [Preguntas](apuntes/tests/bloque-04-tema-03.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-03.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-03.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-03.json) |
| IV.4. Administración de redes de área local. Gestión de usuarios. Gestión de dispositivos. Monitorización y control de tráfico. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-04.md) | [Preguntas](apuntes/tests/bloque-04-tema-04.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-04.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-04.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-04.json) |
| IV.5. Conceptos de seguridad de los sistemas de información. Seguridad física. Seguridad lógica. Amenazas y vulnerabilidades. Técnicas criptográficas y protocolos seguros. Mecanismos de firma digital. Infraestructura física de un CPD: acondicionamiento y equipamiento. Sistemas de gestión de incidencias. Control remoto de puestos de usuario. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-05.md) | [Preguntas](apuntes/tests/bloque-04-tema-05.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-05.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-05.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-05.json) |
| IV.6. Comunicaciones. Medios de transmisión. Modos de comunicación. Equipos terminales y equipos de interconexión y conmutación. Redes de comunicaciones. Redes de conmutación y redes de difusión. Comunicaciones móviles e inalámbricas. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-06.md) | [Preguntas](apuntes/tests/bloque-04-tema-06.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-06.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-06.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-06.json) |
| IV.7. El modelo TCP/IP y el modelo de referencia de interconexión de sistemas abiertos (OSI) de ISO. Protocolos TCP/IP. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-07.md) | [Preguntas](apuntes/tests/bloque-04-tema-07.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-07.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-07.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-07.json) |
| IV.8. Internet: arquitectura de red. Origen, evolución y estado actual. Principales servicios. Protocolos HTTP, HTTPS y SSL/TLS. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-08.md) | [Preguntas](apuntes/tests/bloque-04-tema-08.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-08.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-08.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-08.json) |
| IV.9. Seguridad y protección en redes de comunicaciones. Seguridad perimetral. Acceso remoto seguro a redes. Redes privadas virtuales (VPN). Seguridad en el puesto del usuario. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-09.md) | [Preguntas](apuntes/tests/bloque-04-tema-09.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-09.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-09.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-09.json) |
| IV.10. Redes locales. Tipología. Técnicas de transmisión. Métodos de acceso. Dispositivos de interconexión. | [Apuntes](apuntes/bloque-04-sistemas-y-comunicaciones/tema-10.md) | [Preguntas](apuntes/tests/bloque-04-tema-10.md#1-cuestionario) | [Respuestas](apuntes/tests/bloque-04-tema-10.md#2-solucionario) | [Ficha](apuntes/resumenes/bloque-04/tema-10.json) | [Flashcards](apuntes/flashcards/bloque-04-tema-10.json) |

## Supuestos prácticos de Desarrollo

| Enunciado | Solucionario |
| --- | --- |
| [1. Desarrollo de una aplicación para gestionar pedidos y existencias de material](apuntes/practico/supuesto-01-enunciado.md) | [Respuestas](apuntes/practico/supuesto-01-solucion.md) |
| [2. Desarrollo de una aplicación para gestionar préstamos de equipamiento](apuntes/practico/supuesto-02-enunciado.md) | [Respuestas](apuntes/practico/supuesto-02-solucion.md) |
| [3. Desarrollo de una aplicación para tramitar solicitudes de ayuda](apuntes/practico/supuesto-03-enunciado.md) | [Respuestas](apuntes/practico/supuesto-03-solucion.md) |
| [4. Desarrollo de una aplicación para asistir en la consulta de documentación mediante inteligencia artificial](apuntes/practico/supuesto-04-enunciado.md) | [Respuestas](apuntes/practico/supuesto-04-solucion.md) |
| [5. Desarrollo de una aplicación para importar y validar registros de inventario](apuntes/practico/supuesto-05-enunciado.md) | [Respuestas](apuntes/practico/supuesto-05-solucion.md) |
| [6. Desarrollo de una aplicación para tramitar solicitudes electrónicas y emitir justificantes](apuntes/practico/supuesto-06-enunciado.md) | [Respuestas](apuntes/practico/supuesto-06-solucion.md) |
| [7. Desarrollo de una aplicación para gestionar incidencias y notificar su resolución](apuntes/practico/supuesto-07-enunciado.md) | [Respuestas](apuntes/practico/supuesto-07-solucion.md) |
| [8. Desarrollo de una aplicación para asignar y revisar expedientes](apuntes/practico/supuesto-08-enunciado.md) | [Respuestas](apuntes/practico/supuesto-08-solucion.md) |
| [9. Desarrollo de una aplicación para controlar el acceso a expedientes electrónicos](apuntes/practico/supuesto-09-enunciado.md) | [Respuestas](apuntes/practico/supuesto-09-solucion.md) |
| [10. Desarrollo de una aplicación para gestionar cursos e inscripciones del personal](apuntes/practico/supuesto-10-enunciado.md) | [Respuestas](apuntes/practico/supuesto-10-solucion.md) |
| [11. Desarrollo de una aplicación para tramitar expedientes y vincular documentos](apuntes/practico/supuesto-11-enunciado.md) | [Respuestas](apuntes/practico/supuesto-11-solucion.md) |
| [12. Desarrollo de una aplicación para gestionar documentos y controlar sus versiones](apuntes/practico/supuesto-12-enunciado.md) | [Respuestas](apuntes/practico/supuesto-12-solucion.md) |
| [13. Desarrollo de una aplicación para reservar citas de atención al ciudadano](apuntes/practico/supuesto-13-enunciado.md) | [Respuestas](apuntes/practico/supuesto-13-solucion.md) |
| [14. Desarrollo de una aplicación para clasificar y localizar solicitudes pendientes](apuntes/practico/supuesto-14-enunciado.md) | [Respuestas](apuntes/practico/supuesto-14-solucion.md) |
| [15. Desarrollo de una aplicación para registrar y aprobar solicitudes internas de material](apuntes/practico/supuesto-15-enunciado.md) | [Respuestas](apuntes/practico/supuesto-15-solucion.md) |
