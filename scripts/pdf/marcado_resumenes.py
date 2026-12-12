"""Marcado semántico local y seguro para las fichas de Resúmenes."""
import re

PATRON = re.compile(r"(\*\*(.+?)\*\*|\[\[(.+?)\]\]|<u>(.+?)</u>)")
DELIMITADORES = re.compile(r"\*\*|\[\[|\]\]|</?u>")


def segmentos(texto):
    """Devuelve pares (texto visible, énfasis), sin interpretar HTML libre."""
    inicio = 0
    for coincidencia in PATRON.finditer(texto):
        previo = texto[inicio:coincidencia.start()]
        if DELIMITADORES.search(previo):
            raise ValueError("Marcado de ficha incompleto o anidado")
        if previo:
            yield previo, "normal"
        for grupo, tipo in ((2, "concepto"), (3, "dato"), (4, "distincion")):
            valor = coincidencia.group(grupo)
            if valor is not None:
                if not valor.strip() or DELIMITADORES.search(valor):
                    raise ValueError("Énfasis vacío o anidado en ficha")
                yield valor, tipo
                break
        inicio = coincidencia.end()
    resto = texto[inicio:]
    if DELIMITADORES.search(resto):
        raise ValueError("Marcado de ficha incompleto o anidado")
    if resto:
        yield resto, "normal"


def texto_visible(texto):
    return "".join(fragmento for fragmento, _ in segmentos(texto))
