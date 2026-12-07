"""Texto común y verificación de las portadas de TAI."""
import fitz

_MM = 72 / 25.4
TIPOS = {
    "Apuntes": "apuntes",
    "Resúmenes": "esquemas",
    "Test": "tests",
    "Supuestos prácticos": "supuestos prácticos",
}
SUBTITULO = "Diseñado para el supuesto de Desarrollo"
RECOMENDACION = (
    "Si puedes permitírtelo, los apuntes de Carlos Velilla son mucho mejores que estos. "
    "Yo estudio con ellos porque están más condensados, son más precisos y van más al grano. "
    "Los apuntes de Carlos son los únicos apuntes actualizados hechos sin IA y con mucho cariño. "
    "Si no, aquí tienes este recurso libre y gratuito, que espero que te sirva de ayuda."
)
NOTA = (
    "Estos {tipo} han sido realizados por un español de origen marroquí y de familia musulmana. "
    "Es muy probable que recientemente hayas votado en contra de muchos de sus derechos.\n\n"
    "A pesar de ello, quiere compartirlos con todos sus compatriotas. Aunque tú lo consideres "
    "un delincuente invasor, él se considera un español orgulloso de serlo y se siente igual de "
    "orgulloso de sus compatriotas españoles, sea cual sea su sexo, origen o confesión.\n\n"
    "Por favor, seas más liberal o más conservador en tus valores, di no al racismo y a la xenofobia."
)


LICENCIA_TITULO = "Licencia del material: CC BY-NC-SA 4.0"
LICENCIA_URL = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
LICENCIA_TEXTO = (
    "© 2026 Ismail Haddouche Rhali (@PERDIDO). El material original de este volumen "
    "se ofrece bajo esta licencia. Se permite compartir y adaptar para fines no "
    "comerciales, con atribución. Al compartir una adaptación, indica los cambios y "
    "usa la misma licencia o una compatible."
)


def texto_portada(titulo):
    return NOTA.format(tipo=TIPOS[titulo])


def _escribir(pagina, titulo, texto, superior, inferior, fondo, borde):
    # Centro de la caja común: márgenes de 25 mm a la izquierda y 15 mm a la derecha.
    centro = (pagina.rect.width + 10 * _MM) / 2
    ancho = 150 * _MM
    caja = fitz.Rect(centro - ancho / 2, superior * _MM, centro + ancho / 2, inferior * _MM)
    forma = pagina.new_shape()
    resto = forma.insert_textbox(caja, texto, fontname="helv",
                                fontsize=11, lineheight=1.5, color=(0, 0, 0))
    if resto < 0:
        raise ValueError(f"{titulo}: la nota no cabe en la portada.")
    margen = 5 * _MM
    recuadro = fitz.Rect(caja.x0 - margen, caja.y0 - margen,
                         caja.x1 + margen, caja.y1 - resto + margen)
    pagina.draw_rect(recuadro, color=borde, fill=fondo, width=0.8, fill_opacity=0.78)
    forma.commit()


def _anadir_nota(pagina, titulo):
    titulos = pagina.search_for(titulo)
    if len(titulos) != 1:
        raise ValueError(f"{titulo}: no se encontró un título único en la portada.")
    fuente = fitz.Font("helv")
    tamano = 12
    centro = (pagina.rect.width + 10 * _MM) / 2
    ancho = fuente.text_length(SUBTITULO, fontsize=tamano)
    base = titulos[0].y1 + 4 + fuente.ascender * tamano
    if base - fuente.descender * tamano >= 107 * _MM:
        raise ValueError(f"{titulo}: no hay espacio para el subtítulo antes del recuadro.")
    pagina.insert_text((centro - ancho / 2, base), SUBTITULO, fontname="helv",
                       fontsize=tamano, color=(0.13, 0.26, 0.40))
    _escribir(pagina, titulo, RECOMENDACION, 36, 73,
              fondo=(0.89, 0.94, 0.98), borde=(0.60, 0.72, 0.82))
    _escribir(pagina, titulo, texto_portada(titulo), 112, 210,
              fondo=(0.99, 0.95, 0.87), borde=(0.81, 0.72, 0.55))


def decorar_portada(pagina, titulo, con_nota):
    if con_nota:
        _anadir_nota(pagina, titulo)
    centro = (pagina.rect.width + 10 * _MM) / 2
    lado = 75 * _MM
    encabezado = fitz.Rect(centro - lado, 220 * _MM, centro + lado, 228 * _MM)
    if pagina.insert_textbox(encabezado, LICENCIA_TITULO, fontname="hebo",
                            fontsize=11, color=(0.13, 0.26, 0.40)) < 0:
        raise ValueError(f"{titulo}: no cabe el encabezado de la licencia.")
    caja = fitz.Rect(centro - lado, 228 * _MM, centro + lado, 252 * _MM)
    if pagina.insert_textbox(caja, LICENCIA_TEXTO, fontname="helv",
                            fontsize=10.5, lineheight=1.35) < 0:
        raise ValueError(f"{titulo}: la licencia no cabe en la portada.")
    enlace = fitz.Rect(centro - lado, 254 * _MM, centro + lado, 264 * _MM)
    if pagina.insert_textbox(enlace, LICENCIA_URL, fontname="helv",
                            fontsize=10, color=(0.13, 0.26, 0.40)) < 0:
        raise ValueError(f"{titulo}: no cabe el enlace de la licencia.")
    pagina.insert_link({"kind": fitz.LINK_URI, "from": enlace, "uri": LICENCIA_URL})


def comprobar_portada(pagina, titulo, con_nota):
    principal = (RECOMENDACION, titulo, SUBTITULO, texto_portada(titulo)) if con_nota else (titulo,)
    esperado = "\n".join((*principal, LICENCIA_TITULO, LICENCIA_TEXTO, LICENCIA_URL))
    contenido = fitz.Rect(0, 0, pagina.rect.width, pagina.rect.height - 15 * _MM)
    if " ".join(pagina.get_text(sort=True, clip=contenido).split()) != " ".join(esperado.split()):
        raise ValueError(f"{titulo}: no se leyó íntegro el texto esperado de la portada.")
    if not any(enlace.get("uri") == LICENCIA_URL for enlace in pagina.get_links()):
        raise ValueError(f"{titulo}: falta el enlace a la licencia.")
