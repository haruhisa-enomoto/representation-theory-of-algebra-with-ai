"""Right modules over the 336-dimensional rational algebra and extensions by I_1/S_1."""

import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from math import gcd
from pathlib import Path

import qpa
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

SOURCE = Path("data/openai-homological-counterexample-audit/gamma336-verification.json")


def old_algebra(path):
    data = json.loads(path.read_text())
    q = qpa.Quiver(
        [str(v) for v in data["vertices"]], [tuple(a) for a in data["arrows"]]
    )
    p = qpa.PathAlgebra(qpa.Field.rational(), q)
    rels = []
    for terms in data["relations"]:
        f = p.zero()
        for c, word in terms:
            f += p.element(q.path(word)).scale_left(p.field.element(c))
        rels.append(f)
    return p.quotient(rels)


def modules(r):
    t = r.module_from_integer_matrices([0, 0, 0, 1, 1], [("s3", [[1]])])
    z = r.module_from_integer_matrices(
        [0, 0, 2, 3, 1],
        [
            ("s2", [[0, 0], [1, 0], [0, 1]]),
            ("s3", [[1, 0, 0]]),
            ("u2", [[1, 0, 0], [0, 0, 0]]),
            ("v2", [[0, 0, 0], [1, 0, 0]]),
            ("u3", [[0], [-1], [0]]),
            ("v3", [[0], [0], [-1]]),
        ],
    )
    ext = t.ext1(z)
    z8 = ext.syzygy_inclusion.push_out_with(ext.basis[4])[0].range
    ring = r.opposite()
    return (
        ring.indecomposable_projectives(),
        ring.indecomposable_injectives(),
        ring.simple_modules(),
        t.dual(),
        z8.dual().first_syzygy(),
    )


def trace(module):
    maps = module.hom_basis_to(module)
    sparse = [
        {
            (i, j): sp.Rational(str(x))
            for i, row in enumerate(f.endomorphism_matrix())
            for j, x in enumerate(row)
            if not x.is_zero
        }
        for f in maps
    ]
    pairing = sp.Matrix(
        len(maps),
        len(maps),
        lambda i, j: sum(
            v * sparse[j].get((b, a), 0) for (a, b), v in sparse[i].items()
        ),
    )
    return [len(maps), pairing.rank()]


def line_test(f, b, c):
    # The multiplicity-one representatives of n lines have matrix I_n + 86*11^t.
    # Fixed-fixed block of C^{-1} C^t is (a0+n*a1)/(d0+n*d1).
    inv = f.inv()
    e = inv * f.T
    k = 86 - (c * inv * b)[0]
    d0 = f.det()
    d1 = d0 * k
    a0 = d0 * e
    a1 = d0 * (k * e - inv * b * (b.T - c * e))
    assert all(x.q == 1 for x in [d1, *a0, *a1])
    g = 0
    for x, y in zip(a0, a1):
        g = gcd(g, int(d1 * x - d0 * y))
    assert g and d1
    singular = -d0 / d1
    assert singular.q != 1 or singular < 1
    for div in sp.divisors(g):
        for v in (div, -div):
            n = (v - d0) / d1
            if n.q == 1 and n >= 1:
                assert any(x.q != 1 for x in ((a0 + n * a1) / v))
    return [int(d0), int(d1), int(g)]


def check(source):
    p, inj, sim, u, w = modules(old_algebra(source))
    s = sim[4]
    x = [*p, s, u, w, *inj]
    mat = sp.Matrix([[v.hom_dimension_to(y) for y in x] for v in x])
    assert all(mat[a, 8 + b] == mat[b, a] for a in range(13) for b in range(5))
    assert mat[8:, :8] == sp.zeros(5, 8)
    assert mat.det() == 30 and sum(mat) == 1444
    # Reflected terminal modules exchange P_j and I_(4-j).
    mirror = {
        **{i: 12 - i for i in [*range(5), *range(8, 13)]},
        **{i: i + 8 for i in range(5, 8)},
        **{i: i - 8 for i in range(13, 16)},
    }
    reflected = sp.zeros(16)
    reflected[:13, :13] = mat
    for a in range(16):
        for b in range(16):
            if (a >= 13 or b >= 13) and mirror[a] < 13 and mirror[b] < 13:
                reflected[a, b] = mat[mirror[b], mirror[a]]
    for mask in range(32):
        fixed = list(range(8)) + [8 + j for j in range(5) if mask >> j & 1]
        for reflected_mask in range(8):
            rows = fixed + [13 + j for j in range(3) if reflected_mask >> j & 1]
            c = reflected.extract(rows, rows)
            assert hermite_normal_form(c) != hermite_normal_form(c.T)
    kernels = [sim[j].hom_basis_to(inj[j])[0].cokernel() for j in range(5)]
    sizes = [w.ext1_dimension(v) for v in kernels]
    assert sizes == [0, 4, 0, 6, 0]
    k = kernels[1]
    assert trace(k) == [51, 1] and trace(w) == [37, 1]
    assert not k.hom_dimension_to(w) and not w.hom_dimension_to(k)
    assert not s.ext1_dimension(k)
    ext = w.ext1(k)
    bases = []
    for h in ext.basis:
        middle = ext.syzygy_inclusion.push_out_with(h)[0].range
        b = sp.Matrix([y.hom_dimension_to(middle) for y in x])
        c = sp.Matrix([[middle.hom_dimension_to(y) for y in x]])
        end = middle.hom_dimension_to(middle)
        certificate = [middle.dimension_vector, list(b), list(c), end]
        assert end == 87
        bases.append(certificate)
    assert all(v == bases[0] for v in bases)
    counts = {}
    for mask in range(32):
        if mask & 2:
            ix = list(range(8)) + [8 + j for j in range(5) if mask >> j & 1]
            counts[str(mask)] = line_test(
                mat.extract(ix, ix), b.extract(ix, [0]), c.extract([0], ix)
            )
    assert counts["31"] == [30, -420, 60]
    return {
        "base_order": [
            "P0",
            "P1",
            "P2",
            "P3",
            "P4",
            "S4",
            "DT4",
            "W8",
            "I0",
            "I1",
            "I2",
            "I3",
            "I4",
        ],
        "hom": mat.tolist(),
        "reflected_unequal_lattices": 32 * 8,
        "ext_to_injective_by_socle": sizes,
        "end_dim_trace_rank_K_W": [[51, 1], [37, 1]],
        "S4_ext1_K": 0,
        "K1_bridge_dimension_incoming_outgoing_end": bases[0],
        "K1_ext_basis_checked": len(bases),
        "det_constant_linear_and_gcd_per_injective_mask": counts,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output", type=Path)
    group.add_argument("--verify", type=Path)
    args = parser.parse_args()
    result = json.loads(json.dumps(check(args.source), default=int))
    record = {
        "field": "Q",
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "qpa-rust": version("qpa-rust"),
        "sympy": sp.__version__,
        "result": result,
    }
    if args.output:
        args.output.write_text(json.dumps(record, indent=2) + "\n")
    else:
        stored = json.loads(args.verify.read_text())
        assert stored["field"] == "Q" and stored["result"] == result
    print(
        "Verified old injective additions, reflected endpoint choices and the 51-dimensional bridge family."
    )


if __name__ == "__main__":
    main()
