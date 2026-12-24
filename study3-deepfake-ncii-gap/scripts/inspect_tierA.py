import sqlite3
from pathlib import Path

db = Path(__file__).resolve().parent.parent / "database" / "study3_gap_database.sqlite"
con = sqlite3.connect(str(db))
cur = con.cursor()
rows = cur.execute(
    "SELECT title, year, journal, doi, design, construct, has_experiment_vignette, "
    "has_reporting_or_police, has_procedural_justice, has_theory_named, scopus_status, cited_by_count, abstract "
    "FROM records WHERE tier='A_Bangladesh' AND screen_decision='include' "
    "ORDER BY year DESC, cited_by_count DESC"
).fetchall()

print(f"Total Tier A Bangladesh included: {len(rows)}\n")
for i, r in enumerate(rows, 1):
    title, yr, j, doi, des, con_lbl, exp, rep, pj, th, scop, cites, abst = r
    print(f"[{i:2d}] ({yr}, {cites}c) {title}")
    print(f"     Venue: {j or '(none)'} | DOI: {doi or '(none)'} | Scopus: {scop}")
    print(f"     Design: {des} | Construct: {con_lbl} | exp={exp} rep={rep} pj={pj} theory={th}")
    if abst:
        print(f"     Abst: {abst[:260]}")
    print()
