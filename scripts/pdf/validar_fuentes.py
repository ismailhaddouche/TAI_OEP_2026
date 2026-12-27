"""Validar el inventario y los formatos fuente sin generar PDF ni instalar dependencias."""
import json
import re
import sys
from urllib.parse import unquote, urlsplit

from .marcado_resumenes import texto_visible
from ..validar_examenes import leer_examenes
from .validar_flashcards import leer_mazos
from .programa import (
    ROOT, CARPETAS_BLOQUES, ROMANOS, TEMAS_POR_BLOQUE, PRACTICE_COUNT,
)
from .cuestionarios import lineas_fuera_de_codigo, leer_json
from .validar_tests import inventario, validar_banco
from .validar_supuestos import leer_supuestos

IMAGEN = re.compile(r'!\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))')


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def rutas_iguales(esperadas, encontradas):
    faltan = sorted(str(p) for p in esperadas - encontradas)
    sobran = sorted(str(p) for p in encontradas - esperadas)
    exigir(not faltan and not sobran,
           f"Inventario incorrecto. Faltan: {faltan}; sobran: {sobran}")


def leer(ruta):
    return ruta.read_text(encoding="utf-8")


def validar_resaltado(lineas, visibles):
    """El rotulador solo puede envolver texto dentro de un párrafo o celda."""
    en_fuentes = False
    for numero, (linea, visible) in enumerate(zip(lineas, visibles), 1):
        if not visible:
            continue
        if linea.startswith("## Fuentes normativas y oficiales"):
            en_fuentes = True
        # Los backticks pueden mostrar etiquetas HTML como código literal.
        texto = re.sub(r"(\x60+).*?\1", "CÓDIGO", linea)
        if not re.search(r"</?mark\b", texto, re.I):
            continue
        prefijo = f"línea {numero}: resaltado"
        exigir(not re.search(r"</?mark\b", re.sub(r"</?mark\b[^>]*>", "", texto, flags=re.I), re.I),
               prefijo + " etiqueta incompleta")
        exigir(not en_fuentes and not re.match(r"^\s*#", texto)
               and not IMAGEN.search(texto), prefijo + " fuera del contenido")
        celdas_markdown = re.split(r"(?<!\\)\|", texto) if texto.startswith("|") else [texto]
        for celda in celdas_markdown:
            estado = None
            for marca in re.finditer(r"</?mark\b[^>]*>", celda, re.I):
                if marca[0] == "<mark>":
                    exigir(estado is None, prefijo + " anidado")
                    estado = marca.end()
                elif marca[0] == "</mark>":
                    exigir(estado is not None and celda[estado:marca.start()].strip(),
                           prefijo + " vacío o cierre sin apertura")
                    estado = None
                else:
                    exigir(False, prefijo + " debe usar etiquetas simples sin atributos")
            exigir(estado is None, prefijo + " sin cierre en el párrafo o celda")


def separar_fuentes_apunte(fuente):
    """Separar la bibliografía final obligatoria sin interpretar encabezados de código."""
    lineas = fuente.splitlines(keepends=True)
    visibles = list(lineas_fuera_de_codigo(fuente.splitlines()))
    encabezados = [i for i, (linea, visible) in enumerate(zip(lineas, visibles))
                   if visible and linea.rstrip() == "## Fuentes normativas y oficiales"]
    exigir(len(encabezados) == 1, "Debe existir un único apartado «Fuentes normativas y oficiales»")
    inicio = encabezados[0]
    exigir(not any(visible and re.match(r"^ {0,3}#{1,6}\s", linea)
                   for linea, visible in zip(lineas[inicio + 1:], visibles[inicio + 1:])),
           "El apartado de fuentes debe ser el último encabezado")
    exigir(any(visible and re.match(r"^ *- \[.+\]\(https?://", linea)
               for linea, visible in zip(lineas[inicio + 1:], visibles[inicio + 1:])),
           "El apartado de fuentes debe contener referencias oficiales")
    return "".join(lineas[:inicio]), "".join(lineas[inicio:])


def validar_apunte(fuente, titulo, bloque):
    lineas = fuente.splitlines()
    exigir(bool(lineas) and lineas[0] == titulo, "Título distinto del programa")
    exigir(next((s for s in lineas[1:] if s.strip()), "") == bloque,
           "Cabecera de bloque incorrecta")
    visibles = list(lineas_fuera_de_codigo(lineas))
    h1 = [s for s, visible in zip(lineas, visibles)
          if visible and re.match(r"^ {0,3}# ", s)]
    exigir(h1 == [titulo], "Debe existir un único H1")
    validar_resaltado(lineas, visibles)
    separar_fuentes_apunte(fuente)


def texto_no_vacio(valor):
    return isinstance(valor, str) and bool(valor.strip())


def validar_resumen(fuente, identificador):
    resumen = json.loads(fuente)
    exigir(isinstance(resumen, dict) and resumen.get("id") == identificador,
           "Identificador de resumen incorrecto")
    exigir(texto_no_vacio(resumen.get("title")), "Título vacío")
    paginas = resumen.get("pages")
    exigir(isinstance(paginas, list) and len(paginas) == 2,
           "Se esperan dos páginas")
    for pagina in paginas:
        exigir(isinstance(pagina, dict) and texto_no_vacio(pagina.get("subtitle")),
               "Subtítulo vacío o página no válida")
        recuadros = pagina.get("cards")
        exigir(isinstance(recuadros, list) and 5 <= len(recuadros) <= 8,
               "Se esperan entre cinco y ocho recuadros por página")
        for recuadro in recuadros:
            exigir(isinstance(recuadro, dict) and texto_no_vacio(recuadro.get("title")),
                   "Recuadro sin título")
            lineas = recuadro.get("lines")
            exigir(isinstance(lineas, list) and bool(lineas)
                   and all(texto_no_vacio(s) for s in lineas),
                   "Recuadro sin líneas de contenido válidas")
            for linea in lineas:
                exigir(texto_no_vacio(texto_visible(linea)), "Marcado sin texto visible")


def validar_imagenes(raiz):
    """Comprobar imágenes de Apuntes y de los campos Markdown de los JSON."""
    recursos = raiz / "recursos" / "imagenes"
    usadas = set()
    errores = []
    apuntes = raiz / "apuntes"
    rutas = sorted(apuntes.glob("bloque-*/tema-*.md"))
    rutas += sorted((apuntes / "tests").glob("*.json"))
    rutas += sorted((apuntes / "practico").glob("*.json"))
    for ruta in rutas:
        try:
            if ruta.suffix == ".json":
                documento = leer_json(ruta)
                campos = [documento.get("statement", "")]
                for q in documento["questions"]:
                    campos.extend([q["prompt"], *q["options"], q["explanation"]])
                lineas = "\n\n".join(campos).splitlines()
            else:
                lineas = leer(ruta).splitlines()
            visibles = list(lineas_fuera_de_codigo(lineas))
            for numero, (linea, visible) in enumerate(zip(lineas, visibles), 1):
                if not visible:
                    continue
                for imagen in IMAGEN.finditer(linea):
                    enlace = imagen[1] or imagen[2]
                    destino = urlsplit(enlace)
                    if destino.scheme or destino.netloc:
                        continue
                    archivo = (ruta.parent / unquote(destino.path)).resolve()
                    if archivo.is_file():
                        usadas.add(archivo)
                    else:
                        errores.append(f"{ruta.relative_to(raiz)}:{numero}: imagen inexistente: {enlace}")
        except (OSError, ValueError, TypeError, KeyError) as exc:
            errores.append(f"{ruta.relative_to(raiz)}: {exc}")
    for archivo in sorted(recursos.rglob("*")):
        if archivo.is_file() and archivo.resolve() not in usadas:
            errores.append(f"{archivo.relative_to(raiz)}: imagen sin referencia en apuntes")
    return errores


def validar(raiz=ROOT):
    """Devuelve incidencias de estructura; no comprueba veracidad ni dificultad."""
    errores = []

    def comprobar(ruta, funcion):
        try:
            funcion()
        except (OSError, ValueError, TypeError, KeyError) as exc:
            errores.append(f"{ruta}: {exc}")

    apuntes = raiz / "apuntes"
    try:
        tests = inventario(raiz)
    except (OSError, ValueError) as exc:
        return [str(exc)]
    identidades = {ruta.name: identidad for ruta, identidad in tests}
    esperados_apuntes, esperados_resumenes = set(), set()
    for b, (carpeta, total) in enumerate(zip(CARPETAS_BLOQUES, TEMAS_POR_BLOQUE), 1):
        for t in range(1, total + 1):
            apunte = apuntes / carpeta / f"tema-{t:02d}.md"
            resumen = apuntes / "resumenes" / f"bloque-{b:02d}" / f"tema-{t:02d}.json"
            esperados_apuntes.add(apunte)
            esperados_resumenes.add(resumen)
            _, titulo_tema, bloque = identidades[f"bloque-{b:02d}-tema-{t:02d}.json"]
            titulo = f"# Tema {t}. {titulo_tema}"
            comprobar(apunte, lambda: validar_apunte(leer(apunte), titulo, f"**{bloque}**"))
            comprobar(resumen, lambda: validar_resumen(leer(resumen), f"{ROMANOS[b-1]}.{t}"))
    comprobar("Apuntes", lambda: rutas_iguales(
        esperados_apuntes, set(apuntes.rglob("*.md"))))
    comprobar("Resúmenes", lambda: rutas_iguales(
        esperados_resumenes, set((apuntes / "resumenes").glob("bloque-*/*.json"))))
    errores.extend(validar_banco(tests))
    comprobar("Supuestos", lambda: leer_supuestos(raiz))
    comprobar("Flashcards", lambda: leer_mazos(raiz))
    comprobar("Exámenes oficiales", lambda: leer_examenes(raiz))
    errores.extend(validar_imagenes(raiz))
    return errores


def main():
    errores = validar()
    if errores:
        print("\n".join(errores), file=sys.stderr)
        return 1
    total = sum(TEMAS_POR_BLOQUE)
    print(f"Fuentes validadas: {total} apuntes, {total} tests con sus explicaciones completas, "
          f"{total} resúmenes, {total} mazos de flashcards, {PRACTICE_COUNT} supuestos con sus claves y "
          f"{len(leer_examenes())} exámenes oficiales.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
