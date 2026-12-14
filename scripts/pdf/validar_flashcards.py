"""Validación de los 34 mazos JSON, sin dependencias de exportación."""
import json
import unicodedata
from pathlib import Path

from .programa import ROMANOS, TEMAS_POR_BLOQUE
from .validar_tests import ROOT, leer_programa

TARJETAS_POR_TEMA = 100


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
            tarjetas = mazo.get("flashcards")
            if not isinstance(tarjetas, list) or len(tarjetas) != TARJETAS_POR_TEMA:
                raise ValueError("Se esperan exactamente 100 tarjetas")
            reversos = set()
            for i, tarjeta in enumerate(tarjetas, 1):
                if not isinstance(tarjeta, dict) or type(tarjeta.get("id")) is not int or tarjeta["id"] != i:
                    raise ValueError(f"Tarjeta {i}: identificador incorrecto")
                a, r = tarjeta.get("front"), tarjeta.get("back")
                if not all(isinstance(s, str) and s.strip() and s == s.strip() for s in (a, r)) or len(r) >= len(a):
                    raise ValueError(f"Tarjeta {i}: texto vacío, espacios exteriores o reverso no más breve")
                anverso = huella(a)
                if anverso in anversos:
                    anterior, tarjeta_anterior = anversos[anverso]
                    raise ValueError(f"Tarjeta {i}: anverso repetido en {anterior}, tarjeta {tarjeta_anterior}")
                if b != 1 and huella(r) in reversos:
                    raise ValueError(f"Tarjeta {i}: reverso repetido")
                anversos[anverso] = nombre, i
                reversos.add(huella(r))
            mazos.append(mazo)
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"{ruta}: {exc}") from exc
    return mazos


def main():
    mazos = leer_mazos()
    print(f"Flashcards validadas: {len(mazos)} mazos, {sum(len(m['flashcards']) for m in mazos)} tarjetas.")


if __name__ == "__main__":
    main()
