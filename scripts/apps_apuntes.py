"""Lector de apuntes: transformar Markdown en píldoras HTML y prerenderizar Mermaid."""
import json
import functools
import http.server
import re
import shutil
import subprocess
import threading
from pathlib import Path
from urllib.parse import unquote

from .pdf.programa import ROMANOS
from .pdf.validar_tests import ROOT

CLIENTE = Path(__file__).with_name("apps_apuntes_render.js")
PATRON_BLOQUE = re.compile(r"bloque-(\d+)-.+")
PATRON_TEMA = re.compile(r"tema-(\d+)\.md")


class Servidor(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".mjs": "text/javascript"}

    def log_message(self, *_):
        pass


def fuentes():
    """Descubrir temas en orden numérico sin una lista de apartados precalculada."""
    temas = []
    for bloque in (ROOT / "apuntes").iterdir():
        b = PATRON_BLOQUE.fullmatch(bloque.name)
        if not b or not bloque.is_dir():
            continue
        for ruta in bloque.iterdir():
            t = PATRON_TEMA.fullmatch(ruta.name)
            if t and ruta.is_file():
                temas.append((int(b[1]), int(t[1]), ruta))
    if not temas:
        raise ValueError("No se encontraron fuentes de apuntes")
    return sorted(temas)


def guardar_json(ruta, datos):
    ruta.write_text(json.dumps(datos, ensure_ascii=False, separators=(",", ":")) + "\n",
                    encoding="utf-8")


def construir_apuntes(salida, repositorio, referencia, chromium=None):
    """Generar un índice ligero y un fichero de píldoras por tema."""
    from playwright.sync_api import sync_playwright

    if not (ROOT / "node_modules/mermaid/dist/mermaid.esm.min.mjs").is_file():
        raise RuntimeError("Instale Mermaid: npm install --no-save --package-lock=false mermaid@11.12.0")
    if salida.exists():
        shutil.rmtree(salida)  # Solo la salida generada de esta app.
    shutil.copytree(ROOT / "apuntes/app", salida)
    (salida / "temas").mkdir(exist_ok=True)
    (salida / "diagramas").mkdir(exist_ok=True)
    # Servir únicamente durante la construcción; el sitio publicado es estático.
    servidor = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(Servidor, directory=str(ROOT)))
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    origen = f"http://127.0.0.1:{servidor.server_port}"
    indice = []
    total_pildoras = total_diagramas = 0
    try:
        with sync_playwright() as pw:
            opciones = {"headless": True}
            if chromium:
                opciones["executable_path"] = chromium
            navegador = pw.chromium.launch(**opciones)
            try:
                pagina = navegador.new_page(viewport={"width": 1280, "height": 900})
                pagina.goto(origen + "/recursos/apps/index.html")
                pagina.evaluate("document.body.replaceChildren()")
                pagina.set_default_timeout(120000)
                procesar = CLIENTE.read_text(encoding="utf-8")
                for bloque, numero, ruta in fuentes():
                    identificador = f"{ROMANOS[bloque - 1] if bloque <= len(ROMANOS) else bloque}.{numero}"
                    slug = f"b{bloque:02d}-t{numero:02d}"
                    relativo = ruta.relative_to(ROOT).as_posix()
                    html = subprocess.run(
                        ["pandoc", "--from=gfm+raw_html", "--to=html5", "--no-highlight", str(ruta)],
                        check=True, capture_output=True, text=True, encoding="utf-8",
                    ).stdout
                    resultado = pagina.evaluate(procesar, {
                        "html": html, "slug": slug, "source": relativo,
                        "repo": repositorio, "ref": referencia, "origin": origen,
                    })
                    for diagrama in resultado.pop("diagrams"):
                        (salida / "diagramas" / diagrama["name"]).write_text(diagrama["svg"], encoding="utf-8")
                        total_diagramas += 1
                    for imagen in resultado.pop("images"):
                        local = (ROOT / unquote(imagen)).resolve()
                        if not local.is_relative_to(ROOT) or not local.is_file():
                            raise ValueError(f"{ruta}: imagen ausente o fuera del proyecto: {imagen}")
                        destino = salida / "media" / local.relative_to(ROOT)
                        destino.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copyfile(local, destino)
                    total_pildoras += len(resultado["cards"])
                    titulo = resultado.pop("title")
                    secciones = resultado.pop("sections")
                    enlace = f"temas/{slug}.json"
                    guardar_json(salida / enlace, resultado["cards"])
                    indice.append({"id": identificador, "title": titulo, "block": bloque,
                                   "file": enlace, "sections": secciones,
                                   "count": len(resultado["cards"])})
                    print(f"Apuntes web {identificador}: {len(resultado['cards'])} píldoras", flush=True)
            finally:
                navegador.close()
    finally:
        servidor.shutdown()
        servidor.server_close()
        hilo.join()
    guardar_json(salida / "data.json", indice)
    print(f"{len(indice)} temas, {total_pildoras} píldoras, {total_diagramas} diagramas Mermaid prerenderizados.")
