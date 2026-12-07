src = open('src/code_sampling.py').read()
anchor = 'MS_CANONICAL = ms_error(CANONICAL)'
assert anchor in src
add = '''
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
        for i, m in enumerate(NEIGHBORS[c]):
            a = code[m]
            if a == "*":
                continue
            d = pr[a] - p0
            w = ti if is_transition(c[i], m[i]) else tv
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
'''
src = src.replace(anchor, anchor + add)
open('src/code_sampling.py','w').write(src)
print('patched')
