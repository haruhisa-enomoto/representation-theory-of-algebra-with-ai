"""Verify one exact-lifting obstruction, without repeating its discovery search.

All algebra and module operations use QPA. Python only serializes the witness
and tests the span of QPA-computed vectors over F_2.
"""

import argparse
import hashlib
import importlib.metadata
import json
import platform
from datetime import datetime
from pathlib import Path

import qpa

# Fixed discovery witness; --create-certificate regenerates the ignored input.
WITNESS = {
    "schema": 1,
    "field": 2,
    "algebra": "preprojective A5; right modules; row matrices",
    "modules": {
        "L": {
            "dimensions": [1, 2, 1, 0, 0],
            "arrows": {
                "a1": [[1, 0]],
                "a2": [[0], [1]],
                "b1": [[0], [1]],
                "b2": [[1, 0]],
            },
        },
        "M": {
            "dimensions": [2, 2, 2, 1, 0],
            "arrows": {
                "a1": [[0, 0], [1, 1]],
                "b1": [[1, 0], [1, 0]],
                "a2": [[1, 0], [0, 0]],
                "b2": [[0, 0], [1, 0]],
                "a3": [[0], [1]],
                "b3": [[1, 0]],
            },
        },
        "E": {
            "dimensions": [3, 4, 3, 1, 0],
            "arrows": {
                "a1": [[1, 0, 0, 0], [0, 0, 1, 0], [1, 0, 0, 0]],
                "a2": [[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0]],
                "a3": [[0], [0], [1]],
                "b1": [[0, 0, 0], [1, 0, 0], [0, 0, 0], [0, 0, 1]],
                "b2": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]],
                "b3": [[1, 1, 0]],
            },
        },
    },
    "maps": {
        "i": [[[1, 0, 0]], [[1, 0, 0, 0], [0, 1, 0, 0]], [[1, 0, 0]], [[0]], [[0]]],
        "p": [
            [[0, 0], [0, 1], [1, 0]],
            [[0, 0], [0, 0], [1, 1], [1, 0]],
            [[0, 0], [1, 0], [0, 1]],
            [[1]],
            [[0]],
        ],
        "rho": [[[0, 0], [1, 0]], [[0, 0], [0, 0]], [[0, 0], [0, 0]], [[0]], [[0]]],
    },
    "expected": {
        "algebra_dimension": 35,
        "hom_M_E_dimension": 4,
        "stable_End_M_dimension": 2,
        "stable_End_E_dimension": 6,
        "obstruction_image_rank": 3,
        "exact_lift": False,
    },
}


def preprojective():
    arrows = [(i, i + 1, f"a{i}") for i in range(1, 5)]
    arrows += [(i + 1, i, f"b{i}") for i in range(1, 5)]
    ring = qpa.PathAlgebra(qpa.Field.prime(2), qpa.Quiver.indexed(5, arrows))
    a = {i: ring.generator(f"a{i}") for i in range(1, 5)}
    b = {i: ring.generator(f"b{i}") for i in range(1, 5)}
    relations = [a[1] * b[1], b[4] * a[4]]
    relations += [b[i - 1] * a[i - 1] + a[i] * b[i] for i in range(2, 5)]
    return ring.quotient(relations)


def encode(value):
    if isinstance(value, list):
        return [encode(x) for x in value]
    return int(value.representative)


def bits(coordinates):
    return sum(int(x.representative) << i for i, x in enumerate(coordinates))


def span(vectors):
    result = {0}
    for vector in vectors:
        result.update([x ^ vector for x in result])
    return result


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--create-certificate", action="store_true")
    args = parser.parse_args()
    if args.create_certificate:
        check(
            not args.certificate.exists(),
            "Refusing to overwrite an existing certificate",
        )
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(WITNESS, indent=2) + "\n")
    raw = args.certificate.read_bytes()
    certificate = json.loads(raw)
    check(
        certificate["schema"] == 1 and certificate["field"] == 2, "Wrong schema/field"
    )
    algebra = preprojective()
    modules = {
        name: algebra.module_from_integer_matrices(
            record["dimensions"], list(record["arrows"].items())
        )
        for name, record in certificate["modules"].items()
    }
    left, middle, right = (modules[name] for name in ["L", "E", "M"])

    def hom(source, target, name):
        matrices = certificate["maps"][name]
        scalars = [
            [[algebra.field.element(x) for x in row] for row in matrix]
            for matrix in matrices
        ]
        return source.homomorphism_to(target, scalars)

    inclusion = hom(left, middle, "i")
    projection = hom(middle, right, "p")
    rho = hom(right, right, "rho")
    check(inclusion.is_injective, "i is not injective")
    check(projection.is_surjective, "p is not surjective")
    check(inclusion.compose(projection).is_zero, "p i is not zero")
    check(
        all(
            x + z == y
            for x, y, z in zip(
                left.dimension_vector, middle.dimension_vector, right.dimension_vector
            )
        ),
        "Wrong dimensions for exactness",
    )
    check(
        all(module.dimension_vector[4] == 0 for module in modules.values()),
        "Defect leaves mod Pi(A4)",
    )
    check(rho.compose(rho).is_zero, "rho is not square zero")

    # Every returned summand is too small to contain either twist-orbit module.
    summands = middle.decompose()
    omega = right.first_syzygy()
    for module in [left] + summands:
        for orbit in [right, omega]:
            check(
                any(
                    x < y
                    for x, y in zip(module.dimension_vector, orbit.dimension_vector)
                ),
                "Twist summand not excluded",
            )

    quotient_m = right.stable_endomorphism_quotient()
    quotient_e = middle.stable_endomorphism_quotient()
    rho_bits = bits(quotient_m.image(rho.endomorphism_matrix()).coordinates)
    check(rho_bits != 0, "rho is zero modulo Lambda-projectives")
    basis = right.hom_basis_to(middle)
    images = []
    for w in basis:
        wp = bits(
            quotient_e.image(projection.compose(w).endomorphism_matrix()).coordinates
        )
        pw = bits(
            quotient_m.image(w.compose(projection).endomorphism_matrix()).coordinates
        )
        images.append(wp | (pw << quotient_e.range.dimension))
    target = rho_bits << quotient_e.range.dimension
    image = span(images)
    observed = {
        "algebra_dimension": int(algebra.dimension()),
        "hom_M_E_dimension": len(basis),
        "stable_End_M_dimension": quotient_m.range.dimension,
        "stable_End_E_dimension": quotient_e.range.dimension,
        "obstruction_image_rank": len(image).bit_length() - 1,
        "exact_lift": target in image,
    }
    check(observed == certificate["expected"], f"Invariants differ: {observed}")
    check(target not in image, "The purported obstruction admits an exact lift")
    width = quotient_e.range.dimension + quotient_m.range.dimension
    separator = next(
        y
        for y in range(1 << width)
        if all((y & v).bit_count() % 2 == 0 for v in images)
        and (y & target).bit_count() % 2 == 1
    )

    # Cross-check without the stable-quotient coordinates: use ordinary maps
    # and separately adjoin all projective-factorizing endomorphisms.
    def raw_bits(morphism):
        return bits(
            [x for matrix in morphism.vertex_matrices for row in matrix for x in row]
        )

    raw_width_e = sum(
        len(row)
        for matrix in middle.zero_map_to(middle).vertex_matrices
        for row in matrix
    )
    factor_e = middle.hom_factoring_through_projectives_to(middle)
    factor_m = right.hom_factoring_through_projectives_to(right)
    raw_images = [
        raw_bits(projection.compose(w))
        | (raw_bits(w.compose(projection)) << raw_width_e)
        for w in basis
    ]
    raw_relations = [raw_bits(w) for w in factor_e]
    raw_relations += [raw_bits(w) << raw_width_e for w in factor_m]
    raw_target = raw_bits(rho) << raw_width_e
    check(
        raw_target not in span(raw_images + raw_relations),
        "Ordinary-map cross-check found a lift",
    )
    result = {
        "scope": "One specified SES over Pi(A5), F_2; no global embedding conclusion",
        "date": datetime.now().astimezone().isoformat(),
        "agent": "Codex",
        "python": platform.python_version(),
        "qpa_rust": importlib.metadata.version("qpa-rust"),
        "certificate_sha256": hashlib.sha256(raw).hexdigest(),
        "observed": observed,
        "middle_summand_dimensions": [m.dimension_vector for m in summands],
        "syzygy_M_dimensions": omega.dimension_vector,
        "image_vectors": images,
        "target_vector": target,
        "separating_functional": separator,
        "ordinary_map_check": {
            "images": raw_images,
            "projective_relations": raw_relations,
            "target": raw_target,
        },
        "Hom_M_E_basis": [encode(w.vertex_matrices) for w in basis],
        "projective_factoring_End_M_basis": [
            encode(w.vertex_matrices) for w in factor_m
        ],
        "projective_factoring_End_E_basis": [
            encode(w.vertex_matrices) for w in factor_e
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(
        json.dumps(
            {
                key: result[key]
                for key in [
                    "observed",
                    "image_vectors",
                    "target_vector",
                    "separating_functional",
                ]
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
