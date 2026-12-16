export function getElement(id) {
  return document.getElementById(id);
}

async function fetchBank() {
  const response = await fetch("./data.json");
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  const data = await response.json();
  if (!Array.isArray(data) || !data.length) throw new Error("Banco de estudio vacío");
  return data;
}

export async function initializeStudyApp(configure) {
  const setup = getElement("setup");
  const status = getElement("load-status");

  try {
    const bank = await fetchBank();
    configure(setup, bank);
    status.hidden = true;
    setup.hidden = false;
  } catch (error) {
    console.error(error);
    status.textContent = "No se pudo cargar el material. Recarga la página para volver a intentarlo.";
    status.classList.add("error");
  }
}
