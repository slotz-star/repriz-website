(() => {
  'use strict';
  const preparation = document.getElementById('contact-preparation');
  if (!preparation) return;
  const situation = document.getElementById('contact-situation');
  const associate = document.getElementById('contact-associe');
  const frame = document.querySelector('.contact-frame');
  const embed = document.getElementById('contact-embed');
  const status = document.getElementById('contact-frame-status');
  const recap = document.getElementById('contact-recap');
  const summary = document.getElementById('contact-choice-summary');
  const confirmation = document.getElementById('contact-change-confirm');
  const direct = document.getElementById('contact-form-link');
  const show = document.getElementById('contact-show');
  const params = new URLSearchParams(location.search);
  if ([...situation.options].some(o => o.value === params.get('situation'))) situation.value = params.get('situation');
  if ([...associate.options].some(o => o.value === params.get('associe'))) associate.value = params.get('associe');
  preparation.hidden = false;
  let timer;
  function update() {
    const project = situation.selectedOptions[0].textContent;
    const person = associate.value ? associate.selectedOptions[0].textContent : '';
    const url = new URL(frame.dataset.src);
    url.searchParams.set('situation', project);
    if (person) url.searchParams.set('associe', person);
    direct.href = url.href;
    summary.textContent = `${project} · ${person || 'REPRIZ m’oriente vers un associé'}`;
    const email = new URL('mailto:contact@repriz.net');
    email.searchParams.set('subject', 'Premier échange avec REPRIZ');
    email.searchParams.set('body', `Bonjour,\n\nMon projet : ${project}.\nInterlocuteur souhaité : ${person || 'sans préférence'}.\n\nMa situation :\n\nMes coordonnées :\n`);
    document.querySelectorAll('.contact-email').forEach(a => { a.href = email.href; });
  }
  situation.addEventListener('change', update);
  associate.addEventListener('change', update);
  show.addEventListener('click', () => {
    update();
    preparation.hidden = true;
    recap.hidden = false;
    embed.hidden = false;
    status.textContent = 'Chargement du formulaire… Le lien ci-dessus reste disponible.';
    frame.setAttribute('aria-busy', 'true');
    frame.onload = () => {
      clearTimeout(timer);
      frame.setAttribute('aria-busy', 'false');
      status.textContent = 'Si le formulaire reste vide, utilisez le lien ci-dessus ou écrivez-nous directement.';
    };
    frame.onerror = () => {
      clearTimeout(timer);
      frame.setAttribute('aria-busy', 'false');
      status.textContent = 'Le formulaire n’a pas pu être chargé. Ouvrez-le dans un nouvel onglet ou écrivez-nous directement.';
    };
    frame.src = direct.href;
    timer = setTimeout(() => {
      frame.setAttribute('aria-busy', 'false');
      status.textContent = 'Le chargement prend plus de temps que prévu. Ouvrez le formulaire dans un nouvel onglet ou écrivez-nous directement.';
    }, 12000);
    status.tabIndex = -1;
    status.focus();
  });
  document.getElementById('contact-change').addEventListener('click', () => {
    confirmation.hidden = false;
    document.getElementById('contact-change-no').focus();
  });
  document.getElementById('contact-change-no').addEventListener('click', () => {
    confirmation.hidden = true;
    document.getElementById('contact-change').focus();
  });
  document.getElementById('contact-change-yes').addEventListener('click', () => {
    clearTimeout(timer);
    frame.onload = null;
    frame.onerror = null;
    frame.removeAttribute('src');
    embed.hidden = true;
    recap.hidden = true;
    confirmation.hidden = true;
    preparation.hidden = false;
    situation.focus();
  });
  update();
})();
