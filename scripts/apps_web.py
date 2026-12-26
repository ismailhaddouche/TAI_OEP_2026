"""Preparar el sitio estático a partir de las fuentes de estudio del repositorio."""
import argparse
import json
import re
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from .configuracion import origen_github
from .pdf.programa import PRACTICE_COUNT
from .pdf.estilo import COLORES_BLOQUES
from .validar_examenes import leer_examenes
from .pdf.validar_flashcards import leer_mazos
from .pdf.validar_fuentes import validar_supuesto
from .pdf.validar_tests import ENLACE, ROOT, inventario, leer_cuestionario, validar_anexo, validar_origenes_inap

REPOSITORIO, REFERENCIA = origen_github()  # Valores por defecto; los argumentos CLI prevalecen.
SALIDA = ROOT / "dist" / "apps"
PRACTICO = ROOT / "apuntes" / "practico"
MARCADOR_EXAMEN = "    <!-- examen -->\n"


def publicar_enlaces(texto, fuente, repositorio, referencia):
    """Apuntar las citas locales al archivo original, con su fragmento."""
    def reemplazar(enlace):
        destino = urlsplit(enlace[2] or enlace[3])
        if destino.scheme or destino.netloc:
            return enlace[0]
        archivo = fuente.parent / unquote(destino.path) if destino.path else fuente
        ruta = archivo.resolve().relative_to(ROOT).as_posix()
        fragmento = "#" + quote(unquote(destino.fragment)) if destino.fragment else ""
        return f"[{enlace[1]}]({repositorio}/blob/{quote(referencia, safe='')}/{quote(ruta)}{fragmento})"

    return ENLACE.sub(reemplazar, texto)


def serializar_preguntas(preguntas, claves, explicaciones, anexo, repositorio, referencia):
    """Preparar el mismo formato de pregunta para tests y supuestos."""
    return [
        {
            "id": numero,
            "prompt": "\n".join(lineas).strip(),
            "options": opciones,
            "correct": "ABCD".index(claves[numero]),
            "explanation": publicar_enlaces(explicaciones[numero], anexo, repositorio, referencia),
        }
        for numero, lineas, opciones in preguntas
    ]


def leer_tests(repositorio, referencia):
    temas = []
    enunciados = {}
    origenes = {}
    archivos = {}
    for ruta, identidad in inventario():
        _, preguntas, claves = leer_cuestionario(
            ruta.name, ruta.read_text(encoding="utf-8"), identidad=identidad,
            enunciados_banco=enunciados,
        )
        anexo = ruta.parent / "explicaciones" / ruta.name
        explicaciones = validar_anexo(anexo, claves)
        validar_origenes_inap(anexo, preguntas, claves, explicaciones, origenes, archivos)
        tema, titulo = identidad[0].removeprefix("# Test ").split(". ", 1)
        temas.append({
            "id": tema,
            "title": titulo,
            "questions": serializar_preguntas(preguntas, claves, explicaciones, anexo, repositorio, referencia),
        })
    return temas


def leer_supuestos(repositorio, referencia):
    casos = []
    for numero in range(1, PRACTICE_COUNT + 1):
        nombre = f"supuesto-{numero:02d}"
        fuente = (PRACTICO / f"{nombre}-enunciado.md").read_text(encoding="utf-8")
        solucion = (PRACTICO / f"{nombre}-solucion.md").read_text(encoding="utf-8")
        anexo = PRACTICO / "explicaciones" / f"{nombre}.md"
        enunciado, preguntas, claves, explicaciones = validar_supuesto(fuente, solucion, numero, anexo=anexo)
        numeradas = [(orden, lineas, opciones) for orden, (lineas, opciones) in enumerate(preguntas, 1)]
        # El bloque de cada pregunta se deduce de sus referencias a los
        # apuntes. Si cita varios bloques, la interfaz conserva la base neutra.
        serializadas = serializar_preguntas(numeradas, claves, explicaciones, anexo, repositorio, referencia)
        for pregunta in serializadas:
            bloques = set(re.findall(r"\[Bloque (IV|III|II|I), tema ", pregunta["explanation"]))
            pregunta["block"] = next(iter(bloques)) if len(bloques) == 1 else None
        casos.append({
            "id": numero,
            "title": fuente.splitlines()[0].removeprefix(f"# Supuesto {numero}. "),
            "statement": enunciado,
            "questions": serializadas,
        })
    return casos


def guardar_json(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def generar_colores_bloques(ruta):
    """Generar la paleta CSS desde los mismos valores que los ribetes PDF."""
    reglas = ["/* Generado desde scripts/pdf/estilo/__init__.py. */"]
    for bloque, color in COLORES_BLOQUES.items():
        canales = [int(color[i:i+2], 16) for i in (1, 3, 5)]
        suave = "#" + "".join(f"{round(c * .09 + 255 * .91):02X}" for c in canales)
        reglas.append(f'[data-block="{bloque}"] {{ --block-color: {color}; --block-tint: {suave}; }}')
    ruta.write_text("\n".join(reglas) + "\n", encoding="utf-8")


def construir_examenes(examenes):
    """Publicar el archivo oficial sin alterar sus preguntas, claves ni recursos."""
    salida = SALIDA / "examenes"
    # Reconstruir completamente para que no queden capturas o exámenes eliminados.
    if salida.exists():
        shutil.rmtree(salida)
    shutil.copytree(ROOT / "apuntes" / "examenes" / "app", salida)
    guardar_json(salida / "data.json", examenes)
    shutil.copytree(ROOT / "recursos" / "examenes", salida / "recursos" / "examenes")


def publicar_enlace_repositorio(salida, repositorio):
    """Resolver en las seis cabeceras la URL del repositorio que se publica."""
    url = repositorio.rstrip("/")
    destino = urlsplit(url)
    if destino.scheme not in ("http", "https") or not destino.netloc:
        raise ValueError("URL del repositorio incorrecta")
    marca = 'href="__TAI_REPOSITORIO__"'
    for app in ("", "apuntes", "tests", "practico", "flashcards", "examenes"):
        pagina = salida / app / "index.html"
        html = pagina.read_text(encoding="utf-8")
        if html.count(marca) != 1:
            raise ValueError(f"{pagina}: falta el enlace al repositorio o está repetido")
        pagina.write_text(html.replace(marca, f'href="{escape(url, quote=True)}"'), encoding="utf-8")


def construir(repositorio, referencia, chromium=None):
    from .apps_apuntes import construir_apuntes
    tests = leer_tests(repositorio, referencia)
    mazos = leer_mazos()
    supuestos = leer_supuestos(repositorio, referencia)
    examenes = leer_examenes(ROOT)
    SALIDA.mkdir(parents=True, exist_ok=True)
    recursos = ROOT / "recursos" / "apps"
    examen = (recursos / "examen.html").read_text(encoding="utf-8")
    shutil.copyfile(recursos / "index.html", SALIDA / "index.html")
    shutil.copytree(recursos / "assets", SALIDA / "assets", dirs_exist_ok=True)
    generar_colores_bloques(SALIDA / "assets" / "bloques.css")
    for nombre, datos in (("tests", tests), ("practico", supuestos), ("flashcards", mazos)):
        salida = SALIDA / nombre
        shutil.copytree(ROOT / "apuntes" / nombre / "app", salida, dirs_exist_ok=True)
        if nombre in ("tests", "practico"):
            pagina = salida / "index.html"
            html = pagina.read_text(encoding="utf-8")
            if html.count(MARCADOR_EXAMEN) != 1:
                raise ValueError(f"{pagina}: falta el marcador del examen o está repetido")
            pagina.write_text(html.replace(MARCADOR_EXAMEN, examen), encoding="utf-8")
        guardar_json(salida / "data.json", datos)
    shutil.copytree(PRACTICO / "diagramas", SALIDA / "practico" / "diagramas", dirs_exist_ok=True)
    construir_apuntes(SALIDA / "apuntes", repositorio, referencia, chromium)
    construir_examenes(examenes)
    publicar_enlace_repositorio(SALIDA, repositorio)
    (SALIDA / ".nojekyll").touch()
    print(f"Apps listas en {SALIDA}")
    print(f"{sum(len(tema['questions']) for tema in tests)} preguntas y "
          f"{sum(len(mazo['flashcards']) for mazo in mazos)} flashcards.")
    print(f"{len(supuestos)} supuestos y {sum(len(caso['questions']) for caso in supuestos)} preguntas prácticas.")
    print(f"{len(examenes)} exámenes oficiales completos.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repositorio", default=REPOSITORIO, help="URL del repositorio de las fuentes")
    parser.add_argument("--referencia", default=REFERENCIA, help="Rama o commit de los enlaces a los apuntes")
    parser.add_argument("--chromium", help="Ruta opcional al ejecutable de Chromium")
    args = parser.parse_args()
    construir(args.repositorio.rstrip("/"), args.referencia, args.chromium)
