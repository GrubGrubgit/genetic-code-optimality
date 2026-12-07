import json
from datetime import datetime, timezone
chunks = [json.load(open('results/weighted_%d.json' % s)) for s in (3001,3002,3003,3004,3005)]
n = sum(c['n_random'] for c in chunks)
better = sum(c['n_better'] for c in chunks)
summary = {
    "n_random": n, "seeds": [c['seed'] for c in chunks],
    "ti": 2.0, "tv": 1.0,
    "ms_canonical": chunks[0]['ms_canonical'],
    "min_random": min(c['min_random'] for c in chunks),
    "n_better": better, "fraction_better": better / n,
    "note": "transition:transversion 2:1 weighted MS, our variant; block-preserving randomization",
    "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
}
json.dump(summary, open('results/weighted_summary.json','w'), indent=1)
print(json.dumps(summary, indent=1))
