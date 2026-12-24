"""Verificar fidelidad del lector al Markdown y navegación con Chromium."""
import argparse
import functools
import http.server
import json
import subprocess
import threading
from collections import Counter
from urllib.parse import unquote
from xml.etree import ElementTree

from playwright.sync_api import sync_playwright

from .apps_apuntes import fuentes
from .apps_web import SALIDA


def leer(ruta):
    return json.loads(ruta.read_text(encoding="utf-8"))


def verificar(chromium=None):
    salida = SALIDA / "apuntes"
    indice = leer(salida / "data.json")
    origenes = fuentes()
    if len(indice) != len(origenes):
        raise ValueError("Inventario de temas incompleto")
    servidor = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler,
                                            directory=str(SALIDA)))
    hilo = threading.Thread(target=servidor.serve_forever, daemon=True)
    hilo.start()
    base = f"http://127.0.0.1:{servidor.server_port}/"
    cuenta = Counter()
    muestra = None
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(**({"executable_path": chromium} if chromium else {}))
            page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
            errores = []
            page.on("pageerror", lambda e: errores.append(str(e)))
            page.goto(base)
            for tema, (bloque, numero, fuente) in zip(indice, origenes):
                if not tema["id"].endswith(f".{numero}") or tema["block"] != bloque:
                    raise ValueError(f"Tema fuera de orden: {fuente}")
                cards = leer(salida / tema["file"])
                assert len(cards) == tema["count"]
                html = subprocess.run(["pandoc", "--from=gfm+raw_html", "--to=html5", "--no-highlight",
                                       str(fuente)], check=True, capture_output=True, text=True).stdout
                # Contraste independiente de todos los bloques de texto, en su orden.
                # Mermaid sustituye su código fuente por una imagen, no por una transcripción.
                control = page.evaluate("""({html, cards}) => {
                  const parse = html => new DOMParser().parseFromString(html, "text/html").body;
                  const normal = s => s.replace(/\\s+/g," ").trim();
                  const mermaid = node => node.matches("pre.mermaid, pre:has(code.language-mermaid), div.mermaid");
                  const original = parse(html);
                  const text = body => [...body.children].filter(n => !mermaid(n)).map(n=>normal(n.textContent)).filter(Boolean);
                  const rendered = parse(cards.map(c=>c.html).join("\\n"));
                  const sourceText = text(original), outputText = text(rendered);
                  const counts = {
                    headings:original.querySelectorAll("h1,h2,h3,h4,h5,h6").length,
                    tables:original.querySelectorAll("table").length,
                    diagrams:[...original.children].filter(mermaid).length,
                    images:original.querySelectorAll("img").length
                  };
                  const assets=[...rendered.querySelectorAll("img")].map(i=>i.getAttribute("src"));
                  let section = [];
                  for (const card of cards) {
                    const body=parse(card.html), nodes=[...body.children];
                    if (card.type==="heading") section=card.hierarchy;
                    else if (JSON.stringify(section)!==JSON.stringify(card.hierarchy)) throw Error("Jerarquía mezclada");
                    if (card.type==="text") {
                      if (!nodes.every(n=>n.tagName==="P"&&!n.querySelector("img"))) throw Error("Bloque de texto mezclado");
                      let words=0;
                      for (const n of nodes) {
                        if (words>=50) throw Error("Párrafo añadido después de alcanzar 50 palabras");
                        words+=(n.textContent.trim().match(/\\S+/gu)||[]).length;
                      }
                    }
                    if (mermaid(body.firstElementChild || body)) throw Error("Mermaid sin renderizar");
                  }
                  const marks = body => [...body.querySelectorAll("mark")].map(e=>normal(e.textContent));
                  return {same:JSON.stringify(sourceText)===JSON.stringify(outputText),
                          sameMarks:JSON.stringify(marks(original))===JSON.stringify(marks(rendered)),
                          counts, assets};
                }""", {"html": html, "cards": cards})
                tipos = Counter(c["type"] for c in cards)
                assert control["same"], f"Texto omitido o reordenado: {fuente}"
                assert control["sameMarks"], f"Resaltado perdido o alterado: {fuente}"
                assert tipos["heading"] == control["counts"]["headings"]
                assert tipos["table"] == control["counts"]["tables"]
                assert tipos["diagram"] == control["counts"]["diagrams"]
                assert len(control["assets"]) == control["counts"]["images"] + tipos["diagram"]
                for asset in control["assets"]:
                    ruta = salida / unquote(asset)
                    assert ruta.is_file(), f"Recurso ausente: {ruta}"
                    if asset.startswith("diagramas/"):
                        svg = ElementTree.parse(ruta).getroot()
                        assert svg.tag.endswith("}svg") and svg.get("viewBox"), ruta
                for i, apartado in enumerate(tema["sections"]):
                    assert 0 <= apartado["start"] < apartado["end"] <= len(cards)
                    assert cards[apartado["start"]]["type"] == "heading"
                    assert cards[apartado["start"]]["hierarchy"][-1] == apartado["title"]
                    siguiente = next((s["start"] for s in tema["sections"][i+1:]
                                      if s["depth"] <= apartado["depth"]), len(cards))
                    assert siguiente == apartado["end"]
                    parte = cards[apartado["start"]:apartado["end"]]
                    if len(parte) >= 2:
                        # Preferir una muestra breve con los dos tipos visuales,
                        # sin exigir que futuras versiones tengan ninguno de ellos.
                        tipos_parte = {c["type"] for c in parte}
                        prioridad = (len(tipos_parte & {"table", "diagram"}), -len(parte))
                        if muestra is None or prioridad > muestra[3]:
                            muestra = (tema, i, parte, prioridad)
                cuenta.update(tipos)
            assert muestra, "No se encontró un apartado con contenido navegable"
            tema, apartado, parte, _ = muestra
            # Probar el portal y la interfaz real en un viewport de móvil.
            page.get_by_role("link", name="Abrir los apuntes").click()
            page.locator("#setup").wait_for(state="visible")
            page.select_option("#block", str(tema["block"]))
            page.select_option("#topic", tema["id"])
            page.select_option("#section", "" if tema["sections"][apartado]["depth"] == 1 else str(apartado))
            page.get_by_role("button", name="Empezar a leer").click()
            page.locator("#session").wait_for(state="visible")
            assert page.locator("#position").inner_text() == f"1 de {len(parte)}"
            assert page.locator("#card").get_attribute("data-type") == "heading"
            page.locator("#card").focus()
            page.keyboard.press("ArrowRight")
            assert page.locator("#position").inner_text().startswith("2 de ")
            page.keyboard.press("ArrowLeft")
            assert page.locator("#position").inner_text().startswith("1 de ")
            page.locator("#card").evaluate("""el => {
              el.dispatchEvent(new TouchEvent("touchstart",{touches:[new Touch({identifier:1,target:el,clientX:240,clientY:100})]}));
              el.dispatchEvent(new TouchEvent("touchend",{changedTouches:[new Touch({identifier:1,target:el,clientX:80,clientY:103})]}));
            }""")
            assert page.locator("#position").inner_text().startswith("2 de ")
            page.locator("#prev").click()
            for i, item in enumerate(parte):
                assert page.locator("#card").get_attribute("data-type") == item["type"], (i,item["type"])
                if item["type"] == "table":
                    assert page.locator("#content table").count() == 1
                if item["type"] in ("diagram","image"):
                    page.wait_for_function("() => [...document.querySelectorAll('#content img')].every(i => i.complete && i.naturalWidth > 0)")
                # No desbordamiento de la página: las tablas y el código tienen su scroll.
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
                page.locator("#next").click()
            assert page.locator("#setup").is_visible()
            assert page.locator("#status").inner_text() == "Apartado completado."
            assert not errores, errores
            browser.close()
    finally:
        servidor.shutdown()
        servidor.server_close()
        hilo.join()
    print(f"Apuntes web verificados: {len(indice)} temas, {sum(cuenta.values())} píldoras; {dict(cuenta)}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium")
    verificar(parser.parse_args().chromium)
