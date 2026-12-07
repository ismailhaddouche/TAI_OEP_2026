"""Ribete superior compartido por los tres PDF de estudio de TAI."""
import re

import fitz

_MM = 72 / 25.4
COLORES = {
    "I": "#4F3A87",   # Morado
    "II": "#126458",  # Verde
    "III": "#214F8B", # Azul
    "IV": "#8B4354",  # Granate
}


def bloque_de_titulo(titulo):
    match = re.match(r"^Bloque\s+(IV|III|II|I)\b", titulo)
    if not match:
        raise ValueError(f"No se reconoce el bloque para el ribete: {titulo}")
    return match.group(1)


def _rgb(bloque):
    color = COLORES[bloque]
    return tuple(int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))


def _rect(pagina):
    # Alineado con la caja de texto común, antes de la cabecera (8 mm).
    return fitz.Rect(25 * _MM, 3 * _MM, pagina.rect.width - 15 * _MM, 5.5 * _MM)


def pintar_ribete(pagina, bloque):
    pagina.draw_rect(_rect(pagina), color=None, fill=_rgb(bloque), overlay=True)


def comprobar_ribete(pagina, bloque):
    rect = _rect(pagina)
    # Solo se considera la forma que coincide con la geometría del ribete.
    colores = []
    for dibujo in pagina.get_drawings(extended=False):
        if dibujo.get("fill") and max(abs(x - y) for x, y in zip(dibujo["rect"], rect)) < .2:
            colores.append(dibujo["fill"])
    esperado = [] if bloque is None else [_rgb(bloque)]
    if len(colores) != len(esperado) or any(
        max(abs(x - y) for x, y in zip(a, b)) > .005 for a, b in zip(colores, esperado)
    ):
        raise ValueError(f"Ribete incorrecto en la página {pagina.number + 1} ({bloque or 'sin bloque'}).")
