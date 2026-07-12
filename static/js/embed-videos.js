(function () {
  function youtubeEmbedSrc(href) {
    try {
      const url = new URL(href, window.location.origin);
      if (url.hostname.includes("youtu.be")) {
        const id = url.pathname.replace(/^\//, "").split("/")[0];
        return id ? `https://www.youtube.com/embed/${id}` : null;
      }
      if (url.hostname.includes("youtube.com")) {
        if (url.pathname.includes("/embed/")) {
          return href;
        }
        const id = url.searchParams.get("v");
        if (id) {
          return `https://www.youtube.com/embed/${id}`;
        }
        const pathMatch = url.pathname.match(/^\/([A-Za-z0-9_-]{11})$/);
        if (pathMatch) {
          return `https://www.youtube.com/embed/${pathMatch[1]}`;
        }
      }
    } catch {
      return null;
    }
    return null;
  }

  function hasMeaningfulContentAfter(node) {
    while (node) {
      if (node.nodeType === Node.TEXT_NODE && node.textContent.trim()) {
        return true;
      }
      if (node.nodeType === Node.ELEMENT_NODE) {
        return true;
      }
      node = node.nextSibling;
    }
    return false;
  }

  function createEmbed(src, title) {
    const wrap = document.createElement("div");
    wrap.className = "media-embed aspect-video my-4 overflow-hidden rounded-lg shadow";
    const iframe = document.createElement("iframe");
    iframe.className = "h-full w-full border-0";
    iframe.src = src;
    iframe.title = title || "YouTube video";
    iframe.loading = "lazy";
    iframe.referrerPolicy = "strict-origin-when-cross-origin";
    iframe.allow =
      "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
    iframe.allowFullscreen = true;
    wrap.appendChild(iframe);
    return wrap;
  }

  document.querySelectorAll(".prose-opl a[href]").forEach((anchor) => {
    const src = youtubeEmbedSrc(anchor.href);
    if (!src || hasMeaningfulContentAfter(anchor)) {
      return;
    }

    const embed = createEmbed(src, anchor.textContent.trim() || "YouTube video");
    anchor.replaceWith(embed);
  });
})();
