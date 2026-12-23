import { setStudyBlock } from "./blocks.js";

export const BLOCKS = new Map([
  ["I", "Organización del Estado y Administración electrónica"],
  ["II", "Tecnología básica"],
  ["III", "Desarrollo de sistemas"],
  ["IV", "Sistemas y comunicaciones"],
]);

function shuffle(items) {
  const shuffled = [...items];
  for (let index = shuffled.length - 1; index > 0; index--) {
    const other = Math.floor(Math.random() * (index + 1));
    [shuffled[index], shuffled[other]] = [shuffled[other], shuffled[index]];
  }
  return shuffled;
}

function sampleByBlock(groups, count) {
  const shuffled = groups.map(shuffle);
  // Reserva una entrada por bloque para cubrir todas las selecciones.
  const required = shuffled.map((group) => group.pop());
  const remaining = shuffle(shuffled.flat()).slice(0, count - required.length);
  return shuffle([...required, ...remaining]);
}

export function configureTopicSampler(form, topics, entryKey, unit) {
  const blockList = form.querySelector("#blocks");
  const topicSelect = form.querySelector("#topic-select");
  const quantity = form.querySelector("#quantity");
  const range = form.querySelector("#range");
  const start = form.querySelector("#start");
  const presets = form.querySelectorAll("[data-quantity]");
  const byBlock = new Map();
  const byTopic = new Map();

  for (const [id, title] of BLOCKS) {
    const optionGroup = document.createElement("optgroup");
    optionGroup.label = `Bloque ${id} · ${title}`;
    const label = document.createElement("label");
    const toggle = document.createElement("input");
    toggle.type = "checkbox";
    toggle.value = id;
    toggle.checked = true;
    const name = document.createElement("span");
    name.textContent = `${id}. ${title}`;
    label.classList.add("block-chip");
    setStudyBlock(label, id);
    label.append(toggle, name);
    blockList.append(label);
    topicSelect.append(optionGroup);
    byBlock.set(id, { entries: [], optionGroup, toggle });
  }

  for (const { id, title, [entryKey]: items } of topics) {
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
      quantity.value = String(Math.min(total, Math.max(groups.length, quantity.valueAsNumber || Number(quantity.defaultValue))));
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
