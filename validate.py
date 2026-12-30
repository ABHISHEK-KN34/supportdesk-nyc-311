"""Compare each saved output with an independent count from the frozen extract."""
from pathlib import Path
from datetime import datetime, timedelta
from collections import Counter, defaultdict
import csv, json, base64, re, zipfile

ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

requests = read("requests.csv")
assert len(requests) == len({r["unique_key"] for r in requests}) == 6054
counts = Counter(r["status"] for r in requests)
assert counts == {"Closed": 6038, "In Progress": 15, "Open": 1}
assert {r["status"]: int(r["requests"]) for r in read("status.csv")} == counts
with zipfile.ZipFile(ROOT / "Status.xlsx") as book:
    assert book.testzip() is None
    assert "xl/pivotTables/pivotTable1.xml" in book.namelist()
    assert [int(n) for n in re.findall(rb'<c r="B[5-8]"[^>]*><v>(\d+)</v>',book.read("xl/worksheets/sheet1.xml"))] == [6038,15,1,6054]

model = json.loads((ROOT / "SupportDesk.SemanticModel/model.bim").read_text())
for table, file, key, expected in [
    ("Category","summary.csv","complaint_type",(6054,6038,2297)),
    ("Borough","borough.csv","borough",(776,776,491))
]:
    groups = defaultdict(list)
    for r in requests:
        if key == "borough" and r["complaint_type"] != "Missed Collection":
            continue
        duration = None
        if r["status"] == "Closed":
            duration = datetime.fromisoformat(r["closed_date"]) - datetime.fromisoformat(r["created_date"])
            assert duration >= timedelta(0)
        groups[r[key]].append(duration)
    report = read(file)
    assert len(report) == len(groups)
    assert set(groups) == {r[key] for r in report}
    for r in report:
        durations = groups[r[key]]
        closed = [x for x in durations if x is not None]
        long = sum(x > timedelta(days=2) for x in closed)
        assert (len(durations),len(closed),long) == tuple(int(r[c]) for c in ["requests","measured","over_48h"])
        assert abs(100*long/len(closed)-float(r["over_48h_pct"])) <= .050001
    assert tuple(sum(int(r[c]) for r in report) for c in ["requests","measured","over_48h"]) == expected
    obj = next(t for t in model["model"]["tables"] if t["name"] == table)
    expr = obj["partitions"][0]["source"]["expression"][1]
    assert base64.b64decode(expr.split('"')[1]).decode().splitlines() == (ROOT/file).read_text().splitlines()
    print(table, len(groups), "groups passed", expected)
print("Request IDs, status pivot and both Power BI extracts passed")
