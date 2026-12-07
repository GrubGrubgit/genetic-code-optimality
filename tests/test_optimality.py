"""Gates: unweighted MS (~1e-4, matches literature) and 2:1 weighted MS."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from code_sampling import sample, MS_CANONICAL, sample_weighted

GATE_N, GATE_SEED = 20000, 20261207

def test_canonical_near_optimal():
    r = sample(GATE_N, GATE_SEED)
    assert r["n_better"] <= 5, r
    assert r["ms_canonical"] < 6.0, r

def test_deterministic():
    assert sample(2000, 7) == sample(2000, 7)

def test_weighted_strong():
    r = sample_weighted(20000, 3001)
    assert r["n_better"] <= 6, r

if __name__ == "__main__":
    test_canonical_near_optimal()
    test_deterministic()
    test_weighted_strong()
    print("test_optimality: EXIT 0 (ms_canonical = %.4f)" % MS_CANONICAL)
