/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: "class",
  content: ["./templates/**/*.html", "./content/**/*.md", "./static/js/**/*.js"],
  safelist: [
    "practice-card",
    "practice-card__media",
    "practice-card__body",
    "practice-card__footer",
    "practice-card__badge",
    "prose-opl__media-grid",
    "mobius-info-card",
    "mobius-info-card__content",
    "mobius-info-card__footer",
    "mobius-section",
    "mobius-section--header",
    "mobius-icon",
    "mobius-icon__top",
    "mobius-icon__segment",
    "mobius-icon__segment--discovery",
    "mobius-icon__segment--options",
    "mobius-icon__segment--delivery",
    "mobius-icon__segment--foundation",
    "mobius-section__summary",
    "mobius-section__chevron",
    "mobius-section__content",
    "mobius-section__layout",
    "mobius-section__info",
    "mobius-section__filters",
    "mobius-loop",
    "mobius-loop__top",
    "mobius-loop__link--inactive",
    "mobius-loop__segment--foundation",
    "mobius-loop__segment--discovery",
    "mobius-loop__segment--options",
    "mobius-loop__segment--delivery",
    "site-header",
    "site-header__inner",
    "site-header__nav",
    "site-header__link",
    "site-header__search-row",
    "site-header__search-field",
    "site-header__mobius",
    "site-header__mobius--open",
    "site-header__mobius-toggle",
    "site-header__mobius-toggle--open",
    "site-header__menu-btn",
    "site-header__theme-btn",
    "site-header__mobile",
    "site-header__mobile-link",
    {
      pattern: /^practice-card__(media|media-icon|badge)--(foundation|discovery|options|delivery)$/,
    },
    {
      pattern: /^grid-cols-[1-5]$/,
      variants: ["sm", "md", "lg", "xl", "2xl"],
    },
  ],
  theme: {
    extend: {
      colors: {
        // House style
        primary: {
          DEFAULT: "#154273",
          dark: "#0e2d4e",
          light: "#4a90c9",
        },
        secondary: {
          DEFAULT: "#007bc7",
          dark: "#005f9b",
          light: "#4da6dc",
        },
        neutral: {
          50: "#f5f7f9",
          100: "#eaeef2",
          200: "#d5dbe3",
          300: "#bcc5d0",
          400: "#8c98a7",
          500: "#667283",
          600: "#5b6777",
          700: "#404b5a",
          800: "#2a3442",
          900: "#1c2430",
          950: "#0f151d",
        },
        mobiusFoundation: {
          DEFAULT: "#a54ccf",
          dark: "#733691",
          light: "#d783f3",
        },
        mobiusDiscover: {
          DEFAULT: "#00a6e7",
          dark: "#0074a1",
          light: "#33b8ec",
        },
        mobiusDecide: {
          DEFAULT: "#ec6624",
          dark: "#a54719",
          light: "#f08451",
        },
        mobiusDeliver: {
          DEFAULT: "#76b82a",
          dark: "#52811d",
          light: "#91c655",
        },
      },
      backgroundImage: {
        "hero-gradient-1":
          "linear-gradient(135deg, #a54ccf 0%, #d783f3 100%)",
        "hero-gradient-2":
          "linear-gradient(135deg, #00a6e7 0%, #33b8ec 100%)",
        "hero-gradient-3":
          "linear-gradient(135deg, #ec6624 0%, #f08451 100%)",
        "hero-gradient-4":
          "linear-gradient(135deg, #76b82a 0%, #91c655 100%)",
        "hero-gradient-brand":
          "linear-gradient(135deg, #154273 0%, #1d5a94 100%)",
        "hero-gradient-grey":
          "linear-gradient(135deg, #404040 0%, #737373 100%)",
      },
      fontFamily: {
        sans: ["ROSans", "system-ui", "sans-serif"],
      },
      zIndex: {
        drawer: "1200",
      },
      // Tailwind's default scale, 2px smaller per step (line heights unchanged).
      fontSize: {
        xs: ["0.625rem", { lineHeight: "1rem" }],
        sm: ["0.75rem", { lineHeight: "1.25rem" }],
        base: ["0.875rem", { lineHeight: "1.5rem" }],
        lg: ["1rem", { lineHeight: "1.75rem" }],
        xl: ["1.125rem", { lineHeight: "1.75rem" }],
        "2xl": ["1.375rem", { lineHeight: "2rem" }],
        "3xl": ["1.75rem", { lineHeight: "2.25rem" }],
        "4xl": ["2.125rem", { lineHeight: "2.5rem" }],
      },
    },
  },
  plugins: [],
};
