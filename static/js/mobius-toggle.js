document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector("[data-mobius-toggle]");
  const section = document.getElementById("header-mobius-section");
  const wrapper = document.querySelector(".site-header__mobius");

  if (!toggle || !section) {
    return;
  }

  const sync = () => {
    const isOpen = section.open;
    toggle.setAttribute("aria-expanded", String(isOpen));
    wrapper?.classList.toggle("site-header__mobius--open", isOpen);
  };

  toggle.addEventListener("click", () => {
    section.open = !section.open;
    sync();
  });

  section.addEventListener("toggle", sync);
  sync();
});
