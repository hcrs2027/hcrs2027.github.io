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

  // Days left until the submission deadline (Jan 4, 2027 AoE = Jan 5, 12:00 UTC)
  var left = Math.ceil((Date.UTC(2027, 0, 5, 12) - Date.now()) / 864e5);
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
