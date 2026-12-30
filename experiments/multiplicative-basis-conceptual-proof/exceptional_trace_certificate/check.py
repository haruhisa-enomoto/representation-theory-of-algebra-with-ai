"""Generate with QPA; verify integral word certificates using only Python integers.

This is a presentation-identity verifier, not an algebra/module backend.
QPA discovers the monic rules. Verification checks their membership in the
original integral ideal, all word ambiguities, a finite normal-word basis,
integer presentation reductions for ordinary and reflected traces, and
the two adjacency recurrences used for return paths.
"""

import argparse
from collections import defaultdict
from copy import deepcopy
import hashlib
import heapq
from itertools import product
import json
from math import gcd
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def words(n):
    return ["".join(w) for w in product("xy", repeat=n)]


def add(a, b, scale=1):
    out = dict(a)
    for key, value in b.items():
        out[key] = out.get(key, 0) + scale * value
        if not out[key]:
            del out[key]
    return out


def contextual(p, left, right):
    return {left + w + right: c for w, c in p.items()}


def initial(m):
    return [{"x" * m: 1}, {"yyy": 1},
            {"xx": 1, "xy": 1, "yx": 1, "yy": 1}]


def ideal_rows(m, degree):
    rows = []
    for r in initial(m):
        n = degree - len(next(iter(r)))
        for a in range(n + 1):
            for left in words(a):
                for right in words(n - a):
                    rows.append(contextual(r, left, right))
    return rows


def necklace(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def trace_presentation(m, degree):
    """Cyclic words modulo monomial relations, arm powers and (x+y)^2."""
    def survives(w):
        if len(set(w)) == 1:
            return False
        return all(not any(p in w[i:] + w[:i] for i in range(degree))
                   for p in ("x" * m, "yyy") if len(p) <= degree)

    names = sorted({necklace(w) for w in words(degree) if survives(w)})
    names_set = set(names)
    rows = set()
    if degree >= 2:
        for tail in words(degree - 2):
            row = defaultdict(int)
            for head in ("xx", "xy", "yx", "yy"):
                w = necklace(head + tail)
                if w in names_set:
                    row[w] += 1
            if row:
                rows.add(tuple(sorted(row.items())))
    return names, [dict(row) for row in sorted(rows)]


def discover_pivots(rows):
    """Choose unit substitutions; each chosen step is replayed by the verifier."""
    rows = deepcopy(rows)
    incidence = defaultdict(set)
    heap = []
    for i, row in enumerate(rows):
        for w in row:
            incidence[w].add(i)
        heapq.heappush(heap, (len(row), i))
    pivots = []
    while heap:
        length, i = heapq.heappop(heap)
        row = rows[i]
        if not row or length != len(row):
            continue
        units = [w for w, value in row.items() if abs(value) == 1]
        if not units:
            continue
        w = min(units, key=lambda w: (len(incidence[w]), w))
        pivots.append([i, w])
        for j in list(incidence[w] - {i}):
            old = rows[j]
            new = add(old, row, -old[w] * row[w])
            for v in old.keys() - new.keys():
                incidence[v].discard(j)
            for v in new.keys() - old.keys():
                incidence[v].add(j)
            rows[j] = new
            if new:
                heapq.heappush(heap, (len(new), j))
        for v in row:
            incidence[v].discard(i)
        rows[i] = {}
    return pivots


def replay(rows, pivots, targets=()):
    """Only integer row operations and elimination at a coefficient +1 or -1."""
    rows = deepcopy(rows)
    targets = deepcopy(list(targets))
    removed = set()
    for i, w in pivots:
        require(type(i) is int and 0 <= i < len(rows), "invalid pivot row")
        pivot = rows[i]
        require(w not in removed and abs(pivot.get(w, 0)) == 1,
                "pivot must be a surviving unit coefficient")
        value = pivot[w]
        for j, row in enumerate(rows):
            if j != i and w in row:
                rows[j] = add(row, pivot, -row[w] * value)
        for j, target in enumerate(targets):
            if w in target:
                targets[j] = add(target, pivot, -target[w] * value)
        rows[i] = {}
        removed.add(w)
    return rows, targets, removed


def trace_result(names, rows, removed):
    coefficients = {}
    for row in rows:
        if not row:
            continue
        require(len(row) == 1, "terminal trace matrix is not diagonal")
        w, value = next(iter(row.items()))
        require(w not in removed, "eliminated variable survived")
        coefficients[w] = gcd(coefficients.get(w, 0), abs(value))
    return {"free_rank": len(names) - len(removed) - len(coefficients),
            "cyclic_orders": sorted(v for v in coefficients.values() if v > 1),
            "cyclic_generators": [{"word": w, "order": v}
                                  for w, v in sorted(coefficients.items()) if v > 1]}


def normal_form(poly, rules):
    poly = dict(poly)
    while True:
        move = None
        for w in sorted(poly, key=lambda w: (len(w), w), reverse=True):
            for tip, relation in rules:
                start = w.find(tip)
                if start >= 0:
                    move = (w, tip, relation, start)
                    break
            if move:
                break
        if move is None:
            return poly
        w, tip, relation, start = move
        poly = add(poly, contextual(relation, w[:start], w[start + len(tip):]),
                   -poly[w])


def reflected_presentation(case, degree):
    """R_3 trace for x <-> y; only the fixed arm x+y is killed."""
    require(case["m"] == 3, "reflection requires the symmetric presentation")
    rules = [(r["tip"], r["relation"]) for r in case["rules"]]
    names = sorted(w for w in case["normal_words"] if len(w) == degree)
    rows = []
    for w in case["normal_words"]:
        if len(w) == degree - 1:
            for a, image in (("x", "y"), ("y", "x")):
                relation = add({a + w: 1}, {w + image: 1}, -1)
                reduced = normal_form(relation, rules)
                if reduced:
                    rows.append(reduced)
    # Higher powers vanish already because (x+y)^2 is a defining relation.
    if degree == 1:
        rows.append({"x": 1, "y": 1})
    require(all(set(row) <= set(names) for row in rows), "reflection degree mismatch")
    return names, rows


def adjacency(arms):
    n = 1 + sum(arms)
    matrix = [[0] * n for _ in range(n)]
    next_vertex = 1
    for length in arms:
        previous = 0
        for _ in range(length):
            matrix[previous][next_vertex] = matrix[next_vertex][previous] = 1
            previous, next_vertex = next_vertex, next_vertex + 1
    return matrix


def return_sequence(arms, degree):
    matrix = adjacency(arms)
    n = len(matrix)
    sequence = [[[int(i == j) for j in range(n)] for i in range(n)], matrix]
    for _ in range(1, degree):
        a, b = sequence[-1], sequence[-2]
        sequence.append([[sum(matrix[i][k] * a[k][j] for k in range(n)) - b[i][j]
                          for j in range(n)] for i in range(n)])
    return sequence


def ambiguities(rules):
    """All intersecting occurrences, including inclusion and self-overlap."""
    for u, f in rules:
        for v, g in rules:
            for shift in range(-len(v) + 1, len(u)):
                lo, hi = min(0, shift), max(len(u), shift + len(v))
                values = {}
                consistent = True
                for start, w in ((0, u), (shift, v)):
                    for j, letter in enumerate(w, start):
                        if j in values and values[j] != letter:
                            consistent = False
                            break
                        values[j] = letter
                if not consistent:
                    continue
                combined = "".join(values[j] for j in range(lo, hi))
                a, b = -lo, shift - lo
                first = contextual(f, combined[:a], combined[a + len(u):])
                second = contextual(g, combined[:b], combined[b + len(v):])
                yield add(first, second, -1)


def validate_rules(case):
    m = case["m"]
    rules = []
    for item in case["rules"]:
        tip, relation = item["tip"], item["relation"]
        require(tip and set(tip) <= {"x", "y"}, "invalid tip")
        require(relation.get(tip) == 1, "rule is not monic")
        require(all(type(c) is int and c and len(w) == len(tip)
                    and set(w) <= {"x", "y"} and w <= tip
                    for w, c in relation.items()), "rule does not decrease word order")
        rules.append((tip, relation))
    degrees = sorted({len(tip) for tip, _ in rules})
    require(set(case["membership_pivots"]) == set(map(str, degrees)),
            "membership degrees differ")
    for d in degrees:
        targets = [relation for tip, relation in rules if len(tip) == d]
        _, remainders, _ = replay(ideal_rows(m, d),
                                  case["membership_pivots"][str(d)], targets)
        require(all(not r for r in remainders), "rule membership failed")
    require(all(not normal_form(r, rules) for r in initial(m)),
            "original relation does not vanish")
    count = 0
    for overlap in ambiguities(rules):
        require(not normal_form(overlap, rules), "unresolved word ambiguity")
        count += 1
    normals = set(case["normal_words"])
    require(len(normals) == len(case["normal_words"]) and "" in normals,
            "invalid normal-word list")
    require(all(set(w) <= {"x", "y"} and not any(t in w for t, _ in rules)
                for w in normals), "listed word is reducible")
    for w in normals:
        for letter in "xy":
            extension = w + letter
            require(any(t in extension for t, _ in rules) or extension in normals,
                    "normal-word list is not closed")
    # Closure and the empty word prove exhaustiveness by word-length induction.
    return count, max(map(len, normals))


def verify(certificate):
    require(certificate["schema"] == 1, "unknown schema")
    require([c["m"] for c in certificate["cases"]] == [3, 4, 5], "wrong scope")
    models = [("D4", [1, 1, 1], 4), ("E7", [1, 2, 3], 16)]
    require(len(certificate["return_matrices"]) == len(models), "return model coverage")
    for record, (name, arms, degree) in zip(certificate["return_matrices"], models):
        require((record["name"], record["arms"], record["degree"]) == (name, arms, degree),
                "incorrect return model")
        sequence = record["matrices"]
        require(sequence == return_sequence(arms, degree), "incorrect adjacency recurrence")
        require(all(v >= 0 for mat in sequence for row in mat for v in row),
                "negative recurrence coefficient")
        require(sequence[-1] == sequence[0], "last recurrence matrix is not identity")
    summary = []
    for case in certificate["cases"]:
        overlaps, top = validate_rules(case)
        require([c["degree"] for c in case["traces"]] == list(range(1, top + 1)),
                "trace degrees are not exhaustive")
        nonzero = {}
        total_pivots = 0
        for trace in case["traces"]:
            names, rows = trace_presentation(case["m"], trace["degree"])
            rows, _, removed = replay(rows, trace["pivots"])
            actual = trace_result(names, rows, removed)
            require(actual == trace["result"], "incorrect trace group")
            total_pivots += len(removed)
            if actual["free_rank"] or actual["cyclic_orders"]:
                nonzero[str(trace["degree"])] = actual
        summary.append({"m": case["m"], "integral_rank": len(case["normal_words"]),
                        "top_word_degree": top, "monic_rules": len(case["rules"]),
                        "ambiguities": overlaps, "trace_unit_pivots": total_pivots,
                        "nonzero_trace_groups": nonzero})
        if case["m"] == 3:
            require([t["degree"] for t in case["reflected_traces"]]
                    == list(range(1, top + 1)), "reflection degree coverage")
            reflected = {}
            for trace in case["reflected_traces"]:
                names, rows = reflected_presentation(case, trace["degree"])
                rows, _, removed = replay(rows, trace["pivots"])
                actual = trace_result(names, rows, removed)
                require(actual == trace["result"], "incorrect reflected trace group")
                if actual["free_rank"] or actual["cyclic_orders"]:
                    reflected[str(trace["degree"])] = actual
            summary[-1]["nonzero_reflected_trace_groups"] = reflected
    return summary


def generate():
    import qpa
    from importlib.metadata import version

    certificate = {"schema": 1, "discovery_engine": "qpa-rust " + version("qpa-rust"),
                   "discovery_field": "Q", "cases": [], "return_matrices": []}
    for name, arms, degree in [("D4", [1, 1, 1], 4), ("E7", [1, 2, 3], 16)]:
        certificate["return_matrices"].append(
            {"name": name, "arms": arms, "degree": degree,
             "matrices": return_sequence(arms, degree)})
    for m in (3, 4, 5):
        p = qpa.PathAlgebra(qpa.Field.rational(),
                            qpa.Quiver(["v"], [("v", "v", "x"), ("v", "v", "y")]))
        x, y = p.generator("x"), p.generator("y")
        basis = p.groebner_basis([x.pow(m), y.pow(3), (x + y).pow(2)])
        require(basis.is_complete, "QPA basis incomplete")
        rules = []
        for relation in basis.relations:
            out = {}
            for path, coefficient in relation.terms:
                require(int(coefficient.denominator) == 1, "nonintegral QPA rule")
                w = "".join(arrow.name for arrow in path.walk)
                out[w] = int(coefficient.numerator)
            tip = max(out, key=lambda w: (len(w), w))
            require(abs(out[tip]) == 1, "nonunit leading coefficient")
            out = {w: c * out[tip] for w, c in out.items()}
            rules.append({"tip": tip, "relation": out})
        membership = {str(d): discover_pivots(ideal_rows(m, d))
                      for d in sorted({len(r["tip"]) for r in rules})}
        normals, layer = [""], [""]
        # The specified expected top is a failure guard, not a coverage cutoff.
        top_guard = {3: 5, 4: 8, 5: 14}[m]
        while layer:
            layer = [w + a for w in layer for a in "xy"
                     if not any(r["tip"] in w + a for r in rules)]
            require(all(len(w) <= top_guard for w in layer), "normal words exceed guard")
            normals.extend(layer)
        top = max(map(len, normals))
        traces = []
        for d in range(1, top + 1):
            names, rows = trace_presentation(m, d)
            pivots = discover_pivots(rows)
            residual, _, removed = replay(rows, pivots)
            traces.append({"degree": d, "pivots": pivots,
                           "result": trace_result(names, residual, removed)})
        case = {"m": m, "rules": rules, "membership_pivots": membership,
                "normal_words": normals, "traces": traces}
        if m == 3:
            reflected = []
            for d in range(1, top + 1):
                names, rows = reflected_presentation(case, d)
                pivots = discover_pivots(rows)
                residual, _, removed = replay(rows, pivots)
                reflected.append({"degree": d, "pivots": pivots,
                                  "result": trace_result(names, residual, removed)})
            case["reflected_traces"] = reflected
        certificate["cases"].append(case)
    return certificate


def self_test(certificate):
    broken = []
    c = deepcopy(certificate)
    c["cases"][0]["rules"][0]["relation"]["xx"] += 1
    broken.append(c)
    c = deepcopy(certificate)
    c["cases"][2]["normal_words"].pop()
    broken.append(c)
    c = deepcopy(certificate)
    c["cases"][0]["traces"][1]["result"]["cyclic_orders"] = [4]
    broken.append(c)
    c = deepcopy(certificate)
    c["cases"][2]["membership_pivots"]["10"] = []
    broken.append(c)
    c = deepcopy(certificate)
    c["return_matrices"][1]["matrices"][-1][0][0] = 2
    broken.append(c)
    for i, c in enumerate(broken):
        try:
            verify(c)
        except ValueError:
            continue
        raise ValueError(f"damaged certificate {i} was accepted")
    return len(broken)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["generate", "verify"])
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.mode == "generate":
        certificate = generate()
    else:
        certificate = json.loads(args.certificate.read_text())
    summary = verify(certificate)
    if args.self_test:
        print(f"Rejected {self_test(certificate)} damaged certificates")
    if args.mode == "generate":
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(certificate, sort_keys=True, indent=1) + "\n")
    print(json.dumps(summary, indent=2))
    print("SHA256", hashlib.sha256(args.certificate.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
