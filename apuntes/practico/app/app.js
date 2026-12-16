import { announceLoadError, fetchBank } from "../assets/common.js";
import { createQuiz } from "../assets/quiz.js";

const setup = document.getElementById("setup");
const status = document.getElementById("load-status");
const cases = document.getElementById("case");
const start = document.getElementById("start");

try {
  const data = await fetchBank();
  const byId = new Map(data.map((item) => [String(item.id), item]));
  for (const item of data) cases.append(new Option(`Supuesto ${item.id} · ${item.title}`, item.id));

  function updateSelection() {
    const item = byId.get(cases.value);
    start.disabled = !item;
    document.getElementById("case-length").textContent = item ? `${item.questions.length} preguntas` : "";
  }

  createQuiz(() => {
    const item = byId.get(cases.value);
    return {
      questions: item.questions,
      context: { title: `Supuesto ${item.id} · ${item.title}`, statement: item.statement },
    };
  });

  document.getElementById("finish").textContent = "Finalizar supuesto";
  document.getElementById("leave").textContent = "Salir del supuesto";
  document.getElementById("retry").textContent = "Repetir supuesto";
  document.getElementById("restart").textContent = "Elegir otro supuesto";
  cases.addEventListener("change", updateSelection);
  updateSelection();
  status.hidden = true;
  setup.hidden = false;
} catch {
  announceLoadError(status);
}
