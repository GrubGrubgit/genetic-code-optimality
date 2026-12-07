import sys
sys.path.insert(0, 'src')
from code_sampling import *
MITO = dict(CANONICAL)
MITO.update({"UGA": "W", "AGA": "*", "AGG": "*", "AUA": "M"})
MITO_SENSE = [c for c in ALL_CODONS if MITO[c] != "*"]
MITO_STOPS = [c for c in ALL_CODONS if MITO[c] == "*"]
_blocks = {}
for c in ALL_CODONS:
    _blocks.setdefault(MITO[c], []).append(c)
MITO_AA_BLOCKS = [_blocks[k] for k in sorted(_blocks) if k != "*"]
assert len(MITO_AA_BLOCKS) == 20, len(MITO_AA_BLOCKS)
def ms_mito(code):
    pr = POLAR_REQUIREMENT
    tot, n = 0.0, 0
    for c in MITO_SENSE:
        p0 = pr[code[c]]
        for m in NEIGHBORS[c]:
            a = code[m]
            if a == "*":
                continue
            d = pr[a] - p0
            tot += d * d
            n += 1
    return tot / n
def random_mito_code(rng):
    perm = AA_LABELS[:]
    rng.shuffle(perm)
    code = {}
    for block, aa in zip(MITO_AA_BLOCKS, perm):
        for c in block:
            code[c] = aa
    for c in MITO_STOPS:
        code[c] = "*"
    return code
if __name__ == "__main__":
    import json, random
    n = int(sys.argv[1]); seed = int(sys.argv[2])
    rng = random.Random(seed)
    ms0 = ms_mito(MITO)
    better = 0; minr = float("inf")
    for _ in range(n):
        m = ms_mito(random_mito_code(rng))
        if m < minr: minr = m
        if m < ms0: better += 1
    print(json.dumps({"n_random": n, "seed": seed, "ms_mito": ms0,
                      "min_random": minr, "n_better": better,
                      "fraction_better": better / n}, indent=1))
