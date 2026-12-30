"""Verify periodic syzygy summands on the surviving vertex corners over GF(2)."""

import json
import sys
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import BinarySpan, bit_vector, prepare_pullbacks

packet = json.loads(
    Path(__file__).with_name("halfturn_corner_cycles_input.json").read_text()
)
expected_names, models, _, Y, gY, _ = prepare_pullbacks()
expected_names += ["Y", "gY"]
models += [Y, gY]
ambient = models[0].right_acting_algebra


def get_module(actions):
    n = len(actions[0])
    assert len(actions) == 4 and all(len(mat) == n for mat in actions)
    assert all(0 <= row < 1 << n for mat in actions for row in mat)
    return ambient.module_from_integer_matrices(
        [n],
        [
            (f"x{i + 1}", [[row >> j & 1 for j in range(n)] for row in mat])
            for i, mat in enumerate(actions)
        ],
    )


targets = {label: get_module(actions) for label, actions in packet["modules"].items()}
names = packet["host_names"]
modules = [targets[label] for label in names]
assert names == [
    "T2",
    "T3",
    "T4",
    "L",
    "gL",
    "A",
    "gA",
    "B",
    "gB",
    "C",
    "gC",
    "D",
    "gD",
    "K",
    "Y",
    "gY",
]

assert names == expected_names
assert all(x.isomorphic_to(y) for x, y in zip(modules, models, strict=True))
assert all(x.is_indecomposable for x in targets.values())

rad = {}
for i, M in enumerate(modules):
    for j, N in enumerate(modules):
        fs = M.hom_basis_to(N)
        if i == j:
            unit = next(f for f in fs if f.is_injective)
            fs = [f if not f.is_injective else f.add(unit) for f in fs]
        rad[i, j] = fs


def verify_edge(e):
    U = targets[e["target"]]
    V = targets[e["summand"]]
    # The chosen maps are specified by indices in the QPA's GF(2) Hom bases.
    cols = [(i, modules[i].hom_basis_to(U)[p]) for i, p in e["map"]]
    Q = qpa.MatrixModule.direct_sum([modules[i] for i, f in cols])
    components = [
        p.compose(f) for p, (i, f) in zip(Q.direct_sum_projections(), cols, strict=True)
    ]
    approximation = components[0]
    for f in components[1:]:
        approximation = approximation.add(f)
    W = approximation.kernel()
    assert [a[0] for a in W.radical_series()] == e["kernel_layers"]
    lower = sum(1 << i for i in {i for i, _ in cols})
    upper = 0
    for i, M in enumerate(modules):
        if M.hom_dimension_to(Q) - M.hom_dimension_to(W) == M.hom_dimension_to(U):
            upper |= 1 << i
    assert (lower, upper) == (e["lo"], e["hi"]) and (lower & upper) == lower
    # Right minimality is intrinsic to this map. For each constituent in its domain,
    # compare its identity-copy images modulo products through radical domain maps.
    for i, copies in Counter(i for i, _ in cols).items():
        span = BinarySpan()
        for j, f in cols:
            for u in rad[i, j]:
                span.add(bit_vector(u.compose(f)))
        before = len(span)
        for j, f in cols:
            if i == j:
                span.add(bit_vector(f))
        assert len(span) - before == copies
    a, b = e["split_indices"]
    inc = V.hom_basis_to(W)[a]
    ret = W.hom_basis_to(V)[b]
    assert inc.compose(ret).is_injective
    return lower, upper


def main():
    screens = json.loads(Path(sys.argv[1]).read_text())
    candidates = [row["mask"] for row in screens["survivors"]]
    assert candidates == packet["candidates"] and names == screens["labels"]
    assert len(candidates) == len(set(candidates)) == 156
    ranges = [verify_edge(e) for e in packet["edges"]]
    intervals = []
    for cycle in packet["cycles"]:
        edges = cycle["edges"]
        lower = 0
        upper = (1 << 16) - 1
        for a, b in zip(edges, edges[1:] + edges[:1], strict=True):
            assert packet["edges"][a]["summand"] == packet["edges"][b]["target"]
            lower |= ranges[a][0]
            upper &= ranges[a][1]
        assert lower & cycle["seed"] == lower and upper & cycle["seed"] == cycle["seed"]
        intervals.append((lower, upper))

    def hit(mask):
        return any((a & mask) == a and (b & mask) == mask for a, b in intervals)

    covered = [m for m in candidates if hit(m)]
    assert covered == candidates
    print(
        json.dumps(
            {
                "qpa_rust": version("qpa-rust"),
                "field": "GF(2)",
                "matrix_convention": "QPA right module actions",
                "certified_edges": len(packet["edges"]),
                "cycles": len(intervals),
                "cycle_lengths": dict(
                    sorted(Counter(len(c["edges"]) for c in packet["cycles"]).items())
                ),
                "total_nonempty_masks_certified": sum(
                    hit(m) for m in range(1, 1 << 16)
                ),
                "assigned_singular": len(covered),
                "T3_absent": sum(not (m & 2) for m in covered),
                "T3_present": sum(bool(m & 2) for m in covered),
                "assigned_unresolved": list(set(candidates) - set(covered)),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
