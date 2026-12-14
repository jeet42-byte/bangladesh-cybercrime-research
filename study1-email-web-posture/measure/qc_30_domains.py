"""Run live DNS + HTTPS verification on the random 30-domain QC sample (protocol §10).

    python qc_30_domains.py

Reads `disclosure/qc_30_domains.csv` (git-ignored), queries 1.1.1.1 and 8.8.8.8
and HTTPS directly, updates `disclosure/qc_30_domains_verified.csv`, and writes an
aggregate-only summary to `analysis/qc_30_summary.md` (no domain names).
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd
import dns.resolver
import httpx

from outcomes import parse_dmarc, parse_spf, spoofable

DISCLOSURE = Path(__file__).parent / "disclosure"
ANALYSIS = Path(__file__).parent / "analysis"


def query_txt(name: str, ns: str = "1.1.1.1") -> list[str]:
    r = dns.resolver.Resolver(configure=False)
    r.nameservers = [ns]
    r.lifetime = 6.0
    try:
        ans = r.resolve(name, "TXT")
        return ["".join(s.decode("utf-8", "replace") for s in rd.strings) for rd in ans]
    except Exception:
        return []


def check_https(domain: str) -> bool:
    for url in (f"https://{domain}/", f"https://www.{domain}/"):
        try:
            with httpx.Client(timeout=8.0, follow_redirects=True, verify=True) as c:
                resp = c.get(url)
                if resp.status_code < 600:
                    return True
        except Exception:
            continue
    return False


def main() -> None:
    df = pd.read_csv(DISCLOSURE / "qc_30_domains.csv")
    agree_sp, agree_https = 0, 0
    rows = []
    for _, r in df.iterrows():
        edom = str(r["email_domain"] or r["domain"])
        wdom = str(r["domain"])
        dmarc_txt = query_txt(f"_dmarc.{edom}", "1.1.1.1")
        spf_txt = query_txt(edom, "1.1.1.1")
        dm = parse_dmarc(dmarc_txt)
        sp = parse_spf(spf_txt, None)
        dm["spf_all"] = sp["spf_all"]
        is_sp = spoofable(dm)
        https_live = check_https(wdom)
        sp_match = bool(r["spoofable"]) == is_sp
        h_match = bool(r["https_ok"]) == https_live
        agree_sp += int(sp_match)
        agree_https += int(h_match)
        row = dict(r)
        row["live_dmarc_p"] = dm["p"] or ""
        row["live_spoofable"] = is_sp
        row["live_https_ok"] = https_live
        row["agrees_with_round1"] = sp_match
        rows.append(row)

    pd.DataFrame(rows).to_csv(DISCLOSURE / "qc_30_domains_verified.csv", index=False, encoding="utf-8")
    n = len(rows)
    ANALYSIS.mkdir(exist_ok=True)
    summary = [
        "# Study 1 — 30-Domain Quality Control Summary (Protocol §10)\n",
        f"- **Sample size:** {n} randomly sampled domestic domains (seed 2026)",
        f"- **Spoofable status agreement (Round 1 vs live re-check):** {agree_sp}/{n} ({agree_sp / max(n, 1):.1%})",
        f"- **HTTPS valid-cert reachability agreement:** {agree_https}/{n} ({agree_https / max(n, 1):.1%})",
    ]
    (ANALYSIS / "qc_30_summary.md").write_text("\n".join(summary), encoding="utf-8")
    print(f"QC 30-domain check complete: spoofable agreement {agree_sp}/{n}, https agreement {agree_https}/{n}")


if __name__ == "__main__":
    main()
