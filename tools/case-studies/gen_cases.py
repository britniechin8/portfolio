"""Rebuild the case study pages in work/ from the content in this file.

OPTIONAL. You never have to use this: editing work/*.html directly is fine.
If you do run it, it OVERWRITES every page in work/, so any edits made
directly to those HTML files will be lost. Pick one way and stick to it.

Run from the repo root:  python3 tools/case-studies/gen_cases.py
"""
import json, html, re, os

BACK = {"driver-onboarding": "driver-onboarding", "exclusive-offers": "exclusive-offers", "ai-dispatch": "ai-dispatch", "p2p-fundraising": "p2p-fundraising", "maintenance": "maintenance", "support-center": "more-work", "why-give": "more-work", "quotas-cli": "more-work"}
COVERS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "covers.json")))

HEAD = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · Britnie Chin</title>
  <meta name="description" content="{desc}">
  <link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
  <script>document.documentElement.classList.add("js")</script>
  <link rel="stylesheet" href="../assets/css/style.css">
</head>
<body class="cs">
<a class="skip" href="#main">Skip to content</a>

<header class="nav">
  <div class="wrap">
    <a class="brand" href="../"><span class="mark">bc</span><span class="name">Britnie Chin</span></a>
    <nav aria-label="Main">
      <ul>
        <li><a class="link" href="../#work" aria-current="page">Work</a></li>
        <li><a class="link" href="../about.html">About</a></li>
        <li><a class="link cta" href="../assets/Britnie_Chin_UX_Researcher_Resume.pdf" target="_blank" rel="noopener">Resume</a></li>
      </ul>
    </nav>
  </div>
</header>
"""

FOOT = """
<footer class="foot">
  <div class="wrap">
    <span>© <span data-year>2026</span> Britnie Chin</span>
    <span><a href="mailto:britniechin@gmail.com">britniechin@gmail.com</a></span>
  </div>
</footer>

<script src="../assets/js/main.js"></script>
</body>
</html>
"""


def page(c, nxt):
    o = [HEAD.format(title=html.escape(c["short"]), desc=html.escape(c["summary"]))]
    o.append('<main id="main">\n  <div class="cs-hero">\n    <div class="wrap">')
    o.append(f'      <a class="back" href="../#{BACK.get(c["slug"], "work")}">← All work</a>')
    o.append('      <div class="tags">' + "".join(f'<span class="chip">{t}</span>' for t in c["tags"]) + "</div>")
    o.append(f'      <h1>{c["h1"]}</h1>')
    o.append(f'      <p class="summary">{c["summary"]}</p>')
    if c.get("glance"):
        o.append('      <div class="glance">' + "".join(f'<div><span class="gl-k">{k}</span><p>{v}</p></div>' for k, v in c["glance"]) + '</div>')
    cov = COVERS[c.get("cover", c["slug"])].replace('<div class="art cov-ill', '<div class="cs-cover cov-ill', 1).replace('<div class="art term-art"', '<div class="cs-cover term-art"', 1).replace('<div class="art light"', '<div class="cs-cover light"', 1).replace('<div class="art"', '<div class="cs-cover"', 1)
    cov = cov.replace("__ROOT__", "../")
    cov = re.sub(r'<span class="cover-n">\d+</span>', '', cov)
    o.append(f'      {cov}')
    o.append('      <dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in c["facts"]) + "</dl>")
    o.append("    </div>\n  </div>")

    o.append(f'''
  <section>
    <div class="wrap two">
      <h2>The question</h2>
      <p class="question">{c["question"]}</p>
    </div>
  </section>

''')
    if c.get("approach"):
        steps = "".join(f'<li><span class="ap-n">0{i+1}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, (h, p) in enumerate(c["approach"]))
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Approach</p><h2>How I approached it</h2></div></div>
      <ol class="approach">{steps}</ol>
    </div>
  </section>''')
    else:
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap two">
      <h2>What I did</h2>
      <div class="body">{c["did"]}</div>
    </div>
  </section>''')

    if c.get("journey"):
        J = c["journey"]; n = len(J)
        xs = [(i + .5) / n * 1000 for i in range(n)]
        ys = [200 - (j["trust"] - 1) * 40 for j in J]
        d = f"M0 {ys[0]} " + " ".join(f"S {x - 1000/n/2:.0f} {y} {x:.0f} {y}" for x, y in zip(xs, ys)) + f" S 1000 {ys[-1]} 1000 {ys[-1]}"
        dots = "".join(f'<circle cx="{x:.0f}" cy="{y}" r="9" class="{"dip" if j["trust"] <= 2 else "up"}"/>' for x, y, j in zip(xs, ys, J))
        labels = "".join(f'<text x="{x:.0f}" y="{y - 22}" text-anchor="middle">{j["feel"]}</text>' for x, y, j in zip(xs, ys, J))
        cols = "".join(f'''<div class="j-col"><span class="j-step">Step {i+1}</span><h3>{j["title"]}</h3><div class="j-shot"><img src="../{j["img"]}" alt="{j["alt"]}" loading="lazy"></div><span class="j-feel j-{"dip" if j["trust"] <= 2 else "up"}">Trust: {j["feel"].lower()}</span><p>{j["text"]}</p></div>''' for i, j in enumerate(J))
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Concept test</p><h2>Where trust dipped</h2></div><p class="muted">How supporters' confidence moved through each step of setting up a fundraiser.</p></div>
      <div class="journey">
        <svg class="j-line" viewBox="0 -10 1000 230" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="120" x2="1000" y2="120" class="mid"/><path d="{d}"/>{dots}</svg>
        <svg class="j-labels" viewBox="0 -10 1000 230" aria-hidden="true">{labels}</svg>
        <div class="j-cols">{cols}</div>
      </div>
    </div>
  </section>''')

    if c.get("workflow"):
        steps = "".join(f'''<li class="wf-step"><span class="wf-n">0{i+1}</span><h3>{h}</h3><p class="wf-who">{who}</p><p class="wf-pain"><span>Pain point</span>{pain}</p></li>''' for i, (h, who, pain) in enumerate(c["workflow"]))
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">The workflow</p><h2>{c["workflow_title"]}</h2></div><p class="muted">{c["workflow_note"]}</p></div>
      <ol class="workflow">{steps}</ol>
    </div>
  </section>''')

    if c.get("ranking"):
        R = c["ranking"]; total = sum(R[0][1])
        rows = "".join(
            f'''<div class="rk-row{' rk-me' if name == c.get('ranking_me') else ''}"><span class="rk-name">{name}</span><div class="rk-bar">''' +
            "".join(f'<span class="rk-seg s{i+1}" style="flex:{v}" title="{v} ranked it #{i+1}">{v if v >= 3 else ""}</span>' for i, v in enumerate(vals)) +
            f'</div><span class="rk-first">{vals[0]} of {total} ranked it first</span></div>'
            for name, vals in R)
        legend = "".join(f'<span><i class="rk-seg s{i+1}"></i>{lab}</span>' for i, lab in enumerate(["1st choice", "2nd", "3rd", "Last"]))
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">The results</p><h2>{c["ranking_title"]}</h2></div><p class="muted">{c["ranking_note"]}</p></div>
      <div class="ranking"><div class="rk-legend">{legend}</div>{rows}</div>
    </div>
  </section>''')

    if c.get("why_whether"):
        W = c["why_whether"]
        cols = "".join(f'''<div class="ww-col"><span class="ww-k">{k}</span><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>''' for k, h, items in W)
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">{c.get("why_eyebrow", "The big insight")}</p><h2>{c["why_title"]}</h2></div>{('<p class="muted">' + c["why_note"] + '</p>') if c.get("why_note") else ""}</div>
      <div class="ww{" three" if len(W) == 3 else ""}">{cols}</div>
    </div>
  </section>''')

    if c.get("stats"):
        o.append('\n  <section style="padding-top:0">\n    <div class="wrap">\n      <div class="stats">' +
                 "".join(f"<div><b>{b}</b><span>{s}</span></div>" for b, s in c["stats"]) +
                 "</div>\n    </div>\n  </section>")

    cards = []
    for f in c["flips"]:
        label = f.get("back_label", "What it means")
        cards.append(f'''        <div class="finding">
          <span class="k">{f["k"]}</span><span class="stat">{f["stat"]}</span><p class="h">{f["h"]}</p>
          <div class="rec"><span class="rk">{label}</span><p>{f["back"]}</p></div>
        </div>''')
    o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head">
        <div><p class="eyebrow">What I found</p><h2>{c["found_title"]}</h2></div>
      </div>
      <div class="findings{' four' if len(cards) == 4 else ''}">
{chr(10).join(cards)}
      </div>
    </div>
  </section>''')

    if c.get("rating"):
        R = c["rating"]
        rows = "".join(f'<li><span class="rt-n">{n}</span><span class="rt-bar"><i style="width:{v/5*100:.0f}%"></i></span><span class="rt-v">{v:.1f}</span></li>' for n, v in R["items"])
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">{R["eyebrow"]}</p><h2>{R["title"]}</h2></div><p class="muted">{R["note"]}</p></div>
      <ol class="rating">{rows}</ol>
    </div>
  </section>''')

    if c.get("recs"):
        main, items = c["recs"]
        lis = "".join(f'<li><span class="rc-t">{r}</span><span class="rc-p">{p}</span></li>' for r, p in items)
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Recommendations</p><h2>What I recommended</h2></div></div>
      <p class="rc-main">{main}</p>
      <ul class="recs">{lis}</ul>
    </div>
  </section>''')

    if c.get("principles"):
        items = "".join(f'<li><span class="ap-n">0{i+1}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, (h, p) in enumerate(c["principles"]))
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Design principles</p><h2>{c.get("principles_title", "Principles I proposed")}</h2></div></div>
      <ol class="approach">{items}</ol>
    </div>
  </section>''')

    o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Impact</p><h2>{c.get("impact_title", "What changed")}</h2></div>{('<p class="muted">' + c["impact_note"] + '</p>') if c.get("impact_note") else ""}</div>
      <div class="impact">''' + "".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in c["impact"]) + '''</div>
    </div>
  </section>''')

    if c.get("quote"):
        q, who = c["quote"]
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <figure class="partner-quote"><blockquote>\u201c{q}\u201d</blockquote><figcaption>{who}</figcaption></figure>
    </div>
  </section>''')

    if c.get("images"):
        figs = "".join(f'<figure class="artifact"><img src="../{src}" alt="{alt}" loading="lazy"><figcaption><span>Fig. {i+1}</span> {cap}</figcaption></figure>' for i, (src, alt, cap) in enumerate(c["images"]))
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">From the work</p><h2>Screens and artifacts</h2></div></div>
      <div class="artifacts">{figs}</div>
    </div>
  </section>''')

    if c.get("reflect"):
        cols = "".join(f'<div class="rf-col"><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for h, xs in c["reflect"])
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="section-head"><div><p class="eyebrow">Looking back</p><h2>Limits, lessons, and what's next</h2></div></div>
      <div class="reflect">{cols}</div>
    </div>
  </section>''')

    if c.get("note"):
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap two">
      <h2>{c.get("note_title", "Looking back")}</h2>
      <div class="body"><p class="note">{c["note"]}</p></div>
    </div>
  </section>''')

    o.append(f'''
  <section style="padding-top:0">
    <div class="wrap next-cs">
      <a class="btn ghost" href="../#{BACK.get(c["slug"], "work")}">← All work</a>
      <a class="btn" href="{nxt[0]}.html">Next: {nxt[1]} <span class="arr">→</span></a>
    </div>
  </section>
</main>''')
    o.append(FOOT)
    out = "\n".join(o)
    out = out.replace('<div class="wrap two">', '<div class="wrap two reveal-up">')
    out = out.replace('<section style="padding-top:0">\n    <div class="wrap">', '<section style="padding-top:0">\n    <div class="wrap reveal-up">')
    return out


AMZ = "Amazon"
REVIEW = "This is a high-level overview. I'm happy to walk through the details, decisions, and tradeoffs in a portfolio review."
CASES = [
    dict(
        slug="support-center", short="Support center redesign", tint="--tint-amazon",
        tags=["Usability", "Think-aloud", "B2B"],
        h1="Redesigning the carrier support center",
        summary="The carrier support center was overdue for an update. The PM and designer brought me a prototype and one question: is this worth building? I put it in front of carriers to find out.",
        facts=[("Company", AMZ), ("My role", "UX Researcher: plan, method, sessions, and synthesis"), ("Timeline", "2026"), ("Method", "Moderated usability testing")],
        question="Would a redesigned support center actually help carriers get unstuck, or just make filing a case look nicer?",
        did="<p>I ran remote, moderated think-aloud sessions with carriers ranging from owner-operators to large fleets, walking through the key support flows in a clickable prototype.</p><p><strong>A key call:</strong> I drove the prototype for participants. Its scenarios were very specific and its navigation was confusing, so letting carriers click around would have tested the prototype's quirks instead of the content and flow.</p>",
        stats=None,
        found_title="Key findings",
        flips=[
            dict(k="What worked", stat="Guided intake", h="Situation cards and prefilled forms matched how carriers think about their problems", back_label="Recommendation", back="Make cards the main way in, with free text as the fallback."),
            dict(k="What didn't", stat="Hidden help", h="Useful help content sat behind a label carriers didn't recognize", back_label="Recommendation", back="Rename it in carriers' own words and surface relevant articles inside each flow."),
            dict(k="What didn't", stat="One size", h="Reporting a delay worked for small fleets, but not for large, multi-stop ones", back_label="Recommendation", back="Rebuild the flow for carriers running many loads a day."),
            dict(k="The bigger picture", stat="The reply", h="The real pain wasn't filing a case. It was what happened after", back_label="What it means", back="A better front door alone won't change how carriers feel about support. The response after filing has to improve too."),
        ],
        impact=[("Checked the roadmap", "Compared the team's support plan with what carriers said, confirming some priorities and flagging gaps."),
                ("Quick wins and bigger bets", "Clear near-term fixes, plus longer-term changes to how cases are tracked and answered."),
                ("Scoped what's next", "Planned a second round to go deeper on the features this round only touched.")],
        note_title="In a review",
        note=REVIEW,
    ),
    dict(
        slug="driver-onboarding", short="Driver onboarding", tint="--tint-sage",
        tags=["Interviews", "Two rounds", "Survey + system data"],
        h1="Rethinking driver onboarding",
        summary="The team planned to redesign the onboarding screens for new truck drivers. I found the screens already worked. Drivers were getting lost before and after them, so I recommended changing where the team invests.",
        glance=[("The problem", "Carriers were losing new drivers during onboarding. Design and Product planned a screen redesign to fix it."),
                ("What I did", "Two rounds of interviews with 9 carriers and fleet owners, built on existing survey and system data."),
                ("The outcome", "Recommended shifting the investment from a redesign to communication, visibility, and support across the whole journey, with quick wins first.")],
        facts=[("Company", AMZ), ("My role", "UX Researcher, partnered with Design and Product"), ("Timeline", "Aug – Sep 2026"), ("Participants", "9 carriers and fleet owners, in rounds of 5 and 4")],
        question="Where in the journey from hire to first load are drivers actually being lost, and why?",
        did="",
        approach=[
            ("Started with what we already knew", "The team believed drivers were struggling with the onboarding flow. Before any interviews, I pulled together an existing in-app survey, system data, and earlier research. Most drivers were finishing the flow without trouble, which changed the question: if not the screens, then where?"),
            ("Round 1: mapped the whole journey", "Thirty-minute interviews with 5 carriers and fleet owners about everything it takes to get a driver road-ready, from hire to first load, not just the screens."),
            ("Kept round 2 focused", "Stakeholders wanted to add nine-plus topics to round 2. I wrote a scoping rationale showing existing data already answered most of them, and we agreed to go deep on the journey instead of shallow on everything."),
            ("Round 2: tried to prove round 1 wrong", "I recruited 4 new carriers to pressure-test round 1 rather than confirm it. They backed up the core themes and overturned one finding."),
            ("Worked around a constraint", "Legal risk meant I couldn't interview drivers directly, so I captured their pain points through the carriers who onboard them and flagged that gap."),
            ("Turned it into a roadmap", "I combined both rounds into one set of recommendations, each ranked by priority and effort and tied to the part of the product it affects. I've been walking Design and Product through it as they plan next steps."),
        ],
        stats=None,
        found_title="Key findings",
        flips=[
            dict(k="Upstream", stat="Before", h="Drivers stalled before they ever reached the flow", back="Employment-history checks that weren't built for a phone, plus slow background checks, took up most of the time."),
            dict(k="The wait", stat="After", h="The silent wait after verification drove drivers away", back="No timelines or status updates. Some verified drivers still couldn't be assigned work, so they took other jobs."),
            dict(k="Visibility", stat="Blind spot", h="Carriers own onboarding but can't see where it's stuck", back="Status labels were vague, and some implied the driver was at fault for delays in the system."),
            dict(k="Support", stat="Uneven", h="Getting help depended on who you knew", back="Carriers with a direct contact got fast answers. Everyone else filed a case and waited, so smaller carriers were hit hardest."),
            dict(k="The flow", stat="Working", h="The onboarding screens were already doing their job", back="Carriers called them fast and manageable, and the survey and system data agreed."),
            dict(k="Round 2", stat="Revised", h="One round 1 finding didn't hold up", back_label="What I did", back="Photo capture looked like a blocker in round 1. Round 2 showed it wasn't, so I lowered its priority instead of carrying it forward."),
        ],
        recs=("Before investing in a screen redesign, treat this as a communication, visibility, and support problem across the whole journey.", [
            ("A real-time status tracker so carriers see what's complete, pending, or blocked", "Priority 1"),
            ("Status language that doesn't blame drivers for system delays", "Priority 1 · Quick win"),
            ("Let carriers view or resend the onboarding code", "Priority 1 · Quick win"),
            ("Proactive timeline and milestone updates during the wait", "Priority 1"),
            ("In-product support for carriers without a direct contact", "Priority 1"),
            ("Guidance on how long the background checks take", "Priority 2 · Quick win"),
        ]),
        impact=[("Reframed the decision", "Before design and engineering time went into a redesign, the research showed it would polish the part that already works. The conversation moved to communication, visibility, and support."),
                ("Found the real bottleneck", "Showed most of the time was lost before and after the flow, giving partner teams something concrete to act on."),
                ("Gave the team quick wins", "Low-effort fixes, like clearer status language and resending the code, could ship ahead of the bigger work.")],
        impact_title="Impact so far",
        impact_note="This work wrapped recently, and Design and Product are using it to plan what comes next.",
        reflect=[
            ("Limitations", ["No drivers in the study. Everything about drivers came through carriers, so it still needs validating with drivers.",
                             "Nine participants is enough to find recurring themes, not to say how common they are. I treat the findings as directional."]),
            ("What I learned", ["Start with the data you already have, so interviews go deep on what only conversations can answer.",
                                "Design round 2 to challenge round 1. Overturning a finding is the point.",
                                "\u201cWorks\u201d and \u201cfeels broken\u201d can both be true. High completion with high frustration usually points to communication, not usability."]),
            ("What's next", ["Validate the findings directly with drivers.",
                             "Look at how other carrier platforms show onboarding progress.",
                             "Test whether a single onboarding view shortens the time to a driver's first load."]),
        ],
    ),
    dict(
        slug="exclusive-offers", short="Exclusive offers", tint="--tint-google",
        tags=["Concept test", "Usability", "US & EU"],
        h1="Exclusive offers for carriers",
        summary="Amazon was building private, performance-based contract offers to replace open auctions for some carriers. I ran two phases of research before the requirements were locked. It changed how the team measures success, narrowed the design, and set the layout that shipped.",
        glance=[("The problem", "Carriers saw contract auctions as an adversarial game. Product needed carrier evidence on a private-offer model before locking the requirements."),
                ("What I did", "Concept sessions with 8 carrier decision-makers across the US, UK, and France, then a usability study on the prototype with 5 EU carriers."),
                ("The outcome", "The team changed how it measures success, committed to one negotiation model, shipped the layout carriers chose, and now tracks three adoption risks I surfaced.")],
        facts=[("Company", AMZ), ("My role", "UX Researcher, partnered with Product and Design"), ("Timeline", "Aug – Sep 2026"), ("Participants", "13 carriers across the US, UK, and France, in phases of 8 and 5")],
        question="Do carriers want private offers instead of auctions, and can they act on one without getting stuck?",
        did="",
        approach=[
            ("Split \u201cshould we\u201d from \u201ccan they\u201d", "I scoped phase 1 strictly as concept validation, not a usability test or a demand estimate, and saved interaction details for phase 2. That let each phase answer its own questions well."),
            ("Phase 1: concept validation", "Moderated sessions with 8 owners, dispatchers, and fleet managers. Four questions: do they want it, how should negotiation work, where should it live, and when is it OK for a contract to shrink?"),
            ("Recruited for range", "Active carriers who had bid in an auction or held a contract, mixed across the US and Europe and from small to large fleets, plus a few who had already received offers directly."),
            ("Phase 2: usability on the real design", "45-minute remote sessions with 5 EU carriers on a prototype, covering finding, accepting, declining, and negotiating an offer."),
            ("Asked why, not just whether", "Every carrier wanted the feature, so I pushed on the reason. It was fairness and speed, not a better rate, and that changed what success should mean."),
            ("Routed each finding to its owner", "Design fixes were ranked by severity. Risks outside the interface went to the teams that own them: operations, procurement, and support."),
        ],
        stats=None,
        found_title="Key findings",
        flips=[
            dict(k="The why", stat="Not the rate", h="Carriers wanted out of the bidding game, not a better price", back_label="What changed", back="The team now measures success by time to decision and resolution rate, not rate gains."),
            dict(k="Negotiation", stat="One model", h="Comparing a chatbot and a side sheet settled how negotiation should work", back_label="What changed", back="The team committed to one model instead of evaluating both. Carriers also needed a clear signal when a rate is final: a fast, firm \u201cno\u201d is a good outcome."),
            dict(k="Placement", stat="5 of 5", h="Every EU carrier preferred a separate page for offers", back_label="What changed", back="Confirmed across both phases, and it decided the layout that shipped."),
            dict(k="Usability", stat="Caught early", h="Negotiation could strand carriers with no way to finish", back="Controls disappeared in some states, and accepting had no confirmation step. Both were flagged before build."),
            dict(k="Contract changes", stat="Conditions", h="Carriers accept shrinking contracts with notice and a say", back="Advance warning, an email, and the option to accept or decline. Silence was the bigger complaint."),
            dict(k="Below the UI", stat="Trust", h="The biggest adoption risks weren't on the screen", back_label="What changed", back="Score trust, load reliability, and load-board expectations are now tracked as launch-readiness factors."),
        ],
        recs=("The design is working. Fix a few blocking issues before build, and treat adoption as a trust problem that partner teams own.", [
            ("A clear final-offer state in negotiation", "High"),
            ("Accept, decline, and counter available in every negotiation state", "High"),
            ("A path to a person when a negotiation deadlocks", "High"),
            ("A confirmation step with a summary before any binding action", "High"),
            ("Offers on their own page within auctions", "Shipped"),
            ("Shift times, daily loads, and locations on every offer card", "Medium"),
            ("Launch with an email and a walkthrough, not just a banner", "Launch"),
            ("Audit score fairness, load reliability, and contract support", "Partner teams"),
        ]),
        impact=[("Changed how success is measured", "The team moved from rate gains to time to decision and resolution rate."),
                ("Narrowed the design scope", "Evidence to commit to one negotiation model instead of building and evaluating both."),
                ("Decided the shipped layout", "Carriers' unanimous preference for a separate offers page set the layout that shipped."),
                ("Put trust risks on the launch list", "Three risks I surfaced are tracked as launch-readiness factors, and blocking negotiation bugs were caught before build.")],
        quote=("Her research reframed the feature\u2019s value proposition: carriers prefer exclusive offers not for better rates, but to escape bid-gaming.", "Product Designer, Amazon \u00b7 my design partner on this project"),
        reflect=[
            ("Limitations", ["13 carriers give a strong directional signal, not statistical confidence. Counts are how many people said something, not rates.",
                             "Concept and prototype only. Neither measures real-world adoption or technical feasibility.",
                             "The negotiation preference was close and shifted as sessions were added, so the chosen model still needs testing with a clear final-offer signal."]),
            ("What I learned", ["Ask why people want something. The answer changed the messaging and the success metrics.",
                                "Separating \u201cshould we\u201d from \u201ccan they\u201d let each phase do its job.",
                                "A good interface can't fix a trust problem. Saying so early gave partners time to act."]),
            ("What's next", ["A quick test of the final-offer signal with 3 to 5 carriers.",
                             "Define a minimum human-escalation path with support.",
                             "A survey on contract-change notice and score concerns, then post-launch metrics like time to decision and decline reasons."]),
        ],
    ),
    dict(
        slug="ai-dispatch", short="AI dispatch assistant", tint="--tint-compassion",
        tags=["Generative interviews", "Human-AI trust", "AI product strategy"],
        h1="Defining where AI should act for carriers",
        summary="The team was exploring an AI assistant that could act for small carriers in dispatch and operations. Before defining a first version, I set out to learn what carriers want it to do, what it should only suggest, and what it should never touch.",
        glance=[("The problem", "An assistant that books the wrong load or mishandles a dispute could hurt a carrier's score and business. The team needed to know where carriers would trust AI to act."),
                ("What I did", "Designed and ran generative interviews with 6 carriers, walking through real workflows to map where they'd hand off control."),
                ("The outcome", "A map of what carriers will delegate, allow within limits, or never hand over, plus four first-version use cases and seven design principles.")],
        facts=[("Company", AMZ), ("My role", "UX Researcher: study plan, moderation, synthesis"), ("Timeline", "Mar 2026"), ("Participants", "6 carriers, first round of an ongoing study")],
        question="Where would carriers let an AI assistant act for them, and what would it take to earn that trust?",
        did="",
        approach=[
            ("Built the guide around the team's decisions", "Five objectives, from hidden inefficiencies to what \u201cagentic\u201d means for a small carrier, mapped to a three-part, 30-minute interview."),
            ("Made trust concrete", "Instead of asking whether carriers would \u201cuse AI,\u201d I walked them through booking, dispatch, and disputes and asked where they'd hand off control. That produced a map, not general sentiment."),
            ("Prioritized with capability cards", "Carriers sorted five capabilities into what they'd use daily, never, and first, which pointed to the strongest first-version candidates."),
            ("Looked at what they'd already built", "I asked about AI tools carriers already use alongside the platform, to see what they were solving on their own."),
            ("Weighed burden against willingness", "Each use case was judged on how much time it costs carriers today and how willing they were to hand it off."),
            ("Turned trust into requirements", "What carriers needed in order to trust the assistant became design principles the team could build against."),
        ],
        why_eyebrow="The trust map", why_title="Trust depended on the task",
        why_note="Carriers were comfortable with AI that informs and alerts, and far more cautious about AI that decides.",
        why_whether=[
            ("Clear yes", "Let AI handle it", ["Disputes, emails, and issue reports", "Around-the-clock help with route and driver problems", "Proactive alerts on loads, weather, and schedule changes"]),
            ("Conditional", "Only within my limits", ["Booking loads, with strict criteria and rates the carrier sets", "Contracts more readily than one-off loads, since they have fewer variables"]),
            ("Hard no", "Never on its own", ["Government compliance portals", "Anything that touches their money"]),
        ],
        stats=None,
        found_title="Key findings",
        flips=[
            dict(k="Biggest burden", stat="Hours a day", h="Watching the load board is the biggest drain", back="With no alerts, carriers watch constantly, and some book loads while driving."),
            dict(k="Second burden", stat="Disputes", h="Every dispute means slow, tedious research", back="Carriers called it the most nagging part of the job and were eager to hand it off."),
            dict(k="Live problems", stat="Alone", h="Carriers are on their own when something goes wrong mid-load", back="Support is slow, especially at night. They want help checking conditions and recovering fast."),
            dict(k="Accountability", stat="Consequences", h="The fear wasn't AI making a mistake. It was paying for it.", back="Every action has to be reported right away, explained, reversible, and kept from hurting their score."),
            dict(k="Competitive edge", stat="Their tool", h="Some carriers don't want AI to level the field", back="They've built an edge finding good loads. The assistant has to amplify their expertise, not replace it."),
            dict(k="Communication", stat="Proactive", h="Carriers want gaps caught before they escalate", back="Breakdowns between drivers, facilities, and operations cause delays an assistant could flag early."),
        ],
        recs=("Start by informing, then earn the right to act. Four use cases stood out for a first version.", [
            ("Load alerts, with booking only inside carrier-set limits", "Alert first"),
            ("A dispute assistant that drafts and follows up on cases", "High autonomy"),
            ("A guide that walks new drivers through setup and training", "High autonomy"),
            ("A compliance tracker that flags deadlines before they cause suspensions", "Alert only"),
        ]),
        principles=[
            ("Inform before acting", "Lead with monitoring and alerts. Earn the right to act."),
            ("Carrier-set limits", "Carriers set the criteria and rates. The AI never books outside them."),
            ("No silent actions", "Report every action right away, saying what was done and why."),
            ("Always reversible", "Every action can be reviewed, changed, or undone."),
            ("Protect the score", "The AI's mistakes must never hurt the carrier's performance score."),
            ("Respect the hard lines", "Compliance systems and money stay off-limits to autonomous action."),
            ("Their tool, their edge", "Amplify the carrier's expertise instead of replacing it."),
        ],
        impact_title="What it gave the team",
        impact_note="This is an ongoing study. These results come from its first round.",
        impact=[("Mapped automation boundaries", "A concrete map of what carriers will delegate, accept with limits, or never hand over, instead of general sentiment about AI."),
                ("Prioritized first-version use cases", "Four high-value use cases, each tied to how much time it costs carriers today."),
                ("Turned trust into requirements", "Immediate notice, reversibility, and score protection became product requirements, not afterthoughts."),
                ("Found a hidden adoption barrier", "The competitive-edge concern, which a feature survey would likely have missed.")],
        reflect=[
            ("Limitations", ["Six interviews from the first round of an ongoing study. The findings are directional, and the plan targets 15 to 20 carriers.",
                             "The sample needs more range in fleet size, region, and experience.",
                             "Carriers reacted to descriptions, not a working assistant. Stated trust and real delegation can differ."]),
            ("What I learned", ["Make abstract trust concrete. \u201cWould you let it book this load?\u201d gets clearer answers than \u201cHow do you feel about AI?\u201d",
                                "The fear is the consequence, not the error. That changes what the product has to get right.",
                                "Design for earned autonomy. An assistant that starts by alerting can build a track record and earn more."]),
            ("What's next", ["Expand to 15 to 20 carriers across fleet sizes, regions, and experience.",
                             "Define the booking criteria and error-recovery requirements carriers need before trusting AI to book.",
                             "Concept-test the top use cases and prototype proactive alerts."]),
        ],
    ),
    dict(
        slug="why-give", short="Why people give", tint="--tint-compassion",
        tags=["Competitive analysis", "Survey", "NPS", "Nonprofit"],
        h1="Why people give: a competitive analysis",
        summary="Compassion wanted a baseline: how its giving experience compares with other platforms, and what earns a donor's trust. I ran a comparative study with 32 participants across four giving sites.",
        facts=[("Company", "Compassion International"), ("My role", "UX Researcher"), ("Timeline", "Apr 2025"), ("Method", "Comparative study (n = 32): trust, desire, willingness to use, NPS, and ranking")],
        question="What makes someone trust a giving platform enough to donate, and how does Compassion compare?",
        did="<p>Participants explored four platforms: <strong>Compassion, charity: water, Tiltify, and GoFundMe</strong>. They rated each one on trust, desire to donate, willingness to use, and likelihood to recommend, then ranked all four.</p><p>Open-ended answers explained the reasons behind each score, so the numbers came with the why.</p>",
        ranking=[("GoFundMe", [19, 5, 4, 4]), ("Compassion", [5, 16, 8, 3]), ("charity: water", [8, 9, 10, 5]), ("Tiltify", [1, 1, 9, 21])],
        ranking_me="Compassion",
        ranking_title="Familiarity won. Compassion came in a strong second.",
        ranking_note="How 32 participants ranked the four sites they'd most likely donate to.",
        why_whether=[("The why", "Emotion and values bring people in", ["A personal connection to someone in need", "Empathy and being moved by a story", "Belief in the cause and its mission"]),
                     ("The whether", "Clarity and trust decide if they give", ["Knowing exactly where the money goes", "Proof: testimonials, outcomes, and reviews", "A platform that feels familiar, secure, and easy"])],
        why_title="Emotion drives why. Trust drives whether.",
        stats=None,
        found_title="Key findings for Compassion",
        flips=[
            dict(k="Familiarity", stat="19 / 32", h="ranked GoFundMe first, mostly because they'd used it before", back_label="Recommendation", back="Familiarity works like trust. Borrow its signals: testimonials, outcomes, and third-party proof."),
            dict(k="What attracted people", stat="Transparency", h="Seeing where money goes was Compassion's strongest draw", back_label="Recommendation", back="Lead with fund tracking and progress updates, and add a clear breakdown of how donations are used."),
            dict(k="What held people back", stat="“Who are you?”", h="Many hadn't heard of Compassion and wanted to research it first", back_label="Recommendation", back="Add an about section with history, completed projects, and stories from donors and communities."),
            dict(k="Skepticism", stat="Want vs. need", h="Some causes read like wish lists rather than urgent needs", back_label="Recommendation", back="Explain what makes each cause urgent and what happens if it isn't funded."),
            dict(k="Across every site", stat="Fees", h="Unclear or hidden fees hurt trust on every platform", back_label="Recommendation", back="Show the fee breakdown clearly and early, so there's nothing left to wonder about."),
            dict(k="What to keep", stat="Easy to use", h="Compassion's clean layout and filters were among its most-liked features", back_label="Recommendation", back="Keep the simple experience, and let donors filter by the causes they care about most."),
        ],
        impact=[("A baseline to build on", "The first benchmark of Compassion's giving experience against well-known platforms."),
                ("A clear trust agenda", "Four priorities: showcase outcomes, make donations transparent, smooth the donation flow, and help people find causes they care about."),
                ("A shared framing", "“Emotion drives why, trust drives whether” gave the team a simple way to judge new ideas.")],
    ),
    dict(
        slug="quotas-cli", cover="cli", short="Quotas CLI usability", tint="--tint-google",
        tags=["Usability", "Developer tools", "Think-aloud"],
        h1="Making a command line make sense on the first try",
        summary="Google Cloud was preparing a new command-line tool for managing quotas. Before it launched, I tested whether developers could actually use it, and where the commands and wording got in their way.",
        facts=[("Company", "Google Cloud"), ("My role", "UX Researcher"), ("Timeline", "Nov 2023"), ("Method", "90-minute moderated usability sessions (n = 5) on an alpha build")],
        question="Can developers find the right command, read their quota, request an increase, and recover from an error without getting stuck?",
        did="<p>Five developers used the <strong>alpha build</strong> of the CLI to complete three common tasks while thinking aloud:</p><ul><li><strong>Triage a quota:</strong> find the limit and request an increase.</li><li><strong>Manage a quota:</strong> check on the status of that request.</li><li><strong>Handle an error:</strong> read an error message and fix the problem.</li></ul>",
        stats=None,
        found_title="Four things that got in the way",
        flips=[
            dict(k="Learning curve", stat="Trial and error", h="People guessed commands from word associations, and the names didn't match their mental model", back_label="Recommendation", back="Name command groups so the right one is obvious from the words alone."),
            dict(k="Words and meanings", stat="“Preferred?”", h="Terms like value, preferred, and granted confused people and sent them down the wrong path", back_label="Recommendation", back="Use plain definitions, avoid confusing terms, and explain how quotas and preferences relate."),
            dict(k="Quick workflow", stat="Skim, try, move on", h="Developers skim help and error messages to find the fix fast", back_label="Recommendation", back="Keep help content short and scannable, and make every error message actionable."),
            dict(k="Help is crucial", stat="--help", h="Everyone leaned on --help for every task, and wished it stayed visible", back_label="Recommendation", back="Add copy-and-paste examples for each command group so people can act right away."),
        ],
        impact=[("Changes before launch", "Recommendations for command naming, terminology, help content, and error messages, ahead of general availability."),
                ("A lively readout", "The share-out sparked a lot of discussion, and one teammate's reaction was: “Wow, wish we learned this sooner.”"),
                ("A first study at Google", "My first UX research study at Google, and it set up the CLI and terminology work that followed.")],
        note_title="Looking back",
        note="Five sessions is a small sample, but for a command-line tool even one wrong command name stops people cold. Testing the alpha build meant the team could fix the words before they were locked in.",
    ),
    dict(
        slug="maintenance", short="Maintenance notifications", tint="--tint-sage",
        tags=["Interviews", "Workflow mapping", "Concept evaluation", "Ratings"],
        h1="What cloud admins need from a maintenance notice",
        summary="Google Cloud tells customers about planned maintenance, but those notices weren't landing. I studied how admins and operators actually receive, triage, and act on them, and what every notice was missing.",
        glance=[("The problem", "Google Cloud's planned maintenance notices weren't landing. The team didn't know who handles them inside a customer's company, or what they need to act."),
                ("What I did", "Co-led 11 remote, 60-minute interviews with architects, admins, operators, and security specialists across 9 industries, ending with feedback on design concepts."),
                ("The outcome", "A five-stage workflow map, three questions every notice must answer, and concept feedback that validated grouping resources and pointed to what was missing.")],
        facts=[("Company", "Google Cloud"), ("My role", "UX Researcher, co-led with a second researcher"), ("Timeline", "Jan – Feb 2024"), ("Participants", "11 Google Cloud customers, 60-minute moderated remote sessions")],
        question="How do customers handle planned maintenance today, and what would make a notice easy to act on?",
        did="<p>I interviewed people across the roles that deal with maintenance: <strong>cloud architects, IT and platform admins, SREs, DevOps, and security specialists</strong>. Together we mapped how a notice moves through their company, from the moment it arrives to the team that finally acts on it.</p><p>Outages, incidents, and maintenance controls were out of scope, and flagged for future research.</p>",
        approach=[
            ("Scoped to what the team could act on", "Planned maintenance only. Outages, incidents, and maintenance controls were set aside, and controls were flagged for future research."),
            ("Recruited the people who handle notices", "Customers using two or more services on the maintenance roadmap, in roles that receive and manage notices: architects, admins, DevOps, SREs, and security engineers across 9 industries."),
            ("Interviews, not a usability test", "We didn't yet know who handles maintenance or how a notice moves through a company. That's a workflow question, so it needed open conversations first."),
            ("Then tested the team's concepts", "In the second half, participants reacted to design mocks: one entry per maintenance with its affected resources grouped, a description area, and project or organization views. They also rated what extra information mattered most."),
            ("Mapped the journey across roles", "We pieced the interviews into one workflow, from setup to action, with the tools, pain points, and people at each stage."),
            ("Turned it into team-wide recommendations", "Shared findings and next steps with two PMs, three engineers, and a UX designer, and made the workflow map a shared reference."),
        ],
        workflow=[("Set up", "Platform admins, senior ops", "Notification rules are a black box. Most people inherit rules someone else set up, or don't know they can."),
                  ("Receive", "Admins, architects, operators", "Notices arrive in many places at once: email, Slack, Teams, ticketing tools. Important ones get missed."),
                  ("Triage", "Admins, operators, security", "Impact is vague and not personalized, so teams meet just to work out whether it matters."),
                  ("Communicate", "Central ops teams", "It isn't always clear which team owns the affected resource, so notices get forwarded around."),
                  ("Act", "App developers, SREs", "Teams build failovers or ship updates to keep the business running through the maintenance.")],
        workflow_title="A notice's journey through a company",
        workflow_note="Receiving and triaging start with one person, then become a team effort.",
        stats=None,
        found_title="Every notice has to answer three questions",
        images=[                ("assets/img/work/maintenance-workflow.jpg", "Workflow map of planned maintenance notifications across set up, receive, triage, communicate, and act, with tools, pain points, and user roles", "The workflow map: what happens at each stage, the tools people use, top pain points, and who's involved."),
                ("assets/img/work/maintenance-flow.jpg", "Flow diagram showing how maintenance notifications move from receipt through triage to the responsible teams", "How a notice flows from the people who receive it to the teams responsible for acting on it.")],
        flips=[
            dict(k="Question 1", stat="Relevance", h="Does this maintenance affect our business at all?", back_label="Recommendation", back="Lead with whether it touches the customer's own resources, so people can skip what doesn't apply."),
            dict(k="Question 2", stat="Severity", h="What's being disrupted, how badly, and for how long?", back_label="Recommendation", back="Show severity and expected disruption up front, so teams can route it to the right tier."),
            dict(k="Question 3", stat="Action", h="What does Google Cloud recommend we do?", back_label="Recommendation", back="End every notice with a clear next step, not just an announcement."),
            dict(k="Setup", stat="Black box", h="Most people inherited notification rules, or didn't know they could set them", back="The right people were often missing from the list, and setup worked differently across products."),
            dict(k="Concepts", stat="Mostly yes", h="Grouping resources under one maintenance landed well", back="But every team triages differently. Participants wanted to customize the view and get next steps in the description."),
            dict(k="Across the workflow", stat="Everywhere", h="Notices scattered across many tools made it easy to miss the critical ones", back_label="Recommendation", back="Give customers one reliable place to see and filter maintenance, and make rules easy to set up."),
        ],
        rating=dict(eyebrow="Mixed methods", title="What participants wanted added",
            note="At the end of each session, participants rated extra information for the maintenance dashboard from 1 (not important) to 5 (very important). Average of 9 who rated.",
            items=[("End-of-life notices", 4.44), ("Versioning information", 3.89), ("Release notes", 3.89), ("Linked or embedded notes", 3.78), ("Links to other controls", 3.75)]),
        recs=("Make every notice answer three questions, relevance, severity, and recommended action, and make it consistent across products.", [
            ("Consistent notification setup across Google Cloud products", "Setup"),
            ("Relevance, disruption severity, and recommended action in every notice", "Content"),
            ("One reliable place to check planned maintenance", "Single source"),
            ("Let teams customize how maintenance is grouped, sorted, and filtered", "Concepts"),
            ("A next-steps area in each description: what to do, who to tell, where to get help", "Concepts"),
        ]),
        impact_title="What it gave the team",
        quote=("Those are super complex spaces and it\u2019s impressive that you were able to jump in and gather valuable insights!", "UX Designer, Google Cloud \u00b7 my design partner on this study"),
        reflect=[
            ("Limitations", ["Setup stayed a hypothesis. We didn't reach the people who configure notification rules.",
                             "Participants described their workflows rather than being observed during a real maintenance event.",
                             "Mocks were seen outside email, where every participant actually tracks maintenance."]),
            ("What I learned", ["A notice isn't read by one person. Designing for the whole chain matters more than the first reader.",
                                "Simple questions make strong design criteria. Relevance, severity, and action were easy for every team to use.",
                                "Pairing workflow interviews with concept feedback showed why the concepts did or didn't fit."]),
            ("What I'd do next", ["Recruit the people who set up notification rules.",
                                  "Test whether the new views replace email or supplement it.",
                                  "Explore AI that flags which maintenance is critical, which a few participants asked for."]),
        ],
        impact=[("Mapped the workflow", "A shared picture of who handles maintenance, in what order, and with which tools."),
                ("Defined what a notice needs", "Relevance, severity, and recommended action became the bar for notification content."),
                ("Steered the concepts", "Validated grouping resources per maintenance, and showed the need for customizable views and clear next steps."),
                ("Set up what's next", "Who sets up rules, whether the new views replace or supplement email, and where AI could help judge criticality.")]
    ),
    dict(
        slug="p2p-fundraising", short="P2P fundraising", tint="--tint-compassion",
        tags=["Competitive analysis", "Concept test", "Usability", "Mobile"],
        h1="Peer-to-peer fundraising",
        summary="Compassion International wanted supporters to raise money for causes from their own friends and family. I tested the idea, then the prototype, to find where people lost trust and what would keep them going.",
        glance=[("The problem", "Compassion wanted supporters to raise money from friends and family. The team needed to know if people would understand and trust that ask before building it."),
                ("What I did", "A competitive analysis of giving platforms, a moderated concept test with 12 people, then an unmoderated usability test with 15 participants."),
                ("The outcome", "Pinpointed where trust dropped, mostly fees and goals. An introduction page added after round 1 tested well in round 2, and the goal and fee fixes went to design.")],
        facts=[("Company", "Compassion International"), ("My role", "UX Researcher, partnered with a product designer and PM"), ("Timeline", "Mar – Apr 2025"), ("Round 1", "12 participants, moderated concept test"), ("Round 2", "15 participants, unmoderated usability test")],
        question="Would supporters understand, and trust, a flow that asks them to fundraise from the people closest to them?",
        did="<p><strong>Round 1: concept test.</strong> 30-minute moderated sessions with 12 people on UserZoom. Participants thought aloud while walking through screens of the proposed fundraiser setup.</p><p><strong>Round 2: usability test.</strong> An unmoderated test with 15 new participants on a clickable Figma prototype that already reflected what we learned in round 1.</p>",
        approach=[
            ("Started with the market", "A competitive analysis of giving platforms showed that emotion drives why people give, while clarity and trust decide whether they do. That shaped what round 1 needed to probe."),
            ("Round 1: moderated concept test", "30-minute think-aloud sessions with 12 people on UserZoom, walking through the proposed fundraiser setup. I needed depth on trust and hesitation, so I moderated."),
            ("Recruited beyond current supporters", "The feature is meant to reach people who don't already give to Compassion, so participants weren't existing supporters."),
            ("Changed the design between rounds", "Round 1 showed people wanted to know more before starting, so the team added an introduction page before round 2."),
            ("Round 2: unmoderated usability test", "15 participants recorded themselves on a clickable Figma prototype. Round 2 checked whether specific fixes worked, so an unmoderated test let me reach more people quickly."),
            ("Mapped trust across the flow", "I tracked how confidence rose and fell at each step, which pointed the team to goal setting as the place to fix first."),
        ],
        stats=None,
        found_title="Key findings",
        flips=[
            dict(k="Round 1 · Trust", stat="“Fees?”", h="People felt responsible for their friends' money", back_label="Recommendation", back="Be upfront about fees and where extra money goes once a goal is met. Vague answers made people hesitate to share the fundraiser at all."),
            dict(k="Round 1 · Goal", stat="5 / 12", h="thought the progress bar was a slider they could adjust", back_label="Recommendation", back="Make the progress bar clearly read-only, and use wording that doesn't suggest people can drag it."),
            dict(k="Round 1 · Goal", stat="7 / 12", h="wanted to set their own fundraising goal", back_label="Recommendation", back="Show “your goal” next to the amount needed to fully fund the cause, so people can pick a number they believe they can raise."),
            dict(k="Round 1 · Causes", stat="6 / 12", h="weren't sure how money is split across causes", back_label="Recommendation", back="Explain how prioritizing causes works in plain language, right where people make the choice."),
            dict(k="Round 2 · Introduction", stat="6 / 15", h="found the new intro screen informative", back="Round 1 showed people wanted more information before starting. The intro page added in response landed well in round 2."),
            dict(k="Round 2 · Adding causes", stat="5 / 15", h="didn't notice a second cause had been added", back_label="Recommendation", back="Add a clear visual confirmation when a cause is added, so people always know what they're fundraising for."),
        ],
        journey=[
            dict(title="Choose causes", img="assets/img/work/p2p-step1.jpg", alt="Prototype screen for selecting causes", trust=2, feel="Uncertain", text="Not enough information about the causes. People wondered if they knew enough to ask friends for money."),
            dict(title="Add your details", img="assets/img/work/p2p-step2.jpg", alt="Prototype form for entering personal details", trust=4, feel="Comfortable", text="Simple and familiar. People liked being able to explain the fundraiser in their own words."),
            dict(title="Set a goal", img="assets/img/work/p2p-step3.jpg", alt="Prototype screen for choosing a fundraising goal and prioritizing causes", trust=1, feel="Mistrust", text="Unclear fees and where extra money would go. People felt responsible for friends' and family's money."),
            dict(title="Share it", img="assets/img/work/p2p-step4.jpg", alt="Prototype confirmation screen with sharing options", trust=3, feel="Doubtful", text="The flow felt good overall, but questions about fees and causes were still open at the end."),
        ],
        images=[("assets/img/work/p2p-cover.jpg", "Prototype screen for choosing a fundraising goal and prioritizing causes", "The goal-setting screen, where most of the trust questions came up."),
                ("assets/img/work/p2p-screens.jpg", "Two prototype screens: a cause introduction page and a step for adding more causes", "Two screens from the usability test: the new introduction page, and the step for adding a second cause.")],
        impact_title="What the research shaped",
        reflect=[
            ("Limitations", ["Round 2 was unmoderated, so I could see where people got stuck but not always why.",
                             "People reacted to a prototype, with no real money or real friends involved. Saying you'd ask friends and actually asking can differ."]),
            ("What I learned", ["In fundraising, trust is the product. People felt responsible for their friends' money before their own.",
                                "Use round 2 to test the fix, not the concept again. The new intro page proved itself because round 1 asked for it.",
                                "A market scan first made the concept test sharper."]),
            ("What I'd do next", ["Moderate a few round 2 sessions to catch the why behind the stumbles.",
                                  "Test fee wording on its own, since it decided whether people would share.",
                                  "Once live, study real fundraisers: who they ask, and what their friends see."]),
        ],
        impact=[("An introduction page", "Added after round 1 so people could learn about the cause before committing, then confirmed in round 2."),
                ("Clearer goals", "Let people set their own goal and explain how money splits across causes."),
                ("Fee transparency", "Say plainly what Compassion keeps and where extra money goes, because trust drove whether people would share.")],
    ),
]

order = ["driver-onboarding", "exclusive-offers", "ai-dispatch", "p2p-fundraising", "maintenance"]
names = {c["slug"]: c["short"] for c in CASES}
for c in CASES:
    n = order[(order.index(c["slug"]) + 1) % len(order)] if c["slug"] in order else order[0]
    open(f"work/{c['slug']}.html", "w").write(page(c, (n, names[n])))
    print("wrote", c["slug"])
