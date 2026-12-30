"""Check the marked Nakayama and doubled-line Ext tables with Python QPA."""

from __future__ import annotations

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def require(actual, expected, context):
    if actual != expected:
        raise ValueError(f"{context}: expected {expected}, got {actual}")


def path_element(algebra, quiver, names):
    return algebra.element(quiver.path(names))


def nakayama(field, n):
    vertices = [f"v{i}" for i in range(n)]
    names = [f"a{i}" for i in range(n)]
    arrows = [(vertices[i], vertices[(i + 1) % n], names[i]) for i in range(n)]
    quiver = qpa.Quiver(vertices, arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)
    words = [[names[(i + j) % n] for j in range(n + 1)] for i in range(n)]
    relations = [path_element(path_algebra, quiver, word) for word in [names, *words]]
    algebra = path_algebra.quotient(relations)
    marks = []
    for top in range(1, n + 1):
        actions = [(name, [[1]]) for i, name in enumerate(names) if i != top - 1]
        marks.append(algebra.module_from_integer_matrices([1] * n, actions))
    return algebra, marks


def doubled_line(field, n, cut_endpoints):
    vertices = [f"v{i}" for i in range(n)]
    arrows = []
    for i in range(n - 1):
        arrows.extend([(vertices[i], vertices[i + 1], f"u{i}"),
                       (vertices[i + 1], vertices[i], f"v{i}b")])
    quiver = qpa.Quiver(vertices, arrows)
    path_algebra = qpa.PathAlgebra(field, quiver)

    def word(*names):
        return path_element(path_algebra, quiver, list(names))

    relations = []
    for i in range(n - 2):
        relations.extend([word(f"u{i}", f"u{i + 1}"),
                          word(f"v{i + 1}b", f"v{i}b")])
    for i in range(1, n - 1):
        relations.append(word(f"v{i - 1}b", f"u{i - 1}") - word(f"u{i}", f"v{i}b"))
    if 0 in cut_endpoints:
        relations.append(word("u0", "v0b"))
    if n - 1 in cut_endpoints:
        relations.append(word(f"v{n - 2}b", f"u{n - 2}"))
    # The quadratic relations imply that every path of length three is zero.
    # Only the quadratic presentation is passed to QPA.
    algebra = path_algebra.quotient(relations)
    profile = [1, 1] + [0] * (n - 2)
    projective_edge = algebra.module_from_integer_matrices(profile, [("u0", [[1]])])
    opposite_edge = algebra.module_from_integer_matrices(profile, [("v0b", [[1]])])
    return algebra, projective_edge, opposite_edge


def ext_rows(source, targets, horizon):
    rows = [[source.hom_dimension_to(target) for target in targets]]
    syzygy = source
    for _ in range(horizon):
        rows.append(syzygy.ext1_dimensions(targets))
        syzygy = syzygy.first_syzygy()
    return rows


def compact(rows, names):
    return {name: [[degree, row[j]] for degree, row in enumerate(rows) if row[j]]
            for j, name in enumerate(names)}


def check_star(field, n, horizon):
    algebra, marks = nakayama(field, n)
    p = algebra.indecomposable_projectives()
    s = algebra.simple_modules()[0]
    require(int(algebra.dimension()), n * (n + 1) - 1, "star dimension")
    require(marks[-1].isomorphic_to(p[0]), True, "U_n=P_0")
    require(marks[0].isomorphic_to(algebra.indecomposable_injectives()[0]), True, "U_1=I_0")
    target_names = [f"U{j}" for j in range(1, n + 1)] + [f"P{j}" for j in range(n)] + ["S0"]
    projective_names = [f"P{j}" for j in range(n)]
    record = {"algebra_dimension": int(algebra.dimension()), "rows": {}, "projective_dimension": {}}
    for i, source in enumerate(marks, 1):
        rows = ext_rows(source, marks + p + [s], horizon)
        for degree, row in enumerate(rows):
            expected = [int(degree == 0 or (i < j and degree in (2 * (j - i) - 1, 2 * (j - i))))
                        for j in range(1, n + 1)]
            expected += [int(degree == 0 or (j == 0 and i < n and degree in (2 * (n - i) - 1, 2 * (n - i))))
                         for j in range(n)]
            expected.append(int(degree == 2 * (n - i)))
            require(row, expected, f"star U{i}, degree {degree}")
        record["rows"][f"U{i}"] = compact(rows, target_names)
        pd = source.projective_dimension(horizon)
        require(pd, 2 * (n - i), f"star U{i} projective dimension")
        record["projective_dimension"][f"U{i}"] = pd
    rows = ext_rows(s, p + [s], horizon)
    for degree, row in enumerate(rows):
        expected = [int(degree == 2 * n - 2)] + [0] * (n - 1)
        expected.append(int(degree % 2 == 0 and degree <= 2 * n - 2))
        require(row, expected, f"star S0, degree {degree}")
    record["rows"]["S0"] = compact(rows, projective_names + ["S0"])
    return record


def check_line(field, n, cut_kind, horizon):
    r = n - 1
    cuts = {"root": {0}, "both": {0, r}, "far": {r}}[cut_kind]
    algebra, edge, opposite = doubled_line(field, n, cuts)
    p = algebra.indecomposable_projectives()
    simples = algebra.simple_modules()
    s = simples[0]
    expected_dimension = 4 * n - 2 - len(cuts)
    require(int(algebra.dimension()), expected_dimension, f"{cut_kind} dimension")
    p_names = [f"P{j}" for j in range(n)]
    s_names = [f"S{j}" for j in range(n)]
    record = {"algebra_dimension": expected_dimension, "rows": {}}
    rows = ext_rows(s, p + simples, horizon)
    for degree, row in enumerate(rows):
        if cut_kind == "root":
            require(row[:n], [int(degree == 2 * n - 2)] + [0] * r,
                    f"root-cut S, projectives, degree {degree}")
            require(row[n], int(degree % 2 == 0 and degree <= 2 * n - 2), "root-cut S self")
        if cut_kind == "both":
            require(row[:n], [0] * r + [int(degree == r - 1)], "both-cut S regular")
            expected = [int(degree >= j and (degree - j) % 2 == 0) for j in range(n)]
            require(row[n:], expected, "both-cut S, all simples")
        if cut_kind == "far":
            require(row[n:], [int(degree == j) for j in range(n)], "far-cut S, all simples")
            expected = [int(degree == 0)] + [0] * (r - 1) + [int(degree in (r - 1, r))]
            require(row[:n], expected, "far-cut S regular")
    record["rows"]["S0"] = compact(rows, p_names + s_names)
    if cut_kind == "far":
        pd = s.projective_dimension(horizon)
        require(pd, r, "far-cut S projective dimension")
        record["projective_dimension_S0"] = pd
        return record

    require(edge.isomorphic_to(p[0]), True, "forward edge is P0")
    require(opposite.isomorphic_to(algebra.indecomposable_injectives()[0]), True,
            "reverse edge is I0")
    rows = ext_rows(opposite, [opposite, edge] + p, horizon)
    for degree, row in enumerate(rows):
        require(row[0], int(degree == 0), "Y self")
        if cut_kind == "root":
            mixed = int(degree in (0, 2 * n - 3, 2 * n - 2))
            require(row[1], mixed, "root-cut Y to P0")
            require(row[2:], [mixed, int(degree == 0)] + [0] * (r - 1), "root-cut Y regular")
        else:
            require(row[1], int(degree == 0), "both-cut Y to P0")
            if degree > 0:
                require(row[2:], [0] * r + [int(degree in (r - 2, r - 1))],
                        "both-cut positive Y regular")
    record["rows"]["Y"] = compact(rows, ["Y", "P"] + p_names)
    pd = opposite.projective_dimension(horizon)
    require(pd, 2 * n - 2 if cut_kind == "root" else r - 1, f"{cut_kind} Y projective dimension")
    record["projective_dimension_Y"] = pd
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--fields", nargs="+", default=["2", "3", "Q"],
                        help="Prime characteristics or Q, separated by spaces")
    parser.add_argument("--n", nargs="+", type=int, default=[2, 3, 4, 5])
    args = parser.parse_args()
    if any(n < 2 for n in args.n):
        parser.error("all vertex counts must be at least 2")
    outcome = {"schema": "opposite-extension-calibration/1", "qpa_rust": importlib.metadata.version("qpa-rust"),
               "conventions": "Right modules, row action, path products in traversal order; labels 0 through n-1. Each sparse [degree,dimension] entry is nonzero; omitted degrees are zero within the declared horizon.",
               "method": "QPA bound-quiver quotient and checked right-arrow matrices; Hom dimensions, batched Ext^1 on successive QPA syzygies, module isomorphisms, and finite projective dimensions.",
               "cases": []}
    for field_name in args.fields:
        field = qpa.Field.rational() if field_name == "Q" else qpa.Field.prime(int(field_name))
        label = "Q" if field_name == "Q" else f"GF({field_name})"
        for n in args.n:
            horizon = 2 * n + 2
            case = {"field": label, "n": n, "max_degree": horizon,
                    "nakayama": check_star(field, n, horizon)}
            for cut in ("root", "both", "far"):
                case[f"line_{cut}_cut"] = check_line(field, n, cut, horizon)
            outcome["cases"].append(case)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(outcome, sort_keys=True, separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"Checked {len(outcome['cases'])} field/size cases with qpa-rust {outcome['qpa_rust']}.")


if __name__ == "__main__":
    main()
