"""Rebuild the website copy of the resume (no phone number, no Amazon percentages).

Edit the text below, then run from the repo root:
    pip install reportlab
    python3 tools/resume/build_resume.py
It writes assets/Britnie_Chin_UX_Researcher_Resume.pdf, the file the site links to.
Easier option: export a PDF from your own resume doc and replace that file directly.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, Flowable)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping

OUT = os.path.join(HERE, "..", "..", "assets", "Britnie_Chin_UX_Researcher_Resume.pdf")
for n in ["Regular", "Bold", "Italic", "Medium"]:
    pdfmetrics.registerFont(TTFont(f"Roboto-{n}", os.path.join(HERE, "fonts", f"Roboto-{n}.ttf")))
addMapping("Roboto", 0, 0, "Roboto-Regular")
addMapping("Roboto", 1, 0, "Roboto-Bold")
addMapping("Roboto", 0, 1, "Roboto-Italic")
addMapping("Roboto", 1, 1, "Roboto-Bold")

INK = HexColor("#1a1a1a")
BLUE = HexColor("#1a5fd0")
GREY = HexColor("#555555")
ORANGE = HexColor("#e07800")
RULE = HexColor("#999999")

PAGE_W, PAGE_H = letter
LM = RM = 0.55 * 72
TM, BM = 0.42 * 72, 0.4 * 72
W = PAGE_W - LM - RM

def S(**k):
    base = dict(fontName="Roboto-Regular", fontSize=9, leading=11.4, textColor=INK)
    base.update(k)
    return ParagraphStyle("x", **base)
name = S(fontName="Roboto-Bold", fontSize=20, leading=23, alignment=TA_CENTER)
title = S(fontName="Roboto-Bold", fontSize=9.5, leading=12, alignment=TA_CENTER, textColor=BLUE)
contact = S(fontSize=8.8, alignment=TA_CENTER, textColor=INK)
section = S(fontName="Roboto-Bold", fontSize=9.6, leading=12)
body = S()
role = S(fontName="Roboto-Bold", fontSize=9.2)
dates = S(fontName="Roboto-Bold", fontSize=8.5, textColor=GREY, alignment=2)
blurb = S(fontName="Roboto-Italic", fontSize=8.6, leading=10.6)
bullet = S(leftIndent=11, bulletIndent=1, bulletFontName="DejaVu", bulletFontSize=6.5)
pdfmetrics.registerFont(TTFont("DejaVu", os.path.join(HERE, "fonts", "DejaVuSans.ttf")))


class Rule(Flowable):
    def __init__(self, w, color=RULE, t=0.6):
        super().__init__(); self.w, self.color, self.t = w, color, t; self.height = t
    def draw(self):
        self.canv.setStrokeColor(self.color); self.canv.setLineWidth(self.t)
        self.canv.line(0, 0, self.w, 0)


def sec(t):
    return [Spacer(1, 5), Paragraph(t, section), Spacer(1, 1.5), Rule(W), Spacer(1, 3)]


def b(t):
    return Paragraph(t, bullet, bulletText="▸")


class Head(Flowable):
    """Title left, dates right on one line; drawn title-first so text extracts in reading order."""
    def __init__(self, left, right):
        super().__init__(); self.l = Paragraph(left, role); self.r = Paragraph(right, dates)
    def wrap(self, aw, ah):
        self.lh = self.l.wrap(aw * 0.7, ah)[1]; self.r.wrap(aw, ah); self.aw = aw
        return aw, self.lh
    def draw(self):
        self.l.drawOn(self.canv, 0, 0); self.r.drawOn(self.canv, 0, 0)


def head(left, right):
    return [Spacer(1, 3.5), Paragraph(f"{left} <font name='Roboto-Regular' color='#555555'>&nbsp;|&nbsp; {right}</font>", role)]


def co(n):
    return f'<font color="#1a5fd0">{n}</font>'


st = []
st += [Paragraph("BRITNIE CHIN", name),
       Paragraph("UX RESEARCHER", title),
       Paragraph("Seattle, WA &nbsp;|&nbsp; britniechin@gmail.com &nbsp;|&nbsp; "
                 "linkedin.com/in/britniechin &nbsp;|&nbsp; Portfolio: chinbritnie.com", contact),
       Spacer(1, 4), Rule(W, INK, 1)]

st += sec("PROFESSIONAL SUMMARY")
st.append(Paragraph(
    "<b>UX researcher</b> with 4+ years across contract and internship roles, running mixed-methods studies from "
    "discovery through design validation for mobile, web, and enterprise products. Current work focuses on where people "
    "trust AI and where they draw the line. Runs concurrent projects on tight timelines and turns findings "
    "into prioritized recommendations for design, product, and engineering.", body))

st += sec("CORE COMPETENCIES &amp; TECHNICAL SKILLS")
st.append(Paragraph(
    "<b>Research Methods:</b> Usability Testing (Moderated &amp; Unmoderated), Heuristic Evaluation, Competitive Analysis, "
    "Concept Testing, A/B Testing, In-Depth Interviews, Contextual Inquiry &amp; Field Studies, Survey Design &amp; "
    "Quantitative Analysis, Jobs-to-be-Done (JTBD), Journey Mapping, Prototype Testing, Design Critique.", body))
st.append(Spacer(1, 2.5))
st.append(Paragraph("<b>Collaboration:</b> Cross-Functional Partnership, Stakeholder Communication, Project Management, Risk Tracking.", body))
st.append(Spacer(1, 2.5))
st.append(Paragraph(
    "<b>Tools &amp; Software:</b> Figma, Miro, Jira, Confluence, Microsoft PowerPoint, Excel &amp; Word, Google Workspace, "
    "Qualtrics, UserTesting, UserZoom, dScout, Respondent, Atlas.ti, Dovetail.", body))
st.append(Spacer(1, 2.5))
st.append(Paragraph(
    "<b>Domain Expertise:</b> Mobile Apps, E-Commerce, Supply Chain &amp; Middle-Mile Logistics, AI/ML Workflow "
    "Optimization, Human-AI Trust, Enterprise Cloud Infrastructure (DevOps/SRE), FinTech, AAA Gaming.", body))

st += sec("PROFESSIONAL EXPERIENCE")
st += head(f"UX Researcher — {co('Amazon')} <font name='Roboto-Regular'>(via Apex Systems)</font>",
           "Jul 2025 – Present | Seattle, WA")
st.append(Paragraph("Middle Mile transportation products used by carriers, dispatchers, drivers, and dock and yard associates.", blurb))
st += [
    b("Led 12 studies in nine months (about 70 participants, US and EU) across three product areas, running concept tests, "
      "usability tests, interviews, and site visits concurrently."),
    b("Mapped where users want AI and where they draw the line for an AI dispatch assistant: open to proactive alerts and "
      "dispute help, with hard limits on autonomous booking and compliance portals."),
    b("Recommended against redesigning a driver onboarding flow after research showed it already worked; a second round confirmed the real drop-off happened before and after it, "
      "redirecting the team to those communication gaps."),
    b("Reframed success metrics for an exclusive-offers concept to time-to-decision and resolution rate. Research narrowed "
      "scope to one negotiation model, and the layout preferred by all 5 participants is the one that shipped."),
    b("Prioritized recommendations by effort and impact and tracked three adoption risks through launch."),
]
st += head(f"UX Researcher — {co('Compassion International')} <font name='Roboto-Regular'>(via TEKsystems)</font>",
           "Mar 2025 – Jul 2025 | Remote")
st.append(Paragraph("Rapid UX research across fundraising, onboarding, and engagement experiences.", blurb))
st += [
    b("Delivered seven mixed-methods studies in five months across fundraising, onboarding, live events, and mobile push "
      "notifications, using concept tests, usability tests, heuristic evaluation, and A/B validation."),
    b("Ran a concept test (n=12) and a usability test (n=15) of a peer-to-peer fundraiser flow, leading to recommendations to "
      "add an introduction page, clarify goals and prioritization, and increase fee transparency."),
    b("Led a four-platform competitive analysis (n=32) on trust, desire, and NPS: emotion drives why people give, while "
      "clarity and trust drive whether and how."),
]
st += head(f"UX Researcher — {co('Google Cloud')} <font name='Roboto-Regular'>(via Accenture)</font>",
           "Sep 2023 – Feb 2024 | Seattle, WA")
st.append(Paragraph("Enterprise cloud infrastructure experiences used by cloud architects, DevOps engineers, and site reliability engineers.", blurb))
st += [
    b("Moderated contextual interviews, usability studies, and CLI concept evaluations to find barriers in onboarding, CLI "
      "usability, and system transparency."),
    b("Applied jobs-to-be-done, journey mapping, and mental models to set roadmap priorities, including command naming and "
      "terminology fixes."),
]
st += head(f"UX Research Assistant — {co('Warner Bros. Games')}", "Sep 2022 – Aug 2023 | Seattle, WA")
st.append(Paragraph("User research across AAA game experiences, evaluating gameplay systems, usability, and player behaviors.", blurb))
st += [
    b("Ran playtests, usability tests, heuristic evaluations, and competitive analysis on AAA console and PC titles; evaluated "
      "MultiVersus storefront navigation and progression loops to guide interface iterations."),
    b("Designed and analyzed large-scale player surveys, including data cleaning and quantitative analysis."),
]
st.append(Spacer(1, 3.5))
st.append(Paragraph(
    f"<b>UX Researcher — {co('Microsoft')}</b> (via Brooksource) <font color='#555555'>(Jun&nbsp;–&nbsp;Aug&nbsp;2022)</font>"
    f" &nbsp;|&nbsp; <b>UX Research Intern — {co('Charles Schwab')}</b> <font color='#555555'>(Jun&nbsp;–&nbsp;Aug&nbsp;2021)</font>", body))
st += [
    b("<b>Microsoft:</b> Planned benchmark usability studies and surveys for Azure and cloud e-commerce purchasing flows."),
    b("<b>Charles Schwab:</b> Completed seven research projects in nine weeks for client integration and dashboard workflows."),
]

st += sec("EDUCATION &amp; PUBLICATIONS")
st.append(Paragraph("<b>University of Washington</b> \u2014 B.S. Human Centered Design &amp; Engineering (HCDE); "
                    "Minors: Business Administration &amp; Data Science", body))
st += [
    b("<b>CHI '21:</b> <i>\"The Show Must Go On: A Conceptual Model of Conducting Synchronous Participatory Design With Children Online\"</i> "
      "<font color='#e07800'><b>[BEST&nbsp;PAPER&nbsp;AWARD]</b></font>"),
    b("<b>IDC '21:</b> <i>\"Would You Rather: A Focus Group Method for Eliciting and Discussing Formative Design Insights with Children\"</i>"),
]


def footer(c, d):
    c.saveState(); c.setFont("Roboto-Regular", 7.5); c.setFillColor(HexColor("#888888"))
    c.drawString(LM, 0.3 * 72, "Britnie Chin — UX Researcher Resume")
    c.restoreState()


doc = BaseDocTemplate(OUT, pagesize=letter, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM,
                      title="Britnie Chin - UX Researcher Resume", author="Britnie Chin")
doc.addPageTemplates([PageTemplate(frames=[Frame(LM, BM, W, PAGE_H - TM - BM, 0, 0, 0, 0)], )])
doc.build(st)
