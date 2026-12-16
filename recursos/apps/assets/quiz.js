import { blocks, renderText } from "./common.js";

const get = (id) => document.getElementById(id);
const letters = "ABCD";
const pageSize = 20;

export function createQuiz(prepare) {
  const setup = get("setup");
  const quiz = get("quiz");
  const summary = get("summary");
  const casePanel = get("case-panel");
  const caseDialog = get("case-dialog");
  const check = get("check");
  const previous = get("previous");
  const next = get("next");
  const finish = get("finish");
  const mark = get("mark");
  const grid = get("question-grid");

  let questions = [];
  let answers = [];
  let checked = [];
  let marked = new Set();
  let order = [];
  let indices = [];
  let index = 0;
  let page = 0;
  let immediate = true;
  let completed = false;

  function show(view, focus) {
    for (const section of [setup, quiz, summary]) section.hidden = section !== view;
    focus.focus();
  }

  function updateProgress() {
    const responded = immediate ? checked.filter(Boolean).length : answers.filter((answer) => answer !== null).length;
    get("answered").textContent = `${responded} de ${questions.length} respondidas`;
    get("progress").max = questions.length;
    get("progress").value = responded;
  }

  function renderMap() {
    const start = page * pageSize;
    const visible = indices.slice(start, start + pageSize);
    const unlocked = immediate && !completed ? checked.indexOf(false) : -1;
    get("map-hint").textContent = completed
      ? (indices.length === order.length ? "Revisión de respuestas" : "Errores y omisiones")
      : (immediate ? "Comprueba la respuesta para desbloquear la siguiente." : "Salta a cualquier pregunta.");

    grid.replaceChildren();
    for (const offset of visible) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = String(offset + 1);
      const hasAnswer = immediate ? checked[offset] : answers[offset] !== null;
      const isMarked = marked.has(offset);
      let status = "Pendiente";
      if (completed && answers[offset] !== null) {
        const correct = answers[offset] === questions[offset].correct;
        status = correct ? "Correcta" : "Incorrecta";
        button.classList.add(correct ? "correct" : "incorrect");
      } else if (hasAnswer) {
        status = "Respondida";
        button.classList.add("answered");
      }
      button.classList.toggle("marked", isMarked);
      button.disabled = unlocked !== -1 && offset > unlocked;
      if (offset === index) button.setAttribute("aria-current", "true");
      button.setAttribute("aria-label", `Pregunta ${offset + 1}. ${status}${isMarked ? ". Marcada como duda" : ""}`);
      button.addEventListener("click", () => showQuestion(offset));
      grid.append(button);
    }

    get("map-pages").hidden = indices.length <= pageSize;
    get("map-range").textContent = `${start + 1}–${start + visible.length}`;
    get("map-previous").disabled = page === 0;
    get("map-next").disabled = start + pageSize >= indices.length;
  }

  function renderQuestion() {
    const question = questions[index];
    const graded = completed || checked[index];
    const selected = answers[index];
    const position = indices.indexOf(index);
    const last = position === indices.length - 1;
    get("position").textContent = `Pregunta ${index + 1} de ${questions.length}`;
    const topic = get("topic");
    topic.hidden = !question.topic;
    if (question.topic) topic.textContent = `Tema ${question.topic.id} · ${question.topic.title}`;
    renderText(get("prompt"), question.prompt, true);
    const options = get("options");
    options.replaceChildren();
    get("choices").disabled = graded;

    question.options.forEach((text, option) => {
      const label = document.createElement("label");
      label.className = "option choice";
      const radio = document.createElement("input");
      radio.type = "radio";
      radio.name = "answer";
      radio.checked = selected === option;
      radio.addEventListener("change", () => {
        answers[index] = option;
        check.disabled = false;
        updateProgress();
        renderMap();
      });
      const letter = document.createElement("span");
      letter.textContent = `${letters[option]}.`;
      const content = document.createElement("span");
      renderText(content, text);

      const correct = graded && option === question.correct;
      const incorrect = graded && option === selected && !correct;
      if (correct || incorrect) {
        const labelText = document.createElement("span");
        labelText.className = "option-state";
        labelText.textContent = correct ? "Respuesta correcta" : "Tu respuesta";
        label.classList.add(correct ? "correct" : "incorrect");
        content.append(labelText);
      }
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
    previous.disabled = position === 0;
    next.disabled = last || (immediate && !graded);
    check.hidden = !immediate || graded;
    check.disabled = selected === null;
    finish.hidden = completed || (immediate && !last);
    finish.disabled = immediate && !graded;
    get("back-summary").hidden = !completed;
    get("leave").hidden = completed;
    mark.hidden = completed;
    mark.setAttribute("aria-pressed", marked.has(index));
    renderMap();
  }

  function showQuestion(offset, focus = get("position")) {
    index = offset;
    page = Math.floor(indices.indexOf(index) / pageSize);
    renderQuestion();
    show(quiz, focus);
  }

  function missedQuestions() {
    return order.filter((offset) => answers[offset] !== questions[offset].correct);
  }

  function showSummary() {
    const missed = missedQuestions().length;
    const correct = questions.length - missed;
    const unanswered = answers.filter((answer) => answer === null).length;
    get("score").textContent = `${Math.round(100 * correct / questions.length)} %`;
    get("totals").textContent = `${correct} de ${questions.length} aciertos`;
    get("correct-total").textContent = correct;
    get("incorrect-total").textContent = missed - unanswered;
    get("unanswered-total").textContent = unanswered;
    get("review-missed").hidden = missed === 0;

    const breakdown = get("breakdown");
    breakdown.replaceChildren();
    get("block-results").hidden = !questions[0].topic;
    if (questions[0].topic) {
      const tally = new Map(Array.from(blocks.keys(), (block) => [block, { correct: 0, total: 0 }]));
      questions.forEach((question, offset) => {
        const block = tally.get(question.topic.id.split(".")[0]);
        block.total++;
        if (answers[offset] === question.correct) block.correct++;
      });
      for (const [id, { correct, total }] of tally) {
        if (!total) continue;
        const row = document.createElement("li");
        const label = document.createElement("span");
        const count = document.createElement("strong");
        label.textContent = `${id}. ${blocks.get(id)}`;
        count.textContent = `${correct} / ${total}`;
        row.append(label, count);
        breakdown.append(row);
      }
    }
    show(summary, get("summary-heading"));
  }

  function start() {
    const attempt = prepare();
    questions = attempt.questions;
    answers = Array(questions.length).fill(null);
    checked = Array(questions.length).fill(false);
    marked = new Set();
    order = questions.map((_, offset) => offset);
    indices = order;
    immediate = new FormData(setup).get("mode") === "immediate";
    completed = false;
    casePanel.hidden = !attempt.context;
    if (attempt.context) {
      get("case-title").textContent = attempt.context.title;
      get("case-label").textContent = attempt.context.title;
      renderText(get("case-description"), attempt.context.statement, true);
    }
    showQuestion(0, attempt.context ? get("open-case") : undefined);
  }

  function reset() {
    if (caseDialog.open) caseDialog.close();
    questions = answers = checked = order = indices = [];
    marked.clear();
    show(setup, setup.querySelector("input, select"));
  }

  setup.addEventListener("submit", (event) => {
    event.preventDefault();
    start();
  });
  previous.addEventListener("click", () => showQuestion(indices[indices.indexOf(index) - 1]));
  next.addEventListener("click", () => showQuestion(indices[indices.indexOf(index) + 1]));
  get("open-case").addEventListener("click", () => caseDialog.showModal());
  get("jump-map").addEventListener("click", () => get("map-heading").focus());
  get("map-previous").addEventListener("click", () => { page--; renderMap(); });
  get("map-next").addEventListener("click", () => { page++; renderMap(); });
  mark.addEventListener("click", () => {
    if (marked.has(index)) marked.delete(index);
    else marked.add(index);
    mark.setAttribute("aria-pressed", marked.has(index));
    renderMap();
  });
  check.addEventListener("click", () => {
    checked[index] = true;
    renderQuestion();
    get("verdict").focus();
  });
  finish.addEventListener("click", () => {
    const pending = answers.filter((answer) => answer === null).length;
    const message = pending === 1 ? "Queda 1 pregunta sin responder." : `Quedan ${pending} preguntas sin responder.`;
    if (pending && !window.confirm(`${message} ¿Quieres finalizar?`)) return;
    completed = true;
    showSummary();
  });
  get("leave").addEventListener("click", () => {
    if (window.confirm("¿Volver a la configuración? Se perderán las respuestas de este intento.")) reset();
  });
  get("review").addEventListener("click", () => { indices = order; showQuestion(indices[0]); });
  get("review-missed").addEventListener("click", () => { indices = missedQuestions(); showQuestion(indices[0]); });
  get("back-summary").addEventListener("click", showSummary);
  get("retry").addEventListener("click", start);
  get("restart").addEventListener("click", reset);
  window.addEventListener("pageshow", (event) => {
    if (event.persisted && setup.hidden) reset();
  });
}
