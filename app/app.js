"use strict";

/**
 * App de autoevaluación TAI.
 * Carga app/data/preguntas.json (generado desde apuntes/tests/*.md por build_data.py)
 * y permite filtrar por bloque/tema, lanzar un test y corregirlo con la puntuación
 * oficial: acierto +1, error -1/3, en blanco 0.
 */

const PENALTY = 1 / 3;

const state = {
  temas: [],
  pool: [],
  preguntas: [],
  respuestas: {},
  currentIndex: 0,
};

const el = {
  bloqueSelect: document.getElementById("bloque-select"),
  temaList: document.getElementById("tema-list"),
  selectAllTemas: document.getElementById("select-all-temas"),
  selectNoneTemas: document.getElementById("select-none-temas"),
  numPreguntas: document.getElementById("num-preguntas"),
  setupInfo: document.getElementById("setup-info"),
  setupError: document.getElementById("setup-error"),
  startBtn: document.getElementById("start-btn"),
  setupScreen: document.getElementById("setup-screen"),
  quizScreen: document.getElementById("quiz-screen"),
  resultScreen: document.getElementById("result-screen"),
  quizProgress: document.getElementById("quiz-progress"),
  questionContainer: document.getElementById("question-container"),
  prevBtn: document.getElementById("prev-btn"),
  nextBtn: document.getElementById("next-btn"),
  finishEarlyBtn: document.getElementById("finish-early-btn"),
  resultSummary: document.getElementById("result-summary"),
  reviewList: document.getElementById("review-list"),
  restartBtn: document.getElementById("restart-btn"),
};

const ROMAN = { 1: "I", 2: "II", 3: "III", 4: "IV", 5: "V" };

function temaKey(tema) {
  return `${tema.bloque_num}-${tema.tema_num}`;
}

async function loadData() {
  const res = await fetch("data/preguntas.json");
  if (!res.ok) {
    throw new Error(`No se pudo cargar data/preguntas.json (${res.status})`);
  }
  state.temas = await res.json();
}

function renderBloqueOptions() {
  const bloques = [...new Set(state.temas.map((t) => t.bloque_num))].sort((a, b) => a - b);
  for (const b of bloques) {
    const nombre = state.temas.find((t) => t.bloque_num === b).bloque_nombre;
    const opt = document.createElement("option");
    opt.value = String(b);
    opt.textContent = `Bloque ${ROMAN[b] || b}. ${nombre}`;
    el.bloqueSelect.appendChild(opt);
  }
}

function renderTemaList() {
  const selectedBloque = el.bloqueSelect.value;
  el.temaList.innerHTML = "";
  const temas = state.temas
    .filter((t) => !selectedBloque || String(t.bloque_num) === selectedBloque)
    .sort((a, b) => a.bloque_num - b.bloque_num || a.tema_num - b.tema_num);

  for (const tema of temas) {
    const id = `tema-${temaKey(tema)}`;
    const wrapper = document.createElement("div");
    wrapper.className = "tema-item";

    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.id = id;
    checkbox.value = temaKey(tema);
    checkbox.checked = true;
    checkbox.addEventListener("change", updateSetupInfo);

    const label = document.createElement("label");
    label.setAttribute("for", id);
    label.textContent = `${ROMAN[tema.bloque_num] || tema.bloque_num}.${tema.tema_num}. ${tema.titulo}`;

    wrapper.appendChild(checkbox);
    wrapper.appendChild(label);
    el.temaList.appendChild(wrapper);
  }
  updateSetupInfo();
}

function getSelectedTemas() {
  const checked = [...el.temaList.querySelectorAll("input[type=checkbox]:checked")].map(
    (c) => c.value
  );
  return state.temas.filter((t) => checked.includes(temaKey(t)));
}

function updateSetupInfo() {
  const temas = getSelectedTemas();
  const total = temas.reduce((sum, t) => sum + t.preguntas.length, 0);
  if (temas.length === 0) {
    el.setupInfo.textContent = "Selecciona al menos un tema.";
  } else {
    el.setupInfo.textContent = `${temas.length} tema(s) seleccionados · ${total} preguntas disponibles.`;
  }
}

function shuffle(array) {
  const copy = [...array];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function buildPool() {
  const temas = getSelectedTemas();
  const pool = [];
  for (const tema of temas) {
    for (const pregunta of tema.preguntas) {
      pool.push({
        ...pregunta,
        temaTitulo: tema.titulo,
        bloqueNum: tema.bloque_num,
        temaNum: tema.tema_num,
      });
    }
  }
  return pool;
}

function startQuiz() {
  const pool = buildPool();
  el.setupError.hidden = true;

  if (pool.length === 0) {
    el.setupError.textContent = "Selecciona al menos un tema con preguntas disponibles.";
    el.setupError.hidden = false;
    return;
  }

  const numValue = el.numPreguntas.value;
  const n = numValue === "all" ? pool.length : Math.min(parseInt(numValue, 10), pool.length);

  state.preguntas = shuffle(pool).slice(0, n);
  state.respuestas = {};
  state.currentIndex = 0;

  el.setupScreen.hidden = true;
  el.resultScreen.hidden = true;
  el.quizScreen.hidden = false;

  renderQuestion();
}

function renderQuestion() {
  const pregunta = state.preguntas[state.currentIndex];
  const total = state.preguntas.length;
  el.quizProgress.textContent = `Pregunta ${state.currentIndex + 1} de ${total}`;

  const letras = ["a", "b", "c", "d"];
  const seleccionada = state.respuestas[answerKey(state.currentIndex)];

  const container = document.createElement("div");
  container.className = "question-block";

  const meta = document.createElement("div");
  meta.className = "meta";
  meta.textContent = `Bloque ${ROMAN[pregunta.bloqueNum] || pregunta.bloqueNum}, Tema ${pregunta.temaNum} · ${pregunta.temaTitulo}`;
  container.appendChild(meta);

  const enunciado = document.createElement("div");
  enunciado.className = "enunciado";
  enunciado.textContent = pregunta.enunciado;
  container.appendChild(enunciado);

  for (const letra of letras) {
    if (!(letra in pregunta.opciones)) continue;
    const opt = document.createElement("div");
    opt.className = "option" + (seleccionada === letra ? " selected" : "");
    opt.textContent = `${letra}) ${pregunta.opciones[letra]}`;
    opt.addEventListener("click", () => selectAnswer(letra));
    container.appendChild(opt);
  }

  el.questionContainer.innerHTML = "";
  el.questionContainer.appendChild(container);

  el.prevBtn.disabled = state.currentIndex === 0;
  el.nextBtn.textContent = state.currentIndex === total - 1 ? "Finalizar" : "Siguiente";
}

function answerKey(index) {
  return state.preguntas[index].numero + "-" + index;
}

function selectAnswer(letra) {
  state.respuestas[answerKey(state.currentIndex)] = letra;
  renderQuestion();
}

function goNext() {
  if (state.currentIndex < state.preguntas.length - 1) {
    state.currentIndex++;
    renderQuestion();
  } else {
    finishQuiz();
  }
}

function goPrev() {
  if (state.currentIndex > 0) {
    state.currentIndex--;
    renderQuestion();
  }
}

function finishQuiz() {
  let correctas = 0;
  let incorrectas = 0;
  let blancas = 0;
  const fallos = [];

  state.preguntas.forEach((pregunta, index) => {
    const respuesta = state.respuestas[answerKey(index)];
    if (!respuesta) {
      blancas++;
      fallos.push({ pregunta, respuesta: null });
    } else if (respuesta === pregunta.correcta) {
      correctas++;
    } else {
      incorrectas++;
      fallos.push({ pregunta, respuesta });
    }
  });

  const puntuacion = correctas - incorrectas * PENALTY;

  el.quizScreen.hidden = true;
  el.resultScreen.hidden = false;

  el.resultSummary.innerHTML = "";
  const stats = [
    { label: "Puntuación", value: puntuacion.toFixed(2), cls: "score" },
    { label: "Aciertos", value: correctas, cls: "correct" },
    { label: "Errores", value: incorrectas, cls: "incorrect" },
    { label: "En blanco", value: blancas, cls: "blank" },
  ];
  for (const stat of stats) {
    const div = document.createElement("div");
    div.className = `result-stat ${stat.cls}`;
    div.innerHTML = `<span class="value">${stat.value}</span><span>${stat.label}</span>`;
    el.resultSummary.appendChild(div);
  }

  el.reviewList.innerHTML = "";
  if (fallos.length === 0) {
    const p = document.createElement("p");
    p.textContent = "¡Enhorabuena! No has fallado ninguna pregunta.";
    el.reviewList.appendChild(p);
  } else {
    for (const { pregunta, respuesta } of fallos) {
      const div = document.createElement("div");
      div.className = "review-item";

      const enunciado = document.createElement("div");
      enunciado.className = "enunciado";
      enunciado.textContent = pregunta.enunciado;
      div.appendChild(enunciado);

      const tuRespuesta = document.createElement("div");
      tuRespuesta.className =
        "answer-line " + (respuesta ? "incorrect-mark" : "blank-mark");
      tuRespuesta.textContent = respuesta
        ? `Tu respuesta: ${respuesta}) ${pregunta.opciones[respuesta]}`
        : "Tu respuesta: en blanco";
      div.appendChild(tuRespuesta);

      const correcta = document.createElement("div");
      correcta.className = "answer-line correct-mark";
      correcta.textContent = `Respuesta correcta: ${pregunta.correcta}) ${pregunta.opciones[pregunta.correcta]}`;
      div.appendChild(correcta);

      el.reviewList.appendChild(div);
    }
  }
}

function restart() {
  el.resultScreen.hidden = true;
  el.setupScreen.hidden = false;
}

function init() {
  loadData()
    .then(() => {
      renderBloqueOptions();
      renderTemaList();
    })
    .catch((err) => {
      el.setupError.textContent = err.message;
      el.setupError.hidden = false;
    });

  el.bloqueSelect.addEventListener("change", renderTemaList);
  el.selectAllTemas.addEventListener("click", () => {
    el.temaList
      .querySelectorAll("input[type=checkbox]")
      .forEach((c) => (c.checked = true));
    updateSetupInfo();
  });
  el.selectNoneTemas.addEventListener("click", () => {
    el.temaList
      .querySelectorAll("input[type=checkbox]")
      .forEach((c) => (c.checked = false));
    updateSetupInfo();
  });
  el.startBtn.addEventListener("click", startQuiz);
  el.prevBtn.addEventListener("click", goPrev);
  el.nextBtn.addEventListener("click", goNext);
  el.finishEarlyBtn.addEventListener("click", finishQuiz);
  el.restartBtn.addEventListener("click", restart);
}

init();
