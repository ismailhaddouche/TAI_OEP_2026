import { BLOCKS } from "./bank.js";
import { blockFromTopic, setStudyBlock } from "./blocks.js";
import { getElement } from "./common.js";
import { renderInline, renderMarkdown } from "./markdown.js";

const ANSWER_LETTERS = "ABCD";
const MAP_PAGE_SIZE = 20;

export function createQuiz(setup, prepareAttempt) {
  const quiz = getElement("quiz");
  const summary = getElement("summary");
  const casePanel = getElement("case-panel");
  const caseDialog = getElement("case-dialog");
  const check = getElement("check");
  const previous = getElement("previous");
  const next = getElement("next");
  const finish = getElement("finish");
  const mark = getElement("mark");
  const grid = getElement("question-grid");

  let questions = [];
  let answers = [];
  let checked = [];
  let marked = new Set();
  let questionIndices = [];
  let navigationIndices = [];
  let questionIndex = 0;
  let mapPage = 0;
  let immediate = true;
  let completed = false;

  const questionBlock = question => blockFromTopic(question.topic?.id) || question.block;

  function show(view, focus) {
    for (const section of [setup, quiz, summary]) section.hidden = section !== view;
    focus.focus();
  }

  function updateProgress() {
    const responded = immediate ? checked.filter(Boolean).length : answers.filter((answer) => answer !== null).length;
    getElement("answered").textContent = `${responded} de ${questions.length} respondidas`;
    getElement("progress").max = questions.length;
    getElement("progress").value = responded;
  }

  function renderMap() {
    const start = mapPage * MAP_PAGE_SIZE;
    const visible = navigationIndices.slice(start, start + MAP_PAGE_SIZE);
    const unlocked = immediate && !completed ? checked.indexOf(false) : -1;
    getElement("map-hint").textContent = completed
      ? (navigationIndices.length === questionIndices.length ? "Revisión de respuestas" : "Errores y omisiones")
      : (immediate ? "Comprueba la respuesta para desbloquear la siguiente." : "Salta a cualquier pregunta.");

    grid.replaceChildren();
    for (const offset of visible) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = String(offset + 1);
      setStudyBlock(button, questionBlock(questions[offset]));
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
      if (offset === questionIndex) button.setAttribute("aria-current", "true");
      button.setAttribute("aria-label", `Pregunta ${offset + 1}. ${status}${isMarked ? ". Marcada como duda" : ""}`);
      button.addEventListener("click", () => showQuestion(offset));
      grid.append(button);
    }

    getElement("map-pages").hidden = navigationIndices.length <= MAP_PAGE_SIZE;
    getElement("map-range").textContent = `${start + 1}–${start + visible.length}`;
    getElement("map-previous").disabled = mapPage === 0;
    getElement("map-next").disabled = start + MAP_PAGE_SIZE >= navigationIndices.length;
  }

  function renderQuestion() {
    const question = questions[questionIndex];
    setStudyBlock(getElement("question-panel"), questionBlock(question));
    const graded = completed || checked[questionIndex];
    const selected = answers[questionIndex];
    const position = navigationIndices.indexOf(questionIndex);
    const last = position === navigationIndices.length - 1;
    getElement("position").textContent = `Pregunta ${questionIndex + 1} de ${questions.length}`;
    const topic = getElement("topic");
    topic.hidden = !question.topic && !question.block;
    if (question.topic) topic.textContent = `Tema ${question.topic.id} · ${question.topic.title}`;
    else if (question.block) topic.textContent = `Bloque ${question.block} · ${BLOCKS.get(question.block)}`;
    renderMarkdown(getElement("prompt"), question.prompt);
    const options = getElement("options");
    options.replaceChildren();
    getElement("choices").disabled = graded;

    question.options.forEach((text, option) => {
      const label = document.createElement("label");
      label.className = "option choice";
      const radio = document.createElement("input");
      radio.type = "radio";
      radio.name = "answer";
      radio.checked = selected === option;
      radio.addEventListener("change", () => {
        answers[questionIndex] = option;
        check.disabled = false;
        updateProgress();
        renderMap();
      });
      const letter = document.createElement("span");
      letter.textContent = `${ANSWER_LETTERS[option]}.`;
      const content = document.createElement("span");
      renderInline(content, text);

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

    const feedback = getElement("feedback");
    feedback.hidden = !graded;
    if (graded) {
      const correct = selected === question.correct;
      feedback.classList.toggle("correct", correct);
      feedback.classList.toggle("incorrect", selected !== null && !correct);
      const verdict = selected === null ? "Sin responder" : correct ? "Correcta" : "Incorrecta";
      getElement("verdict").textContent = `${verdict}. Respuesta correcta: ${ANSWER_LETTERS[question.correct]}`;
      renderMarkdown(getElement("explanation"), question.explanation);
    }
    updateProgress();
    previous.disabled = position === 0;
    next.disabled = last || (immediate && !graded);
    check.hidden = !immediate || graded;
    check.disabled = selected === null;
    finish.hidden = completed || (immediate && !last);
    finish.disabled = immediate && !graded;
    getElement("back-summary").hidden = !completed;
    getElement("leave").hidden = completed;
    mark.hidden = completed;
    mark.setAttribute("aria-pressed", marked.has(questionIndex));
    renderMap();
  }

  function showQuestion(offset, focus = getElement("position")) {
    questionIndex = offset;
    mapPage = Math.floor(navigationIndices.indexOf(questionIndex) / MAP_PAGE_SIZE);
    renderQuestion();
    show(quiz, focus);
  }

  function missedQuestions() {
    return questionIndices.filter((offset) => answers[offset] !== questions[offset].correct);
  }

  function showSummary() {
    const missed = missedQuestions().length;
    const correct = questions.length - missed;
    const unanswered = answers.filter((answer) => answer === null).length;
    getElement("score").textContent = `${Math.round(100 * correct / questions.length)} %`;
    getElement("totals").textContent = `${correct} de ${questions.length} aciertos`;
    getElement("correct-total").textContent = correct;
    getElement("incorrect-total").textContent = missed - unanswered;
    getElement("unanswered-total").textContent = unanswered;
    getElement("review-missed").hidden = missed === 0;

    const breakdown = getElement("breakdown");
    breakdown.replaceChildren();
    getElement("block-results").hidden = !questions[0].topic;
    if (questions[0].topic) {
      const tally = new Map(Array.from(BLOCKS.keys(), (block) => [block, { correct: 0, total: 0 }]));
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
        setStudyBlock(row, id);
        label.classList.add("block-label");
        label.textContent = `${id}. ${BLOCKS.get(id)}`;
        count.textContent = `${correct} / ${total}`;
        row.append(label, count);
        breakdown.append(row);
      }
    }
    show(summary, getElement("summary-heading"));
  }

  function start() {
    const attempt = prepareAttempt();
    if (!attempt || !attempt.questions.length) return;
    questions = attempt.questions;
    answers = Array(questions.length).fill(null);
    checked = Array(questions.length).fill(false);
    marked = new Set();
    questionIndices = questions.map((_, offset) => offset);
    navigationIndices = questionIndices;
    immediate = new FormData(setup).get("mode") === "immediate";
    completed = false;
    casePanel.hidden = !attempt.context;
    if (attempt.context) {
      const blocks = attempt.context.blocks;
      setStudyBlock(casePanel, blocks?.at(-1));
      setStudyBlock(caseDialog, blocks?.at(-1));
      for (const host of [casePanel, caseDialog.querySelector("header")]) {
        host.querySelector(".case-ribbon")?.remove();
        if (blocks?.length) {
          const ribbon = document.createElement("span");
          ribbon.className = "case-ribbon";
          ribbon.setAttribute("aria-hidden", "true");
          for (const block of blocks) {
            const segment = document.createElement("span");
            setStudyBlock(segment, block);
            ribbon.append(segment);
          }
          host.prepend(ribbon);
        }
      }
      getElement("case-title").textContent = attempt.context.title;
      getElement("case-label").textContent = attempt.context.title;
      renderMarkdown(getElement("case-description"), attempt.context.statement);
    }
    showQuestion(0, attempt.context ? getElement("open-case") : undefined);
  }

  function reset() {
    if (caseDialog.open) caseDialog.close();
    questions = answers = checked = questionIndices = navigationIndices = [];
    marked.clear();
    show(setup, setup.querySelector("input, select"));
  }

  setup.addEventListener("submit", (event) => {
    event.preventDefault();
    start();
  });
  previous.addEventListener("click", () => showQuestion(navigationIndices[navigationIndices.indexOf(questionIndex) - 1]));
  next.addEventListener("click", () => showQuestion(navigationIndices[navigationIndices.indexOf(questionIndex) + 1]));
  getElement("open-case").addEventListener("click", () => caseDialog.showModal());
  getElement("jump-map").addEventListener("click", () => getElement("map-heading").focus());
  getElement("map-previous").addEventListener("click", () => { mapPage--; renderMap(); });
  getElement("map-next").addEventListener("click", () => {
    mapPage++;
    renderMap();
  });
  mark.addEventListener("click", () => {
    if (marked.has(questionIndex)) marked.delete(questionIndex);
    else marked.add(questionIndex);
    mark.setAttribute("aria-pressed", marked.has(questionIndex));
    renderMap();
  });
  check.addEventListener("click", () => {
    checked[questionIndex] = true;
    renderQuestion();
    getElement("verdict").focus();
  });
  finish.addEventListener("click", () => {
    const pending = answers.filter((answer) => answer === null).length;
    const message = pending === 1 ? "Queda 1 pregunta sin responder." : `Quedan ${pending} preguntas sin responder.`;
    if (pending && !window.confirm(`${message} ¿Quieres finalizar?`)) return;
    completed = true;
    showSummary();
  });
  getElement("leave").addEventListener("click", () => {
    if (window.confirm("¿Volver a la configuración? Se perderán las respuestas de este intento.")) reset();
  });
  getElement("review").addEventListener("click", () => {
    navigationIndices = questionIndices;
    showQuestion(navigationIndices[0]);
  });
  getElement("review-missed").addEventListener("click", () => {
    navigationIndices = missedQuestions();
    showQuestion(navigationIndices[0]);
  });
  getElement("back-summary").addEventListener("click", showSummary);
  getElement("retry").addEventListener("click", start);
  getElement("restart").addEventListener("click", reset);
  window.addEventListener("pageshow", (event) => {
    if (event.persisted && setup.hidden) reset();
  });
}
