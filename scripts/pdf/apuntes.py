"""Generar y verificar únicamente el PDF de Apuntes."""
import re

from .motor_markdown import ROOT, entrada_markdown, guardar, navegador, opciones
from .programa import TEMAS_POR_BLOQUE

NOMBRE = "Apuntes-TAI-2026.pdf"


def comprobar_tabla(doc):
    found = False
    for printed in doc:
        words = printed.get_text("words")
        for w in words:
            if w[4] == "Modalidad" and any(
                v[4] == "Características" and abs(v[1]-w[1]) < 2
                and v[0] > w[2] for v in words
            ):
                found = True
                print("PDF verificado: Modalidad | Características, página del tema " + str(printed.number+1), flush=True)
    if not found:
        raise RuntimeError("La cabecera Modalidad | Características no se ha encontrado íntegra en una misma línea del PDF.")


def main():
    args = opciones(__doc__, admite_resaltado=True)
    grupos = sorted((ROOT / "apuntes").glob("bloque-*"))
    bloques = [sorted(g.glob("tema-*.md")) for g in grupos]
    if tuple(map(len, bloques)) != TEMAS_POR_BLOQUE:
        raise RuntimeError("La estructura no contiene los 34 temas esperados.")
    paths = [path for bloque in bloques for path in bloque]
    with navegador(args.chromium, paths) as (page, origin, css):
        if args.sin_resaltado:
            # La misma fuente y métricas: solo se desactiva el fondo del rotulador.
            css += "\nbody.tai-tema mark { background-color: transparent; }\n"
        items = []
        for path in paths:
            source = path.read_text(encoding="utf-8")
            titulo = source.splitlines()[0].removeprefix("# ").strip()
            bloque = re.search(r"^\*\*(Bloque .+?)\*\*$", source, re.M).group(1)
            comprobar = (comprobar_tabla if path.parent.name.startswith("bloque-02")
                          and path.name == "tema-01.md" else None)
            items.append(entrada_markdown(page, origin, css, path, titulo, bloque,
                                          titulo.split(".", 1)[0], comprobar=comprobar,
                                          omitir_fuentes=True))
        guardar(page, origin, css, args, "Apuntes", NOMBRE, items, sum(TEMAS_POR_BLOQUE))


if __name__ == "__main__":
    main()
