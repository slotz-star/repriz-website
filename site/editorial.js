(() => {
  'use strict';
  const contents = document.querySelector('.article-toc details');
  if (contents) {
    const narrow = matchMedia('(max-width: 1000px)');
    const adaptContents = () => { contents.open = !narrow.matches; };
    adaptContents();
    narrow.addEventListener('change', adaptContents);
  }
  const search = document.getElementById('article-search');
  if (!search) return;
  const cards = [...document.querySelectorAll('#article-list .editorial-card')];
  const filters = [...document.querySelectorAll('[data-filter]')];
  const status = document.getElementById('article-count');
  const empty = document.getElementById('article-empty');
  const reset = document.getElementById('article-reset');
  let category = 'all';
  const normal = text => text.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  function apply() {
    const words = normal(search.value.trim()).split(/\s+/).filter(Boolean);
    let count = 0;
    cards.forEach(card => {
      const visible = (category === 'all' || card.dataset.category === category) && words.every(w => normal(card.dataset.search).includes(w));
      card.hidden = !visible;
      if (visible) { count += 1; card.classList.remove('pending'); }
    });
    status.textContent = `${count} article${count > 1 ? 's' : ''}`;
    empty.hidden = count !== 0;
    reset.hidden = !search.value && category === 'all';
  }
  search.addEventListener('input', apply);
  filters.forEach(button => button.addEventListener('click', () => {
    category = button.dataset.filter;
    filters.forEach(other => other.setAttribute('aria-pressed', String(other === button)));
    apply();
  }));
  reset.addEventListener('click', () => {
    search.value = ''; category = 'all';
    filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === 'all')));
    apply(); search.focus();
  });
})();
