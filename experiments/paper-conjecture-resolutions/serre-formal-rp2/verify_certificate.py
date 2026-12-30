#!/usr/bin/env python3
"""Fixed integer certificate for the 33-element Serre-formality witness.

This program performs finite-poset and integer-matrix operations only.
The Ext obstruction is proved symbolically in the accompanying note; no
quotient-algebra, module, resolution, or homology operation is implemented here.
"""

import argparse
import hashlib
import json
import platform
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path


FACETS = ((1, 2, 3), (1, 2, 4), (1, 3, 5), (1, 4, 6), (1, 5, 6),
          (2, 3, 6), (2, 4, 5), (2, 5, 6), (3, 4, 5), (3, 4, 6))
DEFAULT = Path("data/paper-conjecture-resolutions/serre-formal-rp2/certificate.json")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def poset():
    faces = {()}
    for facet in FACETS:
        for size in range(1, 4):
            faces.update(combinations(facet, size))
    faces = sorted(faces, key=lambda f: (len(f), f))
    labels = ["empty" if not f else "".join(map(str, f)) for f in faces] + ["top"]
    zeta = [[int(set(a) <= set(b)) for b in faces] + [1] for a in faces]
    zeta.append([0] * len(faces) + [1])
    return faces, labels, zeta


def matvec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector)) for row in matrix]


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def multiply(left, right):
    return [[sum(a * b for a, b in zip(row, column))
             for column in zip(*right)] for row in left]


def coxeter_by_triangular_solution(zeta):
    size = len(zeta)
    columns = []
    for j in range(size):
        w = [int(i == j) for i in range(size)]
        for i in range(size - 1, -1, -1):
            w[i] -= sum(zeta[i][h] * w[h] for h in range(i + 1, size))
        columns.append([-sum(zeta[h][i] * w[h] for h in range(size))
                        for i in range(size)])
    return transpose(columns)


def signed_projective_hit(vector, projectives):
    for target, projective in enumerate(projectives):
        if vector == projective:
            return target, 1
        if vector == [-entry for entry in projective]:
            return target, -1
    return None


def generate():
    faces, labels, zeta = poset()
    coxeter = coxeter_by_triangular_solution(zeta)
    projectives = transpose(zeta)
    records = []
    for i, injective in enumerate(zeta):
        vectors = [list(injective)]
        for _ in range(12):
            vectors.append(matvec(coxeter, vectors[-1]))
        hits = [(step, signed_projective_hit(v, projectives))
                for step, v in enumerate(vectors[:-1])]
        step, (target, sign) = next((step, hit) for step, hit in hits if hit is not None)
        records.append({"injective": i, "label": labels[i], "first_signed_step": step,
                        "projective": target, "projective_label": labels[target],
                        "sign": sign, "vectors_0_through_12": vectors})
    return {
        "schema": "serre-formal-rp2-v1",
        "author": "/root/fresh_candidates",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "engine": "Python arbitrary-precision integers; no algebra/module backend",
        "python": platform.python_version(),
        "convention": "A=k(F^op), right modules; P are columns of Z_F, I are rows; C=-Z_F^T Z_F^{-1}",
        "scope": "One fixed 33-element lattice; all injectives; full length-12 integer Coxeter orbits",
        "facets": [list(f) for f in FACETS], "faces": [list(f) for f in faces],
        "labels": labels, "zeta": zeta, "coxeter": coxeter, "orbits": records,
        "ext_obstruction": "Symbolic proof only: in characteristic 2, Ext^3(I_top,P_empty)=k=Ext^4(I_top,P_empty).",
    }


def check(data):
    faces, labels, zeta = poset()
    n = len(labels)
    require(data["schema"] == "serre-formal-rp2-v1", "wrong schema")
    require(data["facets"] == [list(f) for f in FACETS], "wrong fixed facets")
    require(data["faces"] == [list(f) for f in faces], "wrong face list")
    require(data["labels"] == labels and data["zeta"] == zeta, "wrong poset encoding")
    require(n == 33 and sum(map(sum, zeta)) == 186, "wrong size or incidence count")
    require([sum(len(f) == r for f in faces) for r in range(4)] == [1, 6, 15, 10],
            "wrong face counts")
    # Verify the lattice property directly, without a supplied join/meet table.
    for i in range(n):
        for j in range(n):
            lower = [h for h in range(n) if zeta[h][i] and zeta[h][j]]
            upper = [h for h in range(n) if zeta[i][h] and zeta[j][h]]
            require(sum(all(zeta[h][m] for h in lower) for m in lower) == 1,
                    f"missing unique meet for {i},{j}")
            require(sum(all(zeta[m][h] for h in upper) for m in upper) == 1,
                    f"missing unique join for {i},{j}")
    coxeter = data["coxeter"]
    require(len(coxeter) == n and all(len(row) == n for row in coxeter), "C has wrong size")
    require(all(type(x) is int for row in coxeter for x in row), "C is not integral")
    # Verification uses CZ=-Z^T, not the generator's triangular inversion.
    require(multiply(coxeter, zeta) == [[-x for x in row] for row in transpose(zeta)],
            "C does not satisfy CZ=-Z^T")
    projectives = transpose(zeta)
    require(len(data["orbits"]) == n, "missing injective orbit")
    targets = []
    unsigned_face_hits = 0
    for i, record in enumerate(data["orbits"]):
        require(record["injective"] == i and record["label"] == labels[i], "wrong orbit source")
        vectors = record["vectors_0_through_12"]
        require(len(vectors) == 13 and all(len(v) == n for v in vectors), "wrong orbit dimensions")
        require(all(type(x) is int for v in vectors for x in v), "noninteger orbit entry")
        require(vectors[0] == zeta[i], "orbit does not start at the injective")
        require(vectors[12] == vectors[0], "length-12 periodicity fails")
        for t in range(12):
            require(matvec(coxeter, vectors[t]) == vectors[t + 1], f"wrong transition {i},{t}")
            require(any(vectors[t]) and (min(vectors[t]) >= 0 or max(vectors[t]) <= 0),
                    f"mixed-sign or zero vector {i},{t}")
        actual = next((t, hit) for t, v in enumerate(vectors[:-1])
                      if (hit := signed_projective_hit(v, projectives)) is not None)
        expected = (0, (32, 1)) if i == 0 else (2, (0, 1)) if i == 32 else (11, (i, -1))
        require(actual == expected, f"unexpected first signed hit for {i}: {actual}")
        t, (target, sign) = actual
        require((record["first_signed_step"], record["projective"], record["sign"])
                == (t, target, sign), "incorrect recorded hit")
        require(record["projective_label"] == labels[target], "wrong target label")
        targets.append(target)
        if 0 < i < 32:
            unsigned_face_hits += sum(v in projectives for v in vectors[:-1])
    require(sorted(targets) == list(range(n)), "signed first-hit map is not a permutation")
    require(unsigned_face_hits == 0, "unexpected unsigned projective hit")
    # These are combinatorial premises of the separate symbolic homology proof.
    edges = [f for f in faces if len(f) == 2]
    require(all(sum(set(e) <= set(f) for f in FACETS) == 2 for e in edges),
            "an edge does not have exactly two incident facets")
    reached = {0}
    while True:
        enlarged = reached | {j for i in reached for j in range(len(FACETS))
                              if len(set(FACETS[i]) & set(FACETS[j])) == 2}
        if enlarged == reached:
            break
        reached = enlarged
    require(len(reached) == 10, "facet adjacency graph is disconnected")
    return {"status": "PASS", "vertices": 33, "incidence_algebra_dimension": 186,
            "checked_injectives": 33, "checked_integer_transitions": 396,
            "signed_first_hits": {"empty": [0, "top", 1], "top": [2, "empty", 1],
                                  "31_nonempty_faces": [11, "same_face", -1]},
            "C_power_12": "identity", "literal_unsigned_criterion": "fails",
            "computed_scope": "fixed lattice and integer Coxeter data only; Ext is symbolic"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("generate", "check"))
    parser.add_argument("--certificate", type=Path, default=DEFAULT)
    args = parser.parse_args()
    if args.mode == "generate":
        data = generate()
        result = check(data)
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    else:
        data = json.loads(args.certificate.read_text())
        result = check(data)
    result["certificate"] = str(args.certificate)
    result["sha256"] = hashlib.sha256(args.certificate.read_bytes()).hexdigest()
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
