(function () {
  // Mobile menu
  var btn = document.querySelector('.menu');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    function setOpen(open) {
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
    }
    btn.addEventListener('click', function () { setOpen(!nav.classList.contains('open')); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setOpen(false); btn.focus(); }
    });
  }

  // Previous editions: close on outside click or Escape
  var prev = document.querySelector('.prev');
  if (prev) {
    document.addEventListener('click', function (e) { if (prev.open && !prev.contains(e.target)) prev.open = false; });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && prev.open) { prev.open = false; prev.querySelector('summary').focus(); } });
  }

  // Easter egg: the 3rd seal flips and explains the three doors
  var seal = document.querySelector('.seal');
  var note = document.getElementById('seal-note');
  if (seal && note) {
    function setNote(open) {
      seal.setAttribute('aria-expanded', String(open));
      note.classList.toggle('on', open);
      seal.classList.remove('on');
      if (open) { void seal.offsetWidth; seal.classList.add('on'); }
    }
    seal.addEventListener('click', function (e) { e.stopPropagation(); setNote(seal.getAttribute('aria-expanded') !== 'true'); });
    document.addEventListener('click', function (e) { if (note.classList.contains('on') && !note.contains(e.target)) setNote(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && note.classList.contains('on')) { setNote(false); seal.focus(); } });
  }

  // Days left until the submission deadline (Jan 11, 2027 AoE = Jan 12, 12:00 UTC)
  var left = Math.ceil((Date.UTC(2027, 0, 12, 12) - Date.now()) / 864e5);
  document.querySelectorAll('[data-count]').forEach(function (el) {
    if (left > 0) el.textContent = ' · ' + left + (left === 1 ? ' day left' : ' days left');
  });

  // Copy LaTeX option
  document.querySelectorAll('[data-copy]').forEach(function (b) {
    b.addEventListener('click', function () {
      var text = b.getAttribute('data-copy');
      var done = function () { b.textContent = 'Copied'; setTimeout(function () { b.textContent = 'Copy'; }, 1600); };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () {});
    });
  });
})();
