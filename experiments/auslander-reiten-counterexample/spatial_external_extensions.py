"""Verify two nonsplit extensions of the 80-dimensional spatial algebra over F101."""

import argparse
from importlib.metadata import version
import json
from pathlib import Path

import qpa


DATA = Path(__file__).resolve().parents[2] / "data" / "auslander-reiten-counterexample"
DELETED = {"a0", "a4", "a10", "a11", "a22", "a23", "a25", "a26"}

# Changes to the reduced relations of the 80-dimensional algebra. Dots concatenate
# paths in traversal order. Each signed term has its coefficient in F101.
CHANGES = {121: {'arrows': [['t', 'v2', 'u2_0'], ['v4', 't', 'k4_0'], ['v5', 't', 'k5_0']],
       'omit': ['+a18.a24 -a24.a1', '+a19.a27 -a27.a5', '+a20.a27 -a24.a8', '+a20.a27.a6 -a24.a2.a8'],
       'add': ['+a18.a20.a27.a5',
               '+a18.a20.k5_0',
               '+a18.a21.a27 -a18.a24.a8 -50*a20.a27.a5 -a21.a27.a5',
               '+a18.a21.a27 -a18.a24.a8 -50*a20.a27.a5 -a24.a1.a9',
               '+a18.a21.a27.a6 -a18.a24.a2.a8 -50*a20.a27.a5.a6 +a24.a1.a2.a9',
               '+a18.a24 +a18.k4_0.u2_0.a12 50*a20.k5_0.u2_0.a12 -a24.a1',
               '+a18.a24.a1',
               '+a18.k4_0 50*a20.k5_0 +a21.k5_0',
               '+a19.a27 -a27.a5 -k5_0.u2_0.a12.a8',
               '+a19.a27.a5',
               '+a19.a27.a6 -a27.a5.a6 -k5_0.u2_0.a12.a2.a8',
               '+a19.k5_0',
               '+a20.a27 -a24.a8 -k4_0.u2_0.a12.a8',
               '+a20.a27.a5 -2*a24.a1.a8',
               '+a20.a27.a5.a6 -2*a24.a1.a2.a8',
               '+a20.a27.a6 -a24.a2.a8 -k4_0.u2_0.a12.a2.a8',
               '+a24.a1.a2 -a24.a1.a3',
               '+a24.a1.a2.a3',
               '+a27.a5.a6 -a27.a5.a7',
               '+a27.a5.a6.a7',
               '+k4_0.u2_0.a12.a2 -k4_0.u2_0.a12.a3',
               '+k4_0.u2_0.a12.a2.a3',
               '+k4_0.u2_0.a16 -k4_0.u2_0.a17',
               '+k4_0.u2_0.a16.a15',
               '+k5_0.u2_0.a12.a2 -k5_0.u2_0.a12.a3',
               '+k5_0.u2_0.a12.a2.a3',
               '+k5_0.u2_0.a16 -k5_0.u2_0.a17',
               '+k5_0.u2_0.a16.a15']},
 113: {'arrows': [['t', 'v4', 'u4_0'], ['v2', 't', 'k2_0']],
       'omit': ['+a12.a3 -a17.a13', '+a13.a3 -a15.a12'],
       'add': ['+a12.a2.a3 -a16.a15.a12',
               '+a12.a2.a3 50*a17.a13.a2',
               '+a12.a3 -a17.a13 -k2_0.u4_0.a24.a2',
               '+a12.a3.a8 -a17.a13.a8 -k2_0.u4_0.a20.a27.a6',
               '+a13.a2.a3 -a14.a17.a13 -50*a15.a12.a3',
               '+a13.a3 -2*a14.k2_0.u4_0.a24 -a15.a12',
               '+a13.a3.a8 -2*a14.k2_0.u4_0.a20.a27 -a15.a12.a8',
               '+a14.a17.a13 50*a15.a12.a2',
               '+a14.k2_0 -50*a15.k2_0',
               '+a17.a13.a3',
               '+k2_0.u4_0.a18',
               '+k2_0.u4_0.a20 -k2_0.u4_0.a21']}}


def canonical(relation):
    terms = sorted((tuple(g.name for g in word.walk_or_vertex()), int(c.representative))
                   for word, c in relation.terms)
    inverse = pow(terms[0][1], -1, 101)
    result = []
    for word, value in terms:
        c = value * inverse % 101
        if c > 50:
            c -= 101
        sign = "+" if c == 1 else "-" if c == -1 else f"{c}*"
        result.append(sign + ".".join(word))
    return " ".join(result)


def evaluate(path_algebra, terms):
    value = path_algebra.zero()
    for coefficient, word in terms:
        term = path_algebra.generator(word[0])
        for arrow in word[1:]:
            term *= path_algebra.generator(arrow)
        value += term.scale_left(coefficient)
    return value


def decode(row):
    for term in row.split():
        if "*" in term:
            c, word = term.split("*")
            coefficient = int(c)
        else:
            coefficient = 1 if term.startswith("+") else -1
            word = term[1:]
        yield coefficient, word.split(".")


def verify(record, size):
    field = qpa.Field.prime(101)
    vertices = [f"v{i}" for i in record["vertices"]]
    arrows = [a for a in record["arrows"] if a["name"] not in DELETED]
    edges = [(vertices[a["source"]], vertices[a["target"]], a["name"]) for a in arrows]
    old_path = qpa.PathAlgebra(field, qpa.Quiver(vertices, edges))
    old_relations = []
    for relation in record["relations"]:
        value = evaluate(old_path, ((field.element(n) / field.element(d), word)
                                    for n, d, word in relation if DELETED.isdisjoint(word)))
        if not value.is_zero:
            old_relations.append(value)
    old = old_path.quotient(old_relations)
    assert int(old.dimension()) == 80
    relations = {canonical(r) for r in old.groebner_basis}
    changes = CHANGES[size]
    assert set(changes["omit"]) <= relations
    relations.difference_update(changes["omit"])
    relations.update(changes["add"])
    new_edges = edges + [tuple(a) for a in changes["arrows"]]
    path = qpa.PathAlgebra(field, qpa.Quiver([*vertices, "t"], new_edges))
    ring = path.quotient([evaluate(path, ((field.element(c), w) for c, w in decode(r)))
                          for r in sorted(relations)])
    mark = ring.module_from_integer_matrices([*record["marked_dimensions"], 0],
                                             [(a["name"], a["action"]) for a in arrows])
    assert int(ring.dimension()) == size and mark is not None and mark.hom_dimension_to(mark) == 1
    ps = list(ring.indecomposable_projectives())
    syzygies = [mark]
    rows = []
    for degree in range(1, 11):
        syzygies.append(syzygies[-1].first_syzygy())
        if degree <= 6:
            targets = [mark, *ps] if degree <= 5 else [mark]
            rows.append(syzygies[-2].ext1_dimensions(targets))
    assert [r[0] for r in rows] == [0] * 6
    assert [i + 1 for i, r in enumerate(rows[:5]) if any(r[1:])] == ([2] if size == 113 else [2, 3])
    shifts = {}
    for d in (2, 3, 4):
        ranks = [syzygies[d + i].ext1_dimension(syzygies[d]) for i in range(6)]
        assert ranks == [2 if d == 2 and size == 121 else 1, 0, 0, 0, 0, 0]
        shifts[str(d)] = {"dimension_vector": list(syzygies[d].dimension_vector), "self_ext": ranks}
    return {"dimension": size, "vertices": [*vertices, "t"], "arrows": new_edges,
            "relations": sorted(relations), "regular_and_self_ext": rows, "syzygies": shifts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = json.loads((DATA / "arc-192-presentation.json").read_text())
    result = {"field": "F101", "engine": f"qpa-rust {version('qpa-rust')}",
              "convention": "right modules with paths in traversal order",
              "extensions": [verify(record, size) for size in (113, 121)]}
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    for item in result["extensions"]:
        print(item["dimension"], item["syzygies"]["3"])


if __name__ == "__main__":
    main()
