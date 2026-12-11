"""Generar y verificar únicamente el PDF de Supuestos prácticos."""
import re

from .motor_markdown import ROOT, entrada_markdown, guardar, navegador, opciones

TITULO = "Supuestos prácticos"
NOMBRE = "Supuestos-practicos-TAI-2026.pdf"
from .programa import PRACTICE_COUNT, PREGUNTAS_SUPUESTO


def practical_paths():
    """Orden obligatorio: enunciado y solución de cada supuesto."""
    folder = ROOT / "apuntes" / "practico"
    paths = [
        folder / f"supuesto-{number:02d}-{kind}.md"
        for number in range(1, PRACTICE_COUNT + 1)
        for kind in ("enunciado", "solucion")
    ]
    expected = set(paths)
    found = set(folder.glob("supuesto-*.md"))
    if expected != found:
        missing = ", ".join(sorted(p.name for p in expected - found)) or "ninguno"
        extra = ", ".join(sorted(p.name for p in found - expected)) or "ninguno"
        raise RuntimeError(f"Supuestos prácticos incompletos o inesperados: faltan {missing}; sobran {extra}.")
    return paths


def comprobar_entradas(doc, items):
    for q, a in zip(items[::2], items[1::2]):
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
    paths = practical_paths()
    with navegador(args.chromium, paths) as (page, origin, css):
        items = []
        for path in paths:
            titulo = path.read_text(encoding="utf-8").splitlines()[0].removeprefix("# ").strip()
            respuesta = path.stem.endswith("-solucion")
            cabecera = titulo.split(".", 1)[0] + (" | Solucionario" if respuesta else " | Caso práctico")
            items.append(entrada_markdown(page, origin, css, path, titulo, TITULO, cabecera,
                                          respuesta=respuesta, enunciado=not respuesta))
        guardar(page, origin, css, args, TITULO, NOMBRE, items, 2 * PRACTICE_COUNT,
                con_ribete=False, comprobar_entradas=comprobar_entradas)


if __name__ == "__main__":
    main()
