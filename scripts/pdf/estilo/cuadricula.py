"""Papel cuadriculado vectorial común a todos los PDF de TAI."""
import fitz

MM = 72 / 25.4
PASO = 5 * MM
GRIS = (238 / 255,) * 3


class Cuadricula:
    """Reutiliza una sola cuadrícula vectorial por tamaño de hoja."""
    def __init__(self):
        self._fondos = {}

    def __enter__(self):
        return self

    def __exit__(self, *_):
        for fondo in self._fondos.values():
            fondo.close()
        self._fondos.clear()

    def aplicar(self, pagina):
        rect = pagina.rect
        medida = (rect.width, rect.height)
        if medida not in self._fondos:
            fondo = self._fondos[medida] = fitz.open()
            hoja = fondo.new_page(width=rect.width, height=rect.height)
            lineas = hoja.new_shape()
            # La retícula comienza en el borde y se corta al llegar al otro.
            for i in range(int(rect.width / PASO) + 1):
                x = i * PASO
                lineas.draw_line((x, 0), (x, rect.height))
            for i in range(int(rect.height / PASO) + 1):
                y = i * PASO
                lineas.draw_line((0, y), (rect.width, y))
            lineas.finish(color=GRIS, width=.45)
            lineas.commit()
        pagina.show_pdf_page(rect, self._fondos[medida], 0, overlay=False)


def comprobar_cuadricula(pagina):
    """Comprueba en el renderizado que el fondo llega a las cuatro esquinas."""
    w, h = pagina.rect.width, pagina.rect.height
    for x, y in ((PASO, 8 * MM), (40 * PASO, 8 * MM),
                 (PASO, h - 8 * MM), (40 * PASO, h - 8 * MM)):
        clip = fitz.Rect(x - 1.5, y - 2, x + 1.5, y + 2)
        pixels = pagina.get_pixmap(matrix=fitz.Matrix(3, 3), clip=clip, colorspace=fitz.csGRAY, alpha=False).samples
        if not pixels or min(pixels) > 246 or max(pixels) < 253:
            raise ValueError(f"No se ve la cuadrícula en el margen exterior de la página {pagina.number + 1}.")
