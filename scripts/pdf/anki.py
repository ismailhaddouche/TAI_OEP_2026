#!/usr/bin/env python3
"""Genera un mazo Anki (.apkg) a partir de las fichas de resumen TAI 2026.

Lee los 34 JSON de ``apuntes/resumenes/bloque-XX/tema-YY.json`` (sin
modificarlos) y crea una tarjeta Básica (anverso/reverso) por cada recuadro
de cada ficha, agrupada en subdecks por bloque y tema. Reutiliza la
validación de contenido de ``resumenes.py`` y el recuento de temas de
``programa.py``.
"""
import argparse
import json
import re
import zipfile
from hashlib import sha256
from pathlib import Path

import genanki

from .programa import TEMAS_POR_BLOQUE

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "apuntes" / "resumenes"
BLOCKS = {letra: cantidad for letra, cantidad in zip("I II III IV".split(), TEMAS_POR_BLOQUE)}
BLOQUE_NOMBRE = {"I": "Bloque I", "II": "Bloque II", "III": "Bloque III", "IV": "Bloque IV"}

# Identificadores fijos para que Anki actualice el mismo mazo y modelo en vez
# de duplicarlos al reimportar un paquete regenerado.
MODEL_ID = 1_975_030_1  # arbitrario pero estable
DECK_ID_BASE = 1_975_040_000_000
DECK_RAIZ = "TAI 2026"

MODEL = genanki.Model(
    MODEL_ID,
    "Básico TAI 2026",
    fields=[{"name": "Anverso"}, {"name": "Reverso"}],
    templates=[
        {
            "name": "Tarjeta",
            "qfmt": "{{Anverso}}",
            "afmt": '{{FrontSide}}<hr id="answer">{{Reverso}}',
        }
    ],
    css=(
        ".card { font-family: Arial, Helvetica, sans-serif; font-size: 18px; "
        "text-align: left; color: #111; background-color: #fff; }\n"
        ".contexto { font-size: 13px; color: #555; margin-bottom: 6px; }\n"
        "ul { margin: 0; padding-left: 1.1em; }\n"
        "li { margin-bottom: 6px; }"
    ),
)


def read_topics():
    """Lee y valida los 34 JSON de fichas, igual que ``resumenes.py``."""
    topics = []
    for bi, (bloque, cantidad) in enumerate(BLOCKS.items(), 1):
        for numero in range(1, cantidad + 1):
            path = BASE / f"bloque-{bi:02}" / f"tema-{numero:02}.json"
            topic = json.loads(path.read_text(encoding="utf-8"))
            if topic["id"] != f"{bloque}.{numero}" or len(topic["pages"]) != 2:
                raise ValueError(f"{path.name}: identificador erróneo o número de páginas distinto de dos")
            for page in topic["pages"]:
                if not page["cards"]:
                    raise ValueError(f"{topic['id']}: página sin recuadros")
                for card in page["cards"]:
                    if not card["title"].strip() or not card["lines"] or not all(l.strip() for l in card["lines"]):
                        raise ValueError(f"{topic['id']}: recuadro con título o líneas vacías")
            topics.append(topic)
    return topics


def _escapar(texto):
    return texto.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _html_negrita(texto):
    escapado = _escapar(texto)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escapado)


def guid_determinista(*partes):
    """GUID estable por tarjeta: regenerar el mazo actualiza en vez de duplicar."""
    clave = "|".join(partes)
    return genanki.guid_for(sha256(clave.encode("utf-8")).hexdigest())


def deck_id_determinista(nombre):
    return DECK_ID_BASE + int(sha256(nombre.encode("utf-8")).hexdigest(), 16) % 1_000_000


def construir_mazo(topics):
    decks = {}

    def obtener_deck(nombre):
        if nombre not in decks:
            decks[nombre] = genanki.Deck(deck_id_determinista(nombre), nombre)
        return decks[nombre]

    obtener_deck(DECK_RAIZ)
    total_notas = 0
    for topic in topics:
        bloque = topic["id"].split(".")[0]
        obtener_deck(f"{DECK_RAIZ}::{BLOQUE_NOMBRE[bloque]}")
        nombre_tema = f"{DECK_RAIZ}::{BLOQUE_NOMBRE[bloque]}::{topic['id']} {topic['title']}"
        deck_tema = obtener_deck(nombre_tema)
        for pi, page in enumerate(topic["pages"]):
            for ci, card in enumerate(page["cards"]):
                contexto = f"{topic['id']} · {topic['title']} — {page['subtitle']}"
                anverso = f'<div class="contexto">{_escapar(contexto)}</div>{_html_negrita(card["title"])}'
                reverso = "<ul>" + "".join(f"<li>{_html_negrita(linea)}</li>" for linea in card["lines"]) + "</ul>"
                nota = genanki.Note(
                    model=MODEL,
                    fields=[anverso, reverso],
                    guid=guid_determinista(topic["id"], str(pi), str(ci), card["title"]),
                )
                deck_tema.add_note(nota)
                total_notas += 1
    return list(decks.values()), total_notas


def verify(path, esperado):
    with zipfile.ZipFile(path) as paquete:
        nombres = paquete.namelist()
        if "collection.anki2" not in nombres:
            raise ValueError("El .apkg generado no contiene collection.anki2")
    import sqlite3
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        with zipfile.ZipFile(path) as paquete:
            paquete.extract("collection.anki2", tmp)
        con = sqlite3.connect(Path(tmp) / "collection.anki2")
        try:
            (total,) = con.execute("SELECT COUNT(*) FROM notes").fetchone()
        finally:
            con.close()
    if total != esperado:
        raise ValueError(f"Se esperaban {esperado} notas y el paquete contiene {total}")
    return total


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directorio-salida", "--salida", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    topics = read_topics()
    decks, total_notas = construir_mazo(topics)
    args.directorio_salida.mkdir(parents=True, exist_ok=True)
    output = args.directorio_salida / "Resumenes-TAI-2026.apkg"
    genanki.Package(decks).write_to_file(str(output))
    verify(output, total_notas)
    print(f"Mazo Anki verificado: {output} | {len(topics)} temas | {total_notas} tarjetas")


if __name__ == "__main__":
    main()
