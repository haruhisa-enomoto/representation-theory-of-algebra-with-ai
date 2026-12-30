"""Controlled Galois-orbit profile probes for Conjecture OP.

This is a targeted descent experiment, not a census.  Its default mode studies
the quadratic finite-field forms obtained from a diagram involution together
with Frobenius on GF(4)/GF(2).  The mandatory controls are:

* hereditary D4 with two leaves interchanged (control);
* Aus(k(1 -> 2 <- 3)) with the two arms interchanged (first nonhereditary
  chiral-mesh target).

The folding hunt then tests six theoretically selected actions: the
simultaneous input/output swap of the acyclic crossing algebra, the arm swaps
of the two non-palindromic bowtie presentations, and the arm swap of the
commutative square, followed by the same symmetric-arm folds after attaching a
one-sided tail (`star_tail` and `commutative_square_tail`).  These are actual
presentation involutions, not a generic scan.

QPA enumerates the indecomposables over both GF(2) and GF(4), constructs the
semilinear twist of every module from its arrow matrices, and identifies the
twist in the enumeration.  The exact Fac/Sub Horn systems are then restricted
to invariant closed sets and graded by the number of selected module orbits.

The GF(4) endomorphism dimensions are also checked.  Dimension one for every
indecomposable is the computational hypothesis used by the accompanying
descent proof: stabilizer linearizations reduce to finite-field Hilbert 90 and
the surjectivity of the finite-field norm.

The optional ``--mode c3`` route instead studies GF(8)/GF(2): hereditary D4
triality is the mandatory implementation control, followed by one designed
nonhereditary C3-fan attachment to the non-palindromic crossing algebra.  The
three cross-interface composites are killed; without those relations the
attachment contains a representation-infinite affine-D4 convex subquiver.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from contextlib import contextmanager
from datetime import datetime
from itertools import product
from pathlib import Path
from typing import Iterator

import subcat.nonsb_op_test as oracle
import sympy as sp
from subcat.qpa_pipeline_lib import monomial_string_certificate, run_gap_program


REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCE_HORN_JSON = REPO_ROOT / "data/op-invariance/chiral_mesh_refutation_probe.json"
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/galois_orbit_profile_probe.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/galois_orbit_profile_probe.md"
DEFAULT_C3_JSON = REPO_ROOT / "data/op-invariance/galois_c3_fold_probe.json"
DEFAULT_C3_MD = REPO_ROOT / "results/op-invariance/galois_c3_fold_probe.md"
DEFAULT_MIXING_JSON = REPO_ROOT / "data/op-invariance/galois_relation_mixing_probe.json"
DEFAULT_MIXING_MD = REPO_ROOT / "results/op-invariance/galois_relation_mixing_probe.md"
DEFAULT_LIVE_FORK_JSON = REPO_ROOT / "data/op-invariance/galois_c2_live_fork_probe.json"
DEFAULT_LIVE_FORK_MD = REPO_ROOT / "results/op-invariance/galois_c2_live_fork_probe.md"


D4 = {
    "vertices": ["0", "1", "2", "3"],
    "arrows": [
        ("a", "0", "1"),
        ("b", "0", "2"),
        ("c", "0", "3"),
    ],
    "mono": [],
    "bi": [],
}

# QPA's presentation of Aus(k(1 -> 2 <- 3)).  The length-three zero relation
# is redundant, but is retained to agree exactly with the certified Horn run.
FORK_AUSLANDER = {
    "vertices": ["1", "2", "3", "4", "5", "6"],
    "arrows": [
        ("a1", "1", "5"),
        ("a2", "2", "1"),
        ("a3", "2", "3"),
        ("a4", "3", "5"),
        ("a5", "5", "4"),
        ("a6", "5", "6"),
    ],
    "mono": [["a1", "a6"], ["a4", "a5"], ["a2", "a1", "a5"]],
    "bi": [(["a2", "a1"], ["a3", "a4"])],
}

CROSSING = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ("a", "1", "0"),
        ("b", "2", "0"),
        ("c", "0", "3"),
        ("d", "0", "4"),
    ],
    "mono": [["a", "d"], ["b", "c"]],
    "bi": [],
}

BOWTIE_CYCLE = {
    "vertices": ["1", "2", "3"],
    "arrows": [
        ("a1", "1", "2"),
        ("a2", "1", "3"),
        ("a3", "2", "1"),
        ("a4", "3", "1"),
    ],
    "mono": [
        ["a1", "a3"],
        ["a2", "a4"],
        ["a3", "a1"],
        ["a4", "a2"],
    ],
    "bi": [],
}

BOWTIE_CROSS = {
    **BOWTIE_CYCLE,
    "mono": [
        ["a1", "a3"],
        ["a2", "a4"],
        ["a3", "a2"],
        ["a4", "a1"],
    ],
}

COMMUTATIVE_SQUARE = {
    "vertices": ["1", "2", "3", "4"],
    "arrows": [
        ("a", "1", "2"),
        ("b", "1", "3"),
        ("c", "2", "4"),
        ("d", "3", "4"),
    ],
    "mono": [],
    "bi": [(["a", "c"], ["b", "d"])],
}

STAR_TAIL = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ("a", "0", "1"),
        ("b", "0", "2"),
        ("c", "0", "3"),
        ("d", "1", "4"),
    ],
    "mono": [["a", "d"]],
    "bi": [],
}

COMMUTATIVE_SQUARE_TAIL = {
    "vertices": ["1", "2", "3", "4", "5"],
    "arrows": [
        ("a", "1", "2"),
        ("b", "1", "3"),
        ("c", "2", "4"),
        ("d", "3", "4"),
        ("e", "4", "5"),
    ],
    "mono": [],
    "bi": [(["a", "c"], ["b", "d"])],
}

# The non-palindromic crossing core is fixed pointwise.  A C3-fan is attached
# at its distinguished output vertex 3.  If the paths c*e_i are live, the
# convex subquiver on 0,3,5,6,7 is hereditary affine D4 and the algebra is
# representation-infinite.  Killing the full C3-orbit of those composites is
# therefore the minimal representation-finite design compatible with this
# attachment mechanism.
CROSSING_C3_SINK_FAN = {
    "vertices": ["0", "1", "2", "3", "4", "5", "6", "7"],
    "arrows": [
        ("a", "1", "0"),
        ("b", "2", "0"),
        ("c", "0", "3"),
        ("d", "0", "4"),
        ("e1", "3", "5"),
        ("e2", "3", "6"),
        ("e3", "3", "7"),
    ],
    "mono": [
        ["a", "d"],
        ["b", "c"],
        ["c", "e1"],
        ["c", "e2"],
        ["c", "e3"],
    ],
    "bi": [],
}

# Unlike the C3 fan above, two live branches at the distinguished crossing
# output stay on the positive-definite side of the tree-algebra Tits form.
# The involution exchanges the two new leaves while fixing the asymmetric
# crossing core pointwise, so its orbit Horn system retains a genuinely live
# interface rather than the separated chain factor forced in the C3 case.
CROSSING_C2_LIVE_FORK = {
    "vertices": ["0", "1", "2", "3", "4", "5", "6"],
    "arrows": [
        ("a", "1", "0"),
        ("b", "2", "0"),
        ("c", "0", "3"),
        ("d", "0", "4"),
        ("e", "3", "5"),
        ("f", "3", "6"),
    ],
    "mono": [["a", "d"], ["b", "c"]],
    "bi": [],
}

# Closing the two live branches into a commutative diamond replaces the local
# fork by a genuine binomial mesh.  The arm swap changes the mesh relation by
# sign and keeps it in the same ideal.  Its Tits form is again positive
# definite, now with determinant 1/64.
CROSSING_C2_LIVE_DIAMOND = {
    "vertices": ["0", "1", "2", "3", "4", "5", "6", "7"],
    "arrows": [
        ("a", "1", "0"),
        ("b", "2", "0"),
        ("c", "0", "3"),
        ("d", "0", "4"),
        ("e", "3", "5"),
        ("f", "3", "6"),
        ("g", "5", "7"),
        ("h", "6", "7"),
    ],
    "mono": [["a", "d"], ["b", "c"]],
    "bi": [(["e", "g"], ["f", "h"])],
}

CROSSING_C2_LIVE_DIAMOND_TAIL = {
    "vertices": ["0", "1", "2", "3", "4", "5", "6", "7", "8"],
    "arrows": [
        *CROSSING_C2_LIVE_DIAMOND["arrows"],
        ("t", "7", "8"),
    ],
    "mono": CROSSING_C2_LIVE_DIAMOND["mono"],
    "bi": CROSSING_C2_LIVE_DIAMOND["bi"],
}

LOLLIPOP_TRANSVECTION = {
    "vertices": ["1", "2"],
    "arrows": [
        ("a", "1", "2"),
        ("x", "2", "2"),
    ],
    "mono": [["a", "x"], ["x", "x", "x"]],
    "bi": [],
}

# This retains the non-palindromic crossing core and replaces one output by a
# truncated-loop lollipop.  In characteristic two, x -> x+x^2 is an order-two
# path transvection.  It fixes every vertex and every arrow modulo rad^2, so it
# is genuinely different from all preceding diagram folds.
CROSSING_LOOP_TRANSVECTION = {
    "vertices": ["0", "1", "2", "3", "4"],
    "arrows": [
        ("a", "1", "0"),
        ("b", "2", "0"),
        ("c", "0", "3"),
        ("d", "0", "4"),
        ("x", "4", "4"),
    ],
    "mono": [
        ["a", "d"],
        ["b", "c"],
        ["d", "x"],
        ["x", "x", "x"],
    ],
    "bi": [],
}


CASES = {
    "D4_leaf_swap": {
        "description": "hereditary D4, center source, first two leaves swapped",
        "config": D4,
        # At position v of the twisted representation, use position vperm[v]
        # of the original.  GAP positions below are one-based.
        "vertex_permutation": [1, 3, 2, 4],
        "arrow_permutation": [2, 1, 3],
        "presentation_action": "a <-> b, c fixed; there are no relations",
    },
    "auslander_A3_fork_arm_swap": {
        "description": "Auslander algebra of k(1 -> 2 <- 3), two arms swapped",
        "config": FORK_AUSLANDER,
        "vertex_permutation": [3, 2, 1, 6, 5, 4],
        "arrow_permutation": [4, 3, 2, 1, 6, 5],
        "presentation_action": (
            "(a1 a6) <-> (a4 a5); a2 a1-a3 a4 changes sign; "
            "a2 a1 a5 maps to a3 a4 a6=a2(a1 a6) modulo the binomial relation"
        ),
        "relation_action_mod_ideal_certified": True,
    },
    "crossing_double_arm_swap": {
        "description": (
            "acyclic crossing algebra; incoming and outgoing arms swapped "
            "simultaneously"
        ),
        "config": CROSSING,
        "vertex_permutation": [1, 3, 2, 5, 4],
        "arrow_permutation": [2, 1, 4, 3],
        "presentation_action": (
            "1 <-> 2, 3 <-> 4; a <-> b, c <-> d; "
            "the zero paths a d and b c are exchanged"
        ),
    },
    "bowtie_cycle_arm_swap": {
        "description": "non-palindromic cycle bowtie; the two arms are swapped",
        "config": BOWTIE_CYCLE,
        "vertex_permutation": [1, 3, 2],
        "arrow_permutation": [2, 1, 4, 3],
        "presentation_action": (
            "2 <-> 3; a1 <-> a2, a3 <-> a4; the two pairs of "
            "opposite-arm zero paths are exchanged"
        ),
        "string_certificate": "data/counterexamples/bowtie_cycle_rank_fail.json",
    },
    "bowtie_cross_arm_swap": {
        "description": "non-palindromic crossed bowtie; the two arms are swapped",
        "config": BOWTIE_CROSS,
        "vertex_permutation": [1, 3, 2],
        "arrow_permutation": [2, 1, 4, 3],
        "presentation_action": (
            "2 <-> 3; a1 <-> a2, a3 <-> a4; both the return and "
            "crossed zero-path pairs are exchanged"
        ),
        "string_certificate": "data/counterexamples/bowtie_cross_rank_fail.json",
    },
    "commutative_square_arm_swap": {
        "description": "commutative square; the two middle arms are swapped",
        "config": COMMUTATIVE_SQUARE,
        "vertex_permutation": [1, 3, 2, 4],
        "arrow_permutation": [2, 1, 4, 3],
        "presentation_action": (
            "2 <-> 3; a <-> b, c <-> d; the commutativity relation "
            "a c-b d changes sign"
        ),
    },
    "star_tail_short_arm_swap": {
        "description": (
            "D4-shaped monomial star with one killed long arm; the two short "
            "arms are swapped"
        ),
        "config": STAR_TAIL,
        "vertex_permutation": [1, 2, 4, 3, 5],
        "arrow_permutation": [1, 3, 2, 4],
        "presentation_action": (
            "2 <-> 3; b <-> c; the distinguished long arm a d is fixed"
        ),
    },
    "commutative_square_tail_arm_swap": {
        "description": (
            "commutative square with a one-sided outgoing tail; the middle "
            "arms are swapped"
        ),
        "config": COMMUTATIVE_SQUARE_TAIL,
        "vertex_permutation": [1, 3, 2, 4, 5],
        "arrow_permutation": [2, 1, 4, 3, 5],
        "presentation_action": (
            "2 <-> 3; a <-> b, c <-> d, e fixed; the commutativity "
            "relation changes sign"
        ),
    },
    "D4_triality": {
        "description": "hereditary D4, all three leaves cycled",
        "config": D4,
        "vertex_permutation": [1, 3, 4, 2],
        "arrow_permutation": [2, 3, 1],
        "presentation_action": "a -> b -> c -> a; there are no relations",
        "base_field_order": 2,
        "splitting_field_order": 8,
        "galois_order": 3,
    },
    "crossing_C3_sink_fan": {
        "description": (
            "non-palindromic crossing core with a cyclic three-leaf fan at "
            "one output"
        ),
        "config": CROSSING_C3_SINK_FAN,
        "vertex_permutation": [1, 2, 3, 4, 5, 7, 8, 6],
        "arrow_permutation": [1, 2, 3, 4, 6, 7, 5],
        "presentation_action": (
            "crossing core fixed; 5 -> 6 -> 7 -> 5 and "
            "e1 -> e2 -> e3 -> e1; c e1, c e2, c e3 are cycled"
        ),
        "base_field_order": 2,
        "splitting_field_order": 8,
        "galois_order": 3,
        "design_obstruction": (
            "making c e1,c e2,c e3 live creates the hereditary affine-D4 "
            "convex subquiver on vertices 0,3,5,6,7"
        ),
    },
    "crossing_C2_live_fork": {
        "description": (
            "non-palindromic crossing core with a live two-leaf fork at one "
            "output"
        ),
        "config": CROSSING_C2_LIVE_FORK,
        "vertex_permutation": [1, 2, 3, 4, 5, 7, 6],
        "arrow_permutation": [1, 2, 3, 4, 6, 5],
        "presentation_action": (
            "crossing core fixed; 5 <-> 6 and e <-> f; the two crossing "
            "zero relations a d and b c are fixed"
        ),
        "base_field_order": 2,
        "splitting_field_order": 4,
        "galois_order": 2,
        "design_obstruction": (
            "the live C2 fork is the maximal ordinary fan before the C3 "
            "attachment creates an affine-D4 convex subquiver"
        ),
    },
    "crossing_C2_live_diamond": {
        "description": (
            "non-palindromic crossing core with a live commutative C2-diamond "
            "at one output"
        ),
        "config": CROSSING_C2_LIVE_DIAMOND,
        "vertex_permutation": [1, 2, 3, 4, 5, 7, 6, 8],
        "arrow_permutation": [1, 2, 3, 4, 6, 5, 8, 7],
        "presentation_action": (
            "crossing core fixed; 5 <-> 6, e <-> f, g <-> h; the mesh "
            "relation e g-f h changes sign"
        ),
        "base_field_order": 2,
        "splitting_field_order": 4,
        "galois_order": 2,
        "design_obstruction": (
            "this is the first diagram fold in the hunt whose new orbit "
            "variables meet the asymmetric core through a live binomial mesh"
        ),
    },
    "crossing_C2_live_diamond_tail": {
        "description": (
            "live commutative C2-diamond on the crossing core, followed by one "
            "fixed outgoing tail"
        ),
        "config": CROSSING_C2_LIVE_DIAMOND_TAIL,
        "vertex_permutation": [1, 2, 3, 4, 5, 7, 6, 8, 9],
        "arrow_permutation": [1, 2, 3, 4, 6, 5, 8, 7, 9],
        "presentation_action": (
            "the diamond arms are exchanged, its mesh relation changes sign, "
            "and the post-mesh tail t is fixed"
        ),
        "base_field_order": 2,
        "splitting_field_order": 4,
        "galois_order": 2,
        "design_obstruction": (
            "the fixed tail tests whether the live-mesh compensation survives "
            "a nontrivial one-sided continuation"
        ),
    },
    "lollipop_loop_transvection": {
        "description": "truncated lollipop control with x -> x+x^2",
        "config": LOLLIPOP_TRANSVECTION,
        "vertex_permutation": [1, 2],
        "arrow_permutation": [1, 2],
        "presentation_action": (
            "vertices and a fixed; loop x maps to x+x^2 before Frobenius"
        ),
        "base_field_order": 2,
        "splitting_field_order": 4,
        "galois_order": 2,
        "loop_square_transvection_arrow": "x",
        "compute_string_certificate": True,
        "absolute_string_descent_certified": True,
        "module_action_exact_order_required": False,
    },
    "crossing_loop_transvection": {
        "description": (
            "non-palindromic crossing core with a truncated output loop and "
            "the path transvection x -> x+x^2"
        ),
        "config": CROSSING_LOOP_TRANSVECTION,
        "vertex_permutation": [1, 2, 3, 4, 5],
        "arrow_permutation": [1, 2, 3, 4, 5],
        "presentation_action": (
            "all vertices and arrows a,b,c,d fixed; loop x maps to x+x^2 "
            "before Frobenius"
        ),
        "base_field_order": 2,
        "splitting_field_order": 4,
        "galois_order": 2,
        "loop_square_transvection_arrow": "x",
        "compute_string_certificate": True,
        "absolute_string_descent_certified": True,
        "module_action_exact_order_required": False,
        "design_obstruction": (
            "the additive path transvections x -> x+t*x^2 form a connected "
            "G_a subgroup of Aut(B), hence fix every indecomposable isoclass "
            "in finite representation type"
        ),
    },
}

EXPECTED_CONTROL_PROFILES = {
    "D4_leaf_swap": [1, 3, 5, 7, 8, 8, 7, 5, 3, 1],
    "auslander_A3_fork_arm_swap": [1, 4, 9, 16, 24, 30, 32, 30, 24, 16, 9, 4, 1],
}
EXPECTED_C3_CONTROL_PROFILE = [1, 2, 2, 2, 2, 2, 1]
EXPECTED_MIXING_CONTROL_PROFILE = [1, 2, 3, 4, 4, 3, 2, 1]
EXPECTED_MIXING_TARGET_PROFILE = [
    1, 5, 15, 36, 72, 125, 193, 269, 342, 399, 429,
    426, 391, 331, 258, 184, 119, 69, 35, 15, 5, 1,
]


def convolve_profiles(left: list[int], right: list[int]) -> list[int]:
    result = [0] * (len(left) + len(right) - 1)
    for left_degree, left_value in enumerate(left):
        for right_degree, right_value in enumerate(right):
            result[left_degree + right_degree] += left_value * right_value
    return result


def crossing_c3_tits_value(vector: tuple[int, ...]) -> int:
    arrows = [(1, 0), (2, 0), (0, 3), (0, 4), (3, 5), (3, 6), (3, 7)]
    relation_endpoints = [(1, 4), (2, 3), (0, 5), (0, 6), (0, 7)]
    return (
        sum(value * value for value in vector)
        - sum(vector[source] * vector[target] for source, target in arrows)
        + sum(
            vector[source] * vector[target]
            for source, target in relation_endpoints
        )
    )


def crossing_c3_tits_certificate(dimension_vectors: list[list[int]]) -> dict:
    # The completing-squares proof below implies that every positive root has
    # coordinates at most two, so this finite enumeration is exhaustive.
    positive_roots = sorted(
        vector
        for vector in product(range(3), repeat=8)
        if crossing_c3_tits_value(vector) == 1
    )
    enumerated_vectors = sorted(tuple(vector) for vector in dimension_vectors)
    if len(positive_roots) != 24 or positive_roots != enumerated_vectors:
        raise RuntimeError("crossing C3-fan positive-root certificate failed")
    return {
        "certified": True,
        "vertex_order": ["0", "1", "2", "3", "4", "5", "6", "7"],
        "variable_names_in_vertex_order": ["p", "a", "b", "r", "d", "u", "v", "w"],
        "underlying_unoriented_graph_is_tree": True,
        "minimal_relation_endpoints": [[1, 4], [2, 3], [0, 5], [0, 6], [0, 7]],
        "tits_form": (
            "p^2+a^2+b^2+r^2+d^2+u^2+v^2+w^2 "
            "-p(a+b+r+d)-r(u+v+w)+ad+br+p(u+v+w)"
        ),
        "weak_positivity_proof": {
            "case_r_ge_p": (
                "With s=r-p, A=a-p/3, D=d-p/3, q=(-p^2+3r^2+6pr)/12 "
                "+(A^2+D^2+AD)+b^2+s*b+sum_z(z-s/2)^2. The first "
                "term is positive off p=r=0; at p=r=0 the remaining form is "
                "a sum of positive terms."
            ),
            "case_p_ge_r": (
                "With t=p-r, A=a-p/3, D=d-p/3, q=(5p^2+9r^2-6pr)/12 "
                "+(A^2+D^2+AD)+(b-t/2)^2+sum_z(z^2+t*z). The first "
                "binary form is positive definite; at p=r=0 the remaining "
                "form is positive off zero."
            ),
        },
        "positive_root_coordinate_bound": 2,
        "positive_root_coordinate_bound_reason": (
            "For q=1 the two lower bounds force (p,r) to be one of "
            "(0,0),(0,1),(0,2),(1,1) in the first case or "
            "(0,0),(1,0),(1,1) in the second; the displayed nonnegative "
            "square terms then force every remaining coordinate at most two."
        ),
        "positive_root_count": len(positive_roots),
        "positive_roots": [list(vector) for vector in positive_roots],
        "qpa_dimension_vectors_equal_positive_roots": True,
        "literature_inputs": [
            {
                "citation": (
                    "K. Bongartz and C. M. Ringel, Representation-finite tree "
                    "algebras, LNM 903 (1981), 39-54"
                ),
                "local_text": (
                    "references/derived/text/"
                    "bongartz-ringel-representation-finite-tree-algebras.txt"
                ),
                "lines": "213-255",
                "statement_checked": "every tree algebra has a preprojective component",
            },
            {
                "citation": (
                    "K. Bongartz, Algebras and Quadratic Forms, J. London Math. "
                    "Soc. (2) 28 (1983), 461-469"
                ),
                "local_text": (
                    "references/derived/text/bongartz-algebras-and-quadratic-forms.txt"
                ),
                "lines": "369-402",
                "statement_checked": (
                    "with a preprojective component, weak positivity is equivalent "
                    "to finite representation type and positive roots classify indecomposables"
                ),
            },
        ],
    }


def live_interface_tits_certificate(
    config: dict, dimension_vectors: list[list[int]]
) -> dict:
    """Positive-definite Tits/root certificate for the live C2 interfaces."""
    vertices = config["vertices"]
    position = {vertex: index for index, vertex in enumerate(vertices)}
    arrow_by_label = {
        label: (position[source], position[target])
        for label, source, target in config["arrows"]
    }
    arrows = list(arrow_by_label.values())
    relation_endpoints = []
    for word in config.get("mono", []):
        relation_endpoints.append(
            (arrow_by_label[word[0]][0], arrow_by_label[word[-1]][1])
        )
    for left, _right in config.get("bi", []):
        relation_endpoints.append(
            (arrow_by_label[left[0]][0], arrow_by_label[left[-1]][1])
        )

    n = len(vertices)
    doubled_matrix = sp.zeros(n)
    for index in range(n):
        doubled_matrix[index, index] = 2
    for source, target in arrows:
        doubled_matrix[source, target] -= 1
        doubled_matrix[target, source] -= 1
    for source, target in relation_endpoints:
        doubled_matrix[source, target] += 1
        doubled_matrix[target, source] += 1
    matrix = doubled_matrix / 2
    leading_principal_determinants = [
        sp.factor(matrix[:size, :size].det()) for size in range(1, n + 1)
    ]
    if not all(value > 0 for value in leading_principal_determinants):
        raise RuntimeError("live-interface Tits form is not positive definite")
    inverse_diagonal = list(matrix.inv().diagonal())
    coordinate_bound = max(int(sp.floor(sp.sqrt(value))) for value in inverse_diagonal)
    if coordinate_bound != 3:
        raise RuntimeError("unexpected live-interface root coordinate bound")

    def tits_value(vector: tuple[int, ...]) -> int:
        return (
            sum(value * value for value in vector)
            - sum(vector[source] * vector[target] for source, target in arrows)
            + sum(
                vector[source] * vector[target]
                for source, target in relation_endpoints
            )
        )

    positive_roots = sorted(
        vector
        for vector in product(range(coordinate_bound + 1), repeat=n)
        if tits_value(vector) == 1
    )
    enumerated_vectors = sorted(tuple(vector) for vector in dimension_vectors)
    if positive_roots != enumerated_vectors:
        raise RuntimeError("live-interface root/module dimension-vector mismatch")
    return {
        "certified": True,
        "tits_form": (
            "sum_i x_i^2 - sum_(arrows i->j) x_i*x_j "
            "+ sum_(minimal relations i=>j) x_i*x_j"
        ),
        "doubled_symmetric_matrix": [
            [int(doubled_matrix[row, column]) for column in range(n)]
            for row in range(n)
        ],
        "leading_principal_determinants": [
            str(value) for value in leading_principal_determinants
        ],
        "positive_definite_by_sylvester": True,
        "inverse_diagonal": [str(value) for value in inverse_diagonal],
        "root_coordinate_bound": coordinate_bound,
        "root_bound_reason": (
            "Cauchy-Schwarz for the positive-definite Tits matrix gives "
            "x_i^2 <= (M^-1)_ii*q(x); max diagonal(M^-1)=10"
        ),
        "positive_root_count": len(positive_roots),
        "positive_roots": [list(vector) for vector in positive_roots],
        "enumerated_dimension_vectors_match_roots": True,
        "representation_finite_argument": (
            "Apply Bongartz to the opposite algebra, whose left projectives "
            "are the displayed right projectives. It is directed and Schurian, "
            "and every point is separating. Theorem 1 gives a preprojective "
            "component; Theorem 2 then makes weak positivity equivalent to "
            "finite representation type and identifies indecomposables with roots."
        ),
        "source": (
            "K. Bongartz, Quadratic Forms and Finite Representation Type, "
            "references/derived/text/"
            "bongartz-quadratic-forms-and-finite-representation-type.txt, "
            "lines 99-190 (Theorems 1 and 2 in the extracted file)"
        ),
    }


def inline_string_certificate(config: dict) -> dict:
    vertex_index = {
        vertex: index + 1 for index, vertex in enumerate(config["vertices"])
    }
    normalized = {
        "vertices": len(vertex_index),
        "arrows": [
            {
                "name": label,
                "source": vertex_index[source],
                "target": vertex_index[target],
            }
            for label, source, target in config["arrows"]
        ],
        "relations": [
            {"path": list(path)} for path in config.get("mono", [])
        ],
    }
    if config.get("bi"):
        return {"supported": False, "reason": "binomial relation present"}
    return monomial_string_certificate(normalized)


def loop_square_transvection_audit(specification: dict) -> dict | None:
    arrow = specification.get("loop_square_transvection_arrow")
    if arrow is None:
        return None
    config = specification["config"]
    arrows = {
        label: (source, target) for label, source, target in config["arrows"]
    }
    relations = [tuple(path) for path in config.get("mono", [])]

    def zero_path(path: tuple[str, ...]) -> bool:
        return any(
            path[start : start + len(relation)] == relation
            for relation in relations
            for start in range(len(path) - len(relation) + 1)
        )

    def xor_add(polynomial: set[tuple[str, ...]], term: tuple[str, ...]) -> None:
        if zero_path(term):
            return
        if term in polynomial:
            polynomial.remove(term)
        else:
            polynomial.add(term)

    def transform_word(word: tuple[str, ...]) -> set[tuple[str, ...]]:
        polynomial: set[tuple[str, ...]] = {()}
        for letter in word:
            image = [(letter,)]
            if letter == arrow:
                image.append((arrow, arrow))
            product_polynomial: set[tuple[str, ...]] = set()
            for prefix in polynomial:
                for suffix in image:
                    xor_add(product_polynomial, prefix + suffix)
            polynomial = product_polynomial
        return polynomial

    def transform_polynomial(
        polynomial: set[tuple[str, ...]],
    ) -> set[tuple[str, ...]]:
        transformed: set[tuple[str, ...]] = set()
        for word in polynomial:
            for term in transform_word(word):
                xor_add(transformed, term)
        return transformed

    arrow_is_loop = arrow in arrows and arrows[arrow][0] == arrows[arrow][1]
    square_is_nonzero = arrow_is_loop and not zero_path((arrow, arrow))
    monomial_relations_preserved = all(
        not transform_word(relation) for relation in relations
    )
    binomial_relations_preserved = all(
        transform_word(tuple(left)) == transform_word(tuple(right))
        for left, right in config.get("bi", [])
    )
    arrow_image = {(arrow,), (arrow, arrow)}
    involution_mod_relations = transform_polynomial(arrow_image) == {(arrow,)}
    certified = (
        arrow_is_loop
        and square_is_nonzero
        and monomial_relations_preserved
        and binomial_relations_preserved
        and involution_mod_relations
    )
    return {
        "arrow": arrow,
        "formula": f"{arrow} -> {arrow}+{arrow}^2",
        "characteristic": 2,
        "arrow_is_loop": arrow_is_loop,
        "square_is_nonzero": square_is_nonzero,
        "monomial_relations_preserved_mod_ideal": monomial_relations_preserved,
        "binomial_relations_preserved_mod_ideal": binomial_relations_preserved,
        "involution_mod_relations": involution_mod_relations,
        "certified": certified,
    }


def permutation_power(permutation: list[int], exponent: int) -> list[int]:
    result = list(range(len(permutation)))
    for _ in range(exponent):
        result = [permutation[value] for value in result]
    return result


def permutation_has_exact_order(permutation: list[int], order: int) -> bool:
    identity = list(range(len(permutation)))
    if permutation_power(permutation, order) != identity:
        return False
    return all(
        permutation_power(permutation, divisor) != identity
        for divisor in range(1, order)
        if order % divisor == 0
    )


def presentation_action_audit(specification: dict) -> dict:
    """Check arrow endpoints and exact relation-set preservation when possible."""
    config = specification["config"]
    vertices = config["vertices"]
    arrows = config["arrows"]
    vertex_index = {vertex: index for index, vertex in enumerate(vertices)}
    arrow_index = {label: index for index, (label, _source, _target) in enumerate(arrows)}
    vperm = [value - 1 for value in specification["vertex_permutation"]]
    aperm = [value - 1 for value in specification["arrow_permutation"]]
    declared_order = specification.get("galois_order", 2)
    permutations_valid = (
        sorted(vperm) == list(range(len(vertices)))
        and sorted(aperm) == list(range(len(arrows)))
    )
    identity_vertices = list(range(len(vertices)))
    identity_arrows = list(range(len(arrows)))
    diagram_permutation_order_divides = (
        permutations_valid
        and permutation_power(vperm, declared_order) == identity_vertices
        and permutation_power(aperm, declared_order) == identity_arrows
    )
    diagram_permutation_exact_order = (
        permutations_valid
        and permutation_has_exact_order(vperm, declared_order)
        and permutation_has_exact_order(aperm, declared_order)
    )
    transvection_audit = loop_square_transvection_audit(specification)
    nonpermutation_action_exact_order = bool(
        transvection_audit
        and declared_order == 2
        and transvection_audit["certified"]
    )
    permutation_order_certified = diagram_permutation_order_divides and (
        diagram_permutation_exact_order or nonpermutation_action_exact_order
    )
    endpoint_compatible = True
    for new_index, old_index in enumerate(aperm):
        _new_label, new_source, new_target = arrows[new_index]
        _old_label, old_source, old_target = arrows[old_index]
        endpoint_compatible &= vertex_index[old_source] == vperm[vertex_index[new_source]]
        endpoint_compatible &= vertex_index[old_target] == vperm[vertex_index[new_target]]

    labels = [label for label, _source, _target in arrows]

    def mapped_word(word: list[str]) -> tuple[str, ...]:
        return tuple(labels[aperm[arrow_index[label]]] for label in word)

    mono = {tuple(word) for word in config.get("mono", [])}
    mapped_mono = {mapped_word(word) for word in config.get("mono", [])}
    bi = {
        frozenset((tuple(left), tuple(right)))
        for left, right in config.get("bi", [])
    }
    mapped_bi = {
        frozenset((mapped_word(left), mapped_word(right)))
        for left, right in config.get("bi", [])
    }
    exact_relation_set_preserved = mapped_mono == mono and mapped_bi == bi
    manual_mod_ideal = bool(specification.get("relation_action_mod_ideal_certified"))
    full_action_relation_ideal_certified = (
        bool(transvection_audit and transvection_audit["certified"])
        if transvection_audit
        else exact_relation_set_preserved or manual_mod_ideal
    )
    return {
        "arrow_endpoints_compatible": endpoint_compatible,
        "declared_action_order": declared_order,
        "diagram_permutation_order_divides_declared_order": (
            diagram_permutation_order_divides
        ),
        "diagram_permutation_exact_order": diagram_permutation_exact_order,
        "nonpermutation_action_exact_order": nonpermutation_action_exact_order,
        "permutation_order_certified": permutation_order_certified,
        "exact_relation_set_preserved": exact_relation_set_preserved,
        "manual_mod_ideal_certificate_used": manual_mod_ideal and not exact_relation_set_preserved,
        "loop_square_transvection_audit": transvection_audit,
        "full_action_relation_ideal_certified": full_action_relation_ideal_certified,
        "certified": (
            permutation_order_certified
            and endpoint_compatible
            and full_action_relation_ideal_certified
        ),
    }


@contextmanager
def temporary_environment(**updates: str | None) -> Iterator[None]:
    old = {key: os.environ.get(key) for key in updates}
    try:
        for key, value in updates.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value
        yield
    finally:
        for key, value in old.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def action_gap_program(specification: dict, field_order: int) -> str:
    """Enumerate modules and identify Frobenius-plus-diagram twists in QPA."""
    config = specification["config"]
    scalar_power = specification.get("base_field_order", 2)
    program = oracle.gap_program(config).replace("GF(2)", f"GF({field_order})")
    # The shared program has already enumerated ``mods`` and set ``n,dvs`` at
    # this point.  Its all-Hom-image printout is not needed for this probe.
    program = program[: program.index("for m in [1..n] do for z in [1..n] do")]
    labels = [label for label, _source, _target in config["arrows"]]
    vertex_position = {vertex: index + 1 for index, vertex in enumerate(config["vertices"])}
    arrow_sources = [vertex_position[source] for _label, source, _target in config["arrows"]]
    arrow_targets = [vertex_position[target] for _label, _source, target in config["arrows"]]
    gap_labels = ",".join(f'"{label}"' for label in labels)
    gap_vperm = ",".join(map(str, specification["vertex_permutation"]))
    gap_aperm = ",".join(map(str, specification["arrow_permutation"]))
    gap_sources = ",".join(map(str, arrow_sources))
    gap_targets = ",".join(map(str, arrow_targets))
    transvection_arrow = specification.get("loop_square_transvection_arrow")
    transvection_index = (
        labels.index(transvection_arrow) + 1 if transvection_arrow is not None else 0
    )
    tail = f'''
labels := [{gap_labels}];;
vperm := [{gap_vperm}];;
aperm := [{gap_aperm}];;
asources := [{gap_sources}];;
atargets := [{gap_targets}];;
transvectionindex := {transvection_index};;
for m in [1..n] do
  dm := DimensionVector(mods[m]);;
  topdm := DimensionVector(TopOfModule(mods[m]));;
  Print("MODULE ",m," END ",Length(HomOverAlgebra(mods[m],mods[m])),
        " DV ",JoinStringsWithSeparator(List(dm,String),","),
        " TOP ",JoinStringsWithSeparator(List(topdm,String),","),"\\n");
  oldmats := MatricesOfPathAlgebraModule(mods[m]);;
  newdims := [];;
  for vv in vperm do Add(newdims,dm[vv]); od;
  specs := [];;
  for aa in [1..Length(labels)] do
    if newdims[asources[aa]] > 0 and newdims[atargets[aa]] > 0 then
      mat := oldmats[aperm[aa]];;
      mat := List(mat,row -> List(row,x -> x^{scalar_power}));;
      if aa = transvectionindex then mat := mat + mat*mat; fi;
      Add(specs,[labels[aa],mat]);
    fi;
  od;
  twist := RightModuleOverPathAlgebra(A,newdims,specs);;
  matches := [];;
  for j in [1..n] do
    if DimensionVector(mods[j]) = newdims and IsomorphicModules(twist,mods[j]) then
      Add(matches,j);
    fi;
  od;
  Print("ACTION ",m," ",JoinStringsWithSeparator(List(matches,String),","),"\\n");
od;
QUIT;
'''
    return program + tail


def parse_action_output(
    output: str, action_order: int, require_exact_action_order: bool
) -> dict:
    modules: dict[int, dict] = {}
    action: dict[int, int] = {}
    nmod = None
    for line in output.replace("\\\n", "").splitlines():
        parts = line.split()
        if not parts:
            continue
        if parts[0] == "NMOD":
            nmod = int(parts[1])
        elif parts[0] == "MODULE":
            index = int(parts[1]) - 1
            modules[index] = {
                "endomorphism_dimension": int(parts[3]),
                "dimension_vector": [int(value) for value in parts[5].split(",")],
                "top_dimension_vector": [
                    int(value) for value in parts[7].split(",")
                ],
            }
        elif parts[0] == "ACTION":
            index = int(parts[1]) - 1
            matches = [] if len(parts) < 3 or not parts[2] else parts[2].split(",")
            if len(matches) != 1:
                raise RuntimeError(f"twist of module {index} has matches {matches!r}")
            action[index] = int(matches[0]) - 1
    if nmod is None or len(modules) != nmod or len(action) != nmod:
        tail = "\n".join(output.splitlines()[-40:])
        raise RuntimeError(
            f"incomplete QPA action output: n={nmod}, modules={len(modules)}, "
            f"action={len(action)}\n{tail}"
        )
    permutation = [action[index] for index in range(nmod)]
    if sorted(permutation) != list(range(nmod)):
        raise RuntimeError(f"twist is not a permutation: {permutation}")
    permutation_order_divides = permutation_power(
        permutation, action_order
    ) == list(range(nmod))
    permutation_exact_order = permutation_has_exact_order(
        permutation, action_order
    )
    if not permutation_order_divides:
        raise RuntimeError(
            f"twist order does not divide {action_order}: {permutation}"
        )
    if require_exact_action_order and not permutation_exact_order:
        raise RuntimeError(
            f"twist does not have exact order {action_order}: {permutation}"
        )
    dimension_vectors = [modules[index]["dimension_vector"] for index in range(nmod)]
    top_dimension_vectors = [
        modules[index]["top_dimension_vector"] for index in range(nmod)
    ]
    dimension_top_signatures = [
        [dimension_vectors[index], top_dimension_vectors[index]]
        for index in range(nmod)
    ]
    return {
        "n_indec": nmod,
        "permutation": permutation,
        "module_permutation_order_divides_action_order": permutation_order_divides,
        "module_permutation_has_exact_action_order": permutation_exact_order,
        "cycles": permutation_cycles(permutation),
        "dimension_vectors": dimension_vectors,
        "dimension_vectors_pairwise_distinct": len({tuple(v) for v in dimension_vectors}) == nmod,
        "top_dimension_vectors": top_dimension_vectors,
        "dimension_top_signatures": dimension_top_signatures,
        "dimension_top_signatures_pairwise_distinct": len(
            {
                (tuple(dimension), tuple(top))
                for dimension, top in dimension_top_signatures
            }
        )
        == nmod,
        "endomorphism_dimensions": [
            modules[index]["endomorphism_dimension"] for index in range(nmod)
        ],
        "all_indecomposables_bricks": all(
            modules[index]["endomorphism_dimension"] == 1 for index in range(nmod)
        ),
    }


def run_action(specification: dict, field_order: int, timeout: int) -> dict:
    status, output = run_gap_program(
        action_gap_program(specification, field_order), timeout
    )
    # GAP reports top-level lambda scoping warnings on stderr, and the shared
    # runner consequently labels an otherwise complete run ``error``.  Actual
    # GAP errors abort the read-eval loop and are rejected here.
    if status != "ok" and ("Error," in output or "has been aborted" in output):
        raise RuntimeError(f"GAP action run over GF({field_order}) failed: {status}\n{output[-2000:]}")
    action_order = specification.get("galois_order", 2)
    base_field_order = specification.get("base_field_order", 2)
    require_exact_action_order = specification.get(
        "module_action_exact_order_required", True
    )
    result = parse_action_output(
        output, action_order, require_exact_action_order
    )
    result["field"] = f"GF({field_order})"
    result["semilinear_scalar_map"] = f"x -> x^{base_field_order}"
    result["action_order"] = action_order
    result["module_action_exact_order_required"] = require_exact_action_order
    return result


def permutation_cycles(permutation: list[int]) -> list[list[int]]:
    seen: set[int] = set()
    cycles: list[list[int]] = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        cycle = []
        value = start
        while value not in seen:
            seen.add(value)
            cycle.append(value)
            value = permutation[value]
        cycles.append(cycle)
    return cycles


def parse_horn_file(path: Path) -> dict:
    raw = path.read_bytes()
    lines = raw.decode("utf-8").splitlines()
    header = lines[0].split()
    n = int(header[1])
    rules = []
    for line in lines[1:]:
        target, premise = map(int, line.split())
        # Tautological rules do not affect the family and only obscure the
        # invariant-family audit.
        if premise & (1 << target):
            continue
        rules.append((premise, target))
    return {
        "n": n,
        "rules": rules,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "raw_rule_count": int(header[2]),
    }


def horn_from_certificate(system: dict, source_path: Path) -> dict:
    rules = []
    for component in system["components"]:
        for rule in component["rules"]:
            premise = sum(1 << source for source in rule["premise"])
            target = rule["target"]
            if premise & (1 << target):
                continue
            rules.append((premise, target))
    raw = source_path.read_bytes()
    return {
        "n": system["n"],
        "rules": rules,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "raw_rule_count": system["nontrivial_rule_count"],
    }


def certified_fork_horns() -> tuple[list[int], list[int], dict, dict]:
    payload = json.loads(SOURCE_HORN_JSON.read_text(encoding="utf-8"))
    row = next(row for row in payload["rows"] if row["case"] == "auslander_A3_fork")
    return (
        row["profile_Q_A"],
        row["profile_S_A"],
        horn_from_certificate(row["fac_horn"], SOURCE_HORN_JSON),
        horn_from_certificate(row["sub_horn"], SOURCE_HORN_JSON),
    )


def generated_horns(
    label: str, config: dict, timeout: int
) -> tuple[list[int], list[int], dict, dict]:
    with tempfile.TemporaryDirectory(prefix="op-galois-fold-") as temporary:
        prefix = Path(temporary) / label
        with temporary_environment(
            OP_PROFILE_DUMP_PREFIX=str(prefix),
            OP_PROFILE_DUMP_ONLY=None,
            NONS_B_OP_HORN_WORKERS="1",
        ):
            quotient, submodule, error = oracle.profiles(
                config, want_sub=True, timeout=timeout
            )
        if quotient is None or submodule is None:
            raise RuntimeError(error or f"{label} Horn generation failed")
        n = len(quotient) - 1
        fac = parse_horn_file(Path(f"{prefix}_FAC_n{n}.horn"))
        sub = parse_horn_file(Path(f"{prefix}_SUB_n{n}.horn"))
        return quotient, submodule, fac, sub


def is_closed(mask: int, rules: list[tuple[int, int]]) -> bool:
    return all(mask & premise != premise or mask & (1 << target) for premise, target in rules)


def horn_closure(mask: int, rules: list[tuple[int, int]]) -> int:
    """Return the least Horn-closed superset of ``mask``."""
    while True:
        additions = 0
        for premise, target in rules:
            target_bit = 1 << target
            if mask & premise == premise and not mask & target_bit:
                additions |= target_bit
        if not additions:
            return mask
        mask |= additions


def iter_closed_masks(n: int, rules: list[tuple[int, int]]) -> Iterator[int]:
    """Enumerate a Horn closure system once each by NextClosure."""
    current = horn_closure(0, rules)
    full = (1 << n) - 1
    while True:
        yield current
        if current == full:
            return
        successor = None
        for index in range(n - 1, -1, -1):
            bit = 1 << index
            if current & bit:
                continue
            lower = bit - 1
            prefix = current & lower
            candidate = horn_closure(prefix | bit, rules)
            if candidate & lower == prefix:
                successor = candidate
                break
        if successor is None:
            raise RuntimeError("NextClosure failed before reaching the full set")
        current = successor


def nextclosure_regression_check() -> None:
    systems = [
        (3, []),
        (3, [(1 << 0, 1), (1 << 1, 2)]),
        (4, [((1 << 0) | (1 << 2), 3), (1 << 1, 0)]),
        (4, [(0, 2), ((1 << 0) | (1 << 2), 3)]),
    ]
    for n, rules in systems:
        brute = {mask for mask in range(1 << n) if is_closed(mask, rules)}
        lectic = list(iter_closed_masks(n, rules))
        if len(lectic) != len(set(lectic)) or set(lectic) != brute:
            raise RuntimeError("NextClosure regression check failed")


def transform_mask(mask: int, permutation: list[int]) -> int:
    transformed = 0
    while mask:
        bit = mask & -mask
        source = bit.bit_length() - 1
        transformed |= 1 << permutation[source]
        mask ^= bit
    return transformed


def iter_mask_bits(mask: int) -> Iterator[int]:
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def audit_closed_family(n: int, rules: list[tuple[int, int]], permutation: list[int]) -> dict:
    if n <= 22:
        closed = set(iter_closed_masks(n, rules))
        return {
            "closed_set_count": len(closed),
            "closed_set_count_method": "NextClosure enumeration",
            "diagram_action_preserves_closed_family": all(
                transform_mask(mask, permutation) in closed for mask in closed
            ),
            "action_preservation_method": "explicit closed-family permutation",
        }
    inverse = [0] * n
    for source, target in enumerate(permutation):
        inverse[target] = source
    transformed_rules_entailed = []
    for premise, target in rules:
        inverse_premise = transform_mask(premise, inverse)
        inverse_target = inverse[target]
        transformed_rules_entailed.append(
            bool(horn_closure(inverse_premise, rules) & (1 << inverse_target))
        )
    preserved = all(transformed_rules_entailed)
    return {
        "closed_set_count": None,
        "closed_set_count_method": "available from the ordinary rank profile",
        "diagram_action_preserves_closed_family": preserved,
        "action_preservation_method": (
            "every inverse-transformed defining implication is entailed by "
            "the original Horn system"
        ),
        "transformed_rule_entailment_count": sum(transformed_rules_entailed),
        "defining_rule_count": len(rules),
    }


def compressed_orbit_horn_audit(horn: dict, permutation: list[int]) -> dict:
    """Compress a Horn system exactly to invariant unions of module orbits."""
    cycles = permutation_cycles(permutation)
    orbit_of = [0] * len(permutation)
    for orbit_index, cycle in enumerate(cycles):
        for module in cycle:
            orbit_of[module] = orbit_index
    compressed_rules = set()
    for premise, target in horn["rules"]:
        orbit_premise = 0
        for module in iter_mask_bits(premise):
            orbit_premise |= 1 << orbit_of[module]
        orbit_target = orbit_of[target]
        if orbit_premise & (1 << orbit_target):
            continue
        compressed_rules.add((orbit_premise, orbit_target))

    parent = list(range(len(cycles)))

    def find(vertex: int) -> int:
        while parent[vertex] != vertex:
            parent[vertex] = parent[parent[vertex]]
            vertex = parent[vertex]
        return vertex

    def union(left: int, right: int) -> None:
        left_root = find(left)
        right_root = find(right)
        if left_root != right_root:
            parent[right_root] = left_root

    for premise, target in compressed_rules:
        for source in iter_mask_bits(premise):
            union(source, target)
    components_by_root: dict[int, list[int]] = {}
    for vertex in range(len(cycles)):
        components_by_root.setdefault(find(vertex), []).append(vertex)

    components = []
    component_count_product = 1
    for vertices in sorted(components_by_root.values(), key=lambda values: values[0]):
        local_index = {vertex: index for index, vertex in enumerate(vertices)}
        local_rules = []
        for premise, target in compressed_rules:
            if target not in local_index:
                continue
            local_premise = sum(
                1 << local_index[source] for source in iter_mask_bits(premise)
            )
            local_rules.append((local_premise, local_index[target]))
        profile = [0] * (len(vertices) + 1)
        closed_masks = list(iter_closed_masks(len(vertices), local_rules))
        for mask in closed_masks:
            profile[mask.bit_count()] += 1
        closed_count = sum(profile)
        component_count_product *= closed_count
        closed_masks_sha256 = hashlib.sha256(
            "\n".join(map(str, closed_masks)).encode("ascii")
        ).hexdigest()
        components.append(
            {
                "orbit_indices": vertices,
                "size": len(vertices),
                "compressed_rule_count": len(local_rules),
                "closed_profile": profile,
                "closed_set_count": closed_count,
                "closed_masks_zero_based_local": (
                    closed_masks if closed_count <= 256 else None
                ),
                "closed_masks_omitted_above_count": 256,
                "closed_masks_sha256_in_nextclosure_order": closed_masks_sha256,
                "closed_sets_totally_ordered_by_inclusion": all(
                    left & ~right == 0 or right & ~left == 0
                    for left in closed_masks
                    for right in closed_masks
                ),
            }
        )
    return {
        "compressed_rule_count_without_tautologies": len(compressed_rules),
        "dependency_components": components,
        "component_closed_set_count_product": component_count_product,
    }


def invariant_orbit_profile(horn: dict, permutation: list[int]) -> dict:
    n = horn["n"]
    if len(permutation) != n:
        raise RuntimeError(f"Horn system has n={n}, action has n={len(permutation)}")
    cycles = permutation_cycles(permutation)
    audit = audit_closed_family(n, horn["rules"], permutation)
    compressed_audit = compressed_orbit_horn_audit(horn, permutation)
    profile = [1]
    for component in compressed_audit["dependency_components"]:
        profile = convolve_profiles(profile, component["closed_profile"])
    invariant_closed_set_count = sum(profile)
    if (
        compressed_audit["component_closed_set_count_product"]
        != invariant_closed_set_count
    ):
        raise RuntimeError("compressed Horn component product check failed")
    return {
        "profile_by_selected_module_orbits": profile,
        "invariant_closed_set_count": invariant_closed_set_count,
        "invariant_profile_method": (
            "NextClosure on compressed dependency components, followed by "
            "profile convolution"
        ),
        "module_orbit_count": len(cycles),
        "horn_rule_count_without_tautologies": len(horn["rules"]),
        "horn_raw_rule_count": horn["raw_rule_count"],
        "horn_source_sha256": horn["sha256"],
        **compressed_audit,
        **audit,
    }


def run_case(name: str, specification: dict, horns: tuple, timeout: int) -> dict:
    ordinary_q, ordinary_s, fac_horn, sub_horn = horns
    base_field_order = specification.get("base_field_order", 2)
    splitting_field_order = specification.get("splitting_field_order", 4)
    galois_order = specification.get("galois_order", 2)
    base_field = f"GF({base_field_order})"
    splitting_field = f"GF({splitting_field_order})"
    field_action_order_certified = (
        splitting_field_order == base_field_order**galois_order
    )
    if not field_action_order_certified:
        raise RuntimeError(
            f"field orders do not define the declared cyclic extension in {name}"
        )
    presentation_audit = presentation_action_audit(specification)
    if not presentation_audit["certified"]:
        raise RuntimeError(f"presentation action is not certified in {name}")
    action_base = run_action(specification, base_field_order, timeout)
    action_split = run_action(specification, splitting_field_order, timeout)
    if action_base["n_indec"] != fac_horn["n"] or action_split["n_indec"] != fac_horn["n"]:
        raise RuntimeError(f"module/Horn count mismatch in {name}")
    if action_base["permutation"] != action_split["permutation"]:
        raise RuntimeError(
            f"{base_field} and semilinear {splitting_field} actions differ in {name}"
        )
    if action_base["dimension_vectors"] != action_split["dimension_vectors"]:
        raise RuntimeError(
            f"{base_field} and {splitting_field} module order/dimension vectors "
            f"differ in {name}"
        )
    if action_base["top_dimension_vectors"] != action_split["top_dimension_vectors"]:
        raise RuntimeError(
            f"{base_field} and {splitting_field} module order/top vectors differ "
            f"in {name}"
        )
    bricks_certified = (
        action_base["all_indecomposables_bricks"]
        and action_split["all_indecomposables_bricks"]
    )
    distinct_dimension_vector_shortcut = (
        action_base["dimension_vectors_pairwise_distinct"]
        and action_split["dimension_vectors_pairwise_distinct"]
    )
    distinct_dimension_top_signature_shortcut = (
        action_base["dimension_top_signatures_pairwise_distinct"]
        and action_split["dimension_top_signatures_pairwise_distinct"]
    )
    string_certificate = None
    certificate = None
    certificate_source = None
    if "string_certificate" in specification:
        certificate_path = REPO_ROOT / specification["string_certificate"]
        certificate_payload = json.loads(certificate_path.read_text(encoding="utf-8"))
        certificate = certificate_payload.get("monomial_string_certificate", {})
        certificate_source = specification["string_certificate"]
    elif specification.get("compute_string_certificate"):
        certificate = inline_string_certificate(specification["config"])
        certificate_source = "computed inline from the displayed presentation"
    if certificate is not None:
        string_certificate = {
            "source": certificate_source,
            "supported": bool(certificate.get("supported")),
            "string_algebra_conditions": bool(certificate.get("string_algebra_conditions")),
            "has_band": bool(certificate.get("has_band")),
            "representation_finite_by_string_no_band": bool(
                certificate.get("representation_finite_by_string_no_band")
            ),
            "string_module_count": certificate.get("string_module_count"),
            "string_module_count_method": certificate.get(
                "string_module_count_method"
            ),
        }
    field_independent_string_shortcut = bool(
        string_certificate
        and string_certificate["supported"]
        and string_certificate["string_algebra_conditions"]
        and not string_certificate["has_band"]
        and string_certificate["representation_finite_by_string_no_band"]
        and string_certificate["string_module_count"] == fac_horn["n"]
    )
    brick_scalar_extension_certified = bricks_certified and (
        distinct_dimension_top_signature_shortcut
        or field_independent_string_shortcut
    )
    absolute_string_descent_certified = bool(
        specification.get("absolute_string_descent_certified")
        and field_independent_string_shortcut
    )
    scalar_extension_certified = (
        brick_scalar_extension_certified or absolute_string_descent_certified
    )
    if brick_scalar_extension_certified and distinct_dimension_top_signature_shortcut:
        signature_description = (
            "dimension vectors"
            if distinct_dimension_vector_shortcut
            else "(dimension vector, top dimension vector) signatures"
        )
        scalar_extension_reason = (
            f"{base_field} and {splitting_field} enumerations have the same "
            "pairwise-distinct "
            f"{signature_description} in the same order; every module in both "
            "enumerations is a brick. Hom base change makes the endomorphism "
            f"ring of each scalar-extended {base_field} indecomposable "
            "one-dimensional, "
            "so it remains indecomposable; the distinct signatures and equal "
            f"counts then exhaust the {splitting_field} list. Hom base change "
            "also transports the exact Horn closure systems."
        )
        if field_independent_string_shortcut:
            scalar_extension_reason += (
                " The no-band string certificate independently gives the same "
                "field-independent module and graph-map description."
            )
    elif brick_scalar_extension_certified and field_independent_string_shortcut:
        scalar_extension_reason = (
            "The cited exact certificate proves that this monomial algebra is a "
            "representation-finite string algebra with no band and exactly the "
            "enumerated number of string modules. Strings and graph-map trace/"
            f"joint-kernel rules are field-independent; the {base_field} Horn "
            f"system therefore is the {splitting_field} system. Every "
            f"{splitting_field} indecomposable is also certified to be a brick."
        )
    elif absolute_string_descent_certified:
        scalar_extension_reason = (
            "The inline no-band certificate gives the complete field-independent "
            "string-module list over both fields. Every string stays "
            "indecomposable after arbitrary scalar extension, so its local "
            "endomorphism algebra has residue field equal to the ground field. "
            "The finite-field absolute-split descent theorem then replaces the "
            "brick hypothesis: connected unit groups give existence and "
            "uniqueness of forms by Lang's theorem, and Hom base change "
            "transports the exact trace/joint-kernel Horn systems."
        )
    else:
        scalar_extension_reason = (
            "Neither the pairwise-distinct-(dimension,top)-signature shortcut "
            "nor the "
            "all-brick no-band string shortcut is certified for this row. Its "
            "invariant profiles are retained only as diagnostics and cannot "
            "certify a descended algebra."
        )
    quotient = invariant_orbit_profile(fac_horn, action_split["permutation"])
    submodule = invariant_orbit_profile(sub_horn, action_split["permutation"])
    for profile, ordinary, side in (
        (quotient, ordinary_q, "quotient"),
        (submodule, ordinary_s, "submodule"),
    ):
        if profile["closed_set_count"] is None:
            profile["closed_set_count"] = sum(ordinary)
        elif profile["closed_set_count"] != sum(ordinary):
            raise RuntimeError(f"ordinary {side} Horn/profile mismatch in {name}")
    if not quotient["diagram_action_preserves_closed_family"]:
        raise RuntimeError(f"diagram action does not preserve Fac closure in {name}")
    if not submodule["diagram_action_preserves_closed_family"]:
        raise RuntimeError(f"diagram action does not preserve Sub closure in {name}")
    descent_match = (
        quotient["profile_by_selected_module_orbits"]
        == submodule["profile_by_selected_module_orbits"]
    )
    row = {
        "case": name,
        "description": specification["description"],
        "split_algebra_presentation": specification["config"],
        "semilinear_action_on_presentation": specification["presentation_action"],
        "presentation_action_audit": presentation_audit,
        "base_field": base_field,
        "splitting_field": splitting_field,
        "galois_group": (
            f"C{galois_order} generated by x -> x^{base_field_order}"
        ),
        "field_action_order_certified": field_action_order_certified,
        "action_base_field_diagram_control": action_base,
        "action_splitting_field_semilinear": action_split,
        "horn_scalar_extension_certificate": {
            "certified": scalar_extension_certified,
            "bricks_over_both_fields": bricks_certified,
            "pairwise_distinct_dimension_vector_shortcut": (
                distinct_dimension_vector_shortcut
            ),
            "pairwise_distinct_dimension_top_signature_shortcut": (
                distinct_dimension_top_signature_shortcut
            ),
            "field_independent_string_shortcut": field_independent_string_shortcut,
            "brick_scalar_extension_certified": brick_scalar_extension_certified,
            "absolute_string_descent_certified": (
                absolute_string_descent_certified
            ),
            "string_certificate": string_certificate,
            "reason": scalar_extension_reason,
        },
        "ordinary_split_profile_Q": ordinary_q,
        "ordinary_split_profile_S": ordinary_s,
        "descent_profile_Q": quotient,
        "descent_profile_S": submodule,
        "descent_OP_match": descent_match,
        "certified_counterexample": scalar_extension_certified and not descent_match,
    }
    if "design_obstruction" in specification:
        row["design_obstruction"] = specification["design_obstruction"]
    if base_field_order == 2 and splitting_field_order == 4:
        # Preserve the original quadratic artifact schema for existing readers.
        row["action_GF2_diagram_control"] = action_base
        row["action_GF4_semilinear"] = action_split
    return row


def markdown(payload: dict) -> str:
    lines = [
        f"# {payload['title']}",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        payload["conventions"],
        "",
        "This is a targeted form/descent test, not a census.",
        "",
        "| case | split indecs | module orbits | descent certified | Q invariant closed | S invariant closed | weighted OP |",
        "|---|---:|---:|---|---:|---:|---|",
    ]
    for row in payload["rows"]:
        q = row["descent_profile_Q"]
        s = row["descent_profile_S"]
        split_action = row["action_splitting_field_semilinear"]
        lines.append(
            f"| `{row['case']}` | {split_action['n_indec']} | "
            f"{q['module_orbit_count']} | "
            f"{'YES' if row['horn_scalar_extension_certificate']['certified'] else 'NO'} | "
            f"{q['invariant_closed_set_count']} | "
            f"{s['invariant_closed_set_count']} | "
            f"{'MATCH' if row['descent_OP_match'] else 'MISMATCH'} |"
        )
    for row in payload["rows"]:
        q_profile = row["descent_profile_Q"]["profile_by_selected_module_orbits"]
        s_profile = row["descent_profile_S"]["profile_by_selected_module_orbits"]
        split_action = row["action_splitting_field_semilinear"]
        cycles = split_action["cycles"]
        lines += [
            "",
            f"## {row['case']}",
            "",
            f"Presentation action: {row['semilinear_action_on_presentation']}.",
            "",
            f"{row['splitting_field']} action cycles (zero-based QPA indices): "
            f"`{cycles}`.",
            "",
            f"All {split_action['n_indec']} {row['splitting_field']}-indecomposables "
            "have one-dimensional endomorphism algebra (brick shortcut): "
            f"`{split_action['all_indecomposables_bricks']}`.",
            "",
            "Finite-field orbit/scalar-extension descent certified: "
            f"`{row['horn_scalar_extension_certificate']['certified']}`.",
            "",
            f"Invariant Fac profile, weighted by selected module orbits: `{q_profile}`.",
            "",
            f"Invariant Sub profile, weighted by selected module orbits: `{s_profile}`.",
            "",
            "The QPA matrix twist, not dimension vectors alone, identifies the "
            "permutation.  The complete Horn family was independently checked to "
            "be preserved by that permutation.",
            "",
            row["horn_scalar_extension_certificate"]["reason"],
        ]
        if "design_obstruction" in row:
            lines += [
                "",
                f"Design obstruction: {row['design_obstruction']}.",
            ]
        if "representation_finite_certificate" in row:
            certificate = row["representation_finite_certificate"]
            lines += [
                "",
                "Representation-finite Tits certificate: weak positivity is "
                f"certified, and all `{certificate['positive_root_count']}` "
                "positive roots are exactly the QPA dimension vectors.",
            ]
        if "string_representation_finite_certificate" in row:
            certificate = row["string_representation_finite_certificate"]
            lines += [
                "",
                "Representation-finite string certificate: no band and exactly "
                f"`{certificate['string_module_count']}` field-independent "
                "string modules.",
            ]
        if "connected_automorphism_obstruction" in row:
            lines += [
                "",
                "Connected-automorphism obstruction: the family "
                f"`{row['connected_automorphism_obstruction']['transvection_family']}` "
                "lies in the identity component and fixes every indecomposable "
                "isomorphism class. The explicit `GF(4)` additive-Hilbert-90 "
                "coboundary also makes the fixed form split.",
            ]
        if "forced_interface_factorization" in row:
            lines += [
                "",
                "Forced-interface factorization: "
                f"`{row['forced_interface_factorization']['identity']}`.",
            ]
        if "exact_orbit_weight_component_migration" in row:
            migration = row["exact_orbit_weight_component_migration"]
            lines += [
                "",
                "Exact invariant Horn-component migration: non-singleton "
                f"component sizes are `Q={migration['Q_nontrivial_component_sizes']}` "
                f"and `S={migration['S_nontrivial_component_sizes']}`; their "
                "profile products agree coefficientwise. The distinguished "
                "six-state factor is `[1,1,2,1,1]`.",
            ]
    lines += [
        "",
        "## Interpretation",
        "",
        "For the rows marked descent-certified, finite-field Galois descent is "
        "controlled. In the brick case the Brauer/norm and Hilbert-90 arguments "
        "apply; in the absolute-split case Lang's theorem applies to connected "
        "local unit groups. Thus split indecomposable orbits "
        "are exactly descended indecomposables, and invariant Fac/Sub closed sets "
        "are exactly the corresponding closed subcategories of the fixed algebra."
        + (
            f" {payload['interpretation_tail']}"
            if payload.get("interpretation_tail")
            else ""
        ),
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    nextclosure_regression_check()
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument(
        "--mode", choices=("quadratic", "c3", "mixing", "livefork"), default="quadratic"
    )
    parser.add_argument("--json", type=Path)
    parser.add_argument("--markdown", type=Path)
    arguments = parser.parse_args()

    route_certificate = None
    if arguments.mode == "quadratic":
        d4_horns = generated_horns("D4", D4, arguments.timeout)
        fork_horns = certified_fork_horns()
        horns = {
            "D4_leaf_swap": d4_horns,
            "auslander_A3_fork_arm_swap": fork_horns,
            "crossing_double_arm_swap": generated_horns(
                "crossing", CROSSING, arguments.timeout
            ),
            "bowtie_cycle_arm_swap": generated_horns(
                "bowtie_cycle", BOWTIE_CYCLE, arguments.timeout
            ),
            "bowtie_cross_arm_swap": generated_horns(
                "bowtie_cross", BOWTIE_CROSS, arguments.timeout
            ),
            "commutative_square_arm_swap": generated_horns(
                "commutative_square", COMMUTATIVE_SQUARE, arguments.timeout
            ),
            "star_tail_short_arm_swap": generated_horns(
                "star_tail", STAR_TAIL, arguments.timeout
            ),
            "commutative_square_tail_arm_swap": generated_horns(
                "commutative_square_tail", COMMUTATIVE_SQUARE_TAIL, arguments.timeout
            ),
        }
        rows = [
            run_case(
                "D4_leaf_swap", CASES["D4_leaf_swap"], d4_horns, arguments.timeout
            ),
            run_case(
                "auslander_A3_fork_arm_swap",
                CASES["auslander_A3_fork_arm_swap"],
                fork_horns,
                arguments.timeout,
            ),
        ]
        for name in [
            "crossing_double_arm_swap",
            "bowtie_cycle_arm_swap",
            "bowtie_cross_arm_swap",
            "commutative_square_arm_swap",
            "star_tail_short_arm_swap",
            "commutative_square_tail_arm_swap",
        ]:
            rows.append(run_case(name, CASES[name], horns[name], arguments.timeout))
        for row in rows[:2]:
            expected = EXPECTED_CONTROL_PROFILES[row["case"]]
            if row["descent_profile_Q"]["profile_by_selected_module_orbits"] != expected:
                raise RuntimeError(f"mandatory Q control regression in {row['case']}")
            if row["descent_profile_S"]["profile_by_selected_module_orbits"] != expected:
                raise RuntimeError(f"mandatory S control regression in {row['case']}")
        output_json = arguments.json or DEFAULT_JSON
        output_markdown = arguments.markdown or DEFAULT_MD
        title = "Quadratic Galois-orbit OP probe"
        field = "GF(4)/GF(2)"
        conventions = (
            "Conventions: right modules. The split algebras are taken over "
            "`GF(4)`. The generator of `Gal(GF(4)/GF(2))` acts on scalars by "
            "`x -> x^2` and on the bound quiver by the displayed diagram "
            "involution. The descended rank is the number of selected Galois "
            "orbits of split indecomposables."
        )
        scope = (
            "two mandatory controls and six theoretically selected C2 actions; "
            "not a census"
        )
        command = (
            "bash tools/uv-run python "
            "experiments/op-invariance/galois_orbit_profile_probe.py"
        )
        interpretation_tail = (
            "The uncertified crossed-bowtie diagnostic is not a "
            "descended-algebra claim."
        )
    elif arguments.mode == "c3":
        d4_horns = generated_horns("D4", D4, arguments.timeout)
        crossing_core_horns = generated_horns(
            "crossing_c3_fixed_core", CROSSING, arguments.timeout
        )
        fan_horns = generated_horns(
            "crossing_c3_sink_fan", CROSSING_C3_SINK_FAN, arguments.timeout
        )
        rows = [
            run_case("D4_triality", CASES["D4_triality"], d4_horns, arguments.timeout),
            run_case(
                "crossing_C3_sink_fan",
                CASES["crossing_C3_sink_fan"],
                fan_horns,
                arguments.timeout,
            ),
        ]
        rows[1]["representation_finite_certificate"] = (
            crossing_c3_tits_certificate(
                rows[1]["action_splitting_field_semilinear"]["dimension_vectors"]
            )
        )
        for side in ("descent_profile_Q", "descent_profile_S"):
            if rows[0][side]["profile_by_selected_module_orbits"] != (
                EXPECTED_C3_CONTROL_PROFILE
            ):
                raise RuntimeError(f"mandatory D4 triality regression on {side}")
        chain_profile = [1] * 6
        expected_fac = convolve_profiles(crossing_core_horns[0], chain_profile)
        expected_sub = convolve_profiles(crossing_core_horns[1], chain_profile)
        if rows[1]["descent_profile_Q"]["profile_by_selected_module_orbits"] != expected_fac:
            raise RuntimeError("C3 fan/crossing Fac factorization regression")
        if rows[1]["descent_profile_S"]["profile_by_selected_module_orbits"] != expected_sub:
            raise RuntimeError("C3 fan/crossing Sub factorization regression")
        core_identity = list(range(crossing_core_horns[2]["n"]))
        core_component_audits = {
            "Q": compressed_orbit_horn_audit(crossing_core_horns[2], core_identity),
            "S": compressed_orbit_horn_audit(crossing_core_horns[3], core_identity),
        }
        for side, row_key in (("Q", "descent_profile_Q"), ("S", "descent_profile_S")):
            core_profiles = sorted(
                tuple(component["closed_profile"])
                for component in core_component_audits[side]["dependency_components"]
            )
            fan_profiles = sorted(
                tuple(component["closed_profile"])
                for component in rows[1][row_key]["dependency_components"]
            )
            if fan_profiles != sorted(core_profiles + [tuple(chain_profile)]):
                raise RuntimeError(
                    f"C3 fan/crossing {side} dependency-component regression"
                )
        new_chain_components = {}
        for side, row_key in (("Q", "descent_profile_Q"), ("S", "descent_profile_S")):
            candidates = [
                component
                for component in rows[1][row_key]["dependency_components"]
                if component["size"] == 5
                and component["closed_profile"] == chain_profile
                and component["closed_sets_totally_ordered_by_inclusion"]
            ]
            if len(candidates) != 1:
                raise RuntimeError(f"C3 fan {side} chain-component regression")
            new_chain_components[side] = candidates[0]
        rows[1]["forced_interface_factorization"] = {
            "verified": True,
            "dependency_component_extension_verified": True,
            "factor": "1+q+q^2+q^3+q^4+q^5",
            "identity": (
                "R_descent(crossing_C3_sink_fan;q) = "
                "(1+q+q^2+q^3+q^4+q^5) R(crossing;q)"
            ),
            "fixed_crossing_profile_Q": crossing_core_horns[0],
            "fixed_crossing_profile_S": crossing_core_horns[1],
            "fixed_crossing_dependency_components_Q": core_component_audits["Q"][
                "dependency_components"
            ],
            "fixed_crossing_dependency_components_S": core_component_audits["S"][
                "dependency_components"
            ],
            "new_chain_component_Q": new_chain_components["Q"],
            "new_chain_component_S": new_chain_components["S"],
        }
        output_json = arguments.json or DEFAULT_C3_JSON
        output_markdown = arguments.markdown or DEFAULT_C3_MD
        title = "Cubic Galois-orbit OP probe"
        field = "GF(8)/GF(2)"
        conventions = (
            "Conventions: right modules. The split algebras are taken over "
            "`GF(8)`. The generator of `Gal(GF(8)/GF(2))` acts on scalars by "
            "`x -> x^2` and on the bound quiver by the displayed order-three "
            "diagram action. The descended rank is the number of selected "
            "Galois orbits of split indecomposables."
        )
        scope = (
            "mandatory hereditary D4 triality and one theoretically designed "
            "nonhereditary C3-fan attachment; not a census"
        )
        command = (
            "bash tools/uv-run python "
            "experiments/op-invariance/galois_orbit_profile_probe.py --mode c3"
        )
        interpretation_tail = ""
    elif arguments.mode == "mixing":
        lollipop_horns = generated_horns(
            "lollipop_loop_transvection", LOLLIPOP_TRANSVECTION, arguments.timeout
        )
        target_horns = generated_horns(
            "crossing_loop_transvection",
            CROSSING_LOOP_TRANSVECTION,
            arguments.timeout,
        )
        rows = [
            run_case(
                "lollipop_loop_transvection",
                CASES["lollipop_loop_transvection"],
                lollipop_horns,
                arguments.timeout,
            ),
            run_case(
                "crossing_loop_transvection",
                CASES["crossing_loop_transvection"],
                target_horns,
                arguments.timeout,
            ),
        ]
        expected_profiles = {
            "lollipop_loop_transvection": EXPECTED_MIXING_CONTROL_PROFILE,
            "crossing_loop_transvection": EXPECTED_MIXING_TARGET_PROFILE,
        }
        for row in rows:
            expected = expected_profiles[row["case"]]
            if row["ordinary_split_profile_Q"] != expected:
                raise RuntimeError(f"mixing Q profile regression in {row['case']}")
            if row["ordinary_split_profile_S"] != expected:
                raise RuntimeError(f"mixing S profile regression in {row['case']}")
            if row["descent_profile_Q"]["profile_by_selected_module_orbits"] != expected:
                raise RuntimeError(f"mixing descended Q regression in {row['case']}")
            if row["descent_profile_S"]["profile_by_selected_module_orbits"] != expected:
                raise RuntimeError(f"mixing descended S regression in {row['case']}")
            split_action = row["action_splitting_field_semilinear"]
            if split_action["permutation"] != list(range(split_action["n_indec"])):
                raise RuntimeError(
                    f"connected transvection moved an indecomposable in {row['case']}"
                )
            string_certificate = row["horn_scalar_extension_certificate"][
                "string_certificate"
            ]
            if not (
                string_certificate
                and string_certificate["representation_finite_by_string_no_band"]
                and string_certificate["string_module_count"]
                == split_action["n_indec"]
            ):
                raise RuntimeError(
                    f"string finite-type certificate failed in {row['case']}"
                )
            row["string_representation_finite_certificate"] = {
                "certified": True,
                **string_certificate,
            }
            row["connected_automorphism_obstruction"] = {
                "certified": True,
                "transvection_family": "tau_t(x)=x+t*x^2, t in G_a",
                "family_law": "tau_s tau_t=tau_(s+t) because x^3=0",
                "algebraic_group_component": "image lies in Aut(B)^0",
                "consequence": (
                    "Aut(B)^0 fixes every indecomposable isomorphism class when "
                    "B is representation-finite"
                ),
                "observed_module_permutation": split_action["permutation"],
                "explicit_GF4_coboundary": (
                    "choose t in GF(4) with t^2+t=1; conjugation by tau_t sends "
                    "tau_1 composed with Frobenius to pure Frobenius"
                ),
                "fixed_form_is_split": True,
            }
        route_certificate = {
            "direct_arrow_space_no_go": {
                "status": "proved/agent",
                "statement": (
                    "A split basic representation-finite algebra has at most one "
                    "Gabriel arrow for each ordered pair of vertices."
                ),
                "proof": (
                    "Two independent arrows survive after killing all other "
                    "vertices, all other radical generators, and rad^2, giving "
                    "the two-arrow Kronecker algebra (or the two-loop radical-"
                    "square-zero local algebra). This representation-infinite "
                    "quotient contradicts representation-finiteness."
                ),
            },
            "connected_automorphism_no_go": {
                "status": "proved/agent",
                "statement": (
                    "The identity component Aut(B)^0 fixes every indecomposable "
                    "isomorphism class of a representation-finite algebra B."
                ),
                "proof": (
                    "The twist action has finite image in Sym(ind B). Its kernel "
                    "is a finite-index constructible subgroup of Aut(B), hence "
                    "closed and open; it contains the identity component."
                ),
                "application": (
                    "Every additive arrow/path transvection tau_t belongs to a "
                    "G_a subgroup and therefore cannot create nontrivial module "
                    "orbits."
                ),
            },
            "connected_cocycle_forms_split": {
                "status": "proved/agent",
                "statement": (
                    "A finite-field Galois cocycle valued in Aut(B)^0 is "
                    "cohomologically trivial, so the corresponding form of a "
                    "split base algebra is split."
                ),
                "proof": (
                    "Lang's theorem gives H^1(k,Aut(B)^0)=1 for the connected "
                    "algebraic group Aut(B)^0."
                ),
                "search_consequence": (
                    "A genuinely nonsplit relation-mixing form must meet a "
                    "nonidentity component of Aut(B)."
                ),
            },
            "absolute_split_descent_extension": {
                "status": "proved/agent",
                "statement": (
                    "The finite-field brick-orbit descent theorem remains valid "
                    "when every split indecomposable is absolutely "
                    "indecomposable, equivalently End/rad is the splitting field."
                ),
                "proof": (
                    "Local unit groups are connected, so Lang gives existence "
                    "and uniqueness of stabilizer forms; the semisimple "
                    "endomorphism-quotient comparison forces multiplicity-one "
                    "Galois orbits, and faithful flatness transports Fac/Sub "
                    "closure for direct sums."
                ),
                "application": (
                    "The no-band string certificates make every listed module "
                    "field-independent and absolutely indecomposable, despite "
                    "endomorphism dimensions larger than one."
                ),
            },
            "transvection_form_trivialization": {
                "status": "proved/agent",
                "statement": (
                    "For GF(4)/GF(2), the semilinear cocycle tau_1 is a "
                    "coboundary in the additive transvection subgroup."
                ),
                "calculation": (
                    "Choose t with t^2+t=1. Then tau_t (tau_1 F) tau_t^{-1} "
                    "=tau_(t+1+t^2) F=F."
                ),
                "consequence": (
                    "The fixed algebra of the displayed relation-mixing action "
                    "is isomorphic to the split GF(2) form."
                ),
            },
        }
        output_json = arguments.json or DEFAULT_MIXING_JSON
        output_markdown = arguments.markdown or DEFAULT_MIXING_MD
        title = "Relation-mixing Galois-orbit OP probe"
        field = "GF(4)/GF(2)"
        conventions = (
            "Conventions: right modules over `GF(4)`. The semilinear generator "
            "acts by `lambda -> lambda^2`, fixes the bound-quiver diagram, and "
            "sends the truncated loop matrix `X` to `X^(2)+X^(2)^2`. The "
            "descended rank is the number of selected module orbits."
        )
        scope = (
            "one truncated-loop first-contact control and one non-palindromic "
            "crossing-loop target; not an arrow-space census"
        )
        command = (
            "bash tools/uv-run python "
            "experiments/op-invariance/galois_orbit_profile_probe.py --mode mixing"
        )
        interpretation_tail = (
            "Both genuine path transvections act trivially on indecomposable "
            "isomorphism classes, exactly as the connected-automorphism theorem "
            "predicts."
        )
    else:
        fork_horns = generated_horns(
            "crossing_c2_live_fork", CROSSING_C2_LIVE_FORK, arguments.timeout
        )
        diamond_horns = generated_horns(
            "crossing_c2_live_diamond",
            CROSSING_C2_LIVE_DIAMOND,
            arguments.timeout,
        )
        diamond_tail_horns = generated_horns(
            "crossing_c2_live_diamond_tail",
            CROSSING_C2_LIVE_DIAMOND_TAIL,
            arguments.timeout,
        )
        rows = [
            run_case(
                "crossing_C2_live_fork",
                CASES["crossing_C2_live_fork"],
                fork_horns,
                arguments.timeout,
            ),
            run_case(
                "crossing_C2_live_diamond",
                CASES["crossing_C2_live_diamond"],
                diamond_horns,
                arguments.timeout,
            ),
            run_case(
                "crossing_C2_live_diamond_tail",
                CASES["crossing_C2_live_diamond_tail"],
                diamond_tail_horns,
                arguments.timeout,
            ),
        ]
        for row in rows:
            row["representation_finite_certificate"] = (
                live_interface_tits_certificate(
                    CASES[row["case"]]["config"],
                    row["action_splitting_field_semilinear"]["dimension_vectors"],
                )
            )
            if not row["horn_scalar_extension_certificate"]["certified"]:
                raise RuntimeError(
                    f"live-interface scalar-extension certificate failed in {row['case']}"
                )

        expected_nontrivial_component_sizes = {
            "crossing_C2_live_fork": {"Q": [26], "S": [22, 4]},
            "crossing_C2_live_diamond": {"Q": [30, 3], "S": [29, 4]},
            "crossing_C2_live_diamond_tail": {"Q": [34, 6, 2], "S": [38, 4]},
        }
        for row in rows:
            nontrivial_profiles = {}
            for side in ("Q", "S"):
                components = row[f"descent_profile_{side}"]["dependency_components"]
                selected = [
                    component for component in components if component["size"] > 1
                ]
                sizes = [component["size"] for component in selected]
                if sizes != expected_nontrivial_component_sizes[row["case"]][side]:
                    raise RuntimeError(
                        f"live-interface {side} dependency-component regression "
                        f"in {row['case']}: {sizes}"
                    )
                profile = [1]
                for component in selected:
                    profile = convolve_profiles(profile, component["closed_profile"])
                nontrivial_profiles[side] = profile
            if nontrivial_profiles["Q"] != nontrivial_profiles["S"]:
                raise RuntimeError(
                    f"live-interface component migration regression in {row['case']}"
                )
            row["exact_orbit_weight_component_migration"] = {
                "verified": True,
                "Q_nontrivial_component_sizes": expected_nontrivial_component_sizes[
                    row["case"]
                ]["Q"],
                "S_nontrivial_component_sizes": expected_nontrivial_component_sizes[
                    row["case"]
                ]["S"],
                "common_nontrivial_component_product_profile": nontrivial_profiles["Q"],
                "identity": (
                    "the products of all non-singleton invariant Horn-component "
                    "profiles agree coefficientwise; singleton components give "
                    "the same Boolean toggles on both sides"
                ),
                "distinguished_migrating_factor": [1, 1, 2, 1, 1],
            }
        output_json = arguments.json or DEFAULT_LIVE_FORK_JSON
        output_markdown = arguments.markdown or DEFAULT_LIVE_FORK_MD
        title = "Live-interface quadratic Galois-orbit OP probe"
        field = "GF(4)/GF(2)"
        conventions = (
            "Conventions: right modules over `GF(4)`. Frobenius `x -> x^2` "
            "is composed with the diagram involution exchanging the two live "
            "fork leaves. Descended rank is the number of selected module orbits."
        )
        scope = (
            "a maximal live C2 fork, its commutative-mesh closure, and one "
            "post-mesh tail continuation on the non-palindromic crossing core; "
            "not a census"
        )
        command = (
            "bash tools/uv-run python "
            "experiments/op-invariance/galois_orbit_profile_probe.py --mode livefork"
        )
        interpretation_tail = (
            "The positive-definite finite-type and live-interface certificates are recorded in "
            "the accompanying note."
        )
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "title": title,
        "field": field,
        "module_convention": "right modules",
        "closure_convention": (
            "quotients/submodules of finite direct sums; rank counts descended "
            "indecomposables, hence selected split-module orbits"
        ),
        "backend": "QPA exact module twists + exact Fac/Sub Horn systems",
        "scope": scope,
        "conventions": conventions,
        "command": command,
        "interpretation_tail": interpretation_tail,
        "rows": rows,
    }
    if route_certificate is not None:
        payload["route_certificate"] = route_certificate
    if arguments.mode == "quadratic":
        payload["source_horn_certificate"] = str(
            SOURCE_HORN_JSON.relative_to(REPO_ROOT)
        )
    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_markdown.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    output_markdown.write_text(markdown(payload), encoding="utf-8")
    print(json.dumps({
        row["case"]: {
            "cycles": row["action_splitting_field_semilinear"]["cycles"],
            "Q": row["descent_profile_Q"]["profile_by_selected_module_orbits"],
            "S": row["descent_profile_S"]["profile_by_selected_module_orbits"],
            "match": row["descent_OP_match"],
        }
        for row in rows
    }, indent=2))


if __name__ == "__main__":
    main()
