#!/usr/bin/env python3
"""Build the FH-4 'Proof Over Pedigree' (Kaabil) Incursion 2027 Round 1 deck.
Starts from a fresh copy of the official 8-slide template and edits in place,
following the exact layout/font/fill pattern of the verified AushadhiSetu deck.
"""
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

SRC = "Incursion2027_Idea_Submission_Template_Final.pptx"
OUT = "AbhiYadav_Kaabil_FH4_Incursion_R1.pptx"

BLUE = RGBColor(0xEA, 0xF0, 0xF7)
GREEN = RGBColor(0xE6, 0xF2, 0xEA)
ARROW_GREEN = RGBColor(0x1E, 0x7A, 0x46)

shutil.copy(SRC, OUT)
prs = Presentation(OUT)
assert len(prs.slides) == 8, len(prs.slides)

# COVER FIX (8 Dec): the template's gold dividers were designed for single-line
# values. The two-line title's second line ("Skill, Not College Name", box y=3.32)
# had its glyphs struck through by the title divider at y=3.45. Move that divider
# down to 3.58 and shift the whole college block down 0.10" to keep the spacing.
for _sh in prs.slides[0].shapes:
    if _sh.name == "Shape 11":    # divider under Problem Statement Title
        _sh.top = Inches(3.58)
    elif _sh.name == "Text 12":   # "College / City" label
        _sh.top = Inches(3.90)
    elif _sh.name == "Shape 13":  # divider under College / City
        _sh.top = Inches(4.50)


def tb(slide, x, y, w, h, text, size, bold, font="Calibri"):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    lines = text.split("\n")
    for i, line in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        run = para.add_run()
        run.text = line
        run.font.name = font
        run.font.size = Pt(size)
        run.font.bold = bold
    return box


def card(slide, x, y, w, h, fill):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def arrow(slide, x, y, w=0.32, h=0.30):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shp.fill.solid()
    shp.fill.fore_color.rgb = ARROW_GREEN
    shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


# ---------------- Slide 1 — Cover ----------------
s = prs.slides[0]
tb(s, 6.00, 1.22, 3.40, 0.30, "abhiyadavj2006", 14, True)
tb(s, 6.00, 2.14, 3.40, 0.30, "FINAL HOUR · FH-4", 12, True)
tb(s, 6.00, 3.04, 3.40, 0.30, "Proof Over Pedigree", 12, True)
tb(s, 6.00, 3.26, 3.40, 0.30, "Skill, Not College Name", 12, True)
tb(s, 6.00, 4.58, 3.40, 0.30, "Goel Institute of Technology and", 12, True)
tb(s, 6.00, 4.82, 3.40, 0.30, "Management, Lucknow", 12, True)
tb(s, 6.00, 5.08, 3.40, 0.45,
   "Abhi Yadav (Leader) · Tejasvi Yadav · Himratna Patel · Piyush Giri", 10, False)

# ---------------- Slide 2 — Problem Statement ----------------
s = prs.slides[1]
tb(s, 0.50, 1.12, 9.00, 0.35,
   "The college name decides who gets seen — not the skill.", 15, True)
tb(s, 0.50, 1.58, 5.95, 2.90,
   "•  13% of graduates unemployed — 20.4% of graduate women — vs a 3.2% national rate [S89].\n"
   "•  Only 8.25% work in jobs matching their qualifications — over 90% mismatched [S73].\n"
   "•  83% of engineering students left college without any job or internship offer [S68].\n"
   "•  The name is a weak signal: tier-2 vs tier-3 college changed callbacks by −0.22 pp — nothing [S37].\n"
   "•  The résumé is built on near-zero signals: pre-hire experience predicts at r = .06, education at r = .10 [S122][S131].",
   12.5, True)
for (y, big, cap) in [
    (1.58, "13%", "graduate unemployment (20.4% women) vs 3.2% national [S89]"),
    (2.60, "₹19.61L", "IIT Bombay median vs ₹4.2 LPA TCS fresher pay [S40]"),
    (3.62, "−0.22 pp", "callback change, tier-2 vs tier-3 college — no advantage [S37]"),
]:
    card(s, 6.65, y, 2.85, 0.90, BLUE)
    tb(s, 6.80, y + 0.08, 2.55, 0.45, big, 26, True)
    tb(s, 6.80, y + 0.52, 2.55, 0.35, cap, 10.5, False)
tb(s, 0.50, 4.62, 9.00, 0.45,
   "The gap: no system lets a graduate prove skill blind — employers filter by college name before seeing any work.",
   13, True)

# ---------------- Slide 3 — Proposed Solution ----------------
s = prs.slides[2]
tb(s, 0.50, 1.12, 9.00, 0.35,
   "Kaabil — prove the skill, hide the name, shortlist on work.", 15, True)
cards3 = [
    (0.50, BLUE, "1 · PROVE IT",
     "A graduate takes a real-task assessment from a real job posting — fix a bug, build a feature — on a low-end phone, in Hindi or English. No résumé is uploaded to apply."),
    (3.55, GREEN, "2 · JUDGE IT BLIND",
     "Name, college and marks stay hidden until after scoring. A structured rubric scores the work; the employer sees anonymised evidence, a calibrated score and a reason to shortlist."),
    (6.60, BLUE, "3 · TRUST IT",
     "Authenticity checked without AI-text detection alone: task-specific validation, a short live walk-through, and human review of any flag. A suspicious submission is flagged — never auto-rejected."),
]
for x, fill, head, body in cards3:
    card(s, x, 1.58, 2.90, 2.25, fill)
    tb(s, x + 0.15, 1.72, 2.60, 0.35, head, 15, True)
    tb(s, x + 0.15, 2.12, 2.60, 1.60, body, 12.5, False)
tb(s, 0.50, 4.05, 9.00, 0.90,
   "Reveal only after shortlisting  ·  Hindi-first, mobile-first, low-bandwidth (98.1% of rural internet users are on mobile data [S147])  ·  The shortlist is presented as a simulation, not a hiring decision.",
   13, True)

# ---------------- Slide 4 — Technical Approach ----------------
s = prs.slides[3]
tb(s, 0.50, 1.12, 9.00, 0.35,
   "Three layers, identity kept apart from work.", 15, True)
boxes4 = [
    (0.50, 2.30, "USERS\nCandidates — React PWA\nHindi / English · offline-tolerant\nEmployers — shortlist + reveal"),
    (3.22, 2.90, "CORE\nAPI — Flask · auth ·\nblind scoring\nEvidence — Supabase\n(identity apart from work)\nAuthenticity — similarity\nchecks · flag queue"),
    (6.54, 2.96, "OUTPUTS\nAnonymised shortlist\nscore + reason\nBaseline comparison\nbias-audit panel\nLive walk-through\nscheduling"),
]
for x, w, text in boxes4:
    card(s, x, 1.58, w, 1.75, BLUE)
    tb(s, x + 0.15, 1.70, w - 0.30, 1.55, text, 12.5, True)
arrow(s, 2.85, 2.31)
arrow(s, 6.17, 2.31)
tb(s, 0.50, 3.46, 9.00, 1.02,
   "Data flow:\n"
   "1. Candidate completes a real task (phone, Hindi/English)  →  2. Submission scored blind on a structured rubric  →  3. Authenticity checks flag anything suspicious for human review  →  4. Employer sees anonymised evidence + score  →  5. Reveal only after shortlisting; every reveal is logged.",
   13, True)
tb(s, 0.50, 4.56, 9.00, 0.50,
   "Stack:  React PWA · Flask · Supabase (Postgres + Auth) · Vercel — the team's shipped stack. LLM (Mistral Large 4 via our live clude gateway) only explains scores and translates task text — never scores, never detects.",
   12, True)

# ---------------- Slide 5 — Key Features & USP ----------------
s = prs.slides[4]
tb(s, 0.50, 1.12, 9.00, 0.35,
   "Eight features — blinding plus skill tasks, not blinding alone.", 15, True)
feats = [
    (0.50, 1.55, "•  Real-task assessments — tasks from real job postings; structured rubrics, not MCQs."),
    (5.15, 1.55, "•  Blind evaluation — name, college, marks hidden until after scoring; reveal is logged."),
    (0.50, 2.07, "•  Structured scoring — rubric-based, calibrated; every score shows its evidence."),
    (5.15, 2.07, "•  Authenticity layer — task-specific validation + similarity checks + live walk-through."),
    (0.50, 2.59, "•  Human-review queue — flags go to a human; no auto-rejection by any detector."),
    (5.15, 2.59, "•  Employer trust view — anonymised evidence, score, 'why shortlist' reason."),
    (0.50, 3.11, "•  Baseline comparison — blind shortlist shown next to the résumé-based baseline."),
    (5.15, 3.11, "•  Bias audit — shortlist composition by college tier, gender and language, published."),
]
for x, y, text in feats:
    tb(s, x, y, 4.45, 0.50, text, 13, True)
card(s, 0.50, 3.78, 9.00, 1.12, BLUE)
tb(s, 0.70, 3.92, 8.60, 0.90,
   "USP:  a blind-hiring flow built for India's overlooked graduates — mobile-first, Hindi-first, low-bandwidth — that pairs blinding with real-task proof and refuses to auto-reject on AI detection. Detectors falsely flag non-native English as AI at 61.3% on average (Stanford) [S139]; OpenAI shut its own classifier at 26% detection [S141].",
   12.5, True)

# ---------------- Slide 6 — Feasibility & Viability ----------------
s = prs.slides[5]
tb(s, 0.50, 1.12, 9.00, 0.35,
   "Feasible in 24 hours — the team's shipped stack, free tier.", 15, True)
tb(s, 0.50, 1.55, 4.55, 0.35, "24-HOUR BUILD PLAN (ROUND 2)", 13, True)
tb(s, 0.50, 1.92, 4.55, 2.95,
   "0–3 h  one role + task from a real posting; 3 synthetic candidates; rubric\n"
   "3–8 h  Flask API + Supabase (identity apart from work) + blind scoring\n"
   "8–14 h  React PWA (candidate flow + employer view) + Hindi/English\n"
   "14–18 h  authenticity layer (similarity + flags + walk-through) + baseline view\n"
   "18–21 h  demo run-through with 3 candidates; 3–5 min video\n"
   "21–24 h  verification pass; GitHub repo + live link + submission",
   12.5, True)
tb(s, 5.35, 1.55, 4.15, 0.35, "WHY IT IS FEASIBLE", 13, True)
tb(s, 5.35, 1.92, 4.15, 1.55,
   "•  Shipped stack: Flask + React + Supabase — deployed live 3×.\n"
   "•  No new platform: no Android, no simulator; a web PWA only.\n"
   "•  Free-tier cost: Vercel + Supabase free tiers; LLM via the team's live clude gateway.",
   12, True)
tb(s, 5.35, 3.25, 4.15, 0.35, "RISKS → MITIGATIONS", 13, True)
tb(s, 5.35, 3.60, 4.15, 1.35,
   "•  Blinding can backfire (France) → pair with skill tasks + publish the bias audit.\n"
   "•  Cheating arms race → design + live walk-through + human review; no detector auto-rejects.\n"
   "•  Employer adoption → pilot with 5 employers who agree to shortlist blind for one role.",
   12, True)

# ---------------- Slide 7 — Impact & Benefits ----------------
s = prs.slides[6]
tb(s, 0.50, 1.12, 9.00, 0.35,
   "Impact — targets and published precedents, never claimed results.", 15, True)
cards7 = [
    (0.50, BLUE, "CANDIDATES  ·  TARGET",
     "In a 100-candidate / 5-employer pilot in one tier-2 city (Lucknow), the share of shortlisted candidates from non-elite colleges rises vs the employers' résumé baseline — measured, not assumed."),
    (3.55, GREEN, "EMPLOYERS  ·  PRECEDENT",
     "Work samples predict performance at r = .33–.54 [S119][S121], vs r = .06 for pre-hire experience [S131]. Blind auditions raised women's advancement ~50% [S1]."),
    (6.60, BLUE, "TRUST  ·  TARGET",
     "Employers shortlist at least one candidate they would have filtered out by college name — the demo's flip, repeated in the pilot. Every reveal logged; every flag human-reviewed."),
]
for x, fill, head, body in cards7:
    card(s, x, 1.58, 2.90, 2.15, fill)
    tb(s, x + 0.15, 1.72, 2.60, 0.35, head, 13, True)
    tb(s, x + 0.15, 2.12, 2.60, 1.55, body, 12, False)
tb(s, 0.50, 3.95, 9.00, 0.95,
   "Scale:  1.09 crore pass-outs a year [S46]; 34% of employees at Zoho, Apple, NVIDIA, SAP and PayPal are Tier-3 graduates [S56] — the talent is already there, the filter hides it. 80% of employers say they hire skills-first [S77], yet dropping degree requirements changed fewer than 1 in 700 hires [S30] — Kaabil is the mechanism that makes the claim real.",
   12.5, True)

# ---------------- Slide 8 — Roadmap & References ----------------
s = prs.slides[7]
tb(s, 0.50, 1.55, 4.35, 0.35, "ROADMAP", 13, True)
tb(s, 0.50, 1.92, 4.35, 1.85,
   "Dec 2026 — R1: this deck (idea + evidence).\n"
   "20–25 Dec 2026 — R2: working prototype (24-h plan) + 3–5 min demo video + GitHub repo.\n"
   "Jan 2027 — Pilot: 100 candidates + 5 employers, one tier-2 city; measure the shortlist flip.\n"
   "Beyond — more languages (Bhashini-ready), more roles, published bias audits.",
   12.5, True)
tb(s, 0.50, 3.88, 4.35, 1.20,
   "Team abhiyadavj2006:  Abhi Yadav (Leader), Tejasvi Yadav, Himratna Patel, Piyush Giri — Goel Institute of Technology and Management, Lucknow.\n"
   "Track: FINAL HOUR — PS Code FH-4 'Proof Over Pedigree'.",
   11.5, True)
tb(s, 5.15, 1.55, 4.35, 0.35, "REFERENCES", 13, True)
tb(s, 5.15, 1.88, 4.35, 2.45,
   "1.  NITI Aayog / PLFS — 13% graduate unemployment; 20.4% women [S89]\n"
   "2.  Economic Survey 2024-25 — 8.25% in matching jobs [S73]\n"
   "3.  Batheja, Hirshleifer & Kaur (CEGA WPS-245) — 16,944 résumés, −0.22 pp [S37]\n"
   "4.  NIRF 2025 / Weekday — ₹19.61L vs ₹4.2–4.9 LPA [S40]\n"
   "5.  Schmidt & Hunter 1998 / Sackett et al. 2022 — work samples r = .54 / .33 [S119][S121]\n"
   "6.  Van Iddekinge et al. 2019 — experience predicts at r = .06 [S131]\n"
   "7.  Liang et al. (Stanford, Patterns 2023) — detectors: 61.3% FPR on non-native English [S139]\n"
   "8.  HirePro 2026 — 45% of assessments flagged for cheating [S135]\n"
   "9.  Bertrand & Mullainathan — 50% more callbacks, white-sounding names [S4]",
   10, True)
tb(s, 5.15, 4.50, 4.35, 0.30,
   "Full evidence: 153 sources — fh4-SOURCES.md in the GitHub repo.", 10.5, False)

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
