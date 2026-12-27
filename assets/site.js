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

// Owner lead form: ask about the home first, then for contact details. Without JavaScript every field shows at once.
(function () {
  document.querySelectorAll('form[data-estimate]').forEach(function (form) {
    var one = form.querySelector('[data-step="1"]'), two = form.querySelector('[data-step="2"]'), send = form.querySelector('[type="submit"]');
    if (!one || !two || !send) return;
    two.parentNode.insertBefore(one, two);
    var next = document.createElement('button'), back = document.createElement('button');
    next.type = back.type = 'button'; next.className = 'btn btn-primary'; next.textContent = 'See my rent estimate';
    back.className = 'step-back'; back.textContent = 'Edit home details';
    one.appendChild(next); two.insertBefore(back, two.firstChild);
    var show = function (n, focus) {
      one.hidden = n !== 1; two.hidden = send.hidden = n !== 2;
      if (focus) (n === 1 ? one : two).querySelector('input').focus();
    };
    var go = function () {
      var bad = [].find.call(one.querySelectorAll('input, select'), function (el) { return !el.checkValidity(); });
      if (bad) bad.reportValidity(); else show(2, true);
    };
    next.addEventListener('click', go);
    back.addEventListener('click', function () { show(1, true); });
    one.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.tagName === 'INPUT') { e.preventDefault(); go(); } });
    show(1);
  });
})();

// Forms: submit to Netlify Forms without leaving the page, then go to the thank-you page.
(function () {
  document.querySelectorAll('form[data-ajax]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = form.querySelector('[type="submit"]');
      var status = form.querySelector('.form-status');
      addSource(form);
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
      '<p class="fine">A local manager will follow up with your full rental analysis and management proposal. Want to talk it through? <a href="/book-a-call">Book a call</a> or call <a href="tel:+18134942595">(813) 494-2595</a>.</p></div>';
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

// Lead source: remembers how this visit started (no cookies) and sends it with any form.
function visitSource() {
  try {
    var saved = sessionStorage.getItem('remp-source');
    if (saved) return JSON.parse(saved);
    var q = new URLSearchParams(location.search), ref = '';
    try { ref = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
    var src = { first_page: location.pathname, came_from: ref === location.hostname ? '' : ref,
      campaign: ['utm_source', 'utm_medium', 'utm_campaign'].map(function (k) { return q.get(k); }).filter(Boolean).join(' / ').slice(0, 200) };
    sessionStorage.setItem('remp-source', JSON.stringify(src));
    return src;
  } catch (e) { return { first_page: location.pathname, came_from: '', campaign: '' }; }
}
visitSource();
function addSource(form) {
  var src = visitSource();
  ['first_page', 'came_from', 'campaign'].forEach(function (k) {
    var el = form.querySelector('[name="' + k + '"]');
    if (el) el.value = src[k] || '(none)';
  });
}

// Tour form: fill in the home when the visitor came from a listing.
(function () {
  var home = new URLSearchParams(location.search).get('home'), el = document.getElementById('tr-home');
  if (home && el) el.value = home.slice(0, 160);
})();

// Live homes from Buildium.
(function () {
  var boxes = document.querySelectorAll('[data-listings]');
  if (!boxes.length) return;
  var make = function (tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt) e.textContent = txt; return e; };
  var link = function (cls, txt, href, label) { var a = make('a', cls, txt); a.href = href; a.setAttribute('aria-label', txt + ': ' + label); return a; };
  fetch('/api/listings').then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
    if (!d.available) return;
    boxes.forEach(function (box) {
      box.textContent = '';
      if (!d.listings.length) { box.appendChild(make('p', '', 'No homes are listed right now. Sign up for new-listing alerts on our rentals page and we will email you.')); return; }
      d.listings.slice(0, Number(box.dataset.limit) || d.listings.length).forEach(function (h) {
        var c = make('article', 'listing');
        if (h.image) { var i = make('img'); i.src = '/.netlify/images?w=720&q=70&url=' + encodeURIComponent(h.image); i.width = 720; i.height = 540; i.onerror = function () { i.onerror = null; i.src = h.image; }; i.alt = 'Photo of ' + h.title; i.loading = 'lazy'; c.appendChild(i); }
        var b = make('div', 'listing-body');
        b.appendChild(make('p', 'listing-rent', '$' + h.rent.toLocaleString('en-US') + ' a month'));
        b.appendChild(make('h3', '', h.title));
        b.appendChild(make('p', 'fine', h.place));
        b.appendChild(make('p', '', [h.beds ? h.beds + ' bed' : 'Studio', h.baths + ' bath', h.sqft ? h.sqft.toLocaleString('en-US') + ' sq ft' : ''].filter(Boolean).join(', ')));
        if (h.available) b.appendChild(make('p', 'fine', h.available.charAt(0).toUpperCase() + h.available.slice(1)));
        var r = make('div', 'listing-links');
        r.appendChild(link('btn btn-primary', 'Request a tour', '/tour?home=' + encodeURIComponent(h.title + ', ' + h.place), h.title));
        r.appendChild(link('', 'Details and apply', h.details, h.title));
        r.appendChild(link('', 'Ask a question', h.ask, h.title));
        b.appendChild(r); c.appendChild(b); box.appendChild(c);
      });
    });
  }).catch(function () {});
})();
