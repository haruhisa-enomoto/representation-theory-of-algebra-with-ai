"""Check wall incidence and string support in the rank-four certificates.

The existing algebraic certificates supply the premise that the listed cones
are actual silting cones. This program checks only the finite incidence
condition in the completeness lemma and decodes string words from the support
of existing GF(5) module matrices. It does not repeat algebra/module operations
or certify the classification's exclusion steps.
"""

import argparse
from collections import Counter
from datetime import datetime
import hashlib
from itertools import combinations
import json
from pathlib import Path
import platform
import sys


def string_word(module, arrows, relations):
    """Decode a weighted path support; nonzero GF(5) weights can be rescaled."""
    dims = module["dimension_vector"]
    if len(dims) != 4 or any(type(d) is not int or d < 0 for d in dims):
        raise ValueError("Invalid dimension vector")
    arrow_index = {tuple(a): i + 1 for i, a in enumerate(arrows)}
    if len(arrow_index) != len(arrows):
        raise ValueError("This certificate encoding requires distinct endpoints")
    names = {f"a{a}{b}": (a, b, i) for (a, b), i in arrow_index.items()}
    graph = {(i, j): [] for i, d in enumerate(dims) for j in range(d)}
    seen_names = set()
    for name, matrix in module["arrow_matrices"]:
        if name not in names or name in seen_names:
            raise ValueError("Invalid or repeated arrow matrix")
        seen_names.add(name)
        a, b, label = names[name]
        if len(matrix) != dims[a] or any(len(row) != dims[b] for row in matrix):
            raise ValueError("Matrix shape disagrees with the dimension vector")
        if any(type(x) is not int or not 0 <= x < 5 for row in matrix for x in row):
            raise ValueError("Expected canonical GF(5) coefficients")
        support = [(i, j) for i, row in enumerate(matrix) for j, x in enumerate(row) if x]
        if len({i for i, j in support}) != len(support) or len({j for i, j in support}) != len(support):
            raise ValueError("Arrow support is not a partial permutation")
        for i, j in support:
            graph[a, i].append(((b, j), label))
            graph[b, j].append(((a, i), -label))
    if not graph or any(len(edges) > 2 for edges in graph.values()):
        raise ValueError("Support is empty or branches")
    if sum(map(len, graph.values())) != 2 * (len(graph) - 1):
        raise ValueError("Support does not have the edge count of a path")
    start = min(node for node, edges in graph.items() if len(edges) <= 1)
    order, word = [], []
    previous, current = None, start
    while True:
        if current in order:
            raise ValueError("Cycle in support")
        order.append(current)
        following = [(node, label) for node, label in graph[current] if node != previous]
        if not following:
            break
        if len(following) != 1:
            raise ValueError("Support does not have a unique continuation")
        node, label = following[0]
        word.append(label)
        previous, current = current, node
    if len(order) != len(graph) or any(a == -b for a, b in zip(word, word[1:])):
        raise ValueError("Support is disconnected or the word is not reduced")
    for relation in relations:
        forbidden = tuple(arrow_index[a, b] for a, b in zip(relation, relation[1:]))
        inverse = tuple(-x for x in reversed(forbidden))
        if any(tuple(word[i:i + len(forbidden)]) in (forbidden, inverse)
               for i in range(len(word) - len(forbidden) + 1)):
            raise ValueError("String contains a zero relation or its inverse")
    return {"start": start[0], "word": word, "basis_path": order}


def connected_string_witnesses(catalog):
    files, identities, output = {}, {}, []
    negatives = {tuple(-int(i == j) for i in range(4)) for j in range(4)}
    for entry in catalog["classes"]:
        if entry["kind"] != "connected":
            continue
        if set(entry["algebra"]) != {"example"}:
            raise ValueError("Expected a literal connected example")
        example = catalog["examples"][entry["algebra"]["example"]]
        evidence = example["evidence"]
        path = evidence["certificate"]
        if path not in files:
            raw = Path(path).read_bytes()
            files[path] = json.loads(raw)
            identities[path] = hashlib.sha256(raw).hexdigest()
            if identities[path] != catalog["inputs"][path]:
                raise ValueError("Module certificate differs from the catalog's recorded input")
        row = files[path]["cases"][evidence["case"]]
        if row["rays"] != example["rays"] or row["maximal_cones"] != example["maximal_cones"]:
            raise ValueError("Source fan differs from the catalog example")
        if row["arrows"] != example["arrows"] or row["relations"] != example["zero_paths"]:
            raise ValueError("Source presentation differs from the catalog example")
        if "witnesses" in row:
            modules = [(f"witnesses/{key}", module, row["rays"][int(key)])
                       for key, module in row["witnesses"].items()]
        else:
            modules = [(f"modules/{i}", row["modules"][i], row["module_g_vectors"][i])
                       for i in row["rigid_module_indices"]]
        required = {tuple(v) for v in row["rays"]} - negatives
        if len(modules) != len(required) or {tuple(v) for _, _, v in modules} != required:
            raise ValueError("The supplied modules do not biject with the module rays")
        decoded = [{"source_module": key, "g_vector": vector,
                    **string_word(module, row["arrows"], row["relations"])}
                   for key, module, vector in modules]
        output.append({"number": entry["number"], "example": entry["algebra"]["example"],
                       "certificate": path, "case": evidence["case"], "strings": decoded})
    return output, identities


def wall_counts(row):
    rays = row["rays"]
    if not rays or any(len(v) != 4 for v in rays):
        raise ValueError("Expected rank-four rays")
    if any(type(x) is not int for v in rays for x in v):
        raise ValueError("Expected integer coordinates")
    if len({tuple(v) for v in rays}) != len(rays):
        raise ValueError("Duplicate rays")
    cones = []
    for cone in row["maximal_cones"]:
        if len(cone) != 4 or len(set(cone)) != 4:
            raise ValueError("Expected four distinct ray indices per cone")
        if any(type(i) is not int or not 0 <= i < len(rays) for i in cone):
            raise ValueError("Invalid ray index")
        cones.append(tuple(sorted(cone)))
    if not cones or len(cones) != len(set(cones)):
        raise ValueError("Empty or repeated maximal-cone list")
    if {i for cone in cones for i in cone} != set(range(len(rays))):
        raise ValueError("Unused ray")
    walls = Counter(face for cone in cones for face in combinations(cone, 3))
    bad = [(face, count) for face, count in walls.items() if count != 2]
    if bad:
        raise ValueError(f"Wall incidence is not two: {bad[:4]}")
    return {"maximal_cones": len(cones), "codimension_one_faces": len(walls)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=Path(
        "data/g-fan-classification/rank-four-classification.json"))
    parser.add_argument("--out", type=Path, default=Path(
        "data/g-fan-classification/rank-four-silting-certificates.json"))
    args = parser.parse_args()
    raw = args.catalog.read_bytes()
    catalog = json.loads(raw)
    rows = catalog["classes"]
    if sorted(row["number"] for row in rows) != list(range(1, 396)):
        raise ValueError("Expected each of the 395 catalog entries exactly once")
    if Counter(row["kind"] for row in rows) != {"connected": 307, "decomposable": 88}:
        raise ValueError("Unexpected connected/decomposable counts")
    checked = []
    for row in rows:
        checked.append({"number": row["number"], "kind": row["kind"],
                        **wall_counts(row)})

    # Losing an actual cone must create a boundary; duplicating one is invalid.
    for name, cones in (
        ("removed cone", rows[0]["maximal_cones"][1:]),
        ("duplicated cone", rows[0]["maximal_cones"] + rows[0]["maximal_cones"][:1]),
    ):
        try:
            wall_counts({**rows[0], "maximal_cones": cones})
        except ValueError:
            pass
        else:
            raise AssertionError(f"Failed to reject a {name}")

    weighted_path = {"dimension_vector": [1, 1, 1, 0],
                     "arrow_matrices": [["a01", [[4]]], ["a12", [[1]]]]}
    if string_word(weighted_path, [(0, 1), (1, 2)], [])['word'] != [1, 2]:
        raise AssertionError("Incorrect decoding of a weighted path")
    try:
        string_word(weighted_path, [(0, 1), (1, 2)], [(0, 1, 2)])
    except ValueError:
        pass
    else:
        raise AssertionError("Failed to reject a zero relation")

    totals = {"classes": len(checked)}
    for key in ("maximal_cones", "codimension_one_faces"):
        totals[key] = sum(row[key] for row in checked)
        totals["connected_" + key] = sum(
            row[key] for row in checked if row["kind"] == "connected")
    strings, source_identities = connected_string_witnesses(catalog)
    totals["connected_string_presentations"] = len(strings)
    totals["string_module_witnesses"] = sum(len(row["strings"]) for row in strings)
    output = {
        "date": datetime.now().astimezone().isoformat(),
        "agent": "Codex",
        "command": [sys.executable, *sys.argv],
        "python": platform.python_version(),
        "backend": "Python standard library; exact integer incidence counts",
        "status": "verified-computationally",
        "scope": "Wall incidence in 395 listed fans and weighted string support of the module witnesses for all 307 connected examples; actual-cone status is a prior premise",
        "catalog": str(args.catalog),
        "catalog_sha256": hashlib.sha256(raw).hexdigest(),
        "totals": totals,
        "sanity_checks": ["removed cone rejected", "duplicated cone rejected",
                          "weighted path decoded", "zero relation rejected"],
        "classes": checked,
        "module_certificate_sha256": source_identities,
        "connected_string_witnesses": strings,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"output": str(args.out), **totals}, indent=2))


if __name__ == "__main__":
    main()
