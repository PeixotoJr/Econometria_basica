/* Renderiza as equações (KaTeX local) nas páginas do portal. */
(function () {
  "use strict";
  function renderizar() {
    if (typeof window.renderMathInElement !== "function") return;
    window.renderMathInElement(document.body, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false },
      ],
      throwOnError: false,
        ignoredClasses: ["sem-math"],
    });
  }
  window.addEventListener("load", renderizar);
})();
