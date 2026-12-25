#!/usr/bin/env python3
"""Genera y verifica el cuaderno A4 de Resúmenes TAI 2026."""
import argparse
import json
import re
from pathlib import Path
from xml.sax.saxutils import escape

import fitz
from fontTools.ttLib import TTFont as FontFile
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

from .marcado_resumenes import segmentos, texto_visible
from .estilo import AUTOR
from .estilo.cuadricula import Cuadricula, comprobar_cuadricula
from .estilo.pies import comprobar_firma, escribir_firma
from .estilo.portadas import comprobar_portada, decorar_portada
from .estilo.ribetes import comprobar_ribete, pintar_ribete

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "apuntes" / "resumenes"
W, H = A4
MM = 72 / 25.4
LEFT, RIGHT, TOP, BOTTOM = 25 * MM, 15 * MM, 20 * MM, 20 * MM
GAP = 3 * MM
AW = W - LEFT - RIGHT
FONT = "TAISans"
BOLD = "TAIBold"
INK = "#000000"
DATA = "#9B2525"
DISTINCTION = "#126458"
CSS = (ROOT / "recursos" / "estilo.css").read_text(encoding="utf-8")
RED = re.search(r"--tai-rojo:\s*(#[0-9A-Fa-f]{6})", CSS)[1]
BLUE = re.search(r"--tai-azul:\s*(#[0-9A-Fa-f]{6})", CSS)[1]
from .programa import ROMANOS, TEMAS_POR_BLOQUE

BLOCKS = dict(zip(ROMANOS, TEMAS_POR_BLOQUE))
PRIMARY_GLYPHS = set()


def setup_fonts(requested):
    directories = [requested] if requested else [
        Path("/usr/share/fonts/truetype/dejavu"),
        Path("/usr/local/share/fonts"),
        Path.home() / ".local/share/fonts",
        Path.home() / "Library/Fonts",
        Path("/Library/Fonts"),
        Path("C:/Windows/Fonts"),
    ]
    global PRIMARY_GLYPHS
    for parent in directories:
        regular, bold = parent / "DejaVuSans.ttf", parent / "DejaVuSans-Bold.ttf"
        if regular.is_file() and bold.is_file():
            primary = next(
                ((d / "LiberationSans-Regular.ttf", d / "LiberationSans-Bold.ttf")
                 for d in (parent, Path("/usr/share/fonts/truetype/liberation2"),
                           Path("/usr/share/fonts/truetype/liberation"))
                 if (d / "LiberationSans-Regular.ttf").is_file() and (d / "LiberationSans-Bold.ttf").is_file()),
                (regular, bold),
            )
            pdfmetrics.registerFont(TTFont(FONT, str(primary[0])))
            pdfmetrics.registerFont(TTFont(BOLD, str(primary[1])))
            pdfmetrics.registerFont(TTFont("TAIFallback", str(regular)))
            pdfmetrics.registerFont(TTFont("TAIFallbackBold", str(bold)))
            pdfmetrics.registerFontFamily(FONT, normal=FONT, bold=BOLD)
            with FontFile(primary[0]) as font:
                PRIMARY_GLYPHS = set(font.getBestCmap())
            with FontFile(regular) as font:
                return PRIMARY_GLYPHS | set(font.getBestCmap())
    raise ValueError("No se encuentran DejaVuSans.ttf y DejaVuSans-Bold.ttf. Usa --directorio-fuentes.")


def read_topics(glyphs):
    topics = []
    for bi, (bid, block) in enumerate(BLOCKS.items(), 1):
        for number in range(1, block + 1):
            path = BASE / f"bloque-{bi:02}" / f"tema-{number:02}.json"
            topic = json.loads(path.read_text(encoding="utf-8"))
            if topic["id"] != f"{bid}.{number}" or len(topic["pages"]) != 2:
                raise ValueError(f"{path.name}: identificador erróneo o número de páginas distinto de dos")
            strings = [topic["title"]]
            for page in topic["pages"]:
                strings.append(page["subtitle"])
                if not 5 <= len(page["cards"]) <= 8:
                    raise ValueError(f"{topic['id']}: usa entre 5 y 8 recuadros por página")
                for card in page["cards"]:
                    if not card["lines"]:
                        raise ValueError(f"{topic['id']}: recuadro vacío")
                    strings.extend([card["title"], *card["lines"]])
            if not all(isinstance(s, str) and s.strip() for s in strings):
                raise ValueError(f"{topic['id']}: texto vacío o no válido")
            missing = {c for s in strings for c in texto_visible(s) if ord(c) not in glyphs and not c.isspace()}
            if missing:
                raise ValueError(f"{topic['id']}: caracteres no admitidos: {''.join(sorted(missing))}")
            topics.append(topic)
    return topics


def label(c, value, x, y, size=9, font=BOLD, color=INK, right=False):
    c.setFont(font, size)
    c.setFillColor(HexColor(color))
    (c.drawRightString if right else c.drawString)(x, y, value)


def paragraph(s, width, size, color=INK, bold=False, leading=None):
    html_parts = []
    for fragment, emphasis in segmentos(s):
        is_bold = bold or emphasis in ("concepto", "dato")
        fallback = "TAIFallbackBold" if is_bold else "TAIFallback"
        part = "".join(
            escape(ch) if ord(ch) in PRIMARY_GLYPHS or ch.isspace()
            else f'<font name="{fallback}">{escape(ch)}</font>'
            for ch in fragment
        )
        if emphasis == "concepto":
            part = f'<font color="{BLUE}" name="{BOLD}">{part}</font>'
        elif emphasis == "dato":
            part = f'<font color="{DATA}" name="{BOLD}">{part}</font>'
        elif emphasis == "distincion":
            part = f'<font color="{DISTINCTION}"><u>{part}</u></font>'
        html_parts.append(part)
    html = "".join(html_parts)
    style = ParagraphStyle(
        "resumen", fontName=BOLD if bold else FONT, fontSize=size,
        leading=leading or size * 1.38, textColor=HexColor(color),
        splitLongWords=False,
    )
    p = Paragraph(html, style)
    _, height = p.wrap(width, H)
    return p, height


def place(c, measured, x, top):
    p, height = measured
    p.drawOn(c, x, top - height)


def measure(card, width, size, first, title_color=INK, body_color=INK):
    title_size = 13 if first else 12
    title = paragraph(card["title"], width - 20, title_size, title_color, True, title_size * 1.24)
    bullets = [paragraph(s, width - 28, size, body_color) for s in card["lines"]]
    height = 9 + title[1] + 5 + sum(h for _, h in bullets) + (len(bullets) - 1) * 2.5 + 9
    return height, title, bullets


def layouts(k, variety):
    if k == 5:
        return [[1, 2, 2]]
    if k == 6:
        return [[1, 2, 2, 1], [2, 2, 2]]
    if k == 7:
        return [[1, 2, 2, 2], [2, 2, 2, 1]][::(-1 if variety else 1)]
    return [[2, 2, 2, 2]]


def layout(cards, top, variety):
    for size in (11, 10.75, 10.5, 10.25, 10):
        for rows in layouts(len(cards), variety):
            items, i = [], 0
            for row, count in enumerate(rows):
                if count == 1:
                    widths = [AW]
                    height = measure(cards[i], AW, size, i == 0)[0]
                else:
                    a, b = [sum(len(texto_visible(line)) for line in card["lines"]) for card in cards[i:i + 2]]
                    ideal = .62 if a > b * 1.1 else .40 if b > a * 1.1 else .57 if (row + variety) % 2 else .45
                    choices = []
                    for ratio in (ideal, .39, .43, .46, .49, .51, .54, .57, .61):
                        widths = [(AW - GAP) * ratio, (AW - GAP) * (1 - ratio)]
                        h = max(measure(cards[i + j], w, size, i + j == 0)[0] for j, w in enumerate(widths))
                        choices.append((h + abs(ratio - ideal) * 27, h, widths))
                    _, height, widths = min(choices)
                items.append((widths, height))
                i += count
            av = top - BOTTOM - GAP * (len(rows) - 1)
            spare = av - sum(h for _, h in items)
            if spare >= 0:
                weights = [1.32 if j == 0 else .88 if len(ws) == 1 else 1 for j, (ws, _) in enumerate(items)]
                return size, [(ws, h + spare * k / sum(weights)) for (ws, h), k in zip(items, weights)]
    raise ValueError(f"No cabe en una página: {cards[0]['title']}. Acorta el texto o redistribúyelo.")


def draw_card(c, card, x, top, width, height, size, i):
    first = i == 0
    c.setStrokeColor(HexColor(INK))
    c.setLineWidth(.5)
    if first:
        c.saveState()
        c.setFillColor(HexColor("#ABC1DE"))
        c.setFillAlpha(.14)
        c.rect(x, top - height, width, height, fill=1, stroke=0)
        c.restoreState()
    c.rect(x, top - height, width, height, fill=0, stroke=1)
    needed, title, bullets = measure(card, width, size, first, BLUE)
    spare = max(0, height - needed)
    yy = top - 9 - min(5, spare * .13)
    place(c, title, x + 10, yy)
    yy -= title[1] + 5 + min(4, spare * .1)
    step = 2.5 + min(4, spare * .1 / max(1, len(bullets) - 1))
    for bullet in bullets:
        c.setFillColor(HexColor(INK))
        c.circle(x + 11, yy - size * .72, 1.2, fill=1, stroke=0)
        place(c, bullet, x + 18, yy)
        yy -= bullet[1] + step
    if yy + step < top - height + 5:
        raise ValueError(f"Desbordamiento en el recuadro: {card['title']}")


def sheet(c, topic, p, local, global_num):
    label(c, "RESUMEN " + topic["id"], LEFT, H - 11 * MM, 8, "Helvetica")
    title = paragraph(topic["title"], AW, 16, RED, bold=True, leading=24)
    place(c, title, LEFT, H - TOP)
    hy = H - TOP - title[1] - 6
    subtitle = paragraph(p["subtitle"], AW, 13, BLUE, bold=True, leading=18)
    place(c, subtitle, LEFT, hy)
    top = hy - subtitle[1] - 9
    size, rows = layout(p["cards"], top, (global_num + local) % 2)
    i = 0
    for widths, height in rows:
        x = LEFT
        for width in widths:
            draw_card(c, p["cards"][i], x, top, width, height, size, i)
            x += width + GAP
            i += 1
        top -= height + GAP
    label(c, str(global_num), W - RIGHT, 9.5 * MM, 9, "Helvetica", right=True)
    c.showPage()


def cover(c):
    title = "Resúmenes"
    x = LEFT + (AW - pdfmetrics.stringWidth(title, BOLD, 32)) / 2
    label(c, title, x, H - (20 + 65) * MM - 31, 32, BOLD, RED)
    c.showPage()


def verify(path, topics, destinations, nota_portada, dibujar_cuadricula):
    with fitz.open(path) as doc:
        expected = 1 + 2 * len(topics)
        if len(doc) != expected or any(abs(p.rect.width - W) > .1 or abs(p.rect.height - H) > .1 for p in doc):
            raise ValueError("La paginación o el formato A4 no coincide con lo esperado.")
        if doc.metadata["author"] != AUTOR:
            raise ValueError("Autor incorrecto en los metadatos de Resúmenes.")
        for pagina in doc:
            comprobar_firma(pagina)
        if dibujar_cuadricula:
            for i in (0, 1, len(doc) - 1):
                comprobar_cuadricula(doc[i])
        comprobar_ribete(doc[0], None)
        comprobar_portada(doc[0], "Resúmenes", nota_portada)
        # La portada incluye tres enlaces adicionales al del pie.
        if doc.get_toc() or len(doc[0].get_links()) != 4 or any(len(p.get_links()) != 1 for p in doc.pages(1)):
            raise ValueError("Resúmenes contiene un índice o enlaces ajenos a la portada y el pie.")
        for t in topics:
            for i in range(2):
                num = destinations[t["id"]] + i
                pg = doc[num - 1]
                comprobar_ribete(pg, t["id"].split(".")[0])
                lines = [line.strip() for line in pg.get_text().splitlines() if line.strip()]
                pie_numero = fitz.Rect(W - RIGHT - 40 * MM, H - 14 * MM, W - RIGHT + MM, H - 5 * MM)
                if f'RESUMEN {t["id"]}' not in lines or pg.get_text(clip=pie_numero).strip() != str(num):
                    raise ValueError(f'Resumen incompleto o numeración incorrecta: {t["id"]}')
                for b in pg.get_text("blocks"):
                    if b[0] < LEFT - 2 or b[2] > W - RIGHT + 3 or b[1] < 15 or b[3] > H - 12:
                        raise ValueError(f'Texto fuera del margen: {t["id"]}')
        return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directorio-salida", "--salida", type=Path, default=ROOT / "dist")
    parser.add_argument("--directorio-fuentes", type=Path)
    parser.add_argument("--sin-nota-portada", action="store_true", help="Omitir el subtítulo de la portada.")
    parser.add_argument("--sin-cuadricula", action="store_true", help="No dibujar la cuadricula.")
    args = parser.parse_args()
    topics = read_topics(setup_fonts(args.directorio_fuentes))
    args.directorio_salida.mkdir(parents=True, exist_ok=True)
    output = args.directorio_salida / "Resumenes-TAI-2026.pdf"
    pending = output.with_name(".Resumenes-TAI-2026.temporal.pdf")
    dest = {}
    next_page = 2
    for t in topics:
        dest[t["id"]] = next_page
        next_page += len(t["pages"])
    try:
        c = Canvas(str(pending), pagesize=A4, pageCompression=True, invariant=True)
        c.setTitle("Resúmenes")
        c.setAuthor(AUTOR)
        c.setSubject("Resumen por temas para Técnicos Auxiliares de Informática de la AGE")
        cover(c)
        for topic in topics:
            tid = topic["id"]
            for i, p in enumerate(topic["pages"]):
                try:
                    sheet(c, topic, p, i, dest[tid] + i)
                except ValueError as exc:
                    raise ValueError(f"{tid}, página {i+1}: {exc}") from exc
        c.save()
        with fitz.open(pending) as doc, Cuadricula() as cuadricula:
            for pagina in doc:
                if not args.sin_cuadricula:
                    cuadricula.aplicar(pagina)
                escribir_firma(pagina)
            decorar_portada(doc[0], "Resúmenes", not args.sin_nota_portada)
            for topic in topics:
                inicio = dest[topic["id"]] - 1
                bloque = topic["id"].split(".")[0]
                for i in range(len(topic["pages"])):
                    pintar_ribete(doc[inicio + i], bloque)
            doc.saveIncr()
        total = verify(pending, topics, dest, nota_portada=not args.sin_nota_portada,
                    dibujar_cuadricula=not args.sin_cuadricula)
        pending.replace(output)
    finally:
        pending.unlink(missing_ok=True)
    print(f"PDF verificado: {output} | {total} páginas A4 | {len(topics)} resúmenes | 2 páginas por tema, sin índice")


if __name__ == "__main__":
    main()
