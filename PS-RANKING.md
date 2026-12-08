# Incursion 2027 — Problem Statement Ranking for team abhiyadavj2006

**Team:** abhiyadavj2006 — Abhi Yadav (Leader), Tejasvi Yadav, Himratna Patel, Piyush Giri; Goel Institute of Technology and Management, Lucknow.
**Date:** 8 Dec 2026. **Round 1 PPT due:** 12 Dec 2026, 22:00 IST. **Round 2 prototype:** 20–25 Dec 2026.
**Method:** read all five official track PDFs in full on incursion.tech/problems (Rogue Protocol, Firewall Zero, Final Hour, Glass Wall, Survival City) — every PS below is taken from its dossier's Objective (02) and Must-Show Demo (05).

**Abhi's stack (for judging fit):** Flask/Python full-stack, React, Vercel, Supabase, AI/ML via Mistral Large 4 on NVIDIA NIM (clude — a shipped Claude-compatible LLM API gateway), scikit-learn forecasting. Shipped live apps: live-tracker-location (maps + ingestion), DermSaathi (rule-based Flask triage questionnaire), skill-showcase (Flask API + React dashboard), DSA Problems API, X1 community library (Supabase + Vercel). No shipped work in: computer vision, geospatial/satellite, traffic simulation (SUMO), desktop automation (Rings/Windows), cryptography/Merkle trees, Android/on-device OCR.

**Judging criteria:** (1) fit to his shipped stack, (2) honest 24-hour prototype feasibility for Round 2, (3) genuine reuse of his existing work — never claimed where it is not real.

**Rule (verified 8 Dec 2026):** teams MUST pick one of the 20 official PS. There is no own-problem option and no "Open Innovation" PS code — "Open Innovation" is only the name of the Final Hour track. The AushadhiSetu deck therefore CANNOT be submitted as-is.

---

## 1. All 20 problem statements — one line each (objective + must-show demo)

### Track 1 — ROGUE PROTOCOL (AI & Agentic Systems, powered by Rings)

| PS | Title | One line |
|---|---|---|
| **RP-1** | Autonomous Supplier Payment Assistant for Small Shops | Agent reads supplier invoices, matches them to orders, pays the correct amount in payment test mode, blocks duplicates/wrong amounts/changed bank details within a weekly budget, with owner approval and a plain-language log. **Demo:** run one week of synthetic invoices; show correct payment, a duplicate blocked, a wrong amount flagged, a bank-detail change held for approval, the budget stopping a payment; report matching accuracy vs a manual baseline. |
| **RP-2** | AgentShield: Secure AI Agent Execution Against Prompt Injection and Tool Misuse | Build a multi-tool agent, demonstrate an indirect prompt injection hijacking it to leak data, then add an in-path policy engine / taint-tracking middleware that blocks unauthorised cross-tool flows before execution, with a human-readable causal trace. **Demo:** baseline agent hijacked (reads private file, sends it out) vs defended agent blocking the exfiltration while a normal multi-step task still completes; report attack success rate before/after and wrongly-blocked legitimate tasks. |
| **RP-3** *(sponsored, Rings)* | Build Once, Share Forever: Installable Agentic Workflows for Students and Developers | Build an agentic workflow on **Rings (Windows desktop)** that completes a real multi-step task across ≥2 apps/files/folders, adapts to changed inputs, requires approval for risky actions, logs every step in plain language, and packages as a single installable file. **Demo:** import the workflow on a second machine/fresh Rings profile, show the permissions prompt, run the task end-to-end with approvals and audit log, show adaptation to a changed folder layout, and at least one unsafe action blocked (e.g. deleting outside declared folders). |
| **RP-4** *(sponsored, Rings)* | Proof of Work: Verified, Privacy-First Skill Records Built From Real Work | Agent collects evidence from a user's work sessions in **Rings**, validates it, flags gaming, and turns it into a signed, privacy-first proof-of-work record (shareable card + verification page) the user controls. **Demo:** cards for three personas (genuine / padded / scripted fake) — genuine passes, edited card fails verification, fake flagged, uncertain cases to human review; a stranger verifies a card in under 60 seconds; name/college hidden then revealed to one employer only. |

### Track 2 — FIREWALL ZERO (Cybersecurity & FinTech)

| PS | Title | One line |
|---|---|---|
| **FZ-1** | Quishing-to-Incident: Unified Threat Detection Across Phishing, QR Codes, and Log Anomalies | Ingest suspicious messages, decode QR-code ("quishing") links without visiting them, score phishing probability with an ML classifier (PhishTank/UCI data), watch auth logs for anomalies, and correlate everything into one incident timeline. **Demo:** feed a prepared phishing email with a QR code, decode + score it, show a simulated login anomaly for the same user, and one correlated incident timeline replacing three alerts; report precision/recall/false-positive rate on the common labelled test set. |
| **FZ-2** | MuleTrace India: Uncovering Coordinated Mule-Account Networks and Suspicious Money Trails | Identify mule accounts and coordinated fraud chains from a synthetic transaction graph (PaySim/IEEE-CIS/Elliptic-style), with explainable, plain-language alerts. **Demo:** load the common synthetic graph, walk the analyst workflow (behaviour alerts → connected-account view → fund movement), open one alert with reasons, show a legitimate account correctly NOT flagged; report precision/recall/false-alert rate. |
| **FZ-3** | Project Blackout: Measuring and Mitigating Re-identification Risks in Anonymized Data | Find vulnerable records across ≥2 datasets, estimate re-identification risk, and apply privacy-preserving transformations (generalisation/suppression), showing a measurable risk drop while keeping data useful. **Demo:** analyse two or more datasets, calculate baseline privacy risk, transform, and report the quantitative risk reduction vs baseline and utility retained (model accuracy / query error before and after). |
| **FZ-4** | FlexiCredit: Income-Volatility-Aware Credit Affordability and Repayment Stress Assessment System | Assess gig/daily-wage workers' sustainable repayment capacity from irregular multi-source income, essential expenses and obligations; simulate repayment stress under three income scenarios and recommend affordable amounts/schedules with an explainable report. **Demo:** synthetic gig-worker profiles, volatility analysis + stress simulation for three scenarios, comparison against a fixed-monthly-income baseline, explainable report (simulated assessments only — never claim real loan approvals). |

### Track 3 — FINAL HOUR (Open Innovation)

| PS | Title | One line |
|---|---|---|
| **FH-1** | CrowdShield: Proactive Crowd-Crush and Heat Risk Management at Mass Gatherings | Decision-support system that estimates crowd density from camera feeds / aggregate signals, predicts choke points before they form, suggests marshal rerouting, plus a heat-stress layer (temperature + humidity → water/medical alerts). **Demo:** run recorded/simulated crowd video, show the density heatmap turning red at a bottleneck, the predicted choke point and a human-approved rerouting suggestion; report density-estimation error, warning lead time, and comparison vs a fixed-capacity-threshold baseline. |
| **FH-2** | Last-Mile Recall: Offline Batch Check for Substandard Medicines | Offline phone tool for pharmacists/ASHAs that parses months of CDSCO NSQ/spurious PDFs into a batch ledger, then camera-scans a medicine pack and returns MATCH / NEAR MATCH / NOT LISTED in seconds, offline, in the user's language. **Demo:** in airplane mode, scan five packs (2 listed failing batches, 3 non-listed), show each verdict and time; report ledger accuracy, recall at 1% false alerts, median time to verdict, and manual-PDF vs scan check time for 10 batches. |
| **FH-3** | Disaster Compensation Claim Reconstruction Using Geospatial Evidence | Reconstruct a disaster compensation claim from satellite crop history (Sentinel-2 NDVI, Sentinel-1 radar), land-parcel data and neighbour/official attestations into a draft claim file showing evidence present, gaps and uncertainties (decisions stay with the officer). **Demo:** for a sample parcel, show crop history before/after a flood, attestations collected, and a generated claim packet listing evidence, gaps and uncertainties; report evidence completeness and claim-preparation time vs a manual baseline. |
| **FH-4** *(sponsored, Painsparc)* | Proof Over Pedigree: Hiring India's Overlooked Graduates on Skill, Not College Name | Open, fair system where any graduate proves job-ready skill through real work tasks and an employer can trust that proof enough to shortlist — blind evaluation (name/college/marks hidden until after scoring), task-specific validation, interactive verification and human review to resist cheating (incl. AI-ghostwritten submissions); mobile-first, low bandwidth, ≥1 Indian language. **Demo:** one role + ≥3 synthetic candidates (one unranked-college strong worker, one well-known-college weak worker), run them through, show the blind shortlist next to a résumé-based baseline, flag one suspicious piece of evidence for human review, show what the employer sees; report how the shortlist changes vs baseline. |

### Track 4 — GLASS WALL (GovTech & Transparent Governance)

| PS | Title | One line |
|---|---|---|
| **GW-1** | Public Procurement Integrity & Price-Anomaly Explorer | Citizen-facing web platform ingesting messy Indian public-procurement data (OCDS + GeM/CPPP snapshots), normalising schemas, resolving entities, computing explainable red-flag indicators (≥3, e.g. short bidding window, single bid, vendor concentration) and cross-department price benchmarks, with a plain-language audit trail. **Demo:** walkthrough on real tender-data snapshots showing source records and the exact formula/threshold/fields behind each flag; contracts with no flags shown as "no defined risk indicators triggered" (never "clean"). |
| **GW-2** | Plain-Language Scheme Discovery & Application Readiness Assistant | Web app using dated scheme rules modelled on myScheme + synthetic citizen records that matches citizens to central/state schemes through simple plain-language questions, explains eligibility, maps prerequisite document chains, handles incomplete/conflicting information, and gives a pre-submission readiness tracker with rejection-risk assessment. **Demo:** a citizen persona goes from zero scheme awareness to matched schemes + submission-ready document checklist, then personas with incomplete/conflicting info handled with clear follow-up questions; report eligibility accuracy and checklist completeness on known-outcome personas. |
| **GW-3** | Close the Loop: Make "Resolved" Something a Grievance System Must Prove | Grievance system where "resolved" must be proven: clear ownership, SLA clock with automatic escalation on breach, citizen closure verification (citizen confirms/rejects), fake-closure detection, and pattern analysis of chronic delays/suspicious closures. **Demo:** a working complaint-to-closure flow — citizen files, SLA clock starts, ownership and hand-offs visible, breach escalates automatically, citizen rejects a fake closure, public transparency view (no personal data) updates, pattern view flags chronic-delay departments; measure escalation correctness and closure-evidence validation on synthetic cases. |
| **GW-4** | Bharat Trust Log: A National Transparency Log for Government Records | Certificate-Transparency-style append-only log (Merkle tree, Ed25519, signed checkpoints) across mock government departments, so any citizen can verify a record was included and not altered/deleted/backdated, with corrections only as new linked entries. **Demo:** issue synthetic records, verify one with its inclusion proof, then tamper/delete/backdate a record in the database and show the monitor detecting it with cryptographic evidence; show a correction as a linked new entry; explain what offline verification does and does not guarantee. |

### Track 5 — SURVIVAL CITY (Smart Cities & Civic Services)

| PS | Title | One line |
|---|---|---|
| **SC-1** | Resilient Urban Mobility: Maintaining Transportation Connectivity During Infrastructure Failures | System that identifies critical roads/bridges/transit links, simulates failures (floods, damaged roads, unavailable transit) on an OSM/GTFS city snapshot, and shows how connectivity to essential destinations (hospitals, schools, markets) holds up or recovers via alternative multimodal routes. **Demo:** simulate multiple failures on a city map, show affected neighbourhoods and inaccessible essential destinations, compare connectivity/travel accessibility before and after a recovery strategy (metrics: % locations still connected, isolated neighbourhoods, average travel time). |
| **SC-2** | Adaptive Traffic Signal Timing for Indian Junctions | Adaptive signal-timing controller (SUMO + OSM + synthetic demand) for mixed Indian traffic (cars, two-wheelers, autos, buses, pedestrians, imperfect/missing sensor data) that cuts waiting time vs fixed-time signals. **Demo:** compare fixed-time vs your solution on the same simulated scenarios; report average waiting time, queue length and pedestrian delay for both (simulation only — no live infrastructure control). |
| **SC-3** | Leak Detection in Intermittent Water Supply Networks | Software that detects leaks in intermittent water supply from simulated flow/pressure/supply-schedule data (where tank-filling makes conventional minimum-night-flow analysis unreliable), localises likely leak areas and estimates water loss. **Demo:** detect leaks during scheduled supply periods and compare against a conventional minimum-night-flow baseline; report detection precision/recall, localisation accuracy and estimated water-loss error. |
| **SC-4** | Equitable Detection of Unreported Civic and Sanitation Issues in Urban Wards | Go beyond citizen reports alone: fuse reports with maps/public datasets/field observations to find unreported civic/sanitation issues and neighbourhoods where reporting is likely low, and present a prioritised, actionable view for ward officials. **Demo:** compare a reports-only approach vs your approach on issue coverage, prioritisation accuracy and neighbourhood-level disparities; present predicted issues as inspection candidates (not confirmed facts); show a simple interface non-technical ward staff can use. |

---

## 2. Ranked TOP 3 best fits for Abhi

### #1 — FH-4 Proof Over Pedigree (Final Hour · Fair Hiring, sponsored by The Painsparc Company)
**One line:** A blind, skill-first hiring platform where graduates prove job-ready skill through real tasks and employers shortlist without ever seeing college name, marks or identity until after scoring.

**Why it ranks first:**
- **Stack fit — the best of the 20.** It is a pure full-stack web app (Flask/Python API + React + Supabase) — exactly what Abhi has shipped three times (skill-showcase, DermSaathi, X1 community library). No new platform, no new simulator, no mobile/OCR/CV/crypto.
- **24-hour feasibility — high.** The build is a workflow + scoring system: role/task authoring, candidate submissions, blind scoring pipeline, authenticity-flag queue, employer view. Every piece is CRUD + rules + a clean UI. The demo is fully scripted (1 role, 3 synthetic candidates) so demo risk is low.
- **Genuine personal motivation — the strongest of the 20.** Abhi is himself a BTech student at Goel Institute (a non-elite college) who has lived college-name filtering in internship/job applications. The problem statement is his own story; that is real in a way no other PS on this list is.
- **Sponsored PS** (Painsparc) — sponsored statements typically get sponsor attention in judging.
- **Honest reuse:** the Flask API + React dashboard architecture of skill-showcase transfers directly (same shape: users → records → verification view); DermSaathi's structured, rule-based questionnaire flow is the same pattern as a task-assessment flow; his own portfolio, 15 Forage simulations and 21 Google Cloud badges are real, lived evidence of the problem (skills without a pedigree signal). The optional Rings proof-of-work integration (RP-4) is explicitly bonus-only and NOT required — do not build it.
- **Honest caveat:** the authenticity/anti-cheating design must be real (task-specific validation + interactive verification + human review), not "AI-text detection" — the dossier itself forbids relying on AI-text detection alone. That is design work, not a blocker.

### #2 — GW-2 Plain-Language Scheme Discovery & Application Readiness Assistant (Glass Wall · Public Services)
**One line:** A plain-language web app that matches citizens to welfare schemes through simple questions, explains why they qualify, maps the document chain they need, and gives a submission-readiness checklist with rejection-risk assessment.

**Why it ranks second:**
- **Stack fit — excellent.** Questionnaire → rules engine → matching → checklist is the simplest robust full-stack shape, and it is the shape Abhi has already shipped (DermSaathi is a rule-based triage questionnaire in Flask).
- **24-hour feasibility — the highest of the 20.** Deterministic demo on known-outcome synthetic personas (eligible / ineligible / incomplete / conflicting) means the demo cannot fail in an unpredictable way. No ML model must train; the LLM is used only for plain-language explanation.
- **Genuine LLM differentiator:** his Mistral Large 4 access via clude is a real, working asset for generating the plain-language Hindi explanations and follow-up questions — the one place on this list where his LLM gateway is a natural fit rather than a bolt-on.
- **Honest reuse:** DermSaathi's rule-based triage/questionnaire pattern and Flask structure transfer directly (same architecture, different rules); AushadhiSetu's Hindi-first, low-bandwidth, low-literacy thinking transfers as design, not code. **No AushadhiSetu domain data is reusable** — scheme rules and welfare-enrolment evidence are entirely different data.
- **Honest caveat:** the least "flashy" of the top 3 — it wins on correctness and completeness, not on a wow demo. The eligibility reasoning must be structured and explainable, not a chatbot guessing.

### #3 — RP-1 Autonomous Supplier Payment Assistant for Small Shops (Rogue Protocol · Agentic Payments & Commerce)
**One line:** An LLM agent that reads supplier invoices, matches them to orders, pays the correct amount in payment test mode, and blocks duplicates, wrong amounts and changed bank details within a weekly budget — with owner approval and a plain-language payment log.

**Why it ranks third:**
- **Stack fit — good, and the best use of his single strongest asset.** Abhi's clude is a shipped LLM API gateway with tool-calling — the closest thing to agentic infrastructure in his portfolio. RP-1 is the one PS where that experience is directly the core of the product (agent + tools + approvals + logs), not a side feature. No special platform is required (unlike RP-3/RP-4, which need Rings on Windows).
- **24-hour feasibility — high.** Invoice matching + payee verification + budget rules + a plain-language log is a Flask backend with a React dashboard; the demo is a scripted week of synthetic invoices with five crisp checkpoints (correct payment, duplicate blocked, wrong amount flagged, bank-detail change held, budget stops a payment).
- **Honest reuse:** clude's LLM/tool-calling proxy architecture is the genuine template for the agent core (LLM reads invoices → calls matching/payment tools → logs); the approval-gate and plain-language-log patterns are the same as AushadhiSetu's alert/transfer-request workflow in shape only. **No AushadhiSetu domain data or code is reusable** — invoices, payees and UPI test-mode are a different world.
- **Honest caveats:** (a) the agent must genuinely plan and act (match → verify → approve → pay), not be a chatbot wrapper around a form — judges will test this; (b) payments are test-mode/sandbox only, never real money; (c) invoice OCR/parsing quality is the main technical risk in 24 hours — mitigate by seeding clean typed invoices plus a few scans.

---

## 3. What changes from the AushadhiSetu deck (per top-3 pick)

The 8-slide mandatory template structure is reusable for all three. **Nothing else from the AushadhiSetu deck survives** — its problem numbers, solution, architecture, features, feasibility plan and impact figures are all health-domain and do not apply. Concretely:

### FH-4 — what changes
- **Slide 2 (Problem):** replace entirely. New numbers needed: NITI Aayog graduate unemployment (13%; 20.4% among graduate women), India Skills Report 2026 employability (56.35%), the 16,944-résumé study (mid-tier college ranking gave no callback advantage over unranked), plus the dossier's own sources. AushadhiSetu's PHC/OOPE numbers are irrelevant.
- **Slide 3 (Solution):** blind evaluation pipeline (task → blind scoring → authenticity check → human review → employer shortlist) instead of stock board / transfer / forecast.
- **Slide 4 (Architecture):** assessment engine + blind-scoring service + evidence store (Supabase) + employer view, instead of stock/forecast services + SMS gateway.
- **Slide 5 (Features):** real-task assessments, blind pipeline, authenticity checks, employer trust view, mobile-first + Indian-language UI.
- **Slide 6 (Feasibility):** new 24-hour plan for an assessment platform (task authoring → submissions → blind scoring → demo with 3 synthetic candidates).
- **Slide 7 (Impact):** shortlist-change vs résumé baseline (the demo metric), not stock-out reduction.
- **Slide 8 (Roadmap/References):** hiring/assessment literature.
- **Key new research:** blind-hiring evidence and methods; real-task assessment design (from real job postings); cheating-resistance beyond AI-text detection (task-specific validation, interactive verification, human review); Bhashini / low-bandwidth mobile patterns.

### GW-2 — what changes
- **Slide 2 (Problem):** replace entirely. New numbers needed: welfare enrolment gaps (J-PAL Delhi widow-pension study: only ~1/3 of 1,200+ eligible women enrolled; direct application help beat information alone), fragmented scheme landscape, document-mismatch rejections.
- **Slide 3 (Solution):** scheme matching + document-chain mapping + readiness tracker, instead of stock/transfer/forecast.
- **Slide 4 (Architecture):** scheme-rules engine (dated rules modelled on myScheme) + LLM explanation layer (Mistral via clude) + persona store, instead of stock/forecast services.
- **Slide 5 (Features):** plain-language matching with "why you qualify", document dependency map, readiness checklist, rejection-risk assessment, CSC-operator assisted mode.
- **Slide 6 (Feasibility):** new 24-hour plan (rules seeding → matching engine → checklist → demo personas).
- **Slide 7 (Impact):** eligibility accuracy and checklist completeness on known-outcome personas; enrolment-uplift framing from the J-PAL evidence.
- **Slide 8 (Roadmap/References):** myScheme / welfare literature.
- **Key new research:** myScheme scheme catalogue and eligibility rules; document chains and prerequisite certificates; CSC operator workflows; common rejection reasons; the organiser-provided dated scheme rules (use those, not live portal scraping).

### RP-1 — what changes
- **Slide 2 (Problem):** replace entirely. New numbers needed: bogus-invoice / business-email-compromise fraud (Grant Thornton; the ₹2 crore Chennai trading-company case), small-shop payment pain (late/duplicate/wrong-amount payments, no affordable accountant).
- **Slide 3 (Solution):** agent loop (read invoice → match order → verify payee → check budget → pay in test mode / hold for approval) with plain-language log, instead of stock/transfer/forecast.
- **Slide 4 (Architecture):** LLM agent core (Mistral via clude) + invoice parser/OCR + matching engine + payment sandbox + approval gates + audit log, instead of stock/forecast services.
- **Slide 5 (Features):** invoice-to-order matching, duplicate/wrong-amount detection, payee verification + changed-bank-detail flag, weekly budget limits, Indian-language voice/chat, exportable payment log.
- **Slide 6 (Feasibility):** new 24-hour plan (seed synthetic invoices/orders → matching engine → mock payment → approval rules → demo week).
- **Slide 7 (Impact):** matching accuracy and approval-rule compliance vs manual baseline; duplicates/fraudulent payments caught.
- **Slide 8 (Roadmap/References):** payment-fraud literature; UPI sandbox docs.
- **Key new research:** UPI / payment-gateway sandbox and test-mode mechanics; invoice OCR/parsing options; payee-verification patterns; the organiser-provided starter set of test invoices/orders.

---

## 4. Honourable mentions (close, but not top 3)

- **FZ-4 FlexiCredit (#4):** very buildable scoring dashboard; its forecast + scenario-simulation + explainable-report shape is the closest structural cousin to AushadhiSetu's forecasting. Loses to RP-1 because it is a generic scoring dashboard with no agentic/LLM edge and the "credit" framing must constantly disclaim real approvals.
- **GW-3 Close the Loop (#5):** pure CRUD workflow (complaint → SLA clock → escalation → closure verification → pattern view); very buildable in 24h. Loses to GW-2 because its demo is a scripted lifecycle with less technical distinction.
- **GW-1 Procurement Explorer:** strong data-pipeline + dashboard fit, and Abhi has done data-heavy dashboards — but OCDS schema normalisation + entity resolution is the heaviest data work on this list and the demo must run on real tender snapshots, not seeded data. Feasible, but riskier than GW-2/GW-3.
- **FZ-1 Quishing-to-Incident:** good Python/ML fit (classifier + QR decode + log anomalies + correlation), but it is three subsystems in one demo and Abhi has no shipped security/ML-classifier work; the common labelled test set helps, but 24h is tight.
- **SC-1 Resilient Urban Mobility:** map dashboard; his live-tracker-location map experience is genuinely relevant. Loses because network-connectivity analysis (isolated neighbourhoods, recovery strategies) is new domain work, and the demo needs a convincing OSM/GTFS failure simulation.

## 5. Honest bad fits — say so plainly

- **FH-1 CrowdShield:** computer-vision crowd counting (ShanghaiTech/UCF-QNRF) — Abhi has zero shipped CV work; not credible in 24 hours.
- **FH-3 Disaster Compensation:** satellite imagery / NDVI / Bhuvan geospatial work — outside his stack entirely.
- **SC-2 Adaptive Traffic Signals:** requires SUMO, a traffic simulator he has never used, plus traffic-engineering domain knowledge.
- **RP-3 / RP-4 (Rings, sponsored):** both require building on Rings, a Windows desktop agent platform Abhi has never used, on a Linux VM (organisers offer Windows access, but learning a new platform inside a 24-hour build is the riskiest bet on this list). RP-4's underlying idea is good — but the platform requirement kills it for this team.
- **FH-2 Last-Mile Recall:** the nearest PS to AushadhiSetu in *theme* (medicines, health workers, last mile) but a different *build* — Android app + on-device OCR (ML Kit/PaddleOCR) + offline-first ledger. Abhi's stack is web (Flask/React/Vercel); he has no Android or on-device-ML work. The AushadhiSetu availability research does **not** transfer (FH-2 needs CDSCO NSQ PDF parsing, not PHC stock data). Do not pick FH-2 just because it is health.
- **GW-4 Bharat Trust Log:** Merkle-tree / Certificate Transparency / Ed25519 cryptography — no demonstrated crypto work; correctness bar is high and a subtle bug breaks the whole demo.
- **FZ-3 Project Blackout:** pure data-science (k-anonymity/l-diversity, differential privacy) with no app/agent angle — it plays away from his full-stack strength.
- **SC-3 Leak Detection:** water-network simulation domain is new; the demo needs a believable simulated network and a defensible baseline comparison.
- **FZ-2 MuleTrace:** graph-based fraud-ring analysis with no prior graph work in his portfolio; the organiser-provided synthetic graph mitigates this, but it is still a new domain.

## 6. Recommendation

**Pick FH-4.** It is the only PS where Abhi's stack, his 24-hour build speed, and a genuine personal story all point the same way, and it is sponsored. **GW-2 is the safe second choice** if the team prefers the lowest-risk build with a deterministic demo. **RP-1 is the ambitious third choice** if the team wants to lean on the clude agent-gateway experience.

Whatever is picked, the AushadhiSetu deck must be rebuilt from scratch on the new PS — only the 8-slide template shell survives. Do not submit the AushadhiSetu deck under any PS code; FH-2 is not a fit for it, and "Own Problem — Health" is not a valid PS code.
