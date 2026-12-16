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

export function configureBank(topics, key, form, unit) {
  const blockList = form.querySelector("#blocks");
  const topicSelect = form.querySelector("#deck");
  const quantity = form.querySelector("#quantity");
  const range = form.querySelector("#range");
  const start = form.querySelector("#start");
  const presets = form.querySelectorAll("[data-quantity]");
  const byBlock = new Map();
  const byTopic = new Map();

  for (const [id, title] of blocks) {
    const optionGroup = document.createElement("optgroup");
    optionGroup.label = `Bloque ${id} · ${title}`;
    const label = document.createElement("label");
    const toggle = document.createElement("input");
    toggle.type = "checkbox";
    toggle.value = id;
    toggle.checked = true;
    const name = document.createElement("span");
    name.textContent = `${id}. ${title}`;
    label.append(toggle, name);
    blockList.append(label);
    topicSelect.append(optionGroup);
    byBlock.set(id, { entries: [], optionGroup, toggle });
  }

  for (const { id, title, [key]: items } of topics) {
    const block = byBlock.get(id.split(".")[0]);
    const entries = items.map((item) => ({ ...item, topic: { id, title } }));
    block.entries.push(...entries);
    block.optionGroup.append(new Option(`${id}. ${title}`, id));
    byTopic.set(id, entries);
  }

  let groups = [];
  function updatePresets() {
    for (const preset of presets) {
      preset.setAttribute("aria-pressed", Number(preset.dataset.quantity) === quantity.valueAsNumber);
    }
  }

  function updateSelection() {
    for (const { optionGroup, toggle } of byBlock.values()) optionGroup.disabled = !toggle.checked;
    const topicBlock = byBlock.get(topicSelect.value.split(".")[0]);
    if (topicBlock && !topicBlock.toggle.checked) topicSelect.value = "";
    const selected = [...byBlock.values()].filter(({ toggle }) => toggle.checked);
    groups = topicSelect.value ? [byTopic.get(topicSelect.value)] : selected.map(({ entries }) => entries);
    const total = groups.reduce((sum, group) => sum + group.length, 0);
    topicSelect.disabled = quantity.disabled = start.disabled = total === 0;
    quantity.min = String(groups.length);
    quantity.max = String(total);
    if (total) {
      quantity.value = String(Math.min(total, Math.max(groups.length, quantity.valueAsNumber || 20)));
    }
    range.textContent = total
      ? `Entre ${groups.length} y ${total.toLocaleString("es-ES")} ${unit}.`
      : "Selecciona al menos un bloque.";

    for (const preset of presets) {
      const count = Number(preset.dataset.quantity);
      preset.disabled = count < groups.length || count > total;
    }
    updatePresets();
  }

  for (const preset of presets) {
    preset.addEventListener("click", () => {
      quantity.value = preset.dataset.quantity;
      updatePresets();
    });
  }
  quantity.addEventListener("input", updatePresets);
  blockList.addEventListener("change", updateSelection);
  topicSelect.addEventListener("change", updateSelection);
  updateSelection();

  return () => sampleByBlock(groups, quantity.valueAsNumber);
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

export function announceLoadError(element) {
  element.textContent = "No se pudo cargar el material. Recarga la página para volver a intentarlo.";
  element.classList.add("error");
}
