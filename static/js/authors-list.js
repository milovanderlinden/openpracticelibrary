// Search and filter for the authors list (templates/partials/authors-by-contribution.html).
// Without JavaScript the full list is shown, in alphabetical order.
(function () {
  document.querySelectorAll('[data-authors-list]').forEach(function (list) {
    var controls = list.querySelector('[data-authors-controls]');
    var search = list.querySelector('[data-authors-search]');
    var grid = list.querySelector('[data-authors-grid]');
    var status = list.querySelector('[data-authors-status]');
    var empty = list.querySelector('[data-authors-empty]');
    var filters = list.querySelectorAll('[data-authors-filter]');
    var items = Array.prototype.slice.call(grid.children);
    var template = list.dataset.countTemplate || '{shown} / {total}';
    var filter = 'all';

    function normalise(text) {
      return text.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().trim();
    }
    items.forEach(function (item) { item.dataset.search = normalise(item.dataset.name); });

    function update() {
      var query = normalise(search.value);
      var shown = 0;
      items.forEach(function (item) {
        var match = (!query || item.dataset.search.indexOf(query) !== -1) &&
          (filter === 'all' || item.dataset[filter] !== '0');
        item.hidden = !match;
        if (match) shown += 1;
      });
      status.textContent = template.replace('{shown}', shown).replace('{total}', items.length);
      empty.hidden = shown > 0;
    }

    search.addEventListener('input', update);
    filters.forEach(function (button) {
      button.addEventListener('click', function () {
        filter = button.dataset.authorsFilter;
        filters.forEach(function (other) { other.setAttribute('aria-pressed', String(other === button)); });
        update();
      });
    });

    controls.hidden = false;
    update();
  });
})();
