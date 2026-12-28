"""Preparar el sitio estático a partir de las fuentes de estudio del repositorio."""
import argparse
import json
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from .configuracion import origen_github
from .pdf.estilo import COLORES_BLOQUES
from .validar_examenes import leer_examenes
from .pdf.validar_flashcards import leer_mazos
from .pdf.programa import ROOT, MODALIDADES_SUPUESTOS
from .pdf.cuestionarios import ENLACE, explicacion_markdown
from .pdf.validar_tests import leer_tests as cargar_tests
from .pdf.validar_supuestos import bloques_citados, leer_supuestos as cargar_supuestos

REPOSITORIO, REFERENCIA = origen_github()  # Valores por defecto; los argumentos CLI prevalecen.
SALIDA = ROOT / "dist" / "apps"
PRACTICO = ROOT / "apuntes" / "practico"
MARCADOR_EXAMEN = "    <!-- examen -->\n"


def publicar_enlaces(texto, fuente, repositorio, referencia):
    """Apuntar las citas locales al archivo original, con su fragmento."""
    def reemplazar(enlace):
        destino = urlsplit(enlace[2] or enlace[3])
        if destino.scheme or destino.netloc:
            return enlace[0]
        archivo = fuente.parent / unquote(destino.path) if destino.path else fuente
        ruta = archivo.resolve().relative_to(ROOT).as_posix()
        fragmento = "#" + quote(unquote(destino.fragment)) if destino.fragment else ""
        return f"[{enlace[1]}]({repositorio}/blob/{quote(referencia, safe='')}/{quote(ruta)}{fragmento})"

    return ENLACE.sub(reemplazar, texto)


def serializar_preguntas(preguntas, fuente, repositorio, referencia):
    """Adaptar la fuente JSON al contrato de las apps, sin exponer claves nuevas."""
    return [
        {
            "id": q["id"],
            # La app de Tests ya recibe el enunciado sin líneas vacías.
            "prompt": ("\n".join(l.rstrip() for l in q["prompt"].splitlines() if l.strip())
                       if fuente.parent.name == "tests" else q["prompt"]),
            "options": q["options"],
            "correct": "ABCD".index(q["answer"]),
            "explanation": publicar_enlaces(explicacion_markdown(q), fuente, repositorio, referencia),
        }
        for q in preguntas
    ]


def leer_tests(repositorio, referencia):
    return [
        {"id": documento["id"], "title": documento["title"],
         "questions": serializar_preguntas(documento["questions"], ruta, repositorio, referencia)}
        for ruta, _, documento in cargar_tests()
    ]


def leer_supuestos(repositorio, referencia):
    casos = []
    for ruta, documento in cargar_supuestos():
        preguntas = serializar_preguntas(documento["questions"], ruta, repositorio, referencia)
        # El bloque se deduce de las referencias a los apartados citados.
        for pregunta, original in zip(preguntas, documento["questions"]):
            bloques = bloques_citados(ruta, original)
            pregunta["block"] = next(iter(bloques)) if len(bloques) == 1 else None
        modalidad = documento["modality"]
        nombre, bloques = MODALIDADES_SUPUESTOS[modalidad]
        casos.append({"id": documento["id"], "title": documento["title"],
                      "modality": modalidad, "modalityLabel": nombre, "blocks": list(bloques),
                      "statement": documento["statement"], "questions": preguntas})
    return casos


def guardar_json(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def generar_colores_bloques(ruta):
    """Generar la paleta CSS desde los mismos valores que los ribetes PDF."""
    reglas = ["/* Generado desde scripts/pdf/estilo/__init__.py. */"]
    for bloque, color in COLORES_BLOQUES.items():
        canales = [int(color[i:i+2], 16) for i in (1, 3, 5)]
        suave = "#" + "".join(f"{round(c * .09 + 255 * .91):02X}" for c in canales)
        reglas.append(f'[data-block="{bloque}"] {{ --block-color: {color}; --block-tint: {suave}; }}')
    ruta.write_text("\n".join(reglas) + "\n", encoding="utf-8")


def construir_examenes(examenes):
    """Publicar el archivo oficial sin alterar sus preguntas, claves ni recursos."""
    salida = SALIDA / "examenes"
    # Reconstruir completamente para que no queden capturas o exámenes eliminados.
    if salida.exists():
        shutil.rmtree(salida)
    shutil.copytree(ROOT / "apuntes" / "examenes" / "app", salida)
    guardar_json(salida / "data.json", examenes)
    shutil.copytree(ROOT / "recursos" / "examenes", salida / "recursos" / "examenes")


def publicar_enlace_repositorio(salida, repositorio):
    """Resolver en las seis cabeceras la URL del repositorio que se publica."""
    url = repositorio.rstrip("/")
    destino = urlsplit(url)
    if destino.scheme not in ("http", "https") or not destino.netloc:
        raise ValueError("URL del repositorio incorrecta")
    marca = 'href="__TAI_REPOSITORIO__"'
    for app in ("", "apuntes", "tests", "practico", "flashcards", "examenes"):
        pagina = salida / app / "index.html"
        html = pagina.read_text(encoding="utf-8")
        if html.count(marca) != 1:
            raise ValueError(f"{pagina}: falta el enlace al repositorio o está repetido")
        pagina.write_text(html.replace(marca, f'href="{escape(url, quote=True)}"'), encoding="utf-8")


def construir(repositorio, referencia, chromium=None):
    from .apps_apuntes import construir_apuntes
    tests = leer_tests(repositorio, referencia)
    mazos = leer_mazos()
    supuestos = leer_supuestos(repositorio, referencia)
    examenes = leer_examenes(ROOT)
    SALIDA.mkdir(parents=True, exist_ok=True)
    recursos = ROOT / "recursos" / "apps"
    examen = (recursos / "examen.html").read_text(encoding="utf-8")
    shutil.copyfile(recursos / "index.html", SALIDA / "index.html")
    shutil.copytree(recursos / "assets", SALIDA / "assets", dirs_exist_ok=True)
    generar_colores_bloques(SALIDA / "assets" / "bloques.css")
    for nombre, datos in (("tests", tests), ("practico", supuestos), ("flashcards", mazos)):
        salida = SALIDA / nombre
        shutil.copytree(ROOT / "apuntes" / nombre / "app", salida, dirs_exist_ok=True)
        if nombre in ("tests", "practico"):
            pagina = salida / "index.html"
            html = pagina.read_text(encoding="utf-8")
            if html.count(MARCADOR_EXAMEN) != 1:
                raise ValueError(f"{pagina}: falta el marcador del examen o está repetido")
            pagina.write_text(html.replace(MARCADOR_EXAMEN, examen), encoding="utf-8")
        guardar_json(salida / "data.json", datos)
    shutil.copytree(PRACTICO / "diagramas", SALIDA / "practico" / "diagramas", dirs_exist_ok=True)
    construir_apuntes(SALIDA / "apuntes", repositorio, referencia, chromium)
    construir_examenes(examenes)
    publicar_enlace_repositorio(SALIDA, repositorio)
    (SALIDA / ".nojekyll").touch()
    print(f"Apps listas en {SALIDA}")
    print(f"{sum(len(tema['questions']) for tema in tests)} preguntas y "
          f"{sum(len(mazo['flashcards']) for mazo in mazos)} flashcards.")
    print(f"{len(supuestos)} supuestos y {sum(len(caso['questions']) for caso in supuestos)} preguntas prácticas.")
    print(f"{len(examenes)} exámenes oficiales completos.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repositorio", default=REPOSITORIO, help="URL del repositorio de las fuentes")
    parser.add_argument("--referencia", default=REFERENCIA, help="Rama o commit de los enlaces a los apuntes")
    parser.add_argument("--chromium", help="Ruta opcional al ejecutable de Chromium")
    args = parser.parse_args()
    construir(args.repositorio.rstrip("/"), args.referencia, args.chromium)
