// Mobile navigation
(function () {
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.getElementById('site-nav');
  if (!toggle || !nav) return;
  toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
})();

// Forms: submit to Netlify Forms without leaving the page, then go to the thank-you page.
(function () {
  document.querySelectorAll('form[data-ajax]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = form.querySelector('[type="submit"]');
      var status = form.querySelector('.form-status');
      if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = 'Sending…'; }
      fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams(new FormData(form)).toString()
      }).then(function (res) {
        if (!res.ok) throw new Error(res.status);
        if (form.hasAttribute('data-estimate')) return showEstimate(form);
        window.location.href = form.getAttribute('action') || '/thank-you';
      }).catch(function () {
        if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label; }
        if (status) status.textContent = 'Your message did not send. Check your connection and try again, or call (813) 494-2595.';
      });
    });
  });
})();

// Instant rent estimate shown after an owner submits the analysis form.
function showEstimate(form) {
  var data = new FormData(form);
  var money = function (n) { return '$' + Number(n).toLocaleString('en-US'); };
  var done = function (html) {
    form.innerHTML = '<div class="estimate" role="status" tabindex="-1">' + html +
      '<p class="fine">A local manager will follow up with your full rental analysis and management proposal. Questions now? Call <a href="tel:+18134942595">(813) 494-2595</a>.</p></div>';
    var box = form.querySelector('.estimate'); if (box) box.focus();
  };
  var thanks = '<h2>Thanks, your request is in</h2><p>We\u2019ll review comparable rentals near your property and send your estimate and proposal.</p>';
  var ctrl = typeof AbortController !== 'undefined' ? new AbortController() : null;
  var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 12000);
  fetch('/api/rent-estimate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      address: data.get('property_address'),
      property_type: data.get('property_type'),
      bedrooms: data.get('bedrooms'),
      bathrooms: data.get('bathrooms')
    }),
    signal: ctrl ? ctrl.signal : undefined
  }).then(function (r) { return r.json(); }).then(function (est) {
    clearTimeout(timer);
    if (!est || !est.available) return done(thanks);
    done('<h2>Your instant rent estimate</h2>' +
      '<p class="estimate-num">' + money(est.rent) + '<span>/month</span></p>' +
      '<p>Typical range: <strong>' + money(est.low) + '\u2013' + money(est.high) + '</strong>' +
      (est.comps ? ', based on ' + est.comps + ' comparable rentals nearby.' : '.') + '</p>' +
      '<p class="fine">Automated estimate from RentCast market data, not an appraisal. Condition, upgrades, HOA rules and timing can move the right price; your full analysis accounts for them.</p>');
  }).catch(function () { clearTimeout(timer); done(thanks); });
}
