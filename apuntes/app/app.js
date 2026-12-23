import { setStudyBlock } from "../assets/blocks.js";

const $ = id => document.getElementById(id);
const setup = $("setup"), session = $("session"), block = $("block"), topic = $("topic"), section = $("section");
const status = $("status"), card = $("card"), content = $("content");
const names = {heading:"Apartado", text:"Texto", table:"Tabla", image:"Imagen", diagram:"Diagrama", code:"Código", block:"Contenido"};
let bank = [], selected, cards = [], start = 0, end = 0, current = 0;
const romans = ["", "I", "II", "III", "IV"];

function option(value, label) { return new Option(label, value); }

function updateTopics() {
  topic.replaceChildren(...bank.filter(t => t.block === Number(block.value))
    .map(t => option(t.id, t.title)));
  updateSections();
}
function updateSections() {
  selected = bank.find(t => t.id === topic.value);
  section.replaceChildren(option("", "Tema completo"));
  for (const [i,s] of selected.sections.entries()) {
    if (s.depth === 1) continue;
    section.add(option(String(i), "\u00a0".repeat(3 * Math.max(0,s.depth-2)) + s.title));
  }
  updateCount();
}
function range() {
  const part = section.value === "" ? null : selected.sections[Number(section.value)];
  return part ? [part.start,part.end] : [0,selected.count];
}
function updateCount() {
  const [a,b] = range();
  $("selection-count").textContent = (b-a) + " píldoras en la selección";
}
async function load(url) {
  const response = await fetch(url);
  if (!response.ok) throw new Error("No se pudieron cargar los apuntes.");
  return response.json();
}
function show() {
  const item = cards[current];
  setStudyBlock(session, selected.block);
  $("position").textContent = `${current-start+1} de ${end-start}`;
  $("progress").max = end-start;
  $("progress").value = current-start+1;
  $("trail").textContent = [selected.id, ...item.hierarchy.slice(1)].join(" › ");
  $("kind").textContent = names[item.type] || "Contenido";
  card.dataset.type = item.type;
  // El HTML procede del proceso de generación local, con elementos y atributos filtrados.
  content.innerHTML = item.html;
  for (const table of content.querySelectorAll("table")) {
    const scroll = document.createElement("div");
    scroll.className = "table-scroll";
    scroll.tabIndex = 0;
    scroll.setAttribute("aria-label", "Tabla desplazable");
    table.before(scroll);
    scroll.append(table);
  }
  for (const img of content.querySelectorAll("img")) {
    if (img.closest("a")) continue;
    const link = document.createElement("a");
    link.className = "image-link";
    link.href = img.src; link.target = "_blank"; link.rel = "noopener noreferrer";
    link.title = "Abrir a tamaño completo";
    img.before(link); link.append(img);
  }
  $("prev").disabled = current === start;
  $("next").textContent = current === end-1 ? "Finalizar" : "Siguiente →";
  card.scrollTop = 0;
  window.scrollTo(0, 0);
  $("gesture-note").textContent = item.type === "table"
    ? "Desplaza la tabla horizontalmente si no cabe."
    : ["diagram","image"].includes(item.type) ? "Toca la imagen para abrirla a tamaño completo." : "";
  $("gesture-note").hidden = !$("gesture-note").textContent;
}
function move(delta) {
  if (session.hidden) return;
  if (delta > 0 && current === end-1) {
    session.hidden = true; setup.hidden = false;
    status.textContent = "Apartado completado.";
    $("section").focus(); return;
  }
  if (current + delta >= start && current + delta < end) {
    current += delta; show();
  }
}
block.addEventListener("change", updateTopics);
topic.addEventListener("change", updateSections);
section.addEventListener("change", updateCount);
setup.addEventListener("submit", async event => {
  event.preventDefault();
  for (const control of setup.querySelectorAll("button, select")) control.disabled = true;
  status.textContent = "Cargando las píldoras…";
  try {
    cards = await load(selected.file);
    [start,end] = range();
    if (cards.length !== selected.count || start >= end) throw new Error("Contenido incompleto.");
    current = start;
    setup.hidden = true; session.hidden = false;
    status.textContent = ""; show(); card.focus();
  } catch (error) {
    status.textContent = error.message;
  } finally { for (const control of setup.querySelectorAll("button, select")) control.disabled = false; }
});
$("back").addEventListener("click", () => { session.hidden = true; setup.hidden = false; status.textContent = ""; section.focus(); });
$("prev").addEventListener("click", () => move(-1));
$("next").addEventListener("click", () => move(1));
document.addEventListener("keydown", event => {
  if (session.hidden || event.target.closest("select, input, a, .table-scroll, pre")) return;
  if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
    event.preventDefault(); move(event.key === "ArrowRight" ? 1 : -1);
  }
});
let touch = null, suppressClickUntil = 0;
card.addEventListener("click", event => {
  if (Date.now() < suppressClickUntil) { event.preventDefault(); event.stopPropagation(); }
}, true);
card.addEventListener("touchstart", event => {
  if (event.touches.length !== 1 || event.target.closest(".table-scroll, pre, a:not(.image-link)")) { touch = null; return; }
  touch = {x:event.touches[0].clientX,y:event.touches[0].clientY};
}, {passive:true});
card.addEventListener("touchcancel", () => { touch = null; });
card.addEventListener("touchend", event => {
  if (!touch) return;
  const dx = event.changedTouches[0].clientX-touch.x, dy=event.changedTouches[0].clientY-touch.y;
  touch=null;
  if (Math.abs(dx)>60 && Math.abs(dx)>Math.abs(dy)*1.5) {
    suppressClickUntil=Date.now()+350; move(dx<0?1:-1);
  }
}, {passive:true});

try {
  bank = await load("./data.json");
  block.replaceChildren(...[...new Set(bank.map(t=>t.block))].map(b=>option(String(b),"Bloque "+(romans[b]||b))));
  updateTopics(); setup.hidden=false; status.textContent="";
} catch(error) { status.textContent=error.message; }
