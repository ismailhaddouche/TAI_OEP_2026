"""Prueba de regresión del banco práctico ampliable, sin modificar el material."""
import copy
import json
import shutil
import tempfile
from pathlib import Path

from .pdf.cuestionarios import anclas_markdown
from .pdf.programa import ROOT, CARPETAS_BLOQUES, MODALIDADES_SUPUESTOS, nombre_pdf_supuestos
from .pdf.todos import PDFS
from .pdf.validar_supuestos import leer_supuestos, bloques_citados


def verificar():
    originales = leer_supuestos()
    with tempfile.TemporaryDirectory() as temporal:
        raiz = Path(temporal)
        shutil.copytree(ROOT / "apuntes", raiz / "apuntes", ignore=shutil.ignore_patterns("app"))
        carpeta = raiz / "apuntes" / "practico"
        # Copia temporal de un caso, exclusivamente para probar el contrato de datos.
        fuente, caso = originales[0]
        caso = copy.deepcopy(caso)
        numero = len(originales) + 1
        caso.update(id=numero, modality="sistemas", title="Caso de prueba del contrato de Sistemas")
        # No es material de estudio; reutilizar datos sólo para probar validación y rutas.
        diagrama = next((carpeta / "diagramas").glob("supuesto-01-*.svg"))
        nuevo_diagrama = carpeta / "diagramas" / f"supuesto-{numero:02d}-prueba.svg"
        shutil.copyfile(diagrama, nuevo_diagrama)
        caso["statement"] = f"Prueba temporal.\n\n![Diagrama](./diagramas/{nuevo_diagrama.name})"
        for bloque, indice in (("II", 1), ("IV", 3)):
            tema = raiz / "apuntes" / CARPETAS_BLOQUES[indice] / "tema-01.md"
            ancla = sorted(anclas_markdown(tema))[0]
            enlace = f"../{CARPETAS_BLOQUES[indice]}/tema-01.md#{ancla}"
            seleccion = caso["questions"][:2] if bloque == "II" else caso["questions"][2:]
            for pregunta in seleccion:
                pregunta["explanation"] = f"Prueba de enlace [Bloque {bloque}, tema 1]({enlace})."
        ruta = carpeta / f"supuesto-{numero:02d}.json"

        def escribir():
            ruta.write_text(json.dumps(caso, ensure_ascii=False), encoding="utf-8")

        escribir()
        banco = leer_supuestos(raiz)
        assert len(banco) == numero and banco[-1][1]["modality"] == "sistemas"
        assert set().union(*(bloques_citados(ruta, q) for q in caso["questions"])) == {"II", "IV"}
        caso["modality"] = "desarrollo"
        caso["title"] = "Desarrollo de una aplicación para probar el contrato"
        escribir()
        try:
            leer_supuestos(raiz)
        except ValueError as exc:
            assert "citas fuera" in str(exc)
        else:
            raise AssertionError("El validador ha aceptado citas del bloque IV en Desarrollo")

    assert len(PDFS) == 6
    for modalidad in MODALIDADES_SUPUESTOS:
        assert PDFS[f"supuestos-{modalidad}"] == nombre_pdf_supuestos(modalidad)
    print("Modalidades verificadas: incorporación futura de Sistemas, rechazo de citas cruzadas y seis PDF distintos.")


if __name__ == "__main__":
    verificar()
