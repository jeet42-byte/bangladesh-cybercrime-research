# From Moral Panic to Statutory Lag: A Bilingual Archival Analysis of Deepfake, Non-Consensual Intimate Imagery (NCII), and Sextortion Cases and Legal Reform Gaps in Bangladesh (2018–2026)

**Article Type:** Original Empirical Research & Comparative Legal Audit *(Zero human-subjects survey; secondary anonymised public news + official police statistics + statutory benchmarking)*  
**Version:** `1.1` (`27 December 2026` — revised with normalised corpus denominators, unconfounded `2023–2026` tests, exact conditional CIs, post-launch `PCSW` denominator, and Crossref-verified bibliography)  
**Target Journals:** *International Journal of Law, Crime and Justice* (Q2, Elsevier hybrid \$0 route) · *Computer Law & Security Review* (Q1) · *Victims & Offenders* (Q1) · *International Review of Victimology* (Q1, SAGE hybrid \$0 route)  
**Companion Stage-1 Gap Audit & Protocol:** `https://doi.org/10.5281/zenodo.25614670`

**Author:** Ahnaf Akif^a,b,\*^  
^a^ University of Dhaka, Dhaka, Bangladesh  
^b^ United International University (UIU), Dhaka, Bangladesh  
^\*^ Corresponding author. E-mail: `aakif2530023@mscse.uiu.ac.bd` | ORCID: `https://orcid.org/0009-0007-9367-8214`

---

## Highlights
- 1,964 BD cybercrime articles yield 96 NCII/sextortion incident articles.
- AI deepfake cases rose from 0/51 (2018–2022) to 8/45 (2023–2026; p = 0.0016).
- Bengali articles log 5.7× higher NCII rates than English (6.09% vs. 1.06%).
- Zero of 84 post-launch articles (2021–2026) cite PCSW (9,117 cases in 2024).
- Bangladesh scores 5.0/10 on a heuristic NCII/deepfake statutory rubric.

---

## Abstract

**Background:** AI-generated deepfake imagery, sextortion, and non-consensual intimate imagery (NCII) constitute rapidly growing technology-facilitated gender-based violence (TF-GBV), yet empirical benchmarks and statutory protections in South Asia lag global standards.  
**Methods:** We extracted, deduplicated, precision-audited, and strictly anonymised (SHA-256 IDs; zero names, raw text, or URLs) **`1,964` unique Bangladeshi cybercrime news articles** (`2018–2026`; `1,494` Bengali, `470` English across six outlets). Incident articles were triangulated against official **Police Cyber Support for Women (PCSW)** 2024 monthly complaints (`N = 9,117`), and Bangladesh's laws (`2012–2026`) were benchmarked against **India**, the **UK**, **Australia**, and the **EU** on a 10-criterion statutory rubric.  
**Results:** Screening yielded **`96` incident articles** and `47` commentary pieces. Bengali articles reported **`5.73×` higher** incident rates than English (`6.09%` vs. `1.06%`; Fisher `OR = 6.03`, 95% CI `2.47–19.13`, `p < 0.0001`). AI deepfake incidents rose from **`0/51` (`2018–2022`)** to **`8/45` (`2023–2026`; `p = 0.0016`)**, with a 2-year English-to-Bengali diffusion lag (`2023–2026`: `4/4` EN vs. `4/41` BN; `p = 0.00047`). Among specified cases, `95.5%` involved female victims (`63/66`), `83.7%` known/partner offenders (`36/43`), and `8.3%` overall noted suicide/self-harm (`8/96`). Strikingly, **`0/84` post-launch articles (`2021–2026`, 95% CI `0.0–4.4%`)** cited **PCSW**. Bangladesh scores **`5.0/10.0`**, trailing India (`8.0`), UK (`9.0`), Australia (`9.5`), and EU (`10.0`).  
**Conclusion:** Bangladesh urgently requires a victim-triggered `2–24 hour` takedown SLA, an independent online-safety regulator, explicit deepfake-creation offences, forensic `s.65B` capacity, and routine media signposting of PCSW channels.

**Keywords:** deepfake; non-consensual intimate imagery; sextortion; platform takedown; statutory audit; Bangladesh

---

## 1. Introduction

Non-consensual intimate imagery (NCII), sextortion, and AI-synthesised sexual deepfakes inflict severe psychological, reputational, and life-threatening harms worldwide (Powell et al., 2018; Henry et al., 2020; Flynn et al., 2021; Birrer & Just, 2024; Henry & Beard, 2024; Ray & Henry, 2024). As generative media tools lower barriers to fabricating realistic synthetic intimate imagery—while human visual detection remains unreliable (Bray et al., 2023)—offenders can coerce victims without ever obtaining authentic private photographs. In culturally conservative South Asian settings, honour-linked shame, family stigma, and institutional distrust suppress formal reporting (Aborisade, 2021; Sheikh & Rogers, 2023; Ferdous, 2026).

In our companion systematic PRISMA-ScR gap audit (`1,774` identified → `1,071` included records across `595` venues; Akif, 2026, `10.5281/zenodo.25614670`), only **`2/37` (`5.4%`)** Bangladeshi studies centred `deepfake_ncii_or_sextortion` (vs. `29.7%` globally), only **`6/37` (`16.2%`)** appeared in verified Scopus/SCImago Q1/Q2 journals, and **`0/37`** conducted randomised experiments on NCII reporting. Recent high-quality Bangladeshi scholarship provides vital qualitative and youth-focused evidence—including survivors' justice journeys (Ferdous, 2026), online child sexual abuse (Islam et al., 2023; Salwa et al., 2025), queer TF-GBV across South Asia (Tiwari et al., 2025), and perceptions of deepfakes among Bangladeshi women (Sultana et al., 2026; Gamage et al., 2026). Yet **no quantitative study has combined denominator-normalised bilingual (`Bangla` + `English`) Bangladeshi incident archives (`2018–2026`), post-launch official PCSW monthly police statistics, and a `2026` cross-jurisdictional statutory readiness audit** reflecting recent regional shifts such as India's February 2026 2-hour takedown rule.

This study addresses three research questions using strictly verifiable, zero-PII public data:
- **RQ1 (Normalised Trends & Language Bias):** How have NCII, sextortion, and AI-deepfake incident rates (per 100 cybercrime articles) evolved in Bangladesh (`2018–2026`), and how does language confound raw counts and AI-deepfake framing?
- **RQ2 (Harm, Platform & Post-Launch PCSW Visibility):** Which platforms, victim-offender relationships, harm markers (including suicide/self-harm), and legal/institutional pathways appear in reported articles—and how does post-launch media visibility (`2021–2026`) compare with official **PCSW** complaint volume?
- **RQ3 (Comparative Statutory Gap):** Where does Bangladesh's evolving legal regime (`2012–2026`) stand against **India**, the **UK**, **Australia**, and the **EU** on 10 objective NCII and deepfake governance criteria?

---

## 2. Data and Methods

### 2.1 Bilingual Public News Corpus, Denominators & Strict Anonymisation
We analysed a deduplicated local archive of **`1,964` unique Bangladeshi cybercrime news articles** (`1,965` raw records, `2018–2026`): **`1,494` Bengali (`76.1%`)** and **`470` English (`23.9%`)**, spanning six national outlets: `Dhaka Post` (`724`), `Jagonews24` (`709`), `The Business Standard` (`249`), `The Daily Star` (`169`), `Risingbd` (`61`), and `Dhaka Tribune` (`52`). Because **multiple outlets occasionally cover the same underlying criminal event**, our unit of analysis is explicitly **incident articles (`n = 96`)** rather than guaranteed independent events; a duplicate-event sensitivity check flagged **`2` same-year duplicate-amount pairs** (`BDT 1,318,540` and `BDT 200,000`).

A deterministic bilingual (`Bangla` + `English`) extraction script (`scripts/extract_anonymised_ncii.py`) screened titles and bodies for four constructs: (i) **AI deepfakes** (`deepfake`, `AI-generated`/`face-swap`/`ডিপফেক`/`এআই` + intimate/obscene/edited cues); (ii) **morphed/edited fake imagery** (`morphed`/`সুপারইম্পোজ`/`ছবি এডিট` + intimate/obscene cues); (iii) **sextortion/intimate blackmail** (`sextortion`/`blackmail`/`ব্ল্যাকমেইল` + intimate/private/video/photo cues); and (iv) **non-consensual intimate imagery** (`revenge porn`/`intimate`/`nude`/`অন্তরঙ্গ`/`গোপন`/`অশ্লীল` + photo/video/footage cues). Purely political, electoral, or macro-AI deepfake items lacking sexual, blackmail, or harassment elements (`n = 21`) were excluded. Records were classified into **`incident_case`** (`n = 96`) vs. **`commentary_or_explainer`** (`n = 47`).

**Validation & precision audit:** Among the `45` incident articles overlapping with prior baseline coding, `16` matched prior `sextortion_image_abuse` labels directly while `29` were newly captured via expanded Bengali-language regex rules (reflecting improved recall on vernacular reporting). Automated trigger-token inspection eliminated two Bengali substring traps before final analysis: `রায়` ("verdict") matched inside `করায়`/`প্রায়`/`রায়হান` (correcting tribunal hits from `55` to **`14`**: `কারাদণ্ড` `8`, `রায়` `3`, `সাইবার ট্রাইব্যুনাল` `2`, `যাবজ্জীবন` `1`), and `শিশু` ("child") matched inside statute titles (`নারী ও শিশু নির্যাতন দমন আইন`, correcting minor cues from `25` to **`13`**). All suicide-harm cues (`আত্মহত্যা` `7`, `গলায় ফাঁস` `1`) and deepfake triggers were audited identically. Dual-human inter-rater reliability (`Cohen's κ`) was not performed and is explicitly noted as a limitation (§4.3).

**Strict privacy & ethics guarantee:** Following AoIR 3.0 and secondary-data criminology norms, `data/anonymised_bd_ncii_deepfake_cases.csv` contains **zero victim names, zero suspect names, zero raw text/quotes, zero phone numbers, and zero article URLs**—only SHA-256 hash IDs (`BD_...`) and structured categorical indicators.

### 2.2 Official PCSW Triangulation & Statistical Inference
To evaluate survivor-channel visibility fairly, we triangulated **only post-launch incident articles (`2021–2026`, `n = 84`)**—excluding `2018–2020` (`n = 12`) because **Police Cyber Support for Women (PCSW; `01320-000888`) launched in November 2020**—against official 2024 monthly complaint counts published via Bangladesh Sangbad Sangstha (BSS / Police HQ; `N = 9,117`; cumulative `60,808+` women reached by Sept 2024). Statistical inference (`scripts/build_figures_and_stats.py`, Python `scipy.stats`) computes **95% Wilson CIs** for proportions and **two-sided Fisher exact tests with exact conditional odds-ratio 95% CIs** (`scipy.stats.contingency.odds_ratio`), reporting both **`% of all 96 articles`** and **`% of specified (non-missing) cases`**.

### 2.3 Comparative Statutory Readiness Rubric (10 Criteria — Heuristic Index)
Five legal regimes were scored on **10 objective legislative criteria** (`1.0` = Enacted, `0.5` = Partial/transitional/indirect, `0.0` = Absent). Because equal weighting assigns identical points to provisions of unequal operational impact (e.g., a 2-hour takedown SLA vs. disaggregated reporting), the total score (`Max = 10.0`) is interpreted explicitly as a **heuristic comparative checklist** rather than a cardinal legal-efficacy metric:
- **Bangladesh (`2012–2026`):** *Pornography Control Act 2012* (`s.8(1)–(6)`), *Evidence (Amendment) Act 2022* (`ss.3, 45, 65A–65B, 81A, 90A`), *Cyber Security Ordinance 2025* (replacing *CSA 2023* — noting that repealed *CSA 2023 s.25* speech clauses were omitted in the gazetted 2025 Ordinance while TF-GBV definitions and *Section 8* Bangladesh Telecommunication Regulatory Commission [BTRC] / National Cyber Security Agency [NCSA] blocking powers evolved through `2026`).
- **India:** *IT Act 2000* (`ss.66C, 66D, 66E, 67, 67A, 67B, 79`), *Bharatiya Nyaya Sanhita (BNS) 2023* (`ss.77, 79, 356`), and *IT (Intermediary Guidelines) Amendment Rules, 2026* (`G.S.R. 120(E)`, notified **10 Feb 2026**, effective **20 Feb 2026**: **`2-hour`** NCII/deepfake takedown rule; **`3-hour`** government/court orders).
- **United Kingdom:** *Online Safety Act 2023* (`s.188`, inserting `s.66B` Sexual Offences Act 2003; Ofcom) + *Data (Use and Access) Act 2025* (**`s.138`**, inserting **`ss.66E–66F`** Sexual Offences Act 2003 criminalising **creating and requesting** purported intimate images even if never shared).
- **Australia:** *Online Safety Act 2021* (eSafety Commissioner) + *Criminal Code Amendment (Deepfake Sexual Material) Act 2024* (**Act No. 78, 2024**).
- **European Union:** *Digital Services Act (2022)* + *Directive (EU) 2024/1385* (14 May 2024; combating violence against women & cyberviolence) + *EU AI Act Art.50*.

### 2.4 Computational and AI-Assisted Research Tools (Methodological Disclosure)
Per Elsevier's separation of *research-process* and *writing-process* AI disclosures, data extraction, deduplication, statistical testing (`scipy.stats`), and figure plotting (`matplotlib`) were executed deterministically in Python (`scripts/extract_anonymised_ncii.py`, `scripts/build_figures_and_stats.py`) rather than via black-box LLM coding. Google Gemini assisted with script drafting, bilingual regex debugging, and initial statutory discovery; all script outputs, Bengali word-boundary triggers, statutory references, bibliographic fields (verified via Crossref API), and aggregate figures were reviewed by the author. **All four figures are programmatic `matplotlib` plots; no generative AI imagery or altered primary research images were used.**

---

## 3. Results

### 3.1 Normalised Trends, AI-Deepfake Emergence & Diffusion Lag (RQ1)
Screening `1,964` unique articles yielded **`143` relevant records**: **`96` incident articles** and **`47` commentary/explainer pieces** (`21` non-sexual political/macro deepfakes excluded). Five outlets produced all `96` incident articles (`Jagonews24`: `45`, `Dhaka Post`: `33`, `Risingbd`: `13`, `The Daily Star`: `3`, `The Business Standard`: `2`), while **`Dhaka Tribune` (`52` articles) yielded `0`**.

`[FIGURE_1_EMERGENCE]`

Normalising against annual archive volume (Figure 1, dashed green line) reverses the naive raw-count impression: although raw counts fell from `24` (`2021`) to `8` (`2025`) and `11` (`2026`), **`2026` (`11/175 = 6.29%`) recorded the second-highest incident rate per 100 cybercrime articles in the 9-year series**, behind only `2021` (`24/333 = 7.21%`). Explicit **AI-deepfake incidents rose significantly after 2022:** `0/51` (`0.0%`) in `2018–2022` vs. **`8/45` (`17.8%`) in `2023–2026`** (exact conditional **`OR = ∞`, 95% CI lower bound `2.16`, Fisher `p = 0.00163`**).

Denominator-adjusted language comparison confirms two distinct distortions:
1. **Substantial vernacular reporting concentration:** **`91/1,494` (`6.09%`)** of Bengali cybercrime articles reported NCII/sextortion incidents, versus only **`5/470` (`1.06%`)** of English articles—a **`5.73×` higher rate** (exact conditional **`OR = 6.03`, 95% CI `2.47–19.13`, `p < 0.0001`**).
2. **A 2-year English-to-Bengali AI-deepfake diffusion lag:** Across all years, `4/5` (`80.0%`) English incident articles vs. `4/91` (`4.4%`) Bengali articles involved AI deepfakes (exact conditional **`OR = 74.14`, 95% CI `5.85–4,324.64`, `p = 0.0001`**). Restricting to the **unconfounded `2023–2026` era only**, **`4/4` (`100%`)** of English cases (all from `2023–2024`) vs. **`4/41` (`9.8%`)** of Bengali cases (appearing only in `2025–2026`) involved AI deepfakes (exact conditional **`OR = ∞`, 95% CI lower bound `4.11`, `p = 0.00047`**).

#### Table 1. Summary Profile of Anonymised Bangladeshi NCII, Sextortion & Deepfake Incident Articles (`n = 96`, `2018–2026`)
| Dimension | Category / Indicator | *n* (`%` of all `96`) | `%` of Specified / Statistical Note |
| :--- | :--- | :---: | :--- |
| **Source language** | Bengali (`bn`) / English (`en`) | `91` (`94.8%`) / `5` (`5.2%`) | Rate: `6.09%` BN vs. `1.06%` EN (`OR = 6.03`, CI `2.47–19.13`) |
| **Media type** | Non-synthetic / unspecified intimate | `79` (`82.3%`) | Baseline mass sextortion/NCII |
| | Morphed / edited fake | `9` (`9.4%`) | Superimposed/edited imagery |
| | AI deepfake | `8` (`8.3%`) | `0/51` (`2018–22`) vs. `8/45` (`2023–26`; `p = 0.00163`) |
| **Offence subtype** | Sextortion / blackmail | `60` (`62.5%`) | Coercion / money / silence threats |
| | Non-consensual intimate sharing | `26` (`27.1%`) | Leak/circulation without extortion cue |
| | Synthetic NCII / abuse | `10` (`10.4%`) | Fake-imagery abuse without ransom cue |
| **Victim gender** | Female (`30` unspec. = `31.2%`) | `63` (`65.6%`) | **`95.5%` of specified** (`63/66`; male `2`, mixed `1`) |
| **Offender link** | Known/intimate partner (`53` unspec. = `55.2%`) | `36` (`37.5%`) | **`83.7%` of specified** (`36/43`; stranger `3`, unclear `4`) |
| **Primary platform** | Facebook / Messenger (`31` unspec. = `32.3%`) | `50` (`52.1%`) | **`76.9%` of specified** (`50/65`) |
| **District** | Dhaka (`40` unspec. = `41.7%`) | `15` (`15.6%`) | **`26.8%` of specified** (`15/56`; Rajshahi `6`, Barishal `5`, Rangpur `5`) |
| **Vulnerability** | Student cue / Minor cue | `42` (`43.8%`) / `13` (`13.5%`) | 95% CI: `34.3–53.7%` / `8.1–21.8%` |
| **Severe harm** | Suicide / self-harm mentioned | **`8` (`8.3%`)** | 95% CI: `4.3–15.6%` |

### 3.2 Platform Concentration, Justice Pipeline & Post-Launch PCSW Invisibility (RQ2)
After Facebook/Messenger (`50/96` = `52.1%`; `76.9%` of specified), encrypted messaging (`WhatsApp / IMO / Telegram`: `5`, `5.2%`), `Instagram / TikTok / Snapchat` (`4`, `4.2%`), and `YouTube` (`3`, `3.1%`) appeared most often.

`[FIGURE_2_PROFILE]`

News reporting exhibits heavy **intake police-action bias** (`77/96 = 80.2%` case or General Diary [GD] filed; `73/96 = 76.0%` arrest reported; `28/96 = 29.2%` Criminal Investigation Department [CID] / Cyber Police), whereas **downstream judicial outcomes** (`14/96 = 14.6%`, CI `8.9–23.0%`) appear rarely. Fisher exact tests comparing **synthetic (`n = 17`) vs. non-synthetic (`n = 79`)** articles showed no significant difference in arrests (`13/17` vs. `60/79`, `OR = 1.03`, CI `0.27–4.85`, `p = 1.00`), minor cues (`OR = 1.47`, `p = 0.70`), student cues (`OR = 0.65`, `p = 0.59`), or suicide mentions (`OR = 0.65`, `p = 1.00`); case-filing cues were non-significantly lower in synthetic cases (`11/17` vs. `66/79`, `OR = 0.37`, CI `0.10–1.43`, `p = 0.096`).

Two stark **institutional and evidentiary blind spots** registered `0.0%` visibility:
1. **Post-launch `PCSW` (`01320-000888`) invisibility:** Excluding pre-launch `2018–2020` articles (`n = 12`), **`0 / 84` (`0.0%`, 95% Wilson CI `0.0–4.4%`)** eligible `2021–2026` incident articles mentioned PCSW—despite official BSS/Police HQ figures showing **`9,117` complaints in 2024 alone** (`mean = 759.8/month`, peaking at **`979`** in September 2024; `60,808+` women reached cumulatively by Sept 2024).
2. **Evidentiary-law invisibility:** **`0 / 96` (`0.0%`, 95% CI `0.0–3.8%`)** referenced the **Evidence (Amendment) Act 2022** (`s.65B`), while citations skewed toward *DSA 2018* (`17`, `17.7%`) and *Pornography Control Act 2012* (`7`, `7.3%`), with only `1` citing *CSA 2023* and `1` citing *CSO 2025*.

`[FIGURE_3_PCSW]`

### 3.3 Cross-Jurisdictional Statutory Readiness Gap (RQ3)
Table 2 and Figure 4 compare Bangladesh (`2012–2026`) against four benchmark jurisdictions on the heuristic 10-criterion checklist.

`[FIGURE_4_STATUTORY]`

#### Table 2. Comparative Statutory Readiness Summary (*Heuristic Checklist, Max = 10.0*)
| Jurisdiction | Score | Core Strengths | Critical Remaining Gaps |
| :--- | :---: | :--- | :--- |
| **Bangladesh (`2012–2026`)** | **`5.0 / 10`** | *PCA 2012 s.8* minor/distribution penalties; *Evidence Act 2022* (`s.65B`); evolving *CSO 2025* TF-GBV focus | **No victim-triggered takedown SLA** (`0`); **no independent eSafety regulator** (`0`); **no synthetic-media labelling duty** (`0`); weak media anonymity & `s.65B` deepfake forensics |
| **India (`IT / BNS / 2026`)** | `8.0 / 10` | **`G.S.R. 120(E)` (10 Feb 2026): 2-hour NCII/deepfake takedown** + synthetically generated information (SGI) labelling; *IT Act ss.66E/67A*; *BNS ss.77/79* | No independent eSafety Commissioner; partial standalone deepfake-creation offence |
| **United Kingdom (`2023–2025`)** | `9.0 / 10` | *OSA 2023 s.188* (`s.66B` sharing/threats); *DUAA 2025 s.138* (**`ss.66E–66F` creating/requesting** deepfakes) | Partial universal deepfake watermark mandate; sextortion relies on combined offences |
| **Australia (`2021–2024`)** | `9.5 / 10` | Independent **eSafety Commissioner** removal notices; *Criminal Code Amendment Act No. 78, 2024* | Voluntary industry codes for universal synthetic-media watermarking |
| **EU (`DSA / Dir. 2024/1385`)** | `10.0 / 10` | Mandatory NCII/deepfake criminalisation (*Dir. 2024/1385*, 14 May 2024); *DSA* trusted flaggers; *AI Act Art.50* | Cross-member-state implementation latency |

---

## 4. Discussion and Policy Recommendations

### 4.1 Reconciling Language Diffusion, Police Intake & Structural Lag
Two methodological and policy realities emerge. **First, English-only monitoring distorts both volume and chronology:** even after normalising denominators, Bengali articles record **`5.73×` higher** NCII/sextortion rates (`6.09%` vs. `1.06%`), while English reporting captured AI deepfakes two years earlier (`2023–2024` vs. `2025–2026`). **Second, Bangladesh's crime desk routinely covers arrests (`76.0%`) yet omits survivor-support channels (`0/84` post-launch PCSW mentions)**—forfeiting vital public-health signposting in a domain where **`8.3%`** of articles mention suicide or self-harm.

Complementing **Ferdous's (2026)** qualitative account of Bangladeshi survivors navigating silence and institutional friction, our heuristic audit highlights a **`5.0/10.0` statutory readiness lag**. Notably, **India's February 2026 `2-hour` rule (`G.S.R. 120(E)`)** and the **UK's `DUAA 2025 s.138` (`ss.66E–66F`)** prove that common-law jurisdictions can decouple *rapid victim-triggered takedowns* and *standalone deepfake-creation offences* from speech-chilling national-security censorship.

### 4.2 Five Actionable Reforms for Bangladesh
1. **Enact a victim-triggered `2–24 hour` NCII/deepfake takedown service-level agreement (SLA)**, strictly decoupled from *Section 8* executive/BTRC blocking powers.
2. **Establish an independent, victim-facing Online Safety Commissioner** (modelled on Australia's eSafety Commissioner) with Bangla-language portal intake and administrative removal notices.
3. **Codify a standalone deepfake intimate-image creation/solicitation offence** (modelled on UK *DUAA 2025 s.138* / *ss.66E–66F* and Australia's *Act No. 78, 2024*) plus an unambiguous statutory sextortion definition.
4. **Operationalise `Evidence (Amendment) Act 2022` (`s.65B`) for AI media** via CID digital-forensics certification templates and magistrate training.
5. **Embed helpline signposting & disaggregated PCSW transparency:** press guidance appending **`999` / `109` / PCSW `01320-000888` / `stopncii.org`** to every NCII/sextortion news article, plus quarterly PCSW reports disaggregated by AI deepfake vs. non-synthetic NCII and platform turnaround times.

### 4.3 Limitations
News-reported articles capture editorial and police-intake selection bias rather than population prevalence. Our unit of analysis is the *article* (`n = 96`): `2` same-year duplicate-amount pairs (`BDT 1,318,540` and `BDT 200,000`) confirm occasional cross-outlet coverage of the same underlying event. Automated rule-based coding lacked dual-human inter-rater reliability (`Cohen's κ`), though trigger-token audits eliminated major Bengali substring traps (`রায়`, `শিশু`) and reconciliation against prior baseline coding (`n = 45`) is transparently disclosed. High item-level missingness (`31.2%–55.2%`) reflects journalistic omission; Table 1 therefore pairs full-corpus and complete-case shares. Finally, the equal-weighted statutory rubric is a heuristic comparative checklist, and final Bangladesh Gazette section numbering across the *CSO 2025 / CSA 2026* transition should be verified directly against printed Gazette copies during peer review.

---

## 5. Conclusion
Using strictly anonymised public news archives (`1,964` articles), official post-launch **PCSW** data (`9,117` complaints in 2024), and a 10-criterion comparative statutory audit, this study documents a **statistically significant post-2022 AI-deepfake surge (`p = 0.00163`)**, a **`5.73×` vernacular reporting concentration** alongside a **2-year English-to-Bengali AI-deepfake diffusion lag**, **`0/84` post-launch PCSW media visibility (`0.0%`, 95% CI `0.0–4.4%`)**, and a **`5.0/10.0` statutory readiness gap**. Enacting apolitical takedown SLAs, independent online-safety regulation, explicit deepfake-creation offences, and forensic `s.65B` capacity offers immediate, evidence-based protection against escalating synthetic abuse in Bangladesh.

---

## CRediT authorship contribution statement
**Ahnaf Akif:** Conceptualisation, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Visualisation, Project administration.

## Funding and Competing Interests
This research received no specific grant from any funding agency. The author declares no competing financial or personal interests.

## Data and Code Availability
All reproducible extraction scripts, statistical tests, figure generators, the comparative statutory matrix (`statutory_rubric_matrix.csv`), and the **strictly anonymised** analytical dataset (`anonymised_bd_ncii_deepfake_cases.csv` — zero names, raw text, or URLs) are archived at `https://github.com/jeet42-byte/bangladesh-cybercrime-research/tree/main/study3b-ncii-news-law-audit`. Raw scraped article bodies remain unpublished to protect victim privacy and publisher copyright.

## Declaration of generative AI and AI-assisted technologies in the writing process
During the preparation of this work the author used Google Gemini in order to improve readability, structure the manuscript, and draft prose sections. After using this tool/service, the author reviewed and edited the content as needed and takes full responsibility for the content of the publication.

---

## References

Aborisade, R. A. (2021). Image-based sexual abuse in a culturally conservative Nigerian society: Female victims’ narratives of psychosocial costs. *Sexuality Research and Social Policy*, 19(1), 220–232. https://doi.org/10.1007/s13178-021-00536-3

Akif, A. (2026). *Synthetic shame and silent victims: A systematic research-gap audit and pre-registered experimental protocol on deepfake sextortion, non-consensual intimate imagery (NCII), and police-reporting barriers in Bangladesh* [Stage-1 Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25614670

Bangladesh Sangbad Sangstha (BSS). (2025). *PCSW received 9,117 cyber harassment complaints in 2024* [Report citing Bangladesh Police HQ; monthly series Jan–Dec 2024; retrieved December 2026]. https://www.bssnews.net/ [Direct article permalink to be confirmed at proof stage].

Birrer, A., & Just, N. (2024). What we know and don’t know about deepfakes: An investigation into the state of the research and regulatory landscape. *New Media & Society*, 27(12), 6819–6838. https://doi.org/10.1177/14614448241253138

Bray, S. D., Johnson, S. D., & Kleinberg, B. (2023). Testing human ability to detect ‘deepfake’ images of human faces. *Journal of Cybersecurity*, 9(1), tyad011. https://doi.org/10.1093/cybsec/tyad011

Commonwealth of Australia. (2024). *Criminal Code Amendment (Deepfake Sexual Material) Act 2024 (No. 78, 2024)*. Federal Register of Legislation. https://www.legislation.gov.au/

European Parliament & Council of the European Union. (2024). *Directive (EU) 2024/1385 of 14 May 2024 on combating violence against women and domestic violence*. Official Journal of the European Union. https://eur-lex.europa.eu/eli/dir/2024/1385/oj

Ferdous, A. (2026). Between silence and the state: Victim-survivors’ justice journeys in cases of image-based abuse and sextortion in Bangladesh. *International Review of Victimology*, Advance online publication. https://doi.org/10.1177/02697580261481849

Flynn, A., Powell, A., Scott, A. J., & Cama, E. J. (2021). Deepfakes and digitally altered imagery abuse: A cross-country exploration of an emerging form of image-based sexual abuse. *The British Journal of Criminology*, 62(6), 1341–1358. https://doi.org/10.1093/bjc/azab111

Gamage, D., Dilki, Shubham, S., Ritu, S. A., Dunstan, D., Joshi, K., & Gunawardana, R. (2026). Deepfakes in the Global South: Understanding stakeholder perceptions, harms, and governance challenges in Sri Lanka, India, and Bangladesh. *Journal of Online Trust and Safety*. https://doi.org/10.54501/jots.v3i3.319

Government of Bangladesh. (2012). *Pornography Control Act, 2012 (Act No. IX of 2012)*. Ministry of Law, Justice and Parliamentary Affairs.

Government of Bangladesh. (2022). *Evidence (Amendment) Act, 2022*. Ministry of Law, Justice and Parliamentary Affairs.

Government of Bangladesh. (2025). *Cyber Security Ordinance, 2025* (repealing *Cyber Security Act, 2023*). Bangladesh Gazette.

Henry, N., & Beard, G. (2024). Image-based sexual abuse perpetration: A scoping review. *Trauma, Violence, & Abuse*, 25(5), 3981–3998. https://doi.org/10.1177/15248380241266137

Henry, N., McGlynn, C., Flynn, A., Johnson, K., Powell, A., & Scott, A. J. (2020). *Image-based sexual abuse: A study on the causes and consequences of non-consensual nude or sexual imagery*. Routledge. https://doi.org/10.4324/9781351135153

Islam, M. R., Towhid, M. I. I., Salwa, M., Tasnim, A. F., Mroy, W. W., Khan, M. M. H., & Haque, M. A. (2023). Factors contributing to online child sexual abuse in Bangladesh: A qualitative inquiry. *F1000Research*, 12, 1364. https://doi.org/10.12688/f1000research.141568.3

Ministry of Electronics and Information Technology (MeitY), Government of India. (2026). *Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Amendment Rules, 2026* [Gazette Notification G.S.R. 120(E), 10 February 2026; effective 20 February 2026].

Parliament of India. (2023). *Bharatiya Nyaya Sanhita, 2023 (Act No. 45 of 2023)*. Gazette of India.

Parliament of the United Kingdom. (2023). *Online Safety Act 2023* (c. 50, s. 188). https://www.legislation.gov.uk/ukpga/2023/50

Parliament of the United Kingdom. (2025). *Data (Use and Access) Act 2025* (s. 138, inserting ss. 66E–66F Sexual Offences Act 2003). https://www.legislation.gov.uk/

Powell, A., Henry, N., Flynn, A., & Scott, A. J. (2018). Image-based sexual abuse: The extent, nature, and predictors of perpetration in a community sample of Australian residents. *Computers in Human Behavior*, 92, 393–402. https://doi.org/10.1016/j.chb.2018.11.009

Ray, A., & Henry, N. (2024). Sextortion: A scoping review. *Trauma, Violence, & Abuse*, 26(1), 138–155. https://doi.org/10.1177/15248380241277271

Salwa, M., Islam, M. R., Towhid, M. I. I., Tasnim, A. F., Khan, M. M. H., & Haque, M. A. (2025). Online child sexual abuse: A convergent parallel mixed-method exploration among Bangladeshi youth. *BMJ Open*, 15(5), e091042. https://doi.org/10.1136/bmjopen-2024-091042

Sheikh, M. M. R., & Rogers, M. M. (2023). Technology-facilitated sexual violence and abuse in low and middle-income countries: A scoping review. *Trauma, Violence, & Abuse*, 25(2), 1614–1629. https://doi.org/10.1177/15248380231191189

Sultana, S., Saha, P., Nowsher, N., Ritu, S. A., Sultana, Z., Ahmed, S. I., & Haque, S. M. T. (2026). Perception of deepfakes among Bangladeshi women. *Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA)*. https://doi.org/10.1145/3772363.3798586

Tiwari, K., Walia, A., & Kamboj, M. (2025). Queering Beijing+30 in the digital age: Addressing technology-facilitated gender-based violence against queer communities in South Asia by One Future Collective. *Gender & Development*, 33(3), 775–796. https://doi.org/10.1080/13552074.2025.2580700
