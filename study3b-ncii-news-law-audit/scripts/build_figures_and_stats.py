"""Compute Reviewer-#2-ready stats: exact denominators, normalised rates, unconfounded 2023-2026
Fisher test, exact conditional OR CIs, PCSW 2021-2026 denominator (0/84), % of specified,
baseline reconciliation, and duplicate-event sensitivity note. Also upgrades fig1-fig3.
"""
from __future__ import annotations

import csv
import json
import re
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_DIR = ROOT / "paper" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)
ARTICLES_JSONL = Path(r"E:\crime auto\bangladesh-crime-monitor\backend\.backfill-cyber\articles.jsonl")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9.3,
    "axes.titlesize": 10.8,
    "axes.titleweight": "bold",
    "axes.edgecolor": "#cbd5e1",
    "axes.linewidth": 0.9,
    "figure.facecolor": "#ffffff",
    "axes.facecolor": "#ffffff",
    "savefig.dpi": 240,
    "savefig.bbox": "tight",
})

NAVY, TEAL, AMBER, CORAL, GREEN, SLATE = "#0f3460", "#1d6f8a", "#c47d17", "#b83b3b", "#1b6b45", "#64748b"


def wilson_ci(k: int, n: int, z: float = 1.95996) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    half = z * np.sqrt((p * (1 - p) + z**2 / (4 * n)) / n) / denom
    return (max(0.0, center - half), min(1.0, center + half))


def fisher_with_ci(a: int, b: int, c: int, d: int) -> dict:
    table = [[a, b], [c, d]]
    _, p = stats.fisher_exact(table)
    res = stats.contingency.odds_ratio(table, kind="conditional")
    ci = res.confidence_interval(confidence_level=0.95)
    return {
        "table": table,
        "or": None if np.isinf(res.statistic) else round(float(res.statistic), 2),
        "or_inf": bool(np.isinf(res.statistic)),
        "ci95_low": round(float(ci.low), 2),
        "ci95_high": None if np.isinf(ci.high) else round(float(ci.high), 2),
        "p": round(float(p), 5),
    }


def parse_score(cell: str) -> float:
    return float(cell.strip().split()[0])


def main() -> None:
    # 1. Compute full corpus denominators (N=1,964 unique articles)
    art_yr: Counter[int] = Counter()
    art_lang: Counter[str] = Counter()
    art_out: Counter[str] = Counter()
    seen: set[str] = set()
    with ARTICLES_JSONL.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not line.strip():
                continue
            o = json.loads(line)
            u = (o.get("url") or "").strip().lower()
            if u in seen:
                continue
            seen.add(u)
            m = re.search(r"(20\d{2})", str(o.get("published", "")))
            if m:
                art_yr[int(m.group(1))] += 1
            art_lang["bn" if re.search(r"[\u0980-\u09FF]", o.get("title", "")) else "en"] += 1
            art_out[o.get("outlet", "?")] += 1

    rows = list(csv.DictReader((DATA_DIR / "anonymised_bd_ncii_deepfake_cases.csv").open(encoding="utf-8")))
    inc = [r for r in rows if r["record_kind"] == "incident_case"]
    n_inc = len(inc)
    years = list(range(2018, 2027))

    # ---- Figure 1 (UPGRADED): Stacked Bars + Secondary Line for Rate per 100 Articles ----
    nonsyn = np.array([sum(1 for r in inc if int(r["year"]) == y and r["media_type"] == "non_synthetic_or_unspecified_intimate") for y in years])
    morph = np.array([sum(1 for r in inc if int(r["year"]) == y and r["media_type"] == "morphed_edited_fake") for y in years])
    dfake = np.array([sum(1 for r in inc if int(r["year"]) == y and r["media_type"] == "ai_deepfake") for y in years])
    tots = nonsyn + morph + dfake
    rates = np.array([100.0 * tots[i] / art_yr[years[i]] for i in range(len(years))])

    fig, ax1 = plt.subplots(figsize=(8.6, 4.3))
    x = np.arange(len(years))
    ax1.bar(x, nonsyn, width=0.64, color=NAVY, label=f"Non-synthetic / unspecified (n = {nonsyn.sum()})")
    ax1.bar(x, morph, width=0.64, bottom=nonsyn, color=AMBER, label=f"Morphed / edited fake (n = {morph.sum()})")
    ax1.bar(x, dfake, width=0.64, bottom=nonsyn + morph, color=CORAL, label=f"AI deepfake (n = {dfake.sum()})")
    for xi, tot, d in zip(x, tots, dfake):
        lbl = f"{tot}" if d == 0 else f"{tot}\n(AI:{d})"
        ax1.text(xi, tot + 0.55, lbl, ha="center", va="bottom", fontsize=7.4, color="#1e293b")
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{y}\n(N={art_yr[y]})" for y in years], fontsize=7.8)
    ax1.set_ylabel("Reported Incident Articles (count)", color=NAVY)
    ax1.set_ylim(0, max(tots) * 1.30)
    ax1.spines["top"].set_visible(False)
    ax1.grid(axis="y", linestyle="--", alpha=0.3)

    ax2 = ax1.twinx()
    ax2.plot(x, rates, color=GREEN, marker="o", lw=1.9, markersize=5, linestyle="--",
             label="Incident rate per 100 cybercrime articles (%)")
    ax2.set_ylabel("Normalised Rate (% of Cybercrime Articles)", color=GREEN)
    ax2.set_ylim(0, 10.5)
    ax2.spines["top"].set_visible(False)
    ax2.tick_params(axis="y", colors=GREEN)
    # Annotate 2021 and 2026 rates cleanly
    ax2.text(3, rates[3] + 0.45, f"{rates[3]:.1f}%", color=GREEN, fontsize=7.3, fontweight="bold", ha="center")
    ax2.text(8, rates[8] + 0.45, f"{rates[8]:.1f}%", color=GREEN, fontsize=7.3, fontweight="bold", ha="center")

    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax2.get_legend_handles_labels()
    ax1.legend(h1 + h2, l1 + l2, frameon=False, loc="upper left", ncol=2, fontsize=7.6)
    ax1.set_title("Reported NCII, Sextortion & Deepfake Incident Articles and Normalised Rates (2018–2026)", pad=10)
    fig.savefig(OUT_DIR / "fig1_annual_emergence.png")
    plt.close(fig)

    # ---- Figure 2: Clean labels + PCSW 2021-2026 eligible denominator (0/84) ----
    inc_post20 = [r for r in inc if int(r["year"]) >= 2021]
    n_post20 = len(inc_post20)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.5, 4.1), gridspec_kw={"width_ratios": [1.0, 1.18]})

    plat_counts = Counter(
        "facebook_messenger" if r["primary_platform"] == "facebook" else r["primary_platform"]
        for r in inc
    )
    pmap = {
        "facebook_messenger": "Facebook / Messenger",
        "unspecified": "Unspecified platform",
        "whatsapp_imo_telegram": "WhatsApp / IMO / Telegram",
        "instagram_tiktok_snap": "Instagram / TikTok / Snap",
        "youtube": "YouTube",
        "other_social": "Other social",
        "phone_sms_email": "Phone / SMS / Email",
        "website_porn_site": "Web / porn site",
    }
    p_items = [(pmap.get(k, k), v) for k, v in plat_counts.most_common()]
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
    ax1.set_xlim(0, max(pvals) * 1.30)
    ax1.set_xlabel("% of Incident Articles (n = 96)")
    ax1.set_title("(A) Primary Platform Mentioned", fontsize=10.1)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    ax1.grid(axis="x", linestyle="--", alpha=0.3)

    indicators = [
        ("Case / GD filed", sum(int(r["case_or_gd_filed"]) for r in inc), n_inc, NAVY),
        ("Arrest reported", sum(int(r["arrest_reported"]) for r in inc), n_inc, NAVY),
        ("Student victim cue", sum(int(r["victim_student_cue"]) for r in inc), n_inc, TEAL),
        ("CID / Cyber Police", sum(int(r["cid_or_cyber_police"]) for r in inc), n_inc, TEAL),
        ("Minor victim cue", sum(int(r["victim_minor_cue"]) for r in inc), n_inc, AMBER),
        ("DSA 2018 cited", sum(int(r["law_dsa_2018"]) for r in inc), n_inc, SLATE),
        ("Tribunal / verdict", sum(int(r["tribunal_or_verdict"]) for r in inc), n_inc, SLATE),
        ("Suicide harm noted", sum(int(r["suicide_harm_mentioned"]) for r in inc), n_inc, CORAL),
        ("Pornography Act 2012", sum(int(r["law_pornography_act"]) for r in inc), n_inc, SLATE),
        ("PCSW cited (2021–26)*", sum(int(r["pcsw_mentioned"]) for r in inc_post20), n_post20, CORAL),
    ]
    iy = np.arange(len(indicators))
    pcts = [k / den * 100 for _, k, den, _ in indicators]
    lo_err = [pcts[i] - wilson_ci(indicators[i][1], indicators[i][2])[0] * 100 for i in range(len(indicators))]
    hi_err = [wilson_ci(indicators[i][1], indicators[i][2])[1] * 100 - pcts[i] for i in range(len(indicators))]
    ax2.barh(iy, pcts, color=[c for _, _, _, c in indicators], height=0.66,
             xerr=[lo_err, hi_err], error_kw=dict(ecolor="#334155", lw=0.8, capsize=2))
    for i, (lbl, k, den, _) in enumerate(indicators):
        ax2.text(pcts[i] + hi_err[i] + 1.2, i, f"{k}/{den} ({pcts[i]:.1f}%)", va="center", fontsize=7.2, color="#1e293b")
    ax2.set_yticks(iy)
    ax2.set_yticklabels([lbl for lbl, _, _, _ in indicators], fontsize=7.9)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 104)
    ax2.set_xlabel("% of Eligible Articles (95% Wilson CI)")
    ax2.set_title("(B) Harm, Justice & Legal Citations", fontsize=10.1)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.grid(axis="x", linestyle="--", alpha=0.3)

    fig.suptitle(f"Platform, Harm & Justice Profile of Reported BD NCII/Sextortion Articles (n = {n_inc})",
                 fontsize=11.0, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(OUT_DIR / "fig2_platform_justice_profile.png")
    plt.close(fig)

    # ---- Figure 3: PCSW 2024 monthly volume vs valid 2021-2026 denominator (0/84) ----
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    pcsw_2024 = [715, 653, 723, 730, 773, 842, 710, 630, 979, 881, 714, 767]
    fig, ax = plt.subplots(figsize=(8.2, 3.85))
    mx = np.arange(12)
    ax.bar(mx, pcsw_2024, color=TEAL, width=0.68, label="PCSW monthly complaints (2024, official BSS/Police HQ)")
    mean_v = float(np.mean(pcsw_2024))
    ax.axhline(mean_v, color=CORAL, linestyle="--", lw=1.4, label=f"Monthly mean = {mean_v:.0f} (Total = 9,117)")
    for xi, val in zip(mx, pcsw_2024):
        ax.text(xi, val + 16, str(val), ha="center", va="bottom", fontsize=7.5, color="#1e293b")
    ax.annotate("Peak: 979\n(Sep 2024)", xy=(8, 979), xytext=(9.35, 1005),
                fontsize=7.6, color=NAVY, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.0))
    ax.set_xticks(mx)
    ax.set_xticklabels(months)
    ax.set_ylabel("Complaints Received by PCSW")
    ax.set_ylim(0, 1140)
    ax.set_title("Official PCSW Monthly Complaints (2024, N = 9,117) vs. 0 Post-Launch News Mentions")
    ax.text(0.015, 0.06, f"Contrast: 0 of {n_post20} (0.0%, 95% CI 0.0–4.4%) post-launch news articles (2021–2026) cited PCSW.",
            transform=ax.transAxes, fontsize=7.6, color=CORAL, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", fc="#fdf2f0", ec=CORAL, lw=0.7))
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend(frameon=False, loc="upper left", fontsize=8.0)
    fig.savefig(OUT_DIR / "fig3_pcsw_2024_monthly.png")
    plt.close(fig)

    # ---- Figure 4: Unchanged clean statutory heatmap (regenerated for reproducibility) ----
    srows = list(csv.DictReader((DATA_DIR / "statutory_rubric_matrix.csv").open(encoding="utf-8")))
    crit_labels = [
        "Explicit NCII offence", "Explicit deepfake creation", "Explicit sextortion def.",
        "Aggravated minor / CSAM", "Mandatory takedown SLA", "Independent safety regulator",
        "Digital evidence law", "Victim anonymity shield", "Synthetic-media labelling",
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
    norm = matplotlib.colors.BoundaryNorm([-0.1, 0.25, 0.75, 1.1], cmap.N)
    ax.imshow(mat, cmap=cmap, norm=norm, aspect="auto")
    txt_map = {0.0: "Absent\n(0)", 0.5: "Partial\n(0.5)", 1.0: "Enacted\n(1)"}
    for ri in range(mat.shape[0]):
        for ci in range(mat.shape[1]):
            v = mat[ri, ci]
            tc = "#7f1d1d" if v == 0 else ("#78350f" if v == 0.5 else "#064e3b")
            ax.text(ci, ri, txt_map[v], ha="center", va="center", fontsize=7.8, fontweight="bold", color=tc)
    ax.set_xticks(np.arange(len(j_cols)))
    ax.set_xticklabels([f"{lbl}\n[{tot:.1f}/10]" for (_, lbl), tot in zip(j_cols, totals)], fontsize=8.4, fontweight="bold")
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(crit_labels)))
    ax.set_yticklabels(crit_labels, fontsize=8.6)
    for xe in np.arange(-0.5, len(j_cols), 1):
        ax.axvline(xe, color="#ffffff", lw=1.6)
    for ye in np.arange(-0.5, len(crit_labels), 1):
        ax.axhline(ye, color="#ffffff", lw=1.6)
    ax.set_title("Cross-Jurisdictional NCII & Deepfake Statutory Readiness Rubric (Max = 10.0)",
                 pad=40, fontsize=11.0, fontweight="bold", color=NAVY)
    fig.savefig(OUT_DIR / "fig4_statutory_heatmap.png")
    plt.close(fig)

    # ---- Comprehensive Reviewer-#2-ready JSON stats ----
    bn_inc = sum(1 for r in inc if r["language"] == "bn")
    en_inc = sum(1 for r in inc if r["language"] == "en")
    en_df = sum(1 for r in inc if r["language"] == "en" and r["media_type"] == "ai_deepfake")
    bn_df = sum(1 for r in inc if r["language"] == "bn" and r["media_type"] == "ai_deepfake")

    inc_2326 = [r for r in inc if int(r["year"]) >= 2023]
    en_2326 = sum(1 for r in inc_2326 if r["language"] == "en")
    en_df_2326 = sum(1 for r in inc_2326 if r["language"] == "en" and r["media_type"] == "ai_deepfake")
    bn_2326 = sum(1 for r in inc_2326 if r["language"] == "bn")
    bn_df_2326 = sum(1 for r in inc_2326 if r["language"] == "bn" and r["media_type"] == "ai_deepfake")

    pre23 = [r for r in inc if int(r["year"]) <= 2022]
    post_df = sum(1 for r in inc_2326 if r["media_type"] == "ai_deepfake")
    pre_df = sum(1 for r in pre23 if r["media_type"] == "ai_deepfake")

    syn = [r for r in inc if r["media_type"] in ("ai_deepfake", "morphed_edited_fake")]
    nsyn = [r for r in inc if r["media_type"] == "non_synthetic_or_unspecified_intimate"]

    # Complete-case percentages
    g_spec = [r for r in inc if r["victim_gender"] != "unspecified"]
    o_spec = [r for r in inc if r["offender_rel"] != "unspecified"]
    p_spec = [r for r in inc if r["primary_platform"] != "unspecified"]
    d_spec = [r for r in inc if r["district"] != "Unspecified"]

    # Duplicate-event sensitivity check (same year + non-empty amount_bdt)
    seen_ev = set()
    dup_amount_pairs = 0
    for r in inc:
        if r["amount_bdt_approx"]:
            key = (r["year"], r["amount_bdt_approx"])
            if key in seen_ev:
                dup_amount_pairs += 1
            seen_ev.add(key)

    # Prior baseline reconciliation (among overlapping coded articles)
    overlap = [r for r in inc if r["coded_in_v1"] == "1"]
    baseline_agree = sum(1 for r in overlap if r["coded_cyber_type"] == "sextortion_image_abuse")

    stats_out = {
        "corpus_denominator": {"total": sum(art_lang.values()), "bn": art_lang["bn"], "en": art_lang["en"],
                               "by_outlet": dict(art_out.most_common()), "by_year": {str(y): art_yr[y] for y in years}},
        "normalised_rate_by_lang": {
            "bn_rate_pct": round(100 * bn_inc / art_lang["bn"], 2),
            "en_rate_pct": round(100 * en_inc / art_lang["en"], 2),
            "rate_ratio_bn_vs_en": round((bn_inc / art_lang["bn"]) / (en_inc / art_lang["en"]), 2),
            "fisher_bn_vs_en_inc_rate": fisher_with_ci(bn_inc, art_lang["bn"] - bn_inc, en_inc, art_lang["en"] - en_inc),
        },
        "normalised_rate_by_year_pct": {str(years[i]): round(float(rates[i]), 2) for i in range(len(years))},
        "n_incidents": n_inc,
        "n_incidents_post2020_pcsw_eligible": n_post20,
        "n_commentary": len(rows) - n_inc,
        "pcsw_2021_2026_ci95": [round(100 * x, 1) for x in wilson_ci(0, n_post20)],
        "deepfake_en_vs_bn_all_years": fisher_with_ci(en_df, en_inc - en_df, bn_df, bn_inc - bn_df),
        "deepfake_en_vs_bn_2023_2026_only": fisher_with_ci(en_df_2326, en_2326 - en_df_2326, bn_df_2326, bn_2326 - bn_df_2326),
        "deepfake_2023_2026_vs_2018_2022": fisher_with_ci(post_df, len(inc_2326) - post_df, pre_df, len(pre23) - pre_df),
        "complete_case_shares": {
            "female_of_specified_gender": f"{sum(1 for r in g_spec if r['victim_gender']=='female')}/{len(g_spec)} ({100*sum(1 for r in g_spec if r['victim_gender']=='female')/len(g_spec):.1f}%)",
            "known_partner_of_specified_offender": f"{sum(1 for r in o_spec if r['offender_rel']=='known_or_intimate_partner')}/{len(o_spec)} ({100*sum(1 for r in o_spec if r['offender_rel']=='known_or_intimate_partner')/len(o_spec):.1f}%)",
            "facebook_of_specified_platform": f"{sum(1 for r in p_spec if r['primary_platform'] in ('facebook_messenger','facebook'))}/{len(p_spec)} ({100*sum(1 for r in p_spec if r['primary_platform'] in ('facebook_messenger','facebook'))/len(p_spec):.1f}%)",
            "dhaka_of_specified_district": f"{sum(1 for r in d_spec if r['district']=='Dhaka')}/{len(d_spec)} ({100*sum(1 for r in d_spec if r['district']=='Dhaka')/len(d_spec):.1f}%)",
        },
        "dup_amount_same_year_pairs": dup_amount_pairs,
        "baseline_overlap_n": len(overlap),
        "baseline_exact_sextortion_tag_n": baseline_agree,
        "fisher_synthetic_vs_nonsyn": {
            k: fisher_with_ci(
                sum(int(r[k]) for r in syn), len(syn) - sum(int(r[k]) for r in syn),
                sum(int(r[k]) for r in nsyn), len(nsyn) - sum(int(r[k]) for r in nsyn),
            )
            for k in ("arrest_reported", "case_or_gd_filed", "victim_minor_cue", "victim_student_cue", "suicide_harm_mentioned")
        },
        "statutory_totals": {lbl.replace("\n", " "): float(tot) for (_, lbl), tot in zip(j_cols, totals)},
        "pcsw_2024_total": sum(pcsw_2024),
        "pcsw_2024_mean": round(mean_v, 1),
    }
    (DATA_DIR / "analysis_stats.json").write_text(json.dumps(stats_out, indent=2), encoding="utf-8")
    print(json.dumps(stats_out, indent=2))


if __name__ == "__main__":
    main()
