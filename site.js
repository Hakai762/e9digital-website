// E9 Digital: shared behaviour for all pages.
(function () {
  var select = document.getElementById('cf-service');
  var subject = document.getElementById('cf-subject');

  // Email subject carries the chosen service, e.g. "New enquiry: AI Workshop – half day".
  function syncSubject() {
    if (select && subject) subject.value = 'New enquiry: ' + select.value;
  }
  if (select) {
    select.addEventListener('change', syncSubject);
    syncSubject();
  }

  // Buttons with data-service pre-select that service in the form.
  document.querySelectorAll('[data-service]').forEach(function (link) {
    link.addEventListener('click', function () {
      if (select) { select.value = link.getAttribute('data-service'); syncSubject(); }
    });
  });

  // Card glow follows the pointer.
  document.querySelectorAll('.service, .option').forEach(function (card) {
    card.addEventListener('pointermove', function (e) {
      var r = card.getBoundingClientRect();
      card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      card.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  // Contact form: send via Web3Forms without leaving the page.
  var form = document.getElementById('contact-form');
  if (!form || !window.fetch) return;
  var button = document.getElementById('cf-submit');
  var status = document.getElementById('cf-status');
  var defaultService = select ? select.value : '';

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    syncSubject();
    var label = button.textContent;
    button.disabled = true;
    button.textContent = 'Sending…';
    status.className = 'form-status';
    status.textContent = '';

    fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
      .then(function (res) { return res.json(); })
      .then(function (data) {
        if (!data.success) throw new Error(data.message || 'Submission failed');
        form.reset();
        if (select) select.value = defaultService;
        syncSubject();
        status.className = 'form-status is-success';
        status.textContent = 'Thank you. Your message has been received and you’ll get a reply within one working day.';
        button.textContent = 'Sent';
      })
      .catch(function () {
        status.className = 'form-status is-error';
        status.textContent = 'Sorry, the message could not be sent. Please try again in a few minutes.';
        button.disabled = false;
        button.textContent = label;
      });
  });
})();
