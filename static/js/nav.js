document.addEventListener("DOMContentLoaded", () => {
  document.querySelector("[data-go-back]")?.addEventListener("click", () => history.back());

  const toggleBtn = document.querySelector("[data-mobile-nav-toggle]");
  const mobileNav = document.getElementById("mobile-nav");
  const iconOpen = toggleBtn?.querySelector(".site-header__menu-icon-open");
  const iconClose = toggleBtn?.querySelector(".site-header__menu-icon-close");

  toggleBtn?.addEventListener("click", () => {
    const isOpen = mobileNav?.classList.toggle("hidden") === false;
    toggleBtn.setAttribute("aria-expanded", String(isOpen));
    mobileNav?.setAttribute("aria-hidden", String(!isOpen));
    iconOpen?.classList.toggle("hidden", isOpen);
    iconClose?.classList.toggle("hidden", !isOpen);
  });
});
