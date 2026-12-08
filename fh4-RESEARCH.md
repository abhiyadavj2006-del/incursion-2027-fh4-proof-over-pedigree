# Kaabil — Proof Over Pedigree (Incursion 2027, FH-4) — Research Brief

**Idea:** a blind, skill-first hiring platform where any Indian graduate proves job-ready skill through real work tasks, and employers shortlist on that proof — without seeing name, college or marks until after scoring.
**Team:** abhiyadavj2006 (Abhi Yadav, leader; Tejasvi Yadav; Himratna Patel; Piyush Giri). **Sources:** 153, in `fh4-SOURCES.md` — every number below cites one.
**Problem statement:** FH-4 "Proof Over Pedigree: Hiring India's Overlooked Graduates on Skill, Not College Name" (FINAL HOUR, sponsored by The Painsparc Company). Dossier verified from the official FINAL HOUR PDF, pp. 6–7 — see `fh4-dossier.md`.

## 1. Problem (with numbers)

India graduates more people than its hiring system can see fairly:

- **1.09 crore students passed out of higher education in 2023–24** — 1,289 universities, 48,246 colleges, 4.50 crore enrolled [S46]. Engineering alone: ~8.3 lakh UG pass-outs a year (AISHE); broader estimates count ~1.5M engineers a year including diplomas [S49].
- **Most of them are unemployed or mismatched.** Graduate unemployment is **13% overall and 20.4% among graduate women** (PLFS 2023-24, via NITI Aayog) — four times the 3.2% national rate [S89]. For graduates under 25 it is **39.33%** [S96]. Only **8.25% of graduates work in jobs matching their qualifications** — over 90% are in roles not aligned with their degrees [S73, S90]. **83% of 2024 engineering graduates left college with no job or internship offer** (Unstop Talent Report 2025) [S68].
- **The filter is the college name, not the skill.** NIRF 2025 medians (placed B.Tech): **IIT Bombay ₹19.61 lakh** vs large IT-services freshers at **TCS ₹4.2 LPA, Wipro ₹4.5 LPA, Accenture ₹4.5 LPA, Infosys ₹4.9 LPA** [S40]. Job postings say it openly: "Top 7 IIT college only" [S59]; "strictly open to recent graduates from IITs, NIT, BITS only" [S61]; a 7-college whitelist [S60]. ATS cutoffs filter out a CGPA 6.99 against a 7.00 threshold before a human ever sees the résumé [S62]. Fewer than 5% of engineering graduates are Tier 1 — tier-1-only hiring writes off over 95% of the talent pool [S41].
- **And the college name is a weak signal of skill.** The only randomised Indian résumé experiment (16,944 résumés to 1,412 postings) found a mid-tier (top-300) vs unranked (outside top-1,000) college changed callbacks by **−0.22 percentage points — nothing** [S37]. Work samples predict job performance at r = .54 (classic, 1998) / r = .33 (2005 re-analysis, 2022 revision) — still top-4 either way [S119, S121]. Pre-hire experience predicts at only **r = .06**, years of education at **r = .10** — the two signals a résumé is built on are near-zero [S122, S131]. Structured interviews predict at r = .42 vs unstructured at r = .19 [S121].
- **The résumé itself is failing.** 89% of UK and 86% of US employers have problems with résumés; 51% struggle to determine technical skills from one [S133]. Only **9% of corporates say fresh graduates are Day-1 job-ready, vs 68% of students who think they are** (HirePro 2026) [S110]. **45% of assessments in India were flagged for cheating in FY26** (up from 32.4% in FY22); AI-assisted cheating up 50% year-on-year [S135]. Globally, proctored-assessment cheating attempts rose 16% → 35% (2024→2025), 40% for entry-level roles [S134].
- **Blind hiring works — when done with skill tasks, not alone.** White-sounding names got **50% more callbacks** than Black-sounding names on identical CVs (Bertrand & Mullainathan, ~5,000 résumés) [S4]; whites got **36% more callbacks** than equally qualified African Americans, unchanged over 25 years (55,842 applications) [S6]. Blind orchestra auditions raised women's advancement ~50%; women went from 5% of top-5 US orchestra players (1970) to 25% [S1]. But blinding alone can backfire: France's anonymous-CV trial **widened the minority interview gap by 10.7 points** and the policy was abandoned in 2015 [S14]. The honest claim: blinding helps where reviewers are biased against a group — which is why Kaabil pairs blinding with structured real-task assessment, not blinding alone.
- **The scale of the miss:** 34% of employees at Zoho, Apple, NVIDIA, SAP and PayPal are Tier-3 graduates (Blind survey, n=1,602) [S56] — the talent is there; the filter hides it. Meanwhile 80% of Indian employers say they have adopted skills-first hiring [S77] — but dropping degree requirements changed fewer than 1 in 700 US hires [S30]. Announcements are not hiring change.

## 2. Solution

**Kaabil** (Hindi: capable, able) is a blind, skill-first hiring platform for Indian graduates:

1. **Prove it** — a graduate takes a real-task assessment designed from a real job posting (e.g. fix a bug in a real codebase, build a small feature, write a query), on a low-end phone, in Hindi or English. No résumé is uploaded to apply.
2. **Judge it blind** — identity, college and marks are hidden until after scoring. A structured rubric scores the work; the employer sees anonymised evidence, a calibrated score and a plain-language reason to shortlist.
3. **Trust it** — authenticity is checked without relying on AI-text detection alone: task-specific validation (unfamiliar codebase, specific failure modes), a short live follow-up walk-through on the submitted work, and transparent human review of any flag. A suspicious submission is flagged for a human — never auto-rejected.
4. **Reveal it** — only after shortlisting does the employer see who the candidate is. The shortlist is presented as a simulated shortlist in the demo, never as an actual hiring decision.

## 3. Features (8)

1. **Real-task assessments** — tasks designed from real job postings or set by employers (code, debug, design, data); each task has a structured rubric, not a multiple-choice quiz.
2. **Blind evaluation pipeline** — name, college, marks and photo hidden until after scoring; reveal is a logged, irreversible step.
3. **Structured scoring** — rubric-based scoring (work quality, correctness, approach) with calibration: every score shows the evidence behind it.
4. **Authenticity layer** — task-specific validation (unfamiliar context, specific failure modes) + similarity/plagiarism checks + a 30-minute live walk-through + human-review queue. **No AI-text detector is used as a rejection criterion** — detectors falsely flag non-native English writing as AI at 61.3% on average (Stanford, 7 detectors) [S139], and OpenAI shut its own classifier after 6 months at 26% detection / 9% false positives [S141].
5. **Employer trust view** — anonymised evidence, calibrated score, "why shortlist" reason, and a side-by-side comparison with the résumé-based baseline the employer would have used.
6. **Bias audit** — a simple audit of the platform's own scoring: shortlist composition by college tier, gender and language, shown to employers and candidates.
7. **Mobile-first, low-bandwidth, Indian-language** — React PWA, works on a shared low-end phone (89.1% of rural adolescents have a phone at home, only 31.4% own one [S148]); 98.1% of rural internet users access via mobile data [S147]; Hindi + English at launch, Bhashini-ready strings for more languages; government job tests already run in 15 languages [S149].
8. **Pilot onboarding plan** — a realistic plan to onboard the first 100 candidates and 5 employers in one tier-2 city (the dossier's bonus item), starting with the team's own college network in Lucknow.

## 4. Architecture

- **Candidate app (React PWA):** task list, code/text workspace, Hindi/English toggle, offline-tolerant (answers saved locally, synced when online), low-bandwidth (no heavy assets, <1 MB first load TARGET).
- **Assessment engine (Flask API):** task authoring from job postings, rubric definitions, submission intake, blind scoring service (scores computed on anonymised submissions only).
- **Evidence store (Supabase):** submissions, rubric scores, authenticity flags, audit log (who revealed what, when). Identity fields are stored separately from work, joined only at reveal.
- **Authenticity service:** similarity checks against other submissions and public sources; task-specific validation (expected failure modes, hidden tests); live walk-through scheduling; human-review queue with a full flag trail.
- **Employer view (React):** anonymised shortlist with evidence + score + reason, baseline comparison, reveal action, bias-audit panel.
- **LLM assist (Mistral Large 4 via the team's live clude gateway):** used only for plain-language explanations of scores and Hindi translation of task text — never for scoring decisions and never as a detector.

## 5. Tech stack

Flask/Python API + React PWA + Supabase (Postgres + Auth) + Vercel hosting — the exact stack the team has shipped three times (skill-showcase, DermSaathi, X1 community library). Mistral Large 4 via NVIDIA NIM (clude gateway) for explanation/translation only. Bhashini-compatible language strings. No new platform, no Android, no new simulator.

## 6. 24-hour prototype plan (Round 2, 20–25 Dec)

- **0–3 h:** One role (Junior Full Stack Developer) + task authored from a real job posting; seed 3 synthetic candidates (see demo design below); rubric written.
- **3–8 h:** Flask API + Supabase schema (identity separated from work); blind scoring service; submission intake.
- **8–14 h:** React PWA (candidate flow + employer view); Hindi/English toggle; low-bandwidth pass (small bundle, offline-tolerant saves).
- **14–18 h:** Authenticity layer (similarity check + flag queue + walk-through prompt); baseline comparison view; bias-audit panel.
- **18–21 h:** Demo run-through with the 3 synthetic candidates; fix scoring/rubric gaps; record the 3–5 min demo video.
- **21–24 h:** Verification pass (every number on the demo is labelled synthetic; no real personal data anywhere); GitHub repo + live link + submission.

## 7. Demo design (must-show, per dossier §05)

- **Role:** Junior Full Stack Developer (tasks from a real posting: fix a bug in a Flask API, add a small feature, explain the change).
- **Candidates (all synthetic, labelled as such):**
  - **A — "Ananya", unranked tier-3 college, Lucknow:** strong work — 3 shipped apps, clean code, 2 internships, clear walk-through answers.
  - **B — "Rohan", well-known college (IIT):** weak work — thin portfolio, a tutorial project copied verbatim, no internship, vague walk-through answers.
  - **C — "Vikram", mid-tier college:** decent work — one solid project, one internship, steady answers.
- **Blind shortlist (Kaabil):** A first, C second, B last — on work alone.
- **Résumé baseline:** B first (college name), A last (unranked college) — the opposite order.
- **Suspicious evidence:** B's submitted project matches a public tutorial verbatim → flagged by the similarity check → **human review** (not auto-rejection); the reviewer confirms the flag and the employer sees the flag trail.
- **Employer view:** anonymised evidence + calibrated scores + "why shortlist" reasons; reveal happens only after shortlisting.
- **Report:** how the shortlist changes vs the baseline (top pick flips from B to A). Presented as a **simulated shortlist, not an actual hiring decision**.

## 8. Expected impact (all TARGETS — no pilot exists, no results claimed)

- **TARGET:** in a 100-candidate / 5-employer pilot in one tier-2 city (Lucknow), the share of shortlisted candidates from non-elite colleges rises vs the employers' current résumé baseline.
- **TARGET:** time-to-shortlist for one role falls vs résumé screening (measured in the pilot, not assumed).
- **TARGET:** employers shortlist at least one candidate they would have filtered out by college name — the demo's flip, repeated in the pilot.
- **PRECEDENT (published, not ours):** blind auditions raised women's advancement ~50% [S1]; work samples predict performance at r = .33–.54 [S119, S121] vs r = .06 for pre-hire experience [S131]. These are precedents for the method, not results for Kaabil.

## 9. Risks / limitations (honest)

- **Blinding alone can backfire** — France [S14] and Australia BETA [S18] show anonymisation can hurt the very groups it should help where reviewers were already compensating. Mitigation: pair blinding with structured skill tasks and publish the bias audit; never claim blinding alone fixes hiring.
- **Cheating is an arms race** — 45% of Indian assessments flagged in FY26 [S135]; detectors are unreliable on non-native English [S139]. Mitigation: design (unfamiliar tasks) + live walk-through + human review; no auto-rejection by any detector.
- **Task quality is the bottleneck** — a bad task measures the wrong thing. Mitigation: tasks from real postings, rubric calibration, employer-set tasks.
- **Employer adoption is the real risk** — 80% say skills-first [S77], but degree requirements barely moved in practice [S30, S32]. Mitigation: the pilot starts with 5 employers who agree to shortlist blind for one role; the demo proves the flip.
- **No pilot, no employer, no result exists yet** — everything in §8 is a target. The deck claims no pilot result.
- **Numbers to use with care:** employability 56.35% (ISR 2026 [S80]) vs 42.6% (Mercer [S71]) — different tests; graduate unemployment 13% (all ages) vs 39.33% (under 25) [S89, S96] — cite the band every time; work-sample validity .54 vs .33 — cite both.

## 10. Strongest 5 numbers (for the deck)

1. **13%** of graduates unemployed (20.4% of graduate women) vs 3.2% national rate — NITI Aayog / PLFS [S89].
2. **8.25%** of graduates work in jobs matching their qualifications — Economic Survey 2024-25 via NITI Aayog [S73].
3. **₹19.61 lakh** IIT Bombay median vs **₹4.2–4.9 LPA** at large IT services firms — NIRF 2025 / Weekday [S40].
4. **−0.22 pp** — tier-2 vs tier-3 college changed callbacks by nothing in the only randomised Indian résumé experiment (16,944 résumés) [S37].
5. **61.3%** — AI-text detectors' average false-positive rate on non-native English writing (Stanford) [S139] — why Kaabil never auto-rejects on a detector.
