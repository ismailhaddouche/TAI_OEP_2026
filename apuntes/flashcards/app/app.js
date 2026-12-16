import { announceLoadError, configureBank, fetchBank, renderText } from "../assets/common.js";

const get = (id) => document.getElementById(id);
const setup = get("setup");
const study = get("study");
const card = get("card");
const surface = get("surface");
const undo = get("undo");

let sample;
let queue = [];
let total = 0;
let revealed = false;
let lastRating = null;
let gesture = null;
let suppressClick = false;

function renderSide() {
  const current = queue[0];
  if (!current) return;
  card.classList.toggle("revealed", revealed);
  get("side").textContent = revealed ? "Respuesta" : "Pregunta";
  get("hint").textContent = revealed ? "Toca para volver a la pregunta." : "Toca para ver la respuesta.";
  renderText(get("text"), revealed ? current.back : current.front);
}

function showCard(showAnswer = false) {
  revealed = showAnswer;
  const current = queue[0];
  surface.hidden = !current;
  get("done").hidden = Boolean(current);

  const learned = total - queue.length;
  get("counts").textContent = `${learned} de ${total} aprendidas`;
  get("pending").textContent = queue.length === 1 ? "1 pendiente" : `${queue.length} pendientes`;
  get("progress").max = total;
  get("progress").value = learned;
  undo.disabled = !lastRating;
  if (current) get("topic").textContent = `Tema ${current.topic.id} · ${current.topic.title}`;
  renderSide();
  (current ? card : get("done-heading")).focus();
}

function startStudy() {
  queue = sample();
  total = queue.length;
  lastRating = null;
  clearGesture();
  suppressClick = false;
  setup.hidden = true;
  study.hidden = false;
  showCard();
}

function showSetup() {
  queue = [];
  total = 0;
  lastRating = null;
  clearGesture();
  study.hidden = true;
  setup.hidden = false;
  get("blocks").querySelector("input").focus();
}

function grade(known) {
  const current = queue.shift();
  if (!current) return;
  lastRating = { current, known, revealed };
  if (!known) queue.push(current);
  showCard();
}

function clearGesture() {
  gesture = null;
  card.classList.remove("dragging");
  card.style.removeProperty("transform");
  delete card.dataset.swipe;
  get("swipe-label").textContent = "";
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
    get("swipe-label").textContent = x > 0 ? "La sé" : "Repasar";
  }
});

card.addEventListener("pointerup", (event) => {
  if (gesture?.id !== event.pointerId) return;
  const x = event.clientX - gesture.x;
  const y = event.clientY - gesture.y;
  const swiped = Math.abs(x) >= 55 && Math.abs(x) > Math.abs(y);
  suppressClick = swiped || gesture.horizontal;
  clearGesture();
  if (swiped) {
    const current = queue[0];
    requestAnimationFrame(() => {
      if (queue[0] === current) grade(x > 0);
    });
  }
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
  if (!event.repeat) grade(event.key === "ArrowRight");
});
get("again").addEventListener("click", () => grade(false));
get("known").addEventListener("click", () => grade(true));
undo.addEventListener("click", () => {
  const rating = lastRating;
  if (!rating.known) queue.pop();
  queue.unshift(rating.current);
  lastRating = null;
  showCard(rating.revealed);
});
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
  sample = configureBank(await fetchBank(), "flashcards", setup, "tarjetas");
  get("load-status").hidden = true;
  setup.hidden = false;
} catch {
  announceLoadError(get("load-status"));
}
