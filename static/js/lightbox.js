// Click an image in an article to see it large (not the header image of a practice). Arrow keys, or a swipe
// on a touch screen, go to the previous and next image. Escape, the close button or a click beside the image
// closes it; a tap on the image itself does not, so readers can pinch to zoom and look closer.
(function () {
  const script = document.currentScript;
  const labels = {
    close: script?.dataset.close || "Close",
    previous: script?.dataset.previous || "Previous image",
    next: script?.dataset.next || "Next image",
    open: script?.dataset.open || "Show larger",
  };
  // Images, and links in an article that point to an image (such as "see the whole canvas").
  const isImageLink = (a) => /\.(webp|png|jpe?g|gif|svg|avif)$/i.test(new URL(a.href, location.href).pathname);
  const images = Array.from(
    document.querySelectorAll(".prose-opl img, .prose-opl a[href]"),
  ).filter((el) =>
    el.tagName === "A" ? isImageLink(el) : !el.closest("a, .practice-element, .practice-stage"),
  );
  if (!images.length) return;
  const sourceOf = (el) => (el.tagName === "A" ? el.href : el.currentSrc || el.src);
  const textOf = (el) => (el.tagName === "A" ? el.title || el.textContent.trim() : el.alt);

  const dialog = document.createElement("dialog");
  dialog.className = "lightbox";
  dialog.innerHTML = `
    <figure class="lightbox__figure">
      <img class="lightbox__image" alt="">
      <figcaption class="lightbox__caption"></figcaption>
    </figure>
    <button type="button" class="lightbox__button lightbox__close" aria-label="${labels.close}">×</button>
    <button type="button" class="lightbox__button lightbox__prev" aria-label="${labels.previous}">‹</button>
    <button type="button" class="lightbox__button lightbox__next" aria-label="${labels.next}">›</button>`;
  document.body.appendChild(dialog);
  const big = dialog.querySelector(".lightbox__image");
  const caption = dialog.querySelector(".lightbox__caption");
  const prev = dialog.querySelector(".lightbox__prev");
  const next = dialog.querySelector(".lightbox__next");
  let current = 0;

  function show(index) {
    current = (index + images.length) % images.length;
    const item = images[current];
    big.src = sourceOf(item);
    big.alt = textOf(item);
    caption.textContent = big.alt;
    caption.hidden = !big.alt;
    // Fill the screen, but enlarge small images (such as clips) at most three times.
    const scale = () => {
      const width = big.naturalWidth;
      const height = big.naturalHeight;
      big.style.width = width && height
        ? `min(94vw, ${width * 3}px, calc(82vh * ${(width / height).toFixed(4)}))`
        : "";
    };
    if (big.complete) scale();
    else big.addEventListener("load", scale, { once: true });
  }

  function open(index) {
    show(index);
    prev.hidden = next.hidden = images.length < 2;
    dialog.showModal();
  }

  images.forEach((img, index) => {
    if (img.tagName === "A") {
      // A link already works with the keyboard; only catch the click.
      img.addEventListener("click", (event) => {
        if (event.ctrlKey || event.metaKey || event.shiftKey) return;
        event.preventDefault();
        open(index);
      });
      return;
    }
    img.classList.add("lightbox-trigger");
    img.tabIndex = 0;
    img.setAttribute("role", "button");
    img.setAttribute("aria-label", `${labels.open}: ${img.alt}`);
    img.addEventListener("click", () => open(index));
    img.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        open(index);
      }
    });
  });

  prev.addEventListener("click", (event) => { event.stopPropagation(); show(current - 1); });
  next.addEventListener("click", (event) => { event.stopPropagation(); show(current + 1); });
  dialog.addEventListener("click", (event) => {
    if (!event.target.closest(".lightbox__image, .lightbox__caption, .lightbox__prev, .lightbox__next")) dialog.close();
  });

  // Swipe left or right with one finger. Not while the page is zoomed in, when a swipe pans the image,
  // and not during a pinch.
  let touchStart = null;
  const zoomed = () => (window.visualViewport ? window.visualViewport.scale > 1.05 : false);
  dialog.addEventListener("touchstart", (event) => {
    touchStart = event.touches.length === 1 && !zoomed()
      ? { x: event.touches[0].clientX, y: event.touches[0].clientY }
      : null;
  }, { passive: true });
  dialog.addEventListener("touchmove", (event) => {
    if (event.touches.length > 1) touchStart = null;
  }, { passive: true });
  dialog.addEventListener("touchend", (event) => {
    if (!touchStart || images.length < 2 || zoomed()) return;
    const dx = event.changedTouches[0].clientX - touchStart.x;
    const dy = event.changedTouches[0].clientY - touchStart.y;
    touchStart = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) show(current + (dx < 0 ? 1 : -1));
  });
  dialog.addEventListener("keydown", (event) => {
    if (event.key === "ArrowLeft") show(current - 1);
    if (event.key === "ArrowRight") show(current + 1);
  });
  dialog.addEventListener("close", () => images[current].focus());
})();
