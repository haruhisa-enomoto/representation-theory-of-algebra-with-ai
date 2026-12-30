"""Check the graded ARC mark over the rational radical-graded algebra.

Supply data/auslander-reiten-counterexample/arc-192-presentation.json,
generated with the tracked present_arc_192.py program.
"""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


DEGREES = ((1, 2), (2, 3), (0,), (1,), (0,), (1,))


def build(presentation, highest=None):
    """Use the initial forms of the given relations with or without sheet indices."""
    field = qpa.Field.rational()
    input_arrows = presentation["arrows"]
    sites = presentation["vertices"]

    def vertex_name(vertex, level):
        return f"v{vertex}_{level}" if highest is not None else f"v{vertex}"

    def arrow_name(arrow, level):
        return f"{arrow}_{level}" if highest is not None else arrow

    layers = range(highest + 1) if highest is not None else [0]
    steps = range(highest) if highest is not None else [0]
    squares = range(highest - 1) if highest is not None else [0]
    vertices = [vertex_name(v, i) for i in layers for v in sites]
    arrows = [
        (
            vertex_name(a["source"], i),
            vertex_name(a["target"], i + 1),
            arrow_name(a["name"], i),
        )
        for i in steps
        for a in input_arrows
    ]
    paths = qpa.PathAlgebra(field, qpa.Quiver(vertices, arrows))
    relations = []
    for i in squares:
        for row in presentation["relations"]:
            assert min(len(word) for _, _, word in row) == 2
            relation = paths.zero()
            for num, den, word in row:
                if len(word) != 2:
                    continue
                p = paths.generator(arrow_name(word[0], i)) * paths.generator(
                    arrow_name(word[1], i + 1)
                )
                relation += p.scale_left(field.element(num) / field.element(den))
            relations.append(relation)
    algebra = paths.quotient(relations)

    def mark(shift):
        if highest is None:
            return algebra.module_from_integer_matrices(
                presentation["marked_dimensions"],
                [(a["name"], a["action"]) for a in input_arrows],
            )
        dims = [sum(d + shift == i for d in ds) for i in layers for ds in DEGREES]
        matrices = []
        for i in steps:
            for a in input_arrows:
                src = [j for j, d in enumerate(DEGREES[a["source"]]) if d + shift == i]
                tgt = [
                    j for j, d in enumerate(DEGREES[a["target"]]) if d + shift == i + 1
                ]
                if not src or not tgt:
                    continue
                mat = [[a["action"][j][k] for k in tgt] for j in src]
                if any(any(row) for row in mat):
                    matrices.append((arrow_name(a["name"], i), mat))
        return algebra.module_from_integer_matrices(dims, matrices)

    return algebra, mark


def verify(presentation):
    for a in presentation["arrows"]:
        for j, row in enumerate(a["action"]):
            for k, c in enumerate(row):
                assert not c or DEGREES[a["target"]][k] == DEGREES[a["source"]][j] + 1
    result = dict(
        field="QQ", engine=f"qpa-rust {version('qpa-rust')}", degree_lists=DEGREES
    )
    for highest, key in ((None, "ordinary"), (8, "degrees_0_to_8")):
        algebra, mark = build(presentation, highest)
        if highest is None:
            result["quadratic_algebra_dimension"] = int(algebra.dimension())
            assert result["quadratic_algebra_dimension"] == 192
        syzygies = [mark(0)]
        for _ in range(4):
            syzygies.append(syzygies[-1].first_syzygy())
        out = {}
        if highest == 8:
            d = syzygies[2].dimension_vector
            out["omega_two_graded_dimensions"] = [
                sum(d[i : i + 6]) for i in range(0, len(d), 6)
            ]
            assert out["omega_two_graded_dimensions"] == [0, 0, 10, 31, 42, 29, 8, 0, 0]
        for i, name in ((0, "mark"), (2, "omega_two")):
            target = syzygies[i]
            values = [s.ext1_dimension(target) for s in syzygies[i : i + 3]]
            assert values == ([0, 1, 1] if highest is None else [0, 0, 1])
            out[name] = values
            if highest == 8:
                target = mark(2)
                for _ in range(i):
                    target = target.first_syzygy()
                values = [s.ext1_dimension(target) for s in syzygies[i : i + 3]]
                assert values == [0, 1, 0]
                out[name + "_target_shift_two"] = values
        result[key] = out
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("presentation", type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(json.loads(args.presentation.read_text())), indent=2))
