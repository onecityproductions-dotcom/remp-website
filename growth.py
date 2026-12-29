"""Pages that win and serve customers: sample report, agents, referrals, tours, calls, pricing, owner types, move-out, credit help."""
from build import page, esc, faq, analysis_form, PHONE, TEL, PORTAL, RENTALS, APPLY, EMAIL

SUFFIX = " | Real Estate Management Partners"


def top(title, lead, crumb, parent=None, buttons=""):
    mid = f'<a href="{parent[0]}">{parent[1]}</a> / ' if parent else ""
    btn = f'<div class="btn-row">{buttons}</div>' if buttons else ""
    return f"""<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / {mid}{crumb}</p>
  <h1>{title}</h1><p class="lead">{lead}</p>{btn}
</div></div>"""


def fld(form, name, label, kind="text", required=True, options=None, ac="", ph=""):
    i, r = f"{form}-{name}", " required" if required else ""
    a = f' autocomplete="{ac}"' if ac else ""
    p = f' placeholder="{esc(ph)}"' if ph else ""
    lab = label if required or options else f"{label} (optional)"
    if options:
        c = f'<select id="{i}" name="{name}">' + "".join(f"<option>{o}</option>" for o in options) + "</select>"
    elif kind == "area":
        c = f'<textarea id="{i}" name="{name}"{r}{p}></textarea>'
    else:
        c = f'<input id="{i}" name="{name}" type="{kind}"{r}{a}{p}>'
    return f'<div class="field"><label for="{i}">{lab}</label>{c}</div>'


def row(a, b):
    return f'<div class="field-row">{a}{b}</div>'


def contact(f):
    return fld(f, "name", "Your name", ac="name") + row(fld(f, "phone", "Phone", "tel", ac="tel"), fld(f, "email", "Email", "email", ac="email"))


def form(name, heading, subject, fields, button, note="", consent=""):
    chk = f'<p class="fine"><label><input type="checkbox" name="consent" value="yes" required> {consent}</label></p>' if consent else ""
    n = f'<p class="fine">{note}</p>' if note else ""
    return f"""<form class="card-form" name="{name}" method="POST" action="/thank-you" data-netlify="true" netlify-honeypot="bot-field" data-ajax>
  <h2>{heading}</h2>
  <input type="hidden" name="form-name" value="{name}"><input type="hidden" name="subject" value="{subject}">
  <p class="hp"><label>Leave this blank <input name="bot-field"></label></p>
  {fields}{chk}
  <button class="btn btn-primary" type="submit">{button}</button>
  <p class="form-status fine" role="status"></p>{n}
</form>"""


def two(left, right):
    return f'<section><div class="wrap cols-2"><div>{left}</div><div>{right}</div></div></section>'


def checks(items):
    return '<ul class="checklist">' + "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in items) + "</ul>"


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><div><h3>{t}</h3><p>{d}</p></div></li>" for t, d in items) + "</ol>"


def out(path, title, desc, body):
    return path, page(path, title + SUFFIX, desc, body)


def sample_report():
    nums = "".join(f'<div class="panel"><p class="result-label" style="color:var(--slate)">{t}</p><p class="report-num">{n}</p><p class="fine">{d}</p></div>' for t, n, d in [
        ("Listing views", "412", "Up from 365 last week"), ("New questions", "9", "All answered"), ("Tours", "4", "2 more booked"), ("Applications", "1", "In screening")])
    body = top("See what an owner update looks like", "Owners shouldn't have to call to find out what's going on. Here's a sample update for a home that's on the market.", "Sample owner report", ("/owners", "Owners")) + f"""
<section><div class="wrap"><div class="report">
  <p class="notice"><strong>Sample only.</strong> The home, numbers and notes below are made up to show the format.</p>
  <div class="section-head" style="margin-top:1.5rem"><h2>Weekly update: 123 Sample Street, Tampa</h2><p>3 bed, 2 bath house. Listed at $2,300 a month. Week 2 on the market.</p></div>
  <div class="report-grid">{nums}</div>
  <div class="cols-2" style="margin-top:2rem">
    <div><h3>What we did</h3><ul><li>Showed the home four times</li><li>Replaced two photos with brighter ones</li><li>Followed up with everyone who toured</li></ul></div>
    <div><h3>What renters said</h3><ul><li>Liked the yard and the kitchen</li><li>Two asked about the age of the A/C</li></ul></div>
  </div>
  <h3 style="margin-top:1.5rem">What we suggest next</h3><p>Keep the rent at $2,300 while we screen the current application. If it isn't approved, consider $2,250 next week.</p>
</div></div></section>
<section class="band"><div class="wrap cols-2"><div><h2>Once your home is rented</h2><p>Your owner portal shows rent, repairs, statements and documents at any time, and you get a monthly statement.</p>
<p>Before you sign, we agree on which updates you'll get and how often.</p><div class="btn-row"><a class="btn btn-primary" href="/book-a-call">Talk to us about your rental</a></div></div>
{analysis_form("sample-report")}</div></section>"""
    return out("/sample-owner-report", "Sample Owner Report", "See a sample update for Tampa Bay rental owners, with listing views, questions, tours, applications and what we suggest next.", body)


def book_call():
    f = "bc"
    fields = contact(f) + fld(f, "address", "Rental address or area", required=False) + row(fld(f, "day", "Best day", "date"), fld(f, "time", "Best time", options=["Morning (9 to 12)", "Afternoon (12 to 5)", "Early evening (5 to 7)"])) + fld(f, "topic", "What would you like to talk about?", options=["Managing a rental I own", "Switching from another manager", "Renting out a home for the first time", "Buying a rental", "Something else"])
    body = top("Book a call about your rental", "Pick a time that suits you. We'll confirm it by phone or email.", "Book a call", ("/owners", "Owners")) + two(
        "<h2>What we'll cover</h2>" + checks([("Your home", "What it could rent for and what would help it rent faster."), ("Your goals", "Whether you want steady income, less work or a plan to sell later."), ("Our fees", "What we charge, what's included and what isn't."), ("Next steps", "A written proposal if you'd like one. No pressure to sign.")]) + f'<p style="margin-top:1.5rem">Need an answer now? Call <a href="{TEL}">{PHONE}</a>.</p>',
        form("book-call", "Choose a time", "New owner lead: call request", fields, "Request this time", "This is a request. Your call is set once we confirm it."))
    return out("/book-a-call", "Book a Call", "Pick a day and time to talk with a local Tampa Bay property manager about your rental. Get answers on rent, fees and switching managers.", body)


FEES = """<section class="fees"><div class="wrap"><h2>Our usual fees</h2><dl>
  <div><dt>Management</dt><dd>7% to 10%</dd><dd class="what">of the rent, based on location and number of units</dd></div>
  <div><dt>Leasing</dt><dd>50% to 100%</dd><dd class="what">of the first month's rent, for marketing, tours, screening and the lease</dd></div>
  <div><dt>Lease renewal</dt><dd>2%</dd><dd class="what">of the yearly rent. That's $480 on a home renting for $2,000 a month</dd></div>
</dl></div></section>"""


def pricing():
    body = top("What property management costs", "Here are our usual fees. Your exact rate depends on the home, the location and how many units you have, and it's in writing before you sign.", "Pricing", ("/owners", "Owners"), '<a class="btn btn-primary" href="/rent-estimate">Get my written quote</a><a class="btn btn-outline" href="/book-a-call">Book a call</a>') + FEES + two(
        "<h2>What else to know</h2>" + checks([("More units can mean a lower rate", "Tell us how many you have and we'll talk about it."), ("Repairs", "You set the amount that needs your approval first."), ("Final fees", "The fees above are typical ranges, not a quote. Your management agreement sets them.")]),
        "<h2>What you'll get from us</h2>" + checks([("One written proposal", "Every fee, what it covers and when it applies."), ("Your approval limit", "You choose the repair amount that needs your OK."), ("A rent estimate", "So you can see what you'd keep each month.")]) + '<p style="margin-top:1.5rem">Want to run your own numbers? Try the <a href="/net-income-calculator">net income calculator</a>.</p>')
    body += f'<section class="band"><div class="wrap cols-2"><div><h2>Get your quote</h2><p>Tell us about the home. You\'ll see an estimated rent, and we\'ll follow up with your proposal.</p></div>{analysis_form("pricing")}</div></section>'
    return out("/pricing", "Property Management Pricing", "Our usual Tampa Bay property management, leasing and renewal fees, plus how to get a written quote and an instant rent estimate for your home.", body)


def agents():
    f = "ag"
    fields = contact(f) + row(fld(f, "brokerage", "Your brokerage"), fld(f, "license", "Florida license number")) + fld(f, "client_need", "Your client", options=["Owns a home to rent out", "Is buying a rental", "Can't sell yet and may rent", "Is unhappy with their manager"]) + fld(f, "area", "Property city or area") + fld(f, "message", "Anything else we should know", "area", False)
    body = top("Agents: send us the rental, keep the sale", "When your client needs a property manager, we handle the rental. When they're ready to sell, we send them back to you.", "For agents") + two(
        "<h2>How it works</h2>" + steps([("Introduce your client", "Send us the details, or ask us to join a call."), ("We take care of the rental", "Marketing, screening, rent, repairs and reports."), ("You stay their agent", "We note you as the agent on file and tell you if your client asks about selling.")]) + "<h2 style=\"margin-top:2rem\">Good times to call us</h2>" + checks([("The listing isn't selling", "Renting can cover costs while your client waits."), ("Your buyer is an investor", "We can estimate the rent before they make an offer."), ("Your client is moving away", "They keep the home and leave the work to us.")]),
        form("agent-referral", "Refer a client", "New owner lead: agent referral", fields, "Send referral", "Any referral fee is agreed in writing between brokerages.", "My client has agreed to be contacted, or I'd like REMP to contact me first."))
    return out("/agents", "For Real Estate Agents", "Tampa Bay real estate agents: refer a rental owner or investor client to a licensed property manager and stay their agent for the sale.", body)


def refer():
    f = "rf"
    fields = fld(f, "who", "Who are you referring?", options=["A rental owner", "Someone looking for a home"]) + fld(f, "friend_name", "Their name") + row(fld(f, "friend_phone", "Their phone", "tel", False), fld(f, "friend_email", "Their email", "email", False)) + fld(f, "details", "What do they need?", "area", False) + contact(f)
    body = top("Know someone we can help?", "Introduce a rental owner or someone looking for a home. We'll take it from there.", "Refer someone") + two(
        "<h2>What happens next</h2>" + steps([("You introduce them", "Check with them first, then send us their details."), ("We reach out once", "We'll say you suggested us and ask how we can help."), ("They decide", "No pressure, and we don't pass their details to anyone else.")]) + '<p style="margin-top:1.5rem">Are you a licensed agent? Use the <a href="/agents">agent page</a>.</p>',
        form("referral", "Make an introduction", "New referral", fields, "Send introduction", "", "They know I'm sharing their details and are happy to hear from you."))
    return out("/refer", "Refer Someone", "Refer a rental owner or renter to Real Estate Management Partners in Tampa Bay.", body)


def tour():
    f = "tr"
    fields = fld(f, "home", "Which home?", ph="Address, or tell us what you're looking for") + contact(f) + row(fld(f, "day", "Best day", "date"), fld(f, "time", "Best time", options=["Morning", "Afternoon", "Early evening"])) + fld(f, "move_in", "When do you want to move?", "date", False) + fld(f, "message", "Questions about the home", "area", False)
    body = top("Request a tour", "Tell us which home you'd like to see and when. We'll confirm the time with you.", "Request a tour", ("/rentals", "Rentals")) + two(
        "<h2>Before you visit</h2>" + checks([("Wait for a confirmation", "Please don't go to the home until we've confirmed, since someone may live there."), ("Bring photo ID", "We may ask for it at the tour."), ("Know the total cost", "Ask about the deposit, application fee, utilities and pet rules for that home.")]) + f'<div class="notice warn" style="margin-top:1.5rem"><p><strong>Never pay to see a home.</strong> We don\'t ask for wire transfers, gift cards or payment apps to tour or hold a home. Not sure it\'s us? Call <a href="{TEL}">{PHONE}</a>.</p></div>',
        form("tour-request", "Choose a time", "New renter lead: tour request", fields, "Request a tour", "We follow fair housing law and use the same written criteria for every applicant."))
    return out("/tour", "Request a Tour", "Request a tour of a rental home in Tampa, St. Petersburg, Riverview or nearby. Choose a day and time and we'll confirm it with you.", body)


def move_out():
    f = "mo"
    fields = contact(f) + fld(f, "address", "Home you're leaving") + row(fld(f, "last_day", "Last day in the home", "date"), fld(f, "keys", "How will you return keys?", options=["At the office", "At the inspection", "Not sure yet"])) + fld(f, "forwarding", "Forwarding address for your deposit") + fld(f, "message", "Anything we should know", "area", False)
    body = top("Moving out", "What to do, and when, so your move goes smoothly and your deposit is handled on time.", "Moving out", ("/residents", "Residents")) + two(
        "<h2>Move-out checklist</h2>" + steps([("Give written notice", "Your lease says how much notice you need and how to send it."), ("Tell us your forwarding address", "We need it to send your deposit or any notice about it."), ("Clean every room", "Include the oven, fridge, bathrooms, closets and floors. Take everything with you."), ("Take photos", f'Photograph each room, the appliances and any damage. Keep a copy, and attach them to a message in the <a href="{PORTAL}">Resident Center</a>.'), ("Move your utilities", "Stop or transfer service for your last day, not before."), ("Return all keys", "Include mailbox keys, garage remotes and gate passes.")]) + "<h2 style=\"margin-top:2rem\">About your deposit</h2><p>Under Florida law, a landlord who isn't making a claim has 15 days after you move out to return the deposit. A landlord who plans to keep any of it has 30 days to send you written notice.</p>",
        form("move-out", "Tell us you're moving", "Resident move-out details", fields, "Send move-out details", "This form doesn't replace the written notice your lease requires."))
    return out("/move-out", "Move-Out Guide", "Move-out checklist, forwarding address form and Florida deposit timelines for our residents.", body)


def credit():
    f = "cr"
    fields = contact(f) + fld(f, "goal", "What are you working toward?", options=["Renting a home", "Buying a home", "Lease to own", "Refinancing a rental", "Something else"])
    body = top("Working on your credit?", "Start for free on your own, or ask us to introduce you to a credit specialist.", "Credit help") + two(
        "<h2>Free steps to start with</h2>" + steps([("Get your reports", 'Ask for your reports at <a href="https://www.annualcreditreport.com">annualcreditreport.com</a>, the official free site.'), ("Look for mistakes", "Check names, balances and late payments."), ("Dispute errors", "You can dispute mistakes with each credit bureau yourself, at no cost.")]) + "<p class=\"fine\" style=\"margin-top:1.5rem\">No one can legally promise to remove accurate information from your report. Asking for help here doesn't affect a rental application, and using a credit service won't get an application approved.</p>",
        form("credit-help", "Ask for an introduction", "Credit help introduction", fields, "Ask for an introduction", "Please don't send your Social Security number or account numbers.", "You may share my contact details with a credit specialist, who may call, text or email me."))
    return out("/credit-help", "Credit Help", "Free steps to check your credit, and an introduction to a credit specialist.", body)


SITUATIONS = [
    ("unhappy-with-property-manager", "Unhappy with your manager?", "Unhappy with your property manager?", "You can change managers without disrupting your resident. Here's how it works.",
     [("Calls go unanswered", "You'll know who to call and how we'll keep you updated."), ("Statements don't add up", "Your owner portal shows rent, repairs and payouts."), ("Repairs cost more than expected", "You set the amount that needs your approval."), ("The home sits empty", "We review the price, photos and listing before we relist it.")],
     [("Read your agreement", "Look for the notice period and any fee to end it."), ("Get our proposal", "Compare fees and services side by side before you decide."), ("Give written notice", "Follow the steps in your current agreement."), ("We handle the handoff", "Leases, deposits, keys, records and resident introductions.")]),
    ("out-of-state-owners", "Living out of state?", "Own a Tampa Bay rental from out of state?", "Local help for the home, and a clear view of it from wherever you live.",
     [("Someone nearby", "Our office is in downtown Tampa, and we arrange inspections and repairs locally."), ("Everything online", "Statements, documents and repairs in your owner portal."), ("Storm season", 'Read our <a href="/resources/hurricane-prep-for-rental-owners">hurricane guide for owners</a>.'), ("Paid by direct deposit", "No checks to wait for.")],
     [("Tell us about the home", "Who lives there now, and what needs attention."), ("We visit", "We check the condition and give you a rent estimate."), ("You approve the plan", "Rent, repairs and fees, all in writing."), ("We take over", "You follow along in the portal.")]),
    ("inherited-a-house", "Inherited a home?", "Inherited a home in Tampa Bay?", "You don't have to decide everything today. See what it could rent for before you sell or keep it.",
     [("Who has authority", "Ask the estate's attorney who can sign a lease or management agreement."), ("Insurance", "Tell the insurer the home is empty or will be rented. Coverage can change."), ("Taxes", "A tax professional can explain how renting or selling affects you."), ("Belongings and repairs", "We can suggest what to fix, and what to leave alone, before renting.")],
     [("Get a rent estimate", "It's free, and there's no obligation."), ("Compare your choices", "Rent, sell or wait, with real numbers."), ("Make it ready", "Cleaning, repairs, photos and safety checks."), ("Rent it out", "We find the resident and manage the home.")]),
    ("multiple-rentals", "Own several units?", "Own several rentals?", "One team, one login and one set of standards across all your units.",
     [("One statement", "See income and expenses for each property."), ("Fewer empty weeks", "We track lease end dates and start renewals early."), ("Planned repairs", "Group similar jobs across units where it saves money."), ("Room to grow", "We can estimate the rent on your next purchase.")],
     [("Send us your unit list", "Addresses, rents, lease dates and open repairs."), ("We review the numbers", "We look at rents, vacancies and costs."), ("Get a portfolio quote", "One proposal for all your units."), ("Move over in stages", "Start with a few units, or all of them.")]),
]


def situation(slug, card, h1, lead, points, plan):
    body = top(h1, lead, card.rstrip("?"), ("/owners", "Owners"), '<a class="btn btn-primary" href="/book-a-call">Book a call</a><a class="btn btn-outline" href="/sample-owner-report">See a sample report</a>') + two(f"<h2>What matters most</h2>{checks(points)}", f"<h2>How to get started</h2>{steps(plan)}")
    body += f'<section class="band"><div class="wrap cols-2"><div><h2>Start with the rent</h2><p>Enter the address for an instant estimate. A local manager follows up with a full analysis and written quote.</p><p>Prefer to talk? Call <a href="{TEL}">{PHONE}</a>.</p></div>{analysis_form(slug)}</div></section>'
    return out("/" + slug, h1.rstrip("?"), lead + " Local Tampa Bay property management and a free rent estimate.", body)


def owner_cards():
    s = "".join(f'<a class="panel resource" href="/{x[0]}"><h3>{x[1]}</h3><p>{x[3]}</p><span class="go">See how we help</span></a>' for x in SITUATIONS)
    return f"""<section class="band"><div class="wrap"><div class="section-head"><h2>Which sounds like you?</h2></div><div class="cols-2 resource-grid">{s}</div>
<div class="btn-row"><a class="btn btn-primary" href="/book-a-call">Book a call</a><a class="btn btn-outline" href="/sample-owner-report">See a sample owner report</a><a class="btn btn-outline" href="/pricing">How pricing works</a></div></div></section>"""


def listings_block(limit=0):
    lim = f' data-limit="{limit}"' if limit else ""
    return f'<div class="listings" data-listings{lim} aria-live="polite"><p>Loading current homes. If they don\'t appear, <a href="{RENTALS}">see them on our listings page</a>.</p></div>'


def growth_pages():
    return [sample_report(), book_call(), pricing(), agents(), refer(), tour(), move_out(), credit()] + [situation(*s) for s in SITUATIONS]
