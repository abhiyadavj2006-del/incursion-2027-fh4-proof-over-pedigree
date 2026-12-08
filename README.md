# Kaabil — Proof Over Pedigree (Incursion 2027, Round 1)

**Team:** abhiyadavj2006 — Abhi Yadav (Leader), Tejasvi Yadav, Himratna Patel, Piyush Giri
**College:** Goel Institute of Technology and Management, Lucknow
**Track:** FINAL HOUR · **PS Code: FH-4** — "Proof Over Pedigree: Hiring India's Overlooked Graduates on Skill, Not College Name" (sponsored by The Painsparc Company)

## The idea

**Kaabil** (Hindi: capable) is a blind, skill-first hiring platform for Indian graduates:

1. **Prove it** — a graduate takes a real-task assessment from a real job posting (fix a bug, build a feature) on a low-end phone, in Hindi or English. No résumé is uploaded to apply.
2. **Judge it blind** — name, college and marks stay hidden until after scoring. A structured rubric scores the work; the employer sees anonymised evidence, a calibrated score and a reason to shortlist.
3. **Trust it** — authenticity is checked without relying on AI-text detection alone: task-specific validation, a short live follow-up walk-through, and transparent human review of any flag. A suspicious submission is flagged for a human — never auto-rejected.
4. **Reveal it** — only after shortlisting does the employer see who the candidate is. The shortlist is presented as a **simulated shortlist, not an actual hiring decision**.

## Why it matters (all numbers cited — see `fh4-SOURCES.md`)

- **13%** of graduates are unemployed — **20.4%** of graduate women — vs a 3.2% national rate (NITI Aayog / PLFS 2023-24) [S89].
- Only **8.25%** of graduates work in jobs matching their qualifications (Economic Survey 2024-25) [S73].
- **₹19.61 lakh** — IIT Bombay median B.Tech placement (NIRF 2025) vs **₹4.2–4.9 LPA** fresher pay at large IT-services firms [S40].
- Tier-2 vs tier-3 college changed callbacks by **−0.22 pp — nothing** — in the only randomised Indian résumé experiment (16,944 résumés to 1,412 postings) [S37].
- Work samples predict job performance at r = **.54** (classic, 1998) / **.33** (2005 re-analysis, 2022 revision); pre-hire experience predicts at r = **.06** [S119][S121][S131].
- AI-text detectors falsely flag non-native English writing as AI at **61.3%** on average (Stanford, 7 detectors) — which is why Kaabil never auto-rejects on a detector [S139].

## Files

| File | What it is |
|---|---|
| `AbhiYadav_Kaabil_FH4_Incursion_R1.pptx` | Round 1 deck — 8 slides, official Incursion template |
| `AbhiYadav_Kaabil_FH4_Incursion_R1.pdf` | Same deck, exported PDF |
| `fh4-RESEARCH.md` | Research brief: problem, solution, features, architecture, 24h prototype plan, impact targets, risks |
| `fh4-SOURCES.md` | **153 sources** (S1–S153), each marked VERIFIED (page opened) or UNVERIFIED (snippet-only), with disagreements recorded |
| `fh4-dossier.md` | FH-4 dossier verified from the official FINAL HOUR problem-statement PDF (pp. 6–7) |
| `fh4-research/` | Raw research tracks: blind hiring (38), college bias in India (43), employability (40), assessment validity (33) |
| `PS-RANKING.md` | How FH-4 was ranked #1 of the 20 official problem statements |
| `build_fh4_deck.py` | python-pptx build script for the deck (edits the official template in place) |

## Demo design (Round 2 must-show)

- **Role:** Junior Full Stack Developer (task from a real job posting).
- **Three synthetic candidates, labelled as such:** Ananya (unranked tier-3 college, strong work), Rohan (well-known college, weak work, one project copied verbatim from a public tutorial), Vikram (mid-tier college, decent work).
- **Blind shortlist:** Ananya first, Vikram second, Rohan last. **Résumé baseline:** the opposite order.
- **Suspicious evidence:** Rohan's copied project is flagged by the similarity check → **human review**, not auto-rejection.
- The deck reports how the shortlist changes vs the baseline.

## 24-hour prototype plan (Round 2, 20–25 Dec 2026)

0–3h role + task + seed data · 3–8h Flask API + Supabase + blind scoring · 8–14h React PWA + Hindi/English · 14–18h authenticity layer + baseline view · 18–21h demo run-through + video · 21–24h verification + submission.

**Stack:** React PWA · Flask · Supabase (Postgres + Auth) · Vercel. LLM (Mistral Large 4 via the team's live clude gateway) only explains scores and translates task text — never scores, never detects.

## Honesty notes

- **No pilot exists and no result is claimed.** Everything under "impact" in the brief is a TARGET to measure in a 100-candidate / 5-employer pilot in one tier-2 city.
- Blind hiring can backfire (France's anonymous-CV trial widened the minority gap by 10.7 points) — which is why Kaabil pairs blinding with structured skill tasks and publishes a bias audit.
- Where sources disagree (work-sample validity .54 vs .33; employability 56.35% vs 42.6%; graduate unemployment 13% vs 39.33% under-25), the brief records both and the deck cites the band/definition every time.
- Full problem title: "Proof Over Pedigree: Hiring India's Overlooked Graduates on Skill, Not College Name".

## Status

Round 1 deck ready for verification and submission on Unstop before **12 Dec 2026, 22:00 IST**. Not yet submitted.
