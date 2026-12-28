"""Comprobar datos, identidad visual y color del contenido en las apps."""
import argparse
from collections import Counter
import functools
import http.server
import json
import threading

from playwright.sync_api import sync_playwright

from .apps_web import REPOSITORIO, REFERENCIA, SALIDA, publicar_enlaces
from .pdf.cuestionarios import explicacion_markdown
from .pdf.validar_tests import leer_tests
from .pdf.validar_supuestos import leer_supuestos
from .pdf.estilo import COLORES_BLOQUES
from .pdf.programa import MODALIDADES_SUPUESTOS


def rgb(hexadecimal):
    return "rgb(" + ", ".join(str(int(hexadecimal[i:i+2],16)) for i in (1,3,5)) + ")"


def verificar_datos(repositorio=REPOSITORIO, referencia=REFERENCIA):
    """Cotejar todas las preguntas publicadas con los JSON canónicos."""
    for app, documentos in (
        ("tests", [(ruta, documento) for ruta, _, documento in leer_tests()]),
        ("practico", leer_supuestos()),
    ):
        publicados = json.loads((SALIDA / app / "data.json").read_text(encoding="utf-8"))
        assert len(publicados) == len(documentos), app
        cantidad = 0
        for (ruta, original), publicado in zip(documentos, publicados):
            assert publicado["id"] == original["id"] and publicado["title"] == original["title"], ruta
            if app == "practico":
                assert publicado["statement"] == original["statement"], ruta
                nombre, bloques = MODALIDADES_SUPUESTOS[original["modality"]]
                assert publicado["modality"] == original["modality"], ruta
                assert publicado["modalityLabel"] == nombre and publicado["blocks"] == list(bloques), ruta
            assert len(publicado["questions"]) == len(original["questions"]), ruta
            for q, web in zip(original["questions"], publicado["questions"]):
                fuente = (ruta, q["id"])
                prompt = q["prompt"]
                if app == "tests":
                    prompt = "\n".join(l.rstrip() for l in prompt.splitlines() if l.strip())
                assert web["id"] == q["id"] and web["prompt"] == prompt, fuente
                assert web["options"] == q["options"], fuente
                assert web["correct"] == "ABCD".index(q["answer"]), fuente
                assert web["explanation"] == publicar_enlaces(
                    explicacion_markdown(q), ruta, repositorio, referencia), fuente
                cantidad += 1
        print(f"{app}: {cantidad} preguntas publicadas cotejadas con sus JSON fuente.")


def seleccionar_temas(page, ids):
    """Seleccionar varios bloques y después únicamente los temas solicitados."""
    assert page.locator(".topic-group[open]").count() == 0
    page.locator("#all-blocks").uncheck()
    assert page.locator("#start").is_disabled()
    for bloque in sorted({id.split(".")[0] for id in ids}):
        page.locator(f'#blocks input[value="{bloque}"]').check()
    assert page.locator(".topic-group[open]").count() == 0
    page.locator("#all-topics").uncheck()
    assert page.locator(".topic-group[open]").count() == 0
    assert page.locator("#start").is_disabled()
    for id in ids:
        bloque = id.split(".")[0]
        grupo = page.locator(f'.topic-group[data-block="{bloque}"]')
        if grupo.get_attribute("open") is None:
            grupo.locator("summary").click()
        entrada = grupo.locator(f'input[data-topic="{id}"]')
        abiertos = page.locator(".topic-group[open]").count()
        entrada.check()
        assert grupo.get_attribute("open") is not None
        entrada.uncheck()
        assert grupo.get_attribute("open") is not None
        entrada.check()
        assert page.locator(".topic-group[open]").count() == abiertos
    assert not page.locator("#start").is_disabled()


def comprobar_sorteo_multitema(page, base, app):
    banco = json.loads((SALIDA / app / "data.json").read_text(encoding="utf-8"))
    campo = "questions" if app == "tests" else "flashcards"
    cantidades = {tema["id"]: len(tema[campo]) for tema in banco}
    for temas, cantidad in ((["II.2", "II.5", "III.1"], 7),
                            (["II.2", "II.5", "III.1", "III.3", "III.5"], 20)):
        page.goto(base + app + "/")
        page.locator("#setup").wait_for(state="visible")
        seleccionar_temas(page, temas)
        assert page.locator("#topic-status").inner_text().startswith(f"{len(temas)} de ")
        assert int(page.locator("#quantity").get_attribute("max")) == sum(cantidades[t] for t in temas)
        # Ocultar un bloque excluye sus temas, restaurarlo mantiene su selección.
        page.locator('#blocks input[value="II"]').uncheck()
        assert not page.locator('.topic-group[data-block="II"]').is_visible()
        assert int(page.locator("#quantity").get_attribute("max")) == sum(cantidades[t] for t in temas if t.startswith("III."))
        assert page.locator('.topic-group[data-block="III"]').get_attribute("open") is not None
        page.locator('#blocks input[value="II"]').check()
        assert page.locator('.topic-group[data-block="II"]').get_attribute("open") is None
        assert page.locator('.topic-group[data-block="III"]').get_attribute("open") is not None
        assert int(page.locator("#quantity").get_attribute("max")) == sum(cantidades[t] for t in temas)
        page.locator("#quantity").fill(str(cantidad))
        expected_distribution = "4 por tema." if cantidad == 20 else "2 o 3 por tema"
        assert expected_distribution in page.locator("#distribution").inner_text()
        # La lista desplegada completa debe seguir siendo usable en móvil.
        page.set_viewport_size({"width": 320, "height": 844})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
        page.set_viewport_size({"width": 390, "height": 844})
        if app == "tests":
            page.locator("input[name=mode][value=exam]").check()
        page.locator("#start").click()
        selector = "#quiz" if app == "tests" else "#study"
        page.locator(selector).wait_for(state="visible")
        reparto = Counter()
        vistos = set()
        for i in range(cantidad):
            tema = page.locator("#topic").inner_text().split()[1]
            reparto[tema] += 1
            texto = page.locator("#prompt" if app == "tests" else "#text").inner_text()
            assert (tema, texto) not in vistos, (app, tema, texto)
            vistos.add((tema, texto))
            if app == "flashcards":
                page.locator("#known").click()
            elif i < cantidad - 1:
                page.locator("#next").click()
        assert set(reparto) == set(temas), (app, reparto)
        assert sum(reparto.values()) == cantidad and max(reparto.values()) - min(reparto.values()) <= 1, (app, reparto)
        if cantidad == 20:
            assert set(reparto.values()) == {4}, (app, reparto)
        print(f"{app}: selección {temas}; reparto {dict(reparto)} sin repeticiones.")


def verificar(chromium=None, repositorio=REPOSITORIO, referencia=REFERENCIA):
    verificar_datos(repositorio.rstrip("/"), referencia)
    servidor = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(http.server.SimpleHTTPRequestHandler,
                                            directory=str(SALIDA)))
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{servidor.server_port}/"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(**({"executable_path": chromium} if chromium else {}))
            page = browser.new_page(viewport={"width":390,"height":844}, has_touch=True, is_mobile=True)
            errores = []
            page.on("pageerror", lambda e: errores.append(str(e)))

            # Portal y cinco apps: mismo logotipo y cuadrícula, sin cajas
            # redondeadas ni bordes desiguales. Comprobar tamaños reales.
            for width in (320, 390, 1280):
                page.set_viewport_size({"width":width,"height":920})
                for ruta in ("", "apuntes/", "flashcards/", "tests/", "practico/", "examenes/"):
                    page.goto(base + ruta)
                    if ruta:
                        page.locator("#setup").wait_for(state="visible")
                    secciones = ["apuntes/", "flashcards/", "tests/", "practico/", "examenes/"]
                    if ruta:
                        menu = page.locator("nav[aria-label='Apps de estudio'] a")
                        assert menu.all_text_contents() == [
                            "Apuntes", "Flashcards", "Tests", "Supuestos", "Exámenes", "GitHub"
                        ], ruta
                        assert menu.evaluate_all("els => els.slice(0, -1).map(a => a.href)") == [
                            base + seccion for seccion in secciones
                        ], ruta
                        nombre = ["Apuntes", "Flashcards", "Tests", "Supuestos", "Exámenes"][secciones.index(ruta)]
                        assert page.title() == f"{nombre} TAI AGE", ruta
                        assert page.locator(".page-intro h1").inner_text() == f"{nombre} TAI AGE", ruta
                        activa = page.locator("nav a[aria-current=page]")
                        assert activa.count() == 1 and activa.evaluate("a => a.href") == base + ruta
                    else:
                        assert page.locator(".landing .panel h2").all_text_contents() == [
                            "Apuntes", "Flashcards", "Tests", "Supuestos", "Exámenes"
                        ]
                        assert page.locator(".landing .panel a").evaluate_all("els => els.map(a => a.href)") == [
                            base + seccion for seccion in secciones
                        ]
                        assert page.locator(".landing-number").all_text_contents() == [
                            f"{numero:02d}." for numero in range(1, 6)
                        ]
                    enlace = page.locator(".topbar a[data-repository-link]")
                    assert enlace.count() == 1 and enlace.is_visible()
                    assert enlace.get_attribute("href") == repositorio.rstrip("/"), (ruta, enlace.get_attribute("href"))
                    logo = page.locator(".brand img")
                    assert logo.get_attribute("src").endswith("/tortuga.svg")
                    page.wait_for_function("() => document.querySelector('.brand img').naturalWidth > 0")
                    assert page.locator('link[rel=icon]').get_attribute("href") == logo.get_attribute("src")
                    assert page.evaluate("""() => {
                        const css = getComputedStyle(document.documentElement);
                        return css.backgroundImage.includes('linear-gradient') &&
                          css.getPropertyValue('--graph-step').trim() === '5mm' &&
                          document.documentElement.scrollWidth <= innerWidth + 1;
                    }"""), (ruta, width)
                    assert page.locator(".panel:visible, button:visible, select:visible, .choice:visible, a.button:visible").evaluate_all(
                        "els => els.every(e => getComputedStyle(e).borderRadius === '0px')"
                    ), (ruta,width)
            page.set_viewport_size({"width":390,"height":844})

            def comprobar(neutro, selector, bloque):
                assert page.locator(neutro).get_attribute("data-block") == bloque
                estilos = page.locator(selector).evaluate("""e => {
                    const css = getComputedStyle(e);
                    return [css.borderTopColor, css.borderRightColor, css.borderBottomColor, css.borderLeftColor,
                            css.borderTopWidth, css.borderRightWidth, css.borderBottomWidth, css.borderLeftWidth,
                            css.borderRadius];
                }""")
                assert estilos == [rgb(COLORES_BLOQUES[bloque])] * 4 + ["1px"] * 4 + ["0px"], (selector,bloque,estilos)
                # La navegación no cambia con el bloque.
                color = page.locator("nav a[aria-current=page]").evaluate("e => getComputedStyle(e).color")
                assert color == rgb("#174A9C"), color

            # Apuntes: probar selección real de un tema de cada bloque.
            page.goto(base + "apuntes/")
            page.locator("#setup").wait_for(state="visible")
            for number, block in enumerate(COLORES_BLOQUES, 1):
                page.select_option("#block",str(number))
                page.locator("#setup button[type=submit]").click()
                page.locator("#session").wait_for(state="visible")
                comprobar("#session","#card",block)
                page.locator("#back").click()

            # Tests: el muestreo de cuatro preguntas garantiza una por bloque.
            page.goto(base + "tests/")
            page.locator("#setup").wait_for(state="visible")
            page.locator("#quantity").fill("4")
            page.locator("input[name=mode][value=exam]").check()
            page.locator("#start").click()
            page.locator("#quiz").wait_for(state="visible")
            seen = set()
            for i in range(4):
                bloque=page.locator("#topic").inner_text().split()[1].split(".")[0]
                comprobar("#question-panel","#question-panel",bloque)
                seen.add(bloque)
                if i < 3: page.locator("#next").click()
            assert seen == set(COLORES_BLOQUES)

            # Tests: el límite de un tema se obtiene del banco, también por encima de 100.
            tests=json.loads((SALIDA/"tests/data.json").read_text(encoding="utf-8"))
            tema=max(tests,key=lambda t:len(t["questions"]))
            total=len(tema["questions"])
            page.goto(base + "tests/")
            page.locator("#setup").wait_for(state="visible")
            seleccionar_temas(page, [tema["id"]])
            assert int(page.locator("#quantity").get_attribute("max")) == total
            page.locator("#quantity").fill(str(total))
            page.locator("input[name=mode][value=exam]").check()
            page.locator("#start").click()
            page.locator("#quiz").wait_for(state="visible")
            assert page.locator("#position").inner_text() == f"Pregunta 1 de {total}"

            # Flashcards: cuatro bloques en una misma sesión, avance y giro.
            page.goto(base + "flashcards/")
            page.locator("#setup").wait_for(state="visible")
            assert page.locator('label[for="quantity"]').inner_text() == "Número de flashcards"
            assert "flashcards" in page.locator("#range").inner_text()
            page.locator("#quantity").fill("4")
            page.locator("#start").click()
            page.locator("#study").wait_for(state="visible")
            seen = set()
            for _ in range(4):
                bloque=page.locator("#topic").inner_text().split()[1].split(".")[0]
                comprobar("#study","#card",bloque)
                page.locator("#card").click()
                comprobar("#study","#card",bloque)
                seen.add(bloque)
                page.locator("#known").click()
            assert seen == set(COLORES_BLOQUES)
            assert page.locator("#done").is_visible()

            # El algoritmo común sortea de nuevo, también con cantidades que
            # no son múltiplo del número de temas o un tema de poca capacidad.
            page.goto(base + "tests/")
            assert page.evaluate("""async () => {
                const {sampleBalanced} = await import('../assets/bank.js');
                const topics = Array.from({length: 5}, (_, i) => ({
                    block: i < 2 ? 'II' : 'III',
                    entries: Array.from({length: 100}, (_, j) => ({id: i + ':' + j, theme: i}))
                }));
                const counts = sample => topics.map((_, i) => sample.filter(x => x.theme === i).length);
                const draws = new Set();
                for (let i=0; i<10; i++) {
                    const sample = sampleBalanced(topics, 20);
                    if (new Set(sample.map(x=>x.id)).size !== 20 || counts(sample).some(n=>n!==4)) return false;
                    draws.add(sample.map(x=>x.id).sort().join(','));
                    const extra=counts(sampleBalanced(topics,23));
                    if (Math.max(...extra)-Math.min(...extra)!==1) return false;
                }
                const limited=topics.map((topic,i)=>({...topic, entries: i ? topic.entries : topic.entries.slice(0,1)}));
                return draws.size === 10 && counts(sampleBalanced(limited,21)).join(',') === '1,5,5,5,5';
            }""")
            # Selección múltiple real y reparto equitativo en ambos bancos.
            comprobar_sorteo_multitema(page, base, "tests")
            comprobar_sorteo_multitema(page, base, "flashcards")

            # Modalidades, filtrado, estados vacíos, color por pregunta y ribete del enunciado.
            casos=json.loads((SALIDA/"practico/data.json").read_text(encoding="utf-8"))
            page.goto(base + "practico/")
            page.locator("#setup").wait_for(state="visible")
            assert page.locator("#case-select").is_disabled()
            assert page.locator("#start").is_disabled()
            for modalidad, (_, bloques) in MODALIDADES_SUPUESTOS.items():
                page.goto(base + "practico/")
                page.locator("#setup").wait_for(state="visible")
                disponibles = [c for c in casos if c["modality"] == modalidad]
                page.locator(f'input[name=modality][value="{modalidad}"]').check()
                assert page.locator("#case-select option").count() == 1 + len(disponibles)
                assert page.locator("#start").is_disabled()
                assert page.locator("#case-select").is_disabled() == (not disponibles)
                if not disponibles:
                    assert "Todavía no hay supuestos" in page.locator("#modality-status").inner_text()
                    continue
                caso = disponibles[0]
                page.select_option("#case-select", str(caso["id"]))
                assert not page.locator("#start").is_disabled()
                otra = next(m for m in MODALIDADES_SUPUESTOS if m != modalidad)
                page.locator(f'input[name=modality][value="{otra}"]').check()
                assert page.locator("#case-select").input_value() == ""
                assert page.locator("#start").is_disabled()
                page.locator(f'input[name=modality][value="{modalidad}"]').check()
                page.select_option("#case-select", str(caso["id"]))
                page.locator("input[name=mode][value=exam]").check()
                page.locator("#start").click()
                page.locator("#quiz").wait_for(state="visible")
                for i,q in enumerate(caso["questions"]):
                    if q.get("block"): comprobar("#question-panel","#question-panel",q["block"])
                    if i < len(caso["questions"])-1: page.locator("#next").click()
                page.locator("#open-case").click()
                comprobar("#case-dialog","#case-dialog",bloques[-1])
                assert page.locator("#case-dialog .case-ribbon > span").evaluate_all(
                    "nodes => nodes.map(n => n.dataset.block)") == list(bloques)
                assert page.locator("#case-dialog .case-ribbon > span").evaluate_all(
                    "nodes => nodes.map(n => getComputedStyle(n).backgroundColor)") == [
                        rgb(COLORES_BLOQUES[bloque]) for bloque in bloques]
                page.locator("#case-dialog button").click()
            # Una modalidad vacía hoy debe funcionar también cuando reciba su primer caso.
            # Interceptar únicamente la respuesta en la prueba: no añadir ejercicios a las fuentes.
            if not any(c["modality"] == "sistemas" for c in casos):
                prueba = {
                    **casos[0], "id": max(c["id"] for c in casos) + 1,
                    "title": "Caso temporal de prueba", "modality": "sistemas",
                    "modalityLabel": "Sistemas", "blocks": ["II", "IV"],
                    "questions": [{**q, "block": "IV" if q.get("block") == "III" else q.get("block")}
                                  for q in casos[0]["questions"]],
                }
                page.route("**/practico/data.json", lambda route: route.fulfill(json=[*casos, prueba]))
                try:
                    page.goto(base + "practico/")
                    page.locator("#setup").wait_for(state="visible")
                    page.locator('input[name=modality][value="sistemas"]').check()
                    assert page.locator("#case-select option").count() == 2
                    page.select_option("#case-select", str(prueba["id"]))
                    page.locator("input[name=mode][value=exam]").check()
                    page.locator("#start").click()
                    page.locator("#quiz").wait_for(state="visible")
                    assert "Sistemas" in page.locator("#case-label").inner_text()
                    page.locator("#open-case").click()
                    comprobar("#case-dialog","#case-dialog","IV")
                    assert page.locator("#case-dialog .case-ribbon > span").evaluate_all(
                        "nodes => nodes.map(n => n.dataset.block)") == ["II", "IV"]
                    page.locator("#case-dialog button").click()
                finally:
                    page.unroute("**/practico/data.json")
            assert not errores, errores
            browser.close()
    finally:
        servidor.shutdown()
        servidor.server_close()
    print("Identidad de cuaderno, logo y colores de bloque verificados en portal y cinco apps.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium")
    parser.add_argument("--repositorio", default=REPOSITORIO)
    parser.add_argument("--referencia", default=REFERENCIA)
    args = parser.parse_args()
    verificar(args.chromium, args.repositorio, args.referencia)
