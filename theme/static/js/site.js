// Two extras. The site works without them.

// Home: show the picture for whichever piece of work is pointed at or focused.
const previews = document.querySelectorAll(".previews img");
for (const link of document.querySelectorAll("[data-preview]")) {
  const show = () => previews.forEach((picture, i) => { picture.hidden = i !== Number(link.dataset.preview); });
  link.addEventListener("mouseenter", show);
  link.addEventListener("focus", show);
}

// Maths: copy the citation. The button starts hidden, so it never shows where it can't work.
for (const button of document.querySelectorAll("[data-copy]")) {
  if (!navigator.clipboard) continue;
  const label = button.textContent;
  button.hidden = false;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(document.getElementById(button.dataset.copy).textContent.trim());
      button.textContent = "Copied";
    } catch {
      button.textContent = "Couldn't copy";
    }
    setTimeout(() => { button.textContent = label; }, 2000);
  });
}
