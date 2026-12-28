# Project Plan: AI Skin Lesion Classifier — De Novo Regulatory Package (Portfolio Piece)

## Goal
Build a complete regulatory submission package for an **AI-based skin lesion classifier (mobile SaMD)** that demonstrates the **De Novo pathway** — a rare, high-value skill. Signals four scarce competencies at once: **SaMD classification, De Novo submission, AI/ML clinical validation, and EU MDR clinical evidence strategy**. Low-code (documents + structured analysis), maximum career signal.

## Target Role
Regulatory Affairs (SaMD / global), Clinical Affairs, or QARA. Salary band: $130k–$220k+ US, or equivalent senior RA manager at MNC medtech. De Novo experience specifically commands a premium over 510(k)-only RAs.

---

## 1. The Device

**"DermAI SkinCheck"** — a mobile app that uses a smartphone camera + AI to classify skin lesions as "suspicious (refer to dermatologist)" vs. "low concern," for adults 18+.

**Why this device:**
- It's a **novel device** with no predicate → De Novo pathway (the skill that's hardest to find).
- Touches every hot area: SaMD, AI/ML, clinical validation, equity (skin tone bias), cybersecurity, human factors.
- FDA has published specific guidance (AI/ML SaMD Action Plan, PCCP, clinical decision support) — you cite real, current documents.
- High growth market: dermatology AI is one of the most active FDA submission areas.

**Key clinical claim:** Sensitivity ≥ 90% for melanoma detection vs. dermatologist reference standard, across Fitzpatrick skin types I–VI.

**Important caveat:** Frame clearly as a **portfolio case study / educational exercise**, not a real submission. Use public predicates only.

---

## 2. Pathway Decision (US)

| Pathway | When to use | This project |
|---|---|---|
| **De Novo** | Novel device, no predicate, low-to-moderate risk | **Primary** — this is the point |
| 510(k) | If predicates exist (subsequent to an earlier De Novo) | **Secondary** — include a short section noting how you'd pivot if a predicate existed |
| PMA | High risk | Not applicable |

**Why De Novo matters for your career:** Most RA professionals have 510(k) experience. De Novo requires you to **establish the special controls yourself** — a fundamentally different, harder skill. Companies pay a premium for it.

---

## 3. Deliverables (10 documents)

| # | Deliverable | Standard / Guidance | Pages |
|---|---|---|---|
| 1 | **Intended Use & Indications for Use** (US + EU versions) | FDA 21 CFR 801, MDR Annex I | 2 |
| 2 | **SaMD Classification Determination** | IMDRF SaMD framework, FDA Digital Health, MDR Rule 11 | 3–4 |
| 3 | **De Novo Submission Strategy & Special Controls Proposal** | FDA De Novo guidance | 4–6 |
| 4 | **Risk Management File (ISO 14971)** | ISO 14971:2019 | 10–14 |
| 5 | **IEC 62304 Software Lifecycle Plan** | IEC 62304 | 4–6 |
| 6 | **Cybersecurity Threat Model & SBOM** | FDA Cybersecurity (2023), IEC 81001-5-1 | 4–6 |
| 7 | **Human Factors / Usability Engineering File** | IEC 62366-1 | 4–6 |
| 8 | **Clinical Evaluation Plan + CER (EU MDR)** | MDR Annex XIV, MEDDEV 2.7/1 rev 4 | 10–14 |
| 9 | **Post-Market Surveillance Plan + PMCF Plan** | MDR Art. 83–86 | 4–6 |
| 10 | **Regulatory Strategy Memo (US De Novo + EU MDR + UK)** | — | 3–4 |

**Total: ~50–65 pages.** A real, reviewable portfolio artifact.

---

## 4. Week-by-Week Plan

### Week 1 — Device & Classification Foundation
- Finalize device concept, intended use, user population, clinical environment, contraindications.
- Write Intended Use & Indications for Use (US and EU versions differ — practice both).
- Complete SaMD classification: IMDRF risk categorization (I–IV) + MDR Rule 11 classification (likely Class IIa or IIb).
- De Novo strategy: identify the **special controls** you'd propose (performance testing, clinical validation, labeling, post-market surveillance).
- **Deliverable:** Docs 1, 2, 3.

### Week 2 — Risk & Software Lifecycle
- ISO 14971 hazard analysis: hazard → hazardous situation → harm, with severity/probability scoring.
- Key hazards for this device: false negative (missed melanoma), false positive (unnecessary biopsy), misinterpretation of result, image quality issues, skin tone bias.
- Risk control measures + residual risk + benefit-risk analysis.
- IEC 62304 software safety classification (likely Class C — potential for serious harm) + development plan outline.
- **Deliverable:** Docs 4, 5.

### Week 3 — Cybersecurity & Human Factors
- Threat model (STRIDE): patient data, model weights, image transmission, API security.
- SBOM via syft on a sample Python app.
- Usability: use scenarios, task analysis, use errors (misinterpretation of "low concern"), summative usability test protocol with acceptance criteria across age/skin tone groups.
- **Deliverable:** Docs 6, 7.

### Week 4 — Clinical Evidence & PMS
- Clinical Evaluation Plan: equivalence justification is HARDER for a novel device — focus on **clinical performance study** design (sensitivity/specificity vs. dermatologist, across Fitzpatrick types I–VI).
- Literature search strategy (PICO) + appraisal of existing dermatology AI literature.
- PMS plan: complaint handling, trend reporting, vigilance (MDR Art. 87), PMCF plan with endpoints (real-world performance monitoring by skin type).
- Regulatory strategy memo: US De Novo → then 510(k) pathway for follow-ons; EU MDR Notified Body route; UK MHRA.
- **Deliverable:** Docs 8, 9, 10.

### Week 5 — Polish & Package
- Consistency pass: cross-reference all docs.
- Build 1-page executive summary + table of contents.
- 5-slide presentation: "De Novo strategy for DermAI SkinCheck."
- Publish to LinkedIn / portfolio site with case-study writeup.

---

## 5. Standards & Guidance to Cite (Real, Current)

- **FDA:** De Novo Classification Request guidance; "Software as a Medical Device (SaMD): Clinical Evaluation" (IMDRF); "Cybersecurity in Medical Devices" (2023 final); "Predetermined Change Control Plans for ML-Enabled Devices" (2024); "Clinical Decision Support Software" (2022); "Human Factors and Usability Engineering" (IEC 62366-1 recognition).
- **EU:** MDR 2017/745 (Annex I, XIV), MDCG 2019-11 (qualification & classification of software), MDCG 2020-1 (clinical evaluation), MDCG 2022-21 (PMS), MDCG 2019-16 (cybersecurity).
- **ISO/IEC:** 14971:2019, 13485:2016, IEC 62304:2006+A1, IEC 62366-1:2015, IEC 81001-5-1:2021, ISO/IEC 23053 (AI framework).

---

## 6. Special Considerations for This Device (High-Value Talking Points)

These are the topics that separate a junior RA from a senior RA in interviews:

- **Skin tone bias / equity:** Clinical validation must demonstrate performance across Fitzpatrick types I–VI. FDA and EU MDR increasingly scrutinize this. Include a subgroup analysis plan.
- **AI/ML lifecycle:** PCCP (Predetermined Change Control Plan) for model updates — how do you update the model post-market without a new submission?
- **Clinical decision support:** Is this CDS (exempt) or a device? The "4 criteria" test under 21st Century Cures Act — critical classification question.
- **Intended user:** Is the user a layperson (higher risk, more usability burden) or a clinician? This changes classification and evidence requirements.
- **False negative harm:** A missed melanoma is a death. This drives the risk classification and the clinical performance thresholds.
- **Image quality dependence:** Lighting, focus, skin tone — all affect performance. Include an image quality assessment module in the design.

---

## 7. How to Use This in Interviews / Job Search

- **Resume line:** "Authored end-to-end De Novo regulatory package for AI-based dermatology SaMD: ISO 14971, IEC 62304/62366/81001-5-1, EU MDR CER, PMS/PMCF, PCCP strategy."
- **Interview talking points:** special controls proposal, clinical validation across Fitzpatrick types, PCCP for model updates, CDS exemption analysis, false-negative risk justification.
- **LinkedIn post:** "I built a full De Novo package for an AI skin cancer detection app — here's what I learned about classifying AI as a medical device." (High engagement in medtech community.)
- **Target companies:** Dermatology AI (DermaSensor, Skin Analytics, FotoFinder), big medtech (Philips, GE, Siemens), digital health (Babylon, Kry, Ada), plus FDA consulting firms (Emergo, RQM+, MCRA) — consulting is a great entry into RA.

---

## 8. Tools Needed (All Free/Low-Cost)

- **Documents:** Word + FDA eSTAR format (free).
- **Risk management:** Excel (FMEA-style hazard table).
- **SBOM:** syft (free, open source) on a sample Python app.
- **Literature search:** PubMed (free), Google Scholar.
- **FDA database:** FDA De Novo database + 510(k) database + AccessGUDID (free).
- **Diagramming:** draw.io / Miro (free).
- **Clinical study design:** free tools like OpenEpi for sample size calculation.

---

## 9. What NOT to Do

- Don't write actual software — the device is the *subject* of the regulatory package, not the deliverable.
- Don't claim FDA approval or real submission — clearly label as "portfolio case study / educational exercise."
- Don't copy a real company's confidential submission — use public information only.
- Don't skip the equity/skin-tone analysis — it's the #1 thing interviewers will ask about for this device.

---

## 10. Success Metrics

- 50–65 page portfolio document, published as PDF + LinkedIn case study.
- Can speak to every section in a 45-minute regulatory interview.
- Demonstrates: SaMD classification, De Novo submission + special controls, ISO 14971, IEC 62304/62366/81001-5-1, AI/ML clinical validation across skin types, EU MDR CER, PMS/PMCF, PCCP — the full RA stack for AI SaMD.
