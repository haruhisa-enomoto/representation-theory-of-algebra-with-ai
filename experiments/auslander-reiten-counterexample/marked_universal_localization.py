"""Eliminate the entries of the rational marked projectives after five inversions."""

import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path


DATA = Path(__file__).resolve().parents[2] / "data" / "auslander-reiten-counterexample"
NORMALIZED = {
    "a8": [[1, 0], [0, 1]],
    "a12": [[1, 0]],
    "a13": [[0, 1]],
    "a16": [[1]],
    "a20": [[1]],
    "a24": [[1, None]],
}
CUT = {"a1", "a5", "a18", "a19"}


def accumulate(result, terms, factor=1):
    for word, coefficient in terms.items():
        value = result.get(word, 0) + factor * coefficient
        if value:
            result[word] = value
        else:
            result.pop(word, None)


def multiply(left, right):
    result = {}
    for prefix, c in left.items():
        for suffix, d in right.items():
            accumulate(result, {prefix + suffix: c * d})
    return result


def matrix_product(left, right):
    rows = []
    for row in left:
        entries = []
        for column in zip(*right):
            value = {}
            for a, b in zip(row, column):
                accumulate(value, multiply(a, b))
            entries.append(value)
        rows.append(entries)
    return rows


def equations(record, dimension):
    removed = CUT if dimension == 120 else set()
    sizes = record["marked_dimensions"]
    matrices, marks = {}, {}
    for arrow in record["arrows"]:
        name = arrow["name"]
        if name in removed:
            continue
        rows = []
        for i in range(sizes[arrow["source"]]):
            row = []
            for j in range(sizes[arrow["target"]]):
                value = NORMALIZED[name][i][j] if name in NORMALIZED else None
                actual = arrow["action"][i][j]
                if value is None:
                    variable = f"{name}_{i}_{j}"
                    marks[variable] = actual
                    row.append({(variable,): Fraction(1)})
                else:
                    assert actual == value
                    row.append({(): Fraction(value)} if value else {})
            rows.append(row)
        matrices[name] = rows

    result = []
    for relation in record["relations"]:
        terms = [(n, d, word) for n, d, word in relation if removed.isdisjoint(word)]
        if not terms:
            continue
        entries = {}
        for numerator, denominator, word in terms:
            matrix = matrices[word[0]]
            for generator in word[1:]:
                matrix = matrix_product(matrix, matrices[generator])
            for i, row in enumerate(matrix):
                for j, entry in enumerate(row):
                    accumulate(entries.setdefault((i, j), {}), entry, Fraction(numerator, denominator))
        result.extend(poly for poly in entries.values() if poly)
    return result, marks


def substitute(poly, variable, expression):
    result = {}
    for word, coefficient in poly.items():
        if variable not in word:
            accumulate(result, {word: coefficient})
            continue
        product = {(): coefficient}
        for letter in word:
            product = multiply(product, expression if letter == variable else {(letter,): 1})
        accumulate(result, product)
    return result


def verify(record, dimension):
    equations_left, marks = equations(record, dimension)
    initial_count = len(equations_left)
    variables = set(marks)
    history = []
    while variables:
        occurrences = Counter(g for poly in equations_left for word in poly for g in word)
        candidates = []
        for index, poly in enumerate(equations_left):
            for word in poly:
                if len(word) != 1:
                    continue
                x = word[0]
                if any(x in other for other in poly if len(other) > 1):
                    continue
                cost = max(map(len, poly)), len(poly), occurrences[x]
                candidates.append((cost, index, x))
        assert candidates, (dimension, sorted(variables))
        _, index, x = min(candidates)
        equation = equations_left.pop(index)
        expression = {word: -c / equation[(x,)] for word, c in equation.items() if word != (x,)}
        value = Fraction(0)
        for word, c in expression.items():
            for letter in word:
                c *= marks[letter]
            value += c
        assert value == marks[x]
        variables.remove(x)
        equations_left = [result for poly in equations_left if (result := substitute(poly, x, expression))]
        history.append({"variable": x, "value": [[str(c), list(w)] for w, c in sorted(expression.items())]})
    assert not equations_left
    return {"algebra_dimension": dimension, "equations": initial_count, "substitutions": history}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    record = json.loads((DATA / "arc-192-presentation.json").read_text())
    results = [verify(record, dimension) for dimension in (192, 120)]
    for row, expected in zip(results, ((192, 53), (134, 43))):
        counts = row["equations"], len(row["substitutions"])
        assert counts == expected
        print(f'{row["algebra_dimension"]} dimensions, {counts[0]} equations, {counts[1]} eliminated generators')
    if args.output:
        args.output.write_text(json.dumps({"field": "QQ", "results": results}, indent=2) + "\n")


if __name__ == "__main__":
    main()
