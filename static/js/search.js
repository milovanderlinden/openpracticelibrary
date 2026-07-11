function normalize(text) {
  return text.toLowerCase().trim();
}

function mobiusLabel(tag) {
  const labels = window.OPL_SEARCH?.mobiusLabels || {};
  return labels[tag] || tag;
}

function tagPath(tag) {
  return `/tags/${tag}/`;
}

function tagLabel(tag) {
  return tag.replace(/-/g, " ");
}

function isMobiusTag(tag) {
  const mobiusTags = window.OPL_SEARCH?.mobiusTags || [
    "foundation",
    "discovery",
    "options",
    "delivery",
  ];
  return mobiusTags.includes(tag);
}

const MOBIUS_ICON_PATHS = {
  foundation:
    "M14 6l-3.75 5 2.85 3.8-1.6 1.2C9.81 13.75 7 10 7 10l-6 8h22L14 6z",
  discovery:
    "M12 10.9c-.61 0-1.1.49-1.1 1.1s.49 1.1 1.1 1.1c.61 0 1.1-.49 1.1-1.1s-.49-1.1-1.1-1.1zM12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm2.19 12.19L6 18l3.81-8.19L18 6l-3.81 8.19z",
  options:
    "M12 4V1L8 5l4 4V6c3.31 0 6 2.69 6 6 0 1.01-.25 1.97-.7 2.8l1.46 1.46C19.54 15.03 20 13.57 20 12c0-4.42-3.58-8-8-8zm0 14c-3.31 0-6-2.69-6-6 0-1.01.25-1.97.7-2.8L5.24 7.74C4.46 8.97 4 10.43 4 12c0 4.42 3.58 8 8 8v3l4-4-4-4v3z",
  delivery:
    "M9.78 18.65l.28-4.23 7.68-6.92c.34-.31-.07-.48-.52-.19L7.74 13.3 3.64 12c-.88-.25-.89-.86.2-1.3l15.97-6.16c.73-.33 1.43.18 1.15 1.3l-2.72 12.81c-.19.91-.74 1.13-1.5.71L12.6 16.3l-1.99 1.93c-.23.23-.42.42-.83.42z",
};

function mobiusIconSvg(tag, className = "h-4 w-4 shrink-0") {
  const path = MOBIUS_ICON_PATHS[tag];
  if (!path) return "";
  return `<svg class="${className}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${path}"/></svg>`;
}

function cardMetaHtml(practice) {
  const items = [];
  if (practice.people) items.push(`<span>${practice.people} people</span>`);
  if (practice.time) items.push(`<span>${practice.time}</span>`);
  if (practice.difficulty) {
    items.push(`<span class="capitalize">${practice.difficulty}</span>`);
  }
  if (!items.length) return "";
  return `<p class="mt-2 text-xs text-neutral-500">${items.join(" · ")}</p>`;
}

function cardHtml(practice) {
  const tag = (practice.mobiusTag || "foundation").toLowerCase();
  const label = mobiusLabel(tag);
  const regularTags = (practice.tags || []).filter(Boolean);
  const tagLinks = regularTags
    .map(
      (regularTag) =>
        `<a href="${tagPath(regularTag)}" class="practice-card__tag">${tagLabel(regularTag)}</a>`
    )
    .join("");

  return `
    <article class="practice-card" data-testid="practicecard" data-mobius-tag="${tag}">
      <a href="${practice.path}" class="block no-underline" data-testid="${practice.slug}">
        <div class="practice-card__media practice-card__media--${tag}">
          <img src="${practice.icon || "/images/opl-logo.png"}" alt="${practice.title}" class="h-48 w-full object-cover">
          <div class="practice-card__media-icon practice-card__media-icon--${tag}" aria-hidden="true">
            ${mobiusIconSvg(tag, "h-5 w-5")}
          </div>
        </div>
        <div class="practice-card__body">
          <h3 class="text-lg font-semibold text-neutral-900" data-testid="practicetitle">${practice.title}</h3>
          <p class="mt-1 flex-1 text-sm text-neutral-600">${practice.subtitle || ""}</p>
          ${cardMetaHtml(practice)}
        </div>
      </a>
      <footer class="practice-card__footer">
        <div class="flex flex-wrap items-center gap-2">
          <a href="${tagPath(tag)}" class="practice-card__badge practice-card__badge--${tag}">${label}</a>
          ${tagLinks}
        </div>
      </footer>
    </article>`;
}

async function initSearch() {
  const grid = document.getElementById("practice-grid");
  const inputs = Array.from(document.querySelectorAll("[data-practice-search]"));
  if (!grid || !inputs.length || !window.OPL_SEARCH) return;

  const response = await fetch(window.OPL_SEARCH.indexUrl);
  const data = await response.json();
  let practices = data.practices;

  const tag = window.OPL_SEARCH.tag;
  if (tag && tag !== "all") {
    if (isMobiusTag(tag)) {
      practices = practices.filter((p) => (p.mobiusTag || "").toLowerCase() === tag);
    } else {
      practices = practices.filter((p) =>
        (p.tags || []).some((regularTag) => regularTag.toLowerCase() === tag)
      );
    }
  }

  practices.sort((a, b) => a.title.localeCompare(b.title));

  function render(list) {
    grid.innerHTML = list.map(cardHtml).join("");
  }

  function handleInput(event) {
    const query = normalize(event.target.value);
    inputs.forEach((input) => {
      if (input !== event.target) input.value = event.target.value;
    });
    if (!query) {
      render(practices);
      return;
    }
    render(practices.filter((p) => normalize(p.title).includes(query)));
  }

  render(practices);

  inputs.forEach((input) => input.addEventListener("input", handleInput));
}

document.addEventListener("DOMContentLoaded", initSearch);
