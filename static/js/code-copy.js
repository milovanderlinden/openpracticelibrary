// A copy button on each code block in an article: a click copies the code, without the line breaks
// that the highlighter adds around lines, and the button says so for a moment.
(function () {
  const script = document.currentScript;
  const labels = {
    copy: script?.dataset.copy || "Copy",
    copied: script?.dataset.copied || "Copied",
  };
  if (!navigator.clipboard) return;
  document.querySelectorAll(".prose-opl pre").forEach((pre) => {
    const code = pre.querySelector("code") || pre;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "code-copy";
    button.textContent = labels.copy;
    let timer;
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(code.innerText.replace(/\n$/, ""));
        button.textContent = labels.copied;
        clearTimeout(timer);
        timer = setTimeout(() => (button.textContent = labels.copy), 2000);
      } catch (e) {
        // The clipboard was refused: leave the button as it is.
      }
    });
    const wrap = document.createElement("div");
    wrap.className = "code-block";
    pre.replaceWith(wrap);
    wrap.append(pre, button);
  });
})();
