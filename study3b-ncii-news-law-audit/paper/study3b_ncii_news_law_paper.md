# From Moral Panic to Statutory Lag: A Bilingual Archival Analysis of Deepfake, Non-Consensual Intimate Imagery (NCII), and Sextortion Cases and Legal Reform Gaps in Bangladesh (2018–2026)

**Article Type:** Original Empirical Research & Comparative Legal Audit *(Zero human-subjects survey; secondary anonymised public news + official police statistics + statutory benchmarking)*  
**Version:** `1.0` (`27 December 2026`)  
**Target Journals:** *International Journal of Law, Crime and Justice* (Q2, Elsevier hybrid \$0 route) · *Computer Law & Security Review* (Q1) · *Victims & Offenders* (Q1) · *International Review of Victimology* (Q1, SAGE hybrid \$0 route)  
**Companion Stage-1 Gap Audit & Protocol:** `https://doi.org/10.5281/zenodo.25614670`

**Author:** Ahnaf Akif^a,b,\*^  
^a^ University of Dhaka, Dhaka, Bangladesh  
^b^ United International University (UIU), Dhaka, Bangladesh  
^\*^ Corresponding author. E-mail: `aakif2530023@mscse.uiu.ac.bd` | ORCID: `https://orcid.org/0009-0007-9367-8214`

---

## Highlights
- Bilingual screen of 1,964 BD cybercrime articles yields 96 NCII/sextortion cases.
- AI deepfake cases rose from 0/51 (2018–2022) to 8/45 (2023–2026; p = 0.0016).
- English news misses 94.8% of incidents and over-indexes AI deepfakes (OR = 87.0).
- Zero of 96 news cases cite PCSW despite 9,117 official complaints logged in 2024.
- Bangladesh scores 5.0/10 on a comparative NCII/deepfake statutory readiness rubric.

---

## Abstract

**Background:** Artificial-intelligence-generated deepfake imagery, sextortion, and non-consensual intimate imagery (NCII) represent rapidly escalating forms of technology-facilitated gender-based violence (TF-GBV). Our companion systematic PRISMA-ScR gap audit (`1,071` included records; `10.5281/zenodo.25614670`) revealed acute empirical, methodological, and quality gaps in Bangladesh—with zero randomised causal experiments and only `6/37` (`16.2%`) local studies in verified Scopus Q1/Q2 journals. Because population-level human surveys face prolonged ethics and recruitment barriers, rigorous secondary empirical benchmarks using public archival and statutory data are urgently needed.  
**Methods:** We performed a bilingual (`Bangla` and `English`) computational extraction, deduplication, precision audit, and strict anonymisation (zero names, URLs, or identifying text exported) across `1,964` unique Bangladeshi cybercrime news articles (`2018–2026`) from six major national outlets (`Dhaka Post`, `Jagonews24`, `Risingbd`, `The Business Standard`, `The Daily Star`, `Dhaka Tribune`). We triangulated extracted case profiles against official **Police Cyber Support for Women (PCSW)** 2024 monthly complaint counts (`N = 9,117`, reported via Bangladesh Sangbad Sangstha / Bangladesh Police HQ) and scored Bangladesh's statutory framework (`2012–2026`) against **India**, the **United Kingdom**, **Australia**, and the **European Union** on a 10-point NCII and deepfake legislative readiness rubric.  
**Results:** Screening yielded **`143` relevant records** (`96` anonymised incident cases; `47` commentary/policy explainers; `21` non-sexual political/macro deepfakes excluded). Three empirical findings stand out. First, **AI deepfake emergence is statistically significant:** explicit AI deepfake incidents rose from **`0/51` (`0.0%`) in `2018–2022`** to **`8/45` (`17.8%`) in `2023–2026`** (Fisher exact `p = 0.0016`), alongside `9` morphed/edited fakes. Second, **English-only monitoring severely distorts the evidence base:** **`91/96` (`94.8%`)** of incident cases appeared in **Bengali-language** outlets, while English outlets disproportionately featured AI deepfakes (`4/5` = `80.0%` vs. `4/91` = `4.4%`; **`OR = 87.0`, `p = 0.0001`**). Third, **acute institutional and evidentiary invisibility persists:** **`0/96` (`0.0%`, 95% Wilson CI `0.0–3.8%`)** of incident reports mentioned **PCSW (`01320-000888`)** despite PCSW logging **`9,117` complaints in 2024 alone** (`mean = 759.8/month`, peaking at `979` in September 2024), and **`0/96`** cited the **Evidence (Amendment) Act 2022** (`s.65B`). Harm severity is substantial: `63/96` (`65.6%`) involved female victims, `42/96` (`43.8%`) student cues, `13/96` (`13.5%`) minor cues, `36/96` (`37.5%`) known or intimate-partner offenders, and **`8/96` (`8.3%`)** suicide/self-harm. On the 10-point statutory readiness rubric, **Bangladesh scores `5.0/10.0`**, trailing **India (`8.0/10.0`, including its February 2026 2-hour NCII/deepfake takedown rule)**, the **UK (`9.0/10.0`)**, **Australia (`9.5/10.0`)**, and the **EU (`10.0/10.0`)**.  
**Conclusion:** Bangladesh urgently requires a victim-triggered statutory platform takedown SLA (`2–24 hours`), an independent victim-facing online-safety regulator modelled on Australia's eSafety Commissioner, explicit deepfake-creation criminalisation separated from speech-chilling clauses, forensic `s.65B` capacity for AI media, and systematic public visibility of PCSW reporting channels.

**Keywords:** deepfake; non-consensual intimate imagery; sextortion; TF-GBV; bilingual news analysis; statutory audit; platform takedown; Bangladesh

---

## 1. Introduction

Non-consensual intimate imagery (NCII), sextortion, and AI-synthesised sexual deepfakes inflict devastating psychological, reputational, and life-threatening harms globally (Powell et al., 2018; Henry et al., 2020; Flynn et al., 2021; Ray & Henry, 2024). As generative media tools lower barriers to producing convincing synthetic intimate imagery—while human visual detection remains unreliable (Bray et al., 2023)—offenders can extort victims without ever acquiring authentic private photographs. In culturally conservative South Asian contexts, honour-linked shame, family stigma, and institutional distrust suppress formal justice-seeking (Aborisade, 2021; Sheikh & Rogers, 2023; Ferdous, 2026).

In our companion systematic PRISMA-ScR gap audit (`1,774` identified → `1,071` included records across `595` venues; Akif, 2026, `10.5281/zenodo.25614670`), we documented that only **`2/37` (`5.4%`)** Bangladeshi studies centred `deepfake_ncii_or_sextortion` (vs. `29.7%` globally), only **`6/37` (`16.2%`)** appeared in verified Scopus/SCImago Q1/Q2 journals, and **`0/37`** conducted randomised experiments on NCII reporting. Recent high-quality Bangladeshi scholarship provides crucial qualitative and youth-focused insights—including victim-survivors' justice journeys (Ferdous, 2026), online child sexual abuse (Islam et al., 2023; Salwa et al., 2025), queer TF-GBV across South Asia (Tiwari et al., 2025), and perceptions of deepfakes among Bangladeshi women (Sultana et al., 2026; Gamage et al., 2026). Yet **no peer-reviewed quantitative study has combined bilingual (`Bangla` + `English`) Bangladeshi incident archives (`2018–2026`), official PCSW monthly police statistics, and an updated `2026` cross-jurisdictional statutory readiness audit** capturing recent regional shifts such as India's February 2026 2-hour takedown rule.

This study addresses three research questions using strictly verifiable, zero-PII secondary public data (requiring zero intrusive human-subjects surveys):
- **RQ1 (Trends & Language Bias):** How have reported NCII, sextortion, and AI-deepfake incidents evolved in Bangladeshi news (`2018–2026`), and does English-only monitoring introduce systematic selection bias relative to Bengali-language reporting?
- **RQ2 (Harm, Platform & Justice Profile):** Which platforms, victim-offender relationships, harm markers (including suicide/self-harm), and legal/institutional pathways (`PCSW`, `CID`, `DSA 2018`, `Pornography Control Act 2012`, `Evidence Act 2022`) appear in reported cases—and how does media visibility compare with official **PCSW** complaint volume?
- **RQ3 (Comparative Statutory Gap):** Where does Bangladesh's evolving legal regime (`2012–2026`) stand against **India**, the **UK**, **Australia**, and the **EU** on 10 objective NCII and deepfake governance criteria?

---

## 2. Data and Methods

### 2.1 Bilingual Public News Corpus & Strict Anonymisation
We analysed a deduplicated local archive of **`1,964` unique Bangladeshi cybercrime news articles** (`1,965` raw records, `2018–2026`) spanning six major national outlets: **`Jagonews24`** (`709`), **`Dhaka Post`** (`724`), **`The Business Standard`** (`249`), **`The Daily Star`** (`169`), **`Risingbd`** (`62`), and **`Dhaka Tribune`** (`52`).

A deterministic bilingual (`Bangla` + `English`) extraction script (`scripts/extract_anonymised_ncii.py`) screened titles and bodies for four core constructs: (i) **AI deepfakes** (`deepfake`, `AI-generated`/`face-swap`/`ডিপফেক`/`এআই` + intimate/obscene/edited media cues); (ii) **morphed/edited fake imagery** (`morphed`/`সুপারইম্পোজ`/`ছবি এডিট` + intimate/obscene cues); (iii) **sextortion / intimate blackmail** (`sextortion`/`blackmail`/`ব্ল্যাকমেইল` + intimate/private/video/photo cues); and (iv) **non-consensual intimate imagery** (`revenge porn`/`intimate`/`nude`/`অন্তরঙ্গ`/`গোপন`/`অশ্লীল` + photo/video/footage cues), reconciled with prior `sextortion_image_abuse` labels (`n = 16`). Purely political, electoral, or macro-AI deepfake articles without sexual, blackmail, or harassment elements (`n = 21`) were excluded. Articles were separated into **`incident_case`** (`n = 96`; explicit case/victim/arrest/complaint/lawsuit/harm cues) vs. **`commentary_or_explainer`** (`n = 47`).

**Precision audit (false-positive removal):** Automated trigger-token inspection caught two Bengali substring traps in an initial pass: `রায়` ("verdict") matched inside `করায়`/`প্রায়`/`রায়হান` (inflating tribunal hits from `14` to `55`), and `শিশু` ("child") matched inside statutory titles (`নারী ও শিশু নির্যাতন দমন আইন`, inflating minor cues from `13` to `25`). Tight word-boundary regexes resolved both errors prior to analysis (`কারাদণ্ড`: `8`, `রায়`: `3`, `সাইবার ট্রাইব্যুনাল`: `2`, `যাবজ্জীবন`: `1`). All suicide-harm cues (`আত্মহত্যা`: `7`, `গলায় ফাঁস`: `1`) and deepfake trigger tokens (`ডিপফেক`, `deepfake`, `face-swap`, `এআইয়ের বানানো ভিডিও`, etc.) were audited identically.

**Strict privacy & ethics guarantee:** Following AoIR 3.0 and secondary-data criminology standards, the exported analytical dataset (`data/anonymised_bd_ncii_deepfake_cases.csv`) contains **zero victim names, zero suspect names, zero raw text/quotes, zero phone numbers, and zero article URLs**—only SHA-256 hash IDs (`BD_...`) and structured categorical indicators.

### 2.2 Official PCSW Triangulation & Statistical Tests
To benchmark media visibility against administrative demand, we incorporated **official Bangladesh Police Cyber Support for Women (PCSW; hotline `01320-000888`) 2024 monthly complaint counts** published via Bangladesh Sangbad Sangstha (BSS / Police HQ; `N = 9,117`, plus category shares and cumulative `60,808+` reach reported by September 2024). Statistical inference (`scripts/build_figures_and_stats.py`, Python `scipy.stats`) reports **95% Wilson confidence intervals** for proportions and **two-sided Fisher exact tests** for era (`2018–2022` vs. `2023–2026`), language (`English` vs. `Bengali`), and synthetic-vs.-non-synthetic comparisons.

### 2.3 Comparative Statutory Readiness Rubric (10 Criteria)
We evaluated five legal regimes on **10 objective legislative criteria** scored `1.0` (**Enacted**), `0.5` (**Partial / transitional / indirect**), or `0.0` (**Absent**), anchored in primary statutory provisions and official 2025–2026 regulatory notifications:
- **Bangladesh (`2012–2026`):** *Pornography Control Act 2012* (`s.8(1)–(6)`), *Evidence (Amendment) Act 2022* (`ss.3, 45, 65A–65B, 81A, 90A`), *Cyber Security Ordinance 2025* (replacing *CSA 2023* — noting transparently that the old *CSA 2023 s.25* speech clause was repealed in the gazetted 2025 Ordinance while draft/companion TF-GBV definitions and *Section 8* BTRC/NCSA blocking powers evolved through `2026`).
- **India:** *IT Act 2000* (`ss.66C, 66D, 66E, 67, 67A, 67B, 79`), *Bharatiya Nyaya Sanhita (BNS) 2023* (`ss.77, 79, 356`), *IT (Intermediary Guidelines) Amendment Rules* (`G.S.R. 120(E)`, notified **`10 February 2026`**, effective **`20 February 2026`**, cutting NCII/deepfake takedowns to **`2 hours`** and government/court orders to **`3 hours`**).
- **United Kingdom:** *Online Safety Act 2023* (Ofcom) + *Data (Use and Access) Act 2025* (criminalising creating/requesting intimate deepfakes).
- **Australia:** *Online Safety Act 2021* (eSafety Commissioner) + *Criminal Code Amendment (Deepfake Sexual Material) Act 2024*.
- **European Union:** *Digital Services Act (2022)* + *Directive (EU) 2024/1385* (violence against women & cyberviolence) + *EU AI Act Art.50*.

---

## 3. Results

### 3.1 Temporal Trajectory, AI-Deepfake Emergence & Language Bias (RQ1)
Screening `1,964` unique Bangladeshi articles yielded **`143` relevant records**: **`96` anonymised incident cases** and **`47` commentary/explainer pieces** (after excluding `21` non-sexual political/macro deepfake articles). Table 1 summarises core distributions.

`[FIGURE_1_EMERGENCE]`

Explicit **AI-deepfake incidents surged significantly after 2022:** `0 / 51` (`0.0%`) incident cases in `2018–2022` involved AI deepfakes, compared with **`8 / 45` (`17.8%`) in `2023–2026`** (**two-sided Fisher exact `p = 0.00163`**). Morphed/edited fakes accounted for a further `9` cases (`9.4%`), yielding **`17 / 96` (`17.7%`)** synthetic/manipulated-media incidents overall.

Critically, **language-selection bias is extreme:** **`91 / 96` (`94.8%`)** of incident cases came from **Bengali-language** outlets (`Jagonews24`: `71` total matched, `Dhaka Post`: `46`, `Risingbd`: `13`), whereas English outlets contributed only **`5 / 96` (`5.2%`)** incidents (`The Business Standard`: `8` matched, `The Daily Star`: `4`, `Dhaka Tribune`: `1`). Yet **`4 / 5` (`80.0%`)** of English incident reports involved **AI deepfakes**, versus only **`4 / 91` (`4.4%`)** of Bengali reports (**Fisher exact `OR = 87.0`, `p = 0.0001`**). English-only monitoring therefore misses nearly **95%** of reported Bangladeshi NCII/sextortion cases while drastically inflating the apparent share of novel AI deepfakes.

#### Table 1. Summary Profile of Anonymised Bangladeshi NCII, Sextortion & Deepfake Cases (`n = 96`, `2018–2026`)
| Dimension | Category / Indicator | *n* (`%`) | 95% Wilson CI / Statistical Note |
| :--- | :--- | :---: | :--- |
| **Source language** | Bengali (`bn`) / English (`en`) | `91` (`94.8%`) / `5` (`5.2%`) | AI deepfake: `80.0%` EN vs `4.4%` BN (`OR = 87.0`, `p = 0.0001`) |
| **Media type** | Non-synthetic / unspecified intimate | `79` (`82.3%`) | Baseline mass sextortion/NCII |
| | Morphed / edited fake | `9` (`9.4%`) | Photoshop/superimposed imagery |
| | AI deepfake | `8` (`8.3%`) | `0/51` (`2018–2022`) vs `8/45` (`2023–2026`, `p = 0.0016`) |
| **Offense subtype** | Sextortion / blackmail | `60` (`62.5%`) | Coercion / money / silence threats |
| | Non-consensual intimate sharing | `26` (`27.1%`) | Leak / circulation without extortion cue |
| | Synthetic NCII / abuse | `10` (`10.4%`) | Fake-imagery abuse w/o explicit ransom |
| **Victim gender** | Female / Unspecified / Male / Mixed | `63` (`65.6%`) / `30` / `2` / `1` | Heavily gendered victimisation |
| **Offender link** | Known / intimate partner vs. Stranger/fake | `36` (`37.5%`) vs. `3` (`3.1%`) | `53` unspecified; `4` unclear/both |
| **Vulnerability** | Student cue / Minor cue | `42` (`43.8%`) / `13` (`13.5%`) | CI: `34.3–53.7%` / `8.1–21.8%` |
| **Severe harm** | Suicide / self-harm mentioned | **`8` (`8.3%`)** | CI: `4.3–15.6%` |

*(Top identified districts outside `40` unspecified: `Dhaka` `15`, `Rajshahi` `6`, `Barishal` `5`, `Rangpur` `5`, `Chattogram` `4`, `Noakhali` `3`, `Narayanganj` `3`, `Satkhira` `2`.)*

### 3.2 Platform Concentration, Justice Pipeline & PCSW Invisibility (RQ2)
**Facebook / Messenger** dominated identifiable platforms (`50 / 96` = `52.1%` after combining `facebook_messenger` and v1 `facebook` tags), followed by unspecified platforms (`31`, `32.3%`), encrypted messaging (`WhatsApp / IMO / Telegram`: `5`, `5.2%`), `Instagram / TikTok / Snapchat` (`4`, `4.2%`), and `YouTube` (`3`, `3.1%`).

`[FIGURE_2_PROFILE]`

News reporting exhibits heavy **police-action selection bias** at intake (`77/96` = `80.2%` report a case/GD filed; `73/96` = `76.0%` report an arrest; `28/96` = `29.2%` involve `CID`/Cyber Police), while **downstream judicial outcomes** (`tribunal_or_verdict`: `14/96` = `14.6%`, CI `8.9–23.0%`) appear far less frequently. In Fisher exact tests comparing **synthetic (`n = 17`) vs. non-synthetic (`n = 79`)** cases, arrest rates did not differ significantly (`13/17` vs. `60/79`, `OR = 1.03`, `p = 1.00`), nor did minor cues (`3/17` vs. `10/79`, `p = 0.70`) or suicide mentions (`1/17` vs. `7/79`, `p = 1.00`); case-filing cues were marginally lower in synthetic cases (`11/17` vs. `66/79`, `OR = 0.36`, `p = 0.096`).

Most strikingly, **two institutional and legal blind spots showed `0.0%` media visibility:**
1. **`PCSW` (`01320-000888`) invisibility:** **`0 / 96` (`0.0%`, 95% Wilson CI `0.0–3.8%`)** incident articles mentioned Police Cyber Support for Women—despite official BSS/Police HQ figures showing **`9,117` complaints received by PCSW in 2024 alone** (`mean = 759.8/month`, peaking at **`979`** in September 2024; `60,808+` women assisted cumulatively by Sept 2024, with ~`41%` doxxing, ~`18%` account hacking/fake profiles, and ~`17%` photo/video blackmail).
2. **Evidentiary-law invisibility:** **`0 / 96` (`0.0%`)** referenced the **Evidence (Amendment) Act 2022** (`s.65B`), whereas statutory citations skewed toward the *DSA 2018* (`17`, `17.7%`) and *Pornography Control Act 2012* (`7`, `7.3%`), with only `1` citing *CSA 2023* and `1` citing *CSO 2025*.

`[FIGURE_3_PCSW]`

### 3.3 Cross-Jurisdictional Statutory Readiness Gap (RQ3)
Table 2 and Figure 4 compare Bangladesh's framework (`2012–2026`) against four benchmark jurisdictions across 10 objective criteria.

`[FIGURE_4_STATUTORY]`

#### Table 2. Comparative Statutory Readiness Summary (`Max = 10.0`)
| Jurisdiction | Score | Core Strengths | Critical Remaining Gaps |
| :--- | :---: | :--- | :--- |
| **Bangladesh (`2012–2026`)** | **`5.0 / 10`** | *PCA 2012 s.8* minor/distribution penalties; *Evidence Act 2022* (`s.65B`); evolving *CSO 2025* TF-GBV focus | **No statutory victim-triggered takedown SLA** (`0`); **no independent eSafety regulator** (`0`); **no synthetic-media labelling duty** (`0`); weak media anonymity & `s.65B` deepfake forensics |
| **India (`IT / BNS / 2026`)** | `8.0 / 10` | **`G.S.R. 120(E)` (10 Feb 2026): 2-hour NCII/deepfake takedown** + SGI labelling; *IT Act ss.66E/67A*; *BNS s.77/79* | No independent eSafety Commissioner; partial standalone deepfake-creation offence |
| **United Kingdom (`2023–2025`)** | `9.0 / 10` | *OSA 2023* Ofcom duties; *DUAA 2025* **criminalises creating/requesting** intimate deepfakes; lifelong anonymity | Partial universal deepfake watermark mandate; sextortion relies on combined blackmail/OSA |
| **Australia (`2021–2024`)** | `9.5 / 10` | Independent **eSafety Commissioner** removal notices; *Criminal Code Amendment (Deepfake Sexual Material) Act 2024* | Voluntary industry codes for universal synthetic-media watermarking |
| **EU (`DSA / Dir. 2024/1385`)** | `10.0 / 10` | Mandatory NCII/deepfake criminalisation (*Dir. 2024/1385*); *DSA* trusted flaggers; *AI Act Art.50* labelling | Cross-member-state implementation latency |

---

## 4. Discussion and Policy Recommendations

### 4.1 Reconciling the "Two Bangladeshes" of Cyber-Gender Violence
Triangulating bilingual news archives against official PCSW statistics exposes two sharply disconnected realities. **First, English-language reporting sees only the tip of the AI iceberg:** researchers or donors relying exclusively on English newspapers miss **`94.8%`** of reported incidents while over-counting AI deepfakes by **`OR = 87.0`**. **Second, Bangladesh's criminal-news ecosystem sees arrests (`76.0%`) but almost never sees survivor-support pathways (`0.0%` PCSW mentions).** Journalists routinely report local police stations and CID arrests, yet omit free, confidential helplines (**`999`**, **`109`**, **PCSW `01320-000888`**) and hash-matching removal tools (`stopncii.org`), forfeiting vital public-health prevention value—especially poignant given **`8.3%`** suicide/self-harm mentions in our corpus.

Our findings complement **Ferdous (2026)**'s qualitative account of Bangladeshi survivors caught "between silence and the state" by quantifying the structural **statutory lag (`5.0/10.0`)** behind that silence. Most urgently, **India's February 2026 amendment (`G.S.R. 120(E)`)** proves that a South Asian democracy can impose **2-hour NCII/deepfake removal mandates** directly on social-media intermediaries. Bangladesh's current reliance on *Section 8* executive/BTRC blocking powers conflates national-security censorship with victim-initiated intimate-image takedowns, leaving survivors without rapid, apolitical relief.

### 4.2 Five Actionable Legal & Operational Reforms for Bangladesh
1. **Enact a victim-triggered `2–24 hour` NCII/deepfake takedown SLA**, strictly decoupled from political speech/BTRC censorship provisions, with administrative penalties for non-compliant platforms.
2. **Establish an independent, victim-facing Online Safety Commissioner** (modelled on Australia's eSafety Commissioner) with statutory removal-notice authority and Bangla-language portal intake—separating rapid takedown from slow criminal trials.
3. **Codify a standalone deepfake intimate-image creation/solicitation offence** (following UK *DUAA 2025* and Australia's `2024` amendment) plus clear statutory definitions of sextortion, ensuring strict procedural clarity post-*CSO 2025*.
4. **Operationalise `Evidence (Amendment) Act 2022` (`s.65B`) for synthetic media** via dedicated CID/police digital-forensics templates and magistrate training so courts do not dismiss genuine victims or misattribute AI-fabricated imagery.
5. **Mandate press-council guidance & disaggregated PCSW reporting:** encourage Bangladeshi crime desks to append **`999` / `109` / PCSW `01320-000888` / `stopncii.org`** to every NCII/sextortion report (as recommended in suicide-prevention journalism), and publish quarterly PCSW data disaggregated by **AI deepfake vs. non-synthetic NCII**, age band, and platform takedown turnaround.

### 4.3 Limitations
News-reported incidents reflect **reporting and editorial selection bias** (the "tip of the iceberg", skewed toward police-logged cases and sensational harms) and do not estimate population prevalence. Rule-based bilingual extraction, though precision-audited for Bengali substring traps (`রায়`, `শিশু`), may miss euphemistic phrasing. Two identical `BDT 1,318,540` amounts in the raw corpus indicate occasional cross-outlet coverage of the same underlying case (`n = 96` articles rather than guaranteed `96` strictly independent events). Statutory scoring reflects enacted/notified frameworks verified as of December 2026; exact final gazette section numbering of *Cyber Security Ordinance 2025 / Act 2026* transitions should be cross-checked directly against Bangladesh Gazette prints during peer review.

---

## 5. Conclusion
Using zero intrusive human surveys and 100% verifiable public data, this study documents three empirical realities defining Bangladesh's deepfake, NCII, and sextortion crisis: a statistically significant post-2022 surge in AI-deepfake cases (`p = 0.0016`), extreme English-language news bias (`OR = 87.0`), and total media invisibility of PCSW (`0/96` vs. `9,117` official 2024 complaints) alongside a `5.0/10.0` statutory readiness gap—now sharply underscored by India's February 2026 2-hour takedown mandate. Implementing victim-centred takedown SLAs, independent online-safety regulation, explicit deepfake-creation laws, and forensic `s.65B` capacity offers Bangladesh immediate, evidence-based protection against escalating synthetic abuse.

---

## Funding and Competing Interests
This research received no specific grant from any funding agency. The author declares no competing financial or personal interests.

## Data and Code Availability
All reproducible extraction scripts, statistical tests, figure generators, the comparative statutory matrix (`statutory_rubric_matrix.csv`), and the **strictly anonymised** analytical dataset (`anonymised_bd_ncii_deepfake_cases.csv` — zero names, raw text, or URLs) are archived at `https://github.com/jeet42-byte/bangladesh-cybercrime-research/tree/main/study3b-ncii-news-law-audit`. Raw scraped article bodies remain unpublished to protect victim privacy and publisher copyright.

## Declaration of generative AI and AI-assisted technologies in the writing process
During the preparation of this work the author used Google Gemini in order to assist with Python extraction/statistical/plotting scripts, bilingual regex debugging, statutory synthesis checks, and manuscript drafting. After using this tool/service, the author reviewed and edited the content as needed (including auditing regex triggers for Bengali substring errors and verifying zero PII export) and takes full responsibility for the content of the publication.

---

## References

Aborisade, R. A. (2021). Image-based sexual abuse in a culturally conservative Nigerian society: Female victims’ narratives of psychosocial costs. *Sexuality Research and Social Policy*. https://doi.org/10.1007/s13178-021-00536-3

Akif, A. (2026). *Synthetic shame and silent victims: A systematic research-gap audit and pre-registered experimental protocol on deepfake sextortion, non-consensual intimate imagery (NCII), and police-reporting barriers in Bangladesh* [Stage-1 Preprint]. Zenodo. https://doi.org/10.5281/zenodo.25614670

Bangladesh Sangbad Sangstha (BSS). (2025). *Official 2024 monthly complaint statistics of Police Cyber Support for Women (PCSW)* [News report citing Bangladesh Police HQ; total N = 9,117]. https://www.bssnews.net/

Birrer, A., & Just, N. (2024). What we know and don’t know about deepfakes: An investigation into the state of the research and regulatory landscape. *New Media & Society*. https://doi.org/10.1177/14614448241253138

Bray, S. D., Johnson, S. D., & Kleinberg, B. (2023). Testing human ability to detect ‘deepfake’ images of human faces. *Journal of Cybersecurity*. https://doi.org/10.1093/cybsec/tyad011

Commonwealth of Australia. (2024). *Criminal Code Amendment (Deepfake Sexual Material) Act 2024*. Federal Register of Legislation.

European Parliament & Council of the European Union. (2024). *Directive (EU) 2024/1385 on combating violence against women and domestic violence*. Official Journal of the European Union.

Ferdous, A. (2026). Between silence and the state: Victim-survivors’ justice journeys in cases of image-based abuse and sextortion in Bangladesh. *International Review of Victimology*. https://doi.org/10.1177/02697580261481849

Flynn, A., Powell, A., Scott, A. J., & Cama, E. J. (2021). Deepfakes and digitally altered imagery abuse: A cross-country exploration of an emerging form of image-based sexual abuse. *The British Journal of Criminology*. https://doi.org/10.1093/bjc/azab111

Gamage, D., Dilki, Shubham, S., Ritu, S. A., Dunstan, D., Joshi, K., & Gunawardana, R. (2026). Deepfakes in the Global South: Understanding stakeholder perceptions, harms, and governance challenges in Sri Lanka, India, and Bangladesh. *Journal of Online Trust and Safety*. https://doi.org/10.54501/jots.v3i3.319

Government of Bangladesh. (2012). *Pornography Control Act, 2012 (Act No. IX of 2012)*. Ministry of Law, Justice and Parliamentary Affairs.

Government of Bangladesh. (2022). *Evidence (Amendment) Act, 2022*. Ministry of Law, Justice and Parliamentary Affairs.

Government of Bangladesh. (2025). *Cyber Security Ordinance, 2025* (repealing *Cyber Security Act, 2023*). Bangladesh Gazette.

Henry, N., & Beard, G. (2024). Image-based sexual abuse perpetration: A scoping review. *Trauma, Violence, & Abuse*. https://doi.org/10.1177/15248380241266137

Henry, N., McGlynn, C., Flynn, A., Johnson, K., Powell, A., & Scott, A. J. (2020). *Image-based sexual abuse: A study on the causes and consequences of non-consensual nude or sexual imagery*. Routledge. https://doi.org/10.4324/9781351135153

Islam, M. R., Towhid, M. I. I., Salwa, M., Tasnim, A. F., Mroy, W. W., Khan, M. M. H., & Haque, M. A. (2023). Factors contributing to online child sexual abuse in Bangladesh: A qualitative inquiry. *F1000Research*. https://doi.org/10.12688/f1000research.141568.3

Ministry of Electronics and Information Technology (MeitY), Government of India. (2026). *Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Amendment Rules, 2026* [Gazette Notification G.S.R. 120(E), 10 February 2026; effective 20 February 2026].

Parliament of India. (2023). *Bharatiya Nyaya Sanhita, 2023 (Act No. 45 of 2023)*. Gazette of India.

Parliament of the United Kingdom. (2023). *Online Safety Act 2023*. UK Public General Acts.

Parliament of the United Kingdom. (2025). *Data (Use and Access) Act 2025*. UK Public General Acts.

Powell, A., Henry, N., Flynn, A., & Scott, A. J. (2018). Image-based sexual abuse: The extent, nature, and predictors of perpetration in a community sample of Australian residents. *Computers in Human Behavior*. https://doi.org/10.1016/j.chb.2018.11.009

Ray, A., & Henry, N. (2024). Sextortion: A scoping review. *Trauma, Violence, & Abuse*. https://doi.org/10.1177/15248380241277271

Salwa, M., Islam, M. R., Towhid, M. I. I., Tasnim, A. F., Khan, M. M. H., & Haque, M. A. (2025). Online child sexual abuse: A convergent parallel mixed-method exploration among Bangladeshi youth. *BMJ Open*. https://doi.org/10.1136/bmjopen-2024-091042

Sheikh, M. M. R., & Rogers, M. M. (2023). Technology-facilitated sexual violence and abuse in low and middle-income countries: A scoping review. *Trauma, Violence, & Abuse*. https://doi.org/10.1177/15248380231191189

Sultana, S., Saha, P., Nowsher, N., Ritu, S. A., Sultana, Z., Ahmed, S. I., & Haque, S. M. T. (2026). Perception of deepfakes among Bangladeshi women. *Extended Abstracts of the CHI Conference on Human Factors in Computing Systems (CHI EA)*. https://doi.org/10.1145/3772363.3798586

Tiwari, K., Walia, A., & Kamboj, M. (2025). Queering Beijing+30 in the digital age: Addressing technology-facilitated gender-based violence against queer communities in South Asia by One Future Collective. *Gender & Development*. https://doi.org/10.1080/13552074.2025.2580700
