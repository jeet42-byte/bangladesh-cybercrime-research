"""Unit tests for statistical helpers and aggregate-only reporting in analyse.py."""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd

from analyse import (
    chi2_or_perm,
    cohens_kappa,
    dmarc_category,
    firth_logit,
    firth_profile_inference,
    _fit_firth_constrained,
    hosmer_lemeshow,
    newcombe_rd,
    or_exact_ci,
    roc_auc_ci,
    round2_stability,
)


def test_firth_handles_separation_with_finite_pl_ci():
    # Complete separation: x=1 always y=0 (n=5), x=0 mixed (5/10 y=1)
    X = np.column_stack([np.ones(15), np.array([0] * 10 + [1] * 5)])
    y = np.array([1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], dtype=float)
    b, se, ll_max = _fit_firth_constrained(X, y)
    pl = firth_profile_inference(X, y, b, ll_max)
    assert np.isfinite(b[1]) and b[1] < 0
    assert np.isfinite(pl["ci_lo"][1]) and np.isfinite(pl["ci_hi"][1])
    assert pl["ci_lo"][1] < b[1] < pl["ci_hi"][1]
    assert 0.0 < pl["lrt_p"][1] < 0.2


def test_firth_logit_backward_compatible():
    X = np.column_stack([np.ones(10), np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])])
    y = np.array([0, 0, 0, 1, 0, 1, 1, 1, 0, 1], dtype=float)
    b, se = firth_logit(X, y)
    assert len(b) == 2 and len(se) == 2 and b[1] > 0


def test_chi2_and_cramers_v():
    tab = np.array([[20, 5], [5, 20]])
    chi2, p, kind, v = chi2_or_perm(tab)
    assert kind == "asymptotic"
    assert abs(v - np.sqrt(chi2 / 50.0)) < 1e-9
    assert p < 0.001


def test_newcombe_rd_and_exact_or():
    rd, lo, hi = newcombe_rd(8, 10, 2, 10)
    assert abs(rd - 0.6) < 1e-9
    assert lo < rd < hi
    orr, olo, ohi, p = or_exact_ci(8, 2, 2, 8)
    assert orr > 10 and olo < orr < ohi and p < 0.05


def test_roc_auc_and_hl():
    y = np.array([0, 0, 0, 0, 0, 1, 1, 1, 1, 1])
    p = np.array([0.1, 0.2, 0.15, 0.3, 0.4, 0.6, 0.7, 0.8, 0.85, 0.9])
    auc, lo, hi = roc_auc_ci(y, p, reps=200)
    assert auc == 1.0 and lo == 1.0 and hi == 1.0
    hl, df_hl, p_hl = hosmer_lemeshow(y, p, groups=5)
    assert np.isfinite(hl) and df_hl >= 1 and 0.0 <= p_hl <= 1.0


def test_dmarc_category_mutually_exclusive():
    df = pd.DataFrame({
        "dmarc_count": [0, 2, 1, 1, 1, 1, 1, 1],
        "dmarc_valid": [False, False, False, True, True, True, True, True],
        "p": [None, None, "none x", "none", "quarantine", "quarantine", "reject", "reject"],
        "pct": [None, None, None, None, 50, 100, 25, None],
    })
    cats = dmarc_category(df).tolist()
    assert cats == [
        "No DMARC", "Duplicate DMARC", "Invalid syntax", "p=none",
        "p=quarantine (pct<100)", "p=quarantine (full)",
        "p=reject (pct<100)", "p=reject (full)",
    ]


def test_outputs_never_leak_institution_names():
    out = Path(__file__).parent / "analysis"
    res_csv = Path(__file__).parent / "results_1.csv"
    if not out.exists() or not res_csv.exists():
        return
    df = pd.read_csv(res_csv)
    domains = {str(x).lower() for x in df["domain"].dropna() if len(str(x)) > 4}
    text = (out / "tables.md").read_text(encoding="utf-8").lower() + "\n" + (out / "regression.md").read_text(encoding="utf-8").lower()
    leaked = [d for d in domains if d in text]
    assert not leaked, f"Found domain names in aggregate output: {leaked[:5]}"


def test_cohens_kappa_and_round2_stability(tmp_path=None):
    k_perfect, _, _ = cohens_kappa(np.array([1, 0, 1, 0]), np.array([1, 0, 1, 0]))
    assert abs(k_perfect - 1.0) < 1e-9
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        p2 = Path(td) / "results_2.csv"
        df = pd.DataFrame({
            "domain": ["secret-alpha.com", "secret-beta.com", "secret-gamma.com", "secret-delta.com"],
            "sector": ["FIN-BANK", "FIN-BANK", "EDU-PRV", "GOV-MIN"],
            "analysis_group": ["domestic", "domestic", "domestic", "domestic"],
            "ownership": ["private", "private", "private", "public"],
            "mail_provider": ["google", "google", "google", "bd_government_mail"],
            "email_domain": ["secret-alpha.com", "secret-beta.com", "secret-gamma.com", "secret-delta.com"],
            "spoofable": [True, False, True, False],
            "spoofable_strict": [True, True, True, False],
            "spoofable_lenient": [True, False, True, False],
            "any_domain_spoofable": [True, False, True, False],
            "dmarc_valid": [False, True, False, True],
            "p": [None, "quarantine", None, "reject"],
            "spf_all": ["-all", "-all", "~all", "-all"],
            "dkim_found": [True, True, False, True],
            "dnssec_valid": [False, False, False, False],
            "https_ok": [True, True, True, True],
            "cert_valid": [True, True, True, True],
            "accepts_legacy_tls": [False, False, True, False],
            "hsts": [True, True, False, True],
        })
        df2 = df.copy()
        df2.loc[0, "spoofable"] = False
        df2.to_csv(p2, index=False)
        summary: dict = {}
        md = round2_stability(df, p2, summary)
        assert summary["round2"]["matched_n"] == 4
        assert summary["round2"]["spoofable_to_protected"] == 1
        assert "secret-alpha.com" not in md


def test_disclosure_fix_recommendations():
    from make_disclosure_packet import _fix_recommendation
    r_missing = pd.Series({"domain": "x.bd", "email_domain": "x.bd", "dmarc_count": 0, "dmarc_valid": False, "p": None, "pct": None})
    assert "Publish TXT at _dmarc.x.bd" in _fix_recommendation(r_missing)
    r_none = pd.Series({"domain": "x.bd", "email_domain": "mail.x.bd", "dmarc_count": 1, "dmarc_valid": True, "p": "none", "pct": 100})
    assert "Upgrade _dmarc.mail.x.bd from p=none" in _fix_recommendation(r_none)
