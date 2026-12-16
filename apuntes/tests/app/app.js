import { announceLoadError, configureBank, fetchBank } from "../assets/common.js";
import { createQuiz } from "../assets/quiz.js";

const setup = document.getElementById("setup");
const status = document.getElementById("load-status");

try {
  const data = await fetchBank();
  const sample = configureBank(data, "questions", setup, "preguntas");
  createQuiz(() => ({ questions: sample() }));
  status.hidden = true;
  setup.hidden = false;
} catch {
  announceLoadError(status);
}
