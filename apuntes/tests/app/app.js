import { configureTopicSampler } from "../assets/bank.js";
import { initializeStudyApp } from "../assets/common.js";
import { createQuiz } from "../assets/quiz.js";

await initializeStudyApp((setup, bank) => {
  const sampleQuestions = configureTopicSampler(setup, bank, "questions", "preguntas");
  createQuiz(setup, () => ({ questions: sampleQuestions() }));
});
