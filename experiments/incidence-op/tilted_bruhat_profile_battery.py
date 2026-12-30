#!/usr/bin/env python3
"""Exact three-case battery for the tilted-window Bruhat profile formula.

The first two rows recheck the fixed radical-square-zero A3 and tilted-A5
crossing certificates.  The third row is independent: the one-sided
projective-tail extension of the crossing, a tilted algebra of type A6 with
18 indecomposables.  For that row we enumerate the indecomposable dimension
vectors in QPA, exhaust all positive A6 root bases having the algebra's Tits
Gram matrix, and test every basis whose module-root image is an inversion
set.  No algebra or Coxeter-group census is performed.

Conventions: right modules over GF(2), relations written left-to-right.  The
Q profile grades selected indecomposables.  The principal Bruhat interval
grades the complementary missing set, hence its histogram must be the
reverse Q profile.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "lib/python"))

from subcat.nonsb_op_test import gap_program
from subcat.qpa_pipeline_lib import run_gap_program

SORTING_SOURCE = REPO_ROOT / "data/incidence-op/tilted_sorting_wall_certificate.json"
TAIL_SOURCE = REPO_ROOT / "data/op-invariance/one_point_extension_amplifier_probe.json"
DEFAULT_JSON = REPO_ROOT / "data/incidence-op/tilted_bruhat_profile_battery.json"
DEFAULT_MD = REPO_ROOT / "results/incidence-op/tilted_bruhat_profile_battery.md"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def permutation_length(p: tuple[int, ...]) -> int:
    return sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))


def right_multiply_simple(p: tuple[int, ...], i: int) -> tuple[int, ...]:
    out = list(p)
    out[i], out[i + 1] = out[i + 1], out[i]
    return tuple(out)


def word_product(word: tuple[int, ...], rank: int) -> tuple[int, ...]:
    out = tuple(range(rank + 1))
    for i in word:
        out = right_multiply_simple(out, i)
    return out


def reduced_word_for_permutation(p: tuple[int, ...]) -> tuple[int, ...]:
    """A reduced right-simple word taking the identity one-line word to p."""
    current = list(range(len(p)))
    word: list[int] = []
    for position, target in enumerate(p):
        j = current.index(target)
        while j > position:
            current[j - 1], current[j] = current[j], current[j - 1]
            word.append(j - 1)
            j -= 1
    result = tuple(word)
    assert tuple(current) == p
    assert len(result) == permutation_length(p)
    return result


def bruhat_interval_histogram(word: tuple[int, ...], rank: int) -> tuple[list[int], int]:
    """Subword-property DP in S_(rank+1), using exact permutations."""
    product = word_product(word, rank)
    if permutation_length(product) != len(word):
        raise AssertionError("the supplied Coxeter word is not reduced")
    identity = tuple(range(rank + 1))
    states = {identity}
    for i in word:
        states |= {right_multiply_simple(p, i) for p in tuple(states)}
    histogram = [0] * (len(word) + 1)
    for p in states:
        histogram[permutation_length(p)] += 1
    return histogram, len(states)


def qpa_dimension_vectors(config: dict) -> list[tuple[int, ...]]:
    """Run only the AR-knitting prefix of the trusted QPA program."""
    program = gap_program(config)
    marker = "dvs := List(mods, DimensionVector);;"
    if marker not in program:
        raise AssertionError("QPA program marker changed")
    program = program.split(marker, 1)[0]
    program += r'''
Print("DVECTORS ", JoinStringsWithSeparator(
  List(mods, M -> JoinStringsWithSeparator(List(DimensionVector(M), String), ",")),
  ";"), "\n");
QUIT;
'''
    status, output = run_gap_program(program, 580)
    output = output.replace("\\\n", "")
    if status != "ok" or "CAPPED" in output:
        raise RuntimeError(f"QPA enumeration failed: {status}\n{output[-1000:]}")
    rows = [line for line in output.splitlines() if line.startswith("DVECTORS ")]
    if len(rows) != 1:
        raise RuntimeError(f"expected one DVECTORS row, got {len(rows)}")
    return [
        tuple(int(entry) for entry in vector.split(","))
        for vector in rows[0].removeprefix("DVECTORS ").split(";")
    ]


def determinant(matrix: list[list[int]]) -> int:
    """Bareiss exact determinant."""
    a = [row[:] for row in matrix]
    n = len(a)
    sign = 1
    previous = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k] != 0), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        value = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * value - a[i][k] * a[k][j]) // previous
        previous = value
    return sign * a[-1][-1]


def tits_gram(config: dict) -> list[list[int]]:
    vertices = list(config["vertices"])
    index = {vertex: i for i, vertex in enumerate(vertices)}
    arrows = {name: (source, target) for name, source, target in config["arrows"]}
    gram = [[2 if i == j else 0 for j in range(len(vertices))] for i in range(len(vertices))]
    for _name, source, target in config["arrows"]:
        i, j = index[source], index[target]
        gram[i][j] -= 1
        gram[j][i] -= 1
    for path in config.get("mono", []):
        if len(path) != 2:
            raise AssertionError("this fixed tilted-A6 test expects quadratic monomial relations")
        source = arrows[path[0]][0]
        target = arrows[path[-1]][1]
        i, j = index[source], index[target]
        gram[i][j] += 1
        gram[j][i] += 1
    if config.get("bi"):
        raise AssertionError("this fixed tilted-A6 test has no binomial relation")
    return gram


def positive_a_roots(rank: int) -> list[tuple[int, ...]]:
    roots = []
    for i in range(rank + 1):
        for j in range(i + 1, rank + 1):
            root = [0] * (rank + 1)
            root[i], root[j] = 1, -1
            roots.append(tuple(root))
    return roots


def inner(left: tuple[int, ...], right: tuple[int, ...]) -> int:
    return sum(a * b for a, b in zip(left, right))


def root_basis_determinant(basis: tuple[tuple[int, ...], ...]) -> int:
    """Determinant in the standard A simple-root basis."""
    rank = len(basis)
    columns: list[list[int]] = []
    for root in basis:
        i, j = root.index(1), root.index(-1)
        if i >= j:
            raise AssertionError("basis root is not positive")
        columns.append([int(i <= k < j) for k in range(rank)])
    matrix = [[columns[j][i] for j in range(rank)] for i in range(rank)]
    return determinant(matrix)


def enumerate_positive_root_bases(gram: list[list[int]]) -> list[tuple[tuple[int, ...], ...]]:
    rank = len(gram)
    roots = positive_a_roots(rank)
    # This fixed order exposes the constrained four-valent crossing first.
    order = (0, 1, 4, 5, 2, 3)
    if rank != 6:
        raise AssertionError("the new root-basis test is fixed at type A6")
    partial: list[tuple[int, ...] | None] = [None] * rank
    answer: list[tuple[tuple[int, ...], ...]] = []

    def visit(depth: int) -> None:
        if depth == rank:
            basis = tuple(root for root in partial if root is not None)
            if len(basis) != rank:
                raise AssertionError
            answer.append(basis)
            return
        vertex = order[depth]
        for root in roots:
            if root in partial:
                continue
            if all(
                partial[j] is None or inner(root, partial[j]) == gram[vertex][j]
                for j in range(rank)
            ):
                partial[vertex] = root
                visit(depth + 1)
                partial[vertex] = None

    visit(0)
    return answer


def transform_root(
    basis: tuple[tuple[int, ...], ...], vector: tuple[int, ...]
) -> tuple[int, ...]:
    return tuple(
        sum(vector[i] * basis[i][coordinate] for i in range(len(basis)))
        for coordinate in range(len(basis) + 1)
    )


def inversion_set(p: tuple[int, ...]) -> frozenset[tuple[int, ...]]:
    roots: set[tuple[int, ...]] = set()
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                root = [0] * len(p)
                root[i], root[j] = 1, -1
                roots.add(tuple(root))
    return frozenset(roots)


def fixed_sorting_rows(source: dict) -> list[dict]:
    wanted = {"radical_square_zero_A3", "tilted_A5_crossing"}
    answer = []
    for row in source["rows"]:
        if row["name"] not in wanted:
            continue
        word = tuple(int(letter) - 1 for letter in row["reduced_word"])
        rank = int(row["coxeter_type"].removeprefix("A"))
        histogram, interval_size = bruhat_interval_histogram(word, rank)
        if histogram != row["missing_profile"]:
            raise AssertionError(f"Bruhat profile mismatch in {row['name']}")
        if list(reversed(row["q_profile"])) != histogram:
            raise AssertionError(f"grading reversal mismatch in {row['name']}")
        answer.append(
            {
                "name": row["name"],
                "coxeter_type": row["coxeter_type"],
                "n_indec": row["n_indec"],
                "q_profile": row["q_profile"],
                "missing_profile": histogram,
                "reduced_word": row["reduced_word"],
                "word_product_one_line": row["word_product_one_line"],
                "bruhat_interval_size": interval_size,
                "reverse_q_equals_bruhat": True,
                "provenance": "tilted_sorting_wall_certificate",
            }
        )
    if {row["name"] for row in answer} != wanted:
        raise AssertionError("fixed sorting source is missing a required row")
    return sorted(answer, key=lambda row: row["n_indec"])


def tilted_a6_tail_row(source: dict) -> dict:
    old = next(row for row in source["finite_cases"] if row["case"] == "crossing_P1")
    config = old["config"]
    expected_config = {
        "vertices": ["0", "1", "2", "3", "4", "star"],
        "arrows": [
            ["a", "1", "0"],
            ["b", "2", "0"],
            ["c", "0", "3"],
            ["d", "0", "4"],
            ["new", "star", "1"],
        ],
        "mono": [["a", "d"], ["b", "c"]],
        "bi": [],
    }
    if config != expected_config:
        raise AssertionError("crossing_P1 presentation changed")
    dimensions = qpa_dimension_vectors(config)
    if len(dimensions) != 18 or len(set(dimensions)) != 18:
        raise AssertionError("the QPA dimension-root list is not the expected 18-element set")

    gram = tits_gram(config)
    if determinant(gram) != 7:
        raise AssertionError("the Tits Gram determinant is not that of A6")
    positive_roots = set(positive_a_roots(6))
    bases = enumerate_positive_root_bases(gram)
    if len(bases) != 12:
        raise AssertionError(f"expected 12 positive A6 bases, got {len(bases)}")

    inversion_lookup = {
        inversion_set(p): p for p in itertools.permutations(range(7))
    }
    qualifying = []
    non_inversion_count = 0
    interval_histograms: set[tuple[int, ...]] = set()
    for basis in bases:
        image = frozenset(transform_root(basis, vector) for vector in dimensions)
        if len(image) != 18 or not image <= positive_roots:
            raise AssertionError("a positive Gram basis did not send all module roots to positive A6 roots")
        p = inversion_lookup.get(image)
        if p is None:
            non_inversion_count += 1
            continue
        word = reduced_word_for_permutation(p)
        histogram, interval_size = bruhat_interval_histogram(word, 6)
        if interval_size != old["closed_set_count"]:
            raise AssertionError("Bruhat interval cardinality differs from the Q-closed count")
        if histogram != list(reversed(old["quotient_profile"])):
            raise AssertionError("tilted-A6 projective-tail Bruhat profile mismatch")
        interval_histograms.add(tuple(histogram))
        qualifying.append(
            {
                "basis_roots": [list(root) for root in basis],
                "basis_determinant_in_A6_root_lattice": root_basis_determinant(basis),
                "w_one_line_one_based": "".join(str(value + 1) for value in p),
                "reduced_word_one_based": "".join(str(i + 1) for i in word),
            }
        )
    unique_w = sorted({row["w_one_line_one_based"] for row in qualifying})
    if len(qualifying) != 8 or non_inversion_count != 4 or len(unique_w) != 4:
        raise AssertionError("unexpected exhaustive A6 root-basis classification")
    if len(interval_histograms) != 1:
        raise AssertionError("qualifying A6 realizations have different interval profiles")

    return {
        "name": "tilted_A6_crossing_projective_tail",
        "coxeter_type": "A6",
        "presentation": config,
        "tilted_type_certificate": (
            "Assem type-A criterion: tree; two crossed quadratic zero-relations "
            "at the unique four-valent vertex; the extra arrow extends an outer arm"
        ),
        "non_self_opposite_certificate": (
            "the central vertex is uniquely four-valent and its unique non-leaf arm "
            "is oriented star->1->0; in the opposite that arm is 0->1->star, so no "
            "bound-quiver isomorphism can identify them"
        ),
        "representation_finite_certificate": old["representation_finite_certificate"],
        "n_indec": len(dimensions),
        "dimension_vectors_qpa": [list(vector) for vector in dimensions],
        "tits_gram": gram,
        "tits_gram_determinant": determinant(gram),
        "positive_A6_gram_bases_exhausted": len(bases),
        "inversion_set_embeddings": len(qualifying),
        "non_inversion_root_set_embeddings": non_inversion_count,
        "unique_inversion_elements_one_line": unique_w,
        "qualifying_embeddings": qualifying,
        "q_profile": old["quotient_profile"],
        "missing_profile": list(next(iter(interval_histograms))),
        "bruhat_interval_size": old["closed_set_count"],
        "reverse_q_equals_bruhat_for_every_inversion_embedding": True,
        "provenance": "one_point_extension_amplifier_probe plus fresh exact QPA root enumeration",
    }


def markdown(payload: dict) -> str:
    lines = [
        "# Tilted-window Bruhat-profile battery",
        "",
        "Date: 2026-07-12",
        "",
        "Command:",
        "",
        "```text",
        "bash tools/uv-run python experiments/incidence-op/tilted_bruhat_profile_battery.py",
        "```",
        "",
        "Conventions: right modules over `GF(2)`; quotient closure uses quotients",
        "of direct sums. The Q profile grades selected indecomposables, while the",
        "Bruhat interval grades the complementary missing set.",
        "",
        "| case | type | indec. | Q-closed / `[e,w]` | result |",
        "|---|---:|---:|---:|---|",
    ]
    for row in payload["rows"]:
        lines.append(
            f"| `{row['name']}` | `{row['coxeter_type']}` | {row['n_indec']} | "
            f"{row['bruhat_interval_size']:,} | reverse Q = Bruhat |"
        )
    tail = payload["rows"][-1]
    lines += [
        "",
        "The first two rows reverify existing statewise sorting certificates. The",
        "independent row is the non-palindromic crossing projective-tail algebra,",
        "which is not isomorphic to its opposite (the unique length-two arm points",
        "toward the uniquely four-valent central vertex, and reverses in the opposite),",
        "and has profile",
        "",
        "```text",
        str(tail["q_profile"]),
        "```",
        "",
        "Its Tits Gram matrix has determinant `7`. Exhaustive positive-root-basis",
        f"search finds `{tail['positive_A6_gram_bases_exhausted']}` A6 bases. Exactly "
        f"`{tail['inversion_set_embeddings']}` send all 18 module roots to an inversion",
        "set, giving four distinct Weyl-group elements:",
        "",
        "```text",
        ", ".join(tail["unique_inversion_elements_one_line"]),
        "```",
        "",
        "Every one has a principal Bruhat interval of size `3,120`, and every",
        "coefficient of its length histogram is the reverse of the Q profile.",
        "The remaining four positive Gram embeddings do not give inversion sets;",
        "thus the inversion-set hypothesis is genuinely tested rather than inferred",
        "from the Tits form.",
        "",
        "No aggregate counterexample occurs in this fixed battery.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    sorting_source = json.loads(SORTING_SOURCE.read_text())
    tail_source = json.loads(TAIL_SOURCE.read_text())
    rows = fixed_sorting_rows(sorting_source)
    rows.append(tilted_a6_tail_row(tail_source))
    payload = {
        "schema": "tilted_bruhat_profile_battery_v1",
        "date": "2026-07-12",
        "command": "bash tools/uv-run python experiments/incidence-op/tilted_bruhat_profile_battery.py",
        "scope": "three fixed tilted algebras; no algebra or Weyl-group census",
        "conventions": (
            "right modules over GF(2); Q grades selected indecomposables; "
            "Bruhat length grades missing indecomposables"
        ),
        "source_sha256": {
            str(SORTING_SOURCE.relative_to(REPO_ROOT)): sha256(SORTING_SOURCE),
            str(TAIL_SOURCE.relative_to(REPO_ROOT)): sha256(TAIL_SOURCE),
        },
        "statement": (
            "For every fixed row, R_Q(A;q)=sum_{u<=w} q^(|ind A|-length(u)); "
            "the tilted-A6 row passes for every positive-root embedding whose "
            "module-root set is an inversion set."
        ),
        "rows": rows,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_md.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n")
    args.out_md.write_text(markdown(payload))
    print(json.dumps({
        "rows": [
            {
                "name": row["name"],
                "n_indec": row["n_indec"],
                "interval_size": row["bruhat_interval_size"],
            }
            for row in rows
        ],
        "status": "PASS",
    }, indent=2))


if __name__ == "__main__":
    main()
