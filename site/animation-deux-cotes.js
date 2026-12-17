(function () {
  const section = document.getElementById('deux-cotes');
  if (!section) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  if (reduced.matches || !('IntersectionObserver' in window)) return;
  const panels = Array.from(section.querySelectorAll('.table-panel'));
  function finish() {
    panels.forEach(panel => {
      panel.classList.remove('motion-ready');
      panel.classList.add('is-revealed');
      panel.querySelectorAll('[data-count]').forEach(node => {
        node.textContent = node.dataset.count + ' %';
      });
    });
  }
  panels.forEach(panel => panel.classList.add('motion-ready'));
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      observer.unobserve(entry.target);
      if (reduced.matches) { finish(); return; }
      entry.target.classList.add('is-revealed');
    });
  }, { threshold: 0.25 });
  panels.forEach(panel => observer.observe(panel));
  const relayObserver = new IntersectionObserver(entries => {
    if (entries[0].isIntersecting) {
      section.classList.add('relay-active');
      relayObserver.disconnect();
    }
  }, { threshold: 0.15 });
  relayObserver.observe(section);
  reduced.addEventListener('change', () => {
    if (reduced.matches) {
      observer.disconnect();
      relayObserver.disconnect();
      section.classList.remove('relay-active');
      finish();
    }
  });
})();
