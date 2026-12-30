"""Compute exact determinants for reverse X/T on all 50 private satellites."""
import json
from pathlib import Path
from runpy import run_path

from sympy import Matrix, diag, eye, kronecker_product


def main():
    directory = Path(__file__).resolve().parent
    known = run_path(str(directory / "verify_crossed_165_euler.py"))

    def read(name):
        return json.loads((directory / name).read_text())

    shape = read("balanced_165_profile.json")
    private = known["private_sites"](shape, 165)
    raw = known["packet_and_external_pairs"]()
    packet = eye(3) + 2 * raw[:3, :3]
    reduced_pairs = raw[3:, 3:] - 2 * raw[3:, :3] * packet.inv() * raw[:3, 3:]
    euler = kronecker_product(reduced_pairs, eye(5))
    answer = {}
    for label, filename, brick_exits in (
        ("38 regular exits", "crossed_165_euler_profile.json", shape["private_third_old_uppers"]),
        ("sink only", "sink_only_165_profile.json", []),
    ):
        witness = read(filename)
        physical = known["old_incidence"](shape, Matrix(witness["J"]))
        entry, exits, _ = known["private_transfers"](
            private, brick_exits, witness["private_sink_exits"]
        )
        for column, (i, j) in enumerate(
            arc for arc, sites in private.items() for _ in sites
        ):
            # X/T has the same dimension vector as the old source projective.
            for leaf in (known["L4"], known["L5"]):
                entry[known["slot"](leaf, j), column] += 1
            entry[known["slot"](known["PROJECTIVE"], j), column] -= 1
        effective = physical - entry * exits
        small = eye(30) + euler * effective
        raw_matrix = eye(45) + kronecker_product(raw, eye(5)) * diag(2 * eye(15), effective)
        results = [known["determinant"](matrix) for matrix in (small, raw_matrix)]
        assert results[0] == results[1]
        answer[label] = dict(zip(("order30", "order45"), results))
    print(json.dumps(answer, indent=2))


if __name__ == "__main__":
    main()
