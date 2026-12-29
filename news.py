"""Monthly newsletters, built from newsletters/*.md."""
import datetime, glob, json, os, re
from build import page, esc, PHONE, TEL, DOMAIN, BRAND
from growth import form, fld, top, SUFFIX

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "newsletters")
NAMES = {"owners": "The Owner Letter", "residents": "At Home in Tampa Bay"}
MONTHS = "January February March April May June July August September October November December".split()


def inline(s):
    return re.sub(r"\[([^\]]+)\]\((https://[^)\s]+|/[^)\s]*)\)", r'<a href="\2">\1</a>', esc(s).replace("&#x27;", "'"))


def md(text):
    html = ""
    for block in re.split(r"\n\s*\n", text.strip()):
        lines, para, items = block.split("\n"), [], []

        def flush():
            nonlocal html
            if para:
                html += f"<p>{inline(' '.join(para))}</p>"
                para.clear()
            if items:
                html += "<ul>" + "".join(f"<li>{inline(i)}</li>" for i in items) + "</ul>"
                items.clear()
        for ln in lines:
            if ln.startswith("## "):
                flush(); html += f"<h2>{inline(ln[3:])}</h2>"
            elif ln.startswith("- "):
                if para: flush()
                items.append(ln[2:])
            else:
                if items: flush()
                para.append(ln)
        flush()
    return html


def issues():
    found = []
    for f in sorted(glob.glob(os.path.join(HERE, "20*.md")), reverse=True):
        m = re.fullmatch(r"(\d{4})-(\d\d)-(owners|residents)\.md", os.path.basename(f))
        if not m:
            raise SystemExit(f"Newsletter file name not recognized: {f}")
        head, body = open(f, encoding="utf-8").read().split("\n\n", 1)
        meta = dict(l.split(": ", 1) for l in head.split("\n"))
        month = f"{MONTHS[int(m[2]) - 1]} {m[1]}"
        found.append({**meta, "aud": m[3], "month": month, "body": body, "path": f"/newsletters/{month.lower().replace(' ', '-')}-{m[3]}"})
    return found


def partner_block(aud):
    from partners import PARTNERS
    items = [f'<li><strong>{esc(p["category"])}: {esc(p["name"])}</strong>{esc(p["offer"])}' + (" We may be paid if you use this company." if p.get("paid") else "") + "</li>" for p in PARTNERS if aud in p["for"]]
    if aud == "residents":
        items += ['<li><strong>Moving in or changing service</strong>Get help with <a href="/welcome#setup">utilities and internet</a>.</li>',
                  '<li><strong>Credit help</strong>Free steps to check your credit, or ask us for an introduction to a specialist. <a href="/credit-help">See credit help</a>.</li>']
    else:
        items += ['<li><strong>A/C, home services and insurance</strong><a href="/owner-partners">Ask for an introduction</a> to someone we work with.</li>',
                  '<li><strong>Credit before you refinance or buy</strong>Free steps to check your credit, or ask us for an introduction to a specialist. <a href="/credit-help">See credit help</a>.</li>']
    return f'<div class="panel"><h2 style="font-size:var(--step-1)">Help from people we work with</h2><ul class="checklist">{"".join(items)}</ul><p class="fine" style="margin-top:1rem">These are optional. Choose any company you like.</p></div>'


def signup():
    f = "nl"
    fields = fld(f, "name", "Your name", ac="name") + fld(f, "email", "Email", "email", ac="email") + fld(f, "edition", "Which newsletter?", options=["Owners: The Owner Letter", "Residents: At Home in Tampa Bay", "Both"])
    return form("newsletter-signup", "Get it by email", "Newsletter sign-up", fields, "Sign me up", "One issue a month for each newsletter. You can unsubscribe at any time.")


def news_pages():
    all_, out = issues(), []
    for i in all_:
        body = top(esc(i["title"]).replace("&#x27;", "'"), f'{NAMES[i["aud"]]}, {i["date"]}', i["month"], ("/newsletters/", "Newsletters")) + f"""
<section><div class="wrap cols-2 article-grid"><article class="prose">{md(i["body"])}<p>Your team at Real Estate Management Partners</p>
<p class="fine">Dates, prices and offers were current when this issue was sent.</p></article><aside>{partner_block(i["aud"])}</aside></div></section>
<section class="band"><div class="wrap cols-2"><div><h2>Never miss an issue</h2><p>Questions about something you read? Call <a href="{TEL}">{PHONE}</a>.</p></div>{signup()}</div></section>"""
        d = datetime.datetime.strptime(i["date"], "%B %d, %Y").date().isoformat()
        head = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": i["title"], "datePublished": d, "author": {"@type": "Organization", "name": BRAND, "url": DOMAIN}, "image": DOMAIN + "/assets/share.jpg", "mainEntityOfPage": DOMAIN + i["path"]}) + "</script>\n"
        out.append((i["path"], page(i["path"], i["title"] + SUFFIX, i["summary"], body, head)))
    cols = ""
    for aud, who, what in [("owners", "For owners", "Market figures, budgeting and ideas for your rental."), ("residents", "For residents", "Home tips, local events, recipes and neighborhood offers.")]:
        cards = "".join(f'<a class="panel resource" href="{i["path"]}" style="margin-bottom:1.25rem"><p class="fine">{i["month"]}</p><h3>{inline(i["title"])}</h3><p>{inline(i["summary"])}</p><span class="go">Read this issue</span></a>' for i in all_ if i["aud"] == aud)
        cols += f"<div><h2>{who}</h2><p>{NAMES[aud]}. {what}</p>{cards}</div>"
    body = top("Our monthly newsletters", "One for owners and one for residents, written for Tampa Bay.", "Newsletters") + f'<section><div class="wrap cols-2">{cols}</div></section><section class="band"><div class="wrap cols-2"><div><h2>Get the next one</h2><p>We\'ll send you one issue a month.</p></div>{signup()}</div></section>'
    out.append(("/newsletters", page("/newsletters", "Newsletters" + SUFFIX, "Monthly newsletters for Tampa Bay rental owners and residents.", body)))
    return out
