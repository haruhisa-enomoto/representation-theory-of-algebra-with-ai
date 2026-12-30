"""Check the marked dimensions of two successive Nakayama images on unmarked projectives."""

import hashlib
import json
from pathlib import Path


def left_product(row: list[int], matrix: list[list[int]]) -> list[int]:
    return [sum(a * b for a, b in zip(row, column, strict=True)) for column in zip(*matrix)]


def main() -> None:
    directory = Path("data/gorenstein-symmetry-counterexample")
    raw = (directory / "schurian-hosts.json").read_bytes()
    source_hash = hashlib.sha256(raw).hexdigest()
    assert source_hash == "ec7df158597a26b655f4d9d8641c56014594f300dedcb4a69dea1d83f5c143bb"
    record = json.loads(raw)["constructions"]["5376"]
    cartan = record["cartan"]
    assert len(cartan) == 41 and all(len(row) == 41 for row in cartan)
    assert record["vertices"][-1] == "marked" and record["field"] == "Q"
    transpose = [list(column) for column in zip(*cartan)]
    original = [row[:-1] for row in cartan]
    dual = [row[:-1] for row in transpose]
    first = transpose[-1][:-1]
    second = cartan[-1][:-1]

    # This integer covector evaluates the marked dimension of the first
    # Nakayama translate when applied to twenty times the original class.
    numerator = [
        -149, -201, -313, -145, -257, -68, 64, -4, 88, 0,
        -646, -686, -566, -626, -746, -1808, -1268, -1168, -1128, -1388,
        29, -35, 1, -3, -27, 44, -12, 32, -4, 0,
        18, -2, 58, -2, 38, 44, 4, 24, 44, 104, 0,
    ]
    denominator = 20
    assert left_product(numerator, dual) == [denominator * a for a in second]
    third_numerator = left_product(numerator, original)
    assert all(a % denominator == 0 for a in third_numerator)
    third = [a // denominator for a in third_numerator]

    # The first plus the third row is the second plus an unmarked Cartan row combination.
    combination = [
        4, 1, 4, 2, 1, 3, 1, 2, 4, 0, 2, 1, 0, 1, 4, 2, 1, 2, 1, 0,
        1, 1, 1, 2, 1, 0, 2, 1, 3, 0, 4, 0, 2, 2, 1, 1, 4, 2, 4, 0,
    ]
    old_part = left_product(combination, dual[:-1])
    assert all((a + c - b - v) % 5 == 0 for a, b, c, v in zip(first, second, third, old_part, strict=True))
    certificate = {
        "source_sha256": source_hash,
        "source_key": "constructions.5376.cartan",
        "algebra_field": "Q",
        "covector_numerator": numerator,
        "covector_denominator": denominator,
        "marked_dimension": first,
        "marked_dimension_after_nakayama": second,
        "marked_dimension_after_nakayama_twice": third,
        "unmarked_row_combination_modulo_5": combination,
        "coefficient_of_second_row_modulo_5": 1,
    }
    output = directory / "scalar-serre-row.json"
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(f"{output}  {hashlib.sha256(output.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
