"""Two-vertex deletions meeting the exchanged positive pullback pair, over GF(2)."""

from functools import cache
from importlib.metadata import version
from pathlib import Path
import json
import sys

from sympy import Matrix
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import (
    conjugate,
    cyclic_module,
    exceptional_pullback_pair,
    make_cover_function,
    prepare_pullbacks,
)
from lib.four_axis_cubic_qpa import integral_hom_dimension, modules, quotient, swap


def model():
    labels, base, k, Y, gY, _ = prepare_pullbacks()
    w1, w2 = exceptional_pullback_pair(base, k, Y, gY)
    assert w2.isomorphic_to(cyclic_module(k.right_acting_algebra, [1, 2], []))
    return dict(zip(labels + ["W1", "W2"], base + [w1, w2])), Y, gY


def census(base):
    labels = list(base)
    hom = Matrix(
        [[m.hom_dimension_to(n) for n in base.values()] for m in base.values()]
    )
    g = [0, 1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 13, 15, 14]
    assert all(
        conjugate(base[labels[i]]).isomorphic_to(base[labels[j]])
        for i, j in enumerate(g)
    )
    assert all(hom[i, j] == hom[g[i], g[j]] for i in range(16) for j in range(16))
    w2 = quotient([0, 1, None, None], [])
    graded = modules()[:13] + [swap(w2), w2]
    field = QQ.cyclotomic_field(3)
    z = field.unit

    def entry(i, j):
        dims = [integral_hom_dimension(graded[i], graded[j], s) for s in range(3)]
        assert sum(dims) == hom[i + int(i >= 2), j + int(j >= 2)]
        return sum((n * z**s for s, n in enumerate(dims)), field.zero)

    cartan = DomainMatrix(
        [[entry(i, j) for j in range(15)] for i in range(15)], (15, 15), field
    )
    rows = []
    for i in range(15):
        idx = [j for j in range(16) if j not in (i, 15)]
        ordinary = int(hom.extract(idx, idx).det(method="domain-ge"))
        fixed = None
        if i == 14:
            reps = [j for j in idx if j <= g[j]]
            orbit = Matrix(
                [[sum(hom[a, t] for t in {b, g[b]}) for b in reps] for a in reps]
            )
            fixed = int(orbit.det(method="domain-ge"))
        reduced = [j - int(j > 2) for j in idx if j != 2]
        cubic = cartan.extract(reduced, reduced).det() if i != 1 else None
        rows.append(
            dict(
                deleted=[labels[i], "W2"],
                translate=[labels[g[i]], "W1"],
                ordinary=ordinary,
                fixed=fixed,
                cubic=None if cubic is None else str(field.to_sympy(cubic)),
                cubic_unit=None
                if cubic is None
                else any(cubic in (z**j, -(z**j)) for j in range(3)),
            )
        )
    assert [
        r["deleted"][0]
        for r in rows
        if abs(r["ordinary"]) == 1 and r["cubic_unit"] is not False
    ] == ["T3", "B", "K"]
    assert (
        len({tuple(sorted(r[n])) for r in rows for n in ("deleted", "translate")}) == 29
    )
    return rows


def take(kernel, summand):
    """Return a complementary kernel and an exact pair of basis-map indices."""
    incoming = summand.hom_basis_to(kernel)
    for j, g in enumerate(kernel.hom_basis_to(summand)):
        if g.is_surjective:
            for i, f in enumerate(incoming):
                if f.compose(g).is_injective:
                    return g.kernel(), [i, j]
    raise AssertionError("required direct summand absent")


def singular(base, n):
    kept = {s: m for s, m in base.items() if s not in ("W2", n)}
    cover = make_cover_function(list(kept), list(kept.values()))
    k = base["T4"].top()
    rows = {}

    def omega(m, name):
        ker, rows[name] = cover(m)
        return ker

    if n == "K":
        line = cyclic_module(k.right_acting_algebra, [8], [])
        _, rows["K"]["split"] = take(omega(base[n], "K"), line)
        assert omega(line, "delta4").isomorphic_to(k)
        assert omega(k, "k").isomorphic_to(base[n])
    else:
        X = omega(base["W2"], "W2")
        Y, rows["X"]["split"] = take(omega(X, "X"), k)
        Z = omega(Y, "Y")
        _, rows["Z"]["split"] = take(omega(Z, "Z"), Y)
        assert [m.dimension for m in (X, Y, Z)] == [12, 8, 11]
    return rows


# In the positive corner these are whole kernels, with all multiplicities.
SIMPLE = {
    "T2": ["T3"],
    "T3": ["u21"],
    "T4": ["k"] * 8 + ["d1", "d2", "d4"],
    "L": ["u22"],
    "gL": ["u23"],
    "A": ["u24"],
    "gA": ["u25"],
    "gB": ["k", "u26"],
    "C": ["u27", "u26"],
    "gC": ["u28", "u29"],
    "D": ["k"] * 2,
    "gD": ["k"] * 2,
    "K": ["d4", "d2", "k", "u30"],
    "W1": ["u31"],
}
SYZYGY = {
    "B": ["k", "u29"],
    "W2": ["C"],
    "u21": ["k"] * 7 + ["d2", "d4", "u29", "u27", "u28"],
    "d4": ["k"],
    "k": ["K"],
    "d1": ["u32"],
    "d2": ["C", "k"],
    "u22": ["d4", "k", "d2"],
    "u23": ["d4", "d2", "u30"],
    "u24": ["d4", "k", "u30"],
    "u25": ["d2", "k", "u30"],
    "u26": ["u33"],
    "u27": ["k"],
    "u28": ["k", "C"],
    "u29": ["u32"],
    "u30": ["u26"],
    "u31": ["k", "u26"],
    "u32": ["u28"],
    "u33": ["u27"],
}


def positive(base):
    keep = [n for n in base if n not in ("W2", "B")]
    cover = make_cover_function(keep, [base[n] for n in keep])
    radicals = {s: cover(base[s], keep.index(s)) for s in SIMPLE}
    reps = base.copy()
    reps["k"] = base["T4"].top()
    for label, mask in [("d1", 1), ("d2", 2), ("d4", 8)]:
        reps[label] = cyclic_module(reps["k"].right_acting_algebra, [mask], [])
    for s in ("T3", "L", "gL", "A", "gA", "W1"):
        (name,) = SIMPLE[s]
        reps[name] = radicals[s][0]

    def strip(m, *names):
        for n in names:
            m, _ = take(m, reps[n])
        return m

    reps["u26"] = strip(radicals["gB"][0], "k")
    reps["u29"] = strip(cover(reps["B"])[0], "k")
    reps["u30"] = strip(radicals["K"][0], "d4", "d2", "k")
    for a, b in [("u26", "u33"), ("u33", "u27"), ("u29", "u32"), ("u32", "u28")]:
        reps[b] = cover(reps[a])[0]
    rows = {}

    def check(name, parts, kernel_and_cover):
        m, record = kernel_and_cover
        record["summands"] = parts
        record["split_pairs"] = []
        for n in parts:
            m, pair = take(m, reps[n])
            record["split_pairs"].append(pair)
        assert m.is_zero
        rows[name] = record

    for n, parts in SIMPLE.items():
        check("S_" + n, parts, radicals[n])
    for n, parts in SYZYGY.items():
        check(n, parts, cover(reps[n]))

    @cache
    def pd(n):
        return 0 if n not in SYZYGY else 1 + max(pd(t) for t in SYZYGY[n])

    simple_pd = {n: 2 + max(pd(t) for t in parts) for n, parts in SIMPLE.items()}
    assert max(simple_pd.values()) == 8 and (pd("B"), pd("W2")) == (5, 1)
    return dict(
        rows=rows,
        layers={n: [v[0] for v in reps[n].radical_series()] for n in SYZYGY},
        simple_pd=simple_pd,
        deleted_pd={n: pd(n) for n in ("B", "W2")},
        global_dimension=8,
    )


def mixed_extensions(base, y, gy):
    labels = list(base)[:14] + ["Y", "gY", "W1", "W2"]
    base = [base[n] for n in labels[:14]] + [y, gy, base["W1"], base["W2"]]
    old = 14
    g = [0, 1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 13, 15, 14, 17, 16]
    H = Matrix([[m.hom_dimension_to(n) for n in base] for m in base])
    oldinv = H[:old, :old].inv()
    schur = H[old:, old:] - H[old:, :old] * oldinv * H[:old, old:]
    w2mod = quotient([0, 1, None, None], [])
    graded = modules() + [swap(w2mod), w2mod]
    E = QQ.cyclotomic_field(3)
    z = E.unit

    def entry(i, j):
        ds = [integral_hom_dimension(graded[i], graded[j], s) for s in range(3)]
        assert sum(ds) == H[i + int(i >= 2), j + int(j >= 2)]
        return sum((n * z**s for s, n in enumerate(ds)), E.zero)

    D = DomainMatrix([[entry(i, j) for j in range(17)] for i in range(17)], (17, 17), E)
    cases = []
    for inds in [
        (14, 16),
        (14, 17),
        (15, 16),
        (15, 17),
        (14, 15, 16),
        (14, 15, 17),
        (14, 16, 17),
        (15, 16, 17),
        (14, 15, 16, 17),
    ]:
        indices = [*range(old), *inds]
        det = int(H.extract(indices, indices).det(method="domain-ge"))
        fixed = anti = None
        if all(g[i] in indices for i in indices):
            reps = [i for i in indices if i <= g[i]]
            fixed = int(
                Matrix(
                    [[sum(H[a, u] for u in {b, g[b]}) for b in reps] for a in reps]
                ).det(method="domain-ge")
            )
            anti = det // fixed if fixed else None
        reduced_indices = [i - int(i > 2) for i in indices if i != 2]
        cube = D.extract(reduced_indices, reduced_indices).det()
        cases.append(
            dict(
                extra=[labels[i] for i in inds],
                ordinary=det,
                fixed=fixed,
                anti=anti,
                cubic=str(E.to_sympy(cube)),
            )
        )
    return dict(
        relative_Schur=[[int(schur[i, j]) for j in range(4)] for i in range(4)],
        cases=cases,
    )


if __name__ == "__main__":
    base, Y, gY = model()
    print(
        json.dumps(
            dict(
                field="GF(2)",
                qpa_rust=version("qpa-rust"),
                census=census(base),
                singular={n: singular(base, n) for n in ("T3", "K")},
                positive=positive(base),
                mixed_extensions=mixed_extensions(base, Y, gY),
            ),
            indent=2,
        )
    )
