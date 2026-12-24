# Study 3 Statistical Power Analysis (`power_analysis.py`)

Generated programmatically with `scipy.stats` (`α = 0.05`, two-sided, balanced 8-cell `2×2×2` design).

## 1. Required Sample Size for Main Effects (Balanced `2×2×2` Vignette)

| Target Effect Size (Cohen's *d*) | Power | Required Valid *N* (Multiple of 8) | Per Cell | With 15% Buffer (Recruit *N*) |
| :---: | :---: | :---: | :---: | :---: |
| 0.15 | 80% | 1400 | 175 | 1648 |
| 0.15 | 90% | 1872 | 234 | 2208 |
| 0.20 | 80% | 792 | 99 | 936 |
| 0.20 | 90% | 1056 | 132 | 1248 |
| 0.25 | 80% | 504 | 63 | 600 |
| 0.25 | 90% | 680 | 85 | 800 |
| 0.30 | 80% | 352 | 44 | 416 |
| 0.30 | 90% | 472 | 59 | 560 |
| 0.35 | 80% | 264 | 33 | 312 |
| 0.35 | 90% | 344 | 43 | 408 |

## 2. Sensitivity — Minimum Detectable Effect Size (MDES) at Candidate Valid *N*

| Valid *N* (Recruit w/ 15% Buffer) | Per Cell | Main Effect *d* (80% / 90%) | 2-Way Interaction Δ*d* (80% / 90%) | Logistic OR (p₀=0.25, R²=0.15, 80%) |
| :---: | :---: | :---: | :---: | :---: |
| **640** (760) | 80 | 0.221 / 0.256 | 0.443 / 0.513 | 1.74 |
| **800** (944) | 100 | 0.198 / 0.229 | 0.396 / 0.458 | 1.64 |
| **960** (1136) | 120 | 0.181 / 0.209 | 0.362 / 0.418 | 1.57 |
| **1024** (1208) | 128 | 0.175 / 0.203 | 0.350 / 0.405 | 1.55 |
| **1200** (1416) | 150 | 0.162 / 0.187 | 0.323 / 0.374 | 1.50 |

## 3. Recommended Target

- **Primary target:** **`N = 960` valid responses** (`120` per vignette cell; recruit **`N ≈ 1,136`** to absorb ~15% attrition/failed attention checks).
- **Justification:** Achieves **≥ 90% power** for small main effects (`d ≥ 0.209`), **80% power** for small-to-medium main effects (`d ≥ 0.181`), **80% power** for medium 2-way interactions (`Δd ≥ 0.362`), and **80% power** for odds ratios `≥ 1.57` in binary logistic regression (base rate `25%`, `R² = 0.15` with covariates).
- **Minimum viable fallback (budget/time constrained):** `N = 800` valid (recruit `944`; `100`/cell) still delivers **80% power** for `d ≥ 0.198` main effects and `Δd ≥ 0.396` two-way interactions.
- *Note on Holm adjustment:* For the 3 pre-registered primary main-effect tests (`H1–H3`), adjusting the smallest threshold `α/3 = 0.0167` at `N = 960` yields MDES **`d = 0.207`** (still well inside small-effect range).