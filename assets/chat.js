// REMP guided assistant: routes owners, renters and residents, and captures leads.
// Rule-based (no AI service), so it never guesses about accounts, law or Fair Housing topics.
(function () {
  var PHONE = '(813) 494-2595';
  var TEL = 'tel:+18134942595';
  var EMAIL = 'customerservice@realestatemanagementpartners.com';
  var PORTAL = 'https://realestatemanagementpartnersllc.managebuilding.com/Resident/public/home';
  var LISTINGS = '/rentals';
  var APPLY = 'https://realestatemanagementpartnersllc.managebuilding.com/Resident/rental-application';
  var IOS = 'https://apps.apple.com/us/app/resident-center/id1466854902';

  var launch = document.createElement('button');
  launch.className = 'chat-launch';
  launch.type = 'button';
  launch.setAttribute('aria-expanded', 'false');
  launch.setAttribute('aria-controls', 'chat-panel');
  launch.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12Z"/></svg><span>Need help?</span>';

  var panel = document.createElement('div');
  panel.className = 'chat-panel';
  panel.id = 'chat-panel';
  panel.setAttribute('role', 'dialog');
  panel.setAttribute('aria-label', 'Help from Real Estate Management Partners');
  panel.innerHTML =
    '<div class="chat-top"><div><strong>How can we help?</strong><small>Real Estate Management Partners, LLC</small></div>' +
    '<button class="chat-close" type="button" aria-label="Close help">&times;</button></div>' +
    '<div class="chat-log" aria-live="polite"></div>' +
    '<form class="chat-input"><label class="visually-hidden" for="chat-text">Type a question</label>' +
    '<input id="chat-text" autocomplete="off" placeholder="Type a question" maxlength="300"><button type="submit">Send</button></form>' +
    '<div class="chat-foot">Automated helper. For account questions call <a href="' + TEL + '">' + PHONE + '</a>.</div>';

  document.body.appendChild(launch);
  document.body.appendChild(panel);
  var log = panel.querySelector('.chat-log');
  var started = false;

  function open() { panel.classList.add('open'); launch.setAttribute('aria-expanded', 'true'); if (!started) { started = true; go('start'); } panel.querySelector('#chat-text').focus(); }
  function close() { panel.classList.remove('open'); launch.setAttribute('aria-expanded', 'false'); launch.focus(); }
  launch.addEventListener('click', function () { panel.classList.contains('open') ? close() : open(); });
  panel.querySelector('.chat-close').addEventListener('click', close);
  panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });

  function scroll() { log.scrollTop = log.scrollHeight; }
  function bot(html) { var d = document.createElement('div'); d.className = 'msg bot'; d.innerHTML = html; log.appendChild(d); scroll(); }
  function user(text) { var d = document.createElement('div'); d.className = 'msg user'; d.textContent = text; log.appendChild(d); scroll(); }
  function chips(list) {
    var wrap = document.createElement('div'); wrap.className = 'chips';
    list.forEach(function (c) {
      var b = document.createElement('button'); b.type = 'button'; b.className = 'chip'; b.textContent = c[0];
      b.addEventListener('click', function () { wrap.remove(); user(c[0]); go(c[1]); });
      wrap.appendChild(b);
    });
    log.appendChild(wrap); scroll();
  }

  var MENU = ['Main menu', 'start'];
  var PERSON = ['Talk to a person', 'person'];

  var flows = {
    start: function () {
      bot('<p>Hi! I can point you in the right direction. Which describes you?</p><p class="fine">Emergency such as fire, flooding or a gas smell? Call 911 first, then call us at <a href="' + TEL + '">' + PHONE + '</a>.</p>');
      chips([['I own a rental property', 'owner'], ['I\u2019m looking for a rental', 'renter'], ['I\u2019m a current resident', 'resident'], ['Something else', 'person']]);
    },
    owner: function () {
      bot('<p>Great. We manage single-family homes, condos, townhomes and small multifamily across the Tampa Bay area. What would help most?</p>');
      chips([['Free rental analysis', 'lead'], ['What\u2019s included', 'services'], ['Areas you serve', 'areas'], ['Switching managers', 'switch'], PERSON]);
    },
    services: function () {
      bot('<p>Full-service management covers rental marketing, tenant screening, rent collection, maintenance coordination, inspections, lease enforcement and monthly owner statements, with an online owner portal.</p><p><a href="/owners">See all owner services</a></p>');
      chips([['Free rental analysis', 'lead'], ['Pricing', 'pricing'], MENU]);
    },
    pricing: function () {
      bot('<p>Fees depend on the property and the services you choose, so we quote each home individually. A free rental analysis gives you an estimated rent and a management proposal.</p>');
      chips([['Get my free analysis', 'lead'], PERSON, MENU]);
    },
    areas: function () {
      bot('<p>We serve Hillsborough, Pinellas, Pasco, Polk and Manatee counties, including Tampa, St. Petersburg, Clearwater, Brandon, Riverview, Wesley Chapel, Lakeland and Bradenton.</p>');
      chips([['Free rental analysis', 'lead'], MENU]);
    },
    'switch': function () {
      bot('<p>Switching is simpler than most owners expect. We review your current agreement, coordinate the handoff of leases, deposits and records with your current manager, introduce ourselves to your residents, and set up your owner portal.</p><p><a href="/owners#switching">How switching works</a></p>');
      chips([['Start with a free analysis', 'lead'], PERSON, MENU]);
    },
    lead: function () { leadForm('owner', 'Tell us about the property and a local manager will follow up.'); },
    renter: function () {
      bot('<p>Happy to help you find a home. What do you need?</p>');
      chips([['See available rentals', 'listings'], ['How showings work', 'showings'], ['Apply online', 'apply'], ['Pets and qualifications', 'criteria'], MENU]);
    },
    listings: function () { bot('<p>All of our current homes are on the <a href="' + LISTINGS + '">available rentals page</a>, with photos, rent, beds and baths. You can also sign up there for new-listing alerts.</p>'); chips([['How showings work', 'showings'], ['Apply online', 'apply'], MENU]); },
    showings: function () { bot('<p>Open the listing you like and use its contact or showing link, or call <a href="' + TEL + '">' + PHONE + '</a> to set a time.</p><p>Tip: we never ask you to wire money or pay with gift cards to see or reserve a home. If someone does, it\u2019s a scam.</p>'); chips([['Apply online', 'apply'], MENU]); },
    apply: function () { bot('<p>You can <a href="' + APPLY + '" target="_blank" rel="noopener">apply online here</a>. Every applicant is reviewed with the same written criteria, and fees are shown before you pay.</p>'); chips([['Pets and qualifications', 'criteria'], MENU]); },
    criteria: function () { bot('<p>Pet policies and qualification requirements can differ by property, so each listing shows its own details. We apply the same written screening criteria to every applicant. For a specific home, call <a href="' + TEL + '">' + PHONE + '</a>.</p>'); chips([['See available rentals', 'listings'], MENU]); },
    resident: function () {
      bot('<p>Welcome back. What do you need to do?</p>');
      chips([['Pay rent', 'pay'], ['Request a repair', 'repair'], ['Emergency', 'emergency'], ['Moving out', 'moveout'], PERSON]);
    },
    pay: function () { bot('<p>Pay rent, set up autopay and see your balance in the <a href="' + PORTAL + '" target="_blank" rel="noopener">Resident Center</a>, or in the Resident Center app for <a href="' + IOS + '" target="_blank" rel="noopener">iPhone</a> and Android.</p>'); chips([['Request a repair', 'repair'], MENU]); },
    repair: function () { bot('<p>Submit repairs in the <a href="' + PORTAL + '" target="_blank" rel="noopener">Resident Center</a> under Maintenance. Add photos and the best times to enter; you\u2019ll get updates there.</p>'); chips([['It\u2019s an emergency', 'emergency'], MENU]); },
    emergency: function () { bot('<p><strong>Fire, gas smell or danger to anyone: call 911 now.</strong></p><p>For urgent repairs like flooding, no water or no A/C in extreme heat, call us right away at <a href="' + TEL + '">' + PHONE + '</a>.</p>'); chips([MENU]); },
    moveout: function () { bot('<p>See the <a href="/residents#moving-out">moving-out checklist</a> for notice, cleaning and how your deposit is handled. Remember to give us your forwarding address.</p>'); chips([MENU]); },
    person: function () {
      bot('<p>Call <a href="' + TEL + '">' + PHONE + '</a> or email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a>. Or leave a message here and we\u2019ll get back to you.</p>');
      chips([['Leave a message', 'message'], MENU]);
    },
    message: function () { leadForm('message', 'Leave your details and a short message.'); },
    unknown: function () {
      bot('<p>I can\u2019t answer that one here, but our team can. Call <a href="' + TEL + '">' + PHONE + '</a> or choose an option below.</p>');
      chips([['I own a rental property', 'owner'], ['I\u2019m looking for a rental', 'renter'], ['I\u2019m a current resident', 'resident'], ['Leave a message', 'message']]);
    },
    account: function () {
      bot('<p>For privacy I can\u2019t see balances, leases or applications. Sign in to the <a href="' + PORTAL + '" target="_blank" rel="noopener">Resident Center</a> or call <a href="' + TEL + '">' + PHONE + '</a>.</p>');
      chips([MENU]);
    }
  };

  function go(key) { (flows[key] || flows.unknown)(); }

  function leadForm(kind, intro) {
    bot('<p>' + intro + '</p>');
    var f = document.createElement('form');
    f.className = 'msg bot chat-lead';
    var owner = kind === 'owner';
    f.innerHTML =
      '<input type="hidden" name="form-name" value="chat-lead">' +
      '<input type="hidden" name="kind" value="' + kind + '">' +
      '<input type="hidden" name="page" value="' + location.pathname + '">' +
      '<p class="hp"><label>Leave blank <input name="bot-field"></label></p>' +
      '<div class="field"><label for="cl-name">Name</label><input id="cl-name" name="name" required autocomplete="name"></div>' +
      '<div class="field"><label for="cl-phone">Phone</label><input id="cl-phone" name="phone" type="tel" required autocomplete="tel"></div>' +
      '<div class="field"><label for="cl-email">Email</label><input id="cl-email" name="email" type="email" autocomplete="email"></div>' +
      (owner
        ? '<div class="field"><label for="cl-addr">Rental property address</label><input id="cl-addr" name="property" required autocomplete="street-address"></div>'
        : '<div class="field"><label for="cl-msg">Message</label><input id="cl-msg" name="message" required></div>') +
      '<button class="btn btn-primary" type="submit">' + (owner ? 'Request my analysis' : 'Send message') + '</button>';
    log.appendChild(f); scroll();
    f.querySelector('input[name="name"]').focus();
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = f.querySelector('button'); btn.disabled = true; btn.textContent = 'Sending…';
      fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(f)).toString() })
        .then(function (r) {
          if (!r.ok) throw new Error(r.status);
          f.remove();
          bot(owner ? '<p>Thanks! Your request is in. A local manager will reach out using the details you gave.</p>' : '<p>Thanks! Your message is in and our team will get back to you.</p>');
          chips([MENU]);
        })
        .catch(function () { btn.disabled = false; btn.textContent = 'Try again'; bot('<p>That didn\u2019t send. Please try again or call <a href="' + TEL + '">' + PHONE + '</a>.</p>'); });
    });
  }

  // Free text: match a few keywords to the right topic. Anything else goes to a person.
  var RULES = [
    [/fire|gas|smoke|flood|leak|emergenc|no (water|heat|ac|a\/c|power)/i, 'emergency'],
    [/balance|my lease|owe|late fee|my application|deposit (back|refund)|statement/i, 'account'],
    [/pay|rent payment|autopay|portal|login|log in|sign in/i, 'pay'],
    [/repair|maintenance|broken|fix|work order/i, 'repair'],
    [/move out|moving out|notice to vacate/i, 'moveout'],
    [/price|fee|cost|how much|percent|%/i, 'pricing'],
    [/switch|current manager|change manager|leave my manager/i, 'switch'],
    [/area|county|city|serve|tampa|pinellas|pasco|polk|manatee|hillsborough|st\.? pete|clearwater|lakeland|bradenton/i, 'areas'],
    [/manage my|owner|landlord|my property|my house|my home|rental analysis|rent estimate|what.*rent for/i, 'owner'],
    [/apply|application/i, 'apply'],
    [/pet|dog|cat|credit|income|qualif|criteria|eviction/i, 'criteria'],
    [/show|tour|see the|viewing|visit/i, 'showings'],
    [/rent a|for rent|available|listing|homes|apartment|looking for/i, 'listings'],
    [/person|human|call|talk|speak|agent|someone/i, 'person']
  ];
  panel.querySelector('.chat-input').addEventListener('submit', function (e) {
    e.preventDefault();
    var input = panel.querySelector('#chat-text');
    var text = input.value.trim();
    if (!text) return;
    input.value = '';
    user(text);
    var hit = RULES.find(function (r) { return r[0].test(text); });
    go(hit ? hit[1] : 'unknown');
  });
})();
