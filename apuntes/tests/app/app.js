import { announceLoadError, blocks, fetchBank, renderBlockChoices, renderText, sampleByBlock, updateQuantity } from "../assets/common.js";

const get = (id) => document.getElementById(id);
const setup = get("setup");
const quiz = get("quiz");
const summary = get("summary");
const blockList = get("blocks");
const quantity = get("quantity");
const check = get("check");
const previous = get("previous");
const next = get("next");
const finish = get("finish");
const letters = "ABCD";

const questionsByBlock = new Map(Array.from(blocks.keys(), (block) => [block, []]));
let questions = [];
let answers = [];
let checked = [];
let index = 0;
let immediate = true;
let completed = false;

function selectedGroups() {
  return [...blockList.querySelectorAll("input:checked")]
    .map((input) => questionsByBlock.get(input.value));
}

function updateLimits() {
  updateQuantity({ quantity, start: get("start"), range: get("range") }, selectedGroups(), "preguntas");
}

function show(view, heading) {
  for (const section of [setup, quiz, summary]) section.hidden = section !== view;
  heading?.focus();
}

function updateProgress() {
  const responded = (immediate ? checked : answers).filter((value) => value !== null && value !== false).length;
  get("answered").textContent = `${responded} de ${questions.length} respondidas`;
  get("progress").value = responded;
  get("progress").max = questions.length;
}

function renderQuestion() {
  const question = questions[index];
  const graded = completed || checked[index];
  const selected = answers[index];
  const last = index === questions.length - 1;
  get("position").textContent = `Pregunta ${index + 1} de ${questions.length}`;
  get("topic").textContent = `Tema ${question.topic.id} · ${question.topic.title}`;
  renderText(get("prompt"), question.prompt, true);
  const options = get("options");
  options.replaceChildren();
  get("choices").disabled = graded;

  question.options.forEach((text, option) => {
    const label = document.createElement("label");
    label.className = "option";
    const radio = document.createElement("input");
    radio.type = "radio";
    radio.name = "answer";
    radio.checked = selected === option;
    radio.addEventListener("change", () => {
      answers[index] = option;
      check.disabled = false;
      updateProgress();
    });
    const letter = document.createElement("span");
    letter.textContent = `${letters[option]}.`;
    const content = document.createElement("span");
    renderText(content, text);
    if (graded && option === question.correct) label.classList.add("correct");
    if (graded && option === selected && option !== question.correct) label.classList.add("incorrect");
    label.append(radio, letter, content);
    options.append(label);
  });

  const feedback = get("feedback");
  feedback.hidden = !graded;
  if (graded) {
    const correct = selected === question.correct;
    feedback.classList.toggle("correct", correct);
    feedback.classList.toggle("incorrect", selected !== null && !correct);
    const verdict = selected === null ? "Sin responder" : correct ? "Correcta" : "Incorrecta";
    get("verdict").textContent = `${verdict}. Respuesta correcta: ${letters[question.correct]}`;
    renderText(get("explanation"), question.explanation, true);
  }
  updateProgress();
  previous.disabled = index === 0;
  next.disabled = last || (immediate && !graded);
  check.hidden = !immediate || graded;
  check.disabled = selected === null;
  finish.hidden = completed || (immediate && !last);
  finish.disabled = immediate && !graded;
  get("back-summary").hidden = !completed;
}

function showQuestion() {
  renderQuestion();
  show(quiz, get("position"));
}

function showSummary() {
  const correct = questions.filter((question, offset) => answers[offset] === question.correct).length;
  const unanswered = answers.filter((answer) => answer === null).length;
  const incorrect = questions.length - correct - unanswered;
  get("score").textContent = `${correct} / ${questions.length}`;
  get("totals").textContent = `${correct} correctas · ${incorrect} incorrectas · ${unanswered} sin responder`;
  show(summary, get("summary-heading"));
}

setup.addEventListener("submit", (event) => {
  event.preventDefault();
  questions = sampleByBlock(selectedGroups(), quantity.valueAsNumber);
  answers = Array(questions.length).fill(null);
  checked = Array(questions.length).fill(false);
  index = 0;
  immediate = new FormData(setup).get("mode") === "immediate";
  completed = false;
  showQuestion();
});

previous.addEventListener("click", () => { index--; showQuestion(); });
next.addEventListener("click", () => { index++; showQuestion(); });
check.addEventListener("click", () => {
  checked[index] = true;
  renderQuestion();
  get("verdict").tabIndex = -1;
  get("verdict").focus();
});
finish.addEventListener("click", () => {
  const pending = answers.filter((answer) => answer === null).length;
  if (pending && !window.confirm(`Quedan ${pending} preguntas sin responder. ¿Finalizar el test?`)) return;
  completed = true;
  showSummary();
});
get("review").addEventListener("click", () => { index = 0; showQuestion(); });
get("back-summary").addEventListener("click", showSummary);
get("restart").addEventListener("click", () => show(setup, blockList.querySelector("input")));
blockList.addEventListener("change", updateLimits);

try {
  const data = await fetchBank();
  for (const { id, title, questions: items } of data) {
    const group = questionsByBlock.get(id.split(".")[0]);
    group.push(...items.map((question) => ({ ...question, topic: { id, title } })));
  }
  renderBlockChoices(blockList);
  updateLimits();
  get("load-status").hidden = true;
  setup.hidden = false;
} catch {
  announceLoadError(get("load-status"));
}
