"""Assemble all 395 representatives with explicit realizing algebra expressions.

Connected realizations inherit the checked QPA module certificates. Products
use idempotent corners of those certified examples and seven explicit
rank-three literature presentations. Every expression is over a variable
field k. The accompanying proof supplies the arbitrary-field conclusions.
"""

import argparse
from datetime import datetime
import hashlib
from importlib.metadata import version
from itertools import combinations, permutations
import json
from pathlib import Path
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import qpa
from lib.g_fan_algebra_data_qpa import peirce_generator_numbers
from lib.g_fan_geometry import block_sizes, canonical, coordinate_subfan, direct_product, normalize, transform
from lib.g_fan_source import PAIRS, read_numerical_table, transform_numerical_data


# Vertex-path presentations from AHIKM III, version 1, source table entries.
# Entries 43 and 48 are not string presentations; their g-convexity uses
# the paper's arbitrary-field realization theorem, not string transfer.
AUXILIARY = {
    11: (["01", "10", "00", "11"], ["010", "101", "001", "110", "000", "111"]),
    40: (["01", "10", "12", "21"], ["010", "101", "1210", "212"]),
    43: (["01", "12", "21", "20"], ["0120", "212", "201"]),
    46: (["01", "10", "12", "21"], ["010", "10121", "1210", "2101", "212"]),
    47: (["01", "10", "12", "21"], ["010", "1012", "1210", "212"]),
    48: (["01", "12", "21", "20"], ["0120", "1212", "2121", "201"]),
    51: (["01", "10", "12", "21"], ["010", "01210", "2101", "212"]),
}


def fan_of(row):
    return tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))


def symmetry_to(fan, target):
    rank = len(fan[0][0])
    for p in permutations(range(rank)):
        for sign in (1, -1):
            if transform(fan, p, sign) == target:
                return {"permutation": p, "sign": sign}
    raise AssertionError("No projective-coordinate symmetry")


def assemble():
    root = Path("data/g-fan-classification")
    match_path = root / "rank-four-realization-matches.json"
    products_path = root / "rank-four-products.json"
    matches = json.loads(match_path.read_text())
    products = json.loads(products_path.read_text())
    assert not matches["unrealized_connected_atlases"]
    assert matches["realized_family_connected"] == 307
    inputs = {match_path, products_path}
    for name, digest in matches["inputs"].items():
        p = Path(name)
        assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
        inputs.add(p)
    files = {}
    examples = {}
    flat_targets = {}
    for row in matches["classes"]:
        witness = row["realizations"][0]
        path = Path(witness["certificate"])
        if path not in files:
            files[path] = json.loads(path.read_text())
        algebra_row = files[path]["cases"][witness["case"]]
        actual_fan = fan_of(algebra_row)
        assert canonical(actual_fan) == canonical(fan_of(row))
        name = f"E{len(examples) + 1}"
        examples[name] = {"rank": 4, "arrows": algebra_row["arrows"],
                          "zero_paths": algebra_row["relations"],
                          "rays": actual_fan[0], "maximal_cones": actual_fan[1],
                          "evidence": {"kind": "module-certificate", "certificate": str(path),
                                       "case": witness["case"]}}
        flat_targets[row["target"]] = name

    source = Path("references/items/arxiv/2508.18678v1/source")
    table = read_numerical_table(source)
    source_fans = {r["source_table_number"]: fan_of(r) for r in products["rank_three_fans"]}
    for number, (arrows, relations) in AUXILIARY.items():
        arrows = [tuple(map(int, a)) for a in arrows]
        zero_paths = [tuple(map(int, a)) for a in relations]
        path = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
            [str(i) for i in range(3)], [(str(i), str(j), f"a{i}{j}") for i, j in arrows]))
        zero = []
        for word in zero_paths:
            element = path.generator(f"a{word[0]}{word[1]}")
            for i, j in zip(word[1:], word[2:]):
                element *= path.generator(f"a{i}{j}")
            zero.append(element)
        algebra = path.quotient(zero)
        lr = peirce_generator_numbers(algebra)
        data = tuple("".join(map(str, lr[i, j])) + str(int((i, j) in arrows)) for i, j in PAIRS)
        possible = {transform(source_fans[number], p, s)
                    for p in permutations(range(3)) for s in (1, -1)
                    if transform_numerical_data(table[number], p, s) == data}
        assert len(possible) == 1, (number, data, table[number])
        fan = possible.pop()
        source_file = next((source / "Tables/Figures_61alg_poly").glob(f"poly{number}v*.tex"))
        inputs.add(source_file)
        examples[f"L{number}"] = {"rank": 3, "arrows": arrows, "zero_paths": zero_paths,
                                  "rays": fan[0], "maximal_cones": fan[1],
                                  "evidence": {"kind": "proved/literature", "arxiv": "2508.18678v1",
                                               "source_table_number": number, "source": str(source_file),
                                               "generator_data_checked_over": "GF(5)", "numerical_data": data,
                                               "scope": "The source proves arbitrary-field g-convexity and the labelled fan/data correspondence; QPA checks the coordinate transport"}}

    # Collect all labelled two- and three-dimensional corner fans together
    # with literal corner/opposite expressions realizing them.
    factors = {2: {}, 3: {}}
    for name, example in examples.items():
        ambient = fan_of(example)
        for rank in (2, 3):
            for keep in combinations(range(example["rank"]), rank):
                section = coordinate_subfan(ambient, keep)
                for p in permutations(range(rank)):
                    for sign in (1, -1):
                        image = transform(section, p, sign)
                        factors[rank].setdefault(image, {"example": name,
                                                       "ordered_idempotents": tuple(keep[i] for i in p),
                                                       "opposite": sign == -1})
    assert len(factors[2]) == 16 and len(factors[3]) == 486
    one = normalize([(-1,), (1,)], [[(-1,)], [(1,)]])
    product_expressions = {}

    def add_product(left, left_expression, right, right_expression):
        raw = direct_product(left, right)
        key = canonical(raw)
        product_expressions.setdefault(key, ({"direct_product": [left_expression, right_expression]},
                                             symmetry_to(raw, key)))

    for fan, expression in factors[3].items():
        add_product(fan, expression, one, {"field": "k"})
    for fan, expression in factors[2].items():
        for other, other_expression in factors[2].items():
            add_product(fan, expression, other, other_expression)
    assert len(product_expressions) == 88
    expected_products = {canonical(fan_of(row)): row["number"] for row in products["classes"]}
    assert set(product_expressions) == set(expected_products)
    entries = {}
    for row in matches["classes"]:
        if row["kind"] != "connected":
            continue
        name = flat_targets[row["target"]]
        fan = fan_of(examples[name])
        key = canonical(fan)
        assert key not in entries
        entries[key] = {"kind": "connected", "atlas": row["atlas"],
                        "algebra": {"example": name}, "algebra_to_representative": symmetry_to(fan, key)}
    for key, (expression, symmetry) in product_expressions.items():
        assert key not in entries
        entries[key] = {"kind": "decomposable", "product_number": expected_products[key],
                        "algebra": expression, "algebra_to_representative": symmetry}
    assert len(entries) == 395
    classes = [{"number": i, **entries[fan], "rays": fan[0], "maximal_cones": fan[1],
                "block_sizes": block_sizes(fan)} for i, fan in enumerate(sorted(entries), 1)]
    return {"inputs": {str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(inputs)},
            "examples": examples, "classes": classes,
            "counts": {"classes": 395, "connected": 307, "decomposable": 88,
                       "labelled_rank_two_corner_fans": len(factors[2]),
                       "labelled_rank_three_corner_fans": len(factors[3])},
            "coordinate_bound": max(abs(v) for row in classes for ray in row["rays"] for v in ray)}


def verify_expressions(data):
    examples = data["examples"]

    def evaluate(expression):
        if "field" in expression:
            assert expression == {"field": "k"}
            return normalize([(-1,), (1,)], [[(-1,)], [(1,)]])
        if "direct_product" in expression:
            left, right = expression["direct_product"]
            return direct_product(evaluate(left), evaluate(right))
        example = examples[expression["example"]]
        fan = fan_of(example)
        if "ordered_idempotents" in expression:
            fan = coordinate_subfan(fan, expression["ordered_idempotents"])
        if expression.get("opposite"):
            fan = transform(fan, range(len(fan[0][0])), -1)
        return fan

    keys = set()
    for number, row in enumerate(data["classes"], 1):
        assert row["number"] == number
        raw = evaluate(row["algebra"])
        symmetry = row["algebra_to_representative"]
        fan = transform(raw, symmetry["permutation"], symmetry["sign"])
        assert fan == fan_of(row)
        assert fan not in keys and list(block_sizes(fan)) == row["block_sizes"]
        keys.add(fan)
    assert len(keys) == 395


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("generate", "verify"))
    parser.add_argument("certificate", type=Path)
    args = parser.parse_args()
    metadata = {"date": datetime.now().astimezone().isoformat(), "command": [sys.executable, *sys.argv],
                "python": platform.python_version(), "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                "status": "verified-computationally",
                "scope": "Exact complete list and algebra-expression transport; existing module and literature certificates supply the algebraic premises"}
    assembled = json.loads(json.dumps(assemble()))
    verify_expressions(assembled)
    if args.mode == "generate":
        result = {**metadata, **assembled}
        args.certificate.write_text(json.dumps(result, indent=2) + "\n")
    else:
        result = json.loads(args.certificate.read_text())
        assert all(result[k] == v for k, v in assembled.items())
        result = {**metadata, "certificate": str(args.certificate), "counts": assembled["counts"],
                  "coordinate_bound": assembled["coordinate_bound"], "algebra_expressions_verified": 395}
        args.certificate.with_name(args.certificate.stem + "-verification.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k not in ("classes", "examples", "inputs")}, indent=2))


if __name__ == "__main__":
    main()
