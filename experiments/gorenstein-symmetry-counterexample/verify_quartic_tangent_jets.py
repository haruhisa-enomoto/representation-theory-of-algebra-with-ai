"""Verify rational proper syzygy splittings at the three jets of a rational quartic.

Run from the repository root with uv run --with python-flint python PATH --output FILE.
The default is the normalization pair N7,N8 and its actual dual N10,N11.
Use --all-residues for the four normalization indices modulo a plane twist.
All algebra and module operations are native qpa-rust.
"""

import argparse
from functools import lru_cache
from importlib.metadata import version
import itertools
import json
from pathlib import Path

from flint import fmpq, fmpq_mat
import qpa


def column_sum(maps):
    if len(maps) == 1:
        return maps[0]
    module = qpa.MatrixModule.direct_sum([f.source for f in maps])
    result = module.zero_map_to(maps[0].range)
    for projection, f in zip(module.direct_sum_projections(), maps, strict=True):
        result += projection.compose(f)
    return result


def dims(module):
    return [int(n) for n in module.dimension_vector]


def radical_table(marks):
    entries = {}
    for i, source in enumerate(marks):
        for j, target in enumerate(marks):
            if i == j:
                algebra = source.endomorphism_algebra()
                entries[i, j] = [
                    source.endomorphism_from_matrix(m)
                    for m in algebra.radical_basis_matrices
                ]
                assert len(entries[i, j]) + 1 == source.hom_dimension_to(source)
            else:
                assert not source.isomorphic_to(target)
                entries[i, j] = list(source.hom_basis_to(target))
    return entries


def approximation(target, marks, radical):
    hom = [m.hom_basis_with_coefficients_to(target) for m in marks]
    maps = []
    data = []
    for i, source in enumerate(marks):
        h = int(hom[i].dimension)
        multiplicity = 0
        radical_rank = 0
        if h:
            factors = list(source.hom_factoring_through_projectives_to(target))
            for j in range(len(marks)):
                factors.extend(
                    a.compose(f) for a in radical[i, j] for f in hom[j].basis
                )
            rows = [[fmpq(str(c)) for c in hom[i].coefficients(f)] for f in factors]
            rows.extend([int(s == j) for s in range(h)] for j in range(h))
            reduced, rank = fmpq_mat(rows).transpose().rref()
            pivots = [
                next(j for j in range(reduced.ncols()) if reduced[r, j])
                for r in range(rank)
            ]
            radical_rank = sum(j < len(factors) for j in pivots)
            chosen = [
                hom[i].basis[j - len(factors)] for j in pivots if j >= len(factors)
            ]
            multiplicity = len(chosen)
            assert multiplicity + radical_rank == h
            maps.extend(chosen)
        data.append([h, radical_rank, multiplicity])
    if maps:
        first = column_sum(maps)
        quotient = first.cokernel_projection()
        residual = quotient.range
        if sum(dims(residual)):
            lift = quotient.lift_from_projective(residual.projective_cover())
            assert lift is not None
            maps.append(lift)
    else:
        residual = target
        maps.append(target.projective_cover())
    projective_counts = dims(residual.top()) if sum(dims(residual)) else [0, 0, 0]
    cover = column_sum(maps)
    assert cover.is_surjective
    kernel = cover.kernel()
    assert dims(cover.source) == [a + b for a, b in zip(dims(target), dims(kernel))]
    return kernel, {
        "target": dims(target),
        "hom_radical_multiplicity": data,
        "projective_multiplicities": projective_counts,
        "source": dims(cover.source),
        "kernel": dims(kernel),
    }


def quotient(periodic):
    field = qpa.Field.rational()
    ss = range(3 if periodic else 1)
    vs = [f"{t}.{i}" for t in ss for i in range(3)]

    def h(t, i, j):
        return f"h{t}.{i}.{j}"

    def v(t, i):
        return f"v{t}.{i}"

    arr = [
        (f"{t}.{i}", f"{t}.{i + 1}", h(t, i, j))
        for t in ss
        for i in range(2)
        for j in range(3)
    ]
    if periodic:
        arr.extend(
            (f"{t}.{i}", f"{(t + 1) % 3}.{i}", v(t, i)) for t in ss for i in range(3)
        )
    Q = qpa.Quiver(vs, arr)
    P = qpa.PathAlgebra(field, Q)

    def p(*arrows):
        return P.element(Q.path(list(arrows)))

    rel = []
    for t in ss:
        for i, j in itertools.combinations(range(3), 2):
            rel.append(p(h(t, 0, i), h(t, 1, j)) - p(h(t, 0, j), h(t, 1, i)))
        if periodic:
            for i in range(3):
                rel.append(p(v(t, i), v((t + 1) % 3, i)))
            for i, j in itertools.product(range(2), range(3)):
                rel.append(
                    p(h(t, i, j), v(t, i + 1)) - p(v(t, i), h((t + 1) % 3, i, j))
                )
    R = P.quotient(rel)
    assert int(R.dimension()) == (90 if periodic else 15)
    return R


B = quotient(False)
R = quotient(True)


def bmodule(tag):
    mats = []
    if isinstance(tag, int):
        a = tag
        sizes = [a - 7, a - 3, a + 1]
        # X=s( s²t−st²), Y=t(s²t−st²), Z=s⁴+t⁴.
        polys = [[0, 1, -1, 0, 0], [0, 0, 1, -1, 0], [1, 0, 0, 0, 1]]
        for i in range(2):
            for j, co in enumerate(polys):
                if sizes[i]:
                    mats.append(
                        (
                            f"h0.{i}.{j}",
                            [
                                [
                                    co[c - r] if 0 <= c - r <= 4 else 0
                                    for c in range(sizes[i + 1])
                                ]
                                for r in range(sizes[i])
                            ],
                        )
                    )
    else:
        if tag == "S":
            sizes = [1, 1, 1]
            m = [[[0]], [[0]], [[1]]]
        else:
            a, b = {"J0": (1, 0), "J1": (0, 1), "J2": (1, 1)}[tag]
            sizes = [2, 2, 2]
            m = [[[0, a], [0, 0]], [[0, b], [0, 0]], [[1, 0], [0, 1]]]
        mats = [(f"h0.{i}.{j}", y) for i in range(2) for j, y in enumerate(m)]
    return B.module_from_integer_matrices(sizes, mats)


@lru_cache(None)
def fold(tag, shift):
    M = bmodule(tag)
    c0 = M.projective_cover()
    k1 = c0.kernel_inclusion()
    c1 = k1.source.projective_cover()
    k2 = c1.kernel_inclusion()
    assert k2.source.is_projective
    # [2] slot P1, [1] slot P2, [0] slot P0.
    mods = [c0.source, k2.source, c1.source]
    ds = [None, k2, c1.compose(k1)]
    maps = []
    vs = []
    for t in range(3):
        i = (t + shift) % 3
        m = mods[i]
        vs.extend(dims(m))
        for a, f in zip(B.quiver.arrows, m.arrow_matrices):
            if dims(m)[int(a[0].split(".")[1])] and dims(m)[int(a[1].split(".")[1])]:
                maps.append((a[2].replace("h0.", f"h{t}."), f))
        if ds[i] is not None:
            for j, f in enumerate(ds[i].vertex_matrices):
                if dims(ds[i].source)[j] and dims(ds[i].range)[j]:
                    maps.append((f"v{t}.{j}", f))
    return R.module_from_matrices(vs, maps)


def splitting(small, large):
    inc = small.hom_basis_to(large)
    ret = large.hom_basis_to(small)
    v = next(i for i, n in enumerate(dims(small)) if n)
    A = fmpq_mat(
        [[fmpq(str(c)) for row in f.vertex_matrices[v] for c in row] for f in inc]
    )
    B = fmpq_mat(
        [[fmpq(str(c)) for row in zip(*g.vertex_matrices[v]) for c in row] for g in ret]
    )
    trace = A * B.transpose()
    multiplicity = trace.rank()
    assert multiplicity > 0
    i, j = next(
        (i, j)
        for i in range(trace.nrows())
        for j in range(trace.ncols())
        if trace[i, j]
    )
    composite = inc[i].compose(ret[j])
    assert composite.is_injective and composite.is_surjective
    return {
        "smaller": dims(small),
        "larger": dims(large),
        "hom_dimensions": [len(inc), len(ret)],
        "vertex_for_trace": v,
        "basis_pair": [i, j],
        "trace": str(trace[i, j]),
        "composition_is_isomorphism": True,
        "multiplicity": multiplicity,
    }


def run(a, side):
    jet_shift = -1 if side == "dual" else 0
    jet_names = ["J0", "J1", "J2"]
    marks = [fold(a, 0), fold(a + 1, 0)] + [fold(j, jet_shift) for j in jet_names]
    radical = radical_table(marks)
    trigger = fold("S", 1 if side == "dual" else -1)
    table = {}
    for j in jet_names:
        x = fold(j, jet_shift + 1)
        steps = []
        for depth in range(2):
            x, step = approximation(x, marks, radical)
            steps.append(step)
        table[j] = {
            "proper_kernels": steps,
            "split_at_second_kernel": splitting(trigger, x),
        }
        print(
            side, a, j, table[j]["split_at_second_kernel"]["multiplicity"], flush=True
        )
    return {
        "lower_normalization_index": a,
        "jet_shift": jet_shift,
        "marked_modules": list(map(dims, marks)),
        "jets": table,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify", type=Path)
    parser.add_argument("--all-residues", action="store_true")
    args = parser.parse_args()
    runs = []
    cases = (
        [(a, side) for a in range(7, 11) for side in ("preferred", "dual")]
        if args.all_residues
        else [(7, "preferred"), (10, "dual")]
    )
    for a, side in cases:
        result = run(a, side)
        result["side"] = side
        runs.append(result)
    record = {
        "field": "Q",
        "qpa_rust": version("qpa-rust"),
        "python_flint": version("python-flint"),
        "curve": "[s h,t h,s^4+t^4], h=s t (s-t)",
        "beilinson_dimension": 15,
        "periodic_algebra_dimension": 90,
        "all_residues": args.all_residues,
        "runs": runs,
    }
    record = json.loads(json.dumps(record))
    if args.verify:
        if record != json.loads(args.verify.read_text()):
            raise SystemExit(
                "Quartic tangent jet certificate differs from the calculation."
            )
        print("Quartic tangent jet certificate verified.")
    else:
        args.output.write_text(json.dumps(record, indent=2) + "\n")


if __name__ == "__main__":
    main()
