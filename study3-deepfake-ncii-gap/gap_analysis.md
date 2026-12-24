# Systematic Research-Gap Analysis — Study 3 (Option 1)

**Target Paper:** *Synthetic Shame and Silent Victims: An Experimental and Survey Study of Deepfake Sextortion, Non-Consensual Intimate Imagery (NCII), and Police-Reporting Barriers in Bangladesh*  
**Date Completed:** `2026-12-25`  
**Databases:** OpenAlex API (`title_and_abstract.search`, 3 queries) + Crossref API (3 queries) + Paper 1 Scoping Review reconciliation (`charting_tierA_rows.jsonl` & `screening_records.csv`)  
**Archived Database:** `database/study3_gap_database.sqlite` · `database/corpus_master.csv` · `database/corpus_included.csv` · `database/scopus_journal_registry.csv` · `database/prisma_gap_log.json` · `database/gap_stats.json`  
**Framework:** PRISMA-ScR (Tricco et al., 2018) + **Müller-Bloch & Kranz (2015)** 7-type research-gap taxonomy.

---

## 1. PRISMA-ScR Identification, Deduplication & Screening Flow

| Stage | Count | Breakdown |
| :--- | :---: | :--- |
| **Identified (total)** | **1,774** | OpenAlex: `1,300` (`OA_Q1`: 500/825, `OA_Q2`: 500/975, `OA_Q3`: 300/4,180) · Crossref: `400` (`CR_Q1`: 200, `CR_Q2`: 100, `CR_Q3`: 100) · Paper 1 reconciled: `74` |
| **Duplicates removed** | **182** | Normalized DOI + normalized title/year matching |
| **Unique records screened** | **1,592** | Automated PCC + refined CV-detection filter |
| **Excluded** | **521** | Pure CV/detection only: `210` · Off-topic (no core construct): `129` · No social/legal/criminological lens: `106` · Missing title: `50` · Political deepfake only: `18` · Non-research doc types (`dataset`/`erratum`/`editorial`): `8` |
| **Included (total)** | **1,071** | Across **`595` unique journals/venues/repositories** |
| — **Tier A: Bangladesh** | **37** | Manually audited record-by-record (see §4) |
| — **Tier B: Other South Asia** | **385** | India, Pakistan, Sri Lanka, Nepal, Maldives, Bhutan, Afghanistan |
| — **Tier C: Global Benchmark** | **649** | Non-South-Asian criminological, legal, psychological & HCI literature |

*Note on API pagination:* OpenAlex returned `HTTP 401` on cursor pagination beyond page 1 without an API key; page-based retrieval sorted by `cited_by_count:desc` was used (top 500 for Q1/Q2, top 300 for Q3). All raw JSON responses are preserved immutably in `database/raw_openalex.json` and `database/raw_crossref.json`.

---

## 2. Three-Tier Quantitative Comparison Matrix (`n = 1,071` Included)

| Indicator | **Tier A: Bangladesh** (`n = 37`) | **Tier B: Other South Asia** (`n = 385`) | **Tier C: Global** (`n = 649`) |
| :--- | :---: | :---: | :---: |
| **Mean / Median citations** | `1.86` / `0` | `3.91` / `0` | **`23.69` / `2`** |
| **Legal-doctrinal design** | `5` (`13.5%`) | **`177` (`46.0%`)** | `125` (`19.3%`) |
| **Qualitative design** | **`16` (`43.2%`)** | `33` (`8.6%`) | `67` (`10.3%`) |
| **Quantitative survey** | `3` (`8.1%`) | `24` (`6.2%`) | `56` (`8.6%`) |
| **Mixed methods** | `3` (`8.1%`) | `8` (`2.1%`) | `20` (`3.1%`) |
| **Experiment / vignette** *(auto-flagged)* | `2`* (`0` on NCII/reporting!) | `5` (`1.3%`) | **`31` (`4.8%`)** |
| **Review / meta-analysis** | `1` (`2.7%`) | `6` (`1.6%`) | `31` (`4.8%`) |
| **Mentions reporting / police** | **`3` (`8.1%`)** | `23` (`6.0%`) | `24` (`3.7%`) |
| **Procedural justice / legitimacy** | **`1` (`2.7%`)** *(qualitative)* | `5` (`1.3%`) | `19` (`2.9%`) |
| **Criminological / social theory named** | **`3` (`8.1%`)** | `15` (`3.9%`) | `48` (`7.4%`) |
| **Offender / perpetration side** | **`3` (`8.1%`)** | `18` (`4.7%`) | **`107` (`16.5%`)** |
| **Psychological harm / trauma / shame** | `5` (`13.5%`) | `43` (`11.2%`) | `101` (`15.6%`) |
| **Core construct: `deepfake_ncii_or_sextortion`** | **`2` (`5.4%`)** *(1 SSRN + 1 queer TFGBV)* | `48` (`12.5%`) | **`193` (`29.7%`)** |

*\*Manual audit of the 2 auto-flagged Bangladesh `experiment_vignette` records confirmed **BOTH are false positives** relative to deepfake NCII/sextortion/reporting: `[12]` concerns political misinformation (`Asian Journal of Qualitative Research`, 2026) and `[21]` is a macroeconomic AI report (`Zenodo`, 2026). Similarly, `[31]` (`Frontiers in Water`, 2023, 21 cites) studies offline **WASH-sector sextortion**, not digital/deepfake sextortion.*

---

## 3. Scopus / SCImago Indexing Verification Breakdown

Per our strict **No-Fabrication Policy**, every unique journal (`n = 595`) in `database/scopus_journal_registry.csv` is tagged strictly by evidenced status (no Elsevier API key was used):

| Scopus Verification Status | Tier A (`BD`, `n=37`) | Tier B (`SA`, `n=385`) | Tier C (`Global`, `n=649`) | Total (`n=1,071`) |
| :--- | :---: | :---: | :---: | :---: |
| **`scopus_verified_registry`** *(verified via SCImago/Scopus web check `2026-12-25`)* | **`6` (`16.2%`)** | `1` (`0.3%`) | `46` (`7.1%`) | **`53` (`4.9%`)** |
| **`likely_scopus_major_publisher_unverified`** *(Elsevier/Springer/T&F/SAGE/OUP/ACM/IEEE/Frontiers — check Scopus Source List)* | `4` (`10.8%`) | `36` (`9.4%`) | `190` (`29.3%`) | **`230` (`21.5%`)** |
| **`preprint_repository_not_scopus`** *(Zenodo/SSRN/arXiv/Research Square/SocArXiv)* | `10` (`27.0%`) | `109` (`28.3%`) | `106` (`16.3%`) | **`225` (`21.0%`)** |
| **`unverified_check_scopus`** *(local/regional/conference/unverified venue)* | `17` (`45.9%`) | `239` (`62.1%`) | `307` (`47.3%`) | **`563` (`52.6%`)** |

**Key Bibliometric Insight:** Almost **half (`45.9%`)** of Bangladesh records sit in unverified/local venues and another **`27.0%`** are preprints only — only **`6` Tier A records** (`16.2%`) were confirmed in SCImago/Scopus-verified Q1/Q2 journals, highlighting a severe **evidence-quality gap** alongside the substantive gap!

---

## 4. Manual Audit of Key Tier A (Bangladesh) Records

| # | Year (Cites) | Title | Venue | Scopus Status | Design | Why Gap Persists |
| :-: | :---: | :--- | :--- | :--- | :--- | :--- |
| `[17]` | 2026 (0) | *Between silence and the state: Victim-survivors’ justice journeys in cases of image-based abuse and sextortion in Bangladesh* | *International Review of Victimology* (`10.1177/02697580261481849`) | **Verified Q1** | Qualitative | **Closest prior study.** Qualitative justice journeys; NOT deepfake-specific, NOT quantitative prevalence, NOT causal reporting experiment |
| `[22]` | 2025 (10) | *Online child sexual abuse: a convergent parallel mixed-method exploration among Bangladeshi youth* | *BMJ Open* (`10.1136/bmjopen-2024-091042`) | **Verified Q1** | Mixed methods | School youth only; general online CSA, not adult/university deepfake NCII or procedural-justice vignette |
| `[23]` | 2025 (4) | *Queering Beijing+30 in the digital age: TFGBV against Queer communities in South Asia* | *Gender & Development* (`10.1080/13552074.2025.2580700`) | **Verified Q2** | Qualitative | Regional advocacy/qualitative; no experimental reporting test |
| `[32]` | 2023 (7) | *Factors contributing to online child sexual abuse in Bangladesh: A qualitative inquiry* | *F1000Research* (`10.12688/f1000research.141568.3`) | **Verified Q1/Q2** | Qualitative | Qualitative child-focused inquiry |
| `[1]` | 2026 (5) | *Perception of Deepfakes among Bangladeshi Women* | *ACM CHI EA* (`10.1145/3772363.3798586`) | Major pub. (check Scopus) | Qualitative | Qualitative perception study; not victimisation/reporting experiment |
| `[3]` | 2026 (1) | *TFGBV in Bangladesh: A Scoping Review Through a Masculinities Lens* | OSF (`10.17605/osf.io/fj9q2`) | Preprint (not Scopus) | Scoping review | Secondary review; notes VAW Survey 2024 (`>8%` TF-GBV estimate) |
| `[4]` | 2026 (1) | *Deepfakes in the Global South: Stakeholder Perceptions, Harms, and Governance Challenges in SL, IN, BD* | *J. Online Trust & Safety* (`10.54501/jots.v3i3.319`) | Unverified (check Scopus) | Qualitative/Policy | Multi-country stakeholder commentary |
| `[26]` | 2025 (1) | *Nature and Extent of Image Based Sexual Abuse Against Women: Bangladesh Perspective* | SSRN (`10.2139/ssrn.5008195`) | Preprint (not Scopus) | Commentary | Preprint; non-experimental |
| `[34]` | 2023 (1) | *Addressing Deepfake through the Existing Legal Strategies in Bangladesh* | SSRN (`10.2139/ssrn.4618484`) | Preprint (not Scopus) | Legal/Qual | Doctrinal/legal assessment only |
| `[15]` | 2026 (0) | *Deepfake Awareness and Judgements about Digital Evidence in Bangladesh* (`n=385`) | *Perception Motivation & Attitude Studies* | Unverified (KMF) | Survey | Digital evidence awareness, NOT sextortion/NCII/reporting |
| `[31]` | 2023 (21) | *Role of sextortion in the WASH sector in Bangladesh* | *Frontiers in Water* (`10.3389/frwa.2023.1048594`) | **Verified Q1** | Mixed methods | **Excluded from digital gap** (offline water/sanitation sextortion) |

*(Full 37-record list and all 1,071 included records with DOIs, abstracts, and coding flags are stored in `database/study3_gap_database.sqlite` and `database/corpus_included.csv`.)*

---

## 5. Structured 7-Type Research-Gap Matrix (Müller-Bloch & Kranz, 2015)

| Gap Type | Verified Empirical Evidence from Database | Strength of Gap | How Study 3 (Option 1) Closes It |
| :--- | :--- | :---: | :--- |
| **1. Evidence Gap** *(contradictory or weak quality)* | Only **`6/37` (`16.2%`)** BD records sit in Scopus-verified Q1/Q2 journals (`27.0%` preprints, `45.9%` unverified local venues); `0` replicated quantitative NCII prevalence estimates comparable to Global-North benchmarks | **HIGH** | Pre-registered OSF design, validated multi-item scales, transparent sample weighting, target Scopus Q1/Q2 journal |
| **2. Knowledge Gap** *(missing core construct)* | Only **`2/37` (`5.4%`)** BD records address **`deepfake_ncii_or_sextortion`** directly (1 SSRN preprint + 1 queer TFGBV essay), vs **`193/649` (`29.7%`)** globally — **5.5× under-studied** | **VERY HIGH** | Directly measures **AI-altered / deepfake NCII & sextortion** separately from non-synthetic IBSA |
| **3. Methodological Gap** *(absent causal design)* | After manual audit, **`0/37` (`0.0%`)** BD records run a **randomised vignette experiment** on deepfake NCII, sextortion, or police reporting (vs **`31/649` = `4.8%`** globally, e.g., top-cited experimental deepfake papers reaching `238–426` cites) | **CRITICAL (#1)** | Embeds a **randomised factorial vignette experiment** (`2×2×2`: **Synthetic/Deepfake vs. Real image** × **Respectful vs. Dismissive police procedural justice** × **Victim gender or relationship cue**) |
| **4. Empirical Gap** *(untested relationships)* | Only **`3/37`** BD records discuss reporting/police, and only **`1/37`** (*Int. Rev. Victimology*, 2026 — **qualitative**) explicitly examines procedural justice / justice journeys; **zero** quantitatively test causal effects of **secondary victimisation / dismissive policing** on reporting intention | **VERY HIGH** | Quantitatively tests causal effect of procedural-justice cues & synthetic-vs-real authenticity on willingness to report, disclose, and seek help |
| **5. Theoretical Gap** *(atheoretical description)* | Only **`3/37` (`8.1%`)** BD records name any theory (vs `15/385` in South Asia and `48/649` globally); none jointly test **Procedural Justice Theory** + **Lifestyle-Routine Activities Theory (LRAT)** / **Protection Motivation Theory (PMT)** on Bangladeshi deepfake NCII data | **HIGH** | Explicitly tests **Procedural Justice Theory** (reporting/legitimacy) + **LRAT / PMT** (exposure & protective behaviour) with SEM / logistic models |
| **6. Practical-Knowledge Gap** *(actionable policy/platform)* | Only `9/37` BD records touch platform governance; none quantify how **victim-blaming expectations**, **evidence-admissibility fears**, or **slow takedowns** differentially suppress reporting under Bangladesh's **Cyber Security Ordinance 2025 / CSA 2026** | **HIGH** | Produces ranked, policy-actionable levers for Bangladesh Police (PCSW / Cyber Police Centre), universities, and platform takedown design |
| **7. Population Gap** *(under-sampled groups)* | Recent Q1 BD studies focus on **school-going youth** (*BMJ Open* 2025) or small **qualitative survivor** samples (*IRV* 2026); **university young adults** (highest social-media exposure & NCII risk) across gender + rural/urban divisions lack a large, powered quantitative/experimental benchmark | **MEDIUM–HIGH** | Stratified powered sample (`n ≈ 800–1,200` adults/university students across divisions and genders, with strict ethical safeguards & support-service debrief) |

---

## 6. Direct Bridge to Study 3 (Option 1) Research Design

**Positioning against the closest prior paper (`[17]`, *Int. Rev. Victimology*, 2026):**
- `[17]` provides rich *qualitative* evidence on why victim-survivors of IBSA/sextortion struggle with Bangladesh's justice system ("between silence and the state").
- **Our Study 3** explicitly cites and builds *beyond* `[17]` by providing the **first pre-registered, large-sample quantitative & experimental causal test** specifically isolating **(a) deepfake/synthetic vs. real intimate-image abuse**, **(b) procedural justice vs. dismissive police responses**, and **(c) victim gender / social stigma** in predicting **reporting, bystander intervention, and help-seeking intentions** in Bangladesh.

**Next Concrete Steps for Study 3:**
1. Pre-register protocol, hypotheses, vignette text, and power analysis (`n ≈ 800–1,200` via G*Power / simulation) on **OSF**.
2. Submit **IRB / University Ethics application** (mandatory for sensitive TF-GBV/NCII survey + vignette; non-graphic, text-only hypothetical vignettes with distress protocol & Bangladesh helpline links: `999`, `109`, `PCSW`).
3. Validate Bangla & English survey/vignette items via pilot (`n ≈ 50–100`).
4. Target Q1/Q2 zero-APC hybrid venues first (*International Journal of Law, Crime and Justice* [Q2 Elsevier hybrid], *Deviant Behavior* [Q1], *Victims & Offenders* [Q1], *International Review of Victimology* [Q1 SAGE hybrid]).

---

## Declaration of generative AI and AI-assisted technologies in the writing process

During the preparation of this systematic research-gap analysis and supporting database pipeline, the author used Google Gemini in order to formulate reproducible API search scripts, perform initial deterministic keyword-assisted screening/coding, inspect outputs, and structure this report. After using this tool, the author reviewed and edited all outputs (including manually auditing all 37 Tier A Bangladesh records and verifying journal Scopus/SCImago statuses without fabrication) and takes full responsibility for the content.
