"""Validar los 15 Supuestos JSON y su diagrama editable."""
import re
from urllib.parse import unquote, urlsplit

from .cuestionarios import leer_json, texto_valido, validar_preguntas, lineas_fuera_de_codigo
from .programa import ROOT, PRACTICE_COUNT

IMAGEN = re.compile(r'!\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s)]+))')


def leer_supuestos(raiz=ROOT):
    carpeta = raiz / "apuntes" / "practico"
    esperados = {f"supuesto-{numero:02d}.json" for numero in range(1, PRACTICE_COUNT + 1)}
    hallados = {p.name for p in carpeta.glob("*.json")}
    if esperados != hallados:
        raise ValueError(f"Inventario de Supuestos: faltan {sorted(esperados-hallados)}; sobran {sorted(hallados-esperados)}")
    if list(carpeta.rglob("*.md")):
        raise ValueError("Supuestos debe tener una única fuente JSON por caso, sin archivos Markdown")
    resultado = []
    usados = set()
    for numero in range(1, PRACTICE_COUNT + 1):
        ruta = carpeta / f"supuesto-{numero:02d}.json"
        try:
            caso = leer_json(ruta)
            if (not isinstance(caso, dict) or set(caso) != {"id", "title", "statement", "questions"}
                or type(caso["id"]) is not int or caso["id"] != numero
                or not texto_valido(caso["title"]) or not caso["title"].startswith("Desarrollo de una aplicación para ")
                or not texto_valido(caso["statement"])):
                raise ValueError("Identificador, título o enunciado incorrectos")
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
            resultado.append((ruta, caso))
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise ValueError(f"{ruta.name}: {exc}") from exc
    return resultado


if __name__ == "__main__":
    casos = leer_supuestos()
    print(f"Supuestos validados: {len(casos)} documentos JSON y {sum(len(c['questions']) for _, c in casos)} preguntas.")
