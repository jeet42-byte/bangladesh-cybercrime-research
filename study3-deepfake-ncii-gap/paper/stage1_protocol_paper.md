# Synthetic Shame and Silent Victims: A Systematic Research-Gap Audit and Pre-Registered Experimental Protocol on Deepfake Sextortion, Non-Consensual Intimate Imagery (NCII), and Police-Reporting Barriers in Bangladesh

**Article Type:** Stage-1 Registered Study Protocol & Systematic Research-Gap Audit *(Pre-Data — zero human-participant data collected or reported)*  
**Version:** `1.0` (`25 December 2026`)  
**Target Stage-2 Venues:** *International Journal of Law, Crime and Justice* (Q2, Elsevier hybrid \$0 route) · *Victims & Offenders* (Q1) · *Deviant Behavior* (Q1) · *International Review of Victimology* (Q1, SAGE hybrid \$0 route)  
**Repository & Database:** `https://github.com/jeet42-byte/bangladesh-cybercrime-research/tree/main/study3-deepfake-ncii-gap`

**Author:** Ahnaf Akif^a,b,\*^  
^a^ University of Dhaka, Dhaka, Bangladesh  
^b^ United International University (UIU), Dhaka, Bangladesh  
^\*^ Corresponding author. E-mail: `aakif2530023@mscse.uiu.ac.bd` | ORCID: `https://orcid.org/0009-0007-9367-8214`

---

## Highlights
- Systematic gap audit maps 1,071 records across 595 venues on deepfake NCII.
- Zero of 37 Bangladesh studies run vignette experiments on NCII reporting.
- Only 6 of 37 Bangladesh records sit in verified Scopus Q1/Q2 journals.
- Pre-registered 2×2×2 experiment tests deepfake, police cue, and gender.
- Power analysis sets N = 960 valid bilingual adult responses across Bangladesh.

---

## Abstract

**Background:** Artificial-intelligence-generated deepfake intimate imagery and sextortion increasingly amplify technology-facilitated gender-based violence (TF-GBV), yet causal evidence on police-reporting barriers from South Asia remains scarce.  
**Objectives:** First, to map the global, South Asian, and Bangladeshi scholarly landscape on deepfake non-consensual intimate imagery (NCII), sextortion, and reporting barriers using a reproducible, Scopus-verified systematic research-gap audit. Second, to specify a fully powered, ethically safeguarded, bilingual (`Bangla`/`English`) experimental protocol closing the top identified methodological and empirical gaps.  
**Methods (Stage-1 Completed Gap Audit):** Following PRISMA-ScR and the Müller-Bloch and Kranz (2015) seven-type gap taxonomy, we queried OpenAlex (`title_and_abstract.search`, 3 queries), Crossref (3 queries), and our prior Bangladesh scoping review (`2018–2026`). Records were deduplicated, screened against Population–Concept–Context (PCC) criteria with a refined computer-vision exclusion filter, and mapped against a transparent per-venue Scopus/SCImago verification registry (`database/scopus_journal_registry.csv`). All Bangladeshi (`Tier A`) records were manually audited.  
**Gap-Audit Results:** From `1,774` identified records (`1,300` OpenAlex, `400` Crossref, `74` reconciled), `182` duplicates were removed, `1,592` unique records were screened, `521` were excluded (`210` pure CV/detection only), and **`1,071` records across `595` unique venues** were included (**Tier A Bangladesh:** `n = 37`; **Tier B Other South Asia:** `n = 385`; **Tier C Global:** `n = 649`). Manual audit confirmed **`0/37` (`0.0%`)** Bangladeshi studies ran a randomised vignette experiment on deepfake NCII, sextortion, or police reporting (vs. `31/649` = `4.8%` globally). Only `2/37` (`5.4%`) centred `deepfake_ncii_or_sextortion` (vs. `193/649` = `29.7%` globally), and only `6/37` (`16.2%`) appeared in SCImago/Scopus-verified Q1/Q2 journals (`27.0%` preprints; `45.9%` unverified local/regional venues).  
**Proposed Stage-2 Experimental Protocol:** We specify an anonymous, minimal-risk, bilingual `2×2×2` between-subjects text-only factorial vignette experiment (`image authenticity: AI deepfake vs. real` × `police procedural justice: respectful vs. dismissive` × `victim gender: female vs. male`) embedded in a survey of Bangladeshi adults (`18+`). A priori power analysis (`scipy.stats`) establishes **`N = 960` valid post-exclusion responses** (`120`/cell; recruit `≈ 1,136` with a `15%` buffer), delivering `≥ 90%` power for main effects `d ≥ 0.209`, `80%` power for `d ≥ 0.181` (`d ≥ 0.207` Holm-adjusted `α/3`), `80%` power for two-way interactions `Δd ≥ 0.362`, and `80%` power for logistic `OR ≥ 1.57`.  
**Ethics & Status:** Zero human-participant data have been collected. Data collection is technically gated (`RESEARCH_ACTIVE = false`) pending formal written institutional ethics approval, native Bangla back-translation verification, pilot testing (`n ≈ 20–30`), and public OSF pre-registration freeze.

**Keywords:** deepfake; non-consensual intimate imagery; sextortion; procedural justice; police reporting; PRISMA-ScR; vignette experiment; Bangladesh; registered protocol

---

## 1. Introduction

Technology-facilitated gender-based violence (TF-GBV), encompassing non-consensual intimate imagery (NCII), sextortion, and AI-synthesised sexual deepfakes, imposes severe psychological, reputational, and legal harms globally (Powell et al., 2018; Henry et al., 2020; Flynn et al., 2021; Ray & Henry, 2024). Because consumer-grade generative media tools lower barriers to fabricating realistic sexual imagery while human visual detection accuracy remains unreliable (Bray et al., 2023), perpetrators can coerce victims without possessing authentic private photographs. In culturally conservative and low- and middle-income contexts, honour-linked shame, victim-blaming expectations, and institutional distrust further suppress formal reporting (Aborisade, 2021; Sheikh & Rogers, 2023).

Global scholarship on deepfake abuse and NCII governance has expanded sharply (Birrer & Just, 2024; Henry & Beard, 2024; Fido et al., 2021; Karasavva & Forth, 2021). In Bangladesh, important recent contributions examine online child sexual abuse (Islam et al., 2023; Salwa et al., 2025), queer TF-GBV in South Asia (Tiwari et al., 2025), stakeholder perceptions of deepfake harms (Sultana et al., 2026; Gamage et al., 2026), digital privacy practices (Eshita et al., 2026), and—most closely—qualitative justice journeys of image-based abuse and sextortion survivors (Ferdous, 2026). However, prior Bangladeshi studies leave a critical causal gap unaddressed: **no published experiment has isolated how image authenticity (AI deepfake vs. real), police procedural justice cues (respectful vs. dismissive), and victim gender jointly affect reporting intentions and victim blame.**

This Stage-1 document makes two verifiable contributions prior to human data collection: (1) a **reproducible, database-backed systematic research-gap audit** (`1,071` included records across `595` venues, archived in SQLite and CSV on GitHub) with strict, non-fabricated Scopus/SCImago verification; and (2) a **complete, pre-registered, ethically safeguarded Stage-2 experimental protocol** ready for institutional ethics review, OSF registration, and bilingual deployment.

---

## 2. Systematic Research-Gap Audit Methodology

### 2.1 Framework and PCC Eligibility Criteria
The audit followed **PRISMA-ScR** (Tricco et al., 2018) for transparent multi-database identification, deduplication, and screening, paired with the **Müller-Bloch and Kranz (2015)** seven-type research-gap taxonomy (*Evidence, Knowledge, Practical-Knowledge, Methodological, Empirical, Theoretical, Population*). Publication window was fixed to **`2018-01-01` – `2026-12-25`**, reflecting mainstream deepfake emergence after late 2017.

- **Population (P):** Human victims, bystanders, students/adults, women, youth, justice actors, offenders, or policy texts; pure computer-vision benchmarks lacking any social, legal, criminological, psychological, or reporting lens were excluded.
- **Concept (C):** Deepfake pornography/NCII, AI-altered intimate imagery, sextortion, IBSA, TF-GBV involving synthetic media, and police-reporting or procedural-justice responses.
- **Context (C):** Stratified into **Tier A** (`Bangladesh`), **Tier B** (`Other South Asia`: India, Pakistan, Sri Lanka, Nepal, Bhutan, Maldives, Afghanistan), and **Tier C** (`Global Benchmark`).

### 2.2 Multi-Database Search Strategy
All API calls ran on `25 December 2026`, with immutable JSON snapshots preserved in `database/raw_openalex.json` and `database/raw_crossref.json`:
1. **OpenAlex API** (`title_and_abstract.search`, polite pool, page-based retrieval sorted by `cited_by_count:desc`, because cursor pagination returned `HTTP 401` without an API key): `OA_Q1` core deepfake NCII/sextortion (`500/825`), `OA_Q2` South Asia IBSA/deepfake/sextortion (`500/975`), and `OA_Q3` reporting/procedural-justice/experimental benchmark (`300/4,180`).
2. **Crossref API** (`from-pub-date:2018-01-01`, `until-pub-date:2026-12-25`): `CR_Q1` (`200`), `CR_Q2` (`100`), `CR_Q3` (`100`).
3. **Prior Scoping Review Reconciliation:** `74` matched records from our earlier Bangladesh cybercrime scoping review (`charting_tierA_rows.jsonl` and `screening_records.csv`) to prevent missed local publications.

### 2.3 Strict Scopus Verification Rule (No-Fabrication Policy)
Because direct Scopus API access requires an institutional Elsevier subscription key, every unique included venue (`n = 595`) in `database/scopus_journal_registry.csv` is assigned strictly evidenced status: **`scopus_verified_registry`** (verified against SCImago/Scopus registry metadata checked `25 December 2026`), **`likely_scopus_major_publisher_unverified`** (major publisher requiring manual Scopus Source List confirmation), **`preprint_repository_not_scopus`** (Zenodo, SSRN, OSF, Research Square, Authorea, ResearchGate), or **`unverified_check_scopus`** (local/regional/conference/unverified venue). No venue is labelled Q1–Q4 without logged registry verification.

---

## 3. Systematic Gap-Audit Results

### 3.1 PRISMA-ScR Flow and Temporal Growth
From **`1,774` identified records** (`1,300` OpenAlex, `400` Crossref, `74` reconciled), **`182` duplicates** were removed via normalised DOI and title matching. Among **`1,592` unique records screened**, **`521` were excluded**: `210` technical CV/detection only, `129` off-topic, `106` lacking a social/legal/criminological lens, `50` missing title, `18` political deepfake only, and `8` non-research document types (`6` datasets, `1` erratum, `1` editorial). The final corpus comprises **`1,071` included records** across **`595` unique venues**: **Tier A Bangladesh (`n = 37`)**, **Tier B Other South Asia (`n = 385`)**, and **Tier C Global (`n = 649`)**.

`[FIGURE_1_PRISMA]`

`[FIGURE_2_GROWTH]`

### 3.2 Three-Tier Quantitative Comparison and Scopus Verification
Table 1 summarises substantive, methodological, and citation disparities across tiers. Table 2 details the Scopus/SCImago verification distribution across all `1,071` included records.

#### Table 1. Three-Tier Quantitative Comparison Matrix (`n = 1,071` Included Records)
| Indicator | Tier A: Bangladesh (`n = 37`) | Tier B: Other South Asia (`n = 385`) | Tier C: Global (`n = 649`) |
| :--- | :---: | :---: | :---: |
| Mean / Median citations | `1.86` / `0` | `3.91` / `0` | **`23.69` / `2`** |
| Legal-doctrinal design | `5` (`13.5%`) | **`177` (`46.0%`)** | `125` (`19.3%`) |
| Qualitative design | **`16` (`43.2%`)** | `33` (`8.6%`) | `67` (`10.3%`) |
| Quantitative survey | `3` (`8.1%`) | `24` (`6.2%`) | `56` (`8.6%`) |
| Mixed methods | `3` (`8.1%`) | `8` (`2.1%`) | `20` (`3.1%`) |
| Experiment / vignette *(audited)* | **`0` (`0.0%`)**\*\* | `5` (`1.3%`) | **`31` (`4.8%`)** |
| Review / meta-analysis | `1` (`2.7%`) | `6` (`1.6%`) | `31` (`4.8%`) |
| Mentions reporting / police *(auto)* | `3` (`8.1%`) | `23` (`6.0%`) | `24` (`3.7%`) |
| Procedural justice / legitimacy | `1` (`2.7%`, qual.) | `5` (`1.3%`) | `19` (`2.9%`) |
| Named criminological / social theory | `3` (`8.1%`) | `15` (`3.9%`) | `48` (`7.4%`) |
| Offender / perpetration focus | `3` (`8.1%`) | `18` (`4.7%`) | **`107` (`16.5%`)** |
| Psychological harm / trauma / shame | `5` (`13.5%`) | `43` (`11.2%`) | `101` (`15.6%`) |
| Construct: `deepfake_ncii_or_sextortion` | **`2` (`5.4%`)** | `48` (`12.5%`) | **`193` (`29.7%`)** |

*\*\*Manual audit of the two auto-flagged Bangladesh `experiment_vignette` hits (`R0835`, `R1587`) confirmed both were false positives relative to deepfake NCII, sextortion, or reporting (political misinformation and macro-AI governance, respectively). Record `R0523` (Merkle et al., 2023, 21 cites) examines offline WASH-sector sextortion rather than digital/deepfake sextortion.*

#### Table 2. Scopus / SCImago Indexing Verification Breakdown (`n = 1,071` Included Records, `595` Venues)
| Verification Status | Tier A: BD (`n = 37`) | Tier B: SA (`n = 385`) | Tier C: Global (`n = 649`) | Total (`n = 1,071`) |
| :--- | :---: | :---: | :---: | :---: |
| `scopus_verified_registry` (Q1/Q2 verified) | **`6` (`16.2%`)** | `1` (`0.3%`) | `46` (`7.1%`) | `53` (`4.9%`) |
| `likely_scopus_major_publisher_unverified` | `4` (`10.8%`) | `36` (`9.4%`) | `190` (`29.3%`) | `230` (`21.5%`) |
| `preprint_repository_not_scopus` | `10` (`27.0%`) | `109` (`28.3%`) | `106` (`16.3%`) | `225` (`21.0%`) |
| `unverified_check_scopus` | `17` (`45.9%`) | `239` (`62.1%`) | `307` (`47.3%`) | `563` (`52.6%`) |

`[FIGURE_3_GAPS]`

### 3.3 Manual Audit of Closest Tier A (Bangladesh) Studies and 7-Type Gap Matrix
Table 3 audits the key Bangladeshi studies closest to our target domain. Notably, **Ferdous (2026)** (*International Review of Victimology*, verified Q1) is the closest prior study—providing qualitative justice journeys of IBSA and sextortion survivors—making a causal, quantitative, deepfake-specific reporting experiment the direct next scientific step. Table 4 maps the empirical evidence into the Müller-Bloch and Kranz (2015) seven-type gap framework.

#### Table 3. Manual Audit of Key Tier A (Bangladesh) Records
| Record | Year (Cites) | Study (Short Title & DOI) | Venue & Scopus Status | Design | Persistent Gap |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `R1381` | 2026 (0) | *Between silence and the state* (`10.1177/02697580261481849`) | *Int. Rev. Victimology* (Q1) | Qualitative | Closest prior work; not deepfake-specific, no causal experiment |
| `R0549` | 2025 (10) | *Online child sexual abuse among BD youth* (`10.1136/bmjopen-2024-091042`) | *BMJ Open* (Q1) | Mixed methods | School youth; general online CSA, not adult deepfake NCII |
| `R0161` | 2025 (4) | *TF-GBV against queer communities, South Asia* (`10.1080/13552074.2025.2580700`) | *Gender & Development* (Q2) | Qualitative | Regional advocacy; no reporting experiment |
| `R0567` | 2023 (7) | *Factors in online child sexual abuse, BD* (`10.12688/f1000research.141568.3`) | *F1000Research* (Q1/Q2) | Qualitative | Child-focused qualitative inquiry |
| `R0574` | 2026 (5) | *Perception of deepfakes among BD women* (`10.1145/3772363.3798586`) | *ACM CHI EA* (Major pub.) | Qualitative | Qualitative perceptions; no NCII reporting vignette |
| `R0673` | 2026 (1) | *TF-GBV in BD scoping review* (`10.17605/osf.io/fj9q2`) | OSF (Preprint) | Scoping review | Secondary review; no primary causal data |
| `R0677` | 2026 (1) | *Deepfakes in the Global South (SL, IN, BD)* (`10.54501/jots.v3i3.319`) | *J. Online Trust & Safety* (Unver.) | Qual./Policy | Stakeholder commentary |
| `R0523` | 2023 (21) | *Sextortion in the WASH sector in BD* (`10.3389/frwa.2023.1048594`) | *Frontiers in Water* (Q1) | Mixed methods | Offline water/sanitation sextortion, not digital/deepfake |

#### Table 4. Structured 7-Type Research-Gap Matrix (Müller-Bloch & Kranz, 2015)
| Gap Type | Key Empirical Evidence | Severity | Stage-2 Study 3 Resolution |
| :--- | :--- | :---: | :--- |
| **Evidence** | Only `6/37` (`16.2%`) BD records in verified Q1/Q2 venues; `72.9%` preprints or unverified | High | Pre-registered OSF design targeting Q1/Q2 Scopus venues |
| **Knowledge** | `2/37` (`5.4%`) BD on `deepfake_ncii_or_sextortion` vs. `193/649` (`29.7%`) global | Very High | Isolates AI deepfake NCII/sextortion vs. real private imagery |
| **Methodological** | **`0/37` (`0.0%`)** BD vignette experiments on NCII/reporting vs. `31/649` (`4.8%`) global | **Critical (#1)** | Randomised `2×2×2` factorial vignette experiment |
| **Empirical** | Only `1/37` qualitative justice-journey study; zero causal tests of police cues | Very High | Causal test of respectful vs. dismissive procedural justice |
| **Theoretical** | Only `3/37` (`8.1%`) name any theory | High | Integrates Procedural Justice, PMT, LRAT, and stigma |
| **Practical** | Zero quantified reporting levers under CSO 2025 / CSA 2026 | High | Actionable PCSW / Cyber Police Centre / takedown guidance |
| **Population** | Adult/university cohorts across divisions under-studied experimentally | Medium–High | Target `~50/50` gender, `≥ 30%` outside Dhaka (`N = 960` valid) |

---

## 4. Proposed Stage-2 Pre-Registered Experimental Protocol

### 4.1 Research Questions and Pre-Registered Hypotheses
Integrating procedural justice theory, protection motivation theory (PMT), lifestyle–routine activity theory (LRAT), and stigma/shame mechanisms, we fix the following hypotheses prior to data collection:
- **H1 (Procedural Justice):** Respectful, confidential, trauma-informed police cues yield higher `report_intent` than dismissive, blaming cues (`b > 0`, Holm-adjusted primary test).
- **H2 (Image Authenticity):** AI-generated deepfake intimate imagery elicits lower `victim_blame` than real private imagery (`b < 0`, Holm-adjusted); differences in `report_intent` are tested two-sided.
- **H3 (Victim Gender):** Female victim vignettes receive higher anticipated social shame and lower `report_intent` than male vignettes (Holm-adjusted primary test).
- **H4 (Exploratory Interactions):** Two-way and three-way interactions (`PJ × Gender`, `PJ × Authenticity`, `Authenticity × Gender`, and three-way term).
- **H5 (Survey Correlates):** Anticipated shame negatively predicts `report_intent`, whereas baseline police legitimacy and PMT efficacy positively predict `report_intent` (controlling for LRAT exposure, respondent gender, and survey language).

### 4.2 Design, Bilingual Vignettes, and Measures
Anonymous cross-sectional bilingual (`Bangla`/`English`) online survey containing an embedded, computer-randomised **`2×2×2` between-subjects text-only factorial vignette** (`8` balanced cells; zero graphic or sexually explicit material):
1. **Authenticity (`auth_deepfake`):** AI-generated deepfake intimate image (`1`) vs. real private intimate image obtained without consent (`0`).
2. **Police procedural justice (`pj_respectful`):** Respectful, confidential, evidence-guiding officer response (`1`) vs. blaming, reputation-warning, hesitant officer response (`0`).
3. **Victim gender (`vgen_female`):** Female university student *Nusrat* / নুসরাত (`1`) vs. male student *Rafiq* / রফিক (`0`).

Primary DVs (`1–7` Likert): `report_intent` (`rep_1–rep_3`) and `victim_blame` (`blm_1–blm_3`). Secondary DVs: `perceived_seriousness`, `shame` (`shame_1–shame_3`), `informal_help`, `platform_takedown`, and binary `recommend_police` (`report_intent ≥ 5`). Survey predictors (`1–5` Likert): `police_legitimacy` (`legit_1–legit_4`), `pmt_efficacy` (`pmt_1–pmt_4`), `lrat_exposure` (`lrat_1–lrat_4`), plus cyber-law awareness, indirect acquaintance knowledge (`Prefer not to say` provided), and non-identifying demographics. Complete EN/BN items are archived in `study_design/survey_and_vignettes_en_bn.md` and implemented in `study_design/survey_app/index.html` (`50/50` headers verified against `google_apps_script_collector.js` and `analysis_template.py`).

### 4.3 A Priori Power Analysis and Exclusion Criteria
Computed programmatically with `scipy.stats` (`study_design/power_analysis.py`, two-sided `α = 0.05`, balanced 8-cell design):
- **Primary target:** **`N = 960` valid post-exclusion responses** (`120`/cell; recruit **`≈ 1,136`** allowing a `15%` buffer). Provides **`≥ 90%` power** for main effects `d ≥ 0.209`, **`80%` power** for `d ≥ 0.181` (`d ≥ 0.207` after Holm `α/3 = 0.0167`), **`80%` power** for two-way interactions `Δd ≥ 0.362`, and **`80%` power** for binary logistic `OR ≥ 1.57` (`p₀ = 0.25`, `R² = 0.15`).
- **Minimum viable fallback:** `N = 800` valid (`100`/cell; recruit `944`).

`[FIGURE_4_POWER]`

**Pre-registered exclusion rules:** (i) declined consent or age `< 18`; (ii) failed instructed-response attention check (`ac1 ≠ 1`); (iii) completion time `< 1/3` of sample median; or (iv) complete straight-lining. Sensitivity models re-estimate primary effects strictly on respondents passing both manipulation checks (`mc1_pass = 1` and `mc2_pass = 1`).

### 4.4 Statistical Analysis Plan (`analysis_template.py`)
1. Exclusion audit, Cronbach's `α`, missingness, and `χ²` randomisation balance check across 8 cells.
2. Primary main effects (`H1–H3`): HC3-robust OLS (`DV ~ pj_respectful + auth_deepfake + vgen_female`), reporting unstandardised `b`, HC3 SE, 95% CI, Cohen's *d*, and Holm–Bonferroni *p*.
3. Full factorial interaction model (`H4`): HC3 OLS with all two-way and three-way terms.
4. Survey predictors (`H5`): multivariable HC3 OLS (`report_intent`) and binary logistic regression (`recommend_police`), reporting ORs, 95% CIs, AUC, Brier score, and VIF.
5. Robustness: per-protocol manipulation-check subset, language split (`bn` vs. `en`), and respondent-gender split. Pipeline execution was verified using synthetic smoke-test data only (`--dry-run`; never reported as empirical findings).

---

## 5. Ethics, Safety, and Pre-Collection Gates

This protocol complies with the Declaration of Helsinki, the Menlo Report (Dittrich & Kenneally, 2012), and AoIR 3.0 guidelines:
- **Zero PII / True Anonymity:** No names, e-mails, student IDs, phone numbers, or IP addresses are collected or stored.
- **Minimal-Harm Stimuli:** Third-person, non-graphic text-only fictional scenarios; no probing of personal sexual trauma; `Prefer not to answer` and instant **Exit & Helplines** button visible on every screen.
- **Verified Bangladesh Support Debrief:** Displayed upon completion and early exit — **`999`** (National Emergency), **`109`** (VAW&C Helpline), **Police Cyber Support for Women (PCSW): `01320-000888` / `cybersupport.women@police.gov.bd`**, and **`stopncii.org`**.
- **Mandatory Pre-Collection Gates:** `survey_app/index.html` remains technically locked (`RESEARCH_ACTIVE = false`, empty `COLLECTOR_ENDPOINT`) until: (1) formal written UIU/institutional IRB approval is archived; (2) native Bangla back-translation and an `n ≈ 20–30` cognitive/timing pilot are completed; and (3) the final protocol and analysis script are frozen on OSF.

---

## 6. Limitations of Stage-1 Audit
Direct proprietary Scopus/Web of Science APIs were unavailable; OpenAlex, Crossref, and Paper 1 reconciliation provide broad open coverage, while Scopus indexing is verified conservatively per venue. Automated keyword screening was followed by manual audit of all `37` Bangladeshi records; Stage-2 data collection will additionally face stated-intention versus real-world-reporting limits and online young-adult convenience-sampling constraints.

---

## Funding and Competing Interests
This work received no specific external funding. The author declares no competing financial or personal interests.

## Data and Code Availability
All immutable API snapshots, SQLite database (`study3_gap_database.sqlite`), CSV registries, PRISMA logs, figure-generation scripts, power analysis, bilingual instruments, survey app, and analysis template are archived at `https://github.com/jeet42-byte/bangladesh-cybercrime-research/tree/main/study3-deepfake-ncii-gap`.

## Declaration of generative AI and AI-assisted technologies in the writing process
During the preparation of this work the author used Google Gemini in order to assist with search-query formulation, Python harvesting/coding and figure-generation scripts, bilingual translation scaffolding (subject to native Bangla review prior to fielding), and manuscript structuring. After using this tool/service, the author reviewed and edited the content as needed and takes full responsibility for the content of the publication.

---

## References

Aborisade, R. A. (2021). Image-based sexual abuse in a culturally conservative Nigerian society: Female victims’ narratives of psychosocial costs. *Sexuality Research and Social Policy*. https://doi.org/10.1007/s13178-021-00536-3

Birrer, A., & Just, N. (2024). What we know and don’t know about deepfakes: An investigation into the state of the research and regulatory landscape. *New Media & Society*. https://doi.org/10.1177/14614448241253138

Bray, S. D., Johnson, S. D., & Kleinberg, B. (2023). Testing human ability to detect ‘deepfake’ images of human faces. *Journal of Cybersecurity*. https://doi.org/10.1093/cybsec/tyad011

Dittrich, D., & Kenneally, E. (2012). *The Menlo Report: Ethical principles guiding information and communication technology research*. U.S. Department of Homeland Security.

Eshita, M. M., Rofi, I. B., Ratul, M. A. I., & Haque, S. M. T. (2026). “No one can find me through Facebook search anymore”: A first look into the motivations, perceptions, and practices of the users regarding the Facebook profile lock feature. *Proceedings of OzCHI*. https://doi.org/10.1145/3847401.3847438

Ferdous, A. (2026). Between silence and the state: Victim-survivors’ justice journeys in cases of image-based abuse and sextortion in Bangladesh. *International Review of Victimology*. https://doi.org/10.1177/02697580261481849

Fido, D., Rao, J., & Harper, C. A. (2021). Celebrity status, sex, and variation in psychopathy predicts judgements of and proclivity to generate and distribute deepfake pornography. *Computers in Human Behavior*. https://doi.org/10.1016/j.chb.2021.107141

Flynn, A., Powell, A., Scott, A. J., & Cama, E. J. (2021). Deepfakes and digitally altered imagery abuse: A cross-country exploration of an emerging form of image-based sexual abuse. *The British Journal of Criminology*. https://doi.org/10.1093/bjc/azab111

Gamage, D., Dilki, Shubham, S., Ritu, S. A., Dunstan, D., Joshi, K., & Gunawardana, R. (2026). Deepfakes in the Global South: Understanding stakeholder perceptions, harms, and governance challenges in Sri Lanka, India, and Bangladesh. *Journal of Online Trust and Safety*. https://doi.org/10.54501/jots.v3i3.319

Gámez-Guadix, M., Sorrel, M. Á., & Martínez-Bacaicoa, J. (2022). Technology-facilitated sexual violence perpetration and victimization among adolescents: A network analysis. *Sexuality Research and Social Policy*. https://doi.org/10.1007/s13178-022-00775-y

Henry, N., & Beard, G. (2024). Image-based sexual abuse perpetration: A scoping review. *Trauma, Violence, & Abuse*. https://doi.org/10.1177/15248380241266137

Henry, N., McGlynn, C., Flynn, A., Johnson, K., Powell, A., & Scott, A. J. (2020). *Image-based sexual abuse: A study on the causes and consequences of non-consensual nude or sexual imagery*. Routledge. https://doi.org/10.4324/9781351135153

Islam, M. R., Towhid, M. I. I., Salwa, M., Tasnim, A. F., Mroy, W. W., Khan, M. M. H., & Haque, M. A. (2023). Factors contributing to online child sexual abuse in Bangladesh: A qualitative inquiry. *F1000Research*. https://doi.org/10.12688/f1000research.141568.3

Karasavva, V., & Forth, A. E. (2021). Personality, attitudinal, and demographic predictors of non-consensual dissemination of intimate images. *Journal of Interpersonal Violence*. https://doi.org/10.1177/08862605211043586

Merkle, O., Allakulov, U., Gonzalez, D., Hernández Sánchez, A., Rabbi, S. E., & Hasan, Z. (2023). When vulnerabilities are exploited—The role of sextortion in the WASH sector in Bangladesh. *Frontiers in Water*. https://doi.org/10.3389/frwa.2023.1048594

Müller-Bloch, C., & Kranz, J. (2015). A framework for rigorously identifying research gaps in qualitative literature reviews. *Proceedings of the International Conference on Information Systems (ICIS)*.

Öhman, C. (2019). Introducing the pervert’s dilemma: A contribution to the critique of deepfake pornography. *Ethics and Information Technology*. https://doi.org/10.1007/s10676-019-09522-1

Powell, A., Henry, N., Flynn, A., & Scott, A. J. (2018). Image-based sexual abuse: The extent, nature, and predictors of perpetration in a community sample of Australian residents. *Computers in Human Behavior*. https://doi.org/10.1016/j.chb.2018.11.009

Powell, A., Scott, A. J., Flynn, A., & McCook, S. (2022). Perpetration of image-based sexual abuse: Extent, nature and correlates in a multi-country sample. *Journal of Interpersonal Violence*. https://doi.org/10.1177/08862605211072266

Ray, A., & Henry, N. (2024). Sextortion: A scoping review. *Trauma, Violence, & Abuse*. https://doi.org/10.1177/15248380241277271

Salwa, M., Islam, M. R., Towhid, M. I. I., Tasnim, A. F., Khan, M. M. H., & Haque, M. A. (2025). Online child sexual abuse: A convergent parallel mixed-method exploration among Bangladeshi youth. *BMJ Open*. https://doi.org/10.1136/bmjopen-2024-091042

Sheikh, M. M. R., & Akhi, A. S. (2026). *Technology-facilitated gender-based violence in Bangladesh: A scoping review of manifestations, drivers and responses through a masculinities lens* [Preprint]. Open Science Framework. https://doi.org/10.17605/osf.io/fj9q2

Sheikh, M. M. R., & Rogers, M. M. (2023). Technology-facilitated sexual violence and abuse in low and middle-income countries: A scoping review. *Trauma, Violence, & Abuse*. https://doi.org/10.1177/15248380231191189

Sultana, S., Saha, P., Nowsher, N., Ritu, S. A., Sultana, Z., Ahmed, S. I., & Haque, S. M. T. (2026). Perception of deepfakes among Bangladeshi women. *Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA)*. https://doi.org/10.1145/3772363.3798586

Tiwari, K., Walia, A., & Kamboj, M. (2025). Queering Beijing+30 in the digital age: Addressing technology-facilitated gender-based violence against queer communities in South Asia by One Future Collective. *Gender & Development*. https://doi.org/10.1080/13552074.2025.2580700

Tricco, A. C., Lillie, E., Zarin, W., O’Brien, K. K., Colquhoun, H., Levac, D., … Straus, S. E. (2018). PRISMA extension for scoping reviews (PRISMA-ScR): Checklist and explanation. *Annals of Internal Medicine*, 169(7), 467–473. https://doi.org/10.7326/M18-0850
