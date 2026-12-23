async ({html, slug, source, repo, ref, origin}) => {
  // Pandoc mantiene tablas, listas, código y semántica Markdown. El DOM permite
  // separar bloques completos sin confundir encabezados con código o tablas.
  const doc = new DOMParser().parseFromString(html, "text/html");
  const title = doc.querySelector("h1")?.textContent.replace(/\s+/g, " ").trim();
  if (!title) throw new Error(source + ": falta el título");
  const cards = [], diagrams = [], images = new Set(), sections = [];
  let hierarchy = [], pending = [], words = 0;
  let section = null;
  const countWords = node => (node.textContent.trim().match(/\S+/gu) || []).length;
  const push = (type, content) => {
    cards.push({type, hierarchy: hierarchy.map(h => h.title), html: content});
  };
  const flush = () => {
    if (pending.length) push("text", pending.map(node => node.outerHTML).join("\n"));
    pending = []; words = 0;
  };
  const base = new URL(source, origin + "/");
  // No se ejecuta HTML de las fuentes. Se permiten los elementos de contenido
  // y atributos de presentación que produce Pandoc, no scripts ni eventos.
  const allowed = new Set("H1 H2 H3 H4 H5 H6 P DIV SPAN U STRONG B EM I S DEL INS SUB SUP CODE PRE BLOCKQUOTE UL OL LI DL DT DD TABLE THEAD TBODY TFOOT TR TD TH COLGROUP COL CAPTION FIGURE FIGCAPTION IMG A BR HR KBD SAMP MARK".split(" "));
  const attributes = new Set("id class title alt colspan rowspan scope start reversed type width height".split(" "));
  for (const node of [...doc.body.querySelectorAll("*")]) {
    if (!allowed.has(node.tagName)) throw new Error(source + ": HTML no admitido: " + node.tagName);
    for (const attr of [...node.attributes]) {
      if (!attributes.has(attr.name) && !["href", "src"].includes(attr.name)) node.removeAttribute(attr.name);
    }
    if (node.tagName === "IMG") {
      const url = new URL(node.getAttribute("src"), base);
      if (url.origin !== origin || !url.pathname.startsWith("/")) throw new Error(source + ": imagen no local");
      const path = url.pathname.slice(1);
      images.add(path);
      node.setAttribute("src", "media/" + path);
      node.setAttribute("alt", node.alt || "Imagen de los apuntes");
    } else {
      node.removeAttribute("src");
    }
    if (node.tagName === "A") {
      const href = node.getAttribute("href");
      if (!href) continue;
      const url = new URL(href, base);
      if (!["http:", "https:"].includes(url.protocol)) {
        node.removeAttribute("href");
      } else {
        node.href = url.origin === origin
          ? repo + "/blob/" + encodeURIComponent(ref) + url.pathname + url.hash
          : url.href;
        node.target = "_blank";
        node.rel = "noopener noreferrer";
      }
    } else {
      node.removeAttribute("href");
    }
  }
  const m = (await import("/node_modules/mermaid/dist/mermaid.esm.min.mjs")).default;
  m.initialize({startOnLoad:false, securityLevel:"strict", htmlLabels:false,
    maxTextSize:100000, theme:"base"});
  await document.fonts.ready;
  const nodes = [...doc.body.children];
  for (let i = 0; i < nodes.length; i++) {
    const node = nodes[i];
    if (/^H[1-6]$/.test(node.tagName)) {
      flush();
      const depth = Number(node.tagName[1]);
      hierarchy = hierarchy.filter(h => h.depth < depth);
      const heading = node.textContent.replace(/\s+/g, " ").trim();
      hierarchy.push({depth, title:heading});
      if (section) section.end = cards.length;
      const entry = {title:heading, depth, start:cards.length, end:0};
      sections.push(entry);
      section = entry;
      push("heading", node.outerHTML);
      continue;
    }
    const visualType = n => !n ? null :
      n.matches("pre.mermaid, pre:has(code.language-mermaid), div.mermaid") ? "diagram" :
      n.matches("table") ? "table" :
      n.matches("figure, p:has(img)") ? "image" : null;
    // Un rótulo en negrita que precede a una figura/tabla pertenece a esa figura.
    let caption = "";
    let block = node;
    if (node.matches("p") && node.children.length === 1 &&
        node.firstElementChild.matches("strong") &&
        node.textContent.trim() === node.firstElementChild.textContent.trim() &&
        visualType(nodes[i+1])) {
      caption = node.outerHTML;
      block = nodes[++i];
    }
    const type = visualType(block);
    if (type) {
      flush();
      if (type === "diagram") {
        const name = slug + "-" + (diagrams.length+1) + ".svg";
        const id = "tai-" + name.slice(0,-4);
        try {
          await m.parse(block.textContent);
          const out = await m.render(id, block.textContent);
          const svg = new DOMParser().parseFromString(out.svg, "image/svg+xml").documentElement;
          const box = svg.getAttribute("viewBox")?.trim().split(/\s+/).map(Number);
          if (svg.localName !== "svg" || !box || box.length !== 4 || !(box[2]>0 && box[3]>0)) {
            throw new Error("SVG sin dimensiones válidas");
          }
          const walker = svg.ownerDocument.createTreeWalker(svg, NodeFilter.SHOW_TEXT);
          while (walker.nextNode()) walker.currentNode.data = walker.currentNode.data.replace(
            /&(?:amp;)*(?:nbsp|#0*160|#x0*a0);/gi, "\u00a0");
          svg.setAttribute("width", String(box[2]));
          svg.setAttribute("height", String(box[3]));
          svg.removeAttribute("style");
          diagrams.push({name, svg:new XMLSerializer().serializeToString(svg)});
          const img = doc.createElement("img");
          img.src = "diagramas/" + name;
          img.alt = "Diagrama de " + hierarchy.at(-1)?.title;
          push("diagram", caption + img.outerHTML);
        } catch (error) {
          throw new Error(source + ": " + name + ": " + error);
        }
      } else {
        push(type, caption + block.outerHTML);
      }
    } else if (node.tagName === "P") {
      // Una vez alcanzadas las 50 palabras, no se incorpora otro párrafo.
      pending.push(node); words += countWords(node);
      if (words >= 50) flush();
    } else {
      flush();
      push(node.tagName === "PRE" ? "code" : "block", node.outerHTML);
    }
  }
  flush();
  if (section) section.end = cards.length;
  // El rango de un apartado incluye todos sus descendientes, no sus hermanos.
  for (let i=0; i<sections.length; i++) {
    const next = sections.slice(i+1).find(s => s.depth <= sections[i].depth);
    sections[i].end = next ? next.start : cards.length;
  }
  return {title, cards, sections, diagrams, images:[...images]};
}
