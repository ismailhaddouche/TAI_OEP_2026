import { announceLoadError, blocks, fetchBank, renderText, shuffle } from "../assets/common.js";

const get = (id) => document.getElementById(id);
const deck = get("deck");
const card = get("card");
const surface = get("surface");
const storageKey = "tai-age-flashcards-aprendidas-v1";

let cards = [];
let learned = new Set();
let queue = [];
let total = 0;
let revealed = false;
let gesture = null;
let suppressClick = false;

function indicateStorageError() {
  const status = get("storage-status");
  status.textContent = "El navegador no guarda el progreso. Se mantendrá mientras esta página siga abierta.";
  status.hidden = false;
}

function readProgress() {
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) ?? "[]");
    if (Array.isArray(saved)) learned = new Set(saved);
  } catch {
    indicateStorageError();
  }
}

function saveProgress() {
  try {
    localStorage.setItem(storageKey, JSON.stringify([...learned]));
  } catch {
    indicateStorageError();
  }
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
  get("reset").disabled = learned.size === 0;
  renderSide();
  if (moveFocus) (current ? card : get("done-heading")).focus();
}

function loadDeck() {
  const selected = deck.value ? cards.filter((item) => item.topic.id === deck.value) : cards;
  total = selected.length;
  queue = shuffle(selected.filter((item) => !learned.has(item.key)));
  showCard();
}

function grade(known, moveFocus = false) {
  const current = queue.shift();
  if (!current) return;
  if (known) {
    learned.add(current.key);
    saveProgress();
  } else {
    queue.push(current);
  }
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
deck.addEventListener("change", loadDeck);
get("reset").addEventListener("click", () => {
  if (!window.confirm("¿Volver a incluir todas las tarjetas marcadas como aprendidas?")) return;
  learned.clear();
  saveProgress();
  loadDeck();
  deck.focus();
});

try {
  const data = await fetchBank();
  readProgress();
  const options = new Map(Array.from(blocks, ([id, title]) => {
    const group = document.createElement("optgroup");
    group.label = `Bloque ${id}. ${title}`;
    return [id, group];
  }));
  cards = data.flatMap(({ id, title, flashcards }) => {
    const option = new Option(`${id}. ${title}`, id);
    options.get(id.split(".")[0]).append(option);
    return flashcards.map((item) => ({ ...item, key: `${id}:${item.id}`, topic: { id, title } }));
  });
  deck.append(...options.values());
  loadDeck();
  get("load-status").hidden = true;
  get("study").hidden = false;
} catch {
  announceLoadError(get("load-status"));
}
