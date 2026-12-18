/* Shared page transitions. Keeps normal browser navigation and reduced-motion preferences intact. */
(() => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduceMotion) {
    document.body.classList.add("page-enter");
    window.addEventListener("pageshow", () => {
      document.body.classList.remove("page-leaving");
    });
  }

  document.addEventListener("click", (event) => {
    const link = event.target.closest("a[href]");
    if (!link || reduceMotion || event.defaultPrevented || event.button !== 0) return;
    if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (link.target || link.hasAttribute("download")) return;

    const destination = new URL(link.href, window.location.href);
    if (destination.origin !== window.location.origin) return;
    if (!/\.html?$/i.test(destination.pathname)) return;
    if (destination.pathname === window.location.pathname &&
        destination.search === window.location.search) return;

    event.preventDefault();
    document.body.classList.add("page-leaving");
    window.setTimeout(() => { window.location.href = destination.href; }, 180);
  });
})();