"""Validar el banco JSON de Tests sin dependencias de exportación."""
from html import unescape
import re
import sys

from .programa import ROOT, TEMAS_POR_BLOQUE, leer_programa
from .cuestionarios import CERCA, leer_json, validar_preguntas

def inventario(raiz=ROOT):
    """Comprobar el inventario exacto de documentos JSON de Tests."""
    carpeta = raiz / "apuntes" / "tests"
    esperado = {
        f"bloque-{bloque:02d}-tema-{tema:02d}.json"
        for bloque, total in enumerate(TEMAS_POR_BLOQUE, 1)
        for tema in range(1, total + 1)
    }
    identidades = leer_programa(raiz)
    if set(identidades) != esperado:
        raise ValueError("skills/contenido.md no coincide con el inventario de Tests")
    hallado = {p.name for p in carpeta.glob("*.json")}
    if hallado != esperado:
        raise ValueError(f"Inventario de Tests: faltan {sorted(esperado-hallado)}; sobran {sorted(hallado-esperado)}")
    if list(carpeta.rglob("*.md")):
        raise ValueError("Tests debe tener una única fuente JSON por tema, sin archivos Markdown")
    return [(carpeta / nombre, identidades[nombre]) for nombre in sorted(esperado)]


def validar_origenes_inap(ruta, preguntas, vistos, archivos):
    """Cotejar el origen, alternativas, enunciado y clave definitiva de cada pregunta oficial."""
    for q in preguntas:
        numero = q["id"]
        if "origin" not in q:
            continue
        origen = q["origin"]
        if (not isinstance(origen, dict) or set(origen) != {"exam", "date", "type", "number"}
            or not isinstance(origen["exam"], str) or not re.fullmatch(r"tai-l-[a-z0-9-]+", origen["exam"])
            or origen["type"] not in ("pregunta", "reserva")
            or type(origen["number"]) is not int or origen["number"] < 1):
            raise ValueError(f"Pregunta {numero}: origen INAP incorrecto")
        examen, fecha, original = origen["exam"], origen["date"], origen["number"]
        tipo = "reservas" if origen["type"] == "reserva" else "preguntas"
        identidad = examen, tipo, original
        if identidad in vistos:
            anterior, pregunta = vistos[identidad]
            raise ValueError(f"Pregunta {numero}: origen INAP ya utilizado en {anterior}, pregunta {pregunta}")
        if examen not in archivos:
            archivos[examen] = leer_json(ruta.parent.parent / "examenes" / (examen + ".json"))
        documento = archivos[examen]
        candidatas = [p for p in documento["primera_parte"][tipo] if p["numero"] == original]
        if documento["fecha_examen"] != fecha or len(candidatas) != 1:
            raise ValueError(f"Pregunta {numero}: referencia INAP incorrecta")
        oficial = candidatas[0]
        if oficial["anulada"] or oficial["respuesta"] != q["answer"].lower():
            raise ValueError(f"Pregunta {numero}: clave oficial alterada o anulada")
        def visible(texto):
            return " ".join(unescape(texto.replace("`", "")).split())
        if list(map(visible, q["options"])) != [visible(oficial["opciones"][l]) for l in "abcd"]:
            raise ValueError(f"Pregunta {numero}: alternativas oficiales modificadas")
        texto = visible("\n".join(l for l in q["prompt"].splitlines() if not CERCA.fullmatch(l)))
        original_texto = visible(oficial["enunciado"])
        if not (texto == original_texto or texto.endswith(original_texto[0].lower() + original_texto[1:])):
            raise ValueError(f"Pregunta {numero}: enunciado oficial modificado")
        vistos[identidad] = (ruta.name, numero)


def leer_test(ruta, identidad, enunciados, origenes, archivos):
    documento = leer_json(ruta)
    tema, titulo, _ = identidad
    if (not isinstance(documento, dict) or set(documento) != {"id", "title", "questions"}
        or documento["id"] != tema or documento["title"] != titulo):
        raise ValueError("Identificador o título oficial incorrecto")
    validar_preguntas(ruta, documento["questions"], enunciados_banco=enunciados)
    validar_origenes_inap(ruta, documento["questions"], origenes, archivos)
    return documento


def leer_tests(raiz=ROOT):
    enunciados, origenes, archivos = {}, {}, {}
    resultado = []
    for ruta, identidad in inventario(raiz):
        try:
            resultado.append((ruta, identidad[2],
                              leer_test(ruta, identidad, enunciados, origenes, archivos)))
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"{ruta.name}: {exc}") from exc
    return resultado


def validar_banco(tests):
    enunciados, origenes, archivos = {}, {}, {}
    problemas = []
    for ruta, identidad in tests:
        try:
            leer_test(ruta, identidad, enunciados, origenes, archivos)
        except (OSError, ValueError, TypeError, KeyError) as exc:
            problemas.append(f"{ruta.name}: {exc}")
    return problemas


def main():
    try:
        tests = leer_tests()
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    total = sum(len(documento["questions"]) for _, _, documento in tests)
    print(f"Tests validados: {len(tests)} documentos JSON y {total} preguntas con claves y explicaciones.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
