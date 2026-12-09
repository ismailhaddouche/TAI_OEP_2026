"""Genera app/data/preguntas.json a partir de los tests existentes en apuntes/tests/*.md.

No modifica ni mueve los archivos fuente: solo los lee y produce un JSON de solo lectura
para la app web de autoevaluación.

Uso:
    python app/build_data.py
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = REPO_ROOT / "apuntes" / "tests"
OUTPUT_PATH = Path(__file__).resolve().parent / "data" / "preguntas.json"

# "# Test I.1. Título del tema..."
TITLE_RE = re.compile(r"^#\s*Test\s+([IVX]+)\.(\d+)\.\s*(.+?)\s*$", re.MULTILINE)
# "**Bloque I. Organización del Estado y Administración electrónica**"
BLOQUE_RE = re.compile(r"^\*\*Bloque\s+([IVX]+)\.\s*(.+?)\*\*\s*$", re.MULTILINE)
# Question block: "**N.** enunciado" followed by option lines until the next question or section.
QUESTION_RE = re.compile(
    r"\*\*(?P<num>\d+)\.\*\*\s*(?P<enunciado>.+?)\n(?P<opciones>(?:- [a-d]\).+?\n)+)",
    re.DOTALL,
)
OPTION_RE = re.compile(r"-\s*([a-d])\)\s*(.+?)\s*$", re.MULTILINE)
# Solucionario rows: "| 1 | C | 26 | A | 51 | D | 76 | C |"
SOLUCION_CELL_RE = re.compile(r"\|\s*(\d+)\s*\|\s*([A-Da-d])\s*(?=\|)")

ROMAN_TO_INT = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5}


@dataclass
class Pregunta:
    numero: int
    enunciado: str
    opciones: dict
    correcta: str


@dataclass
class Tema:
    archivo: str
    bloque_num: int
    bloque_nombre: str
    tema_num: int
    titulo: str
    preguntas: list


def parse_test_file(path: Path) -> Tema:
    text = path.read_text(encoding="utf-8")

    title_match = TITLE_RE.search(text)
    if not title_match:
        raise ValueError(f"No se encontró la cabecera '# Test X.Y. ...' en {path.name}")
    bloque_roman, tema_num_str, titulo = title_match.groups()

    bloque_match = BLOQUE_RE.search(text)
    if not bloque_match:
        raise ValueError(f"No se encontró la línea '**Bloque X. ...**' en {path.name}")
    _, bloque_nombre = bloque_match.groups()

    # Split cuestionario vs solucionario sections.
    cuestionario_match = re.search(r"^## 1\. Cuestionario\s*$", text, re.MULTILINE)
    solucionario_match = re.search(r"^## 2\. Solucionario\s*$", text, re.MULTILINE)
    if not cuestionario_match or not solucionario_match:
        raise ValueError(f"No se encontraron las secciones de cuestionario/solucionario en {path.name}")

    cuestionario_text = text[cuestionario_match.end():solucionario_match.start()]
    solucionario_text = text[solucionario_match.end():]

    respuestas: dict = {}
    for num_str, letra in SOLUCION_CELL_RE.findall(solucionario_text):
        respuestas[int(num_str)] = letra.lower()

    preguntas: list = []
    for q_match in QUESTION_RE.finditer(cuestionario_text):
        numero = int(q_match.group("num"))
        enunciado = re.sub(r"\s+", " ", q_match.group("enunciado")).strip()
        opciones_block = q_match.group("opciones")
        opciones = {
            letra: re.sub(r"\s+", " ", contenido).strip()
            for letra, contenido in OPTION_RE.findall(opciones_block)
        }
        if numero not in respuestas:
            raise ValueError(f"Pregunta {numero} sin respuesta en el solucionario de {path.name}")
        preguntas.append(
            Pregunta(
                numero=numero,
                enunciado=enunciado,
                opciones=opciones,
                correcta=respuestas[numero],
            )
        )

    preguntas.sort(key=lambda p: p.numero)

    return Tema(
        archivo=path.name,
        bloque_num=ROMAN_TO_INT.get(bloque_roman, 0),
        bloque_nombre=bloque_nombre.strip(),
        tema_num=int(tema_num_str),
        titulo=titulo.strip(),
        preguntas=preguntas,
    )


def build() -> list:
    temas = []
    for path in sorted(TESTS_DIR.glob("bloque-*-tema-*.md")):
        tema = parse_test_file(path)
        temas.append(tema)
    temas.sort(key=lambda t: (t.bloque_num, t.tema_num))
    return temas


def main() -> None:
    temas = build()

    total_preguntas = 0
    for tema in temas:
        if len(tema.preguntas) != 100:
            raise ValueError(
                f"{tema.archivo}: se esperaban 100 preguntas, se encontraron {len(tema.preguntas)}"
            )
        total_preguntas += len(tema.preguntas)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = [asdict(t) for t in temas]
    OUTPUT_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(f"Generados {len(temas)} temas con {total_preguntas} preguntas en total.")
    print(f"Escrito: {OUTPUT_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
