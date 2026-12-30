"""Verify the finite module and Cartan calculations for the marked 336-dimensional algebra.

Run from the repository root with uv. The input is the parent certificate's
rational quiver presentation. The JSON certificate is written to stdout.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
from collections import Counter
from importlib.metadata import version
from pathlib import Path

import qpa
import sympy
from subcat.paths import REPO_ROOT
from subcat.qpa_lattice import hom_matrix


PARENT_INPUT = Path(
    "data/openai-homological-counterexample-audit/gamma336-verification.json"
)
LABELS = [
    "P0",
    "P1",
    "P2",
    "P3",
    "P4",
    "I0",
    "I1",
    "tau_W",
    "E_W",
    "S4",
    "tau_S4",
    "E_S4",
]


def build_algebra(presentation):
    """Use the order and rational coefficients of the stored traversal presentation."""
    field = qpa.Field.rational()
    quiver = qpa.Quiver(
        [str(vertex) for vertex in presentation["vertices"]],
        [tuple(arrow) for arrow in presentation["arrows"]],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    relations = []
    for terms in presentation["relations"]:
        relation = path_algebra.zero()
        for coefficient, word in terms:
            path = path_algebra.element(quiver.path(word))
            relation += path.scale_left(field.element(coefficient))
        relations.append(relation)
    return path_algebra.quotient(relations)


def graded_corner(algebra):
    """Count normal paths by source, target and length in the corner on 0 and 1."""
    counts = Counter()
    for basis_element in algebra.canonical_basis():
        path = basis_element.leading_monomial
        counts[int(str(path.source)), int(str(path.target)), path.length] += 1
    z = sympy.Symbol("z")
    cartan = [
        [
            sum(
                count * z**length
                for (i, j, length), count in counts.items()
                if (i, j) == (row, column)
            )
            for column in (0, 1)
        ]
        for row in (0, 1)
    ]
    divisor = 1 + 2 * z**2
    assert cartan == [[divisor, 2 * z], [5 * z + 10 * z**3, 1 + 12 * z**2]]
    assert all(sympy.rem(row[0], divisor, z) == 0 for row in cartan)

    # The first coordinate of the dual row at i is C[0,i](z^-1).
    # Multiplying by the smallest power clearing its negative exponents
    # preserves divisibility by 1+2z^2 in the Laurent ring.
    remainders = []
    for entry in cartan[0]:
        reciprocal = sympy.expand(z ** sympy.degree(entry, z) * entry.subs(z, 1 / z))
        remainders.append(sympy.rem(reciprocal, divisor, z))
    assert remainders == [sympy.Rational(3, 2), 2]
    return {
        "projective_rows_by_path_length": [
            [str(entry) for entry in row] for row in cartan
        ],
        "common_divisor_of_first_projective_coordinates": str(divisor),
        "dual_first_coordinate_remainders_after_clearing_powers_of_z": list(
            map(str, remainders)
        ),
    }


def hom_dimension(source, target):
    return len(source.hom_basis_to(target))


def sole_nonsplit_extension(quotient, submodule):
    """Push out the minimal syzygy along the unique nonzero basis class."""
    classes = quotient.ext1(submodule)
    assert classes.dimension == len(classes.basis) == 1
    inclusion, _ = classes.syzygy_inclusion.push_out_with(classes.basis[0])
    assert inclusion.is_injective
    assert inclusion.cokernel().isomorphic_to(quotient)
    return inclusion.range


def terminal_modules(algebra, projectives):
    """Follow the four arrows s_i in the minimal resolution of N_0."""
    successive_cokernels = []
    previous = projectives[0]
    for i, projective in enumerate(projectives[1:]):
        (generator,) = projective.minimal_generating_set()
        image_generator = generator.act_by(algebra.generator(f"s{i}"))
        inclusion = projective.subrepresentation_inclusion([image_generator])
        assert inclusion.source.isomorphic_to(previous)
        previous = inclusion.cokernel()
        successive_cokernels.append(previous)
    w, x, _, n0 = successive_cokernels
    assert n0.dimension_vector == [1, 4, 6, 4, 1]
    assert w.dimension_vector == [12, 11, 2, 0, 0]
    assert x.dimension_vector == [18, 24, 11, 2, 0]
    assert w.top().dimension_vector == [0, 1, 0, 0, 0]
    assert x.top().dimension_vector == [0, 0, 1, 0, 0]
    assert w.first_syzygy().isomorphic_to(projectives[0]) and not w.is_projective
    assert x.first_syzygy().isomorphic_to(w)

    first_cosyzygy = w.injective_envelope().cokernel()
    tau = w.transpose().dual()
    injection, surjection = w.almost_split_sequence()
    middle = injection.range
    assert injection.source.isomorphic_to(tau)
    assert injection.short_exact_sequence_with(surjection).is_short_exact_sequence
    assert tau.dimension_vector == [3, 12, 18, 12, 3]
    assert middle.dimension_vector == [15, 23, 20, 12, 3]
    socle = w.socle().dimension_vector
    next_socle = first_cosyzygy.socle().dimension_vector
    assert socle == [8, 0, 0, 0, 0] and next_socle == [0, 30, 0, 0, 0]
    assert first_cosyzygy.dimension_vector == [12, 109, 238, 240, 104]
    end_dimensions = [hom_dimension(w, w), hom_dimension(tau, tau)]
    assert end_dimensions == [9, 1]
    return (
        w,
        x,
        tau,
        middle,
        {
            "arrow_order": ["s0", "s1", "s2", "s3"],
            "successive_cokernel_vectors_ending_at_N0": [
                m.dimension_vector for m in successive_cokernels
            ],
            "W_top": w.top().dimension_vector,
            "W_first_syzygy_projective_label": 0,
            "W_socle": socle,
            "W_first_cosyzygy": first_cosyzygy.dimension_vector,
            "W_first_cosyzygy_socle": next_socle,
            "tau_W": tau.dimension_vector,
            "E_W": middle.dimension_vector,
            "End_W_and_End_tau_W_dimensions": end_dimensions,
        },
    )


def simple_mesh(simple, injectives):
    """Construct the AR extension ending at S4 and check its middle is indecomposable."""
    tau = simple.transpose().dual()
    middle = sole_nonsplit_extension(simple, tau)
    assert tau.dimension_vector == [0, 0, 10, 63, 72]
    assert middle.dimension_vector == [0, 0, 10, 63, 73]
    socles = [m.socle().dimension_vector for m in (tau, middle)]
    tops = [m.top().dimension_vector for m in (tau, middle)]
    assert socles == [[0, 0, 0, 5, 0]] * 2
    assert tops == [[0, 0, 0, 0, 48], [0, 0, 0, 0, 49]]

    quotient = injectives[4].socle_inclusion().cokernel()
    assert middle.injective_envelope().cokernel().isomorphic_to(quotient)
    assert quotient.dimension_vector == [0, 0, 0, 2, 2]
    quotient_end = hom_dimension(quotient, quotient)
    socle_inclusion = injectives[3].socle_inclusion()
    maps = injectives[3].hom_basis_to(middle)
    nonzero_on_socle = sum(
        not socle_inclusion.compose(morphism).is_zero for morphism in maps
    )
    assert (quotient_end, len(maps), nonzero_on_socle) == (1, 60, 0)
    return (
        tau,
        middle,
        {
            "Ext1_S4_tau_S4_dimension": 1,
            "tau_S4_and_E_S4_dimension_vectors": [
                tau.dimension_vector,
                middle.dimension_vector,
            ],
            "tops": tops,
            "socles": socles,
            "E_S4_first_cosyzygy_is_I4_mod_S4": True,
            "first_cosyzygy_vector": quotient.dimension_vector,
            "first_cosyzygy_endomorphism_dimension": quotient_end,
            "Hom_I3_E_S4_dimension": len(maps),
            "basis_maps_nonzero_on_socle_I3": nonzero_on_socle,
        },
    )


def marked_corners(modules):
    """Use dimensions at actual idempotents, including for the Cartan lattice test."""
    table = hom_matrix(modules)
    dimensions = [sum(sum(row[:n]) for row in table[:n]) for n in (9, 10, 12)]
    assert dimensions == [882, 916, 3345]

    # First corner consists of I0 and I1, second corner of S4, tau S4, E(S4).
    initial_outside = [0, 1, 2, 3, 4, 7, 8]
    assert all(table[i][j] == 0 for i in (5, 6) for j in initial_outside)
    assert [[table[i][j] for j in (5, 6)] for i in (5, 6)] == [[3, 15], [2, 13]]
    assert [table[i][9] for i in (5, 6)] == [8, 20]
    assert all(table[i][j] == 0 for i in (9, 10, 11) for j in range(9))

    injective_rows = sympy.Matrix([row[9:] for row in table[9:]])
    projective_rows = injective_rows.T
    assert projective_rows.tolist() == [[1, 48, 49], [0, 243, 242], [0, 291, 291]]
    # Each coordinate row of R solves R * projective_rows = injective_rows.
    coordinates = injective_rows * projective_rows.inv()
    assert coordinates.tolist() == [
        [1, 1, -1],
        [48, 0, -sympy.Rational(687, 97)],
        [49, 0, -sympy.Rational(2110, 291)],
    ]
    return {
        "labels": LABELS,
        "hom_dimensions_source_by_target": table,
        "endomorphism_ring_dimensions_for_prefixes_9_10_12": dimensions,
        "simple_quotient_restriction_at_I0_I1": [table[5][9], table[6][9]],
        "simple_mesh_corner_projective_rows": [
            list(map(int, row)) for row in projective_rows.tolist()
        ],
        "simple_mesh_corner_injective_rows": [
            list(map(int, row)) for row in injective_rows.tolist()
        ],
        "injective_rows_in_projective_basis": [
            [str(value) for value in row] for row in coordinates.tolist()
        ],
    }


def mixed_bridge(w, x, projectives, injectives, simples, mesh):
    """Test the ordinary nonzero extension by L=I0/S0 and its restrictions."""
    submodule = injectives[0].socle_inclusion().cokernel()
    bridge = sole_nonsplit_extension(x, submodule)
    assert submodule.dimension_vector == [2, 15, 30, 30, 13]
    assert bridge.dimension_vector == [20, 39, 41, 32, 13]
    restriction_targets = [simples[0], injectives[0], submodule, x, bridge]
    restrictions = [
        [hom_dimension(i, y) for i in injectives[:2]] for y in restriction_targets
    ]
    assert restrictions == [[0, 0], [3, 2], [3, 2], [0, 0], [3, 2]]
    outgoing = [hom_dimension(bridge, p) for p in projectives]
    incoming = [hom_dimension(m, bridge) for m in mesh]
    assert outgoing == [0, 0, 2, 11, 12] and incoming == [0, 0, 0]
    ext_dimensions = [w.ext1_dimension(simples[0]), w.ext1_dimension(w)]
    assert ext_dimensions == [1, 10]
    return {
        "X_dimension_vector": x.dimension_vector,
        "I0_mod_S0_dimension_vector": submodule.dimension_vector,
        "Ext1_X_I0_mod_S0_dimension": 1,
        "U_dimension_vector": bridge.dimension_vector,
        "Ext1_W_S0_and_Ext1_W_W": ext_dimensions,
        "Hom_from_I0_I1_to_S0_I0_L_X_U_target_by_source": restrictions,
        "Hom_from_U_into_P0_through_P4": outgoing,
        "Hom_from_S4_tau_S4_E_S4_into_U": incoming,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=REPO_ROOT / PARENT_INPUT)
    args = parser.parse_args()
    raw = args.input.read_bytes()
    presentation = json.loads(raw)
    assert presentation["field"] == "Q" and presentation["vertices"] == list(range(5))
    algebra = build_algebra(presentation)
    assert int(algebra.dimension()) == presentation["dimension"] == 336
    projectives = algebra.indecomposable_projectives()
    injectives = algebra.indecomposable_injectives()
    simples = algebra.simple_modules()
    assert [p.dimension_vector for p in projectives] == presentation["cartan_matrix"]

    w, x, tau_w, middle_w, terminal = terminal_modules(algebra, projectives)
    tau_s, middle_s, simple = simple_mesh(simples[4], injectives)
    mesh = [simples[4], tau_s, middle_s]
    marks = [*projectives, *injectives[:2], tau_w, middle_w, *mesh]
    certificate = {
        "scope": "Rational module, Ext, Hom, and Cartan calculations on the specified 336-dimensional input.",
        "convention": "Right modules over the stored QPA traversal presentation. Hom rows index sources.",
        "backend": "qpa-rust",
        "version": version("qpa-rust"),
        "python": platform.python_version(),
        "sympy": sympy.__version__,
        "subcat": version("subcat"),
        "input": str(args.input.resolve().relative_to(REPO_ROOT, walk_up=True)),
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "field": "Q",
        "parent_right_projective_rows": presentation["cartan_matrix"],
        "old_graded_corner": graded_corner(algebra),
        "penultimate_module": terminal,
        "simple_mesh": simple,
        "marked_endomorphism_algebras": marked_corners(marks),
        "mixed_bridge": mixed_bridge(w, x, projectives, injectives, simples, mesh),
    }
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()
