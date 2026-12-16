"""Preparar el sitio estático a partir de las fuentes de estudio del repositorio."""
import argparse
import json
import shutil
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from .pdf.validar_flashcards import leer_mazos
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


def guardar_json(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def construir(repositorio, referencia):
    tests = leer_tests(repositorio, referencia)
    mazos = leer_mazos()
    SALIDA.mkdir(parents=True, exist_ok=True)
    recursos = ROOT / "recursos" / "apps"
    shutil.copyfile(recursos / "index.html", SALIDA / "index.html")
    shutil.copytree(recursos / "assets", SALIDA / "assets", dirs_exist_ok=True)
    for nombre, datos in (("tests", tests), ("flashcards", mazos)):
        salida = SALIDA / nombre
        shutil.copytree(ROOT / "apuntes" / nombre / "app", salida, dirs_exist_ok=True)
        guardar_json(salida / "data.json", datos)
    (SALIDA / ".nojekyll").touch()
    print(f"Apps listas en {SALIDA}")
    print(f"{sum(len(tema['questions']) for tema in tests)} preguntas y "
          f"{sum(len(mazo['flashcards']) for mazo in mazos)} tarjetas.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repositorio", default=REPOSITORIO, help="URL del repositorio de las fuentes")
    parser.add_argument("--referencia", default="main", help="Rama o commit de los enlaces a los apuntes")
    args = parser.parse_args()
    construir(args.repositorio.rstrip("/"), args.referencia)
