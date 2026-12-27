# Study 3B (Option 1B) — Bilingual News & Comparative Statutory Audit (Deepfake, NCII & Sextortion in Bangladesh)

Zero-IRB empirical companion to **Study 3 Stage-1** (`https://doi.org/10.5281/zenodo.25614670`).

## Contents
- `scripts/extract_anonymised_ncii.py` — Bilingual (`EN` + `BN`) extractor with precision-audited Bengali word boundaries. Exports **strictly anonymised** SHA-256 hash records (`0` victim/suspect names, `0` raw text, `0` URLs).
- `scripts/build_figures_and_stats.py` — Computes 95% Wilson CIs, two-sided Fisher exact tests, and 4 programmatic `matplotlib` figures (`fig1`–`fig4`).
- `data/anonymised_bd_ncii_deepfake_cases.csv` — `143` matched anonymised records (`96` incident cases + `47` commentary/explainer) from `1,964` unique Bangladeshi cybercrime news articles (`2018–2026`).
- `data/statutory_rubric_matrix.csv` — 10-criterion comparative statutory rubric (`Bangladesh 5.0/10`, `India 8.0/10`, `UK 9.0/10`, `Australia 9.5/10`, `EU 10.0/10`).
- `data/extraction_summary.json` · `data/analysis_stats.json`.
- `paper/study3b_ncii_news_law_paper.md` · `paper/build_study3b_exports.py` · `paper/study3b_ncii_news_law_preprint.pdf` · `paper/study3b_ncii_news_law_submission.docx` · `paper/figures/*.png`.

## Key Privacy Boundary
Raw scraped article bodies (`backend/.backfill-cyber/`) remain strictly excluded from this repository.
