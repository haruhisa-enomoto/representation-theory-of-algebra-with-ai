"""Check the Cartan character of the paired scalar construction over F_5."""

import argparse
from hashlib import sha256
import json
from pathlib import Path


def product(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector, strict=True)) % 5 for row in matrix]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    base = Path("data/gorenstein-symmetry-counterexample")
    parser.add_argument("--cartan", type=Path, default=base / "schurian-hosts.json")
    parser.add_argument("--character", type=Path, default=base / "scalar-envelope-classes.json")
    parser.add_argument("--output", type=Path, help="Write the verified products to this JSON file")
    args = parser.parse_args()

    cartan_bytes = args.cartan.read_bytes()
    character_bytes = args.character.read_bytes()
    record = json.loads(cartan_bytes)["constructions"]["5376"]
    character = json.loads(character_bytes)
    labels = record["vertices"]
    assert labels == character["vertex_order"]
    assert labels == [f"{layer}{i}_{r}" for layer in "LU" for i in range(4) for r in range(5)] + ["marked"]
    assert character["input_record"] == "5376"
    assert sha256(cartan_bytes).hexdigest() == character["input_sha256"]
    size = len(labels)
    cartan = record["cartan"]
    assert len(cartan) == size and all(len(row) == size for row in cartan)
    transpose = list(zip(*cartan, strict=True))
    u = character["old_projective_character_mod_5"]
    lower = [v if label.startswith("L") else 0 for label, v in zip(labels, u, strict=True)]
    upper = [v if label.startswith("U") else 0 for label, v in zip(labels, u, strict=True)]
    difference = [(v - a) % 5 for a, v in zip(lower, upper, strict=True)]
    assert u == [a + v for a, v in zip(lower, upper, strict=True)]
    checks = {
        "C_times_u": product(cartan, u),
        "Ct_times_u": product(transpose, u),
        "C_times_lower": product(cartan, lower),
        "Ct_times_lower": product(transpose, lower),
        "C_times_upper": product(cartan, upper),
        "Ct_times_upper": product(transpose, upper),
        "C_times_difference": product(cartan, difference),
        "Ct_times_difference": product(transpose, difference),
    }
    expected = {
        "C_times_u": 0, "Ct_times_u": 1,
        "C_times_lower": 4, "Ct_times_lower": 3,
        "C_times_upper": 1, "Ct_times_upper": 3,
        "C_times_difference": 2, "Ct_times_difference": 0,
    }
    for key, value in expected.items():
        assert checks[key] == [0] * (size - 1) + [value], key

    if args.output:
        output = {
            "cartan_sha256": sha256(cartan_bytes).hexdigest(),
            "character_sha256": sha256(character_bytes).hexdigest(),
            "record": "5376",
            "modulus": 5,
            "labels": labels,
            "a_at_old_block": lower,
            "u_at_paired_block": u,
            "upper": upper,
            "difference_upper_minus_lower": difference,
            "products": checks,
            "value_on_p_supported_D_Lj": checks["Ct_times_u"][-1],
            "value_on_old_supported_jL": checks["C_times_lower"][-1],
        }
        args.output.write_text(json.dumps(output, indent=2) + "\n")
    print("Eight products verified modulo 5. The marked modules have values 1 and 4.")


if __name__ == "__main__":
    main()
