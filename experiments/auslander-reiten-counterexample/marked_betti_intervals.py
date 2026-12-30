"""Compute the marked Betti degrees of every indecomposable on a cut Nakayama cycle."""

import argparse
import importlib.metadata
import json
from pathlib import Path

import qpa


def algebra_and_arrows(field, n):
    vertices = [f"v{i}" for i in range(n)]
    names = [f"a{i}" for i in range(n)]
    quiver = qpa.Quiver(vertices, [(vertices[i], vertices[(i + 1) % n], names[i])
                                  for i in range(n)])
    paths = qpa.PathAlgebra(field, quiver)
    relations = [paths.element(quiver.path(names))]
    for top in range(n):
        cycle = [names[(top + j) % n] for j in range(n + 1)]
        relations.append(paths.element(quiver.path(cycle)))
    return paths.quotient(relations), names


def uniserial(algebra, names, top, length):
    n = len(names)
    profile = [0] * n
    positions = []
    for j in range(length):
        vertex = (top + j) % n
        positions.append((vertex, profile[vertex]))
        profile[vertex] += 1
    matrices = [[[0] * profile[(i + 1) % n] for _ in range(profile[i])]
                for i in range(n)]
    for (source, row), (_, target_column) in zip(positions, positions[1:]):
        matrices[source][row][target_column] = 1
    actions = [(name, matrix) for name, matrix in zip(names, matrices)
               if any(any(row) for row in matrix)]
    return algebra.module_from_integer_matrices(profile, actions)


def compare_interval_extensions(modules, intervals, dimensions):
    """Compare QPA Ext columns with the two-term polynomial resolutions."""
    rows = []
    for source, source_interval, pd in zip(modules, intervals, dimensions):
        expected = []
        for target_interval in intervals:
            degrees = set()
            if source_interval and target_interval:
                length, target_length = len(source_interval), len(target_interval)
                overlap = min(length, target_length)
                shift = source_interval[-1] - target_interval[-1]
                degrees.update(shift + 2 * j for j in range(target_length - overlap, target_length))
                degrees.update(shift + 1 - 2 * length + 2 * j for j in range(overlap))
            expected.append(sorted(degree for degree in degrees if degree > 0))
        computed = [[] for _ in modules]
        syzygy = source
        for degree in range(1, pd + 2):
            for j, value in enumerate(syzygy.ext1_dimensions(modules)):
                assert value in (0, 1)
                if value:
                    computed[j].append(degree)
            syzygy = syzygy.first_syzygy()
        assert computed == expected, (source_interval, computed, expected)
        rows.append(computed)
    return rows


def check(field, label, n, compare_pairs=False):
    algebra, names = algebra_and_arrows(field, n)
    marked = algebra.simple_modules()[0]
    horizon = 2 * n - 2
    by_interval = {}
    retained = []
    counts = [0] * (horizon + 1)
    modules, intervals, dimensions = [], [], []
    for top in range(n):
        for length in range(1, n + int(top != 0) + 1):
            module = uniserial(algebra, names, top, length)
            pd = module.projective_dimension(horizon + 1)
            assert pd is not None and 0 <= pd <= horizon
            counts[pd] += 1
            row = [module.hom_dimension_to(marked)]
            syzygy = module
            for _ in range(pd + 1):
                row.append(syzygy.ext1_dimensions([marked])[0])
                syzygy = syzygy.first_syzygy()
            assert all(value in (0, 1) for value in row)
            degrees = tuple(i for i, value in enumerate(row) if value)
            if compare_pairs:
                modules.append(module)
                intervals.append(degrees)
                dimensions.append(pd)
            if not degrees:
                assert top > 0 and pd == 0
                retained.append([top, length])
                continue
            assert degrees == tuple(range(degrees[0], pd + 1, 2)) and degrees[-1] == pd
            assert degrees not in by_interval
            by_interval[degrees] = [top, length]
    expected = {tuple(range(a, b + 1, 2)) for a in range(horizon + 1)
                for b in range(a, horizon + 1, 2)}
    assert by_interval.keys() == expected and len(retained) == n - 1
    for d in range(horizon + 1):
        assert sum(counts[:d + 1]) == n - 1 + (d + 2) ** 2 // 4
    result = {"field": label, "n": n, "global_dimension": horizon,
            "indecomposables_by_pd": counts, "retained_projectives": retained,
            "intervals": [{"degrees": degrees, "top_and_length": pair}
                          for degrees, pair in sorted(by_interval.items())]}
    if compare_pairs:
        result["all_positive_ext_degrees"] = compare_interval_extensions(modules, intervals, dimensions)
        result["matrix_order"] = "Increasing top vertex first, then increasing length."
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--n", type=int, nargs="+", default=[2, 3, 4, 5, 6])
    parser.add_argument("--pairs", action="store_true", help="Verify positive Ext for every ordered pair.")
    args = parser.parse_args()
    if min(args.n) < 2:
        parser.error("n must be at least 2")
    fields = [("Q", qpa.Field.rational()), ("GF(2)", qpa.Field.prime(2)),
              ("GF(3)", qpa.Field.prime(3))]
    cases = [check(field, label, n, args.pairs) for label, field in fields for n in args.n]
    result = {"qpa_rust": importlib.metadata.version("qpa-rust"), "cases": cases,
              "conventions": "Right modules, row action, arrows i to i+1 mod n. Each positive Ext degree through pd+1 is computed; finite pd determines all later groups."}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, sort_keys=True, separators=(",", ":")) + "\n")
    count = sum(sum(case["indecomposables_by_pd"]) for case in cases)
    print(f"Checked {count} modules in {len(cases)} field/size pairs.")
    if args.pairs:
        pairs = sum(sum(case["indecomposables_by_pd"]) ** 2 for case in cases)
        print(f"All {pairs} ordered positive-extension profiles agree.")


if __name__ == "__main__":
    main()
