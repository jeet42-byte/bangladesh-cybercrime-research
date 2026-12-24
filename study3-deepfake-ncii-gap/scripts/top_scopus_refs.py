import sqlite3
from pathlib import Path

db = Path(__file__).resolve().parent.parent / "database" / "study3_gap_database.sqlite"
con = sqlite3.connect(str(db))
rows = con.execute(
    "SELECT authors, year, title, journal, doi, cited_by_count, tier "
    "FROM records WHERE screen_decision='include' AND scopus_status='scopus_verified_registry' "
    "ORDER BY cited_by_count DESC LIMIT 18"
).fetchall()
for r in rows:
    print(f"[{r[5]:3d}c|{r[1]}|{r[6][:2]}] {r[0][:45]} — {r[2][:70]} ({r[3]} | {r[4]})")
