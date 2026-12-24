"""Validar y leer el archivo histórico de cuestionarios oficiales (sin dependencias)."""
import json
import re
from datetime import date
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
LETRAS = frozenset("abcd")
PNG = b"\x89PNG\r\n\x1a\n"


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def texto(valor):
    return isinstance(valor, str) and bool(valor.strip())


def entero(valor):
    return type(valor) is int


def pagina(valor):
    return entero(valor) and valor > 0


def validar_imagenes(imagenes, raiz, identificador, usadas, *, parrafos=None, paginas=None):
    exigir(isinstance(imagenes, list), "Lista de imágenes no válida")
    opciones = set()
    for imagen in imagenes:
        exigir(isinstance(imagen, dict), "Referencia de imagen no válida")
        ruta = imagen.get("ruta")
        ubicacion = imagen.get("ubicacion")
        exigir(texto(ruta) and texto(imagen.get("descripcion"))
               and pagina(imagen.get("pagina")), "Metadatos de imagen incompletos")
        exigir(isinstance(ubicacion, str)
               and ubicacion in ("enunciado", *(f"opcion_{l}" for l in LETRAS)),
               "Ubicación de imagen no válida")
        relativa = PurePosixPath(ruta)
        exigir(not relativa.is_absolute() and ".." not in relativa.parts
               and "\\" not in ruta and relativa.as_posix() == ruta
               and relativa.parts[:3] == ("recursos", "examenes", identificador)
               and len(relativa.parts) > 3 and relativa.suffix.lower() == ".png",
               f"Ruta de imagen no válida: {ruta}")
        archivo = raiz / ruta
        exigir(archivo.is_file() and not archivo.is_symlink()
               and archivo.resolve().is_relative_to((raiz / "recursos/examenes" / identificador).resolve()),
               f"Imagen inexistente o externa al examen: {ruta}")
        with archivo.open("rb") as imagen_png:
            exigir(imagen_png.read(len(PNG)) == PNG, f"Captura PNG no válida: {ruta}")
        usadas.add(archivo.resolve())
        if parrafos is not None:
            indice = imagen.get("despues_de_parrafo")
            exigir(ubicacion == "enunciado" and entero(indice)
                   and 1 <= indice <= parrafos, "Posición de imagen en el supuesto no válida")
        if paginas is not None:
            exigir(imagen["pagina"] in paginas, "Imagen fuera de las páginas de la pregunta")
        opciones.add(ubicacion)
    return opciones


def validar_preguntas(preguntas, total, raiz, identificador, usadas):
    exigir(isinstance(preguntas, list) and len(preguntas) == total,
           f"Se esperan {total} preguntas")
    for numero, pregunta in enumerate(preguntas, 1):
        try:
            exigir(isinstance(pregunta, dict) and entero(pregunta.get("numero"))
                   and pregunta["numero"] == numero, "Numeración incorrecta")
            exigir(texto(pregunta.get("enunciado")), "Enunciado vacío")
            alternativas = pregunta.get("opciones")
            exigir(isinstance(alternativas, dict) and set(alternativas) == LETRAS
                   and all(isinstance(v, str) for v in alternativas.values()), "Alternativas A-D incorrectas")
            paginas = pregunta.get("paginas")
            exigir(isinstance(paginas, list) and paginas and all(pagina(p) for p in paginas)
                   and paginas == sorted(set(paginas)), "Páginas de origen incorrectas")
            opciones_imagen = validar_imagenes(pregunta.get("imagenes"), raiz, identificador, usadas,
                                                paginas=paginas)
            exigir(all(texto(v) or f"opcion_{k}" in opciones_imagen for k, v in alternativas.items()),
                   "Alternativa sin texto ni imagen")
            anulada, respuesta = pregunta["anulada"], pregunta["respuesta"]
            exigir(type(anulada) is bool
                   and (respuesta is None if anulada else isinstance(respuesta, str) and respuesta in LETRAS),
                   "Clave definitiva y anulación incoherentes")
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"Pregunta {numero}: {exc}") from exc


def validar_parte(parte, total, raiz, identificador, usadas):
    exigir(isinstance(parte, dict), "Parte incorrecta")
    validar_preguntas(parte.get("preguntas"), total, raiz, identificador, usadas)
    try:
        validar_preguntas(parte.get("reservas"), 5, raiz, identificador, usadas)
    except ValueError as exc:
        raise ValueError(f"Reservas: {exc}") from exc
    # El examen debe conservar suficientes reservas válidas para reemplazar
    # las anulaciones de preguntas ordinarias.
    anuladas = sum(p["anulada"] for p in parte["preguntas"])
    reservas_validas = sum(not p["anulada"] for p in parte["reservas"])
    exigir(anuladas <= reservas_validas, "Las reservas válidas no cubren las anulaciones")


def validar_examen(examen, ruta, raiz, usadas):
    exigir(isinstance(examen, dict), "El examen debe ser un objeto JSON")
    identificador = examen.get("id")
    exigir(isinstance(identificador, str) and identificador == ruta.stem
           and re.fullmatch(r"tai-l-\d{4}(?:-[a-z0-9]+)*", identificador), "Identificador no válido")
    exigir(texto(examen.get("titulo")) and texto(examen.get("convocatoria")), "Metadatos del examen incompletos")
    exigir(isinstance(examen.get("fecha_examen"), str), "Fecha de examen ausente")
    fecha = date.fromisoformat(examen["fecha_examen"])
    exigir(fecha.isoformat() == examen["fecha_examen"] and identificador.split("-")[2] == str(fecha.year),
           "Fecha e identificador incoherentes")
    modelo = examen.get("modelo")
    exigir("modelo" in examen and (modelo is None or texto(modelo)), "Modelo no válido")
    oep = examen.get("ofertas_empleo_publico")
    exigir(isinstance(oep, list) and oep and all(entero(n) and 1900 <= n <= fecha.year for n in oep)
           and oep == sorted(set(oep)), "Ofertas de empleo público incorrectas")
    fuente = examen.get("fuente")
    exigir(isinstance(fuente, dict) and fuente.get("estado_plantilla") == "definitiva"
           and all(texto(fuente.get(k)) for k in ("cuestionario", "plantilla")),
           "Falta el cuestionario o la plantilla definitiva")
    for tipo in ("cuestionario", "plantilla"):
        url = urlsplit(fuente[f"url_{tipo}"])
        exigir(url.scheme == "https" and url.netloc == "sede.inap.gob.es" and bool(url.path),
               f"URL oficial del {tipo} incorrecta")
        exigir(isinstance(fuente.get(f"sha256_{tipo}"), str)
               and re.fullmatch(r"[a-f0-9]{64}", fuente[f"sha256_{tipo}"]), f"Huella del {tipo} no válida")

    try:
        validar_parte(examen["primera_parte"], 80, raiz, identificador, usadas)
    except ValueError as exc:
        raise ValueError(f"Primera parte: {exc}") from exc
    supuestos = examen.get("supuestos")
    exigir(isinstance(supuestos, list) and len(supuestos) == 2, "Se esperan los dos supuestos")
    for n, caso in enumerate(supuestos, 1):
        try:
            exigir(isinstance(caso, dict) and entero(caso.get("numero")) and caso["numero"] == n
                   and entero(caso.get("bloque")) and caso["bloque"] == n + 2,
                   "Identificación de supuesto incorrecta")
            exigir(texto(caso.get("titulo")) and texto(caso.get("enunciado")), "Enunciado de supuesto incompleto")
            validar_imagenes(caso.get("imagenes"), raiz, identificador, usadas,
                              parrafos=len(caso["enunciado"].split("\n\n")))
            contextos = caso.get("contextos")
            exigir(isinstance(contextos, list), "Contextos del supuesto incorrectos")
            for contexto in contextos:
                exigir(isinstance(contexto, dict) and entero(contexto.get("antes_de_pregunta"))
                       and 1 <= contexto["antes_de_pregunta"] <= 20
                       and texto(contexto.get("texto")) and pagina(contexto.get("pagina")),
                       "Contexto intercalado incorrecto")
            validar_parte(caso, 20, raiz, identificador, usadas)
        except (ValueError, KeyError) as exc:
            raise ValueError(f"Supuesto {n}: {exc}") from exc


def leer_examenes(raiz=ROOT):
    """Descubrir y validar los JSON y todas sus capturas; devolverlos sin modificarlos."""
    raiz = Path(raiz)
    carpeta = raiz / "apuntes/examenes"
    rutas = sorted(carpeta.glob("*.json"))
    exigir(bool(rutas), "Archivo de exámenes vacío")
    usadas = set()
    examenes = []
    for ruta in rutas:
        try:
            examen = json.loads(ruta.read_text(encoding="utf-8"))
            validar_examen(examen, ruta, raiz, usadas)
            examenes.append(examen)
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"{ruta.relative_to(raiz)}: {exc}") from exc
    capturas = {ruta.resolve() for ruta in (raiz / "recursos/examenes").rglob("*") if ruta.is_file()}
    exigir(capturas == usadas, f"Capturas sin referencia: {sorted(str(p.relative_to(raiz)) for p in capturas - usadas)}")
    return sorted(examenes, key=lambda e: (e["fecha_examen"], e["id"]), reverse=True)


if __name__ == "__main__":
    examenes = leer_examenes()
    print(f"{len(examenes)} exámenes oficiales validados con sus claves y capturas.")
