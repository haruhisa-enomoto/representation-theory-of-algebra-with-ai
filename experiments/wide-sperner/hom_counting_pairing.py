"""Certify a Hom-counting pairing on specified representation-finite algebras.

Generate: uv run python experiments/wide-sperner/hom_counting_pairing.py
Verify:   uv run python experiments/wide-sperner/hom_counting_pairing.py --verify

QPA supplies module operations for six new F_2 presentations. Twelve older
presentations come from two_shadow_probe.json. Product tables use the direct
product decomposition of module categories. Linear algebra is exact modulo
1000003; a supplied inverse certifies a nonzero determinant over Q(t).
"""

from __future__ import annotations

import argparse
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
import json
from math import isqrt, lcm
from pathlib import Path
import platform
import sys

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib"))
SOURCE = ROOT / "data/wide-sperner/two_shadow_probe.json"
OUTPUT = ROOT / "data/wide-sperner/hom_counting_pairing.json"
PRIME = 1000003
SPECIALIZATION = 2

# Key, vertices, arrows, truncation length, independently expected AR count.
NEW_CASES = [
    ("d4_sink", 4, [(2, 1), (3, 1), (4, 1)], 4, 12),
    ("d4_mixed", 4, [(2, 1), (1, 3), (1, 4)], 4, 12),
    ("a5_zigzag", 5, [(1, 2), (3, 2), (3, 4), (5, 4)], 5, 15),
    ("e6_op", 6, [(2, 3), (1, 2), (4, 3), (5, 4), (6, 3)], 6, 36),
    ("cycle4_l5", 4, [(1, 2), (2, 3), (3, 4), (4, 1)], 5, 20),
    ("cycle5_l6", 5, [(1, 2), (2, 3), (3, 4), (4, 5), (5, 1)], 6, 30),
]


def faces(vertices, compatible, accept, maximum):
    answer = []

    def grow(current, remaining):
        if not accept(current):
            return
        answer.append(current)
        if len(current) == maximum:
            return
        for i, x in enumerate(remaining):
            grow(current + (x,), [y for y in remaining[i + 1:] if compatible(x, y)])

    grow((), list(vertices))
    return answer


def generate_modules(spec):
    import qpa
    from ar_knitting_qpa import knit_indecomposables

    name, n, edges, loewy, expected = spec
    quiver = qpa.Quiver.indexed(n, [(a, b, f"a{i}") for i, (a, b) in enumerate(edges)])
    algebra = qpa.QuotientAlgebra.truncated(qpa.Field.prime(2), quiver, loewy)
    knit = knit_indecomposables(algebra, expected_count=expected)
    assert knit.complete and knit.cap is None
    modules = list(knit.modules)
    hom = [[len(a.hom_basis_to(b) or []) for b in modules] for a in modules]
    tau = [m.d_tr() for m in modules]
    ht = [[len(a.hom_basis_to(b) or []) for b in tau] for a in modules]
    er = [len(m.endomorphism_algebra().radical_basis_matrices) for m in modules]
    semibricks = faces([i for i, r in enumerate(er) if r == 0],
                       lambda x, y: hom[x][y] == hom[y][x] == 0,
                       lambda _: True, n)

    def gen_minimal(summands):
        for x in summands:
            rest = qpa.MatrixModule.direct_sum([modules[y] for y in summands if y != x])
            if rest is not None and rest.right_fac_approximation(modules[x]).is_surjective:
                return False
        return True

    generators = faces([i for i in range(len(modules)) if ht[i][i] == 0],
                       lambda x, y: ht[x][y] == ht[y][x] == 0, gen_minimal, n)
    wides = [{y for y in range(len(modules))
              if all(hom[x][y] == ht[y][x] == 0 for x in g)} for g in generators]
    simples = []
    for g, w in zip(generators, wides):
        candidates = [s for s in semibricks if len(s) == n - len(g) and set(s) <= w]
        assert len(candidates) == 1
        simples.append(candidates[0])
    return {
        "case": name, "vertices": n, "arrows": edges,
        "truncation_length": loewy, "relations": [], "expected_count": expected,
        "ar_queue_exhausted": True, "cap": None,
        "module_dimensions": [m.dimension_vector for m in modules],
        "hom_dimensions": hom, "hom_to_tau_dimensions": ht,
        "endomorphism_radical_dimensions": er,
        "semibricks": simples, "genminimal_faces": generators,
        "wides": list(map(sorted, wides)),
    }


def verify_module_tables(c):
    """Trust QPA's frozen Hom/AR tables; independently check finite encodings.

    Generation uses QPA Fac approximations. Verification uses the distinct
    criterion Gen(N) = left-Hom-perp(right-Hom-perp(N)) for tau-rigid N.
    """
    n, h, ht = c["vertices"], c["hom_dimensions"], c["hom_to_tau_dimensions"]
    m = len(h)
    assert c["ar_queue_exhausted"] and c["cap"] is None
    assert all(len(row) == m for row in h + ht)
    if "expected_count" in c:
        assert m == c["expected_count"]
    ss = {frozenset(s) for s in faces(
        [i for i, r in enumerate(c["endomorphism_radical_dimensions"]) if r == 0],
        lambda x, y: h[x][y] == h[y][x] == 0, lambda _: True, n)}

    def gen_minimal(g):
        return all(any(h[x][y] > 0 and all(h[z][y] == 0 for z in g if z != x)
                       for y in range(m)) for x in g)

    gg = {frozenset(g) for g in faces([i for i in range(m) if ht[i][i] == 0],
          lambda x, y: ht[x][y] == ht[y][x] == 0, gen_minimal, n)}
    assert ss == {frozenset(s) for s in c["semibricks"]}
    assert gg == {frozenset(g) for g in c["genminimal_faces"]}
    assert len(ss) == len(gg) == len(c["wides"])
    assert len({frozenset(w) for w in c["wides"]}) == len(ss)
    for s, g, w in zip(c["semibricks"], c["genminimal_faces"], c["wides"]):
        assert len(s) + len(g) == n and set(s) <= set(w)
        assert set(w) == {y for y in range(m) if all(h[x][y] == ht[y][x] == 0 for x in g)}


def field_factor():
    return {"case": "k", "vertices": 1, "hom_dimensions": [[1]],
            "hom_to_tau_dimensions": [[0]], "genminimal_faces": [[], [0]],
            "semibricks": [[0], []], "wides": [[0], []]}


def product(a, b):
    na, nb = len(a["hom_dimensions"]), len(b["hom_dimensions"])
    result = {"case": a["case"] + "*" + b["case"],
              "vertices": a["vertices"] + b["vertices"]}
    for key in ["hom_dimensions", "hom_to_tau_dimensions"]:
        result[key] = [list(row) + [0] * nb for row in a[key]]
        result[key] += [[0] * na + list(row) for row in b[key]]
    for key in ["semibricks", "genminimal_faces", "wides"]:
        result[key] = [list(s) + [i + na for i in t] for s in a[key] for t in b[key]]
    return result


def presentations(old, new):
    # Product scope is explicit; no closure theorem for the pairing is assumed.
    k = field_factor()
    return (old + [product(c, k) for c in old]
            + [product(product(c, k), k) for c in old[:7]]
            + [product(old[0], old[0])] + new)


def matrix(c, p, *, t=SPECIALIZATION, by_containment=False):
    h, ht = c["hom_dimensions"], c["hom_to_tau_dimensions"]
    rows = [i for i, s in enumerate(c["semibricks"]) if len(s) == p]
    cols = [j for j, g in enumerate(c["genminimal_faces"]) if len(g) == p]
    assert len(rows) == len(cols)
    entries = []
    for i in rows:
        s = c["semibricks"][i]
        row = []
        for j in cols:
            g = c["genminimal_faces"][j]
            allowed = (set(s) <= set(c["wides"][j]) if by_containment else
                       all(h[m][b] == ht[b][m] == 0 for b in s for m in g))
            exponent = sum(h[b][m] for b in s for m in g)
            row.append(pow(t, exponent, PRIME) if allowed else 0)
        entries.append(row)
    return np.array(entries, dtype=np.int64)


def inverse(a):
    n = len(a)
    a = np.concatenate((a.copy() % PRIME, np.eye(n, dtype=np.int64)), axis=1)
    for j in range(n):
        nz = np.flatnonzero(a[j:, j])
        assert len(nz), ("singular specialization", n, j)
        k = j + nz[0]
        a[[j, k]] = a[[k, j]]
        a[j] = a[j] * pow(int(a[j, j]), -1, PRIME) % PRIME
        coefficients = a[:, j].copy()
        coefficients[j] = 0
        a = (a - coefficients[:, None] * a[j]) % PRIME
    return a[:, n:]


def multiply(a, b):
    assert a.shape[1] * (PRIME - 1) ** 2 <= np.iinfo(np.int64).max
    return a @ b % PRIME


def verify_inverse(a, inv):
    inv = np.array(inv, dtype=np.int64)
    assert a.shape == inv.shape and np.all((0 <= inv) & (inv < PRIME))
    eye = np.eye(len(a), dtype=np.int64)
    assert np.array_equal(multiply(a, inv), eye)
    assert np.array_equal(multiply(inv, a), eye)


def unweighted_certificate(c):
    a = sp.Matrix(matrix(c, 1, t=1).tolist())
    _, columns = a.rref()
    _, rows = a[:, list(columns)].T.rref()
    kernel = []
    for v in a.nullspace():
        scale = lcm(*(int(x.q) for x in v))
        kernel.append([int(scale * x) for x in v])
    minor = np.array(a.extract(rows, columns).tolist(), dtype=np.int64)
    return {"case": c["case"], "rank": len(columns), "kernel": kernel,
            "minor_rows": list(rows), "minor_columns": list(columns),
            "minor_inverse": inverse(minor).tolist()}


def verify_unweighted(c, cert):
    a = matrix(c, 1, t=1)
    kernel = sp.Matrix(cert["kernel"]).T
    assert kernel.cols == len(a) - cert["rank"] > 0
    assert sp.Matrix(a.tolist()) * kernel == sp.zeros(len(a), kernel.cols)
    assert kernel.rank() == kernel.cols
    r, s = cert["minor_rows"], cert["minor_columns"]
    assert len(set(r)) == len(set(s)) == cert["rank"]
    verify_inverse(a[np.ix_(r, s)], cert["minor_inverse"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    assert all(PRIME % d for d in range(2, isqrt(PRIME) + 1))
    source_bytes = SOURCE.read_bytes()
    old = json.loads(source_bytes)["cases"]
    if args.verify:
        data = json.loads(args.output.read_text())
        assert data["source_sha256"] == sha256(source_bytes).hexdigest()
        assert data["prime"] == PRIME and data["specialization"] == SPECIALIZATION
    else:
        data = {
            "schema": "wide-hom-counting-pairing-v1",
            "date": datetime.now().astimezone().isoformat(), "agent": "codex",
            "field": "F_2", "qpa_version": version("qpa-rust"),
            "python_version": platform.python_version(),
            "numpy_version": np.__version__, "sympy_version": sp.__version__,
            "conventions": "Right modules; path products in traversal order; vertices one-based, module indices zero-based. Pairing coefficients lie in Z[t].",
            "source": str(SOURCE.relative_to(ROOT)),
            "source_sha256": sha256(source_bytes).hexdigest(),
            "prime": PRIME, "specialization": SPECIALIZATION,
            "new_cases": [generate_modules(spec) for spec in NEW_CASES],
            "presentations": [],
            "unweighted_obstructions": [unweighted_certificate(c) for c in old
                                        if c["case"] in {"preproj_a4", "e6"}],
        }
    for c in old + data["new_cases"]:
        verify_module_tables(c)
    all_cases = presentations(old, data["new_cases"])
    if not args.verify:
        for c in all_cases:
            record = {"case": c["case"], "vertices": c["vertices"], "pairs": []}
            for p in range(1, (c["vertices"] + 1) // 2):
                a = matrix(c, p)
                record["pairs"].append({"p": p, "size": len(a),
                                        "inverse": inverse(a).tolist()})
            data["presentations"].append(record)
            print("generated", c["case"], [r["size"] for r in record["pairs"]], flush=True)
    assert len(all_cases) == len(data["presentations"])
    for c, cert in zip(all_cases, data["presentations"]):
        assert c["case"] == cert["case"] and c["vertices"] == cert["vertices"]
        assert [r["p"] for r in cert["pairs"]] == list(range(1, (c["vertices"] + 1) // 2))
        for r in cert["pairs"]:
            a = matrix(c, r["p"], by_containment=True)
            assert len(a) == r["size"]
            verify_inverse(a, r["inverse"])
    by_name = {c["case"]: c for c in old}
    for cert in data["unweighted_obstructions"]:
        verify_unweighted(by_name[cert["case"]], cert)
    if not args.verify:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print("Verified", len(all_cases), "presentations and",
          sum(len(c["pairs"]) for c in data["presentations"]), "nontrivial pairs.")


if __name__ == "__main__":
    main()
