"""Firma uniforme en el pie de página de los PDF de TAI."""
import fitz

FIRMA = "ISMAILHADDOUCHERHALI @PERDIDO"
_MM = 72 / 25.4


def _caja(pagina):
    w, h = pagina.rect.width, pagina.rect.height
    return fitz.Rect(25 * _MM, h - 13 * _MM, w - 45 * _MM, h - 6 * _MM)


def escribir_firma(pagina, firma=FIRMA):
    if firma:
        resto = pagina.insert_textbox(_caja(pagina), firma, fontsize=9, fontname="helv", color=(.35,) * 3)
        if resto < 0:
            raise ValueError(f"No cabe la firma en el pie de la página {pagina.number + 1}.")


def comprobar_firma(pagina, firma=FIRMA):
    caja = _caja(pagina)
    zona = fitz.Rect(caja.x0 - 1, caja.y0 - 1, caja.x1 + 1, caja.y1 + 1)
    if " ".join(pagina.get_text(clip=zona).split()) != " ".join(firma.split()):
        raise ValueError(f"Firma incorrecta en el pie de la página {pagina.number + 1}.")
