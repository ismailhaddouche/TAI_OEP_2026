import { getElement, initializeStudyApp } from "../assets/common.js";
import { createQuiz } from "../assets/quiz.js";

await initializeStudyApp((setup, cases) => {
  const caseSelect = setup.querySelector("#case-select");
  const startButton = setup.querySelector("#start");
  const caseLength = setup.querySelector("#case-length");
  const casesById = new Map(cases.map((item) => [String(item.id), item]));

  function caseTitle(item) {
    return `Supuesto ${item.id} · ${item.title}`;
  }

  for (const item of cases) caseSelect.append(new Option(caseTitle(item), item.id));

  function updateSelection() {
    const item = casesById.get(caseSelect.value);
    startButton.disabled = !item;
    caseLength.textContent = item ? `${item.questions.length} preguntas` : "";
  }

  createQuiz(setup, () => {
    const item = casesById.get(caseSelect.value);
    return {
      questions: item.questions,
      context: { title: caseTitle(item), statement: item.statement },
    };
  });

  getElement("finish").textContent = "Finalizar supuesto";
  getElement("leave").textContent = "Salir del supuesto";
  getElement("retry").textContent = "Repetir supuesto";
  getElement("restart").textContent = "Elegir otro supuesto";
  caseSelect.addEventListener("change", updateSelection);
  updateSelection();
});
