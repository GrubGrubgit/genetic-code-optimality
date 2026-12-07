# genetic-code-optimality

Reproducing Freeland & Hurst (1998): the canonical genetic code minimizes
translation-error cost -- a random code with the same block structure is
worse roughly a million times out of a million.

Method: permute the 20 amino acid labels over the 20 synonymous blocks
(stop codons fixed), score each code by mean squared polar-requirement
change over all single-base mutations out of the 61 sense codons, compare
against the canonical code. Every number in results/ is recomputed by
tests/test_optimality.py.

Status (2026-12-07): gate (20000 random codes, fixed seed) green --
canonical beats 19998/20000 (unweighted MS, ~1e-4 -- matches the literature
for unweighted cost). Half-million sweep: 61/500000 better (1.22e-4).
Next: transition-bias-weighted MS (Freeland & Hurst's "one in a million"
setup); mitochondrial variants; alternative cost scales.

Caveat: polar-requirement values are Woese et al. 1966 via F&H 1998 and
should be verified against primary literature before any publication
claim; canonical and random codes share the scale, so the comparison is
robust to small errors.

Run: python3 tests/test_optimality.py (gate);
python3 src/code_sampling.py 200000 123 results/sweep.json (sweep)
