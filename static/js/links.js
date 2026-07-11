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
