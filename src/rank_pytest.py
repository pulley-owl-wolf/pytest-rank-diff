import difflib
import sys
from datetime import datetime, timezone

with open(sys.argv[1]) as fh:
    lines = [l.strip() for l in fh if "s call" in l]
ranked = sorted(lines, key=lambda x: float(x.split("s")[0]), reverse=True)
ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
for row in difflib.unified_diff(lines, ranked, "raw", "ranked", ts, ts, lineterm=""):
    print(row)