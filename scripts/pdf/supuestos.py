"""Generar y verificar los PDF independientes de Supuestos de Desarrollo y Sistemas."""
import re

from .motor_markdown import (ROOT, entrada_anexo, entrada_markdown, guardar, navegador,
                             opciones, pdf_bytes, open_pdf)
from .programa import MODALIDADES_SUPUESTOS, PREGUNTAS_SUPUESTO, nombre_pdf_supuestos
from .validar_supuestos import leer_supuestos
from .cuestionarios import cuestionario_markdown, solucionario_markdown, anexo_markdown


def comprobar_entradas(doc, items):
    casos = [item for item in items if item.get("caso") is not None]
    for q, a in zip(casos[::2], casos[1::2]):
        if (q.get("solution") or not a.get("solution") or q["caso"] != a["caso"] or a["pages"] != 1
                or a["start"] != q["start"] + q["pages"]
                or "Solucionario" not in doc[a["start"] - 1].get_text()):
            raise RuntimeError(f"{q['title']}: orden o solucionario incorrecto.")
        pages = [doc[i].get_text() for i in range(q["start"] - 1, a["start"] - 1)]
        numbers = [int(n) for n in re.findall(r"2\.(\d+)\.\s+Pregunta\s+\d+", "\n".join(pages))]
        if numbers != list(range(1, PREGUNTAS_SUPUESTO + 1)):
            raise RuntimeError(f"{q['title']}: numeración de preguntas incompleta en PDF.")


def entrada_vacia(page, origin, css, titulo, bloques):
    """Publicar un volumen identificado, sin fingir que contiene ejercicios."""
    data, count = pdf_bytes(page, '<main><h1>Banco de supuestos</h1>'
                            '<p>Todavía no hay supuestos de esta modalidad. '
                            'Los casos que se incorporen se publicarán en este volumen.</p></main>',
                            origin + "/", css)
    with open_pdf(data) as doc:
        paginas = len(doc)
    return dict(title="Sin supuestos publicados", block=titulo, data=data, pages=paginas,
                diagrams=count, header="Banco de supuestos", ribete=bloques)


def generar_modalidad(page, origin, css, args, modalidad, documentos, fuentes):
    nombre, bloques = MODALIDADES_SUPUESTOS[modalidad]
    titulo = f"Supuestos de {nombre}"
    subtitulo = f"Bloques {bloques[0]} y {bloques[1]}"
    items = []
    for ruta, caso in documentos:
        codigo = f"Supuesto {caso['id']}"
        for respuesta, source in ((False, fuentes[ruta]), (True, solucionario_markdown(caso, supuesto=True))):
            encabezado = source.splitlines()[0].removeprefix("# ")
            cabecera = codigo + (" | Solucionario" if respuesta else " | Caso práctico")
            item = entrada_markdown(page, origin, css, ruta, encabezado, titulo, cabecera,
                                    respuesta=respuesta, enunciado=not respuesta, source=source)
            item.update(ribete=bloques, caso=caso["id"])
            items.append(item)
    for ruta, caso in documentos:
        item = entrada_anexo(page, origin, css, ruta, f"Supuesto {caso['id']}",
                             PREGUNTAS_SUPUESTO, anexo_markdown(ruta, caso, supuesto=True))
        item["ribete"] = bloques
        items.append(item)
    if not items:
        items.append(entrada_vacia(page, origin, css, titulo, bloques))
    guardar(page, origin, css, args, titulo, nombre_pdf_supuestos(modalidad), items,
            3 * len(documentos) if documentos else 1,
            subtitulo=subtitulo, comprobar_entradas=comprobar_entradas)


def main():
    args = opciones(__doc__, modalidades=MODALIDADES_SUPUESTOS)
    modalidades = (args.modalidad,) if args.modalidad else tuple(MODALIDADES_SUPUESTOS)
    documentos = [(ruta, caso) for ruta, caso in leer_supuestos(ROOT) if caso["modality"] in modalidades]
    fuentes = {ruta: cuestionario_markdown(caso) for ruta, caso in documentos}
    with navegador(args.chromium, list(fuentes), fuentes=fuentes) as (page, origin, css):
        for modalidad in modalidades:
            generar_modalidad(page, origin, css, args, modalidad,
                              [(r, c) for r, c in documentos if c["modality"] == modalidad], fuentes)


if __name__ == "__main__":
    main()
