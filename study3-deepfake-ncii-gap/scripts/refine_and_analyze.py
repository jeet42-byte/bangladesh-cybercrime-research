"""Refined screening, Scopus verification mapping, and Müller-Bloch & Kranz (2015) gap analysis.

Reads immutable raw snapshots saved by harvest_and_build_db.py (zero re-fetching).
Applies tighter CV/detection-benchmark exclusion so the included corpus represents genuine
criminological, victimological, legal, psychological, HCI-perception, and policy literature.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harvest_and_build_db as hdb

DB_DIR = hdb.DB_DIR

# Add newly verified SCImago/Scopus registry entries (checked 2026-12-25)
EXTRA_VERIFIED = {
    "international review of victimology": ("scopus_verified_registry", "Q1 (Law/Sociology)"),
    "trauma violence abuse": ("scopus_verified_registry", "Q1 (Social Work/Health/Applied Psych)"),
    "journal of interpersonal violence": ("scopus_verified_registry", "Q1 (Clinical/Applied Psych)"),
    "computers in human behavior": ("scopus_verified_registry", "Q1 (HCI/Psych)"),
    "bmj open": ("scopus_verified_registry", "Q1 (Medicine misc.)"),
    "gender development": ("scopus_verified_registry", "Q2 (Gender Studies/Geo/Dev)"),
    "contemporary south asia": ("scopus_verified_registry", "Q2 (Dev/PolSci/Geo)"),
    "computer law security review": ("scopus_verified_registry", "Q1 (Law/CompNet/Bus)"),
    "frontiers in water": ("scopus_verified_registry", "Q1 (Water Sci & Tech)"),
    "f1000research": ("scopus_verified_registry", "Q1 (Arts/Hum) / Q2 (SocSci)"),
    "new media society": ("scopus_verified_registry", "Q1 (Communication/Sociology)"),
    "social media society": ("scopus_verified_registry", "Q1 (Comm/CS Apps/Cultural)"),
    "sexuality research and social policy": ("scopus_verified_registry", "Q1 (Gender/Health/Sociology)"),
    "the international journal of press politics": ("scopus_verified_registry", "Q1 (check exact SJR year)"),
}

# Fix normalized keys in VERIFIED_SCOPUS_SEED
FIXED_SEED = {hdb.norm_title(k): v for k, v in hdb.VERIFIED_SCOPUS_SEED.items()}
FIXED_SEED.update({hdb.norm_title(k): v for k, v in EXTRA_VERIFIED.items()})
hdb.VERIFIED_SCOPUS_SEED = FIXED_SEED


def load_raw_records() -> list[dict]:
    recs = []
    oa = json.loads((DB_DIR / "raw_openalex.json").read_text(encoding="utf-8"))
    for qid, qobj in oa["queries"].items():
        for w in qobj["results"]:
            pl = w.get("primary_location") or {}
            src = pl.get("source") or {}
            authors = "; ".join(
                ((a.get("author") or {}).get("display_name") or "")
                for a in (w.get("authorships") or [])[:12]
                if (a.get("author") or {}).get("display_name")
            )
            oa_info = w.get("open_access") or {}
            issns = src.get("issn") or ([src["issn_l"]] if src.get("issn_l") else [])
            recs.append({
                "source_db": f"OpenAlex:{qid}",
                "external_id": w.get("id") or "",
                "doi": hdb.norm_doi(w.get("doi")),
                "title": (w.get("title") or "").strip(),
                "authors": authors,
                "year": w.get("publication_year"),
                "journal": (src.get("display_name") or "").strip(),
                "issn": "; ".join(issns),
                "issn_l": (src.get("issn_l") or "").strip(),
                "publisher": (src.get("host_organization_name") or "").strip(),
                "is_in_doaj": bool(src.get("is_in_doaj")),
                "doc_type": (w.get("type") or "").strip(),
                "language": (w.get("language") or "").strip(),
                "oa_status": (oa_info.get("oa_status") or "").strip(),
                "cited_by_count": int(w.get("cited_by_count") or 0),
                "abstract": hdb.reconstruct_abstract(w.get("abstract_inverted_index")),
            })

    cr = json.loads((DB_DIR / "raw_crossref.json").read_text(encoding="utf-8"))
    for qid, qobj in cr["queries"].items():
        for it in qobj["results"]:
            title_list = it.get("title") or []
            title = title_list[0] if title_list else ""
            year = None
            for dk in ("published-print", "published-online", "issued", "created"):
                parts = ((it.get(dk) or {}).get("date-parts") or [[]])[0]
                if parts and parts[0]:
                    year = int(parts[0])
                    break
            authors = "; ".join(
                f"{a.get('given', '')} {a.get('family', '')}".strip()
                for a in (it.get("author") or [])[:12]
            )
            ct = (it.get("container-title") or [""])[0]
            issns = it.get("ISSN") or []
            recs.append({
                "source_db": f"Crossref:{qid}",
                "external_id": hdb.norm_doi(it.get("DOI")),
                "doi": hdb.norm_doi(it.get("DOI")),
                "title": hdb.clean_abstract(title),
                "authors": authors,
                "year": year,
                "journal": hdb.clean_abstract(ct),
                "issn": "; ".join(issns),
                "issn_l": issns[0] if issns else "",
                "publisher": (it.get("publisher") or "").strip(),
                "is_in_doaj": False,
                "doc_type": (it.get("type") or "").strip(),
                "language": (it.get("language") or "").strip(),
                "oa_status": "",
                "cited_by_count": int(it.get("is-referenced-by-count") or 0),
                "abstract": hdb.clean_abstract(it.get("abstract")),
            })

    p1 = json.loads((DB_DIR / "paper1_reconciled_hits.json").read_text(encoding="utf-8"))
    recs.extend(p1)
    return recs


def refined_screen_and_code(rec: dict) -> dict:
    out = hdb.screen_and_code(rec)
    title = (rec.get("title") or "").lower()
    abst = (rec.get("abstract") or "").lower()
    blob = f"{title} {abst}"
    journal_l = (rec.get("journal") or "").lower()

    # Tighter exclusion of pure CV/audio/ML deepfake detection benchmarks
    cv_venue = any(v in journal_l for v in (
        "cvpr", "iccv", "eccv", "icassp", "interspeech", "neurips", "neural information processing",
        "aaai conference", "acm mm", "multimedia retrieval", "circuits and systems for video",
        "information forensics and security", "odyssey", "speaker and language", "transactions on multimedia",
    ))
    cv_title = bool(re.search(
        r"\b(detect(ing|ion|or)|spoofing|deepfake dataset|multimodal.*dataset|self-blended|"
        r"transformer(s)? for|neural network|deep learning (framework|approach|model)|"
        r"audio[- ]visual.*detection|watermark(ing)?|face recognition|anti[- ]spoofing|"
        r"classifier|convolutional|wav2vec|generation and detection)\b",
        title,
    ))
    strong_human_harm = bool(re.search(
        r"\b(sextortion|image[- ]based sexual abuse|ibsa|non[- ]consensual (intimate|porn|sexual|image)|"
        r"revenge porn|ncii|ncsa|tfgbv|gender[- ]based violence|victim|reporting|police|procedural justice|"
        r"law reform|criminali[sz]|psychological harm|trauma|shame|stigma|perception|attitude)\b",
        title,
    ))
    if out["screen_decision"] == "include" and (cv_venue or (cv_title and not strong_human_harm)):
        out["screen_decision"] = "exclude"
        out["exclusion_reason"] = "technical_cv_detection_only"

    # Also tag whether BD paper is genuinely on core Deepfake/IBSA/Sextortion/TFGBV (not WASH sextortion / unrelated)
    if out["screen_decision"] == "include" and "wash sector" in title:
        out["construct"] = "sextortion_non_digital_wash"
    return out


def main() -> None:
    all_raw = load_raw_records()
    deduped, dups = hdb.deduplicate(all_raw)
    coded = [refined_screen_and_code(r) for r in deduped]
    included = [r for r in coded if r["screen_decision"] == "include"]
    excluded = [r for r in coded if r["screen_decision"] == "exclude"]

    journals = hdb.build_journal_registry(included)
    # Remove the unverified press/politics entry if it wasn't verified via web search
    for j in journals:
        if hdb.norm_title(j["journal"]) == "the international journal of press politics":
            j["scopus_status"] = "likely_scopus_major_publisher_unverified"
            j["sjr_quartile_note"] = "Check exact title/ISSN in Scopus Source List"

    j_lookup = {hdb.norm_title(j["journal"]): j["scopus_status"] for j in journals}
    for r in coded:
        r["scopus_status"] = j_lookup.get(hdb.norm_title(r.get("journal") or "(no venue / preprint)"), "unverified_check_scopus")
    for r in included:
        r["scopus_status"] = j_lookup.get(hdb.norm_title(r.get("journal") or "(no venue / preprint)"), "unverified_check_scopus")

    prisma = {
        "harvested_at_utc": json.loads((DB_DIR / "prisma_gap_log.json").read_text())["harvested_at_utc"],
        "identified_openalex": sum(1 for r in all_raw if r["source_db"].startswith("OpenAlex")),
        "identified_crossref": sum(1 for r in all_raw if r["source_db"].startswith("Crossref")),
        "identified_paper1_reconciled": sum(1 for r in all_raw if r["source_db"].startswith("Paper1")),
        "identified_total": len(all_raw),
        "duplicates_removed": dups,
        "screened_unique": len(coded),
        "excluded_total": len(excluded),
        "excluded_by_reason": dict(Counter(r["exclusion_reason"] for r in excluded).most_common()),
        "included_total": len(included),
        "included_tier_a_bangladesh": sum(1 for r in included if r["tier"] == "A_Bangladesh"),
        "included_tier_b_south_asia_other": sum(1 for r in included if r["tier"] == "B_SouthAsia_other"),
        "included_tier_c_global": sum(1 for r in included if r["tier"] == "C_Global"),
        "unique_journals_included": len(journals),
    }

    hdb.write_csv(DB_DIR / "corpus_master.csv", coded)
    hdb.write_csv(DB_DIR / "corpus_included.csv", included)
    hdb.write_csv(DB_DIR / "scopus_journal_registry.csv", journals)
    hdb.write_sqlite(DB_DIR / "study3_gap_database.sqlite", coded, journals, prisma)
    (DB_DIR / "prisma_gap_log.json").write_text(json.dumps(prisma, indent=2), encoding="utf-8")

    stats = hdb.compute_gap_stats(included, journals, prisma)
    (DB_DIR / "gap_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== REFINED PRISMA ===")
    print(json.dumps(prisma, indent=2))
    print("\n=== TIER COMPARISON ===")
    for tk in ("A_Bangladesh", "B_SouthAsia_other", "C_Global"):
        t = stats["tiers"][tk]
        print(f"{tk}: n={t['n']}, mean_cites={t['mean_cites']}, med_cites={t['median_cites']}, "
              f"exp={t['experiment_vignette']}, rep={t['reporting_or_police']}, pj={t['procedural_justice']}, "
              f"theory={t['theory_named']}, offender={t['offender_side']}, psych={t['psych_harm']}, legal={t['legal_analysis']}")
        print(f"  designs: {t['by_design']}")
        print(f"  constructs: {t['by_construct']}")
        print(f"  scopus: {t['by_scopus_status']}")
    print("\n=== TOP 8 GLOBAL (REFINED SOCIAL/LEGAL/CRIM) ===")
    for x in stats["tiers"]["C_Global"]["top_cited"][:8]:
        print(f"  [{x['cited_by_count']:3d} | {x['year']}] {x['title'][:75]} ({x['journal'][:30]} | {x['scopus_status']})")
    print(f"\n=== ALL {len(stats['bangladesh_records'])} TIER A (BANGLADESH) RECORDS ===")
    for i, r in enumerate(stats["bangladesh_records"], 1):
        print(f"{i:2d}. [{r['cited_by_count']:2d}|{r['year']}] {r['title'][:78]} | {r['design']} | {r['construct']} | {r['journal'][:28]} | {r['scopus_status']}")


if __name__ == "__main__":
    main()
