"""Validación de los 34 mazos JSON, sin dependencias de exportación."""
import json
import unicodedata
from pathlib import Path

from .programa import ROMANOS, TEMAS_POR_BLOQUE
from .validar_tests import ROOT, leer_programa

FLASHCARDS_POR_TEMA = 100


def huella(texto):
    return unicodedata.normalize("NFC", " ".join(texto.split())).casefold()


def leer_mazos(raiz=ROOT):
    base = raiz / "apuntes" / "flashcards"
    programa = leer_programa(raiz)
    esperados = {
        f"bloque-{b:02d}-tema-{t:02d}.json": (b, t)
        for b, total in enumerate(TEMAS_POR_BLOQUE, 1)
        for t in range(1, total + 1)
    }
    encontrados = {p.name for p in base.glob("*.json")}
    if encontrados != set(esperados):
        raise ValueError(f"Inventario de flashcards incorrecto: faltan {sorted(set(esperados)-encontrados)}; sobran {sorted(encontrados-set(esperados))}")
    mazos = []
    anversos = {}
    for nombre, (b, t) in esperados.items():
        ruta = base / nombre
        try:
            mazo = json.loads(ruta.read_text(encoding="utf-8"))
            tid = f"{ROMANOS[b-1]}.{t}"
            titulo_test, _ = programa[Path(nombre).with_suffix(".md").name]
            titulo = titulo_test.split(". ", 1)[1]
            if not isinstance(mazo, dict) or mazo.get("id") != tid or mazo.get("title") != titulo:
                raise ValueError("Identificador o título oficial incorrecto")
            flashcards = mazo.get("flashcards")
            if not isinstance(flashcards, list) or len(flashcards) != FLASHCARDS_POR_TEMA:
                raise ValueError("Se esperan exactamente 100 flashcards")
            reversos = set()
            for i, flashcard in enumerate(flashcards, 1):
                if not isinstance(flashcard, dict) or type(flashcard.get("id")) is not int or flashcard["id"] != i:
                    raise ValueError(f"Flashcard {i}: identificador incorrecto")
                a, r = flashcard.get("front"), flashcard.get("back")
                if not all(isinstance(s, str) and s.strip() and s == s.strip() for s in (a, r)) or len(r) >= len(a):
                    raise ValueError(f"Flashcard {i}: texto vacío, espacios exteriores o reverso no más breve")
                anverso = huella(a)
                if anverso in anversos:
                    anterior, flashcard_anterior = anversos[anverso]
                    raise ValueError(f"Flashcard {i}: anverso repetido en {anterior}, flashcard {flashcard_anterior}")
                if b != 1 and huella(r) in reversos:
                    raise ValueError(f"Flashcard {i}: reverso repetido")
                anversos[anverso] = nombre, i
                reversos.add(huella(r))
            mazos.append(mazo)
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"{ruta}: {exc}") from exc
    return mazos


def main():
    mazos = leer_mazos()
    print(f"Flashcards validadas: {len(mazos)} mazos, {sum(len(m['flashcards']) for m in mazos)} flashcards.")


if __name__ == "__main__":
    main()
