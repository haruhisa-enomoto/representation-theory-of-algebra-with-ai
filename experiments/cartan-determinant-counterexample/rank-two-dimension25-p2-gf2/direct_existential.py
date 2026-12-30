#!/usr/bin/env python3
"""Direct existential GF(2) resolution pilot for Route 2.

The positive control is complete and small.  The P2 lane (added below) uses
the same encoding but is deliberately only a measured, fixed-Betti-template
pilot.  All modules are right modules, following QPA's row-action convention.
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from dataclasses import dataclass
from importlib.metadata import version
from pathlib import Path
from typing import Iterable

import qpa
import z3


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.bounded_global_dimension_qpa import (  # noqa: E402
    bounded_right_global_dimension,
)


def xor_bv(rows: Iterable[z3.BitVecRef], width: int) -> z3.BitVecRef:
    answer = z3.BitVecVal(0, width)
    for row in rows:
        answer = answer ^ row
    return answer


def selected_row(
    selector: z3.BitVecRef,
    rows: list[z3.BitVecRef],
    output_width: int,
) -> z3.BitVecRef:
    """Return one row of a GF(2) matrix product."""

    zero = z3.BitVecVal(0, output_width)
    return xor_bv(
        (
            z3.If(
                z3.Extract(index, index, selector)
                == z3.BitVecVal(1, 1),
                row,
                zero,
            )
            for index, row in enumerate(rows)
        ),
        output_width,
    )


def scalar_bit(value: qpa.Scalar) -> int:
    representative = value.representative
    if representative is None:
        raise ValueError("expected a prime-field scalar")
    return int(representative) & 1


@dataclass(frozen=True)
class BasisPath:
    label: str
    start: int
    target: int
    degree: int


@dataclass
class AlgebraFamily:
    """A fixed path basis and its tail-dependent multiplication table."""

    label: str
    basis: tuple[BasisPath, ...]
    # Vector-valued ANF: (i,j) -> ((tail monomial mask, output mask), ...).
    multiplication_anf: dict[tuple[int, int], tuple[tuple[int, int], ...]]
    tail_count: int
    tail_names: tuple[str, ...]
    tail_bits: list[z3.BoolRef] | None = None

    @classmethod
    def from_qpa(cls, quotient: qpa.QuotientAlgebra, label: str) -> AlgebraFamily:
        canonical = quotient.canonical_basis()
        if canonical is None:
            raise RuntimeError("QPA did not return a finite canonical basis")
        vertex_order = {
            (vertex.name if hasattr(vertex, "name") else str(vertex)): index
            for index, vertex in enumerate(quotient.quiver.vertices)
        }
        basis = tuple(
            BasisPath(
                label=element.leading_monomial.print_obj(),
                start=vertex_order[
                    (
                        element.leading_monomial.source.name
                        if hasattr(element.leading_monomial.source, "name")
                        else str(element.leading_monomial.source)
                    )
                ],
                target=vertex_order[
                    (
                        element.leading_monomial.target.name
                        if hasattr(element.leading_monomial.target, "name")
                        else str(element.leading_monomial.target)
                    )
                ],
                degree=int(element.leading_monomial.length),
            )
            for element in canonical
        )
        canonical_object = quotient.canonical_basis_object()
        multiplication = {}
        for left_index, left in enumerate(canonical):
            for right_index, right in enumerate(canonical):
                coefficients = canonical_object.coefficients(left * right)
                mask = sum(
                    scalar_bit(coefficient) << index
                    for index, coefficient in enumerate(coefficients)
                )
                if mask:
                    multiplication[left_index, right_index] = ((0, mask),)
        return cls(
            label=label,
            basis=basis,
            multiplication_anf=multiplication,
            tail_count=0,
            tail_names=(),
        )

    def opposite(self) -> AlgebraFamily:
        return AlgebraFamily(
            label=f"{self.label}^op",
            basis=tuple(
                BasisPath(
                    label=f"op({path.label})",
                    start=path.target,
                    target=path.start,
                    degree=path.degree,
                )
                for path in self.basis
            ),
            multiplication_anf={
                (left, right): terms
                for (right, left), terms in self.multiplication_anf.items()
            },
            tail_count=self.tail_count,
            tail_names=self.tail_names,
        )

    @property
    def vertex_basis_indices(self) -> tuple[int, int]:
        answer = []
        for vertex in range(2):
            matches = [
                index
                for index, path in enumerate(self.basis)
                if path.degree == 0
                and path.start == vertex
                and path.target == vertex
            ]
            if len(matches) != 1:
                raise RuntimeError("path basis has no unique vertex anchor")
            answer.append(matches[0])
        return tuple(answer)  # type: ignore[return-value]

    def projective_dimensions(self) -> tuple[int, int]:
        return tuple(
            sum(path.start == vertex for path in self.basis)
            for vertex in range(2)
        )  # type: ignore[return-value]

    def radical_corner_basis(self, target: int, source: int) -> tuple[int, ...]:
        """Basis of e_target J e_source, for maps P_source -> P_target."""

        return tuple(
            index
            for index, path in enumerate(self.basis)
            if path.start == target
            and path.target == source
            and path.degree > 0
        )


@dataclass(frozen=True)
class RawBipartitePath:
    start: int
    word: tuple[int, ...]
    label: str

    @property
    def target(self) -> int:
        return (self.start + len(self.word)) % 2


def gf2_reduce(vector: int, rows: tuple[int, ...]) -> int:
    value = int(vector)
    for row in rows:
        pivot = row.bit_length() - 1
        if value >> pivot & 1:
            value ^= row
    return value


def gf2_compress(vector: int, positions: tuple[int, ...]) -> int:
    return sum(
        ((vector >> position) & 1) << index
        for index, position in enumerate(positions)
    )


def gf2_inverse_rows(columns: tuple[int, ...]) -> tuple[int, ...]:
    dimension = len(columns)
    rows = [
        sum(((columns[column] >> row) & 1) << column for column in range(dimension))
        | (1 << (dimension + row))
        for row in range(dimension)
    ]
    for column in range(dimension):
        pivot = next(
            (row for row in range(column, dimension) if rows[row] >> column & 1),
            None,
        )
        if pivot is None:
            raise ValueError("fixed path representatives are not a quotient basis")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        for row in range(dimension):
            if row != column and rows[row] >> column & 1:
                rows[row] ^= rows[column]
    return tuple(row >> dimension for row in rows)


def gf2_apply_rows(rows: tuple[int, ...], vector: int) -> int:
    return sum(((row & vector).bit_count() & 1) << index for index, row in enumerate(rows))


def vector_anf(values: list[int], variable_count: int) -> tuple[tuple[int, int], ...]:
    coefficients = list(map(int, values))
    for bit in range(variable_count):
        for mask in range(1 << variable_count):
            if mask >> bit & 1:
                coefficients[mask] ^= coefficients[mask ^ (1 << bit)]
    return tuple(
        (mask, value) for mask, value in enumerate(coefficients) if value
    )


def evaluate_vector_anf(
    terms: tuple[tuple[int, int], ...],
    assignment: int,
) -> int:
    answer = 0
    for monomial, value in terms:
        if assignment & monomial == monomial:
            answer ^= value
    return answer


def p2_tail_from_free_assignment(assignment: int) -> int:
    """Embed eight free coordinates in the canonical 17-coordinate tail."""

    if assignment < 0 or assignment >= 256:
        raise ValueError("P2 free-tail assignment lies outside GF(2)^8")
    tail = ((assignment >> 0) & 1) * (
        (1 << 0) | (1 << 3) | (1 << 4) | (1 << 7)
    )
    for index, tail_coordinate in enumerate(range(8, 14), start=1):
        tail |= ((assignment >> index) & 1) << tail_coordinate
    repeated = (assignment >> 7) & 1
    tail |= repeated << 14
    tail |= repeated << 16
    return tail


def p2_raw_paths(
    bipartite_words,
    arrow_names: tuple[tuple[str, ...], tuple[str, ...]],
) -> tuple[RawBipartitePath, ...]:
    paths = []
    for degree in range(7):
        for start in range(2):
            for word in bipartite_words((2, 2), start, degree):
                vertex = start
                names = []
                for arrow in word:
                    names.append(arrow_names[vertex][arrow])
                    vertex = 1 - vertex
                paths.append(
                    RawBipartitePath(
                        start=start,
                        word=tuple(word),
                        label=(
                            f"v{start}" if degree == 0 else "*".join(names)
                        ),
                    )
                )
    if len(paths) != 254:
        raise RuntimeError(f"P2 truncated path count changed: {len(paths)}")
    return tuple(paths)


def qpa_anchor_table(
    quotient: qpa.QuotientAlgebra,
    anchors: tuple[BasisPath, ...],
) -> tuple[dict[tuple[int, int], int], dict]:
    """Express QPA multiplication in a specified path basis."""

    canonical = quotient.canonical_basis()
    if canonical is None or len(canonical) != len(anchors):
        raise RuntimeError("QPA quotient dimension changed during anchor audit")
    canonical_object = quotient.canonical_basis_object()

    def element(path: BasisPath) -> qpa.QuotientElement:
        if path.degree == 0:
            return quotient.generator(path.label)
        names = path.label.split("*")
        value = quotient.generator(names[0])
        for name in names[1:]:
            value = value * quotient.generator(name)
        return value

    anchor_elements = [element(path) for path in anchors]
    columns = tuple(
        sum(
            scalar_bit(coefficient) << index
            for index, coefficient in enumerate(
                canonical_object.coefficients(anchor)
            )
        )
        for anchor in anchor_elements
    )
    inverse = gf2_inverse_rows(columns)
    multiplication = {}
    for left_index, left in enumerate(anchor_elements):
        for right_index, right in enumerate(anchor_elements):
            canonical_mask = sum(
                scalar_bit(coefficient) << index
                for index, coefficient in enumerate(
                    canonical_object.coefficients(left * right)
                )
            )
            anchor_mask = gf2_apply_rows(inverse, canonical_mask)
            if anchor_mask:
                multiplication[left_index, right_index] = anchor_mask
    return multiplication, {
        "dimension": int(quotient.dimension()),
        "anchor_count": len(anchors),
        "anchors_are_basis": True,
        "canonical_basis_labels": [
            element.leading_monomial.print_obj() for element in canonical
        ],
    }


def build_p2_family() -> tuple[AlgebraFamily, dict, object]:
    """Compile the complete 8-dimensional flat tail slice into vector ANFs."""

    from lib.cartan_rank_two import (  # noqa: PLC0415
        gf2_bipartite_qpa_quotient,
        gf2_minimal_bipartite_relation_layers,
    )
    from lib.cartan_rank_two.d25_filtered_cover import (  # noqa: PLC0415
        MultiTailSlot,
        P2_PROFILE,
        _activate_profile,
        deserialize_signature,
        filtered_relation_components,
    )

    started = time.perf_counter()
    cost_path = (
        ROOT
        / "data/cartan-determinant-counterexample/"
        "rank-two-dimension25-p2-gf2-cover-cost.json"
    )
    closure_path = (
        ROOT
        / "data/cartan-determinant-counterexample/"
        "rank-two-dimension25-p2-gf2-closure.json"
    )
    cost = json.loads(cost_path.read_text())
    closure = json.loads(closure_path.read_text())
    profile = next(
        row for row in cost["profiles"] if row["label"] == P2_PROFILE.label
    )
    source_orbit = profile["orbits"][0]
    _activate_profile(P2_PROFILE)
    signature = (
        *deserialize_signature(source_orbit["signature"]),
        ((), ()),
    )
    minimal = gf2_minimal_bipartite_relation_layers(
        signature,
        P2_PROFILE.arrows,
    )
    slots = tuple(
        MultiTailSlot(**row)
        for row in source_orbit["full_multi_jump"]["tail_slots"]
    )

    generated_tails = tuple(
        p2_tail_from_free_assignment(assignment) for assignment in range(256)
    )
    recorded_tails = tuple(
        map(int, closure["staged_validity"]["terminal_flat_tails"])
    )
    if set(generated_tails) != set(recorded_tails):
        raise RuntimeError(
            "the stated eight-dimensional equations changed the flat slice"
        )

    relations_by_assignment = [
        filtered_relation_components(minimal, slots, tail)
        for tail in generated_tails
    ]

    homogeneous_quotient = gf2_bipartite_qpa_quotient(
        relations_by_assignment[0],
        P2_PROFILE.arrows,
        names_by_start=P2_PROFILE.arrow_names,
    )
    homogeneous_basis = homogeneous_quotient.canonical_basis()
    if homogeneous_basis is None or len(homogeneous_basis) != 25:
        raise RuntimeError("homogeneous P2 quotient lost its path basis")
    anchor_labels = tuple(
        element.leading_monomial.print_obj() for element in homogeneous_basis
    )
    vertex_order = {
        (vertex.name if hasattr(vertex, "name") else str(vertex)): index
        for index, vertex in enumerate(homogeneous_quotient.quiver.vertices)
    }
    anchors = tuple(
        BasisPath(
            label=element.leading_monomial.print_obj(),
            start=vertex_order[
                (
                    element.leading_monomial.source.name
                    if hasattr(element.leading_monomial.source, "name")
                    else str(element.leading_monomial.source)
                )
            ],
            target=vertex_order[
                (
                    element.leading_monomial.target.name
                    if hasattr(element.leading_monomial.target, "name")
                    else str(element.leading_monomial.target)
                )
            ],
            degree=int(element.leading_monomial.length),
        )
        for element in homogeneous_basis
    )

    multiplication_values = {
        (left, right): [0] * 256
        for left, left_path in enumerate(anchors)
        for right, right_path in enumerate(anchors)
        if left_path.target == right_path.start
    }
    qpa_audits = []
    sample_assignments = {0, generated_tails.index(9984)}
    distinct_canonical_bases = set()
    for assignment, relations in enumerate(relations_by_assignment):
        quotient = gf2_bipartite_qpa_quotient(
            relations,
            P2_PROFILE.arrows,
            names_by_start=P2_PROFILE.arrow_names,
        )
        qpa_table, audit = qpa_anchor_table(quotient, anchors)
        distinct_canonical_bases.add(tuple(audit["canonical_basis_labels"]))
        for pair, values in multiplication_values.items():
            values[assignment] = qpa_table.get(pair, 0)
        if assignment in sample_assignments:
            qpa_audits.append(
                {
                    "free_assignment": assignment,
                    "tail_integer": generated_tails[assignment],
                    **audit,
                    "multiplication_source": "QPA",
                }
            )

    multiplication_anf = {
        pair: terms
        for pair, values in multiplication_values.items()
        if (terms := vector_anf(values, 8))
    }
    for pair, values in multiplication_values.items():
        terms = multiplication_anf.get(pair, ())
        if any(
            evaluate_vector_anf(terms, assignment) != value
            for assignment, value in enumerate(values)
        ):
            raise RuntimeError("P2 multiplication ANF interpolation failed")
    family = AlgebraFamily(
        label="D25-P2-flat-family",
        basis=anchors,
        multiplication_anf=multiplication_anf,
        tail_count=8,
        tail_names=(
            "t0=t3=t4=t7",
            "t8",
            "t9",
            "t10",
            "t11",
            "t12",
            "t13",
            "t14=t16",
        ),
    )

    checked = closure["qpa_checked_terminal_flat_presentations"]
    if (
        len(checked) != 256
        or {int(row["tail"]) for row in checked} != set(generated_tails)
        or any(not row["exact_target"] for row in checked)
    ):
        raise RuntimeError("the maintained all-tail QPA structure audit changed")

    anf_terms = [
        (monomial, output)
        for terms in multiplication_anf.values()
        for monomial, output in terms
    ]
    arrow_indices = [
        index for index, path in enumerate(anchors) if path.degree == 1
    ]
    arrow_action_pairs = [
        (basis_index, arrow_index)
        for basis_index, basis_path in enumerate(anchors)
        for arrow_index in arrow_indices
        if basis_path.target == anchors[arrow_index].start
    ]
    arrow_action_terms = sum(
        len(multiplication_anf.get(pair, ())) for pair in arrow_action_pairs
    )
    metadata = {
        "family_build_seconds": time.perf_counter() - started,
        "source_cost": str(cost_path.relative_to(ROOT)),
        "source_closure": str(closure_path.relative_to(ROOT)),
        "tail_equations": {
            "free": [f"t{index}" for index in range(8, 14)],
            "equalities": ["t14=t16", "t0=t3=t4=t7"],
            "zero": ["t1", "t2", "t5", "t6", "t15"],
            "dimension": 8,
            "point_count": 256,
            "matches_recorded_terminal_flat_slice": True,
        },
        "truncated_path_count": 254,
        "quotient_dimension_each_tail": 25,
        "implied_ideal_rank_each_tail": 229,
        "fixed_anchor_count": len(anchors),
        "fixed_anchor_labels": list(anchor_labels),
        "anchors_form_basis_for_all_256_tails": True,
        "qpa_anchored_multiplication_tail_count": 256,
        "distinct_qpa_canonical_path_bases": len(distinct_canonical_bases),
        "multiplication": {
            "composable_basis_pairs": len(multiplication_values),
            "nonzero_anf_pairs": len(multiplication_anf),
            "vector_anf_terms": len(anf_terms),
            "maximum_anf_terms_per_product": max(
                map(len, multiplication_anf.values()), default=0
            ),
            "maximum_tail_monomial_degree": max(
                (monomial.bit_count() for monomial, _output in anf_terms),
                default=0,
            ),
            "arrow_action_pairs": len(arrow_action_pairs),
            "arrow_action_vector_anf_terms": arrow_action_terms,
        },
        "qpa_anchor_audits": qpa_audits,
        "canonical_artifact_qpa_scope": {
            "qpa_checked_terminal_flat_presentations": closure["counts"][
                "terminal_flat_raw_tails"
            ],
            "dimension": 25,
            "qpa_row_projective_cartan": [[5, 9], [4, 7]],
            "repository_cartan": [[5, 4], [9, 7]],
            "radical_layers": [list(row) for row in P2_PROFILE.layers],
        },
    }
    context = {
        "profile": P2_PROFILE,
        "minimal": minimal,
        "slots": slots,
        "relations_by_assignment": relations_by_assignment,
        "generated_tails": generated_tails,
        "gf2_bipartite_qpa_quotient": gf2_bipartite_qpa_quotient,
    }
    return family, metadata, context


@dataclass
class ProjectiveTerm:
    family: AlgebraFamily
    betti: tuple[int, int]

    def __post_init__(self) -> None:
        self.copies = tuple(
            vertex
            for vertex, multiplicity in enumerate(self.betti)
            for _copy in range(multiplicity)
        )
        self.vector_basis = tuple(
            (copy, basis_index)
            for copy, vertex in enumerate(self.copies)
            for basis_index, path in enumerate(self.family.basis)
            if path.start == vertex
        )
        self.position = {
            pair: position for position, pair in enumerate(self.vector_basis)
        }

    @property
    def dimension(self) -> int:
        return len(self.vector_basis)


@dataclass
class DifferentialVariable:
    symbol: z3.BitVecRef
    degree: int
    domain_copy: int
    codomain_copy: int
    basis_indices: tuple[int, ...]


class DirectResolutionModel:
    """Existential minimal complexes with explicit GF(2) contractions."""

    def __init__(self, label: str, timeout_ms: int) -> None:
        self.label = label
        self.solver = z3.Solver()
        self.solver.set(timeout=timeout_ms)
        self.tail_bits: list[z3.BoolRef] = []
        self.tail_names: tuple[str, ...] = ()
        self.differential_variables: list[DifferentialVariable] = []
        self.differential_boolean_bits = 0
        self.homotopy_boolean_bits = 0
        self.z3_symbols = 0
        self.high_level_constraints = 0
        self.complex_rows: list[dict] = []
        self._monomial_cache: dict[int, z3.BoolRef] = {}

    def attach_family(self, family: AlgebraFamily) -> None:
        if family.tail_bits is not None:
            if family.tail_bits != self.tail_bits:
                raise ValueError("families do not share the same tail variables")
            return
        if not self.tail_bits and family.tail_count:
            self.tail_names = family.tail_names
            self.tail_bits = [
                z3.Bool(f"tail_{name}") for name in family.tail_names
            ]
            self.z3_symbols += len(self.tail_bits)
        if family.tail_count != len(self.tail_bits):
            raise ValueError("family tail dimension changed inside one model")
        family.tail_bits = self.tail_bits

    def monomial(self, mask: int) -> z3.BoolRef:
        if mask == 0:
            return z3.BoolVal(True)
        cached = self._monomial_cache.get(mask)
        if cached is not None:
            return cached
        factors = [
            self.tail_bits[index]
            for index in range(len(self.tail_bits))
            if mask >> index & 1
        ]
        value = factors[0] if len(factors) == 1 else z3.And(*factors)
        self._monomial_cache[mask] = value
        return value

    def embedded_product(
        self,
        family: AlgebraFamily,
        left: int,
        right: int,
        term: ProjectiveTerm,
        copy: int,
    ) -> z3.BitVecRef:
        width = term.dimension
        zero = z3.BitVecVal(0, width)
        pieces = []
        for monomial_mask, algebra_mask in family.multiplication_anf.get(
            (left, right), ()
        ):
            term_mask = 0
            value = algebra_mask
            while value:
                low = value & -value
                basis_index = low.bit_length() - 1
                value ^= low
                position = term.position.get((copy, basis_index))
                if position is None:
                    raise RuntimeError(
                        "product escaped its anchored projective copy"
                    )
                term_mask |= 1 << position
            if not term_mask:
                continue
            constant = z3.BitVecVal(term_mask, width)
            pieces.append(
                constant
                if monomial_mask == 0
                else z3.If(self.monomial(monomial_mask), constant, zero)
            )
        return xor_bv(pieces, width)

    def differential(
        self,
        family: AlgebraFamily,
        name: str,
        degree: int,
        domain: ProjectiveTerm,
        codomain: ProjectiveTerm,
    ) -> list[z3.BitVecRef]:
        variables = {}
        for domain_copy, source in enumerate(domain.copies):
            for codomain_copy, target in enumerate(codomain.copies):
                corner = family.radical_corner_basis(target, source)
                if not corner:
                    continue
                symbol = z3.BitVec(
                    f"{name}_d{degree}_c{domain_copy}_to{codomain_copy}",
                    len(corner),
                )
                variable = DifferentialVariable(
                    symbol=symbol,
                    degree=degree,
                    domain_copy=domain_copy,
                    codomain_copy=codomain_copy,
                    basis_indices=corner,
                )
                variables[domain_copy, codomain_copy] = variable
                self.differential_variables.append(variable)
                self.differential_boolean_bits += len(corner)
                self.z3_symbols += 1

        zero = z3.BitVecVal(0, codomain.dimension)
        rows = []
        for domain_copy, path_index in domain.vector_basis:
            pieces = []
            for codomain_copy in range(len(codomain.copies)):
                variable = variables.get((domain_copy, codomain_copy))
                if variable is None:
                    continue
                for bit, coefficient_path in enumerate(variable.basis_indices):
                    product = self.embedded_product(
                        family,
                        coefficient_path,
                        path_index,
                        codomain,
                        codomain_copy,
                    )
                    if z3.is_bv_value(product) and product.as_long() == 0:
                        continue
                    pieces.append(
                        z3.If(
                            z3.Extract(bit, bit, variable.symbol)
                            == z3.BitVecVal(1, 1),
                            product,
                            zero,
                        )
                    )
            rows.append(xor_bv(pieces, codomain.dimension))
        return rows

    def add_zero_rows(
        self, rows: Iterable[z3.BitVecRef], width: int
    ) -> None:
        zero = z3.BitVecVal(0, width)
        for row in rows:
            self.solver.add(row == zero)
            self.high_level_constraints += 1

    def add_complex(
        self,
        family: AlgebraFamily,
        name: str,
        simple: int,
        betti: tuple[tuple[int, int], ...],
    ) -> None:
        self.attach_family(family)
        if len(betti) < 2:
            raise ValueError("an augmented resolution needs a differential")
        if betti[0] != tuple(1 if vertex == simple else 0 for vertex in range(2)):
            raise ValueError("degree-zero term is not the simple's cover")
        terms = [ProjectiveTerm(family, row) for row in betti]
        differentials: list[list[z3.BitVecRef] | None] = [None]
        for degree in range(1, len(terms)):
            differentials.append(
                self.differential(
                    family,
                    name,
                    degree,
                    terms[degree],
                    terms[degree - 1],
                )
            )

        vertex_basis = family.vertex_basis_indices[simple]
        top_position = terms[0].position[(0, vertex_basis)]
        augmentation = [
            z3.BitVecVal(
                int(position == top_position),
                1,
            )
            for position in range(terms[0].dimension)
        ]

        # The augmented maps form a chain complex.
        d1 = differentials[1]
        if d1 is None:
            raise RuntimeError("the first differential was not constructed")
        self.add_zero_rows(
            (
                selected_row(row, augmentation, 1)
                for row in d1
            ),
            1,
        )
        for degree in range(2, len(terms)):
            left = differentials[degree]
            right = differentials[degree - 1]
            if left is None or right is None:
                raise RuntimeError("an internal differential was not constructed")
            self.add_zero_rows(
                (
                    selected_row(row, right, terms[degree - 2].dimension)
                    for row in left
                ),
                terms[degree - 2].dimension,
            )

        # An arbitrary k-linear contraction certifies exactness, including
        # injectivity at the terminal projective.
        homotopies = []
        for degree in range(len(terms) - 1):
            width = terms[degree + 1].dimension
            rows = [
                z3.BitVec(f"{name}_h{degree}_r{row}", width)
                for row in range(terms[degree].dimension)
            ]
            self.z3_symbols += len(rows)
            self.homotopy_boolean_bits += len(rows) * width
            homotopies.append(rows)

        section = z3.BitVecVal(1 << top_position, terms[0].dimension)
        h0_d1 = [
            selected_row(
                row,
                d1,
                terms[0].dimension,
            )
            for row in homotopies[0]
        ]
        for row in range(terms[0].dimension):
            split = section if row == top_position else z3.BitVecVal(
                0, terms[0].dimension
            )
            self.solver.add(
                split ^ h0_d1[row]
                == z3.BitVecVal(1 << row, terms[0].dimension)
            )
            self.high_level_constraints += 1

        for degree in range(1, len(terms) - 1):
            dn = differentials[degree]
            dnext = differentials[degree + 1]
            if dn is None or dnext is None:
                raise RuntimeError("an internal differential was not constructed")
            down_up = [
                selected_row(
                    row,
                    homotopies[degree - 1],
                    terms[degree].dimension,
                )
                for row in dn
            ]
            up_down = [
                selected_row(
                    row,
                    dnext,
                    terms[degree].dimension,
                )
                for row in homotopies[degree]
            ]
            for row in range(terms[degree].dimension):
                self.solver.add(
                    down_up[row] ^ up_down[row]
                    == z3.BitVecVal(1 << row, terms[degree].dimension)
                )
                self.high_level_constraints += 1

        terminal_degree = len(terms) - 1
        terminal_d = differentials[terminal_degree]
        if terminal_d is None:
            raise RuntimeError("the terminal differential was not constructed")
        terminal_identity = [
            selected_row(
                row,
                homotopies[terminal_degree - 1],
                terms[terminal_degree].dimension,
            )
            for row in terminal_d
        ]
        for row, value in enumerate(terminal_identity):
            self.solver.add(
                value
                == z3.BitVecVal(1 << row, terms[terminal_degree].dimension)
            )
            self.high_level_constraints += 1

        self.complex_rows.append(
            {
                "name": name,
                "simple": simple,
                "betti": [list(row) for row in betti],
                "term_dimensions": [term.dimension for term in terms],
                "terminal_degree": terminal_degree,
            }
        )

    def decode_differentials(self, model: z3.ModelRef) -> list[dict]:
        rows = []
        for variable in self.differential_variables:
            value = model.eval(variable.symbol, model_completion=True).as_long()
            if value == 0:
                continue
            rows.append(
                {
                    "symbol": str(variable.symbol),
                    "degree": variable.degree,
                    "domain_copy": variable.domain_copy,
                    "codomain_copy": variable.codomain_copy,
                    "generator_image_basis_paths": [
                        variable.basis_indices[index]
                        for index in range(len(variable.basis_indices))
                        if value >> index & 1
                    ],
                }
            )
        return rows

    def solve(self) -> dict:
        started = time.perf_counter()
        result = self.solver.check()
        seconds = time.perf_counter() - started
        output = {
            "result": str(result),
            "seconds": seconds,
            "reason_unknown": (
                self.solver.reason_unknown()
                if result == z3.unknown
                else None
            ),
        }
        if result == z3.sat:
            model = self.solver.model()
            output["tail_assignment"] = {
                name: bool(z3.is_true(model.eval(bit, model_completion=True)))
                for name, bit in zip(self.tail_names, self.tail_bits)
            }
            output["nonzero_differential_generator_images"] = (
                self.decode_differentials(model)
            )
        return output

    def statistics(self) -> dict:
        return {
            "tail_boolean_variables": len(self.tail_bits),
            "differential_coefficient_boolean_variables": (
                self.differential_boolean_bits
            ),
            "contracting_homotopy_boolean_variables": (
                self.homotopy_boolean_bits
            ),
            "boolean_equivalent_variables": (
                len(self.tail_bits)
                + self.differential_boolean_bits
                + self.homotopy_boolean_bits
            ),
            "packed_z3_symbols": self.z3_symbols,
            "high_level_bitvector_constraints": self.high_level_constraints,
            "solver_assertions": len(self.solver.assertions()),
            "complexes": self.complex_rows,
        }


def projective_multiplicities(
    projective_dimension_vectors: list[list[int]],
    dimension_vector: list[int],
) -> tuple[int, int]:
    a, b = map(int, projective_dimension_vectors[0])
    c, d = map(int, projective_dimension_vectors[1])
    x, y = map(int, dimension_vector)
    determinant = a * d - b * c
    first_numerator = x * d - c * y
    second_numerator = a * y - b * x
    if first_numerator % determinant or second_numerator % determinant:
        raise RuntimeError("QPA projective term is outside the Cartan lattice")
    return (
        first_numerator // determinant,
        second_numerator // determinant,
    )


def qpa_betti_tables(
    quotient: qpa.QuotientAlgebra,
    bound: int,
) -> dict[int, tuple[tuple[int, int], ...]]:
    projective_vectors = [
        list(projective.dimension_vector)
        for projective in quotient.indecomposable_projectives()
    ]
    answer = {}
    for simple_index, simple in enumerate(quotient.simple_modules()):
        resolution = simple.projective_resolution()
        rows = []
        for degree in range(bound + 1):
            projective = resolution.object(degree)
            if projective.is_zero:
                break
            rows.append(
                projective_multiplicities(
                    projective_vectors,
                    list(projective.dimension_vector),
                )
            )
        answer[simple_index] = tuple(rows)
    return answer


def control_quotient() -> qpa.QuotientAlgebra:
    field = qpa.Field.prime(2)
    quiver = qpa.Quiver.indexed(
        2,
        [(1, 2, "a"), (2, 1, "b")],
    )
    path_algebra = qpa.PathAlgebra(field, quiver)
    return path_algebra.quotient(
        [path_algebra.generator("a") * path_algebra.generator("b")]
    )


def run_control(timeout_seconds: float) -> dict:
    started = time.perf_counter()
    quotient = control_quotient()
    family = AlgebraFamily.from_qpa(quotient, "control")
    opposite_family = family.opposite()
    right_betti = qpa_betti_tables(quotient, 4)
    opposite = quotient.opposite()
    opposite_betti = qpa_betti_tables(opposite, 4)

    model = DirectResolutionModel(
        "positive-control",
        timeout_ms=max(1, int(timeout_seconds * 1000)),
    )
    for simple, betti in right_betti.items():
        model.add_complex(
            family,
            f"right_S{simple}",
            simple,
            betti,
        )
    for simple, betti in opposite_betti.items():
        model.add_complex(
            opposite_family,
            f"opposite_right_S{simple}",
            simple,
            betti,
        )
    build_seconds = time.perf_counter() - started
    solve = model.solve()
    if solve["result"] != "sat":
        raise RuntimeError("the finite-global-dimension control was not SAT")

    negative_model = DirectResolutionModel(
        "negative-control",
        timeout_ms=max(1, int(timeout_seconds * 1000)),
    )
    negative_model.add_complex(
        family,
        "shortened_right_S0",
        0,
        right_betti[0][:-1],
    )
    negative_solve = negative_model.solve()
    if negative_solve["result"] != "unsat":
        raise RuntimeError("the shortened nonexact control was not UNSAT")

    decoded = solve.get("nonzero_differential_generator_images", [])
    for row in decoded:
        row["generator_image_basis_paths"] = [
            (
                opposite_family.basis[index].label
                if row["symbol"].startswith("opposite")
                else family.basis[index].label
            )
            for index in row["generator_image_basis_paths"]
        ]

    algebra = qpa.QuiverAlgebra.from_quotient_algebra(quotient)
    qpa_cartan = algebra.cartan_matrix()
    return {
        "case": "positive_control",
        "scope": (
            "complete direct existential encoding of both right-simple "
            "resolutions for A and A^op"
        ),
        "field": "GF(2)",
        "quiver": "1 -a-> 2 -b-> 1",
        "relations": ["a*b=0"],
        "path_multiplication": "left-to-right",
        "dimension": int(quotient.dimension()),
        "fixed_path_basis": [path.label for path in family.basis],
        "qpa_row_projective_cartan": qpa_cartan,
        "qpa_right_betti": {
            f"S{simple}": [list(row) for row in rows]
            for simple, rows in right_betti.items()
        },
        "qpa_opposite_right_betti": {
            f"S{simple}": [list(row) for row in rows]
            for simple, rows in opposite_betti.items()
        },
        "qpa_validation": {
            "right": bounded_right_global_dimension(
                quotient, bound=4
            ).to_dict(),
            "left_via_opposite": bounded_right_global_dimension(
                opposite, bound=4
            ).to_dict(),
        },
        "encoding": model.statistics(),
        "build_seconds": build_seconds,
        "solve": solve,
        "negative_control": {
            "description": (
                "the right-S0 Betti table is shortened by deleting its "
                "nonzero terminal P0; the resulting augmented complex cannot "
                "be exact"
            ),
            "encoding": negative_model.statistics(),
            "solve": negative_solve,
        },
    }


P2_QPA_RIGHT_TEMPLATES = {
    0: (
        (1, 0),
        (0, 2),
        (3, 1),
        (5, 4),
        (0, 14),
        (6, 0),
    ),
    1: (
        (0, 1),
        (2, 0),
        (2, 2),
        (0, 8),
        (4, 0),
    ),
}

P2_OPPOSITE_RIGHT_TEMPLATES = {
    0: (
        (1, 0),
        (0, 2),
        (3, 2),
        (5, 0),
        (0, 4),
        (6, 0),
    ),
    1: (
        (0, 1),
        (2, 0),
        (1, 2),
        (4, 8),
        (14, 0),
    ),
}


def template_size_estimate(
    family: AlgebraFamily,
    templates: dict[int, tuple[tuple[int, int], ...]],
) -> dict:
    differential_bits = 0
    differential_symbols = 0
    homotopy_bits = 0
    homotopy_symbols = 0
    high_level_constraints = 0
    complexes = []
    for simple, betti in templates.items():
        terms = [ProjectiveTerm(family, row) for row in betti]
        for degree in range(1, len(terms)):
            domain = terms[degree]
            codomain = terms[degree - 1]
            high_level_constraints += domain.dimension
            for source in domain.copies:
                for target in codomain.copies:
                    corner = family.radical_corner_basis(target, source)
                    if corner:
                        differential_bits += len(corner)
                        differential_symbols += 1
        for degree in range(len(terms) - 1):
            homotopy_bits += terms[degree].dimension * terms[degree + 1].dimension
            homotopy_symbols += terms[degree].dimension
        high_level_constraints += sum(term.dimension for term in terms)
        complexes.append(
            {
                "simple": simple,
                "betti": [list(row) for row in betti],
                "term_dimensions": [term.dimension for term in terms],
            }
        )
    return {
        "differential_coefficient_boolean_variables": differential_bits,
        "contracting_homotopy_boolean_variables": homotopy_bits,
        "boolean_variables_excluding_shared_tail": (
            differential_bits + homotopy_bits
        ),
        "packed_z3_symbols_excluding_shared_tail": (
            differential_symbols + homotopy_symbols
        ),
        "high_level_bitvector_constraints": high_level_constraints,
        "complexes": complexes,
    }


def run_p2(timeout_seconds: float) -> dict:
    family_started = time.perf_counter()
    family, family_metadata, context = build_p2_family()
    family_seconds = time.perf_counter() - family_started

    one_side_estimate = template_size_estimate(
        family,
        P2_QPA_RIGHT_TEMPLATES,
    )
    opposite_family = family.opposite()
    opposite_estimate = template_size_estimate(
        opposite_family,
        P2_OPPOSITE_RIGHT_TEMPLATES,
    )
    two_side_estimate = {
        "tail_boolean_variables": 8,
        "differential_coefficient_boolean_variables": (
            one_side_estimate["differential_coefficient_boolean_variables"]
            + opposite_estimate[
                "differential_coefficient_boolean_variables"
            ]
        ),
        "contracting_homotopy_boolean_variables": (
            one_side_estimate["contracting_homotopy_boolean_variables"]
            + opposite_estimate[
                "contracting_homotopy_boolean_variables"
            ]
        ),
        "boolean_equivalent_variables": (
            8
            + one_side_estimate["boolean_variables_excluding_shared_tail"]
            + opposite_estimate["boolean_variables_excluding_shared_tail"]
        ),
        "packed_z3_symbols": (
            8
            + one_side_estimate[
                "packed_z3_symbols_excluding_shared_tail"
            ]
            + opposite_estimate[
                "packed_z3_symbols_excluding_shared_tail"
            ]
        ),
        "high_level_bitvector_constraints": (
            one_side_estimate["high_level_bitvector_constraints"]
            + opposite_estimate["high_level_bitvector_constraints"]
        ),
        "opposite_side": opposite_estimate,
    }

    z3_started = time.perf_counter()
    model = DirectResolutionModel(
        "P2-one-sided-template",
        timeout_ms=max(1, int(timeout_seconds * 1000)),
    )
    for simple, betti in P2_QPA_RIGHT_TEMPLATES.items():
        model.add_complex(
            family,
            f"qpa_right_S{simple}",
            simple,
            betti,
        )
    z3_build_seconds = time.perf_counter() - z3_started
    encoding = model.statistics()

    expected_one_side = {
        "differential_coefficient_boolean_variables": 1996,
        "contracting_homotopy_boolean_variables": 49044,
        "boolean_equivalent_variables": 51048,
        "high_level_bitvector_constraints": 1323,
    }
    for key, expected in expected_one_side.items():
        if encoding[key] != expected:
            raise RuntimeError(
                f"P2 {key} orientation audit failed: "
                f"{encoding[key]} != {expected}"
            )

    solve = model.solve()
    candidate_qpa_validation = None
    if solve["result"] == "sat":
        assignment = sum(
            int(solve["tail_assignment"][name]) << index
            for index, name in enumerate(family.tail_names)
        )
        relations = context["relations_by_assignment"][assignment]
        profile = context["profile"]
        quotient = context["gf2_bipartite_qpa_quotient"](
            relations,
            profile.arrows,
            names_by_start=profile.arrow_names,
        )
        candidate_qpa_validation = {
            "free_assignment": assignment,
            "tail_integer": context["generated_tails"][assignment],
            "dimension": int(quotient.dimension()),
            "qpa_row_projective_cartan": (
                qpa.QuiverAlgebra.from_quotient_algebra(
                    quotient
                ).cartan_matrix()
            ),
            "bounded_right_global_dimension": (
                bounded_right_global_dimension(
                    quotient,
                    bound=5,
                ).to_dict()
            ),
        }

    return {
        "case": "P2_direct_existential_raw_one_template",
        "field": "GF(2)",
        "profile": {
            "label": "D25-S12-(2,2)-P2",
            "dimension": 25,
            "arrows": [2, 2],
            "repository_cartan": [[5, 4], [9, 7]],
            "qpa_row_projective_cartan": [[5, 9], [4, 7]],
        },
        "family": family_metadata,
        "template_source": (
            "lexicographically first projected table in "
            "data/cartan-determinant-counterexample/"
            "rank-two-dimension25-p2-gf2-resolution-first.json"
        ),
        "fixed_qpa_right_betti_template": {
            f"S{simple}": [list(row) for row in betti]
            for simple, betti in P2_QPA_RIGHT_TEMPLATES.items()
        },
        "optimization": (
            "Only the two right-simple resolutions are encoded. For a "
            "finite-dimensional algebra, finite right global dimension "
            "already implies finite left global dimension; duplicating the "
            "opposite-side complexes is unnecessary after Betti prefiltering."
        ),
        "encoding_semantics": {
            "algebra": (
                "the eight tail Booleans select one of the exact 256 flat "
                "quotients; multiplication is a vector-valued algebraic "
                "normal form in those Booleans relative to 25 fixed QPA "
                "homogeneous path representatives"
            ),
            "anchoring": (
                "for every tail, the defining ideal has rank 229 in the "
                "254-dimensional KQ/J^7 path space and the 25 fixed path "
                "representatives are checked invertible in the quotient"
            ),
            "differentials": (
                "generator images lie in e_target J e_source and are "
                "extended by anchored right multiplication, hence maps are "
                "A-linear and minimal by construction"
            ),
            "chain": "augmentation*d1=0 and every consecutive d*d=0",
            "exactness": (
                "arbitrary GF(2)-linear contracting homotopies satisfy the "
                "augmented contraction identities, including a left inverse "
                "for the terminal differential"
            ),
        },
        "one_side_size_estimate": {
            **one_side_estimate,
            "tail_boolean_variables": 8,
            "boolean_equivalent_variables": (
                8 + one_side_estimate["boolean_variables_excluding_shared_tail"]
            ),
            "packed_z3_symbols": (
                8
                + one_side_estimate[
                    "packed_z3_symbols_excluding_shared_tail"
                ]
            ),
        },
        "two_side_redundant_size_estimate": two_side_estimate,
        "actual_one_side_encoding": encoding,
        "timing_seconds": {
            "family_compilation_and_qpa_anchor_audits": family_seconds,
            "z3_formula_build": z3_build_seconds,
        },
        "solve_timeout_seconds": timeout_seconds,
        "solve": solve,
        "candidate_qpa_validation": candidate_qpa_validation,
        "scope_boundary": {
            "raw_model": (
                "No Route 1 second-Betti inequality or precomputed "
                "actual-b2 exclusion is asserted in Z3."
            ),
            "template": (
                "This run tests only the displayed coupled GLPK Betti "
                "template. UNSAT excludes only this template; timeout proves "
                "nothing. Route 1 separately enumerates all 261 numerical "
                "templates and supplies the complete degree-two obstruction."
            ),
            "known_template_mismatch": (
                "Independent QPA audit finds actual P2 b2 equal to "
                "[[4,1],[1,2]] or [[3,1],[1,2]], whereas this probe template "
                "has [[3,1],[2,2]]. That fact is reported but deliberately "
                "not imported as a solver constraint."
            ),
            "sat_interpretation": (
                "SAT would provide explicit minimal exact right-simple "
                "resolutions for one anchored tail and would trigger QPA "
                "candidate validation; it would be a candidate, not a "
                "canonical counterexample certificate."
            ),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--case",
        choices=("control", "p2"),
        default="control",
    )
    parser.add_argument("--timeout", type=float, default=60.0)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    started = time.perf_counter()
    if args.case == "control":
        output = run_control(args.timeout)
    elif args.case == "p2":
        output = run_p2(args.timeout)
    else:  # pragma: no cover
        raise AssertionError(args.case)
    output["software"] = {
        "python": platform.python_version(),
        "z3": z3.get_version_string(),
        "qpa_package": f"qpa-rust {version('qpa-rust')}",
        "qpa_api": "Python binding import qpa",
    }
    output["total_seconds"] = time.perf_counter() - started
    text = json.dumps(output, indent=2)
    if args.output is not None:
        args.output.write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
