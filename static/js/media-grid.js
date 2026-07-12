(function () {
  function isMediaHeading(heading) {
    return heading.id === "media" || heading.textContent.trim().toLowerCase() === "media";
  }

  function appendMediaNode(grid, node) {
    if (
      node.tagName === "P" &&
      node.children.length === 1 &&
      node.firstElementChild?.tagName === "IMG"
    ) {
      grid.appendChild(node.firstElementChild);
      node.remove();
      return;
    }

    grid.appendChild(node);
  }

  document.querySelectorAll(".prose-opl h2").forEach((heading) => {
    if (!isMediaHeading(heading)) {
      return;
    }

    const grid = document.createElement("div");
    grid.className = "prose-opl__media-grid";
    heading.insertAdjacentElement("afterend", grid);

    let sibling = grid.nextElementSibling;
    while (sibling && sibling.tagName !== "H2") {
      const next = sibling.nextElementSibling;
      appendMediaNode(grid, sibling);
      sibling = next;
    }
  });
})();
