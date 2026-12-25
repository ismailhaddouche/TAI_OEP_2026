#!/usr/bin/env python3
"""Generar el PDF de flashcards: una pregunta y una respuesta en páginas consecutivas."""
import argparse
from pathlib import Path

import fitz
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen.canvas import Canvas

from .estilo import AUTOR
from .estilo.pies import escribir_firma, comprobar_firma
from .estilo.portadas import decorar_portada, comprobar_portada
from .estilo.ribetes import COLORES, pintar_ribete, comprobar_ribete
from .resumenes import setup_fonts
from .validar_flashcards import ROOT, leer_mazos

W, H = A4
MM = 72 / 25.4
LEFT, RIGHT = 25 * MM, 15 * MM
WIDTH = W - LEFT - RIGHT
CENTER = LEFT + WIDTH / 2
WHITE = "#FFFFFF"
GREEN = "#DDF2E3"
INK = "#16251C"
MUTED = "#3D5547"
REGULAR, BOLD = "TAIFallback", "TAIFallbackBold"
OUTPUT = "Flashcards-TAI-2026.pdf"


def normalizar(texto):
    return " ".join(texto.split())


def colocar(c, texto, y, size, font, color, ancho=WIDTH, alto_max=115 * MM):
    # Texto plano: no interpretar etiquetas, entidades, operadores ni comandos.
    lineas, actual = [], ""
    for palabra in texto.split():
        if pdfmetrics.stringWidth(palabra, font, size) > ancho:
            return False
        candidata = f"{actual} {palabra}" if actual else palabra
        if pdfmetrics.stringWidth(candidata, font, size) > ancho:
            lineas.append(actual)
            actual = palabra
        else:
            actual = candidata
    if actual:
        lineas.append(actual)
    ascenso, descenso = pdfmetrics.getAscentDescent(font, size)
    interlineado = size * 1.28
    alto = (len(lineas) - 1) * interlineado + ascenso - descenso
    if not lineas or alto > alto_max:
        return False
    c.setFont(font, size)
    c.setFillColor(HexColor(color))
    base = y + alto / 2 - ascenso
    for linea in lineas:
        c.drawCentredString(CENTER, base, linea)
        base -= interlineado
    return True

def lado(c, mazo, flashcard, reverso, numero):
    c.setFillColor(HexColor(GREEN if reverso else WHITE))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    bloque = mazo["id"].split(".")[0]
    c.setFillColor(HexColor(COLORES[bloque]))
    c.setFont(BOLD, 11)
    c.drawString(LEFT, H - 15 * MM, f"TEMA {mazo['id']}")
    c.setFillColor(HexColor(MUTED))
    c.setFont(REGULAR, 10)
    c.drawRightString(W - RIGHT, H - 15 * MM, f"FLASHCARD {flashcard['id']:02d}/100")
    titulo = mazo["title"]
    if not any(colocar(c, titulo, H - 31 * MM, size, REGULAR, MUTED, alto_max=26 * MM)
               for size in (11, 10, 9)):
        raise ValueError(f"{mazo['id']}: título demasiado largo")
    c.setStrokeColor(HexColor("#A7B9AD" if reverso else "#CED8D0"))
    c.setLineWidth(.6)
    c.line(LEFT, H - 50 * MM, W - RIGHT, H - 50 * MM)
    c.setFillColor(HexColor("#126458" if reverso else MUTED))
    c.setFont(BOLD, 13)
    c.drawCentredString(CENTER, H - 77 * MM, "RESPUESTA" if reverso else "PREGUNTA")
    texto = flashcard["back" if reverso else "front"]
    tamanos = range(40 if reverso else 27, 15, -1)
    if not any(colocar(c, texto, H / 2, size, BOLD if reverso else REGULAR, INK)
               for size in tamanos):
        raise ValueError(f"{mazo['id']}/{flashcard['id']}: texto no cabe en una página")
    c.setFillColor(HexColor(MUTED))
    c.setFont(REGULAR, 9)
    c.drawRightString(W - RIGHT, 9.5 * MM, str(numero))
    c.showPage()


def verificar(path, mazos, destinos, con_subtitulo):
    esperado = 1 + 2 * sum(len(m["flashcards"]) for m in mazos)
    with fitz.open(path) as doc:
        if len(doc) != esperado or doc.metadata["author"] != AUTOR:
            raise ValueError("Número de páginas o autor incorrecto")
        comprobar_portada(doc[0], "Flashcards", con_subtitulo)
        comprobar_firma(doc[0])
        comprobar_ribete(doc[0], None)
        toc = doc.get_toc()
        if [(e[1], e[2]) for e in toc if e[0] == 2] != [
            (f"{m['id']}. {m['title']}", destinos[m["id"]]) for m in mazos
        ]:
            raise ValueError("Marcadores de tema incorrectos")
        numero = 2
        for mazo in mazos:
            bloque = mazo["id"].split(".")[0]
            for flashcard in mazo["flashcards"]:
                for reverso in (False, True):
                    p = doc[numero - 1]
                    if abs(p.rect.width - W) > .1 or abs(p.rect.height - H) > .1:
                        raise ValueError(f"Formato incorrecto en página {numero}")
                    comprobar_firma(p)
                    comprobar_ribete(p, bloque)
                    fondo = HexColor(GREEN if reverso else WHITE)
                    rgb = (fondo.red, fondo.green, fondo.blue)
                    fondos = [d["fill"] for d in p.get_drawings()
                              if d.get("fill") and max(abs(x - y) for x, y in zip(d["rect"], p.rect)) < .2]
                    if not any(max(abs(x - y) for x, y in zip(f, rgb)) < .005 for f in fondos):
                        raise ValueError(f"Fondo incorrecto en página {numero}")
                    zona = fitz.Rect(LEFT - 2, 83 * MM, W - RIGHT + 2, 216 * MM)
                    texto = normalizar(p.get_text(clip=zona))
                    if texto != normalizar(flashcard["back" if reverso else "front"]):
                        raise ValueError(f"Contenido incorrecto: {mazo['id']}/{flashcard['id']} página {numero}: {texto!r}")
                    cabecera = p.get_text(clip=fitz.Rect(0, 0, W, 82 * MM))
                    if (("RESPUESTA" if reverso else "PREGUNTA") not in cabecera
                            or f"TEMA {mazo['id']}" not in cabecera
                            or f"FLASHCARD {flashcard['id']:02d}/100" not in cabecera):
                        raise ValueError(f"Lado incorrecto en página {numero}")
                    numero += 1
        return esperado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directorio-salida", "--salida", type=Path, default=ROOT / "dist")
    parser.add_argument("--directorio-fuentes", type=Path)
    parser.add_argument("--sin-nota-portada", action="store_true")
    parser.add_argument("--sin-cuadricula", action="store_true",
                        help="Compatibilidad: las flashcards siempre tienen fondo liso.")
    args = parser.parse_args()
    setup_fonts(args.directorio_fuentes)
    mazos = leer_mazos()
    # La fuente DejaVu Sans se usa en ambos lados para conservar símbolos técnicos.
    from fontTools.ttLib import TTFont as FontFile
    for fuente in (REGULAR, BOLD):
        with FontFile(pdfmetrics.getFont(fuente).face.filename) as f:
            disponibles = set(f.getBestCmap())
        for mazo in mazos:
            textos = [mazo["title"]] + [t[k] for t in mazo["flashcards"] for k in ("front", "back")]
            faltan = {ch for s in textos for ch in s if not ch.isspace() and ord(ch) not in disponibles}
            if faltan:
                raise ValueError(f"{mazo['id']}: caracteres sin glifo: {''.join(sorted(faltan))}")
    args.directorio_salida.mkdir(parents=True, exist_ok=True)
    output = args.directorio_salida / OUTPUT
    pending = output.with_name(".Flashcards-TAI-2026.temporal.pdf")
    destinos = {}
    con_subtitulo = not args.sin_nota_portada
    try:
        c = Canvas(str(pending), pagesize=A4, pageCompression=True, invariant=True)
        c.setTitle("Flashcards")
        c.setAuthor(AUTOR)
        c.setSubject("3.400 flashcards de repaso TAI AGE: preguntas y respuestas")
        c.setFillColor(HexColor("#9B2525"))
        c.setFont(BOLD, 32)
        c.drawCentredString(CENTER, H - 85 * MM - 31, "Flashcards")
        c.showPage()
        numero, anterior = 2, None
        for mazo in mazos:
            tid = mazo["id"]
            bloque = tid.split(".")[0]
            destinos[tid] = numero
            c.bookmarkPage(tid)
            if bloque != anterior:
                c.addOutlineEntry(f"Bloque {bloque}", tid, level=0, closed=True)
                anterior = bloque
            c.addOutlineEntry(f"{tid}. {mazo['title']}", tid, level=1)
            for flashcard in mazo["flashcards"]:
                for reverso in (False, True):
                    lado(c, mazo, flashcard, reverso, numero)
                    numero += 1
        c.save()
        with fitz.open(pending) as doc:
            decorar_portada(doc[0], "Flashcards", con_subtitulo)
            escribir_firma(doc[0])
            for mazo in mazos:
                inicio = destinos[mazo["id"]] - 1
                bloque = mazo["id"].split(".")[0]
                for i in range(2 * len(mazo["flashcards"])):
                    p = doc[inicio + i]
                    pintar_ribete(p, bloque)
                    escribir_firma(p)
            doc.saveIncr()
        paginas = verificar(pending, mazos, destinos, con_subtitulo)
        pending.replace(output)
    finally:
        pending.unlink(missing_ok=True)
    print(f"PDF verificado: {output} | {paginas} páginas A4 | {len(mazos)} temas")


if __name__ == "__main__":
    main()
