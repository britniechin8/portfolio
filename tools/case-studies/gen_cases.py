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
    for f in (c.get("flips") or []):
        label = f.get("back_label", "What it means")
        cards.append(f'''        <div class="finding">
          <span class="k">{f["k"]}</span><span class="stat">{f["stat"]}</span><p class="h">{f["h"]}</p>
          <div class="rec"><span class="rk">{label}</span><p>{f["back"]}</p></div>
        </div>''')
    if cards: o.append(f'''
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

    if c.get("cta"):
        o.append(f'''
  <section style="padding-top:0">
    <div class="wrap">
      <div class="cs-cta">
        <p class="eyebrow">Full walkthrough</p>
        <p class="cs-cta-t">{c["cta"]}</p>
        <a class="cs-cta-btn" href="mailto:britniechin@gmail.com?subject=Portfolio%20walkthrough">Email me to schedule <span aria-hidden="true">→</span></a>
      </div>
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
GCTA = "This is a high-level overview, out of respect for Google\u2019s confidentiality. Please reach out via email to schedule time for a full walkthrough of this work."
CTA = "This is a high-level overview, out of respect for Amazon\u2019s confidentiality. Please reach out via email to schedule time for a full walkthrough of the exciting work I\u2019ve had the opportunity to explore in my time at Amazon!"
REVIEW = "This is a high-level overview. I'm happy to walk through the details, decisions, and tradeoffs in a portfolio review."
CASES = [
    dict(
        slug="support-center", short="Support center redesign", tint="--tint-amazon",
        tags=["Usability", "Think-aloud", "B2B"],
        h1="Redesigning the carrier support center",
        summary="Usability research on a redesigned support experience for carriers, to help the team decide whether it was worth building.",
        facts=[("Company", AMZ), ("My role", "UX Researcher: plan, sessions, and synthesis"), ("Timeline", "2026"), ("Methods", "Moderated usability testing with a prototype")],
        question="Would a redesigned support center actually help carriers get unstuck?",
        did="",
        approach=[
            ("Started from the team\u2019s decision", "The study was built around one question the team needed answered: is this worth building?"),
            ("Tested with a range of carriers", "From owner-operators to large fleets, so the findings reflected very different ways of working."),
            ("Watched real tasks", "Carriers worked through key support flows in a prototype while thinking aloud."),
            ("Turned observations into recommendations", "Findings were prioritized so the team knew what to keep, change, or rethink."),
        ],
        stats=None, flips=[], found_title="",
        impact_title="What I contributed",
        impact=[("Answered the build question", "Gave the team evidence to decide whether the redesign was worth pursuing."),
                ("Showed what worked and what didn\u2019t", "Separated what to keep from what needed rethinking."),
                ("Prioritized next steps", "Clear, actionable recommendations for Design and Product.")],
        cta=CTA,
    ),
    dict(
        slug="driver-onboarding", short="Driver onboarding", tint="--tint-sage",
        tags=["Interviews", "Two rounds", "Existing data"],
        h1="Rethinking driver onboarding",
        summary="Research into how carriers get new drivers set up, and where the experience needs the most help, before the team invested in a redesign.",
        facts=[("Company", AMZ), ("My role", "UX Researcher, partnered with Design and Product"), ("Timeline", "2026"), ("Methods", "Interviews in two rounds, plus existing survey and system data")],
        question="Before redesigning, where in the onboarding journey do carriers and drivers actually need help?",
        did="",
        approach=[
            ("Started from what the team knew", "I reviewed existing data first, so the interviews could focus on what the numbers couldn\u2019t explain."),
            ("Looked at the whole journey", "I talked with carriers about everything it takes to get a driver ready, not just the screens the team planned to change."),
            ("Designed round 2 to challenge round 1", "A second round with new participants tested the early themes instead of simply confirming them."),
            ("Turned findings into a plan", "I shared prioritized recommendations with Design and Product as they planned next steps."),
        ],
        stats=None, flips=[], found_title="",
        impact_title="What I contributed",
        impact=[("Challenged an assumption early", "Helped the team check whether a redesign was the right investment before committing to it."),
                ("Kept the research focused", "Scoped the study so new interviews went deep instead of re-asking answered questions."),
                ("Gave the team a clear path forward", "Delivered prioritized, actionable recommendations.")],
        cta=CTA,
    ),
    dict(
        slug="exclusive-offers", short="Exclusive offers", tint="--tint-google",
        tags=["Concept test", "Usability", "US & Europe"],
        h1="Exclusive offers for carriers",
        summary="Research that helped shape a new way for carriers to receive and respond to contract offers, from early concept through usability testing.",
        facts=[("Company", AMZ), ("My role", "UX Researcher, partnered with Product and Design"), ("Timeline", "2026"), ("Methods", "Concept testing, then usability testing, in the US and Europe")],
        question="Does this new offer experience meet carriers\u2019 needs, and can they use it with confidence?",
        did="",
        approach=[
            ("Separated \u201cshould we\u201d from \u201ccan they\u201d", "The first phase tested the concept; the second tested the design. Each phase could answer its own questions well."),
            ("Recruited for range", "Carriers of different sizes and regions, so the findings held across very different businesses."),
            ("Asked why, not just whether", "Understanding why carriers wanted the feature mattered as much as whether they did."),
            ("Routed findings to the right owners", "Design issues went to the design team, and broader considerations went to the partner teams that own them."),
        ],
        stats=None, flips=[], found_title="",
        impact_title="What I contributed",
        impact=[("Clarified what carriers value", "Helped the team understand what success should mean to the people using the feature."),
                ("Focused the design", "Gave the team evidence to make key design decisions with confidence."),
                ("Looked beyond the interface", "Flagged considerations outside the screen that matter for adoption.")],
        cta=CTA,
    ),
    dict(
        slug="ai-dispatch", short="AI dispatch assistant", tint="--tint-compassion",
        tags=["Generative interviews", "Human-AI trust", "Early stage"],
        h1="Exploring AI for carrier dispatch",
        summary="Early generative research on how carriers might work with an AI assistant, and what it would take for them to trust one.",
        facts=[("Company", AMZ), ("My role", "UX Researcher: study plan, moderation, synthesis"), ("Timeline", "2026"), ("Methods", "Generative interviews with workflow walkthroughs and card sorting")],
        question="Where could AI genuinely help carriers, and what would it take to earn their trust?",
        did="",
        approach=[
            ("Built the study around the team\u2019s decisions", "Every part of the interview guide mapped to a question the team needed answered."),
            ("Made trust concrete", "Instead of asking how people feel about AI, I walked through real tasks and asked where they would hand off control."),
            ("Prioritized with card sorting", "Participants ranked potential capabilities, pointing to the strongest early opportunities."),
            ("Turned trust into guidance", "What participants needed in order to trust an assistant became guidance the team could design around."),
        ],
        stats=None, flips=[], found_title="",
        impact_title="What I contributed",
        impact=[("Mapped where AI could help", "A clear picture of where carriers welcome help, and where they want to stay in control."),
                ("Prioritized early opportunities", "Helped the team focus on where an assistant would matter most."),
                ("Shaped how trust gets designed in", "Gave the team guidance on earning trust, not just adding features.")],
        cta=CTA,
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
        summary="Usability research on a new Google Cloud command-line tool before launch, to see whether developers could use it without getting stuck.",
        facts=[("Company", "Google Cloud"), ("My role", "UX Researcher"), ("Timeline", "2023"), ("Methods", "Moderated think-aloud usability sessions on an early build")],
        question="Can developers complete common tasks with the new tool on the first try?",
        did="",
        approach=[
            ("Tested before launch", "Running the study on an early build meant changes could still be made easily."),
            ("Used realistic tasks", "Developers worked through common tasks while thinking aloud."),
            ("Focused on words, not just flows", "In a command-line tool, naming and wording are the interface, so that\u2019s where I looked closely."),
            ("Shared findings widely", "A readout with the team turned the findings into concrete next steps."),
        ],
        stats=None, flips=[], found_title="",
        impact_title="What I contributed",
        impact=[("Caught issues before launch", "Gave the team time to act on usability issues ahead of release."),
                ("Clear, practical recommendations", "Specific suggestions the team could act on right away."),
                ("Set up follow-on work", "The study informed the research that followed.")],
        cta=GCTA,
    ),
    dict(
        slug="maintenance", short="Maintenance notifications", tint="--tint-sage",
        tags=["Interviews", "Workflow mapping", "Concept evaluation"],
        h1="What cloud admins need from a maintenance notice",
        summary="Research into how cloud customers receive, triage, and act on planned maintenance notices, and what would make those notices easier to act on.",
        facts=[("Company", "Google Cloud"), ("My role", "UX Researcher, co-led with a second researcher"), ("Timeline", "2024"), ("Methods", "Moderated remote interviews with a concept evaluation")],
        question="How do customers handle planned maintenance today, and what would make a notice easy to act on?",
        did="",
        approach=[
            ("Scoped to what the team could act on", "Kept the study focused on planned maintenance so it could go deep."),
            ("Talked to everyone a notice touches", "Architects, admins, operators, and security specialists, since a notice passes through several people before anyone acts."),
            ("Interviews first, then concepts", "Understanding the real workflow came first; feedback on early design ideas came second."),
            ("Mapped the journey across roles", "Pieced the interviews into one shared picture of how maintenance is handled, from first notice to action."),
        ],
        stats=None, flips=[], found_title="",
        impact_title="What I contributed",
        impact=[("A shared picture of the workflow", "Gave product, design, and engineering a common reference for how customers handle maintenance."),
                ("Clear criteria for notices", "Defined what a notice needs to tell people so they can act."),
                ("Direction for the design", "Feedback that helped guide the team\u2019s next iteration.")],
        cta=GCTA,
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
