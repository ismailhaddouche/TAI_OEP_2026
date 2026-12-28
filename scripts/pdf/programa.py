"""Inventario común y metadatos de los temas de TAI 2026."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]

ROMANOS = ("I", "II", "III", "IV")
CARPETAS_BLOQUES = (
    "bloque-01-organizacion-del-estado-y-administracion-electronica",
    "bloque-02-tecnologia-basica",
    "bloque-03-desarrollo-de-sistemas",
    "bloque-04-sistemas-y-comunicaciones",
)
TEMAS_POR_BLOQUE = (9, 6, 9, 10)
SUPUESTOS_INICIALES = 15
PREGUNTAS_SUPUESTO = 20
# Modalidades del banco práctico; identificadores estables en los JSON.
MODALIDADES_SUPUESTOS = {
    "desarrollo": ("Desarrollo", ("II", "III")),
    "sistemas": ("Sistemas", ("II", "IV")),
}


def nombre_pdf_supuestos(modalidad):
    nombre, _ = MODALIDADES_SUPUESTOS[modalidad]
    return f"Supuestos-{nombre}-TAI-2026.pdf"


def leer_programa(raiz=ROOT):
    """Obtener títulos literales del programa canónico, sin modificarlo."""
    identidades = {}
    bloque = 0
    rotulo = ""
    for linea in (raiz / "skills" / "contenido.md").read_text(encoding="utf-8").splitlines():
        grupo = re.fullmatch(r"## (I|II|III|IV)\. (\S.*)", linea)
        if grupo:
            bloque = ROMANOS.index(grupo[1]) + 1
            rotulo = f"Bloque {grupo[1]}. {grupo[2]}"
        tema = re.fullmatch(r"(\d+)\. (\S.*)", linea) if bloque else None
        if tema:
            numero = int(tema[1])
            nombre = f"bloque-{bloque:02d}-tema-{numero:02d}.json"
            if nombre in identidades:
                raise ValueError(f"Tema repetido en el programa: {nombre}")
            identidades[nombre] = (f"{ROMANOS[bloque - 1]}.{numero}", tema[2], rotulo)
    return identidades
