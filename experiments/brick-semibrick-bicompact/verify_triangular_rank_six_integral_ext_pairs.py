"""Verify integral Hom and Ext certificates in the rank-six triangular census."""
from __future__ import annotations

import argparse
import gzip
import json
import sys
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

ROOT = next(path for path in Path(__file__).resolve().parents if (path / "pyproject.toml").is_file())
sys.path.insert(0, str(ROOT))
from lib.triangular_schurian_table_qpa import table_algebra


DEFAULT_INPUT = ROOT / "data/brick-semibrick-bicompact/triangular-rank-six-mutations-f2.jsonl.gz"


def integral_module(algebra, arrows, record):
    """Read integer arrow entries as integers, then check every relation over Q."""
    dimensions = record["dimension_vector"]
    if len(dimensions) != 6 or any(type(n) is not int or n < 0 for n in dimensions):
        raise ValueError("Expected six nonnegative vertex dimensions")
    actions = []
    for (i, j, name), matrix in zip(arrows, record["arrow_matrices"], strict=True):
        if any(type(x) is not int for row in matrix for x in row):
            raise ValueError(f"Nonintegral coefficient at {name}")
        if dimensions[i] and dimensions[j]:
            if len(matrix) != dimensions[i] or any(len(row) != dimensions[j] for row in matrix):
                raise ValueError(f"Incorrect matrix shape at {name}")
        if any(x for row in matrix for x in row):
            if not dimensions[i] or not dimensions[j]:
                raise ValueError(f"Nonzero matrix incident to an absent vertex at {name}")
            actions.append((name, matrix))
    return algebra.module_from_integer_matrices(dimensions, actions)


def integral_hom_nullity(arrows, source, target):
    """Return the Hom nullity after showing all nonzero Smith factors are units."""
    u = source["dimension_vector"]
    v = target["dimension_vector"]
    unknowns = [(i, r, c) for i in range(6) for r in range(u[i]) for c in range(v[i])]
    column = {entry: k for k, entry in enumerate(unknowns)}
    equations = []
    for (i, j, _), a, b in zip(arrows, source["arrow_matrices"], target["arrow_matrices"], strict=True):
        # In row notation the arrow equation is f_i b - a f_j = 0.
        for r in range(u[i]):
            for c in range(v[j]):
                row = [0] * len(column)
                for h in range(v[i]):
                    row[column[i, r, h]] += b[h][c]
                for h in range(u[j]):
                    row[column[j, h, c]] -= a[r][h]
                equations.append(row)
    if not equations or not unknowns:
        return len(unknowns)
    diagonal = smith_normal_form(Matrix(equations), domain=ZZ).diagonal()
    factors = [abs(int(x)) for x in diagonal if x]
    if any(x != 1 for x in factors):
        raise ValueError(f"Nonunit Hom invariant among {factors}")
    return len(unknowns) - len(factors)


def verify_ext_pair(edge_mask, triangle_mask, endpoints):
    """Check one ordered pair in the normalized table. Return its rational Ext dimension."""
    algebra = table_algebra(qpa.Field.rational(), 6, edge_mask, triangle_mask)
    arrows = [(int(i), int(j), name) for i, j, name in algebra.quiver.arrows]
    if [(i, j) for i, j, _ in arrows] != sorted((i, j) for i, j, _ in arrows):
        raise ValueError("Table arrows are out of the census order")
    source, target = endpoints
    u = integral_module(algebra, arrows, source)
    v = integral_module(algebra, arrows, target)
    for left, right, expected in [
        (source, source, 1), (target, target, 1), (source, target, 0), (target, source, 0)
    ]:
        nullity = integral_hom_nullity(arrows, left, right)
        if nullity != expected:
            raise ValueError(f"Expected Hom dimension {expected}, found {nullity}")
    ext_dimension = int(u.ext1_dimension(v))
    if ext_dimension < 2:
        raise ValueError(f"Expected at least two rational extensions in the stored order, found {ext_dimension}")
    return ext_dimension


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="compressed census JSON lines")
    args = parser.parse_args()
    seen = set()
    counts = Counter()
    extensions = Counter()
    with gzip.open(args.input, "rt", encoding="utf-8") as stream:
        for line in stream:
            record = json.loads(line)
            key = record["edge_mask"], record["triangle_mask"]
            if key in seen:
                raise ValueError(f"Duplicate table {key}")
            seen.add(key)
            case = record["classification"]
            counts[case] += 1
            if case == "orthogonal_extension":
                try:
                    dimension = verify_ext_pair(*key, record["endpoints"])
                except (ValueError, RuntimeError) as error:
                    raise ValueError(f"Table {key}: {error}") from error
                extensions[dimension] += 1
    expected = {"orthogonal_extension": 387, "brick_finite": 225}
    if dict(counts) != expected:
        raise ValueError(f"Expected {expected}, found {dict(counts)}")
    print(json.dumps({
        "census_tables": len(seen),
        "integral_pairs": counts["orthogonal_extension"],
        "unit_smith_form_checks": 4 * counts["orthogonal_extension"],
        "ordered_rational_ext_dimensions": dict(sorted(extensions.items())),
        "qpa_rust_version": version("qpa-rust"),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
