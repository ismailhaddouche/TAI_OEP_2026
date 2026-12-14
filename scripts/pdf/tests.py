"""Generar y verificar únicamente el PDF de Test y sus solucionarios."""
from .motor_markdown import ROOT, entrada_anexo, guardar, navegador, open_pdf, opciones, pandoc, pdf_bytes
from .validar_tests import ANEXO_PARCIAL, inventario, validar_cuestionario

TEST_BLOCK = "Test"
NOMBRE = "Test-TAI-2026.pdf"
TEST_QUESTIONS = 100


def test_parts(path, identidad, *, anexo=None):
    """Validar y separar las dos partes usando el encabezado fuera de cercas de código."""
    source = path.read_text(encoding="utf-8")
    try:
        separator = validar_cuestionario(path.name, source, cantidad=TEST_QUESTIONS,
                                         identidad=identidad, anexo=anexo)
    except ValueError as exc:
        raise RuntimeError(f"{path}: {exc}") from exc
    lines = source.splitlines(keepends=True)
    title = identidad[0].removeprefix("# ")
    code = title.split(". ", 1)[0]
    group = identidad[1][2:-2]
    questionnaire = "".join(lines[:separator])
    answer = "".join(lines[separator + 1:])
    solution = "# Solucionario — " + code + "\n\n" + answer.strip() + "\n"
    return title, code, group, questionnaire.rstrip() + "\n", solution


def comprobar_entradas(doc, items):
    cuestionarios = [item for item in items if "test_code" in item]
    for q, a in zip(cuestionarios[::2], cuestionarios[1::2]):
        if (q.get("solution") or not a.get("solution") or q["test_code"] != a["test_code"]
                or a["start"] != q["start"] + q["pages"]
                or "Solucionario" not in doc[a["start"] - 1].get_text()):
            raise RuntimeError("Orden o paginación incorrectos de " + q["test_code"])


def main():
    args = opciones(__doc__)
    inventory = inventario(ROOT)
    tests = [path for path, _ in inventory]
    test_documents = []
    anexos = []
    for path, identity in inventory:
        anexo = path.parent / "explicaciones" / path.name
        partes = test_parts(path, identity, anexo=anexo)
        test_documents.append((path, partes))
        if anexo.is_file() and ANEXO_PARCIAL not in anexo.read_text(encoding="utf-8").splitlines():
            anexos.append((partes[1], partes[2], anexo))
    with navegador(args.chromium, tests) as (page, origin, css):
        items = []
        for path, (title, code, test_group, questionnaire, solution) in test_documents:
            for is_solution, source in ((False, questionnaire), (True, solution)):
                body = pandoc(source=source)
                if is_solution:
                    body = '<main class="tai-solucionario">' + body + '</main>'
                base = origin + "/" + path.parent.relative_to(ROOT).as_posix() + "/"
                expected = sum(line.strip() == chr(96)*3 + "mermaid" for line in source.splitlines())
                try:
                    data, count = pdf_bytes(page, body, base, css, render=bool(expected),
                        questions=0 if is_solution else TEST_QUESTIONS)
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

        for code, test_group, anexo in anexos:
            item = entrada_anexo(page, origin, css, anexo, code, TEST_QUESTIONS)
            item["bloque_ribete"] = test_group
            items.append(item)
        guardar(page, origin, css, args, TEST_BLOCK, NOMBRE, items, 2 * len(tests) + len(anexos),
                comprobar_entradas=comprobar_entradas)


if __name__ == "__main__":
    main()
