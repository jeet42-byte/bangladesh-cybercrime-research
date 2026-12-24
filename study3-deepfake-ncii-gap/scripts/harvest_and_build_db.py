"""Reproducible multi-database systematic research-gap harvester & SQLite DB builder.

Study 3 (Option 1): Deepfake Sextortion, NCII, TF-GBV & Police Reporting (Bangladesh / South Asia / Global).
Follows PRISMA-ScR identification/deduplication/screening logging and Müller-Bloch & Kranz (2015) gap coding.
Zero fabricated Scopus claims: journals are tagged honestly and verified separately in scopus_journal_registry.csv.
"""
from __future__ import annotations

import csv
import html
import json
import re
import sqlite3
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent  # study3-deepfake-ncii-gap/
DB_DIR = ROOT / "database"
PAPER1_DIR = ROOT.parent / "scoping-review"
MAILTO = "aakif2530023@mscse.uiu.ac.bd"
UA = f"Study3GapReview/1.0 (mailto:{MAILTO})"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def http_json(url: str, retries: int = 4) -> dict:
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                wait = 3 * (attempt + 1)
                print(f"  HTTP {e.code}, retrying in {wait}s...")
                time.sleep(wait)
                continue
            raise
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(2 * (attempt + 1))
                continue
            raise
    raise RuntimeError(f"Failed after {retries} retries: {url}")


def norm_doi(doi: str | None) -> str:
    if not doi:
        return ""
    d = doi.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d.strip()


def norm_title(title: str | None) -> str:
    if not title:
        return ""
    t = html.unescape(re.sub(r"<[^>]+>", " ", title)).lower()
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return t


def reconstruct_abstract(inv: dict | None) -> str:
    if not inv:
        return ""
    pos_map = {}
    for word, positions in inv.items():
        for p in positions:
            pos_map[p] = word
    if not pos_map:
        return ""
    return " ".join(pos_map.get(i, "") for i in range(max(pos_map) + 1)).strip()


def clean_abstract(text: str | None) -> str:
    if not text:
        return ""
    t = html.unescape(re.sub(r"<[^>]+>", " ", text))
    return re.sub(r"\s+", " ", t).strip()


# ---------------------------------------------------------------------------
# 1. OpenAlex harvesting
# ---------------------------------------------------------------------------
OPENALEX_QUERIES = {
    "OA_Q1_core_deepfake_ncii": (
        '("deepfake" OR "AI-generated" OR "synthetic media") AND '
        '("sextortion" OR "non-consensual" OR "image-based sexual abuse" OR "intimate image" '
        'OR "deepfake pornography" OR "deepnude" OR "nudify" OR "TFGBV" '
        'OR "technology-facilitated gender-based violence")'
    ),
    "OA_Q2_south_asia_ibsa": (
        '("deepfake" OR "sextortion" OR "image-based sexual abuse" OR "revenge porn" '
        'OR "non-consensual intimate" OR "TFGBV" OR "cyber sexual") AND '
        '("Bangladesh" OR "South Asia" OR "India" OR "Pakistan" OR "Sri Lanka" OR "Nepal" OR "Maldives")'
    ),
    "OA_Q3_reporting_experiment": (
        '("image-based sexual abuse" OR "sextortion" OR "deepfake" OR "non-consensual intimate") AND '
        '("reporting" OR "police" OR "procedural justice" OR "vignette" OR "experiment" '
        'OR "help-seeking" OR "secondary victimization" OR "underreporting" OR "under-reporting")'
    ),
}


def harvest_openalex() -> tuple[dict, list[dict]]:
    raw_store = {"fetched_at": datetime.now(timezone.utc).isoformat(), "queries": {}}
    records = []
    select = (
        "id,doi,title,publication_year,type,cited_by_count,open_access,"
        "primary_location,authorships,abstract_inverted_index,language"
    )
    for qid, qstr in OPENALEX_QUERIES.items():
        print(f"[OpenAlex] Running {qid}...")
        page = 1
        fetched = 0
        total_avail = 0
        q_items = []
        max_pages = 3 if qid == "OA_Q3_reporting_experiment" else 5
        while page <= max_pages:
            params = urllib.parse.urlencode({
                "filter": f"title_and_abstract.search:({qstr}),publication_year:2018-2026",
                "per-page": 100,
                "page": page,
                "sort": "cited_by_count:desc",
                "select": select,
                "mailto": MAILTO,
            })
            try:
                data = http_json(f"https://api.openalex.org/works?{params}")
            except urllib.error.HTTPError as e:
                print(f"  {qid}: stopping at page {page} (HTTP {e.code}); keeping {fetched} records.")
                break
            total_avail = data.get("meta", {}).get("count", 0)
            batch = data.get("results", [])
            if not batch:
                break
            q_items.extend(batch)
            fetched += len(batch)
            print(f"  {qid}: page {page} -> fetched {fetched}/{total_avail}")
            if fetched >= total_avail:
                break
            page += 1
            time.sleep(1.5)
        raw_store["queries"][qid] = {
            "query": qstr,
            "total_available": total_avail if q_items else 0,
            "fetched": len(q_items),
            "results": q_items,
        }
        for w in q_items:
            pl = w.get("primary_location") or {}
            src = pl.get("source") or {}
            authors = "; ".join(
                ((a.get("author") or {}).get("display_name") or "")
                for a in (w.get("authorships") or [])[:12]
                if (a.get("author") or {}).get("display_name")
            )
            oa_info = w.get("open_access") or {}
            issns = src.get("issn") or ([src["issn_l"]] if src.get("issn_l") else [])
            records.append({
                "source_db": f"OpenAlex:{qid}",
                "external_id": w.get("id") or "",
                "doi": norm_doi(w.get("doi")),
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
                "abstract": reconstruct_abstract(w.get("abstract_inverted_index")),
            })
    return raw_store, records


# ---------------------------------------------------------------------------
# 2. Crossref harvesting
# ---------------------------------------------------------------------------
CROSSREF_QUERIES = {
    "CR_Q1_deepfake_ncii": "deepfake non-consensual intimate image sextortion",
    "CR_Q2_bd_deepfake_sextortion": "deepfake sextortion Bangladesh",
    "CR_Q3_bd_ibsa_tfgbv": "image-based sexual abuse TFGBV Bangladesh",
}


def harvest_crossref() -> tuple[dict, list[dict]]:
    raw_store = {"fetched_at": datetime.now(timezone.utc).isoformat(), "queries": {}}
    records = []
    for qid, qstr in CROSSREF_QUERIES.items():
        print(f"[Crossref] Running {qid}...")
        rows_limit = 200 if qid == "CR_Q1_deepfake_ncii" else 100
        params = urllib.parse.urlencode({
            "query.bibliographic": qstr,
            "filter": "from-pub-date:2018-01-01,until-pub-date:2026-12-25",
            "rows": rows_limit,
            "mailto": MAILTO,
        })
        data = http_json(f"https://api.crossref.org/works?{params}")
        items = data.get("message", {}).get("items", [])
        total = data.get("message", {}).get("total-results", 0)
        print(f"  {qid}: fetched {len(items)} (total pool={total})")
        raw_store["queries"][qid] = {
            "query": qstr,
            "total_available": total,
            "fetched": len(items),
            "results": items,
        }
        for it in items:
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
            records.append({
                "source_db": f"Crossref:{qid}",
                "external_id": norm_doi(it.get("DOI")),
                "doi": norm_doi(it.get("DOI")),
                "title": clean_abstract(title),
                "authors": authors,
                "year": year,
                "journal": clean_abstract(ct),
                "issn": "; ".join(issns),
                "issn_l": issns[0] if issns else "",
                "publisher": (it.get("publisher") or "").strip(),
                "is_in_doaj": False,
                "doc_type": (it.get("type") or "").strip(),
                "language": (it.get("language") or "").strip(),
                "oa_status": "",
                "cited_by_count": int(it.get("is-referenced-by-count") or 0),
                "abstract": clean_abstract(it.get("abstract")),
            })
        time.sleep(1.0)
    return raw_store, records


# ---------------------------------------------------------------------------
# 3. Paper 1 scoping-review reconciliation
# ---------------------------------------------------------------------------
def reconcile_paper1() -> list[dict]:
    hits = []
    # Full-text charted Tier A
    ft_path = PAPER1_DIR / "charting_tierA_rows.jsonl"
    seen_ids = set()
    kw = ("deepfake", "sextortion", "image-based", "intimate image", "revenge porn", "ncii", "ncsa", "tfgbv", "morph")
    if ft_path.exists():
        for line in ft_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            blob = json.dumps(r).lower()
            if any(k in blob for k in kw):
                seen_ids.add(r.get("record_id"))
                hits.append({
                    "source_db": "Paper1:TierA_FullText",
                    "external_id": str(r.get("record_id") or ""),
                    "doi": norm_doi(r.get("doi")),
                    "title": (r.get("title") or "").strip(),
                    "authors": str(r.get("authors") or ""),
                    "year": int(r["year"]) if str(r.get("year", "")).isdigit() else None,
                    "journal": str(r.get("venue") or r.get("journal") or "").strip(),
                    "issn": "",
                    "issn_l": "",
                    "publisher": "",
                    "is_in_doaj": False,
                    "doc_type": str(r.get("doc_type") or "article"),
                    "language": "en",
                    "oa_status": "",
                    "cited_by_count": 0,
                    "abstract": str(r.get("summary") or r.get("key_findings") or ""),
                })
    # Also scan Paper 1 screening_records.csv for Bangladesh deepfake/sextortion/IBSA rows
    sr_path = PAPER1_DIR / "screening_records.csv"
    if sr_path.exists():
        with open(sr_path, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                rid = r.get("record_id") or r.get("id") or ""
                if rid in seen_ids:
                    continue
                blob = ((r.get("title") or "") + " " + (r.get("abstract") or "")).lower()
                is_bd = "bangladesh" in blob or str(r.get("tier", "")).upper().startswith("A")
                if is_bd and any(k in blob for k in ("deepfake", "sextortion", "image-based", "intimate image", "revenge porn", "ncii", "tfgbv")):
                    hits.append({
                        "source_db": "Paper1:Screening_BD",
                        "external_id": str(rid),
                        "doi": norm_doi(r.get("doi")),
                        "title": (r.get("title") or "").strip(),
                        "authors": (r.get("authors") or "").strip(),
                        "year": int(r["year"]) if str(r.get("year", "")).isdigit() else None,
                        "journal": (r.get("venue") or r.get("journal") or "").strip(),
                        "issn": "",
                        "issn_l": "",
                        "publisher": "",
                        "is_in_doaj": False,
                        "doc_type": (r.get("type") or "article").strip(),
                        "language": "en",
                        "oa_status": "",
                        "cited_by_count": int(r["cited_by_count"]) if str(r.get("cited_by_count", "")).isdigit() else 0,
                        "abstract": (r.get("abstract") or "").strip(),
                    })
    print(f"[Paper 1] Reconciled {len(hits)} Bangladesh deepfake/sextortion/IBSA/TFGBV hits.")
    return hits


# ---------------------------------------------------------------------------
# 4. Deduplication, Screening & Gap Coding
# ---------------------------------------------------------------------------
EXCLUDED_TYPES = {"dataset", "erratum", "retraction", "editorial", "paratext", "libguides", "component"}
MAJOR_PUBLISHERS = (
    "elsevier", "springer", "taylor & francis", "routledge", "sage", "oxford university press",
    "cambridge university press", "wiley", "ieee", "association for computing machinery",
    "acm", "emerald", "mdpi", "frontiers", "plos", "indiana university press",
    "university of chicago press", "brill", "de gruyter",
)


def deduplicate(all_recs: list[dict]) -> tuple[list[dict], int]:
    by_doi: dict[str, dict] = {}
    by_ty: dict[str, dict] = {}
    deduped = []
    dups = 0

    def merge(base: dict, inc: dict) -> None:
        if inc["source_db"] not in base["source_db"]:
            base["source_db"] += "; " + inc["source_db"]
        if not base["abstract"] and inc["abstract"]:
            base["abstract"] = inc["abstract"]
        if not base["issn"] and inc["issn"]:
            base["issn"] = inc["issn"]
        if not base["issn_l"] and inc["issn_l"]:
            base["issn_l"] = inc["issn_l"]
        if not base["journal"] and inc["journal"]:
            base["journal"] = inc["journal"]
        if not base["publisher"] and inc["publisher"]:
            base["publisher"] = inc["publisher"]
        if inc["is_in_doaj"]:
            base["is_in_doaj"] = True
        if inc["cited_by_count"] > base["cited_by_count"]:
            base["cited_by_count"] = inc["cited_by_count"]

    # Prefer OpenAlex first (richer metadata + citations)
    priority = {"OpenAlex": 0, "Crossref": 1, "Paper1": 2}
    ordered = sorted(all_recs, key=lambda r: priority.get(r["source_db"].split(":")[0], 3))

    for r in ordered:
        d = norm_doi(r["doi"])
        nt = norm_title(r["title"])
        ty = f"{nt}::{r.get('year') or ''}" if len(nt) > 15 else ""
        if d and d in by_doi:
            merge(by_doi[d], r)
            dups += 1
            continue
        if ty and ty in by_ty:
            merge(by_ty[ty], r)
            dups += 1
            continue
        copy = dict(r)
        deduped.append(copy)
        if d:
            by_doi[d] = copy
        if ty:
            by_ty[ty] = copy
    return deduped, dups


def screen_and_code(rec: dict) -> dict:
    title = (rec.get("title") or "").lower()
    abst = (rec.get("abstract") or "").lower()
    blob = f"{title} {abst}"
    dt = (rec.get("doc_type") or "").lower()
    yr = rec.get("year") or 0

    # Geographic tier
    bd = bool(re.search(r"\bbangladesh\b|\bbangladeshi\b|\bdhaka\b|\bbangla\b", blob))
    sa_other = bool(re.search(r"\bindia\b|\bindian\b|\bpakistan\b|\bsri lanka\b|\bnepal\b|\bmaldives\b|\bbhutan\b|\bafghanistan\b|\bsouth asia\b", blob))
    tier = "A_Bangladesh" if bd else ("B_SouthAsia_other" if sa_other else "C_Global")

    # Core construct relevance
    has_deepfake = bool(re.search(r"deepfake|deepnude|nudif|synthetic (intimate|porn|nude|image|media)|ai[- ]generated (intimate|nude|porn|sexual)|digitally altered (intimate|image)|morph(ed|ing)", blob))
    has_ibsa_sext = bool(re.search(r"sextortion|image[- ]based sexual abuse|ibsa|non[- ]consensual (intimate|porn|sexual|image)|revenge porn|ncii|ncsa|intimate image abuse|tfgbv|technology[- ]facilitated gender[- ]based|cyber sexual|sexual extortion|online sexual", blob))
    has_voice_scam = bool(re.search(r"voice clon|audio deepfake|financial scam|investment scam", blob))
    has_social_lens = bool(re.search(r"victim|harm|report|police|law|legal|policy|regulat|gender|women|female|psycho|trauma|shame|stigma|perpetrat|offend|survey|interview|experiment|vignette|criminolog|prosecut|court|platform|moderation|justice|consent|abuse|extort|harass|violence|attitud|percept|bystander|help[- ]seeking", blob))
    has_pure_cv = bool(re.search(r"convolutional neural|efficientnet|resnet|xception|mesonet|vision transformer|gan detection|forgery detection|frame-level|auc[- ]roc|faceforensics|celeb-df|dfdc dataset", blob))
    has_pure_politics = bool(re.search(r"\belection\b|\belectoral\b|\bpolitical disinformation\b|\bvoter\b|\bcampaign\b", title)) and not has_ibsa_sext

    # Inclusion decision
    decision = "include"
    reason = ""
    if not rec.get("title"):
        decision, reason = "exclude", "missing_title"
    elif yr and yr < 2018:
        decision, reason = "exclude", "pre_2018"
    elif dt in EXCLUDED_TYPES:
        decision, reason = "exclude", f"doc_type:{dt}"
    elif not (has_deepfake or has_ibsa_sext):
        decision, reason = "exclude", "off_topic_no_core_construct"
    elif has_pure_cv and not (has_ibsa_sext or re.search(r"victim|police|report|legal|law|sextort|gender|consent|survey|interview|vignette", blob)):
        decision, reason = "exclude", "technical_cv_detection_only"
    elif has_pure_politics and not has_ibsa_sext:
        decision, reason = "exclude", "political_deepfake_only"
    elif not has_social_lens and not has_ibsa_sext:
        decision, reason = "exclude", "no_social_legal_criminological_lens"

    # Crime construct label
    if has_deepfake and has_ibsa_sext:
        construct = "deepfake_ncii_or_sextortion"
    elif has_ibsa_sext and "sextort" in blob:
        construct = "sextortion_general"
    elif has_ibsa_sext:
        construct = "ibsa_or_tfgbv_general"
    elif has_deepfake and has_voice_scam:
        construct = "deepfake_fraud_scam"
    else:
        construct = "deepfake_other_social"

    # Study design coding
    is_exp = bool(re.search(r"\bvignette\b|\brandomi[sz]ed\b|\bexperiment(al)?\b|\bfactorial\b|\b2x2\b|\b2×2\b|\bbetween-subject|\bwithin-subject", blob))
    is_survey = bool(re.search(r"\bsurvey\b|\bquestionnaire\b|\bcross-sectional\b|\blikert\b|\brespondents\b|\bparticipants\b", blob))
    is_qual = bool(re.search(r"\binterview|\bfocus group\b|\bfgd\b|\bqualitative\b|\bthematic analysis\b|\bethnograph|\bcase study\b", blob))
    is_review = bool(re.search(r"\bsystematic review\b|\bscoping review\b|\bmeta-analysis\b|\bliterature review\b|\bprisma\b", blob))
    is_legal = bool(re.search(r"\bstatute\b|\blegislat|\bcriminali[sz]|\bdoctrinal\b|\bjurisprud|\blaw reform\b|\bpenal code\b|\bconstitutional\b|\bliability\b|\bregulatory framework\b", blob))

    if is_review:
        design = "review_meta"
    elif is_exp:
        design = "experiment_vignette"
    elif is_survey and is_qual:
        design = "mixed_methods"
    elif is_survey:
        design = "quantitative_survey"
    elif is_qual:
        design = "qualitative"
    elif is_legal:
        design = "legal_doctrinal"
    else:
        design = "commentary_or_unspecified"

    # Criminological & theory dimensions
    has_reporting = bool(re.search(r"\breport(ing)? to police\b|\bunder[- ]?report|\bhelp[- ]?seeking\b|\bpolice response\b|\blaw enforcement response\b|\bnon[- ]?reporting\b|\bdisclos(e|ure)\b|\bcrim(inal)? justice response\b", blob))
    has_pj = bool(re.search(r"\bprocedural justice\b|\bpolice legitimacy\b|\bsecondary victimi[sz]ation\b|\bvictim[- ]?blaming\b|\btrust in police\b|\binstitutional betrayal\b", blob))
    has_theory = bool(re.search(r"\broutine activit|\blifestyle[- ]?routine|\bprocedural justice\b|\bfeminist\b|\bspace transition\b|\bsocial learning\b|\bneutrali[sz]ation\b|\bstrain theory\b|\bdeterrence\b|\blabel(l)?ing theory\b|\brelational|\becological model\b|\bsocial cognitive\b|\btheory of planned|\bprotection motivation\b|\btechno-?social|\bintersectional", blob))
    has_offender = bool(re.search(r"\boffend(er|ing)\b|\bperpetrat|\baccused\b|\bwho creates\b|\bmotivat(ion|ed) to (create|share|distribute)", blob))
    has_psych = bool(re.search(r"\bpsycholog|\bmental health\b|\btrauma\b|\bptsd\b|\banxiety\b|\bdepression\b|\bsuicid|\bshame\b|\bstigma\b|\bdistress\b|\bself-harm\b", blob))
    has_platform = bool(re.search(r"\bplatform\b|\btakedown\b|\bmoderation\b|\bcontent removal\b|\bsocial media company\b|\bmeta\b|\bfacebook\b|\btelegram\b", blob))
    has_legal = is_legal

    # Population tags
    pops = []
    if re.search(r"\bwomen\b|\bfemale\b|\bgirls?\b", blob):
        pops.append("women_girls")
    if re.search(r"\buniversity\b|\bcollege\b|\bundergraduate\b|\bstudents?\b", blob):
        pops.append("students")
    if re.search(r"\badolescen|\byouth\b|\bteen|\bminor\b|\bchild", blob):
        pops.append("youth_children")
    if re.search(r"\bpolice\b|\blaw enforcement\b|\bjudge\b|\blawyer\b|\bprosecut|\bpractitioner", blob):
        pops.append("justice_actors")
    if re.search(r"\blgbtq|\bqueer\b|\btransgender\b|\bhijra\b", blob):
        pops.append("lgbtq")
    if re.search(r"\bjournalist|\bactivist|\bpublic figure\b|\bcelebrity\b", blob):
        pops.append("public_figures_journalists")

    # Quick sample-size extraction from abstract
    n_match = re.search(r"\bn\s*=\s*([0-9,]{2,6})\b", blob)
    sample_n = int(n_match.group(1).replace(",", "")) if n_match else None

    out = dict(rec)
    out.update({
        "tier": tier,
        "bd_flag": int(bd),
        "sa_flag": int(bd or sa_other),
        "screen_decision": decision,
        "exclusion_reason": reason,
        "construct": construct,
        "design": design,
        "has_experiment_vignette": int(is_exp),
        "has_reporting_or_police": int(has_reporting),
        "has_procedural_justice": int(has_pj),
        "has_theory_named": int(has_theory),
        "has_offender_side": int(has_offender),
        "has_psych_harm": int(has_psych),
        "has_platform_gov": int(has_platform),
        "has_legal_analysis": int(has_legal),
        "populations": "; ".join(pops) if pops else "general_or_unspecified",
        "sample_n_extracted": sample_n if sample_n else "",
        "abstract_present": int(bool(rec.get("abstract"))),
    })
    return out


# ---------------------------------------------------------------------------
# 5. Journal Scopus Registry (strictly no fabricated claims!)
# ---------------------------------------------------------------------------
VERIFIED_SCOPUS_SEED = {
    # Verified in SCImago / Scopus during this session via web search
    "british journal of criminology": ("scopus_verified_registry", "Q1 (Law/Criminology)"),
    "the british journal of criminology": ("scopus_verified_registry", "Q1 (Law/Criminology)"),
    "victims & offenders": ("scopus_verified_registry", "Q1 (Law, SJR ~0.76)"),
    "deviant behavior": ("scopus_verified_registry", "Q1 (Law/Soc, SJR ~0.68)"),
    "asian journal of criminology": ("scopus_verified_registry", "Q1 (Law/Criminology)"),
    "crime science": ("scopus_verified_registry", "Q1 (Law/Urban, Q2 Safety)"),
    "journal of economic criminology": ("scopus_verified_registry", "Q1 (Law/Econ, SJR ~0.71)"),
    "journal of financial crime": ("scopus_verified_registry", "Q1 (Law/Econ)"),
    "international journal of cyber criminology": ("scopus_verified_registry", "Q2 (SJR Law)"),
    "international journal of law crime and justice": ("scopus_verified_registry", "Q2 (Law/PolSci)"),
    "security journal": ("scopus_verified_registry", "Q2 (Law/Safety, SJR ~0.43)"),
    "computers & security": ("scopus_verified_registry", "Q1 (CS/Law)"),
    "ieee access": ("scopus_verified_registry", "Q1 (CS/Eng)"),
    "future internet": ("scopus_verified_registry", "Q1 (CompNet)"),
    "heliyon": ("scopus_verified_registry", "Q1 (Multidisciplinary)"),
    "international journal of information security": ("scopus_verified_registry", "Q1 (CS/InfoSys, SJR ~1.02)"),
    "sn computer science": ("scopus_verified_registry", "Q2 (CompNet/CS, Q3 AI)"),
    "journal of cyber security technology": ("scopus_verified_registry", "Q2 (CS/InfoSys)"),
    "forensic science international digital investigation": ("scopus_verified_registry", "Q1 (InfoSys/Law, SJR ~0.86)"),
    "journal of cybersecurity": ("scopus_verified_registry", "Q1 (Law/Safety, Q2 CompNet)"),
}


def build_journal_registry(included: list[dict]) -> list[dict]:
    groups: dict[str, dict] = {}
    for r in included:
        j = (r.get("journal") or "").strip() or "(no venue / preprint)"
        key = norm_title(j)
        if key not in groups:
            groups[key] = {
                "journal": j,
                "issn_l": r.get("issn_l") or "",
                "issn_all": set(),
                "publisher": r.get("publisher") or "",
                "is_in_doaj": False,
                "article_count": 0,
                "bd_count": 0,
                "sa_other_count": 0,
                "total_cites": 0,
                "sample_dois": [],
            }
        g = groups[key]
        if not g["issn_l"] and r.get("issn_l"):
            g["issn_l"] = r["issn_l"]
        for x in (r.get("issn") or "").split(";"):
            if x.strip():
                g["issn_all"].add(x.strip())
        if not g["publisher"] and r.get("publisher"):
            g["publisher"] = r["publisher"]
        if r.get("is_in_doaj"):
            g["is_in_doaj"] = True
        g["article_count"] += 1
        g["bd_count"] += int(r.get("bd_flag") or 0)
        if r.get("tier") == "B_SouthAsia_other":
            g["sa_other_count"] += 1
        g["total_cites"] += int(r.get("cited_by_count") or 0)
        if r.get("doi") and len(g["sample_dois"]) < 2:
            g["sample_dois"].append(r["doi"])

    rows = []
    for key, g in groups.items():
        pub_l = (g["publisher"] or "").lower()
        if key in VERIFIED_SCOPUS_SEED:
            status, note = VERIFIED_SCOPUS_SEED[key]
        elif any(mp in pub_l for mp in MAJOR_PUBLISHERS):
            status, note = "likely_scopus_major_publisher_unverified", "Check exact title/ISSN in Scopus Source List"
        elif "arxiv" in key or "ssrn" in key or "osf" in key or "research square" in key or "preprint" in key or "zenodo" in key:
            status, note = "preprint_repository_not_scopus", "Preprint server"
        else:
            status, note = "unverified_check_scopus", "Verify manually in Scopus/SCImago"
        rows.append({
            "journal": g["journal"],
            "issn_l": g["issn_l"],
            "issn_all": "; ".join(sorted(g["issn_all"])),
            "publisher": g["publisher"],
            "is_in_doaj": int(g["is_in_doaj"]),
            "article_count": g["article_count"],
            "bd_count": g["bd_count"],
            "sa_other_count": g["sa_other_count"],
            "total_cites": g["total_cites"],
            "mean_cites": round(g["total_cites"] / max(g["article_count"], 1), 2),
            "scopus_status": status,
            "sjr_quartile_note": note,
            "sample_dois": "; ".join(g["sample_dois"]),
        })
    rows.sort(key=lambda x: (-x["bd_count"], -x["article_count"], -x["total_cites"]))
    return rows


# ---------------------------------------------------------------------------
# 6. Write outputs (CSV + SQLite + JSON)
# ---------------------------------------------------------------------------
def write_csv(path: Path, rows: list[dict], cols: list[str] | None = None) -> None:
    if not rows:
        return
    fieldnames = cols or list(rows[0].keys())
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def write_sqlite(sqlite_path: Path, master: list[dict], journals: list[dict], prisma: dict) -> None:
    if sqlite_path.exists():
        sqlite_path.unlink()
    con = sqlite3.connect(str(sqlite_path))
    cur = con.cursor()
    cols = list(master[0].keys())
    col_defs = ", ".join(
        f'"{c}" INTEGER' if c in (
            "year", "is_in_doaj", "cited_by_count", "bd_flag", "sa_flag",
            "has_experiment_vignette", "has_reporting_or_police", "has_procedural_justice",
            "has_theory_named", "has_offender_side", "has_psych_harm", "has_platform_gov",
            "has_legal_analysis", "abstract_present",
        ) else f'"{c}" TEXT'
        for c in cols
    )
    cur.execute(f"CREATE TABLE records (record_id TEXT PRIMARY KEY, {col_defs})")
    placeholders = ", ".join(["?"] * (len(cols) + 1))
    for i, r in enumerate(master, 1):
        cur.execute(
            f"INSERT INTO records VALUES ({placeholders})",
            [f"R{i:04d}"] + [r.get(c) for c in cols],
        )

    jcols = list(journals[0].keys())
    jdefs = ", ".join(
        f'"{c}" REAL' if c == "mean_cites" else (
            f'"{c}" INTEGER' if c in ("is_in_doaj", "article_count", "bd_count", "sa_other_count", "total_cites")
            else f'"{c}" TEXT'
        )
        for c in jcols
    )
    cur.execute(f"CREATE TABLE journals ({jdefs})")
    jph = ", ".join(["?"] * len(jcols))
    for jr in journals:
        cur.execute(f"INSERT INTO journals VALUES ({jph})", [jr.get(c) for c in jcols])

    cur.execute("CREATE TABLE prisma_log (metric TEXT PRIMARY KEY, value TEXT)")
    for k, v in prisma.items():
        cur.execute("INSERT INTO prisma_log VALUES (?, ?)", (k, json.dumps(v)))

    cur.execute("CREATE INDEX idx_tier ON records(tier)")
    cur.execute("CREATE INDEX idx_decision ON records(screen_decision)")
    cur.execute("CREATE INDEX idx_doi ON records(doi)")
    cur.execute("CREATE INDEX idx_scopus ON journals(scopus_status)")
    con.commit()
    con.close()


def compute_gap_stats(included: list[dict], journals: list[dict], prisma: dict) -> dict:
    j_status = {norm_title(j["journal"]): j["scopus_status"] for j in journals}
    for r in included:
        r["scopus_status"] = j_status.get(norm_title(r.get("journal") or "(no venue / preprint)"), "unverified_check_scopus")

    def summarize(sub: list[dict]) -> dict:
        n = len(sub)
        if n == 0:
            return {"n": 0}
        cites = sorted(r["cited_by_count"] for r in sub)
        return {
            "n": n,
            "pct_with_abstract": round(100 * sum(r["abstract_present"] for r in sub) / n, 1),
            "by_year": dict(sorted(Counter(r["year"] for r in sub if r.get("year")).items())),
            "by_design": dict(Counter(r["design"] for r in sub).most_common()),
            "by_construct": dict(Counter(r["construct"] for r in sub).most_common()),
            "by_scopus_status": dict(Counter(r["scopus_status"] for r in sub).most_common()),
            "experiment_vignette": sum(r["has_experiment_vignette"] for r in sub),
            "reporting_or_police": sum(r["has_reporting_or_police"] for r in sub),
            "procedural_justice": sum(r["has_procedural_justice"] for r in sub),
            "theory_named": sum(r["has_theory_named"] for r in sub),
            "offender_side": sum(r["has_offender_side"] for r in sub),
            "psych_harm": sum(r["has_psych_harm"] for r in sub),
            "platform_gov": sum(r["has_platform_gov"] for r in sub),
            "legal_analysis": sum(r["has_legal_analysis"] for r in sub),
            "total_cites": sum(cites),
            "mean_cites": round(sum(cites) / n, 2),
            "median_cites": cites[n // 2],
            "top_cited": [
                {
                    "title": r["title"],
                    "year": r["year"],
                    "journal": r["journal"],
                    "doi": r["doi"],
                    "cited_by_count": r["cited_by_count"],
                    "design": r["design"],
                    "scopus_status": r["scopus_status"],
                }
                for r in sorted(sub, key=lambda x: -x["cited_by_count"])[:10]
            ],
        }

    tiers = {
        "ALL_INCLUDED": summarize(included),
        "A_Bangladesh": summarize([r for r in included if r["tier"] == "A_Bangladesh"]),
        "B_SouthAsia_other": summarize([r for r in included if r["tier"] == "B_SouthAsia_other"]),
        "C_Global": summarize([r for r in included if r["tier"] == "C_Global"]),
    }
    bd_all = [
        {
            "title": r["title"],
            "authors": r["authors"],
            "year": r["year"],
            "journal": r["journal"],
            "doi": r["doi"],
            "cited_by_count": r["cited_by_count"],
            "construct": r["construct"],
            "design": r["design"],
            "has_experiment_vignette": r["has_experiment_vignette"],
            "has_reporting_or_police": r["has_reporting_or_police"],
            "has_procedural_justice": r["has_procedural_justice"],
            "has_theory_named": r["has_theory_named"],
            "scopus_status": r["scopus_status"],
            "source_db": r["source_db"],
        }
        for r in sorted([x for x in included if x["tier"] == "A_Bangladesh"], key=lambda x: (-x["year"] if x.get("year") else 0, -x["cited_by_count"]))
    ]
    return {"prisma": prisma, "tiers": tiers, "bangladesh_records": bd_all}


def main() -> None:
    DB_DIR.mkdir(parents=True, exist_ok=True)
    oa_raw, oa_recs = harvest_openalex()
    (DB_DIR / "raw_openalex.json").write_text(json.dumps(oa_raw, ensure_ascii=False), encoding="utf-8")

    cr_raw, cr_recs = harvest_crossref()
    (DB_DIR / "raw_crossref.json").write_text(json.dumps(cr_raw, ensure_ascii=False), encoding="utf-8")

    p1_recs = reconcile_paper1()
    (DB_DIR / "paper1_reconciled_hits.json").write_text(json.dumps(p1_recs, ensure_ascii=False, indent=2), encoding="utf-8")

    all_raw = oa_recs + cr_recs + p1_recs
    deduped, dups_removed = deduplicate(all_raw)
    coded = [screen_and_code(r) for r in deduped]
    included = [r for r in coded if r["screen_decision"] == "include"]
    excluded = [r for r in coded if r["screen_decision"] == "exclude"]

    journals = build_journal_registry(included)
    j_lookup = {norm_title(j["journal"]): j["scopus_status"] for j in journals}
    for r in coded:
        r["scopus_status"] = j_lookup.get(norm_title(r.get("journal") or "(no venue / preprint)"), "unverified_check_scopus")
    for r in included:
        r["scopus_status"] = j_lookup.get(norm_title(r.get("journal") or "(no venue / preprint)"), "unverified_check_scopus")

    prisma = {
        "harvested_at_utc": datetime.now(timezone.utc).isoformat(),
        "identified_openalex": len(oa_recs),
        "identified_crossref": len(cr_recs),
        "identified_paper1_reconciled": len(p1_recs),
        "identified_total": len(all_raw),
        "duplicates_removed": dups_removed,
        "screened_unique": len(coded),
        "excluded_total": len(excluded),
        "excluded_by_reason": dict(Counter(r["exclusion_reason"] for r in excluded).most_common()),
        "included_total": len(included),
        "included_tier_a_bangladesh": sum(1 for r in included if r["tier"] == "A_Bangladesh"),
        "included_tier_b_south_asia_other": sum(1 for r in included if r["tier"] == "B_SouthAsia_other"),
        "included_tier_c_global": sum(1 for r in included if r["tier"] == "C_Global"),
        "unique_journals_included": len(journals),
    }

    write_csv(DB_DIR / "corpus_master.csv", coded)
    write_csv(DB_DIR / "corpus_included.csv", included)
    write_csv(DB_DIR / "scopus_journal_registry.csv", journals)
    write_sqlite(DB_DIR / "study3_gap_database.sqlite", coded, journals, prisma)
    (DB_DIR / "prisma_gap_log.json").write_text(json.dumps(prisma, indent=2), encoding="utf-8")

    stats = compute_gap_stats(included, journals, prisma)
    (DB_DIR / "gap_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    print("\n=== DONE ===")
    print(json.dumps(prisma, indent=2))


if __name__ == "__main__":
    main()
