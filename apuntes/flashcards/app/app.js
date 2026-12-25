import { configureTopicSampler } from "../assets/bank.js";
import { initializeStudyApp } from "../assets/common.js";
import { createCardStudy } from "./study.js";

await initializeStudyApp((setup, bank) => {
  const sampleCards = configureTopicSampler(setup, bank, "flashcards", "flashcards");
  createCardStudy(setup, sampleCards);
});
