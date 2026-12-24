import { initializeStudyApp, getElement as $ } from "../assets/common.js";
import { setStudyBlock } from "../assets/blocks.js";
import { buildSection, statusOf, scoreSection } from "./scoring.js";

const LETTERS = ["a", "b", "c", "d"];
const PAGE_SIZE = 20;
const numberFormat = new Intl.NumberFormat("es-ES", { maximumFractionDigits: 2 });
const pretty = value => numberFormat.format(value);
const caseName = item => `Supuesto ${item.numero === 1 ? "I" : "II"} · ${item.bloque === 3 ? "Desarrollo" : "Sistemas y comunicaciones"}`;
const simplePartName = entry => entry.kind === "theory" ? "Primera parte" : "Segunda parte";
const statusNames = { correct: "Correcta", incorrect: "Incorrecta", blank: "En blanco", annulled: "Anulada" };

const setup = $("setup");
const quiz = $("quiz");
const summary = $("summary");
const selectedExam = $("exam-select");
const selectedCase = $("case-select");
const transitionDialog = $("transition-dialog");
const caseDialog = $("case-dialog");
let bank = [];
let exam = null;
let practical = null;
let entries = [];
let navigation = [];
let answers = new Map();
// Map distingue una decisión explícita de dejar en blanco (null) de una pendiente.
let marked = new Set();
let immediate = true;
let completed = false;
let practicalEntered = false;
let pendingPractical = null;
let current = 0;
let mapPage = 0;

function element(tag, value, className) {
  const node = document.createElement(tag);
  if (value !== undefined) node.textContent = value;
  if (className) node.className = className;
  return node;
}

function sourceImage(img) {
  const figure = element("figure");
  const image = element("img");
  // Las imágenes se copian al mismo árbol de rutas del sitio estático.
  image.src = img.ruta;
  image.alt = img.descripcion || "Figura del enunciado";
  image.loading = "lazy";
  const caption = element("figcaption", img.descripcion || "");
  if (img.pagina) caption.append(document.createTextNode(` · Página ${img.pagina}`));
  const link = element("a", "Ampliar imagen", "figure-link");
  link.href = img.ruta;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  caption.append(link);
  figure.append(image, caption);
  return figure;
}

function literalText(node, text, images = []) {
  node.replaceChildren(document.createTextNode(text));
  images.forEach(img => node.append(sourceImage(img)));
}

function renderCase() {
  setStudyBlock(caseDialog, practical.bloque);
  $("case-title").textContent = caseName(practical);
  $("case-label").textContent = caseName(practical);
  const statement = $("case-description");
  statement.replaceChildren();
  const paragraphs = practical.enunciado.split("\n\n");
  const images = practical.imagenes || [];
  const appendImages = position => images.filter(img => img.despues_de_parrafo === position)
    .forEach(img => statement.append(sourceImage(img)));
  appendImages(0);
  paragraphs.forEach((text, index) => {
    statement.append(element("p", text, "literal"));
    appendImages(index + 1);
  });
  images.filter(img => !Number.isInteger(img.despues_de_parrafo) || img.despues_de_parrafo > paragraphs.length)
    .forEach(img => statement.append(sourceImage(img)));
  // También se pueden consultar los textos situados entre preguntas en el original.
  for (const context of practical.contextos || []) {
    const heading = element("h4", `Contexto desde la pregunta ${context.antes_de_pregunta}`);
    const paragraph = element("p", context.texto, "literal");
    statement.append(heading, paragraph);
  }
  statement.scrollTop = 0;
  caseDialog.scrollTop = 0;
}

function configure(_form, exams) {
  bank = [...exams].sort((a, b) => b.fecha_examen.localeCompare(a.fecha_examen));
  for (const row of bank) {
    selectedExam.append(new Option(row.titulo, row.id));
  }
  updateCaseOptions();
}

function updateCaseOptions() {
  const row = bank.find(item => item.id === selectedExam.value);
  selectedCase.replaceChildren(new Option("Elige un supuesto", ""));
  selectedCase.disabled = !row;
  const info = $("exam-info");
  info.textContent = row
    ? `Fecha: ${row.fecha_examen.split("-").reverse().join("/")} · Convocatoria: ${row.convocatoria} · Plantilla ${row.fuente.estado_plantilla}.`
    : "";
  if (row) row.supuestos.forEach(item => selectedCase.append(new Option(caseName(item), String(item.numero))));
  $("start").disabled = !row || !selectedCase.value;
}

function start() {
  exam = bank.find(item => item.id === selectedExam.value);
  practical = exam?.supuestos.find(item => String(item.numero) === selectedCase.value);
  if (!exam || !practical) return;
  immediate = new FormData(setup).get("mode") === "immediate";
  entries = [...buildSection(exam.primera_parte, "theory"), ...buildSection(practical, "practical")]
    .map((entry, index) => ({ ...entry, index }));
  navigation = entries.map(entry => entry.index);
  answers = new Map();
  marked = new Set();
  completed = false;
  practicalEntered = false;
  pendingPractical = null;
  current = mapPage = 0;
  renderCase();
  $("exam-title").textContent = exam.titulo;
  $("summary-exam").textContent = `${exam.titulo} · ${caseName(practical)}`;
  showQuestion(0);
}

function show(view, focus) {
  for (const section of [setup, quiz, summary]) section.hidden = section !== view;
  focus?.focus();
}

function updateProgress() {
  const blank = [...answers.values()].filter(answer => answer === null).length;
  $("answered").textContent = `${answers.size} de ${entries.length} decididas · ${blank} en blanco`;
  $("progress").max = entries.length;
  $("progress").value = answers.size;
}

function entryLabel(entry) {
  const prefix = entry.kind === "practical" ? caseName(practical) : "Primera parte";
  return `${prefix} · ${entry.reserve ? "Reserva" : "Pregunta"} ${entry.question.numero}`;
}

function firstUnanswered() {
  const item = entries.find(entry => !answers.has(entry.index));
  return item ? item.index : -1;
}

function isGraded(entry) {
  return completed || (immediate && answers.has(entry.index));
}

function selectionStatus(entry) {
  if (!isGraded(entry)) return answers.has(entry.index) ? (answers.get(entry.index) === null ? "blank" : "answered") : "pending";
  return statusOf(entry, answers.get(entry.index));
}

function renderMap() {
  const start = mapPage * PAGE_SIZE;
  const shown = navigation.slice(start, start + PAGE_SIZE);
  const grid = $("question-grid");
  grid.replaceChildren();
  const unlocked = immediate && !completed ? firstUnanswered() : -1;
  let previousGroup = "";
  for (const index of shown) {
    const entry = entries[index];
    const group = `${simplePartName(entry)} · ${entry.reserve ? "Reservas" : "Ordinarias"}`;
    if (group !== previousGroup) {
      grid.append(element("div", group, "map-group"));
      previousGroup = group;
    }
    const button = element("button", `${entry.reserve ? "R" : ""}${entry.question.numero}`);
    button.type = "button";
    button.dataset.index = String(index);
    if (entry.kind === "practical") setStudyBlock(button, practical.bloque);
    const status = selectionStatus(entry);
    if (status !== "pending") button.classList.add(status);
    if (marked.has(index)) button.classList.add("marked");
    button.disabled = unlocked !== -1 && index > unlocked;
    if (index === current) button.setAttribute("aria-current", "true");
    const text = statusNames[status] || (status === "answered" ? "Respondida" : "Pendiente");
    const scored = isGraded(entry) && entry.reserve
      ? (entry.counted ? " · Reserva activada" : " · Reserva no computable") : "";
    button.setAttribute("aria-label", `${entryLabel(entry)} · ${text}${scored}${marked.has(index) ? " · Marcada como duda" : ""}`);
    button.addEventListener("click", () => navigate(index));
    grid.append(button);
  }
  $("map-hint").textContent = completed
    ? "Consulta la corrección. R identifica una pregunta de reserva."
    : immediate ? "Responde o deja en blanco para desbloquear la siguiente. R identifica una reserva."
      : "Salta a cualquier pregunta. R identifica una reserva.";
  $("map-pages").hidden = navigation.length <= PAGE_SIZE;
  $("map-previous").disabled = mapPage === 0;
  $("map-next").disabled = start + PAGE_SIZE >= navigation.length;
  $("map-range").textContent = `${start + 1}–${start + shown.length} de ${navigation.length}`;
}

function renderContext(entry) {
  const context = $("question-context");
  context.hidden = true;
  context.replaceChildren();
  if (entry.kind !== "practical" || entry.reserve) return;
  const relevant = (practical.contextos || [])
    .filter(item => item.antes_de_pregunta <= entry.question.numero)
    .at(-1);
  if (!relevant) return;
  context.hidden = false;
  context.append(element("h3", "Contexto del supuesto"), element("p", relevant.texto, "literal"));
}

function renderFeedback(entry) {
  const feedback = $("feedback");
  feedback.hidden = !isGraded(entry);
  feedback.className = "feedback";
  $("verdict").textContent = "";
  $("explanation").textContent = "";
  if (feedback.hidden) return;
  const status = selectionStatus(entry);
  feedback.classList.add(status);
  const question = entry.question;
  if (status === "annulled") {
    $("verdict").textContent = "Pregunta anulada";
    $("explanation").textContent = entry.reserve
      ? "La plantilla definitiva la anula. Esta reserva no sustituye a otra pregunta ni puntúa."
      : "La plantilla definitiva la anula. La respuesta no puntúa; se sustituye por una reserva válida, si la hay.";
    return;
  }
  $("verdict").textContent = `${statusNames[status]}. Respuesta correcta: ${question.respuesta.toUpperCase()}`;
  if (entry.reserve) {
    $("explanation").textContent = entry.counted
      ? "Reserva activada: sustituye una pregunta ordinaria anulada y sí puntúa."
      : "Reserva no computable: no se necesita para sustituir una pregunta anulada de esta parte.";
  } else {
    $("explanation").textContent = status === "correct" ? "+1 punto."
      : status === "incorrect" ? "−1/3 de punto." : "Sin penalización.";
  }
}

function renderOptions(entry) {
  const { question } = entry;
  const chosen = answers.get(entry.index);
  const graded = isGraded(entry);
  const options = $("options");
  $("choices").disabled = graded;
  options.replaceChildren();
  for (const letter of LETTERS) {
    const option = element("label", undefined, "option choice");
    const radio = element("input");
    radio.type = "radio";
    radio.name = "answer";
    radio.value = letter;
    radio.checked = chosen === letter;
    radio.addEventListener("change", () => decide(letter));
    const key = element("span", `${letter.toUpperCase()}.`);
    const body = element("span", undefined, "literal answer-text");
    literalText(body, question.opciones[letter], (question.imagenes || [])
      .filter(img => img.ubicacion === `opcion_${letter}`));
    if (graded && !question.anulada) {
      if (letter === question.respuesta) {
        option.classList.add("correct");
        body.append(element("span", "Respuesta correcta", "option-state"));
      } else if (chosen === letter) {
        option.classList.add("incorrect");
        body.append(element("span", "Tu respuesta", "option-state"));
      }
    }
    option.append(radio, key, body);
    options.append(option);
  }
}

function updateBlank() {
  $("blank-status").hidden = !(answers.has(current) && answers.get(current) === null);
  $("blank").setAttribute("aria-pressed", String(answers.has(current) && answers.get(current) === null));
}

function renderQuestion() {
  const entry = entries[current];
  const practicalQuestion = entry.kind === "practical";
  const graded = isGraded(entry);
  $("part-label").textContent = practicalQuestion
    ? `Segunda parte · ${caseName(practical)}`
    : "Primera parte · Teoría";
  $("position").textContent = `${entry.reserve ? "Reserva" : "Pregunta"} ${entry.question.numero}`;
  setStudyBlock($("question-panel"), practicalQuestion ? practical.bloque : null);
  $("case-panel").hidden = !practicalQuestion;
  setStudyBlock($("case-panel"), practicalQuestion ? practical.bloque : null);
  renderContext(entry);
  literalText($("prompt"), entry.question.enunciado, (entry.question.imagenes || [])
    .filter(img => img.ubicacion === "enunciado"));
  renderOptions(entry);
  renderFeedback(entry);
  $("blank").hidden = graded;
  updateBlank();
  const position = navigation.indexOf(current);
  $("previous").disabled = position === 0;
  $("next").disabled = position === navigation.length - 1 || (immediate && !graded);
  $("finish").hidden = completed;
  $("back-summary").hidden = !completed;
  $("mark").hidden = completed;
  $("mark").setAttribute("aria-pressed", String(marked.has(current)));
  $("leave").hidden = completed;
  updateProgress();
  renderMap();
}

function showQuestion(index) {
  if (!entries[index]) return;
  current = index;
  mapPage = Math.floor(navigation.indexOf(index) / PAGE_SIZE);
  renderQuestion();
  show(quiz, $("position"));
}

function navigate(index) {
  if (!entries[index] || !navigation.includes(index)) return;
  if (!completed && immediate) {
    const unlocked = firstUnanswered();
    if (unlocked !== -1 && index > unlocked) return;
  }
  if (!completed && !practicalEntered && entries[index].kind === "practical") {
    pendingPractical = index;
    setStudyBlock(transitionDialog, practical.bloque);
    $("transition-case").textContent = caseName(practical);
    transitionDialog.showModal();
    return;
  }
  showQuestion(index);
}

function decide(choice) {
  const entry = entries[current];
  if (!entry || isGraded(entry)) return;
  answers.set(current, choice);
  if (immediate) {
    renderQuestion();
    $("verdict").focus();
  } else {
    if (choice === null) $("options").querySelectorAll('input[name="answer"]').forEach(radio => { radio.checked = false; });
    updateBlank();
    updateProgress();
    renderMap();
  }
}

function metrics(container, values) {
  container.replaceChildren();
  for (const [label, value] of [["Aciertos", values.correct], ["Errores", values.incorrect], ["En blanco", values.blank]]) {
    const li = element("li");
    li.append(element("strong", String(value)), element("span", label));
    container.append(li);
  }
}

function renderScore(prefix, result) {
  const node = $(`${prefix}-score`);
  node.textContent = `${pretty(result.direct)} / ${result.maximum}`;
  Object.assign(node.dataset, {
    correct: String(result.correct), wrong: String(result.incorrect), blank: String(result.blank),
    score: String(result.direct), counted: String(result.counted), annulled: String(result.cancelled),
    reservesUsed: String(result.replacements), annulledReserves: String(result.cancelledReserves),
  });
  $(`${prefix}-linear`).textContent = `Equivalencia lineal: ${pretty(result.direct * 10 / result.maximum)} / 10`;
  metrics($(`${prefix}-metrics`), result);
  const parts = [`${result.cancelled} ordinarias anuladas`, `${result.replacements} reservas activadas`,
    `${result.unusedReserves} reservas no utilizadas`, `${result.cancelledReserves} reservas anuladas`];
  if (result.counted < result.maximum) parts.push(`${result.counted} preguntas válidas computables`);
  $(`${prefix}-reserves`).textContent = parts.join(" · ");
}

function missed() {
  return entries.filter(entry => entry.counted && statusOf(entry, answers.get(entry.index)) !== "correct")
    .map(entry => entry.index);
}

function appendSource(list, caption, url) {
  if (!url) return;
  try {
    if (new URL(url).protocol !== "https:") return;
  } catch { return; }
  const link = element("a", caption);
  link.href = url;
  link.target = "_blank";
  link.rel = "noopener noreferrer";
  const li = element("li");
  li.append(link);
  list.append(li);
}

function showSummary() {
  const theory = scoreSection(entries.filter(entry => entry.kind === "theory"), answers);
  const practice = scoreSection(entries.filter(entry => entry.kind === "practical"), answers);
  setStudyBlock($("practical-result"), practical.bloque);
  $("practical-title").textContent = `Segunda parte · ${caseName(practical)}`;
  renderScore("theory", theory);
  renderScore("practical", practice);
  $("review-missed").hidden = missed().length === 0;
  const list = $("source-links");
  list.replaceChildren();
  appendSource(list, "Cuestionario oficial", exam.fuente.url_cuestionario);
  appendSource(list, "Plantilla definitiva de respuestas", exam.fuente.url_plantilla);
  show(summary, $("summary-heading"));
}

function finish() {
  if (completed) return;
  const pending = entries.length - answers.size;
  if (pending && !window.confirm(`Quedan ${pending} preguntas pendientes y se considerarán en blanco. ¿Quieres finalizar el examen?`)) return;
  completed = true;
  showSummary();
}

function review(indices) {
  if (!indices.length) return;
  navigation = indices;
  showQuestion(indices[0]);
}

function reset() {
  if (caseDialog.open) caseDialog.close();
  if (transitionDialog.open) transitionDialog.close();
  entries = [];
  navigation = [];
  answers.clear();
  marked.clear();
  completed = false;
  show(setup, selectedExam);
}

selectedExam.addEventListener("change", updateCaseOptions);
selectedCase.addEventListener("change", () => { $("start").disabled = !selectedExam.value || !selectedCase.value; });
setup.addEventListener("submit", event => { event.preventDefault(); start(); });
$("previous").addEventListener("click", () => navigate(navigation[navigation.indexOf(current) - 1]));
$("next").addEventListener("click", () => navigate(navigation[navigation.indexOf(current) + 1]));
$("blank").addEventListener("click", () => decide(null));
$("finish").addEventListener("click", finish);
$("open-case").addEventListener("click", () => { caseDialog.showModal(); caseDialog.scrollTop = 0; });
$("continue-practical").addEventListener("click", () => {
  const destination = pendingPractical;
  pendingPractical = null;
  practicalEntered = true;
  transitionDialog.close();
  if (destination !== null) showQuestion(destination);
});
$("cancel-practical").addEventListener("click", () => { pendingPractical = null; transitionDialog.close(); });
transitionDialog.addEventListener("cancel", () => { pendingPractical = null; });
$("jump-map").addEventListener("click", () => $("map-heading").focus());
$("map-previous").addEventListener("click", () => { mapPage--; renderMap(); });
$("map-next").addEventListener("click", () => { mapPage++; renderMap(); });
$("mark").addEventListener("click", () => {
  if (marked.has(current)) marked.delete(current);
  else marked.add(current);
  $("mark").setAttribute("aria-pressed", String(marked.has(current)));
  renderMap();
});
$("leave").addEventListener("click", () => {
  if (answers.size === 0 || window.confirm("¿Salir del examen? Se perderán las respuestas de esta sesión.")) reset();
});
$("back-summary").addEventListener("click", showSummary);
$("review").addEventListener("click", () => review(entries.map(entry => entry.index)));
$("review-missed").addEventListener("click", () => review(missed()));
$("retry").addEventListener("click", start);
$("restart").addEventListener("click", reset);

initializeStudyApp(configure);
