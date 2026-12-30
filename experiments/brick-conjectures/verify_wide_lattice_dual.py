"""Certify a tau-tilting-finite wide lattice with no realizable order-dual.

QPA computes all module operations. Python handles string presentations and
finite-set reconstruction of torsion classes and wide subcategories.
"""

import argparse
from collections import Counter
from datetime import datetime, timezone
from importlib.metadata import version
import json
from pathlib import Path

import qpa

from lib.ar_knitting_qpa import knit_indecomposables
from lib.finite_gentle_presentations import finite_string_count, quadratic_monomial_relation_choices
from lib.finite_semibrick_completion import finite_completion_from_hom

BASE = Path("data/brick-conjectures/wide-lattice-dual")
ARROWS = [(0, 1, "a"), (0, 2, "b"), (1, 0, "c"), (3, 0, "d")]
RELATIONS = [(1, 0, 1), (3, 0, 2)]  # ca, db, in traversal order
# Uppercase letters denote inverse arrows. The order preserves the discovery
# catalog's indices, but neither generation nor verification reads that catalog.
WORDS = [(2, "Bacb"), (1, "cb"), (2, ""), (2, "BCAD"), (3, "dCAD"),
         (1, "AD"), (3, ""), (0, ""), (1, ""), (0, "CAb"),
         (0, "acb"), (0, "b"), (0, "C"), (0, "CAD"), (0, "acD"),
         (0, "a"), (0, "D"), (1, "cD"), (1, "Ab"), (0, "CA"), (2, "BacD")]


def bits(mask):
    return [i for i in range(len(WORDS)) if mask & (1 << i)]


def presentations():
    endpoints = {a: (u, v) for u, v, a in ARROWS}
    records, normal_forms = [], set()
    for module_index, (start, word) in enumerate(WORDS):
        vertices = [start]
        for i, letter in enumerate(word):
            u, v = endpoints[letter.lower()]
            if letter.isupper():
                u, v = v, u
            assert vertices[-1] == u
            if i:
                pair = word[i-1:i+1]
                assert pair not in ("ca", "db", "AC", "BD")
                assert pair[0] != pair[1].swapcase()
            vertices.append(v)
        normal_forms.add(min((start, word), (vertices[-1], word[::-1].swapcase())))
        dimensions = [vertices.count(i) for i in range(4)]
        positions = [vertices[:i].count(v) for i, v in enumerate(vertices)]
        matrices = {a: [[0]*dimensions[v] for _ in range(dimensions[u])]
                    for u, v, a in ARROWS if dimensions[u] and dimensions[v]}
        for i, letter in enumerate(word):
            source, target = (i+1, i) if letter.isupper() else (i, i+1)
            matrices[letter.lower()][positions[source]][positions[target]] = 1
        for matrix in matrices.values():
            assert all(sum(row) <= 1 for row in matrix)
            assert all(sum(col) <= 1 for col in zip(*matrix))
        records.append({"start": start, "word": word, "dimension": dimensions,
                        "matrices": [[a, matrix] for a, matrix in matrices.items()]})
        if module_index in (0, 4, 9, 14, 19, 20):
            nil = [[[0]*n for _ in range(n)] for n in dimensions]
            block = [[0, 1], [0, 0]] if module_index in (0, 14, 20) else [[0, 0], [1, 0]]
            nil[0] = block
            if module_index == 0:
                nil[2] = block
            if module_index == 4:
                nil[3] = block
            records[-1]["nilpotent_endomorphism"] = nil
    edges = [(u, v) for u, v, _ in ARROWS]
    assert tuple(RELATIONS) in set(quadratic_monomial_relation_choices(4, edges))
    assert len(normal_forms) == finite_string_count(4, edges, RELATIONS) == 21
    return records


def wide_lattice(hom):
    bricks = [i for i in range(len(hom)) if hom[i][i] == 1]
    torsion = finite_completion_from_hom(hom, bricks, 4)
    classes = sorted(torsion["torsion_classes"])
    lower = {T: [] for T in classes}
    labels = {T: [] for T in classes}
    for T, edges in torsion["covers"].items():
        for C, label in edges:
            lower[C].append(T)
            labels[C].append(label)
    wide = []
    for T in classes:
        U = T
        for V in lower[T]:
            U &= V
        W = sum(1 << i for i in bits(T) if all(hom[j][i] == 0 for j in bits(U)))
        wide.append({"modules": bits(W), "mask": W, "rank": len(lower[T]),
                     "simples": sorted(labels[T]), "torsion": bits(T), "meet_lower": bits(U)})
    wide.sort(key=lambda w: (w["rank"], w["mask"]))
    assert len({w["mask"] for w in wide}) == len(wide) == 64
    # Independent enumeration of all semibricks checks that none are omitted.
    semibricks = {()}
    for b in bricks:
        semibricks |= {tuple(sorted(S+(b,))) for S in list(semibricks)
                      if all(hom[b][s] == hom[s][b] == 0 for s in S)}
    assert semibricks == {tuple(w["simples"]) for w in wide}
    assert [sum(w["rank"] == r for w in wide) for r in range(5)] == [1, 15, 32, 15, 1]
    inclusion = lambda i, j: wide[i]["mask"] & wide[j]["mask"] == wide[i]["mask"]
    covers = [[i, j] for i in range(len(wide)) for j in range(len(wide))
              if i != j and inclusion(i, j)
              and not any(k not in (i, j) and inclusion(i, k) and inclusion(k, j)
                          for k in range(len(wide)))]
    assert all(wide[j]["rank"] == wide[i]["rank"]+1 for i, j in covers)
    # Every lower interval satisfies the universal rank symmetry obstruction.
    for j, top in enumerate(wide):
        counts = [sum(inclusion(i, j) and w["rank"] == r for i, w in enumerate(wide))
                  for r in range(top["rank"]+1)]
        assert counts == counts[::-1]
    atom = next(i for i, w in enumerate(wide) if w["modules"] == [3])
    upper = [i for i in range(len(wide)) if inclusion(atom, i)]
    counts = Counter(wide[i]["rank"]-1 for i in upper)
    assert [counts[r] for r in range(4)] == [1, 8, 7, 1]
    return {"bricks": bricks, "wide": wide, "covers": covers,
            "atom": atom, "upper_interval": upper, "upper_rank_counts": [1, 8, 7, 1]}


def check(field, label, records):
    path_algebra = qpa.PathAlgebra(field, qpa.Quiver(
        [str(i) for i in range(4)], [(str(u), str(v), a) for u, v, a in ARROWS]))
    a, b, c, d = [path_algebra.generator(x) for x in "abcd"]
    algebra = path_algebra.quotient([c*a, d*b])
    assert int(algebra.dimension()) == 14
    modules = [algebra.module_from_integer_matrices(
        m["dimension"], [(a, mat) for a, mat in m["matrices"]]) for m in records]
    exhausted = False
    if label != "Q":
        knitted = knit_indecomposables(algebra, expected_count=21)
        assert knitted.complete and knitted.expected_count_matches
        assert all(sum(m.isomorphic_to(n) for n in knitted.modules
                       if m.dimension_vector == n.dimension_vector) == 1 for m in modules)
        exhausted = True
    hom = [[len(m.hom_basis_to(n)) for n in modules] for m in modules]
    for i, record in enumerate(records):
        if "nilpotent_endomorphism" in record:
            matrices = [[[field.element(x) for x in row] for row in (matrix or [[0]])]
                        for matrix in record["nilpotent_endomorphism"]]
            f = modules[i].homomorphism_to(modules[i], matrices)
            assert not f.is_zero and f.compose(f).is_zero
            assert hom[i][i] == 2
        else:
            assert hom[i][i] == 1
    assert hom[3][3] == 1
    assert modules[3].ext1(modules[3]).dimension == 0
    return {"hom": hom, "lattice": wide_lattice(hom), "ar_knitting_exhausted": exhausted}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    records = presentations()
    cert_path = BASE.with_suffix(".certificate.json")
    output = {"date": datetime.now(timezone.utc).isoformat(), "agent": "/root",
              "engine": "qpa-rust", "engine_version": version("qpa-rust"),
              "module_side": "right", "path_order": "traversal", "fields": {}}
    expected = None if args.generate else json.loads(cert_path.read_text())
    for label, field in [("Q", qpa.Field.rational()), ("F2", qpa.Field.prime(2)),
                         ("F3", qpa.Field.prime(3))]:
        result = check(field, label, records)
        cert = {"arrows": [list(a) for a in ARROWS], "relations": ["ca", "db"],
                "modules": records, "hom": result["hom"], "lattice": result["lattice"]}
        if expected is None:
            expected = cert
        assert cert == expected, f"Certificate mismatch over {label}"
        output["fields"][label] = {"ar_knitting_exhausted": result["ar_knitting_exhausted"],
                                    "indecomposables": 21, "bricks": 15, "wide_subcategories": 64,
                                    "upper_rank_counts": [1, 8, 7, 1]}
        print(f"Verified {label}: 21 indecomposables, 64 wides, upper interval 1,8,7,1.", flush=True)
    BASE.parent.mkdir(parents=True, exist_ok=True)
    if args.generate:
        cert_path.write_text(json.dumps(expected, indent=2)+"\n")
    output["status"] = "verified"
    BASE.with_suffix(".verification.json").write_text(json.dumps(output, indent=2)+"\n")


if __name__ == "__main__":
    main()
