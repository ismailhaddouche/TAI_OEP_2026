import { announceLoadError, blocks, fetchBank, renderBlockChoices, renderText, sampleByBlock, updateQuantity } from "../assets/common.js";

const get = (id) => document.getElementById(id);
const setup = get("setup");
const study = get("study");
const blockList = get("blocks");
const quantity = get("quantity");
const deck = get("deck");
const card = get("card");
const surface = get("surface");

const cardsByBlock = new Map(Array.from(blocks.keys(), (block) => [block, []]));
const cardsByTopic = new Map();
const deckGroups = new Map();
let queue = [];
let total = 0;
let revealed = false;
let gesture = null;
let suppressClick = false;

function selectedBlocks() {
  return [...blockList.querySelectorAll("input:checked")].map((input) => input.value);
}

function selectedGroups() {
  if (deck.value) return [cardsByTopic.get(deck.value)];
  return selectedBlocks().map((block) => cardsByBlock.get(block));
}

function updateLimits() {
  const selected = selectedBlocks();
  for (const [block, group] of deckGroups) group.disabled = !selected.includes(block);
  if (deck.value && !selected.includes(deck.value.split(".")[0])) deck.value = "";
  deck.disabled = selected.length === 0;
  updateQuantity({ quantity, start: get("start"), range: get("range") }, selectedGroups(), "tarjetas");
}

function renderSide() {
  const current = queue[0];
  if (!current) return;
  card.classList.toggle("revealed", revealed);
  get("side").textContent = revealed ? "Respuesta" : "Pregunta";
  get("hint").textContent = revealed ? "Toca para volver a la pregunta." : "Toca para ver la respuesta.";
  renderText(get("text"), revealed ? current.back : current.front);
}

function showCard(moveFocus = false) {
  revealed = false;
  const current = queue[0];
  surface.hidden = !current;
  get("done").hidden = Boolean(current);

  get("counts").textContent = `${total - queue.length} de ${total} aprendidas · ${queue.length} pendientes`;
  get("progress").max = total;
  get("progress").value = total - queue.length;
  get("topic").textContent = current ? `Tema ${current.topic.id} · ${current.topic.title}` : "";
  renderSide();
  if (moveFocus) (current ? card : get("done-heading")).focus();
}

function startStudy() {
  total = quantity.valueAsNumber;
  queue = sampleByBlock(selectedGroups(), total);
  clearGesture();
  suppressClick = false;
  setup.hidden = true;
  study.hidden = false;
  showCard(true);
}

function showSetup() {
  queue = [];
  total = 0;
  clearGesture();
  study.hidden = true;
  setup.hidden = false;
  blockList.querySelector("input").focus();
}

function grade(known, moveFocus = false) {
  const current = queue.shift();
  if (!current) return;
  if (!known) queue.push(current);
  showCard(moveFocus);
}

function clearGesture() {
  gesture = null;
  card.classList.remove("dragging");
  card.style.removeProperty("transform");
  delete card.dataset.swipe;
}

card.addEventListener("pointerdown", (event) => {
  if (!event.isPrimary || event.button !== 0) return;
  suppressClick = false;
  gesture = { id: event.pointerId, x: event.clientX, y: event.clientY, horizontal: false };
  card.setPointerCapture(event.pointerId);
});

card.addEventListener("pointermove", (event) => {
  if (gesture?.id !== event.pointerId) return;
  const x = event.clientX - gesture.x;
  const y = event.clientY - gesture.y;
  if (!gesture.horizontal && Math.hypot(x, y) > 10) {
    if (Math.abs(y) > Math.abs(x)) {
      suppressClick = true;
      clearGesture();
      return;
    }
    gesture.horizontal = true;
    card.classList.add("dragging");
  }
  if (gesture.horizontal) {
    card.style.transform = `translateX(${x * 0.62}px) rotate(${Math.max(-8, Math.min(8, x / 24))}deg)`;
    card.dataset.swipe = x > 0 ? "aprendida" : "repasar";
  }
});

card.addEventListener("pointerup", (event) => {
  if (gesture?.id !== event.pointerId) return;
  const x = event.clientX - gesture.x;
  const y = event.clientY - gesture.y;
  const swiped = Math.abs(x) >= 55 && Math.abs(x) > Math.abs(y);
  suppressClick = swiped || gesture.horizontal;
  clearGesture();
  if (swiped) grade(x > 0, true);
});

for (const name of ["pointercancel", "lostpointercapture"]) {
  card.addEventListener(name, (event) => {
    if (gesture?.id === event.pointerId) clearGesture();
  });
}

card.addEventListener("click", (event) => {
  if (suppressClick && event.detail > 0) {
    suppressClick = false;
    return;
  }
  revealed = !revealed;
  renderSide();
});
surface.addEventListener("keydown", (event) => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (event.key !== "ArrowLeft" && event.key !== "ArrowRight") return;
  event.preventDefault();
  if (!event.repeat) grade(event.key === "ArrowRight", true);
});
get("again").addEventListener("click", () => grade(false, true));
get("known").addEventListener("click", () => grade(true, true));
blockList.addEventListener("change", updateLimits);
deck.addEventListener("change", updateLimits);
setup.addEventListener("submit", (event) => {
  event.preventDefault();
  startStudy();
});
get("reset").addEventListener("click", startStudy);
get("configure").addEventListener("click", showSetup);
window.addEventListener("pageshow", (event) => {
  if (event.persisted && !study.hidden) showSetup();
});

try {
  const data = await fetchBank();
  for (const [id, title] of blocks) {
    const group = document.createElement("optgroup");
    group.label = `Bloque ${id}. ${title}`;
    deckGroups.set(id, group);
  }
  for (const { id, title, flashcards } of data) {
    const block = id.split(".")[0];
    const topic = { id, title };
    const cards = flashcards.map((item) => ({ ...item, topic }));
    cardsByBlock.get(block).push(...cards);
    cardsByTopic.set(id, cards);
    deckGroups.get(block).append(new Option(`${id}. ${title}`, id));
  }
  deck.append(...deckGroups.values());
  renderBlockChoices(blockList);
  updateLimits();
  get("load-status").hidden = true;
  setup.hidden = false;
} catch {
  announceLoadError(get("load-status"));
}
