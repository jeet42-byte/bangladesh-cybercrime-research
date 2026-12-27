"""Bilingual (EN + BN) extraction, deduplication, and strict anonymisation of deepfake, NCII,
sextortion, and image-based sexual abuse (IBSA) incidents from the existing local Bangladesh
cybercrime news corpus (backend/.backfill-cyber/articles.jsonl + coded.jsonl).

PRIVACY & ETHICS GUARANTEE:
  - Outputs written to study3b-ncii-news-law-audit/data/ contain ZERO victim names, ZERO suspect names,
    ZERO raw article bodies, ZERO phone numbers, and ZERO identifying URLs/quotes.
  - Only structured, anonymised categorical variables are exported to the public CSV/JSON.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(r"E:\crime auto\bangladesh-crime-monitor\backend\.backfill-cyber")
OUT_DIR = Path(r"E:\crime auto\bangladesh-crime-monitor\research\study3b-ncii-news-law-audit\data")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Bilingual core-incident regexes
RX_DEEPFAKE = re.compile(
    r"(deepfake\w*|deep\s+fake|ai[- ]?generated.{0,40}(photo|image|video|nude|intimate|obscene|porn)|"
    r"ai[- ]?morphed|face[- ]?swap\w*|nudif\w*|ডিপফেক|ডিপ\s*ফেক|এআই.{0,25}(ছবি|ভিডিও|অশ্লীল|নগ্ন|বিকৃত|এডিট)|"
    r"কৃত্রিম বুদ্ধিমত্তা.{0,25}(ছবি|ভিডিও|অশ্লীল|নগ্ন|বিকৃত))",
    re.I,
)
RX_MORPH_EDIT = re.compile(
    r"(morph\w*.{0,25}(photo|image|video)|edit\w*.{0,20}(nude|obscene|intimate)|"
    r"fake.{0,15}(nude|obscene|intimate|porn).{0,15}(photo|image|video)|"
    r"ছবি.{0,15}(এডিট|বিকৃত|সুপারইম্পোজ|মর্ফ)|সুপারইম্পোজ|বিকৃত ছবি|অশ্লীল.{0,12}(এডিট|ভুয়া))",
    re.I,
)
RX_SEXTORTION = re.compile(
    r"(sextortion|blackmail\w*.{0,45}(photo|video|image|intimate|private|obscene|nude)|"
    r"(photo|video|image|intimate|private|obscene|nude).{0,45}blackmail\w*|"
    r"ব্ল্যাকমেইল.{0,35}(ছবি|ভিডিও|অন্তরঙ্গ|গোপন|অশ্লীল|নগ্ন)|"
    r"(ছবি|ভিডিও|অন্তরঙ্গ|গোপন|অশ্লীল|নগ্ন).{0,35}ব্ল্যাকমেইল|"
    r"চাঁদা.{0,30}(ছবি|ভিডিও|অশ্লীল|নগ্ন)|ছবি.{0,20}টাকা দাবি|ভিডিও.{0,20}টাকা দাবি)",
    re.I,
)
RX_NCII_IBSA = re.compile(
    r"(non[- ]?consensual|revenge porn|image[- ]?based sexual|"
    r"(intimate|private|nude|obscene|explicit).{0,25}(photo|image|video|clip|footage)|"
    r"(অন্তরঙ্গ|গোপন|আপত্তিকর|নগ্ন|অশ্লীল).{0,20}(ছবি|ভিডিও|ফুটেজ|ক্লিপ))",
    re.I,
)
RX_PORN_ACT = re.compile(r"(pornography control act|পর্নোগ্রাফি নিয়ন্ত্রণ আইন|পর্নোগ্রাফি নিয়ন্ত্রণ আইন|পর্নোগ্রাফি আইন)", re.I)
RX_DSA = re.compile(r"(digital security act|ডিজিটাল নিরাপত্তা আইন|\bdsa\b)", re.I)
RX_CSA = re.compile(r"(cyber security act|সাইবার নিরাপত্তা আইন|\bcsa\b)", re.I)
RX_CSO_2025 = re.compile(r"(cyber security ordinance|সাইবার সুরক্ষা অধ্যাদেশ|সাইবার নিরাপত্তা অধ্যাদেশ|cyber protection ordinance)", re.I)
RX_PENAL = re.compile(r"(penal code|দণ্ডবিধি|women and children repression|নারী ও শিশু নির্যাতন)", re.I)
RX_EVIDENCE_ACT = re.compile(r"(evidence act|সাক্ষ্য আইন|65b)", re.I)

# Exclude purely political/macro/election/tech-explainer deepfake pieces unless sexual/blackmail/harassment
RX_EXCL_POLITICAL_MACRO = re.compile(
    r"(election|নির্বাচন|prime minister|প্রধানমন্ত্রী|mp\b|সংসদ|minister|মন্ত্রী|political|রাজনৈতিক|"
    r"banking fraud|bank loan|stock market|deepfake detection model|symposium|workshop|seminar|awareness campaign|"
    r"গুজব.{0,15}নির্বাচন|ভোট|জামায়াত|আওয়ামী|বিএনপি|bnp|awami)",
    re.I,
)
RX_SEXUAL_BLACKMAIL_HARASS = re.compile(
    r"(sextortion|blackmail|revenge|intimate|nude|obscene|explicit|porn|harass|abuse|extort|raped?|molest|"
    r"suicide|আত্মহত্যা|ব্ল্যাকমেইল|অন্তরঙ্গ|গোপন|আপত্তিকর|নগ্ন|অশ্লীল|পর্ন|হয়রানি|যৌন|নির্যাতন|ইভটিজিং|মানহানি)",
    re.I,
)
RX_SUICIDE = re.compile(r"(suicide|took her life|took his life|committed suicide|আত্মহত্যা|গলায় ফাঁস|ঝুলন্ত)", re.I)
RX_MINOR = re.compile(r"(schoolgirl|school girl|schoolboy|\bminor\b|\bchild\b|teen\w*|girl,?\s*1[0-7]|boy,?\s*1[0-7]|"
                      r"কিশোরী|স্কুলছাত্রী|স্কুল ছাত্রী|মাদ্রাসা ছাত্রী|নাবালিকা|১[০-৭] বছর)", re.I)
RX_STUDENT = re.compile(r"(\buniversity\b|\bcollege\b|\bstudent\b|\bundergrad\b|\bcampus\b|বিশ্ববিদ্যালয়|বিশ্ববিদ্যালয়|কলেজ|শিক্ষার্থী|ছাত্রী|ছাত্র)", re.I)
RX_FEMALE = re.compile(r"(\bwoman\b|\bwomen\b|\bfemale\b|\bgirl\b|\bwife\b|housewife|young woman|নারী|মহিলা|তরুণী|ছাত্রী|কিশোরী|গৃহবধূ|স্ত্রী|যুবতী|মেয়ে|মেয়ে)", re.I)
RX_MALE = re.compile(r"(male victim|businessman|young man|man filed|youth filed|যুবক.{0,15}(ব্ল্যাকমেইল|অভিযোগ|মামলা)|পুরুষ ভুক্তভোগী)", re.I)
RX_ARREST = re.compile(r"(\barrest\w*|\bdetain\w*|\bheld\b|\bnabbed\b|sent to jail|\bremand\b|গ্রেপ্তার|গ্রেফতার|আটক|কারাগারে|রিমান্ড)", re.I)
RX_CASE_FILED = re.compile(r"(case filed|filed a case|general diary|\bgd\b|lawsuit|complaint|মামলা|জিডি|সাধারণ ডায়েরি|অভিযোগ)", re.I)
# Strict Bengali boundaries so রায় doesn't match প্রায়/করায়/রায়হান and সাজা doesn't match সাজানো!
RX_TRIBUNAL = re.compile(
    r"(cyber tribunal|সাইবার ট্রাইব্যুনাল|\bsentenced\b|\bverdict\b|\bconvicted\b|"
    r"(?:^|[\s,।:;—-])(সাজা|রায়|রায়)(?=[\s,।:;—-]|$)|কারাদণ্ড|যাবজ্জীবন|দণ্ডিত|দন্ডিত)",
    re.I,
)
RX_PCSW = re.compile(r"(\bpcsw\b|police cyber support for women|পুলিশ সাইবার সাপোর্ট ফর উইমেন|cybersupport\.women|সাইবার সাপোর্ট ফর উইমেন)", re.I)
RX_CID_CYBER = re.compile(r"(\bcid\b|সিআইডি|cyber police|সাইবার পুলিশ|cyber crime|সাইবার ক্রাইম|cttc|ডিবি|detective branch|pbi|পিবিআই|rab\b|র‍্যাব|র‌্যাব)", re.I)
RX_EXTORT_MONEY = re.compile(r"(taka|bdt|tk\.?|lakh|crore|টাকা|লাখ|কোটি|বিকাশ|নগদ|bkash|nagad|হাজার টাকা)", re.I)
RX_OFFENDER_INTIMATE = re.compile(r"(ex[- ]boyfriend|former boyfriend|boyfriend|husband|ex[- ]husband|lover|প্রেমিক|স্বামী|সাবেক প্রেমিক|সাবেক স্বামী|পরিচিত|বন্ধু|friend|classmate|সহপাঠী|neighbour|প্রতিবেশী)", re.I)
RX_OFFENDER_STRANGER = re.compile(r"(stranger|unknown|anonymous|fake (account|id|profile)|অজ্ঞাত|অপরিচিত|ভুয়া (আইডি|একাউন্ট|অ্যাকাউন্ট))", re.I)

PLATFORMS = {
    "facebook_messenger": re.compile(r"(facebook|fb\b|messenger|ফেসবুক|মেসেঞ্জার)", re.I),
    "whatsapp_imo_telegram": re.compile(r"(whatsapp|imo\b|telegram|viber|হোয়াটসঅ্যাপ|ইমো|টেলিগ্রাম)", re.I),
    "instagram_tiktok_snap": re.compile(r"(instagram|tiktok|snapchat|ইনস্টাগ্রাম|টিকটক|স্ন্যাপচ্যাট)", re.I),
    "youtube": re.compile(r"(youtube|ইউটিউব)", re.I),
    "website_porn_site": re.compile(r"(porn\s*site|website|পর্ন ওয়েবসাইট|ওয়েবসাইট)", re.I),
}

DISTRICTS = [
    ("Dhaka", r"\b(dhaka|ঢাকা|mirpur|uttara|dhanmondi|gulshan|savar|keraniganj)\b"),
    ("Chattogram", r"\b(chattogram|chittagong|চট্টগ্রাম)\b"),
    ("Rajshahi", r"\b(rajshahi|রাজশাহী)\b"),
    ("Khulna", r"\b(khulna|খুলনা)\b"),
    ("Sylhet", r"\b(sylhet|সিলেট)\b"),
    ("Barishal", r"\b(barishal|barisal|বরিশাল)\b"),
    ("Rangpur", r"\b(rangpur|রংপুর)\b"),
    ("Mymensingh", r"\b(mymensingh|ময়মনসিংহ|ময়মনসিংহ)\b"),
    ("Gazipur", r"\b(gazipur|গাজীপুর)\b"),
    ("Narayanganj", r"\b(narayanganj|নারায়ণগঞ্জ|নারায়ণগঞ্জ)\b"),
    ("Cumilla", r"\b(cumilla|comilla|কুমিল্লা)\b"),
    ("Bogura", r"\b(bogura|bogra|বগুড়া|বগুড়া)\b"),
    ("Jessore", r"\b(jashore|jessore|যশোর)\b"),
    ("Coxs_Bazar", r"\b(cox'?s\s*bazar|কক্সবাজার)\b"),
    ("Noakhali", r"\b(noakhali|নোয়াখালী|নোয়াখালী)\b"),
    ("Kushtia", r"\b(kushtia|কুষ্টিয়া|কুষ্টিয়া)\b"),
    ("Dinajpur", r"\b(dinajpur|দিনাজপুর)\b"),
    ("Tangail", r"\b(tangail|টাঙ্গাইল)\b"),
    ("Faridpur", r"\b(faridpur|ফরিদপুর)\b"),
    ("Pabna", r"\b(pabna|পাবনা)\b"),
    ("Brahmanbaria", r"\b(brahmanbaria|ব্রাহ্মণবাড়িয়া|ব্রাহ্মণবাড়িয়া)\b"),
]
DIST_RX = [(name, re.compile(rx, re.I)) for name, rx in DISTRICTS]


def extract_year(s: str) -> int | None:
    m = re.search(r"(20\d{2})", str(s or ""))
    return int(m.group(1)) if m else None


def detect_district(blob: str, coded_dist: str) -> str:
    if coded_dist and coded_dist.lower() not in ("none", "unknown", "national", "multiple", ""):
        return coded_dist.strip()
    for name, rx in DIST_RX:
        if rx.search(blob):
            return name
    return "Unspecified"


def detect_amount_bdt(blob: str, coded_amt) -> float | None:
    if coded_amt not in (None, "", 0, "0"):
        try:
            v = float(coded_amt)
            if v > 0:
                return v
        except Exception:
            pass
    # Conservative lakh/thousand extraction
    m = re.search(r"(\d+(?:\.\d+)?)\s*(?:lakh|lac)\s*(?:taka|bdt)?", blob, re.I)
    if m:
        return float(m.group(1)) * 100000
    m2 = re.search(r"(?:tk\.?|bdt)\s*([\d,]{4,9})", blob, re.I)
    if m2:
        val = float(m2.group(1).replace(",", ""))
        if 1000 <= val <= 50_000_000:
            return val
    return None


def main() -> None:
    # Index coded.jsonl by normalized url
    coded_by_url = {}
    coded_sextortion_urls = set()
    with (BASE / "coded.jsonl").open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not line.strip():
                continue
            obj = json.loads(line)
            u = (obj.get("url") or "").strip().lower()
            if u:
                coded_by_url[u] = obj
                if obj.get("cyber_type") == "sextortion_image_abuse":
                    coded_sextortion_urls.add(u)

    total_articles = 0
    seen_urls = set()
    dedup_articles = []
    with (BASE / "articles.jsonl").open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            if not line.strip():
                continue
            obj = json.loads(line)
            total_articles += 1
            u = (obj.get("url") or "").strip().lower()
            if u in seen_urls:
                continue
            seen_urls.add(u)
            dedup_articles.append(obj)

    matched_all = []
    excluded_political_nonsexual = 0
    for art in dedup_articles:
        u = (art.get("url") or "").strip().lower()
        title = (art.get("title") or "").strip()
        body = (art.get("body") or "").strip()
        blob = f"{title} {body}"
        coded = coded_by_url.get(u, {})

        is_df = bool(RX_DEEPFAKE.search(blob))
        is_morph = bool(RX_MORPH_EDIT.search(blob))
        is_sext = bool(RX_SEXTORTION.search(blob))
        is_ncii = bool(RX_NCII_IBSA.search(blob))
        is_coded_sext = u in coded_sextortion_urls
        has_porn_act = bool(RX_PORN_ACT.search(blob))

        if not (is_df or is_morph or is_sext or is_ncii or is_coded_sext):
            continue

        has_sex_bm = bool(RX_SEXUAL_BLACKMAIL_HARASS.search(blob)) or is_coded_sext or is_sext or is_ncii or is_morph
        is_pol_macro = bool(RX_EXCL_POLITICAL_MACRO.search(title))

        # Keep sexual/blackmail/NCII/harassment incidents; drop pure political/macro deepfake news separately
        if not has_sex_bm:
            excluded_political_nonsexual += 1
            continue
        if is_df and not (is_coded_sext or is_sext or is_ncii or is_morph) and is_pol_macro:
            excluded_political_nonsexual += 1
            continue

        # Also check if purely generic policy/explainer/opinion without any case/law/complaint/incident indicator
        is_incident_or_case = bool(
            is_coded_sext or RX_ARREST.search(blob) or RX_CASE_FILED.search(blob)
            or RX_TRIBUNAL.search(blob) or RX_SUICIDE.search(blob)
            or (is_sext and RX_EXTORT_MONEY.search(blob))
            or re.search(r"(victim|ভুক্তভোগী|accused|অভিযুক্ত|police|পুলিশ|charged|arrested|filed|মামলা)", blob, re.I)
        )
        record_kind = "incident_case" if is_incident_or_case else "commentary_or_explainer"

        yr = extract_year(art.get("published") or coded.get("incident_date") or "")
        if yr is None or yr < 2018 or yr > 2026:
            continue

        # Synthetic subtype
        if is_df:
            media_type = "ai_deepfake"
        elif is_morph:
            media_type = "morphed_edited_fake"
        else:
            media_type = "non_synthetic_or_unspecified_intimate"

        # Primary offense type
        if is_sext or (RX_EXTORT_MONEY.search(blob) and (is_ncii or is_df or is_morph)):
            offense = "sextortion_blackmail"
        elif is_df or is_morph:
            offense = "synthetic_ncii_or_abuse"
        else:
            offense = "non_consensual_intimate_sharing"

        plats = [pn for pn, prx in PLATFORMS.items() if prx.search(blob)]
        primary_plat = plats[0] if plats else (coded.get("platform") if coded.get("platform") not in (None, "none", "unknown") else "unspecified")

        # Victim profile (strictly anonymised categories)
        is_minor = int(bool(RX_MINOR.search(blob)))
        is_student = int(bool(RX_STUDENT.search(blob)))
        if coded.get("victim_gender") in ("female", "male", "mixed"):
            vgen = coded["victim_gender"]
        elif RX_FEMALE.search(blob) and not RX_MALE.search(blob):
            vgen = "female"
        elif RX_MALE.search(blob) and not RX_FEMALE.search(blob):
            vgen = "male"
        elif RX_FEMALE.search(blob) and RX_MALE.search(blob):
            vgen = "female_dominant_or_mixed"
        else:
            vgen = "unspecified"

        if RX_OFFENDER_INTIMATE.search(blob) and RX_OFFENDER_STRANGER.search(blob):
            rel = "both_or_unclear"
        elif RX_OFFENDER_INTIMATE.search(blob):
            rel = "known_or_intimate_partner"
        elif RX_OFFENDER_STRANGER.search(blob):
            rel = "stranger_or_fake_account"
        else:
            rel = "unspecified"

        # Anonymised deterministic hash ID (no URL/title saved!)
        anon_hash = hashlib.sha256(u.encode("utf-8")).hexdigest()[:10]
        lang = "bn" if re.search(r"[\u0980-\u09FF]", title) else "en"
        amt = detect_amount_bdt(blob, coded.get("amount_bdt"))

        laws = []
        if has_porn_act: laws.append("Pornography_Control_Act_2012")
        if RX_DSA.search(blob): laws.append("DSA_2018")
        if RX_CSA.search(blob): laws.append("CSA_2023")
        if RX_CSO_2025.search(blob): laws.append("CSO_2025")
        if RX_PENAL.search(blob): laws.append("Penal_Code_or_Women_Children_Act")
        if RX_EVIDENCE_ACT.search(blob): laws.append("Evidence_Act")

        matched_all.append({
            "anon_id": f"BD_{anon_hash}",
            "year": yr,
            "outlet": art.get("outlet") or coded.get("outlet") or "unknown",
            "language": lang,
            "record_kind": record_kind,
            "coded_in_v1": int(bool(coded)),
            "coded_cyber_type": coded.get("cyber_type") or "uncoded_in_v1",
            "media_type": media_type,
            "offense_type": offense,
            "flag_deepfake": int(is_df),
            "flag_morph_edit": int(is_morph),
            "flag_sextortion": int(is_sext),
            "flag_ncii": int(is_ncii),
            "primary_platform": primary_plat,
            "platform_count": len(plats),
            "victim_gender": vgen,
            "victim_minor_cue": is_minor,
            "victim_student_cue": is_student,
            "offender_rel": rel,
            "district": detect_district(blob, coded.get("district") or ""),
            "money_demand_mentioned": int(bool(RX_EXTORT_MONEY.search(blob)) and is_sext),
            "amount_bdt_approx": round(amt, 0) if amt else "",
            "suicide_harm_mentioned": int(bool(RX_SUICIDE.search(blob))),
            "case_or_gd_filed": int(bool(RX_CASE_FILED.search(blob))),
            "arrest_reported": int(bool(RX_ARREST.search(blob)) or bool(coded.get("arrest_reported"))),
            "tribunal_or_verdict": int(bool(RX_TRIBUNAL.search(blob))),
            "pcsw_mentioned": int(bool(RX_PCSW.search(blob))),
            "cid_or_cyber_police": int(bool(RX_CID_CYBER.search(blob))),
            "laws_cited": ";".join(laws) if laws else "none_specified",
            "law_pornography_act": int(has_porn_act),
            "law_dsa_2018": int(bool(RX_DSA.search(blob))),
            "law_csa_2023": int(bool(RX_CSA.search(blob))),
            "law_cso_2025": int(bool(RX_CSO_2025.search(blob))),
            "law_evidence_act": int(bool(RX_EVIDENCE_ACT.search(blob))),
        })

    # Write anonymised CSV (ZERO names, ZERO titles, ZERO bodies, ZERO URLs!)
    cols = list(matched_all[0].keys()) if matched_all else []
    csv_path = OUT_DIR / "anonymised_bd_ncii_deepfake_cases.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(matched_all)

    inc = [r for r in matched_all if r["record_kind"] == "incident_case"]
    comm = [r for r in matched_all if r["record_kind"] == "commentary_or_explainer"]

    summary = {
        "total_raw_articles": total_articles,
        "unique_dedup_articles": len(dedup_articles),
        "excluded_political_or_nonsexual_deepfake": excluded_political_nonsexual,
        "total_matched_anonymised": len(matched_all),
        "incident_cases": len(inc),
        "commentary_or_explainer": len(comm),
        "by_year_all": dict(sorted(Counter(str(r["year"]) for r in matched_all).items())),
        "by_year_incidents": dict(sorted(Counter(str(r["year"]) for r in inc).items())),
        "by_language_all": dict(Counter(r["language"] for r in matched_all)),
        "by_outlet_all": dict(Counter(r["outlet"] for r in matched_all).most_common()),
        "incidents_media_type": dict(Counter(r["media_type"] for r in inc)),
        "incidents_offense_type": dict(Counter(r["offense_type"] for r in inc)),
        "incidents_platform": dict(Counter(r["primary_platform"] for r in inc).most_common()),
        "incidents_victim_gender": dict(Counter(r["victim_gender"] for r in inc).most_common()),
        "incidents_offender_rel": dict(Counter(r["offender_rel"] for r in inc).most_common()),
        "incidents_district": dict(Counter(r["district"] for r in inc).most_common(12)),
        "incidents_flags": {
            k: sum(r[k] for r in inc)
            for k in (
                "flag_deepfake", "flag_morph_edit", "flag_sextortion", "flag_ncii",
                "victim_minor_cue", "victim_student_cue", "money_demand_mentioned",
                "suicide_harm_mentioned", "case_or_gd_filed", "arrest_reported",
                "tribunal_or_verdict", "pcsw_mentioned", "cid_or_cyber_police",
                "law_pornography_act", "law_dsa_2018", "law_csa_2023", "law_cso_2025", "law_evidence_act",
            )
        },
        "coded_cyber_types_matched": dict(Counter(r["coded_cyber_type"] for r in matched_all).most_common()),
    }
    (OUT_DIR / "extraction_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
