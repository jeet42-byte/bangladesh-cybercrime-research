# Synthetic Shame and Silent Victims: An Experimental and Survey Study of Deepfake Sextortion, Non-Consensual Intimate Imagery (NCII), and Police-Reporting Barriers in Bangladesh

**Manuscript Status:** Pre-Data Submission Skeleton (v1.0 — zero empirical data entered; populate strictly after IRB approval, OSF pre-registration freeze, and real data collection)  
**Target Venues:** *International Journal of Law, Crime and Justice* (Q2, Elsevier hybrid \$0 route — primary) · *Victims & Offenders* (Q1) · *Deviant Behavior* (Q1) · *International Review of Victimology* (Q1, SAGE hybrid \$0 route)

**Author:** Ahnaf Akif^a,b,\*^  
^a^ University of Dhaka, Dhaka, Bangladesh  
^b^ United International University (UIU), Dhaka, Bangladesh  
^\*^ Corresponding author. E-mail: `aakif2530023@mscse.uiu.ac.bd` | ORCID: `https://orcid.org/0009-0007-9367-8214`

---

## Highlights
- Systematic gap audit maps 1,071 records across 595 venues on deepfake NCII.
- Zero of 37 Bangladesh studies run vignette experiments on NCII reporting.
- Pre-registered 2×2×2 experiment tests deepfake, police cue, and gender.
- Powered target is N = 960 valid bilingual adult responses across Bangladesh.
- Findings inform trauma-informed cyber-policing and NCII takedown policy.

---

## Abstract

**Background:** Artificial-intelligence-generated deepfake intimate imagery and sextortion increasingly amplify technology-facilitated gender-based violence (TF-GBV), yet causal evidence on reporting barriers from South Asia remains scarce.  
**Objective:** To test experimentally how image authenticity (AI deepfake vs. real private image), police procedural justice cues (respectful vs. dismissive), and victim gender (female vs. male) affect police-reporting intentions and victim blame among adults in Bangladesh, alongside survey correlates of shame, legitimacy, protection motivation, and online exposure.  
**Methods:** Grounded in a reproducible PRISMA-ScR gap database (`1,774` identified → `1,071` included; `37` Bangladesh records), we pre-registered and fielded an anonymous, bilingual (Bangla/English), text-only `2×2×2` between-subjects factorial vignette experiment (`N = [INSERT VALID N]` post-exclusion; recruited `N = [INSERT RECRUITED N]`; pre-registered target `N = 960` valid / `1,136` recruited) via `[INSERT OSF DOI]`, with formal ethics approval from `[INSERT UIU/IRB PROTOCOL ID]`. Primary hypotheses (`H1–H3`) were estimated via HC3-robust OLS with Holm–Bonferroni correction; survey predictors (`H5`) via multivariable OLS and binary logistic regression.  
**Results:** `[POPULATE FROM analysis_template.py — DO NOT FABRICATE: report H1 procedural justice b, HC3 SE, d, p_holm; H2 authenticity b, d, p_holm on report_intent and victim_blame; H3 victim gender b, d, p_holm; H4 interactions; H5 shame, police legitimacy, PMT efficacy, and LRAT odds ratios/AUC.]`  
**Conclusion:** `[POPULATE POST-ANALYSIS — discuss causal implications for Bangladesh Police Cyber Police Centre / PCSW trauma-informed intake, legal framing under the Cyber Security Ordinance 2025 / Cyber Security Act 2026, and survivor-centred platform takedown pathways.]`

**Keywords:** deepfake; non-consensual intimate imagery; sextortion; procedural justice; police reporting; technology-facilitated gender-based violence; vignette experiment; Bangladesh

---

## 1. Introduction

Technology-facilitated gender-based violence (TF-GBV), encompassing non-consensual intimate imagery (NCII), sextortion, and AI-synthesised sexual deepfakes, imposes severe psychological, reputational, and legal harms worldwide (Powell et al., 2018; Henry et al., 2020; Flynn et al., 2021; Ray & Henry, 2024). As consumer-grade generative media tools lower the technical barrier to fabricating realistic sexual imagery—while human visual detection accuracy remains limited (Bray et al., 2023)—offenders can coerce victims without ever obtaining authentic private photographs. In culturally conservative and low- and middle-income contexts, social stigma and honour-linked shame further deter formal help-seeking and police reporting (Aborisade, 2021; Sheikh & Rogers, 2023).

Despite rapidly expanding global scholarship on deepfake abuse and NCII governance (Birrer & Just, 2024; Henry & Beard, 2024), empirical criminology in South Asia lags substantially behind. In Bangladesh, recent high-quality studies have documented online child sexual abuse (Salwa et al., 2025; Islam et al., 2023), queer TF-GBV in South Asia (Tiwari et al., 2025), stakeholder perspectives on deepfake harms (Sultana et al., 2026; Gamage et al., 2026), digital privacy practices (Eshita et al., 2026), and—most directly—qualitative justice journeys of Bangladeshi image-based abuse and sextortion survivors (Ferdous, 2026). Yet no published study in Bangladesh has conducted a randomised factorial experiment isolating how **image authenticity (AI deepfake vs. real)**, **police procedural justice cues (respectful vs. dismissive)**, and **victim gender** causally shape reporting intentions and victim-blaming attributions.

This study addresses that gap using a pre-registered, bilingual (`Bangla`/`English`), minimal-risk `2×2×2` vignette experiment embedded in an anonymous adult survey (`N = 960` valid target), anchored in our systematic PRISMA-ScR gap audit (`1,071` included records across `595` venues).

---

## 2. Background, Systematic Gap Audit, and Hypotheses

### 2.1 Global NCII, Deepfake Abuse, and Under-Reporting
- **Prevalence and perpetration:** Synthesise Powell et al. (2018, 2022), Van Ouytsel et al. (2020), Karasavva & Forth (2021), Gámez-Guadix et al. (2022), and Henry & Beard (2024).
- **Deepfake specificity:** Synthesise Öhman (2019), Flynn et al. (2021), Fido et al. (2021), Bray et al. (2023), and Birrer & Just (2024), noting how fabricated imagery complicates evidentiary credibility and moral culpability judgements.
- **Sextortion and LMIC barriers:** Synthesise Ray & Henry (2024), Sheikh & Rogers (2023), and Aborisade (2021) on silence, family honour, secondary victimisation, and institutional distrust.

### 2.2 Evidence Landscape in Bangladesh (Systematic PRISMA-ScR Gap Summary)
In our reproducible gap audit (`database/study3_gap_database.sqlite`; archived on GitHub at commit `0a7594d`), `1,774` records were identified (`1,300` OpenAlex, `400` Crossref, `74` reconciled from our prior scoping review), `182` duplicates removed, `1,592` screened, and `521` excluded (`210` technical CV detection only, `129` off-topic, `106` lacking a social/legal/criminological lens, `50` missing title, `18` political deepfake only, `8` non-research document types), leaving **`1,071` included records** across **`595` unique venues**: **Tier A Bangladesh (`n = 37`)**, **Tier B Other South Asia (`n = 385`)**, and **Tier C Global (`n = 649`)**.

Table 1 summarises the structural evidence gaps motivating the present experiment. Crucially, after manual full-record audit of all `37` Bangladeshi records, **`0/37` (`0.0%`)** employed a randomised experimental or vignette design on deepfake NCII, sextortion, or police reporting, and only **`2/37` (`5.4%`)** centred `deepfake_ncii_or_sextortion` (vs. `193/649` = `29.7%` globally). Moreover, only `6/37` (`16.2%`) appeared in verified SCImago/Scopus Q1/Q2 journals, including qualitative work on WASH-sector sextortion (Merkle et al., 2023), youth online sexual abuse (Islam et al., 2023; Salwa et al., 2025), queer TF-GBV (Tiwari et al., 2025), and victim-survivors' justice journeys (Ferdous, 2026), alongside a scoping review preprint (Sheikh & Akhi, 2026).

#### Table 1. Structural Evidence Comparison from Systematic Gap Database (`n = 1,071` Included Records)
| Metric | Tier A: Bangladesh (`n = 37`) | Tier C: Global (`n = 649`) | Source / Audit Note |
| :--- | :---: | :---: | :--- |
| Deepfake NCII / sextortion construct | `2 / 37` (`5.4%`) | `193 / 649` (`29.7%`) | `gap_stats.json` |
| Randomised vignette / experiment (NCII/reporting) | **`0 / 37` (`0.0%`)**\* | `31 / 649` (`4.8%`) | Manual audit of all 37 BD records |
| Police / justice-reporting cue (auto-flag / audit) | `3 / 37` (`1` justice-journey study) | `24 / 649` (`3.7%`) | Ferdous (2026), *IRV* |
| Verified Scopus/SCImago Q1/Q2 venue | `6 / 37` (`16.2%`) | `46 / 649` (`7.1%`) | `scopus_journal_registry.csv` |

\*Two auto-flagged BD hits (`R0835`, `R1587`) were false positives upon manual audit (political misinformation and macro-AI governance, respectively).

### 2.3 Theoretical Framework and Pre-Registered Hypotheses
Integrating **procedural justice theory**, **protection motivation theory (PMT)**, **lifestyle–routine activity theory (LRAT)**, and stigma/shame mechanisms, we pre-registered the following hypotheses on OSF (`[INSERT OSF URL/DOI]`):
- **H1 (Procedural Justice):** Respectful, trauma-informed police response cues yield higher `report_intent` than dismissive, blaming cues (`b > 0`, Holm-adjusted primary test).
- **H2 (Image Authenticity):** AI-generated (deepfake) intimate imagery elicits lower `victim_blame` than real private imagery (`b < 0`, Holm-adjusted); the difference in `report_intent` is tested two-sided.
- **H3 (Victim Gender):** Female victim vignettes receive higher anticipated social shame ratings and lower `report_intent` than male victim vignettes (Holm-adjusted primary test).
- **H4 (Interactions — Exploratory):** Two-way and three-way factorial interactions among authenticity, police procedural justice, and victim gender (`PJ × Gender`, `PJ × Authenticity`).
- **H5 (Survey Correlates):** Higher anticipated social shame predicts lower `report_intent`, whereas higher baseline police legitimacy and PMT response/self-efficacy predict higher `report_intent` (controlling for LRAT exposure, respondent gender, and survey language).

---

## 3. Methods

### 3.1 Ethics, Pre-Registration, and Open Science
The study protocol was approved/exempted by `[INSERT UIU/INSTITUTIONAL IRB NAME, PROTOCOL ID, AND DATE]` prior to data collection and pre-registered on the Open Science Framework (`[INSERT OSF URL/DOI]`, matching `study_design/osf_preregistration_protocol.md`). Participation was fully voluntary and anonymous: no names, student IDs, e-mail addresses, phone numbers, or IP addresses were collected. Every screen provided a visible **Exit & Helplines** button displaying verified free Bangladesh support services (**`999`**, **`109`**, **Police Cyber Support for Women [PCSW] `01320-000888` / `cybersupport.women@police.gov.bd`**, and **`stopncii.org`**). All instruments, power-analysis scripts, analysis code, and the anonymised dataset are archived at `[INSERT ZENODO/OSF/GITHUB DOI]`.

### 3.2 Design, Vignettes, and Procedure
We fielded a cross-sectional bilingual (`Bangla`/`English`) online survey containing an embedded, computer-randomised **`2×2×2` between-subjects text-only factorial vignette experiment** (`8` balanced cells; zero explicit or graphic imagery or descriptions):
1. **Authenticity (`auth_deepfake`):** AI-generated deepfake intimate image (`1`) vs. real private intimate image obtained without consent (`0`).
2. **Police procedural justice (`pj_respectful`):** Respectful, confidential, trauma-informed officer response (`1`) vs. dismissive, blaming, hesitant officer response (`0`).
3. **Victim gender (`vgen_female`):** Female university student, *Nusrat* / নুসরাত (`1`) vs. male university student, *Rafiq* / রফিক (`0`).

Full EN/BN stimuli and items are archived in `study_design/survey_and_vignettes_en_bn.md` and deployed via `study_design/survey_app/index.html` with a zero-PII collector (`google_apps_script_collector.js`). Translation quality note: `[DOCUMENT NATIVE BANGLA BACK-TRANSLATION REVIEWER INITIALS/DATE AND n ≈ 20–30 PILOT ADJUSTMENTS HERE.]`

### 3.3 Sampling, Power Analysis, and Exclusion Criteria
Target population comprised Bangladeshi adults aged `18+`, prioritising university students and young adult social-media users across public and private institutions and multiple divisions (target quotas: `~50%` female / `~50%` male; `≥ 30%` outside Dhaka division). A priori power analysis (`study_design/power_analysis.py`, `scipy.stats`, `α = 0.05`, two-sided) established a primary target of **`N = 960` valid post-exclusion responses** (`120`/cell; recruit `≈ 1,136` assuming a `15%` buffer), providing `≥ 90%` power for main effects `d ≥ 0.209`, `80%` power for `d ≥ 0.181` (`d ≥ 0.207` at Holm `α/3 = 0.0167`), `80%` power for two-way interactions `Δd ≥ 0.362`, and `80%` power for logistic `OR ≥ 1.57` (`p₀ = 0.25`, `R² = 0.15`). Minimum viable fallback was `N = 800` valid.

Pre-registered exclusions (applied strictly before hypothesis testing): declined consent or age `< 18`; failed instructed-response attention check (`ac1 ≠ 1`); completion time `< 1/3` of sample median; or complete straight-lining across multi-item scales. Sensitivity analyses re-estimated primary models on the per-protocol subset passing both post-vignette manipulation checks (`mc1_pass = 1` and `mc2_pass = 1`).

### 3.4 Measures
- **Primary DVs (1–7 Likert):** `report_intent` (3-item mean index: `rep_1`–`rep_3`; report `α = [__]`) and `victim_blame` (3-item mean index: `blm_1`–`blm_3`; `α = [__]`).
- **Secondary DVs (1–7 Likert):** `perceived_seriousness`, `shame` (3-item mean: `shame_1`–`shame_3`; `α = [__]`), `informal_help`, `platform_takedown`, and binary `recommend_police` (`report_intent ≥ 5`).
- **Survey Predictors (1–5 Likert):** `police_legitimacy` (`legit_1`–`legit_4`; `α = [__]`), `pmt_efficacy` (`pmt_1`–`pmt_4`; `α = [__]`), `lrat_exposure` (`lrat_1`–`lrat_4`; `α = [__]`).
- **Awareness & Covariates:** Cyber-law awareness (`DSA 2018 / CSO 2025 / CSA 2026`), indirect acquaintance knowledge of TF-GBV (`yes/no/prefer not to say` — no intrusive personal trauma disclosure required), age band, gender, division, urban/rural setting, educational status, and survey language (`bn`/`en`).

### 3.5 Statistical Analysis and Computational Tools
All analyses were executed using the pre-registered Python script (`study_design/analysis_template.py`; `pandas`, `scipy`, `statsmodels`): (1) exclusion audit, scale reliability (Cronbach's `α`), and `χ²` randomisation balance check; (2) primary main-effect HC3-robust OLS (`H1–H3`) with Cohen's *d* and Holm–Bonferroni correction; (3) full factorial `2×2×2` HC3 OLS (`H4`); (4) multivariable HC3 OLS and binary logistic regression (`H5`, reporting OR, 95% CI, AUC, Brier score, and VIF); and (5) per-protocol manipulation-check sensitivity and subgroup checks by language (`bn`/`en`) and respondent gender. Figures (to be generated post-data) will be produced programmatically in `matplotlib`; no AI-generated imagery is used for any scientific figure.

---

## 4. Results *(Blank Templates — Populate Strictly from `analysis_template.py` Output)*

### 4.1 Sample Flow, Demographics, Reliability, and Balance
`[INSERT: Total started N, declined consent/under-18, failed ac1, speeders, straight-liners, valid N (%), median duration, Cronbach's alpha for all 5 multi-item scales, cell x respondent-gender chi-square balance.]`

#### Table 2. Sample Characteristics and Manipulation-Check Rates (`N = [__]`)
| Characteristic | Category | *n* (%) | Notes |
| :--- | :--- | :---: | :--- |
| Survey language | Bangla / English | `[__]` / `[__]` | Bilingual toggle |
| Respondent gender | Female / Male / Other / PNA | `[__]` | Target ~50/50 |
| Division | Dhaka / Outside Dhaka (7 divisions) | `[__]` | Target ≥30% outside Dhaka |
| Institution status | Public univ / Private univ / College / Working | `[__]` | Non-coercive recruitment |
| Attention check (`ac1`) | Passed | `[__]` | Pre-exclusion audit |
| Manipulation checks (`mc1`, `mc2`) | Both passed (per-protocol subset) | `[__]` | Sensitivity model sample |

### 4.2 Primary Experimental Effects (`H1–H3`) and Factorial Interactions (`H4`)

#### Table 3. Primary HC3-Robust OLS Main Effects and Full Factorial Interactions (`N = [__]`)
| Outcome & Term | *b* | HC3 SE | 95% CI | Cohen's *d* | *p* (raw) | *p* (Holm) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **DV1: `report_intent` (1–7)** | | | | | | |
| `pj_respectful` (H1) | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` |
| `auth_deepfake` (H2) | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` |
| `vgen_female` (H3) | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` |
| `pj × auth` (H4) | `[__]` | `[__]` | `[__]` | — | `[__]` | — |
| `pj × vgen` (H4) | `[__]` | `[__]` | `[__]` | — | `[__]` | — |
| `auth × vgen` (H4) | `[__]` | `[__]` | `[__]` | — | `[__]` | — |
| `pj × auth × vgen` (H4) | `[__]` | `[__]` | `[__]` | — | `[__]` | — |
| **DV2: `victim_blame` (1–7)** | | | | | | |
| `pj_respectful` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | — |
| `auth_deepfake` (H2) | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | — |
| `vgen_female` | `[__]` | `[__]` | `[__]` | `[__]` | `[__]` | — |

### 4.3 Multivariable Survey Predictors (`H5`) and Per-Protocol Sensitivity

#### Table 4. Survey Predictors of Reporting Intention (HC3 OLS) and Police Recommendation (Binary Logit)
| Predictor | OLS *b* (HC3 SE) | OLS *p* | Logit OR (95% CI) | Logit *p* |
| :--- | :---: | :---: | :---: | :---: |
| `pj_respectful` | `[__]` | `[__]` | `[__]` | `[__]` |
| `auth_deepfake` | `[__]` | `[__]` | `[__]` | `[__]` |
| `vgen_female` | `[__]` | `[__]` | `[__]` | `[__]` |
| `shame` (1–7) | `[__]` | `[__]` | `[__]` | `[__]` |
| `police_legitimacy` (1–5) | `[__]` | `[__]` | `[__]` | `[__]` |
| `pmt_efficacy` (1–5) | `[__]` | `[__]` | `[__]` | `[__]` |
| `lrat_exposure` (1–5) | `[__]` | `[__]` | `[__]` | `[__]` |
| *Model fit* | *R²* = `[__]`, Adj. *R²* = `[__]` | — | Pseudo-*R²* = `[__]`, AUC = `[__]` | Brier = `[__]` |

`[INSERT PER-PROTOCOL SENSITIVITY RESULT (mc1_pass == 1 & mc2_pass == 1) + BN/EN & GENDER SUBGROUP CHECKS + FIGURE 1 (8-cell marginal means with 95% CIs) & FIGURE 2 (forest plot of odds ratios).]`

---

## 5. Discussion *(Outline — Complete Post-Data)*
- **5.1 Principal findings** — situate causal effect sizes directly against Ferdous (2026), Flynn et al. (2021), Ray & Henry (2024), and Sheikh & Rogers (2023).
- **5.2 Policy implications for Bangladesh** — actionable recommendations for (a) **Bangladesh Police / Cyber Police Centre / PCSW** procedural-justice intake checklists; (b) **Cyber Security Ordinance 2025 / Cyber Security Act 2026** explicit deepfake NCII criminalisation and survivor confidentiality guarantees; and (c) **university proctor offices** integrating `stopncii.org` and evidence-preservation literacy.
- **5.3 Limitations** — stated intention vs. real-world crisis reporting; university/young-adult online convenience sample vs. probability household sample; third-person vignette abstraction vs. lived trauma; cross-sectional survey covariates (`H5`) are associative, not causal; `2026` publication lag in citation metadata.

---

## 6. Conclusion
`[COMPLETE POST-DATA — concise synthesis grounded strictly in observed empirical results.]`

---

## CRediT authorship contribution statement
**Ahnaf Akif:** Conceptualisation, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Visualisation, Project administration.

## Funding
This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

## Declaration of competing interest
The author declares no known competing financial interests or personal relationships that could have appeared to influence this work.

## Data availability
The systematic gap database, PRISMA logs, pre-registration protocol, bilingual survey instrument, power-analysis script, and pre-registered analysis pipeline are publicly archived at `https://github.com/jeet42-byte/bangladesh-cybercrime-research/tree/main/study3-deepfake-ncii-gap`. Anonymised participant-level survey data will be deposited on OSF/Zenodo (`[INSERT DOI]`) upon manuscript submission.

## Declaration of generative AI and AI-assisted technologies in the writing process
During the preparation of this work the author used Google Gemini in order to assist with manuscript structuring, bilingual translation scaffolding (reviewed and verified by a native Bangla researcher prior to fielding), power-analysis scripting, and analysis-template code review. After using this tool/service, the author reviewed and edited the content as needed and takes full responsibility for the content of the publication.

---

## References

Aborisade, R. A. (2021). Image-based sexual abuse in a culturally conservative Nigerian society: Female victims’ narratives of psychosocial costs. *Sexuality Research and Social Policy*, https://doi.org/10.1007/s13178-021-00536-3

Birrer, A., & Just, N. (2024). What we know and don’t know about deepfakes: An investigation into the state of the research and regulatory landscape. *New Media & Society*, https://doi.org/10.1177/14614448241253138

Bray, S. D., Johnson, S. D., & Kleinberg, B. (2023). Testing human ability to detect ‘deepfake’ images of human faces. *Journal of Cybersecurity*, https://doi.org/10.1093/cybsec/tyad011

Eshita, M. M., Rofi, I. B., Ratul, M. A. I., & Haque, S. M. T. (2026). “No one can find me through Facebook search anymore”: A first look into the motivations, perceptions, and practices of the users regarding the Facebook profile lock feature. *Proceedings of the Australian Conference on Human-Computer Interaction (OzCHI)*, https://doi.org/10.1145/3847401.3847438

Ferdous, A. (2026). Between silence and the state: Victim-survivors’ justice journeys in cases of image-based abuse and sextortion in Bangladesh. *International Review of Victimology*, https://doi.org/10.1177/02697580261481849

Fido, D., Rao, J., & Harper, C. A. (2021). Celebrity status, sex, and variation in psychopathy predicts judgements of and proclivity to generate and distribute deepfake pornography. *Computers in Human Behavior*, https://doi.org/10.1016/j.chb.2021.107141

Flynn, A., Powell, A., Scott, A. J., & Cama, E. J. (2021). Deepfakes and digitally altered imagery abuse: A cross-country exploration of an emerging form of image-based sexual abuse. *The British Journal of Criminology*, https://doi.org/10.1093/bjc/azab111

Gamage, D., Dilki, Shubham, S., Ritu, S. A., Dunstan, D., Joshi, K., & Gunawardana, R. (2026). Deepfakes in the Global South: Understanding stakeholder perceptions, harms, and governance challenges in Sri Lanka, India, and Bangladesh. *Journal of Online Trust and Safety*, https://doi.org/10.54501/jots.v3i3.319

Gámez-Guadix, M., Sorrel, M. Á., & Martínez-Bacaicoa, J. (2022). Technology-facilitated sexual violence perpetration and victimization among adolescents: A network analysis. *Sexuality Research and Social Policy*, https://doi.org/10.1007/s13178-022-00775-y

Henry, N., & Beard, G. (2024). Image-based sexual abuse perpetration: A scoping review. *Trauma, Violence, & Abuse*, https://doi.org/10.1177/15248380241266137

Henry, N., McGlynn, C., Flynn, A., Johnson, K., Powell, A., & Scott, A. J. (2020). *Image-based sexual abuse: A study on the causes and consequences of non-consensual nude or sexual imagery*. Routledge. https://doi.org/10.4324/9781351135153

Islam, M. R., Towhid, M. I. I., Salwa, M., Tasnim, A. F., Mroy, W. W., Khan, M. M. H., & Haque, M. A. (2023). Factors contributing to online child sexual abuse in Bangladesh: A qualitative inquiry. *F1000Research*, https://doi.org/10.12688/f1000research.141568.3

Karasavva, V., & Forth, A. E. (2021). Personality, attitudinal, and demographic predictors of non-consensual dissemination of intimate images. *Journal of Interpersonal Violence*, https://doi.org/10.1177/08862605211043586

Merkle, O., Allakulov, U., Gonzalez, D., Hernández Sánchez, A., Rabbi, S. E., & Hasan, Z. (2023). When vulnerabilities are exploited—The role of sextortion in the WASH sector in Bangladesh. *Frontiers in Water*, https://doi.org/10.3389/frwa.2023.1048594

Öhman, C. (2019). Introducing the pervert’s dilemma: A contribution to the critique of deepfake pornography. *Ethics and Information Technology*, https://doi.org/10.1007/s10676-019-09522-1

Powell, A., Henry, N., Flynn, A., & Scott, A. J. (2018). Image-based sexual abuse: The extent, nature, and predictors of perpetration in a community sample of Australian residents. *Computers in Human Behavior*, https://doi.org/10.1016/j.chb.2018.11.009

Powell, A., Scott, A. J., Flynn, A., & McCook, S. (2022). Perpetration of image-based sexual abuse: Extent, nature and correlates in a multi-country sample. *Journal of Interpersonal Violence*, https://doi.org/10.1177/08862605211072266

Ray, A., & Henry, N. (2024). Sextortion: A scoping review. *Trauma, Violence, & Abuse*, https://doi.org/10.1177/15248380241277271

Salwa, M., Islam, M. R., Towhid, M. I. I., Tasnim, A. F., Khan, M. M. H., & Haque, M. A. (2025). Online child sexual abuse: A convergent parallel mixed-method exploration among Bangladeshi youth. *BMJ Open*, https://doi.org/10.1136/bmjopen-2024-091042

Sheikh, M. M. R., & Akhi, A. S. (2026). *Technology-facilitated gender-based violence in Bangladesh: A scoping review of manifestations, drivers and responses through a masculinities lens* [Preprint]. Open Science Framework. https://doi.org/10.17605/osf.io/fj9q2

Sheikh, M. M. R., & Rogers, M. M. (2023). Technology-facilitated sexual violence and abuse in low and middle-income countries: A scoping review. *Trauma, Violence, & Abuse*, https://doi.org/10.1177/15248380231191189

Sultana, S., Saha, P., Nowsher, N., Ritu, S. A., Sultana, Z., Ahmed, S. I., & Haque, S. M. T. (2026). Perception of deepfakes among Bangladeshi women. *Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA)*, https://doi.org/10.1145/3772363.3798586

Tiwari, K., Walia, A., & Kamboj, M. (2025). Queering Beijing+30 in the digital age: Addressing technology-facilitated gender-based violence against queer communities in South Asia by One Future Collective. *Gender & Development*, https://doi.org/10.1080/13552074.2025.2580700

Van Ouytsel, J., Walrave, M., De Marez, L., Vanhaelewyn, B., & Ponnet, K. S. (2020). Sexting, pressured sexting and image-based sexual abuse among a weighted-sample of heterosexual and LGB-youth. *Computers in Human Behavior*, https://doi.org/10.1016/j.chb.2020.106630
