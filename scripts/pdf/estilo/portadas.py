"""Texto común y verificación de las portadas de TAI."""
from collections import Counter

import fitz

from . import AUTOR, TELEGRAM_GRUPO, WEB_GRUPO

_MM = 72 / 25.4
AZUL = (23 / 255, 74 / 255, 156 / 255)
SUBTITULO = "Material de preparación para TAI"
CREDITO = "Producto colaborativo del grupo TAI AGE"
ENLACES_GRUPO = (("Web del grupo TAI AGE", WEB_GRUPO), ("TAI AGE TELEGRAM", TELEGRAM_GRUPO))
LICENCIA_TITULO = "Licencia del material · CC BY-NC-SA 4.0"
LICENCIA_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
LICENCIA_TEXTO = (
    f"© 2026 {AUTOR}. Se permite compartir, redistribuir y adaptar el material con "
    f"atribución al {AUTOR} y para fines no comerciales. Se prohíbe su comercialización. Al compartir una "
    "adaptación, indica los cambios y usa la misma licencia o una compatible."
)


def _escribir(pagina, caja, texto, tamano, *, fuente="helv", color=(0, 0, 0), alineacion=0):
    if pagina.insert_textbox(caja, texto, fontname=fuente, fontsize=tamano,
                            lineheight=1.35, color=color, align=alineacion) < 0:
        raise ValueError(f"No cabe el texto en la portada: {texto}")


def _enlazar(pagina, caja, texto, url, *, alineacion=0):
    _escribir(pagina, caja, texto, 10, color=AZUL, alineacion=alineacion)
    pagina.insert_link({"kind": fitz.LINK_URI, "from": caja, "uri": url})


def _anadir_subtitulo(pagina, titulo, centro, subtitulo):
    titulos = pagina.search_for(titulo)
    if len(titulos) != 1:
        raise ValueError(f"{titulo}: no se encontró un título único en la portada.")
    fuente = fitz.Font("helv")
    tamano = 12
    ancho = fuente.text_length(subtitulo, fontsize=tamano)
    base = titulos[0].y1 + 4 + fuente.ascender * tamano
    if base - fuente.descender * tamano >= 112 * _MM:
        raise ValueError(f"{titulo}: no hay espacio para el subtítulo antes de la atribución.")
    pagina.insert_text((centro - ancho / 2, base), subtitulo,
                       fontname="helv", fontsize=tamano, color=AZUL)


def decorar_portada(pagina, titulo, con_subtitulo, *, subtitulo=None):
    # Centro del área útil, con márgenes izquierdo y derecho de 25 y 15 mm.
    centro = (pagina.rect.width + 10 * _MM) / 2
    izquierda, derecha = centro - 75 * _MM, centro + 75 * _MM
    if con_subtitulo:
        _anadir_subtitulo(pagina, titulo, centro, subtitulo or SUBTITULO)
    _escribir(pagina, fitz.Rect(izquierda, 112 * _MM, derecha, 122 * _MM),
              CREDITO, 13, fuente="hebo", color=AZUL, alineacion=1)
    for (texto, url), (x0, x1) in zip(ENLACES_GRUPO, ((izquierda, centro), (centro, derecha))):
        _enlazar(pagina, fitz.Rect(x0, 124 * _MM, x1, 132 * _MM), texto, url, alineacion=1)

    _escribir(pagina, fitz.Rect(izquierda, 148 * _MM, derecha, 156 * _MM),
              LICENCIA_TITULO, 11, fuente="hebo", color=AZUL)
    _escribir(pagina, fitz.Rect(izquierda, 156 * _MM, derecha, 180 * _MM), LICENCIA_TEXTO, 10.5)
    _enlazar(pagina, fitz.Rect(izquierda, 181 * _MM, derecha, 190 * _MM), LICENCIA_URL, LICENCIA_URL)


def comprobar_portada(pagina, titulo, con_subtitulo, *, subtitulo=None):
    principal = (titulo, subtitulo or SUBTITULO) if con_subtitulo else (titulo,)
    etiquetas = (texto for texto, _ in ENLACES_GRUPO)
    esperado = "\n".join((*principal, CREDITO, *etiquetas, LICENCIA_TITULO, LICENCIA_TEXTO, LICENCIA_URL))
    contenido = fitz.Rect(0, 0, pagina.rect.width, pagina.rect.height - 15 * _MM)
    if " ".join(pagina.get_text(sort=True, clip=contenido).split()) != " ".join(esperado.split()):
        raise ValueError(f"{titulo}: no se leyó íntegro el texto esperado de la portada.")
    enlaces = Counter(enlace.get("uri") for enlace in pagina.get_links() if contenido.contains(enlace["from"]))
    if enlaces != Counter((WEB_GRUPO, TELEGRAM_GRUPO, LICENCIA_URL)):
        raise ValueError(f"{titulo}: los enlaces de la portada no coinciden con los del grupo y la licencia.")
