/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./templates/**/*.html", "./content/**/*.md", "./static/js/**/*.js"],
  safelist: [
    "practice-card",
    "practice-card__media",
    "practice-card__body",
    "practice-card__footer",
    "practice-card__badge",
    "mobius-info-card",
    "mobius-info-card__content",
    "mobius-info-card__footer",
    "mobius-section",
    "mobius-section__summary",
    "mobius-section__chevron",
    "mobius-section__content",
    "site-header",
    "site-header__inner",
    "site-header__nav",
    "site-header__link",
    "site-header__menu-btn",
    "site-header__mobile",
    "site-header__mobile-link",
    {
      pattern: /^practice-card__(media|badge)--(foundation|discovery|options|delivery)$/,
    },
    {
      pattern: /^grid-cols-[1-5]$/,
      variants: ["sm", "md", "lg", "xl", "2xl"],
    },
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: "#272c8c",
          dark: "#00075e",
          light: "#5d55bd",
        },
        secondary: {
          DEFAULT: "#6535cc",
          dark: "#29009a",
          light: "#9b63ff",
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
        "hero-gradient-grey":
          "linear-gradient(135deg, #bdbdbd 0%, #eeeeee 100%)",
      },
      zIndex: {
        drawer: "1200",
      },
    },
  },
  plugins: [],
};
