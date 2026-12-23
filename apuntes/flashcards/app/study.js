import { blockFromTopic, setStudyBlock } from "../assets/blocks.js";
import { getElement } from "../assets/common.js";
import { renderInline } from "../assets/markdown.js";

const DRAG_THRESHOLD = 10;
const SWIPE_THRESHOLD = 55;

export function createCardStudy(setup, sampleCards) {
  const study = getElement("study");
  const card = getElement("card");
  const surface = getElement("surface");
  const undo = getElement("undo");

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
    getElement("side").textContent = revealed ? "Respuesta" : "Pregunta";
    getElement("hint").textContent = revealed ? "Toca para volver a la pregunta." : "Toca para ver la respuesta.";
    renderInline(getElement("text"), revealed ? current.back : current.front);
  }

  function showCard(showAnswer = false) {
    revealed = showAnswer;
    const current = queue[0];
    surface.hidden = !current;
    getElement("done").hidden = Boolean(current);

    const learned = total - queue.length;
    getElement("counts").textContent = `${learned} de ${total} aprendidas`;
    getElement("pending").textContent = queue.length === 1 ? "1 pendiente" : `${queue.length} pendientes`;
    getElement("progress").max = total;
    getElement("progress").value = learned;
    undo.disabled = !lastRating;
    setStudyBlock(study, blockFromTopic(current?.topic.id));
    if (current) getElement("topic").textContent = `Tema ${current.topic.id} · ${current.topic.title}`;
    renderSide();
    (current ? card : getElement("done-heading")).focus();
  }

  function startStudy() {
    queue = sampleCards();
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
    getElement("blocks").querySelector("input").focus();
  }

  function rateCard(known) {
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
    getElement("swipe-label").textContent = "";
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
    if (!gesture.horizontal && Math.hypot(x, y) > DRAG_THRESHOLD) {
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
      getElement("swipe-label").textContent = x > 0 ? "La sé" : "Repasar";
    }
  });

  card.addEventListener("pointerup", (event) => {
    if (gesture?.id !== event.pointerId) return;
    const x = event.clientX - gesture.x;
    const y = event.clientY - gesture.y;
    const swiped = Math.abs(x) >= SWIPE_THRESHOLD && Math.abs(x) > Math.abs(y);
    suppressClick = swiped || gesture.horizontal;
    clearGesture();
    if (swiped) {
      const current = queue[0];
      requestAnimationFrame(() => {
        if (queue[0] === current) rateCard(x > 0);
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
    if (!event.repeat) rateCard(event.key === "ArrowRight");
  });
  getElement("again").addEventListener("click", () => rateCard(false));
  getElement("known").addEventListener("click", () => rateCard(true));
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
  getElement("reset").addEventListener("click", startStudy);
  getElement("configure").addEventListener("click", showSetup);
  window.addEventListener("pageshow", (event) => {
    if (event.persisted && !study.hidden) showSetup();
  });
}
