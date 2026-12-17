(() => {
  'use strict';
  const menu = document.querySelector('.menu-button');
  const nav = document.getElementById('navigation');
  function closeMenu() { nav.classList.remove('is-open'); menu.setAttribute('aria-expanded', 'false'); }
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') !== 'true';
    menu.setAttribute('aria-expanded', String(open)); nav.classList.toggle('is-open', open);
  });
  nav.addEventListener('click', e => { if (e.target.closest('a')) closeMenu(); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && nav.classList.contains('is-open')) { closeMenu(); menu.focus(); }
  });
  document.addEventListener('click', e => { if (!e.target.closest('.site-header')) closeMenu(); });
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const video = document.getElementById('hero-film');
  if (video) {
    const control = document.querySelector('.video-control');
    const poster = document.querySelector('.video-poster');
    let requestedPlayback = null;
    function syncControl() { control.textContent = video.paused ? 'Lire la vidéo de fond' : 'Mettre la vidéo en pause'; }
    function apply() {
      const manualPlayback = reduced.matches && requestedPlayback === true;
      const visible = !reduced.matches || manualPlayback;
      const shouldPlay = requestedPlayback ?? !reduced.matches;
      video.classList.toggle('manual-playback', manualPlayback);
      video.hidden = !visible; poster.hidden = visible;
      if (!visible || !shouldPlay || document.hidden) { video.pause(); syncControl(); }
      else { video.muted = true; video.play().then(syncControl).catch(syncControl); }
    }
    control.addEventListener('click', () => { requestedPlayback = video.paused; apply(); });
    video.addEventListener('play', syncControl);
    video.addEventListener('pause', syncControl);
    video.addEventListener('error', () => { poster.hidden = false; video.hidden = true; control.hidden = true; });
    document.addEventListener('visibilitychange', apply);
    reduced.addEventListener('change', () => { if (reduced.matches) requestedPlayback = null; apply(); });
    apply();
  }
  const modal = document.getElementById('media-dialog');
  const container = modal.querySelector('.dialog-body');
  const title = document.getElementById('dialog-title');
  const fallback = document.getElementById('dialog-fallback');
  let opener;
  function openDialog(trigger, url, label, isVideo) {
    opener = trigger; title.textContent = label; fallback.href = url;
    container.replaceChildren(); container.classList.toggle('video', isVideo);
    const iframe = document.createElement('iframe'); iframe.src = url; iframe.title = label;
    if (isVideo) { iframe.allow = 'autoplay; fullscreen; picture-in-picture'; iframe.allowFullscreen = true; }
    container.appendChild(iframe); modal.showModal(); document.body.style.overflow = 'hidden';
  }
  function closeDialog() { modal.close(); }
  modal.querySelector('.dialog-close').addEventListener('click', closeDialog);
  modal.addEventListener('click', e => { if (e.target === modal) { const r = modal.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) closeDialog(); } });
  modal.addEventListener('close', () => { container.replaceChildren(); document.body.style.overflow = ''; if (opener) opener.focus(); });
  document.querySelectorAll('[data-contact]').forEach(a => a.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault(); openDialog(a, a.href, a.dataset.contact, false);
  }));
  document.querySelectorAll('[data-video]').forEach(button => button.addEventListener('click', () => openDialog(button, button.dataset.video, button.dataset.title, true)));
  const tabs = Array.from(document.querySelectorAll('.stage-tab'));
  function activate(i, focus) {
    tabs.forEach((tab, j) => { tab.setAttribute('aria-selected', String(j === i)); tab.tabIndex = j === i ? 0 : -1; document.getElementById(tab.getAttribute('aria-controls')).hidden = j !== i; });
    if (focus) tabs[i].focus();
  }
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => activate(i, false));
    tab.addEventListener('keydown', e => {
      let j;
      if (e.key === 'ArrowRight') j = (i + 1) % tabs.length;
      else if (e.key === 'ArrowLeft') j = (i + tabs.length - 1) % tabs.length;
      else if (e.key === 'Home') j = 0;
      else if (e.key === 'End') j = tabs.length - 1;
      else return;
      e.preventDefault(); activate(j, true);
    });
  });
  const counts = [...document.querySelectorAll('[data-stat-count]')];
  const countFrames = new Map();
  function finishCounts() {
    countFrames.forEach(id => cancelAnimationFrame(id)); countFrames.clear();
    counts.forEach(el => { el.querySelector('span').textContent = `${el.dataset.statCount} %`; });
  }
  if (!reduced.matches && 'IntersectionObserver' in window) {
    const counters = new IntersectionObserver(entries => entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const el = entry.target, target = Number(el.dataset.statCount), span = el.querySelector('span');
      counters.unobserve(el); let start;
      function frame(now) {
        if (reduced.matches) { finishCounts(); return; }
        start ??= now;
        const progress = Math.min(1, (now - start) / 650);
        span.textContent = `${Math.round(target * (1 - Math.pow(1 - progress, 3)))} %`;
        if (progress < 1) countFrames.set(el, requestAnimationFrame(frame));
        else countFrames.delete(el);
      }
      countFrames.set(el, requestAnimationFrame(frame));
    }), { threshold: 0.6 });
    counts.forEach(el => counters.observe(el));
    reduced.addEventListener('change', () => { if (reduced.matches) { counters.disconnect(); finishCounts(); } });
  }
  if (!reduced.matches && 'IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.remove('pending'); observer.unobserve(entry.target); }
    }), { threshold: 0.04 });
    document.documentElement.classList.add('js-motion');
    document.querySelectorAll('.reveal').forEach(section => { section.classList.add('pending'); observer.observe(section); });
    const cards = document.querySelectorAll('.bio,.team-grid article,.journey-card,.editorial-card,.support-card,.structure-card');
    cards.forEach((card, i) => { card.classList.add('motion-item', 'pending'); card.style.setProperty('--arrival-delay', `${i % 3 * 65}ms`); observer.observe(card); });
    document.addEventListener('focusin', e => {
      for (let el = e.target; el; el = el.parentElement) {
        if (el.classList?.contains('pending')) { el.classList.remove('pending'); observer.unobserve(el); }
      }
    });
    reduced.addEventListener('change', () => {
      if (!reduced.matches) return;
      observer.disconnect();
      document.querySelectorAll('.pending').forEach(el => el.classList.remove('pending'));
    });
  }
})();
