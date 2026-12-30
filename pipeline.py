"""Run with Python 3.10+ from any directory. Uses only the standard library."""
import csv
import sqlite3
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def transform(row):
    start = datetime.fromisoformat(row["created_date"])
    if not datetime(2025, 2, 3) <= start < datetime(2025, 2, 10):
        raise ValueError("Unexpected date for " + row["unique_key"])
    if not all(row[k].strip() for k in ("unique_key", "complaint_type", "status")):
        raise ValueError("Missing required field")
    hours = None
    if row["status"] == "Closed" and row["closed_date"]:
        end = datetime.fromisoformat(row["closed_date"])
        if end < start:
            raise ValueError("Negative duration for " + row["unique_key"])
        hours = (end - start).total_seconds() / 3600
    return (int(row["unique_key"]), start.date().isoformat(), row["complaint_type"],
            row["borough"], row["open_data_channel_type"], row["status"], hours)


def main():
    with (ROOT / "requests.csv").open(encoding="utf-8-sig", newline="") as source:
        rows = [transform(row) for row in csv.DictReader(source)]
    if not rows or len(rows) >= 50000:
        raise ValueError("Check for missing or truncated data")

    db = sqlite3.connect(ROOT / "support.db")
    with db:
        db.execute("BEGIN")
        db.execute("DROP TABLE IF EXISTS tickets")
        db.execute("""CREATE TABLE tickets (
            id INTEGER PRIMARY KEY, created_day TEXT, complaint_type TEXT,
            borough TEXT, channel TEXT, status TEXT, hours_to_close REAL)""")
        db.executemany("INSERT INTO tickets VALUES (?,?,?,?,?,?,?)", rows)
        query = (ROOT / "analysis.sql").read_text(encoding="utf-8-sig")
        result = db.execute(query)
        headers = [col[0] for col in result.description]
        report = result.fetchall()
        measured = [r[-1] for r in rows if r[-1] is not None]
        expected = (len(rows), len(measured), sum(h > 48 for h in measured))
        if tuple(sum(r[i] for r in report) for i in (1, 2, 4)) != expected:
            raise ValueError("SQL and Python totals disagree")
    with (ROOT / "summary.csv").open("w", newline="", encoding="utf-8") as out:
        writer = csv.writer(out)
        writer.writerow(headers)
        writer.writerows(report)
    for name in ('borough', 'status'):
        result = db.execute((ROOT / (name + '.sql')).read_text(encoding='utf-8'))
        with (ROOT / (name + '.csv')).open('w', newline='', encoding='utf-8') as out:
            writer = csv.writer(out)
            writer.writerow([col[0] for col in result.description])
            writer.writerows(result)
    db.close()
    print("Requests, measured, over 48 hours:", expected)
    print("Top category by number over 48 hours:", report[0])


if __name__ == "__main__":
    main()
