"""Gates: unweighted MS; 2:1 weighted MS; mito code vs own structure."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from code_sampling import sample, MS_CANONICAL, sample_weighted

GATE_N, GATE_SEED = 20000, 20261207
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def test_canonical_near_optimal():
    r = sample(GATE_N, GATE_SEED)
    assert r["n_better"] <= 5, r
    assert r["ms_canonical"] < 6.0, r

def test_deterministic():
    assert sample(2000, 7) == sample(2000, 7)

def test_weighted_strong():
    r = sample_weighted(20000, 3001)
    assert r["n_better"] <= 6, r

def test_mito_strong():
    r = subprocess.run([sys.executable, "mito.py", "20000", "4001"],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, r.stderr[-300:]
    d = json.loads(r.stdout)
    assert d["n_better"] <= 20, d

def test_stoppenalty_robust():
    import json, subprocess
    r = subprocess.run([sys.executable, "stopvar.py", "20000", "20261207"],
                       capture_output=True, text=True, cwd=REPO)
    assert r.returncode == 0, r.stderr[-300:]
    d = json.loads(r.stdout)
    assert d["n_better"] <= 10, d

if __name__ == "__main__":
    test_canonical_near_optimal()
    test_deterministic()
    test_weighted_strong()
    test_mito_strong()
    test_stoppenalty_robust()
    print("test_optimality: EXIT 0 (ms_canonical = %.4f)" % MS_CANONICAL)
