"""Pull the browser pools (public _pools file) into results/pool.json.
Code pool, fold census and isomer census stay supplementary; audited
device results are untouched. Missing file (pre-first-write) is a no-op."""
import json, urllib.request
from datetime import datetime, timezone
URL = "https://editable.uploads.dev/file/search-lab/_pools"
OUT = "results/pool.json"
try:
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (pull_pool; search-lab)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode("utf-8")
except Exception as e:
    print("pool file not available yet: " + str(e))
    raise SystemExit(0)
data = json.loads(body)
assert data.get("v") in (3, 4, 5, 6, 7) and "code" in data and "fold" in data and "isomer" in data, "bad pool file shape"
rec = {"v": 4, "fetched_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "pools": data}
with open(OUT, "w") as f:
    json.dump(rec, f, indent=1)
cub = data.get("cuboid", {})
quq = data.get("cuboidQ", {})
alc = data.get("alcohol", {})
print("code: %d samples; fold: %d/%d done; isomer: %d done; cuboid: %s done; cuboidQ: %s done; alcohol: %s done" % (
    data["code"]["sampled"], data["fold"]["done"], data["fold"]["total"], data["isomer"]["done"],
    cub.get("done", "n/a"), quq.get("done", "n/a"), alc.get("done", "n/a")))
