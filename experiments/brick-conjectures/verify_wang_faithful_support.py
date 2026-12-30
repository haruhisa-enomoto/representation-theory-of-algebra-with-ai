"""Check the explicit faithful-support obstruction and its moving brick family.

The all-multiplicity and all-field assertions are proved in the linked note.
This program checks the displayed matrices over Q, F2 and F3 using QPA.
"""

import argparse
import json
from importlib.metadata import version
from pathlib import Path

import qpa


J = [[0, 1], [0, 0]]
OLD_ARROWS = [(str(i), str(i), f"t{i}") for i in range(1, 4)] + [
    (str(i), str(i + 1), f"c{i}") for i in range(1, 3)
]


def check_field(prime):
    field = qpa.Field.rational() if prime is None else qpa.Field.prime(prime)
    base = qpa.QuotientAlgebra.truncated(
        field, qpa.Quiver(["1", "2", "3"], OLD_ARROWS), 2
    )
    module = base.module_from_integer_matrices(
        [2, 2, 2], [(name, J) for _, _, name in OLD_ARROWS]
    )
    end_dimension = len(module.hom_basis_to(module))
    assert end_dimension == 4
    radical_maps = []
    for i in range(3):
        matrices = [
            [
                [field.element(x) for x in row]
                for row in (J if i == j else [[0, 0], [0, 0]])
            ]
            for j in range(3)
        ]
        radical_maps.append(module.homomorphism_to(module, matrices))
    image_dimensions = [f.image_module().dimension for f in radical_maps]
    product_dimensions = [
        f.compose(g).image_module().dimension
        for f in radical_maps
        for g in radical_maps
    ]
    assert image_dimensions == [1, 1, 1]
    assert product_dimensions == [0] * 9

    arrows = OLD_ARROWS + [("0", str(i), f"a{i}") for i in range(1, 4)]
    path_algebra = qpa.PathAlgebra(
        field, qpa.Quiver(["0", "1", "2", "3"], arrows)
    )
    relations = [
        path_algebra.generator(a) * path_algebra.generator(b)
        for _, target, a in OLD_ARROWS
        for source, _, b in OLD_ARROWS
        if target == source
    ]
    relations += [
        path_algebra.generator(f"a{i}") * path_algebra.generator(f"c{i}")
        - path_algebra.generator(f"a{i + 1}")
        * path_algebra.generator(f"t{i + 1}")
        for i in range(1, 3)
    ]
    extension = path_algebra.quotient(relations)
    assert base.dimension() == "8"
    assert extension.dimension() == "15"
    parameters = [1] if prime == 2 else [1, 2]
    modules = []
    presentations = []
    for parameter in parameters:
        matrices = {
            "t1": J,
            "t2": [[0]],
            "t3": J,
            "c1": [[0], [0]],
            "c2": [[0, 1]],
            "a1": [[1, 0], [0, 1]],
            "a2": [[0], [parameter]],
            "a3": [[0, 1], [parameter, 0]],
        }
        modules.append(
            extension.module_from_integer_matrices(
                [2, 2, 1, 2], list(matrices.items())
            )
        )
        presentations.append({"parameter": parameter, "matrices": matrices})
    hom_dimensions = [
        [len(source.hom_basis_to(target)) for target in modules]
        for source in modules
    ]
    assert hom_dimensions == [
        [int(i == j) for j in range(len(modules))] for i in range(len(modules))
    ]
    return {
        "field": "Q" if prime is None else f"GF({prime})",
        "base_dimension": 8,
        "extension_dimension": 15,
        "E_dimension_vector": [2, 2, 2],
        "E_arrow_matrices": {name: J for _, _, name in OLD_ARROWS},
        "E_end_dimension": end_dimension,
        "radical_map_image_dimensions": image_dimensions,
        "radical_product_image_dimensions": product_dimensions,
        "family_dimension_vector": [2, 2, 1, 2],
        "family_presentations": presentations,
        "family_hom_dimensions": hom_dimensions,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output", type=Path)
    group.add_argument("--verify", type=Path)
    args = parser.parse_args()
    record = {
        "engine": "Python QPA (Rust port)",
        "engine_version": version("qpa-rust"),
        "module_side": "right; row vectors; paths multiplied in traversal order",
        "scope": "Displayed finite matrix fixtures over Q, GF(2), GF(3)",
        "cases": [check_field(prime) for prime in [None, 2, 3]],
    }
    if args.verify:
        previous = json.loads(args.verify.read_text())
        # Engine versions are provenance, not certificate-compatibility gates.
        assert previous["cases"] == record["cases"], "Certificate mismatch"
        print(f"Verified {args.verify}: all three field fixtures passed")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2) + "\n")
        print(f"Wrote {args.output}: all three field fixtures passed")


if __name__ == "__main__":
    main()
