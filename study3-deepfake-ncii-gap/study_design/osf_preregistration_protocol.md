# OSF Pre-Registration Protocol — Study 3 (Option 1)

**Title:** *Synthetic Shame and Silent Victims: An Experimental and Survey Study of Deepfake Sextortion, Non-Consensual Intimate Imagery (NCII), and Police-Reporting Barriers in Bangladesh*  
**Version:** `1.0` (`2026-12-25` — register on OSF **before** any data collection begins!)  
**Author:** Ahnaf Akif (University of Dhaka; United International University, Dhaka, Bangladesh; ORCID: `https://orcid.org/0009-0007-9367-8214`)  
**Registration Type:** OSF Preregistration (Survey + Embedded Randomised `2×2×2` Factorial Vignette Experiment)  
**Target Venues:** *International Journal of Law, Crime and Justice* (Q2, Elsevier hybrid \$0 route) · *Victims & Offenders* (Q1) · *Deviant Behavior* (Q1) · *International Review of Victimology* (Q1, SAGE hybrid \$0 route)

---

## 1. Empirical Justification (Anchored in Systematic Gap Database)
Our reproducible PRISMA-ScR gap database (`database/study3_gap_database.sqlite`, `1,774` identified → `1,071` included across `595` venues; GitHub `0a7594d`) demonstrated:
- **`0/37` (`0.0%`)** Bangladeshi studies run a **randomised vignette experiment** on deepfake NCII, sextortion, or police reporting (vs `31/649` = `4.8%` globally).
- Only **`2/37` (`5.4%`)** BD records directly examine `deepfake_ncii_or_sextortion` (vs `193/649` = `29.7%` globally).
- Only **`1/37`** BD study (*International Review of Victimology*, 2026, `10.1177/02697580261481849`) examines victim-survivors' justice journeys—qualitatively—leaving **no causal quantitative test** of how **image authenticity (AI deepfake vs. real)** and **police procedural justice (respectful vs. dismissive)** affect reporting intentions in Bangladesh.

---

## 2. Research Questions & Pre-Registered Hypotheses

| ID | Question / Hypothesis | Direction (Fixed Prior to Data Collection) |
| :--- | :--- | :--- |
| **RQ1** | How do image authenticity (**AI deepfake vs. real**), police procedural justice (**respectful vs. dismissive**), and victim gender (**female vs. male**) causally affect **willingness to report to police** (1–7) and **perceived victim blame** (1–7)? | Experimental (`2×2×2` between-subjects) |
| **H1** | *(Procedural Justice main effect)* Respectful, trauma-informed police response cues yield **higher** willingness to report than dismissive, victim-blaming cues. | Positive (`d > 0`, Holm-adjusted primary test) |
| **H2** | *(Authenticity main effect)* Deepfake/AI-generated intimate images elicit **lower** perceived victim blame **but uncertain/tested** difference in reporting seriousness compared with real images (tested two-sided for reporting; directional `blame_deepfake < blame_real`). | Two-sided on reporting; lower blame for deepfake (Holm-adjusted primary test) |
| **H3** | *(Victim Gender main effect)* Female victims receive **higher** anticipated social shame / family stigma ratings and **lower** expected reporting likelihood than male victims. | Directional (Holm-adjusted primary test) |
| **H4** | *(Exploratory 2-way interactions)* Procedural justice effect is **stronger** for female victims (`PJ × Gender`) and **differs** across deepfake vs. real (`PJ × Authenticity`). | Two-sided interaction tests |
| **H5** | *(Survey predictors — LRAT, PMT & Stigma)* Among respondents reporting prior exposure or indirect knowledge of TF-GBV/NCII, higher **anticipated social shame** predicts **lower** reporting intention, whereas higher **perceived legal/police legitimacy** and **response efficacy (PMT)** predict **higher** reporting intention. | Multivariable OLS (HC3) / ordinal & binary logit |

---

## 3. Study Design & Sampling Plan
- **Design:** Anonymous cross-sectional bilingual (Bangla/English) online survey with an **embedded, randomised `2×2×2` between-subjects text-only factorial vignette experiment** (`8` balanced cells; zero graphic or sexually explicit content).
- **Population:** Bangladeshi adults aged **18+**, prioritizing university students and young adult social-media users across public and private universities and major divisions (quota targets: ~50% female / ~50% male; ≥ 30% outside Dhaka division).
- **Target Sample Size (`power_analysis_results.md`):**
  - **Primary target:** **`N = 960` valid responses** (`120` per cell × `8` cells). Recruit **`N ≈ 1,136`** to allow a 15% buffer for failed attention checks / speeders.
  - **Power:** `≥ 90%` power for main effects `d ≥ 0.209`; `80%` power for main effects `d ≥ 0.181` (`d ≥ 0.207` after Holm α/3); `80%` power for 2-way interactions `Δd ≥ 0.362`; `80%` power for logistic OR `≥ 1.57` (`p₀ = 0.25`, `R² = 0.15`).
  - **Minimum viable stopping rule:** `N = 800` valid responses (`100` per cell; recruit `944`).

---

## 4. Randomisation, Blinding & Quality-Control Exclusions
- **Randomisation:** Simple/block computerised assignment (`1:1:1:1:1:1:1:1`) to 1 of 8 vignette cells (`seed` managed by survey platform).
- **Attention & Manipulation Checks:**
  1. One **instructed-response attention check** embedded mid-survey (*"To confirm you are reading carefully, please select 'Strongly disagree' for this item"*).
  2. Two **post-vignette manipulation checks** verifying recall of (a) image authenticity (`AI-generated / real`) and (b) officer demeanour (`respectful / dismissive`).
- **Pre-Specified Exclusion Rules (Logged Transparently):**
  - Exclude respondents who: (i) decline consent or report age `< 18`; (ii) fail the instructed-response attention check; (iii) finish in `< 1/3` of the median completion time (speeding); or (iv) exhibit straight-lining across all reversed/unreversed items on multi-item scales.
  - **Sensitivity analysis:** Re-run primary models **both** on the full post-exclusion sample (`primary`) **and** restricted strictly to respondents who passed both manipulation checks (`per-protocol check`).

---

## 5. Variables & Measurement (Full Items in `survey_and_vignettes_en_bn.md`)
- **Primary DV1:** `report_intent` — 3-item mean index (1–7 Likert): likelihood of advising the student to report to Bangladesh Police / Cyber Police Centre / PCSW, filing a General Diary (GD), and reporting via official portal.
- **Primary DV2:** `victim_blame` — 3-item mean index (1–7 Likert): responsibility, carelessness, and foreseeability attributions (reverse-coded where appropriate).
- **Secondary DVs:** `perceived_seriousness` (1–7), `anticipated_shame` (3-item, 1–7), `help_seeking_informal` (family/trusted friend/university proctor, 1–7), `platform_takedown_intent` (1–7), and binary `recommend_police` (`report_intent ≥ 5`).
- **Survey Predictors & Covariates:** Prior online exposure / LRAT (4 items), PMT self-efficacy & response efficacy (4 items), baseline police legitimacy / procedural justice expectations (4 items), awareness of Bangladesh cyber laws (`DSA 2018 / CSO 2025 / CSA 2026`), prior *indirect* acquaintance knowledge of TF-GBV (`yes/no/prefer not to say` — no intrusive personal-trauma demand required!), demographics (age, gender, division, university type, rural/urban, daily social-media hours, survey language `bn`/`en`).

---

## 6. Statistical Analysis Plan (`analysis_template.py`)
1. **Descriptives & Randomisation Balance:** Sample demographics, Cronbach's `α` & McDonald's `ω` for all multi-item scales, missingness per item, balance check (χ² / ANOVA) across the 8 cells.
2. **Primary Experimental Models (`H1–H3`, Holm–Bonferroni across 3 primary tests):**
   - OLS regression with **HC3 heteroskedasticity-robust SEs**:
     `DV ~ C(authenticity) + C(police_pj) + C(victim_gender)` (effect-coded or treatment-coded with marginal means), reporting unstandardised `b`, HC3 SE, 95% CI, Cohen's `d`, and Holm-adjusted `p`.
3. **Interaction Models (`H4`):**
   - Full factorial OLS (HC3): `DV ~ C(authenticity) * C(police_pj) * C(victim_gender)`, plus adjusted model controlling for demographics and baseline police trust.
4. **Secondary & Survey Models (`H5`):**
   - Proportional-odds ordinal logistic regression / HC3 OLS predicting `report_intent` from `anticipated_shame`, `police_legitimacy`, `pmt_efficacy`, `lrat_exposure`, and demographics.
   - Binary logistic regression predicting `recommend_police` (`report_intent ≥ 5`), reporting ORs, 95% CIs, AUC, Brier score, and VIF.
5. **Sensitivity & Robustness Checks:**
   - Per-protocol subset passing both manipulation checks.
   - Separate sub-models by survey language (`bn` vs `en`) and respondent gender (`female` vs `male`).

---

## 7. Ethics, Safety & Data Protection (Summary — Full Pack in `irb_ethics_application_pack.md`)
- **Mandatory IRB Approval:** No data collection starts until formal written ethics approval/exemption is issued by UIU (or host institution IRB).
- **Zero PII / True Anonymity:** No names, student IDs, emails, phone numbers, or IP addresses collected or stored.
- **Minimal Harm Design:** Third-person, **non-graphic, text-only** hypothetical scenarios; explicit opt-out / "Prefer not to answer" on every sensitive item; exit button on every screen; mandatory debrief page showing verified Bangladesh support lines (**`999`**, **`109`**, **PCSW `01320-000888`**, `cybersupport.women@police.gov.bd`).
- **Open Science:** Anonymised dataset, codebook, pre-registered protocol, and analysis code archived on OSF and GitHub upon completion.

---

## Declaration of generative AI and AI-assisted technologies in the writing process
During the preparation of this pre-registration protocol and study-design package, the author used Google Gemini to assist with drafting text, bilingual translation scaffolding (to be reviewed by a native Bangla researcher prior to fielding), power-analysis scripting, and analysis-template code. After using this tool, the author reviewed and edited all materials as needed and takes full responsibility for the content.
