import { getElement, initializeStudyApp } from "../assets/common.js";
import { createQuiz } from "../assets/quiz.js";

await initializeStudyApp((setup, cases) => {
  const caseSelect = setup.querySelector("#case-select");
  const startButton = setup.querySelector("#start");
  const caseLength = setup.querySelector("#case-length");
  const modalityStatus = setup.querySelector("#modality-status");
  const casesById = new Map(cases.map((item) => [String(item.id), item]));
  const currentModality = () => new FormData(setup).get("modality");

  function caseTitle(item) {
    return `Supuesto ${item.id} · ${item.title}`;
  }
  function selectedCase() {
    const item = casesById.get(caseSelect.value);
    return item?.modality === currentModality() ? item : null;
  }

  function updateSelection() {
    const item = selectedCase();
    startButton.disabled = !item;
    caseLength.textContent = item ? `${item.questions.length} preguntas` : "";
  }

  function updateModality() {
    const modality = currentModality();
    const available = cases.filter(item => item.modality === modality);
    caseSelect.replaceChildren(new Option("Elige un supuesto", ""));
    for (const item of available) caseSelect.append(new Option(caseTitle(item), item.id));
    caseSelect.disabled = available.length === 0;
    modalityStatus.textContent = !modality
      ? "Selecciona Desarrollo o Sistemas para ver los supuestos disponibles."
      : available.length === 0
        ? "Todavía no hay supuestos publicados para esta modalidad."
        : `${available.length} ${available.length === 1 ? "supuesto disponible" : "supuestos disponibles"}.`;
    updateSelection();
  }

  createQuiz(setup, () => {
    const item = selectedCase();
    if (!item) return null;
    return {
      questions: item.questions,
      context: {
        title: `${item.modalityLabel} · ${caseTitle(item)}`,
        statement: item.statement,
        blocks: item.blocks,
      },
    };
  });

  getElement("finish").textContent = "Finalizar supuesto";
  getElement("leave").textContent = "Salir del supuesto";
  getElement("retry").textContent = "Repetir supuesto";
  getElement("restart").textContent = "Elegir otro supuesto";
  setup.querySelectorAll('input[name="modality"]').forEach(input => input.addEventListener("change", updateModality));
  caseSelect.addEventListener("change", updateSelection);
  updateModality();
});
