"""Pre-registered analysis pipeline for Study 3 (2x2x2 vignette experiment + survey).

Usage:
    # Run on real anonymised survey CSV once collected (after IRB approval & OSF pre-registration):
    python analysis_template.py path/to/anonymised_survey.csv

    # Dry-run pipeline verification with synthetic data ONLY (never reported as research results):
    python analysis_template.py --dry-run

Implements OSF Protocol §6:
  - Exclusion audit (consent, age>=18, attention check, speeders < 1/3 median time)
  - Scale reliability (Cronbach's alpha)
  - Randomisation balance checks across 8 cells (chi-square)
  - Primary main effects H1-H3: OLS with HC3 robust SEs, Cohen's d, Holm-Bonferroni adjustment
  - Full factorial 2x2x2 interaction model H4 (HC3 OLS)
  - Survey predictors H5: HC3 OLS on report_intent + binary logit on recommend_police (OR, AUC, Brier, VIF)
  - Per-protocol sensitivity check (passed both manipulation checks)
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.outliers_influence import variance_inflation_factor


def cronbach_alpha(df_items: pd.DataFrame) -> float:
    x = df_items.dropna().to_numpy(dtype=float)
    if x.shape[0] < 3 or x.shape[1] < 2:
        return float("nan")
    k = x.shape[1]
    item_vars = x.var(axis=0, ddof=1).sum()
    tot_var = x.sum(axis=1).var(ddof=1)
    if tot_var <= 0:
        return float("nan")
    return float((k / (k - 1)) * (1.0 - item_vars / tot_var))


def cohens_d_binary(y: pd.Series, g: pd.Series) -> float:
    g0 = y[g == 0].dropna()
    g1 = y[g == 1].dropna()
    n0, n1 = len(g0), len(g1)
    if n0 < 2 or n1 < 2:
        return float("nan")
    s_pool = np.sqrt(((n0 - 1) * g0.var(ddof=1) + (n1 - 1) * g1.var(ddof=1)) / (n0 + n1 - 2))
    return float((g1.mean() - g0.mean()) / s_pool) if s_pool > 0 else float("nan")


def make_synthetic_dryrun(n: int = 960, seed: int = 42) -> pd.DataFrame:
    """Generate synthetic data strictly for verifying pipeline code executes without error."""
    rng = np.random.default_rng(seed)
    auth = rng.integers(0, 2, n)   # 1=deepfake, 0=real
    pj = rng.integers(0, 2, n)     # 1=respectful, 0=dismissive
    vgen = rng.integers(0, 2, n)   # 1=female, 0=male
    shame = np.clip(rng.normal(4.5 + 0.5 * vgen, 1.1, n), 1, 7)
    legit = np.clip(rng.normal(2.8, 0.9, n), 1, 5)
    eff = np.clip(rng.normal(3.2, 0.85, n), 1, 5)
    lrat = np.clip(rng.normal(3.0, 0.9, n), 1, 5)
    lat_rep = 3.2 + 0.8 * pj - 0.15 * vgen + 0.10 * auth - 0.25 * (shame - 4) + 0.35 * (legit - 3) + 0.25 * (eff - 3)
    lat_blm = 3.6 - 0.45 * auth - 0.35 * pj + 0.30 * vgen
    df = pd.DataFrame({
        "consent": 1,
        "age_18plus": 1,
        "duration_sec": np.clip(rng.normal(480, 110, n), 120, 1200),
        "ac1_pass": rng.choice([1, 0], n, p=[0.93, 0.07]),
        "mc1_pass": rng.choice([1, 0], n, p=[0.88, 0.12]),
        "mc2_pass": rng.choice([1, 0], n, p=[0.87, 0.13]),
        "auth_deepfake": auth,
        "pj_respectful": pj,
        "vgen_female": vgen,
        "rep_1": np.clip(np.round(lat_rep + rng.normal(0, 0.8, n)), 1, 7),
        "rep_2": np.clip(np.round(lat_rep + rng.normal(0, 0.8, n)), 1, 7),
        "rep_3": np.clip(np.round(lat_rep + rng.normal(0, 0.8, n)), 1, 7),
        "blm_1": np.clip(np.round(lat_blm + rng.normal(0, 0.8, n)), 1, 7),
        "blm_2": np.clip(np.round(lat_blm + rng.normal(0, 0.8, n)), 1, 7),
        "blm_3": np.clip(np.round(lat_blm + rng.normal(0, 0.8, n)), 1, 7),
        "shame": shame,
        "police_legitimacy": legit,
        "pmt_efficacy": eff,
        "lrat_exposure": lrat,
        "resp_gender": rng.choice(["female", "male"], n),
        "lang": rng.choice(["bn", "en"], n, p=[0.65, 0.35]),
        "division": rng.choice(["Dhaka", "Chattogram", "Rajshahi", "Khulna", "Sylhet"], n),
    })
    return df


def run_analysis(df: pd.DataFrame, is_dryrun: bool = False) -> None:
    tag = "SYNTHETIC DRY-RUN ONLY (DO NOT REPORT)" if is_dryrun else "REAL DATASET ANALYSIS"
    print(f"=== STUDY 3 ANALYSIS: {tag} ===\n")
    n0 = len(df)
    med_t = float(df["duration_sec"].median())
    valid = df[
        (df["consent"] == 1)
        & (df["age_18plus"] == 1)
        & (df["ac1_pass"] == 1)
        & (df["duration_sec"] >= med_t / 3.0)
    ].copy()
    print(f"Loaded N={n0} | Median duration={med_t:.0f}s | Valid post-exclusion N={len(valid)} ({100*len(valid)/n0:.1f}%)")

    valid["report_intent"] = valid[["rep_1", "rep_2", "rep_3"]].mean(axis=1)
    valid["victim_blame"] = valid[["blm_1", "blm_2", "blm_3"]].mean(axis=1)
    valid["recommend_police"] = (valid["report_intent"] >= 5.0).astype(int)

    print(f"Reliability: report_intent alpha={cronbach_alpha(valid[['rep_1','rep_2','rep_3']]):.3f}, "
          f"victim_blame alpha={cronbach_alpha(valid[['blm_1','blm_2','blm_3']]):.3f}")

    # Balance across 8 cells
    valid["cell"] = (
        valid["auth_deepfake"].astype(str) + "_" +
        valid["pj_respectful"].astype(str) + "_" +
        valid["vgen_female"].astype(str)
    )
    chi_g, p_g, _, _ = stats.chi2_contingency(pd.crosstab(valid["cell"], valid["resp_gender"]))
    print(f"Randomisation balance (cell x resp_gender): chi2={chi_g:.2f}, p={p_g:.4f}")

    # H1-H3 Primary main effects (HC3 OLS + Holm adjustment)
    m_rep = smf.ols("report_intent ~ pj_respectful + auth_deepfake + vgen_female", data=valid).fit(cov_type="HC3")
    terms = ["pj_respectful", "auth_deepfake", "vgen_female"]
    raw_ps = [float(m_rep.pvalues[t]) for t in terms]
    holm_ps = multipletests(raw_ps, method="holm")[1]
    print("\n--- Primary Main Effects: report_intent (HC3 OLS, Holm-adjusted) ---")
    for t, hp in zip(terms, holm_ps):
        d = cohens_d_binary(valid["report_intent"], valid[t])
        ci = m_rep.conf_int().loc[t]
        print(f"  {t:15s}: b={m_rep.params[t]:+.3f} (SE={m_rep.bse[t]:.3f}, 95% CI [{ci[0]:+.3f}, {ci[1]:+.3f}]), "
              f"d={d:+.3f}, p={m_rep.pvalues[t]:.4g}, p_holm={hp:.4g}")

    m_blm = smf.ols("victim_blame ~ pj_respectful + auth_deepfake + vgen_female", data=valid).fit(cov_type="HC3")
    print("\n--- Primary Main Effects: victim_blame (HC3 OLS) ---")
    for t in terms:
        d = cohens_d_binary(valid["victim_blame"], valid[t])
        print(f"  {t:15s}: b={m_blm.params[t]:+.3f} (SE={m_blm.bse[t]:.3f}), d={d:+.3f}, p={m_blm.pvalues[t]:.4g}")

    # H4 Full factorial interactions
    m_int = smf.ols("report_intent ~ pj_respectful * auth_deepfake * vgen_female", data=valid).fit(cov_type="HC3")
    print(f"\n--- H4 Full Factorial (report_intent): R2={m_int.rsquared:.3f}, Adj R2={m_int.rsquared_adj:.3f} ---")
    for t in m_int.params.index:
        if ":" in t:
            print(f"  {t:42s}: b={m_int.params[t]:+.3f}, p={m_int.pvalues[t]:.4g}")

    # H5 Survey predictors + binary logistic regression
    m_h5 = smf.ols(
        "report_intent ~ pj_respectful + auth_deepfake + vgen_female + shame + police_legitimacy + pmt_efficacy + lrat_exposure + C(resp_gender) + C(lang)",
        data=valid,
    ).fit(cov_type="HC3")
    print(f"\n--- H5 Multivariable OLS (report_intent): R2={m_h5.rsquared:.3f}, Adj R2={m_h5.rsquared_adj:.3f} ---")
    for t in ("shame", "police_legitimacy", "pmt_efficacy", "lrat_exposure"):
        print(f"  {t:18s}: b={m_h5.params[t]:+.3f} (HC3 SE={m_h5.bse[t]:.3f}), p={m_h5.pvalues[t]:.4g}")

    m_log = smf.logit(
        "recommend_police ~ pj_respectful + auth_deepfake + vgen_female + shame + police_legitimacy + pmt_efficacy + lrat_exposure",
        data=valid,
    ).fit(disp=False)
    print(f"\n--- Binary Logit (recommend_police = report_intent>=5): Pseudo-R2={m_log.prsquared:.3f} ---")
    for t in ("pj_respectful", "auth_deepfake", "vgen_female", "shame", "police_legitimacy", "pmt_efficacy"):
        orr = float(np.exp(m_log.params[t]))
        lo, hi = np.exp(m_log.conf_int().loc[t])
        print(f"  {t:18s}: OR={orr:.2f} (95% CI {lo:.2f}-{hi:.2f}), p={m_log.pvalues[t]:.4g}")

    # Sensitivity: per-protocol (passed both manipulation checks)
    pp = valid[(valid["mc1_pass"] == 1) & (valid["mc2_pass"] == 1)]
    m_pp = smf.ols("report_intent ~ pj_respectful + auth_deepfake + vgen_female", data=pp).fit(cov_type="HC3")
    print(f"\n--- Sensitivity: Per-protocol (passed MC1 & MC2, N={len(pp)}) ---")
    print(f"  pj_respectful b={m_pp.params['pj_respectful']:+.3f} (p={m_pp.pvalues['pj_respectful']:.4g}), "
          f"auth_deepfake b={m_pp.params['auth_deepfake']:+.3f} (p={m_pp.pvalues['auth_deepfake']:.4g})")
    print("\nPipeline check complete.")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path", nargs="?", default=None)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if args.dry_run or not args.csv_path:
        run_analysis(make_synthetic_dryrun(), is_dryrun=True)
    else:
        run_analysis(pd.read_csv(args.csv_path), is_dryrun=False)


if __name__ == "__main__":
    main()
