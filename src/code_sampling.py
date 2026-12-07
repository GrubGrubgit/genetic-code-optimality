"""Genetic code optimality -- Freeland & Hurst (1998) reproduction.

Claim: the canonical genetic code minimizes translation-error cost: for a
random code with the same block structure, the mean squared change in amino
acid polar requirement over all single-base mutations is almost always
worse ("one in a million").

Method: block-preserving randomization -- permute the 20 amino acid labels
over the 20 synonymous blocks (stop codons fixed), score each random code
by MS error, compare against the canonical code.
"""
import json, random, sys
from datetime import datetime, timezone
from itertools import product

BASES = "TCAG"
ALL_CODONS = ["".join(p) for p in product(BASES, repeat=3)]

CANONICAL = {
    "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L",
    "CTT": "L", "CTC": "L", "CTA": "L", "CTG": "L",
    "ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
    "GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V",
    "TCT": "S", "TCC": "S", "TCA": "S", "TCG": "S",
    "CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "GCT": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
    "CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "AAT": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W",
    "CGT": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}

# Woese et al. 1966 polar requirement, as used by Freeland & Hurst 1998.
# TODO: verify each value against primary literature before any
# publication claim. The comparison result is robust to small errors
# (canonical and random codes are scored on the same scale).
POLAR_REQUIREMENT = {
    "A": 7.0, "R": 9.1, "N": 10.0, "D": 13.0, "C": 4.8,
    "Q": 8.6, "E": 12.5, "G": 7.9, "H": 8.4, "I": 4.9,
    "L": 4.9, "K": 10.1, "M": 5.3, "F": 5.0, "P": 6.6,
    "S": 7.5, "T": 6.6, "W": 5.2, "Y": 5.4, "V": 5.6,
}

SENSE_CODONS = [c for c in ALL_CODONS if CANONICAL[c] != "*"]
STOP_CODONS = [c for c in ALL_CODONS if CANONICAL[c] == "*"]

_blocks = {}
for c in ALL_CODONS:
    _blocks.setdefault(CANONICAL[c], []).append(c)
AA_ONLY_BLOCKS = [_blocks[k] for k in sorted(_blocks) if k != "*"]
assert len(AA_ONLY_BLOCKS) == 20
AA_LABELS = sorted(POLAR_REQUIREMENT)
assert len(AA_LABELS) == 20

NEIGHBORS = {}
for c in ALL_CODONS:
    nbs = []
    for i in range(3):
        for b in BASES:
            if b != c[i]:
                nbs.append(c[:i] + b + c[i + 1:])
    NEIGHBORS[c] = nbs
    assert len(nbs) == 9

def ms_error(code):
    """Mean squared polar-requirement change over all point mutations
    out of the 61 sense codons (mutations into stops skipped)."""
    pr = POLAR_REQUIREMENT
    tot, n = 0.0, 0
    for c in SENSE_CODONS:
        p0 = pr[code[c]]
        for m in NEIGHBORS[c]:
            a = code[m]
            if a == "*":
                continue
            d = pr[a] - p0
            tot += d * d
            n += 1
    return tot / n

MS_CANONICAL = ms_error(CANONICAL)
PURINES = {"A", "G"}

def is_transition(a, b):
    """Single-base change a -> b: transition iff both purines or both pyrimidines."""
    return (a in PURINES) == (b in PURINES)

def ms_error_weighted(code, ti=2.0, tv=1.0):
    """Transition/transversion-weighted MS (ti:tv weights, default 2:1).
    Our variant of the Freeland-Hurst setup; F and H's exact weights need
    primary-literature check."""
    pr = POLAR_REQUIREMENT
    tot, wsum = 0.0, 0.0
    for c in SENSE_CODONS:
        p0 = pr[code[c]]
        for m in NEIGHBORS[c]:
            a = code[m]
            if a == "*":
                continue
            pos = next(p for p in range(3) if c[p] != m[p])
            d = pr[a] - p0
            w = ti if is_transition(c[pos], m[pos]) else tv
            tot += w * d * d
            wsum += w
    return tot / wsum

MS_CANONICAL_W = ms_error_weighted(CANONICAL)

def sample_weighted(n, seed, ti=2.0, tv=1.0):
    rng = random.Random(seed)
    better = 0
    min_r = float("inf")
    for _ in range(n):
        m = ms_error_weighted(random_block_code(rng), ti, tv)
        if m < min_r:
            min_r = m
        if m < MS_CANONICAL_W:
            better += 1
    return {"n_random": n, "seed": seed, "ti": ti, "tv": tv,
            "ms_canonical": MS_CANONICAL_W, "min_random": min_r,
            "n_better": better, "fraction_better": better / n}


def random_block_code(rng):
    """Random code preserving block structure and stop positions."""
    perm = AA_LABELS[:]
    rng.shuffle(perm)
    code = {}
    for block, aa in zip(AA_ONLY_BLOCKS, perm):
        for c in block:
            code[c] = aa
    for c in STOP_CODONS:
        code[c] = "*"
    return code

def sample(n, seed):
    rng = random.Random(seed)
    better = 0
    min_r = float("inf")
    for _ in range(n):
        m = ms_error(random_block_code(rng))
        if m < min_r:
            min_r = m
        if m < MS_CANONICAL:
            better += 1
    return {"n_random": n, "seed": seed, "ms_canonical": MS_CANONICAL,
            "min_random": min_r, "n_better": better,
            "fraction_better": better / n}

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261207
    out = sys.argv[3] if len(sys.argv) > 3 else None
    res = sample(n, seed)
    res["updated_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print(json.dumps(res, indent=1))
    if out:
        with open(out, "w") as f:
            json.dump(res, f, indent=1)
