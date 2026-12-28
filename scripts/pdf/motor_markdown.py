#!/usr/bin/env python3
"""Motor compartido de Markdown, Mermaid y PDF. No selecciona contenidos."""
import argparse
from contextlib import contextmanager
import functools
import html
import http.server
import re
import subprocess
import tempfile
import threading
from pathlib import Path
from urllib.parse import urljoin

import fitz

from ..configuracion import origen_github
from .estilo import AUTOR
from .estilo.cuadricula import Cuadricula, comprobar_cuadricula
from .estilo.pies import FIRMA, comprobar_firma, escribir_firma
from .estilo.portadas import comprobar_portada, decorar_portada
from .estilo.ribetes import bloque_de_titulo, comprobar_ribete, pintar_ribete
from .validar_fuentes import separar_fuentes_apunte
from playwright.sync_api import sync_playwright

from .programa import ROOT
MM = 72 / 25.4

CSS = """
@page { size: A4 portrait; margin: 20mm 15mm 20mm 25mm;
  @top-left { content: none; } @bottom-center { content: none; }
}
html, body { margin: 0; padding: 0; }
body.tai-tema { max-width: none; }
.tai-tema figure, .tai-tema .figura-impresa {
  display: block; break-inside: avoid-page; page-break-inside: avoid;
  margin: 8pt 0; max-width: 100%; text-align: center;
}
.tai-tema .figura-impresa > p { margin: 0 0 6pt; }
.tai-tema .figura-impresa > p > strong { color: #174A9C; }
.tai-tema figure img, .tai-tema .figura-impresa img {
  display: block; margin: auto; max-width: 170mm; max-height: 215mm;
  width: auto; height: auto; object-fit: contain;
}
.tai-tema .figura-impresa svg { display: block; margin: auto; max-width: 100%; }
.tai-tema pre { white-space: pre-wrap; overflow-wrap: anywhere; overflow: visible; }
.tai-tema pre code { white-space: inherit; overflow-wrap: anywhere; }
.tai-tema .portada { text-align: center; padding-top: 65mm; }
.tai-tema .portada h1 { font-size: 32pt; line-height: 1.2; }
.tai-tema .portada h2 { font-size: 23pt; margin-top: 12pt; }
.tai-tema .portada p { margin-top: 22pt; }
.tai-tema .indice h1 { font-size: 22pt; }
.tai-tema .entrada { display: flex; align-items: baseline; gap: 8pt;
  break-inside: avoid-page; page-break-inside: avoid; margin: 0 0 7pt; }
.tai-tema .entrada .texto { flex: 1; }
.tai-tema .entrada .pagina { min-width: 36pt; text-align: right; font-weight: 600; }
.tai-tema .entrada .pagina { flex-shrink: 0; }
.tai-tema .entrada-seccion { margin-top: 12pt; break-after: avoid-page; page-break-after: avoid; }
.tai-tema .entrada-seccion h2 { flex: 1; margin: 0; }
.tai-tema .entrada-seccion .pagina { color: #174A9C; }
.tai-tema .entrada-solucion { padding-left: 4mm; }
.tai-tema .entrada-test .pagina { min-width: 76pt; white-space: nowrap; }
.tai-tema .indice h3 { margin-top: 10pt; }
.tai-tema .tai-pregunta {
  break-inside: avoid-page; page-break-inside: avoid;
  margin: 0 0 10pt;
}
.tai-tema .tai-pregunta > p { margin: 0 0 4pt; }
.tai-tema .tai-pregunta > ul { list-style: none; padding-inline-start: 4mm; margin: 0; }
.tai-tema .tai-enunciado-practico {
  display: flow-root;
  break-after: page;
  font-size: 10.5pt;
  line-height: 1.22;
}
.tai-tema .tai-enunciado-practico h1 { line-height: 1.16; margin: 0 0 6pt; }
.tai-tema .tai-enunciado-practico h2 { line-height: 1.2; margin: 8pt 0 5pt; }
.tai-tema .tai-enunciado-practico h3 { line-height: 1.2; margin: 6pt 0 3pt; }
.tai-tema .tai-enunciado-practico p { margin: 0 0 4pt; }
.tai-tema .tai-enunciado-practico code { line-height: inherit; }
.tai-tema .tai-enunciado-practico figure { margin: 4pt 0; }
.tai-tema .tai-enunciado-practico.tai-enunciado-compacto { font-size: 10.25pt; line-height: 1.17; }
.tai-tema .tai-enunciado-practico.tai-enunciado-compacto p { margin-bottom: 3pt; }
.tai-tema .tai-enunciado-practico figcaption { display: none; }
.tai-tema .tai-inicio-cuestionario { margin-top: 0; margin-bottom: 8pt; }
.tai-tema .tai-cuestionario-practico { font-size: 11pt; line-height: 1.33; }
.tai-tema .tai-pregunta-practica {
  display: flow-root; break-inside: avoid-page; page-break-inside: avoid;
  margin: 0 0 9pt;
}
.tai-tema .tai-pregunta-practica.tai-pregunta-larga {
  break-inside: auto; page-break-inside: auto;
}
.tai-tema .tai-pregunta-practica h3 { font-size: 11.5pt; line-height: 1.25; margin: 0 0 4pt; }
.tai-tema .tai-pregunta-practica p { margin: 0 0 4pt; }
.tai-tema .tai-pregunta-practica pre {
  font-size: 9.5pt; line-height: 1.28; margin: 5pt 0; padding: 1.5mm 2mm;
}
.tai-tema .tai-pregunta-practica :not(pre) > code { font-size: 10pt; line-height: inherit; }
.tai-tema .tai-pregunta-practica > ul {
  list-style: none; margin: 4pt 0 0; padding: 0;
  break-inside: avoid-page; page-break-inside: avoid;
}
.tai-tema .tai-pregunta-practica > ul > li {
  padding-left: 6mm; text-indent: -6mm; margin: 0 0 2.5pt;
  break-inside: avoid-page; page-break-inside: avoid;
}
.tai-tema .tai-pregunta-practica > ul > li > p { text-indent: inherit; margin: 0; }
.tai-tema .tai-solucionario table { font-size: 10.5pt; }
.tai-tema .tai-solucionario-practico table {
  table-layout: fixed; width: 100%; margin-top: 12pt; font-size: 12pt;
  break-inside: avoid-page; page-break-inside: avoid;
}
.tai-tema .tai-solucionario-practico table :is(th,td) {
  padding: 2.2mm; text-align: center;
}
.tai-tema .tai-solucionario table :is(th, td) { padding: 1mm; text-align: center; }
.tai-tema .tai-anexo section.level2 { break-inside: avoid-page; page-break-inside: avoid; }
"""

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    # Se fija el tipo MIME de los módulos de Mermaid para evitar valores
    # incorrectos procedentes de la configuración del sistema.
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                       ".mjs": "text/javascript"}

    def log_message(self, *args):
        pass

def pdf_bytes(page, body, base, css, render=False, questions=0, practical_statement=False,
              practical_questions=0):
    page.goto(base, wait_until="domcontentloaded")
    page.set_content(
        '<!doctype html><html lang="es"><head><meta charset="utf-8">'
        '<base href="' + html.escape(base, quote=True) + '"><style>' + css +
        '</style></head><body class="tai-tema">' + body + '</body></html>',
        wait_until="load",
    )
    page.emulate_media(media="print")
    if questions:
        count = page.evaluate("""() => {
          const ps = [...document.querySelectorAll('p')].filter(p =>
            p.firstElementChild?.tagName === 'STRONG' &&
            p.firstChild === p.firstElementChild &&
            /^\d+\.$/.test(p.firstElementChild.textContent.trim()));
          const supportingTags = new Set(['P', 'PRE', 'DIV', 'FIGURE', 'TABLE', 'BLOCKQUOTE']);
          for (const [i, p] of ps.entries()) {
            const nextQuestion = ps[i + 1];
            const support = [];
            let ul = p.nextElementSibling;
            // Keep diagrams, snippets, and other prompt material with this question.
            while (ul && ul !== nextQuestion && supportingTags.has(ul.tagName)) {
              support.push(ul);
              ul = ul.nextElementSibling;
            }
            if (p.firstElementChild.textContent.trim() !== String(i+1) + '.' ||
                ul?.tagName !== 'UL' || ul.children.length !== 4)
              throw new Error('Pregunta o alternativas no reconocidas: ' + (i+1));
            const section = document.createElement('section');
            section.className = 'tai-pregunta';
            p.before(section);
            section.append(p, ...support, ul);
          }
          return ps.length;
        }""")
        if count != questions:
            raise RuntimeError(f"Preguntas maquetadas: {count}/{questions}")
    result = {"count": 0, "failures": []}
    if render:
        result = page.evaluate("""async () => {
          const m = (await import('/node_modules/mermaid/dist/mermaid.esm.min.mjs')).default;
          m.initialize({startOnLoad:false, securityLevel:'strict', htmlLabels:false,
            maxTextSize:100000, theme:'base'});
          await document.fonts.ready;
          const blocks = [...document.querySelectorAll('pre.mermaid, pre > code.language-mermaid, div.mermaid')];
          const unique = [...new Set(blocks.map(n => n.tagName === 'CODE' ? n.parentElement : n))];
          const failures = [];
          let count = 0;
          for (const block of unique) {
            try {
              const source = block.textContent;
              await m.parse(source);
              const out = await m.render('tai-diagrama-' + count, source);
              const fig = document.createElement('figure');
              fig.className = 'figura-impresa';
              fig.innerHTML = out.svg;
              const svg = fig.querySelector('svg');
              if (!svg) throw new Error('SVG ausente');
              // Mermaid puede serializar los espacios inseparables como texto
              // literal (&nbsp;) en etiquetas SVG. Normalizar solo los nodos
              // de texto, nunca el marcado, las expresiones ni el HTML del tema.
              const spaceEntity = /&(?:amp;)*(?:nbsp|#0*160|#x0*a0);/gi;
              let normalized = 0;
              for (const label of svg.querySelectorAll('text, foreignObject')) {
                const walker = document.createTreeWalker(label, NodeFilter.SHOW_TEXT);
                while (walker.nextNode()) {
                  const node = walker.currentNode;
                  node.data = node.data.replace(spaceEntity, () => {
                    normalized++;
                    return String.fromCharCode(160);
                  });
                }
              }
              for (const label of svg.querySelectorAll('text, foreignObject')) {
                if (/&(?:amp;)*(?:nbsp|#0*160|#x0*a0);/i.test(label.textContent))
                  throw new Error('Entidad de espacio inseparable visible en etiqueta SVG');
              }
              if (normalized) console.log('Espacios Mermaid normalizados: ' + normalized);
              const box = svg.viewBox.baseVal;
              if (!box.width || !box.height) throw new Error('viewBox no válido');
              const scale = Math.min(1, (170*96/25.4)/box.width, (215*96/25.4)/box.height);
              svg.setAttribute('width', String(box.width*scale));
              svg.setAttribute('height', String(box.height*scale));
              svg.style.width = box.width*scale + 'px';
              svg.style.height = box.height*scale + 'px';
              svg.style.maxWidth = '100%';
              block.replaceWith(fig);
              if (scale < 0.75) console.warn('Diagrama reducido: ' + (count+1));
            } catch(e) { failures.push({numero:count+1, mensaje:String(e)}); }
            count++;
          }
          return {count, failures};
        }""")
    if result["failures"]:
        raise RuntimeError("Mermaid: " + str(result["failures"]))
    errors = page.evaluate("""async () => {
      for (const img of document.querySelectorAll('img')) {
        if (img.closest('figure')) continue;
        const parent = img.parentElement;
        if (parent.tagName === 'P' && parent.children.length === 1 && !parent.textContent.trim()) {
          const fig = document.createElement('figure');
          fig.className = 'figura-impresa';
          parent.replaceWith(fig); fig.append(img);
        }
      }
      for (const fig of document.querySelectorAll('figure')) {
        fig.classList.add('figura-impresa');
        const prev = fig.previousElementSibling;
        if (prev && prev.tagName === 'P' && prev.children.length === 1 &&
            prev.firstElementChild.tagName === 'STRONG' &&
            prev.textContent.trim() === prev.firstElementChild.textContent.trim()) fig.prepend(prev);
      }
      await document.fonts.ready;
      const errors = [];
      // Reservar el ancho de la palabra más larga de cada cabecera.
      let headers = 0, words = 0;
      for (const table of document.querySelectorAll('table')) {
        for (const col of table.querySelectorAll(':scope > colgroup > col')) {
          col.style.removeProperty('width');
          col.removeAttribute('width');
        }
        for (const th of table.querySelectorAll('th')) {
          headers++;
          const label = th.textContent.trim();
          if (label && !/\\s/u.test(label)) th.classList.add('tai-cabecera-breve');
          const walker = document.createTreeWalker(th, NodeFilter.SHOW_TEXT);
          const nodes = [];
          while (walker.nextNode()) nodes.push(walker.currentNode);
          for (const node of nodes) {
            const frag = document.createDocumentFragment();
            for (const token of node.data.split(/(\\s+)/u)) {
              if (!token) continue;
              if (/^\\s+$/u.test(token)) frag.append(token);
              else {
                const span = document.createElement('span');
                span.className = 'tai-palabra-cabecera';
                span.textContent = token;
                frag.append(span);
                words++;
              }
            }
            node.replaceWith(frag);
          }
          const spans = [...th.querySelectorAll('.tai-palabra-cabecera')];
          const longest = Math.max(0, ...spans.map(x => x.getBoundingClientRect().width));
          th.style.minWidth = Math.ceil(longest + 1) + 'px';
        }
        const maxWidth = 170*96/25.4;
        if (table.getBoundingClientRect().width > maxWidth + 1) {
          table.classList.add('tai-tabla-compacta');
        }
        if (table.getBoundingClientRect().width > maxWidth + 2) {
          errors.push('Tabla demasiado ancha: ' + [...table.querySelectorAll('thead th')].map(th => th.textContent.trim()).join(' | '));
        }
        for (const th of table.querySelectorAll('th')) {
          const cell = th.getBoundingClientRect();
          for (const word of th.querySelectorAll('.tai-palabra-cabecera')) {
            const range = document.createRange();
            range.selectNodeContents(word);
            const rects = [...range.getClientRects()].filter(r => r.width > 0);
            const rows = new Set(rects.map(r => Math.round(r.top)));
            if (rows.size > 1 || rects.some(r => r.left < cell.left-1 || r.right > cell.right+1)) {
              errors.push('Cabecera partida o desbordada: ' + th.textContent.trim() + ' / ' + word.textContent);
            }
          }
        }
      }
      console.log('Cabeceras comprobadas: ' + headers + ' | palabras: ' + words);
      for (const img of document.images) {
        try { await img.decode(); } catch(e) { errors.push(img.getAttribute('src')); }
        if (!img.naturalWidth) errors.push(img.getAttribute('src'));
      }
      for (const fig of document.querySelectorAll('figure')) {
        if (fig.getBoundingClientRect().height > 245*96/25.4)
          errors.push('Figura demasiado alta: ' + fig.textContent.slice(0,120));
      }
      return errors;
    }""")
    if errors:
        raise RuntimeError("Imágenes o maquetación: " + str(errors))
    if practical_statement:
        metrics = page.evaluate("""async (expectedQuestions) => {
          const content = [...document.body.children];
          const heading = content.find(el =>
            el.tagName === 'H2' && el.textContent.trim() === '2. Cuestionario');
          if (!heading || content[0]?.tagName !== 'H1')
            throw new Error('No se encuentra la separación entre enunciado y cuestionario');

          const section = document.createElement('section');
          section.className = 'tai-enunciado-practico';
          content[0].before(section);
          for (const el of content.slice(0, content.indexOf(heading))) section.append(el);
          heading.classList.add('tai-inicio-cuestionario');
          const questionnaire = document.createElement('main');
          questionnaire.className = 'tai-cuestionario-practico';
          heading.before(questionnaire);
          questionnaire.append(heading, ...content.slice(content.indexOf(heading)+1));
          const elements = [...questionnaire.children].slice(1);
          let question = null;
          let n = 0;
          for (const el of elements) {
            if (el.tagName === 'H3') {
              const match = /^2\\.(\\d+)\\. Pregunta (\\d+)$/.exec(el.textContent.trim());
              if (!match || Number(match[1]) !== n+1 || Number(match[2]) !== n+1)
                throw new Error('Encabezado de pregunta no reconocido: ' + el.textContent);
              n++;
              question = document.createElement('section');
              question.className = 'tai-pregunta-practica';
              question.dataset.numero = String(n);
              el.before(question);
            }
            if (!question) throw new Error('Contenido fuera de una pregunta práctica');
            question.append(el);
          }
          if (n !== expectedQuestions) throw new Error('Preguntas maquetadas: ' + n);
          const groups = [...questionnaire.querySelectorAll(':scope > section')];
          for (const group of groups) {
            const alternatives = [...group.querySelectorAll(':scope > ul')].filter(list =>
              [...list.children].some(li => /^[A-D]\\)/.test(li.textContent.trim())));
            if (alternatives.length !== 1 || alternatives[0].children.length !== 4 ||
                [...alternatives[0].children].map(li => li.textContent.trim().slice(0,2)).join('') !== 'A)B)C)D)')
              throw new Error('Alternativas no reconocidas: ' + group.dataset.numero);
            if (group.getBoundingClientRect().height > 244 * 96 / 25.4)
              group.classList.add('tai-pregunta-larga');
          }
          // Los SVG propios se incorporan como vectores en el DOM de impresión;
          // así se mide el cuerpo de sus etiquetas, no solo el rectángulo de la figura.
          for (const img of section.querySelectorAll('figure img')) {
            const url = new URL(img.src);
            if (url.origin !== location.origin || !url.pathname.endsWith('.svg'))
              throw new Error('El diagrama del supuesto debe ser SVG vectorial local');
            const response = await fetch(url);
            if (!response.ok) throw new Error('SVG no disponible: ' + url.pathname);
            const xml = new DOMParser().parseFromString(await response.text(), 'image/svg+xml');
            const svg = xml.documentElement;
            if (svg.localName !== 'svg' || xml.querySelector('parsererror,script,foreignObject,image'))
              throw new Error('SVG no válido para impresión: ' + url.pathname);
            for (const el of svg.querySelectorAll('*')) {
              for (const attr of el.attributes) {
                if (/^on/i.test(attr.name) ||
                    (/^(?:href|xlink:href)$/.test(attr.name) && !attr.value.startsWith('#')))
                  throw new Error('Referencia externa o activa en SVG');
              }
            }
            const imported = document.importNode(svg, true);
            imported.setAttribute('aria-label', img.alt);
            img.replaceWith(imported);
          }
          await document.fonts.ready;

          // El alto útil A4 excluye los dos márgenes de 20 mm. El margen
          // extra de seguridad absorbe diferencias de redondeo en Chromium.
          const mm = 96 / 25.4;
          const budget = 254 * mm;
          const graphics = [...section.querySelectorAll('figure > :is(svg, img)')].map(el => {
            const rect = el.getBoundingClientRect();
            if (!rect.width || !rect.height) throw new Error('Diagrama sin dimensiones');
            return {el, width: rect.width, height: rect.height, display: el.style.display};
          });
          if (graphics.length !== 1) throw new Error('Se requiere un diagrama principal');
          const originalHeight = graphics.reduce((sum, g) => sum + g.height, 0);
          const height = () => section.getBoundingClientRect().height;
          for (const g of graphics) g.el.style.display = 'none';
          let available = budget - height();
          // Mantener 10,5 pt; compactar un poco más solo si el diagrama lo necesita.
          if (available < Math.min(originalHeight, 48 * mm) ||
              (!originalHeight && available < 0)) {
            section.classList.add('tai-enunciado-compacto');
            available = budget - height();
          }
          if (available < Math.min(originalHeight, 32 * mm) ||
              (!originalHeight && available < 0))
            throw new Error('El enunciado no cabe con tamaño legible');
          const maxWidth = section.clientWidth - 1;
          const widthScale = Math.min(...graphics.map(g => maxWidth / g.width));
          // Ampliar también SVG pequeños si el ancho y la altura disponibles lo permiten.
          const scale = originalHeight ? Math.min(1.3, widthScale, available / originalHeight) : 1;
          for (const g of graphics) {
            g.el.style.width = g.width * scale + 'px';
            g.el.style.height = g.height * scale + 'px';
            g.el.style.display = g.display;
          }
          // CSS px a puntos impresos: 72/96. La matriz incluye el viewBox,
          // las transformaciones y el escalado final de la figura.
          const labelSizes = graphics.flatMap(g => [...g.el.querySelectorAll('text, tspan')]
            .filter(t => t.textContent.trim() && !t.querySelector('tspan'))
            .map(t => {
              const matrix = t.getScreenCTM();
              if (!matrix) throw new Error('Etiqueta SVG no medible');
              const bounds = g.el.getBoundingClientRect();
              const label = t.getBoundingClientRect();
              if (label.left < bounds.left - 1 || label.right > bounds.right + 1 ||
                  label.top < bounds.top - 1 || label.bottom > bounds.bottom + 1)
                throw new Error('Etiqueta fuera del diagrama: ' + t.textContent);
              return parseFloat(getComputedStyle(t).fontSize) *
                Math.min(Math.hypot(matrix.a, matrix.b), Math.hypot(matrix.c, matrix.d)) * 0.75;
            }));
          if (!labelSizes.length || labelSizes.some(s => !Number.isFinite(s) || s < 9))
            throw new Error('Etiquetas del diagrama por debajo de 9 pt: ' + Math.min(...labelSizes).toFixed(2));
          if (height() > 257 * mm) throw new Error('Enunciado fuera del área A4');
          const end = section.lastElementChild?.textContent.trim().split(/\\s+/u).slice(-8).join(' ');
          return {height: Math.round(height() / mm),
            diagram: Math.round(originalHeight * scale / mm), scale: Math.round(scale * 100),
            minLabelPt: Math.min(...labelSizes).toFixed(2), end};
        }""", practical_questions)
        print(f"Enunciado A4: {metrics['height']} mm | diagrama {metrics['diagram']} mm "
              f"({metrics['scale']} %) | etiquetas mínimas {metrics['minLabelPt']} pt", flush=True)
    data = page.pdf(prefer_css_page_size=True, print_background=True)
    if practical_statement:
        with open_pdf(data) as doc:
            normalize = lambda value: " ".join(value.split())
            first = normalize(doc[0].get_text())
            second = normalize(doc[1].get_text()) if len(doc) > 1 else ""
            if ("2. Cuestionario" in first or not second.startswith("2. Cuestionario")
                    or "2.1. Pregunta 1" not in second):
                raise RuntimeError("El cuestionario no comienza en la segunda página")
            if metrics["end"] and re.sub(r"\s+", "", metrics["end"]) not in re.sub(r"\s+", "", first):
                raise RuntimeError("El final del enunciado no está en la primera página")
    return data, result["count"]

def validate_mermaid(page, paths, origin, fuentes=None):
    """Comprobar la sintaxis de todos los diagramas antes de maquetar el PDF."""
    diagrams = []
    for path in paths:
        source = fuentes[path] if fuentes is not None else path.read_text(encoding="utf-8")
        matches = list(re.finditer(
            r"^[ \t]*\x60{3}mermaid[ \t]*\n(.*?)^[ \t]*\x60{3}[ \t]*$",
            source, re.M | re.S))
        expected = sum(line.strip() == chr(96)*3 + "mermaid" for line in source.splitlines())
        if len(matches) != expected:
            raise RuntimeError(f"{path.relative_to(ROOT)}: bloques Mermaid sin cierre o no reconocidos.")
        for number, match in enumerate(matches, 1):
            diagrams.append(dict(
                path=path.relative_to(ROOT).as_posix(), number=number,
                line=source.count("\n", 0, match.start()) + 1,
                source=match.group(1)))
    page.goto(origin + "/", wait_until="domcontentloaded")
    failures = page.evaluate("""async (diagrams) => {
        const m = (await import('/node_modules/mermaid/dist/mermaid.esm.min.mjs')).default;
        m.initialize({startOnLoad:false, securityLevel:'strict', htmlLabels:false,
          maxTextSize:100000, theme:'base'});
        const failures = [];
        for (const {path, number, line, source} of diagrams) {
          try { await m.parse(source); }
          catch (e) { failures.push({path, number, line, message:String(e)}); }
        }
        return failures;
    }""", diagrams)
    if failures:
        details = "\n".join(
            f"{f['path']}:{f['line']} (diagrama {f['number']}): {f['message']}"
            for f in failures)
        raise RuntimeError("Validación previa de Mermaid:\n" + details)
    print(f"Mermaid: {len(diagrams)} diagramas comprobados antes de generar el PDF.", flush=True)


def open_pdf(data):
    return fitz.open(stream=data, filetype="pdf")



def index_body(items, index_pages):
    """Cada volumen arranca con una portada y con su propio índice."""
    p = 2 + index_pages
    parts = ['<main class="indice"><h1>Índice</h1>']
    block = None
    test_group = None
    for item in items:
        item["start"] = p
        if item["block"] != block:
            block = item["block"]
            if not item.get("test_group"):
                parts.append("<h2>" + html.escape(block) + "</h2>")
        if item.get("test_group") and item["test_group"] != test_group:
            test_group = item["test_group"]
            parts.append("<h2>" + html.escape(test_group) + "</h2>")
        extra = " entrada-solucion" if item.get("solution") else ""
        page_label = str(p)
        if item.get("test_group"):
            extra += " entrada-test"
            if item["pages"] > 1:
                page_label += "–" + str(p + item["pages"] - 1)
        parts.append('<div class="entrada' + extra + '"><span class="texto">' +
            html.escape(item["title"]) + '</span><span class="pagina">' +
            page_label + "</span></div>")
        p += item["pages"]
    return "".join(parts) + "</main>"


def export_volume(page, title, path, items, origin, css, author, expected_entries, nota_portada=True,
                  dibujar_cuadricula=True, con_ribete=True, comprobar_entradas=None, subtitulo=None):
    if not items or len(items) != expected_entries:
        raise RuntimeError(f"{title}: se esperaban {expected_entries} entradas.")
    firma = FIRMA if author is None else author
    metadato_autor = AUTOR if author is None else author
    cover, _ = pdf_bytes(page,
        '<main class="portada"><h1>' + html.escape(title) + '</h1></main>', origin + "/", css)
    with open_pdf(cover) as d:
        if len(d) != 1 or " ".join(d[0].get_text().split()) != title:
            raise RuntimeError(f"{title}: la portada debe contener solo su título.")
    index_pages = 1
    for _ in range(8):
        index, _ = pdf_bytes(page, index_body(items, index_pages), origin + "/", css)
        with open_pdf(index) as d:
            actual = len(d)
        if actual == index_pages:
            break
        index_pages = actual
    else:
        raise RuntimeError(f"{title}: el índice no converge.")

    bookmarks = [[1, "Portada", 1], [1, "Índice", 2]]
    headers = [""] + ["Índice"] * index_pages
    ribetes = [None] * (1 + index_pages)
    group = None
    with fitz.open() as out, Cuadricula() as cuadricula:
        for data in (cover, index):
            with open_pdf(data) as d:
                out.insert_pdf(d)
        for item in items:
            start = len(out) + 1
            if start != item["start"]:
                raise RuntimeError(f"{title}: el índice no coincide con la página real.")
            item_group = item.get("test_group") or item["block"]
            if item_group != group:
                group = item_group
                bookmarks.append([1, group, start])
            level = 3 if item.get("test_group") and item.get("solution") else 2
            bookmarks.append([level, item["title"], start])
            with open_pdf(item["data"]) as d:
                out.insert_pdf(d)
                headers.extend([group + " | " + item["header"]] * len(d))
                titulo_bloque = item.get("bloque_ribete", item_group)
                bloque = (item["ribete"] if "ribete" in item else bloque_de_titulo(titulo_bloque)) if con_ribete else None
                ribetes.extend([bloque] * len(d))
        for n, pdf_page in enumerate(out, 1):
            if dibujar_cuadricula:
                cuadricula.aplicar(pdf_page)
            width, height = pdf_page.rect.width, pdf_page.rect.height
            if abs(width - 210 * MM) > 1 or abs(height - 297 * MM) > 1:
                raise RuntimeError(f"{title}: la página {n} no es A4.")
            escribir_firma(pdf_page, firma)
            if n == 1:  # La portada lleva firma, pero no número visible.
                decorar_portada(pdf_page, title, nota_portada, subtitulo=subtitulo)
                continue
            if ribetes[n - 1] is not None:
                pintar_ribete(pdf_page, ribetes[n - 1])
            if headers[n - 1]:
                pdf_page.insert_textbox(fitz.Rect(25*MM, 8*MM, width-15*MM, 16*MM),
                    headers[n-1], fontsize=8, fontname="helv")
            pdf_page.insert_textbox(fitz.Rect(width-45*MM, height-13*MM, width-15*MM, height-6*MM),
                str(n), fontsize=9, fontname="helv", align=2)
        out.set_toc(bookmarks)
        out.set_metadata({"title": title, "author": metadato_autor, "subject": "TAI · Convocatoria 2026"})
        out.save(str(path), garbage=4, deflate=True)

    with fitz.open(path) as doc:
        if (len(doc) != 1 + index_pages + sum(item["pages"] for item in items)
                or doc.get_toc() != bookmarks or "Índice" not in doc[1].get_text()):
            raise RuntimeError(f"{title}: número de páginas, índice o marcadores incorrectos.")
        if doc.metadata["author"] != metadato_autor:
            raise RuntimeError(f"{title}: autor incorrecto en los metadatos.")
        comprobar_portada(doc[0], title, nota_portada, subtitulo=subtitulo)
        for n, pdf_page in enumerate(doc, 1):
            comprobar_firma(pdf_page, firma)
            if dibujar_cuadricula and n in (1, 2, 2 + index_pages, len(doc)):
                comprobar_cuadricula(pdf_page)
            if con_ribete:
                comprobar_ribete(pdf_page, ribetes[n - 1])
            if n > 1:
                w, h = pdf_page.rect.width, pdf_page.rect.height
                footer = fitz.Rect(w-40*MM, h-14*MM, w-14*MM, h-5*MM)
                if pdf_page.get_text(clip=footer).strip() != str(n):
                    raise RuntimeError(f"{title}: numeración incorrecta en la página {n}.")
        if comprobar_entradas is not None:
            comprobar_entradas(doc, items)
        print(f"PDF verificado: {path.name} | {len(doc)} páginas | {index_pages} de índice | "
              f"{len(items)} entradas | {sum(i['diagrams'] for i in items)} diagramas", flush=True)

def opciones(descripcion, *, admite_resaltado=False, modalidades=None):
    parser = argparse.ArgumentParser(description=descripcion)
    parser.add_argument("--directorio-salida", "--salida", dest="salida", type=Path,
                        default=ROOT / "dist", help="Directorio del PDF (por defecto, dist).")
    parser.add_argument("--autor", help="Autor de los metadatos y firma de pie personalizados.")
    parser.add_argument("--sin-nota-portada", action="store_true",
                        help="Omitir el subtítulo de la portada.")
    parser.add_argument("--chromium", help="Ruta opcional al ejecutable de Chromium")
    parser.add_argument("--sin-cuadricula", action="store_true",
                        help="No dibujar la cuadricula.")
    if admite_resaltado:
        parser.add_argument("--sin-resaltado", action="store_true",
                            help="Omitir el fondo fluorescente de los apuntes conservando su texto.")
    if modalidades is not None:
        parser.add_argument("--modalidad", choices=tuple(modalidades), help="Exportar solo esta modalidad de Supuestos.")
    args = parser.parse_args()
    if args.salida.suffix.lower() == ".pdf":
        parser.error("--directorio-salida requiere un directorio")
    return args


@contextmanager
def navegador(chromium, paths, fuentes=None):
    if not (ROOT / "node_modules/mermaid/dist/mermaid.esm.min.mjs").is_file():
        raise RuntimeError("Instale Mermaid: npm install --no-save --package-lock=false mermaid@11.12.0")
    css = (ROOT / "recursos/estilo.css").read_text(encoding="utf-8") + CSS
    server = http.server.ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    origin = "http://127.0.0.1:" + str(server.server_port)
    try:
        with sync_playwright() as pw:
            opts = {"headless": True}
            if chromium:
                opts["executable_path"] = chromium
            browser = pw.chromium.launch(**opts)
            try:
                page = browser.new_page(viewport={"width": 642, "height": 970})
                page.on("console", lambda msg: print(msg.text, flush=True)
                        if msg.type == "warning" or msg.text.startswith(
                            ("Cabeceras comprobadas:", "Espacios Mermaid normalizados:")) else None)
                page.set_default_timeout(120000)
                validate_mermaid(page, paths, origin, fuentes)
                yield page, origin, css
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()


def pandoc(*, path=None, source=None, secciones=False):
    cmd = ["pandoc", "--from=gfm+raw_html", "--to=html5", "--no-highlight"]
    if secciones:
        cmd.append("--section-divs")
    if path is not None:
        cmd.append(str(path))
    return subprocess.run(cmd, input=source, check=True, capture_output=True,
                          text=True, encoding="utf-8").stdout


def entrada_markdown(page, origin, css, path, titulo, bloque, cabecera,
                     respuesta=False, enunciado=False, comprobar=None, omitir_fuentes=False, source=None):
    if source is None:
        source = path.read_text(encoding="utf-8")
    if omitir_fuentes:
        # La bibliografía sigue en el Markdown; se excluye antes de maquetar.
        source, _ = separar_fuentes_apunte(source)
    body = pandoc(source=source)
    if respuesta:
        body = '<main class="tai-solucionario-practico">' + body + '</main>'
    base = origin + "/" + path.parent.relative_to(ROOT).as_posix() + "/"
    try:
        from .programa import PREGUNTAS_SUPUESTO
        data, count = pdf_bytes(page, body, base, css, render=True, practical_statement=enunciado,
                                practical_questions=PREGUNTAS_SUPUESTO if enunciado else 0)
    except Exception as exc:
        raise RuntimeError(str(path.relative_to(ROOT)) + ": " + str(exc)) from exc
    expected = sum(line.strip() == chr(96)*3 + "mermaid" for line in source.splitlines())
    if count != expected:
        raise RuntimeError(f"{path}: {count}/{expected} Mermaid renderizados")
    with open_pdf(data) as doc:
        pages = len(doc)
        if comprobar is not None:
            comprobar(doc)
    diagrams = 1 if enunciado else count
    print(f"{path.relative_to(ROOT)}: {pages} páginas, {diagrams} diagramas", flush=True)
    return dict(title=titulo, block=bloque, data=data, pages=pages, diagrams=diagrams,
                solution=respuesta, header=cabecera)


def html_anexo(path, source):
    repositorio, revision = origen_github()
    origen = path.relative_to(ROOT).as_posix()
    base = f"{repositorio}/blob/{revision}/{origen}"
    body = pandoc(source=source, secciones=True)
    body = re.sub(r'(<a\b[^>]*\bhref=")([^"]+)(")',
                  lambda m: m[1] + html.escape(urljoin(base, html.unescape(m[2]))) + m[3], body)
    return '<main class="tai-anexo">' + body + '</main>'


def entrada_anexo(page, origin, css, path, titulo, preguntas, source):
    data, count = pdf_bytes(page, html_anexo(path, source), origin + "/", css)
    with open_pdf(data) as doc:
        texto = "\n".join(pagina.get_text() for pagina in doc)
        encontradas = [int(n) for n in re.findall(r"\bPregunta\s+(\d+)\s*·\s*[A-D]\b", texto)]
        if encontradas != list(range(1, preguntas + 1)):
            raise RuntimeError(f"{path}: faltan respuestas explicadas o están fuera de orden en el PDF")
        paginas = len(doc)
    print(f"{path.relative_to(ROOT)}: {paginas} páginas de explicaciones", flush=True)
    return dict(title=titulo, block="Anexos explicativos", data=data, pages=paginas,
                diagrams=count, header=titulo)


def guardar(page, origin, css, args, titulo, nombre, items, esperadas, **opciones_pdf):
    args.salida.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=args.salida) as temp:
        path = Path(temp) / nombre
        export_volume(page, titulo, path, items, origin, css, args.autor, esperadas,
                      nota_portada=not args.sin_nota_portada,
                      dibujar_cuadricula=not args.sin_cuadricula, **opciones_pdf)
        path.replace(args.salida / nombre)
