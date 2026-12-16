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

  // Checklist interattive: conta i punti spuntati e mostra un giudizio
  document.querySelectorAll('[data-checklist]').forEach(function (list) {
    var sec = list.closest('section');
    var boxes = list.querySelectorAll('input[type="checkbox"]');
    var results = JSON.parse(list.getAttribute('data-results') || '[]');
    var out = sec.querySelector('[data-score]'), verdict = sec.querySelector('[data-verdict]'), bar = sec.querySelector('[data-bar]');
    function update() {
      var n = 0; boxes.forEach(function (b) { if (b.checked) n++; });
      out.textContent = n;
      bar.style.width = (n / boxes.length * 100) + '%';
      var msg = verdict.getAttribute('data-default') || verdict.textContent;
      verdict.setAttribute('data-default', msg);
      if (n > 0) results.forEach(function (r) { if (n >= r[0]) msg = r[1]; });
      verdict.textContent = msg;
    }
    boxes.forEach(function (b) { b.addEventListener('change', update); });
  });

  // Anno nel footer
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // Modulo contatti: invio a contatti.php senza ricaricare la pagina
  document.querySelectorAll('form[data-ajax]').forEach(function (form) {
    var t = form.querySelector('input[name="t"]');
    if (t) t.value = Date.now();
    var note = form.querySelector('.form-note');
    var btn = form.querySelector('button[type="submit"]');
    var q = location.search;
    if (note && q.indexOf('inviato=1') > -1) note.textContent = 'Grazie! Abbiamo ricevuto la tua richiesta.';
    if (note && q.indexOf('errore=1') > -1) note.textContent = 'Invio non riuscito: riprova o scrivi a info@octoseo.it.';
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      if (!window.fetch) { form.submit(); return; }
      btn.disabled = true;
      note.textContent = 'Invio in corso…';
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { 'X-Requested-With': 'fetch' } })
        .then(function (r) { return r.json(); })
        .then(function (res) {
          note.textContent = res.message;
          if (res.ok) { form.reset(); if (t) t.value = Date.now(); }
        })
        .catch(function () { note.textContent = 'Invio non riuscito: riprova o scrivi a info@octoseo.it.'; })
        .then(function () { btn.disabled = false; });
    });
  });
})();
