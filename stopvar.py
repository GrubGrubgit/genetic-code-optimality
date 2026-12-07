import sys, json
sys.path.insert(0, 'src')
from code_sampling import *
PR_RANGE = max(POLAR_REQUIREMENT.values()) - min(POLAR_REQUIREMENT.values())
PENALTY = PR_RANGE ** 2
def ms_stoppens(code):
    pr = POLAR_REQUIREMENT
    tot, n = 0.0, 0
    for c in SENSE_CODONS:
        p0 = pr[code[c]]
        for m in NEIGHBORS[c]:
            a = code[m]
            if a == "*":
                tot += PENALTY; n += 1
            else:
                d = pr[a] - p0
                tot += d * d; n += 1
    return tot / n
if __name__ == "__main__":
    import random
    n, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    ms0 = ms_stoppens(CANONICAL)
    better = 0; minr = float("inf")
    for _ in range(n):
        m = ms_stoppens(random_block_code(rng))
        if m < minr: minr = m
        if m < ms0: better += 1
    print(json.dumps({"n_random": n, "seed": seed, "ms_canonical": ms0,
                      "min_random": minr, "n_better": better,
                      "fraction_better": better / n}, indent=1))
