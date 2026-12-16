function appendInline(parent, text) {
  const markers = /(`+)(.+?)\1|\[([^\]\n]+)\]\(<?(https?:\/\/[^\s)>]+)>?\)|\*\*([^*\n]+)\*\*/g;
  let start = 0;
  for (const match of text.matchAll(markers)) {
    parent.append(text.slice(start, match.index));
    const [, delimiter, code, label, url, strong] = match;
    const element = document.createElement(delimiter ? "code" : url ? "a" : "strong");
    element.textContent = code ?? label ?? strong;
    if (url) {
      element.href = url;
      element.target = "_blank";
      element.rel = "noopener noreferrer";
    }
    parent.append(element);
    start = match.index + match[0].length;
  }
  parent.append(text.slice(start));
}

export function renderInline(element, source) {
  element.replaceChildren();
  appendInline(element, source);
}

export function renderMarkdown(element, source) {
  element.replaceChildren();
  const lines = source.split("\n");
  for (let index = 0; index < lines.length; index++) {
    const line = lines[index];
    if (!line.trim()) continue;
    const fence = line.match(/^ {0,3}(`{3,}|~{3,})\S/);
    if (fence) {
      const closing = new RegExp(`^ {0,3}${fence[1][0]}{${fence[1].length},}\\s*$`);
      const codeLines = [];
      while (++index < lines.length && !closing.test(lines[index])) codeLines.push(lines[index]);
      const pre = document.createElement("pre");
      const code = document.createElement("code");
      code.textContent = codeLines.join("\n");
      pre.append(code);
      element.append(pre);
      continue;
    }
    const diagram = line.match(/^!\[([^\]]+)\]\((\.\/diagramas\/[\w-]+\.svg)\)$/);
    if (diagram) {
      const figure = document.createElement("figure");
      const link = document.createElement("a");
      const image = document.createElement("img");
      image.alt = diagram[1];
      image.src = diagram[2];
      link.href = diagram[2];
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.title = "Abrir diagrama a tamaño completo";
      link.append(image);
      figure.append(link);
      element.append(figure);
      continue;
    }
    const heading = line.match(/^### (.+)$/);
    const paragraph = document.createElement(heading ? "h4" : "p");
    appendInline(paragraph, heading ? heading[1] : line);
    element.append(paragraph);
  }
}
