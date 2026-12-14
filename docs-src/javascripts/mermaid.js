// Draw Mermaid fences, and draw them again when the palette toggle changes.
// Use a dedicated class so Material does not also replace these nodes.
(function () {
  var rendering = false;
  var queued = false;
  var scheme = null;

  function currentScheme() {
    return document.body.getAttribute("data-md-color-scheme") || "default";
  }

  function stash(node) {
    if (!node.dataset.agentsphereSource) {
      node.dataset.agentsphereSource = node.textContent.replace(/^\n+|\n+$/g, "");
    }
  }

  function render() {
    if (!window.mermaid) {
      return;
    }
    if (rendering) {
      queued = true;
      return;
    }
    var nodes = document.querySelectorAll(".as-mermaid");
    if (!nodes.length) {
      return;
    }
    rendering = true;
    var dark = currentScheme() === "slate";
    nodes.forEach(function (node) {
      stash(node);
      node.removeAttribute("data-processed");
      node.textContent = node.dataset.agentsphereSource;
    });
    window.mermaid.initialize({
      startOnLoad: false,
      securityLevel: "strict",
      theme: "base",
      themeVariables: {
        darkMode: dark,
        fontFamily: "Segoe UI, Helvetica, Arial, sans-serif",
        primaryColor: dark ? "#13293D" : "#f2f6fa",
        primaryTextColor: dark ? "#e6edf3" : "#1f2328",
        primaryBorderColor: dark ? "#f5a31a" : "#9a5600",
        lineColor: dark ? "#ffe0b0" : "#424a53",
        edgeLabelBackground: dark ? "#161b22" : "#ffffff",
        tertiaryColor: dark ? "#10243f" : "#fff7e9",
      },
    });
    Promise.resolve(window.mermaid.run({ querySelector: ".as-mermaid" })).then(
      function () {
        nodes.forEach(function (node) {
          var svg = node.querySelector("svg");
          if (!svg) return;
          // Preserve legible labels on narrow screens and pan inside the page.
          svg.style.minWidth = Math.ceil(svg.viewBox.baseVal.width * 0.9) + "px";
          node.tabIndex = node.scrollWidth > node.clientWidth ? 0 : -1;
        });
        rendering = false;
        if (queued) {
          queued = false;
          render();
        }
      },
      function (error) {
        console.error("Mermaid could not render a diagram", error);
        nodes.forEach(function (node) {
          if (!node.querySelector("svg .node")) node.textContent = node.dataset.agentsphereSource;
        });
        rendering = false;
        queued = false;
      }
    );
  }

  if (!window.__agentsphereMermaidWatch) {
    window.__agentsphereMermaidWatch = true;
    new MutationObserver(function () {
      var next = currentScheme();
      if (next === scheme) {
        return;
      }
      scheme = next;
      render();
    }).observe(document.body, {
      attributes: true,
      attributeFilter: ["data-md-color-scheme"],
    });
  }

  function boot() {
    scheme = currentScheme();
    if (window.mermaid) {
      window.mermaid.initialize({ startOnLoad: false, securityLevel: "strict" });
    }
    render();
  }

  if (window.document$) {
    window.document$.subscribe(boot);
  } else {
    document.addEventListener("DOMContentLoaded", boot);
  }
})();
