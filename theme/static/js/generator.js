// The guideline generator on the Resources page.
import { fileName, sheet, toSvg } from "./guides.js";

const form = document.getElementById("generator");
const preview = document.getElementById("sheet");
const status = document.getElementById("sheet-status");
let current;

function draw() {
  current = sheet(form.script.value, Number(form.nib.value), form.way.value);
  document.getElementById("nib-size").textContent = `${current.nib} mm`;
  const slant = current.slant ? `slant ${current.slant}°` : "upright";
  status.textContent = `x-height ${current.xHeight} mm, ${slant}, ${current.count} lines of writing`;
  preview.innerHTML = toSvg(current);
}

// Print only the sheet, on a page of its own size. Ctrl+P still prints the page as usual.
function print() {
  const page = document.createElement("style");
  page.textContent = `@page { size: ${current.width}mm ${current.height}mm; margin: 0; }`;
  document.head.append(page);
  preview.style.setProperty("--sheet-width", `${current.width}mm`);
  preview.style.setProperty("--sheet-height", `${current.height}mm`);
  document.documentElement.classList.add("printing-sheet");
  addEventListener("afterprint", () => {
    page.remove();
    document.documentElement.classList.remove("printing-sheet");
  }, { once: true });
  window.print();
}

function save() {
  const link = document.createElement("a");
  link.href = URL.createObjectURL(new Blob([toSvg(current)], { type: "image/svg+xml" }));
  link.download = `${fileName(current)}.svg`;
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 1000);
}

form.addEventListener("input", draw);
form.addEventListener("submit", (event) => { event.preventDefault(); print(); });
document.getElementById("save-sheet").addEventListener("click", save);
draw();
form.hidden = false;
