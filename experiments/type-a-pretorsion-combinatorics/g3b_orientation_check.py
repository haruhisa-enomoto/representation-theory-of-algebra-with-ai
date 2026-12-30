"""Recheck every labelled A_n orientation for 1 <= n <= 4 over GF(2).

Uses the existing thin-module Hom/image and trace--reject engine, not the
linear cutoff classification. Leaves the earlier n <= 6 census untouched.
Run: uv run python experiments/type-a-pretorsion-combinatorics/g3b_orientation_check.py
"""
import json
from itertools import product
from math import comb, factorial
from pathlib import Path

from subcat.thinreps import ThinAlgebra, line_algebra

ROOT = Path(__file__).resolve().parents[2]
records = []
for n in range(1, 5):
    for letters in product("LR", repeat=n - 1):
        word = "".join(letters)
        counts = ThinAlgebra(line_algebra(f"A{n}_{word}", word)).pretorsion_count()
        assert counts["LQ"] == counts["LS"] == factorial(n + 1)
        assert counts["torsion"] == comb(2*n + 2, n + 1) // (n + 2)
        changes = sum(a != b for a, b in zip(word, word[1:]))
        expected = {1: (3, 2), 2: (17, 8),
                    3: ((155, 56) if changes == 0 else (163, 64)),
                    4: ((2073, 608) if changes == 0 else
                        (2297, 784) if changes == 1 else (2441, 880))}[n]
        assert (counts["PT"], counts["middles"]) == expected
        record = {"n": n, "word": word, **counts}
        records.append(record)
        print(n, word or "(empty)", counts["PT"], counts["middles"], counts["torsion"], flush=True)
output = ROOT / "paper/type_a_pretorsion_image_closed/orientation-check.json"
output.write_text(json.dumps({"field": "GF(2)", "nmax": 4,
    "convention": "word[i]=R means i+1 -> i+2; L reverses the arrow",
    "engine": "lib/python/subcat/thinreps.py: ThinAlgebra.pretorsion_count",
    "records": records}, indent=2) + "\n")
print("All 15 labelled orientations and Catalan/quotient-submodule checks passed.")
