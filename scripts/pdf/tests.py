"""Generar y verificar únicamente el PDF de Tests y sus solucionarios."""
from .motor_markdown import ROOT, entrada_anexo, guardar, navegador, open_pdf, opciones, pandoc, pdf_bytes
from .validar_tests import leer_tests
from .cuestionarios import cuestionario_markdown, solucionario_markdown, anexo_markdown

TEST_BLOCK = "Tests"
NOMBRE = "Tests-TAI-2026.pdf"


def test_parts(documento, bloque):
    """Generar cuestionario y tabla de claves desde el único JSON."""
    code = "Test " + documento["id"]
    title = f"{code}. {documento['title']}"
    return (title, code, bloque, cuestionario_markdown(documento, bloque=bloque),
            solucionario_markdown(documento), len(documento["questions"]))


def comprobar_entradas(doc, items):
    cuestionarios = [item for item in items if "test_code" in item]
    for q, a in zip(cuestionarios[::2], cuestionarios[1::2]):
        if (q.get("solution") or not a.get("solution") or q["test_code"] != a["test_code"]
                or a["start"] != q["start"] + q["pages"]
                or "Solucionario" not in doc[a["start"] - 1].get_text()):
            raise RuntimeError("Orden o paginación incorrectos de " + q["test_code"])


def main():
    args = opciones(__doc__)
    documentos = leer_tests(ROOT)
    test_documents = [(ruta, test_parts(documento, bloque)) for ruta, bloque, documento in documentos]
    fuentes = {ruta: partes[3] for ruta, partes in test_documents}
    with navegador(args.chromium, list(fuentes), fuentes=fuentes) as (page, origin, css):
        items = []
        for path, (title, code, test_group, questionnaire, solution, cantidad) in test_documents:
            for is_solution, source in ((False, questionnaire), (True, solution)):
                body = pandoc(source=source)
                if is_solution:
                    body = '<main class="tai-solucionario">' + body + '</main>'
                base = origin + "/" + path.parent.relative_to(ROOT).as_posix() + "/"
                expected = sum(line.strip() == chr(96)*3 + "mermaid" for line in source.splitlines())
                try:
                    data, count = pdf_bytes(page, body, base, css, render=bool(expected),
                        questions=0 if is_solution else cantidad)
                except Exception as exc:
                    raise RuntimeError(str(path.relative_to(ROOT)) + (" (solucionario)" if is_solution else " (cuestionario)") + ": " + str(exc)) from exc
                if count != expected:
                    raise RuntimeError(f"{path}: {count}/{expected} Mermaid renderizados")
                with open_pdf(data) as d:
                    pages = len(d)
                label = "Solucionario — " + code if is_solution else title
                items.append(dict(title=label, block=TEST_BLOCK, data=data, pages=pages,
                    diagrams=count, solution=is_solution, test_group=test_group,
                    test_code=code, header=code + (" | Solucionario" if is_solution else " | Cuestionario")))
                print(f"{path.relative_to(ROOT)} | {label}: {pages} páginas", flush=True)

        for ruta, bloque, documento in documentos:
            code = "Test " + documento["id"]
            item = entrada_anexo(page, origin, css, ruta, code, len(documento["questions"]),
                                 anexo_markdown(ruta, documento))
            item["bloque_ribete"] = bloque
            items.append(item)
        guardar(page, origin, css, args, TEST_BLOCK, NOMBRE, items, 3 * len(documentos),
                comprobar_entradas=comprobar_entradas)


if __name__ == "__main__":
    main()
