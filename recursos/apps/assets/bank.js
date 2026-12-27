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

export function sampleBalanced(topics, count) {
  // Cada tema tiene su propia urna, barajada sin reposición. Cada ronda
  // extrae una entrada por tema disponible; las plazas sobrantes se sortean
  // entre temas, y los temas agotados dejan su cuota a los demás.
  const pools = topics.map(({ block, entries }) => ({ block, entries: shuffle(entries) }));
  if (!Number.isInteger(count) || count < 0 || count > pools.reduce((n, pool) => n + pool.entries.length, 0)) {
    throw new RangeError("Cantidad fuera del banco seleccionado");
  }
  const result = [];
  while (result.length < count) {
    let round = shuffle(pools.filter(({ entries }) => entries.length));
    // Si hay menos plazas que temas, conservar al menos una entrada de cada
    // bloque con temas elegidos, siempre que la cantidad lo permita.
    if (!result.length && count < round.length) {
      const firstByBlock = new Map();
      for (const pool of round) if (!firstByBlock.has(pool.block)) firstByBlock.set(pool.block, pool);
      const first = shuffle([...firstByBlock.values()]);
      const included = new Set(first);
      round = [...first, ...round.filter((pool) => !included.has(pool))];
    }
    for (const pool of round) {
      if (result.length === count) break;
      result.push(pool.entries.pop());
    }
  }
  return shuffle(result);
}

function checkbox(labelText, value, className) {
  const label = document.createElement("label");
  const input = document.createElement("input");
  input.type = "checkbox";
  input.value = value;
  input.checked = true;
  const name = document.createElement("span");
  name.textContent = labelText;
  label.className = className;
  label.append(input, name);
  return { label, input };
}

function updateMaster(master, inputs) {
  const checked = inputs.filter((input) => input.checked).length;
  master.disabled = !inputs.length;
  master.checked = !!inputs.length && checked === inputs.length;
  master.indeterminate = checked > 0 && checked < inputs.length;
}

export function configureTopicSampler(form, topics, entryKey, unit) {
  const blockList = form.querySelector("#blocks");
  const allBlocks = form.querySelector("#all-blocks");
  const topicList = form.querySelector("#topics");
  const allTopics = form.querySelector("#all-topics");
  const topicStatus = form.querySelector("#topic-status");
  const quantity = form.querySelector("#quantity");
  const range = form.querySelector("#range");
  const distribution = form.querySelector("#distribution");
  const start = form.querySelector("#start");
  const presets = form.querySelectorAll("[data-quantity]");
  const byBlock = new Map();

  for (const [id, title] of BLOCKS) {
    const { label, input: toggle } = checkbox(`${id}. ${title}`, id, "block-chip");
    setStudyBlock(label, id);
    blockList.append(label);

    const details = document.createElement("details");
    details.className = "topic-group";
    setStudyBlock(details, id);
    const summary = document.createElement("summary");
    const summaryName = document.createElement("span");
    summaryName.textContent = `Bloque ${id} · ${title}`;
    const summaryCount = document.createElement("span");
    summaryCount.className = "topic-group-count";
    summary.append(summaryName, summaryCount);
    const body = document.createElement("div");
    body.className = "topic-group-body";
    const { label: masterLabel, input: master } = checkbox(
      `Todos los temas del bloque ${id}`, id, "topic-master"
    );
    master.dataset.topicMaster = id;
    const entriesList = document.createElement("div");
    entriesList.className = "topic-list";
    body.append(masterLabel, entriesList);
    details.append(summary, body);
    topicList.append(details);
    byBlock.set(id, { id, toggle, details, summaryCount, master, entriesList, topics: [] });
  }

  for (const { id, title, [entryKey]: items } of topics) {
    const block = byBlock.get(id.split(".")[0]);
    const entries = items.map((item) => ({ ...item, topic: { id, title } }));
    const { label, input } = checkbox(`${id}. ${title}`, id, "topic-option");
    input.dataset.topic = id;
    block.entriesList.append(label);
    block.topics.push({ block: block.id, input, entries });
  }

  const blocks = [...byBlock.values()];
  let selectedTopics = [];
  function enabledBlocks() {
    return blocks.filter(({ toggle }) => toggle.checked);
  }
  function updatePresets() {
    for (const preset of presets) {
      preset.setAttribute("aria-pressed", Number(preset.dataset.quantity) === quantity.valueAsNumber);
    }
    const count = quantity.valueAsNumber;
    const themes = selectedTopics.length;
    if (!themes || !Number.isInteger(count) || count < Number(quantity.min) || count > Number(quantity.max)) {
      distribution.textContent = "";
    } else if (count < themes) {
      distribution.textContent = `Se sortearán ${count} temas distintos, cubriendo todos los bloques con temas elegidos.`;
    } else {
      const each = Math.floor(count / themes);
      const remainder = count % themes;
      if (selectedTopics.some(({ entries }) => entries.length < Math.ceil(count / themes))) {
        distribution.textContent = "Reparto lo más igualado posible; las plazas de temas agotados se redistribuyen.";
      } else {
        distribution.textContent = remainder
          ? `${each} o ${each + 1} por tema (${remainder} temas reciben una más al azar).`
          : `${each} por tema.`;
      }
    }
  }

  function updateSelection() {
    const enabled = enabledBlocks();
    updateMaster(allBlocks, blocks.map(({ toggle }) => toggle));
    for (const block of blocks) {
      block.details.hidden = !block.toggle.checked;
      // No abrir ni cerrar un grupo visible al marcar casillas. Si reaparece,
      // empieza cerrado y conserva sus temas marcados.
      if (!block.toggle.checked) block.details.open = false;
      const inputs = block.topics.map(({ input }) => input);
      updateMaster(block.master, inputs);
      block.summaryCount.textContent = `${inputs.filter((input) => input.checked).length}/${inputs.length}`;
    }
    const availableTopics = enabled.flatMap(({ topics }) => topics);
    updateMaster(allTopics, availableTopics.map(({ input }) => input));
    selectedTopics = availableTopics.filter(({ input }) => input.checked);
    const coveredBlocks = new Set(selectedTopics.map(({ block }) => block)).size;
    const total = selectedTopics.reduce((sum, { entries }) => sum + entries.length, 0);
    quantity.disabled = start.disabled = total === 0;
    quantity.min = String(coveredBlocks || 1);
    quantity.max = String(total);
    if (total) {
      quantity.value = String(Math.min(total, Math.max(coveredBlocks, quantity.valueAsNumber || Number(quantity.defaultValue))));
    }
    topicStatus.textContent = enabled.length
      ? `${selectedTopics.length} de ${availableTopics.length} temas seleccionados.`
      : "Selecciona al menos un bloque para ver sus temas.";
    range.textContent = total
      ? `Entre ${coveredBlocks} y ${total.toLocaleString("es-ES")} ${unit}. `
      : "Selecciona al menos un tema.";

    for (const preset of presets) {
      const count = Number(preset.dataset.quantity);
      preset.disabled = !total || count < coveredBlocks || count > total;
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
  allBlocks.addEventListener("change", () => {
    for (const block of blocks) block.toggle.checked = allBlocks.checked;
    updateSelection();
  });
  blockList.addEventListener("change", () => updateSelection());
  allTopics.addEventListener("change", () => {
    for (const block of enabledBlocks()) {
      for (const { input } of block.topics) input.checked = allTopics.checked;
    }
    updateSelection();
  });
  for (const block of blocks) {
    block.master.addEventListener("change", () => {
      for (const { input } of block.topics) input.checked = block.master.checked;
      updateSelection();
    });
    block.entriesList.addEventListener("change", () => updateSelection());
  }
  updateSelection();

  return () => sampleBalanced(selectedTopics, quantity.valueAsNumber);
}
