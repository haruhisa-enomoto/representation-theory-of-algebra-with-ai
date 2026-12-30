"""Generate or check a Boolean decomposition for the D4--D5 wide lattice.

The input Hom certificate is owned by verify_nonreal_wide_polynomial.py.
Generation uses exhaustive joins and Z3; verification calls no solver.
"""

import argparse
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

from lib.finite_boolean_decomposition import check_decomposition
from lib.finite_semibrick_completion import finite_completion_from_hom
from lib.finite_wide_lattice import wide_lattice_from_torsion

SOURCE = Path("data/brick-conjectures/nonreal-wide-polynomial.json")
OUTPUT = Path("data/brick-conjectures/nonreal-wide-polynomial.boolean.json")


def reconstruct():
    source = json.loads(SOURCE.read_text())
    hom = source["hom"]
    assert len(hom) == 31 and all(len(row) == 31 for row in hom)
    assert all(hom[i][i] == 1 for i in range(31))
    torsion = finite_completion_from_hom(hom, range(31), 8)
    classes = torsion["torsion_classes"]
    ids = {mask: i for i, mask in enumerate(classes)}
    covers = [(ids[a], ids[b], label) for a, upper in torsion["covers"].items() for b, label in upper]
    wide = sorted(wide_lattice_from_torsion(hom, classes, covers), key=lambda w: (w["rank"], w["mask"]))
    assert len(wide) == 2884
    assert [sum(w["rank"] == r for w in wide) for r in range(9)] == source["coefficients"]
    return source, wide


def generate(source, wide):
    import z3

    levels = [[i for i, w in enumerate(wide) if w["rank"] == r] for r in range(9)]
    upper = [sum(1 << j for j, v in enumerate(wide) if w["mask"] & v["mask"] == w["mask"]) for w in wide]

    def join(a, b):
        mask = upper[a] & upper[b]
        return (mask & -mask).bit_length() - 1

    def cubes(bottom, dimension):
        rank = wide[bottom]["rank"]
        atoms = [a for a in levels[rank + 1] if upper[bottom] >> a & 1]

        def extend(cube, candidates, depth):
            if depth == dimension:
                yield cube
                return
            for pos, a in enumerate(candidates):
                if len(candidates) - pos < dimension - depth:
                    break
                new = [join(c, a) for c in cube]
                if any(wide[v]["rank"] != wide[c]["rank"] + 1 for c, v in zip(cube, new)):
                    continue
                if len(set(cube + new)) != len(cube) + len(new):
                    continue
                rest = [b for b in candidates[pos + 1:] if wide[join(a, b)]["rank"] == rank + 2]
                yield from extend(cube + new, rest, depth + 1)

        yield from extend([bottom], atoms, 0)

    by_mask = {w["mask"]: i for i, w in enumerate(wide)}
    skeleton = []
    for vertices in range(256):
        mask = sum(1 << i for i, m in enumerate(source["modules"]) if all(not dim or vertices >> v & 1 for v, dim in enumerate(m["dimensions"])))
        skeleton.append(by_mask[mask])
    used = set(skeleton)
    blocks = []
    for rank in range(1, 5):
        for bottom in levels[rank]:
            candidates = [[bottom]] if rank == 4 else cubes(bottom, 8 - 2 * rank)
            blocks.extend(block for block in candidates if not used.intersection(block))
    # Fixing this skeleton is sufficient for a positive certificate. Failure
    # would not disprove a decomposition with a different full Boolean block.
    solver = z3.SolverFor("QF_FD")
    variables = [z3.Bool(f"b{i}") for i in range(len(blocks))]
    incidence = {i: [] for i in range(len(wide)) if i not in used}
    for block, variable in zip(blocks, variables):
        for i in block:
            incidence[i].append(variable)
    for choices in incidence.values():
        if not choices:
            raise RuntimeError("The chosen full Boolean block cannot extend")
        solver.add(z3.PbEq([(v, 1) for v in choices], 1))
    answer = solver.check()
    if answer != z3.sat:
        raise RuntimeError(f"No decomposition returned: {answer}; this is not a general refutation")
    model = solver.model()
    chosen = [skeleton] + [b for b, v in zip(blocks, variables) if z3.is_true(model.eval(v))]
    check_decomposition(wide, chosen, 8)
    OUTPUT.write_text(json.dumps({"date": datetime.now().astimezone().isoformat(), "agent": "/root", "source": str(SOURCE), "wide": wide, "blocks": chosen}, indent=2) + "\n")


def verify(wide):
    certificate = json.loads(OUTPUT.read_text())
    assert certificate["source"] == str(SOURCE)
    assert certificate["wide"] == wide
    check_decomposition(wide, certificate["blocks"], 8)
    distribution = Counter(len(block) for block in certificate["blocks"])
    assert distribution == {256: 1, 64: 23, 16: 65, 4: 28, 1: 4}
    result = {"date": datetime.now().astimezone().isoformat(), "agent": "/root", "source": str(SOURCE), "wide_count": len(wide), "rank": 8, "block_counts_by_size": dict(sorted(distribution.items())), "status": "verified", "solver_used": False}
    OUTPUT.with_name(OUTPUT.stem + ".verification.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    source, wide = reconstruct()
    if args.generate:
        generate(source, wide)
    verify(wide)
