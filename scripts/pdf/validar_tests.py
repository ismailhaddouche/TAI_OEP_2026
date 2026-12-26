"""Validar el banco Markdown de tests sin dependencias de exportación."""
from collections import Counter
from html import unescape
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

from .programa import CARPETAS_BLOQUES, TEMAS_POR_BLOQUE


ROOT = Path(__file__).resolve().parents[2]
ROMANOS = ("I", "II", "III", "IV")
NOMBRE = re.compile(r"bloque-(\d{2})-tema-(\d{2})\.md")
PREGUNTA = re.compile(r"\*\*(\d+)\.\*\*(?:[ \t]+(.*))?")
OPCION = re.compile(r"- ([a-d])\)(?:[ \t]+(.*))?")
CERCA = re.compile(r" {0,3}([~]{3,}|[`]{3,})(.*)")
CABECERA = ["Pregunta", "Respuesta"] * 4
SEPARADOR = ["---:", ":---:"] * 4
ORIGEN_INAP = re.compile(
    r"\[INAP · (\d{4}-\d{2}-\d{2}) · (pregunta|reserva) (\d+)\]"
    r"\(\.\./\.\./examenes/(tai-l-[a-z0-9-]+)\.json\)"
)
PREGUNTA_ANEXO = re.compile(r"## Pregunta ([1-9]\d*) · ([A-D])")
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


def celdas(linea):
    linea = linea.strip()
    if not (linea.startswith("|") and linea.endswith("|")):
        raise ValueError("el solucionario debe contener una sola tabla de claves")
    return [valor.strip() for valor in linea[1:-1].split("|")]


def leer_programa(raiz=ROOT):
    """Obtener títulos literales del programa canónico, sin modificarlo."""
    identidades = {}
    bloque = 0
    rotulo = ""
    for linea in (raiz / "skills" / "contenido.md").read_text(encoding="utf-8").splitlines():
        grupo = re.fullmatch(r"## (I|II|III|IV)\. (\S.*)", linea)
        if grupo:
            bloque = ROMANOS.index(grupo[1]) + 1
            rotulo = f"**Bloque {grupo[1]}. {grupo[2]}**"
        tema = re.fullmatch(r"(\d+)\. (\S.*)", linea) if bloque else None
        if tema:
            numero = int(tema[1])
            nombre = f"bloque-{bloque:02d}-tema-{numero:02d}.md"
            if nombre in identidades:
                raise ValueError(f"Tema repetido en el programa: {nombre}")
            identidades[nombre] = (f"# Test {ROMANOS[bloque - 1]}.{numero}. {tema[2]}", rotulo)
    return identidades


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


def validar_enlaces_anexo(ruta, linea, numero, anclas):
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


def validar_anexo(ruta, claves):
    lineas = ruta.read_text(encoding="utf-8").splitlines()
    anclas = {}
    citas = {}
    inicios = []
    pregunta = 0
    for i, (linea, visible) in enumerate(zip(lineas, lineas_fuera_de_codigo(lineas)), 1):
        if not visible:
            continue
        if linea.strip() == "**Cobertura parcial**":
            raise ValueError(f"{ruta.name}:{i}: se exige un anexo completo")
        if linea.startswith("## "):
            entrada = PREGUNTA_ANEXO.fullmatch(linea)
            if not entrada:
                raise ValueError(f"{ruta.name}:{i}: encabezado de explicación no reconocido")
            numero = int(entrada[1])
            if numero <= pregunta or claves.get(numero) != entrada[2]:
                raise ValueError(f"{ruta.name}: pregunta {numero} fuera de orden o con clave incorrecta")
            pregunta = numero
            citas[pregunta] = False
            inicios.append((pregunta, i))
        if validar_enlaces_anexo(ruta, linea, i, anclas) and pregunta:
            citas[pregunta] = True
    if len(citas) != len(claves):
        raise ValueError(f"{ruta.name}: el anexo debe explicar las {len(claves)} preguntas")
    if faltan := [str(n) for n, citada in citas.items() if not citada]:
        raise ValueError(f"{ruta.name}: preguntas sin enlace a un apartado: {', '.join(faltan)}")

    explicaciones = {}
    limites = [inicio - 1 for _, inicio in inicios[1:]] + [len(lineas)]
    for (numero, inicio), fin in zip(inicios, limites):
        explicaciones[numero] = "\n".join(lineas[inicio:fin]).strip()
    return explicaciones


def leer_cuestionario(
    nombre, fuente, cantidad=None, *, identidad=None, enunciados_banco=None, anexo=None,
):
    """Comprobar el inventario de un test; las claves no se juzgan semánticamente."""
    archivo = NOMBRE.fullmatch(nombre)
    if not archivo or not 1 <= int(archivo[1]) <= len(ROMANOS):
        raise ValueError("nombre de archivo no reconocido")
    bloque, tema = map(int, archivo.groups())
    romano = ROMANOS[bloque - 1]
    lineas = fuente.splitlines()
    visibles = list(lineas_fuera_de_codigo(lineas))
    titulos = [
        (i, linea) for i, (linea, visible) in enumerate(zip(lineas, visibles))
        if visible and re.match(r" {0,3}#{1,6}\s", linea)
    ]
    if (
        len(titulos) != 3 or titulos[0][0] != 0
        or not re.fullmatch(rf"# Test {romano}\.{tema}\. \S.*", titulos[0][1])
        or [s for _, s in titulos[1:]] != ["## 1. Cuestionario", "## 2. Solucionario"]
    ):
        raise ValueError("título incompatible con el archivo o secciones inesperadas")
    inicio, final = titulos[1][0] + 1, titulos[2][0]
    cabecera = [s for s in lineas[1:inicio - 1] if s.strip()]
    if len(cabecera) != 1 or not re.fullmatch(rf"\*\*Bloque {romano}\. \S.*\*\*", cabecera[0]):
        raise ValueError("cabecera de bloque no reconocida")
    if identidad is not None and (titulos[0][1], cabecera[0]) != identidad:
        raise ValueError("el título o el bloque no coincide con el programa oficial")

    grupos = []
    for i in range(inicio, final):
        linea = lineas[i]
        pregunta = PREGUNTA.fullmatch(linea) if visibles[i] else None
        opcion = OPCION.fullmatch(linea) if visibles[i] else None
        if pregunta:
            numero = int(pregunta[1])
            enunciado = (pregunta[2] or "").strip()
            if numero != len(grupos) + 1 or not enunciado:
                raise ValueError(f"pregunta {numero}: numeración incorrecta o enunciado vacío")
            grupos.append((numero, [enunciado], []))
        elif opcion and grupos:
            numero, _, opciones = grupos[-1]
            letra, texto = opcion[1], (opcion[2] or "").strip()
            if len(opciones) >= 4 or letra != "abcd"[len(opciones)] or not texto:
                raise ValueError(f"pregunta {numero}: alternativas fuera de orden o vacías")
            opciones.append(texto)
        elif linea.strip():
            if not grupos or grupos[-1][2]:
                raise ValueError("contenido fuera de un enunciado o tras las alternativas")
            grupos[-1][1].append(linea.rstrip())

    if cantidad is None:
        cantidad = len(grupos)
        if cantidad < 100:
            raise ValueError(f"se requieren al menos 100 preguntas; encontradas {cantidad}")
    elif len(grupos) != cantidad:
        raise ValueError(f"se esperaban {cantidad} preguntas; encontradas {len(grupos)}")
    enunciados = {}
    for numero, texto, opciones in grupos:
        if len(opciones) != 4 or len(set(map(clave_textual, opciones))) != 4:
            raise ValueError(f"pregunta {numero}: faltan alternativas o hay alternativas repetidas")
        huella = clave_textual("\n".join(texto))
        if huella in enunciados:
            raise ValueError(f"preguntas {enunciados[huella]} y {numero}: enunciado repetido")
        enunciados[huella] = numero

    solucion = [celdas(s) for s in lineas[final + 1:] if s.strip()]
    if not solucion or solucion[:2] != [CABECERA, SEPARADOR]:
        raise ValueError("cabecera de tabla de soluciones no reconocida")
    claves = {}
    for fila in solucion[2:]:
        if len(fila) != len(CABECERA):
            raise ValueError("fila de soluciones con un número incorrecto de columnas")
        for numero, letra in zip(fila[::2], fila[1::2]):
            if numero == letra == "":
                continue
            if not re.fullmatch(r"[1-9]\d*", numero) or letra not in ("A", "B", "C", "D"):
                raise ValueError("la tabla debe contener números de pregunta y letras A–D")
            if int(numero) in claves:
                raise ValueError(f"clave repetida para la pregunta {numero}")
            claves[int(numero)] = letra
    if set(claves) != set(range(1, cantidad + 1)):
        raise ValueError("la tabla de soluciones no coincide con las preguntas")

    validar_reparto_claves(claves, (15 * cantidad + 99) // 100, (35 * cantidad) // 100)
    if anexo is not None:
        validar_anexo(anexo, claves)
    if enunciados_banco is not None:
        for huella, numero in enunciados.items():
            if huella in enunciados_banco:
                anterior, pregunta = enunciados_banco[huella]
                raise ValueError(f"pregunta {numero}: enunciado repetido en {anterior}, pregunta {pregunta}")
        enunciados_banco.update(
            (huella, (nombre, numero)) for huella, numero in enunciados.items()
        )

    return final, grupos, claves


def validar_cuestionario(
    nombre, fuente, cantidad=None, *, identidad=None, enunciados_banco=None, anexo=None,
):
    """Validar el test y devolver la posición de su solucionario para la exportación."""
    final, _, _ = leer_cuestionario(
        nombre, fuente, cantidad, identidad=identidad,
        enunciados_banco=enunciados_banco, anexo=anexo,
    )
    return final


def inventario(raiz=ROOT):
    """Comprobar el inventario de tests y anexos y devolver los cuestionarios."""
    carpeta = raiz / "apuntes" / "tests"
    esperado = {
        f"bloque-{bloque:02d}-tema-{tema:02d}.md"
        for bloque, total in enumerate(TEMAS_POR_BLOQUE, 1)
        for tema in range(1, total + 1)
    }
    identidades = leer_programa(raiz)
    if set(identidades) != esperado:
        raise ValueError("skills/contenido.md no coincide con el inventario de tests")
    problemas = []
    for directorio, material in (
        (carpeta, "tests"),
        (carpeta / "explicaciones", "anexos de tests"),
    ):
        hallado = {p.name for p in directorio.glob("*.md") if p.is_file()}
        if faltan := esperado - hallado:
            problemas.append(f"Faltan {material}: " + ", ".join(sorted(faltan)))
        if sobran := hallado - esperado:
            problemas.append(f"Archivos inesperados de {material}: " + ", ".join(sorted(sobran)))
    if problemas:
        raise ValueError("; ".join(problemas))
    return [(carpeta / nombre, identidades[nombre]) for nombre in sorted(esperado)]


def validar_origenes_inap(anexo, grupos, claves, explicaciones, vistos, archivos):
    """Cotejar las preguntas oficiales de Tests con el archivo histórico, no con una clave provisional."""
    for numero, enunciado, opciones in grupos:
        referencias = list(ORIGEN_INAP.finditer(explicaciones[numero]))
        if not referencias:
            if "](../../examenes/tai-l-" in explicaciones[numero]:
                raise ValueError(f"pregunta {numero}: referencia INAP sin fecha, tipo o número válidos")
            continue
        if len(referencias) != 1:
            raise ValueError(f"pregunta {numero}: origen INAP ambiguo")
        fecha, clase, original, examen = referencias[0].groups()
        original = int(original)
        tipo = "reservas" if clase == "reserva" else "preguntas"
        identidad = examen, tipo, original
        if identidad in vistos:
            anterior, pregunta = vistos[identidad]
            raise ValueError(f"pregunta {numero}: origen INAP ya utilizado en {anterior}, pregunta {pregunta}")
        if examen not in archivos:
            # El anexo se encuentra en apuntes/tests/explicaciones.
            ruta = anexo.parent.parent.parent / "examenes" / (examen + ".json")
            archivos[examen] = json.loads(ruta.read_text(encoding="utf-8"))
        documento = archivos[examen]
        candidatas = [q for q in documento["primera_parte"][tipo] if q["numero"] == original]
        if documento["fecha_examen"] != fecha or len(candidatas) != 1:
            raise ValueError(f"pregunta {numero}: referencia INAP incorrecta")
        q = candidatas[0]
        if q["anulada"] or q["respuesta"] != claves[numero].lower():
            raise ValueError(f"pregunta {numero}: clave oficial alterada o anulada")
        # El Markdown puede delimitar sintaxis literal con acentos graves.
        def visible(texto):
            return " ".join(unescape(texto.replace("`", "")).split())
        if list(map(visible, opciones)) != [visible(q["opciones"][letra]) for letra in "abcd"]:
            raise ValueError(f"pregunta {numero}: alternativas oficiales modificadas")
        texto = visible("\n".join(l for l in enunciado if not CERCA.fullmatch(l)))
        original_texto = visible(q["enunciado"])
        # Enunciados genéricos pueden llevar un contexto introductorio; la
        # pregunta auténtica debe conservarse, salvo la inicial de frase.
        if not (texto == original_texto or
                texto.endswith(original_texto[0].lower() + original_texto[1:])):
            raise ValueError(f"pregunta {numero}: enunciado oficial modificado")
        vistos[identidad] = (anexo.name, numero)


def validar_banco(tests):
    enunciados = {}
    origenes = {}
    archivos = {}
    problemas = []
    for ruta, identidad in tests:
        try:
            fuente = ruta.read_text(encoding="utf-8")
            anexo = ruta.parent / "explicaciones" / ruta.name
            _, grupos, claves = leer_cuestionario(
                ruta.name, fuente, identidad=identidad, enunciados_banco=enunciados,
            )
            explicaciones = validar_anexo(anexo, claves)
            validar_origenes_inap(anexo, grupos, claves, explicaciones, origenes, archivos)
        except (OSError, ValueError) as exc:
            problemas.append(f"{ruta.name}: {exc}")
    return problemas


def main():
    try:
        tests = inventario()
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 1
    problemas = validar_banco(tests)
    if problemas:
        print("\n".join(problemas), file=sys.stderr)
        return 1
    total = sum(len(leer_cuestionario(ruta.name, ruta.read_text(encoding="utf-8"))[1])
                for ruta, _ in tests)
    print(f"Tests validados: {len(tests)} cuestionarios, {len(tests)} anexos completos "
          f"y {total} preguntas con sus claves.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
