"""Check the three-vertex obstruction to simultaneous zero-node compatibility.

All module computations use QPA. The negative conclusion uses a missing
comparability, not a solver's UNSAT answer. Completeness over every field
is proved by the two separated A3 components in the accompanying note.
"""

import argparse
import itertools
import json
from datetime import datetime
from pathlib import Path

import qpa
from importlib.metadata import version

from lib.finite_boolean_decomposition import check_decomposition
from lib.finite_semibrick_completion import finite_completion_from_hom
from lib.finite_wide_lattice import wide_lattice_from_torsion

OUTPUT = Path("data/brick-conjectures/simultaneous-zero-node-obstruction.json")
QPA_VERSION = version("qpa-rust")
EDGES = [(0, 1), (1, 0), (0, 2), (2, 0)]
SPECS = [
    ([1, 0, 0], []), ([0, 1, 0], []), ([0, 0, 1], []),
    ([1, 1, 0], [0]), ([1, 1, 0], [1]),
    ([1, 0, 1], [2]), ([1, 0, 1], [3]),
    ([1, 1, 1], [0, 2]), ([1, 1, 1], [1, 3]),
]


def reconstruct(field):
    a = qpa.QuotientAlgebra.truncated(field, qpa.Quiver(
        ["0", "1", "2"], [(str(i), str(j), f"a{i}{j}") for i, j in EDGES]), 2)
    assert a.dimension() == "7"
    modules = [a.module_from_integer_matrices(d, [(f"a{EDGES[i][0]}{EDGES[i][1]}", [[1]]) for i in arrows]) for d, arrows in SPECS]
    hom = [[len(x.hom_basis_to(y)) for y in modules] for x in modules]
    assert all(hom[i][i] == 1 for i in range(9))
    torsion = finite_completion_from_hom(hom, range(9), 3)
    classes = torsion["torsion_classes"]
    ids = {m: i for i, m in enumerate(classes)}
    covers = [(ids[x], ids[y], b) for x, upper in torsion["covers"].items() for y, b in upper]
    wide = sorted(wide_lattice_from_torsion(hom, classes, covers), key=lambda w: (w["rank"], w["mask"]))
    assert [sum(w["rank"] == r for w in wide) for r in range(4)] == [1, 9, 9, 1]
    return hom, wide


def signatures(wide):
    sig = [[] for _ in wide]
    for leaf, incoming, outgoing in [(1, 0, 1), (2, 2, 3)]:
        b = {i for i, (_, edges) in enumerate(SPECS) if incoming not in edges}
        c = {i for i, (_, edges) in enumerate(SPECS) if outgoing not in edges}
        for i, w in enumerate(wide):
            s = set(w["simples"])
            assert s <= b or s <= c
            sig[i].append(0 if s <= b & c else 1 if s <= b else 2)
    return sig


def find_decomposition(wide, sig, coordinate=None):
    """Tiny exact combinatorial search for positive rank-three certificates."""
    le = lambda i, j: wide[i]["mask"] & wide[j]["mask"] == wide[i]["mask"]
    by_mask = {w["mask"]: i for i, w in enumerate(wide)}

    def join(nodes):
        union = 0
        for i in nodes:
            union |= wide[i]["mask"]
        mask = wide[-1]["mask"]
        for w in wide:
            if w["mask"] & union == union:
                mask &= w["mask"]
        return by_mask[mask]

    def same(block):
        return coordinate is None or len({sig[i][coordinate] for i in block}) == 1

    atoms = [i for i, w in enumerate(wide) if w["rank"] == 1]
    for generators in itertools.combinations(atoms, 3):
        full = [join([generators[b] for b in range(3) if s >> b & 1]) for s in range(8)]
        if len(set(full)) != 8 or any(wide[i]["rank"] != s.bit_count() for s, i in enumerate(full)) or not same(full):
            continue
        left = [i for i in atoms if i not in full]
        right = {i for i, w in enumerate(wide) if w["rank"] == 2 and i not in full}

        def match(remaining, available):
            if not remaining:
                return []
            i = remaining[0]
            for j in sorted(available):
                if le(i, j) and same([i, j]):
                    rest = match(remaining[1:], available - {j})
                    if rest is not None:
                        return [[i, j]] + rest
            return None

        pairs = match(left, right)
        if pairs is not None:
            return [full] + pairs
    raise AssertionError("No positive decomposition found")


def verify_obstruction(wide, sig):
    x = next(i for i, w in enumerate(wide) if w["simples"] == [7])
    w = next(i for i, w in enumerate(wide) if set(w["simples"]) == {3, 5})
    assert sig[x] == sig[w] == [2, 2]
    assert [i for i, v in enumerate(wide) if v["rank"] == 1 and sig[i] == [2, 2]] == [x]
    assert [i for i, v in enumerate(wide) if v["rank"] == 2 and sig[i] == [2, 2]] == [w]
    assert wide[x]["mask"] & wide[w]["mask"] != wide[x]["mask"]
    assert sig[0] == [0, 0] and wide[0]["rank"] == 0
    return {"atom": x, "rank_two": w, "signature": [2, 2], "comparable": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    hom, wide = reconstruct(qpa.Field.rational())
    sig = signatures(wide)
    witness = verify_obstruction(wide, sig)
    if args.generate:
        cert = {"date": datetime.now().astimezone().isoformat(), "agent": "/root", "engine": "qpa", "version": QPA_VERSION, "module_side": "right", "arrows": EDGES, "relations": "all length-two paths", "modules": SPECS, "hom": hom, "wide": wide, "signatures": sig, "obstruction": witness,
                "decompositions": {str(c): find_decomposition(wide, sig, c) for c in [None, 0, 1]}}
        OUTPUT.write_text(json.dumps(cert, indent=2) + "\n")
    cert = json.loads(OUTPUT.read_text())
    assert cert["modules"] == json.loads(json.dumps(SPECS))
    assert cert["arrows"] == list(map(list, EDGES))
    assert cert["relations"] == "all length-two paths" and cert["module_side"] == "right"
    assert cert["hom"] == hom and cert["wide"] == wide and cert["signatures"] == sig and cert["obstruction"] == witness
    for coordinate, blocks in cert["decompositions"].items():
        check_decomposition(wide, blocks, 3)
        if coordinate != "None":
            assert all(len({sig[i][int(coordinate)] for i in b}) == 1 for b in blocks)
    for prime in [2, 5]:
        other_hom, other_wide = reconstruct(qpa.Field.prime(prime))
        assert other_hom == hom and other_wide == wide
    result = {"date": datetime.now().astimezone().isoformat(), "status": "verified", "engine": "qpa", "version": QPA_VERSION, "fields": ["Q", "F2", "F5"], "indecomposables": 9, "wide_count": 20, "simultaneous_compatibility": False, "each_individual_compatibility": True, "solver_used": False}
    OUTPUT.with_suffix(".verification.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
