// Loaded in the head, before the page is drawn, so a dark page doesn't flash white.
(function () {
  const stored = localStorage.getItem("opl-theme");
  const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
  if (stored === "dark" || (!stored && prefersDark)) {
    document.documentElement.classList.add("dark");
  }
})();
