export const blocks = new Map([
  ["I", "Organización del Estado y Administración electrónica"],
  ["II", "Tecnología básica"],
  ["III", "Desarrollo de sistemas"],
  ["IV", "Sistemas y comunicaciones"],
]);

export function shuffle(items) {
  const shuffled = [...items];
  for (let index = shuffled.length - 1; index > 0; index--) {
    const other = Math.floor(Math.random() * (index + 1));
    [shuffled[index], shuffled[other]] = [shuffled[other], shuffled[index]];
  }
  return shuffled;
}

export function sampleByBlock(groups, count) {
  const shuffled = groups.map(shuffle);
  // Reserva una entrada por bloque para cubrir todas las selecciones.
  const required = shuffled.map((group) => group.pop());
  const remaining = shuffle(shuffled.flat()).slice(0, count - required.length);
  return shuffle([...required, ...remaining]);
}

export function renderBlockChoices(container) {
  for (const [id, title] of blocks) {
    const label = document.createElement("label");
    const toggle = document.createElement("input");
    toggle.type = "checkbox";
    toggle.value = id;
    toggle.checked = true;
    label.append(toggle, `${id}. ${title}`);
    container.append(label);
  }
}

export function updateQuantity({ quantity, start, range }, groups, unit) {
  const total = groups.reduce((sum, group) => sum + group.length, 0);
  quantity.disabled = start.disabled = total === 0;
  if (total === 0) {
    range.textContent = "Selecciona al menos un bloque.";
    return;
  }
  quantity.min = String(groups.length);
  quantity.max = String(total);
  quantity.value = String(Math.min(total, Math.max(groups.length, quantity.valueAsNumber || 20)));
  range.textContent = `Entre ${groups.length} y ${total.toLocaleString("es-ES")} ${unit}.`;
}

export async function fetchBank() {
  const response = await fetch("./data.json");
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const data = await response.json();
  if (!Array.isArray(data) || !data.length) throw new Error("Banco de estudio vacío");
  return data;
}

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

export function renderText(element, source, multiline = false) {
  element.replaceChildren();
  if (!multiline) {
    appendInline(element, source);
    return;
  }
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
    } else {
      const paragraph = document.createElement("p");
      appendInline(paragraph, line);
      element.append(paragraph);
    }
  }
}

export function announceLoadError(element) {
  element.textContent = "No se pudo cargar el material. Recarga la página para volver a intentarlo.";
  element.classList.add("error");
}
