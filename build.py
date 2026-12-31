"""Builds the static REMP website into ./dist.

Run: python3 build.py            (staging: pages carry noindex)
     python3 build.py --launch   (production: indexable, canonical domain)
"""
import os, shutil, sys, json, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LAUNCH = "--launch" in sys.argv
DOMAIN = "https://www.realestatemanagementpartners.com"
OUT = "dist"

BRAND = "Real Estate Management Partners, LLC"
PHONE = "(813) 494-2595"
TEL = "tel:+18134942595"
EMAIL = "remprentals@gmail.com"  # the inbox REMP can open; also used in assets/chat.js
ADDRESS = "401 E Jackson St, Suite 2340, Tampa, FL 33602"
BUILDIUM = "https://realestatemanagementpartnersllc.managebuilding.com"
PORTAL = BUILDIUM + "/Resident/public/home"
APPLY = BUILDIUM + "/Resident/rental-application"
RENTALS = BUILDIUM + "/Resident/public/rentals"
IOS_APP = "https://apps.apple.com/us/app/resident-center/id1466854902"
ANDROID_APP = "https://play.google.com/store/search?q=Resident%20Center%20Buildium&c=apps"
GOOGLE_REVIEWS = "https://www.google.com/search?q=Real+Estate+Management+Partners+Tampa+reviews"
WRITE_REVIEW = "https://search.google.com/local/writereview?placeid=ChIJVVVlf4vEwogR8NCcExj-8EA"

NAV = [
    ("/owners", "Owners"),
    ("/rentals", "Rentals"),
    ("/residents", "Residents"),
    ("/#areas", "Areas"),
    ("/resources/", "Resources"),
    ("/about-contact", "About"),
]

COUNTIES = [
    {
        "slug": "hillsborough-property-management", "name": "Hillsborough County",
        "short": "Hillsborough",
        "cities": ["Tampa", "Brandon", "Riverview", "Temple Terrace", "Plant City", "Valrico", "Apollo Beach"],
        "intro": "From South Tampa bungalows to newer communities in Riverview and Brandon, Hillsborough is our home base. Our office is downtown on Jackson Street, so owners and residents here get a team that is minutes away.",
    },
    {
        "slug": "pinellas-property-management", "name": "Pinellas County",
        "short": "Pinellas",
        "cities": ["St. Petersburg", "Clearwater", "Largo", "Pinellas Park", "Dunedin", "Seminole"],
        "intro": "Pinellas rentals range from St. Pete condos to Clearwater single-family homes, and many sit in flood zones or under HOA rules. We manage with both in mind, from hurricane prep to association approvals.",
    },
    {
        "slug": "pasco-property-management", "name": "Pasco County",
        "short": "Pasco",
        "cities": ["Wesley Chapel", "Land O' Lakes", "New Port Richey", "Zephyrhills", "Trinity", "Holiday"],
        "intro": "Pasco's newer communities draw renters who want space and good commutes into Tampa. We price, market and maintain these homes to keep them leased with long-staying residents.",
    },
    {
        "slug": "polk-property-management", "name": "Polk County",
        "short": "Polk",
        "cities": ["Lakeland", "Winter Haven", "Haines City", "Bartow", "Auburndale", "Davenport"],
        "intro": "Polk offers strong rental demand between Tampa and Orlando. We help owners in Lakeland, Winter Haven and the surrounding towns set the right rent and keep homes in good shape for the long term.",
    },
    {
        "slug": "manatee-property-management", "name": "Manatee County",
        "short": "Manatee",
        "cities": ["Bradenton", "Palmetto", "Lakewood Ranch", "Parrish", "Ellenton"],
        "intro": "Manatee's growth around Bradenton, Parrish and Lakewood Ranch brings steady renter demand. We handle leasing, maintenance and HOA coordination so owners can stay hands-off.",
    },
]

SERVICES = [
    ("Rental marketing", "Professional listings syndicated to major rental sites, plus your home on our website."),
    ("Tenant screening", "Credit, background, eviction and income checks, using the same written criteria for every applicant."),
    ("Rent collection", "Online payments and autopay through the Resident Center, with late fees applied per your lease."),
    ("Maintenance coordination", "Residents submit requests with photos online; we dispatch licensed, insured vendors."),
    ("Inspections", "Move-in, move-out and periodic inspections to protect your property."),
    ("Lease enforcement", "Notices, renewals and, if it comes to it, the legal process handled correctly."),
    ("Monthly owner statements", "Income, expenses and payouts in your online owner portal, plus year-end tax forms."),
]


def esc(s):
    return html.escape(s, quote=True)


ES = {"/rentals": "/es/alquileres", "/residents": "/es/residentes"}
NOINDEX = ("/404", "/thank-you")
GOOGLE_SITE_VERIFICATION = ""  # paste the Search Console code here before launch


def short_title(t):
    long = " | Real Estate Management Partners"
    if len(t) > 60 and t.endswith(long):
        t = t[:-len(long)] + " | REMP Tampa Bay"
    return t if len(t) <= 65 else t.replace(" | REMP Tampa Bay", " | REMP")


def head(title, desc, path, lang="en"):
    title = short_title(title)
    robots = "" if LAUNCH and path not in NOINDEX else '<meta name="robots" content="noindex, nofollow">\n'
    canonical = DOMAIN + ({"/resources": "/resources/", "/newsletters": "/newsletters/"}.get(path, path))
    pair = next(((e, s) for e, s in ES.items() if path in (e, s)), None)
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMAIN}{u}">\n' for l, u in (("en", pair[0]), ("es", pair[1]), ("x-default", pair[0]))) if pair else ""
    if GOOGLE_SITE_VERIFICATION:
        alt += f'<meta name="google-site-verification" content="{GOOGLE_SITE_VERIFICATION}">\n'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}<link rel="canonical" href="{canonical}">
{alt}<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{DOMAIN}/assets/share.jpg">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{BRAND}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/dmsans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
"""


def schema():
    data = {
        "@context": "https://schema.org",
        "@type": ["RealEstateAgent", "LocalBusiness"],
        "@id": DOMAIN + "/#business",
        "alternateName": "REMP",
        "image": DOMAIN + "/assets/share.jpg",
        "name": BRAND,
        "url": DOMAIN,
        "logo": DOMAIN + "/assets/logo.png",
        "telephone": "+1-813-494-2595",
        "email": EMAIL,
        "foundingDate": "2014",
        "address": {"@type": "PostalAddress", "streetAddress": "401 E Jackson St, Suite 2340",
                    "addressLocality": "Tampa", "addressRegion": "FL", "postalCode": "33602", "addressCountry": "US"},
        "areaServed": [c["name"] + ", FL" for c in COUNTIES],
    }
    return '<script type="application/ld+json">' + json.dumps(data) + "</script>\n"


def header(path):
    links = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == path else ""
        links.append(f'<a href="{href}"{cur}>{label}</a>')
    links.append('<a class="btn btn-primary" href="/rent-estimate">Free rental analysis</a>')
    return f"""</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <span>{BRAND}, licensed real estate broker</span>
  <span><a href="{TEL}">{PHONE}</a> &nbsp; <a href="mailto:{EMAIL}">Email us</a> &nbsp; <a href="{PORTAL}">Resident &amp; owner login</a> &nbsp; <a href="/es/alquileres" lang="es" hreflang="es">Español</a></span>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="/"><img src="/assets/logo-mark.webp" alt="" width="62" height="30"><span>Real Estate<br>Management Partners</span></a>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
  <nav class="nav" id="site-nav" aria-label="Main">{''.join(links)}</nav>
</div></header>
<main id="main">
"""


EHO_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3 2 13h4v15h20V13h4L16 3Z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M11 17h10M11 21h10" stroke="currentColor" stroke-width="2"/></svg>'


def footer(path="/"):
    if path in ("/rentals", "/tour", "/lease-to-own", "/credit-help"):
        bar = '<a href="/tour">Request a tour</a>'
    elif path in ("/residents", "/welcome", "/move-in", "/move-out"):
        bar = f'<a href="{PORTAL}">Pay rent or get a repair</a>'
    else:
        bar = '<a href="/rent-estimate">Free rental analysis</a>'
    county_links = "".join(f'<li><a href="/{c["slug"]}">{c["name"]}</a></li>' for c in COUNTIES)
    city_links = "".join(f'<li><a href="/{s}-property-management">{n}</a></li>' for s, n in [("tampa", "Tampa"), ("st-petersburg", "St. Petersburg"), ("riverview", "Riverview"), ("brandon", "Brandon"), ("wesley-chapel", "Wesley Chapel"), ("clearwater", "Clearwater"), ("lakeland", "Lakeland"), ("bradenton", "Bradenton")])
    return f"""</main>
<footer class="site-footer"><div class="wrap">
  <div class="footer-grid">
    <div class="footer-brand">
      <img src="/assets/logo.webp" alt="Real Estate Management Partners" width="150" height="99" loading="lazy">
      <p><strong>{BRAND}</strong><br>Licensed real estate broker<br>{ADDRESS}<br><a href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div><h2>Owners</h2><ul>
      <li><a href="/owners">Property management</a></li>
      <li><a href="/rent-estimate">Free rental analysis</a></li>
      <li><a href="/owners#switching">Switching managers</a></li>
      <li><a href="/pricing">Pricing</a></li>
      <li><a href="/sample-owner-report">Sample owner report</a></li>
      <li><a href="/book-a-call">Book a call</a></li>
      <li><a href="/owner-partners">Home services and partners</a></li>
      <li><a href="/agents">For agents</a></li>
      <li><a href="/refer">Refer someone</a></li>
      <li><a href="/newsletters/">Newsletters</a></li>
      <li><a href="{PORTAL}">Owner login</a></li>
      <li><a href="/resources/">Owner resources</a></li>
      <li><a href="/net-income-calculator">Net income calculator</a></li>
      <li><a href="/lease-to-own#request">Buy or sell a home</a></li>
    </ul></div>
    <div><h2>Renters &amp; residents</h2><ul>
      <li><a href="/rentals">Available rentals</a></li>
      <li><a href="{APPLY}">Apply online</a></li>
      <li><a href="/lease-to-own">Lease to own</a></li>
      <li><a href="/residents">Pay rent &amp; repairs</a></li>
      <li><a href="/tour">Request a tour</a></li>
      <li><a href="/welcome">New resident welcome guide</a></li>
      <li><a href="/move-out">Moving out</a></li>
      <li><a href="/credit-help">Credit help</a></li>
      <li><a href="/newsletters/">Newsletters</a></li>
      <li><a href="{PORTAL}">Resident login</a></li>
      <li><a href="/es/alquileres" lang="es">Alquileres en español</a></li>
      <li><a href="/vendors">Vendors</a></li>
    </ul></div>
    <div><h2>Areas we serve</h2><ul>{county_links}{city_links}</ul></div>
  </div>
  <div class="footer-legal">
    <span class="eho">{EHO_SVG} Equal Housing Opportunity</span>
    <span>Member of NARPM, Realtor&reg; member. Noah B. Bressack, Broker/Partner.</span>
    <span><a href="/accessibility">Accessibility</a> &nbsp; <a href="/privacy">Privacy</a></span>
    <span>&copy; 2026 {BRAND}</span>
  </div>
</div></footer>
<div class="mobile-bar" aria-label="Quick actions"><a href="{TEL}">Call us</a>{bar}</div>
<script src="/assets/site.js" defer></script>
<script src="/assets/chat.js" defer></script>
</body>
</html>
"""


def auto_schema(path, title, body, have):
    """Breadcrumbs from the visible trail, plus a Service entry for owner and area pages."""
    import re
    out = ""
    m = re.search(r'<p class="crumbs">(.*?)</p>', body, re.S)
    if m and "BreadcrumbList" not in have:
        items = [(html.unescape(n), u.split("#")[0] or "/") for u, n in re.findall(r'<a href="([^"]+)">(.*?)</a>', m[1]) if not u.startswith("/#")]
        items.append((html.unescape(re.sub(r"<[^>]+>", "", m[1].rsplit("/ ", 1)[-1])).strip(), path))
        out += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(items)]}) + "</script>\n"
    if path == "/owners" or path.endswith("-property-management"):
        area = re.search(r"<h1>(.*?) property management</h1>", body)
        out += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Service", "serviceType": "Property management",
            "name": title.split(" | ")[0], "url": DOMAIN + path, "provider": {"@type": "RealEstateAgent", "@id": DOMAIN + "/#business", "name": BRAND},
            "areaServed": (area[1] + ", FL") if area else [c["name"] + ", FL" for c in COUNTIES]}) + "</script>\n"
    return out


def page(path, title, desc, body, extra_head="", lang="en"):
    extra_head += auto_schema(path, title, body, extra_head)
    return head(title, desc, path, lang) + extra_head + header(path) + body + footer(path)


def analysis_form(form_name="rental-analysis", heading="Get a free rental analysis", compact=False):
    intro = "" if compact else "<p class=\"small\">See what your home could rent for and get a full analysis from a local manager. No obligation.</p>"
    return f"""<form class="card-form" name="rental-analysis" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax data-estimate>
  <h2>{heading}</h2>
  {intro}
  <input type="hidden" name="form-name" value="rental-analysis">
  <input type="hidden" name="source" value="{form_name}">
  <input type="hidden" name="subject" value="New owner lead: rental analysis request">
  <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
  <div data-step="2"><div class="field-row">
    <div class="field"><label for="{form_name}-first">First name</label><input id="{form_name}-first" name="first_name" required autocomplete="given-name"></div>
    <div class="field"><label for="{form_name}-last">Last name</label><input id="{form_name}-last" name="last_name" required autocomplete="family-name"></div>
  </div>
  <div class="field-row">
    <div class="field"><label for="{form_name}-phone">Phone</label><input id="{form_name}-phone" name="phone" type="tel" required autocomplete="tel"></div>
    <div class="field"><label for="{form_name}-email">Email</label><input id="{form_name}-email" name="email" type="email" required autocomplete="email"></div>
  </div></div>
  <div data-step="1"><div class="field"><label for="{form_name}-address">Rental property address</label><input id="{form_name}-address" name="property_address" required autocomplete="street-address"></div>
  <div class="field-row">
    <div class="field"><label for="{form_name}-type">Property type</label><select id="{form_name}-type" name="property_type"><option>Single-family home</option><option>Condo or townhome</option><option>Duplex to fourplex</option><option>Small apartment building</option><option>Other</option></select></div>
    <div class="field"><label for="{form_name}-status">Right now it is</label><select id="{form_name}-status" name="status"><option>Vacant</option><option>Rented, self-managed</option><option>Rented, with another manager</option><option>Owner-occupied</option></select></div>
  </div>
  <div class="field-row">
    <div class="field"><label for="{form_name}-beds">Bedrooms</label><select id="{form_name}-beds" name="bedrooms"><option value="">Not sure</option><option value="0">Studio</option><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option><option value="6">6+</option></select></div>
    <div class="field"><label for="{form_name}-baths">Bathrooms</label><select id="{form_name}-baths" name="bathrooms"><option value="">Not sure</option><option>1</option><option>1.5</option><option selected>2</option><option>2.5</option><option>3</option><option value="3.5">3.5+</option></select></div>
  </div></div>
  <button class="btn btn-primary" type="submit">Request my free analysis</button>
  <p class="form-status fine" role="status"></p>
  <p class="fine">{BRAND}, licensed real estate broker, {PHONE}. We use your details only to respond to this request.</p>
</form>"""


ARC = '<svg class="arc" viewBox="0 0 1200 90" preserveAspectRatio="none" aria-hidden="true"><path d="M0 90 C 250 10, 950 10, 1200 90" fill="none" stroke="#2bcdaa" stroke-width="14" stroke-linecap="round"/></svg>'


def areas_block():
    items = "".join(
        f'<a href="/{c["slug"]}"><strong>{c["short"]}</strong><span>{", ".join(c["cities"][:3])}</span></a>' for c in COUNTIES)
    return f'<div class="areas">{items}</div>'


def faq(items):
    return "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)


OWNER_FAQ = [
    ("How much does property management cost?", "Fees depend on the home and the services you choose, so we quote each property individually. Your free rental analysis includes a written management proposal with every fee spelled out."),
    ("How do you set the rent?", "We compare your home with similar rentals nearby that are listed and recently leased, then adjust for condition, features and season. You approve the asking rent before we list."),
    ("How and when do I get paid?", "Rent is collected online into our trust account. You receive payouts by direct deposit, with a monthly statement in your owner portal showing income, expenses and repairs."),
    ("Who handles repairs?", "Residents report issues online with photos. We send licensed, insured vendors and check with you before larger repairs, using the approval limit you set."),
    ("Can I switch from my current manager?", "Yes. Check your current agreement for its notice period, then we handle the handoff of leases, deposits, keys and records and introduce ourselves to your residents."),
]


# ---------------------------------------------------------------- pages

def home():
    from growth import listings_block
    from scene import scene
    doors = f"""
<section class="band" aria-labelledby="doors-h"><div class="wrap">
  <div class="section-head"><h2 id="doors-h">Start here</h2><p class="lead">Owners, renters and current residents each have their own door.</p></div>
  <div class="doors">
    <a class="door" href="/owners"><h3>Property owners</h3><p>Hand off the leasing, rent, repairs and paperwork, and get a clear statement every month.</p><span class="go">Management services</span></a>
    <a class="door" href="/rentals"><h3>Looking for a rental</h3><p>Homes across Tampa Bay, with photos, rent and move-in dates. Apply online in minutes.</p><span class="go">See available homes</span></a>
    <a class="door" href="/residents"><h3>Current residents</h3><p>Pay rent, set up autopay and request repairs online or in the Resident Center app.</p><span class="go">Pay rent or request a repair</span></a>
  </div>
</div></section>"""

    services = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in SERVICES)
    body = f"""
<section class="hero"><div class="wrap">
  <div class="hero-grid">
    <div>
      <h1>Tampa Bay rentals, managed like our own</h1>
      <p class="lead">Local, broker-owned property management for single-family homes, condos and small multifamily across Hillsborough, Pinellas, Pasco, Polk and Manatee counties since 2014.</p>
      <div class="btn-row"><a class="btn btn-primary" href="/rent-estimate">Get a free rental analysis</a><a class="btn btn-outline" href="/rentals">Find a home to rent</a></div>
      <div class="proof">
        <span><span class="stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span> <strong>5.0 on Google</strong> <a href="{GOOGLE_REVIEWS}">Read reviews</a></span>
        <span><strong>NARPM</strong> member</span>
        <span>Office in <strong>downtown Tampa</strong></span>
      </div>
    </div>
    {analysis_form(compact=True)}
  </div>
</div>{scene()}</section>
{doors}
<section aria-labelledby="services-h"><div class="wrap cols-2">
  <div>
    <h2 id="services-h">Everything a rental needs, handled</h2>
    <p class="lead">One team runs the whole cycle, from listing your home to the year-end tax forms.</p>
    <p>Owners see every dollar and every work order in the online owner portal. Residents pay and request repairs in the Resident Center app, so problems get reported early and fixed fast.</p>
    <div class="btn-row"><a class="btn btn-outline" href="/owners">See owner services</a><a class="btn btn-outline" href="/net-income-calculator">Estimate your net income</a></div>
  </div>
  <ul class="checklist">{services}</ul>
</div></section>

<section class="broker" aria-labelledby="broker-h"><div class="wrap broker-grid">
  <figure class="portrait"><img src="/assets/noah-bressack.webp" width="480" height="640" loading="lazy" alt="Noah B. Bressack, Broker/Partner at Real Estate Management Partners"></figure>
  <div>
    <h2 id="broker-h">Meet Noah Bressack, your broker</h2>
    <p class="lead">Noah leads Real Estate Management Partners as Broker/Partner from our downtown Tampa office.</p>
    <p>Call or email with a question about your rental, and talk with a local team that works here in Tampa Bay.</p>
    <div class="btn-row"><a class="btn btn-primary" href="tel:+18134942595">Call (813) 494-2595</a><a class="btn btn-outline" href="/about-contact">About our company</a></div>
  </div>
</div></section>

<section class="dark" aria-labelledby="switch-h"><div class="wrap cols-2">
  <div>
    <h2 id="switch-h">Unhappy with your current manager?</h2>
    <p>Switching takes a few weeks of paperwork on our side and very little on yours. Your residents stay in place and keep paying rent without interruption.</p>
    <div class="btn-row"><a class="btn btn-light" href="/owners#switching">How switching works</a></div>
  </div>
  <ol class="steps">
    <li><div><h3>Free analysis and proposal</h3><p>We review the home, the current lease and your goals.</p></div></li>
    <li><div><h3>Sign and give notice</h3><p>You sign our agreement and send notice under your current contract.</p></div></li>
    <li><div><h3>We handle the handoff</h3><p>Leases, deposits, keys and records move to us, and we introduce ourselves to your residents.</p></div></li>
    <li><div><h3>Your portal goes live</h3><p>You see rent, repairs and statements online from the first month.</p></div></li>
  </ol>
</div></section>

<section class="band" aria-labelledby="homes-h"><div class="wrap"><div class="section-head"><h2 id="homes-h">Homes for rent now</h2></div>{listings_block(3)}<div class="btn-row"><a class="btn btn-outline" href="/rentals">See all rentals</a></div></div></section>
<section class="extras" aria-labelledby="extras-h"><div class="wrap">
  <div class="section-head"><h2 id="extras-h">Help with everything around the rental</h2><p class="lead">From the first utility bill to the next repair, start here.</p></div>
  <div class="cols-3">
    <div class="panel"><h3>Just moved in?</h3><p>Set up utilities, internet and renters insurance with one checklist. Pizza is on us.</p><p class="fine">A $15 pizza gift card will be emailed to you upon move-in. One per household.</p><p><a href="/welcome">Open the welcome guide</a></p></div>
    <div class="panel"><h3>Own a rental?</h3><p>Ask us for an introduction to an A/C company, a contractor, internet service or other home services.</p><p><a href="/owner-partners">See owner partners</a></p></div>
    <div class="panel"><h3>Do great work?</h3><p>We work with licensed, insured local trades. Apply to join our vendor list.</p><p><a href="/vendors">Become a vendor</a></p></div>
  </div>
</div></section>

<section id="areas" aria-labelledby="areas-h"><div class="wrap">
  <div class="section-head"><h2 id="areas-h">Where we manage</h2><p class="lead">Five counties around Tampa Bay, all within reach of our downtown Tampa office.</p></div>
  {areas_block()}
</div></section>

<section class="sun" aria-labelledby="proof-h"><div class="wrap cols-2">
  <div>
    <p class="big-stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</p>
    <h2 id="proof-h">5.0 on Google</h2>
    <p class="lead">Read what people say about working with us, or leave a review of your own.</p>
    <div class="btn-row"><a class="btn btn-dark" href="{GOOGLE_REVIEWS}">Read our Google reviews</a><a class="btn btn-outline" href="{WRITE_REVIEW}">Write a review</a></div>
  </div>
  <div class="panel">
    <h3>Locally owned since 2014</h3>
    <p>Real Estate Management Partners is a Tampa brokerage led by Noah B. Bressack, Broker/Partner. Besides management, we help clients buy and sell homes and offer lease-to-own options.</p>
    <p><a href="/about-contact">About our team</a> &nbsp; <a href="/vendors">Vendors</a></p>
  </div>
</div></section>
"""
    return page("/", "Tampa Bay Property Management | Real Estate Management Partners",
                "Local, broker-owned property management in Tampa, St. Petersburg and across Hillsborough, Pinellas, Pasco, Polk and Manatee counties. Get a free rental analysis.",
                body, schema())


def owners():
    from growth import owner_cards
    services = "".join(f'<div class="panel"><h3>{t}</h3><p>{d}</p></div>' for t, d in SERVICES)
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Owners</p>
  <h1>Property management for Tampa Bay owners</h1>
  <p class="lead">We lease, collect, maintain and report, so your rental earns without taking over your week.</p>
  <div class="btn-row"><a class="btn btn-primary" href="/rent-estimate">Get a free rental analysis</a><a class="btn btn-outline" href="{TEL}">Call {PHONE}</a></div>
</div></div>
<section><div class="wrap">
  <div class="section-head"><h2>What full-service management includes</h2></div>
  <div class="cols-3">{services}
    <div class="panel"><h3>Online owner portal</h3><p>Statements, payouts, work orders and documents in one login, any time.</p></div>
    <div class="panel"><h3>Resident app</h3><p>Residents pay rent and report repairs from their phone, which means fewer missed payments and fewer surprises.</p></div>
  </div>
</div></section>
{owner_cards()}
<section class="dark" id="switching"><div class="wrap cols-2">
  <div><h2>Switching managers</h2><p>Most owners who switch tell us they waited too long. The process is straightforward, and your residents keep living there and paying rent the whole time.</p>
  <p>Check your current management agreement for its notice period and any termination terms before you give notice. We can review it with you.</p></div>
  <ol class="steps">
    <li><div><h3>Free analysis and proposal</h3><p>We review the home, the current lease and your goals, and send a written proposal.</p></div></li>
    <li><div><h3>Sign and give notice</h3><p>You sign our agreement and send notice to your current manager.</p></div></li>
    <li><div><h3>Transfer</h3><p>We collect leases, security deposits, keys, records and resident contacts from your current manager.</p></div></li>
    <li><div><h3>Welcome residents</h3><p>Residents get our contact details and Resident Center access for rent and repairs.</p></div></li>
    <li><div><h3>Portal live</h3><p>You see rent, repairs and statements online from the first month.</p></div></li>
  </ol>
</div></section>
<section><div class="wrap cols-2">
  <div><h2>Owner questions</h2>{faq(OWNER_FAQ)}</div>
  <div>{analysis_form("rental-analysis-owners")}</div>
</div></section>
"""
    from extra import faq_schema
    return page("/owners", "Property Management Services for Owners | Real Estate Management Partners",
                "Full-service property management in Tampa Bay: marketing, screening, rent collection, maintenance, inspections and monthly owner statements.", body, faq_schema(OWNER_FAQ))


def rent_estimate():
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Free rental analysis</p>
  <h1>What could your home rent for?</h1>
  <p class="lead">Tell us about the property. A local manager reviews comparable rentals and sends you an estimated rent range and a management proposal.</p>
</div></div>
<section><div class="wrap cols-2">
  {analysis_form("rental-analysis-page", "Request your free analysis")}
  <div>
    <h2>What you'll get</h2>
    <ul class="checklist">
      <li><strong>Estimated monthly rent</strong>Based on similar homes nearby that are listed or recently leased.</li>
      <li><strong>Leasing plan</strong>When to list, how to price for the season, and any prep that would raise the rent.</li>
      <li><strong>Management proposal</strong>Every fee in writing, with what is included.</li>
      <li><strong>No obligation</strong>Use it to decide, compare or just plan ahead.</li>
    </ul>
    <p class="fine" style="margin-top:1.5rem">Prefer to talk? Call <a href="{TEL}">{PHONE}</a>.</p>
  </div>
</div></section>
"""
    return page("/rent-estimate", "Free Rental Analysis | Real Estate Management Partners",
                "Find out what your Tampa Bay rental could rent for. Free, no-obligation rental analysis and management proposal from a local broker.", body)


def rentals():
    from growth import listings_block
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Rentals</p>
  <h1>Homes for rent around Tampa Bay</h1>
  <p class="lead">Browse current homes with photos, rent, beds, baths and move-in dates, then apply online.</p>
  <div class="btn-row"><a class="btn btn-primary" href="{RENTALS}">See all available rentals</a><a class="btn btn-outline" href="{APPLY}">Apply online</a></div>
</div></div>
<section><div class="wrap"><div class="section-head"><h2>Available now</h2><p>Updated automatically from our leasing system.</p></div>{listings_block()}</div></section>
<section class="band"><div class="wrap cols-2">
  <div>
    <h2>How renting with us works</h2>
    <ol class="steps">
      <li><div><h3>Find a home</h3><p>Browse the listings and note the move-in date and requirements for each home.</p></div></li>
      <li><div><h3>Tour it</h3><p><a href="/tour">Request a tour</a> or call {PHONE}.</p></div></li>
      <li><div><h3>Apply online</h3><p>One application per adult. Fees are shown before you pay.</p></div></li>
      <li><div><h3>Sign and move in</h3><p>Once approved, sign your lease online, pay move-in funds and set up the Resident Center app.</p></div></li>
    </ol>
  </div>
  <div>
    <div class="notice warn"><p><strong>Protect yourself from rental scams.</strong> We never ask for money by wire transfer, gift card or payment app to see or hold a home, and we never rent a home sight unseen through social media. If in doubt, call us at <a href="{TEL}">{PHONE}</a>.</p></div>
    <h2 style="margin-top:2rem">Renter questions</h2>
    {faq([
        ("Do you allow pets?", "Pet policies are set per home and shown on each listing. Assistance animals are not pets and are handled under fair housing law."),
        ("What do you look at when screening?", "Each home has written criteria that we apply the same way to every applicant, typically covering income, rental history, credit and background. Ask for the criteria for any home before you apply."),
        ("How much is the application fee?", "The fee is shown in the online application before you pay."),
        ("Do you have lease-to-own homes?", "Yes, on select homes. See our <a href=\"/lease-to-own\">lease-to-own page</a>."),
    ])}
  </div>
</div></section>
<section><div class="wrap cols-2">
  <div><h2>Get new listings first</h2><p>Tell us what you're looking for and we'll email you when a matching home becomes available.</p></div>
  <form class="card-form" name="rental-alerts" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
    <input type="hidden" name="form-name" value="rental-alerts">
    <input type="hidden" name="subject" value="New rental alert sign-up">
    <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
    <div class="field-row">
      <div class="field"><label for="ra-name">Name</label><input id="ra-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="ra-email">Email</label><input id="ra-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="ra-area">Area or city</label><input id="ra-area" name="area" placeholder="e.g. Riverview"></div>
      <div class="field"><label for="ra-beds">Bedrooms</label><select id="ra-beds" name="bedrooms"><option>Any</option><option>1+</option><option>2+</option><option>3+</option><option>4+</option></select></div>
    </div>
    <div class="field"><label for="ra-max">Maximum monthly rent</label><input id="ra-max" name="max_rent" inputmode="numeric" placeholder="e.g. 2,200"></div>
    <button class="btn btn-primary" type="submit">Send me new listings</button>
    <p class="form-status fine" role="status"></p>
  </form>
</div></section>
"""
    return page("/rentals", "Homes for Rent in Tampa Bay | Real Estate Management Partners",
                "Browse available rental homes in Tampa, St. Petersburg, Riverview and across Tampa Bay. Tour, apply online and get new-listing alerts.", body)


def residents():
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Residents</p>
  <h1>Resident center</h1>
  <p class="lead">Pay rent, set up autopay, request repairs and find your documents online.</p>
  <div class="btn-row"><a class="btn btn-primary" href="{PORTAL}">Sign in to pay rent</a><a class="btn btn-outline" href="{PORTAL}">Request a repair</a></div>
</div></div>
<section><div class="wrap">
  <div class="notice warn"><p><strong>Emergency?</strong> For fire, a gas smell or anyone in danger, call 911 first. For urgent repairs such as flooding or no water, call us right away at <a href="{TEL}">{PHONE}</a>.</p></div>
</div></section>
<section style="padding-top:0"><div class="wrap cols-3">
  <div class="panel"><h3>Pay rent</h3><p>Pay online by bank account or card, see your balance and payment history, and turn on autopay so rent is never late.</p><p><a href="{PORTAL}">Go to the Resident Center</a></p></div>
  <div class="panel"><h3>Request a repair</h3><p>Describe the problem, add photos and tell us the best times to enter. You'll get updates as it is scheduled and completed.</p><p><a href="{PORTAL}">Submit a request</a></p></div>
  <div class="panel"><h3>Get the app</h3><p>The Resident Center app, powered by Buildium, puts rent, repairs and messages on your phone.</p><p><a href="{IOS_APP}">iPhone</a> &nbsp; <a href="{ANDROID_APP}">Android</a></p></div>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="notice"><p><strong>New here?</strong> The <a href="/welcome">welcome guide</a> covers utilities, internet, renters insurance and your move-in pizza gift card.</p><p class="fine">A $15 pizza gift card will be emailed to you upon move-in. One per household.</p></div></div></section>
<section class="band" id="moving-out"><div class="wrap cols-2">
  <div><h2>Moving out</h2><p>Your lease lists the notice you need to give. Send it in writing and plan your move-out inspection with us.</p><p><a href="/move-out">See the move-out checklist</a></p></div>
  <ul class="checklist">
    <li><strong>Give written notice</strong>As required by your lease, and include your move-out date.</li>
    <li><strong>Share your forwarding address</strong>Florida law uses it for deposit notices, so give it to us in writing.</li>
    <li><strong>Clean and return keys</strong>Remove all belongings, return every key, remote and access card.</li>
    <li><strong>Deposit</strong>We send any deposit refund or a written notice of claim within the time Florida law requires.</li>
  </ul>
</div></section>
<section><div class="wrap cols-2">
  <div><h2>Hurricane season</h2><p>Keep the Resident Center app installed so you receive storm notices. Secure outdoor items, know your evacuation zone, and report any storm damage with photos as soon as it is safe.</p></div>
  <div><h2>Renters insurance</h2><p>Your landlord's policy does not cover your belongings. Renters insurance protects your things and your liability, and can be set up through the Resident Center.</p></div>
</div></section>
"""
    return page("/residents", "Residents: Pay Rent and Request Repairs | Real Estate Management Partners",
                "Current residents: pay rent, set up autopay and submit maintenance requests online or in the Resident Center app.", body)


def county(c):
    from local import tips
    cities = "".join(f"<li>{x}</li>" for x in c["cities"])
    others = "".join(f'<li><a href="/{o["slug"]}">{o["name"]}</a></li>' for o in COUNTIES if o is not c)
    services = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in SERVICES)
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / <a href="/#areas">Areas</a> / {c["name"]}</p>
  <h1>{c["name"]} property management</h1>
  <p class="lead">{c["intro"]}</p>
  <div class="btn-row"><a class="btn btn-primary" href="/rent-estimate">Get a free rental analysis</a><a class="btn btn-outline" href="/rentals">{c["short"]} homes for rent</a></div>
</div></div>
<section><div class="wrap cols-2">
  <div>
    <h2>Communities we serve in {c["short"]}</h2>
    <ul class="checklist">{cities}</ul>
    <p class="fine" style="margin-top:1rem">Don't see your town? Call <a href="{TEL}">{PHONE}</a>; we likely cover it.</p>
  </div>
  <div>{analysis_form("rental-analysis-" + c["short"].lower(), "Free " + c["short"] + " rental analysis")}</div>
</div></section>
<section class="band"><div class="wrap cols-2">
  <div><h2>Full-service management in {c["short"]}</h2><p>The same team and the same standards across every county: one point of contact, online statements and a resident app that keeps rent and repairs moving.</p><p><a href="/owners">All owner services</a></p></div>
  <ul class="checklist">{services}</ul>
</div></section>
{tips(c["slug"], c["short"])}
<section class="band"><div class="wrap"><h2>Other areas</h2><ul class="checklist cols-2" style="max-width:720px">{others}</ul></div></section>
"""
    return page("/" + c["slug"], f"{c['name']} Property Management | Real Estate Management Partners",
                f"Property management in {', '.join(c['cities'][:4])} and across {c['name']}, FL. Local broker, free rental analysis.", body)


def about():
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / About &amp; contact</p>
  <h1>A Tampa brokerage, locally owned since 2014</h1>
  <p class="lead">Real Estate Management Partners manages rental homes, helps clients buy and sell, and offers lease-to-own options across Tampa Bay.</p>
</div></div>
<section><div class="wrap cols-2">
  <div>
    <figure class="portrait portrait-sm"><img src="/assets/noah-bressack.webp" width="480" height="640" alt="Noah B. Bressack, Broker/Partner"></figure>
    <h2>Who we are</h2>
    <p>We are a licensed Florida real estate brokerage led by Noah B. Bressack, Broker/Partner. Our office is in downtown Tampa, and our team is reachable by phone or email seven days a week.</p>
    <p>We are members of NARPM, the National Association of Residential Property Managers, and of the Realtor&reg; association.</p>
    <h2 style="margin-top:2rem">Contact</h2>
    <p><strong>{BRAND}</strong><br>Licensed real estate broker<br>{ADDRESS}<br>Phone: <a href="{TEL}">{PHONE}</a><br>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p><a href="{GOOGLE_REVIEWS}">Read our Google reviews</a> &nbsp; <a href="{WRITE_REVIEW}">Write a review</a></p>
  </div>
  <form class="card-form" name="contact" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
    <h2>Send us a message</h2>
    <input type="hidden" name="form-name" value="contact">
    <input type="hidden" name="subject" value="New website message">
    <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
    <div class="field"><label for="c-name">Name</label><input id="c-name" name="name" required autocomplete="name"></div>
    <div class="field-row">
      <div class="field"><label for="c-phone">Phone</label><input id="c-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" required autocomplete="email"></div>
    </div>
    <div class="field"><label for="c-about">I am a</label><select id="c-about" name="i_am"><option>Property owner</option><option>Renter looking for a home</option><option>Current resident</option><option>Buyer or seller</option><option>Vendor</option><option>Other</option></select></div>
    <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="message" required></textarea></div>
    <button class="btn btn-primary" type="submit">Send message</button>
    <p class="form-status fine" role="status"></p>
    <p class="fine">Current residents: for repairs, use the <a href="{PORTAL}">Resident Center</a> so your request is tracked.</p>
  </form>
</div></section>
"""
    return page("/about-contact", "About and Contact | Real Estate Management Partners",
                "Contact Real Estate Management Partners, a locally owned Tampa property management and real estate brokerage since 2014.", body)


def lease_to_own():
    from growth import form, fld, contact
    f = "bs"
    ask = form("buy-sell-request", "Tell us what you're looking for", "New buyer, seller or lease-to-own lead", fld(f, "interest", "I'm interested in", options=["Lease to own", "Buying a home", "Buying a rental", "Selling a home"]) + contact(f) + fld(f, "area", "City or area") + fld(f, "budget", "Monthly budget or price range", required=False) + fld(f, "message", "Anything else we should know", "area", False), "Send my request")
    body = f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Lease to own</p>
  <h1>Rent now, with a path to buy</h1>
  <p class="lead">On select homes, a lease-to-own agreement lets you live in the home while working toward buying it.</p>
  <div class="btn-row"><a class="btn btn-primary" href="#request">Ask what's available</a><a class="btn btn-outline" href="{TEL}">Call {PHONE}</a></div>
</div></div>
<section id="request"><div class="wrap cols-2">
  <div><h2>How lease to own works</h2><p>Each home has its own terms for the purchase price, the option period and any option fee. We walk you through them before you sign, and we recommend reviewing the agreement with your own attorney or lender.</p>
  <h2 style="margin-top:2rem">Buying or selling?</h2><p>Our brokerage also helps buyers and sellers across Tampa Bay, including investors looking for their next rental. Tell us what you need and we'll follow up.</p>
  <p><a href="/credit-help">Working on your credit first?</a></p></div>
  {ask}
</div></section>
"""
    return page("/lease-to-own", "Lease to Own Homes in Tampa Bay | Real Estate Management Partners",
                "Lease-to-own homes in Tampa Bay: live in the home now with an option to buy later.", body)


def accessibility():
    body = f"""
<div class="page-head"><div class="wrap"><h1>Accessibility</h1></div></div>
<section><div class="wrap">
  <p>{BRAND} wants everyone to be able to use this website, including people who use assistive technology.</p>
  <p>We design and test this site against the Web Content Accessibility Guidelines (WCAG) 2.2, Level AA. That includes keyboard navigation, visible focus, text alternatives for images, sufficient color contrast and form labels that work with screen readers.</p>
  <p>Some content comes from other services we link to, such as our online rental application and Resident Center. We work with those providers on accessibility, but we do not control their pages.</p>
  <h2>Need help or found a problem?</h2>
  <p>Call <a href="{TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>. Tell us the page and what went wrong, and we will help you get the information or complete the task another way while we fix it.</p>
  <p class="fine">Last reviewed: December 2026.</p>
</div></section>"""
    return page("/accessibility", "Accessibility | Real Estate Management Partners", "Our commitment to an accessible website and how to get help.", body)


def privacy():
    body = f"""
<div class="page-head"><div class="wrap"><h1>Privacy policy</h1></div></div>
<section><div class="wrap">
  <p>This policy explains what {BRAND} collects through this website and how we use it.</p>
  <h2>What we collect</h2>
  <p>When you fill out a form or use the help chat, we collect what you enter, such as your name, phone, email, property address and message. With each form we also record the first page you visited, the website that sent you and any ad campaign name, so we know which marketing works. We also collect basic, non-identifying site usage information to understand how the site is used.</p>
  <h2>How we use it</h2>
  <p>We use your information to respond to your request, provide rental analyses and management proposals, send listing alerts you ask for, and operate our business. We do not sell your personal information.</p>
  <h2>Texts and calls</h2>
  <p>If you give us your phone number, we may call or text you about your request. You can ask us to stop at any time by replying STOP or telling us.</p>
  <h2>Other services</h2>
  <p>Rental applications, rent payments and resident and owner accounts are handled by our property management software provider, Buildium, under its own privacy policy. Website forms are processed by our hosting provider, Netlify.</p>
  <h2>Questions</h2>
  <p>Contact us at <a href="mailto:{EMAIL}">{EMAIL}</a> or <a href="{TEL}">{PHONE}</a>.</p>
  <p class="fine">Last updated: December 2026.</p>
</div></section>"""
    return page("/privacy", "Privacy Policy | Real Estate Management Partners", "How Real Estate Management Partners collects and uses information from this website.", body)


def thank_you():
    body = f"""
<div class="page-head"><div class="wrap">
  <h1>Thanks, we have your request</h1>
  <p class="lead">A member of our team will follow up using the details you gave. If it's urgent, call <a href="{TEL}">{PHONE}</a>.</p>
  <div class="btn-row"><a class="btn btn-primary" href="/">Back to home</a><a class="btn btn-outline" href="/rentals">Browse rentals</a></div>
</div></div>
<section><div class="wrap cols-3">
  <div class="panel"><h2 style="font-size:var(--step-1)">Own a rental?</h2><p>See what you'd keep each month after costs.</p><p><a href="/net-income-calculator">Try the calculator</a></p></div>
  <div class="panel"><h2 style="font-size:var(--step-1)">Prefer to talk?</h2><p>Pick a day and time for a call about your rental.</p><p><a href="/book-a-call">Book a call</a></p></div>
  <div class="panel"><h2 style="font-size:var(--step-1)">Know someone we can help?</h2><p>Introduce a rental owner or someone looking for a home.</p><p><a href="/refer">Make an introduction</a></p></div>
</div></section>"""
    return page("/thank-you", "Thank You | Real Estate Management Partners", "We received your request.", body)


def not_found():
    body = """
<div class="page-head"><div class="wrap">
  <h1>That page isn't here</h1>
  <p class="lead">It may have moved when we rebuilt our website. Try one of these instead.</p>
  <div class="btn-row"><a class="btn btn-primary" href="/owners">Owner services</a><a class="btn btn-outline" href="/rentals">Available rentals</a><a class="btn btn-outline" href="/residents">Pay rent or request a repair</a></div>
</div></div>"""
    return page("/404", "Page Not Found | Real Estate Management Partners", "Page not found.", body)


FORMS_SKELETON = """<!doctype html>
<html><head><meta name="robots" content="noindex"></head><body>
<!-- Static copy of the chat assistant's form so Netlify detects it. -->
<form name="chat-lead" data-netlify="true" netlify-honeypot="bot-field" hidden>
  <input type="hidden" name="form-name" value="chat-lead">
  <input name="bot-field"><input name="kind"><input name="page">
  <input name="name"><input name="phone"><input name="email" type="email">
  <input name="property"><input name="message">
</form>
</body></html>
"""

REDIRECTS_T = """# Old Wix URLs -> new pages (county page URLs are unchanged)
/rental-search        /rentals         301
/home                 /                301
/property-management  /owners          301
/for-owners           /owners          301
/lease-purchase-properties  /lease-to-own  301
/contact              /about-contact   301
/properties-for-sale  /lease-to-own    301
{extra_redirects}/blog                 /resources/      301
/blog/*               /resources/      301
/post/*               /resources/      301
"""

HEADERS = """/*
  X-Frame-Options: SAMEORIGIN
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()

/assets/*
  Cache-Control: public, max-age=604800
"""


import hashlib
def _v(f):
    return hashlib.sha1(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", f), "rb").read()).hexdigest()[:8]


def write(path, content):
    if path.endswith(".html"):
        import re
        src = "".join(f'<input type="hidden" name="{n}">' for n in ("first_page", "came_from", "campaign"))
        content = re.sub(r'(<form\b[^>]*data-ajax[^>]*>)', lambda m: m.group(1) + src, content)
        for f in ("site.css", "site.js", "chat.js"):
            content = content.replace(f"/assets/{f}\"", f"/assets/{f}?v={_v(f)}\"")
    full = os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree("assets", os.path.join(OUT, "assets"))
    write("index.html", home())
    write("owners.html", owners())
    write("rent-estimate.html", rent_estimate())
    write("rentals.html", rentals())
    write("residents.html", residents())
    for c in COUNTIES:
        write(c["slug"] + ".html", county(c))
    write("about-contact.html", about())
    write("lease-to-own.html", lease_to_own())
    write("accessibility.html", accessibility())
    write("privacy.html", privacy())
    write("thank-you.html", thank_you())
    write("404.html", not_found())
    write("__forms.html", FORMS_SKELETON)
    import extra, movein
    write("move-in.html", movein.move_in_page()[1])
    for path, html_out in extra.all_pages():
        fname = path.strip("/") + (".html" if path.count("/") > 1 or path.startswith("/es/") else ".html")
        if path in ("/resources", "/newsletters"):
            fname = path.strip("/") + "/index.html"
        write(fname, html_out)
    write("_redirects", REDIRECTS_T.replace("{extra_redirects}", extra.redirects()))
    write("_headers", HEADERS)
    robots = ("User-agent: *\nAllow: /\nSitemap: " + DOMAIN + "/sitemap.xml\n") if LAUNCH else "User-agent: *\nDisallow: /\n"
    write("robots.txt", robots)
    urls = ["/", "/resources/", "/owners", "/rent-estimate", "/rentals", "/residents", "/welcome", "/owner-partners"] + [p for p, _ in __import__("growth").growth_pages() + __import__("news").news_pages() if p != "/newsletters"] + ["/newsletters/"] + ["/about-contact", "/lease-to-own",
            "/accessibility", "/privacy", "/vendors", "/net-income-calculator", "/why-hire-a-property-manager",
            "/es/alquileres", "/es/residentes"] + ["/" + c["slug"] for c in COUNTIES] + [p for p, _ in __import__("extra").all_pages() if p.startswith("/resources/") or p.endswith("-property-management")]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    print("built", len(urls), "pages", "(launch)" if LAUNCH else "(staging, noindex)")


if __name__ == "__main__":
    main()
