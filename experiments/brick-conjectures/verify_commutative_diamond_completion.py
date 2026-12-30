"""Generate/check the finite certificate for the commutative-diamond triple.

Run from the repository root with uv run python and this filename.
The all-field proof and completeness of the module list are in the linked note;
this program checks the recorded modules over Q, F2 and F3 using QPA.
"""

import argparse
import importlib.metadata
import itertools
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import qpa


BASE = Path("data/brick-conjectures/commutative-diamond-completion")
CERT = BASE.with_suffix(".certificate.json")
OUT = BASE.with_suffix(".verification.json")


def certificate():
    return {
        "vertices": ["s", "u", "v", "t"],
        "arrows": [["s", "u", "a"], ["u", "t", "b"],
                   ["s", "v", "c"], ["v", "t", "d"]],
        "relation": "ab-cd",
        "dimensions": {
            "Ss": [1, 0, 0, 0], "Su": [0, 1, 0, 0],
            "Sv": [0, 0, 1, 0], "St": [0, 0, 0, 1],
            "Du": [1, 1, 0, 0], "Dv": [1, 0, 1, 0],
            "Pu": [0, 1, 0, 1], "Pv": [0, 0, 1, 1],
            "R": [1, 1, 1, 0], "radP": [0, 1, 1, 1],
            "P": [1, 1, 1, 1]},
        "arrow_convention": "identity whenever both endpoint spaces are nonzero",
        "triple": [["Du", "Dv"], ["P"]],
        "completions": [
            [["Du", "Dv"], ["St", "R"]],
            [["Su", "Dv"], ["Sv", "P"]],
            [["Sv", "Du"], ["Su", "P"]]],
        "exact_sequences": [
            ["Pu", "P", "Dv"], ["Pv", "P", "Du"],
            ["St", "Pu", "Su"], ["St", "Pv", "Sv"],
            ["Sv", "Dv", "Ss"], ["Su", "Du", "Ss"],
            ["Sv", "R", "Du"], ["Su", "R", "Dv"]],
        "obstruction_map": ["Pv", "Dv", "St", "Sv", "Ss"],
    }


def check(c, field):
    p = qpa.PathAlgebra(field, qpa.Quiver(c["vertices"], [tuple(a) for a in c["arrows"]]))
    A = p.quotient([p.generator("a") * p.generator("b")
                    - p.generator("c") * p.generator("d")])
    assert int(A.dimension()) == 9
    idx = {v: i for i, v in enumerate(c["vertices"])}
    modules = {name: A.module_from_integer_matrices(dim, [
        (a, [[1]]) for x, y, a in c["arrows"] if dim[idx[x]] and dim[idx[y]]
    ]) for name, dim in c["dimensions"].items()}
    names = list(modules)
    H = {x: {y: len(modules[x].hom_basis_to(modules[y])) for y in names}
         for x in names}
    E = {x: {y: modules[x].ext1(modules[y]).dimension for y in names}
         for x in names}
    assert all(H[x][x] == 1 for x in names)
    assert modules["P"].isomorphic_to(A.indecomposable_projectives()[0])
    assert modules["P"].isomorphic_to(A.indecomposable_injectives()[3])

    def semibrick_pair(pair):
        pos, neg = pair
        assert not set(pos) & set(neg)
        for side in (pos, neg):
            assert all(H[x][y] == 0 for x in side for y in side if x != y)
        assert all(H[x][y] == E[x][y] == 0 for x in pos for y in neg)

    semibrick_pair(c["triple"])
    for pair in c["completions"]:
        semibrick_pair(pair)
        assert sum(map(len, pair)) == 4
    def signed(pair):
        return {(x, shift) for shift, side in enumerate(pair) for x in side}
    assert all(any(set(pair) <= signed(full) for full in c["completions"])
               for pair in itertools.combinations(signed(c["triple"]), 2))
    # Generation is certified by closure under the listed short exact sequences.
    for pair in c["completions"]:
        known = set(pair[0] + pair[1])
        while True:
            enlarged = known | {x for seq in c["exact_sequences"]
                                if len(set(seq) & known) >= 2 for x in seq}
            if enlarged == known:
                break
            known = enlarged
        assert {"Ss", "Su", "Sv", "St"} <= known
    for kernel, middle, quotient in c["exact_sequences"]:
        maps = modules[middle].hom_basis_to(modules[quotient])
        assert len(maps) == 1, (middle, quotient)
        assert maps[0].cokernel().is_zero
        assert maps[0].kernel().isomorphic_to(modules[kernel])
    assert E["Du"]["Du"] == E["Dv"]["Dv"] == E["Dv"]["Du"] == 0
    semibrick_pair([["Dv"], ["Du", "Pv"]])
    source, target, kernel, image, cokernel = c["obstruction_map"]
    maps = modules[source].hom_basis_to(modules[target])
    assert len(maps) == 1
    for got, expected in [(maps[0].kernel(), kernel),
                          (maps[0].image_module(), image),
                          (maps[0].cokernel(), cokernel)]:
        assert got.isomorphic_to(modules[expected])
    # A second finite check: no other indecomposable extends the triple.
    pos, neg = c["triple"]
    additions = {"positive": [], "negative": []}
    for x in names:
        if x in pos + neg:
            continue
        if (all(H[x][y] == H[y][x] == 0 for y in pos)
                and all(H[x][y] == E[x][y] == 0 for y in neg)):
            additions["positive"].append(x)
        if (all(H[x][y] == H[y][x] == 0 for y in neg)
                and all(H[y][x] == E[y][x] == 0 for y in pos)):
            additions["negative"].append(x)
    assert additions == {"positive": [], "negative": []}, additions
    return {"algebra_dimension": 9, "module_count": len(names),
            "hom": H, "ext1": E, "possible_additions": additions,
            "three_completions_generate": True, "mutation_obstruction": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    BASE.parent.mkdir(parents=True, exist_ok=True)
    if args.generate:
        CERT.write_text(json.dumps(certificate(), indent=2) + "\n")
    c = json.loads(CERT.read_text())
    assert c == certificate(), "Certificate differs from the specified witness"
    output = {"date": datetime.now(timezone.utc).isoformat(),
              "agent": "/root", "python": platform.python_version(),
              "engine": "qpa-rust", "version": importlib.metadata.version("qpa-rust"),
              "module_side": "right", "paths": "traversal order", "fields": {}}
    for name, field in [("Q", qpa.Field.rational()),
                        ("F2", qpa.Field.prime(2)), ("F3", qpa.Field.prime(3))]:
        output["fields"][name] = check(c, field)
        print(name, "passed", flush=True)
    OUT.write_text(json.dumps(output, indent=2) + "\n")
    print(OUT)


if __name__ == "__main__":
    main()
