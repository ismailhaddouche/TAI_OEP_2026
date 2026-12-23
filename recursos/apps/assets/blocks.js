// La paleta real se genera desde los ribetes PDF en bloques.css.
const ROMANS = ["", "I", "II", "III", "IV"];

export function blockFromTopic(id) {
  return typeof id === "string" ? id.split(".")[0] : null;
}

export function setStudyBlock(element, block) {
  const id = typeof block === "number" ? ROMANS[block] : block;
  if (ROMANS.slice(1).includes(id)) element.dataset.block = id;
  else delete element.dataset.block;
}
