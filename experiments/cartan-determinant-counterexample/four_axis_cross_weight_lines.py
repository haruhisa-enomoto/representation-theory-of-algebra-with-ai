"""Cross-weight line quotients and their relative syzygies over GF(2)."""

import json
import sys
from importlib.metadata import version
from pathlib import Path

from sympy import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.four_axis_qpa import (
    conjugate,
    cyclic_module,
    make_cover_function,
    prepare_pullbacks,
    rotate,
    split_multiplicity,
    truncation,
)

G = [0, 1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 13]


def matrix(mods):
    return Matrix([[m.hom_dimension_to(n) for n in mods] for m in mods])


def signs(hom, permutation=None):
    value = int(hom.det(method="domain-ge"))
    if permutation is None:
        return [value]
    representatives = [i for i, j in enumerate(permutation) if i <= j]
    orbit = Matrix(
        [
            [sum(hom[i, k] for k in {j, permutation[j]}) for j in representatives]
            for i in representatives
        ]
    )
    return [value, int(orbit.det(method="domain-ge"))]


def verify_sequence(names, mods, simple, Y, index):
    line = cyclic_module(simple.right_acting_algebra, [index], [])
    names = names + ["U", "gU"]
    mods = mods + [line, conjugate(line)]
    perm = G + [15, 14]
    stages = {}
    cover = make_cover_function(names, mods)
    bigger, first = cover(simple)
    second, prof = cover(bigger)
    split = split_multiplicity(simple, second)
    assert (
        bigger.is_indecomposable
        and bigger.dimension == 13
        and split["multiplicity"] == 4
    )
    stages["add_lines"] = {
        "signs": signs(matrix(mods), perm),
        "k_covers": [first, prof],
        "split_k": split,
    }

    Z = truncation(mods[13], 2)
    names.append("Kplus")
    mods.append(bigger)
    perm.append(16)
    cover = make_cover_function(names, mods)
    X, p = cover(Y)
    middle, q = cover(X)
    branch = next(m for m in middle.decompose() if m.dimension == 12)
    back, r = cover(branch)
    assert back.isomorphic_to(X)
    stages["add_Kplus"] = {
        "signs": signs(matrix(mods), perm),
        "Y_and_cycle_covers": [p, q, r],
        "split_branch": split_multiplicity(branch, middle),
    }
    for label, obj, action, expected in [("Z", Z, perm + [17], 2), ("Y", Y, None, 1)]:
        names.append(label)
        mods.append(obj)
        cover = make_cover_function(names, mods)
        target = simple
        profiles = []
        for _ in range(3):
            target, prof = cover(target)
            profiles.append(prof)
        split = split_multiplicity(simple, target)
        assert split["multiplicity"] == expected
        stages["add_" + label] = {
            "signs": signs(matrix(mods), action),
            "k_covers": profiles,
            "split_k": split,
        }
    assert [entry["signs"] for entry in stages.values()] == [
        [-1, 1],
        [1, -1],
        [1, -1],
        [-1],
    ]
    return stages


def main():
    names, mods, k, Y, _, _ = prepare_pullbacks()
    h = matrix(mods)
    inverse = h.inv()
    rows = {}
    for mask in range(1, 16):
        other = rotate(mask)
        if mask > other or mask in (3, 12):
            continue
        line = cyclic_module(k.right_acting_algebra, [mask], [])
        pair = [line] if mask == other else [line, conjugate(line)]
        added = matrix(mods + pair)
        n = len(mods)
        schur = added[n:, n:] - added[n:, :n] * inverse * added[:n, n:]
        rows[mask] = {
            "conjugate": other,
            "schur": [[int(v) for v in row] for row in schur.tolist()],
            "ordinary": int(added.det(method="domain-ge")),
        }
    assert [m for m, row in rows.items() if row["ordinary"] == -1] == [7, 11]
    print(
        json.dumps(
            {
                "qpa_rust": version("qpa-rust"),
                "field": "GF(2)",
                "orbits": rows,
                "repairs": {m: verify_sequence(names, mods, k, Y, m) for m in (7, 11)},
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
