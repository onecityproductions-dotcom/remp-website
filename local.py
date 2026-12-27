"""Local detail for city and county pages. Keep it factual: name the thing to check, and link the official source."""
FLOOD = ("Flood disclosure", 'Florida landlords must give tenants a separate <a href="https://www.flsenate.gov/Laws/Statutes/2025/83.512">flood disclosure</a> before signing a lease of a year or longer. Have the home\'s flood and claim history ready.')
HOA = ("Association rules", "Find out how long tenant approval takes, what it costs, and whether there's a minimum lease term. We plan the move-in date around it.")
CDD = ("CDD and HOA costs", "Many newer communities have a community development district charge on the tax bill as well as HOA dues. Count both when you work out your return.")
OLD = ("Older homes", "Homes built before 1978 need a lead paint disclosure. Check the age of the roof, wiring and plumbing with your insurer before you list.")
CONDO = ("Condo buildings", "Ask the association about rental limits, move-in fees and upcoming special assessments before you set the rent.")

AREAS = {
    "tampa": [OLD, FLOOD, ("Water and trash accounts", 'Homes in the city usually use <a href="https://www.tampa.gov/city-of-tampa-utilities/start-service">City of Tampa Utilities</a>, which asks for up to five business days to start service. Agree who pays before move-in.')],
    "st-petersburg": [FLOOD, OLD, ("City utility deposit", 'New residents pay a deposit to open a <a href="https://www.stpete.org/residents/utilities/utilities_account_setup.php">city utility account</a>. Telling them early avoids a move-in day without water.')],
    "riverview": [HOA, CDD, ("County water", 'Many Riverview homes are on <a href="https://hcfl.gov/WRS">Hillsborough County water</a>, not City of Tampa. We point residents to the right account.')],
    "brandon": [HOA, ("Established neighborhoods", "Roofs, A/C systems and water heaters from the same era tend to fail around the same time. Budget for the next one before it's an emergency."), ("County water", 'Brandon is outside Tampa city limits, so homes generally use <a href="https://hcfl.gov/WRS">Hillsborough County water</a>.')],
    "wesley-chapel": [CDD, HOA, ("Electric service", 'Parts of Wesley Chapel are served by <a href="https://wrec.net/about-wrec">Withlacoochee River Electric Cooperative</a>, not TECO or Duke. We tell residents which one to call.')],
    "clearwater": [CONDO, FLOOD, ("Minimum lease terms", "City and association rules can both limit short stays. We focus on long-term leases and check the rules for your address first.")],
    "lakeland": [("City-owned electric", 'Much of the city uses <a href="https://lakelandelectric.com/StartingService">Lakeland Electric</a>, which charges new residents a deposit. We tell them before move-in day.'), OLD, ("Between two job markets", "Some renters commute toward Tampa and others toward Orlando. Mention drive times and I-4 access in the listing.")],
    "bradenton": [FLOOD, HOA, ("Older core, newer edges", "Homes near downtown Bradenton and newer homes toward Lakewood Ranch and Parrish draw different renters. Compare rent with homes of the same age and area.")],
    "hillsborough-property-management": [("City or county services", 'Homes inside Tampa use the city for water. Many others use <a href="https://hcfl.gov/WRS">Hillsborough County</a>. It affects deposits, start dates and bills.'), HOA, FLOOD],
    "pinellas-property-management": [FLOOD, CONDO, OLD],
    "pasco-property-management": [CDD, HOA, FLOOD],
    "polk-property-management": [("Two directions of demand", "Homes near I-4 attract renters working toward either Tampa or Orlando. We compare rents by location, not just by county."), HOA, ("Growth and competition", "New homes for rent can affect your price. We check what's listed nearby before suggesting a rent.")],
    "manatee-property-management": [FLOOD, CDD, HOA],
}


def tips(key, name):
    items = "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in AREAS[key])
    return f"""<section><div class="wrap cols-2"><div><h2>What to check before renting out a home in {name}</h2><p>These come up often here. We go through them with you before we list.</p>
<p><a href="/pricing">How our pricing works</a><br><a href="/sample-owner-report">See a sample owner report</a><br><a href="/unhappy-with-property-manager">Switching from another manager</a><br><a href="/out-of-state-owners">Help for out-of-state owners</a></p></div>
<ul class="checklist">{items}</ul></div></section>"""
