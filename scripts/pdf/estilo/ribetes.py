"""Ribete superior compartido por los PDF de estudio de TAI."""
import re

import fitz

from . import COLORES_BLOQUES as COLORES

_MM = 72 / 25.4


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


def _segmentos(pagina, bloque):
    """Dividir la franja en partes iguales para una modalidad de dos bloques."""
    if bloque is None:
        return []
    bloques = (bloque,) if isinstance(bloque, str) else tuple(bloque)
    if len(bloques) not in (1, 2) or len(set(bloques)) != len(bloques):
        raise ValueError(f"Ribete inválido: {bloque}")
    rect = _rect(pagina)
    ancho = rect.width / len(bloques)
    return [(fitz.Rect(rect.x0 + i * ancho, rect.y0, rect.x0 + (i + 1) * ancho, rect.y1),
             _rgb(b)) for i, b in enumerate(bloques)]


def pintar_ribete(pagina, bloque):
    for rect, color in _segmentos(pagina, bloque):
        pagina.draw_rect(rect, color=None, fill=color, overlay=True)


def comprobar_ribete(pagina, bloque):
    esperado = _segmentos(pagina, bloque)
    # Detectar tanto la franja completa como las dos mitades.
    geometria = [rect for rect, _ in _segmentos(pagina, "I") + _segmentos(pagina, ("II", "III"))]
    encontrados = []
    for dibujo in pagina.get_drawings(extended=False):
        if dibujo.get("fill") and any(
            max(abs(x - y) for x, y in zip(dibujo["rect"], rect)) < .2 for rect in geometria
        ):
            encontrados.append((dibujo["rect"], dibujo["fill"]))
    if len(encontrados) != len(esperado) or any(
        max(abs(x - y) for x, y in zip(r1, r2)) > .2
        or max(abs(x - y) for x, y in zip(c1, c2)) > .005
        for (r1, c1), (r2, c2) in zip(encontrados, esperado)
    ):
        raise ValueError(f"Ribete incorrecto en la página {pagina.number + 1} ({bloque or 'sin bloque'}).")
