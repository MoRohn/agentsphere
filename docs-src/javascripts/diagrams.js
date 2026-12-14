// Keep the complete diagram in view first. At full size, pan within the figure.
document.querySelectorAll('.md-typeset p[align="center"]').forEach(function (figure) {
  if (!figure.querySelector(':scope > img[src*="assets/diagrams/"]')) return;

  figure.classList.add("as-diagram");
  const toggle = document.createElement("button");
  toggle.type = "button";
  toggle.className = "as-zoom";
  toggle.textContent = "Enlarge diagram";
  toggle.setAttribute("aria-expanded", "false");
  toggle.addEventListener("click", function () {
    const large = figure.classList.toggle("as-expanded");
    toggle.textContent = large ? "Fit diagram" : "Enlarge diagram";
    toggle.setAttribute("aria-expanded", String(large));
    figure.tabIndex = large ? 0 : -1;
    if (large) figure.focus({ preventScroll: true });
  });
  figure.after(toggle);
  // The paired diagrams share an 830-unit viewBox. Larger columns already fit it.
  new ResizeObserver(function () {
    toggle.hidden = figure.clientWidth >= 830;
    if (toggle.hidden && figure.classList.contains("as-expanded")) toggle.click();
  }).observe(figure);
});
