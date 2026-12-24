# Study 3 — Systematic Research-Gap Database (Deepfake Sextortion, NCII & TF-GBV)

Reproducible systematic research-gap pipeline and database for **Option 1**:  
*Synthetic Shame and Silent Victims: An Experimental and Survey Study of Deepfake Sextortion, Non-Consensual Intimate Imagery (NCII), and Police-Reporting Barriers in Bangladesh*

## Files
- `protocol_gap.md` — PRISMA-ScR + Müller-Bloch & Kranz (2015) PCC protocol, Boolean queries, Scopus verification rules, and Elsevier AI-use declaration.
- `gap_analysis.md` — Full quantitative gap analysis, 3-tier comparison (Bangladesh vs. South Asia vs. Global), Scopus verification breakdown, manually audited Tier A (`n = 37`) table, 7-type gap matrix, and Study 3 design bridge.
- `scripts/harvest_and_build_db.py` — OpenAlex API + Crossref API + Paper 1 scoping-review harvester, deduplicator, deterministic screener/coder, and SQLite/CSV builder.
- `scripts/refine_and_analyze.py` — Tighter CV-detection exclusion pass, verified SCImago/Scopus registry update, and gap-matrix generator.
- `scripts/inspect_tierA.py` — Prints all manually audited Tier A (Bangladesh) records from SQLite.
- `database/study3_gap_database.sqlite` — SQLite DB with tables: `records` (`1,592` unique screened), `journals` (`595` unique venues in included corpus), `prisma_log`.
- `database/corpus_master.csv` · `database/corpus_included.csv` (`n = 1,071`) · `database/scopus_journal_registry.csv` (`n = 595`).
- `database/prisma_gap_log.json` · `database/gap_stats.json`.
- `database/raw_openalex.json` · `database/raw_crossref.json` · `database/paper1_reconciled_hits.json` — immutable API snapshots (`2026-12-25`).

## Scopus Verification Policy
No record is claimed as Scopus Q1–Q4 without evidence logged in `database/scopus_journal_registry.csv` (`scopus_verified_registry`, `likely_scopus_major_publisher_unverified`, `preprint_repository_not_scopus`, `unverified_check_scopus`).
