"""Additional pages: resource center, calculator, city pages, comparison, vendors, Spanish pages."""
import json
from build import (page, analysis_form, faq, esc, BRAND, PHONE, TEL, EMAIL, PORTAL, APPLY, RENTALS,
                   IOS_APP, ANDROID_APP, COUNTIES, SERVICES, DOMAIN)


def crumbs_schema(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(items)]}
    return '<script type="application/ld+json">' + json.dumps(data) + "</script>\n"


def faq_schema(items):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}
    return '<script type="application/ld+json">' + json.dumps(data) + "</script>\n"


def article_schema(title, path):
    data = {"@context": "https://schema.org", "@type": "Article", "headline": title,
            "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND},
            "datePublished": "2026-12-17", "mainEntityOfPage": DOMAIN + path}
    return '<script type="application/ld+json">' + json.dumps(data) + "</script>\n"


def guides_signup(name="owner-guides"):
    return f"""<form class="card-form" name="owner-guides" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
  <h2>Get new owner guides by email</h2>
  <p class="small">Practical notes for Tampa Bay rental owners, a few times a year. Unsubscribe any time.</p>
  <input type="hidden" name="form-name" value="owner-guides">
  <input type="hidden" name="source" value="{name}">
  <input type="hidden" name="subject" value="New owner guide subscriber">
  <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
  <div class="field"><label for="{name}-name">Name</label><input id="{name}-name" name="name" required autocomplete="name"></div>
  <div class="field"><label for="{name}-email">Email</label><input id="{name}-email" name="email" type="email" required autocomplete="email"></div>
  <div class="field"><label for="{name}-zip">Rental property ZIP code (optional)</label><input id="{name}-zip" name="zip" inputmode="numeric" autocomplete="postal-code"></div>
  <button class="btn btn-primary" type="submit">Send me the guides</button>
  <p class="form-status fine" role="status"></p>
</form>"""


DISCLAIMER = '<p class="fine">This guide is general information, not legal or tax advice. Laws change; confirm specifics with a Florida attorney or CPA.</p>'

# ------------------------------------------------------------------ guides
GUIDES = [
    {
        "slug": "florida-landlord-checklist",
        "title": "Florida landlord checklist",
        "summary": "The documents, disclosures and deadlines every Florida rental owner should have in order before a resident moves in.",
        "body": f"""
<p class="lead">Most landlord problems in Florida trace back to a missed step at the start of a lease. Work through this list before every new resident.</p>
<h2>Before you list</h2>
<ul class="checklist">
  <li><strong>Landlord insurance</strong>A homeowner's policy usually doesn't cover a rented home. Ask your agent for a landlord (dwelling) policy, and check flood coverage separately.</li>
  <li><strong>HOA or condo approval</strong>Many associations require an application, fee or minimum lease term before a resident can move in. Build that time into your move-in date.</li>
  <li><strong>Written screening criteria</strong>Decide your income, credit, rental-history and background standards in writing and apply them the same way to every applicant.</li>
  <li><strong>Safety basics</strong>Working smoke detectors, secure locks, and everything in good repair. Florida law requires landlords to keep the home up to code.</li>
</ul>
<h2>The lease and required disclosures</h2>
<ul class="checklist">
  <li><strong>Radon disclosure</strong>Florida requires a specific radon gas notice in rental agreements.</li>
  <li><strong>Lead-based paint disclosure</strong>Required by federal law for homes built before 1978, along with the EPA pamphlet.</li>
  <li><strong>Security deposit notice</strong>Within 30 days of receiving a deposit, tell the resident in writing where it is held and whether it earns interest (Florida Statute 83.49).</li>
  <li><strong>Move-in condition report</strong>Photos and a signed checklist protect both sides at move-out.</li>
</ul>
<h2>Holding deposits correctly</h2>
<p>Under Florida law, deposits must be kept in a separate account at a Florida financial institution, held in an interest-bearing account with the required interest paid to the resident, or covered by a surety bond. Don't mix deposits with your own money.</p>
<h2>When the lease ends</h2>
<ul class="checklist">
  <li><strong>No deductions</strong>Return the full deposit within 15 days of move-out.</li>
  <li><strong>Making a claim</strong>Send written notice of your intended claim by certified mail within 30 days, using the wording the statute requires. Miss the deadline and you can lose the right to claim.</li>
</ul>
<h2>If rent isn't paid</h2>
<p>Florida's process starts with a written 3-day notice (excluding weekends and legal holidays) before an eviction can be filed. The notice must be worded and delivered correctly, or the case can be dismissed. This is one of the most common places self-managing owners get tripped up.</p>
{DISCLAIMER}""",
    },
    {
        "slug": "hurricane-prep-for-rental-owners",
        "title": "Hurricane prep for rental owners",
        "summary": "What to do before, during and after a storm to protect your rental, your residents and your insurance claim.",
        "body": f"""
<p class="lead">Storm season runs June through November. The owners who come through best are the ones who prepared in May.</p>
<h2>Before the season</h2>
<ul class="checklist">
  <li><strong>Review your insurance</strong>Check your wind and flood coverage, deductibles, and whether you have loss-of-rent coverage. Flood policies often have a waiting period, so don't wait for a named storm.</li>
  <li><strong>Document the property</strong>Date-stamped photos and video of every room, the roof and the exterior make claims much faster.</li>
  <li><strong>Trim and clear</strong>Cut back limbs near the roof, clean gutters, and check that drains and downspouts flow.</li>
  <li><strong>Shutters and openings</strong>Know what the home has (shutters, impact windows, panels), where they're stored and who installs them.</li>
  <li><strong>Tell residents the plan</strong>Share what you will do, what they should do with outdoor items, and how to report damage.</li>
</ul>
<h2>When a storm is coming</h2>
<ul class="checklist">
  <li><strong>Communicate early</strong>Send residents a reminder to secure patio furniture and grills, and to follow evacuation orders for their zone.</li>
  <li><strong>Line up vendors</strong>Board-up, tree and water-mitigation companies book fast. Have them on call before landfall.</li>
  <li><strong>Pool homes</strong>Never drain a pool before a storm; follow your pool company's guidance.</li>
</ul>
<h2>After the storm</h2>
<ul class="checklist">
  <li><strong>Safety first</strong>Residents should stay out of damaged areas and away from downed lines. Call 911 for emergencies.</li>
  <li><strong>Inspect and photograph</strong>Document damage before cleanup, then prevent further damage (tarp the roof, dry out water) and keep receipts.</li>
  <li><strong>File quickly</strong>Report the claim promptly and keep a log of every call and email with your insurer.</li>
  <li><strong>Watch for scams</strong>Use licensed, insured contractors and be wary of door-to-door offers.</li>
</ul>
<p>Our residents get storm notices through the Resident Center app, and our team coordinates inspections and repairs for the homes we manage.</p>
{DISCLAIMER}""",
    },
    {
        "slug": "accidental-landlord-guide",
        "title": "The accidental landlord's guide",
        "summary": "Inherited a house, relocated, or can't sell at the right price? Here's what changes when your home becomes a rental.",
        "body": f"""
<p class="lead">Plenty of Tampa Bay owners never planned to be landlords. A job move, an inheritance or a slow market turned their home into a rental. Here's what to sort out first.</p>
<h2>Five things to check before you rent</h2>
<ol class="steps">
  <li><div><h3>Your mortgage</h3><p>Some loans require you to live in the home for a set time. Read your terms or ask your lender before renting.</p></div></li>
  <li><div><h3>Your insurance</h3><p>Switch from a homeowner's policy to a landlord policy. Ask about liability, loss of rent and flood.</p></div></li>
  <li><div><h3>Your HOA</h3><p>Associations may limit rentals, require approval, or set minimum lease lengths.</p></div></li>
  <li><div><h3>Your taxes</h3><p>Rental income is taxable, and expenses and depreciation can offset it. Renting can also affect homestead and future capital gains treatment. Talk to a CPA before you sign a lease.</p></div></li>
  <li><div><h3>The rent</h3><p>Price from comparable rentals that recently leased nearby, not from your mortgage payment. Overpricing costs more in vacancy than it gains.</p></div></li>
</ol>
<h2>Prepare the home</h2>
<p>Remove personal items, deep clean, fix anything worn or unsafe, and consider durable upgrades like hard-surface flooring and neutral paint. Good photos lease homes faster.</p>
<h2>Decide how hands-on you want to be</h2>
<p>Self-managing means handling showings, screening, leases, rent collection, late-night repairs and Florida's legal notices yourself. If you live out of the area or simply don't want the calls, a property manager handles all of it for a monthly fee.</p>
<p><a href="/why-hire-a-property-manager">Compare self-managing with hiring a manager</a></p>
{DISCLAIMER}""",
    },
    {
        "slug": "maximizing-rental-returns-tampa",
        "title": "Maximizing rental returns in Tampa",
        "summary": "Practical ways Tampa Bay owners raise net income: pricing, turnover, upgrades and keeping good residents.",
        "old": "/post/maximizing-rental-returns-in-tampa-innovative-strategies-for-property-owners",
        "body": f"""
<p class="lead">Higher rent isn't the only way to earn more from a rental. In most homes, the bigger gains come from fewer vacant weeks and fewer surprise repairs.</p>
<h2>Price to lease, then renew</h2>
<p>A home that sits empty for a month loses roughly 8% of the year's rent. Pricing slightly below the top of the market often leases faster and earns more over the year. At renewal, small, regular increases tend to keep good residents longer than large jumps.</p>
<h2>Cut turnover costs</h2>
<ul class="checklist">
  <li><strong>Keep good residents</strong>Fast repairs and easy online rent payment are the top reasons residents renew.</li>
  <li><strong>Plan the turn</strong>Schedule cleaning, paint and repairs before move-out so the home is ready to show immediately.</li>
  <li><strong>Start marketing early</strong>List as soon as notice is given, with permission to show the home before it's empty.</li>
</ul>
<h2>Upgrades that pay back</h2>
<p>Durable flooring, updated lighting, ceiling fans, a washer and dryer, and smart locks tend to raise rent or reduce wear. Expensive kitchens and luxury finishes rarely return their cost in a rental.</p>
<h2>Prevent repairs from growing</h2>
<p>Regular A/C service, annual inspections and early leak reports prevent the expensive emergencies that wipe out a year's profit. In Florida's heat and humidity, A/C maintenance matters more than almost anything else.</p>
<h2>Know your numbers</h2>
<p>Track net income, not just rent: subtract vacancy, repairs, insurance, taxes, HOA dues and management. Our <a href="/net-income-calculator">net income calculator</a> does the math.</p>
{DISCLAIMER}""",
    },
]


def guide_page(g):
    path = "/resources/" + g["slug"]
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/resources">Owner resources</a> / {esc(g["title"])}</p>
  <h1>{esc(g["title"])}</h1>
  <p class="lead">{esc(g["summary"])}</p>
</div></div>
<section><div class="wrap cols-2 article-grid">
  <article class="prose">{g["body"]}</article>
  <aside>{analysis_form("rental-analysis-guide-" + g["slug"][:20], "Talk to a local manager")}</aside>
</div></section>
<section class="band"><div class="wrap cols-2"><div><h2>More for owners</h2>
<ul class="checklist">{''.join(f'<li><a href="/resources/{o["slug"]}"><strong>{esc(o["title"])}</strong></a>{esc(o["summary"])}</li>' for o in GUIDES if o is not g)}</ul></div>
{guides_signup("owner-guides-" + g["slug"][:20])}</div></section>"""
    head = crumbs_schema([("Home", "/"), ("Owner resources", "/resources"), (g["title"], path)]) + article_schema(g["title"], path)
    return path, page(path, f"{g['title']} | Real Estate Management Partners", g["summary"], body, head)


def resources_page():
    cards = "".join(f'<a class="panel resource" href="/resources/{g["slug"]}"><h3>{esc(g["title"])}</h3><p>{esc(g["summary"])}</p><span class="go">Read the guide</span></a>' for g in GUIDES)
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Owner resources</p>
  <h1>Owner resources</h1>
  <p class="lead">Plain-language guides and tools for Tampa Bay rental owners.</p>
</div></div>
<section><div class="wrap">
  <div class="cols-2 resource-grid">{cards}
    <a class="panel resource" href="/net-income-calculator"><h3>Net income calculator</h3><p>See what your rental actually earns each month after vacancy, repairs, insurance and management.</p><span class="go">Open the calculator</span></a>
    <a class="panel resource" href="/why-hire-a-property-manager"><h3>Self-manage or hire a manager?</h3><p>A side-by-side look at what each job takes and who handles it.</p><span class="go">Compare</span></a>
  </div>
</div></section>
<section class="band"><div class="wrap cols-2"><div><h2>Stay in the loop</h2><p>We send new guides and Tampa Bay rental market notes a few times a year. No spam.</p></div>{guides_signup()}</div></section>"""
    return "/resources", page("/resources", "Owner Resources | Real Estate Management Partners",
                              "Guides and tools for Tampa Bay rental owners: Florida landlord checklist, hurricane prep, accidental landlord guide and a net income calculator.",
                              body, crumbs_schema([("Home", "/"), ("Owner resources", "/resources")]))


# ------------------------------------------------------------------ calculator
def calculator_page():
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/resources">Owner resources</a> / Net income calculator</p>
  <h1>What would your rental net?</h1>
  <p class="lead">Enter your numbers to see monthly and yearly take-home after typical costs. Everything stays in your browser.</p>
</div></div>
<section><div class="wrap cols-2 calc">
  <form class="card-form" id="calc" novalidate>
    <h2>Your rental</h2>
    <div class="field"><label for="k-rent">Monthly rent ($)</label><input id="k-rent" inputmode="decimal" value="2000"></div>
    <div class="field-row">
      <div class="field"><label for="k-mgmt">Management fee (% of rent)</label><input id="k-mgmt" inputmode="decimal" value="10"></div>
      <div class="field"><label for="k-lease">Leasing fee (% of one month, per new lease)</label><input id="k-lease" inputmode="decimal" value="50"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="k-vac">Vacant weeks per year</label><input id="k-vac" inputmode="decimal" value="3"></div>
      <div class="field"><label for="k-turn">New lease every (years)</label><input id="k-turn" inputmode="decimal" value="2"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="k-maint">Repairs reserve (% of rent)</label><input id="k-maint" inputmode="decimal" value="8"></div>
      <div class="field"><label for="k-hoa">HOA dues ($/month)</label><input id="k-hoa" inputmode="decimal" value="0"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="k-ins">Insurance ($/year)</label><input id="k-ins" inputmode="decimal" value="2400"></div>
      <div class="field"><label for="k-tax">Property tax ($/year)</label><input id="k-tax" inputmode="decimal" value="3600"></div>
    </div>
    <div class="field"><label for="k-mort">Mortgage payment ($/month, optional)</label><input id="k-mort" inputmode="decimal" value="0"></div>
    <p class="fine">Defaults are examples, not our fees. Enter the management and leasing fees from any proposal you're comparing.</p>
  </form>
  <div>
    <div class="result" aria-live="polite">
      <p class="result-label">Estimated monthly net</p>
      <p class="result-num" id="r-month">$0</p>
      <p class="result-sub"><span id="r-year">$0</span> per year</p>
    </div>
    <table class="breakdown" aria-label="Monthly breakdown">
      <tbody id="r-rows"></tbody>
    </table>
    <div class="btn-row"><a class="btn btn-primary" href="/rent-estimate">Get a real rent estimate for my home</a></div>
  </div>
</div></section>
<script>
(function(){{
  var ids=['rent','mgmt','lease','vac','turn','maint','hoa','ins','tax','mort'];
  function n(id){{var v=parseFloat(String(document.getElementById('k-'+id).value).replace(/[^0-9.]/g,''));return isNaN(v)?0:v;}}
  function $(x){{return (x<0?'-':'')+'$'+Math.abs(Math.round(x)).toLocaleString('en-US');}}
  function calc(){{
    var rent=n('rent'), occ=Math.max(0,52-n('vac'))/52, collected=rent*occ;
    var mgmt=collected*n('mgmt')/100;
    var lease=(rent*n('lease')/100)/Math.max(1,n('turn'))/12;
    var vacancy=rent-collected, maint=rent*n('maint')/100, hoa=n('hoa'), ins=n('ins')/12, tax=n('tax')/12, mort=n('mort');
    var net=collected-mgmt-lease-maint-hoa-ins-tax-mort;
    document.getElementById('r-month').textContent=$(net);
    document.getElementById('r-year').textContent=$(net*12);
    var rows=[['Rent',rent],['Vacancy',-vacancy],['Management fee',-mgmt],['Leasing fee (averaged)',-lease],['Repairs reserve',-maint],['HOA',-hoa],['Insurance',-ins],['Property tax',-tax],['Mortgage',-mort],['Net',net]];
    document.getElementById('r-rows').innerHTML=rows.filter(function(r){{return r[0]==='Rent'||r[0]==='Net'||Math.round(r[1])!==0;}}).map(function(r){{return '<tr'+(r[0]==='Net'?' class="total"':'')+'><th scope="row">'+r[0]+'</th><td>'+$(r[1])+'</td></tr>';}}).join('');
  }}
  ids.forEach(function(id){{document.getElementById('k-'+id).addEventListener('input',calc);}});
  calc();
}})();
</script>"""
    return "/net-income-calculator", page("/net-income-calculator", "Rental Net Income Calculator | Real Estate Management Partners",
                                          "Estimate your Tampa Bay rental's monthly and yearly net income after vacancy, management, repairs, insurance, taxes and HOA.",
                                          body, crumbs_schema([("Home", "/"), ("Owner resources", "/resources"), ("Net income calculator", "/net-income-calculator")]))


# ------------------------------------------------------------------ cities
CITIES = [
    ("tampa", "Tampa", "hillsborough-property-management", "Hillsborough",
     "Tampa rentals run from South Tampa and Seminole Heights bungalows to downtown condos and suburban homes in New Tampa. Our office is on Jackson Street downtown, so Tampa owners and residents work with a team that's close by.",
     ["South Tampa", "Seminole Heights", "Westchase", "New Tampa", "Carrollwood", "Downtown and Channelside"]),
    ("st-petersburg", "St. Petersburg", "pinellas-property-management", "Pinellas",
     "St. Pete draws renters for its downtown, waterfront and neighborhoods like Old Northeast and Kenwood. Many homes here sit in flood zones or older housing stock, so we manage with storm prep and preventive maintenance in mind.",
     ["Downtown St. Pete", "Old Northeast", "Kenwood", "Crescent Lake", "Shore Acres", "Disston Heights"]),
    ("riverview", "Riverview", "hillsborough-property-management", "Hillsborough",
     "Riverview's newer subdivisions attract families and commuters who want space within reach of Tampa and MacDill. Many homes are in HOA communities, which means association approvals and rules are part of every lease we manage here.",
     ["Panther Trace", "Summerfield", "Boyette", "South Fork", "Waterleaf", "Rivercrest"]),
    ("brandon", "Brandon", "hillsborough-property-management", "Hillsborough",
     "Brandon offers established neighborhoods, good access to I-75 and the Selmon Expressway, and steady renter demand. We help Brandon owners price right and keep homes leased with long-term residents.",
     ["Bloomingdale", "Valrico", "Seffner", "Lithia", "Providence Lakes", "Kingsway"]),
    ("wesley-chapel", "Wesley Chapel", "pasco-property-management", "Pasco",
     "Wesley Chapel's newer homes and master-planned communities are popular with renters relocating to Tampa Bay. We market these homes to qualified, long-staying residents and handle the HOA coordination that comes with them.",
     ["Seven Oaks", "Meadow Pointe", "Wiregrass Ranch", "Epperson", "Bexley", "Union Park"]),
    ("clearwater", "Clearwater", "pinellas-property-management", "Pinellas",
     "Clearwater rentals range from beach-area condos to single-family homes in Countryside and Dunedin. We focus on long-term residential leases and manage around association rules, flood zones and storm season.",
     ["Countryside", "Clearwater Beach area", "Island Estates", "Belleair", "Dunedin border", "Safety Harbor border"]),
    ("lakeland", "Lakeland", "polk-property-management", "Polk",
     "Lakeland sits between Tampa and Orlando with strong rental demand and more affordable homes than the coast. We help Lakeland owners set competitive rents and keep homes in good shape for the long run.",
     ["South Lakeland", "Lake Hollingsworth", "Highland City", "North Lakeland", "Lake Gibson", "Dixieland"]),
    ("bradenton", "Bradenton", "manatee-property-management", "Manatee",
     "Bradenton's growth, from West Bradenton to Lakewood Ranch and Parrish, keeps renter demand steady. We lease, maintain and report on homes across Manatee County so owners can stay hands-off.",
     ["West Bradenton", "Lakewood Ranch", "Parrish", "Palmetto", "Ellenton", "Cortez"]),
]


def city_page(slug, name, county_slug, county_short, intro, hoods):
    from local import tips
    path = f"/{slug}-property-management"
    services = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in SERVICES)
    hood_list = "".join(f"<li>{h}</li>" for h in hoods)
    others = "".join(f'<li><a href="/{c[0]}-property-management">{c[1]}</a></li>' for c in CITIES if c[0] != slug)
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/{county_slug}">{county_short} County</a> / {name}</p>
  <h1>{name} property management</h1>
  <p class="lead">{intro}</p>
  <div class="btn-row"><a class="btn btn-primary" href="/rent-estimate">Get a free {name} rental analysis</a><a class="btn btn-outline" href="/rentals">Homes for rent</a></div>
</div></div>
<section><div class="wrap cols-2">
  <div>
    <h2>Areas we cover in and around {name}</h2>
    <ul class="checklist">{hood_list}</ul>
    <p class="fine" style="margin-top:1rem">Nearby but not listed? Call <a href="{TEL}">{PHONE}</a>.</p>
  </div>
  {analysis_form("rental-analysis-city-" + slug, "Free " + name + " rental analysis")}
</div></section>
<section class="band"><div class="wrap cols-2">
  <div><h2>What we handle for {name} owners</h2><p>One local team for leasing, rent, repairs and reporting, with an online owner portal and a resident app.</p><p><a href="/owners">All owner services</a> &nbsp; <a href="/net-income-calculator">Net income calculator</a></p></div>
  <ul class="checklist">{services}</ul>
</div></section>
{tips(slug, name)}
<section class="band"><div class="wrap"><h2>Other cities we serve</h2><ul class="checklist cols-2" style="max-width:720px">{others}</ul></div></section>"""
    head = crumbs_schema([("Home", "/"), (county_short + " County", "/" + county_slug), (name, path)])
    return path, page(path, f"{name} Property Management | Real Estate Management Partners",
                      f"Local property management in {name}, FL: leasing, rent collection, maintenance and monthly owner statements. Free rental analysis.", body, head)


# ------------------------------------------------------------------ comparison
def why_page():
    rows = [
        ("Pricing the rent", "Research comps yourself", "Local comparable-rental analysis, reviewed with you"),
        ("Marketing and showings", "Write listings, answer calls and texts, meet prospects", "Professional listing, syndication, showings coordinated"),
        ("Screening", "Order reports, apply criteria consistently, follow fair housing rules", "Written criteria applied the same way to every applicant"),
        ("Lease and disclosures", "Find a Florida-compliant lease and required notices", "Florida lease with required disclosures"),
        ("Rent collection", "Chase payments, track late fees", "Online payments and autopay, late fees per the lease"),
        ("Repairs", "Take calls any hour, find and pay vendors", "Residents report online; licensed, insured vendors dispatched"),
        ("Legal notices", "Learn notice rules and deadlines", "Notices handled correctly, with the legal process if needed"),
        ("Bookkeeping", "Track income, expenses and tax forms", "Monthly statements in an owner portal, year-end tax forms"),
        ("Your time", "Ongoing, unpredictable", "A monthly statement and the occasional approval"),
    ]
    trs = "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    items = [
        ("When does self-managing make sense?", "If you live nearby, have flexible time, know Florida landlord law and enjoy the work, self-managing can work well, especially for one property."),
        ("When does hiring a manager make sense?", "If you live out of the area, own several homes, don't want late-night calls, or want help staying compliant with Florida's notice and deposit rules."),
        ("What does management cost?", "Fees vary by property and service level. Use our <a href=\"/net-income-calculator\">net income calculator</a> with the fees from any proposal, or request a free analysis for our written proposal."),
    ]
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/resources">Owner resources</a> / Self-manage or hire a manager?</p>
  <h1>Self-manage or hire a property manager?</h1>
  <p class="lead">Both can work. Here's what each job involves, so you can decide where your time is best spent.</p>
</div></div>
<section><div class="wrap">
  <div class="table-wrap"><table class="compare">
    <thead><tr><th scope="col">Job</th><th scope="col">Self-managing</th><th scope="col">With Real Estate Management Partners</th></tr></thead>
    <tbody>{trs}</tbody>
  </table></div>
</div></section>
<section class="band"><div class="wrap cols-2">
  <div><h2>Questions to ask yourself</h2>{faq(items)}</div>
  {analysis_form("rental-analysis-compare", "See what management would look like")}
</div></section>"""
    head = crumbs_schema([("Home", "/"), ("Owner resources", "/resources"), ("Self-manage or hire", "/why-hire-a-property-manager")]) + faq_schema(items)
    return "/why-hire-a-property-manager", page("/why-hire-a-property-manager", "Self-Manage or Hire a Property Manager? | REMP Tampa Bay",
                                                "Compare self-managing a Tampa Bay rental with hiring a property manager: pricing, screening, repairs, legal notices and bookkeeping.", body, head)


# ------------------------------------------------------------------ vendors
def vendors_page():
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Vendors</p>
  <h1>Vendors and trade partners</h1>
  <p class="lead">We work with licensed, insured local trades across Tampa Bay. If you do great work and answer the phone, we'd like to meet you.</p>
</div></div>
<section><div class="wrap cols-2">
  <div>
    <h2>Our vendor standards</h2>
    <ul class="checklist">
      <li><strong>Licensed</strong>Current Florida license for your trade where one is required.</li>
      <li><strong>Insured</strong>General liability and, where required, workers' compensation, with a certificate of insurance on file.</li>
      <li><strong>Responsive</strong>Confirms jobs quickly and keeps residents and our team updated.</li>
      <li><strong>Clear invoices</strong>Itemized invoices with photos of the work.</li>
      <li><strong>Respectful</strong>Treats residents' homes with care and follows entry procedures.</li>
    </ul>
    <h2 style="margin-top:2rem">Trades we use most</h2>
    <p>A/C and heating, plumbing, electrical, appliance repair, handyman, painting, flooring, roofing, landscaping, pest control, pool service, cleaning, locksmith, and water and storm mitigation.</p>
    <p class="fine">Residents and owners: for repairs at a home we manage, submit a request in the <a href="{PORTAL}">Resident Center</a> so it's tracked and dispatched.</p>
  </div>
  <form class="card-form" name="vendor-application" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
    <h2>Apply to join our vendor list</h2>
    <input type="hidden" name="form-name" value="vendor-application">
    <input type="hidden" name="subject" value="New vendor application">
    <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
    <div class="field"><label for="v-co">Company name</label><input id="v-co" name="company" required autocomplete="organization"></div>
    <div class="field-row">
      <div class="field"><label for="v-name">Contact name</label><input id="v-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="v-trade">Trade</label><input id="v-trade" name="trade" required placeholder="e.g. A/C, plumbing"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="v-phone">Phone</label><input id="v-phone" name="phone" type="tel" required autocomplete="tel"></div>
      <div class="field"><label for="v-email">Email</label><input id="v-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="v-lic">License number (if applicable)</label><input id="v-lic" name="license"></div>
      <div class="field"><label for="v-area">Areas served</label><input id="v-area" name="areas" placeholder="e.g. Hillsborough, Pasco"></div>
    </div>
    <div class="field"><label for="v-heard">How did you hear about us?</label><input id="v-heard" name="heard_about_us" required placeholder="e.g. Google, a referral (who?), social media"></div>
    <div class="field"><label for="v-note">Anything else we should know</label><textarea id="v-note" name="message"></textarea></div>
    <button class="btn btn-primary" type="submit">Send application</button>
    <p class="form-status fine" role="status"></p>
  </form>
</div></section>"""
    return "/vendors", page("/vendors", "Vendors and Trade Partners | Real Estate Management Partners",
                            "Licensed, insured trades in Tampa Bay: apply to join the Real Estate Management Partners vendor list.", body,
                            crumbs_schema([("Home", "/"), ("Vendors", "/vendors")]))


# ------------------------------------------------------------------ Spanish
def es_head_links(en_path, es_path):
    return (f'<link rel="alternate" hreflang="en" href="{DOMAIN}{en_path}">\n'
            f'<link rel="alternate" hreflang="es" href="{DOMAIN}{es_path}">\n')


def es_rentals():
    body = f"""
<div class="page-head" lang="es"><div class="wrap">
  <p class="crumbs"><a href="/">Inicio (inglés)</a> / Alquileres</p>
  <h1>Casas en alquiler en el área de Tampa Bay</h1>
  <p class="lead">Vea las casas disponibles con fotos, precio, habitaciones, baños y fecha de mudanza, y solicite en línea.</p>
  <div class="btn-row"><a class="btn btn-primary" href="{RENTALS}">Ver todas las casas disponibles</a><a class="btn btn-outline" href="{APPLY}">Solicitar en línea</a></div>
  <p class="fine">Los anuncios y la solicitud en línea pueden aparecer en inglés. Si necesita ayuda en español, llámenos al <a href="{TEL}">{PHONE}</a>.</p>
</div></div>
<section lang="es"><div class="wrap cols-2">
  <div>
    <h2>Cómo alquilar con nosotros</h2>
    <ol class="steps">
      <li><div><h3>Encuentre una casa</h3><p>Revise los anuncios y los requisitos de cada propiedad.</p></div></li>
      <li><div><h3>Visítela</h3><p>Use el contacto del anuncio o llame al {PHONE} para programar una visita.</p></div></li>
      <li><div><h3>Solicite en línea</h3><p>Una solicitud por cada adulto. La tarifa se muestra antes de pagar.</p></div></li>
      <li><div><h3>Firme y múdese</h3><p>Una vez aprobado, firme su contrato en línea y descargue la aplicación Resident Center.</p></div></li>
    </ol>
  </div>
  <div>
    <div class="notice warn"><p><strong>Protéjase de estafas.</strong> Nunca pedimos dinero por transferencia bancaria, tarjetas de regalo o aplicaciones de pago para ver o reservar una casa. Si tiene dudas, llámenos al <a href="{TEL}">{PHONE}</a>.</p></div>
    <h2 style="margin-top:2rem">Preguntas frecuentes</h2>
    {faq([
        ("¿Aceptan mascotas?", "Las políticas de mascotas dependen de cada casa y aparecen en cada anuncio. Los animales de asistencia no se consideran mascotas."),
        ("¿Qué revisan en la solicitud?", "Cada casa tiene criterios por escrito que aplicamos de la misma manera a todos los solicitantes, normalmente ingresos, historial de alquiler, crédito y antecedentes."),
        ("¿Cuánto cuesta la solicitud?", "La tarifa aparece en la solicitud en línea antes de pagar."),
    ])}
  </div>
</div></section>
<section class="band" lang="es"><div class="wrap cols-2">
  <div><h2>Reciba nuevos anuncios</h2><p>Díganos qué busca y le avisaremos por correo cuando haya una casa disponible.</p></div>
  <form class="card-form" name="rental-alerts-es" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
    <input type="hidden" name="form-name" value="rental-alerts-es">
    <input type="hidden" name="subject" value="Nueva suscripción a alertas de alquiler (español)">
    <p class="hp"><label>Deje esto en blanco <input name="bot-field"></label></p>
    <div class="field-row">
      <div class="field"><label for="es-name">Nombre</label><input id="es-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="es-email">Correo electrónico</label><input id="es-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="es-area">Zona o ciudad</label><input id="es-area" name="area"></div>
      <div class="field"><label for="es-beds">Habitaciones</label><select id="es-beds" name="bedrooms"><option>Cualquiera</option><option>1+</option><option>2+</option><option>3+</option><option>4+</option></select></div>
    </div>
    <div class="field"><label for="es-max">Renta mensual máxima</label><input id="es-max" name="max_rent" inputmode="numeric"></div>
    <button class="btn btn-primary" type="submit">Enviarme nuevos anuncios</button>
    <p class="form-status fine" role="status"></p>
  </form>
</div></section>"""
    return "/es/alquileres", page("/es/alquileres", "Casas en alquiler en Tampa Bay | Real Estate Management Partners",
                                  "Casas en alquiler en Tampa, St. Petersburg y todo Tampa Bay. Visite, solicite en línea y reciba alertas de nuevos anuncios.",
                                  body, es_head_links("/rentals", "/es/alquileres"))


def es_residents():
    body = f"""
<div class="page-head" lang="es"><div class="wrap">
  <p class="crumbs"><a href="/">Inicio (inglés)</a> / Residentes</p>
  <h1>Centro para residentes</h1>
  <p class="lead">Pague la renta, active el pago automático, solicite reparaciones y vea sus documentos en línea.</p>
  <div class="btn-row"><a class="btn btn-primary" href="{PORTAL}">Entrar para pagar la renta</a><a class="btn btn-outline" href="{PORTAL}">Solicitar una reparación</a></div>
</div></div>
<section lang="es"><div class="wrap">
  <div class="notice warn"><p><strong>¿Emergencia?</strong> Si hay fuego, olor a gas o alguien en peligro, llame primero al 911. Para reparaciones urgentes como inundaciones o falta de agua, llámenos de inmediato al <a href="{TEL}">{PHONE}</a>.</p></div>
</div></section>
<section style="padding-top:0" lang="es"><div class="wrap cols-3">
  <div class="panel"><h3>Pagar la renta</h3><p>Pague en línea con su cuenta bancaria o tarjeta, vea su saldo y active el pago automático.</p><p><a href="{PORTAL}">Ir al Resident Center</a></p></div>
  <div class="panel"><h3>Solicitar una reparación</h3><p>Describa el problema, agregue fotos e indique los mejores horarios para entrar. Recibirá actualizaciones.</p><p><a href="{PORTAL}">Enviar una solicitud</a></p></div>
  <div class="panel"><h3>Descargue la aplicación</h3><p>La aplicación Resident Center pone la renta, las reparaciones y los mensajes en su teléfono.</p><p><a href="{IOS_APP}">iPhone</a> &nbsp; <a href="{ANDROID_APP}">Android</a></p></div>
</div></section>
<section class="band" lang="es"><div class="wrap cols-2">
  <div><h2>Mudanza</h2><p>Su contrato indica con cuánto aviso debe informarnos. Envíe su aviso por escrito y coordine la inspección de salida.</p></div>
  <ul class="checklist">
    <li><strong>Aviso por escrito</strong>Según su contrato, con la fecha de mudanza.</li>
    <li><strong>Dirección nueva</strong>Dénosla por escrito; la ley de Florida la usa para los avisos sobre el depósito.</li>
    <li><strong>Limpieza y llaves</strong>Retire todas sus pertenencias y devuelva todas las llaves y controles.</li>
    <li><strong>Depósito</strong>Enviamos el reembolso o un aviso por escrito dentro del plazo que exige la ley de Florida.</li>
  </ul>
</div></section>
<section lang="es"><div class="wrap"><p class="fine">El Resident Center puede mostrarse en inglés. Para ayuda en español, llame al <a href="{TEL}">{PHONE}</a>.</p></div></section>"""
    return "/es/residentes", page("/es/residentes", "Residentes: pagar la renta y reparaciones | Real Estate Management Partners",
                                  "Residentes actuales: paguen la renta, activen el pago automático y soliciten reparaciones en línea o en la aplicación Resident Center.",
                                  body, es_head_links("/residents", "/es/residentes"))


def all_pages():
    out = [resources_page(), calculator_page(), why_page(), vendors_page(), es_rentals(), es_residents()]
    from partners import owner_partners_page, welcome_page
    out += [owner_partners_page(), welcome_page()]
    from growth import growth_pages
    out += growth_pages()
    from news import news_pages
    out += news_pages()
    out += [guide_page(g) for g in GUIDES]
    out += [city_page(*c) for c in CITIES]
    return out


def redirects():
    lines = [f'{g["old"]}  /resources/{g["slug"]}  301' for g in GUIDES if g.get("old")]
    return "\n".join(lines) + "\n"
