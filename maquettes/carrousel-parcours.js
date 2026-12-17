(function () {
  const track = document.getElementById('case-track');
  const section = track.closest('section');
  const previous = document.getElementById('case-prev');
  const next = document.getElementById('case-next');
  const toggle = document.getElementById('case-toggle');
  const status = document.getElementById('case-status');
  const cards = Array.from(track.children);
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const speed = 20; // Pixels par seconde : défilement continu et lent.
  let direction = 1;
  let hovering = false;
  let focused = false;
  let visible = false;
  let manuallyPaused = false;
  let interacting = false;
  let interactionTimer;
  let frame = null;
  let lastTime = null;
  let position = track.scrollLeft;

  function update() {
    const end = Math.max(0, track.scrollWidth - track.clientWidth);
    previous.disabled = track.scrollLeft < 2;
    next.disabled = track.scrollLeft >= end - 2;
    const box = track.getBoundingClientRect();
    const shown = cards.map((card, index) => ({ index: index + 1, box: card.getBoundingClientRect() }))
      .filter(card => card.box.left < box.right - 15 && card.box.right > box.left + 15);
    const text = shown.length ? 'Parcours ' + shown[0].index +
      (shown.length > 1 ? ' à ' + shown[shown.length - 1].index : '') + ' sur ' + cards.length : '';
    if (status.textContent !== text) status.textContent = text;
  }

  function canRun() {
    return visible && !document.hidden && !reducedMotion.matches &&
      !manuallyPaused && !hovering && !focused && !interacting && track.scrollWidth > track.clientWidth;
  }

  function tick(time) {
    frame = null;
    if (!canRun()) { lastTime = null; return; }
    if (lastTime !== null) {
      const end = Math.max(0, track.scrollWidth - track.clientWidth);
      position += direction * speed * Math.min(time - lastTime, 64) / 1000;
      if (position >= end) { position = end; direction = -1; }
      if (position <= 0) { position = 0; direction = 1; }
      track.scrollLeft = position;
    }
    lastTime = time;
    frame = requestAnimationFrame(tick);
  }

  function sync() {
    toggle.textContent = manuallyPaused ? 'Reprendre' : 'Pause';
    toggle.setAttribute('aria-label', manuallyPaused ? 'Reprendre le défilement automatique' : 'Mettre en pause le défilement automatique');
    toggle.disabled = reducedMotion.matches;
    if (canRun()) {
      if (frame === null) {
        position = track.scrollLeft;
        lastTime = null;
        frame = requestAnimationFrame(tick);
      }
    } else {
      if (frame !== null) cancelAnimationFrame(frame);
      frame = null;
      lastTime = null;
    }
  }

  function interaction() {
    interacting = true;
    clearTimeout(interactionTimer);
    sync();
    interactionTimer = setTimeout(() => { interacting = false; sync(); }, 3500);
  }

  function move(amount) {
    interaction();
    const gap = parseFloat(getComputedStyle(track).gap) || 24;
    track.scrollBy({
      left: amount * (cards[0].getBoundingClientRect().width + gap),
      behavior: reducedMotion.matches ? 'instant' : 'smooth'
    });
  }

  previous.addEventListener('click', () => move(-1));
  next.addEventListener('click', () => move(1));
  toggle.addEventListener('click', () => { manuallyPaused = !manuallyPaused; sync(); });
  section.addEventListener('mouseenter', () => { hovering = true; sync(); });
  section.addEventListener('mouseleave', () => { hovering = false; sync(); });
  section.addEventListener('focusin', () => { focused = true; sync(); });
  section.addEventListener('focusout', event => {
    focused = section.contains(event.relatedTarget);
    sync();
  });
  track.addEventListener('pointerdown', interaction);
  track.addEventListener('pointerup', interaction);
  track.addEventListener('pointercancel', interaction);
  track.addEventListener('wheel', interaction, { passive: true });
  track.addEventListener('keydown', event => {
    if (event.target === track && (event.key === 'ArrowRight' || event.key === 'ArrowLeft')) {
      event.preventDefault();
      move(event.key === 'ArrowRight' ? 1 : -1);
    }
  });
  track.addEventListener('scroll', update, { passive: true });
  document.addEventListener('visibilitychange', sync);
  window.addEventListener('resize', () => { update(); sync(); });
  reducedMotion.addEventListener('change', sync);
  const observer = new IntersectionObserver(entries => {
    visible = entries[0].isIntersecting;
    sync();
  }, { threshold: 0.05 });
  observer.observe(track);
  update();
  sync();
})();
