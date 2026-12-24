# Systematic Research-Gap Protocol — Study 3 (Option 1)

**Working Title:** *Synthetic Shame and Silent Victims: An Experimental and Survey Study of Deepfake Sextortion, Non-Consensual Intimate Imagery (NCII), and Police-Reporting Barriers in Bangladesh*

**Protocol Date:** `2026-12-25`  
**Methodological Framework:**
- **PRISMA-ScR** (Tricco et al., 2018) for transparent multi-database identification, deduplication, and screening counts.
- **Müller-Bloch & Kranz (2015)** & **Miles (2017)** 7-type structured research-gap taxonomy (*Evidence, Knowledge, Practical-Knowledge, Methodological, Empirical, Theoretical, Population*).
- **Database Persistence & Reproducibility:** All raw API responses, deduplicated master records, screening decisions, Scopus-verification tags, and analysis scripts are archived in CSV + SQLite (`database/`) and synced to GitHub (`jeet42-byte/bangladesh-cybercrime-research/study3-deepfake-ncii-gap/`).

---

## 1. Population–Concept–Context (PCC) Eligibility Criteria

| Element | Inclusion | Exclusion |
| :--- | :--- | :--- |
| **Population (P)** | Human victims, bystanders, public/students, women, youth, legal/justice actors, offenders, or policy texts relating to synthetic/digital intimate-image abuse or sextortion | Purely non-human / animal / generic computer-vision benchmarks with zero social, legal, criminological, victimisation, psychological, or reporting dimension |
| **Concept (C)** | Deepfake pornography/NCII, AI-altered intimate images, sextortion, image-based sexual abuse (IBSA), technology-facilitated gender-based violence (TF-GBV) involving synthetic media, and reporting/procedural justice responses | Purely political/electoral deepfakes, generic deepfake detection CNN/GAN accuracy papers without abuse/sextortion/harm/policy context, or unrelated fraud/phishing |
| **Context (C)** | **Tier A:** Bangladesh · **Tier B:** Other South Asia (India, Pakistan, Sri Lanka, Nepal, Bhutan, Maldives, Afghanistan) · **Tier C:** Global benchmark (peer-reviewed empirical/review literature for theory, method & citation benchmarks) | Pre-2018 works unless foundational (search window fixed to `2018-01-01` – `2026-12-25`, aligned with mainstream deepfake emergence post-late-2017) |
| **Source Types** | Peer-reviewed journal articles, conference papers, book chapters, reviews, and scholarly preprints with DOI/metadata | Editorials without analytical content, news articles, blog posts, duplicate versions (latest peer-reviewed version retained) |
| **Language** | English (with Bangla-context studies indexed in English metadata captured) | Non-English records without English title/abstract |

---

## 2. Databases & Structured Search Strings (Executed `2026-12-25`)

1. **OpenAlex API** (`https://api.openalex.org/works`, `mailto`-identified polite pool, `publication_year:2018-2026`, `title_and_abstract.search`):
   - **Q1 (Core Global Deepfake NCII/IBSA/Sextortion):** `("deepfake" OR "AI-generated" OR "synthetic media") AND ("sextortion" OR "non-consensual" OR "image-based sexual abuse" OR "intimate image" OR "deepfake pornography" OR "deepnude" OR "nudify" OR "TFGBV" OR "technology-facilitated gender-based violence")`
   - **Q2 (South Asia & Bangladesh Broad Cyber-IBSA / Sextortion / Deepfake):** `("deepfake" OR "sextortion" OR "image-based sexual abuse" OR "revenge porn" OR "non-consensual intimate" OR "morphing" OR "TFGBV") AND ("Bangladesh" OR "South Asia" OR "India" OR "Pakistan" OR "Sri Lanka" OR "Nepal" OR "Maldives")`
   - **Q3 (Reporting / Procedural Justice / Experimental Benchmark):** `("image-based sexual abuse" OR "sextortion" OR "deepfake" OR "non-consensual intimate") AND ("reporting" OR "police" OR "procedural justice" OR "vignette" OR "experiment" OR "help-seeking" OR "secondary victimization")`
2. **Crossref API** (`https://api.crossref.org/works`, `from-pub-date:2018-01-01`, `until-pub-date:2026-12-25`):
   - Independent publisher-DOI cross-check for Q1 (`deepfake non-consensual intimate image sextortion`), Q2 (`deepfake sextortion Bangladesh`), and Q3 (`image-based sexual abuse Bangladesh`).
3. **Existing Paper 1 Reconciliation:**
   - Cross-check against `research/scoping-review/charting_tierA_rows.jsonl` and `research/scoping-review/screening_records.csv` to guarantee zero missed Bangladeshi studies from prior searches.

---

## 3. Scopus Indexing Verification Rule (Strict No-Fabrication Policy)

Because Scopus's direct search API requires an institutional Elsevier API key (not freely accessible without subscription), **every unique journal/source** in the database is classified transparently into one of three strictly evidenced states:
1. **`scopus_verified_via_registry`** — ISSN/title matched against official SCImago/Scopus registry metadata checked & logged with source URL and date in `database/scopus_journal_registry.csv` (recording exact best quartile `Q1`/`Q2`/`Q3`/`Q4`).
2. **`likely_indexed_major_publisher_unverified`** — Published by Elsevier/Springer/T&F/Oxford/Sage/Wiley/IEEE/ACM, **flagged for manual Scopus Source List check** before final journal submission.
3. **`unverified_or_non_scopus`** — Local/small/DOAJ-only/preprint/conference series where Scopus indexing could **not** be programmatically confirmed.

No record is ever marked `Scopus Q1–Q4` without recorded evidence in `scopus_journal_registry.csv`.

---

## 4. Structured Screening & Gap-Coding Schema

Each included record is coded (rule-based deterministic keywords, transparently documented as AI/script-assisted initial coding and audited against manual spot-checks per Elsevier AI policy) on:
- **Geographic Tier:** `A_Bangladesh`, `B_SouthAsia_other`, `C_Global`
- **Study Type:** `empirical_survey`, `empirical_qualitative`, `empirical_experiment_vignette`, `empirical_mixed`, `technical_detection_only` (excluded from social core or tracked separately), `legal_doctrinal`, `review_meta`, `policy_commentary`
- **Crime Construct:** `deepfake_ncii`, `sextortion`, `ibsa_general`, `tfgbv_general`, `voice_or_scam_deepfake`
- **Criminological Dimensions:** `has_reporting_or_police`, `has_procedural_justice`, `has_experiment_vignette`, `has_theory_named`, `has_offender_side`, `has_sample_n_extracted`, `has_psychological_harm`, `has_legal_analysis`, `has_platform_governance`, `has_underreporting`

---

## 5. Limitations & Elsevier AI-Use Compliance

- **Search limitation:** Scopus/Web of Science proprietary APIs were not queried directly; OpenAlex + Crossref + Paper 1 scoping review reconciliation provide comprehensive open coverage, with Scopus indexing verified transparently per-journal.
- **Automated initial coding:** Deterministic keyword classification accelerates mapping across hundreds/thousands of abstracts; final inclusion and key Tier A/B papers are manually verified by the author before any manuscript claim.
- **Declaration of generative AI and AI-assisted technologies in the writing process:** During the preparation of this gap-analysis protocol and database pipeline, the author used Google Gemini to assist with query formulation, Python harvesting/coding scripts, and structured reporting. After using these tools, the author reviewed and edited all outputs as needed and takes full responsibility for the content.
