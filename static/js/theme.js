(function () {
  const STORAGE_KEY = "opl-theme";

  function getStoredTheme() {
    return localStorage.getItem(STORAGE_KEY);
  }

  function getSystemTheme() {
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  function getTheme() {
    return getStoredTheme() || getSystemTheme();
  }

  function applyTheme(theme) {
    document.documentElement.classList.toggle("dark", theme === "dark");
    document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
      const useDark = button.dataset.labelDark || "Switch to dark theme";
      const useLight = button.dataset.labelLight || "Switch to light theme";
      const isDark = theme === "dark";
      button.setAttribute("aria-label", isDark ? useLight : useDark);
      button.setAttribute("aria-pressed", String(isDark));
      button.querySelector("[data-theme-icon-dark]")?.classList.toggle("hidden", isDark);
      button.querySelector("[data-theme-icon-light]")?.classList.toggle("hidden", !isDark);
    });
  }

  function setTheme(theme) {
    localStorage.setItem(STORAGE_KEY, theme);
    applyTheme(theme);
  }

  function toggleTheme() {
    setTheme(getTheme() === "dark" ? "light" : "dark");
  }

  window.OPL_THEME = { getTheme, setTheme, toggleTheme };

  document.addEventListener("DOMContentLoaded", () => {
    applyTheme(getTheme());
    document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
      button.addEventListener("click", toggleTheme);
    });
  });
})();
