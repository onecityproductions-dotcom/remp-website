"""Partner directory. Only companies listed in PARTNERS appear on the site.

Add one entry per approved partner, for example:
    {"for": ["owners", "residents"], "category": "Internet and wireless", "name": "Company name",
     "offer": "What they do, or the deal", "phone": "", "url": "https://...", "license": "", "paid": False}

"paid": True shows a notice beside the partner that we may be paid if a visitor uses them.
Never set up a paid referral with a mortgage lender or title company without legal advice (RESPA Section 8).
"""
from build import page, esc, PHONE, TEL, PORTAL, APPLY

PARTNERS = [
    {"for": ["residents"], "category": "Internet", "name": "NovaLink Communications",
     "offer": "Chris can set up Spectrum or Frontier service at a discounted rate, where available at your address.",
     "url": "#setup", "link_text": "Ask Chris for a quote", "paid": False},
    {"for": ["residents"], "category": "Renters insurance", "name": "Joseph Ledo, State Farm",
     "offer": "Call for a renters or car insurance quote. Mention Mark and Real Estate Management Partners.",
     "phone": "(813) 243-1300", "paid": False},
]

OWNER_NEEDS = [
    ("Internet and wireless", "Service for a vacant home, a furnished rental or your own phone plan."),
    ("Heating and cooling", "Tune-ups, repairs and replacements."),
    ("Home services", "Plumbing, electrical, roofing, painting, flooring, cleaning and landscaping."),
    ("Landlord insurance", "Coverage for the building, liability, lost rent and flood."),
]


def cards(audience):
    out = ""
    for p in PARTNERS:
        if audience not in p["for"]:
            continue
        links = []
        if p.get("phone"):
            links.append(f'<a href="tel:{esc("".join(c for c in p["phone"] if c.isdigit()))}">{esc(p["phone"])}</a>')
        if p.get("url"):
            links.append(f'<a href="{esc(p["url"])}">{esc(p.get("link_text", "Visit website"))}</a>')
        lic = f'<p class="fine">License {esc(p["license"])}</p>' if p.get("license") else ""
        paid = '<p class="fine"><strong>We may be paid if you use this company.</strong></p>' if p.get("paid") else ""
        out += f'<div class="panel"><p class="fine">{esc(p["category"])}</p><h3>{esc(p["name"])}</h3>{paid}<p>{esc(p["offer"])}</p>{lic}<p>{" &nbsp; ".join(links)}</p></div>'
    return out


def owner_partners_page():
    listed = cards("owners")
    directory = f'<section style="padding-top:0"><div class="wrap"><div class="section-head"><h2>Companies we work with</h2></div><div class="cols-3">{listed}</div></div></section>' if listed else ""
    needs = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in OWNER_NEEDS)
    opts = "".join(f"<option>{t}</option>" for t, _ in OWNER_NEEDS)
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/owners">Owners</a> / Owner partners</p>
  <h1>Help beyond management</h1>
  <p class="lead">Need an A/C company, a contractor or internet at a rental? Tell us what you need and we'll introduce you to someone we work with.</p>
</div></div>
<section><div class="wrap cols-2">
  <div>
    <h2>What we can help you find</h2>
    <ul class="checklist">{needs}</ul>
    <p class="fine" style="margin-top:1.25rem">You're never required to use a company we suggest, and it doesn't affect your management agreement. Compare quotes and choose who you like.</p>
  </div>
  <form class="card-form" name="owner-partner-request" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
    <h2>Ask for an introduction</h2>
    <input type="hidden" name="form-name" value="owner-partner-request">
    <input type="hidden" name="subject" value="Owner asking for a partner introduction">
    <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
    <div class="field"><label for="op-name">Name</label><input id="op-name" name="name" required autocomplete="name"></div>
    <div class="field-row">
      <div class="field"><label for="op-phone">Phone</label><input id="op-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="op-email">Email</label><input id="op-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field"><label for="op-need">What do you need?</label><select id="op-need" name="need">{opts}<option>Something else</option></select></div>
    <div class="field"><label for="op-msg">Tell us a little more (optional)</label><textarea id="op-msg" name="message"></textarea></div>
    <button class="btn btn-primary" type="submit">Ask for an introduction</button>
    <p class="form-status fine" role="status"></p>
    <p class="fine">We'll check with you before we share your details with any company.</p>
  </form>
</div></section>
{directory}
<section class="band"><div class="wrap cols-2">
  <div><h2>Looking for your next rental?</h2><p>We can estimate the rent before you buy, so you're working from a realistic number.</p><div class="btn-row"><a class="btn btn-primary" href="/rent-estimate">Get a free rental analysis</a></div></div>
  <div><h2>Repair at a home we manage?</h2><p>You don't need to find anyone. Your resident reports it, and we send a vendor and keep you posted in the owner portal.</p></div>
</div></section>"""
    return "/owner-partners", page("/owner-partners", "Owner Partners and Services | Real Estate Management Partners",
                                   "Introductions to internet, heating and cooling, home services and insurance companies for Tampa Bay rental owners.", body)


def welcome_page():
    listed = cards("residents")
    directory = f'<section style="padding-top:0"><div class="wrap"><div class="section-head"><h2>Companies we work with</h2><p>These are optional. Use anyone you like.</p></div><div class="cols-3">{listed}</div></div></section>' if listed else ""
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/residents">Residents</a> / Welcome guide</p>
  <h1>Welcome home</h1>
  <p class="lead">Everything to set up before and after you get your keys, in one place. And pizza is on us.</p>
  <p class="fine">A $15 pizza gift card will be emailed to you upon move-in. One per household.</p>
  <div class="btn-row"><a class="btn btn-primary" href="/move-in">Start your move-in setup</a><a class="btn btn-outline" href="{PORTAL}">Set up the Resident Center</a></div>
</div></div>
<section><div class="wrap cols-2">
  <div><h2>Your move-in checklist</h2><p>Your lease says which utilities are in your name. Start those about a week before you move, because some take several business days.</p></div>
  <ol class="steps">
    <li><div><h3>Start your electricity</h3><p><a href="#setup">Ask us for help</a>, or call the provider below. Ask for service to begin on your move-in date.</p></div></li>
    <li><div><h3>Start water and trash</h3><p>If your lease puts these in your name, we can point you to the right office.</p></div></li>
    <li><div><h3>Get renters insurance</h3><p>The owner's policy doesn't cover your belongings. Check your lease for the coverage you need. You can use any company, or call Joseph Ledo at State Farm at <a href="tel:+18132431300">(813) 243-1300</a> and mention Mark and Real Estate Management Partners.</p></div></li>
    <li><div><h3>Order internet</h3><p>Chris at NovaLink can quote Spectrum and Frontier at a discounted rate. <a href="#setup">Ask for a quote</a> early so the install is booked in time.</p></div></li>
    <li><div><h3>Set up the Resident Center</h3><p>Pay rent, turn on autopay and request repairs.</p></div></li>
    <li><div><h3>Take photos on day one</h3><p>Photograph each room and send us anything that needs attention.</p></div></li>
  </ol>
</div></section>
<section class="band" id="setup"><div class="wrap cols-2">
  <div><h2>We'll help you get connected</h2>
    <p>Tell us where and when you're moving. We'll follow up to help you get set up.</p>
    <ul class="checklist">
      <li><strong>Utilities</strong>We help you find the right electricity, water and trash providers and start service.</li>
      <li><strong>Internet</strong>Chris at NovaLink Communications quotes Spectrum and Frontier at a discounted rate, where available.</li>
    </ul>
    <p class="fine" style="margin-top:1.25rem">This help is optional. You can use any internet company you like, or start utilities yourself with the list below. Your choice doesn't affect your lease.</p>
  </div>
  <form class="card-form" name="move-in-setup" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
    <h2>Request setup help</h2>
    <input type="hidden" name="form-name" value="move-in-setup">
    <input type="hidden" name="subject" value="New resident needs utilities or internet setup">
    <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
    <div class="field"><label for="ms-name">Name</label><input id="ms-name" name="name" required autocomplete="name"></div>
    <div class="field-row">
      <div class="field"><label for="ms-phone">Phone</label><input id="ms-phone" name="phone" type="tel" required autocomplete="tel"></div>
      <div class="field"><label for="ms-email">Email</label><input id="ms-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field"><label for="ms-addr">New address</label><input id="ms-addr" name="address" required></div>
    <div class="field-row">
      <div class="field"><label for="ms-date">Move-in date</label><input id="ms-date" name="move_in_date" type="date" required></div>
      <div class="field"><label for="ms-need">I need help with</label><select id="ms-need" name="need"><option>Utilities and internet</option><option>Utilities only</option><option>Internet only</option></select></div>
    </div>
    <p class="fine"><label><input type="checkbox" name="share_consent" value="yes" required> REMP may call, text or email me about this request. If I asked for internet, REMP may share these details with NovaLink Communications, who may contact me too.</label></p>
    <button class="btn btn-primary" type="submit">Request setup help</button>
    <p class="form-status fine" role="status"></p>
    <p class="fine">Please don't send your Social Security number or bank details in this form.</p>
  </form>
</div></section>
<section><div class="wrap">
  <div class="section-head"><h2>Prefer to start utilities yourself?</h2><p>Your provider depends on your address. If you're not sure, call us at <a href="{TEL}">{PHONE}</a>.</p></div>
  <div class="table-wrap"><table class="compare" style="min-width:0">
    <thead><tr><th scope="col">Service</th><th scope="col">Provider and how to start</th></tr></thead>
    <tbody>
      <tr><th scope="row">Electricity</th><td>Tampa Electric (TECO): Hillsborough and parts of Pasco, Pinellas and Polk<br><a href="https://account.tecoenergy.com/welcome">Start service online</a></td></tr>
      <tr><th scope="row">Electricity</th><td>Duke Energy: much of Pinellas and Pasco<br><a href="https://www.duke-energy.com">duke-energy.com</a></td></tr>
      <tr><th scope="row">Electricity</th><td>Withlacoochee River Electric Cooperative: parts of Pasco, including Wesley Chapel<br><a href="https://wrec.net/about-wrec">wrec.net</a> or call <a href="tel:+18139799732">(813) 979-9732</a></td></tr>
      <tr><th scope="row">Electricity, Lakeland</th><td>Lakeland Electric<br><a href="https://lakelandelectric.com/StartingService">How to start service</a>. A deposit is required.</td></tr>
      <tr><th scope="row">Electricity, Bradenton</th><td>Florida Power &amp; Light (FPL)<br><a href="https://www.fpl.com">fpl.com</a></td></tr>
      <tr><th scope="row">Water, City of Tampa</th><td>City of Tampa Utilities<br><a href="https://www.tampa.gov/city-of-tampa-utilities/start-service">Start service online</a> or call <a href="tel:+18132748811">(813) 274-8811</a>. Allow up to 5 business days.</td></tr>
      <tr><th scope="row">Water, Hillsborough County</th><td>Hillsborough County Water Resources: areas outside the cities<br><a href="https://hcfl.gov/WRS">Start, stop or move service</a> or call <a href="tel:+18133071000">(813) 307-1000</a></td></tr>
      <tr><th scope="row">Water, St. Petersburg</th><td>City of St. Petersburg<br><a href="https://www.stpete.org/residents/utilities/utilities_account_setup.php">Set up an account</a>. A deposit is required.</td></tr>
      <tr><th scope="row">Water, Pinellas County</th><td>Pinellas County Utilities<br><a href="https://pinellas.gov/request-to-start-utilities-service-form/">Start service online</a> or call <a href="tel:+17274644000">(727) 464-4000</a></td></tr>
    </tbody>
  </table></div>
</div></section>
{directory}
<section><div class="wrap cols-2">
  <div class="panel"><h2>Pizza on us</h2><p>Moving day is long enough without cooking. Dinner's on us.</p><p class="fine">A $15 pizza gift card will be emailed to you upon move-in. One per household.</p></div>
  <div class="notice warn"><p><strong>Something urgent?</strong> For fire, a gas smell or anyone in danger, call 911 first. For flooding, no water, or no heat or A/C, call us right away at <a href="{TEL}">{PHONE}</a>. For everything else, <a href="{PORTAL}">request a repair online</a>.</p></div>
</div></section>"""
    return "/welcome", page("/welcome", "New Resident Welcome Guide | Real Estate Management Partners",
                            "Move-in checklist, Tampa Bay utility contacts, renters insurance, internet and resident help for new residents.", body)
