(function () {
  function internalizeHref(href) {
    try {
      const url = new URL(href, window.location.origin);
      if (!/openpracticelibrary\.com$/i.test(url.hostname)) {
        return href;
      }
      return url.pathname + url.search + url.hash;
    } catch {
      return href;
    }
  }

  document.querySelectorAll('a[href*="openpracticelibrary.com"]').forEach((anchor) => {
    anchor.setAttribute("href", internalizeHref(anchor.getAttribute("href") || anchor.href));
    anchor.removeAttribute("target");
    anchor.removeAttribute("rel");
  });
})();

// Mark links that leave this site: they don't work on an installation without internet access.
(function () {
  const script = document.querySelector("script[data-requires-internet]");
  const note = script?.dataset.requiresInternet || "requires internet";
  const symbol =
    '<svg viewBox="0 0 16 16" width="1em" height="1em" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">' +
    '<path d="M12.5 9.5v3.2a1.3 1.3 0 0 1-1.3 1.3H3.3A1.3 1.3 0 0 1 2 12.7V4.8a1.3 1.3 0 0 1 1.3-1.3h3.2"/><path d="M9.5 2H14v4.5M14 2L7.5 8.5"/></svg>';

  document.querySelectorAll("a[href]").forEach((anchor) => {
    let url;
    try {
      url = new URL(anchor.getAttribute("href"), window.location.href);
    } catch {
      return;
    }
    if (!/^https?:$/.test(url.protocol) || url.host === window.location.host) return;
    if (anchor.dataset.external) return;
    anchor.dataset.external = "true";

    // Text outside icons: an <svg> can hold a <title>, which is not visible text.
    const visible = anchor.cloneNode(true);
    visible.querySelectorAll("svg, img").forEach((icon) => icon.remove());

    if (anchor.closest(".site-footer") && !visible.textContent.trim()) {
      // The footer icons (podcast, GitHub, LinkedIn and so on) speak for themselves.
    } else if (visible.textContent.trim()) {
      // A small external-link symbol after the link text; the words stay for screen readers and in the tooltip.
      const span = document.createElement("span");
      span.className = "link-requires-internet";
      span.title = note;
      span.innerHTML = symbol;
      const label = document.createElement("span");
      label.className = "sr-only";
      label.textContent = ` (${note})`;
      span.appendChild(label);
      anchor.appendChild(span);
    } else {
      // An icon without text: say it in the tooltip and to screen readers.
      const label = anchor.getAttribute("aria-label") || anchor.getAttribute("title") || "";
      anchor.setAttribute("title", `${label} (${note})`.trim());
      anchor.setAttribute("aria-label", `${label} (${note})`.trim());
    }
  });
})();
