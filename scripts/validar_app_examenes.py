"""Verificar el simulador oficial: navegación, reservas, calificación y enunciados."""
import argparse
import functools
import http.server
import json
import math
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

from .apps_web import SALIDA
from .pdf.validar_tests import ROOT


def leer(ruta):
    return json.loads(ruta.read_text(encoding="utf-8"))


def preguntas(parte):
    return parte["preguntas"] + parte["reservas"]


def computables(parte):
    """Referencia independiente: sustituir anuladas ordinarias por reservas válidas."""
    normales = [i for i, q in enumerate(parte["preguntas"]) if not q["anulada"]]
    reservas = [i + len(parte["preguntas"]) for i, q in enumerate(parte["reservas"]) if not q["anulada"]]
    return set(normales + reservas[:len(parte["preguntas"]) - len(normales)])


def esperado(parte, respuestas):
    lista = preguntas(parte)
    cuenta = computables(parte)
    aciertos = sum(respuestas.get(i) == lista[i]["respuesta"] for i in cuenta)
    errores = sum(respuestas.get(i) not in (None, lista[i]["respuesta"]) for i in cuenta)
    blancos = len(cuenta) - aciertos - errores
    return aciertos, errores, blancos, aciertos - errores / 3, len(cuenta)


def verificar(chromium=None):
    salida = SALIDA / "examenes"
    examenes = leer(salida / "data.json")
    fuentes = {p.stem: leer(p) for p in (ROOT / "apuntes" / "examenes").glob("tai-l-*.json")}
    assert {e["id"]: e for e in examenes} == fuentes, "El despliegue no conserva los JSON oficiales"
    assert len(examenes) >= 3
    for examen in examenes:
        for parte in [examen["primera_parte"], *examen["supuestos"]]:
            for imagen in parte.get("imagenes", []) + [
                im for q in preguntas(parte) for im in q["imagenes"]
            ]:
                publicada = salida / imagen["ruta"]
                assert publicada.read_bytes() == (ROOT / imagen["ruta"]).read_bytes()

    servidor = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler,
                                            directory=str(SALIDA)))
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{servidor.server_port}/"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(**({"executable_path": chromium} if chromium else {}))
            page = browser.new_page(viewport={"width":390, "height":844}, has_touch=True, is_mobile=True)
            errores_js = []
            page.on("pageerror", lambda e: errores_js.append(str(e)))
            page.on("dialog", lambda d: d.accept())

            def setup(id_examen, caso, modo):
                page.goto(base + "examenes/")
                page.locator("#setup").wait_for(state="visible")
                page.select_option("#exam-select", id_examen)
                page.select_option("#case-select", str(caso))
                page.locator(f"input[name=mode][value={modo}]").check()
                page.locator("#start").click()
                page.locator("#quiz").wait_for(state="visible")

            def elegir(letra):
                page.locator(f'#options input[name=answer][value={letra}]').check()

            def saltar(index):
                objetivo = page.locator(f'#question-grid [data-index="{index}"]')
                while objetivo.count() == 0:
                    primero = int(page.locator("#question-grid button[data-index]").first.get_attribute("data-index"))
                    control = "#map-previous" if index < primero else "#map-next"
                    assert not page.locator(control).is_disabled()
                    page.locator(control).click()
                objetivo.click()
                transicion = page.locator("#transition-dialog")
                if transicion.is_visible():
                    page.locator("#continue-practical").click()

            def incorrecta(pregunta):
                return next(x for x in "abcd" if x != pregunta["respuesta"])

            def comprobar_resultado(selector, parte, respuestas):
                a, e, b, nota, total = esperado(parte, respuestas)
                loc = page.locator(selector)
                assert [int(loc.get_attribute(f"data-{k}")) for k in ("correct","wrong","blank","counted")] == [a,e,b,total]
                assert math.isclose(float(loc.get_attribute("data-score")), nota, abs_tol=0.005)
                assert int(loc.get_attribute("data-reserves-used")) == sum(i >= len(parte["preguntas"]) for i in computables(parte))
                assert int(loc.get_attribute("data-annulled")) == sum(q["anulada"] for q in parte["preguntas"])
                assert int(loc.get_attribute("data-annulled-reserves")) == sum(q["anulada"] for q in parte["reservas"])

            # Comprueba el motor con toda la casuística de todos los documentos,
            # incluso las reservas activadas; también puntuaciones negativas.
            page.goto(base + "examenes/")
            page.locator("#setup").wait_for(state="visible")
            prueba_motor = page.evaluate("""async (examenes) => {
                const { buildSection, scoreSection } = await import('./scoring.js');
                const fallos = [];
                for (const examen of examenes) {
                    const partes = [examen.primera_parte, ...examen.supuestos];
                    for (const [i, parte] of partes.entries()) {
                        const entries = buildSection(parte, i ? 'practical' : 'theory')
                            .map((entry,index) => ({...entry,index}));
                        const n = parte.preguntas.length;
                        const respuestas = [
                            new Map(entries.map(e => [e.index, e.question.respuesta])),
                            new Map(entries.map(e => [e.index, ['a','b','c','d'].find(a => a !== e.question.respuesta)])),
                            new Map()
                        ];
                        for (const [j, mapa] of respuestas.entries()) {
                            const r = scoreSection(entries, mapa);
                            const expected = [n, -n / 3, 0][j];
                            if (r.direct !== expected || r.counted !== n ||
                                r.correct + r.incorrect + r.blank !== n)
                                fallos.push({examen: examen.id, parte:i, prueba:j, r});
                        }
                    }
                }
                return fallos;
            }""", examenes)
            assert not prueba_motor, prueba_motor

            # Modo inmediato, con acierto, error, blanco y anulación reales.
            ex = fuentes["tai-l-2026-a"]
            setup(ex["id"], 1, "immediate")
            elegir(ex["primera_parte"]["preguntas"][0]["respuesta"])
            assert page.locator("#feedback").is_visible()
            assert "correct" in page.locator("#verdict").inner_text().lower()
            assert page.locator('#options input[name=answer]').first.is_disabled()
            page.locator("#next").click()
            elegir(incorrecta(ex["primera_parte"]["preguntas"][1]))
            assert "incorrect" in page.locator("#verdict").inner_text().lower()
            page.locator("#next").click()
            page.locator("#blank").click()
            assert "blanco" in page.locator("#verdict").inner_text().lower()
            # Se avanza respetando el orden hasta la anulada 20.
            for _ in range(3, 19):
                page.locator("#next").click()
                page.locator("#blank").click()
            page.locator("#next").click()
            elegir("a")
            assert "anulad" in page.locator("#verdict").inner_text().lower()
            page.locator("#finish").click()
            page.locator("#summary").wait_for(state="visible")
            comprobar_resultado("#theory-score", ex["primera_parte"], {
                0: ex["primera_parte"]["preguntas"][0]["respuesta"],
                1: incorrecta(ex["primera_parte"]["preguntas"][1]), 19: "a",
            })
            comprobar_resultado("#practical-score", ex["supuestos"][0], {})

            # Modo examen: elección, persistencia, cambio de opción,
            # navegación, reservas y calificación sin adelantar la solución.
            ex = fuentes["tai-l-2023"]
            setup(ex["id"], 1, "exam")
            tema, caso = ex["primera_parte"], ex["supuestos"][0]
            teoria, practica = preguntas(tema), preguntas(caso)
            respuestas_t = {0: teoria[0]["respuesta"], 1: incorrecta(teoria[1]),
                            2: incorrecta(teoria[2]), 3: incorrecta(teoria[3]),
                            36: "a", 80: teoria[80]["respuesta"],
                            83: incorrecta(teoria[83]), 84: teoria[84]["respuesta"]}
            respuestas_p = {0: practica[0]["respuesta"], 1: incorrecta(practica[1]),
                            14:"a", 20:"b", 21:practica[21]["respuesta"],
                            22:practica[22]["respuesta"]}
            elegir(incorrecta(teoria[0]))
            page.locator("#next").click()
            page.locator("#previous").click()
            assert page.locator(f'#options input[name=answer][value={incorrecta(teoria[0])}]').is_checked()
            elegir(respuestas_t[0])
            assert not page.locator("#feedback").is_visible()
            assert not page.locator("#options input[name=answer]").first.is_disabled()
            page.locator("#blank").click()
            assert page.locator("#blank-status").is_visible()
            assert page.locator("#options input[name=answer]:checked").count() == 0
            elegir(respuestas_t[0])
            page.locator("#mark").click()
            assert page.locator("#mark").get_attribute("aria-pressed") == "true"
            page.locator("#next").click()
            page.locator("#previous").click()
            assert page.locator("#mark").get_attribute("aria-pressed") == "true"
            for indice, respuesta in respuestas_t.items():
                saltar(indice)
                elegir(respuesta)
            # La reserva que no sustituye una anulada sigue practicable.
            # El cambio de parte se indica antes de responder al supuesto.
            page.locator("#next").click()
            assert page.locator("#transition-dialog").is_visible()
            page.locator("#continue-practical").click()
            assert page.locator("#open-case").is_visible()
            page.locator("#open-case").click()
            dialogo = page.locator("#case-dialog")
            assert dialogo.is_visible()
            assert dialogo.locator("img").count() == len(caso["imagenes"])
            for imagen in dialogo.locator("img").all():
                imagen.scroll_into_view_if_needed()
            page.wait_for_function("() => Array.from(document.querySelectorAll('#case-dialog img')).every(i => i.complete && i.naturalWidth > 0)")
            page.keyboard.press("Escape")
            for indice, respuesta in respuestas_p.items():
                saltar(len(teoria) + indice)
                assert page.locator("#open-case").is_visible()
                elegir(respuesta)
            assert not page.locator("#feedback").is_visible()
            page.locator("#finish").click()
            page.locator("#summary").wait_for(state="visible")
            comprobar_resultado("#theory-score", tema, respuestas_t)
            comprobar_resultado("#practical-score", caso, respuestas_p)
            page.locator("#review").click()
            assert page.locator("#quiz").is_visible()
            assert page.locator("#feedback").is_visible()
            page.locator("#back-summary").click()
            assert page.locator("#summary").is_visible()

            # Segundo supuesto: enunciados intercalados y modo examen.
            ex = fuentes["tai-l-2026-a"]
            setup(ex["id"], 2, "exam")
            saltar(85 + 3)
            assert page.locator("#quiz").get_by_text("En un momento determinado", exact=False).count() >= 1
            saltar(85 + 13)
            assert page.locator("#quiz").get_by_text("En los servidores RHEL 8.8", exact=False).count() >= 1
            assert page.locator("#open-case").is_visible()
            for ancho in (320,390,1280):
                page.set_viewport_size({"width":ancho,"height":920})
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
            assert not errores_js, errores_js
            browser.close()
    finally:
        servidor.shutdown()
        servidor.server_close()
    print("Exámenes oficiales: fuentes, modos de corrección, transición, enunciado, reservas, puntuación y navegación verificados.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium")
    verificar(parser.parse_args().chromium)
