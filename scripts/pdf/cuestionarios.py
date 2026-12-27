"""Formato común de los cuestionarios JSON y su presentación para los PDF."""
from collections import Counter
from html import unescape
import json
import re
import unicodedata
from urllib.parse import unquote, urlsplit

from .programa import ROOT, CARPETAS_BLOQUES, PREGUNTAS_SUPUESTO
CERCA = re.compile(r" {0,3}([~]{3,}|[`]{3,})(.*)")
ENLACE = re.compile(r"(?<!!)\[([^\]\n]+)\]\(\s*(?:<([^>]+)>|([^\s)]+))\)")


def lineas_fuera_de_codigo(lineas):
    """Marcar líneas estructurales; no interpretar títulos o listas dentro de código."""
    cerca = None
    for numero, linea in enumerate(lineas, 1):
        marca = CERCA.fullmatch(linea)
        if cerca is not None:
            if marca and marca[1][0] == cerca[0] and len(marca[1]) >= len(cerca) and not marca[2].strip():
                cerca = None
            yield False
        elif marca:
            if not marca[2].strip():
                raise ValueError(f"línea {numero}: bloque de código sin lenguaje (usar `text` para texto literal)")
            cerca = marca[1]
            yield False
        else:
            yield True
    if cerca is not None:
        raise ValueError("bloque de código sin cierre")


def clave_textual(texto):
    # No normalizar mayúsculas, símbolos ni indentación: pueden alterar código.
    return unicodedata.normalize("NFC", texto)


def validar_reparto_claves(claves, minimo, maximo):
    frecuencias = Counter(claves.values())
    if any(not minimo <= frecuencias[letra] <= maximo for letra in "ABCD"):
        reparto = ", ".join(f"{letra}: {frecuencias[letra]}" for letra in "ABCD")
        raise ValueError(f"reparto de claves fuera de {minimo}–{maximo} por letra ({reparto})")


def anclas_markdown(ruta):
    """Obtener las anclas de GitHub para los encabezados ATX del material."""
    anclas = set()
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    for linea, visible in zip(lineas, lineas_fuera_de_codigo(lineas)):
        titulo = re.fullmatch(r" {0,3}#{1,6}[ \t]+(.+?)\s*", linea) if visible else None
        if titulo is None:
            continue
        texto = re.sub(r"\s+#+$", "", titulo[1])
        texto = ENLACE.sub(r"\1", texto)
        texto = re.sub(r"<[^>]+>", "", texto)
        texto = re.sub(r"(?<!\w)(_+)(\S(?:.*?\S)?)\1(?!\w)", r"\2", texto)
        base = re.sub(r"[^\w -]", "", unicodedata.normalize("NFC", unescape(texto).lower()))
        base = base.strip().replace(" ", "-")
        ancla = base
        sufijo = 1
        while ancla in anclas:
            ancla = f"{base}-{sufijo}"
            sufijo += 1
        anclas.add(ancla)
    return anclas


def validar_enlaces_explicacion(ruta, linea, numero, anclas):
    """Validar los destinos locales e indicar si la línea cita un apartado de apuntes."""
    cita = False
    for enlace in ENLACE.finditer(re.sub(r"(`+).*?\1", "", linea)):
        destino = urlsplit(enlace[2] or enlace[3])
        if destino.scheme or destino.netloc:
            continue
        archivo = (ruta.parent / unquote(destino.path)).resolve() if destino.path else ruta.resolve()
        if not archivo.exists():
            raise ValueError(f"{ruta.name}:{numero}: destino inexistente: {destino.path}")
        if not destino.fragment or archivo.suffix != ".md":
            continue
        if archivo not in anclas:
            anclas[archivo] = anclas_markdown(archivo)
        if unquote(destino.fragment) not in anclas[archivo]:
            raise ValueError(f"{ruta.name}:{numero}: ancla inexistente: {destino.path}#{destino.fragment}")
        cita |= archivo.parent.name in CARPETAS_BLOQUES and archivo.name.startswith("tema-")
    return cita


def leer_json(ruta):
    """Rechazar claves JSON duplicadas, que de otro modo sobrescribirían datos."""
    def objeto(pares):
        resultado = {}
        for clave, valor in pares:
            if clave in resultado:
                raise ValueError(f"Campo JSON duplicado: {clave}")
            resultado[clave] = valor
        return resultado
    return json.loads(ruta.read_text(encoding="utf-8"), object_pairs_hook=objeto)


def texto_valido(valor):
    return isinstance(valor, str) and bool(valor.strip()) and valor == valor.strip()


def explicacion_markdown(pregunta):
    texto = pregunta["explanation"]
    if origen := pregunta.get("origin"):
        texto += (f" · [INAP · {origen['date']} · {origen['type']} {origen['number']}]"
                  f"(../examenes/{origen['exam']}.json).")
    return texto


def validar_preguntas(ruta, preguntas, *, supuesto=False, enunciados_banco=None):
    """Validar la única fuente de enunciado, alternativas, clave y explicación."""
    if not isinstance(preguntas, list):
        raise ValueError("questions debe ser un array")
    cantidad = len(preguntas)
    if (supuesto and cantidad != PREGUNTAS_SUPUESTO) or (not supuesto and cantidad < 100):
        raise ValueError("Número de preguntas incorrecto")
    anclas = {}
    claves = {}
    enunciados = {}
    obligatorios = {"id", "prompt", "options", "answer", "explanation"}
    permitidos = (obligatorios,) if supuesto else (obligatorios, obligatorios | {"origin"})
    for numero, q in enumerate(preguntas, 1):
        try:
            if (not isinstance(q, dict) or set(q) not in permitidos
                or type(q["id"]) is not int or q["id"] != numero):
                raise ValueError("Campos o identificador incorrectos")
            if not texto_valido(q["prompt"]) or not texto_valido(q["explanation"]):
                raise ValueError("Enunciado o explicación vacíos")
            opciones = q["options"]
            if (not isinstance(opciones, list) or len(opciones) != 4
                or not all(texto_valido(o) and "\n" not in o for o in opciones)
                or len(set(map(clave_textual, opciones))) != 4):
                raise ValueError("Se requieren cuatro alternativas distintas")
            if q["answer"] not in ("A", "B", "C", "D"):
                raise ValueError("Clave fuera de A–D")
            claves[numero] = q["answer"]
            huella = clave_textual(q["prompt"])
            # La antigua estructura no distinguía líneas en blanco del prompt.
            huella = "\n".join(l.rstrip() for l in huella.splitlines() if l.strip())
            if huella in enunciados:
                raise ValueError(f"Enunciado repetido de la pregunta {enunciados[huella]}")
            enunciados[huella] = numero
            if enunciados_banco is not None and huella in enunciados_banco:
                anterior, n = enunciados_banco[huella]
                raise ValueError(f"Enunciado repetido en {anterior}, pregunta {n}")
            lineas_prompt = q["prompt"].splitlines()
            for linea, visible in zip(lineas_prompt, lineas_fuera_de_codigo(lineas_prompt)):
                if visible and not supuesto and re.match(r"^ {0,3}#{1,6}\s", linea):
                    raise ValueError("No incluir encabezados estructurales en el enunciado")
            if re.search(r"\]\([^)]*/examenes/tai-l-", q["explanation"]):
                raise ValueError("El origen INAP debe declararse en origin, no duplicarse en explanation")
            lineas = q["explanation"].splitlines()
            cita = False
            for linea, visible in zip(lineas, lineas_fuera_de_codigo(lineas)):
                if visible:
                    if re.match(r"^ {0,3}#{1,6}\s", linea):
                        raise ValueError("No incluir encabezados estructurales en explanation")
                    cita |= validar_enlaces_explicacion(ruta, linea, numero, anclas)
            if not cita:
                raise ValueError("Falta enlace al apartado de Apuntes")
        except (ValueError, KeyError, TypeError) as exc:
            raise ValueError(f"Pregunta {numero}: {exc}") from exc
    n = len(preguntas)
    validar_reparto_claves(claves, 3 if supuesto else (15*n+99)//100,
                          7 if supuesto else (35*n)//100)
    if enunciados_banco is not None:
        enunciados_banco.update((huella, (ruta.name, numero)) for huella, numero in enunciados.items())


def tabla_claves(preguntas, pares):
    """Generar la misma tabla de claves que antes existía como archivo separado."""
    filas = (len(preguntas) + pares - 1) // pares
    def fila(celdas):
        return "| " + " | ".join(celdas) + " |"
    lineas = [fila(["Pregunta", "Respuesta"] * pares), fila(["---:", ":---:"] * pares)]
    for i in range(filas):
        celdas = []
        for j in range(pares):
            n = i + j * filas
            celdas += ([str(preguntas[n]["id"]), preguntas[n]["answer"]]
                       if n < len(preguntas) else ["", ""])
        lineas.append(fila(celdas))
    return "\n".join(lineas) + "\n"


def cuestionario_markdown(documento, *, bloque=None):
    """Materializar Markdown solo para el motor de impresión, no como segunda fuente."""
    supuesto = bloque is None
    if supuesto:
        title = f"Supuesto {documento['id']}. {documento['title']}"
        partes = [f"# {title}", "**Práctico. Tecnología básica y desarrollo de sistemas**",
                  "## 1. Enunciado", documento["statement"], "## 2. Cuestionario"]
    else:
        title = f"Test {documento['id']}. {documento['title']}"
        partes = [f"# {title}", f"**{bloque}**", "## 1. Cuestionario"]
    for q in documento["questions"]:
        n = q["id"]
        inicio = f"### 2.{n}. Pregunta {n}\n\n" if supuesto else f"**{n}.** "
        letras = "ABCD" if supuesto else "abcd"
        partes.append(inicio + q["prompt"] + "\n\n" +
                      "\n".join(f"- {letra}) {opcion}" for letra, opcion in zip(letras,q["options"])))
    return "\n\n".join(partes) + "\n"


def solucionario_markdown(documento, *, supuesto=False):
    titulo = f"Supuesto {documento['id']}. Solucionario" if supuesto else f"Solucionario — Test {documento['id']}"
    return f"# {titulo}\n\n" + tabla_claves(documento["questions"], 2 if supuesto else 4)


def anexo_markdown(ruta, documento, *, supuesto=False):
    if supuesto:
        titulo = f"Anexo explicativo de supuestos · Supuesto {documento['id']}. {documento['title']}"
        enlace = f"[Enunciado y cuestionario]({ruta.name}) · [Solucionario]({ruta.name})"
    else:
        titulo = f"Anexo explicativo de tests · {documento['id']}. {documento['title']}"
        enlace = f"[Cuestionario y solucionario]({ruta.name})"
    partes = [f"# {titulo}", enlace]
    for q in documento["questions"]:
        partes.append(f"## Pregunta {q['id']} · {q['answer']}\n\n{explicacion_markdown(q)}")
    return "\n\n".join(partes) + "\n"
