"""Pull the browser pool (public _code-pool file) into results/pool.json.
The audited device results are untouched; the page pool stays supplementary."""
import json, urllib.request
from datetime import datetime, timezone
URL = "https://editable.uploads.dev/file/search-lab/_code-pool"
OUT = "results/pool.json"
try:
    with urllib.request.urlopen(URL, timeout=30) as r:
        body = r.read().decode("utf-8")
except Exception as e:
    print("pool file not available yet: " + str(e))
    raise SystemExit(0)
data = json.loads(body)
assert data.get("v") == 1 and "pool" in data, "bad pool file shape"
rec = {"v": 1, "fetched_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "file": data}
with open(OUT, "w") as f:
    json.dump(rec, f, indent=1)
print("pool: " + str(data["pool"]["sampled"]) + " samples, " + str(data["pool"]["better"]) + " better")
