"""Pull the browser pools (public _pools file) into results/pool.json.
Code pool and fold census stay supplementary; audited device results
are untouched. Missing file (pre-first-write) is a clean no-op."""
import json, urllib.request
from datetime import datetime, timezone
URL = "https://editable.uploads.dev/file/search-lab/_pools"
OUT = "results/pool.json"
try:
    with urllib.request.urlopen(URL, timeout=30) as r:
        body = r.read().decode("utf-8")
except Exception as e:
    print("pool file not available yet: " + str(e))
    raise SystemExit(0)
data = json.loads(body)
assert data.get("v") == 2 and "code" in data and "fold" in data, "bad pool file shape"
rec = {"v": 2, "fetched_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "pools": data}
with open(OUT, "w") as f:
    json.dump(rec, f, indent=1)
print("code pool: " + str(data["code"]["sampled"]) + " samples; fold: " + str(data["fold"]["done"]) + "/" + str(data["fold"]["total"]) + " done, " + str(data["fold"]["confirmed"]) + " confirmed")
