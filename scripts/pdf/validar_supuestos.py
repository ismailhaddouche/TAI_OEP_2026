"""Validar el banco ampliable de Supuestos JSON y sus diagramas editables."""
import re
from urllib.parse import unquote, urlsplit

from .cuestionarios import leer_json, texto_valido, validar_preguntas, lineas_fuera_de_codigo, ENLACE
from .programa import ROOT, ROMANOS, SUPUESTOS_INICIALES, MODALIDADES_SUPUESTOS

IMAGEN = re.compile(r'!\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))')
ARCHIVO = re.compile(r"supuesto-(\d{2,})\.json")


def bloques_citados(ruta, pregunta):
    """Identificar bloques por la ruta de los enlaces a Apuntes, no por el texto."""
    bloques = set()
    for enlace in ENLACE.finditer(pregunta["explanation"]):
        destino = urlsplit(enlace[2] or enlace[3])
        if destino.scheme or destino.netloc:
            continue
        archivo = (ruta.parent / unquote(destino.path)).resolve()
        match = re.fullmatch(r"bloque-0([1-4])-.+", archivo.parent.name)
        if match and archivo.name.startswith("tema-") and archivo.suffix == ".md":
            bloques.add(ROMANOS[int(match[1]) - 1])
    return bloques


def leer_supuestos(raiz=ROOT):
    carpeta = raiz / "apuntes" / "practico"
    rutas = {}
    for ruta in carpeta.glob("*.json"):
        match = ARCHIVO.fullmatch(ruta.name)
        if not match or ruta.name != f"supuesto-{int(match[1]):02d}.json" or int(match[1]) < 1:
            raise ValueError(f"Nombre de Supuesto inválido: {ruta.name}")
        rutas[int(match[1])] = ruta
    esperados = set(range(1, max(SUPUESTOS_INICIALES, len(rutas)) + 1))
    if esperados != set(rutas):
        raise ValueError(f"Inventario de Supuestos: faltan IDs {sorted(esperados-set(rutas))}; sobran IDs {sorted(set(rutas)-esperados)}")
    if list(carpeta.rglob("*.md")):
        raise ValueError("Supuestos debe tener una única fuente JSON por caso, sin archivos Markdown")
    resultado = []
    usados = set()
    for numero, ruta in sorted(rutas.items()):
        try:
            caso = leer_json(ruta)
            if (not isinstance(caso, dict) or set(caso) != {"id", "modality", "title", "statement", "questions"}
                or type(caso["id"]) is not int or caso["id"] != numero
                or not isinstance(caso["modality"], str) or caso["modality"] not in MODALIDADES_SUPUESTOS
                or not texto_valido(caso["title"]) or not texto_valido(caso["statement"])):
                raise ValueError("Identificador, modalidad, título o enunciado incorrectos")
            modalidad = caso["modality"]
            if numero <= SUPUESTOS_INICIALES and modalidad != "desarrollo":
                raise ValueError("Los casos iniciales 1–15 pertenecen a Desarrollo")
            if modalidad == "desarrollo" and not caso["title"].startswith("Desarrollo de una aplicación para "):
                raise ValueError("Título de Desarrollo incorrecto")
            lineas = caso["statement"].splitlines()
            imagenes = [m for l,v in zip(lineas,lineas_fuera_de_codigo(lineas)) if v
                        for m in IMAGEN.finditer(l)]
            if len(imagenes) != 1:
                raise ValueError("Se requiere un diagrama principal")
            destino = urlsplit(imagenes[0][1] or imagenes[0][2])
            diagrama = (ruta.parent / unquote(destino.path)).resolve()
            if (destino.scheme or destino.netloc or diagrama.parent != (carpeta/"diagramas").resolve()
                or diagrama.suffix != ".svg" or not diagrama.is_file() or diagrama in usados):
                raise ValueError("Diagrama principal inexistente, incorrecto o repetido")
            usados.add(diagrama)
            validar_preguntas(ruta, caso["questions"], supuesto=True)
            permitidos = set(MODALIDADES_SUPUESTOS[modalidad][1])
            citados = set()
            for pregunta in caso["questions"]:
                bloques = bloques_citados(ruta, pregunta)
                if not bloques or not bloques <= permitidos:
                    raise ValueError(f"Pregunta {pregunta['id']}: citas fuera de los bloques de {modalidad}")
                citados.update(bloques)
            if citados != permitidos:
                raise ValueError(f"El supuesto debe cubrir los dos bloques de {modalidad}")
            resultado.append((ruta, caso))
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"{ruta.name}: {exc}") from exc
    return resultado


if __name__ == "__main__":
    casos = leer_supuestos()
    reparto = ", ".join(f"{sum(c['modality'] == m for _, c in casos)} de {nombre}"
                         for m, (nombre, _) in MODALIDADES_SUPUESTOS.items())
    print(f"Supuestos validados: {len(casos)} documentos JSON ({reparto}) y "
          f"{sum(len(c['questions']) for _, c in casos)} preguntas.")
