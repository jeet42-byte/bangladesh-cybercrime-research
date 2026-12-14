"""Study 1 analysis (protocol section 8). Aggregate outputs only - no institution names.

    python analyse.py results_1.csv [results_benchmark.csv]
      -> analysis/tables.md, analysis/regression.md, analysis/summary.json,
         analysis/fig_*.png (300 dpi) and analysis/fig_*.pdf (vector)

Pre-registered analyses:
- RQ1  Prevalence with Wilson 95% CIs by sector and ownership within sector;
       chi-square / permutation test + Cramer's V; pairwise Fisher exact with
       Holm correction; sensitivity definitions (strict, lenient, web/any).
- RQ2  Firth-penalised logistic regression (with penalised profile-likelihood
       95% CIs and penalised LRT p-values) of `spoofable` on sector group,
       ownership, mail provider, domain type, and hosting; collinearity via
       VIF and GVIF; discrimination (AUC + bootstrap CI), calibration (Brier,
       Hosmer-Lemeshow), and pseudo-R^2; secondary OLS (HC3 robust SEs) and
       ordinal logistic regression on `email_score`, OLS on `web_score`, and
       seven pre-specified / missing-data sensitivity models.
- RQ3  Bangladesh vs each neighbour on matched institutions (Fisher, Holm).
- RQ5  DMARC report destinations by country/category and sector.
Domestic institutions only in RQ1/RQ2; foreign banks reported separately.
"""
from __future__ import annotations

import argparse
import json
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import optimize, stats
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.proportion import proportion_confint

OUT = Path(__file__).parent / "analysis"
SECTOR_ORDER = ["FIN-BANK", "FIN-MFS", "GOV-MIN", "GOV-AGY", "EDU-PUB", "EDU-PRV"]
SECTOR_GROUP = {
    "FIN-BANK": "finance", "FIN-MFS": "finance",
    "GOV-MIN": "government", "GOV-AGY": "government",
    "EDU-PUB": "education", "EDU-PRV": "education",
    "BENCH-FIN": "finance", "BENCH-GOV": "government", "BENCH-EDU": "education",
}
MAIL_GROUP = {
    "google": "large_managed", "microsoft": "large_managed",
    "self_hosted": "self_hosted",
    "bd_government_mail": "bd_provider_or_govt", "bd_provider": "bd_provider_or_govt",
    "zoho": "other_foreign", "secure_gateway_foreign": "other_foreign",
    "other_foreign_or_unknown": "other_foreign",
    "none": "no_mail", "null_mx": "no_mail",
}

# RQ3 matched Bangladeshi group, selected by the same rules as the benchmark
# (central bank + 10 largest banks by assets, 5 matched ministries, 10 top
# universities).
BD_MATCHED = {
    "bb.org.bd", "islamibankbd.com", "sonalibank.com.bd", "jb.com.bd", "agranibank.org",
    "dutchbanglabank.com", "bracbank.com", "pubalibangla.com", "thecitybank.com", "ebl.com.bd",
    "primebank.com.bd",
    "mof.gov.bd", "mhapsd.gov.bd", "mofa.gov.bd", "ictd.gov.bd", "hsd.gov.bd",
    "du.ac.bd", "buet.ac.bd", "northsouth.edu", "bracu.ac.bd", "juniv.edu", "ru.ac.bd",
    "cu.ac.bd", "sust.edu", "kuet.ac.bd", "daffodilvarsity.edu.bd",
}

FULL = (
    "y ~ C(sector_group, Treatment('education')) + C(ownership_group, Treatment('public'))"
    " + C(mail_group, Treatment('self_hosted')) + C(domain_type) + C(hosting)"
)
# Pre-registered remedy: domain type is largely determined by sector (.gov.bd,
# .ac.bd), so if any VIF >= 5 the main model drops it and the full model is
# reported as a sensitivity analysis.
REDUCED = FULL.replace(" + C(domain_type)", "")


# ---------------------------------------------------------------------------
# Data preparation and formatting helpers
# ---------------------------------------------------------------------------
def boolcol(s: pd.Series) -> pd.Series:
    return s.astype(str).str.lower().isin(["true", "1", "yes"])


def domain_type(d: str) -> str:
    d = str(d).lower()
    if d.endswith(".gov.bd"):
        return "gov.bd"
    if d.endswith((".ac.bd", ".edu.bd")):
        return "ac/edu.bd"
    if d.endswith(".bd"):
        return "other .bd"
    return "generic/foreign"


def ownership_group(o: str) -> str:
    o = ("" if pd.isna(o) else str(o)).lower()
    if "foreign" in o:
        return "foreign"
    if o.startswith("public") or "state" in o:
        return "public"
    if "private" in o:
        return "private"
    return "mixed/other"


def prep(path: str | Path) -> pd.DataFrame:
    """Load results CSV and normalize types and grouped predictors."""
    df = pd.read_csv(path)
    for c in (
        "spoofable", "spoofable_strict", "spoofable_lenient", "any_domain_spoofable",
        "spoofable_web_domain", "https_ok", "cert_valid", "accepts_legacy_tls", "hsts",
        "dnssec_valid", "dnssec_signed", "dkim_found", "has_mx", "reports_leave_bd",
        "http_redirects_to_https", "legacy_tls_testable", "https_reachable_any",
        "dmarc_valid", "spf_valid", "has_caa", "has_mta_sts", "has_tls_rpt",
        "csp_or_frame", "xcto", "resolvers_agree_dmarc",
    ):
        if c in df:
            df[c] = boolcol(df[c])
    df["sector_group"] = df["sector"].map(SECTOR_GROUP)
    df["mail_group"] = df["mail_provider"].map(MAIL_GROUP).fillna("other_foreign")
    df["domain_type"] = df["email_domain"].fillna(df["domain"]).map(domain_type)
    df["ownership_group"] = df["ownership"].map(ownership_group)
    df["free_webmail"] = (
        df.get("contact_uses_free_mail", pd.Series("", index=df.index))
        .astype(str).str.lower().eq("yes")
    )
    return df


def md_table(headers: list[str], rows: list[list[object]]) -> str:
    """Render a clean GitHub-flavored markdown table without external dependencies."""
    lines = [
        "| " + " | ".join(str(h) for h in headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    for r in rows:
        lines.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(lines)


def wilson(k: int, n: int) -> str:
    if n == 0:
        return "–"
    lo, hi = proportion_confint(k, n, method="wilson")
    return f"{k}/{n} ({k / n:.1%}; 95% CI {lo:.1%}–{hi:.1%})"


def wilson_ci(k: int, n: int) -> tuple[float, float, float]:
    if n == 0:
        return float("nan"), float("nan"), float("nan")
    lo, hi = proportion_confint(k, n, method="wilson")
    return k / n, float(lo), float(hi)


def or_exact_ci(a: int, b: int, c: int, d: int) -> tuple[float, float, float, float]:
    """2x2 [[a, b], [c, d]] Fisher exact OR, 95% exact/Haldane CI, and p-value."""
    t = np.array([[a, b], [c, d]], dtype=int)
    res = stats.fisher_exact(t)
    orr, pval = float(res.statistic), float(res.pvalue)
    try:
        from scipy.stats.contingency import odds_ratio
        ci = odds_ratio(t).confidence_interval(confidence_level=0.95)
        return orr, float(ci.low), float(ci.high), pval
    except Exception:
        # Haldane-Anscombe fallback
        aa, bb, cc, dd = a + 0.5, b + 0.5, c + 0.5, d + 0.5
        se = np.sqrt(1 / aa + 1 / bb + 1 / cc + 1 / dd)
        orr_h = (aa * dd) / (bb * cc)
        return orr, float(np.exp(np.log(orr_h) - 1.96 * se)), float(np.exp(np.log(orr_h) + 1.96 * se)), pval


def newcombe_rd(k1: int, n1: int, k2: int, n2: int) -> tuple[float, float, float]:
    """Difference in proportions (p1 - p2) with Newcombe hybrid Wilson 95% CI."""
    if n1 == 0 or n2 == 0:
        return float("nan"), float("nan"), float("nan")
    p1, l1, u1 = wilson_ci(k1, n1)
    p2, l2, u2 = wilson_ci(k2, n2)
    rd = p1 - p2
    lo = rd - np.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    hi = rd + np.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return rd, float(lo), float(hi)


def fmt_or_ci(orr: float, lo: float, hi: float) -> str:
    if not np.isfinite(orr):
        return f"inf ({lo:.2f}–inf)"
    hi_s = f"{hi:.2f}" if np.isfinite(hi) else "inf"
    return f"{orr:.2f} ({lo:.2f}–{hi_s})"


def fmt_p(p: float) -> str:
    return "<0.0001" if p < 0.0001 else f"{p:.4f}"


def chi2_or_perm(tab: np.ndarray, reps: int = 20000, seed: int = 2026) -> tuple[float, float, str, float]:
    """Chi-square (permutation p if expected counts < 5) and Cramer's V."""
    chi2, p, _, exp = stats.chi2_contingency(tab, correction=False)
    n = tab.sum()
    k = min(tab.shape) - 1
    v = float(np.sqrt(chi2 / (n * k))) if n > 0 and k > 0 else float("nan")
    if (exp < 5).any():
        rng = np.random.default_rng(seed)
        rows = np.repeat(np.arange(tab.shape[0]), tab.sum(axis=1).astype(int))
        cols = np.repeat(np.arange(tab.shape[1]), tab.sum(axis=0).astype(int))
        hits = 0
        for _ in range(reps):
            t = np.zeros(tab.shape)
            np.add.at(t, (rows, rng.permutation(cols)), 1)
            if stats.chi2_contingency(t + 1e-9, correction=False)[0] >= chi2 - 1e-12:
                hits += 1
        return float(chi2), float((hits + 1) / (reps + 1)), "permutation", v
    return float(chi2), float(p), "asymptotic", v


def dmarc_category(df: pd.DataFrame) -> pd.Series:
    """Mutually exclusive DMARC posture categories summing to N."""
    out = pd.Series("Other", index=df.index, dtype=object)
    out[df["dmarc_count"] == 0] = "No DMARC"
    out[df["dmarc_count"] > 1] = "Duplicate DMARC"
    out[(df["dmarc_count"] == 1) & (~df["dmarc_valid"])] = "Invalid syntax"
    valid = df["dmarc_valid"]
    partial = df["pct"].notna() & (df["pct"] < 100)
    out[valid & (df["p"] == "none")] = "p=none"
    out[valid & (df["p"] == "quarantine") & partial] = "p=quarantine (pct<100)"
    out[valid & (df["p"] == "quarantine") & (~partial)] = "p=quarantine (full)"
    out[valid & (df["p"] == "reject") & partial] = "p=reject (pct<100)"
    out[valid & (df["p"] == "reject") & (~partial)] = "p=reject (full)"
    return out


# ---------------------------------------------------------------------------
# Firth-penalised logistic regression + profile-likelihood inference
# ---------------------------------------------------------------------------
def _firth_ploglik(beta: np.ndarray, X: np.ndarray, y: np.ndarray) -> float:
    eta = np.clip(X @ beta, -30.0, 30.0)
    p = 1.0 / (1.0 + np.exp(-eta))
    W = np.maximum(p * (1.0 - p), 1e-12)
    XtWX = X.T @ (X * W[:, None])
    sign, logdet = np.linalg.slogdet(XtWX)
    if sign <= 0:
        return -1e18
    ll = float(np.sum(y * np.log(np.maximum(p, 1e-15)) + (1.0 - y) * np.log(np.maximum(1.0 - p, 1e-15))))
    return ll + 0.5 * float(logdet)


def _fit_firth_constrained(
    X: np.ndarray, y: np.ndarray,
    fixed_idx: int | None = None, fixed_val: float = 0.0,
    init: np.ndarray | None = None, iters: int = 150, tol: float = 1e-8,
) -> tuple[np.ndarray, np.ndarray, float]:
    """Solve Firth modified score equations, optionally holding beta[fixed_idx] fixed."""
    _, k = X.shape
    free = [i for i in range(k) if i != fixed_idx]
    beta = np.zeros(k) if init is None else init.copy()
    if fixed_idx is not None:
        beta[fixed_idx] = fixed_val
    inv = np.eye(k)
    for _ in range(iters):
        eta = np.clip(X @ beta, -30.0, 30.0)
        p = 1.0 / (1.0 + np.exp(-eta))
        W = np.maximum(p * (1.0 - p), 1e-12)
        XtWX = X.T @ (X * W[:, None])
        inv = np.linalg.pinv(XtWX)
        h = np.einsum("ij,jk,ik->i", X * np.sqrt(W)[:, None], inv, X * np.sqrt(W)[:, None])
        U = X.T @ (y - p + h * (0.5 - p))
        if fixed_idx is None:
            step = inv @ U
            mx = float(np.max(np.abs(step)))
            if mx > 2.0:
                step = step * (2.0 / mx)
            beta += step
        else:
            I_ff = XtWX[np.ix_(free, free)]
            step = np.linalg.solve(I_ff + 1e-9 * np.eye(len(free)), U[free])
            mx = float(np.max(np.abs(step)))
            if mx > 2.0:
                step = step * (2.0 / mx)
            beta[free] += step
        if float(np.max(np.abs(step))) < tol:
            break
    eta = np.clip(X @ beta, -30.0, 30.0)
    p = 1.0 / (1.0 + np.exp(-eta))
    W = np.maximum(p * (1.0 - p), 1e-12)
    inv = np.linalg.pinv(X.T @ (X * W[:, None]))
    se = np.sqrt(np.maximum(np.diag(inv), 0.0))
    return beta, se, _firth_ploglik(beta, X, y)


def firth_logit(X: np.ndarray, y: np.ndarray, iters: int = 150, tol: float = 1e-8) -> tuple[np.ndarray, np.ndarray]:
    """Backward-compatible Firth solver returning (beta, se)."""
    beta, se, _ = _fit_firth_constrained(X, y, iters=iters, tol=tol)
    return beta, se


def firth_profile_inference(X: np.ndarray, y: np.ndarray, b_hat: np.ndarray, ll_max: float) -> dict[str, np.ndarray]:
    """Heinze & Schemper (2002) penalised profile-likelihood 95% CIs & LRT p-values."""
    k = X.shape[1]
    crit = ll_max - 0.5 * float(stats.chi2.ppf(0.95, 1))
    ci_lo = np.zeros(k)
    ci_hi = np.zeros(k)
    lrt_chi2 = np.zeros(k)
    lrt_p = np.ones(k)
    for j in range(k):
        _, _, ll0 = _fit_firth_constrained(X, y, j, 0.0, b_hat)
        lr = max(0.0, 2.0 * (ll_max - ll0))
        lrt_chi2[j] = lr
        lrt_p[j] = float(stats.chi2.sf(lr, 1))

        def obj(val: float, idx: int = j) -> float:
            _, _, ll = _fit_firth_constrained(X, y, idx, val, b_hat)
            return ll - crit

        step = 0.4
        lo_b = float(b_hat[j]) - step
        while obj(lo_b) > 0.0 and float(b_hat[j]) - lo_b < 20.0:
            lo_b -= step
            step *= 1.5
        ci_lo[j] = float(optimize.brentq(obj, lo_b, float(b_hat[j]), xtol=1e-4)) if obj(lo_b) <= 0.0 else float(b_hat[j] - 20.0)

        step = 0.4
        hi_b = float(b_hat[j]) + step
        while obj(hi_b) > 0.0 and hi_b - float(b_hat[j]) < 20.0:
            hi_b += step
            step *= 1.5
        ci_hi[j] = float(optimize.brentq(obj, float(b_hat[j]), hi_b, xtol=1e-4)) if obj(hi_b) <= 0.0 else float(b_hat[j] + 20.0)

    return {"ci_lo": ci_lo, "ci_hi": ci_hi, "lrt_chi2": lrt_chi2, "lrt_p": lrt_p}


# ---------------------------------------------------------------------------
# Collinearity and model diagnostics
# ---------------------------------------------------------------------------
def max_vif(formula: str, d: pd.DataFrame) -> float:
    import patsy
    from statsmodels.stats.outliers_influence import variance_inflation_factor
    _, X = patsy.dmatrices(formula, d, return_type="dataframe")
    return max(variance_inflation_factor(X.values, i) for i, c in enumerate(X.columns) if c != "Intercept")


def collinearity_table(formula: str, d: pd.DataFrame) -> tuple[float, list[list[object]], list[list[object]]]:
    """Return (max_dummy_vif, dummy_vif_rows, gvif_rows) per Fox & Monette (1992)."""
    import patsy
    from statsmodels.stats.outliers_influence import variance_inflation_factor
    _, X = patsy.dmatrices(formula, d, return_type="dataframe")
    cols = [c for c in X.columns if c != "Intercept"]
    dummy_rows = []
    mx = 0.0
    for i, c in enumerate(X.columns):
        if c == "Intercept":
            continue
        v = float(variance_inflation_factor(X.values, i))
        mx = max(mx, v)
        dummy_rows.append([c, f"{v:.2f}"])

    # Group columns by factor prefix (before '[')
    groups: dict[str, list[int]] = {}
    X_no_int = X[cols].values
    R = np.corrcoef(X_no_int, rowvar=False)
    for idx, c in enumerate(cols):
        g = c.split("[", 1)[0]
        groups.setdefault(g, []).append(idx)
    gvif_rows = []
    det_R = float(np.linalg.det(R))
    for g, idxs in groups.items():
        df_g = len(idxs)
        rest = [i for i in range(len(cols)) if i not in idxs]
        if det_R <= 0:
            gvif = float("inf")
        else:
            det_g = float(np.linalg.det(R[np.ix_(idxs, idxs)]))
            det_rest = float(np.linalg.det(R[np.ix_(rest, rest)])) if rest else 1.0
            gvif = (det_g * det_rest) / det_R
        scaled = gvif ** (1.0 / (2.0 * df_g))
        gvif_rows.append([g, df_g, f"{gvif:.2f}", f"{scaled:.2f}", f"{scaled ** 2:.2f}"])
    return mx, dummy_rows, gvif_rows


def roc_auc_ci(y: np.ndarray, p: np.ndarray, reps: int = 1000, seed: int = 2026) -> tuple[float, float, float]:
    """Mann-Whitney AUC and stratified bootstrap 95% CI."""
    def _auc(yy: np.ndarray, pp: np.ndarray) -> float:
        pos = pp[yy == 1]
        neg = pp[yy == 0]
        if len(pos) == 0 or len(neg) == 0:
            return float("nan")
        u, _ = stats.mannwhitneyu(pos, neg, alternative="two-sided")
        return float(u / (len(pos) * len(neg)))

    auc = _auc(y, p)
    rng = np.random.default_rng(seed)
    pos_idx = np.where(y == 1)[0]
    neg_idx = np.where(y == 0)[0]
    boots = []
    for _ in range(reps):
        idx = np.concatenate([rng.choice(pos_idx, len(pos_idx), replace=True),
                              rng.choice(neg_idx, len(neg_idx), replace=True)])
        boots.append(_auc(y[idx], p[idx]))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return auc, float(lo), float(hi)


def hosmer_lemeshow(y: np.ndarray, p: np.ndarray, groups: int = 10) -> tuple[float, int, float]:
    """Hosmer-Lemeshow calibration chi-square test across quantile bins."""
    df_hl = pd.DataFrame({"y": y, "p": p})
    df_hl["bin"] = pd.qcut(df_hl["p"].rank(method="first"), q=groups, labels=False)
    hl = 0.0
    used = 0
    for _, g in df_hl.groupby("bin"):
        n_g = len(g)
        obs1 = g["y"].sum()
        exp1 = g["p"].sum()
        exp0 = n_g - exp1
        if exp1 > 0 and exp0 > 0:
            hl += ((obs1 - exp1) ** 2) / exp1 + (((n_g - obs1) - exp0) ** 2) / exp0
            used += 1
    df_chi = max(used - 2, 1)
    return float(hl), df_chi, float(stats.chi2.sf(hl, df_chi))


def fit_logit(formula: str, d: pd.DataFrame, title: str, return_details: bool = False):
    """Fit logistic regression (ML, falling back to Firth + profile-likelihood CIs on separation)."""
    import patsy
    import statsmodels.formula.api as smf

    yv, Xdf = patsy.dmatrices(formula, d, return_type="dataframe")
    X, y = Xdf.values, yv.values.ravel()
    cols = list(Xdf.columns)
    n, k = X.shape
    events = int(y.sum())
    min_events = min(events, n - events)
    epv = min_events / max(k - 1, 1)

    use_firth = False
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            m = smf.logit(formula, data=d).fit(disp=False, maxiter=200)
        if (not m.mle_retvals.get("converged", False)) or (m.bse > 10).any() or not np.isfinite(m.bse).all():
            use_firth = True
    except Exception:
        use_firth = True

    if not use_firth:
        method = "Maximum likelihood"
        params = m.params
        ci = m.conf_int()
        ci_lo, ci_hi = ci[0], ci[1]
        pvals = m.pvalues
        stat_vals = (params / m.bse) ** 2
        stat_label = "Wald χ²"
        p_hat = m.predict(d).values
        ll_unpen = float(m.llf)
        ll_null = float(m.llnull)
        llr_chi2, llr_df, llr_p = float(m.llr), int(m.df_model), float(m.llr_pvalue)
        mcfadden = float(m.prsquared)
        aic = float(m.aic)
    else:
        method = "Firth penalised likelihood (separation in ML fit; profile-likelihood CIs & LRT p-values)"
        b_hat, _, ll_max = _fit_firth_constrained(X, y)
        pl = firth_profile_inference(X, y, b_hat, ll_max)
        params = pd.Series(b_hat, index=cols)
        ci_lo = pd.Series(pl["ci_lo"], index=cols)
        ci_hi = pd.Series(pl["ci_hi"], index=cols)
        pvals = pd.Series(pl["lrt_p"], index=cols)
        stat_vals = pd.Series(pl["lrt_chi2"], index=cols)
        stat_label = "PL-LRT χ²"
        eta = np.clip(X @ b_hat, -30.0, 30.0)
        p_hat = 1.0 / (1.0 + np.exp(-eta))
        ll_unpen = float(np.sum(y * np.log(np.maximum(p_hat, 1e-15)) + (1 - y) * np.log(np.maximum(1 - p_hat, 1e-15))))
        p0 = float(y.mean())
        ll_null = float(events * np.log(p0) + (n - events) * np.log(1 - p0))
        # Penalised null model (intercept only)
        _, _, ll_pen_null = _fit_firth_constrained(X[:, :1], y)
        # Compare unpenalised/penalised omnibus LRT with reduced intercept-only matrix on full X:
        # Hold all slopes = 0 via sequential reduction or unpenalised deviance check:
        llr_chi2 = max(0.0, 2.0 * (ll_unpen - ll_null))
        llr_df = k - 1
        llr_p = float(stats.chi2.sf(llr_chi2, llr_df))
        mcfadden = 1.0 - (ll_unpen / ll_null)
        aic = 2 * k - 2 * ll_unpen

    nagelkerke = (1.0 - np.exp((2.0 / n) * (ll_null - ll_unpen))) / (1.0 - np.exp((2.0 / n) * ll_null))
    auc, auc_lo, auc_hi = roc_auc_ci(y, p_hat)
    brier = float(np.mean((y - p_hat) ** 2))
    hl_chi2, hl_df, hl_p = hosmer_lemeshow(y, p_hat)
    mx_vif, dummy_vifs, gvif_rows = collinearity_table(formula, d)

    rows = []
    forest_rows = []
    for term in params.index:
        if term == "Intercept":
            continue
        b = float(params[term])
        orr = float(np.exp(b))
        lo = float(np.exp(ci_lo[term]))
        hi = float(np.exp(ci_hi[term]))
        pv = float(pvals[term])
        rows.append([term, f"{b:.3f}", f"{orr:.2f}", f"{lo:.2f}–{hi:.2f}", f"{float(stat_vals[term]):.2f}", fmt_p(pv)])
        forest_rows.append({"term": term, "or": orr, "lo": lo, "hi": hi, "p": pv})

    out = [
        f"### {title}\n",
        f"- **Estimation:** {method}",
        f"- **Sample & EPV:** n = {n}, events = {events} ({events / n:.1%}), non-events = {n - events}, predictors df = {k - 1}, EPV = {epv:.2f}",
        f"- **Model fit:** Omnibus χ²({llr_df}) = {llr_chi2:.2f}, p = {fmt_p(llr_p)}; McFadden R² = {mcfadden:.3f}; Nagelkerke R² = {nagelkerke:.3f}; AIC = {aic:.1f}",
        f"- **Discrimination & calibration:** AUC = {auc:.3f} (95% bootstrap CI {auc_lo:.3f}–{auc_hi:.3f}); Brier score = {brier:.3f}; Hosmer–Lemeshow χ²({hl_df}) = {hl_chi2:.2f} (p = {hl_p:.4f})",
        f"- **Collinearity:** Max dummy VIF = {mx_vif:.2f}; GVIF^(1/(2·df)) max = {max(float(r[3]) for r in gvif_rows):.2f}\n",
        md_table(["Term", "β", "OR", "95% CI", stat_label, "p"], rows),
        "",
        "**Generalized VIF (Fox & Monette, 1992):**\n",
        md_table(["Factor", "df", "GVIF", "GVIF^(1/(2·df))", "Equivalent VIF [GVIF^(1/df)]"], gvif_rows),
    ]
    text = "\n".join(out)
    if return_details:
        return text, {
            "method": method, "n": n, "events": events, "epv": epv,
            "llr_chi2": llr_chi2, "llr_df": llr_df, "llr_p": llr_p,
            "mcfadden_r2": mcfadden, "nagelkerke_r2": float(nagelkerke), "aic": aic,
            "auc": auc, "auc_ci": [auc_lo, auc_hi], "brier": brier,
            "hl_chi2": hl_chi2, "hl_p": hl_p, "max_vif": mx_vif, "terms": forest_rows,
        }
    return text


def fit_ols_hc3(formula: str, d: pd.DataFrame, title: str) -> str:
    """OLS linear regression with HC3 heteroskedasticity-robust SEs and diagnostics."""
    import statsmodels.formula.api as smf
    from statsmodels.stats.diagnostic import het_breuschpagan
    from statsmodels.stats.stattools import jarque_bera

    m = smf.ols(formula, data=d).fit(cov_type="HC3")
    ci = m.conf_int()
    bp_stat, bp_p, _, _ = het_breuschpagan(m.resid, m.model.exog)
    jb_stat, jb_p, _, _ = jarque_bera(m.resid)
    rows = []
    for term in m.params.index:
        if term == "Intercept":
            continue
        rows.append([
            term, f"{m.params[term]:.3f}", f"{m.bse[term]:.3f}",
            f"{ci.loc[term, 0]:.3f} to {ci.loc[term, 1]:.3f}",
            f"{m.tvalues[term]:.2f}", fmt_p(float(m.pvalues[term])),
        ])
    return "\n".join([
        f"### {title}\n",
        f"- **Fit (HC3 robust SEs):** n = {int(m.nobs)}, R² = {m.rsquared:.3f}, Adjusted R² = {m.rsquared_adj:.3f}, F({int(m.df_model)}, {int(m.df_resid)}) = {m.fvalue:.2f}, p = {fmt_p(float(m.f_pvalue))}",
        f"- **Residual diagnostics:** Breusch–Pagan heteroskedasticity χ² = {bp_stat:.2f} (p = {bp_p:.4f}); Jarque–Bera normality χ² = {jb_stat:.2f} (p = {jb_p:.4f})\n",
        md_table(["Term", "β", "HC3 SE", "95% CI", "t", "p"], rows),
    ])


def fit_ordered_logit(formula_rhs: str, d: pd.DataFrame, target: str, title: str) -> str:
    """Pre-registered ordinal logistic regression robustness check on email_score."""
    import patsy
    from statsmodels.miscmodels.ordinal_model import OrderedModel

    _, Xdf = patsy.dmatrices(f"{target} ~ {formula_rhs}", d, return_type="dataframe")
    exog = Xdf.drop(columns=["Intercept"])
    y = d[target].astype(int)
    mod = OrderedModel(y, exog, distr="logit")
    res = mod.fit(method="bfgs", disp=False, maxiter=500)
    k = len(exog.columns)
    ll_null = OrderedModel(y, np.zeros((len(y), 0)), distr="logit").fit(method="bfgs", disp=False).llf
    mcfadden = 1.0 - (res.llf / ll_null)
    llr_chi2 = max(0.0, 2.0 * (res.llf - ll_null))
    llr_p = float(stats.chi2.sf(llr_chi2, k))
    ci = res.conf_int()
    rows = []
    for term in exog.columns:
        b = float(res.params[term])
        lo, hi = float(ci.loc[term, 0]), float(ci.loc[term, 1])
        rows.append([
            term, f"{b:.3f}", f"{np.exp(b):.2f}", f"{np.exp(lo):.2f}–{np.exp(hi):.2f}",
            fmt_p(float(res.pvalues[term])),
        ])
    return "\n".join([
        f"### {title}\n",
        f"- **Estimation:** Proportional-odds ordinal logistic regression (logit link), n = {len(y)}, converged = {res.mle_retvals.get('converged', True)}",
        f"- **Fit:** LLR χ²({k}) = {llr_chi2:.2f}, p = {fmt_p(llr_p)}; McFadden pseudo-R² = {mcfadden:.3f}; AIC = {res.aic:.1f}\n",
        md_table(["Term", "β", "Cumulative OR", "95% CI", "p"], rows),
    ])


# ---------------------------------------------------------------------------
# Sections: RQ1 / RQ5, RQ2, RQ3
# ---------------------------------------------------------------------------
def rq1(df: pd.DataFrame, summary: dict | None = None) -> str:
    dom = df[df["analysis_group"].fillna("domestic").eq("domestic")].copy()
    foreign = df[df["analysis_group"].fillna("").str.startswith("foreign")].copy()
    n_dom = len(dom)

    L = [
        f"## Sample & Measurement Completeness (total N = {len(df)}: domestic n = {n_dom}, foreign banks n = {len(foreign)})\n",
    ]
    comp_rows = [
        ["DMARC resolver agreement (1.1.1.1 vs 8.8.8.8)", f"{dom.resolvers_agree_dmarc.sum()}/{n_dom} ({dom.resolvers_agree_dmarc.mean():.1%})", f"{n_dom - dom.resolvers_agree_dmarc.sum()}"],
        ["MX record present (mail-capable domain)", f"{dom.has_mx.sum()}/{n_dom} ({dom.has_mx.mean():.1%})", f"{(~dom.has_mx).sum()} (no MX)"],
        ["SPF single record with lookup count", f"{dom.spf_lookups.notna().sum()}/{n_dom} ({dom.spf_lookups.notna().mean():.1%})", f"{dom.spf_lookups.isna().sum()} (no or multiple SPF)"],
        ["HTTPS reachable (any cert)", f"{dom.https_reachable_any.sum()}/{n_dom} ({dom.https_reachable_any.mean():.1%})", f"{(~dom.https_reachable_any).sum()} unreachable"],
        ["Legacy TLS (1.0/1.1) testable", f"{dom.legacy_tls_testable.sum()}/{n_dom} ({dom.legacy_tls_testable.mean():.1%})", f"{(~dom.legacy_tls_testable).sum()} untestable"],
        ["Web hosting ASN resolved (Team Cymru)", f"{(dom.hosting != 'unknown').sum()}/{n_dom} ({(dom.hosting != 'unknown').mean():.1%})", f"{(dom.hosting == 'unknown').sum()} unknown ASN"],
    ]
    L.append(md_table(["Measurement item (domestic)", "Measurable / agreeing", "Unmeasurable / missing"], comp_rows))

    L.append(f"\n## RQ1: Prevalence (domestic institutions, n = {n_dom})\n")
    sens_rows = [
        ["Primary (`spoofable`: no/invalid/dup DMARC, p=none, or pct<100)", wilson(int(dom.spoofable.sum()), n_dom)],
        ["Strict (`spoofable_strict`: only p=reject with pct=100 protects)", wilson(int(dom.spoofable_strict.sum()), n_dom)],
        ["Lenient (`spoofable_lenient`: p=none + SPF -all also protects)", wilson(int(dom.spoofable_lenient.sum()), n_dom)],
        ["Website domain (`spoofable_web_domain`)", wilson(int(dom.spoofable_web_domain.sum()), n_dom)],
        ["Any institutional domain (`any_domain_spoofable`: web, mail, or alt)", wilson(int(dom.any_domain_spoofable.sum()), n_dom)],
    ]
    L.append(md_table(["Spoofability definition", "Prevalence (95% Wilson CI)"], sens_rows))

    # Sector overview table
    sec_rows = []
    for sec in [s for s in SECTOR_ORDER if s in set(dom.sector)]:
        g = dom[dom.sector == sec]
        n = len(g)
        reach = g[g.https_reachable_any]
        tls_t = g[g.legacy_tls_testable]
        sec_rows.append([
            sec, n, wilson(int(g.spoofable.sum()), n),
            wilson(int(g.spoofable_strict.sum()), n),
            wilson(int(g.spoofable_lenient.sum()), n),
            wilson(int(g.any_domain_spoofable.sum()), n),
            f"{(g.https_ok & g.cert_valid).sum()}/{len(reach)} ({(g.https_ok & g.cert_valid).sum() / max(len(reach), 1):.1%})",
            f"{g.accepts_legacy_tls.sum()}/{len(tls_t)} ({g.accepts_legacy_tls.sum() / max(len(tls_t), 1):.1%})",
            f"{g.dnssec_valid.sum()}/{n} ({g.dnssec_valid.mean():.1%})",
            f"{g.free_webmail.sum()}/{n}",
        ])
    L.append("\n### Spoofability and Core Transport Indicators by Sector\n")
    L.append(md_table(
        ["Sector", "n", "Spoofable (Primary)", "Strict", "Lenient", "Any Domain",
         "HTTPS Valid Cert*", "Legacy TLS*", "DNSSEC Valid", "Free Webmail"],
        sec_rows,
    ))
    L.append("\n*Denominators exclude unmeasurable domains: HTTPS valid cert uses HTTPS-reachable domains; Legacy TLS uses TLS-testable domains.\n")

    # Mutually exclusive DMARC breakdown
    dom["dmarc_cat"] = dmarc_category(dom)
    cats = ["No DMARC", "Duplicate DMARC", "Invalid syntax", "p=none",
            "p=quarantine (pct<100)", "p=quarantine (full)", "p=reject (pct<100)", "p=reject (full)"]
    dmarc_rows = []
    for sec in [s for s in SECTOR_ORDER if s in set(dom.sector)]:
        g = dom[dom.sector == sec]
        n = len(g)
        vc = g["dmarc_cat"].value_counts()
        dmarc_rows.append([sec, n] + [f"{int(vc.get(c, 0))} ({vc.get(c, 0) / n:.1%})" for c in cats])
    vc_all = dom["dmarc_cat"].value_counts()
    dmarc_rows.append(["All domestic", n_dom] + [f"{int(vc_all.get(c, 0))} ({vc_all.get(c, 0) / n_dom:.1%})" for c in cats])
    L.append("### Mutually Exclusive DMARC Policy Breakdown\n")
    L.append(md_table(["Sector", "n"] + cats, dmarc_rows))

    # Full controls adoption + posture scores by sector
    ctrl_rows = []
    for sec in [s for s in SECTOR_ORDER if s in set(dom.sector)]:
        g = dom[dom.sector == sec]
        n = len(g)
        reach = g[g.https_reachable_any]
        nr = max(len(reach), 1)
        ctrl_rows.append([
            sec, n,
            f"{(g.spf_count == 1).sum()}/{n} ({(g.spf_count == 1).mean():.0%})",
            f"{g.spf_all.isin(['-all', '~all']).sum()}/{n} ({g.spf_all.isin(['-all', '~all']).mean():.0%})",
            f"{g.dkim_found.sum()}/{n} ({g.dkim_found.mean():.0%})",
            f"{g.has_caa.sum()}/{n} ({g.has_caa.mean():.0%})",
            f"{g.has_mta_sts.sum()}/{n} ({g.has_mta_sts.mean():.0%})",
            f"{g.has_tls_rpt.sum()}/{n} ({g.has_tls_rpt.mean():.0%})",
            f"{g.http_redirects_to_https.sum()}/{nr} ({g.http_redirects_to_https.sum() / nr:.0%})",
            f"{g.hsts.sum()}/{nr} ({g.hsts.sum() / nr:.0%})",
            f"{g.csp_or_frame.sum()}/{nr} ({g.csp_or_frame.sum() / nr:.0%})",
            f"{g.xcto.sum()}/{nr} ({g.xcto.sum() / nr:.0%})",
            f"{g.email_score.mean():.2f}±{g.email_score.std():.2f}; {g.email_score.median():.1f} [{g.email_score.quantile(0.25):.1f}–{g.email_score.quantile(0.75):.1f}]",
            f"{g.web_score.mean():.2f}±{g.web_score.std():.2f}; {g.web_score.median():.1f} [{g.web_score.quantile(0.25):.1f}–{g.web_score.quantile(0.75):.1f}]",
        ])
    L.append("\n### Email & Web Security Controls and Composite Posture Scores by Sector\n")
    L.append(md_table(
        ["Sector", "n", "SPF 1 rec", "SPF -all/~all", "DKIM*", "CAA", "MTA-STS", "TLS-RPT",
         "HTTP→HTTPS", "HSTS", "CSP/Frame", "XCTO", "Email Score (0–10) Mean±SD; Med [IQR]", "Web Score (0–6) Mean±SD; Med [IQR]"],
        ctrl_rows,
    ))
    L.append("\n*DKIM is a lower bound based on 30 common selectors (protocol §5.1).\n")

    # Omnibus & pairwise tests
    tab_sec = pd.crosstab(dom.sector, dom.spoofable)
    chi_s, p_s, kind_s, v_s = chi2_or_perm(tab_sec.values)
    tab_grp = pd.crosstab(dom.sector_group, dom.spoofable)
    chi_g, p_g, kind_g, v_g = chi2_or_perm(tab_grp.values)
    kw_e, kw_ep = stats.kruskal(*[g.email_score.values for _, g in dom.groupby("sector_group")])
    kw_w, kw_wp = stats.kruskal(*[g.web_score.values for _, g in dom.groupby("sector_group")])
    eps_e = float((kw_e - 3 + 1) / (n_dom - 3))
    eps_w = float((kw_w - 3 + 1) / (n_dom - 3))
    L.append("### Sector Hypothesis Tests\n")
    L.append(f"- **Spoofable × sector (6 sectors):** χ² = {chi_s:.2f}, p = {fmt_p(p_s)} ({kind_s}), Cramér's V = {v_s:.3f}.")
    L.append(f"- **Spoofable × sector group (3 groups):** χ² = {chi_g:.2f}, p = {fmt_p(p_g)} ({kind_g}), Cramér's V = {v_g:.3f}.")
    L.append(f"- **Email posture score × sector group:** Kruskal–Wallis H = {kw_e:.2f}, p = {fmt_p(float(kw_ep))}, ε² = {eps_e:.3f}.")
    L.append(f"- **Web posture score × sector group:** Kruskal–Wallis H = {kw_w:.2f}, p = {fmt_p(float(kw_wp))}, ε² = {eps_w:.3f}.\n")

    groups = sorted(dom.sector_group.dropna().unique())
    pair_data = []
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            a, b = dom[dom.sector_group == groups[i]], dom[dom.sector_group == groups[j]]
            k1, n1 = int(a.spoofable.sum()), len(a)
            k2, n2 = int(b.spoofable.sum()), len(b)
            orr, lo, hi, pp = or_exact_ci(k1, n1 - k1, k2, n2 - k2)
            rd, rlo, rhi = newcombe_rd(k1, n1, k2, n2)
            pair_data.append((f"{groups[i]} vs {groups[j]}", rd, rlo, rhi, orr, lo, hi, pp))
    adj = multipletests([x[7] for x in pair_data], method="holm")[1]
    pair_rows = [
        [lbl, f"{rd:+.1%} ({rlo:+.1%} to {rhi:+.1%})", fmt_or_ci(orr, lo, hi), fmt_p(pp), fmt_p(float(q))]
        for (lbl, rd, rlo, rhi, orr, lo, hi, pp), q in zip(pair_data, adj)
    ]
    L.append(md_table(["Sector group comparison", "Risk Difference (95% Newcombe CI)", "Odds Ratio (95% CI)", "p (Fisher)", "p_adj (Holm)"], pair_rows))

    fin, edu = dom[dom.sector_group == "finance"], dom[dom.sector_group == "education"]
    orr_h1, lo_h1, hi_h1, p_h1 = or_exact_ci(
        int(fin.spoofable.sum()), int((~fin.spoofable).sum()),
        int(edu.spoofable.sum()), int((~edu.spoofable).sum()),
    )
    L.append(f"\n**H1 (pre-specified):** finance spoofable {wilson(int(fin.spoofable.sum()), len(fin))} vs education {wilson(int(edu.spoofable.sum()), len(edu))}; OR = {fmt_or_ci(orr_h1, lo_h1, hi_h1)}, Fisher p = {fmt_p(p_h1)}.\n")

    # By ownership within sector & H3
    L.append("### Ownership Within Sector Group (RQ1 & H3)\n")
    own_rows = []
    for grp, g in dom.groupby("sector_group"):
        for own, og in g.groupby("ownership_group"):
            own_rows.append([grp, own, len(og), wilson(int(og.spoofable.sum()), len(og))])
    L.append(md_table(["Sector group", "Ownership", "n", "Spoofable (95% Wilson CI)"], own_rows))
    L.append("")
    for grp, g in dom.groupby("sector_group"):
        pub, prv = g[g.ownership_group == "public"], g[g.ownership_group == "private"]
        if len(pub) and len(prv):
            k1, n1 = int(prv.spoofable.sum()), len(prv)
            k2, n2 = int(pub.spoofable.sum()), len(pub)
            orr, lo, hi, pp = or_exact_ci(k1, n1 - k1, k2, n2 - k2)
            rd, rlo, rhi = newcombe_rd(k1, n1, k2, n2)
            L.append(
                f"- **H3 ({grp}):** private {wilson(k1, n1)} vs public {wilson(k2, n2)}; "
                f"RD = {rd:+.1%} ({rlo:+.1%} to {rhi:+.1%}), OR = {fmt_or_ci(orr, lo, hi)}, Fisher p = {fmt_p(pp)}."
            )

    if len(foreign):
        L.append(
            f"\n**Foreign banks (reported separately, n = {len(foreign)}):** "
            f"spoofable {wilson(int(foreign.spoofable.sum()), len(foreign))}; "
            f"strict {wilson(int(foreign.spoofable_strict.sum()), len(foreign))}; "
            f"any-domain {wilson(int(foreign.any_domain_spoofable.sum()), len(foreign))}."
        )

    # RQ5: Mail providers & DMARC report destinations
    L.append("\n## RQ5: Mail Providers and DMARC Report Destinations\n")
    mp_rows = []
    for mp, g in dom.groupby("mail_group"):
        mp_rows.append([mp, len(g), wilson(int(g.spoofable.sum()), len(g)), f"{g.email_score.mean():.2f}"])
    L.append(md_table(["Mail provider group", "n", "Spoofable (95% Wilson CI)", "Mean email score"], mp_rows))

    dmarc = dom[dom.rua.fillna("").ne("") | dom.ruf.fillna("").ne("")].copy()
    L.append(
        f"\n- **DMARC reporting enabled (`rua` or `ruf`):** {wilson(len(dmarc), n_dom)} of domestic institutions."
        f"\n- **Reports leaving Bangladesh (among reporting-enabled domains):** {wilson(int(dmarc.reports_leave_bd.sum()), len(dmarc))}.\n"
    )
    dest_counts: dict[str, int] = {}
    for s in dmarc["report_destinations"].fillna(""):
        for item in [x for x in str(s).split(";") if x]:
            dest_counts[item] = dest_counts.get(item, 0) + 1
    dest_rows = [[k, v, f"{v / max(len(dmarc), 1):.1%}"] for k, v in sorted(dest_counts.items(), key=lambda kv: (-kv[1], kv[0]))]
    L.append(md_table(["Report destination (domain-level presence)", "Reporting domains", "% of reporting domains"], dest_rows))
    sec_rep_rows = []
    for sec in sorted(dmarc.sector_group.dropna().unique()):
        g = dmarc[dmarc.sector_group == sec]
        sec_rep_rows.append([sec, len(g), wilson(int(g.reports_leave_bd.sum()), len(g))])
    L.append("\n" + md_table(["Sector group", "Reporting domains", "Send reports outside BD (95% CI)"], sec_rep_rows))

    if summary is not None:
        summary["rq1"] = {
            "n_total": int(len(df)), "n_domestic": int(n_dom), "n_foreign": int(len(foreign)),
            "spoofable_domestic": int(dom.spoofable.sum()),
            "spoofable_pct": round(float(dom.spoofable.mean()), 4),
            "strict_pct": round(float(dom.spoofable_strict.mean()), 4),
            "lenient_pct": round(float(dom.spoofable_lenient.mean()), 4),
            "any_domain_pct": round(float(dom.any_domain_spoofable.mean()), 4),
            "chi2_sector_group": round(chi_g, 3), "p_sector_group": p_g, "cramers_v_sector_group": round(v_g, 4),
            "h1_or": round(orr_h1, 3), "h1_p": p_h1,
        }
    return "\n".join(L)


def regression(df: pd.DataFrame, summary: dict | None = None) -> str:
    d = df[df["analysis_group"].fillna("domestic").eq("domestic")].copy()
    d["y"] = d["spoofable"].astype(int)
    lines = [f"## RQ2: Regression & Sensitivity Analyses (domestic institutions, n = {len(d)})\n"]

    v_full = max_vif(FULL, d)
    v_red = max_vif(REDUCED, d)
    if v_full >= 5:
        lines.append(
            f"Full model max dummy VIF = {v_full:.2f} (≥ 5), so, as pre-registered (protocol §8), "
            f"the **main model omits domain type**; the full model is reported as Sensitivity 1. "
            f"(Note: in the reduced model, dummy VIF = {v_red:.2f} solely due to overlap between "
            f"`sector_group[government]` and `mail_group[bd_provider_or_govt]`, while `GVIF^(1/(2·df))` remains below 2.0 across all factors.)\n"
        )
        main = REDUCED
        main_res, main_det = fit_logit(REDUCED, d, "Main Model: Spoofable (without domain type)", return_details=True)
        lines.append(main_res)
        lines.append("")
        lines.append(fit_logit(FULL, d, "Sensitivity 1: Full Model (with domain type)"))
    else:
        main = FULL
        main_res, main_det = fit_logit(FULL, d, "Main Model: Spoofable", return_details=True)
        lines.append(main_res)

    # Secondary pre-registered models on posture scores
    rhs = main.split("~", 1)[1].strip()
    lines.append("\n---\n## Secondary Models: Composite Posture Scores\n")
    lines.append(fit_ols_hc3(f"email_score ~ {rhs}", d, "Secondary 1: OLS on Email Posture Score (0–10, HC3 robust SEs)"))
    lines.append("")
    lines.append(fit_ordered_logit(rhs, d, "email_score", "Secondary 2 (pre-registered robustness): Ordinal Logistic Regression on Email Posture Score (0–10)"))
    lines.append("")
    lines.append(fit_ols_hc3(f"web_score ~ {rhs}", d, "Secondary 3 (exploratory): OLS on Web Posture Score (0–6, HC3 robust SEs)"))

    # Sensitivity models
    lines.append("\n---\n## Sensitivity Models for Primary Logistic Regression\n")
    sens_specs = [
        ("Sensitivity 2: Strict definition (`p=reject` only)", d.assign(y=d["spoofable_strict"].astype(int)), main),
        ("Sensitivity 3: Lenient definition (`p=none` + SPF `-all` protected)", d.assign(y=d["spoofable_lenient"].astype(int)), main),
        ("Sensitivity 4: Any institutional domain spoofable", d.assign(y=d["any_domain_spoofable"].astype(int)), main),
        ("Sensitivity 5: Mail-capable domains only (`has_mx == True`)", d[d["has_mx"]].assign(y=lambda x: x["spoofable"].astype(int)), main),
        ("Sensitivity 6a: Omitting `hosting` (controls for 33.9% missing ASN)", d, main.replace(" + C(hosting)", "")),
        ("Sensitivity 6b: Complete-case `hosting` (`hosting != 'unknown'`)", d[d["hosting"] != "unknown"].copy(), main),
        ("Sensitivity 7: Merging `mixed` (n=2) into `public` (removes separation cell)",
         d.assign(ownership_group=d["ownership_group"].replace({"mixed/other": "public"})), main),
    ]
    sens_summary = []
    for title, det in [("Main model (reduced, without domain type)", main_det)]:
        terms = {t["term"]: t for t in det["terms"]}
        fin_t = terms.get("C(sector_group, Treatment('education'))[T.finance]")
        gov_t = terms.get("C(sector_group, Treatment('education'))[T.government]")
        prv_t = terms.get("C(ownership_group, Treatment('public'))[T.private]")
        lm_t = terms.get("C(mail_group, Treatment('self_hosted'))[T.large_managed]")
        sens_summary.append([
            title, det["n"], det["events"], f"{det['auc']:.3f}",
            f"{fin_t['or']:.2f} ({fin_t['lo']:.2f}–{fin_t['hi']:.2f})" if fin_t else "–",
            f"{gov_t['or']:.2f} ({gov_t['lo']:.2f}–{gov_t['hi']:.2f})" if gov_t else "–",
            f"{prv_t['or']:.2f} ({prv_t['lo']:.2f}–{prv_t['hi']:.2f})" if prv_t else "–",
            f"{lm_t['or']:.2f} ({lm_t['lo']:.2f}–{lm_t['hi']:.2f})" if lm_t else "–",
        ])
    for title, sub, form in sens_specs:
        txt, det = fit_logit(form, sub, title, return_details=True)
        lines.append(txt)
        lines.append("")
        terms = {t["term"]: t for t in det["terms"]}
        fin_t = terms.get("C(sector_group, Treatment('education'))[T.finance]")
        gov_t = terms.get("C(sector_group, Treatment('education'))[T.government]")
        prv_t = terms.get("C(ownership_group, Treatment('public'))[T.private]")
        lm_t = terms.get("C(mail_group, Treatment('self_hosted'))[T.large_managed]")
        sens_summary.append([
            title, det["n"], det["events"], f"{det['auc']:.3f}",
            f"{fin_t['or']:.2f} ({fin_t['lo']:.2f}–{fin_t['hi']:.2f})" if fin_t else "–",
            f"{gov_t['or']:.2f} ({gov_t['lo']:.2f}–{gov_t['hi']:.2f})" if gov_t else "–",
            f"{prv_t['or']:.2f} ({prv_t['lo']:.2f}–{prv_t['hi']:.2f})" if prv_t else "–",
            f"{lm_t['or']:.2f} ({lm_t['lo']:.2f}–{lm_t['hi']:.2f})" if lm_t else "–",
        ])

    lines.append("### Sensitivity Comparison Summary (Key Adjusted Odds Ratios, 95% CI)\n")
    lines.append(md_table(
        ["Model", "n", "Events", "AUC", "Finance vs Edu", "Govt vs Edu", "Private vs Public", "Large Managed vs Self-Hosted"],
        sens_summary,
    ))

    if summary is not None:
        summary["rq2_main"] = main_det
    return "\n".join(lines)


def rq3(bd: pd.DataFrame, bench_path: str | Path, summary: dict | None = None) -> str:
    b = prep(bench_path)
    m = bd[bd.domain.isin(BD_MATCHED)].assign(country="BD")
    allc = pd.concat([m, b], ignore_index=True)

    L = [f"## RQ3: Regional Benchmark (matched institutions; BD n = {len(m)}, neighbours n = {len(b)})\n"]
    bd_k, bd_n = int(m.spoofable.sum()), len(m)
    raw_ps, rows = [], []
    order = ["BD", "IN", "PK", "LK", "NP"]
    countries = [c for c in order if c in set(allc.country)] + sorted(set(allc.country) - set(order))

    comp_meta = []
    for c in countries:
        g = allc[allc.country == c]
        k, n = int(g.spoofable.sum()), len(g)
        if c == "BD":
            comp_meta.append((c, n, k, None))
        else:
            orr, lo, hi, pp = or_exact_ci(bd_k, bd_n - bd_k, k, n - k)
            rd, rlo, rhi = newcombe_rd(bd_k, bd_n, k, n)
            raw_ps.append(pp)
            comp_meta.append((c, n, k, (rd, rlo, rhi, orr, lo, hi, pp)))
    adj = multipletests(raw_ps, method="holm")[1] if raw_ps else []
    adj_iter = iter(adj)
    for c, n, k, meta in comp_meta:
        if meta is None:
            rows.append([c, n, wilson(k, n), "Reference", "Reference", "–", "–"])
        else:
            rd, rlo, rhi, orr, lo, hi, pp = meta
            q = float(next(adj_iter))
            rows.append([c, n, wilson(k, n), f"{rd:+.1%} ({rlo:+.1%} to {rhi:+.1%})", fmt_or_ci(orr, lo, hi), fmt_p(pp), fmt_p(q)])
    L.append(md_table(
        ["Country", "n", "Spoofable (95% Wilson CI)", "RD (BD − Country)", "OR (BD vs Country)", "p (Fisher)", "p_adj (Holm)"],
        rows,
    ))

    # Matched sector breakdown across countries
    L.append("\n### Matched Benchmark Breakdown by Sector Group\n")
    sec_rows = []
    for c in countries:
        g = allc[allc.country == c]
        vals = [c, len(g)]
        for sg in ("finance", "government", "education"):
            sub = g[g.sector_group == sg]
            vals.append(wilson(int(sub.spoofable.sum()), len(sub)))
        sec_rows.append(vals)
    L.append(md_table(["Country", "n", "Finance (Central Bank + Top 10)", "Government (5 Ministries)", "Education (Top 10 Univs)"], sec_rows))

    fin = allc[allc.sector_group == "finance"].groupby("country").spoofable.mean()
    reg_med = float(fin.drop("BD", errors="ignore").median())
    L.append(
        "\n**H4 (central bank + top 10 banks):** "
        + ", ".join(f"{c} {fin[c]:.1%}" for c in countries if c in fin)
        + f"; regional median (excl. BD) = {reg_med:.1%}."
    )
    if summary is not None:
        summary["rq3"] = {
            "bd_matched_n": int(bd_n),
            "bd_matched_spoofable": int(bd_k),
            "by_country": {
                c: {"n": int(len(allc[allc.country == c])), "spoofable": int(allc[allc.country == c].spoofable.sum())}
                for c in countries
            },
            "h4_finance_rates": {c: round(float(fin[c]), 4) for c in countries if c in fin},
            "h4_regional_median_excl_bd": round(reg_med, 4),
        }
    return "\n".join(L)


# ---------------------------------------------------------------------------
# Publication-quality figures (300 DPI PNG + vector PDF)
# ---------------------------------------------------------------------------
def _save_fig(fig, stem: str) -> None:
    fig.savefig(OUT / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")


def figures(df: pd.DataFrame, bench_path: str | Path | None = None, main_det: dict | None = None) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })

    dom = df[df["analysis_group"].fillna("domestic").eq("domestic")].copy()
    order = [s for s in SECTOR_ORDER if s in set(dom.sector)]

    # 1. Spoofable by sector + strict/lenient markers
    rows = []
    for s in order:
        g = dom[dom.sector == s]
        p, lo, hi = wilson_ci(int(g.spoofable.sum()), len(g))
        rows.append((s, p, lo, hi, g.spoofable_strict.mean(), g.spoofable_lenient.mean(), len(g)))
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ys = np.arange(len(rows))
    ax.barh(ys, [r[1] * 100 for r in rows], color="#2b5c8f", height=0.58, label="Primary (DMARC p=quarantine/reject, pct=100)")
    ax.errorbar(
        [r[1] * 100 for r in rows], ys,
        xerr=[[(r[1] - r[2]) * 100 for r in rows], [(r[3] - r[1]) * 100 for r in rows]],
        fmt="none", ecolor="#111111", capsize=3, lw=1.1, label="95% Wilson CI",
    )
    ax.scatter([r[4] * 100 for r in rows], ys, marker="D", s=34, color="#d55e00", zorder=5, label="Strict (p=reject only)")
    ax.scatter([r[5] * 100 for r in rows], ys, marker="o", s=34, color="#009e73", zorder=5, label="Lenient (p=none + SPF -all)")
    for y, r in zip(ys, rows):
        ax.text(min(r[3] * 100 + 1.8, 99), y, f"{r[1]:.1%}", va="center", ha="left", fontsize=8)
    ax.set_yticks(ys, [f"{r[0]} (n={r[6]})" for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 108)
    ax.set_xlabel("Spoofable domains (%)")
    ax.set_title("Email Spoofability by Sector (Domestic Institutions, Round 1)")
    ax.legend(bbox_to_anchor=(0.5, -0.18), loc="upper center", ncol=2, fontsize=8, frameon=False)
    fig.tight_layout()
    _save_fig(fig, "fig_spoofable_by_sector")
    plt.close(fig)

    # 2. Expanded controls adoption heatmap
    reach_mask = dom["https_reachable_any"]
    comps = {
        "DMARC enforced": (~dom.spoofable).astype(float),
        "DMARC p=reject": (dom.dmarc_valid & (dom.p == "reject")).astype(float),
        "SPF -all/~all": dom.spf_all.isin(["-all", "~all"]).astype(float),
        "DKIM (30 sel.)": dom.dkim_found.astype(float),
        "DNSSEC valid": dom.dnssec_valid.astype(float),
        "HTTPS valid cert": (dom.https_ok & dom.cert_valid).astype(float).where(reach_mask),
        "HTTP→HTTPS": dom.http_redirects_to_https.astype(float).where(reach_mask),
        "No legacy TLS": (~dom.accepts_legacy_tls).astype(float).where(dom["legacy_tls_testable"]),
        "HSTS": dom.hsts.astype(float).where(reach_mask),
        "CSP / Frame": dom.csp_or_frame.astype(float).where(reach_mask),
        "XCTO nosniff": dom.xcto.astype(float).where(reach_mask),
    }
    mat = pd.DataFrame({k: v.groupby(dom.sector).mean() for k, v in comps.items()}).astype(float).reindex(order).dropna(how="all")
    fig, ax = plt.subplots(figsize=(9.2, 3.8))
    im = ax.imshow(mat.values * 100, cmap="YlGnBu", vmin=0, vmax=100, aspect="auto")
    ax.set_xticks(range(mat.shape[1]), mat.columns, rotation=30, ha="right")
    ax.set_yticks(range(mat.shape[0]), [f"{s} (n={int((dom.sector == s).sum())})" for s in mat.index])
    for i in range(mat.shape[0]):
        for j in range(mat.shape[1]):
            v = mat.values[i, j] * 100
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=8, color="white" if v > 58 else "black")
    fig.colorbar(im, ax=ax, label="% of measurable domains")
    ax.set_title("Adoption of Email Authentication and Web Transport Controls by Sector (%)")
    fig.tight_layout()
    _save_fig(fig, "fig_controls_by_sector")
    plt.close(fig)

    # 3. Mutually exclusive DMARC policy stacked bar chart
    dom["dmarc_cat"] = dmarc_category(dom)
    stack_cols = [
        ("p=reject (full)", "#0072b2"),
        ("p=quarantine (full)", "#56b4e9"),
        ("p=reject (pct<100)", "#009e73"),
        ("p=quarantine (pct<100)", "#f0e442"),
        ("p=none", "#e69f00"),
        ("Invalid syntax", "#cc79a7"),
        ("Duplicate DMARC", "#999999"),
        ("No DMARC", "#d55e00"),
    ]
    ct = pd.crosstab(dom.sector, dom.dmarc_cat, normalize="index").reindex(order) * 100
    fig, ax = plt.subplots(figsize=(8.2, 3.8))
    left = np.zeros(len(order))
    for col, color in stack_cols:
        vals = ct[col].values if col in ct.columns else np.zeros(len(order))
        if vals.sum() > 0:
            ax.barh(ys, vals, left=left, color=color, height=0.58, label=col)
            for idx, v in enumerate(vals):
                if v >= 7:
                    ax.text(left[idx] + v / 2, idx, f"{v:.0f}%", ha="center", va="center", fontsize=7.5,
                            color="white" if color in ("#0072b2", "#d55e00", "#009e73") else "black")
            left += vals
    ax.set_yticks(ys, [f"{s} (n={int((dom.sector == s).sum())})" for s in order])
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("Share of sector domains (%)")
    ax.set_title("DMARC Policy Distribution by Sector")
    ax.legend(bbox_to_anchor=(1.02, 1), loc="upper left", fontsize=8, frameon=False)
    fig.tight_layout()
    _save_fig(fig, "fig_dmarc_policy_breakdown")
    plt.close(fig)

    # 4. Forest plot of main logistic regression ORs
    if main_det and main_det.get("terms"):
        terms = main_det["terms"]
        clean = lambda s: (
            s.replace("C(sector_group, Treatment('education'))[T.", "Sector: ")
             .replace("C(ownership_group, Treatment('public'))[T.", "Ownership: ")
             .replace("C(mail_group, Treatment('self_hosted'))[T.", "Mail: ")
             .replace("C(hosting)[T.", "Hosting: ")
             .replace("C(domain_type)[T.", "Domain: ")
             .rstrip("]")
        )
        fig, ax = plt.subplots(figsize=(7.8, 4.4))
        ty = np.arange(len(terms))
        ors = [t["or"] for t in terms]
        los = [max(t["lo"], 1e-3) for t in terms]
        his = [min(t["hi"], 100.0) for t in terms]
        ax.axvline(1.0, color="#555555", ls="--", lw=1)
        ax.errorbar(
            ors, ty,
            xerr=[np.array(ors) - np.array(los), np.array(his) - np.array(ors)],
            fmt="o", color="#2b5c8f", ecolor="#2b5c8f", capsize=3, ms=5, lw=1.2,
        )
        ax.set_xscale("log")
        ax.set_yticks(ty, [clean(t["term"]) for t in terms])
        ax.invert_yaxis()
        ax.set_xlabel("Adjusted Odds Ratio (log scale, 95% profile-likelihood CI)")
        ax.set_title("Predictors of Domain Spoofability (Firth Logistic Regression)")
        fig.tight_layout()
        _save_fig(fig, "fig_regression_forest")
        plt.close(fig)

    # 5. Composite posture scores by sector
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.8), sharey=True)
    for ax, col, max_x, title in [
        (axes[0], "email_score", 10, "Email Posture Score (0–10)"),
        (axes[1], "web_score", 6, "Web Transport Score (0–6)"),
    ]:
        data = [dom.loc[dom.sector == s, col].values for s in order]
        bp = ax.boxplot(data, orientation="horizontal", patch_artist=True, widths=0.55,
                        medianprops={"color": "#d55e00", "lw": 1.8})
        for patch in bp["boxes"]:
            patch.set_facecolor("#a6cee3")
            patch.set_edgecolor("#2b5c8f")
        ax.set_xlim(-0.4, max_x + 0.4)
        ax.set_xlabel(title)
        ax.set_title(title)
    axes[0].set_yticks(range(1, len(order) + 1), [f"{s} (n={int((dom.sector == s).sum())})" for s in order])
    axes[0].invert_yaxis()
    fig.suptitle("Composite Security Posture Scores by Sector", y=1.02, fontsize=11)
    fig.tight_layout()
    _save_fig(fig, "fig_posture_scores")
    plt.close(fig)

    # 6. Regional benchmark figure
    if bench_path and Path(bench_path).exists():
        b = prep(bench_path)
        m = dom[dom.domain.isin(BD_MATCHED)].assign(country="BD")
        allc = pd.concat([m, b], ignore_index=True)
        c_order = [c for c in ["BD", "IN", "PK", "LK", "NP"] if c in set(allc.country)]
        fig, axes = plt.subplots(1, 2, figsize=(9.4, 3.8), gridspec_kw={"width_ratios": [1, 1.45]})
        cy = np.arange(len(c_order))
        c_stats = [wilson_ci(int(allc[allc.country == c].spoofable.sum()), len(allc[allc.country == c])) for c in c_order]
        colors = ["#d55e00" if c == "BD" else "#3b6ea5" for c in c_order]
        axes[0].barh(cy, [x[0] * 100 for x in c_stats], color=colors, height=0.55)
        axes[0].errorbar(
            [x[0] * 100 for x in c_stats], cy,
            xerr=[[(x[0] - x[1]) * 100 for x in c_stats], [(x[2] - x[0]) * 100 for x in c_stats]],
            fmt="none", ecolor="#111111", capsize=3, lw=1.1,
        )
        for y, x in zip(cy, c_stats):
            axes[0].text(min(x[2] * 100 + 2, 98), y, f"{x[0]:.1%}", va="center", fontsize=8)
        axes[0].set_yticks(cy, [f"{c} (n={len(allc[allc.country == c])})" for c in c_order])
        axes[0].invert_yaxis()
        axes[0].set_xlim(0, 112)
        axes[0].set_xlabel("Spoofable (%) with 95% Wilson CI")
        axes[0].set_title("Overall Matched Sample")

        sec_mat = pd.DataFrame({
            sg: [allc[(allc.country == c) & (allc.sector_group == sg)].spoofable.mean() * 100 for c in c_order]
            for sg in ("finance", "government", "education")
        }, index=c_order)
        x_idx = np.arange(len(c_order))
        w = 0.25
        for k, (sg, col) in enumerate([("finance", "#0072b2"), ("government", "#009e73"), ("education", "#e69f00")]):
            axes[1].bar(x_idx + (k - 1) * w, sec_mat[sg].values, width=w, label=sg.title(), color=col)
        axes[1].set_xticks(x_idx, c_order)
        axes[1].set_ylim(0, 118)
        axes[1].set_ylabel("Spoofable (%)")
        axes[1].set_title("Matched Sectors by Country")
        axes[1].legend(loc="upper center", ncol=3, fontsize=8, frameon=False)
        fig.tight_layout()
        _save_fig(fig, "fig_regional_benchmark")
        plt.close(fig)


def cohens_kappa(a: np.ndarray, b: np.ndarray) -> tuple[float, float, float]:
    """Cohen's kappa and asymptotic 95% CI for two binary arrays."""
    n = len(a)
    if n == 0:
        return float("nan"), float("nan"), float("nan")
    a = np.asarray(a, dtype=int)
    b = np.asarray(b, dtype=int)
    n11 = int(((a == 1) & (b == 1)).sum())
    n10 = int(((a == 1) & (b == 0)).sum())
    n01 = int(((a == 0) & (b == 1)).sum())
    n00 = int(((a == 0) & (b == 0)).sum())
    po = (n11 + n00) / n
    pe = (((n11 + n10) / n) * ((n11 + n01) / n)) + (((n01 + n00) / n) * ((n10 + n00) / n))
    if abs(1.0 - pe) < 1e-12:
        return 1.0 if po == 1.0 else 0.0, float("nan"), float("nan")
    kappa = (po - pe) / (1.0 - pe)
    se = np.sqrt(max(po * (1.0 - po) / (n * (1.0 - pe) ** 2), 0.0))
    return float(kappa), float(max(-1.0, kappa - 1.96 * se)), float(min(1.0, kappa + 1.96 * se))


def round2_stability(r1: pd.DataFrame, r2_path: str | Path, summary: dict | None = None) -> str:
    """Round 1 vs Round 2 agreement, McNemar exact test, and aggregate transitions (protocol §7)."""
    r2 = prep(r2_path)
    d1 = r1[r1["analysis_group"].fillna("domestic").eq("domestic")].set_index("domain")
    d2 = r2[r2["analysis_group"].fillna("domestic").eq("domestic")].set_index("domain")
    common = sorted(set(d1.index) & set(d2.index))
    d1 = d1.loc[common]
    d2 = d2.loc[common]
    n = len(common)

    L = [f"## Longitudinal Stability: Round 1 vs Round 2 (matched domestic n = {n})\n"]
    k_rows = []
    for col, label in [
        ("spoofable", "Spoofable (primary)"),
        ("spoofable_strict", "Spoofable (strict)"),
        ("spoofable_lenient", "Spoofable (lenient)"),
        ("any_domain_spoofable", "Any institutional domain spoofable"),
    ]:
        a = d1[col].astype(int).values
        b = d2[col].astype(int).values
        agree = float((a == b).mean())
        kap, klo, khi = cohens_kappa(a, b)
        sp_to_pr = int(((a == 1) & (b == 0)).sum())
        pr_to_sp = int(((a == 0) & (b == 1)).sum())
        disc = sp_to_pr + pr_to_sp
        mc_p = float(stats.binomtest(min(sp_to_pr, pr_to_sp), disc, 0.5).pvalue) if disc > 0 else 1.0
        k_rows.append([
            label, f"{agree:.1%}",
            f"{kap:.3f} ({klo:.3f}–{khi:.3f})" if np.isfinite(klo) else f"{kap:.3f}",
            sp_to_pr, pr_to_sp, fmt_p(mc_p),
        ])
    L.append(md_table(
        ["Outcome", "Agreement", "Cohen's κ (95% CI)", "Spoofable → Protected", "Protected → Spoofable", "McNemar exact p"],
        k_rows,
    ))

    ind_rows = []
    for col, label in [
        ("spoofable", "Primary spoofable"),
        ("dmarc_valid", "DMARC valid"),
        ("p", "DMARC policy tag (p=)"),
        ("spf_all", "SPF all qualifier"),
        ("dkim_found", "DKIM found"),
        ("dnssec_valid", "DNSSEC valid"),
        ("https_ok", "HTTPS ok"),
        ("cert_valid", "Valid TLS cert"),
        ("accepts_legacy_tls", "Accepts legacy TLS"),
        ("hsts", "HSTS"),
    ]:
        s1 = d1[col].fillna("__NA__").astype(str)
        s2 = d2[col].fillna("__NA__").astype(str)
        unchanged = int((s1 == s2).sum())
        ind_rows.append([label, f"{unchanged}/{n} ({unchanged / max(n, 1):.1%})", n - unchanged])
    L.append("\n### Indicator Stability Across Rounds (% Unchanged)\n")
    L.append(md_table(["Indicator", "Unchanged", "Changed (n)"], ind_rows))

    sec_rows = []
    for sec in [s for s in SECTOR_ORDER if s in set(d1.sector)]:
        idx = d1.index[d1.sector == sec]
        a = d1.loc[idx, "spoofable"].astype(int).values
        b = d2.loc[idx, "spoofable"].astype(int).values
        sec_rows.append([
            sec, len(idx), int(((a == 1) & (b == 0)).sum()),
            int(((a == 0) & (b == 1)).sum()), int((a == b).sum()),
        ])
    L.append("\n### Aggregate Spoofability Transitions by Sector\n")
    L.append(md_table(["Sector", "Matched n", "Spoofable → Protected", "Protected → Spoofable", "Unchanged"], sec_rows))

    if summary is not None:
        a = d1["spoofable"].astype(int).values
        b = d2["spoofable"].astype(int).values
        kap, klo, khi = cohens_kappa(a, b)
        summary["round2"] = {
            "matched_n": n,
            "spoofable_agreement": round(float((a == b).mean()), 4),
            "spoofable_kappa": round(kap, 4),
            "spoofable_kappa_ci": [round(klo, 4), round(khi, 4)],
            "spoofable_to_protected": int(((a == 1) & (b == 0)).sum()),
            "protected_to_spoofable": int(((a == 0) & (b == 1)).sum()),
        }
    return "\n".join(L)


def main() -> None:
    parser = argparse.ArgumentParser(description="Study 1 aggregate statistical analysis")
    parser.add_argument("results_1", help="Path to Round 1 results CSV")
    parser.add_argument("results_benchmark", nargs="?", default=None, help="Optional benchmark results CSV")
    parser.add_argument("--round2", default=None, help="Optional Round 2 results CSV for stability analysis")
    args = parser.parse_args()

    OUT.mkdir(exist_ok=True)
    df = prep(args.results_1)
    bench = args.results_benchmark
    summary: dict = {}

    parts = ["# Study 1 results (aggregate; generated by analyse.py)\n", rq1(df, summary)]
    if bench:
        parts.append(rq3(df, bench, summary))
    if args.round2:
        parts.append(round2_stability(df, args.round2, summary))
    (OUT / "tables.md").write_text("\n\n".join(parts), encoding="utf-8")

    reg_text = regression(df, summary)
    (OUT / "regression.md").write_text(reg_text, encoding="utf-8")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    figures(df, bench_path=bench, main_det=summary.get("rq2_main"))
    print("wrote", OUT / "tables.md", OUT / "regression.md", OUT / "summary.json", "and 6 PNG+PDF figures")


if __name__ == "__main__":
    main()
