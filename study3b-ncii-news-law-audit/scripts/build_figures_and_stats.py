"""Generate quantitative summary statistics and 4 publication-grade programmatic matplotlib figures
for Study 3B (Option 1B): Bangladesh Deepfake, NCII & Sextortion News + Statutory Audit.

Zero fabricated data — strictly plots:
  - Fig 1: Annual Incident Trajectory & Synthetic/Deepfake Emergence (2018-2026, n=108 news cases)
  - Fig 2: Platform, Offense & Justice-Pipeline Profile (n=108 anonymised BD incidents)
  - Fig 3: Official PCSW 2024 Monthly Complaint Volume (BSS/Bangladesh Police HQ, N=9,117)
           contrasted with news-reporting invisibility (0 PCSW mentions in 108 cases)
  - Fig 4: Cross-Jurisdictional Statutory Readiness Heatmap (BD vs IN vs UK vs AU vs EU, 10 criteria)
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent  # study3b-ncii-news-law-audit/
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "paper" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.3,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.edgecolor": "#cbd5e1",
    "axes.linewidth": 0.9,
    "figure.facecolor": "#ffffff",
    "axes.facecolor": "#ffffff",
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})

NAVY = "#0f3460"
TEAL = "#1d6f8a"
AMBER = "#c47d17"
CORAL = "#b83b3b"
GREEN = "#1b6b45"
SLATE = "#64748b"


def wilson_ci(k: int, n: int, z: float = 1.95996) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    half = z * np.sqrt((p * (1 - p) + z**2 / (4 * n)) / n) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def parse_score(cell: str) -> float:
    return float(cell.strip().split()[0])


def main() -> None:
    rows = list(csv.DictReader((DATA_DIR / "anonymised_bd_ncii_deepfake_cases.csv").open(encoding="utf-8")))
    inc = [r for r in rows if r["record_kind"] == "incident_case"]
    n_inc = len(inc)

    # ---- Figure 1: Annual emergence of synthetic/deepfake vs non-synthetic NCII ----
    years = list(range(2018, 2027))
    nonsyn = np.array([sum(1 for r in inc if int(r["year"]) == y and r["media_type"] == "non_synthetic_or_unspecified_intimate") for y in years])
    morph = np.array([sum(1 for r in inc if int(r["year"]) == y and r["media_type"] == "morphed_edited_fake") for y in years])
    dfake = np.array([sum(1 for r in inc if int(r["year"]) == y and r["media_type"] == "ai_deepfake") for y in years])

    fig, ax = plt.subplots(figsize=(8.2, 4.1))
    x = np.arange(len(years))
    ax.bar(x, nonsyn, width=0.66, color=NAVY, label=f"Non-synthetic / unspecified intimate (n = {nonsyn.sum()})")
    ax.bar(x, morph, width=0.66, bottom=nonsyn, color=AMBER, label=f"Morphed / edited fake (n = {morph.sum()})")
    ax.bar(x, dfake, width=0.66, bottom=nonsyn + morph, color=CORAL, label=f"AI deepfake (n = {dfake.sum()})")
    tots = nonsyn + morph + dfake
    for xi, tot, d in zip(x, tots, dfake):
        lbl = f"{tot}" if d == 0 else f"{tot}\n(AI:{d})"
        ax.text(xi, tot + 0.55, lbl, ha="center", va="bottom", fontsize=7.8, color="#1e293b")
    ax.set_xticks(x)
    ax.set_xticklabels([str(y) for y in years])
    ax.set_ylabel("Reported Incident Articles (Anonymised)")
    ax.set_title("Reported NCII, Sextortion & Deepfake Incidents in Bangladesh News (2018–2026)")
    ax.set_ylim(0, max(tots) * 1.24)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=False, loc="upper left", fontsize=8.3)
    fig.savefig(OUT_DIR / "fig1_annual_emergence.png")
    plt.close(fig)

    # ---- Figure 2: Dual-panel Platform Share + Justice/Harm Indicators ----
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.0), gridspec_kw={"width_ratios": [1.0, 1.15]})

    plat_counts = Counter(
        "facebook_messenger" if r["primary_platform"] == "facebook" else r["primary_platform"]
        for r in inc
    )
    plat_labels_map = {
        "facebook_messenger": "Facebook / Messenger",
        "unspecified": "Unspecified platform",
        "whatsapp_imo_telegram": "WhatsApp / IMO / Telegram",
        "instagram_tiktok_snap": "Instagram / TikTok / Snap",
        "website_porn_site": "Web / porn site",
        "youtube": "YouTube",
        "facebook": "Facebook (v1 tag)",
        "other_social": "Other social",
        "phone_sms_email": "Phone / SMS / Email",
    }
    p_items = [(plat_labels_map.get(k, k), v) for k, v in plat_counts.most_common()]
    # Group tiny tail into 'Other'
    top_p = p_items[:6]
    other_n = sum(v for _, v in p_items[6:])
    if other_n:
        top_p.append(("Other / singletons", other_n))
    py = np.arange(len(top_p))
    pvals = [v / n_inc * 100 for _, v in top_p]
    ax1.barh(py, pvals, color=TEAL, height=0.64)
    for yi, (lbl, cnt), pct in zip(py, top_p, pvals):
        ax1.text(pct + 1.0, yi, f"{cnt} ({pct:.1f}%)", va="center", fontsize=7.6, color="#1e293b")
    ax1.set_yticks(py)
    ax1.set_yticklabels([lbl for lbl, _ in top_p], fontsize=8.1)
    ax1.invert_yaxis()
    ax1.set_xlim(0, max(pvals) * 1.28)
    ax1.set_xlabel("% of Incident Cases")
    ax1.set_title("(A) Primary Platform Mentioned", fontsize=10.2)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="x", linestyle="--", alpha=0.3)

    # Panel B: Key harm & justice-system indicators with 95% Wilson CIs
    indicators = [
        ("Case / GD filed", sum(int(r["case_or_gd_filed"]) for r in inc), NAVY),
        ("Arrest reported", sum(int(r["arrest_reported"]) for r in inc), NAVY),
        ("Student victim cue", sum(int(r["victim_student_cue"]) for r in inc), TEAL),
        ("CID / Cyber Police", sum(int(r["cid_or_cyber_police"]) for r in inc), TEAL),
        ("Minor victim cue", sum(int(r["victim_minor_cue"]) for r in inc), AMBER),
        ("DSA 2018 cited", sum(int(r["law_dsa_2018"]) for r in inc), SLATE),
        ("Tribunal / verdict", sum(int(r["tribunal_or_verdict"]) for r in inc), SLATE),
        ("Suicide harm noted", sum(int(r["suicide_harm_mentioned"]) for r in inc), CORAL),
        ("Pornography Act 2012", sum(int(r["law_pornography_act"]) for r in inc), SLATE),
        ("PCSW unit mentioned", sum(int(r["pcsw_mentioned"]) for r in inc), CORAL),
    ]
    iy = np.arange(len(indicators))
    pcts = [k / n_inc * 100 for _, k, _ in indicators]
    lo_err = [pcts[i] - wilson_ci(indicators[i][1], n_inc)[0] * 100 for i in range(len(indicators))]
    hi_err = [wilson_ci(indicators[i][1], n_inc)[1] * 100 - pcts[i] for i in range(len(indicators))]
    ax2.barh(iy, pcts, color=[c for _, _, c in indicators], height=0.66,
             xerr=[lo_err, hi_err], error_kw=dict(ecolor="#334155", lw=0.8, capsize=2))
    for i, (lbl, k, _) in enumerate(indicators):
        hi_x = pcts[i] + hi_err[i]
        ax2.text(hi_x + 1.2, i, f"{k}/{n_inc} ({pcts[i]:.1f}%)", va="center", fontsize=7.2, color="#1e293b")
    ax2.set_yticks(iy)
    ax2.set_yticklabels([lbl for lbl, _, _ in indicators], fontsize=7.9)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 102)
    ax2.set_xlabel("% of Incidents (95% Wilson CI)")
    ax2.set_title("(B) Harm, Justice & Legal Citations", fontsize=10.2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="x", linestyle="--", alpha=0.3)

    fig.suptitle(f"Platform, Harm & Justice Profile of Reported BD NCII/Sextortion Cases (n = {n_inc})",
                 fontsize=11.2, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(OUT_DIR / "fig2_platform_justice_profile.png")
    plt.close(fig)

    # ---- Figure 3: Official PCSW 2024 Monthly Volume (BSS/Bangladesh Police HQ, N=9,117) ----
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    pcsw_2024 = [715, 653, 723, 730, 773, 842, 710, 630, 979, 881, 714, 767]
    assert sum(pcsw_2024) == 9117
    fig, ax = plt.subplots(figsize=(8.2, 3.8))
    mx = np.arange(12)
    bars = ax.bar(mx, pcsw_2024, color=TEAL, width=0.68, label="PCSW monthly complaints (2024, official BSS/Police HQ)")
    mean_v = np.mean(pcsw_2024)
    ax.axhline(mean_v, color=CORAL, linestyle="--", lw=1.4, label=f"Monthly mean = {mean_v:.0f} (Total = 9,117)")
    for xi, val in zip(mx, pcsw_2024):
        ax.text(xi, val + 15, str(val), ha="center", va="bottom", fontsize=7.6, color="#1e293b")
    ax.annotate("Peak: 979\n(Sep 2024)", xy=(8, 979), xytext=(9.35, 1005),
                fontsize=7.6, color=NAVY, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.0))
    ax.set_xticks(mx)
    ax.set_xticklabels(months)
    ax.set_ylabel("Complaints Received by PCSW")
    ax.set_ylim(0, 1140)
    ax.set_title("Official PCSW Monthly Cyber-Harassment Complaints (2024, N = 9,117) vs. 0 News Mentions")
    ax.text(0.015, 0.06, f"Contrast: 0 of {n_inc} (0.0%) news-reported NCII/sextortion cases (2018–2026) cited PCSW.",
            transform=ax.transAxes, fontsize=7.8, color=CORAL, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", fc="#fdf2f0", ec=CORAL, lw=0.7))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=False, loc="upper left", fontsize=8.0)
    fig.savefig(OUT_DIR / "fig3_pcsw_2024_monthly.png")
    plt.close(fig)

    # ---- Figure 4: Cross-Jurisdictional Statutory Readiness Heatmap ----
    srows = list(csv.DictReader((DATA_DIR / "statutory_rubric_matrix.csv").open(encoding="utf-8")))
    crit_labels = [
        "Explicit NCII offence",
        "Explicit deepfake creation",
        "Explicit sextortion def.",
        "Aggravated minor / CSAM",
        "Mandatory takedown SLA",
        "Independent safety regulator",
        "Digital evidence law",
        "Victim anonymity shield",
        "Synthetic-media labelling",
        "Public disaggregated stats",
    ]
    j_cols = [
        ("bangladesh_2012_2026", "Bangladesh\n(2012–2026)"),
        ("india_it_act_bns_2026", "India\n(IT/BNS/2026)"),
        ("united_kingdom_2023_2025", "UK\n(OSA/DUAA)"),
        ("australia_osa_2021_2024", "Australia\n(OSA/Crim.Code)"),
        ("eu_dsa_2022_dir_2024_1385", "EU\n(DSA/Dir.2024)"),
    ]
    mat = np.array([[parse_score(sr[col]) for col, _ in j_cols] for sr in srows])
    totals = mat.sum(axis=0)

    fig, ax = plt.subplots(figsize=(8.6, 5.1))
    cmap = matplotlib.colors.ListedColormap(["#f8d7da", "#fff3cd", "#d1e7dd"])
    bounds = [-0.1, 0.25, 0.75, 1.1]
    norm = matplotlib.colors.BoundaryNorm(bounds, cmap.N)
    im = ax.imshow(mat, cmap=cmap, norm=norm, aspect="auto")

    txt_map = {0.0: "Absent\n(0)", 0.5: "Partial\n(0.5)", 1.0: "Enacted\n(1)"}
    for ri in range(mat.shape[0]):
        for ci in range(mat.shape[1]):
            v = mat[ri, ci]
            tc = "#7f1d1d" if v == 0 else ("#78350f" if v == 0.5 else "#064e3b")
            ax.text(ci, ri, txt_map[v], ha="center", va="center", fontsize=7.8, fontweight="bold", color=tc)

    xlabels = [f"{lbl}\n[{tot:.1f}/10]" for (_, lbl), tot in zip(j_cols, totals)]
    ax.set_xticks(np.arange(len(j_cols)))
    ax.set_xticklabels(xlabels, fontsize=8.4, fontweight="bold")
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(crit_labels)))
    ax.set_yticklabels(crit_labels, fontsize=8.6)
    for xedge in np.arange(-0.5, len(j_cols), 1):
        ax.axvline(xedge, color="#ffffff", lw=1.6)
    for yedge in np.arange(-0.5, len(crit_labels), 1):
        ax.axhline(yedge, color="#ffffff", lw=1.6)
    ax.set_title("Cross-Jurisdictional NCII & Deepfake Statutory Readiness Rubric (Max = 10.0)",
                 pad=40, fontsize=11.0, fontweight="bold", color=NAVY)
    fig.savefig(OUT_DIR / "fig4_statutory_heatmap.png")
    plt.close(fig)

    # Save exact stats + Fisher exact test (synthetic vs non-synthetic: arrest, minor, suicide)
    syn = [r for r in inc if r["media_type"] in ("ai_deepfake", "morphed_edited_fake")]
    nsyn = [r for r in inc if r["media_type"] == "non_synthetic_or_unspecified_intimate"]
    def fisher_test(flag: str) -> dict:
        a = sum(int(r[flag]) for r in syn)
        b = len(syn) - a
        c = sum(int(r[flag]) for r in nsyn)
        d = len(nsyn) - c
        orr, pv = stats.fisher_exact([[a, b], [c, d]])
        return {"syn": f"{a}/{len(syn)}", "nonsyn": f"{c}/{len(nsyn)}", "or": round(float(orr), 2), "p": round(float(pv), 4)}

    # Fisher exact: Bengali vs English share
    en_n = sum(1 for r in inc if r["language"] == "en")
    bn_n = sum(1 for r in inc if r["language"] == "bn")
    en_df = sum(1 for r in inc if r["language"] == "en" and r["media_type"] == "ai_deepfake")
    bn_df = sum(1 for r in inc if r["language"] == "bn" and r["media_type"] == "ai_deepfake")
    df_lang_or, df_lang_p = stats.fisher_exact([[en_df, en_n - en_df], [bn_df, bn_n - bn_df]])

    # Pre-2023 vs 2023-2026 synthetic share
    pre23 = [r for r in inc if int(r["year"]) <= 2022]
    post23 = [r for r in inc if int(r["year"]) >= 2023]
    pre_df = sum(1 for r in pre23 if r["media_type"] == "ai_deepfake")
    post_df = sum(1 for r in post23 if r["media_type"] == "ai_deepfake")
    df_era_or, df_era_p = stats.fisher_exact([[post_df, len(post23) - post_df], [pre_df, len(pre23) - pre_df]])

    stats_out = {
        "n_incidents": n_inc,
        "n_commentary": len(rows) - n_inc,
        "bn_incidents": bn_n,
        "en_incidents": en_n,
        "statutory_totals": {lbl.replace("\n", " "): float(tot) for (_, lbl), tot in zip(j_cols, totals)},
        "pcsw_2024_total": sum(pcsw_2024),
        "pcsw_2024_mean": round(float(mean_v), 1),
        "fisher_synthetic_vs_nonsyn": {
            "arrest_reported": fisher_test("arrest_reported"),
            "case_or_gd_filed": fisher_test("case_or_gd_filed"),
            "victim_minor_cue": fisher_test("victim_minor_cue"),
            "victim_student_cue": fisher_test("victim_student_cue"),
            "suicide_harm_mentioned": fisher_test("suicide_harm_mentioned"),
        },
        "deepfake_en_vs_bn": {"en": f"{en_df}/{en_n}", "bn": f"{bn_df}/{bn_n}", "or": round(float(df_lang_or), 2), "p": round(float(df_lang_p), 5)},
        "deepfake_2023_2026_vs_2018_2022": {"post23": f"{post_df}/{len(post23)}", "pre23": f"{pre_df}/{len(pre23)}", "p": round(float(df_era_p), 5)},
        "wilson_cis": {
            k: {
                "k": sum(int(r[k]) for r in inc),
                "pct": round(100 * sum(int(r[k]) for r in inc) / n_inc, 1),
                "ci95": [round(100 * x, 1) for x in wilson_ci(sum(int(r[k]) for r in inc), n_inc)],
            }
            for k in (
                "case_or_gd_filed", "arrest_reported", "tribunal_or_verdict", "pcsw_mentioned",
                "cid_or_cyber_police", "victim_minor_cue", "victim_student_cue",
                "suicide_harm_mentioned", "law_dsa_2018", "law_pornography_act",
                "law_csa_2023", "law_cso_2025", "law_evidence_act",
            )
        },
    }
    (DATA_DIR / "analysis_stats.json").write_text(json.dumps(stats_out, indent=2), encoding="utf-8")
    print(json.dumps(stats_out, indent=2))
    print("Generated 4 figures in:", OUT_DIR)


if __name__ == "__main__":
    main()
