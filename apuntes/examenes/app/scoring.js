// Cada parte tiene su propia lista de reservas y su propia puntuación.
// Las anuladas ordinarias se reemplazan por las primeras reservas no anuladas.
export function buildSection(part, kind) {
  const ordinary = part.preguntas || [];
  const reserves = part.reservas || [];
  let replacements = ordinary.filter(q => q.anulada).length;
  return [
    ...ordinary.map(question => ({
      question, kind, reserve: false, counted: !question.anulada
    })),
    ...reserves.map(question => {
      const counted = !question.anulada && replacements > 0;
      if (counted) replacements--;
      return { question, kind, reserve: true, counted };
    })
  ];
}

export function statusOf(entry, choice) {
  if (entry.question.anulada) return "annulled";
  if (choice == null) return "blank";
  return choice === entry.question.respuesta ? "correct" : "incorrect";
}

export function scoreSection(entries, answers) {
  let correct = 0, incorrect = 0, blank = 0, cancelled = 0, replacements = 0, unusedReserves = 0, cancelledReserves = 0;
  let maximum = 0, counted = 0;
  entries.forEach(entry => {
    if (!entry.reserve) maximum++;
    if (entry.question.anulada) {
      if (entry.reserve) cancelledReserves++;
      else cancelled++;
      return;
    }
    if (!entry.counted) {
      if (entry.reserve) unusedReserves++;
      return;
    }
    counted++;
    if (entry.reserve) replacements++;
    const status = statusOf(entry, answers.get(entry.index));
    if (status === "correct") correct++;
    else if (status === "incorrect") incorrect++;
    else blank++;
  });
  return { correct, incorrect, blank, cancelled, replacements, unusedReserves, cancelledReserves, maximum, counted,
    direct: (3 * correct - incorrect) / 3 };
}
