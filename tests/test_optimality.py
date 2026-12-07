"""Gate: unweighted MS -- canonical code beats all but a handful of 20000
block-preserving random codes (seed observes exactly 2; gate allows <= 5).
This matches the literature for UNWEIGHTED MS (~1e-4); Freeland & Hurst's
"one in a million" headline needs transition-bias weighting (milestone)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from code_sampling import sample, MS_CANONICAL

GATE_N, GATE_SEED = 20000, 20261207

def test_canonical_near_optimal():
    r = sample(GATE_N, GATE_SEED)
    assert r["n_better"] <= 5, r
    assert r["ms_canonical"] < 6.0, r  # sanity: canonical MS ~ 5.19

def test_deterministic():
    assert sample(2000, 7) == sample(2000, 7)

if __name__ == "__main__":
    test_canonical_near_optimal()
    test_deterministic()
    print("test_optimality: EXIT 0 (ms_canonical = %.4f)" % MS_CANONICAL)

def test_weighted_strong():
    """2:1 transition-weighted MS: canonical beats all but a handful of 20000."""
    from code_sampling import sample_weighted
    r = sample_weighted(20000, 3001)
    assert r["n_better"] <= 6, r
