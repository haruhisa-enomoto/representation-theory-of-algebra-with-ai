"""Exact finite tests of a proposed covering power formula, not universal OP.

Right modules over GF(2); arrows multiply in traversal order. QPA constructs
the algebras, knits complete AR components, and supplies trace/reject data.
The existing Horn profiler counts quotients of arbitrary finite direct sums.
Run with uv run python experiments/op-invariance/cyclic_cover_power_probe.py.
"""
from __future__ import annotations

import argparse
from datetime import datetime
from importlib.metadata import version
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import qpa
from lib.ar_knitting_qpa import knit_indecomposables
from subcat.qpa_horn import (
    RUST_PROFILE_BIN, fac_horn_rules, sub_horn_rules, profile_from_rules,
)
from subcat.qpa_lattice import Closure

# Each relation is a list of (coefficient, arrow-index path) terms.
# The degree is an integer grading, not claimed to be the categorical one.
CASES = {
    "preprojective_a4": {
        "vertices": 4,
        "arrows": [(0, 1), (1, 0), (1, 2), (2, 1), (2, 3), (3, 2)],
        "degrees": [0, 1, 0, 1, 0, 1],
        "relations": [[(1, [0, 1])], [(1, [1, 0]), (-1, [2, 3])],
                      [(1, [3, 2]), (-1, [4, 5])], [(1, [5, 4])]],
        "base_indec": 40, "periods": [1, 2, 3],
    },
    "loop_through": {
        "vertices": 3,
        "arrows": [(0, 1), (1, 2), (1, 1)],
        "degrees": [0, 0, 1],
        "relations": [[(1, [0, 2])], [(1, [2, 1])],
                      [(1, [0, 1])], [(1, [2, 2, 2])]],
        "base_indec": 13, "periods": [1, 2, 3],
    },
    "barbell": {
        "vertices": 2,
        "arrows": [(0, 0), (1, 1), (0, 1)],
        "degrees": [1, 1, 0],
        "relations": [[(1, [0, 2])], [(1, [2, 1])],
                      [(1, [0, 0, 0])], [(1, [1, 1, 1])]],
        "base_indec": 15, "periods": [1, 2],
    },
    "cluster_d4": {
        "vertices": 4,
        "arrows": [(0, 2), (0, 3), (1, 0), (2, 1), (3, 1)],
        "degrees": [0, 0, 1, 0, 0],
        "relations": [[(1, [3, 2])], [(1, [4, 2])],
                      [(1, [0, 3]), (-1, [1, 4])],
                      [(1, [2, 0])], [(1, [2, 1])]],
        "base_indec": 12, "periods": [1, 2],
    },
    "auslander_truncated_cubic": {
        "vertices": 3,
        "arrows": [(0, 1), (1, 0), (1, 2), (2, 1)],
        "degrees": [0, 1, 0, 1],
        "relations": [[(1, [0, 1])],
                      [(1, [1, 0]), (-1, [2, 3])]],
        "base_indec": 21, "periods": [1, 2],
    },
}


def cover_algebra(spec, period):
    vertices = [f"v{v}_{s}" for s in range(period)
                for v in range(spec["vertices"])]
    arrows = [(f"v{v}_{s}", f"v{w}_{(s + spec['degrees'][j]) % period}",
               f"a{j}_{s}")
              for s in range(period) for j, (v, w) in enumerate(spec["arrows"])]
    pa = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver(vertices, arrows))
    relations = []
    for relation in spec["relations"]:
        endpoints, degrees = set(), set()
        for _, path in relation:
            assert path
            for j, k in zip(path, path[1:]):
                assert spec["arrows"][j][1] == spec["arrows"][k][0]
            endpoints.add((spec["arrows"][path[0]][0],
                           spec["arrows"][path[-1]][1]))
            degrees.add(sum(spec["degrees"][j] for j in path))
        assert len(endpoints) == len(degrees) == 1
        for start in range(period):
            total = pa.zero()
            for coefficient, path in relation:
                height, term = start, None
                for j in path:
                    arrow = pa.generator(f"a{j}_{height}")
                    term = arrow if term is None else term * arrow
                    height = (height + spec["degrees"][j]) % period
                total = total + term if coefficient == 1 else total - term
                assert coefficient in (-1, 1)
            relations.append(total)
    return pa.quotient(relations)


def polynomial_power(coefficients, exponent):
    answer = [1]
    for _ in range(exponent):
        product = [0] * (len(answer) + len(coefficients) - 1)
        for i, x in enumerate(answer):
            for j, y in enumerate(coefficients):
                product[i + j] += x * y
        answer = product
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=list(CASES), action="append")
    parser.add_argument("--algorithm", choices=["shannon", "delete-layer-par"],
                        default="shannon")
    parser.add_argument("--output", type=Path,
                        default=ROOT / "data/op-invariance/cyclic_cover_power_probe.json")
    args = parser.parse_args()
    if args.algorithm != "shannon" and not RUST_PROFILE_BIN.exists():
        raise SystemExit("Build the existing profiler with cargo build --release "
                         "--manifest-path lib/rust/op_profile/Cargo.toml")
    payload = {"date": datetime.now().astimezone().isoformat(),
               "qpa_rust": version("qpa-rust"), "field": "GF(2)",
               "module_side": "right", "algorithm": args.algorithm,
               "cases": {}, "rows": []}
    for name in args.case or CASES:
        spec = CASES[name]
        payload["cases"][name] = spec
        base_q = base_s = None
        for period in spec["periods"]:
            start = time.monotonic()
            algebra = cover_algebra(spec, period)
            knit = knit_indecomposables(algebra,
                                       expected_count=period * spec["base_indec"])
            assert knit.complete and knit.expected_count_matches, (name, period)
            closure = Closure(knit.modules, 2)
            rules_q, rules_s = fac_horn_rules(closure), sub_horn_rules(closure)
            rq = profile_from_rules(closure.n, rules_q, algo=args.algorithm)
            rs = profile_from_rules(closure.n, rules_s, algo=args.algorithm)
            residues = []
            for module in knit.modules:
                end = module.endomorphism_algebra()
                residues.append(end.dimension - len(end.radical_basis_matrices))
            if period == 1:
                base_q, base_s = rq, rs
            row = {"case": name, "period": period,
                   "algebra_dimension": int(algebra.dimension()),
                   "indec_count": knit.module_count, "knitting_complete": knit.complete,
                   "profile_q": rq, "profile_s": rs,
                   "horn_q": rules_q, "horn_s": rules_s,
                   "split_residue_dimensions": residues,
                   "q_power": rq == polynomial_power(base_q, period),
                   "s_power": rs == polynomial_power(base_s, period),
                   "op_equal": rq == rs, "total_q": sum(rq), "total_s": sum(rs),
                   "seconds": round(time.monotonic() - start, 3)}
            payload["rows"].append(row)
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(json.dumps(payload, indent=2) + "\n")
            print(name, period, row["indec_count"], row["q_power"],
                  row["s_power"], row["seconds"], flush=True)
    # A failed power test is evidence, not a program error or an OP refutation.


if __name__ == "__main__":
    main()
