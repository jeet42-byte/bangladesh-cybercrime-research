# Study 3 — Copy-Paste OSF Pre-Registration Form

Use these exact answers on **https://osf.io/prereg/** (select **"OSF Preregistration"** template) *after* UIU ethics approval and *before* flipping `RESEARCH_ACTIVE = true` in `survey_app/index.html`.

- **Title:** `Synthetic Shame and Silent Victims: An Experimental and Survey Study of Deepfake Sextortion, Non-Consensual Intimate Imagery (NCII), and Police-Reporting Barriers in Bangladesh`
- **Contributors:** `Ahnaf Akif` (ORCID: `0009-0007-9367-8214`)
- **Description:** Pre-registered bilingual (Bangla/English) anonymous online survey and randomised `2×2×2` text-only factorial vignette experiment (`N = 960` valid target; `1,136` recruited) testing how AI-generated deepfake vs. real intimate imagery, respectful vs. dismissive police procedural justice, and victim gender causally affect police-reporting intentions and victim blame in Bangladesh. Grounded in our published Stage-1 Registered Protocol & Systematic PRISMA-ScR gap audit (`1,071` included records across `595` venues; Zenodo DOI: `10.5281/zenodo.25614670`; GitHub `c87655b`).
- **Study type:** `Experiment` (with embedded cross-sectional survey)
- **Blinding:** Computerised random assignment (`1:1:1:1:1:1:1:1`); participants see only 1 scenario and are blind to alternative experimental arms.
- **Design:** Between-subjects `2` (Authenticity: AI deepfake vs. real private image) × `2` (Police procedural justice: respectful/trauma-informed vs. dismissive/blaming) × `2` (Victim gender: female vs. male student) factorial design.
- **Randomisation:** Simple/uniform computerised randomisation into 8 balanced cells in `survey_app/index.html`.
- **Sample size & rationale:** `N = 960` valid post-exclusion responses (`120`/cell; recruit `≈ 1,136` assuming 15% exclusion buffer). Calculated via `scipy.stats` (`power_analysis.py`): `≥ 90%` power for main effects `d ≥ 0.209`, `80%` power for `d ≥ 0.181` (`0.207` Holm-adjusted `α/3`), `80%` power for 2-way interactions `Δd ≥ 0.362`, and `80%` power for binary logistic OR `≥ 1.57`. Minimum viable stopping rule: `N = 800` valid.
- **Hypotheses:**
  - `H1`: Respectful police procedural justice increases `report_intent` vs. dismissive (`p_holm < 0.05`, `b > 0`).
  - `H2`: Deepfake imagery yields lower `victim_blame` than real imagery (`b < 0`); effect on `report_intent` tested two-sided.
  - `H3`: Female victim vignettes elicit higher anticipated shame and lower `report_intent` than male vignettes (`p_holm < 0.05`).
  - `H4`: Exploratory 2-way interactions (`PJ × Gender`, `PJ × Authenticity`).
  - `H5`: Survey predictors — anticipated shame negatively predicts `report_intent`; baseline police legitimacy and PMT efficacy positively predict `report_intent`.
- **Data exclusion criteria:** Consent declined / age `< 18`; failed instructed-response attention check (`ac1 != 1`); completion time `< 1/3` median duration; complete straight-lining across scale items.
- **Analysis plan:** Exact pre-registered script attached (`analysis_template.py`): HC3 robust OLS with Holm–Bonferroni correction across `H1–H3`, factorial `2×2×2` OLS (`H4`), multivariable HC3 OLS and binary logistic regression (`recommend_police = report_intent ≥ 5`, `H5`), Cronbach's `α`, balance `χ²`, and per-protocol manipulation-check sensitivity (`mc1_pass == 1 & mc2_pass == 1`).
- **Open materials / code:** `https://github.com/jeet42-byte/bangladesh-cybercrime-research/tree/main/study3-deepfake-ncii-gap`
