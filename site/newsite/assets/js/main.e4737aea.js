// Octoseo — script principale (nessuna dipendenza)
(function () {
  var doc = document.documentElement;
  var header = document.querySelector('.site-header');

  // Header pieno dopo lo scroll (solo sulle pagine con hero a tutto schermo)
  if (header && !header.classList.contains('light')) {
    var onScroll = function () { header.classList.toggle('solid', window.scrollY > 40); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Menu mobile
  var toggle = document.querySelector('.menu-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = doc.classList.toggle('nav-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () { doc.classList.remove('nav-open'); toggle.setAttribute('aria-expanded', 'false'); });
    });
  }

  // Sottomenu (click per tastiera e mobile)
  document.querySelectorAll('.has-sub > button').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var li = btn.parentElement;
      var open = li.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.has-sub.open').forEach(function (li) {
      if (!li.contains(e.target) && window.innerWidth > 860) { li.classList.remove('open'); }
    });
  });

  // Animazioni d'ingresso
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Anno nel footer
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Modulo contatti: apre il client email con i dati compilati
  document.querySelectorAll('form[data-mailto]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var f = new FormData(form);
      var lines = [];
      var labels = { nome: 'Nome', cognome: 'Cognome', email: 'Email', telefono: 'Telefono', azienda: 'Azienda', sito: 'Sito web', servizio: 'Servizio di interesse', messaggio: 'Messaggio' };
      Object.keys(labels).forEach(function (k) {
        var v = (f.get(k) || '').toString().trim();
        if (v) lines.push(labels[k] + ': ' + v);
      });
      var subject = 'Richiesta dal sito - ' + ((f.get('servizio') || 'Informazioni').toString());
      var href = 'mailto:' + form.getAttribute('data-mailto') + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = href;
      var note = form.querySelector('.form-note');
      if (note) note.textContent = 'Si sta aprendo il tuo programma di posta: invia il messaggio per completare la richiesta.';
    });
  });
})();
