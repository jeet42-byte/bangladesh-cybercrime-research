"""Generate private responsible-disclosure packets and 30-domain QC sheet.

    python make_disclosure_packet.py results_1.csv

Outputs go to `disclosure/` (git-ignored). Zero institution or domain names are
printed to stdout.
"""
from __future__ import annotations

import csv
import random
import sys
from pathlib import Path

import pandas as pd

from analyse import prep

OUT = Path(__file__).parent / "disclosure"


def _fix_recommendation(row: pd.Series) -> str:
    dom = row["email_domain"] or row["domain"]
    dmarc_cnt = int(row.get("dmarc_count", 0) or 0)
    dmarc_valid = bool(row.get("dmarc_valid", False))
    p = str(row.get("p") or "").lower()
    pct = row.get("pct")
    if dmarc_cnt == 0:
        return f"Publish TXT at _dmarc.{dom}: v=DMARC1; p=quarantine; rua=mailto:dmarc@{dom}; fo=1 (then tighten to p=reject)."
    if dmarc_cnt > 1:
        return f"Remove duplicate _dmarc.{dom} TXT records so only one valid v=DMARC1; p=quarantine/reject record remains."
    if not dmarc_valid:
        return f"Fix syntax errors in _dmarc.{dom} (check semicolons and p= tag) and set p=quarantine or p=reject."
    if p == "none":
        return f"Upgrade _dmarc.{dom} from p=none to p=quarantine (and subsequently p=reject) after reviewing rua reports."
    if pd.notna(pct) and float(pct) < 100:
        return f"Increase pct={int(float(pct))} to pct=100 (or remove pct=) in _dmarc.{dom} for full enforcement."
    return f"Review _dmarc.{dom} and secondary domain records."


def _write_packet(df: pd.DataFrame, sectors: list[str], md_name: str, csv_name: str, title: str, guidance: str) -> int:
    sub = df[df["sector"].isin(sectors) & (df["spoofable"] | df["any_domain_spoofable"])].copy()
    sub = sub.sort_values(["sector", "institution"])
    rows = []
    for _, r in sub.iterrows():
        rows.append({
            "institution": r["institution"],
            "sector": r["sector"],
            "analysis_group": r["analysis_group"],
            "website_domain": r["domain"],
            "primary_email_domain": r["email_domain"],
            "spoofable_primary": bool(r["spoofable"]),
            "any_domain_spoofable": bool(r["any_domain_spoofable"]),
            "dmarc_count": r["dmarc_count"],
            "dmarc_valid": bool(r["dmarc_valid"]),
            "dmarc_p": r["p"] if pd.notna(r["p"]) else "",
            "dmarc_pct": r["pct"] if pd.notna(r["pct"]) else "",
            "spf_all": r["spf_all"] if pd.notna(r["spf_all"]) else "",
            "https_valid_cert": bool(r["https_ok"] and r["cert_valid"]),
            "accepts_legacy_tls": bool(r["accepts_legacy_tls"]),
            "recommended_action": _fix_recommendation(r),
        })
    pd.DataFrame(rows).to_csv(OUT / csv_name, index=False, encoding="utf-8")

    lines = [
        f"# {title}",
        "",
        guidance,
        "",
        f"**Institutions requiring attention:** {len(rows)} (primary spoofable: {int(sub['spoofable'].sum())}; secondary/alternate domain only: {int((~sub['spoofable'] & sub['any_domain_spoofable']).sum())}).",
        "",
        "| Institution | Sector | Website | Email Domain | Primary Spoofable | DMARC `p` | Recommended Action |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['institution']} | {r['sector']} | `{r['website_domain']}` | `{r['primary_email_domain']}` | "
            f"{'Yes' if r['spoofable_primary'] else 'Secondary only'} | `{r['dmarc_p'] or 'missing/invalid'}` | {r['recommended_action']} |"
        )
    (OUT / md_name).write_text("\n".join(lines), encoding="utf-8")
    return len(rows)


def _write_qc_30(df: pd.DataFrame) -> int:
    dom = df[df["analysis_group"].fillna("domestic").eq("domestic")].sort_values("domain").reset_index(drop=True)
    rng = random.Random(2026)
    idx = sorted(rng.sample(range(len(dom)), min(30, len(dom))))
    sample = dom.iloc[idx]
    cols = ["domain", "email_domain", "sector", "dmarc_count", "dmarc_valid", "p", "pct", "spf_all", "spoofable", "https_ok", "cert_valid"]
    out = sample[cols].copy()
    out["manual_dig_dmarc"] = ""
    out["manual_browser_https_ok"] = ""
    out["agrees_with_round1"] = ""
    out["notes"] = ""
    out.to_csv(OUT / "qc_30_domains.csv", index=False, encoding="utf-8")
    return len(out)


def main(results_csv: str) -> None:
    OUT.mkdir(exist_ok=True)
    df = prep(results_csv)
    n_gov = _write_packet(
        df, ["GOV-MIN", "GOV-AGY"],
        "disclosure_bgd_egov_cirt.md", "disclosure_bgd_egov_cirt.csv",
        "Private Vulnerability Notification — Government Ministries & Agencies (BGD e-GOV CIRT)",
        "Prepared from passive DNS measurements (3 Dec 2026) for private transmission to BGD e-GOV CIRT at least 60 days prior to academic publication (Protocol §9).",
    )
    n_fin = _write_packet(
        df, ["FIN-BANK", "FIN-MFS"],
        "disclosure_bangladesh_bank.md", "disclosure_bangladesh_bank.csv",
        "Private Vulnerability Notification — Scheduled Banks & MFS/PSPs (Bangladesh Bank ICT Security / BGD e-GOV CIRT)",
        "Prepared from passive DNS measurements (3 Dec 2026) in alignment with Bangladesh Bank Guideline on ICT Security v4.0 (SPF/DKIM/DMARC controls), for private transmission at least 60 days prior to academic publication (Protocol §9).",
    )
    n_qc = _write_qc_30(df)
    print(f"wrote private disclosure packets (gov={n_gov}, fin={n_fin}) and qc_30_domains ({n_qc}) to {OUT}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "results_1.csv")
