"""Preparar el sitio estático a partir de las fuentes de estudio del repositorio."""
import argparse
import json
import shutil
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from .pdf.programa import PRACTICE_COUNT
from .pdf.validar_flashcards import leer_mazos
from .pdf.validar_fuentes import validar_supuesto
from .pdf.validar_tests import ENLACE, ROOT, inventario, leer_cuestionario, validar_anexo

REPOSITORIO = "https://github.com/ismailhaddouche/TAI_OEP_2026"
SALIDA = ROOT / "dist" / "apps"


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


def leer_tests(repositorio, referencia):
    temas = []
    enunciados = {}
    for ruta, identidad in inventario():
        _, grupos, claves = leer_cuestionario(
            ruta.name, ruta.read_text(encoding="utf-8"), identidad=identidad,
            enunciados_banco=enunciados,
        )
        anexo = ruta.parent / "explicaciones" / ruta.name
        explicaciones = validar_anexo(anexo, claves)
        tema, titulo = identidad[0].removeprefix("# Test ").split(". ", 1)
        temas.append({
            "id": tema,
            "title": titulo,
            "questions": [
                {
                    "id": numero,
                    "prompt": "\n".join(lineas),
                    "options": opciones,
                    "correct": "ABCD".index(claves[numero]),
                    "explanation": publicar_enlaces(explicaciones[numero], anexo, repositorio, referencia),
                }
                for numero, lineas, opciones in grupos
            ],
        })
    return temas


def leer_supuestos(carpeta, repositorio, referencia):
    casos = []
    for numero in range(1, PRACTICE_COUNT + 1):
        nombre = f"supuesto-{numero:02d}"
        fuente = (carpeta / f"{nombre}-enunciado.md").read_text(encoding="utf-8")
        solucion = (carpeta / f"{nombre}-solucion.md").read_text(encoding="utf-8")
        anexo = carpeta / "explicaciones" / f"{nombre}.md"
        enunciado, preguntas, claves, explicaciones = validar_supuesto(fuente, solucion, numero, anexo=anexo)
        casos.append({
            "id": numero,
            "title": fuente.splitlines()[0].removeprefix(f"# Supuesto {numero}. "),
            "statement": enunciado,
            "questions": [
                {
                    "id": orden,
                    "prompt": "\n".join(lineas).strip(),
                    "options": opciones,
                    "correct": "ABCD".index(claves[orden]),
                    "explanation": publicar_enlaces(explicaciones[orden], anexo, repositorio, referencia),
                }
                for orden, (lineas, opciones) in enumerate(preguntas, 1)
            ],
        })
    return casos


def guardar_json(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def construir(repositorio, referencia):
    practico = ROOT / "apuntes" / "practico"
    tests = leer_tests(repositorio, referencia)
    mazos = leer_mazos()
    supuestos = leer_supuestos(practico, repositorio, referencia)
    SALIDA.mkdir(parents=True, exist_ok=True)
    recursos = ROOT / "recursos" / "apps"
    examen = (recursos / "examen.html").read_text(encoding="utf-8")
    shutil.copyfile(recursos / "index.html", SALIDA / "index.html")
    shutil.copytree(recursos / "assets", SALIDA / "assets", dirs_exist_ok=True)
    for nombre, datos in (("tests", tests), ("practico", supuestos), ("flashcards", mazos)):
        salida = SALIDA / nombre
        shutil.copytree(ROOT / "apuntes" / nombre / "app", salida, dirs_exist_ok=True)
        if nombre in ("tests", "practico"):
            pagina = salida / "index.html"
            html = pagina.read_text(encoding="utf-8")
            pagina.write_text(html.replace("    <!-- examen -->\n", examen), encoding="utf-8")
        guardar_json(salida / "data.json", datos)
    shutil.copytree(practico / "diagramas", SALIDA / "practico" / "diagramas", dirs_exist_ok=True)
    (SALIDA / ".nojekyll").touch()
    print(f"Apps listas en {SALIDA}")
    print(f"{sum(len(tema['questions']) for tema in tests)} preguntas y "
          f"{sum(len(mazo['flashcards']) for mazo in mazos)} tarjetas.")
    print(f"{len(supuestos)} supuestos y {sum(len(caso['questions']) for caso in supuestos)} preguntas prácticas.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repositorio", default=REPOSITORIO, help="URL del repositorio de las fuentes")
    parser.add_argument("--referencia", default="main", help="Rama o commit de los enlaces a los apuntes")
    args = parser.parse_args()
    construir(args.repositorio.rstrip("/"), args.referencia)
