"""QPA right-module Cartan sectors, trace quotients, and relative syzygies over GF(2)."""

from importlib.metadata import version
from pathlib import Path
from math import gcd
import json
import sys

import qpa
from sympy import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import (
    BinarySpan,
    bit_vector,
    conjugate,
    cyclic_module,
    get_modules,
    make_cover_function,
    prepare_pullbacks,
    split_multiplicity,
)


def analyze(names, mods):
    n = len(mods)
    maps = [[x.hom_basis_to(y) for y in mods] for x in mods]
    h = Matrix([[len(bs) for bs in row] for row in maps])
    assert all(
        h[i, j] == mods[i].hom_dimension_to(mods[j]) for i in range(n) for j in range(n)
    )
    g = [0, 1, 2] + [i + 1 if i % 2 else i - 1 for i in range(3, n)]
    assert all(h[i, j] == h[g[i], g[j]] for i in range(n) for j in range(n))
    reps = [i for i in range(n) if i <= g[i]]
    moving = [i for i in reps if i < g[i]]
    fixed = Matrix([[sum(h[i, p] for p in {j, g[j]}) for j in reps] for i in reps])
    anti = Matrix([[h[i, j] - h[i, g[j]] for j in moving] for i in moving])
    assert (h.det(), fixed.det(), anti.det()) == (1, -1, -1)
    offsets = [0]
    for m in mods:
        offsets.append(offsets[-1] + m.dimension**2)
    comm = BinarySpan()
    factorizations = [BinarySpan() for _ in mods]
    # Distinct module factors give [u,v] supported on its two endpoints.
    # On each diagonal corner all maps commute because each module is cyclic
    # over the same commutative algebra.
    for i in range(n):
        for j in range(i):
            for u in maps[i][j]:
                for v in maps[j][i]:
                    a = bit_vector(u.compose(v))
                    b = bit_vector(v.compose(u))
                    factorizations[i].add(a)
                    factorizations[j].add(b)
                    comm.add((a << offsets[i]) ^ (b << offsets[j]))
    diag = sum(h[i, i] for i in range(n))
    exact_zeroth = int(diag) - len(comm)
    radical_survivors = []
    loops = []
    for i in range(n):
        radmaps = [u for u in maps[i][i] if u.top().is_zero]
        # Pick a radical basis even if QPA's basis contains multiple units.
        unit = next(u for u in maps[i][i] if not u.top().is_zero)
        radmaps.extend(
            u.add(unit) for u in maps[i][i] if not u.top().is_zero and u != unit
        )
        rb = BinarySpan()
        for u in radmaps:
            rb.add(bit_vector(u))
        assert len(rb) == h[i, i] - 1
        for u in radmaps:
            for v in radmaps:
                factorizations[i].add(bit_vector(u.compose(v)))
        loops.append(int(h[i, i]) - 1 - len(factorizations[i]))
        for u in radmaps:
            a = bit_vector(u)
            if comm.reduce(a << offsets[i]):
                radical_survivors.append((names[i], str(u.underlying_linear_matrix())))
                break
    assert len(radical_survivors) > 0 or exact_zeroth == n
    data = dict(
        names=names,
        dimensions=[m.dimension for m in mods],
        layers=[[a[0] for a in m.radical_series()] for m in mods],
        hom_source_rows=h.tolist(),
        exchange=g,
        invariant=fixed.tolist(),
        anti_invariant=anti.tolist(),
        determinants=list(map(int, (h.det(), fixed.det(), anti.det()))),
        diagonal_dimension=int(diag),
        commutator_rank=len(comm),
        HH0=exact_zeroth,
        irreducible_loops=loops,
        vertices_with_nonzero_radical_trace=[k for k, _ in radical_survivors],
    )
    assert exact_zeroth == n and not any(loops)
    return data


def relative_resolution(names, mods):
    cover = make_cover_function(names, mods)
    simple = mods[2].top()
    K, first = cover(simple)
    second_kernel, second = cover(K)
    simple_in_second = split_multiplicity(simple, second_kernel)
    returns = {}
    third = 0
    for mask in [2, 8]:
        line = cyclic_module(mods[0].right_acting_algebra, [mask], [])
        in_second = split_multiplicity(line, second_kernel)
        next_kernel, step = cover(line)
        simple_return = split_multiplicity(simple, next_kernel)
        returns[f"delta_{mask.bit_length()}"] = {
            "in_second_kernel": in_second,
            "cover_of_line": step,
            "simple_in_kernel": simple_return,
        }
        third += in_second["multiplicity"] * simple_return["multiplicity"]
    assert third > 0
    return {
        "first": first,
        "second": second,
        "simple_in_second_kernel": simple_in_second,
        "line_returns": returns,
        "third_syzygy_simple_functor_lower_bound": third,
    }


def add_first_kernel(names, mods, unit_case):
    simple = mods[2].top()
    cover = make_cover_function(names, mods)
    K, _ = cover(simple)
    assert [a.dimension for a in K.decompose()] == [9]
    newmods = mods + [K]
    newnames = names + ["K"]
    h = Matrix([[a.hom_dimension_to(b) for b in newmods] for a in newmods])
    g = [0, 1, 2] + [i + 1 if i % 2 else i - 1 for i in range(3, 13)] + [13]
    assert all(h[i, j] == h[g[i], g[j]] for i in range(14) for j in range(14))
    reps = [i for i, j in enumerate(g) if i <= j]
    moving = [i for i, j in enumerate(g) if i < j]
    fixed = Matrix([[sum(h[i, p] for p in {j, g[j]}) for j in reps] for i in reps])
    anti = Matrix([[h[i, j] - h[i, g[j]] for j in moving] for i in moving])
    dets = list(map(int, (h.det(), fixed.det(), anti.det())))
    assert dets == ([1, -1, -1] if unit_case else [5, -5, -1])
    result = {
        "summands": newnames,
        "exchange": g,
        "hom_source_rows": h.tolist(),
        "invariant": fixed.tolist(),
        "anti_invariant": anti.tolist(),
        "determinants": dets,
        "K_end_dimension": K.hom_dimension_to(K),
        "K_indecomposable": True,
    }
    if not unit_case:
        return result

    cover = make_cover_function(newnames, newmods)
    Y0, radcover = cover(mods[7], radical_index=7)
    # Split off a copy of the old simple by a functional with a section.
    maps_out = Y0.hom_basis_to(simple)
    retract = next(
        g
        for g in maps_out
        if any(f.compose(g).is_injective for f in simple.hom_basis_to(Y0))
    )
    Y = retract.kernel()
    line = cyclic_module(mods[0].right_acting_algebra, [1], [])
    X, define_X = cover(line)
    for module, size in [(X, 11), (Y, 8)]:
        assert [u.dimension for u in module.decompose()] == [size]
    omega_Y, Y_cover = cover(Y)
    omega_X, X_cover = cover(X)
    assert omega_Y.isomorphic_to(X)
    witness = split_multiplicity(Y, omega_X)
    assert witness["multiplicity"] == 1
    result["infinite_simple"] = {
        "label": "B",
        "radical_cover": radcover,
        "Y0_decomposition_dimensions": [1, Y.dimension],
        "Y0_retraction_basis_index": maps_out.index(retract),
        "define_X_from_delta_1": define_X,
        "cover_Y": Y_cover,
        "kernel_is_X": True,
        "cover_X": X_cover,
        "Y_in_kernel": witness,
    }
    mirror_kernel, _ = cover(mods[8], radical_index=8)
    mirror_ret = next(
        g
        for g in mirror_kernel.hom_basis_to(simple)
        if any(f.compose(g).is_injective for f in simple.hom_basis_to(mirror_kernel))
    )
    gY = mirror_ret.kernel()
    assert gY.dimension == 8 and not Y.isomorphic_to(gY)
    finalmods = newmods + [Y, gY]
    finalnames = newnames + ["Y", "gY"]
    finalg = g + [15, 14]
    finalh = Matrix([[a.hom_dimension_to(b) for b in finalmods] for a in finalmods])
    assert all(
        finalh[i, j] == finalh[finalg[i], finalg[j]]
        for i in range(16)
        for j in range(16)
    )
    reps = [i for i, j in enumerate(finalg) if i <= j]
    moving = [i for i, j in enumerate(finalg) if i < j]
    finv = Matrix(
        [[sum(finalh[i, p] for p in {j, finalg[j]}) for j in reps] for i in reps]
    )
    fanti = Matrix(
        [[finalh[i, j] - finalh[i, finalg[j]] for j in moving] for i in moving]
    )
    assert (finalh.det(), finv.det(), fanti.det()) == (1, 1, 1)
    finalcovers = make_cover_function(finalnames, finalmods)
    simple_kernel, simple_cover = finalcovers(simple)
    assert simple_kernel.isomorphic_to(K)
    repaired = []
    for idx, branch in [(7, Y), (8, gY)]:
        final_kernel, b_cover = finalcovers(mods[idx], radical_index=idx)
        assert final_kernel.isomorphic_to(qpa.MatrixModule.direct_sum([simple, branch]))
        repaired.append(
            {
                "simple_label": names[idx],
                "radical_cover": b_cover,
                "projective_dimension": 3,
            }
        )
    asymmetric_mods = finalmods[:-1]
    asymmetric_names = finalnames[:-1]
    asymmetric_h = finalh[:-1, :-1]
    assert asymmetric_h.det() == -1
    single_cover = make_cover_function(asymmetric_names, asymmetric_mods)
    k_ker, k_cov = single_cover(simple)
    assert k_ker.isomorphic_to(K)
    asym_branches = {}
    for idx, branch in [(7, Y), (8, gY)]:
        simple_ker, prof = single_cover(mods[idx], radical_index=idx)
        assert simple_ker.isomorphic_to(qpa.MatrixModule.direct_sum([simple, branch]))
        asym_branches[names[idx]] = prof
    delta_3 = cyclic_module(mods[0].right_acting_algebra, [4], [])
    gX, gX_def = single_cover(delta_3)
    mirror_omega_y, gY_cov = single_cover(gY)
    mirror_omega_x, gX_cov = single_cover(gX)
    assert mirror_omega_y.isomorphic_to(gX)
    mirror_witness = split_multiplicity(gY, mirror_omega_x)
    assert mirror_witness["multiplicity"] == 1
    result["single_repair"] = {
        "summands": asymmetric_names,
        "hom_source_rows": asymmetric_h.tolist(),
        "ordinary_determinant": -1,
        "simple_cover": k_cov,
        "simple_kernel_is_K": True,
        "radical_covers": asym_branches,
        "B_projective_dimension": 3,
        "gB_infinite": True,
        "define_gX_from_delta_3": gX_def,
        "cover_gY": gY_cov,
        "cover_gX": gX_cov,
        "gY_kernel_is_gX": True,
        "gY_in_second_kernel": mirror_witness,
    }
    result["last_repair"] = {
        "summands": finalnames,
        "exchange": finalg,
        "hom_source_rows": finalh.tolist(),
        "invariant": finv.tolist(),
        "anti_invariant": fanti.tolist(),
        "determinants": [1, 1, 1],
        "Y_dimension": Y.dimension,
        "distinct_orbit_partners": True,
        "simple_cover": simple_cover,
        "simple_cover_kernel_is_K": True,
        "repaired_simples": repaired,
    }
    return result


def append_basic(base, names, summands):
    modules, labels = base.copy(), names.copy()
    decomposition = []
    for s in summands:
        index = next(
            (
                i
                for i, m in enumerate(modules)
                if m.dimension == s.dimension and m.isomorphic_to(s)
            ),
            None,
        )
        if index is None:
            index = len(modules)
            labels.append(f"W{index - len(base) + 1}")
            modules.append(s)
        decomposition.append(labels[index])
    return modules, labels, decomposition


def pullback_determinants(modules):
    n = len(modules)
    perm = [0, 1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 13]
    for m in modules[14:]:
        gm = conjugate(m)
        matches = [
            j
            for j in range(14, n)
            if modules[j].dimension == gm.dimension and gm.isomorphic_to(modules[j])
        ]
        assert len(matches) == 1
        perm.append(matches[0])
    assert all(perm[perm[i]] == i for i in range(n))
    h = Matrix([[a.hom_dimension_to(b) for b in modules] for a in modules])
    assert all(h[perm[i], perm[j]] == h[i, j] for i in range(n) for j in range(n))
    reps = [i for i in range(n) if i <= perm[i]]
    moved = [i for i in reps if i < perm[i]]
    fixed = Matrix([[sum(h[i, j] for j in {j, perm[j]}) for j in reps] for i in reps])
    anti = Matrix([[h[i, j] - h[i, perm[j]] for j in moved] for i in moved])
    dets = [int(a.det(method="domain-ge")) for a in (h, fixed, anti)]
    assert dets[0] == dets[1] * dets[2]
    return dets, perm


def verify_pullbacks():
    names, base, simple, Y, gY, X = prepare_pullbacks()
    maps = Y.hom_basis_to(simple)
    assert len(maps) == 3
    S = qpa.MatrixModule.direct_sum([Y, gY])
    u, v = S.direct_sum_projections()
    cases = []
    expected = [
        (-1, -1, 1),
        (0, 2, 0),
        (1, 1, 1),
        (-1, 1, -1),
        (0, 0, 0),
        (1, -1, -1),
        (-1, -1, 1),
    ]
    for mask in range(1, 8):
        terms = [f for i, f in enumerate(maps) if mask & (1 << i)]
        f = terms[0]
        for term in terms[1:]:
            f = f.add(term)
        gf = gY.homomorphism_to(simple, f.vertex_matrices)
        total = u.compose(f).add(v.compose(gf))
        W = total.kernel()
        assert (
            total.is_surjective and W.dimension == 15 and conjugate(W).isomorphic_to(W)
        )
        ss = W.decompose()
        assert sum(t.dimension for t in ss) == 15
        modules, labels, summands = append_basic(base, names, ss)
        assert all(
            gcd(m.hom_dimension_to(m), *(v[0] for v in m.radical_series())) == 1
            for m in modules
        )
        dets, perm = pullback_determinants(modules)
        rep = dict(
            mask=mask,
            dimensions=[s.dimension for s in ss],
            basic=summands,
            new=[
                dict(
                    dim=m.dimension,
                    layers=m.radical_series(),
                    end=m.hom_dimension_to(m),
                )
                for m in modules[14:]
            ],
            determinants=dets,
            new_permutation=perm[14:],
        )
        cover = make_cover_function(labels, modules)
        rep["old_pair_tests"] = test_returns(modules, labels, Y, gY, X, cover)
        rep["targeted_path"] = verify_path(mask, labels, modules, Y, cover)
        rep["named_simple_pd"] = 6 if mask == 3 else "infinite"
        assert tuple(dets) == expected[mask - 1]
        cases.append(rep)
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "engine": version("qpa-rust"),
                "top_map_basis": [
                    [int(not row[0].is_zero) for row in f.vertex_matrices[0]]
                    for f in maps
                ],
                "pullbacks": cases,
            },
            indent=2,
        )
    )


def test_returns(modules, labels, Y, gY, X, cover):
    simple = modules[2].top()
    out = {}
    for i, branch, middle in [(7, Y, X), (8, gY, conjugate(X))]:
        kernel, kprof = cover(modules[i], radical_index=i)
        syz1, p1 = cover(branch)
        syz2, p2 = cover(middle)
        assert kernel.isomorphic_to(qpa.MatrixModule.direct_sum([simple, branch]))
        out[labels[i]] = dict(
            radical_kernel=kernel.dimension,
            branch_in_radical=split_multiplicity(branch, kernel)["multiplicity"],
            middle_in_omega_branch=split_multiplicity(middle, syz1)["multiplicity"],
            branch_in_omega_middle=split_multiplicity(branch, syz2)["multiplicity"],
            covers=[
                kprof["cover_summands"],
                p1["cover_summands"],
                p2["cover_summands"],
            ],
        )
        assert [
            out[labels[i]][k]
            for k in (
                "branch_in_radical",
                "middle_in_omega_branch",
                "branch_in_omega_middle",
            )
        ] == [1, 0, 1]
    return out


PULLBACK_SYZYGY_PATHS = {
    1: [(2, 3, 2), "delta2", (2, 7, 3), "Y"],
    2: [(2, 3, 1), (1, 4, 1), "Y"],
    3: [(1, 2, 1), (4, 5, 2), "k", "K"],
    4: [(4, 8, 3), "Y"],
    5: [(1, 2, 1), "delta2", (2, 7, 3), "Y"],
    6: [(2, 5, 2), "Y"],
    7: [(2, 3, 2), "delta2", (2, 7, 3), "Y"],
}


def verify_path(mask, labels, modules, Y, cover=None):
    """Follow only the certified sequence of indecomposable direct summands."""
    if cover is None:
        cover = make_cover_function(labels, modules)
    step_modules = {
        "delta2": cyclic_module(modules[0].right_acting_algebra, [2], []),
        "Y": Y,
        "k": modules[2].top(),
        "K": modules[labels.index("K")],
    }
    current = Y
    result = []
    for step in PULLBACK_SYZYGY_PATHS[mask]:
        kernel, profile = cover(current)
        if isinstance(step, str):
            target = step_modules[step]
        else:
            matches = [
                m
                for m in kernel.decompose()
                if tuple(v[0] for v in m.radical_series()) == step
            ]
            if mask == 2 and step == (1, 4, 1):
                # The two six-dimensional branches have identical layers;
                # select the one whose next kernel splits onto this Y.
                matches = [
                    m
                    for m in matches
                    if split_multiplicity(Y, cover(m)[0])["multiplicity"]
                ]
            assert matches and all(m.isomorphic_to(matches[0]) for m in matches), (
                mask,
                step,
                len(matches),
            )
            target = matches[0]
        hit = split_multiplicity(target, kernel)
        assert hit["multiplicity"] >= 1
        if mask == 3:
            assert kernel.isomorphic_to(target)
            if step != "K":
                assert not any(
                    m.dimension == target.dimension and m.isomorphic_to(target)
                    for m in modules
                )
        profile.update(
            {
                "next": step,
                "next_dimension": target.dimension,
                "split_pairing": hit,
                "whole_kernel": kernel.dimension == target.dimension,
            }
        )
        result.append(profile)
        current = target
    if mask == 3:
        assert current.isomorphic_to(step_modules["K"])
    else:
        assert current.isomorphic_to(Y)
    return result


def verify_generators():
    results = {}
    base_names, base_mods = get_modules()
    mixed_names, mixed_mods = get_modules(mixed=True)
    for label, names, modules, expected in [
        ("eleven", base_names[:11], base_mods[:11], (4, 4)),
        ("thirteen_coordinate_squares", base_names, base_mods, (0, 2)),
        ("thirteen_mixed_square", mixed_names, mixed_mods, (4, 2)),
    ]:
        profile = analyze(names, modules)
        resolution = relative_resolution(names, modules)
        assert (
            resolution["simple_in_second_kernel"]["multiplicity"],
            resolution["third_syzygy_simple_functor_lower_bound"],
        ) == expected
        profile["relative_resolution"] = resolution
        results[label] = profile
    results["fourteen_coordinate_squares_K"] = add_first_kernel(
        base_names, base_mods, True
    )
    results["fourteen_mixed_square_K"] = add_first_kernel(
        mixed_names, mixed_mods, False
    )
    results["fifteen_coordinate_squares_K_Y"] = results[
        "fourteen_coordinate_squares_K"
    ].pop("single_repair")
    results["sixteen_coordinate_squares_K_Y_gY"] = results[
        "fourteen_coordinate_squares_K"
    ].pop("last_repair")
    print(
        json.dumps(
            {
                "field": "GF(2)",
                "engine": "qpa-rust " + version("qpa-rust"),
                "module_convention": "QPA right modules in row convention. Source rows of ordinary Hom.",
                "fold": "Integer orbit sums and differences. GF(2) only for the modules and Hom ranks.",
                "models": results,
            },
            indent=2,
            default=int,
        )
    )


if __name__ == "__main__":
    if sys.argv[1:] == ["--pullbacks"]:
        verify_pullbacks()
    else:
        verify_generators()
