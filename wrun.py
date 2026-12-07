import sys
sys.path.insert(0, 'src')
from code_sampling import sample_weighted
import json
n = int(sys.argv[1]); seed = int(sys.argv[2]); out = sys.argv[3]
res = sample_weighted(n, seed)
print(json.dumps(res, indent=1))
with open(out, 'w') as f:
    json.dump(res, f, indent=1)
