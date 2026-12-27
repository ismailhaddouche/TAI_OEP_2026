"""Generar y verificar únicamente el PDF de Supuestos."""
import re

from .motor_markdown import ROOT, entrada_anexo, entrada_markdown, guardar, navegador, opciones
from .programa import PRACTICE_COUNT, PREGUNTAS_SUPUESTO
from .validar_supuestos import leer_supuestos
from .cuestionarios import cuestionario_markdown, solucionario_markdown, anexo_markdown

TITULO = "Supuestos"
NOMBRE = "Supuestos-TAI-2026.pdf"


def comprobar_entradas(doc, items):
    casos = items[:2 * PRACTICE_COUNT]
    for q, a in zip(casos[::2], casos[1::2]):
        if (q.get("solution") or not a.get("solution") or a["pages"] != 1
                or a["start"] != q["start"] + q["pages"]
                or "Solucionario" not in doc[a["start"] - 1].get_text()):
            raise RuntimeError(f"{q['title']}: orden o solucionario incorrecto.")
        pages = [doc[i].get_text() for i in range(q["start"] - 1, a["start"] - 1)]
        numbers = [int(n) for n in re.findall(r"2\.(\d+)\.\s+Pregunta\s+\d+", "\n".join(pages))]
        if numbers != list(range(1, PREGUNTAS_SUPUESTO + 1)):
            raise RuntimeError(f"{q['title']}: numeración de preguntas incompleta en PDF.")


def main():
    args = opciones(__doc__)
    documentos = leer_supuestos(ROOT)
    fuentes = {ruta: cuestionario_markdown(caso) for ruta, caso in documentos}
    with navegador(args.chromium, list(fuentes), fuentes=fuentes) as (page, origin, css):
        items = []
        for ruta, caso in documentos:
            codigo = f"Supuesto {caso['id']}"
            for respuesta, source in ((False, fuentes[ruta]), (True, solucionario_markdown(caso, supuesto=True))):
                titulo = source.splitlines()[0].removeprefix("# ")
                cabecera = codigo + (" | Solucionario" if respuesta else " | Caso práctico")
                items.append(entrada_markdown(page, origin, css, ruta, titulo, TITULO, cabecera,
                                              respuesta=respuesta, enunciado=not respuesta, source=source))
        for ruta, caso in documentos:
            items.append(entrada_anexo(page, origin, css, ruta, f"Supuesto {caso['id']}",
                                       PREGUNTAS_SUPUESTO, anexo_markdown(ruta, caso, supuesto=True)))
        guardar(page, origin, css, args, TITULO, NOMBRE, items, 3 * PRACTICE_COUNT,
                con_ribete=False, comprobar_entradas=comprobar_entradas)


if __name__ == "__main__":
    main()
