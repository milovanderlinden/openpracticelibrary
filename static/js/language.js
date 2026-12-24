// Opens the page in the visitor's language. Runs right after the language switch in the header, before the
// rest of the page is drawn. The language is the one the visitor chose in the switch (stored as
// "opl-lang"), or else the first of the browser's languages that the site has. The browser language only
// applies to pages in the default language, whose address has no language in it: a shared /es/ or /nl/ link
// opens as sent. It only moves to a real translation of this page, never to another language's home page,
// so a link to an untranslated page keeps working.
(function () {
  const nav = document.currentScript && document.currentScript.previousElementSibling;
  if (!nav || !nav.matches("[data-language-switch]")) return;
  const current = nav.dataset.current;
  const links = Array.from(nav.querySelectorAll("a[hreflang]"));
  const site = [current, ...links.map((a) => a.hreflang)];

  // A choice is remembered, and from then on the browser language no longer applies: a language in the
  // header switch, or in the list of languages of a practice (partials/practice-languages.html). That list
  // comes later in the page, so the click is caught on the document.
  document.addEventListener("click", (event) => {
    const a = event.target.closest && event.target.closest("[data-language-switch] a[hreflang], .practice-languages a[hreflang]");
    if (!a) return;
    try {
      localStorage.setItem("opl-lang", a.hreflang);
    } catch (e) {}
  });

  let wanted = null;
  try {
    wanted = localStorage.getItem("opl-lang");
  } catch (e) {}
  if (!wanted) {
    if (current !== nav.dataset.default) return;
    const browser = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
    wanted = browser.map((l) => l.toLowerCase().split("-")[0]).find((l) => site.includes(l)) || null;
  }
  if (!wanted || wanted === current) return;

  const target = links.find((a) => a.hreflang === wanted && a.hasAttribute("data-translated"));
  if (target && target.href !== location.href) location.replace(target.href + location.hash);
})();
