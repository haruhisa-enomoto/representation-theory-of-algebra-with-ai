#!/usr/bin/env python3
"""Verify three exact completion diagnostics for the Boundedness route.

All calculations use finitely generated right modules over GF(2).  The first
case identifies the v2 transport pair as a classical tilting module.  The
second checks the one-socle singular stretch, which creates a
projective-injective but first fails orthogonality in degree three.  The third
checks two universal-extension near misses in a balanced rank-three gendo
host; they pass degree one and fail degree two.
"""

from __future__ import annotations

import argparse
import json
import platform
from importlib.metadata import version

import qpa


M2_MATRICES = [
    [
        [0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 1],
        [0, 0, 0, 0, 0, 0],
    ],
    [[0, 0], [1, 0], [0, 1], [0, 1], [0, 0], [0, 0]],
    [[0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0]],
]


def dimension_vector(module: qpa.MatrixModule) -> list[int]:
    return list(module.dimension_vector)


def expect(label: str, actual: object, expected: object) -> None:
    if actual != expected:
        raise RuntimeError(f"{label}: {actual!r} != {expected!r}")


def build_v2_pair(*, singular_stretch: bool = False):
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver(
        ["v1", "v2"],
        [("v1", "v1", "a"), ("v1", "v2", "c"), ("v2", "v1", "d")],
    )
    parent = qpa.PathAlgebra(field, quiver)
    generators = {name: parent.generator(name) for name in "acd"}

    def word(letters: str):
        result = generators[letters[0]]
        for letter in letters[1:]:
            result = result * generators[letter]
        return result

    if singular_stretch:
        relations = [
            word("aa"),
            word("dc") - word("dac"),
            word("cdcdc"),
            word("dcdcd"),
        ]
    else:
        relations = [word("aa"), word("dcdc"), word("dc") - word("dac")]
    algebra = parent.quotient(relations)
    m1 = algebra.module_from_integer_matrices(
        [2, 0], [("a", [[0, 1], [0, 0]])]
    )
    m2 = algebra.module_from_integer_matrices(
        [6, 2], list(zip(("a", "c", "d"), M2_MATRICES))
    )
    return algebra, m1, m2


def ext_profile(
    source: qpa.MatrixModule, target: qpa.MatrixModule, depth: int
) -> list[int]:
    values: list[int] = []
    current = source
    for _ in range(depth):
        values.append(current.ext1(target).dimension)
        current = current.first_syzygy()
    return values


def verify_tilting_pair() -> dict[str, object]:
    algebra, m1, m2 = build_v2_pair()
    expect("v2 algebra dimension", int(algebra.dimension()), 20)
    expect(
        "v2 projectives",
        [dimension_vector(module) for module in algebra.indecomposable_projectives()],
        [[10, 4], [4, 2]],
    )
    expect("pd(M1),pd(M2)", [m1.projective_dimension(20), m2.projective_dimension(20)], [1, 1])
    expect("id(M1),id(M2)", [m1.injective_dimension(20), m2.injective_dimension(20)], [1, 1])
    expect(
        "v2 syzygies",
        [
            sorted(dimension_vector(piece) for piece in m1.first_syzygy().decompose()),
            sorted(dimension_vector(piece) for piece in m2.first_syzygy().decompose()),
        ],
        [[[4, 2], [4, 2]], [[4, 2]]],
    )
    ext_one = [
        [left.ext1(right).dimension for right in (m1, m2)]
        for left in (m1, m2)
    ]
    expect("v2 Ext1 matrix", ext_one, [[0, 0], [0, 0]])
    total = qpa.MatrixModule.direct_sum([m1, m2])
    if total is None or total.tilting(10) is None:
        raise RuntimeError("M1 direct-sum M2 was not recognized as tilting")
    endomorphism = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [m1, m2], 100
    )
    if endomorphism.relations_may_be_incomplete:
        raise RuntimeError("incomplete relation presentation for End(M1+M2)")
    end_algebra = endomorphism.algebra.quotient_algebra
    if end_algebra is None:
        raise RuntimeError("missing quotient presentation for End(M1+M2)")
    expect("End(M1+M2) dimension", int(end_algebra.dimension()), 10)
    return {
        "host_dimension": 20,
        "module_dimension_vectors": [[2, 0], [6, 2]],
        "projective_dimensions": [1, 1],
        "injective_dimensions": [1, 1],
        "ext1_matrix": ext_one,
        "tilting": True,
        "endomorphism_algebra_dimension": 10,
    }


def verify_singular_stretch() -> dict[str, object]:
    algebra, m1, m2 = build_v2_pair(singular_stretch=True)
    expect("singular-stretch dimension", int(algebra.dimension()), 21)
    projectives = algebra.indecomposable_projectives()
    expect(
        "singular-stretch projectives",
        [dimension_vector(module) for module in projectives],
        [[10, 4], [4, 3]],
    )
    expect(
        "singular-stretch projective-injective flags",
        [module.is_injective for module in projectives],
        [False, True],
    )
    omega_m1 = m1.first_syzygy()
    omega_m2 = m2.first_syzygy()
    expect(
        "singular-stretch syzygies",
        [
            sorted(dimension_vector(piece) for piece in omega_m1.decompose()),
            sorted(dimension_vector(piece) for piece in omega_m2.decompose()),
        ],
        [[[4, 2], [4, 2]], [[4, 2]]],
    )
    n_module = omega_m2.decompose()[0]
    expect("Omega(N)", dimension_vector(n_module.first_syzygy()), [0, 1])
    profiles = {
        "M1_to_M1": ext_profile(m1, m1, 4),
        "M1_to_M2": ext_profile(m1, m2, 4),
        "M2_to_M1": ext_profile(m2, m1, 4),
        "M2_to_M2": ext_profile(m2, m2, 4),
    }
    expect(
        "singular-stretch Ext profiles",
        profiles,
        {
            "M1_to_M1": [0, 0, 4, 4],
            "M1_to_M2": [0, 0, 2, 2],
            "M2_to_M1": [0, 0, 2, 2],
            "M2_to_M2": [0, 0, 1, 1],
        },
    )
    expect("Ext1(N,N)", n_module.ext1(n_module).dimension, 0)
    expect("Ext2(N,N)", n_module.first_syzygy().ext1(n_module).dimension, 1)
    return {
        "host_dimension": 21,
        "projective_injective_flags": [False, True],
        "ext_profiles_degrees_1_through_4": profiles,
        "first_failure_degree": 3,
        "ext_N_N_degrees_1_and_2": [0, 1],
    }


def linear_combination(maps, mask: int):
    selected = [mapping for index, mapping in enumerate(maps) if mask & (1 << index)]
    if not selected:
        raise ValueError("mask must select a nonzero cocycle")
    result = selected[0]
    for mapping in selected[1:]:
        result = result.add(mapping)
    return result


def direct_sum_map(maps):
    target = qpa.MatrixModule.direct_sum([mapping.range for mapping in maps])
    if target is None:
        raise RuntimeError("failed to form the direct-sum target")
    inclusions = target.direct_sum_inclusions()
    terms = [mapping.compose(inclusion) for mapping, inclusion in zip(maps, inclusions)]
    result = terms[0]
    for term in terms[1:]:
        result = result.add(term)
    return result


def extension_middle_piece(ext, masks: list[int], wanted: list[int]):
    cocycles = [linear_combination(ext.basis, mask) for mask in masks]
    pushout = ext.syzygy_inclusion.push_out_with(direct_sum_map(cocycles))
    if pushout is None:
        raise RuntimeError(f"pushout failed for masks {masks}")
    for piece in pushout[0].range.decompose():
        if dimension_vector(piece) == wanted:
            return piece
    raise RuntimeError(f"no extension summand of dimension vector {wanted}")


def verify_rank_three_gendo() -> dict[str, object]:
    _, m1, m2 = build_v2_pair()
    endomorphism = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [m1, m2], 100
    )
    if endomorphism.relations_may_be_incomplete:
        raise RuntimeError("incomplete tilting endomorphism presentation")
    end_algebra = endomorphism.algebra.quotient_algebra
    if end_algebra is None:
        raise RuntimeError("missing tilting endomorphism quotient")
    expect("tilting endomorphism dimension", int(end_algebra.dimension()), 10)
    trivial = qpa.QuiverAlgebra.from_quotient_algebra(end_algebra).trivial_extension()
    symmetric = trivial.quotient_algebra
    if symmetric is None:
        raise RuntimeError("missing trivial-extension quotient")
    expect("trivial-extension dimension", int(symmetric.dimension()), 20)
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(
        [*symmetric.indecomposable_projectives(), symmetric.simple_modules()[0]],
        200,
    )
    if converted.relations_may_be_incomplete:
        raise RuntimeError("incomplete rank-three gendo presentation")
    host = converted.algebra.quotient_algebra
    if host is None:
        raise RuntimeError("missing rank-three gendo quotient")
    expect("rank-three host dimension", int(host.dimension()), 23)
    projectives = host.indecomposable_projectives()
    expect(
        "rank-three projectives",
        [dimension_vector(module) for module in projectives],
        [[4, 4, 1], [4, 8, 0], [1, 0, 1]],
    )
    expect(
        "rank-three projective-injective flags",
        [module.is_injective for module in projectives],
        [True, True, False],
    )
    simple_three = host.simple_modules()[2]
    x_module = simple_three.d_tr()
    y_module = simple_three.tr_d()
    expect("X,Y dimension vectors", [dimension_vector(x_module), dimension_vector(y_module)], [[3, 4, 0], [3, 4, 0]])
    expect("pd(Y)", y_module.projective_dimension(10), 1)
    expect("Omega(Y)", dimension_vector(y_module.first_syzygy()), [1, 0, 1])
    tilting_baseline = qpa.MatrixModule.direct_sum([projectives[0], projectives[1], y_module])
    if tilting_baseline is None or tilting_baseline.tilting(10) is None:
        raise RuntimeError("P1 direct-sum P2 direct-sum Y is not tilting")
    expect("X self profile", ext_profile(x_module, x_module, 5), [0] * 5)
    expect("Y self profile", ext_profile(y_module, y_module, 5), [0] * 5)
    expect("Y to X profile", ext_profile(y_module, x_module, 5), [0] * 5)
    ext = x_module.ext1(y_module)
    expect("Ext1(X,Y)", ext.dimension, 3)

    z_small = extension_middle_piece(ext, [1, 2], [5, 6, 0])
    z_large = extension_middle_piece(ext, [3, 4], [7, 10, 0])
    witnesses = []
    for label, module, expected_self, expected_to_y in (
        ("small", z_small, [0, 3], [0, 2]),
        ("large", z_large, [0, 7], [0, 4]),
    ):
        self_profile = ext_profile(module, module, 2)
        to_y = ext_profile(module, y_module, 2)
        y_to = ext_profile(y_module, module, 5)
        expect(f"{label} self profile", self_profile, expected_self)
        expect(f"{label} to Y profile", to_y, expected_to_y)
        expect(f"Y to {label} profile", y_to, [0] * 5)
        witnesses.append(
            {
                "label": label,
                "dimension_vector": dimension_vector(module),
                "self_ext_degrees_1_and_2": self_profile,
                "ext_to_Y_degrees_1_and_2": to_y,
                "ext_from_Y_degrees_1_through_5": y_to,
            }
        )
    return {
        "host_dimension": 23,
        "projective_injective_flags": [True, True, False],
        "Y_projective_dimension": 1,
        "tilting_baseline": "P1 direct-sum P2 direct-sum Y",
        "Y_self_ext_degrees_1_through_5": [0] * 5,
        "universal_extension_near_misses": witnesses,
        "first_failure_degree": 2,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--case", choices=("tilting", "singular", "gendo", "all"), default="all"
    )
    args = parser.parse_args()
    verifiers = {
        "tilting": verify_tilting_pair,
        "singular": verify_singular_stretch,
        "gendo": verify_rank_three_gendo,
    }
    selected = tuple(verifiers) if args.case == "all" else (args.case,)
    payload = {
        "schema_version": 1,
        "engine": {
            "name": "qpa Python binding to the source-faithful Rust QPA port",
            "package": "qpa-rust",
            "version": version("qpa-rust"),
            "python": platform.python_version(),
        },
        "conventions": {
            "field": "GF(2)",
            "module_side": "right",
            "path_products": "left to right",
        },
        "cases": {case: verifiers[case]() for case in selected},
        "verified": True,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
